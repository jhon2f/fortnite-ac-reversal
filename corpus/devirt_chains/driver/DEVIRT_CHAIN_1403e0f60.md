# Devirtualized pseudocode — chain driver_1403e0f60

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e0f60` |
| seed | `0x9cd2695b0827338c` |
| insns_emulated | `3399` |
| expected_insns | `895` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xcd0588c834c39690` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 875 |
| raw mem_writes | 6008 |
| stmts after lifting | 2137 |
| constant-only writes before fold | 1090 |
| constant-only writes after fold  | 1090 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 547 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.73 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x9a6eff7862b588ab
   rdx = 0xcd0588c834c383b2
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xcd0588c834c39692
```

## CSE common sub-expressions

```
    t1 = (v2844 - v2805)
    t2 = (v2935 + v2051)
    t3 = (v2848 - v3100)
    t4 = (v3115 + v3107)
    t5 = (v3100 + v2805)
    t6 = (v3129 + v3125)
    t7 = (v3066 + v3355)
    t8 = zext<?>(v3988)
    t9 = (v3993 ^ v3991)
   t10 = (v3995 * v3991)
   t11 = (v4006 >> 0x3c)
   t12 = (v4015 >> 0x20)
   t13 = (v4017 >> (zext<64>(extract<7:0>(v4008)) & 0x3f))
   t14 = (v4024 ^ v4002)
   t15 = (v4040 ^ v4038)
   t16 = (v4042 * v4038)
   t17 = (v4053 >> 0x3c)
   t18 = (v4062 >> 0x20)
   t19 = (v4064 >> (zext<64>(extract<7:0>(v4055)) & 0x3f))
   t20 = (v4031 * v3991)
   t21 = (v4071 ^ v4049)
   t22 = (v4082 * v4038)
   t23 = (v4089 ^ v4078)
   t24 = (v4154 ^ v4147)
   t25 = concat(0x0, ((v4168 == 1) ? 0x1 : 0x0))
   t26 = (v4192 ^ v4190)
   t27 = (v4194 * v4190)
   t28 = (v4205 >> 0x3c)
   t29 = (v4214 >> 0x20)
   t30 = (v4216 >> (zext<64>(extract<7:0>(v4207)) & 0x3f))
   t31 = (v4223 ^ v4201)
   t32 = (v4236 * v4190)
   t33 = (v4243 ^ v4078)
   t34 = (v4254 ^ v4247)
   t35 = concat(0x0, ((v4268 == 1) ? 0x1 : 0x0))
   t36 = (v4298 ^ v4296)
   t37 = (v4300 * v4296)
   t38 = (v4311 >> 0x3c)
   t39 = (v4320 >> 0x20)
   t40 = (v4322 >> (zext<64>(extract<7:0>(v4313)) & 0x3f))
   t41 = (v4329 ^ v4307)
   t42 = (v4336 * v4296)
   t43 = zext<?>(v4347)
   t44 = zext<?>(v4350)
   t45 = (v4343 ^ v4078)
   t46 = (v4365 ^ v4358)
   t47 = concat(0x0, ((v4372 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v4396)
   t49 = (v3980 * v4397)
   t50 = (v4423 - v4404)
   t51 = (v4511 * v4397)
   t52 = (v4519 + v4484)
   t53 = (v4566 - v4545)
   t54 = (v4582 + v4574)
   t55 = (v4600 + v4545)
   t56 = (v4608 + v4618)
   t57 = (v4630 - v4632)
   t58 = (v4644 + v4634)
   t59 = (v4659 + v4651)
   t60 = (v4671 + v4634)
   t61 = (v4678 - v4686)
   t62 = (v4698 + v4690)
   t63 = (v4686 + v4632)
   t64 = (v3989 ^ v4716)
   t65 = (v4718 * v4716)
   t66 = (v4729 >> 0x3c)
   t67 = (v4738 >> 0x20)
   t68 = (v4740 >> (zext<64>(extract<7:0>(v4731)) & 0x3f))
   t69 = (v4754 + v4708)
   t70 = (v4747 ^ v4725)
   t71 = (v4777 * v4716)
   t72 = (v4784 ^ v4078)
   t73 = (v4795 + v4788)
   t74 = (v4809 ^ v4805)
   t75 = (v4811 * v4805)
   t76 = (v4822 >> 0x3c)
   t77 = (v4831 >> 0x20)
   t78 = (v4833 >> (zext<64>(extract<7:0>(v4824)) & 0x3f))
   t79 = (v4840 ^ v4818)
   t80 = (v4856 ^ v4854)
   t81 = (v4860 * v4854)
   t82 = (v4871 >> 0x3c)
   t83 = (v4880 >> 0x20)
   t84 = (v4882 >> (zext<64>(extract<7:0>(v4873)) & 0x3f))
   t85 = (v4847 * v4805)
   t86 = (v4889 ^ v4867)
   t87 = (v4900 * v4854)
   t88 = (v4896 ^ v4907)
   t89 = (v4920 ^ v4918)
   t90 = (v4922 * v4918)
   t91 = (v4933 >> 0x3c)
   t92 = (v4942 >> 0x20)
   t93 = (v4944 >> (zext<64>(extract<7:0>(v4935)) & 0x3f))
   t94 = (v4958 ^ v4911)
   t95 = (v4951 ^ v4929)
   t96 = (v4967 * v4918)
   t97 = (v4974 ^ v4907)
   t98 = (v4985 ^ v4978)
   t99 = zext<?>(v4996)
  t100 = (v4797 * v4997)
  t101 = (v4987 | v4960)
  t102 = concat(extract<63:8>(v5019), ((v5024 == 1) ? 0x1 : 0x0))
  t103 = (v5030 ^ v5028)
  t104 = (v5032 * v5028)
  t105 = (v5043 >> 0x3c)
  t106 = (v5052 >> 0x20)
  t107 = (v5054 >> (zext<64>(extract<7:0>(v5045)) & 0x3f))
  t108 = (v5061 ^ v5039)
  t109 = (v5068 * v5028)
  t110 = concat(extract<63:8>(v5019), (((v5024 == 1) ? 0x1 : 0x0) & 0x1))
  t111 = (v5075 ^ v4907)
  t112 = concat(0x0, ((v5108 == 1) ? 0x1 : 0x0))
  t113 = (v5114 ^ v5112)
  t114 = (v5116 * v5112)
  t115 = (v5127 >> 0x3c)
  t116 = (v5136 >> 0x20)
  t117 = (v5138 >> (zext<64>(extract<7:0>(v5129)) & 0x3f))
  t118 = zext<?>(v5153)
  t119 = zext<?>(v5156)
  t120 = (v5145 ^ v5123)
  t121 = (v5177 * v5112)
  t122 = (v5184 ^ v4907)
  t123 = (v5206 - v5015)
  t124 = (v5216 + v5208)
  t125 = (v5230 ^ v5226)
  t126 = (v5232 * v5226)
  t127 = (v5243 >> 0x3c)
  t128 = (v5252 >> 0x20)
  t129 = (v5254 >> (zext<64>(extract<7:0>(v5245)) & 0x3f))
  t130 = (v5218 * v5164)
  t131 = (v5268 + v5015)
  t132 = (v5261 ^ v5239)
  t133 = (v5280 * v5226)
  t134 = (v5293 ^ v5291)
  t135 = (v5295 * v5291)
  t136 = (v5306 >> 0x3c)
  t137 = (v5315 >> 0x20)
  t138 = (v5317 >> (zext<64>(extract<7:0>(v5308)) & 0x3f))
  t139 = (v5324 ^ v5302)
  t140 = (v5331 * v5291)
  t141 = (v5287 ^ v5338)
  t142 = (v5351 ^ v5349)
  t143 = (v5353 * v5349)
  t144 = (v5364 >> 0x3c)
  t145 = (v5373 >> 0x20)
  t146 = (v5375 >> (zext<64>(extract<7:0>(v5366)) & 0x3f))
  t147 = (v5389 ^ v5342)
  t148 = (v5382 ^ v5360)
  t149 = (v5398 * v5349)
  t150 = (v5405 ^ v5338)
  t151 = (v5416 ^ v5409)
  t152 = (v5418 | v5391)
  t153 = (v5434 ^ v5432)
  t154 = (v5436 * v5432)
  t155 = (v5447 >> 0x3c)
  t156 = (v5456 >> 0x20)
  t157 = (v5458 >> (zext<64>(extract<7:0>(v5449)) & 0x3f))
  t158 = (v5465 ^ v5443)
  t159 = (v5472 * v5432)
  t160 = (v5479 ^ v5338)
  t161 = (v5490 ^ v5483)
  t162 = (v5519 - v5272)
  t163 = (v5492 | v5425)
  t164 = concat(0x0, ((v5545 == 1) ? 0x1 : 0x0))
  t165 = (v5228 ^ v5562)
  t166 = (v5564 * v5562)
  t167 = (v5575 >> 0x3c)
  t168 = (v5584 >> 0x20)
  t169 = (v5586 >> (zext<64>(extract<7:0>(v5577)) & 0x3f))
  t170 = (v5593 ^ v5571)
  t171 = (v5617 * v5562)
  t172 = (v5624 ^ v5338)
  t173 = (v5628 - v5272)
  t174 = (v5635 - v5529)
  t175 = (v5651 + v5643)
  t176 = (v5272 + v2960)
  t177 = (v5661 + v5529)
  t178 = (v5677 + v5669)
  t179 = zext<?>(v5687)
  t180 = (v5653 * v5688)
  t181 = (v5679 + v5695)
  t182 = (v6188 + v6186)
  t183 = (v6253 - v6125)
  t184 = (v6083 + v6255)
  t185 = (v6263 + v6246)
  t186 = (v6255 + v2986)
  t187 = (v6271 * v6287)
  t188 = (v6125 + v6289)
  t189 = (v6123 - v6293)
  t190 = (v6309 * v6313)
  t191 = (v6279 - v6315)
  t192 = (v6319 - v6289)
  t193 = (v6311 - v6315)
  t194 = (v6315 + v6293)
  t195 = (v6335 - v6353)
  t196 = (v6343 + v6353)
  t197 = (v6373 + v6365)
  t198 = (v6357 * v5688)
  t199 = (v6375 + v6383)
  t200 = (v6406 + v2939)
  t201 = (v6477 | v6351)
  t202 = (v6497 | v6499)
  t203 = (v6469 * v6287)
  t204 = (v6490 | v6313)
  t205 = -(v6508)
  t206 = (v6527 * v6512)
  t207 = (v6512 | v6287)
  t208 = (v6546 | v6501)
  t209 = (v6553 | v6313)
  t210 = (v6560 * v6408)
  t211 = (v6579 + v6567)
  t212 = (v6613 + v6535)
  t213 = (v6663 * v6646)
  t214 = (v6597 - v6682)
  t215 = (v6698 - v6682)
  t216 = (v6721 + v6713)
  t217 = (v6735 + v6682)
  t218 = -(v6735)
  t219 = (v6745 * v6539)
  t220 = (v6753 + v6743)
  t221 = zext<?>(v6769)
  t222 = zext<?>(v6788)
  t223 = zext<?>(v6791)
  t224 = zext<?>(v6801)
  t225 = zext<?>(v6809)
  t226 = zext<?>(v6817)
  t227 = (v6831 * v6818)
  t228 = zext<?>(v6839)
  t229 = zext<?>(v6847)
  t230 = (v6859 - v6833)
  t231 = (v6871 - zext<?>(v6881))
  t232 = (v6897 + v6887)
  t233 = ((v6889 + v6869) + zext<?>(v6901))
  t234 = (v6907 * v6855)
  t235 = (v6899 * v6855)
  t236 = (v6833 + v2891)
  t237 = (v2910 + zext<?>(v6925))
  t238 = (v6923 + v6919)
  t239 = ((v6931 + v6915) + zext<?>(v6941))
  t240 = (v6955 | v4163)
  t241 = (v6964 - v6966)
  t242 = (v6957 | v4263)
  t243 = concat(extract<63:8>(v6674), ((v6981 == 0) ? 0x1 : 0x0))
  t244 = zext<?>(v7089)
  t245 = (v7090 | v6313)
  t246 = (v7099 * v7092)
  t247 = (v7105 * v7092)
  t248 = (v7092 * v6968)
  t249 = (v7117 - v6966)
  t250 = (v7113 + v6966)
  t251 = (v7119 - v7113)
  t252 = (v7111 - v7113)
  t253 = (v7127 + v7147)
  t254 = (v7137 - v7147)
  t255 = (v7159 * v7167)
  t256 = (v7169 + v7151)
  t257 = (v7206 + v5188)
  t258 = (v7208 + v7202)
  t259 = (v7216 * v6313)
  t260 = (v7238 + v7224)
  t261 = (v7265 + v7107)
  t262 = (v7107 - v7275)
  t263 = (v7287 + v7279)
  t264 = (v7289 * v7167)
  t265 = (v7101 + v2792)
  t266 = (v7301 + v7275)
  t267 = (v7309 + v7297)
  t268 = (v7325 + v7317)
  t269 = (v7327 + v6985)
  t270 = zext<?>(v7423)
  t271 = (v7484 * v7482)
  t272 = (v7490 >> 0x20)
  t273 = (v7499 >> 0x3c)
  t274 = (v7492 >> (zext<64>(extract<7:0>(v7501)) & 0x3f))
  t275 = (v7508 ^ v7486)
  t276 = (v7515 * v7482)
  t277 = (v7522 ^ v7426)
  t278 = concat(extract<63:8>(v7419), 0x0)
  t279 = (v7537 * v7526)
  t280 = (v7543 ^ v7426)
  t281 = (v7545 ^ v7539)
  t282 = (v7559 * v7526)
  t283 = (v7565 - v7561)
  t284 = extract<63:56>(v2048)
  t285 = extract<55:48>(v2048)
  t286 = extract<47:40>(v2048)
  t287 = extract<39:32>(v2048)
  t288 = extract<31:24>(v2048)
  t289 = extract<23:16>(v2048)
  t290 = extract<15:8>(v2048)
  t291 = extract<63:56>(v2050)
  t292 = extract<55:48>(v2050)
  t293 = extract<47:40>(v2050)
  t294 = extract<39:32>(v2050)
  t295 = extract<31:24>(v2050)
  t296 = extract<23:16>(v2050)
  t297 = extract<15:8>(v2050)
  t298 = extract<63:56>(v2054)
  t299 = extract<55:48>(v2054)
  t300 = extract<47:40>(v2054)
  t301 = extract<39:32>(v2054)
  t302 = extract<31:24>(v2054)
  t303 = extract<23:16>(v2054)
  t304 = extract<15:8>(v2054)
  t305 = extract<63:56>(v2058)
  t306 = extract<55:48>(v2058)
  t307 = extract<47:40>(v2058)
  t308 = extract<39:32>(v2058)
  t309 = extract<31:24>(v2058)
  t310 = extract<23:16>(v2058)
  t311 = extract<15:8>(v2058)
  t312 = extract<63:56>(v2056)
  t313 = extract<55:48>(v2056)
  t314 = extract<47:40>(v2056)
  t315 = extract<39:32>(v2056)
  t316 = extract<31:24>(v2056)
  t317 = extract<23:16>(v2056)
  t318 = extract<15:8>(v2056)
  t319 = extract<63:56>(v2051)
  t320 = extract<55:48>(v2051)
  t321 = extract<47:40>(v2051)
  t322 = extract<39:32>(v2051)
  t323 = extract<31:24>(v2051)
  t324 = extract<23:16>(v2051)
  t325 = extract<15:8>(v2051)
  t326 = extract<63:56>(v2053)
  t327 = extract<55:48>(v2053)
  t328 = extract<47:40>(v2053)
  t329 = extract<39:32>(v2053)
  t330 = extract<31:24>(v2053)
  t331 = extract<23:16>(v2053)
  t332 = extract<15:8>(v2053)
  t333 = extract<63:56>(v2055)
  t334 = extract<55:48>(v2055)
  t335 = extract<47:40>(v2055)
  t336 = extract<39:32>(v2055)
  t337 = extract<31:24>(v2055)
  t338 = extract<23:16>(v2055)
  t339 = extract<15:8>(v2055)
  t340 = extract<63:56>(v2057)
  t341 = extract<55:48>(v2057)
  t342 = extract<47:40>(v2057)
  t343 = extract<39:32>(v2057)
  t344 = extract<31:24>(v2057)
  t345 = extract<23:16>(v2057)
  t346 = extract<15:8>(v2057)
  t347 = extract<63:56>(v2403)
  t348 = extract<55:48>(v2403)
  t349 = extract<47:40>(v2403)
  t350 = extract<39:32>(v2403)
  t351 = extract<31:24>(v2403)
  t352 = extract<23:16>(v2403)
  t353 = extract<15:8>(v2403)
  t354 = extract<63:56>(v2059)
  t355 = extract<55:48>(v2059)
  t356 = extract<47:40>(v2059)
  t357 = extract<39:32>(v2059)
  t358 = extract<31:24>(v2059)
  t359 = extract<23:16>(v2059)
  t360 = extract<15:8>(v2059)
  t361 = extract<63:56>(v2049)
  t362 = extract<55:48>(v2049)
  t363 = extract<47:40>(v2049)
  t364 = extract<39:32>(v2049)
  t365 = extract<31:24>(v2049)
  t366 = extract<23:16>(v2049)
  t367 = extract<15:8>(v2049)
  t368 = extract<63:56>(v2939)
  t369 = extract<55:48>(v2939)
  t370 = extract<47:40>(v2939)
  t371 = extract<39:32>(v2939)
  t372 = extract<31:24>(v2939)
  t373 = extract<23:16>(v2939)
  t374 = extract<15:8>(v2939)
  t375 = extract<63:56>(v2973)
  t376 = extract<55:48>(v2973)
  t377 = extract<47:40>(v2973)
  t378 = extract<39:32>(v2973)
  t379 = extract<31:24>(v2973)
  t380 = extract<23:16>(v2973)
  t381 = extract<15:8>(v2973)
  t382 = extract<63:56>(v2986)
  t383 = extract<55:48>(v2986)
  t384 = extract<47:40>(v2986)
  t385 = extract<39:32>(v2986)
  t386 = extract<31:24>(v2986)
  t387 = extract<23:16>(v2986)
  t388 = extract<15:8>(v2986)
  t389 = extract<63:56>(v3014)
  t390 = extract<55:48>(v3014)
  t391 = extract<47:40>(v3014)
  t392 = extract<39:32>(v3014)
  t393 = extract<31:24>(v3014)
  t394 = extract<23:16>(v3014)
  t395 = extract<15:8>(v3014)
  t396 = extract<63:56>(v3053)
  t397 = extract<55:48>(v3053)
  t398 = extract<47:40>(v3053)
  t399 = extract<39:32>(v3053)
  t400 = extract<31:24>(v3053)
  t401 = extract<23:16>(v3053)
  t402 = extract<15:8>(v3053)
  t403 = extract<63:56>(v2805)
  t404 = extract<55:48>(v2805)
  t405 = extract<47:40>(v2805)
  t406 = extract<39:32>(v2805)
  t407 = extract<31:24>(v2805)
  t408 = extract<23:16>(v2805)
  t409 = extract<15:8>(v2805)
  t410 = extract<63:56>(v3357)
  t411 = extract<55:48>(v3357)
  t412 = extract<47:40>(v3357)
  t413 = extract<39:32>(v3357)
  t414 = extract<31:24>(v3357)
  t415 = extract<23:16>(v3357)
  t416 = extract<15:8>(v3357)
  t417 = extract<31:0>(v2986)
  t418 = extract<63:56>(v4163)
  t419 = extract<55:48>(v4163)
  t420 = extract<47:40>(v4163)
  t421 = extract<39:32>(v4163)
  t422 = extract<31:24>(v4163)
  t423 = extract<23:16>(v4163)
  t424 = extract<15:8>(v4163)
  t425 = ((v4168 == 1) ? 0x1 : 0x0)
  t426 = extract<31:0>(v4181)
  t427 = extract<63:56>(v4263)
  t428 = extract<55:48>(v4263)
  t429 = extract<47:40>(v4263)
  t430 = extract<39:32>(v4263)
  t431 = extract<31:24>(v4263)
  t432 = extract<23:16>(v4263)
  t433 = extract<15:8>(v4263)
  t434 = extract<31:0>(v4283)
  t435 = (v4347 & extract<31:0>(v4181))
  t436 = extract<63:56>(v4367)
  t437 = extract<55:48>(v4367)
  t438 = extract<47:40>(v4367)
  t439 = extract<39:32>(v4367)
  t440 = extract<31:24>(v4367)
  t441 = extract<23:16>(v4367)
  t442 = extract<15:8>(v4367)
  t443 = ((v4372 == 1) ? 0x1 : 0x0)
  t444 = extract<31:0>(v4387)
  t445 = (v4350 & extract<31:0>(v4387))
  t446 = extract<63:56>(v4404)
  t447 = extract<55:48>(v4404)
  t448 = extract<47:40>(v4404)
  t449 = extract<39:32>(v4404)
  t450 = extract<31:24>(v4404)
  t451 = extract<23:16>(v4404)
  t452 = extract<15:8>(v4404)
  t453 = extract<63:56>(v4439)
  t454 = extract<55:48>(v4439)
  t455 = extract<47:40>(v4439)
  t456 = extract<39:32>(v4439)
  t457 = extract<31:24>(v4439)
  t458 = extract<23:16>(v4439)
  t459 = extract<15:8>(v4439)
  t460 = extract<63:56>(v4758)
  t461 = extract<55:48>(v4758)
  t462 = extract<47:40>(v4758)
  t463 = extract<39:32>(v4758)
  t464 = extract<31:24>(v4758)
  t465 = extract<23:16>(v4758)
  t466 = extract<15:8>(v4758)
  t467 = (v4396 & 0x1)
  t468 = extract<63:56>(v4997)
  t469 = extract<55:48>(v4997)
  t470 = extract<47:40>(v4997)
  t471 = extract<39:32>(v4997)
  t472 = extract<31:24>(v4996)
  t473 = extract<23:16>(v4996)
  t474 = extract<15:8>(v4996)
  t475 = (v5086 - v5093)
  t476 = (((v5024 == 1) ? 0x1 : 0x0) & 0x1)
  t477 = zext<?>(v5152)
  t478 = (extract<31:0>(v5110) & v5153)
  t479 = extract<63:56>(v5157)
  t480 = extract<55:48>(v5157)
  t481 = extract<47:40>(v5157)
  t482 = extract<39:32>(v5157)
  t483 = extract<31:24>(v5156)
  t484 = extract<23:16>(v5156)
  t485 = extract<15:8>(v5156)
  t486 = extract<63:56>(v5188)
  t487 = extract<55:48>(v5188)
  t488 = extract<47:40>(v5188)
  t489 = extract<39:32>(v5188)
  t490 = extract<31:24>(v5188)
  t491 = extract<23:16>(v5188)
  t492 = extract<15:8>(v5188)
  t493 = (extract<31:0>(v5549) & 0x1)
  t494 = extract<63:56>(v5699)
  t495 = extract<55:48>(v5699)
  t496 = extract<47:40>(v5699)
  t497 = extract<39:32>(v5699)
  t498 = extract<31:24>(v5699)
  t499 = extract<23:16>(v5699)
  t500 = extract<15:8>(v5699)
  t501 = extract<63:56>(v6217)
  t502 = extract<55:48>(v6217)
  t503 = extract<47:40>(v6217)
  t504 = extract<39:32>(v6217)
  t505 = extract<31:24>(v6217)
  t506 = extract<23:16>(v6217)
  t507 = extract<15:8>(v6217)
  t508 = extract<63:56>(v6387)
  t509 = extract<55:48>(v6387)
  t510 = extract<47:40>(v6387)
  t511 = extract<39:32>(v6387)
  t512 = extract<31:24>(v6387)
  t513 = extract<23:16>(v6387)
  t514 = extract<15:8>(v6387)
  t515 = extract<63:56>(v5688)
  t516 = extract<55:48>(v5688)
  t517 = extract<47:40>(v5688)
  t518 = extract<39:32>(v5688)
  t519 = extract<31:24>(v5687)
  t520 = extract<23:16>(v5687)
  t521 = extract<15:8>(v5687)
  t522 = (extract<31:0>(v6765) | 0x4ac46153)
  t523 = (v6788 & 0x1)
  t524 = (extract<31:0>(v6799) & extract<31:0>(v4387))
  t525 = (v6801 & v6791)
  t526 = (v6809 | 0x1)
  t527 = (v6769 & 0x1)
  t528 = (v6839 | v5156)
  t529 = extract<63:56>(v6985)
  t530 = extract<55:48>(v6985)
  t531 = extract<47:40>(v6985)
  t532 = extract<39:32>(v6985)
  t533 = extract<31:24>(v6985)
  t534 = extract<23:16>(v6985)
  t535 = extract<15:8>(v6985)
  t536 = extract<63:56>(v6998)
  t537 = extract<55:48>(v6998)
  t538 = extract<47:40>(v6998)
  t539 = extract<39:32>(v6998)
  t540 = extract<31:24>(v6998)
  t541 = extract<23:16>(v6998)
  t542 = extract<15:8>(v6998)
  t543 = extract<63:56>(v6587)
  t544 = extract<55:48>(v6587)
  t545 = extract<47:40>(v6587)
  t546 = extract<39:32>(v6587)
  t547 = extract<31:24>(v6587)
  t548 = extract<23:16>(v6587)
  t549 = extract<15:8>(v6587)
  t550 = extract<63:56>(v6621)
  t551 = extract<55:48>(v6621)
  t552 = extract<47:40>(v6621)
  t553 = extract<39:32>(v6621)
  t554 = extract<31:24>(v6621)
  t555 = extract<23:16>(v6621)
  t556 = extract<15:8>(v6621)
  t557 = extract<63:56>(v6674)
  t558 = extract<55:48>(v6674)
  t559 = extract<47:40>(v6674)
  t560 = extract<39:32>(v6674)
  t561 = extract<31:24>(v6674)
  t562 = extract<23:16>(v6674)
  t563 = extract<15:8>(v6674)
  t564 = extract<63:56>(v6757)
  t565 = extract<55:48>(v6757)
  t566 = extract<47:40>(v6757)
  t567 = extract<39:32>(v6757)
  t568 = extract<31:24>(v6757)
  t569 = extract<23:16>(v6757)
  t570 = extract<15:8>(v6757)
  t571 = extract<63:56>(v6947)
  t572 = extract<55:48>(v6947)
  t573 = extract<47:40>(v6947)
  t574 = extract<39:32>(v6947)
  t575 = extract<31:24>(v6947)
  t576 = extract<23:16>(v6947)
  t577 = extract<15:8>(v6947)
  t578 = extract<63:56>(v6939)
  t579 = extract<55:48>(v6939)
  t580 = extract<47:40>(v6939)
  t581 = extract<39:32>(v6939)
  t582 = extract<31:24>(v6939)
  t583 = extract<23:16>(v6939)
  t584 = extract<15:8>(v6939)
  t585 = ((v6981 == 0) ? 0x1 : 0x0)
  t586 = zext<?>(v7088)
  t587 = extract<63:56>(v7173)
  t588 = extract<55:48>(v7173)
  t589 = extract<47:40>(v7173)
  t590 = extract<39:32>(v7173)
  t591 = extract<31:24>(v7173)
  t592 = extract<23:16>(v7173)
  t593 = extract<15:8>(v7173)
  t594 = extract<63:56>(v7246)
  t595 = extract<55:48>(v7246)
  t596 = extract<47:40>(v7246)
  t597 = extract<39:32>(v7246)
  t598 = extract<31:24>(v7246)
  t599 = extract<23:16>(v7246)
  t600 = extract<15:8>(v7246)
  t601 = concat(v7056, v7057, v7058, v7059, v7060, v7061, v7062, v7063, v7067, v7068, v7069, v7070, v7071, v7072, v7073, v7074)
  t602 = extract<63:56>(v7389)
  t603 = extract<55:48>(v7389)
  t604 = extract<47:40>(v7389)
  t605 = extract<39:32>(v7389)
  t606 = extract<31:24>(v7389)
  t607 = extract<23:16>(v7389)
  t608 = extract<15:8>(v7389)
  t609 = extract<63:56>(v7419)
  t610 = extract<55:48>(v7419)
  t611 = extract<47:40>(v7419)
  t612 = extract<39:32>(v7419)
  t613 = extract<31:24>(v7419)
  t614 = extract<23:16>(v7419)
  t615 = extract<15:8>(v7419)
  t616 = extract<7:0>(v7561)
  t617 = (0x2 * extract<7:0>(v7561))
  t618 = (0x3 * extract<7:0>(v7561))
  t619 = (0x4 * extract<7:0>(v7561))
  t620 = (0x5 * extract<7:0>(v7561))
  t621 = (0x6 * extract<7:0>(v7561))
  t622 = (0x7 * extract<7:0>(v7561))
  t623 = (0x8 * extract<7:0>(v7561))
  t624 = (0x9 * extract<7:0>(v7561))
  t625 = (0xa * extract<7:0>(v7561))
  t626 = (0xb * extract<7:0>(v7561))
  t627 = (0xc * extract<7:0>(v7561))
  t628 = (0xd * extract<7:0>(v7561))
  t629 = (0xe * extract<7:0>(v7561))
  t630 = (0xf * extract<7:0>(v7561))
  t631 = (0x10 * extract<7:0>(v7561))
  t632 = (0x11 * extract<7:0>(v7561))
  t633 = (0x12 * extract<7:0>(v7561))
  t634 = (0x13 * extract<7:0>(v7561))
  t635 = (0x14 * extract<7:0>(v7561))
  t636 = (0x15 * extract<7:0>(v7561))
  t637 = (0x16 * extract<7:0>(v7561))
  t638 = (0x17 * extract<7:0>(v7561))
  t639 = (0x18 * extract<7:0>(v7561))
  t640 = (0x19 * extract<7:0>(v7561))
  t641 = (0x1a * extract<7:0>(v7561))
  t642 = (0x1b * extract<7:0>(v7561))
  t643 = (0x1c * extract<7:0>(v7561))
  t644 = (0x1d * extract<7:0>(v7561))
  t645 = (0x1e * extract<7:0>(v7561))
  t646 = (0x1f * extract<7:0>(v7561))
  t647 = (0x20 * extract<7:0>(v7561))
  t648 = (0x21 * extract<7:0>(v7561))
  t649 = (0x22 * extract<7:0>(v7561))
  t650 = (0x23 * extract<7:0>(v7561))
  t651 = (0x24 * extract<7:0>(v7561))
  t652 = (0x25 * extract<7:0>(v7561))
  t653 = (0x26 * extract<7:0>(v7561))
  t654 = (0x27 * extract<7:0>(v7561))
  t655 = (0x28 * extract<7:0>(v7561))
  t656 = (0x29 * extract<7:0>(v7561))
  t657 = (0x2a * extract<7:0>(v7561))
  t658 = (0x2b * extract<7:0>(v7561))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14023fbdb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140af815b: mov rbp, rsp
    rbp = v2770;

    // 0x140af8165: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140af8171: mov r10, qword ptr [r12 + 0x150]
    r10 = v2403;

    // 0x140af8179: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x140af81ad: mov rax, rcx
    rax = v2842;

    // 0x140af81b0: mov r14, rcx
    r14 = v2842;

    // 0x140af81b3: sub rax, r10
    rax = t1;

    // 0x140af81b6: mov rcx, r8
    rcx = v2840;

    // 0x140af81b9: imul rcx, rax
    rcx = v2848;

    // 0x140af820a: add rsi, qword ptr [r12 + 0xe8]
    rsi = t2;

    // 0x140af821d: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x140af8228: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x140af8231: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140af823d: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x140af8245: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x140af8251: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x140af827b: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x140af828a: mov rbx, qword ptr [r12 + 8]
    rbx = v2048;

    // 0x140af82a6: sub rax, rcx
    rax = t3;

    // 0x140af82b3: add rdx, rax
    rdx = t4;

    // 0x140af82b6: imul rdx, r8
    rdx = v3117;

    // 0x140af82ba: add rcx, r10
    rcx = t5;

    // 0x140af82bd: add rcx, rdx
    rcx = t6;

    // 0x140af830e: mov rdi, r14
    rdi = v2846;

    // 0x140af8317: sub rdx, rsi
    rdx = v3223;

    // 0x140af831d: mov r14, r9
    r14 = v2999;

    // 0x140af8320: add rcx, rsi
    rcx = v3239;

    // 0x140af8323: imul rdx, r8
    rdx = v3231;

    // 0x140af8375: add rcx, rsi
    rcx = v3297;

    // 0x140af8392: add rbx, rax
    rbx = t7;

    // 0x140af839c: imul r10, r8
    r10 = v3347;

    // 0x140af83c6: sub rdx, rsi
    rdx = v3413;

    // 0x140af83d2: imul rdx, rax
    rdx = v3429;

    // 0x140af83d6: mov rbx, rax
    rbx = v3411;

    // 0x140af8433: mov rsi, rax
    rsi = v3498;

    // 0x140af8436: imul rsi, r8
    rsi = v3542;

    // 0x140af8498: add rdx, rsi
    rdx = v3593;

    // 0x140af84ae: sub rcx, rsi
    rcx = v3662;

    // 0x140af84b5: imul r10, r8
    r10 = v3654;

    // 0x140af84c6: imul rcx, rbx
    rcx = v3693;

    // 0x140af84f2: sub rcx, rsi
    rcx = v3765;

    // 0x140af84fc: add rax, rsi
    rax = v3792;

    // 0x140af84ff: imul rcx, r8
    rcx = v3773;

    // 0x140af8555: imul rcx, rax
    rcx = v3888;

    // 0x140af8570: mov r8, r14
    r8 = v3247;

    // 0x140af858d: mov edi, dword ptr [rbp - 0x20]
    rdi = t8;

    // 0x140af859a: mov r13, rdi
    r13 = v3989;

    // 0x140af859d: xor r13, rax
    r13 = t9;

    // 0x140af85a0: imul r13, rax
    r13 = t10;

    // 0x140af85a4: mov rcx, r13
    rcx = v4002;

    // 0x140af85a7: shr rcx, 0x3c
    rcx = t11;

    // 0x140af85ab: mov r10, r13
    r10 = v4002;

    // 0x140af85ae: shr r10, 0x20
    r10 = t12;

    // 0x140af85b2: shr r10, cl
    r10 = t13;

    // 0x140af85b5: xor r10, r13
    r10 = t14;

    // 0x140af85c2: mov rsi, rdi
    rsi = v3989;

    // 0x140af85c5: xor rsi, r13
    rsi = t15;

    // 0x140af85c8: imul rsi, r13
    rsi = t16;

    // 0x140af85cc: mov rcx, rsi
    rcx = v4049;

    // 0x140af85cf: shr rcx, 0x3c
    rcx = t17;

    // 0x140af85d3: mov r9, rsi
    r9 = v4049;

    // 0x140af85d6: shr r9, 0x20
    r9 = t18;

    // 0x140af85da: shr r9, cl
    r9 = t19;

    // 0x140af85dd: imul r10, rax
    r10 = t20;

    // 0x140af85e1: xor r9, rsi
    r9 = t21;

    // 0x140af85e4: imul r9, r13
    r9 = t22;

    // 0x140af85fe: xor r9, r10
    r9 = t23;

    // 0x140af860d: xor rcx, r9
    rcx = t24;

    // 0x140af8617: sete bl
    rbx = t25;

    // 0x140af8627: mov r9, rdi
    r9 = v3989;

    // 0x140af862a: xor r9, rsi
    r9 = t26;

    // 0x140af862d: imul r9, rsi
    r9 = t27;

    // 0x140af8631: mov rcx, r9
    rcx = v4201;

    // 0x140af8634: shr rcx, 0x3c
    rcx = t28;

    // 0x140af8638: mov r13, r9
    r13 = v4201;

    // 0x140af863b: shr r13, 0x20
    r13 = t29;

    // 0x140af863f: shr r13, cl
    r13 = t30;

    // 0x140af864f: xor r13, r9
    r13 = t31;

    // 0x140af8652: imul r13, rsi
    r13 = t32;

    // 0x140af8656: xor r13, r10
    r13 = t33;

    // 0x140af8665: xor rax, r13
    rax = t34;

    // 0x140af866f: sete cl
    rcx = t35;

    // 0x140af8672: mov r9, rcx
    r9 = v4281;

    // 0x140af8686: mov rdx, rdi
    rdx = v3989;

    // 0x140af8689: xor rdx, rax
    rdx = t36;

    // 0x140af868c: imul rdx, rax
    rdx = t37;

    // 0x140af8690: mov rcx, rdx
    rcx = v4307;

    // 0x140af8693: shr rcx, 0x3c
    rcx = t38;

    // 0x140af8697: mov rsi, rdx
    rsi = v4307;

    // 0x140af869a: shr rsi, 0x20
    rsi = t39;

    // 0x140af869e: shr rsi, cl
    rsi = t40;

    // 0x140af86a1: xor rsi, rdx
    rsi = t41;

    // 0x140af86a4: imul rsi, rax
    rsi = t42;

    // 0x140af86a8: mov r13d, r9d
    r13 = t43;

    // 0x140af86ab: and r13d, ebx
    r13 = t44;

    // 0x140af86ae: xor rsi, r10
    rsi = t45;

    // 0x140af86bb: xor rax, rsi
    rax = t46;

    // 0x140af86ca: sete al
    rax = t47;

    // 0x140af86d0: and r13d, eax
    r13 = t48;

    // 0x140af86d3: imul r14, r13
    r14 = t49;

    // 0x140af86ef: sub rax, r14
    rax = t50;

    // 0x140af86f2: imul rax, qword ptr [rbp - 0x50]
    rax = v4431;

    // 0x140af873c: imul rax, r13
    rax = t51;

    // 0x140af8740: add rax, rcx
    rax = t52;

    // 0x140af8748: sub rax, rcx
    rax = v4523;

    // 0x140af874b: mov r15, qword ptr [rbp - 0x58]
    r15 = v2840;

    // 0x140af874f: imul rax, r15
    rax = v4535;

    // 0x140af8763: sub rsi, rcx
    rsi = v4558;

    // 0x140af8766: sub rsi, rax
    rsi = t53;

    // 0x140af8773: add r8, rsi
    r8 = t54;

    // 0x140af877a: add r12, rcx
    r12 = v4592;

    // 0x140af877d: add r12, rax
    r12 = t55;

    // 0x140af8780: mov r14, qword ptr [rbp - 0x68]
    r14 = v3457;

    // 0x140af8784: imul r8, r14
    r8 = v4584;

    // 0x140af8788: add r12, r8
    r12 = t56;

    // 0x140af878b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2792;

    // 0x140af878f: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2805;

    // 0x140af8793: sub rcx, rdx
    rcx = t57;

    // 0x140af87a3: add rsi, rcx
    rsi = t58;

    // 0x140af87b0: add rax, rsi
    rax = t59;

    // 0x140af87c0: add rsi, rcx
    rsi = t60;

    // 0x140af87c3: imul rax, r15
    rax = v4661;

    // 0x140af87c7: sub rsi, rax
    rsi = t61;

    // 0x140af87d4: add rbx, rsi
    rbx = t62;

    // 0x140af87d7: add rax, rdx
    rax = t63;

    // 0x140af87e4: xor rdi, rsi
    rdi = t64;

    // 0x140af87e7: imul rdi, rsi
    rdi = t65;

    // 0x140af87eb: mov rcx, rdi
    rcx = v4725;

    // 0x140af87ee: shr rcx, 0x3c
    rcx = t66;

    // 0x140af87f2: mov r8, rdi
    r8 = v4725;

    // 0x140af87f5: shr r8, 0x20
    r8 = t67;

    // 0x140af87f9: shr r8, cl
    r8 = t68;

    // 0x140af87fc: imul rbx, r14
    rbx = v4700;

    // 0x140af8800: add rbx, rax
    rbx = t69;

    // 0x140af880a: xor r8, rdi
    r8 = t70;

    // 0x140af880d: imul r8, rsi
    r8 = t71;

    // 0x140af8811: xor r8, r10
    r8 = t72;

    // 0x140af881e: add rax, r8
    rax = t73;

    // 0x140af882b: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3014;

    // 0x140af882f: mov rdi, rdx
    rdi = v4807;

    // 0x140af8832: xor rdi, r8
    rdi = t74;

    // 0x140af8835: imul rdi, r8
    rdi = t75;

    // 0x140af8839: mov rcx, rdi
    rcx = v4818;

    // 0x140af883c: shr rcx, 0x3c
    rcx = t76;

    // 0x140af8840: mov rsi, rdi
    rsi = v4818;

    // 0x140af8843: shr rsi, 0x20
    rsi = t77;

    // 0x140af8847: shr rsi, cl
    rsi = t78;

    // 0x140af884a: xor rsi, rdi
    rsi = t79;

    // 0x140af8857: mov r10, rdx
    r10 = v4807;

    // 0x140af885a: mov rbx, rdx
    rbx = v4807;

    // 0x140af885d: xor r10, r9
    r10 = t80;

    // 0x140af8860: imul r10, r9
    r10 = t81;

    // 0x140af8864: mov rcx, r10
    rcx = v4867;

    // 0x140af8867: shr rcx, 0x3c
    rcx = t82;

    // 0x140af886b: mov rdi, r10
    rdi = v4867;

    // 0x140af886e: shr rdi, 0x20
    rdi = t83;

    // 0x140af8872: shr rdi, cl
    rdi = t84;

    // 0x140af8875: imul rsi, r8
    rsi = t85;

    // 0x140af8879: xor rdi, r10
    rdi = t86;

    // 0x140af887c: imul rdi, r9
    rdi = t87;

    // 0x140af8880: xor rsi, rdi
    rsi = t88;

    // 0x140af888d: mov r9, rdx
    r9 = v4807;

    // 0x140af8890: xor r9, r8
    r9 = t89;

    // 0x140af8893: imul r9, r8
    r9 = t90;

    // 0x140af8897: mov rcx, r9
    rcx = v4929;

    // 0x140af889a: shr rcx, 0x3c
    rcx = t91;

    // 0x140af889e: mov r10, r9
    r10 = v4929;

    // 0x140af88a1: shr r10, 0x20
    r10 = t92;

    // 0x140af88a5: shr r10, cl
    r10 = t93;

    // 0x140af88b2: xor rcx, rsi
    rcx = t94;

    // 0x140af88b5: xor r10, r9
    r10 = t95;

    // 0x140af88b8: imul r10, r8
    r10 = t96;

    // 0x140af88bc: xor r10, rdi
    r10 = t97;

    // 0x140af88c9: xor rsi, r10
    rsi = t98;

    // 0x140af88cc: mov rdx, r15
    rdx = v4543;

    // 0x140af88cf: and r13d, edx
    r13 = t99;

    // 0x140af88d9: imul rax, r13
    rax = t100;

    // 0x140af88dd: or rsi, rcx
    rsi = t101;

    // 0x140af88e0: sete sil
    rsi = t102;

    // 0x140af88ee: mov r9, rbx
    r9 = v4858;

    // 0x140af88f1: xor r9, r8
    r9 = t103;

    // 0x140af88f4: imul r9, r8
    r9 = t104;

    // 0x140af88f8: mov rcx, r9
    rcx = v5039;

    // 0x140af88fb: shr rcx, 0x3c
    rcx = t105;

    // 0x140af88ff: mov r10, r9
    r10 = v5039;

    // 0x140af8902: shr r10, 0x20
    r10 = t106;

    // 0x140af8906: shr r10, cl
    r10 = t107;

    // 0x140af8909: xor r10, r9
    r10 = t108;

    // 0x140af890c: imul r10, r8
    r10 = t109;

    // 0x140af8910: and sil, dl
    rsi = t110;

    // 0x140af8913: xor r10, rdi
    r10 = t111;

    // 0x140af8925: sete dl
    rdx = t112;

    // 0x140af8932: mov r10, rbx
    r10 = v4858;

    // 0x140af8935: xor r10, r8
    r10 = t113;

    // 0x140af8938: imul r10, r8
    r10 = t114;

    // 0x140af893c: mov rcx, r10
    rcx = v5123;

    // 0x140af893f: shr rcx, 0x3c
    rcx = t115;

    // 0x140af8943: mov r9, r10
    r9 = v5123;

    // 0x140af8946: shr r9, 0x20
    r9 = t116;

    // 0x140af894a: shr r9, cl
    r9 = t117;

    // 0x140af894d: movzx ecx, sil
    rcx = t118;

    // 0x140af8951: and edx, ecx
    rdx = t119;

    // 0x140af8953: mov rbx, rdx
    rbx = v5157;

    // 0x140af895d: xor r9, r10
    r9 = t120;

    // 0x140af8960: imul r9, r8
    r9 = t121;

    // 0x140af8964: xor r9, rdi
    r9 = t122;

    // 0x140af896e: mov rcx, r9
    rcx = v5188;

    // 0x140af8971: sub rcx, rax
    rcx = t123;

    // 0x140af897e: add rdi, rcx
    rdi = t124;

    // 0x140af898b: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2973;

    // 0x140af898f: mov r10, rdx
    r10 = v5228;

    // 0x140af8992: xor r10, r8
    r10 = t125;

    // 0x140af8995: imul r10, r8
    r10 = t126;

    // 0x140af8999: mov rcx, r10
    rcx = v5239;

    // 0x140af899c: shr rcx, 0x3c
    rcx = t127;

    // 0x140af89a0: mov rsi, r10
    rsi = v5239;

    // 0x140af89a3: shr rsi, 0x20
    rsi = t128;

    // 0x140af89a7: shr rsi, cl
    rsi = t129;

    // 0x140af89aa: imul rdi, rbx
    rdi = t130;

    // 0x140af89ae: add rdi, rax
    rdi = t131;

    // 0x140af89b1: xor rsi, r10
    rsi = t132;

    // 0x140af89b4: imul rsi, r8
    rsi = t133;

    // 0x140af89c2: mov r10, rdx
    r10 = v5228;

    // 0x140af89c5: xor r10, r8
    r10 = t134;

    // 0x140af89c8: imul r10, r8
    r10 = t135;

    // 0x140af89cc: mov rcx, r10
    rcx = v5302;

    // 0x140af89cf: shr rcx, 0x3c
    rcx = t136;

    // 0x140af89d3: mov rax, r10
    rax = v5302;

    // 0x140af89d6: shr rax, 0x20
    rax = t137;

    // 0x140af89da: shr rax, cl
    rax = t138;

    // 0x140af89dd: xor rax, r10
    rax = t139;

    // 0x140af89e0: imul rax, r8
    rax = t140;

    // 0x140af89e4: xor rsi, rax
    rsi = t141;

    // 0x140af89f1: mov r10, rdx
    r10 = v5228;

    // 0x140af89f4: xor r10, r8
    r10 = t142;

    // 0x140af89f7: imul r10, r8
    r10 = t143;

    // 0x140af89fb: mov rcx, r10
    rcx = v5360;

    // 0x140af89fe: shr rcx, 0x3c
    rcx = t144;

    // 0x140af8a02: mov rbx, r10
    rbx = v5360;

    // 0x140af8a05: shr rbx, 0x20
    rbx = t145;

    // 0x140af8a09: shr rbx, cl
    rbx = t146;

    // 0x140af8a16: xor rcx, rsi
    rcx = t147;

    // 0x140af8a19: xor rbx, r10
    rbx = t148;

    // 0x140af8a1c: imul rbx, r8
    rbx = t149;

    // 0x140af8a20: xor rbx, rax
    rbx = t150;

    // 0x140af8a2d: xor r8, rbx
    r8 = t151;

    // 0x140af8a30: or r8, rcx
    r8 = t152;

    // 0x140af8a3d: mov r10, rdx
    r10 = v5228;

    // 0x140af8a40: xor r10, rsi
    r10 = t153;

    // 0x140af8a43: imul r10, rsi
    r10 = t154;

    // 0x140af8a47: mov rcx, r10
    rcx = v5443;

    // 0x140af8a4a: shr rcx, 0x3c
    rcx = t155;

    // 0x140af8a4e: mov rbx, r10
    rbx = v5443;

    // 0x140af8a51: shr rbx, 0x20
    rbx = t156;

    // 0x140af8a55: shr rbx, cl
    rbx = t157;

    // 0x140af8a58: xor rbx, r10
    rbx = t158;

    // 0x140af8a5b: imul rbx, rsi
    rbx = t159;

    // 0x140af8a5f: xor rbx, rax
    rbx = t160;

    // 0x140af8a6c: xor rcx, rbx
    rcx = t161;

    // 0x140af8a83: sub rsi, rdi
    rsi = t162;

    // 0x140af8a86: imul rsi, r9
    rsi = v5521;

    // 0x140af8a8d: or rcx, r8
    rcx = t163;

    // 0x140af8a90: sete r9b
    r9 = t164;

    // 0x140af8a94: mov r10, r9
    r10 = v5547;

    // 0x140af8aa8: xor rdx, r8
    rdx = t165;

    // 0x140af8aab: imul rdx, r8
    rdx = t166;

    // 0x140af8aaf: mov rcx, rdx
    rcx = v5571;

    // 0x140af8ab2: shr rcx, 0x3c
    rcx = t167;

    // 0x140af8ab6: mov rbx, rdx
    rbx = v5571;

    // 0x140af8ab9: shr rbx, 0x20
    rbx = t168;

    // 0x140af8abd: shr rbx, cl
    rbx = t169;

    // 0x140af8aca: mov r9, qword ptr [rbp - 0x38]
    r9 = v3812;

    // 0x140af8ace: mov r13, qword ptr [rbp - 0x30]
    r13 = v3850;

    // 0x140af8ad6: xor rbx, rdx
    rbx = t170;

    // 0x140af8ad9: imul rbx, r8
    rbx = t171;

    // 0x140af8add: xor rbx, rax
    rbx = t172;

    // 0x140af8ae0: sub rbx, rdi
    rbx = t173;

    // 0x140af8ae3: sub rbx, rsi
    rbx = t174;

    // 0x140af8af0: add rax, rbx
    rax = t175;

    // 0x140af8af3: add rdi, qword ptr [rbp - 0xa0]
    rdi = t176;

    // 0x140af8afa: add rdi, rsi
    rdi = t177;

    // 0x140af8b07: add rcx, rdi
    rcx = t178;

    // 0x140af8b0a: and r10d, r14d
    r10 = t179;

    // 0x140af8b0d: imul rax, r10
    rax = t180;

    // 0x140af8b11: add rcx, rax
    rcx = t181;

    // 0x140af8b18: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3001;

    // 0x140af8b1c: mov rdi, rdx
    rdi = v5718;

    // 0x140af8b29: xor rdi, rsi
    rdi = v5722;

    // 0x140af8b30: mov rcx, rdi
    rcx = v5731;

    // 0x140af8b37: mov rax, rdi
    rax = v5731;

    // 0x140af8b41: mov r8, rdx
    r8 = v5718;

    // 0x140af8b4e: xor r8, rbx
    r8 = v5762;

    // 0x140af8b55: mov rcx, r8
    rcx = v5771;

    // 0x140af8b5c: mov r14, r8
    r14 = v5771;

    // 0x140af8b84: mov rdi, rdx
    rdi = v5718;

    // 0x140af8b91: xor rdi, r8
    rdi = v5840;

    // 0x140af8b98: mov rcx, rdi
    rcx = v5849;

    // 0x140af8b9f: mov rbx, rdi
    rbx = v5849;

    // 0x140af8bc0: mov rdi, rdx
    rdi = v5718;

    // 0x140af8bcd: xor rdi, rbx
    rdi = v5907;

    // 0x140af8bd4: mov rcx, rdi
    rcx = v5916;

    // 0x140af8bdb: mov r14, rdi
    r14 = v5916;

    // 0x140af8c1c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3930;

    // 0x140af8c20: mov rdx, qword ptr [rax + rcx]
    rdx = v5604;

    // 0x140af8c36: mov rsi, rdx
    rsi = v6017;

    // 0x140af8c42: mov r8, rax
    r8 = v6047;

    // 0x140af8c52: mov r14, rdx
    r14 = v6017;

    // 0x140af8c65: mov rsi, r13
    rsi = v6021;

    // 0x140af8c68: or rsi, rcx
    rsi = v6090;

    // 0x140af8c6f: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3357;

    // 0x140af8c76: imul rsi, rdi
    rsi = v6123;

    // 0x140af8c7a: mov rbx, rdx
    rbx = v6017;

    // 0x140af8c81: mov r15, rdx
    r15 = v6017;

    // 0x140af8ca4: mov r9, qword ptr [rbp - 0xe8]
    r9 = v4404;

    // 0x140af8cab: lea r8, [r9 + r8]
    r8 = t182;

    // 0x140af8caf: mov r9, qword ptr [rbp - 0xe0]
    r9 = v4439;

    // 0x140af8ccb: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4758;

    // 0x140af8cec: sub r14, rsi
    r14 = t183;

    // 0x140af8cef: add rax, r14
    rax = t184;

    // 0x140af8cf2: add rax, rbx
    rax = t185;

    // 0x140af8cf5: add r14, qword ptr [rbp - 0x20]
    r14 = t186;

    // 0x140af8cf9: mov r12, qword ptr [rbp - 0xd0]
    r12 = v4997;

    // 0x140af8d00: imul rax, r12
    rax = t187;

    // 0x140af8d04: add rsi, rax
    rsi = t188;

    // 0x140af8d07: sub rdi, rsi
    rdi = t189;

    // 0x140af8d0a: mov rcx, rdi
    rcx = v6301;

    // 0x140af8d0d: mov rbx, rdi
    rbx = v6301;

    // 0x140af8d10: mov r9, qword ptr [rbp - 0xc0]
    r9 = v5157;

    // 0x140af8d17: imul rcx, r9
    rcx = t190;

    // 0x140af8d1b: sub r14, rcx
    r14 = t191;

    // 0x140af8d1e: sub r14, rax
    r14 = t192;

    // 0x140af8d21: sub rbx, rcx
    rbx = t193;

    // 0x140af8d24: add rcx, rsi
    rcx = t194;

    // 0x140af8d27: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5501;

    // 0x140af8d2b: imul r14, rdi
    r14 = v6327;

    // 0x140af8d2f: sub rbx, r14
    rbx = t195;

    // 0x140af8d32: add rcx, r14
    rcx = t196;

    // 0x140af8d3f: add rax, rcx
    rax = t197;

    // 0x140af8d42: imul rbx, r10
    rbx = t198;

    // 0x140af8d46: add rax, rbx
    rax = t199;

    // 0x140af8d57: add r15, qword ptr [rbp - 0x120]
    r15 = t200;

    // 0x140af8d6b: mov r11, qword ptr [rbp - 0x80]
    r11 = v3001;

    // 0x140af8d6f: mov rax, r11
    rax = v6425;

    // 0x140af8d82: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6105;

    // 0x140af8d86: imul rbx, rax
    rbx = v6439;

    // 0x140af8d93: mov r14, r10
    r14 = v5688;

    // 0x140af8d9a: or r14, rdi
    r14 = t201;

    // 0x140af8d9d: mov rsi, r14
    rsi = v6490;

    // 0x140af8da0: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6090;

    // 0x140af8da4: or rsi, rdi
    rsi = t202;

    // 0x140af8da7: imul rdx, r12
    rdx = t203;

    // 0x140af8dab: or r14, r9
    r14 = t204;

    // 0x140af8db1: sub rax, rdx
    rax = t205;

    // 0x140af8db4: imul rax, r14
    rax = t206;

    // 0x140af8db8: or r14, r12
    r14 = t207;

    // 0x140af8dbb: or r12, r13
    r12 = v6287;

    // 0x140af8dbe: or r12, rsi
    r12 = t208;

    // 0x140af8dc1: or r12, r9
    r12 = t209;

    // 0x140af8dc4: imul r12, r15
    r12 = t210;

    // 0x140af8de4: add r15, r12
    r15 = t211;

    // 0x140af8df7: add rbx, rdx
    rbx = v6508;

    // 0x140af8dfa: add rbx, rax
    rbx = t212;

    // 0x140af8dfd: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2807;

    // 0x140af8e0f: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2805;

    // 0x140af8e13: sub rdx, rcx
    rdx = v6644;

    // 0x140af8e1c: or rax, r10
    rax = v5688;

    // 0x140af8e1f: imul rax, rdx
    rax = t213;

    // 0x140af8e23: add rax, rcx
    rax = v6670;

    // 0x140af8e26: mov r10, qword ptr [rbp - 0x70]
    r10 = v3014;

    // 0x140af8e2a: sub rsi, r10
    rsi = t214;

    // 0x140af8e3e: sub rdx, r10
    rdx = t215;

    // 0x140af8e41: sub rdx, rsi
    rdx = v6705;

    // 0x140af8e4e: add rcx, rdx
    rcx = t216;

    // 0x140af8e51: imul rcx, rdi
    rcx = v6723;

    // 0x140af8e55: add rcx, rsi
    rcx = v6731;

    // 0x140af8e58: lea rdx, [rcx + r10]
    rdx = t217;

    // 0x140af8e5c: neg rcx
    rcx = t218;

    // 0x140af8e5f: imul rcx, r14
    rcx = t219;

    // 0x140af8e63: add rcx, rdx
    rcx = t220;

    // 0x140af8e66: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v5547;

    // 0x140af8e6d: mov rsi, r8
    rsi = v6629;

    // 0x140af8e70: or edi, esi
    rdi = t221;

    // 0x140af8e72: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2840;

    // 0x140af8e78: mov r8, rsi
    r8 = v6779;

    // 0x140af8e7b: mov esi, dword ptr [rbp - 0x60]
    rsi = t222;

    // 0x140af8e7e: and esi, edx
    rsi = t223;

    // 0x140af8e80: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4281;

    // 0x140af8e87: and edx, dword ptr [rbp - 0x5c]
    rdx = t224;

    // 0x140af8e8a: and edx, esi
    rdx = t225;

    // 0x140af8e8c: or edx, r8d
    rdx = t226;

    // 0x140af8e8f: mov r14, qword ptr [rbp - 0x130]
    r14 = v3519;

    // 0x140af8e9a: mov r12, qword ptr [rbp - 0x128]
    r12 = v3498;

    // 0x140af8ea1: imul r12, rdx
    r12 = t227;

    // 0x140af8ea5: mov rdx, rdi
    rdx = v6770;

    // 0x140af8ea8: and edx, dword ptr [rbp - 0x68]
    rdx = t228;

    // 0x140af8eab: or edx, r9d
    rdx = t229;

    // 0x140af8eae: mov r8, rdx
    r8 = v6848;

    // 0x140af8eb1: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3040;

    // 0x140af8ebf: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3027;

    // 0x140af8ed3: sub rdx, r12
    rdx = t230;

    // 0x140af8ed6: mov r11, rdx
    r11 = v6879;

    // 0x140af8ed9: sbb rsi, r14
    rsi = t231;

    // 0x140af8ee6: add rdx, r11
    rdx = t232;

    // 0x140af8ee9: adc rsi, rdi
    rsi = t233;

    // 0x140af8eec: imul rsi, r8
    rsi = t234;

    // 0x140af8ef0: imul rdx, r8
    rdx = t235;

    // 0x140af8ef4: add r12, qword ptr [rbp - 0x90]
    r12 = t236;

    // 0x140af8efb: adc r14, qword ptr [rbp - 0x98]
    r14 = t237;

    // 0x140af8f02: add r12, rdx
    r12 = t238;

    // 0x140af8f05: adc r14, rsi
    r14 = t239;

    // 0x140af8f08: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4367;

    // 0x140af8f0f: or rdx, qword ptr [rbp - 0x118]
    rdx = t240;

    // 0x140af8f16: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3053;

    // 0x140af8f1d: mov r13, qword ptr [rbp - 0x40]
    r13 = v6194;

    // 0x140af8f21: sub rsi, r13
    rsi = t241;

    // 0x140af8f24: or rdx, qword ptr [rbp - 0x110]
    rdx = t242;

    // 0x140af8f2b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2673;

    // 0x140af8f2f: mov r11, qword ptr [rbp - 0x48]
    r11 = v5699;

    // 0x140af8f36: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6387;

    // 0x140af8f68: mov r12, rdx
    r12 = v6983;

    // 0x140af8f6b: setne al
    rax = t243;

    // 0x140af8f6e: or al, byte ptr [rbp - 1]
    rax = t243;

    // 0x140af8f71: movzx eax, al
    rax = t244;

    // 0x140af8f74: or rax, r9
    rax = t245;

    // 0x140af8f81: imul rcx, rax
    rcx = t246;

    // 0x140af8f8f: imul rdx, rax
    rdx = t247;

    // 0x140af8f93: mov r8, rsi
    r8 = v6968;

    // 0x140af8f96: imul rax, rsi
    rax = t248;

    // 0x140af8f9a: mov rdi, r10
    rdi = v6682;

    // 0x140af8f9d: sub rdi, r13
    rdi = t249;

    // 0x140af8fa0: lea rsi, [rax + r13]
    rsi = t250;

    // 0x140af8fa4: sub rdi, rax
    rdi = t251;

    // 0x140af8fa7: sub r8, rax
    r8 = t252;

    // 0x140af8faa: mov r10, qword ptr [rbp - 0x18]
    r10 = v5501;

    // 0x140af8fae: imul rdi, r10
    rdi = v7129;

    // 0x140af8fb2: add rsi, rdi
    rsi = t253;

    // 0x140af8fb5: sub r8, rdi
    r8 = t254;

    // 0x140af8fb8: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5688;

    // 0x140af8fbc: imul r8, rbx
    r8 = t255;

    // 0x140af8fc0: add r8, rsi
    r8 = t256;

    // 0x140af8fd5: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6105;

    // 0x140af8fd9: imul rax, rdi
    rax = v7192;

    // 0x140af8fe7: imul rsi, rdi
    rsi = v7200;

    // 0x140af8ff5: add rdi, qword ptr [rbp - 0xf0]
    rdi = t257;

    // 0x140af8ffc: add rdi, rsi
    rdi = t258;

    // 0x140af8fff: imul rdi, r9
    rdi = t259;

    // 0x140af9017: add rsi, rdi
    rsi = t260;

    // 0x140af902c: add rax, rdx
    rax = t261;

    // 0x140af902f: imul rax, r10
    rax = v7267;

    // 0x140af9033: sub rdx, rax
    rdx = t262;

    // 0x140af9040: add rsi, rdx
    rsi = t263;

    // 0x140af9043: imul rsi, rbx
    rsi = t264;

    // 0x140af9047: add rcx, qword ptr [rbp - 0x28]
    rcx = t265;

    // 0x140af904b: add rcx, rax
    rcx = t266;

    // 0x140af904e: add rcx, rsi
    rcx = t267;

    // 0x140af905b: add rax, rcx
    rax = t268;

    // 0x140af905e: add rax, r11
    rax = t269;

    // 0x140af9068: pop rbp
    rbp = v2057;

    // 0x14042b2e0: mov rsp, r12
    rsp = v7077;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6998;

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
    r9 = v6587;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6621;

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
    rbx = v6674;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6757;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t270;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7173;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14010e5c2: mov rax, rcx
    rax = v7369;

    // 0x14010e5c5: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14010e5cf: mov r9, rdx
    r9 = v7426;

    // 0x14010e5d2: imul r9, r8
    r9 = t271;

    // 0x14010e5d6: mov r10, r9
    r10 = v7486;

    // 0x14010e5d9: shr r10, 0x20
    r10 = t272;

    // 0x14010e5dd: mov rcx, r9
    rcx = v7486;

    // 0x14010e5e0: shr rcx, 0x3c
    rcx = t273;

    // 0x14010e5e4: shr r10, cl
    r10 = t274;

    // 0x14010e5e7: xor r10, r9
    r10 = t275;

    // 0x14010e5ea: imul r10, r8
    r10 = t276;

    // 0x14010e5ee: xor r10, rdx
    r10 = t277;

    // 0x14010e5f1: mov bl, byte ptr [rax + 8]
    rbx = t278;

    // 0x14010e5f4: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14010e607: imul rax, r10
    rax = t279;

    // 0x14010e615: xor rcx, rdx
    rcx = t280;

    // 0x14010e618: xor rcx, rax
    rcx = t281;

    // 0x14010e625: imul rax, r10
    rax = t282;

    // 0x14010e630: sub rdx, rax
    rdx = t283;

    // 0x14010e633: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t284;
    *(uint8_t*)0x7fff001fee4e = t285;
    *(uint8_t*)0x7fff001fee4d = t286;
    *(uint8_t*)0x7fff001fee4c = t287;
    *(uint8_t*)0x7fff001fee4b = t288;
    *(uint8_t*)0x7fff001fee4a = t289;
    *(uint8_t*)0x7fff001fee49 = t290;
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
    *(uint8_t*)0x7fff001fee77 = t291;
    *(uint8_t*)0x7fff001fee76 = t292;
    *(uint8_t*)0x7fff001fee75 = t293;
    *(uint8_t*)0x7fff001fee74 = t294;
    *(uint8_t*)0x7fff001fee73 = t295;
    *(uint8_t*)0x7fff001fee72 = t296;
    *(uint8_t*)0x7fff001fee71 = t297;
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
    *(uint8_t*)0x7fff001fee97 = t298;
    *(uint8_t*)0x7fff001fee96 = t299;
    *(uint8_t*)0x7fff001fee95 = t300;
    *(uint8_t*)0x7fff001fee94 = t301;
    *(uint8_t*)0x7fff001fee93 = t302;
    *(uint8_t*)0x7fff001fee92 = t303;
    *(uint8_t*)0x7fff001fee91 = t304;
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
    *(uint8_t*)0x7fff001feecf = t305;
    *(uint8_t*)0x7fff001feece = t306;
    *(uint8_t*)0x7fff001feecd = t307;
    *(uint8_t*)0x7fff001feecc = t308;
    *(uint8_t*)0x7fff001feecb = t309;
    *(uint8_t*)0x7fff001feeca = t310;
    *(uint8_t*)0x7fff001feec9 = t311;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t312;
    *(uint8_t*)0x7fff001fee26 = t313;
    *(uint8_t*)0x7fff001fee25 = t314;
    *(uint8_t*)0x7fff001fee24 = t315;
    *(uint8_t*)0x7fff001fee23 = t316;
    *(uint8_t*)0x7fff001fee22 = t317;
    *(uint8_t*)0x7fff001fee21 = t318;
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
    *(uint8_t*)0x7fff001fef2f = t319;
    *(uint8_t*)0x7fff001fef2e = t320;
    *(uint8_t*)0x7fff001fef2d = t321;
    *(uint8_t*)0x7fff001fef2c = t322;
    *(uint8_t*)0x7fff001fef2b = t323;
    *(uint8_t*)0x7fff001fef2a = t324;
    *(uint8_t*)0x7fff001fef29 = t325;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t326;
    *(uint8_t*)0x7fff001fef3e = t327;
    *(uint8_t*)0x7fff001fef3d = t328;
    *(uint8_t*)0x7fff001fef3c = t329;
    *(uint8_t*)0x7fff001fef3b = t330;
    *(uint8_t*)0x7fff001fef3a = t331;
    *(uint8_t*)0x7fff001fef39 = t332;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t333;
    *(uint8_t*)0x7fff001fef46 = t334;
    *(uint8_t*)0x7fff001fef45 = t335;
    *(uint8_t*)0x7fff001fef44 = t336;
    *(uint8_t*)0x7fff001fef43 = t337;
    *(uint8_t*)0x7fff001fef42 = t338;
    *(uint8_t*)0x7fff001fef41 = t339;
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
    *(uint8_t*)0x7fff001fef67 = t340;
    *(uint8_t*)0x7fff001fef66 = t341;
    *(uint8_t*)0x7fff001fef65 = t342;
    *(uint8_t*)0x7fff001fef64 = t343;
    *(uint8_t*)0x7fff001fef63 = t344;
    *(uint8_t*)0x7fff001fef62 = t345;
    *(uint8_t*)0x7fff001fef61 = t346;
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
    *(uint8_t*)0x7fff001fef97 = t347;
    *(uint8_t*)0x7fff001fef96 = t348;
    *(uint8_t*)0x7fff001fef95 = t349;
    *(uint8_t*)0x7fff001fef94 = t350;
    *(uint8_t*)0x7fff001fef93 = t351;
    *(uint8_t*)0x7fff001fef92 = t352;
    *(uint8_t*)0x7fff001fef91 = t353;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t354;
    *(uint8_t*)0x7fff001fef9e = t355;
    *(uint8_t*)0x7fff001fef9d = t356;
    *(uint8_t*)0x7fff001fef9c = t357;
    *(uint8_t*)0x7fff001fef9b = t358;
    *(uint8_t*)0x7fff001fef9a = t359;
    *(uint8_t*)0x7fff001fef99 = t360;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t361;
    *(uint8_t*)0x7fff001fefb6 = t362;
    *(uint8_t*)0x7fff001fefb5 = t363;
    *(uint8_t*)0x7fff001fefb4 = t364;
    *(uint8_t*)0x7fff001fefb3 = t365;
    *(uint8_t*)0x7fff001fefb2 = t366;
    *(uint8_t*)0x7fff001fefb1 = t367;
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

    // 0x1403e0f77: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14023fbec: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14023fbfd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140af815a: push rbp
    *(uint8_t*)0x7fff001fee37 = t340;
    *(uint8_t*)0x7fff001fee36 = t341;
    *(uint8_t*)0x7fff001fee35 = t342;
    *(uint8_t*)0x7fff001fee34 = t343;
    *(uint8_t*)0x7fff001fee33 = t344;
    *(uint8_t*)0x7fff001fee32 = t345;
    *(uint8_t*)0x7fff001fee31 = t346;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140af816d: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint8_t*)0x7fff001fee0b = 0x40;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x3d;
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x140af818b: cmp r11, rax
    *(bytes<0>*)<sym> = 0x48b77cf2f11fb05f;

    // 0x140af818e: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140af819f: cmp r11, rax
    *(bytes<0>*)<sym> = 0x48b77cf2f11fb060;

    // 0x140af81ca: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x8e;
    *(uint8_t*)0x7fff001fedae = 0xa9;
    *(uint8_t*)0x7fff001fedad = 0x9c;
    *(uint8_t*)0x7fff001fedac = 0x8d;
    *(uint8_t*)0x7fff001fedab = 0x15;
    *(uint8_t*)0x7fff001fedaa = 0x79;
    *(uint8_t*)0x7fff001feda9 = 0xa2;
    *(uint64_t*)0x7fff001feda8 = v2864;

    // 0x140af81e0: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0xa5;
    *(uint8_t*)0x7fff001feda6 = 0xcf;
    *(uint8_t*)0x7fff001feda5 = 0x6c;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0xdf;
    *(uint8_t*)0x7fff001feda2 = 0x88;
    *(uint8_t*)0x7fff001feda1 = 0xf4;
    *(uint64_t*)0x7fff001feda0 = v2891;

    // 0x140af81eb: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0xff;
    *(uint8_t*)0x7fff001fed9e = 0xff;
    *(uint8_t*)0x7fff001fed9d = 0xff;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0xff;
    *(uint8_t*)0x7fff001fed9a = 0xff;
    *(uint8_t*)0x7fff001fed99 = 0xff;
    *(uint64_t*)0x7fff001fed98 = v2910;

    // 0x140af8212: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t368;
    *(uint8_t*)0x7fff001fed16 = t369;
    *(uint8_t*)0x7fff001fed15 = t370;
    *(uint8_t*)0x7fff001fed14 = t371;
    *(uint8_t*)0x7fff001fed13 = t372;
    *(uint8_t*)0x7fff001fed12 = t373;
    *(uint8_t*)0x7fff001fed11 = t374;
    *(uint64_t*)0x7fff001fed10 = v2939;

    // 0x140af8221: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0xca;
    *(uint8_t*)0x7fff001fed96 = 0xc9;
    *(uint8_t*)0x7fff001fed95 = 0xbb;
    *(uint8_t*)0x7fff001fed94 = 0xfa;
    *(uint8_t*)0x7fff001fed93 = 0xeb;
    *(uint8_t*)0x7fff001fed92 = 0xd1;
    *(uint8_t*)0x7fff001fed91 = 0xf;
    *(uint64_t*)0x7fff001fed90 = v2960;

    // 0x140af822d: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t375;
    *(uint8_t*)0x7fff001fedee = t376;
    *(uint8_t*)0x7fff001feded = t377;
    *(uint8_t*)0x7fff001fedec = t378;
    *(uint8_t*)0x7fff001fedeb = t379;
    *(uint8_t*)0x7fff001fedea = t380;
    *(uint8_t*)0x7fff001fede9 = t381;
    *(uint64_t*)0x7fff001fede8 = v2973;

    // 0x140af8239: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t382;
    *(uint8_t*)0x7fff001fee16 = t383;
    *(uint8_t*)0x7fff001fee15 = t384;
    *(uint8_t*)0x7fff001fee14 = t385;
    *(uint8_t*)0x7fff001fee13 = t386;
    *(uint8_t*)0x7fff001fee12 = t387;
    *(uint8_t*)0x7fff001fee11 = t388;
    *(uint64_t*)0x7fff001fee10 = v2986;

    // 0x140af824d: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3001;

    // 0x140af8259: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t389;
    *(uint8_t*)0x7fff001fedc6 = t390;
    *(uint8_t*)0x7fff001fedc5 = t391;
    *(uint8_t*)0x7fff001fedc4 = t392;
    *(uint8_t*)0x7fff001fedc3 = t393;
    *(uint8_t*)0x7fff001fedc2 = t394;
    *(uint8_t*)0x7fff001fedc1 = t395;
    *(uint64_t*)0x7fff001fedc0 = v3014;

    // 0x140af8265: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3027;

    // 0x140af8274: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3040;

    // 0x140af8283: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t396;
    *(uint8_t*)0x7fff001fecee = t397;
    *(uint8_t*)0x7fff001feced = t398;
    *(uint8_t*)0x7fff001fecec = t399;
    *(uint8_t*)0x7fff001feceb = t400;
    *(uint8_t*)0x7fff001fecea = t401;
    *(uint8_t*)0x7fff001fece9 = t402;
    *(uint64_t*)0x7fff001fece8 = v3053;

    // 0x140af828f: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t403;
    *(uint8_t*)0x7fff001fedbe = t404;
    *(uint8_t*)0x7fff001fedbd = t405;
    *(uint8_t*)0x7fff001fedbc = t406;
    *(uint8_t*)0x7fff001fedbb = t407;
    *(uint8_t*)0x7fff001fedba = t408;
    *(uint8_t*)0x7fff001fedb9 = t409;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x140af82d7: mov word ptr [rdx + rcx], ax
    *(uint16_t*)0x7fff001fecd0 = 0xf3aa;

    // 0x140af8343: mov dword ptr [rsi + rcx], edx
    *(uint32_t*)0x7fff001fecd0 = 0xdf76f452;

    // 0x140af8395: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = t410;
    *(uint8_t*)0x7fff001fed2e = t411;
    *(uint8_t*)0x7fff001fed2d = t412;
    *(uint8_t*)0x7fff001fed2c = t413;
    *(uint8_t*)0x7fff001fed2b = t414;
    *(uint8_t*)0x7fff001fed2a = t415;
    *(uint8_t*)0x7fff001fed29 = t416;
    *(uint64_t*)0x7fff001fed28 = v3357;

    // 0x140af83aa: cmp r11, r9
    *(bytes<0>*)<sym> = 0x136e275d951af4a9;

    // 0x140af83ad: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140af83bd: cmp r11, r9
    *(bytes<0>*)<sym> = 0x136e275d951af4aa;

    // 0x140af8414: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x8b;
    *(uint8_t*)0x7fff001fed0e = 0xfb;
    *(uint8_t*)0x7fff001fed0d = 0xc2;
    *(uint8_t*)0x7fff001fed0c = 0x6c;
    *(uint8_t*)0x7fff001fed0b = 0xe0;
    *(uint8_t*)0x7fff001fed0a = 0xf9;
    *(uint8_t*)0x7fff001fed09 = 0x20;
    *(uint64_t*)0x7fff001fed08 = v3498;

    // 0x140af8428: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3519;

    // 0x140af8460: movdqu xmmword ptr [rdx + rcx], xmm1
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint128_t*)0x7fff001fecd0 = 0x31cb2e6ec082144e;

    // 0x140af8483: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v3180;

    // 0x140af84b1: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2840;

    // 0x140af84c2: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3457;

    // 0x140af84f5: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v3247;

    // 0x140af8506: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3812;

    // 0x140af8528: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3850;

    // 0x140af8551: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3905;

    // 0x140af855f: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3930;

    // 0x140af858d: mov edi, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t417;

    // 0x140af8610: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t418;
    *(uint8_t*)0x7fff001fed1e = t419;
    *(uint8_t*)0x7fff001fed1d = t420;
    *(uint8_t*)0x7fff001fed1c = t421;
    *(uint8_t*)0x7fff001fed1b = t422;
    *(uint8_t*)0x7fff001fed1a = t423;
    *(uint8_t*)0x7fff001fed19 = t424;
    *(uint64_t*)0x7fff001fed18 = v4163;

    // 0x140af861a: mov dword ptr [rbp - 0x60], ebx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = t425;
    *(uint32_t*)0x7fff001fedd0 = t426;

    // 0x140af8668: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t427;
    *(uint8_t*)0x7fff001fed26 = t428;
    *(uint8_t*)0x7fff001fed25 = t429;
    *(uint8_t*)0x7fff001fed24 = t430;
    *(uint8_t*)0x7fff001fed23 = t431;
    *(uint8_t*)0x7fff001fed22 = t432;
    *(uint8_t*)0x7fff001fed21 = t433;
    *(uint64_t*)0x7fff001fed20 = v4263;

    // 0x140af8675: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4281;

    // 0x140af86a8: mov r13d, r9d
    *(bytes<0>*)<sym> = t434;

    // 0x140af86ab: and r13d, ebx
    *(bytes<0>*)<sym> = t435;

    // 0x140af86be: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t436;
    *(uint8_t*)0x7fff001fed36 = t437;
    *(uint8_t*)0x7fff001fed35 = t438;
    *(uint8_t*)0x7fff001fed34 = t439;
    *(uint8_t*)0x7fff001fed33 = t440;
    *(uint8_t*)0x7fff001fed32 = t441;
    *(uint8_t*)0x7fff001fed31 = t442;
    *(uint64_t*)0x7fff001fed30 = v4367;

    // 0x140af86cd: mov dword ptr [rbp - 0x5c], eax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = t443;
    *(uint32_t*)0x7fff001fedd4 = t444;

    // 0x140af86d0: and r13d, eax
    *(bytes<0>*)<sym> = t445;

    // 0x140af86d7: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = t446;
    *(uint8_t*)0x7fff001fed4e = t447;
    *(uint8_t*)0x7fff001fed4d = t448;
    *(uint8_t*)0x7fff001fed4c = t449;
    *(uint8_t*)0x7fff001fed4b = t450;
    *(uint8_t*)0x7fff001fed4a = t451;
    *(uint8_t*)0x7fff001fed49 = t452;
    *(uint64_t*)0x7fff001fed48 = v4404;

    // 0x140af86f7: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t453;
    *(uint8_t*)0x7fff001fed56 = t454;
    *(uint8_t*)0x7fff001fed55 = t455;
    *(uint8_t*)0x7fff001fed54 = t456;
    *(uint8_t*)0x7fff001fed53 = t457;
    *(uint8_t*)0x7fff001fed52 = t458;
    *(uint8_t*)0x7fff001fed51 = t459;
    *(uint64_t*)0x7fff001fed50 = v4439;

    // 0x140af86fe: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x140af8803: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = t460;
    *(uint8_t*)0x7fff001fed5e = t461;
    *(uint8_t*)0x7fff001fed5d = t462;
    *(uint8_t*)0x7fff001fed5c = t463;
    *(uint8_t*)0x7fff001fed5b = t464;
    *(uint8_t*)0x7fff001fed5a = t465;
    *(uint8_t*)0x7fff001fed59 = t466;
    *(uint64_t*)0x7fff001fed58 = v4758;

    // 0x140af88cf: and r13d, edx
    *(bytes<0>*)<sym> = t467;

    // 0x140af88d2: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = t468;
    *(uint8_t*)0x7fff001fed66 = t469;
    *(uint8_t*)0x7fff001fed65 = t470;
    *(uint8_t*)0x7fff001fed64 = t471;
    *(uint8_t*)0x7fff001fed63 = t472;
    *(uint8_t*)0x7fff001fed62 = t473;
    *(uint8_t*)0x7fff001fed61 = t474;
    *(uint64_t*)0x7fff001fed60 = v4997;

    // 0x140af8922: cmp r10, rcx
    *(bytes<0>*)<sym> = t475;

    // 0x140af894d: movzx ecx, sil
    *(bytes<0>*)<sym> = t476;
    *(bytes<0>*)<sym> = t477;

    // 0x140af8951: and edx, ecx
    *(bytes<0>*)<sym> = t478;

    // 0x140af8956: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t479;
    *(uint8_t*)0x7fff001fed76 = t480;
    *(uint8_t*)0x7fff001fed75 = t481;
    *(uint8_t*)0x7fff001fed74 = t482;
    *(uint8_t*)0x7fff001fed73 = t483;
    *(uint8_t*)0x7fff001fed72 = t484;
    *(uint8_t*)0x7fff001fed71 = t485;
    *(uint64_t*)0x7fff001fed70 = v5157;

    // 0x140af8967: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t486;
    *(uint8_t*)0x7fff001fed46 = t487;
    *(uint8_t*)0x7fff001fed45 = t488;
    *(uint8_t*)0x7fff001fed44 = t489;
    *(uint8_t*)0x7fff001fed43 = t490;
    *(uint8_t*)0x7fff001fed42 = t491;
    *(uint8_t*)0x7fff001fed41 = t492;
    *(uint64_t*)0x7fff001fed40 = v5188;

    // 0x140af8a75: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5501;

    // 0x140af8a97: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5547;

    // 0x140af8ad2: mov qword ptr [rcx + r9], r13
    *(uint8_t*)0x7fff001fecd7 = 0x19;
    *(uint8_t*)0x7fff001fecd6 = 0xb3;
    *(uint8_t*)0x7fff001fecd5 = 0xab;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x20;
    *(uint8_t*)0x7fff001fecd2 = 0xb9;
    *(uint8_t*)0x7fff001fecd1 = 0xb1;
    *(uint64_t*)0x7fff001fecd0 = v5604;

    // 0x140af8b0a: and r10d, r14d
    *(bytes<0>*)<sym> = t493;

    // 0x140af8b14: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t494;
    *(uint8_t*)0x7fff001fedee = t495;
    *(uint8_t*)0x7fff001feded = t496;
    *(uint8_t*)0x7fff001fedec = t497;
    *(uint8_t*)0x7fff001fedeb = t498;
    *(uint8_t*)0x7fff001fedea = t499;
    *(uint8_t*)0x7fff001fede9 = t500;
    *(uint64_t*)0x7fff001fede8 = v5699;

    // 0x140af8c02: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0xe7;
    *(uint8_t*)0x7fff001fed7e = 0x53;
    *(uint8_t*)0x7fff001fed7d = 0x6;
    *(uint8_t*)0x7fff001fed7c = 0xbf;
    *(uint8_t*)0x7fff001fed7b = 0x4a;
    *(uint8_t*)0x7fff001fed7a = 0xc4;
    *(uint8_t*)0x7fff001fed79 = 0x61;
    *(uint64_t*)0x7fff001fed78 = v2807;

    // 0x140af8c61: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6090;

    // 0x140af8c6b: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6105;

    // 0x140af8c91: cmp rax, r8
    *(bytes<0>*)<sym> = 0x17fe8dde00;

    // 0x140af8c9a: cmp r8, r14
    *(bytes<0>*)<sym> = 0xffffffd410fd5fc1;

    // 0x140af8cba: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x20;
    *(uint8_t*)0x7fff001fedf2 = 0xb9;
    *(uint8_t*)0x7fff001fedf1 = 0xb1;
    *(uint64_t*)0x7fff001fedf0 = v6194;

    // 0x140af8cd2: mov qword ptr [r8 + r12], r9
    *(uint8_t*)0x7fff001ff00f = t501;
    *(uint8_t*)0x7fff001ff00e = t502;
    *(uint8_t*)0x7fff001ff00d = t503;
    *(uint8_t*)0x7fff001ff00c = t504;
    *(uint8_t*)0x7fff001ff00b = t505;
    *(uint8_t*)0x7fff001ff00a = t506;
    *(uint8_t*)0x7fff001ff009 = t507;
    *(uint64_t*)0x7fff001ff008 = v6217;

    // 0x140af8d49: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t508;
    *(uint8_t*)0x7fff001fee16 = t509;
    *(uint8_t*)0x7fff001fee15 = t510;
    *(uint8_t*)0x7fff001fee14 = t511;
    *(uint8_t*)0x7fff001fee13 = t512;
    *(uint8_t*)0x7fff001fee12 = t513;
    *(uint8_t*)0x7fff001fee11 = t514;
    *(uint64_t*)0x7fff001fee10 = v6387;

    // 0x140af8d96: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t515;
    *(uint8_t*)0x7fff001fedfe = t516;
    *(uint8_t*)0x7fff001fedfd = t517;
    *(uint8_t*)0x7fff001fedfc = t518;
    *(uint8_t*)0x7fff001fedfb = t519;
    *(uint8_t*)0x7fff001fedfa = t520;
    *(uint8_t*)0x7fff001fedf9 = t521;
    *(uint64_t*)0x7fff001fedf8 = v5688;

    // 0x140af8e70: or edi, esi
    *(bytes<0>*)<sym> = t522;

    // 0x140af8e7b: mov esi, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t426;

    // 0x140af8e7e: and esi, edx
    *(bytes<0>*)<sym> = t523;

    // 0x140af8e87: and edx, dword ptr [rbp - 0x5c]
    *(bytes<0>*)<sym> = t524;

    // 0x140af8e8a: and edx, esi
    *(bytes<0>*)<sym> = t525;

    // 0x140af8e8c: or edx, r8d
    *(bytes<0>*)<sym> = t526;

    // 0x140af8ea8: and edx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t527;

    // 0x140af8eab: or edx, r9d
    *(bytes<0>*)<sym> = t528;

    // 0x140af8f33: mov qword ptr [rdx], r11
    *(uint8_t*)0x7fff001fee47 = t529;
    *(uint8_t*)0x7fff001fee46 = t530;
    *(uint8_t*)0x7fff001fee45 = t531;
    *(uint8_t*)0x7fff001fee44 = t532;
    *(uint8_t*)0x7fff001fee43 = t533;
    *(uint8_t*)0x7fff001fee42 = t534;
    *(uint8_t*)0x7fff001fee41 = t535;
    *(uint64_t*)0x7fff001fee40 = v6985;

    // 0x140af8f3a: mov qword ptr [rdx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t536;
    *(uint8_t*)0x7fff001fee4e = t537;
    *(uint8_t*)0x7fff001fee4d = t538;
    *(uint8_t*)0x7fff001fee4c = t539;
    *(uint8_t*)0x7fff001fee4b = t540;
    *(uint8_t*)0x7fff001fee4a = t541;
    *(uint8_t*)0x7fff001fee49 = t542;
    *(uint64_t*)0x7fff001fee48 = v6998;

    // 0x140af8f3e: mov qword ptr [rdx + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t543;
    *(uint8_t*)0x7fff001fef2e = t544;
    *(uint8_t*)0x7fff001fef2d = t545;
    *(uint8_t*)0x7fff001fef2c = t546;
    *(uint8_t*)0x7fff001fef2b = t547;
    *(uint8_t*)0x7fff001fef2a = t548;
    *(uint8_t*)0x7fff001fef29 = t549;
    *(uint64_t*)0x7fff001fef28 = v6587;

    // 0x140af8f45: mov qword ptr [rdx + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t550;
    *(uint8_t*)0x7fff001fef36 = t551;
    *(uint8_t*)0x7fff001fef35 = t552;
    *(uint8_t*)0x7fff001fef34 = t553;
    *(uint8_t*)0x7fff001fef33 = t554;
    *(uint8_t*)0x7fff001fef32 = t555;
    *(uint8_t*)0x7fff001fef31 = t556;
    *(uint64_t*)0x7fff001fef30 = v6621;

    // 0x140af8f4c: mov qword ptr [rdx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t557;
    *(uint8_t*)0x7fff001fef96 = t558;
    *(uint8_t*)0x7fff001fef95 = t559;
    *(uint8_t*)0x7fff001fef94 = t560;
    *(uint8_t*)0x7fff001fef93 = t561;
    *(uint8_t*)0x7fff001fef92 = t562;
    *(uint8_t*)0x7fff001fef91 = t563;
    *(uint64_t*)0x7fff001fef90 = v6674;

    // 0x140af8f53: mov qword ptr [rdx + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t564;
    *(uint8_t*)0x7fff001fef9e = t565;
    *(uint8_t*)0x7fff001fef9d = t566;
    *(uint8_t*)0x7fff001fef9c = t567;
    *(uint8_t*)0x7fff001fef9b = t568;
    *(uint8_t*)0x7fff001fef9a = t569;
    *(uint8_t*)0x7fff001fef99 = t570;
    *(uint64_t*)0x7fff001fef98 = v6757;

    // 0x140af8f5a: mov qword ptr [rdx + 0x168], r14
    *(uint8_t*)0x7fff001fefaf = t571;
    *(uint8_t*)0x7fff001fefae = t572;
    *(uint8_t*)0x7fff001fefad = t573;
    *(uint8_t*)0x7fff001fefac = t574;
    *(uint8_t*)0x7fff001fefab = t575;
    *(uint8_t*)0x7fff001fefaa = t576;
    *(uint8_t*)0x7fff001fefa9 = t577;
    *(uint64_t*)0x7fff001fefa8 = v6947;

    // 0x140af8f61: mov qword ptr [rdx + 0x160], r12
    *(uint8_t*)0x7fff001fefa7 = t578;
    *(uint8_t*)0x7fff001fefa6 = t579;
    *(uint8_t*)0x7fff001fefa5 = t580;
    *(uint8_t*)0x7fff001fefa4 = t581;
    *(uint8_t*)0x7fff001fefa3 = t582;
    *(uint8_t*)0x7fff001fefa2 = t583;
    *(uint8_t*)0x7fff001fefa1 = t584;
    *(uint64_t*)0x7fff001fefa0 = v6939;

    // 0x140af8f71: movzx eax, al
    *(bytes<0>*)<sym> = t585;
    *(bytes<0>*)<sym> = t586;

    // 0x140af8fc3: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t587;
    *(uint8_t*)0x7fff001fefb6 = t588;
    *(uint8_t*)0x7fff001fefb5 = t589;
    *(uint8_t*)0x7fff001fefb4 = t590;
    *(uint8_t*)0x7fff001fefb3 = t591;
    *(uint8_t*)0x7fff001fefb2 = t592;
    *(uint8_t*)0x7fff001fefb1 = t593;
    *(uint64_t*)0x7fff001fefb0 = v7173;

    // 0x140af901a: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t594;
    *(uint8_t*)0x7fff001fefde = t595;
    *(uint8_t*)0x7fff001fefdd = t596;
    *(uint8_t*)0x7fff001fefdc = t597;
    *(uint8_t*)0x7fff001fefdb = t598;
    *(uint8_t*)0x7fff001fefda = t599;
    *(uint8_t*)0x7fff001fefd9 = t600;
    *(uint64_t*)0x7fff001fefd8 = v7246;

    // 0x14042b2e3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xb2;
    *(uint64_t*)0x7fff001fee38 = 0x14042b2e8;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t601;

    // 0x14042b2f0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xb2;
    *(uint64_t*)0x7fff001feff8 = 0x14042b2f4;

    // 0x14010e5bc: push rsi
    *(uint8_t*)0x7fff001feff7 = t602;
    *(uint8_t*)0x7fff001feff6 = t603;
    *(uint8_t*)0x7fff001feff5 = t604;
    *(uint8_t*)0x7fff001feff4 = t605;
    *(uint8_t*)0x7fff001feff3 = t606;
    *(uint8_t*)0x7fff001feff2 = t607;
    *(uint8_t*)0x7fff001feff1 = t608;
    *(uint64_t*)0x7fff001feff0 = v7389;

    // 0x14010e5bd: push rbx
    *(uint8_t*)0x7fff001fefef = t609;
    *(uint8_t*)0x7fff001fefee = t610;
    *(uint8_t*)0x7fff001fefed = t611;
    *(uint8_t*)0x7fff001fefec = t612;
    *(uint8_t*)0x7fff001fefeb = t613;
    *(uint8_t*)0x7fff001fefea = t614;
    *(uint8_t*)0x7fff001fefe9 = t615;
    *(uint64_t*)0x7fff001fefe8 = v7419;

    // 0x14010e633: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x10;
    *(uint8_t*)0x7fff001fefb9 = 0xe6;
    *(uint64_t*)0x7fff001fefb8 = 0x14010e635;

    // 0xcd0588c834c383b2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0xcd0588c834c383b4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0xcd0588c834c383b6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0xcd0588c834c383b8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0xcd0588c834c383ba: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0xcd0588c834c383bc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0xcd0588c834c383be: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0xcd0588c834c383c0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0xcd0588c834c383c2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0xcd0588c834c383c4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0xcd0588c834c383c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0xcd0588c834c383c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0xcd0588c834c383ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0xcd0588c834c383cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0xcd0588c834c383ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0xcd0588c834c383d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0xcd0588c834c383d2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0xcd0588c834c383d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0xcd0588c834c383d6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0xcd0588c834c383d8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0xcd0588c834c383da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0xcd0588c834c383dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0xcd0588c834c383de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0xcd0588c834c383e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0xcd0588c834c383e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0xcd0588c834c383e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0xcd0588c834c383e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0xcd0588c834c383e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0xcd0588c834c383ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0xcd0588c834c383ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0xcd0588c834c383ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0xcd0588c834c383f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0xcd0588c834c383f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0xcd0588c834c383f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0xcd0588c834c383f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0xcd0588c834c383f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0xcd0588c834c383fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0xcd0588c834c383fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0xcd0588c834c383fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0xcd0588c834c38400: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0xcd0588c834c38402: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0xcd0588c834c38404: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0xcd0588c834c38406: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;
```
