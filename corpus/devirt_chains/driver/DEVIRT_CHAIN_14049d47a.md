# Devirtualized pseudocode — chain driver_14049d47a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049d47a` |
| seed | `0x43964661ba7af2d9` |
| insns_emulated | `3742` |
| expected_insns | `859` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2989181089e89592` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 806 |
| raw mem_writes | 6739 |
| stmts after lifting | 1987 |
| constant-only writes before fold | 1142 |
| constant-only writes after fold  | 1142 |
| byte-stores coalesced | 99 |
| stmts killed by DCE | 558 |
| CSE duplicate RHS avoided | 72 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.33 |

## Final register state (meta.final_regs)

```
   rax = 0x2989181089e87f88
   rcx = 0x0
   rdx = 0x1000
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x2989181089e89594
```

## CSE common sub-expressions

```
    t1 = (v2835 + v2818)
    t2 = (v2934 - v2842)
    t3 = (v2946 + v2936)
    t4 = (v3000 - v2842)
    t5 = (v3010 + v3002)
    t6 = (v3031 + v2842)
    t7 = (v3012 - v2962)
    t8 = (v2962 + v3041)
    t9 = (v3682 + v4156)
   t10 = (v4336 ^ v4332)
   t11 = (v4338 * v4332)
   t12 = (v4349 >> 0x3c)
   t13 = (v4358 >> 0x20)
   t14 = (v4360 >> (zext<64>(extract<7:0>(v4351)) & 0x3f))
   t15 = (v3667 ^ v4374)
   t16 = (v4376 * v4374)
   t17 = (v4387 >> 0x3c)
   t18 = (v4396 >> 0x20)
   t19 = (v4398 >> (zext<64>(extract<7:0>(v4389)) & 0x3f))
   t20 = (v4367 ^ v4345)
   t21 = (v4412 * v4332)
   t22 = (v4405 ^ v4383)
   t23 = (v4423 * v4374)
   t24 = (v4419 ^ v4430)
   t25 = concat(0x0, ((v4500 == 1) ? 0x1 : 0x0))
   t26 = (v4513 ^ v4511)
   t27 = (v4515 * v4511)
   t28 = (v4526 >> 0x3c)
   t29 = (v4535 >> 0x20)
   t30 = (v4537 >> (zext<64>(extract<7:0>(v4528)) & 0x3f))
   t31 = (v4544 ^ v4522)
   t32 = (v4551 * v4511)
   t33 = zext<?>(v4562)
   t34 = zext<?>(v4565)
   t35 = (v4558 ^ v4430)
   t36 = concat(0x0, ((v4595 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v4599)
   t38 = (v4611 ^ v4609)
   t39 = (v4624 * v4609)
   t40 = (v4635 >> 0x3c)
   t41 = (v4644 >> 0x20)
   t42 = (v4646 >> (zext<64>(extract<7:0>(v4637)) & 0x3f))
   t43 = (v4653 ^ v4631)
   t44 = (v4660 * v4609)
   t45 = (v4667 ^ v4430)
   t46 = concat(0x0, ((v4693 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4697)
   t48 = (v4709 ^ v4707)
   t49 = (v4711 * v4707)
   t50 = (v4722 >> 0x3c)
   t51 = (v4731 >> 0x20)
   t52 = (v4733 >> (zext<64>(extract<7:0>(v4724)) & 0x3f))
   t53 = zext<?>(v4749)
   t54 = zext<?>(v4757)
   t55 = (v4740 ^ v4718)
   t56 = (v4778 * v4707)
   t57 = (v4785 ^ v4430)
   t58 = (v4815 - v4807)
   t59 = (v4825 + v4817)
   t60 = (v4827 * v4765)
   t61 = (v4852 ^ v4850)
   t62 = (v4854 * v4850)
   t63 = (v4865 >> 0x3c)
   t64 = (v4874 >> 0x20)
   t65 = (v4876 >> (zext<64>(extract<7:0>(v4867)) & 0x3f))
   t66 = (v4903 - v4835)
   t67 = (v4883 ^ v4861)
   t68 = (v4919 * v4850)
   t69 = (v4932 ^ v4930)
   t70 = (v4934 * v4930)
   t71 = (v4945 >> 0x3c)
   t72 = (v4954 >> 0x20)
   t73 = (v4956 >> (zext<64>(extract<7:0>(v4947)) & 0x3f))
   t74 = (v4963 ^ v4941)
   t75 = (v4970 * v4930)
   t76 = (v4977 ^ v4926)
   t77 = concat(0x0, ((v5042 == 1) ? 0x1 : 0x0))
   t78 = (v5055 ^ v5053)
   t79 = (v5057 * v5053)
   t80 = (v5068 >> 0x3c)
   t81 = (v5077 >> 0x20)
   t82 = (v5079 >> (zext<64>(extract<7:0>(v5070)) & 0x3f))
   t83 = (v5086 ^ v5064)
   t84 = (v5093 * v5053)
   t85 = zext<?>(v5104)
   t86 = (v5100 ^ v4926)
   t87 = concat(0x0, ((v5136 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v5140)
   t89 = (v5152 ^ v5150)
   t90 = (v5154 * v5150)
   t91 = (v5165 >> 0x3c)
   t92 = (v5174 >> 0x20)
   t93 = (v5176 >> (zext<64>(extract<7:0>(v5167)) & 0x3f))
   t94 = (v5183 ^ v5161)
   t95 = (v5203 * v5150)
   t96 = (v5210 ^ v4926)
   t97 = concat(0x0, ((v5229 == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v5248)
   t99 = (v3665 ^ v5276)
  t100 = (v5278 * v5276)
  t101 = (v5289 >> 0x3c)
  t102 = (v5298 >> 0x20)
  t103 = (v5300 >> (zext<64>(extract<7:0>(v5291)) & 0x3f))
  t104 = (v5307 ^ v5285)
  t105 = (v5314 * v5276)
  t106 = (v5321 ^ v4926)
  t107 = (v5332 - v4807)
  t108 = (v5334 - v5342)
  t109 = (v5400 + v5352)
  t110 = (v5766 + v5325)
  t111 = (v5833 - v5342)
  t112 = (v5867 + v5859)
  t113 = (v5879 + v5342)
  t114 = (v5911 + v5903)
  t115 = (v5944 + v4334)
  t116 = (v5984 - v5980)
  t117 = (v5980 + v4136)
  t118 = (v6002 + v5994)
  t119 = (v6084 * v6092)
  t120 = (v6074 - v6094)
  t121 = (v6117 + v6109)
  t122 = (v5986 * v6138)
  t123 = (v6004 + v6145)
  t124 = (v6190 - v6183)
  t125 = (v6200 + v6192)
  t126 = (v6217 * v6202)
  t127 = (v6230 + v6224)
  t128 = (v6329 * v6138)
  t129 = (v6347 + v6355)
  t130 = (v6378 * v6380)
  t131 = (v6452 + v3669)
  t132 = (v6487 - v6483)
  t133 = (v6503 * v6138)
  t134 = (v6511 + v6495)
  t135 = zext<?>(v6563)
  t136 = zext<?>(v6566)
  t137 = zext<?>(v6574)
  t138 = zext<?>(v6577)
  t139 = zext<?>(v6585)
  t140 = zext<?>(v6593)
  t141 = zext<?>(v6596)
  t142 = zext<?>(v6606)
  t143 = zext<?>(v6667)
  t144 = zext<?>(v6686)
  t145 = zext<?>(v6697)
  t146 = zext<?>(v6720)
  t147 = zext<?>(v6765)
  t148 = zext<?>(v6770)
  t149 = (v6795 - v6545)
  t150 = zext<?>(v6836)
  t151 = zext<?>(v6859)
  t152 = (v6887 + v6805)
  t153 = (v6889 * v4758)
  t154 = (v6813 + v6897)
  t155 = (v6909 - v6901)
  t156 = (v6821 + v6897)
  t157 = (v6931 + 0x77bc2)
  t158 = (v7024 + v7016)
  t159 = (v7046 + v6094)
  t160 = (v7078 + v7070)
  t161 = (v7080 + v5925)
  t162 = extract<63:56>(v2048)
  t163 = extract<55:48>(v2048)
  t164 = extract<47:40>(v2048)
  t165 = extract<39:32>(v2048)
  t166 = extract<31:24>(v2048)
  t167 = extract<23:16>(v2048)
  t168 = extract<15:8>(v2048)
  t169 = extract<63:56>(v2050)
  t170 = extract<55:48>(v2050)
  t171 = extract<47:40>(v2050)
  t172 = extract<39:32>(v2050)
  t173 = extract<31:24>(v2050)
  t174 = extract<23:16>(v2050)
  t175 = extract<15:8>(v2050)
  t176 = extract<63:56>(v2054)
  t177 = extract<55:48>(v2054)
  t178 = extract<47:40>(v2054)
  t179 = extract<39:32>(v2054)
  t180 = extract<31:24>(v2054)
  t181 = extract<23:16>(v2054)
  t182 = extract<15:8>(v2054)
  t183 = extract<63:56>(v2058)
  t184 = extract<55:48>(v2058)
  t185 = extract<47:40>(v2058)
  t186 = extract<39:32>(v2058)
  t187 = extract<31:24>(v2058)
  t188 = extract<23:16>(v2058)
  t189 = extract<15:8>(v2058)
  t190 = extract<63:56>(v2056)
  t191 = extract<55:48>(v2056)
  t192 = extract<47:40>(v2056)
  t193 = extract<39:32>(v2056)
  t194 = extract<31:24>(v2056)
  t195 = extract<23:16>(v2056)
  t196 = extract<15:8>(v2056)
  t197 = extract<63:56>(v2051)
  t198 = extract<55:48>(v2051)
  t199 = extract<47:40>(v2051)
  t200 = extract<39:32>(v2051)
  t201 = extract<31:24>(v2051)
  t202 = extract<23:16>(v2051)
  t203 = extract<15:8>(v2051)
  t204 = extract<63:56>(v2053)
  t205 = extract<55:48>(v2053)
  t206 = extract<47:40>(v2053)
  t207 = extract<39:32>(v2053)
  t208 = extract<31:24>(v2053)
  t209 = extract<23:16>(v2053)
  t210 = extract<15:8>(v2053)
  t211 = extract<63:56>(v2055)
  t212 = extract<55:48>(v2055)
  t213 = extract<47:40>(v2055)
  t214 = extract<39:32>(v2055)
  t215 = extract<31:24>(v2055)
  t216 = extract<23:16>(v2055)
  t217 = extract<15:8>(v2055)
  t218 = extract<63:56>(v2057)
  t219 = extract<55:48>(v2057)
  t220 = extract<47:40>(v2057)
  t221 = extract<39:32>(v2057)
  t222 = extract<31:24>(v2057)
  t223 = extract<23:16>(v2057)
  t224 = extract<15:8>(v2057)
  t225 = extract<63:56>(v2403)
  t226 = extract<55:48>(v2403)
  t227 = extract<47:40>(v2403)
  t228 = extract<39:32>(v2403)
  t229 = extract<31:24>(v2403)
  t230 = extract<23:16>(v2403)
  t231 = extract<15:8>(v2403)
  t232 = extract<63:56>(v2059)
  t233 = extract<55:48>(v2059)
  t234 = extract<47:40>(v2059)
  t235 = extract<39:32>(v2059)
  t236 = extract<31:24>(v2059)
  t237 = extract<23:16>(v2059)
  t238 = extract<15:8>(v2059)
  t239 = extract<63:56>(v2049)
  t240 = extract<55:48>(v2049)
  t241 = extract<47:40>(v2049)
  t242 = extract<39:32>(v2049)
  t243 = extract<31:24>(v2049)
  t244 = extract<23:16>(v2049)
  t245 = extract<15:8>(v2049)
  t246 = extract<63:56>(v2818)
  t247 = extract<55:48>(v2818)
  t248 = extract<47:40>(v2818)
  t249 = extract<39:32>(v2818)
  t250 = extract<31:24>(v2818)
  t251 = extract<23:16>(v2818)
  t252 = extract<15:8>(v2818)
  t253 = extract<63:56>(v3012)
  t254 = extract<55:48>(v3012)
  t255 = extract<47:40>(v3012)
  t256 = extract<39:32>(v3012)
  t257 = extract<31:24>(v3012)
  t258 = extract<23:16>(v3012)
  t259 = extract<15:8>(v3012)
  t260 = extract<63:56>(v3033)
  t261 = extract<55:48>(v3033)
  t262 = extract<47:40>(v3033)
  t263 = extract<39:32>(v3033)
  t264 = extract<31:24>(v3033)
  t265 = extract<23:16>(v3033)
  t266 = extract<15:8>(v3033)
  t267 = extract<63:56>(v3650)
  t268 = extract<55:48>(v3650)
  t269 = extract<47:40>(v3650)
  t270 = extract<39:32>(v3650)
  t271 = extract<31:24>(v3650)
  t272 = extract<23:16>(v3650)
  t273 = extract<15:8>(v3650)
  t274 = extract<63:56>(v3669)
  t275 = extract<55:48>(v3669)
  t276 = extract<47:40>(v3669)
  t277 = extract<39:32>(v3669)
  t278 = extract<31:24>(v3669)
  t279 = extract<23:16>(v3669)
  t280 = extract<15:8>(v3669)
  t281 = extract<63:56>(v4175)
  t282 = extract<55:48>(v4175)
  t283 = extract<47:40>(v4175)
  t284 = extract<39:32>(v4175)
  t285 = extract<31:24>(v4175)
  t286 = extract<23:16>(v4175)
  t287 = extract<15:8>(v4175)
  t288 = (v4478 - v4485)
  t289 = ((v4500 == 1) ? 0x1 : 0x0)
  t290 = extract<31:0>(v4502)
  t291 = (v4562 & 0x1)
  t292 = (v4573 - v4580)
  t293 = extract<31:0>(v4597)
  t294 = ((v4595 == 1) ? 0x1 : 0x0)
  t295 = extract<63:56>(v4334)
  t296 = extract<55:48>(v4334)
  t297 = extract<47:40>(v4334)
  t298 = extract<39:32>(v4334)
  t299 = extract<31:24>(v4334)
  t300 = extract<23:16>(v4334)
  t301 = extract<15:8>(v4334)
  t302 = (v4671 - v4678)
  t303 = extract<31:0>(v4695)
  t304 = ((v4693 == 1) ? 0x1 : 0x0)
  t305 = (v4599 & v4697)
  t306 = (v4749 & v4565)
  t307 = extract<63:56>(v4758)
  t308 = extract<55:48>(v4758)
  t309 = extract<47:40>(v4758)
  t310 = extract<39:32>(v4758)
  t311 = extract<31:24>(v4757)
  t312 = extract<23:16>(v4757)
  t313 = extract<15:8>(v4757)
  t314 = extract<63:56>(v4789)
  t315 = extract<55:48>(v4789)
  t316 = extract<47:40>(v4789)
  t317 = extract<39:32>(v4789)
  t318 = extract<31:24>(v4789)
  t319 = extract<23:16>(v4789)
  t320 = extract<15:8>(v4789)
  t321 = extract<63:56>(v4835)
  t322 = extract<55:48>(v4835)
  t323 = extract<47:40>(v4835)
  t324 = extract<39:32>(v4835)
  t325 = extract<31:24>(v4835)
  t326 = extract<23:16>(v4835)
  t327 = extract<15:8>(v4835)
  t328 = (v5020 - v5027)
  t329 = ((v5042 == 1) ? 0x1 : 0x0)
  t330 = extract<31:0>(v5044)
  t331 = (v5114 - v5121)
  t332 = extract<31:0>(v5138)
  t333 = ((v5136 == 1) ? 0x1 : 0x0)
  t334 = (v5214 - v5221)
  t335 = extract<31:0>(v5237)
  t336 = (v5140 & extract<31:0>(v5237))
  t337 = extract<63:56>(v5925)
  t338 = extract<55:48>(v5925)
  t339 = extract<47:40>(v5925)
  t340 = extract<39:32>(v5925)
  t341 = extract<31:24>(v5925)
  t342 = extract<23:16>(v5925)
  t343 = extract<15:8>(v5925)
  t344 = extract<63:56>(v6094)
  t345 = extract<55:48>(v6094)
  t346 = extract<47:40>(v6094)
  t347 = extract<39:32>(v6094)
  t348 = extract<31:24>(v6094)
  t349 = extract<23:16>(v6094)
  t350 = extract<15:8>(v6094)
  t351 = extract<63:56>(v6149)
  t352 = extract<55:48>(v6149)
  t353 = extract<47:40>(v6149)
  t354 = extract<39:32>(v6149)
  t355 = extract<31:24>(v6149)
  t356 = extract<23:16>(v6149)
  t357 = extract<15:8>(v6149)
  t358 = extract<63:56>(v6238)
  t359 = extract<55:48>(v6238)
  t360 = extract<47:40>(v6238)
  t361 = extract<39:32>(v6238)
  t362 = extract<31:24>(v6238)
  t363 = extract<23:16>(v6238)
  t364 = extract<15:8>(v6238)
  t365 = extract<63:56>(v6359)
  t366 = extract<55:48>(v6359)
  t367 = extract<47:40>(v6359)
  t368 = extract<39:32>(v6359)
  t369 = extract<31:24>(v6359)
  t370 = extract<23:16>(v6359)
  t371 = extract<15:8>(v6359)
  t372 = extract<63:56>(v6390)
  t373 = extract<55:48>(v6390)
  t374 = extract<47:40>(v6390)
  t375 = extract<39:32>(v6390)
  t376 = extract<31:24>(v6390)
  t377 = extract<23:16>(v6390)
  t378 = extract<15:8>(v6390)
  t379 = extract<63:56>(v6515)
  t380 = extract<55:48>(v6515)
  t381 = extract<47:40>(v6515)
  t382 = extract<39:32>(v6515)
  t383 = extract<31:24>(v6515)
  t384 = extract<23:16>(v6515)
  t385 = extract<15:8>(v6515)
  t386 = (v6563 & 0x1)
  t387 = (v6574 & extract<31:0>(v4695))
  t388 = (v6577 & v6566)
  t389 = (v6593 & extract<31:0>(v5138))
  t390 = (0x8e17f0fb * v6585)
  t391 = (v6667 + 0x3cb36246)
  t392 = (0x40393085 - v6686)
  t393 = (0xc9dcb02a - v6686)
  t394 = extract<31:24>(v6686)
  t395 = extract<23:16>(v6686)
  t396 = extract<15:8>(v6686)
  t397 = (0x54ece771 * v6585)
  t398 = (v6765 + 0x6435cabc)
  t399 = (0x1 - v6770)
  t400 = (0x5ec2c42a - v6770)
  t401 = extract<31:24>(v6770)
  t402 = extract<23:16>(v6770)
  t403 = extract<15:8>(v6770)
  t404 = extract<7:0>(v6770)
  t405 = extract<63:56>(v6933)
  t406 = extract<55:48>(v6933)
  t407 = extract<47:40>(v6933)
  t408 = extract<39:32>(v6933)
  t409 = extract<31:24>(v6933)
  t410 = extract<23:16>(v6933)
  t411 = extract<15:8>(v6933)
  t412 = extract<7:0>(v7156)
  t413 = (0x2 * extract<7:0>(v7156))
  t414 = (0x3 * extract<7:0>(v7156))
  t415 = (0x4 * extract<7:0>(v7156))
  t416 = (0x5 * extract<7:0>(v7156))
  t417 = (0x6 * extract<7:0>(v7156))
  t418 = (0x7 * extract<7:0>(v7156))
  t419 = (0x8 * extract<7:0>(v7156))
  t420 = (0x9 * extract<7:0>(v7156))
  t421 = (0xa * extract<7:0>(v7156))
  t422 = (0xb * extract<7:0>(v7156))
  t423 = (0xc * extract<7:0>(v7156))
  t424 = (0xd * extract<7:0>(v7156))
  t425 = (0xe * extract<7:0>(v7156))
  t426 = (0xf * extract<7:0>(v7156))
  t427 = (0x10 * extract<7:0>(v7156))
  t428 = (0x11 * extract<7:0>(v7156))
  t429 = (0x12 * extract<7:0>(v7156))
  t430 = (0x13 * extract<7:0>(v7156))
  t431 = (0x14 * extract<7:0>(v7156))
  t432 = (0x15 * extract<7:0>(v7156))
  t433 = (0x16 * extract<7:0>(v7156))
  t434 = (0x17 * extract<7:0>(v7156))
  t435 = (0x18 * extract<7:0>(v7156))
  t436 = (0x19 * extract<7:0>(v7156))
  t437 = (0x1a * extract<7:0>(v7156))
  t438 = (0x1b * extract<7:0>(v7156))
  t439 = (0x1c * extract<7:0>(v7156))
  t440 = (0x1d * extract<7:0>(v7156))
  t441 = (0x1e * extract<7:0>(v7156))
  t442 = (0x1f * extract<7:0>(v7156))
  t443 = (0x20 * extract<7:0>(v7156))
  t444 = (0x21 * extract<7:0>(v7156))
  t445 = (0x22 * extract<7:0>(v7156))
  t446 = (0x23 * extract<7:0>(v7156))
  t447 = (0x24 * extract<7:0>(v7156))
  t448 = (0x25 * extract<7:0>(v7156))
  t449 = (0x26 * extract<7:0>(v7156))
  t450 = (0x27 * extract<7:0>(v7156))
  t451 = (0x28 * extract<7:0>(v7156))
  t452 = (0x29 * extract<7:0>(v7156))
  t453 = (0x2a * extract<7:0>(v7156))
  t454 = (0x2b * extract<7:0>(v7156))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1421c8695: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141a4fa1f: mov rbp, rsp
    rbp = v2783;

    // 0x141a4fa29: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141a4fa38: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x141a4fa47: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v2744;

    // 0x141a4fa5c: add rcx, rax
    rcx = t1;

    // 0x141a4fa89: mov r8, rsi
    r8 = v2897;

    // 0x141a4fa9d: mov rsi, rdx
    rsi = v2831;

    // 0x141a4faa4: mov rdx, rdi
    rdx = v2805;

    // 0x141a4faa7: sub rdx, rcx
    rdx = t2;

    // 0x141a4fab7: add rdi, rdx
    rdi = t3;

    // 0x141a4faba: imul rdi, r8
    rdi = v2954;

    // 0x141a4fad0: mov r8, rdx
    r8 = v2983;

    // 0x141a4fae6: sub rdx, rcx
    rdx = t4;

    // 0x141a4faf3: add r14, rdx
    r14 = t5;

    // 0x141a4fb04: add rdx, rcx
    rdx = t6;

    // 0x141a4fb07: mov r9, rdx
    r9 = v3033;

    // 0x141a4fb19: mov rcx, rsi
    rcx = v3063;

    // 0x141a4fb4f: sub r14, rdi
    r14 = t7;

    // 0x141a4fb56: add rdi, r9
    rdi = t8;

    // 0x141a4fb68: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x141a4fb75: mov r13, rbx
    r13 = v3198;

    // 0x141a4fb7b: mov rax, rbx
    rax = v3198;

    // 0x141a4fb93: mov rcx, r10
    rcx = v3238;

    // 0x141a4fba8: mov r8, r12
    r8 = v3262;

    // 0x141a4fbba: add r8, rdx
    r8 = v3275;

    // 0x141a4fbbd: mov r15, r8
    r15 = v3290;

    // 0x141a4fbc0: add r8, rcx
    r8 = v3244;

    // 0x141a4fbdd: mov rdx, r8
    rdx = v3300;

    // 0x141a4fbe3: mov r11, r8
    r11 = v3300;

    // 0x141a4fbe6: add r8, rcx
    r8 = v3324;

    // 0x141a4fbe9: add rdx, rdx
    rdx = v3328;

    // 0x141a4fbec: mov rcx, r8
    rcx = v3337;

    // 0x141a4fbef: sub r8, rdx
    r8 = v3337;

    // 0x141a4fc39: mov r12, r9
    r12 = v3317;

    // 0x141a4fc7f: mov rax, r12
    rax = v3593;

    // 0x141a4fc8c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2897;

    // 0x141a4fc90: imul rax, rcx
    rax = v3613;

    // 0x141a4fc97: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2673;

    // 0x141a4fc9e: mov rsi, qword ptr [rdx]
    rsi = v2710;

    // 0x141a4fca5: mov rsi, qword ptr [rdx + 0x30]
    rsi = v2050;

    // 0x141a4fcb0: mov r10, qword ptr [rdx + 0xc0]
    r10 = v2390;

    // 0x141a4fcb7: mov r11, qword ptr [rdx + 0xe8]
    r11 = v2051;

    // 0x141a4fcbe: mov r13, qword ptr [rdx + 0x158]
    r13 = v2059;

    // 0x141a4fcc5: mov rsi, qword ptr [rdx + 0x170]
    rsi = v2049;

    // 0x141a4fcd3: mov rsi, qword ptr [rdx + 8]
    rsi = v2048;

    // 0x141a4fcdb: mov rax, qword ptr [rbp - 0x10]
    rax = v3012;

    // 0x141a4fcdf: imul rax, rcx
    rax = v3695;

    // 0x141a4fce3: mov rdx, rcx
    rdx = v3621;

    // 0x141a4fce6: mov rcx, qword ptr [rbp - 8]
    rcx = v3033;

    // 0x141a4fcf7: mov r8, qword ptr [rbp - 0x80]
    r8 = v2831;

    // 0x141a4fd05: mov rax, r14
    rax = v3718;

    // 0x141a4fd1b: imul rcx, rdx
    rcx = v3740;

    // 0x141a4fd70: mov rax, r8
    rax = v3709;

    // 0x141a4fd73: mov r8, r10
    r8 = v3663;

    // 0x141a4fd93: mov r8, rdi
    r8 = v3705;

    // 0x141a4fd96: xor r8, r10
    r8 = v3896;

    // 0x141a4fd9d: mov rcx, r8
    rcx = v3907;

    // 0x141a4fda4: mov rbx, r8
    rbx = v3907;

    // 0x141a4fdb1: mov r12, rbx
    r12 = v3936;

    // 0x141a4fdbe: mov r14, rdi
    r14 = v3705;

    // 0x141a4fdc1: xor r14, rbx
    r14 = v3945;

    // 0x141a4fdc8: mov rcx, r14
    rcx = v3956;

    // 0x141a4fdcf: mov r8, r14
    r8 = v3956;

    // 0x141a4fdee: mov rbx, rdi
    rbx = v3705;

    // 0x141a4fdf1: xor rbx, r10
    rbx = v4000;

    // 0x141a4fdf8: mov rcx, rbx
    rcx = v4011;

    // 0x141a4fdff: mov r14, rbx
    r14 = v4011;

    // 0x141a4fe06: shr r14, cl
    r14 = v4026;

    // 0x141a4fe2a: mov r14, rdi
    r14 = v3705;

    // 0x141a4fe2d: xor r14, r10
    r14 = v4067;

    // 0x141a4fe34: mov rcx, r14
    rcx = v4078;

    // 0x141a4fe3b: mov r15, r14
    r15 = v4078;

    // 0x141a4fe7e: add rsi, r14
    rsi = t9;

    // 0x141a4feb8: xor rdi, rbx
    rdi = v4242;

    // 0x141a4febf: mov rcx, rdi
    rcx = v4251;

    // 0x141a4fec6: mov r15, rdi
    r15 = v4251;

    // 0x141a4fef2: mov rsi, rcx
    rsi = v4312;

    // 0x141a4ff03: mov rdx, r13
    rdx = v3667;

    // 0x141a4ff06: mov rbx, r13
    rbx = v3667;

    // 0x141a4ff09: xor rbx, rdi
    rbx = t10;

    // 0x141a4ff0c: imul rbx, rdi
    rbx = t11;

    // 0x141a4ff10: mov rcx, rbx
    rcx = v4345;

    // 0x141a4ff13: shr rcx, 0x3c
    rcx = t12;

    // 0x141a4ff17: mov r8, rbx
    r8 = v4345;

    // 0x141a4ff1a: shr r8, 0x20
    r8 = t13;

    // 0x141a4ff1e: shr r8, cl
    r8 = t14;

    // 0x141a4ff2b: xor r13, r14
    r13 = t15;

    // 0x141a4ff2e: imul r13, r14
    r13 = t16;

    // 0x141a4ff32: mov rcx, r13
    rcx = v4383;

    // 0x141a4ff35: shr rcx, 0x3c
    rcx = t17;

    // 0x141a4ff39: mov r15, r13
    r15 = v4383;

    // 0x141a4ff3c: shr r15, 0x20
    r15 = t18;

    // 0x141a4ff40: shr r15, cl
    r15 = t19;

    // 0x141a4ff43: xor r8, rbx
    r8 = t20;

    // 0x141a4ff46: imul r8, rdi
    r8 = t21;

    // 0x141a4ff4a: xor r15, r13
    r15 = t22;

    // 0x141a4ff4d: imul r15, r14
    r15 = t23;

    // 0x141a4ff55: mov rsi, rax
    rsi = v3866;

    // 0x141a4ff5a: mov rax, qword ptr [rbp - 0x58]
    rax = v2897;

    // 0x141a4ff71: sub rdi, r10
    rdi = v4462;

    // 0x141a4ff74: imul rdi, rcx
    rdi = v4464;

    // 0x141a4ff78: mov r12, rdi
    r12 = v4472;

    // 0x141a4ff7b: xor r8, r15
    r8 = t24;

    // 0x141a4ff8d: sete dil
    rdi = t25;

    // 0x141a4ff9e: mov rbx, rdx
    rbx = v4334;

    // 0x141a4ffa1: xor rbx, r8
    rbx = t26;

    // 0x141a4ffa4: imul rbx, r8
    rbx = t27;

    // 0x141a4ffa8: mov rcx, rbx
    rcx = v4522;

    // 0x141a4ffab: shr rcx, 0x3c
    rcx = t28;

    // 0x141a4ffaf: mov r14, rbx
    r14 = v4522;

    // 0x141a4ffb2: shr r14, 0x20
    r14 = t29;

    // 0x141a4ffb6: shr r14, cl
    r14 = t30;

    // 0x141a4ffb9: xor r14, rbx
    r14 = t31;

    // 0x141a4ffbc: imul r14, r8
    r14 = t32;

    // 0x141a4ffc0: mov ebx, edi
    rbx = t33;

    // 0x141a4ffc2: and ebx, eax
    rbx = t34;

    // 0x141a4ffc4: xor r14, r15
    r14 = t35;

    // 0x141a4ffd6: sete al
    rax = t36;

    // 0x141a4ffd9: mov edi, eax
    rdi = t37;

    // 0x141a4ffe8: mov r14, rdx
    r14 = v4334;

    // 0x141a4fff2: xor r14, r8
    r14 = t38;

    // 0x141a4fff5: imul r14, r8
    r14 = t39;

    // 0x141a4fff9: mov rcx, r14
    rcx = v4631;

    // 0x141a4fffc: shr rcx, 0x3c
    rcx = t40;

    // 0x141a50000: mov r13, r14
    r13 = v4631;

    // 0x141a50003: shr r13, 0x20
    r13 = t41;

    // 0x141a50007: shr r13, cl
    r13 = t42;

    // 0x141a5000a: xor r13, r14
    r13 = t43;

    // 0x141a5000d: imul r13, r8
    r13 = t44;

    // 0x141a50011: xor r13, r15
    r13 = t45;

    // 0x141a50023: sete al
    rax = t46;

    // 0x141a50026: mov r8d, eax
    r8 = t47;

    // 0x141a50036: mov r13, rdx
    r13 = v4334;

    // 0x141a50039: xor r13, r14
    r13 = t48;

    // 0x141a5003c: imul r13, r14
    r13 = t49;

    // 0x141a50040: mov rcx, r13
    rcx = v4718;

    // 0x141a50043: shr rcx, 0x3c
    rcx = t50;

    // 0x141a50047: mov rax, r13
    rax = v4718;

    // 0x141a5004a: shr rax, 0x20
    rax = t51;

    // 0x141a5004e: shr rax, cl
    rax = t52;

    // 0x141a50051: mov ecx, edi
    rcx = t37;

    // 0x141a50053: and ecx, r8d
    rcx = t53;

    // 0x141a50056: and ecx, ebx
    rcx = t54;

    // 0x141a50058: mov rdx, rcx
    rdx = v4758;

    // 0x141a5005f: xor rax, r13
    rax = t55;

    // 0x141a50062: imul rax, r14
    rax = t56;

    // 0x141a50066: xor rax, r15
    rax = t57;

    // 0x141a50070: add r12, r10
    r12 = v4476;

    // 0x141a50073: mov rcx, rax
    rcx = v4789;

    // 0x141a50076: sub rcx, r12
    rcx = t58;

    // 0x141a50083: add rax, rcx
    rax = t59;

    // 0x141a50086: imul rax, rdx
    rax = t60;

    // 0x141a5009b: mov rbx, r11
    rbx = v3665;

    // 0x141a5009e: xor rbx, r10
    rbx = t61;

    // 0x141a500a1: imul rbx, r10
    rbx = t62;

    // 0x141a500a5: mov rcx, rbx
    rcx = v4861;

    // 0x141a500a8: shr rcx, 0x3c
    rcx = t63;

    // 0x141a500ac: mov r15, rbx
    r15 = v4861;

    // 0x141a500af: shr r15, 0x20
    r15 = t64;

    // 0x141a500b3: shr r15, cl
    r15 = t65;

    // 0x141a500ca: sub r8, rax
    r8 = t66;

    // 0x141a500cd: xor r15, rbx
    r15 = t67;

    // 0x141a500d0: imul r15, r10
    r15 = t68;

    // 0x141a500de: mov rbx, r11
    rbx = v3665;

    // 0x141a500e1: xor rbx, r10
    rbx = t69;

    // 0x141a500e4: imul rbx, r10
    rbx = t70;

    // 0x141a500e8: mov rcx, rbx
    rcx = v4941;

    // 0x141a500eb: shr rcx, 0x3c
    rcx = t71;

    // 0x141a500ef: mov r14, rbx
    r14 = v4941;

    // 0x141a500f2: shr r14, 0x20
    r14 = t72;

    // 0x141a500f6: shr r14, cl
    r14 = t73;

    // 0x141a500f9: xor r14, rbx
    r14 = t74;

    // 0x141a500fc: imul r14, r10
    r14 = t75;

    // 0x141a50100: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2983;

    // 0x141a5011b: xor r14, r15
    r14 = t76;

    // 0x141a5012d: sete al
    rax = t77;

    // 0x141a5013d: mov rbx, r11
    rbx = v3665;

    // 0x141a50140: xor rbx, r10
    rbx = t78;

    // 0x141a50143: imul rbx, r10
    rbx = t79;

    // 0x141a50147: mov rcx, rbx
    rcx = v5064;

    // 0x141a5014a: shr rcx, 0x3c
    rcx = t80;

    // 0x141a5014e: mov r14, rbx
    r14 = v5064;

    // 0x141a50151: shr r14, 0x20
    r14 = t81;

    // 0x141a50155: shr r14, cl
    r14 = t82;

    // 0x141a50158: xor r14, rbx
    r14 = t83;

    // 0x141a5015b: imul r14, r10
    r14 = t84;

    // 0x141a5015f: mov ebx, eax
    rbx = t85;

    // 0x141a50163: xor r14, r15
    r14 = t86;

    // 0x141a50175: sete al
    rax = t87;

    // 0x141a50178: mov edx, eax
    rdx = t88;

    // 0x141a50187: mov r14, r11
    r14 = v3665;

    // 0x141a5018a: xor r14, r10
    r14 = t89;

    // 0x141a5018d: imul r14, r10
    r14 = t90;

    // 0x141a50191: mov rcx, r14
    rcx = v5161;

    // 0x141a50194: shr rcx, 0x3c
    rcx = t91;

    // 0x141a50198: mov r13, r14
    r13 = v5161;

    // 0x141a5019b: shr r13, 0x20
    r13 = t92;

    // 0x141a5019f: shr r13, cl
    r13 = t93;

    // 0x141a501ac: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3771;

    // 0x141a501b6: xor r13, r14
    r13 = t94;

    // 0x141a501b9: imul r13, r10
    r13 = t95;

    // 0x141a501bd: xor r13, r15
    r13 = t96;

    // 0x141a501dd: sete al
    rax = t97;

    // 0x141a501e3: mov ecx, edx
    rcx = t88;

    // 0x141a501e5: and ecx, eax
    rcx = t98;

    // 0x141a501e9: mov r14, rcx
    r14 = v5256;

    // 0x141a501fa: xor r11, rax
    r11 = t99;

    // 0x141a501fd: imul r11, rax
    r11 = t100;

    // 0x141a50201: mov rcx, r11
    rcx = v5285;

    // 0x141a50204: shr rcx, 0x3c
    rcx = t101;

    // 0x141a50208: mov rbx, r11
    rbx = v5285;

    // 0x141a5020b: shr rbx, 0x20
    rbx = t102;

    // 0x141a5020f: shr rbx, cl
    rbx = t103;

    // 0x141a50212: xor rbx, r11
    rbx = t104;

    // 0x141a50215: imul rbx, rax
    rbx = t105;

    // 0x141a50219: xor rbx, r15
    rbx = t106;

    // 0x141a5021c: mov rax, rbx
    rax = v5325;

    // 0x141a5021f: sub rax, r12
    rax = t107;

    // 0x141a50222: mov r10, qword ptr [rbp - 0xa0]
    r10 = v4835;

    // 0x141a50229: sub rax, r10
    rax = t108;

    // 0x141a5022c: sub rax, r8
    rax = v5344;

    // 0x141a50239: mov r11, rsi
    r11 = v5233;

    // 0x141a5023c: xor r11, r9
    r11 = v5360;

    // 0x141a50243: mov rcx, r11
    rcx = v5371;

    // 0x141a5024a: mov rdx, r11
    rdx = v5371;

    // 0x141a50251: shr rdx, cl
    rdx = v5386;

    // 0x141a5025e: add r15, rax
    r15 = t109;

    // 0x141a50272: mov r11, rsi
    r11 = v5233;

    // 0x141a50275: xor r11, r9
    r11 = v5421;

    // 0x141a5027c: mov rcx, r11
    rcx = v5432;

    // 0x141a50283: mov rax, r11
    rax = v5432;

    // 0x141a502bc: mov r9, rsi
    r9 = v5233;

    // 0x141a502bf: xor r9, rdx
    r9 = v5504;

    // 0x141a502c6: mov rcx, r9
    rcx = v5515;

    // 0x141a502cd: mov r14, r9
    r14 = v5515;

    // 0x141a50306: mov r14, rsi
    r14 = v5233;

    // 0x141a50309: xor r14, rdx
    r14 = v5592;

    // 0x141a50310: mov rcx, r14
    rcx = v5603;

    // 0x141a50317: mov r13, r14
    r13 = v5603;

    // 0x141a50354: xor rsi, r14
    rsi = v5692;

    // 0x141a5035b: mov rcx, rsi
    rcx = v5701;

    // 0x141a50362: mov rdx, rsi
    rdx = v5701;

    // 0x141a50386: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3637;

    // 0x141a5038d: add rsi, rbx
    rsi = t110;

    // 0x141a50390: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5256;

    // 0x141a5039f: mov rax, rcx
    rax = v5764;

    // 0x141a503a2: mov r8, rcx
    r8 = v5764;

    // 0x141a503a5: sub rax, rsi
    rax = v5799;

    // 0x141a503b8: mov rbx, rcx
    rbx = v5821;

    // 0x141a503bb: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4807;

    // 0x141a503c5: sub rdx, r10
    rdx = t111;

    // 0x141a503c8: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5005;

    // 0x141a503cc: sub rdx, rcx
    rdx = v5841;

    // 0x141a503cf: sub rdx, r15
    rdx = v5851;

    // 0x141a503dc: add rsi, rdx
    rsi = t112;

    // 0x141a503df: mov rdx, r11
    rdx = v5831;

    // 0x141a503e5: add rdx, r10
    rdx = t113;

    // 0x141a503e8: add rdx, rcx
    rdx = v5887;

    // 0x141a503eb: add rdx, r15
    rdx = v5895;

    // 0x141a503f8: add r10, rdx
    r10 = t114;

    // 0x141a503ff: add r10, rsi
    r10 = v5913;

    // 0x141a50406: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4156;

    // 0x141a5040a: add rcx, qword ptr [rbp - 0xb8]
    rcx = t115;

    // 0x141a50419: mov r11, r9
    r11 = v5737;

    // 0x141a5041c: or r11, rdi
    r11 = v5782;

    // 0x141a5041f: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v4444;

    // 0x141a50426: imul rcx, rbx
    rcx = v5946;

    // 0x141a5042a: mov rax, qword ptr [rbp - 0xd0]
    rax = v4175;

    // 0x141a50431: sub rax, rcx
    rax = t116;

    // 0x141a50434: add rcx, qword ptr [rbp - 0x40]
    rcx = t117;

    // 0x141a50442: add r13, rcx
    r13 = t118;

    // 0x141a50445: mov r8, qword ptr [rbp - 0x80]
    r8 = v2831;

    // 0x141a50456: or r14, qword ptr [rbp - 0x48]
    r14 = v2867;

    // 0x141a5045a: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4992;

    // 0x141a50461: or r14, rdx
    r14 = v6034;

    // 0x141a5047d: add rcx, r9
    rcx = v6049;

    // 0x141a50480: imul rcx, rbx
    rcx = v6051;

    // 0x141a50498: mov rsi, qword ptr [rbp - 8]
    rsi = v4758;

    // 0x141a5049c: imul rdi, rsi
    rdi = t119;

    // 0x141a504a4: sub r9, rdi
    r9 = t120;

    // 0x141a504b1: add r12, r9
    r12 = t121;

    // 0x141a504b8: or rdx, rsi
    rdx = v6092;

    // 0x141a504bb: or rdx, r11
    rdx = v6131;

    // 0x141a504be: imul rax, rdx
    rax = t122;

    // 0x141a504c2: add r13, rax
    r13 = t123;

    // 0x141a504c5: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2673;

    // 0x141a504e0: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3650;

    // 0x141a504e7: sub rcx, r13
    rcx = t124;

    // 0x141a504f4: add rax, rcx
    rax = t125;

    // 0x141a504f7: or r14, rsi
    r14 = v6092;

    // 0x141a504fa: or r14, r11
    r14 = v6210;

    // 0x141a504fd: imul r14, rax
    r14 = t126;

    // 0x141a5050e: add rax, r14
    rax = t127;

    // 0x141a5051f: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2805;

    // 0x141a5052e: add rax, rcx
    rax = v6259;

    // 0x141a50552: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3593;

    // 0x141a5055c: add r14, qword ptr [rbp - 0x108]
    r14 = v6299;

    // 0x141a50563: imul rcx, rbx
    rcx = v6309;

    // 0x141a5057a: imul r14, rdx
    r14 = t128;

    // 0x141a5057e: add rax, r14
    rax = t129;

    // 0x141a50592: mov rcx, qword ptr [rbp - 0x118]
    rcx = v2818;

    // 0x141a50599: imul rax, rcx
    rax = t130;

    // 0x141a505a1: add rax, rcx
    rax = v6380;

    // 0x141a505bc: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3822;

    // 0x141a505c3: or rcx, rax
    rcx = v6418;

    // 0x141a5060c: imul rax, rbx
    rax = v6475;

    // 0x141a50610: add r13, qword ptr [rbp - 0x100]
    r13 = t131;

    // 0x141a5061a: sub r13, rax
    r13 = t132;

    // 0x141a5061d: imul r13, rdx
    r13 = t133;

    // 0x141a50621: add r13, r14
    r13 = t134;

    // 0x141a50642: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3663;

    // 0x141a5064f: mov edx, dword ptr [rbp - 0x6c]
    rdx = t135;

    // 0x141a50652: and edx, dword ptr [rbp - 0x58]
    rdx = t136;

    // 0x141a50655: mov ebx, dword ptr [rbp - 0x74]
    rbx = t137;

    // 0x141a50658: and ebx, dword ptr [rbp - 0x70]
    rbx = t138;

    // 0x141a5065b: and ebx, edx
    rbx = t139;

    // 0x141a5065d: mov edx, dword ptr [rbp - 0x68]
    rdx = t140;

    // 0x141a50660: and edx, dword ptr [rbp - 0x64]
    rdx = t141;

    // 0x141a50663: mov rax, qword ptr [rbp - 0x50]
    rax = v2983;

    // 0x141a50667: mov r13d, dword ptr [rbp - 0x30]
    r13 = t142;

    // 0x141a50674: mov r10, r8
    r10 = v6623;

    // 0x141a50690: imul eax, ebx
    rax = t143;

    // 0x141a50693: mov r15, qword ptr [rbp - 0x18]
    r15 = v3637;

    // 0x141a506a8: add eax, r14d
    rax = t144;

    // 0x141a506ae: sub r13d, eax
    r13 = t145;

    // 0x141a506b5: add r13d, eax
    r13 = t144;

    // 0x141a506bd: sub eax, r13d
    rax = t146;

    // 0x141a506c4: add eax, r13d
    rax = t144;

    // 0x141a506d9: imul eax, ebx
    rax = t147;

    // 0x141a506dc: add eax, r14d
    rax = t148;

    // 0x141a506ec: mov r13, qword ptr [rbp - 0x10]
    r13 = v4312;

    // 0x141a506f4: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v4789;

    // 0x141a506fb: sub rbx, rsi
    rbx = t149;

    // 0x141a506fe: sub rbx, r14
    rbx = v6797;

    // 0x141a50701: add rdx, r14
    rdx = v6674;

    // 0x141a50704: add r14, rcx
    r14 = v6678;

    // 0x141a5070b: sub ecx, eax
    rcx = t150;

    // 0x141a50711: add ecx, eax
    rcx = t148;

    // 0x141a50718: sub eax, ecx
    rax = t151;

    // 0x141a5071e: add eax, ecx
    rax = t148;

    // 0x141a50730: add rax, rbx
    rax = t152;

    // 0x141a50733: imul rax, qword ptr [rbp - 8]
    rax = t153;

    // 0x141a50738: add rdx, rax
    rdx = t154;

    // 0x141a50745: sub rcx, rdx
    rcx = t155;

    // 0x141a50748: add r14, rax
    r14 = t156;

    // 0x141a5074f: lea rax, [rcx + r14]
    rax = v6919;

    // 0x141a50753: add rax, 0x77bc2
    rax = t157;

    // 0x141a5076a: add rax, qword ptr [rbp - 0x98]
    rax = v6952;

    // 0x141a50771: add rax, qword ptr [rbp - 0x38]
    rax = v6954;

    // 0x141a507a5: sub r9, r12
    r9 = v6109;

    // 0x141a507b2: add rcx, r9
    rcx = t158;

    // 0x141a507b9: add rax, rsi
    rax = v6545;

    // 0x141a507c0: add rax, qword ptr [rbp - 0x40]
    rax = t159;

    // 0x141a507c4: add rax, r12
    rax = v7054;

    // 0x141a507c7: add rax, rcx
    rax = v7062;

    // 0x141a507d4: add rcx, rax
    rcx = t160;

    // 0x141a507d7: add rcx, qword ptr [rbp - 0x28]
    rcx = t161;

    // 0x141a507db: mov r12, rdi
    r12 = v6157;

    // 0x141a507e5: pop rbp
    rbp = v2057;

    // 0x140394571: mov rsp, r12
    rsp = v7096;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6149;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6238;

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
    rax = v6359;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6390;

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
    rdx = v6515;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140394581: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t162;
    *(uint8_t*)0x7fff001fee4e = t163;
    *(uint8_t*)0x7fff001fee4d = t164;
    *(uint8_t*)0x7fff001fee4c = t165;
    *(uint8_t*)0x7fff001fee4b = t166;
    *(uint8_t*)0x7fff001fee4a = t167;
    *(uint8_t*)0x7fff001fee49 = t168;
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
    *(uint8_t*)0x7fff001fee77 = t169;
    *(uint8_t*)0x7fff001fee76 = t170;
    *(uint8_t*)0x7fff001fee75 = t171;
    *(uint8_t*)0x7fff001fee74 = t172;
    *(uint8_t*)0x7fff001fee73 = t173;
    *(uint8_t*)0x7fff001fee72 = t174;
    *(uint8_t*)0x7fff001fee71 = t175;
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
    *(uint8_t*)0x7fff001fee97 = t176;
    *(uint8_t*)0x7fff001fee96 = t177;
    *(uint8_t*)0x7fff001fee95 = t178;
    *(uint8_t*)0x7fff001fee94 = t179;
    *(uint8_t*)0x7fff001fee93 = t180;
    *(uint8_t*)0x7fff001fee92 = t181;
    *(uint8_t*)0x7fff001fee91 = t182;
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
    *(uint8_t*)0x7fff001feecf = t183;
    *(uint8_t*)0x7fff001feece = t184;
    *(uint8_t*)0x7fff001feecd = t185;
    *(uint8_t*)0x7fff001feecc = t186;
    *(uint8_t*)0x7fff001feecb = t187;
    *(uint8_t*)0x7fff001feeca = t188;
    *(uint8_t*)0x7fff001feec9 = t189;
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
    *(uint8_t*)0x7fff001fee27 = t190;
    *(uint8_t*)0x7fff001fee26 = t191;
    *(uint8_t*)0x7fff001fee25 = t192;
    *(uint8_t*)0x7fff001fee24 = t193;
    *(uint8_t*)0x7fff001fee23 = t194;
    *(uint8_t*)0x7fff001fee22 = t195;
    *(uint8_t*)0x7fff001fee21 = t196;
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
    *(uint8_t*)0x7fff001fef2f = t197;
    *(uint8_t*)0x7fff001fef2e = t198;
    *(uint8_t*)0x7fff001fef2d = t199;
    *(uint8_t*)0x7fff001fef2c = t200;
    *(uint8_t*)0x7fff001fef2b = t201;
    *(uint8_t*)0x7fff001fef2a = t202;
    *(uint8_t*)0x7fff001fef29 = t203;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t204;
    *(uint8_t*)0x7fff001fef3e = t205;
    *(uint8_t*)0x7fff001fef3d = t206;
    *(uint8_t*)0x7fff001fef3c = t207;
    *(uint8_t*)0x7fff001fef3b = t208;
    *(uint8_t*)0x7fff001fef3a = t209;
    *(uint8_t*)0x7fff001fef39 = t210;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t211;
    *(uint8_t*)0x7fff001fef46 = t212;
    *(uint8_t*)0x7fff001fef45 = t213;
    *(uint8_t*)0x7fff001fef44 = t214;
    *(uint8_t*)0x7fff001fef43 = t215;
    *(uint8_t*)0x7fff001fef42 = t216;
    *(uint8_t*)0x7fff001fef41 = t217;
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
    *(uint8_t*)0x7fff001fef67 = t218;
    *(uint8_t*)0x7fff001fef66 = t219;
    *(uint8_t*)0x7fff001fef65 = t220;
    *(uint8_t*)0x7fff001fef64 = t221;
    *(uint8_t*)0x7fff001fef63 = t222;
    *(uint8_t*)0x7fff001fef62 = t223;
    *(uint8_t*)0x7fff001fef61 = t224;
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
    *(uint8_t*)0x7fff001fef97 = t225;
    *(uint8_t*)0x7fff001fef96 = t226;
    *(uint8_t*)0x7fff001fef95 = t227;
    *(uint8_t*)0x7fff001fef94 = t228;
    *(uint8_t*)0x7fff001fef93 = t229;
    *(uint8_t*)0x7fff001fef92 = t230;
    *(uint8_t*)0x7fff001fef91 = t231;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t232;
    *(uint8_t*)0x7fff001fef9e = t233;
    *(uint8_t*)0x7fff001fef9d = t234;
    *(uint8_t*)0x7fff001fef9c = t235;
    *(uint8_t*)0x7fff001fef9b = t236;
    *(uint8_t*)0x7fff001fef9a = t237;
    *(uint8_t*)0x7fff001fef99 = t238;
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
    *(uint8_t*)0x7fff001fefb7 = t239;
    *(uint8_t*)0x7fff001fefb6 = t240;
    *(uint8_t*)0x7fff001fefb5 = t241;
    *(uint8_t*)0x7fff001fefb4 = t242;
    *(uint8_t*)0x7fff001fefb3 = t243;
    *(uint8_t*)0x7fff001fefb2 = t244;
    *(uint8_t*)0x7fff001fefb1 = t245;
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

    // 0x14049d491: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1421c86a6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1421c86b4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1421c86c9: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141a4fa1e: push rbp
    *(uint8_t*)0x7fff001fee37 = t218;
    *(uint8_t*)0x7fff001fee36 = t219;
    *(uint8_t*)0x7fff001fee35 = t220;
    *(uint8_t*)0x7fff001fee34 = t221;
    *(uint8_t*)0x7fff001fee33 = t222;
    *(uint8_t*)0x7fff001fee32 = t223;
    *(uint8_t*)0x7fff001fee31 = t224;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141a4fa31: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v2805;

    // 0x141a4fa40: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t246;
    *(uint8_t*)0x7fff001fed1e = t247;
    *(uint8_t*)0x7fff001fed1d = t248;
    *(uint8_t*)0x7fff001fed1c = t249;
    *(uint8_t*)0x7fff001fed1b = t250;
    *(uint8_t*)0x7fff001fed1a = t251;
    *(uint8_t*)0x7fff001fed19 = t252;
    *(uint64_t*)0x7fff001fed18 = v2818;

    // 0x141a4fa6b: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x5aaf4ba8700e9cf3;

    // 0x141a4fa72: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2867;

    // 0x141a4fa82: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x5aaf4ba8700e9cf4;

    // 0x141a4fa8c: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2897;

    // 0x141a4faa0: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0xae;
    *(uint8_t*)0x7fff001fedb6 = 0xf6;
    *(uint8_t*)0x7fff001fedb5 = 0xbe;
    *(uint8_t*)0x7fff001fedb4 = 0xc5;
    *(uint8_t*)0x7fff001fedb3 = 0x44;
    *(uint8_t*)0x7fff001fedb2 = 0xa9;
    *(uint8_t*)0x7fff001fedb1 = 0x31;
    *(uint64_t*)0x7fff001fedb0 = v2831;

    // 0x141a4faca: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xde2a861d841b4dfa;

    // 0x141a4fad3: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2983;

    // 0x141a4faf6: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t253;
    *(uint8_t*)0x7fff001fee26 = t254;
    *(uint8_t*)0x7fff001fee25 = t255;
    *(uint8_t*)0x7fff001fee24 = t256;
    *(uint8_t*)0x7fff001fee23 = t257;
    *(uint8_t*)0x7fff001fee22 = t258;
    *(uint8_t*)0x7fff001fee21 = t259;
    *(uint64_t*)0x7fff001fee20 = v3012;

    // 0x141a4fb0a: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t260;
    *(uint8_t*)0x7fff001fee2e = t261;
    *(uint8_t*)0x7fff001fee2d = t262;
    *(uint8_t*)0x7fff001fee2c = t263;
    *(uint8_t*)0x7fff001fee2b = t264;
    *(uint8_t*)0x7fff001fee2a = t265;
    *(uint8_t*)0x7fff001fee29 = t266;
    *(uint64_t*)0x7fff001fee28 = v3033;

    // 0x141a4fb5b: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x2400000000;

    // 0x141a4fb7e: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3198;

    // 0x141a4fb9a: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x141a4fbb6: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3275;

    // 0x141a4fc07: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a4fc42: cmp qword ptr [rbp - 0x18], r15
    *(bytes<0>*)<sym> = v3275;

    // 0x141a4fc49: cmp r9, r15
    *(bytes<0>*)<sym> = v3317;

    // 0x141a4fc68: cmp rcx, r11
    *(bytes<0>*)<sym> = v3372;

    // 0x141a4fc82: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x29;
    *(uint8_t*)0x7fff001fed3e = 0x89;
    *(uint8_t*)0x7fff001fed3d = 0x18;
    *(uint8_t*)0x7fff001fed3c = 0x10;
    *(uint8_t*)0x7fff001fed3b = 0x89;
    *(uint8_t*)0x7fff001fed3a = 0xe8;
    *(uint8_t*)0x7fff001fed39 = 0x7f;
    *(uint64_t*)0x7fff001fed38 = v3593;

    // 0x141a4fca1: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x81;
    *(uint8_t*)0x7fff001fee1e = 0x6b;
    *(uint8_t*)0x7fff001fee1d = 0x12;
    *(uint8_t*)0x7fff001fee1c = 0x6c;
    *(uint8_t*)0x7fff001fee1b = 0x6d;
    *(uint8_t*)0x7fff001fee1a = 0xf0;
    *(uint8_t*)0x7fff001fee19 = 0xd0;
    *(uint64_t*)0x7fff001fee18 = v3637;

    // 0x141a4fca9: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t267;
    *(uint8_t*)0x7fff001fed46 = t268;
    *(uint8_t*)0x7fff001fed45 = t269;
    *(uint8_t*)0x7fff001fed44 = t270;
    *(uint8_t*)0x7fff001fed43 = t271;
    *(uint8_t*)0x7fff001fed42 = t272;
    *(uint8_t*)0x7fff001fed41 = t273;
    *(uint64_t*)0x7fff001fed40 = v3650;

    // 0x141a4fccc: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t274;
    *(uint8_t*)0x7fff001fed36 = t275;
    *(uint8_t*)0x7fff001fed35 = t276;
    *(uint8_t*)0x7fff001fed34 = t277;
    *(uint8_t*)0x7fff001fed33 = t278;
    *(uint8_t*)0x7fff001fed32 = t279;
    *(uint8_t*)0x7fff001fed31 = t280;
    *(uint64_t*)0x7fff001fed30 = v3669;

    // 0x141a4fcd7: mov qword ptr [r14 + rdi], rax
    *(uint8_t*)0x7fff001ff00f = 0x29;
    *(uint8_t*)0x7fff001ff00e = 0x89;
    *(uint8_t*)0x7fff001ff00d = 0x18;
    *(uint8_t*)0x7fff001ff00c = 0x10;
    *(uint8_t*)0x7fff001ff00b = 0x89;
    *(uint8_t*)0x7fff001ff00a = 0xe8;
    *(uint8_t*)0x7fff001ff009 = 0x7f;
    *(uint64_t*)0x7fff001ff008 = v3627;

    // 0x141a4fd22: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3663;

    // 0x141a4fd2c: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0xdf;
    *(uint8_t*)0x7fff001fee06 = 0xe2;
    *(uint8_t*)0x7fff001fee05 = 0x6a;
    *(uint8_t*)0x7fff001fee04 = 0xca;
    *(uint64_t*)0x7fff001fee00 = v3771;

    // 0x141a4fd53: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3822;

    // 0x141a4fd60: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x141a4fe69: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v4136;

    // 0x141a4fe7a: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v4156;

    // 0x141a4fe81: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t281;
    *(uint8_t*)0x7fff001fed66 = t282;
    *(uint8_t*)0x7fff001fed65 = t283;
    *(uint8_t*)0x7fff001fed64 = t284;
    *(uint8_t*)0x7fff001fed63 = t285;
    *(uint8_t*)0x7fff001fed62 = t286;
    *(uint8_t*)0x7fff001fed61 = t287;
    *(uint64_t*)0x7fff001fed60 = v4175;

    // 0x141a4fe90: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0xef;
    *(uint8_t*)0x7fff001fed5e = 0xac;
    *(uint8_t*)0x7fff001fed5d = 0x27;
    *(uint8_t*)0x7fff001fed5c = 0xac;
    *(uint8_t*)0x7fff001fed5b = 0x14;
    *(uint8_t*)0x7fff001fed5a = 0x65;
    *(uint8_t*)0x7fff001fed59 = 0x39;
    *(uint64_t*)0x7fff001fed58 = v4198;

    // 0x141a4fee4: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6b1971cdc9c11ca6;

    // 0x141a4fef5: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4312;

    // 0x141a4ff60: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4444;

    // 0x141a4ff8a: cmp r8, rcx
    *(bytes<0>*)<sym> = t288;

    // 0x141a4ff91: mov dword ptr [rbp - 0x74], edi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = t289;
    *(uint32_t*)0x7fff001fedbc = t290;

    // 0x141a4ffc0: mov ebx, edi
    *(bytes<0>*)<sym> = t290;

    // 0x141a4ffc2: and ebx, eax
    *(bytes<0>*)<sym> = t291;

    // 0x141a4ffd3: cmp r14, rcx
    *(bytes<0>*)<sym> = t292;

    // 0x141a4ffd9: mov edi, eax
    *(bytes<0>*)<sym> = t293;

    // 0x141a4ffdb: mov dword ptr [rbp - 0x6c], eax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = t294;
    *(uint32_t*)0x7fff001fedc4 = t293;

    // 0x141a4ffeb: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t295;
    *(uint8_t*)0x7fff001fed7e = t296;
    *(uint8_t*)0x7fff001fed7d = t297;
    *(uint8_t*)0x7fff001fed7c = t298;
    *(uint8_t*)0x7fff001fed7b = t299;
    *(uint8_t*)0x7fff001fed7a = t300;
    *(uint8_t*)0x7fff001fed79 = t301;
    *(uint64_t*)0x7fff001fed78 = v4334;

    // 0x141a50020: cmp r13, rcx
    *(bytes<0>*)<sym> = t302;

    // 0x141a50026: mov r8d, eax
    *(bytes<0>*)<sym> = t303;

    // 0x141a50029: mov dword ptr [rbp - 0x70], eax
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = t304;
    *(uint32_t*)0x7fff001fedc0 = t303;

    // 0x141a50053: and ecx, r8d
    *(bytes<0>*)<sym> = t305;

    // 0x141a50056: and ecx, ebx
    *(bytes<0>*)<sym> = t306;

    // 0x141a5005b: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t307;
    *(uint8_t*)0x7fff001fee2e = t308;
    *(uint8_t*)0x7fff001fee2d = t309;
    *(uint8_t*)0x7fff001fee2c = t310;
    *(uint8_t*)0x7fff001fee2b = t311;
    *(uint8_t*)0x7fff001fee2a = t312;
    *(uint8_t*)0x7fff001fee29 = t313;
    *(uint64_t*)0x7fff001fee28 = v4758;

    // 0x141a50069: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t314;
    *(uint8_t*)0x7fff001fed6e = t315;
    *(uint8_t*)0x7fff001fed6d = t316;
    *(uint8_t*)0x7fff001fed6c = t317;
    *(uint8_t*)0x7fff001fed6b = t318;
    *(uint8_t*)0x7fff001fed6a = t319;
    *(uint8_t*)0x7fff001fed69 = t320;
    *(uint64_t*)0x7fff001fed68 = v4789;

    // 0x141a5008a: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t321;
    *(uint8_t*)0x7fff001fed96 = t322;
    *(uint8_t*)0x7fff001fed95 = t323;
    *(uint8_t*)0x7fff001fed94 = t324;
    *(uint8_t*)0x7fff001fed93 = t325;
    *(uint8_t*)0x7fff001fed92 = t326;
    *(uint8_t*)0x7fff001fed91 = t327;
    *(uint64_t*)0x7fff001fed90 = v4835;

    // 0x141a500b6: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0xa0;
    *(uint8_t*)0x7fff001fed8e = 0x8e;
    *(uint8_t*)0x7fff001fed8d = 0x9a;
    *(uint8_t*)0x7fff001fed8c = 0x94;
    *(uint8_t*)0x7fff001fed8b = 0x57;
    *(uint8_t*)0x7fff001fed8a = 0xdc;
    *(uint8_t*)0x7fff001fed89 = 0x1b;
    *(uint64_t*)0x7fff001fed88 = v4807;

    // 0x141a5010c: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4992;

    // 0x141a50117: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v5005;

    // 0x141a5012a: cmp r14, rcx
    *(bytes<0>*)<sym> = t328;

    // 0x141a50130: mov dword ptr [rbp - 0x68], eax
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = t329;
    *(uint32_t*)0x7fff001fedc8 = t330;

    // 0x141a5015f: mov ebx, eax
    *(bytes<0>*)<sym> = t330;

    // 0x141a50172: cmp r14, rcx
    *(bytes<0>*)<sym> = t331;

    // 0x141a50178: mov edx, eax
    *(bytes<0>*)<sym> = t332;

    // 0x141a5017a: mov dword ptr [rbp - 0x64], eax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = t333;
    *(uint32_t*)0x7fff001fedcc = t332;

    // 0x141a501b3: mov dword ptr [rax + rcx], esi
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x141a501ca: cmp r13, rax
    *(bytes<0>*)<sym> = t334;

    // 0x141a501e0: mov dword ptr [rbp - 0x30], eax
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = t335;

    // 0x141a501e5: and ecx, eax
    *(bytes<0>*)<sym> = t336;

    // 0x141a501ec: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5256;

    // 0x141a502a8: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x11bc7caf4bd971d5;

    // 0x141a502f5: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x87129e7d7808948a;

    // 0x141a50337: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xdf5834152a1f5353;

    // 0x141a50340: mov dword ptr [rbp - 0x5c], edx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x141a50346: mov dword ptr [rbp - 0x60], r11d
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x141a50398: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5784;

    // 0x141a50402: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t337;
    *(uint8_t*)0x7fff001fee0e = t338;
    *(uint8_t*)0x7fff001fee0d = t339;
    *(uint8_t*)0x7fff001fee0c = t340;
    *(uint8_t*)0x7fff001fee0b = t341;
    *(uint8_t*)0x7fff001fee0a = t342;
    *(uint8_t*)0x7fff001fee09 = t343;
    *(uint64_t*)0x7fff001fee08 = v5925;

    // 0x141a50415: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5954;

    // 0x141a50484: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x5f;
    *(uint8_t*)0x7fff001fedee = 0x71;
    *(uint8_t*)0x7fff001feded = 0x65;
    *(uint8_t*)0x7fff001fedec = 0x6b;
    *(uint8_t*)0x7fff001fedeb = 0xa8;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xbe;
    *(uint64_t*)0x7fff001fede8 = v6059;

    // 0x141a504a0: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t344;
    *(uint8_t*)0x7fff001fedf6 = t345;
    *(uint8_t*)0x7fff001fedf5 = t346;
    *(uint8_t*)0x7fff001fedf4 = t347;
    *(uint8_t*)0x7fff001fedf3 = t348;
    *(uint8_t*)0x7fff001fedf2 = t349;
    *(uint8_t*)0x7fff001fedf1 = t350;
    *(uint64_t*)0x7fff001fedf0 = v6094;

    // 0x141a504cc: mov qword ptr [rdi], r10
    *(uint8_t*)0x7fff001fee47 = t337;
    *(uint8_t*)0x7fff001fee46 = t338;
    *(uint8_t*)0x7fff001fee45 = t339;
    *(uint8_t*)0x7fff001fee44 = t340;
    *(uint8_t*)0x7fff001fee43 = t341;
    *(uint8_t*)0x7fff001fee42 = t342;
    *(uint8_t*)0x7fff001fee41 = t343;
    *(uint64_t*)0x7fff001fee40 = v5925;

    // 0x141a504cf: mov qword ptr [rdi + 8], r13
    *(uint8_t*)0x7fff001fee4f = t351;
    *(uint8_t*)0x7fff001fee4e = t352;
    *(uint8_t*)0x7fff001fee4d = t353;
    *(uint8_t*)0x7fff001fee4c = t354;
    *(uint8_t*)0x7fff001fee4b = t355;
    *(uint8_t*)0x7fff001fee4a = t356;
    *(uint8_t*)0x7fff001fee49 = t357;
    *(uint64_t*)0x7fff001fee48 = v6149;

    // 0x141a50511: mov qword ptr [rdi + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t358;
    *(uint8_t*)0x7fff001fee76 = t359;
    *(uint8_t*)0x7fff001fee75 = t360;
    *(uint8_t*)0x7fff001fee74 = t361;
    *(uint8_t*)0x7fff001fee73 = t362;
    *(uint8_t*)0x7fff001fee72 = t363;
    *(uint8_t*)0x7fff001fee71 = t364;
    *(uint64_t*)0x7fff001fee70 = v6238;

    // 0x141a50531: mov qword ptr [rdi + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6269;

    // 0x141a50581: mov qword ptr [rdi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t365;
    *(uint8_t*)0x7fff001fef36 = t366;
    *(uint8_t*)0x7fff001fef35 = t367;
    *(uint8_t*)0x7fff001fef34 = t368;
    *(uint8_t*)0x7fff001fef33 = t369;
    *(uint8_t*)0x7fff001fef32 = t370;
    *(uint8_t*)0x7fff001fef31 = t371;
    *(uint64_t*)0x7fff001fef30 = v6359;

    // 0x141a505a4: mov qword ptr [rdi + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t372;
    *(uint8_t*)0x7fff001fef66 = t373;
    *(uint8_t*)0x7fff001fef65 = t374;
    *(uint8_t*)0x7fff001fef64 = t375;
    *(uint8_t*)0x7fff001fef63 = t376;
    *(uint8_t*)0x7fff001fef62 = t377;
    *(uint8_t*)0x7fff001fef61 = t378;
    *(uint64_t*)0x7fff001fef60 = v6390;

    // 0x141a50624: mov qword ptr [rdi + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = t379;
    *(uint8_t*)0x7fff001fefb6 = t380;
    *(uint8_t*)0x7fff001fefb5 = t381;
    *(uint8_t*)0x7fff001fefb4 = t382;
    *(uint8_t*)0x7fff001fefb3 = t383;
    *(uint8_t*)0x7fff001fefb2 = t384;
    *(uint8_t*)0x7fff001fefb1 = t385;
    *(uint64_t*)0x7fff001fefb0 = v6515;

    // 0x141a5064f: mov edx, dword ptr [rbp - 0x6c]
    *(bytes<0>*)<sym> = t293;

    // 0x141a50652: and edx, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t386;

    // 0x141a50655: mov ebx, dword ptr [rbp - 0x74]
    *(bytes<0>*)<sym> = t290;

    // 0x141a50658: and ebx, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t387;

    // 0x141a5065b: and ebx, edx
    *(bytes<0>*)<sym> = t388;

    // 0x141a5065d: mov edx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t330;

    // 0x141a50660: and edx, dword ptr [rbp - 0x64]
    *(bytes<0>*)<sym> = t389;

    // 0x141a50667: mov r13d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t335;

    // 0x141a50690: imul eax, ebx
    *(bytes<0>*)<sym> = t390;

    // 0x141a506a8: add eax, r14d
    *(bytes<0>*)<sym> = t391;

    // 0x141a506ae: sub r13d, eax
    *(bytes<0>*)<sym> = t392;

    // 0x141a506bd: sub eax, r13d
    *(bytes<0>*)<sym> = t393;

    // 0x141a506c7: mov dword ptr [rdi + 0x198], eax
    *(uint8_t*)0x7fff001fefdb = t394;
    *(uint8_t*)0x7fff001fefda = t395;
    *(uint8_t*)0x7fff001fefd9 = t396;
    *(uint32_t*)0x7fff001fefd8 = v6686;

    // 0x141a506d9: imul eax, ebx
    *(bytes<0>*)<sym> = t397;

    // 0x141a506dc: add eax, r14d
    *(bytes<0>*)<sym> = t398;

    // 0x141a5070b: sub ecx, eax
    *(bytes<0>*)<sym> = t399;

    // 0x141a50718: sub eax, ecx
    *(bytes<0>*)<sym> = t400;

    // 0x141a50720: mov dword ptr [rdi + 0x19c], eax
    *(uint8_t*)0x7fff001fefdf = t401;
    *(uint8_t*)0x7fff001fefde = t402;
    *(uint8_t*)0x7fff001fefdd = t403;
    *(uint8_t*)0x7fff001fefdc = t404;
    *(uint32_t*)0x7fff001fefdc = v6770;

    // 0x141a50759: mov qword ptr [rdi + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t405;
    *(uint8_t*)0x7fff001fefe6 = t406;
    *(uint8_t*)0x7fff001fefe5 = t407;
    *(uint8_t*)0x7fff001fefe4 = t408;
    *(uint8_t*)0x7fff001fefe3 = t409;
    *(uint8_t*)0x7fff001fefe2 = t410;
    *(uint8_t*)0x7fff001fefe1 = t411;
    *(uint64_t*)0x7fff001fefe0 = v6933;

    // 0x141a50775: mov qword ptr [rdi + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x57;
    *(uint8_t*)0x7fff001fefee = 0xf7;
    *(uint8_t*)0x7fff001fefed = 0xd7;
    *(uint8_t*)0x7fff001fefec = 0x74;
    *(uint8_t*)0x7fff001fefeb = 0x57;
    *(uint8_t*)0x7fff001fefea = 0x79;
    *(uint8_t*)0x7fff001fefe9 = 0xfe;
    *(uint64_t*)0x7fff001fefe8 = v6962;

    // 0x141a50790: mov qword ptr [rdi + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0x3a;
    *(uint8_t*)0x7fff001feff6 = 0x38;
    *(uint8_t*)0x7fff001feff5 = 0x3d;
    *(uint8_t*)0x7fff001feff4 = 0x4e;
    *(uint8_t*)0x7fff001feff3 = 0xb5;
    *(uint8_t*)0x7fff001feff2 = 0x9;
    *(uint8_t*)0x7fff001feff1 = 0xaa;
    *(uint64_t*)0x7fff001feff0 = v6991;

    // 0x140394574: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x45;
    *(uint64_t*)0x7fff001fee38 = 0x140394579;

    // 0x140394581: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x45;
    *(uint64_t*)0x7fff001feff8 = 0x140394585;

    // 0x2989181089e87f88: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t412;
    *(uint8_t*)0x2989181089e87f88 = t412;

    // 0x2989181089e87f8a: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t413;
    *(uint8_t*)0x2989181089e87f88 = t413;

    // 0x2989181089e87f8c: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t414;
    *(uint8_t*)0x2989181089e87f88 = t414;

    // 0x2989181089e87f8e: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t415;
    *(uint8_t*)0x2989181089e87f88 = t415;

    // 0x2989181089e87f90: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t416;
    *(uint8_t*)0x2989181089e87f88 = t416;

    // 0x2989181089e87f92: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t417;
    *(uint8_t*)0x2989181089e87f88 = t417;

    // 0x2989181089e87f94: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t418;
    *(uint8_t*)0x2989181089e87f88 = t418;

    // 0x2989181089e87f96: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t419;
    *(uint8_t*)0x2989181089e87f88 = t419;

    // 0x2989181089e87f98: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t420;
    *(uint8_t*)0x2989181089e87f88 = t420;

    // 0x2989181089e87f9a: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t421;
    *(uint8_t*)0x2989181089e87f88 = t421;

    // 0x2989181089e87f9c: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t422;
    *(uint8_t*)0x2989181089e87f88 = t422;

    // 0x2989181089e87f9e: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t423;
    *(uint8_t*)0x2989181089e87f88 = t423;

    // 0x2989181089e87fa0: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t424;
    *(uint8_t*)0x2989181089e87f88 = t424;

    // 0x2989181089e87fa2: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t425;
    *(uint8_t*)0x2989181089e87f88 = t425;

    // 0x2989181089e87fa4: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t426;
    *(uint8_t*)0x2989181089e87f88 = t426;

    // 0x2989181089e87fa6: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t427;
    *(uint8_t*)0x2989181089e87f88 = t427;

    // 0x2989181089e87fa8: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t428;
    *(uint8_t*)0x2989181089e87f88 = t428;

    // 0x2989181089e87faa: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t429;
    *(uint8_t*)0x2989181089e87f88 = t429;

    // 0x2989181089e87fac: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t430;
    *(uint8_t*)0x2989181089e87f88 = t430;

    // 0x2989181089e87fae: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t431;
    *(uint8_t*)0x2989181089e87f88 = t431;

    // 0x2989181089e87fb0: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t432;
    *(uint8_t*)0x2989181089e87f88 = t432;

    // 0x2989181089e87fb2: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t433;
    *(uint8_t*)0x2989181089e87f88 = t433;

    // 0x2989181089e87fb4: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t434;
    *(uint8_t*)0x2989181089e87f88 = t434;

    // 0x2989181089e87fb6: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t435;
    *(uint8_t*)0x2989181089e87f88 = t435;

    // 0x2989181089e87fb8: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t436;
    *(uint8_t*)0x2989181089e87f88 = t436;

    // 0x2989181089e87fba: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t437;
    *(uint8_t*)0x2989181089e87f88 = t437;

    // 0x2989181089e87fbc: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t438;
    *(uint8_t*)0x2989181089e87f88 = t438;

    // 0x2989181089e87fbe: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t439;
    *(uint8_t*)0x2989181089e87f88 = t439;

    // 0x2989181089e87fc0: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t440;
    *(uint8_t*)0x2989181089e87f88 = t440;

    // 0x2989181089e87fc2: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t441;
    *(uint8_t*)0x2989181089e87f88 = t441;

    // 0x2989181089e87fc4: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t442;
    *(uint8_t*)0x2989181089e87f88 = t442;

    // 0x2989181089e87fc6: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t443;
    *(uint8_t*)0x2989181089e87f88 = t443;

    // 0x2989181089e87fc8: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t444;
    *(uint8_t*)0x2989181089e87f88 = t444;

    // 0x2989181089e87fca: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t445;
    *(uint8_t*)0x2989181089e87f88 = t445;

    // 0x2989181089e87fcc: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t446;
    *(uint8_t*)0x2989181089e87f88 = t446;

    // 0x2989181089e87fce: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t447;
    *(uint8_t*)0x2989181089e87f88 = t447;

    // 0x2989181089e87fd0: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t448;
    *(uint8_t*)0x2989181089e87f88 = t448;

    // 0x2989181089e87fd2: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t449;
    *(uint8_t*)0x2989181089e87f88 = t449;

    // 0x2989181089e87fd4: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t450;
    *(uint8_t*)0x2989181089e87f88 = t450;

    // 0x2989181089e87fd6: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t451;
    *(uint8_t*)0x2989181089e87f88 = t451;

    // 0x2989181089e87fd8: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t452;
    *(uint8_t*)0x2989181089e87f88 = t452;

    // 0x2989181089e87fda: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t453;
    *(uint8_t*)0x2989181089e87f88 = t453;

    // 0x2989181089e87fdc: add byte ptr [rax], al
    *(uint8_t*)0x2989181089e87f88 = t454;
    *(uint8_t*)0x2989181089e87f88 = t454;
```
