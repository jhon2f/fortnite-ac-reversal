# Devirtualized pseudocode — chain driver_1403ae987

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ae987` |
| seed | `0xedbd3121c8130002` |
| insns_emulated | `3533` |
| expected_insns | `1110` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1cf47a15d3e67bb0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1072 |
| raw mem_writes | 5920 |
| stmts after lifting | 2420 |
| constant-only writes before fold | 1315 |
| constant-only writes after fold  | 1315 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 670 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.06 |

## Final register state (meta.final_regs)

```
   rax = 0x1cf47a15d3e66980
   rcx = 0xf80257ef1d8aa3c3
   rdx = 0x600000000400
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x1cf47a15d3e67bb2
```

## CSE common sub-expressions

```
    t1 = (v3176 + v3157)
    t2 = (v3197 + v3157)
    t3 = (v4051 ^ v4049)
    t4 = (v4053 * v4049)
    t5 = (v4064 >> 0x3c)
    t6 = (v4073 >> 0x20)
    t7 = (v4075 >> (zext<64>(extract<7:0>(v4066)) & 0x3f))
    t8 = (v4091 ^ v4089)
    t9 = (v4093 * v4089)
   t10 = (v4104 >> 0x3c)
   t11 = (v4113 >> 0x20)
   t12 = (v4115 >> (zext<64>(extract<7:0>(v4106)) & 0x3f))
   t13 = (v4082 ^ v4060)
   t14 = (v4129 * v4049)
   t15 = (v4122 ^ v4100)
   t16 = (v4140 * v4089)
   t17 = (v4147 ^ v4136)
   t18 = (v4158 + v4151)
   t19 = (v4170 ^ v4168)
   t20 = (v4172 * v4168)
   t21 = (v4183 >> 0x3c)
   t22 = (v4192 >> 0x20)
   t23 = (v4194 >> (zext<64>(extract<7:0>(v4185)) & 0x3f))
   t24 = (v4201 ^ v4179)
   t25 = (v4208 * v4168)
   t26 = (v4215 ^ v4136)
   t27 = (v4226 ^ v4219)
   t28 = (v4237 ^ v4235)
   t29 = (v4239 * v4235)
   t30 = (v4250 >> 0x3c)
   t31 = (v4259 >> 0x20)
   t32 = (v4261 >> (zext<64>(extract<7:0>(v4252)) & 0x3f))
   t33 = (v4268 ^ v4246)
   t34 = (v4275 * v4235)
   t35 = (v4282 ^ v4136)
   t36 = (v4293 ^ v4286)
   t37 = (v4295 | v4228)
   t38 = concat(0x0, ((v4314 == 1) ? 0x1 : 0x0))
   t39 = (v4320 ^ v4318)
   t40 = (v4322 * v4318)
   t41 = (v4333 >> 0x3c)
   t42 = (v4342 >> 0x20)
   t43 = (v4344 >> (zext<64>(extract<7:0>(v4335)) & 0x3f))
   t44 = (v4351 ^ v4329)
   t45 = (v4358 * v4318)
   t46 = (v4365 ^ v4136)
   t47 = concat(0x0, ((v4384 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v4390)
   t49 = (v4413 ^ v4411)
   t50 = (v4415 * v4411)
   t51 = (v4426 >> 0x3c)
   t52 = (v4435 >> 0x20)
   t53 = (v4437 >> (zext<64>(extract<7:0>(v4428)) & 0x3f))
   t54 = (v4453 ^ v4451)
   t55 = (v4455 * v4451)
   t56 = (v4466 >> 0x3c)
   t57 = (v4475 >> 0x20)
   t58 = (v4477 >> (zext<64>(extract<7:0>(v4468)) & 0x3f))
   t59 = (v4444 ^ v4422)
   t60 = (v4491 * v4411)
   t61 = (v4484 ^ v4462)
   t62 = (v4502 * v4451)
   t63 = (v4160 * v4398)
   t64 = (v4541 - v4513)
   t65 = (v4498 ^ v4509)
   t66 = (v4562 ^ v4555)
   t67 = concat(0x0, ((v4576 == 0) ? 0x1 : 0x0))
   t68 = (v4593 ^ v4591)
   t69 = (v4595 * v4591)
   t70 = (v4606 >> 0x3c)
   t71 = (v4615 >> 0x20)
   t72 = (v4617 >> (zext<64>(extract<7:0>(v4608)) & 0x3f))
   t73 = (v4624 ^ v4602)
   t74 = (v4631 * v4591)
   t75 = (v4638 ^ v4509)
   t76 = (v4649 ^ v4642)
   t77 = concat(0x0, ((v4663 == 0) ? 0x1 : 0x0))
   t78 = (v4658 | v4571)
   t79 = concat(extract<63:8>(v4678), ((v4683 == 1) ? 0x1 : 0x0))
   t80 = (v4689 ^ v4687)
   t81 = (v4691 * v4687)
   t82 = (v4702 >> 0x3c)
   t83 = (v4711 >> 0x20)
   t84 = (v4713 >> (zext<64>(extract<7:0>(v4704)) & 0x3f))
   t85 = (v4720 ^ v4698)
   t86 = (v4727 * v4687)
   t87 = (v4734 ^ v4509)
   t88 = concat(0x0, ((v4774 == 0) ? 0x1 : 0x0))
   t89 = concat(0x0, ((v4774 == 1) ? 0x1 : 0x0))
   t90 = (v4047 ^ v4793)
   t91 = (v4795 * v4793)
   t92 = (v4806 >> 0x3c)
   t93 = (v4815 >> 0x20)
   t94 = (v4817 >> (zext<64>(extract<7:0>(v4808)) & 0x3f))
   t95 = (v4824 ^ v4802)
   t96 = (v4851 * v4793)
   t97 = (v4858 ^ v4509)
   t98 = (v4888 - v4880)
   t99 = (v4898 + v4890)
  t100 = (v4918 ^ v4916)
  t101 = (v4922 * v4916)
  t102 = (v4933 >> 0x3c)
  t103 = (v4942 >> 0x20)
  t104 = (v4944 >> (zext<64>(extract<7:0>(v4935)) & 0x3f))
  t105 = (v4951 ^ v4929)
  t106 = (v4966 * v4916)
  t107 = (v4979 ^ v4977)
  t108 = (v4983 * v4977)
  t109 = (v4994 >> 0x3c)
  t110 = (v5003 >> 0x20)
  t111 = (v5005 >> (zext<64>(extract<7:0>(v4996)) & 0x3f))
  t112 = (v5012 ^ v4990)
  t113 = (v5019 * v4977)
  t114 = (v4973 ^ v5026)
  t115 = (v5037 ^ v5030)
  t116 = (v4920 ^ v5046)
  t117 = (v5048 * v5046)
  t118 = (v5059 >> 0x3c)
  t119 = (v5068 >> 0x20)
  t120 = (v5070 >> (zext<64>(extract<7:0>(v5061)) & 0x3f))
  t121 = (v5077 ^ v5055)
  t122 = (v5084 * v5046)
  t123 = (v5091 ^ v5026)
  t124 = (v5104 ^ v5102)
  t125 = (v5119 * v5102)
  t126 = (v5130 >> 0x3c)
  t127 = (v5139 >> 0x20)
  t128 = (v5141 >> (zext<64>(extract<7:0>(v5132)) & 0x3f))
  t129 = (v5155 ^ v5095)
  t130 = (v5157 | v5039)
  t131 = (v5148 ^ v5126)
  t132 = (v5171 * v5102)
  t133 = (v5178 ^ v5026)
  t134 = (v5189 ^ v5182)
  t135 = (v5209 - v4958)
  t136 = (v5191 | v5164)
  t137 = concat(0x0, ((v5248 == 1) ? 0x1 : 0x0))
  t138 = (v5256 ^ v5254)
  t139 = (v5258 * v5254)
  t140 = (v5269 >> 0x3c)
  t141 = (v5278 >> 0x20)
  t142 = (v5280 >> (zext<64>(extract<7:0>(v5271)) & 0x3f))
  t143 = (v5287 ^ v5265)
  t144 = (v5314 * v5254)
  t145 = (v5321 ^ v5026)
  t146 = (v5325 - v4958)
  t147 = (v5390 + v5340)
  t148 = (v5655 - v5647)
  t149 = (v5785 - v4958)
  t150 = (v5819 + v5811)
  t151 = (v5647 + v5831)
  t152 = (v5860 + v5852)
  t153 = (v5893 & v5906)
  t154 = (v5919 >> 0x24)
  t155 = (v6424 - v6417)
  t156 = (v6445 * v6449)
  t157 = (v6451 + v6417)
  t158 = -(v6481)
  t159 = (v6447 - v6497)
  t160 = (v6513 - v6481)
  t161 = (v6660 + v4981)
  t162 = (v6449 * v6691)
  t163 = (v6662 - v6693)
  t164 = (v6691 - v6693)
  t165 = (v6693 + v6672)
  t166 = zext<?>(v6813)
  t167 = zext<?>(v6821)
  t168 = zext<?>(v6826)
  t169 = zext<?>(v6837)
  t170 = zext<?>(v6840)
  t171 = zext<?>(v6848)
  t172 = zext<?>(v6856)
  t173 = (v6864 >> 0x1a)
  t174 = zext<?>(v6884)
  t175 = zext<?>(v6887)
  t176 = zext<?>(v6904)
  t177 = zext<?>(v6907)
  t178 = concat(0x0, (((~(v6924) & ~(v6928)) == 1) ? 0x1 : 0x0))
  t179 = concat(0x0, (((~(v6941) & ~(v6945)) == 1) ? 0x1 : 0x0))
  t180 = zext<?>(v6949)
  t181 = zext<?>(v6960)
  t182 = zext<?>(v6969)
  t183 = (v6970 << 0x1a)
  t184 = (v6857 | v6980)
  t185 = zext<?>(v6996)
  t186 = zext<?>(v7004)
  t187 = (v6811 >> 0x34)
  t188 = zext<?>(v7028)
  t189 = concat(0x0, (((~(v7045) & ~(v7049)) == 1) ? 0x1 : 0x0))
  t190 = zext<?>(v7053)
  t191 = concat(0x0, ((v7074 == 1) ? 0x1 : 0x0))
  t192 = zext<?>(v7078)
  t193 = zext<?>(v7086)
  t194 = concat(0x0, (((~(v7103) & ~(v7107)) == 1) ? 0x1 : 0x0))
  t195 = zext<?>(v7117)
  t196 = zext<?>(v7126)
  t197 = concat(0x0, ((v7147 == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v7151)
  t199 = zext<?>(v7159)
  t200 = zext<?>(v7167)
  t201 = zext<?>(v7176)
  t202 = zext<?>(v7185)
  t203 = zext<?>(v7194)
  t204 = (v7203 & v6987)
  t205 = (v7195 << 0x34)
  t206 = (v7205 | v7212)
  t207 = (v7283 - v7219)
  t208 = (v7297 | v4578)
  t209 = (v7306 | v7299)
  t210 = (v7308 | v7262)
  t211 = (v7324 * v7322)
  t212 = (v7330 + v7326)
  t213 = (v7293 + v7219)
  t214 = (v7332 * v2858)
  t215 = concat(extract<63:8>(v7395), 0x0)
  t216 = (v7724 - v7717)
  t217 = (v7734 * v7736)
  t218 = (v7219 - v7717)
  t219 = (v7717 + v7738)
  t220 = (v7742 - v7738)
  t221 = (v7726 - v7738)
  t222 = (v7865 * v7848)
  t223 = (v7823 + v7867)
  t224 = (v7846 - v7871)
  t225 = (v7848 - v7901)
  t226 = (v7931 + v3958)
  t227 = (v7993 + v7985)
  t228 = (v8044 - v8046)
  t229 = (v8048 * v8037)
  t230 = (v8056 + v8046)
  t231 = (v8037 * v3199)
  t232 = (v8079 + v6672)
  t233 = (v8104 - v8102)
  t234 = (v8114 * v8106)
  t235 = (v8102 + v8116)
  t236 = -(v8120)
  t237 = (v8106 - v8140)
  t238 = (v8165 - v8120)
  t239 = (v8167 + v8158)
  t240 = (v8207 + v8197)
  t241 = (v8288 - v8290)
  t242 = (v8290 + v8306)
  t243 = (v8324 - v8316)
  t244 = (v8336 + v8334)
  t245 = (v8389 * v7858)
  t246 = (v8412 + v8397)
  t247 = (v8434 + v8426)
  t248 = (v7858 * v8448)
  t249 = (v8448 + v8454)
  t250 = (v8482 + v8474)
  t251 = (v8506 + v8504)
  t252 = (v8450 + v2792)
  t253 = (v8568 + v8560)
  t254 = (v8570 + v5874)
  t255 = (v8752 * v8750)
  t256 = (v8758 >> 0x20)
  t257 = (v8767 >> 0x3c)
  t258 = (v8760 >> (zext<64>(extract<7:0>(v8769)) & 0x3f))
  t259 = (v8776 ^ v8754)
  t260 = (v8785 * v8750)
  t261 = (v8792 ^ v8668)
  t262 = (v8748 << 0x1a)
  t263 = (v8803 | v8642)
  t264 = (v8830 * v8796)
  t265 = (v8836 ^ v8668)
  t266 = (v8838 ^ v8832)
  t267 = (v8796 * v8783)
  t268 = (v8856 - v8852)
  t269 = extract<63:56>(v2048)
  t270 = extract<55:48>(v2048)
  t271 = extract<47:40>(v2048)
  t272 = extract<39:32>(v2048)
  t273 = extract<31:24>(v2048)
  t274 = extract<23:16>(v2048)
  t275 = extract<15:8>(v2048)
  t276 = extract<63:56>(v2050)
  t277 = extract<55:48>(v2050)
  t278 = extract<47:40>(v2050)
  t279 = extract<39:32>(v2050)
  t280 = extract<31:24>(v2050)
  t281 = extract<23:16>(v2050)
  t282 = extract<15:8>(v2050)
  t283 = extract<63:56>(v2054)
  t284 = extract<55:48>(v2054)
  t285 = extract<47:40>(v2054)
  t286 = extract<39:32>(v2054)
  t287 = extract<31:24>(v2054)
  t288 = extract<23:16>(v2054)
  t289 = extract<15:8>(v2054)
  t290 = extract<63:56>(v2058)
  t291 = extract<55:48>(v2058)
  t292 = extract<47:40>(v2058)
  t293 = extract<39:32>(v2058)
  t294 = extract<31:24>(v2058)
  t295 = extract<23:16>(v2058)
  t296 = extract<15:8>(v2058)
  t297 = extract<63:56>(v2056)
  t298 = extract<55:48>(v2056)
  t299 = extract<47:40>(v2056)
  t300 = extract<39:32>(v2056)
  t301 = extract<31:24>(v2056)
  t302 = extract<23:16>(v2056)
  t303 = extract<15:8>(v2056)
  t304 = extract<63:56>(v2051)
  t305 = extract<55:48>(v2051)
  t306 = extract<47:40>(v2051)
  t307 = extract<39:32>(v2051)
  t308 = extract<31:24>(v2051)
  t309 = extract<23:16>(v2051)
  t310 = extract<15:8>(v2051)
  t311 = extract<63:56>(v2053)
  t312 = extract<55:48>(v2053)
  t313 = extract<47:40>(v2053)
  t314 = extract<39:32>(v2053)
  t315 = extract<31:24>(v2053)
  t316 = extract<23:16>(v2053)
  t317 = extract<15:8>(v2053)
  t318 = extract<63:56>(v2055)
  t319 = extract<55:48>(v2055)
  t320 = extract<47:40>(v2055)
  t321 = extract<39:32>(v2055)
  t322 = extract<31:24>(v2055)
  t323 = extract<23:16>(v2055)
  t324 = extract<15:8>(v2055)
  t325 = extract<63:56>(v2057)
  t326 = extract<55:48>(v2057)
  t327 = extract<47:40>(v2057)
  t328 = extract<39:32>(v2057)
  t329 = extract<31:24>(v2057)
  t330 = extract<23:16>(v2057)
  t331 = extract<15:8>(v2057)
  t332 = extract<63:56>(v2403)
  t333 = extract<55:48>(v2403)
  t334 = extract<47:40>(v2403)
  t335 = extract<39:32>(v2403)
  t336 = extract<31:24>(v2403)
  t337 = extract<23:16>(v2403)
  t338 = extract<15:8>(v2403)
  t339 = extract<63:56>(v2059)
  t340 = extract<55:48>(v2059)
  t341 = extract<47:40>(v2059)
  t342 = extract<39:32>(v2059)
  t343 = extract<31:24>(v2059)
  t344 = extract<23:16>(v2059)
  t345 = extract<15:8>(v2059)
  t346 = extract<63:56>(v2049)
  t347 = extract<55:48>(v2049)
  t348 = extract<47:40>(v2049)
  t349 = extract<39:32>(v2049)
  t350 = extract<31:24>(v2049)
  t351 = extract<23:16>(v2049)
  t352 = extract<15:8>(v2049)
  t353 = extract<63:56>(v3178)
  t354 = extract<55:48>(v3178)
  t355 = extract<47:40>(v3178)
  t356 = extract<39:32>(v3178)
  t357 = extract<31:24>(v3178)
  t358 = extract<23:16>(v3178)
  t359 = extract<15:8>(v3178)
  t360 = extract<63:56>(v3199)
  t361 = extract<55:48>(v3199)
  t362 = extract<47:40>(v3199)
  t363 = extract<39:32>(v3199)
  t364 = extract<31:24>(v3199)
  t365 = extract<23:16>(v3199)
  t366 = extract<15:8>(v3199)
  t367 = (v4369 - v4376)
  t368 = (extract<31:0>(v4388) & extract<31:0>(v4316))
  t369 = extract<63:56>(v4391)
  t370 = extract<55:48>(v4391)
  t371 = extract<47:40>(v4391)
  t372 = extract<39:32>(v4391)
  t373 = extract<31:24>(v4390)
  t374 = extract<23:16>(v4390)
  t375 = extract<15:8>(v4390)
  t376 = (v4745 - v4752)
  t377 = extract<63:56>(v4862)
  t378 = extract<55:48>(v4862)
  t379 = extract<47:40>(v4862)
  t380 = extract<39:32>(v4862)
  t381 = extract<31:24>(v4862)
  t382 = extract<23:16>(v4862)
  t383 = extract<15:8>(v4862)
  t384 = extract<63:56>(v4981)
  t385 = extract<55:48>(v4981)
  t386 = extract<47:40>(v4981)
  t387 = extract<39:32>(v4981)
  t388 = extract<31:24>(v4981)
  t389 = extract<23:16>(v4981)
  t390 = extract<15:8>(v4981)
  t391 = extract<63:56>(v5874)
  t392 = extract<55:48>(v5874)
  t393 = extract<47:40>(v5874)
  t394 = extract<39:32>(v5874)
  t395 = extract<31:24>(v5874)
  t396 = extract<23:16>(v5874)
  t397 = extract<15:8>(v5874)
  t398 = extract<63:56>(v5906)
  t399 = extract<55:48>(v5906)
  t400 = extract<47:40>(v5906)
  t401 = extract<39:32>(v5906)
  t402 = extract<31:24>(v5906)
  t403 = extract<23:16>(v5906)
  t404 = extract<15:8>(v5906)
  t405 = extract<63:56>(v6318)
  t406 = extract<55:48>(v6318)
  t407 = extract<47:40>(v6318)
  t408 = extract<39:32>(v6318)
  t409 = extract<31:24>(v6318)
  t410 = extract<23:16>(v6318)
  t411 = extract<15:8>(v6318)
  t412 = extract<63:56>(v6331)
  t413 = extract<55:48>(v6331)
  t414 = extract<47:40>(v6331)
  t415 = extract<39:32>(v6331)
  t416 = extract<31:24>(v6331)
  t417 = extract<23:16>(v6331)
  t418 = extract<15:8>(v6331)
  t419 = extract<63:56>(v6641)
  t420 = extract<55:48>(v6641)
  t421 = extract<47:40>(v6641)
  t422 = extract<39:32>(v6641)
  t423 = extract<31:24>(v6641)
  t424 = extract<23:16>(v6641)
  t425 = extract<15:8>(v6641)
  t426 = extract<63:56>(v6790)
  t427 = extract<55:48>(v6790)
  t428 = extract<47:40>(v6790)
  t429 = extract<39:32>(v6790)
  t430 = extract<31:24>(v6790)
  t431 = extract<23:16>(v6790)
  t432 = extract<15:8>(v6790)
  t433 = extract<31:0>(v6811)
  t434 = extract<31:0>(v6316)
  t435 = (v6821 - v6813)
  t436 = (v6837 & 0x3ffffff)
  t437 = (v6821 & 0x3ffffff)
  t438 = (v6826 & 0x3ffffff)
  t439 = extract<63:56>(v6316)
  t440 = extract<55:48>(v6316)
  t441 = extract<47:40>(v6316)
  t442 = extract<39:32>(v6316)
  t443 = extract<31:24>(v6316)
  t444 = extract<23:16>(v6316)
  t445 = extract<15:8>(v6316)
  t446 = extract<31:0>(v6877)
  t447 = (v6884 & 0x3ffffff)
  t448 = (v6840 - v6848)
  t449 = (v6856 - v6848)
  t450 = (v6904 + extract<31:0>(v6930))
  t451 = (v6949 - v6907)
  t452 = (v6960 - extract<31:0>(v6947))
  t453 = (v6949 & 0x3ffffff)
  t454 = (v6969 & 0x3ffffff)
  t455 = extract<31:0>(v7019)
  t456 = (v6887 - v6996)
  t457 = extract<31:0>(v6930)
  t458 = (v7053 & 0x3ffffff)
  t459 = (extract<31:0>(v7076) & extract<31:0>(v6930))
  t460 = (v7078 | extract<31:0>(v7051))
  t461 = (v7004 - v6996)
  t462 = (v6907 + extract<31:0>(v6947))
  t463 = -(v7117)
  t464 = (v7126 & 0x3ffffff)
  t465 = (extract<31:0>(v7149) & extract<31:0>(v6947))
  t466 = (v7151 | extract<31:0>(v7109))
  t467 = (v7159 + v7028)
  t468 = (v7176 + v7086)
  t469 = (v7185 - v7167)
  t470 = extract<63:56>(v7580)
  t471 = extract<55:48>(v7580)
  t472 = extract<47:40>(v7580)
  t473 = extract<39:32>(v7580)
  t474 = extract<31:24>(v7580)
  t475 = extract<23:16>(v7580)
  t476 = extract<15:8>(v7580)
  t477 = extract<63:56>(v7593)
  t478 = extract<55:48>(v7593)
  t479 = extract<47:40>(v7593)
  t480 = extract<39:32>(v7593)
  t481 = extract<31:24>(v7593)
  t482 = extract<23:16>(v7593)
  t483 = extract<15:8>(v7593)
  t484 = extract<63:56>(v7606)
  t485 = extract<55:48>(v7606)
  t486 = extract<47:40>(v7606)
  t487 = extract<39:32>(v7606)
  t488 = extract<31:24>(v7606)
  t489 = extract<23:16>(v7606)
  t490 = extract<15:8>(v7606)
  t491 = extract<63:56>(v7387)
  t492 = extract<55:48>(v7387)
  t493 = extract<47:40>(v7387)
  t494 = extract<39:32>(v7387)
  t495 = extract<31:24>(v7387)
  t496 = extract<23:16>(v7387)
  t497 = extract<15:8>(v7387)
  t498 = extract<63:56>(v7395)
  t499 = extract<55:48>(v7395)
  t500 = extract<47:40>(v7395)
  t501 = extract<39:32>(v7395)
  t502 = extract<31:24>(v7395)
  t503 = extract<23:16>(v7395)
  t504 = extract<15:8>(v7395)
  t505 = extract<63:56>(v7800)
  t506 = extract<55:48>(v7800)
  t507 = extract<47:40>(v7800)
  t508 = extract<39:32>(v7800)
  t509 = extract<31:24>(v7800)
  t510 = extract<23:16>(v7800)
  t511 = extract<15:8>(v7800)
  t512 = extract<63:56>(v8009)
  t513 = extract<55:48>(v8009)
  t514 = extract<47:40>(v8009)
  t515 = extract<39:32>(v8009)
  t516 = extract<31:24>(v8009)
  t517 = extract<23:16>(v8009)
  t518 = extract<15:8>(v8009)
  t519 = extract<63:56>(v8060)
  t520 = extract<55:48>(v8060)
  t521 = extract<47:40>(v8060)
  t522 = extract<39:32>(v8060)
  t523 = extract<31:24>(v8060)
  t524 = extract<23:16>(v8060)
  t525 = extract<15:8>(v8060)
  t526 = extract<63:56>(v8083)
  t527 = extract<55:48>(v8083)
  t528 = extract<47:40>(v8083)
  t529 = extract<39:32>(v8083)
  t530 = extract<31:24>(v8083)
  t531 = extract<23:16>(v8083)
  t532 = extract<15:8>(v8083)
  t533 = extract<63:56>(v8269)
  t534 = extract<55:48>(v8269)
  t535 = extract<47:40>(v8269)
  t536 = extract<39:32>(v8269)
  t537 = extract<31:24>(v8269)
  t538 = extract<23:16>(v8269)
  t539 = extract<15:8>(v8269)
  t540 = extract<63:56>(v8350)
  t541 = extract<55:48>(v8350)
  t542 = extract<47:40>(v8350)
  t543 = extract<39:32>(v8350)
  t544 = extract<31:24>(v8350)
  t545 = extract<23:16>(v8350)
  t546 = extract<15:8>(v8350)
  t547 = extract<63:56>(v8624)
  t548 = extract<55:48>(v8624)
  t549 = extract<47:40>(v8624)
  t550 = extract<39:32>(v8624)
  t551 = extract<31:24>(v8624)
  t552 = extract<23:16>(v8624)
  t553 = extract<15:8>(v8624)
  t554 = extract<63:56>(v8632)
  t555 = extract<55:48>(v8632)
  t556 = extract<47:40>(v8632)
  t557 = extract<39:32>(v8632)
  t558 = extract<31:24>(v8632)
  t559 = extract<23:16>(v8632)
  t560 = extract<15:8>(v8632)
  t561 = extract<63:56>(v8664)
  t562 = extract<55:48>(v8664)
  t563 = extract<47:40>(v8664)
  t564 = extract<39:32>(v8664)
  t565 = extract<31:24>(v8664)
  t566 = extract<23:16>(v8664)
  t567 = extract<15:8>(v8664)
  t568 = extract<63:56>(v8662)
  t569 = extract<55:48>(v8662)
  t570 = extract<47:40>(v8662)
  t571 = extract<39:32>(v8662)
  t572 = extract<31:24>(v8662)
  t573 = extract<23:16>(v8662)
  t574 = extract<15:8>(v8662)
  t575 = extract<63:56>(v8810)
  t576 = extract<55:48>(v8810)
  t577 = extract<47:40>(v8810)
  t578 = extract<39:32>(v8810)
  t579 = extract<31:24>(v8810)
  t580 = extract<23:16>(v8810)
  t581 = extract<15:8>(v8810)
  t582 = extract<7:0>(v8858)
  t583 = (0x2 * extract<7:0>(v8858))
  t584 = (0x3 * extract<7:0>(v8858))
  t585 = (0x4 * extract<7:0>(v8858))
  t586 = (0x5 * extract<7:0>(v8858))
  t587 = (0x6 * extract<7:0>(v8858))
  t588 = (0x7 * extract<7:0>(v8858))
  t589 = (0x8 * extract<7:0>(v8858))
  t590 = (0x9 * extract<7:0>(v8858))
  t591 = (0xa * extract<7:0>(v8858))
  t592 = (0xb * extract<7:0>(v8858))
  t593 = (0xc * extract<7:0>(v8858))
  t594 = (0xd * extract<7:0>(v8858))
  t595 = (0xe * extract<7:0>(v8858))
  t596 = (0xf * extract<7:0>(v8858))
  t597 = (0x10 * extract<7:0>(v8858))
  t598 = (0x11 * extract<7:0>(v8858))
  t599 = (0x12 * extract<7:0>(v8858))
  t600 = (0x13 * extract<7:0>(v8858))
  t601 = (0x14 * extract<7:0>(v8858))
  t602 = (0x15 * extract<7:0>(v8858))
  t603 = (0x16 * extract<7:0>(v8858))
  t604 = (0x17 * extract<7:0>(v8858))
  t605 = (0x18 * extract<7:0>(v8858))
  t606 = (0x19 * extract<7:0>(v8858))
  t607 = (0x1a * extract<7:0>(v8858))
  t608 = (0x1b * extract<7:0>(v8858))
  t609 = (0x1c * extract<7:0>(v8858))
  t610 = (0x1d * extract<7:0>(v8858))
  t611 = (0x1e * extract<7:0>(v8858))
  t612 = (0x1f * extract<7:0>(v8858))
  t613 = (0x20 * extract<7:0>(v8858))
  t614 = (0x21 * extract<7:0>(v8858))
  t615 = (0x22 * extract<7:0>(v8858))
  t616 = (0x23 * extract<7:0>(v8858))
  t617 = (0x24 * extract<7:0>(v8858))
  t618 = (0x25 * extract<7:0>(v8858))
  t619 = (0x26 * extract<7:0>(v8858))
  t620 = (0x27 * extract<7:0>(v8858))
  t621 = (0x28 * extract<7:0>(v8858))
  t622 = (0x29 * extract<7:0>(v8858))
  t623 = (0x2a * extract<7:0>(v8858))
  t624 = (0x2b * extract<7:0>(v8858))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14276d15d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141765b26: mov rbp, rsp
    rbp = v2770;

    // 0x141765b30: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141765b38: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x141765b54: mov rax, rcx
    rax = v2805;

    // 0x141765b5a: mov rdx, rax
    rdx = v2809;

    // 0x141765b81: mov rbx, r9
    rbx = v2854;

    // 0x141765b84: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x141765ba0: mov r14, r10
    r14 = v2877;

    // 0x141765bbe: mov rdx, r10
    rdx = v2898;

    // 0x141765bc1: or rdx, rbx
    rdx = v2911;

    // 0x141765bc8: imul rsi, rdx
    rsi = v2829;

    // 0x141765bfa: imul rsi, rdx
    rsi = v2992;

    // 0x141765c51: add rsi, rax
    rsi = v3033;

    // 0x141765c7f: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141765c84: add rcx, rdi
    rcx = t1;

    // 0x141765c8b: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141765c93: add rcx, rdi
    rcx = t2;

    // 0x141765cb3: mov rdi, rdx
    rdi = v3239;

    // 0x141765cca: sub rcx, rax
    rcx = v3263;

    // 0x141765cdd: add rsi, rax
    rsi = v3289;

    // 0x141765ce4: add rsi, rdx
    rsi = v3297;

    // 0x141765d1c: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x141765d31: mov r12, r13
    r12 = v3375;

    // 0x141765d4d: mov r15, r10
    r15 = v3439;

    // 0x141765d5f: add r15, rax
    r15 = v3452;

    // 0x141765d69: mov r9, rcx
    r9 = v3475;

    // 0x141765d70: add r9, r15
    r9 = v3467;

    // 0x141765db1: mov r11, rdi
    r11 = v3505;

    // 0x141765e09: mov rax, qword ptr [rbp - 0x70]
    rax = v3375;

    // 0x141765e23: mov rcx, rdi
    rcx = v3505;

    // 0x141765e99: add rsi, qword ptr [rbp - 0x18]
    rsi = v3976;

    // 0x141765eba: mov r12, qword ptr [rbp - 0x10]
    r12 = v3239;

    // 0x141765ec2: add rax, rcx
    rax = v4012;

    // 0x141765ecc: mov r14, qword ptr [rbp - 0x38]
    r14 = v2673;

    // 0x141765ed0: mov rsi, qword ptr [r14 + 0x158]
    rsi = v2059;

    // 0x141765ee1: mov rdx, rsi
    rdx = v4047;

    // 0x141765ee4: xor rdx, rax
    rdx = t3;

    // 0x141765ee7: imul rdx, rax
    rdx = t4;

    // 0x141765eeb: mov rcx, rdx
    rcx = v4060;

    // 0x141765eee: shr rcx, 0x3c
    rcx = t5;

    // 0x141765ef2: mov r8, rdx
    r8 = v4060;

    // 0x141765ef5: shr r8, 0x20
    r8 = t6;

    // 0x141765ef9: shr r8, cl
    r8 = t7;

    // 0x141765f06: mov r9, rsi
    r9 = v4047;

    // 0x141765f09: xor r9, rdi
    r9 = t8;

    // 0x141765f0c: imul r9, rdi
    r9 = t9;

    // 0x141765f10: mov rcx, r9
    rcx = v4100;

    // 0x141765f13: shr rcx, 0x3c
    rcx = t10;

    // 0x141765f17: mov r10, r9
    r10 = v4100;

    // 0x141765f1a: shr r10, 0x20
    r10 = t11;

    // 0x141765f1e: shr r10, cl
    r10 = t12;

    // 0x141765f21: xor r8, rdx
    r8 = t13;

    // 0x141765f24: imul r8, rax
    r8 = t14;

    // 0x141765f28: xor r10, r9
    r10 = t15;

    // 0x141765f2b: imul r10, rdi
    r10 = t16;

    // 0x141765f2f: xor r10, r8
    r10 = t17;

    // 0x141765f3c: add rdi, r10
    rdi = t18;

    // 0x141765f49: mov rdx, rsi
    rdx = v4047;

    // 0x141765f4c: xor rdx, rax
    rdx = t19;

    // 0x141765f4f: imul rdx, rax
    rdx = t20;

    // 0x141765f53: mov rcx, rdx
    rcx = v4179;

    // 0x141765f56: shr rcx, 0x3c
    rcx = t21;

    // 0x141765f5a: mov r9, rdx
    r9 = v4179;

    // 0x141765f5d: shr r9, 0x20
    r9 = t22;

    // 0x141765f61: shr r9, cl
    r9 = t23;

    // 0x141765f64: xor r9, rdx
    r9 = t24;

    // 0x141765f67: imul r9, rax
    r9 = t25;

    // 0x141765f6b: xor r9, r8
    r9 = t26;

    // 0x141765f78: xor rdx, r9
    rdx = t27;

    // 0x141765f85: mov r9, rsi
    r9 = v4047;

    // 0x141765f88: xor r9, rax
    r9 = t28;

    // 0x141765f8b: imul r9, rax
    r9 = t29;

    // 0x141765f8f: mov rcx, r9
    rcx = v4246;

    // 0x141765f92: shr rcx, 0x3c
    rcx = t30;

    // 0x141765f96: mov r10, r9
    r10 = v4246;

    // 0x141765f99: shr r10, 0x20
    r10 = t31;

    // 0x141765f9d: shr r10, cl
    r10 = t32;

    // 0x141765fa0: xor r10, r9
    r10 = t33;

    // 0x141765fa3: imul r10, rax
    r10 = t34;

    // 0x141765fa7: xor r10, r8
    r10 = t35;

    // 0x141765fb4: xor rcx, r10
    rcx = t36;

    // 0x141765fb9: or rcx, rdx
    rcx = t37;

    // 0x141765fbc: sete al
    rax = t38;

    // 0x141765fc9: mov r9, rsi
    r9 = v4047;

    // 0x141765fcc: xor r9, rdx
    r9 = t39;

    // 0x141765fcf: imul r9, rdx
    r9 = t40;

    // 0x141765fd3: mov rcx, r9
    rcx = v4329;

    // 0x141765fd6: shr rcx, 0x3c
    rcx = t41;

    // 0x141765fda: mov r10, r9
    r10 = v4329;

    // 0x141765fdd: shr r10, 0x20
    r10 = t42;

    // 0x141765fe1: shr r10, cl
    r10 = t43;

    // 0x141765fe4: xor r10, r9
    r10 = t44;

    // 0x141765fe7: imul r10, rdx
    r10 = t45;

    // 0x141765feb: xor r10, r8
    r10 = t46;

    // 0x141766000: sete cl
    rcx = t47;

    // 0x141766003: and ecx, eax
    rcx = t48;

    // 0x141766005: mov rbx, rcx
    rbx = v4391;

    // 0x141766019: mov r8, rsi
    r8 = v4047;

    // 0x14176601c: xor r8, rdx
    r8 = t49;

    // 0x14176601f: imul r8, rdx
    r8 = t50;

    // 0x141766023: mov rcx, r8
    rcx = v4422;

    // 0x141766026: shr rcx, 0x3c
    rcx = t51;

    // 0x14176602a: mov rax, r8
    rax = v4422;

    // 0x14176602d: shr rax, 0x20
    rax = t52;

    // 0x141766031: shr rax, cl
    rax = t53;

    // 0x14176603e: mov r11, rsi
    r11 = v4047;

    // 0x141766041: xor r11, r10
    r11 = t54;

    // 0x141766044: imul r11, r10
    r11 = t55;

    // 0x141766048: mov rcx, r11
    rcx = v4462;

    // 0x14176604b: shr rcx, 0x3c
    rcx = t56;

    // 0x14176604f: mov r9, r11
    r9 = v4462;

    // 0x141766052: shr r9, 0x20
    r9 = t57;

    // 0x141766056: shr r9, cl
    r9 = t58;

    // 0x141766059: xor rax, r8
    rax = t59;

    // 0x14176605c: imul rax, rdx
    rax = t60;

    // 0x141766060: xor r9, r11
    r9 = t61;

    // 0x141766063: imul r9, r10
    r9 = t62;

    // 0x141766067: imul rdi, rbx
    rdi = t63;

    // 0x14176606b: mov r13, qword ptr [rbp - 0x68]
    r13 = v2794;

    // 0x141766072: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2879;

    // 0x141766086: sub r8, rdi
    r8 = t64;

    // 0x14176608d: xor rax, r9
    rax = t65;

    // 0x14176609c: xor rdx, rax
    rdx = t66;

    // 0x14176609f: setne cl
    rcx = t67;

    // 0x1417660b3: mov r10, rsi
    r10 = v4047;

    // 0x1417660b6: xor r10, rax
    r10 = t68;

    // 0x1417660b9: imul r10, rax
    r10 = t69;

    // 0x1417660bd: mov rcx, r10
    rcx = v4602;

    // 0x1417660c0: shr rcx, 0x3c
    rcx = t70;

    // 0x1417660c4: mov r11, r10
    r11 = v4602;

    // 0x1417660c7: shr r11, 0x20
    r11 = t71;

    // 0x1417660cb: shr r11, cl
    r11 = t72;

    // 0x1417660ce: xor r11, r10
    r11 = t73;

    // 0x1417660d1: imul r11, rax
    r11 = t74;

    // 0x1417660d5: xor r11, r9
    r11 = t75;

    // 0x1417660e4: xor rax, r11
    rax = t76;

    // 0x1417660e7: setne cl
    rcx = t77;

    // 0x1417660f1: or rax, rdx
    rax = t78;

    // 0x1417660f4: sete al
    rax = t79;

    // 0x141766101: mov r10, rsi
    r10 = v4047;

    // 0x141766104: xor r10, rdx
    r10 = t80;

    // 0x141766107: imul r10, rdx
    r10 = t81;

    // 0x14176610b: mov rcx, r10
    rcx = v4698;

    // 0x14176610e: shr rcx, 0x3c
    rcx = t82;

    // 0x141766112: mov r11, r10
    r11 = v4698;

    // 0x141766115: shr r11, 0x20
    r11 = t83;

    // 0x141766119: shr r11, cl
    r11 = t84;

    // 0x14176611c: xor r11, r10
    r11 = t85;

    // 0x14176611f: imul r11, rdx
    r11 = t86;

    // 0x141766125: xor r11, r9
    r11 = t87;

    // 0x141766139: setne dl
    rdx = t88;

    // 0x141766143: sete cl
    rcx = t89;

    // 0x141766146: mov r10, rcx
    r10 = v4789;

    // 0x141766153: xor rsi, rax
    rsi = t90;

    // 0x141766156: imul rsi, rax
    rsi = t91;

    // 0x14176615a: mov rcx, rsi
    rcx = v4802;

    // 0x14176615d: shr rcx, 0x3c
    rcx = t92;

    // 0x141766161: mov rdx, rsi
    rdx = v4802;

    // 0x141766164: shr rdx, 0x20
    rdx = t93;

    // 0x141766168: shr rdx, cl
    rdx = t94;

    // 0x141766175: xor rdx, rsi
    rdx = t95;

    // 0x141766178: imul rdx, rax
    rdx = t96;

    // 0x14176617c: xor rdx, r9
    rdx = t97;

    // 0x141766186: add r8, rdi
    r8 = v4513;

    // 0x141766189: mov rax, rdx
    rax = v4862;

    // 0x14176618c: sub rax, r8
    rax = t98;

    // 0x141766199: add r15, rax
    r15 = t99;

    // 0x1417661a0: mov rdx, r14
    rdx = v4045;

    // 0x1417661a3: mov rcx, qword ptr [r14 + 0x50]
    rcx = v2054;

    // 0x1417661b1: mov rdi, rcx
    rdi = v4914;

    // 0x1417661b4: mov r9, rcx
    r9 = v4914;

    // 0x1417661b7: xor rdi, rax
    rdi = t100;

    // 0x1417661ba: imul rdi, rax
    rdi = t101;

    // 0x1417661be: mov rcx, rdi
    rcx = v4929;

    // 0x1417661c1: shr rcx, 0x3c
    rcx = t102;

    // 0x1417661c5: mov rsi, rdi
    rsi = v4929;

    // 0x1417661c8: shr rsi, 0x20
    rsi = t103;

    // 0x1417661cc: shr rsi, cl
    rsi = t104;

    // 0x1417661cf: add r15, r8
    r15 = v4880;

    // 0x1417661d2: xor rsi, rdi
    rsi = t105;

    // 0x1417661d5: imul rsi, rax
    rsi = t106;

    // 0x1417661e3: mov r8, r9
    r8 = v4920;

    // 0x1417661e6: mov r10, r9
    r10 = v4920;

    // 0x1417661e9: xor r8, rax
    r8 = t107;

    // 0x1417661ec: imul r8, rax
    r8 = t108;

    // 0x1417661f0: mov rcx, r8
    rcx = v4990;

    // 0x1417661f3: shr rcx, 0x3c
    rcx = t109;

    // 0x1417661f7: mov rdi, r8
    rdi = v4990;

    // 0x1417661fa: shr rdi, 0x20
    rdi = t110;

    // 0x1417661fe: shr rdi, cl
    rdi = t111;

    // 0x141766201: xor rdi, r8
    rdi = t112;

    // 0x141766204: imul rdi, rax
    rdi = t113;

    // 0x141766208: xor rsi, rdi
    rsi = t114;

    // 0x141766215: xor rax, rsi
    rax = t115;

    // 0x141766222: xor r9, r8
    r9 = t116;

    // 0x141766225: imul r9, r8
    r9 = t117;

    // 0x141766229: mov rcx, r9
    rcx = v5055;

    // 0x14176622c: shr rcx, 0x3c
    rcx = t118;

    // 0x141766230: mov rsi, r9
    rsi = v5055;

    // 0x141766233: shr rsi, 0x20
    rsi = t119;

    // 0x141766237: shr rsi, cl
    rsi = t120;

    // 0x14176623a: xor rsi, r9
    rsi = t121;

    // 0x14176623d: imul rsi, r8
    rsi = t122;

    // 0x141766241: xor rsi, rdi
    rsi = t123;

    // 0x14176624e: mov r9, r10
    r9 = v4981;

    // 0x141766251: mov r11, r10
    r11 = v4981;

    // 0x141766258: xor r9, r8
    r9 = t124;

    // 0x14176625b: imul r9, r8
    r9 = t125;

    // 0x14176625f: mov rcx, r9
    rcx = v5126;

    // 0x141766262: shr rcx, 0x3c
    rcx = t126;

    // 0x141766266: mov r10, r9
    r10 = v5126;

    // 0x141766269: shr r10, 0x20
    r10 = t127;

    // 0x14176626d: shr r10, cl
    r10 = t128;

    // 0x14176627a: xor rcx, rsi
    rcx = t129;

    // 0x14176627d: or rcx, rax
    rcx = t130;

    // 0x141766280: xor r10, r9
    r10 = t131;

    // 0x141766283: imul r10, r8
    r10 = t132;

    // 0x141766287: xor r10, rdi
    r10 = t133;

    // 0x141766294: xor rax, r10
    rax = t134;

    // 0x141766297: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2856;

    // 0x1417662aa: sub r14, r15
    r14 = t135;

    // 0x1417662bc: or rax, rcx
    rax = t136;

    // 0x1417662bf: sete r8b
    r8 = t137;

    // 0x1417662c3: mov r10, r8
    r10 = v5250;

    // 0x1417662d0: mov r9, r11
    r9 = v5106;

    // 0x1417662d3: xor r9, rax
    r9 = t138;

    // 0x1417662d6: imul r9, rax
    r9 = t139;

    // 0x1417662da: mov rcx, r9
    rcx = v5265;

    // 0x1417662dd: shr rcx, 0x3c
    rcx = t140;

    // 0x1417662e1: mov r8, r9
    r8 = v5265;

    // 0x1417662e4: shr r8, 0x20
    r8 = t141;

    // 0x1417662e8: shr r8, cl
    r8 = t142;

    // 0x1417662ee: mov rbx, r10
    rbx = v5294;

    // 0x1417662f5: xor r8, r9
    r8 = t143;

    // 0x1417662f8: imul r8, rax
    r8 = t144;

    // 0x1417662fc: xor r8, rdi
    r8 = t145;

    // 0x1417662ff: sub r8, r15
    r8 = t146;

    // 0x141766302: sub r8, r14
    r8 = v5332;

    // 0x141766313: mov r10, rsi
    r10 = v5348;

    // 0x14176631d: mov rcx, r10
    rcx = v5361;

    // 0x141766324: mov rdi, r10
    rdi = v5361;

    // 0x141766338: add rdx, r8
    rdx = t147;

    // 0x14176634c: mov r10, rsi
    r10 = v5348;

    // 0x141766356: mov rcx, r10
    rcx = v5422;

    // 0x14176635d: mov r8, r10
    r8 = v5422;

    // 0x14176637b: mov r10, rsi
    r10 = v5348;

    // 0x141766385: mov rcx, r10
    rcx = v5480;

    // 0x14176638c: mov r11, r10
    r11 = v5480;

    // 0x141766393: shr r11, cl
    r11 = v5495;

    // 0x1417663c7: mov r9, rsi
    r9 = v5348;

    // 0x1417663d5: mov rcx, r9
    rcx = v5574;

    // 0x1417663dc: mov r11, r9
    r11 = v5574;

    // 0x141766401: mov rax, r12
    rax = v4020;

    // 0x14176640d: add r8, r15
    r8 = v4958;

    // 0x14176641a: sub r9, r8
    r9 = t148;

    // 0x141766433: mov r12, r11
    r12 = v5696;

    // 0x141766447: mov rcx, rsi
    rcx = v5709;

    // 0x14176644e: mov rbx, rsi
    rbx = v5709;

    // 0x141766470: mov rcx, rbx
    rcx = v5767;

    // 0x141766473: sub rcx, r15
    rcx = t149;

    // 0x141766476: sub rcx, r14
    rcx = v5787;

    // 0x141766479: sub rcx, rdx
    rcx = v5795;

    // 0x14176647c: sub rcx, r9
    rcx = v5803;

    // 0x141766489: add rax, rcx
    rax = t150;

    // 0x14176648c: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2673;

    // 0x141766490: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x14176649a: add r8, rcx
    r8 = t151;

    // 0x14176649d: add r8, r9
    r8 = v5844;

    // 0x1417664aa: add rcx, r8
    rcx = t152;

    // 0x1417664b1: add rcx, rax
    rcx = v5862;

    // 0x1417664c5: mov r12, qword ptr [rbp - 0x70]
    r12 = v3375;

    // 0x1417664c9: mov rcx, r12
    rcx = v5895;

    // 0x1417664cf: mov rsi, qword ptr [rdx + 0x100]
    rsi = v2055;

    // 0x1417664d6: and rax, rsi
    rax = t153;

    // 0x1417664dd: mov rcx, rsi
    rcx = v5906;

    // 0x1417664e7: shr rcx, 0x24
    rcx = t154;

    // 0x1417664fe: add r12, rax
    r12 = v5915;

    // 0x141766534: mov rax, r12
    rax = v5969;

    // 0x14176653b: mov r8, rax
    r8 = v6062;

    // 0x141766545: mov rax, r12
    rax = v5969;

    // 0x14176659b: mov rsi, r12
    rsi = v5969;

    // 0x1417665a2: mov r8, r12
    r8 = v5969;

    // 0x1417665d8: mov rax, qword ptr [rbp - 0x38]
    rax = v2673;

    // 0x1417665dc: mov r9, qword ptr [rax + 8]
    r9 = v2048;

    // 0x1417665e0: mov rbx, qword ptr [rax + 0x88]
    rbx = v2058;

    // 0x1417665e7: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x1417665f5: mov rdx, qword ptr [rax + 0x170]
    rdx = v2049;

    // 0x14176660d: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2954;

    // 0x141766646: mov rcx, r9
    rcx = v6314;

    // 0x141766649: sub rcx, r14
    rcx = t155;

    // 0x141766653: mov rax, rcx
    rax = v6426;

    // 0x141766656: mov r9, rcx
    r9 = v6426;

    // 0x141766659: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4391;

    // 0x141766660: imul rax, rsi
    rax = t156;

    // 0x14176666d: mov rdx, r15
    rdx = v6348;

    // 0x141766673: lea rcx, [rax + r14]
    rcx = t157;

    // 0x141766677: sub rdx, rcx
    rdx = t158;

    // 0x14176667a: mov r11, qword ptr [rbp - 0x30]
    r11 = v4523;

    // 0x141766682: add rax, rdx
    rax = v6451;

    // 0x141766685: sub r9, rax
    r9 = t159;

    // 0x141766688: mov rax, qword ptr [rbp - 0x80]
    rax = v5348;

    // 0x14176668c: sub rax, rcx
    rax = t160;

    // 0x14176668f: add rcx, rdx
    rcx = v6481;

    // 0x141766692: sub rax, rdx
    rax = v6515;

    // 0x141766695: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5294;

    // 0x141766699: or rdx, qword ptr [rbp - 0x28]
    rdx = v5219;

    // 0x14176669d: mov r8, rdx
    r8 = v6541;

    // 0x1417666a0: mov r10, rdx
    r10 = v6541;

    // 0x1417666aa: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4833;

    // 0x1417666ae: or r8, rdi
    r8 = v6563;

    // 0x1417666b5: mov rdx, r9
    rdx = v6505;

    // 0x1417666bc: add rcx, rdx
    rcx = v6523;

    // 0x1417666bf: sub rax, rdx
    rax = v6531;

    // 0x1417666c2: sub r9, rdx
    r9 = v6505;

    // 0x1417666c5: mov rdx, qword ptr [rbp - 8]
    rdx = v5665;

    // 0x1417666cd: add rcx, rax
    rcx = v6589;

    // 0x1417666d0: sub r9, rax
    r9 = v6605;

    // 0x1417666d3: mov r8, qword ptr [rbp - 0x10]
    r8 = v5738;

    // 0x1417666db: add r9, rcx
    r9 = v6619;

    // 0x1417666e5: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3157;

    // 0x1417666e9: add rcx, qword ptr [rbp - 0x40]
    rcx = t161;

    // 0x1417666ff: mov rax, qword ptr [rbp - 0x58]
    rax = v3178;

    // 0x141766703: imul rsi, rax
    rsi = t162;

    // 0x141766707: sub rcx, rsi
    rcx = t163;

    // 0x14176670e: sub rax, rsi
    rax = t164;

    // 0x141766711: sub rax, rcx
    rax = v6709;

    // 0x141766714: add rsi, r9
    rsi = t165;

    // 0x141766717: add rsi, rcx
    rsi = v6725;

    // 0x14176671a: mov rcx, rdx
    rcx = v6613;

    // 0x14176671d: or rcx, r8
    rcx = v6635;

    // 0x141766720: or rcx, r10
    rcx = v6550;

    // 0x141766727: or rcx, rdi
    rcx = v6563;

    // 0x141766732: add rsi, rax
    rsi = v6733;

    // 0x14176673c: mov r11, rbx
    r11 = v6316;

    // 0x14176673f: or eax, r11d
    rax = t166;

    // 0x141766742: lea r9d, [r15 + rbx]
    r9 = t167;

    // 0x141766746: mov edx, r9d
    rdx = t167;

    // 0x141766749: sub r9d, eax
    r9 = t168;

    // 0x141766751: mov edi, r11d
    rdi = t169;

    // 0x141766754: and edi, esi
    rdi = t170;

    // 0x141766756: and edx, esi
    rdx = t171;

    // 0x141766758: and r9d, esi
    r9 = t172;

    // 0x14176675b: mov rax, rbx
    rax = v6316;

    // 0x141766765: shr rax, 0x1a
    rax = t173;

    // 0x141766769: mov r14d, eax
    r14 = t174;

    // 0x14176676c: and r14d, esi
    r14 = t175;

    // 0x14176676f: mov r8, r15
    r8 = v6348;

    // 0x141766776: lea r10d, [r8 + rax]
    r10 = t176;

    // 0x14176677a: or eax, r8d
    rax = t177;

    // 0x141766781: seta sil
    rsi = t178;

    // 0x14176678a: seta bl
    rbx = t179;

    // 0x14176678d: add r10d, esi
    r10 = t180;

    // 0x141766790: mov edx, r10d
    rdx = t180;

    // 0x141766793: sub r10d, eax
    r10 = t181;

    // 0x141766796: sub r10d, ebx
    r10 = t182;

    // 0x141766799: mov edi, r10d
    rdi = t182;

    // 0x14176679c: shl r10, 0x1a
    r10 = t183;

    // 0x1417667a0: or r9, r10
    r9 = t184;

    // 0x1417667a8: and edx, ecx
    rdx = t185;

    // 0x1417667aa: and edi, ecx
    rdi = t186;

    // 0x1417667b0: shr r11, 0x34
    r11 = t187;

    // 0x1417667b7: or r10d, r11d
    r10 = t188;

    // 0x1417667bf: seta cl
    rcx = t189;

    // 0x1417667c2: add r8d, esi
    r8 = t190;

    // 0x1417667cf: sete r14b
    r14 = t191;

    // 0x1417667d3: and r14d, esi
    r14 = t192;

    // 0x1417667d6: or r14d, ecx
    r14 = t193;

    // 0x1417667dd: seta cl
    rcx = t194;

    // 0x1417667ea: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3012;

    // 0x1417667f5: add eax, ebx
    rax = t195;

    // 0x1417667f7: neg eax
    rax = t196;

    // 0x141766800: sete dl
    rdx = t197;

    // 0x141766803: and edx, ebx
    rdx = t198;

    // 0x141766805: or edx, ecx
    rdx = t199;

    // 0x141766807: add edx, r10d
    rdx = t200;

    // 0x14176680a: add r15d, r11d
    r15 = t201;

    // 0x14176680d: add r15d, r14d
    r15 = t202;

    // 0x141766810: sub r15d, edx
    r15 = t203;

    // 0x14176681d: and rax, r9
    rax = t204;

    // 0x141766820: shl r15, 0x34
    r15 = t205;

    // 0x141766824: or rax, r15
    rax = t206;

    // 0x141766827: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2794;

    // 0x14176682d: mov rdx, qword ptr [rbp - 0x150]
    rdx = v2898;

    // 0x141766834: or rdx, qword ptr [rbp - 0x28]
    rdx = v7230;

    // 0x14176683e: or rdx, qword ptr [rbp - 8]
    rdx = v7232;

    // 0x141766842: or rdx, qword ptr [rbp - 0x10]
    rdx = v7248;

    // 0x141766846: or rdx, qword ptr [rbp - 0x20]
    rdx = v7255;

    // 0x14176684a: or rcx, qword ptr [rbp - 0x18]
    rcx = v4833;

    // 0x14176684e: or rcx, rdx
    rcx = v7262;

    // 0x141766851: mov r15, qword ptr [rbp - 0xa8]
    r15 = v6316;

    // 0x141766858: sub r15, rax
    r15 = t207;

    // 0x14176685b: imul r15, rcx
    r15 = v7285;

    // 0x14176685f: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4776;

    // 0x141766866: or rsi, qword ptr [rbp - 0x120]
    rsi = t208;

    // 0x14176686d: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4665;

    // 0x141766874: or rcx, rsi
    rcx = t209;

    // 0x141766877: or rcx, rdx
    rcx = t210;

    // 0x14176687a: mov rdx, rcx
    rdx = v7315;

    // 0x141766887: imul rcx, rdx
    rcx = t211;

    // 0x141766895: add rdx, rcx
    rdx = t212;

    // 0x141766898: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v6005;

    // 0x1417668ba: add r15, rax
    r15 = t213;

    // 0x1417668bd: imul rdx, qword ptr [rbp - 0x98]
    rdx = t214;

    // 0x1417668ef: mov r10, qword ptr [rbp - 0x148]
    r10 = v3309;

    // 0x1417668f6: mov rbx, qword ptr [rbp - 0x130]
    rbx = v4026;

    // 0x141766907: mov r10, r9
    r10 = v7470;

    // 0x14176690e: or rcx, r10
    rcx = v7408;

    // 0x141766911: mov r14, qword ptr [rbp - 0xd0]
    r14 = v6062;

    // 0x141766923: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v6084;

    // 0x14176693a: mov r11, rbx
    r11 = v7513;

    // 0x141766959: mov r12, qword ptr [rbp - 0x38]
    r12 = v2673;

    // 0x14176695d: mov r9, qword ptr [rbp - 0x88]
    r9 = v5874;

    // 0x141766968: mov r9, qword ptr [rbp - 0xb0]
    r9 = v6641;

    // 0x141766974: mov r9, qword ptr [rbp - 0x40]
    r9 = v6790;

    // 0x14176698d: seta dl
    rdx = t215;

    // 0x1417669be: or rcx, rdx
    rcx = v7701;

    // 0x1417669c1: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v6318;

    // 0x1417669c8: sub rsi, rcx
    rsi = t216;

    // 0x1417669cb: mov rdx, rsi
    rdx = v7726;

    // 0x1417669ce: mov r10, qword ptr [rbp - 0x90]
    r10 = v4391;

    // 0x1417669d5: imul rdx, r10
    rdx = t217;

    // 0x1417669d9: sub rax, rcx
    rax = t218;

    // 0x1417669dc: add rcx, rdx
    rcx = t219;

    // 0x1417669df: sub rax, rdx
    rax = t220;

    // 0x1417669e2: sub rsi, rdx
    rsi = t221;

    // 0x1417669e5: mov rbx, qword ptr [rbp - 0x30]
    rbx = v4523;

    // 0x1417669ed: add rcx, rax
    rcx = v7750;

    // 0x1417669f0: sub rsi, rax
    rsi = v7766;

    // 0x1417669f8: add rsi, rcx
    rsi = v7780;

    // 0x141766a0d: mov r11, qword ptr [rbp - 0x68]
    r11 = v2794;

    // 0x141766a1e: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3375;

    // 0x141766a36: mov rax, r10
    rax = v7736;

    // 0x141766a39: or rax, rbx
    rax = v7856;

    // 0x141766a3c: mov r9, rax
    r9 = v7858;

    // 0x141766a3f: imul r9, rdx
    r9 = t222;

    // 0x141766a43: add rcx, r9
    rcx = t223;

    // 0x141766a46: sub rdi, rcx
    rdi = t224;

    // 0x141766a49: add rsi, rdi
    rsi = v7879;

    // 0x141766a4c: mov r14, qword ptr [rbp - 0x18]
    r14 = v4833;

    // 0x141766a54: add r9, rsi
    r9 = v7867;

    // 0x141766a57: sub rdx, r9
    rdx = t225;

    // 0x141766a5a: mov r9, qword ptr [rbp - 0xb8]
    r9 = v6541;

    // 0x141766a65: sub rdi, rsi
    rdi = v7879;

    // 0x141766a68: sub rdi, r9
    rdi = v7923;

    // 0x141766a6b: add rdi, qword ptr [rbp - 0x138]
    rdi = t226;

    // 0x141766a72: add rsi, rcx
    rsi = v7871;

    // 0x141766a75: sub rdx, r9
    rdx = v7909;

    // 0x141766a78: add rsi, r9
    rsi = v7947;

    // 0x141766a7b: mov r8, qword ptr [rbp - 8]
    r8 = v5665;

    // 0x141766a83: sub rdx, rdi
    rdx = v7955;

    // 0x141766a86: add rsi, rdi
    rsi = v7963;

    // 0x141766a93: add rcx, rsi
    rcx = t227;

    // 0x141766a96: mov r15, qword ptr [rbp - 0x10]
    r15 = v5738;

    // 0x141766a9e: add rcx, rdx
    rcx = v7995;

    // 0x141766aa9: mov rcx, rax
    rcx = v7858;

    // 0x141766aac: or rcx, r14
    rcx = v8028;

    // 0x141766aaf: or rcx, qword ptr [rbp - 0x58]
    rcx = v8030;

    // 0x141766ab3: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5906;

    // 0x141766aba: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v6417;

    // 0x141766ac1: sub rdx, rdi
    rdx = t228;

    // 0x141766ac4: imul rdx, rcx
    rdx = t229;

    // 0x141766ac8: add rdx, rdi
    rdx = t230;

    // 0x141766ad3: imul rcx, qword ptr [rbp - 0x158]
    rcx = t231;

    // 0x141766adb: add rcx, qword ptr [rbp - 0x60]
    rcx = t232;

    // 0x141766ae7: mov rdi, qword ptr [rbp - 0x80]
    rdi = v5348;

    // 0x141766aeb: mov r9, qword ptr [rbp - 0xf0]
    r9 = v6331;

    // 0x141766af2: sub r9, rdi
    r9 = t233;

    // 0x141766af5: mov rcx, r10
    rcx = v7736;

    // 0x141766af8: imul rcx, r9
    rcx = t234;

    // 0x141766afc: add rdi, rcx
    rdi = t235;

    // 0x141766aff: sub r13, rdi
    r13 = t236;

    // 0x141766b06: add rcx, r13
    rcx = v8116;

    // 0x141766b09: sub r9, rcx
    r9 = t237;

    // 0x141766b19: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2858;

    // 0x141766b20: sub rdx, rdi
    rdx = t238;

    // 0x141766b23: add rdx, rcx
    rdx = t239;

    // 0x141766b26: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6565;

    // 0x141766b2e: sub rdx, r13
    rdx = v8175;

    // 0x141766b31: sub rdx, rcx
    rdx = v8189;

    // 0x141766b34: mov r10, rcx
    r10 = v8185;

    // 0x141766b41: add rcx, rdx
    rcx = t240;

    // 0x141766b44: add r13, rdi
    r13 = v8120;

    // 0x141766b47: mov rdx, r9
    rdx = v8148;

    // 0x141766b4a: sub rdx, r10
    rdx = v8225;

    // 0x141766b4d: add r13, r10
    r13 = v8217;

    // 0x141766b54: mov r11, r8
    r11 = v7971;

    // 0x141766b57: sub rdx, rcx
    rdx = v8227;

    // 0x141766b5a: add r13, rcx
    r13 = v8235;

    // 0x141766b61: add r13, rdx
    r13 = v8257;

    // 0x141766b76: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4862;

    // 0x141766b7d: sub rcx, rdx
    rcx = t241;

    // 0x141766b80: mov r9, qword ptr [rbp - 0x28]
    r9 = v5219;

    // 0x141766b88: mov r8, qword ptr [rbp - 0x100]
    r8 = v5831;

    // 0x141766b8f: add rdx, r8
    rdx = t242;

    // 0x141766b92: add rdx, rcx
    rdx = v8308;

    // 0x141766b9f: sub rcx, rdx
    rcx = t243;

    // 0x141766ba2: mov rdi, rdx
    rdi = v8316;

    // 0x141766baf: add rdx, rdi
    rdx = t244;

    // 0x141766bb6: add rdx, rcx
    rdx = v8338;

    // 0x141766be6: imul r8, rax
    r8 = t245;

    // 0x141766bfc: add rcx, r8
    rcx = t246;

    // 0x141766c03: sub r8, rcx
    r8 = v8397;

    // 0x141766c10: add rdx, r8
    rdx = t247;

    // 0x141766c21: imul rax, rsi
    rax = t248;

    // 0x141766c25: sub r8, rdx
    r8 = v8426;

    // 0x141766c28: add rsi, r8
    rsi = t249;

    // 0x141766c30: sub r8, rsi
    r8 = v8454;

    // 0x141766c3d: add rdi, r8
    rdi = t250;

    // 0x141766c44: sub r8, rdi
    r8 = v8474;

    // 0x141766c47: mov r9, r8
    r9 = v8496;

    // 0x141766c54: add r8, r9
    r8 = t251;

    // 0x141766c5b: add rax, qword ptr [rbp - 0xa0]
    rax = t252;

    // 0x141766c62: add rax, rcx
    rax = v8520;

    // 0x141766c65: add rax, rdx
    rax = v8528;

    // 0x141766c68: add rax, rsi
    rax = v8536;

    // 0x141766c6b: add rax, rdi
    rax = v8544;

    // 0x141766c6e: add rax, r8
    rax = v8552;

    // 0x141766c7b: add rcx, rax
    rcx = t253;

    // 0x141766c7e: add rcx, qword ptr [rbp - 0x88]
    rcx = t254;

    // 0x141766c8c: pop rbp
    rbp = v2057;

    // 0x14049afde: mov rsp, r12
    rsp = v7578;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7593;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7606;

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
    rsi = v7387;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7800;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8009;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8060;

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
    rbx = v8083;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8269;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000b5b3: mov rsi, r8
    rsi = v8618;

    // 0x14000b5b6: mov rax, rcx
    rax = v8612;

    // 0x14000b5b9: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000b5c3: mov r10, rdx
    r10 = v8668;

    // 0x14000b5c6: imul r10, r8
    r10 = t255;

    // 0x14000b5ca: mov rbx, r10
    rbx = v8754;

    // 0x14000b5cd: shr rbx, 0x20
    rbx = t256;

    // 0x14000b5d1: mov rcx, r10
    rcx = v8754;

    // 0x14000b5d4: shr rcx, 0x3c
    rcx = t257;

    // 0x14000b5d8: shr rbx, cl
    rbx = t258;

    // 0x14000b5e5: xor rbx, r10
    rbx = t259;

    // 0x14000b5e8: imul rbx, r8
    rbx = t260;

    // 0x14000b5ec: xor rbx, rdx
    rbx = t261;

    // 0x14000b5ef: shl rax, 0x1a
    rax = t262;

    // 0x14000b5f3: or rax, r9
    rax = t263;

    // 0x14000b5f9: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14000b60c: imul rax, rbx
    rax = t264;

    // 0x14000b61a: xor rdi, rdx
    rdi = t265;

    // 0x14000b61d: xor rdi, rax
    rdi = t266;

    // 0x14000b620: imul rbx, rcx
    rbx = t267;

    // 0x14000b62b: sub rax, rbx
    rax = t268;

    // 0x14000b62e: mov rcx, rdi
    rcx = v8845;

    // 0x14000b631: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t269;
    *(uint8_t*)0x7fff001fee4e = t270;
    *(uint8_t*)0x7fff001fee4d = t271;
    *(uint8_t*)0x7fff001fee4c = t272;
    *(uint8_t*)0x7fff001fee4b = t273;
    *(uint8_t*)0x7fff001fee4a = t274;
    *(uint8_t*)0x7fff001fee49 = t275;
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
    *(uint8_t*)0x7fff001fee77 = t276;
    *(uint8_t*)0x7fff001fee76 = t277;
    *(uint8_t*)0x7fff001fee75 = t278;
    *(uint8_t*)0x7fff001fee74 = t279;
    *(uint8_t*)0x7fff001fee73 = t280;
    *(uint8_t*)0x7fff001fee72 = t281;
    *(uint8_t*)0x7fff001fee71 = t282;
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
    *(uint8_t*)0x7fff001fee97 = t283;
    *(uint8_t*)0x7fff001fee96 = t284;
    *(uint8_t*)0x7fff001fee95 = t285;
    *(uint8_t*)0x7fff001fee94 = t286;
    *(uint8_t*)0x7fff001fee93 = t287;
    *(uint8_t*)0x7fff001fee92 = t288;
    *(uint8_t*)0x7fff001fee91 = t289;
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
    *(uint8_t*)0x7fff001feecf = t290;
    *(uint8_t*)0x7fff001feece = t291;
    *(uint8_t*)0x7fff001feecd = t292;
    *(uint8_t*)0x7fff001feecc = t293;
    *(uint8_t*)0x7fff001feecb = t294;
    *(uint8_t*)0x7fff001feeca = t295;
    *(uint8_t*)0x7fff001feec9 = t296;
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
    *(uint8_t*)0x7fff001fee27 = t297;
    *(uint8_t*)0x7fff001fee26 = t298;
    *(uint8_t*)0x7fff001fee25 = t299;
    *(uint8_t*)0x7fff001fee24 = t300;
    *(uint8_t*)0x7fff001fee23 = t301;
    *(uint8_t*)0x7fff001fee22 = t302;
    *(uint8_t*)0x7fff001fee21 = t303;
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
    *(uint8_t*)0x7fff001fef2f = t304;
    *(uint8_t*)0x7fff001fef2e = t305;
    *(uint8_t*)0x7fff001fef2d = t306;
    *(uint8_t*)0x7fff001fef2c = t307;
    *(uint8_t*)0x7fff001fef2b = t308;
    *(uint8_t*)0x7fff001fef2a = t309;
    *(uint8_t*)0x7fff001fef29 = t310;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t311;
    *(uint8_t*)0x7fff001fef3e = t312;
    *(uint8_t*)0x7fff001fef3d = t313;
    *(uint8_t*)0x7fff001fef3c = t314;
    *(uint8_t*)0x7fff001fef3b = t315;
    *(uint8_t*)0x7fff001fef3a = t316;
    *(uint8_t*)0x7fff001fef39 = t317;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t318;
    *(uint8_t*)0x7fff001fef46 = t319;
    *(uint8_t*)0x7fff001fef45 = t320;
    *(uint8_t*)0x7fff001fef44 = t321;
    *(uint8_t*)0x7fff001fef43 = t322;
    *(uint8_t*)0x7fff001fef42 = t323;
    *(uint8_t*)0x7fff001fef41 = t324;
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
    *(uint8_t*)0x7fff001fef67 = t325;
    *(uint8_t*)0x7fff001fef66 = t326;
    *(uint8_t*)0x7fff001fef65 = t327;
    *(uint8_t*)0x7fff001fef64 = t328;
    *(uint8_t*)0x7fff001fef63 = t329;
    *(uint8_t*)0x7fff001fef62 = t330;
    *(uint8_t*)0x7fff001fef61 = t331;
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
    *(uint8_t*)0x7fff001fef97 = t332;
    *(uint8_t*)0x7fff001fef96 = t333;
    *(uint8_t*)0x7fff001fef95 = t334;
    *(uint8_t*)0x7fff001fef94 = t335;
    *(uint8_t*)0x7fff001fef93 = t336;
    *(uint8_t*)0x7fff001fef92 = t337;
    *(uint8_t*)0x7fff001fef91 = t338;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t339;
    *(uint8_t*)0x7fff001fef9e = t340;
    *(uint8_t*)0x7fff001fef9d = t341;
    *(uint8_t*)0x7fff001fef9c = t342;
    *(uint8_t*)0x7fff001fef9b = t343;
    *(uint8_t*)0x7fff001fef9a = t344;
    *(uint8_t*)0x7fff001fef99 = t345;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t346;
    *(uint8_t*)0x7fff001fefb6 = t347;
    *(uint8_t*)0x7fff001fefb5 = t348;
    *(uint8_t*)0x7fff001fefb4 = t349;
    *(uint8_t*)0x7fff001fefb3 = t350;
    *(uint8_t*)0x7fff001fefb2 = t351;
    *(uint8_t*)0x7fff001fefb1 = t352;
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

    // 0x1403ae99e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14276d16e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14276d17f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141765b25: push rbp
    *(uint8_t*)0x7fff001fee37 = t325;
    *(uint8_t*)0x7fff001fee36 = t326;
    *(uint8_t*)0x7fff001fee35 = t327;
    *(uint8_t*)0x7fff001fee34 = t328;
    *(uint8_t*)0x7fff001fee33 = t329;
    *(uint8_t*)0x7fff001fee32 = t330;
    *(uint8_t*)0x7fff001fee31 = t331;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141765b7a: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xcf6d3407c2dd963e;

    // 0x141765b99: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xf3a90e7b05b5b3f6;

    // 0x141765bb0: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xf3a90e7b05b5b3f5;

    // 0x141765bb7: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v2898;

    // 0x141765bc4: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v2856;

    // 0x141765bcf: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x141765bd9: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v2954;

    // 0x141765c04: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x77;
    *(uint8_t*)0x7fff001fecf6 = 0x4b;
    *(uint8_t*)0x7fff001fecf5 = 0x4b;
    *(uint8_t*)0x7fff001fecf4 = 0x78;
    *(uint8_t*)0x7fff001fecf3 = 0x68;
    *(uint8_t*)0x7fff001fecf2 = 0x1;
    *(uint8_t*)0x7fff001fecf1 = 0xb;
    *(uint64_t*)0x7fff001fecf0 = v3012;

    // 0x141765c45: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3076;

    // 0x141765c49: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v2879;

    // 0x141765c5a: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v2858;

    // 0x141765c7b: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3157;

    // 0x141765c87: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t353;
    *(uint8_t*)0x7fff001fedde = t354;
    *(uint8_t*)0x7fff001feddd = t355;
    *(uint8_t*)0x7fff001feddc = t356;
    *(uint8_t*)0x7fff001feddb = t357;
    *(uint8_t*)0x7fff001fedda = t358;
    *(uint8_t*)0x7fff001fedd9 = t359;
    *(uint64_t*)0x7fff001fedd8 = v3178;

    // 0x141765c96: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t360;
    *(uint8_t*)0x7fff001fecde = t361;
    *(uint8_t*)0x7fff001fecdd = t362;
    *(uint8_t*)0x7fff001fecdc = t363;
    *(uint8_t*)0x7fff001fecdb = t364;
    *(uint8_t*)0x7fff001fecda = t365;
    *(uint8_t*)0x7fff001fecd9 = t366;
    *(uint64_t*)0x7fff001fecd8 = v3199;

    // 0x141765cad: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x87e9a85168acc0b4;

    // 0x141765cb6: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3239;

    // 0x141765ce7: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0xf3;
    *(uint8_t*)0x7fff001fecee = 0xc9;
    *(uint8_t*)0x7fff001feced = 0xe6;
    *(uint8_t*)0x7fff001fecec = 0x4d;
    *(uint8_t*)0x7fff001feceb = 0x42;
    *(uint8_t*)0x7fff001fecea = 0xb3;
    *(uint8_t*)0x7fff001fece9 = 0x28;
    *(uint64_t*)0x7fff001fece8 = v3309;

    // 0x141765cf8: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x80;
    *(uint8_t*)0x7fff001fedce = 0x67;
    *(uint8_t*)0x7fff001fedcd = 0xc2;
    *(uint8_t*)0x7fff001fedcc = 0x7;
    *(uint8_t*)0x7fff001fedcb = 0x5f;
    *(uint8_t*)0x7fff001fedca = 0xa4;
    *(uint8_t*)0x7fff001fedc9 = 0x74;
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x141765d24: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3375;

    // 0x141765d2d: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x141765d42: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3424;

    // 0x141765d5b: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3452;

    // 0x141765dbe: mov dword ptr [rbp - 8], edx
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x141765dce: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141765dd4: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x341ec9;

    // 0x141765e2c: cmp qword ptr [rbp - 0x30], r15
    *(bytes<0>*)<sym> = v3452;

    // 0x141765e33: cmp rdi, r15
    *(bytes<0>*)<sym> = v3505;

    // 0x141765e5b: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141765e68: cmp r11d, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = 0x4b542d;

    // 0x141765e8b: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0xb7;
    *(uint8_t*)0x7fff001fecfe = 0x50;
    *(uint8_t*)0x7fff001fecfd = 0x25;
    *(uint8_t*)0x7fff001fecfc = 0xaa;
    *(uint8_t*)0x7fff001fecfb = 0x16;
    *(uint8_t*)0x7fff001fecfa = 0xb4;
    *(uint8_t*)0x7fff001fecf9 = 0x1e;
    *(uint64_t*)0x7fff001fecf8 = v3958;

    // 0x141765ec5: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0xb5;
    *(uint64_t*)0x7fff001fed00 = v4026;

    // 0x141765ff8: cmp r10, rcx
    *(bytes<0>*)<sym> = t367;

    // 0x141766003: and ecx, eax
    *(bytes<0>*)<sym> = t368;

    // 0x141766008: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t369;
    *(uint8_t*)0x7fff001feda6 = t370;
    *(uint8_t*)0x7fff001feda5 = t371;
    *(uint8_t*)0x7fff001feda4 = t372;
    *(uint8_t*)0x7fff001feda3 = t373;
    *(uint8_t*)0x7fff001feda2 = t374;
    *(uint8_t*)0x7fff001feda1 = t375;
    *(uint64_t*)0x7fff001feda0 = v4391;

    // 0x141766078: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4523;

    // 0x1417660a2: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4578;

    // 0x1417660ea: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4665;

    // 0x141766136: cmp r11, rax
    *(bytes<0>*)<sym> = t376;

    // 0x14176613c: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4776;

    // 0x141766171: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4833;

    // 0x14176617f: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t377;
    *(uint8_t*)0x7fff001fed0e = t378;
    *(uint8_t*)0x7fff001fed0d = t379;
    *(uint8_t*)0x7fff001fed0c = t380;
    *(uint8_t*)0x7fff001fed0b = t381;
    *(uint8_t*)0x7fff001fed0a = t382;
    *(uint8_t*)0x7fff001fed09 = t383;
    *(uint64_t*)0x7fff001fed08 = v4862;

    // 0x141766254: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t384;
    *(uint8_t*)0x7fff001fedf6 = t385;
    *(uint8_t*)0x7fff001fedf5 = t386;
    *(uint8_t*)0x7fff001fedf4 = t387;
    *(uint8_t*)0x7fff001fedf3 = t388;
    *(uint8_t*)0x7fff001fedf2 = t389;
    *(uint8_t*)0x7fff001fedf1 = t390;
    *(uint64_t*)0x7fff001fedf0 = v4981;

    // 0x1417662b1: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5219;

    // 0x1417662f1: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5294;

    // 0x1417663ca: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x60;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x4;
    *(uint64_t*)0x7fff001fedb0 = v5348;

    // 0x141766421: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5665;

    // 0x14176645b: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5738;

    // 0x141766469: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0xf3;
    *(uint8_t*)0x7fff001fed2e = 0x97;
    *(uint8_t*)0x7fff001fed2d = 0x18;
    *(uint8_t*)0x7fff001fed2c = 0x8a;
    *(uint8_t*)0x7fff001fed2b = 0x7e;
    *(uint8_t*)0x7fff001fed2a = 0x52;
    *(uint8_t*)0x7fff001fed29 = 0x3f;
    *(uint64_t*)0x7fff001fed28 = v5767;

    // 0x141766493: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x55;
    *(uint8_t*)0x7fff001fed36 = 0x5e;
    *(uint8_t*)0x7fff001fed35 = 0x10;
    *(uint8_t*)0x7fff001fed34 = 0xb1;
    *(uint8_t*)0x7fff001fed33 = 0xf;
    *(uint8_t*)0x7fff001fed32 = 0xb8;
    *(uint8_t*)0x7fff001fed31 = 0xe;
    *(uint64_t*)0x7fff001fed30 = v5831;

    // 0x1417664b4: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t391;
    *(uint8_t*)0x7fff001fedae = t392;
    *(uint8_t*)0x7fff001fedad = t393;
    *(uint8_t*)0x7fff001fedac = t394;
    *(uint8_t*)0x7fff001fedab = t395;
    *(uint8_t*)0x7fff001fedaa = t396;
    *(uint8_t*)0x7fff001feda9 = t397;
    *(uint64_t*)0x7fff001feda8 = v5874;

    // 0x1417664e0: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t398;
    *(uint8_t*)0x7fff001fed3e = t399;
    *(uint8_t*)0x7fff001fed3d = t400;
    *(uint8_t*)0x7fff001fed3c = t401;
    *(uint8_t*)0x7fff001fed3b = t402;
    *(uint8_t*)0x7fff001fed3a = t403;
    *(uint8_t*)0x7fff001fed39 = t404;
    *(uint64_t*)0x7fff001fed38 = v5906;

    // 0x141766518: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6005;

    // 0x141766526: mov dword ptr [rbp - 0x78], eax
    *(uint8_t*)0x7fff001fedbb = 0x7;
    *(uint8_t*)0x7fff001fedba = 0x8c;
    *(uint8_t*)0x7fff001fedb9 = 0x87;
    *(uint8_t*)0x7fff001fedb8 = 0xa2;
    *(uint32_t*)0x7fff001fedb8 = 0x78c87a2;

    // 0x14176653e: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6062;

    // 0x14176654c: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6084;

    // 0x141766560: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141766568: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141766572: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6133;

    // 0x1417665ad: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417665be: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417665c8: mov dword ptr [rbp - 0x74], ecx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x1417665d6: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417665ee: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t405;
    *(uint8_t*)0x7fff001fed5e = t406;
    *(uint8_t*)0x7fff001fed5d = t407;
    *(uint8_t*)0x7fff001fed5c = t408;
    *(uint8_t*)0x7fff001fed5b = t409;
    *(uint8_t*)0x7fff001fed5a = t410;
    *(uint8_t*)0x7fff001fed59 = t411;
    *(uint64_t*)0x7fff001fed58 = v6318;

    // 0x1417665fc: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t412;
    *(uint8_t*)0x7fff001fed46 = t413;
    *(uint8_t*)0x7fff001fed45 = t414;
    *(uint8_t*)0x7fff001fed44 = t415;
    *(uint8_t*)0x7fff001fed43 = t416;
    *(uint8_t*)0x7fff001fed42 = t417;
    *(uint8_t*)0x7fff001fed41 = t418;
    *(uint64_t*)0x7fff001fed40 = v6331;

    // 0x14176664c: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1f;
    *(uint8_t*)0x7fff001fed4b = 0x80;
    *(uint8_t*)0x7fff001fed4a = 0x6f;
    *(uint8_t*)0x7fff001fed49 = 0x20;
    *(uint64_t*)0x7fff001fed48 = v6417;

    // 0x1417666a3: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6541;

    // 0x1417666b1: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6565;

    // 0x1417666de: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t419;
    *(uint8_t*)0x7fff001fed86 = t420;
    *(uint8_t*)0x7fff001fed85 = t421;
    *(uint8_t*)0x7fff001fed84 = t422;
    *(uint8_t*)0x7fff001fed83 = t423;
    *(uint8_t*)0x7fff001fed82 = t424;
    *(uint8_t*)0x7fff001fed81 = t425;
    *(uint64_t*)0x7fff001fed80 = v6641;

    // 0x1417666fb: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v6672;

    // 0x141766723: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6750;

    // 0x14176672a: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6768;

    // 0x141766735: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t426;
    *(uint8_t*)0x7fff001fedf6 = t427;
    *(uint8_t*)0x7fff001fedf5 = t428;
    *(uint8_t*)0x7fff001fedf4 = t429;
    *(uint8_t*)0x7fff001fedf3 = t430;
    *(uint8_t*)0x7fff001fedf2 = t431;
    *(uint8_t*)0x7fff001fedf1 = t432;
    *(uint64_t*)0x7fff001fedf0 = v6790;

    // 0x14176673f: or eax, r11d
    *(bytes<0>*)<sym> = t433;

    // 0x141766742: lea r9d, [r15 + rbx]
    *(bytes<0>*)<sym> = t434;

    // 0x141766749: sub r9d, eax
    *(bytes<0>*)<sym> = t435;

    // 0x141766751: mov edi, r11d
    *(bytes<0>*)<sym> = t433;

    // 0x141766754: and edi, esi
    *(bytes<0>*)<sym> = t436;

    // 0x141766756: and edx, esi
    *(bytes<0>*)<sym> = t437;

    // 0x141766758: and r9d, esi
    *(bytes<0>*)<sym> = t438;

    // 0x14176675e: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = t439;
    *(uint8_t*)0x7fff001fed8e = t440;
    *(uint8_t*)0x7fff001fed8d = t441;
    *(uint8_t*)0x7fff001fed8c = t442;
    *(uint8_t*)0x7fff001fed8b = t443;
    *(uint8_t*)0x7fff001fed8a = t444;
    *(uint8_t*)0x7fff001fed89 = t445;
    *(uint64_t*)0x7fff001fed88 = v6316;

    // 0x141766769: mov r14d, eax
    *(bytes<0>*)<sym> = t446;

    // 0x14176676c: and r14d, esi
    *(bytes<0>*)<sym> = t447;

    // 0x141766776: lea r10d, [r8 + rax]
    *(bytes<0>*)<sym> = t446;

    // 0x14176677a: or eax, r8d
    *(bytes<0>*)<sym> = t446;

    // 0x14176677f: cmp edi, edx
    *(bytes<0>*)<sym> = t448;

    // 0x141766787: cmp r9d, edx
    *(bytes<0>*)<sym> = t449;

    // 0x14176678d: add r10d, esi
    *(bytes<0>*)<sym> = t450;

    // 0x141766793: sub r10d, eax
    *(bytes<0>*)<sym> = t451;

    // 0x141766796: sub r10d, ebx
    *(bytes<0>*)<sym> = t452;

    // 0x1417667a8: and edx, ecx
    *(bytes<0>*)<sym> = t453;

    // 0x1417667aa: and edi, ecx
    *(bytes<0>*)<sym> = t454;

    // 0x1417667b7: or r10d, r11d
    *(bytes<0>*)<sym> = t455;

    // 0x1417667bc: cmp r14d, edx
    *(bytes<0>*)<sym> = t456;

    // 0x1417667c2: add r8d, esi
    *(bytes<0>*)<sym> = t457;

    // 0x1417667c8: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t458;

    // 0x1417667d3: and r14d, esi
    *(bytes<0>*)<sym> = t459;

    // 0x1417667d6: or r14d, ecx
    *(bytes<0>*)<sym> = t460;

    // 0x1417667db: cmp edi, edx
    *(bytes<0>*)<sym> = t461;

    // 0x1417667f5: add eax, ebx
    *(bytes<0>*)<sym> = t462;

    // 0x1417667f7: neg eax
    *(bytes<0>*)<sym> = t463;

    // 0x1417667fb: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t464;

    // 0x141766803: and edx, ebx
    *(bytes<0>*)<sym> = t465;

    // 0x141766805: or edx, ecx
    *(bytes<0>*)<sym> = t466;

    // 0x141766807: add edx, r10d
    *(bytes<0>*)<sym> = t467;

    // 0x14176680a: add r15d, r11d
    *(bytes<0>*)<sym> = t455;

    // 0x14176680d: add r15d, r14d
    *(bytes<0>*)<sym> = t468;

    // 0x141766810: sub r15d, edx
    *(bytes<0>*)<sym> = t469;

    // 0x1417668d6: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x78c87a2;

    // 0x1417668df: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0xf8000001;

    // 0x1417668fd: mov qword ptr [r9 + r10], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xb5;
    *(uint64_t*)0x7fff001ff008 = v7455;

    // 0x141766944: cmp ebx, 0xffffff7
    *(bytes<0>*)<sym> = 0xf0000009;

    // 0x141766956: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0xfffffff7;

    // 0x141766964: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t470;
    *(uint8_t*)0x7fff001fee46 = t471;
    *(uint8_t*)0x7fff001fee45 = t472;
    *(uint8_t*)0x7fff001fee44 = t473;
    *(uint8_t*)0x7fff001fee43 = t474;
    *(uint8_t*)0x7fff001fee42 = t475;
    *(uint8_t*)0x7fff001fee41 = t476;
    *(uint64_t*)0x7fff001fee40 = v7580;

    // 0x14176696f: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t477;
    *(uint8_t*)0x7fff001fee4e = t478;
    *(uint8_t*)0x7fff001fee4d = t479;
    *(uint8_t*)0x7fff001fee4c = t480;
    *(uint8_t*)0x7fff001fee4b = t481;
    *(uint8_t*)0x7fff001fee4a = t482;
    *(uint8_t*)0x7fff001fee49 = t483;
    *(uint64_t*)0x7fff001fee48 = v7593;

    // 0x141766978: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t484;
    *(uint8_t*)0x7fff001fee76 = t485;
    *(uint8_t*)0x7fff001fee75 = t486;
    *(uint8_t*)0x7fff001fee74 = t487;
    *(uint8_t*)0x7fff001fee73 = t488;
    *(uint8_t*)0x7fff001fee72 = t489;
    *(uint8_t*)0x7fff001fee71 = t490;
    *(uint64_t*)0x7fff001fee70 = v7606;

    // 0x14176697d: mov qword ptr [r12 + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t491;
    *(uint8_t*)0x7fff001feece = t492;
    *(uint8_t*)0x7fff001feecd = t493;
    *(uint8_t*)0x7fff001feecc = t494;
    *(uint8_t*)0x7fff001feecb = t495;
    *(uint8_t*)0x7fff001feeca = t496;
    *(uint8_t*)0x7fff001feec9 = t497;
    *(uint64_t*)0x7fff001feec8 = v7387;

    // 0x141766985: mov qword ptr [r12 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t498;
    *(uint8_t*)0x7fff001feeee = t499;
    *(uint8_t*)0x7fff001feeed = t500;
    *(uint8_t*)0x7fff001feeec = t501;
    *(uint8_t*)0x7fff001feeeb = t502;
    *(uint8_t*)0x7fff001feeea = t503;
    *(uint8_t*)0x7fff001feee9 = t504;
    *(uint64_t*)0x7fff001feee8 = v7395;

    // 0x141766999: cmp r11d, 9
    *(bytes<0>*)<sym> = 0xfffffff7;

    // 0x1417669fb: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t505;
    *(uint8_t*)0x7fff001fef2e = t506;
    *(uint8_t*)0x7fff001fef2d = t507;
    *(uint8_t*)0x7fff001fef2c = t508;
    *(uint8_t*)0x7fff001fef2b = t509;
    *(uint8_t*)0x7fff001fef2a = t510;
    *(uint8_t*)0x7fff001fef29 = t511;
    *(uint64_t*)0x7fff001fef28 = v7800;

    // 0x141766aa1: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t512;
    *(uint8_t*)0x7fff001fef36 = t513;
    *(uint8_t*)0x7fff001fef35 = t514;
    *(uint8_t*)0x7fff001fef34 = t515;
    *(uint8_t*)0x7fff001fef33 = t516;
    *(uint8_t*)0x7fff001fef32 = t517;
    *(uint8_t*)0x7fff001fef31 = t518;
    *(uint64_t*)0x7fff001fef30 = v8009;

    // 0x141766acb: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t519;
    *(uint8_t*)0x7fff001fef46 = t520;
    *(uint8_t*)0x7fff001fef45 = t521;
    *(uint8_t*)0x7fff001fef44 = t522;
    *(uint8_t*)0x7fff001fef43 = t523;
    *(uint8_t*)0x7fff001fef42 = t524;
    *(uint8_t*)0x7fff001fef41 = t525;
    *(uint64_t*)0x7fff001fef40 = v8060;

    // 0x141766adf: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t526;
    *(uint8_t*)0x7fff001fef96 = t527;
    *(uint8_t*)0x7fff001fef95 = t528;
    *(uint8_t*)0x7fff001fef94 = t529;
    *(uint8_t*)0x7fff001fef93 = t530;
    *(uint8_t*)0x7fff001fef92 = t531;
    *(uint8_t*)0x7fff001fef91 = t532;
    *(uint64_t*)0x7fff001fef90 = v8083;

    // 0x141766b64: mov qword ptr [r12 + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = t533;
    *(uint8_t*)0x7fff001fefb6 = t534;
    *(uint8_t*)0x7fff001fefb5 = t535;
    *(uint8_t*)0x7fff001fefb4 = t536;
    *(uint8_t*)0x7fff001fefb3 = t537;
    *(uint8_t*)0x7fff001fefb2 = t538;
    *(uint8_t*)0x7fff001fefb1 = t539;
    *(uint64_t*)0x7fff001fefb0 = v8269;

    // 0x141766bb9: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t540;
    *(uint8_t*)0x7fff001fefde = t541;
    *(uint8_t*)0x7fff001fefdd = t542;
    *(uint8_t*)0x7fff001fefdc = t543;
    *(uint8_t*)0x7fff001fefdb = t544;
    *(uint8_t*)0x7fff001fefda = t545;
    *(uint8_t*)0x7fff001fefd9 = t546;
    *(uint64_t*)0x7fff001fefd8 = v8350;

    // 0x141766bea: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8379;

    // 0x14049afe1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xaf;
    *(uint64_t*)0x7fff001fee38 = 0x14049afe6;

    // 0x14049afee: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xaf;
    *(uint64_t*)0x7fff001feff8 = 0x14049aff2;

    // 0x14000b5aa: push r14
    *(uint8_t*)0x7fff001feff7 = t547;
    *(uint8_t*)0x7fff001feff6 = t548;
    *(uint8_t*)0x7fff001feff5 = t549;
    *(uint8_t*)0x7fff001feff4 = t550;
    *(uint8_t*)0x7fff001feff3 = t551;
    *(uint8_t*)0x7fff001feff2 = t552;
    *(uint8_t*)0x7fff001feff1 = t553;
    *(uint64_t*)0x7fff001feff0 = v8624;

    // 0x14000b5ac: push rsi
    *(uint8_t*)0x7fff001fefef = t554;
    *(uint8_t*)0x7fff001fefee = t555;
    *(uint8_t*)0x7fff001fefed = t556;
    *(uint8_t*)0x7fff001fefec = t557;
    *(uint8_t*)0x7fff001fefeb = t558;
    *(uint8_t*)0x7fff001fefea = t559;
    *(uint8_t*)0x7fff001fefe9 = t560;
    *(uint64_t*)0x7fff001fefe8 = v8632;

    // 0x14000b5ad: push rdi
    *(uint8_t*)0x7fff001fefe7 = t561;
    *(uint8_t*)0x7fff001fefe6 = t562;
    *(uint8_t*)0x7fff001fefe5 = t563;
    *(uint8_t*)0x7fff001fefe4 = t564;
    *(uint8_t*)0x7fff001fefe3 = t565;
    *(uint8_t*)0x7fff001fefe2 = t566;
    *(uint8_t*)0x7fff001fefe1 = t567;
    *(uint64_t*)0x7fff001fefe0 = v8664;

    // 0x14000b5ae: push rbx
    *(uint8_t*)0x7fff001fefdf = t568;
    *(uint8_t*)0x7fff001fefde = t569;
    *(uint8_t*)0x7fff001fefdd = t570;
    *(uint8_t*)0x7fff001fefdc = t571;
    *(uint8_t*)0x7fff001fefdb = t572;
    *(uint8_t*)0x7fff001fefda = t573;
    *(uint8_t*)0x7fff001fefd9 = t574;
    *(uint64_t*)0x7fff001fefd8 = v8662;

    // 0x14000b5f6: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001ff047 = t575;
    *(uint8_t*)0x7fff001ff046 = t576;
    *(uint8_t*)0x7fff001ff045 = t577;
    *(uint8_t*)0x7fff001ff044 = t578;
    *(uint8_t*)0x7fff001ff043 = t579;
    *(uint8_t*)0x7fff001ff042 = t580;
    *(uint8_t*)0x7fff001ff041 = t581;
    *(uint64_t*)0x7fff001ff040 = v8810;

    // 0x14000b631: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0xb6;
    *(uint64_t*)0x7fff001fefa8 = 0x14000b633;

    // 0x1cf47a15d3e66980: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t582;
    *(uint8_t*)0x1cf47a15d3e66980 = t582;

    // 0x1cf47a15d3e66982: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t583;
    *(uint8_t*)0x1cf47a15d3e66980 = t583;

    // 0x1cf47a15d3e66984: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t584;
    *(uint8_t*)0x1cf47a15d3e66980 = t584;

    // 0x1cf47a15d3e66986: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t585;
    *(uint8_t*)0x1cf47a15d3e66980 = t585;

    // 0x1cf47a15d3e66988: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t586;
    *(uint8_t*)0x1cf47a15d3e66980 = t586;

    // 0x1cf47a15d3e6698a: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t587;
    *(uint8_t*)0x1cf47a15d3e66980 = t587;

    // 0x1cf47a15d3e6698c: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t588;
    *(uint8_t*)0x1cf47a15d3e66980 = t588;

    // 0x1cf47a15d3e6698e: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t589;
    *(uint8_t*)0x1cf47a15d3e66980 = t589;

    // 0x1cf47a15d3e66990: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t590;
    *(uint8_t*)0x1cf47a15d3e66980 = t590;

    // 0x1cf47a15d3e66992: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t591;
    *(uint8_t*)0x1cf47a15d3e66980 = t591;

    // 0x1cf47a15d3e66994: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t592;
    *(uint8_t*)0x1cf47a15d3e66980 = t592;

    // 0x1cf47a15d3e66996: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t593;
    *(uint8_t*)0x1cf47a15d3e66980 = t593;

    // 0x1cf47a15d3e66998: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t594;
    *(uint8_t*)0x1cf47a15d3e66980 = t594;

    // 0x1cf47a15d3e6699a: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t595;
    *(uint8_t*)0x1cf47a15d3e66980 = t595;

    // 0x1cf47a15d3e6699c: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t596;
    *(uint8_t*)0x1cf47a15d3e66980 = t596;

    // 0x1cf47a15d3e6699e: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t597;
    *(uint8_t*)0x1cf47a15d3e66980 = t597;

    // 0x1cf47a15d3e669a0: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t598;
    *(uint8_t*)0x1cf47a15d3e66980 = t598;

    // 0x1cf47a15d3e669a2: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t599;
    *(uint8_t*)0x1cf47a15d3e66980 = t599;

    // 0x1cf47a15d3e669a4: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t600;
    *(uint8_t*)0x1cf47a15d3e66980 = t600;

    // 0x1cf47a15d3e669a6: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t601;
    *(uint8_t*)0x1cf47a15d3e66980 = t601;

    // 0x1cf47a15d3e669a8: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t602;
    *(uint8_t*)0x1cf47a15d3e66980 = t602;

    // 0x1cf47a15d3e669aa: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t603;
    *(uint8_t*)0x1cf47a15d3e66980 = t603;

    // 0x1cf47a15d3e669ac: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t604;
    *(uint8_t*)0x1cf47a15d3e66980 = t604;

    // 0x1cf47a15d3e669ae: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t605;
    *(uint8_t*)0x1cf47a15d3e66980 = t605;

    // 0x1cf47a15d3e669b0: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t606;
    *(uint8_t*)0x1cf47a15d3e66980 = t606;

    // 0x1cf47a15d3e669b2: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t607;
    *(uint8_t*)0x1cf47a15d3e66980 = t607;

    // 0x1cf47a15d3e669b4: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t608;
    *(uint8_t*)0x1cf47a15d3e66980 = t608;

    // 0x1cf47a15d3e669b6: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t609;
    *(uint8_t*)0x1cf47a15d3e66980 = t609;

    // 0x1cf47a15d3e669b8: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t610;
    *(uint8_t*)0x1cf47a15d3e66980 = t610;

    // 0x1cf47a15d3e669ba: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t611;
    *(uint8_t*)0x1cf47a15d3e66980 = t611;

    // 0x1cf47a15d3e669bc: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t612;
    *(uint8_t*)0x1cf47a15d3e66980 = t612;

    // 0x1cf47a15d3e669be: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t613;
    *(uint8_t*)0x1cf47a15d3e66980 = t613;

    // 0x1cf47a15d3e669c0: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t614;
    *(uint8_t*)0x1cf47a15d3e66980 = t614;

    // 0x1cf47a15d3e669c2: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t615;
    *(uint8_t*)0x1cf47a15d3e66980 = t615;

    // 0x1cf47a15d3e669c4: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t616;
    *(uint8_t*)0x1cf47a15d3e66980 = t616;

    // 0x1cf47a15d3e669c6: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t617;
    *(uint8_t*)0x1cf47a15d3e66980 = t617;

    // 0x1cf47a15d3e669c8: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t618;
    *(uint8_t*)0x1cf47a15d3e66980 = t618;

    // 0x1cf47a15d3e669ca: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t619;
    *(uint8_t*)0x1cf47a15d3e66980 = t619;

    // 0x1cf47a15d3e669cc: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t620;
    *(uint8_t*)0x1cf47a15d3e66980 = t620;

    // 0x1cf47a15d3e669ce: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t621;
    *(uint8_t*)0x1cf47a15d3e66980 = t621;

    // 0x1cf47a15d3e669d0: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t622;
    *(uint8_t*)0x1cf47a15d3e66980 = t622;

    // 0x1cf47a15d3e669d2: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t623;
    *(uint8_t*)0x1cf47a15d3e66980 = t623;

    // 0x1cf47a15d3e669d4: add byte ptr [rax], al
    *(uint8_t*)0x1cf47a15d3e66980 = t624;
    *(uint8_t*)0x1cf47a15d3e66980 = t624;
```
