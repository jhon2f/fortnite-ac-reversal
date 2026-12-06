# Devirtualized pseudocode — chain driver_1403f355d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f355d` |
| seed | `0xa141f3e76a4e93ca` |
| insns_emulated | `3436` |
| expected_insns | `758` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7ac146427048c29` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 794 |
| raw mem_writes | 6150 |
| stmts after lifting | 1908 |
| constant-only writes before fold | 939 |
| constant-only writes after fold  | 939 |
| byte-stores coalesced | 101 |
| stmts killed by DCE | 468 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0xc7ac146427047829
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feed8
   rip = 0xc7ac146427048c2b
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3062)
    t2 = zext<?>(v3723)
    t3 = zext<?>(v3732)
    t4 = zext<?>(v3745)
    t5 = zext<?>(v3762)
    t6 = (v4021 ^ v4019)
    t7 = (v4023 * v4019)
    t8 = (v4034 >> 0x3c)
    t9 = (v4043 >> 0x20)
   t10 = (v4045 >> (zext<64>(extract<7:0>(v4036)) & 0x3f))
   t11 = (v4052 ^ v4030)
   t12 = (v4072 * v4019)
   t13 = (v4085 ^ v4083)
   t14 = (v4087 * v4083)
   t15 = (v4098 >> 0x3c)
   t16 = (v4107 >> 0x20)
   t17 = (v4109 >> (zext<64>(extract<7:0>(v4100)) & 0x3f))
   t18 = (v4116 ^ v4094)
   t19 = (v4123 * v4083)
   t20 = (v4079 ^ v4130)
   t21 = (v4143 ^ v4141)
   t22 = (v4145 * v4141)
   t23 = (v4156 >> 0x3c)
   t24 = (v4165 >> 0x20)
   t25 = (v4167 >> (zext<64>(extract<7:0>(v4158)) & 0x3f))
   t26 = (v4181 + v4134)
   t27 = (v4174 ^ v4152)
   t28 = (v4191 * v4141)
   t29 = (v4198 ^ v4130)
   t30 = (v4211 ^ v4209)
   t31 = (v4213 * v4209)
   t32 = (v4224 >> 0x3c)
   t33 = (v4233 >> 0x20)
   t34 = (v4235 >> (zext<64>(extract<7:0>(v4226)) & 0x3f))
   t35 = (v4249 ^ v4202)
   t36 = (v4242 ^ v4220)
   t37 = (v4271 * v4209)
   t38 = (v4278 ^ v4130)
   t39 = (v4289 ^ v4282)
   t40 = (v4291 | v4258)
   t41 = concat(0x0, ((v4321 == 1) ? 0x1 : 0x0))
   t42 = (v4327 ^ v4325)
   t43 = (v4329 * v4325)
   t44 = (v4340 >> 0x3c)
   t45 = (v4349 >> 0x20)
   t46 = (v4351 >> (zext<64>(extract<7:0>(v4342)) & 0x3f))
   t47 = (v4358 ^ v4336)
   t48 = (v4365 * v4325)
   t49 = (v4372 ^ v4130)
   t50 = (v4383 ^ v4376)
   t51 = concat(0x0, ((v4390 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v4407)
   t53 = (v4430 ^ v4428)
   t54 = (v4432 * v4428)
   t55 = (v4443 >> 0x3c)
   t56 = (v4452 >> 0x20)
   t57 = (v4454 >> (zext<64>(extract<7:0>(v4445)) & 0x3f))
   t58 = (v4461 ^ v4439)
   t59 = (v4477 ^ v4475)
   t60 = (v4479 * v4475)
   t61 = (v4490 >> 0x3c)
   t62 = (v4499 >> 0x20)
   t63 = (v4501 >> (zext<64>(extract<7:0>(v4492)) & 0x3f))
   t64 = (v4468 * v4428)
   t65 = (v4508 ^ v4486)
   t66 = (v4519 * v4475)
   t67 = (v4515 ^ v4526)
   t68 = (v4539 ^ v4537)
   t69 = (v4541 * v4537)
   t70 = (v4552 >> 0x3c)
   t71 = (v4561 >> 0x20)
   t72 = (v4563 >> (zext<64>(extract<7:0>(v4554)) & 0x3f))
   t73 = (v4577 ^ v4530)
   t74 = (v4570 ^ v4548)
   t75 = (v4599 * v4537)
   t76 = (v4606 ^ v4526)
   t77 = (v4617 ^ v4610)
   t78 = (v4641 ^ v4639)
   t79 = (v4643 * v4639)
   t80 = (v4654 >> 0x3c)
   t81 = (v4663 >> 0x20)
   t82 = (v4665 >> (zext<64>(extract<7:0>(v4656)) & 0x3f))
   t83 = (v4672 ^ v4650)
   t84 = (v4679 * v4639)
   t85 = (v4686 ^ v4526)
   t86 = (v4697 ^ v4690)
   t87 = (v4183 * v4415)
   t88 = (v4730 - v4706)
   t89 = (v4744 | v4586)
   t90 = (v4746 | v4699)
   t91 = concat(0x0, ((v4758 == 1) ? 0x1 : 0x0))
   t92 = (v4786 ^ v4784)
   t93 = (v4788 * v4784)
   t94 = (v4799 >> 0x3c)
   t95 = (v4808 >> 0x20)
   t96 = (v4810 >> (zext<64>(extract<7:0>(v4801)) & 0x3f))
   t97 = (v4817 ^ v4795)
   t98 = (v4824 * v4784)
   t99 = (v4831 ^ v4526)
  t100 = (v4850 - v4842)
  t101 = (v4860 + v4852)
  t102 = (v4874 - v4842)
  t103 = (v4894 ^ v4892)
  t104 = (v4896 * v4892)
  t105 = (v4907 >> 0x3c)
  t106 = (v4916 >> 0x20)
  t107 = (v4918 >> (zext<64>(extract<7:0>(v4909)) & 0x3f))
  t108 = (v4934 ^ v4932)
  t109 = (v4936 * v4932)
  t110 = (v4947 >> 0x3c)
  t111 = (v4956 >> 0x20)
  t112 = (v4958 >> (zext<64>(extract<7:0>(v4949)) & 0x3f))
  t113 = (v4925 ^ v4903)
  t114 = (v4972 * v4892)
  t115 = (v4965 ^ v4943)
  t116 = (v4983 * v4932)
  t117 = (v4990 ^ v4979)
  t118 = (v5001 ^ v4994)
  t119 = (v5012 ^ v5010)
  t120 = (v5014 * v5010)
  t121 = (v5025 >> 0x3c)
  t122 = (v5034 >> 0x20)
  t123 = (v5036 >> (zext<64>(extract<7:0>(v5027)) & 0x3f))
  t124 = (v5043 ^ v5021)
  t125 = (v5050 * v5010)
  t126 = (v5057 ^ v4979)
  t127 = (v5068 ^ v5061)
  t128 = (v5079 ^ v5077)
  t129 = (v5081 * v5077)
  t130 = (v5092 >> 0x3c)
  t131 = (v5101 >> 0x20)
  t132 = (v5103 >> (zext<64>(extract<7:0>(v5094)) & 0x3f))
  t133 = (v5070 | v5003)
  t134 = (v5110 ^ v5088)
  t135 = (v5124 * v5077)
  t136 = (v5131 ^ v4979)
  t137 = (v5142 ^ v5135)
  t138 = (v5144 | v5117)
  t139 = concat(0x0, ((v5193 == 1) ? 0x1 : 0x0))
  t140 = (v2829 ^ v5199)
  t141 = (v5201 * v5199)
  t142 = (v5212 >> 0x3c)
  t143 = (v5221 >> 0x20)
  t144 = (v5223 >> (zext<64>(extract<7:0>(v5214)) & 0x3f))
  t145 = (v5230 ^ v5208)
  t146 = (v5244 * v5199)
  t147 = (v5251 ^ v4979)
  t148 = (v5262 - v4842)
  t149 = (v5288 + v5280)
  t150 = (v4842 + v2790)
  t151 = (v5322 + v5314)
  t152 = (v4699 | v4619)
  t153 = -(v5375)
  t154 = (v5368 | v4579)
  t155 = concat(0x0, ((v5414 == 0) ? 0x1 : 0x0))
  t156 = (v5418 | v4251)
  t157 = concat(0x0, (0x1 | ((v5414 == 0) ? 0x1 : 0x0)))
  t158 = (v5420 | v4291)
  t159 = concat(0x0, ((v5450 == 0) ? 0x1 : 0x0))
  t160 = zext<?>(v5456)
  t161 = zext<?>(v5465)
  t162 = zext<?>(v5468)
  t163 = (v5476 * v5379)
  t164 = (v5483 + v5375)
  t165 = (v5528 - v5526)
  t166 = (v5530 - v5519)
  t167 = (v5546 + v5538)
  t168 = (v5556 * v5558)
  t169 = (v5519 + v5560)
  t170 = (v5566 - v5573)
  t171 = (v5583 + v5575)
  t172 = (v5548 - v5597)
  t173 = (v5621 - v5573)
  t174 = (v5652 + v5644)
  t175 = (v5664 - v5573)
  t176 = (v5704 + v5696)
  t177 = (v5714 + v5597)
  t178 = (v5746 + v5738)
  t179 = (v5788 - v5781)
  t180 = (v5798 + v5790)
  t181 = (v5808 * v5558)
  t182 = (v5781 + v5812)
  t183 = (v5818 - v5825)
  t184 = (v5841 + v5833)
  t185 = (v5800 - v5812)
  t186 = (v5879 - v5825)
  t187 = (v5910 + v5902)
  t188 = (v5936 + v5928)
  t189 = (v6147 - v6140)
  t190 = (v6157 + v6149)
  t191 = (v6209 + v6203)
  t192 = (v6236 * v6238)
  t193 = (v6267 - v5973)
  t194 = (v6269 + v6277)
  t195 = (v6287 * v6289)
  t196 = (v6295 - v6291)
  t197 = (v6279 - v6291)
  t198 = (v6331 - v6291)
  t199 = (v5255 - v4835)
  t200 = (v6412 + v6404)
  t201 = (v4835 + v2790)
  t202 = (v6430 + v6422)
  t203 = (v6463 * v6289)
  t204 = (v6469 * v6289)
  t205 = (v6475 + v6471)
  t206 = (v6497 + v6489)
  t207 = (v6519 + v6511)
  t208 = (v6541 + v6533)
  t209 = (v6465 + v2893)
  t210 = (v6595 + v6587)
  t211 = (v6597 + v5347)
  t212 = (v6848 * v6846)
  t213 = (v6854 >> 0x20)
  t214 = (v6863 >> 0x3c)
  t215 = (v6856 >> (zext<64>(extract<7:0>(v6865)) & 0x3f))
  t216 = (v6872 ^ v6850)
  t217 = (v6879 * v6846)
  t218 = (v6886 ^ v6840)
  t219 = (v6897 * v6890)
  t220 = (v6903 ^ v6899)
  t221 = (v6905 * v6838)
  t222 = (v6916 * v6890)
  t223 = -(v6918)
  t224 = (v6934 * v6890)
  t225 = -(v6936)
  t226 = (v6952 * v6890)
  t227 = (v6958 ^ v6840)
  t228 = (v6960 ^ v6954)
  t229 = (v6842 * v6890)
  t230 = (v6994 - v6990)
  t231 = extract<63:56>(v2048)
  t232 = extract<55:48>(v2048)
  t233 = extract<47:40>(v2048)
  t234 = extract<39:32>(v2048)
  t235 = extract<31:24>(v2048)
  t236 = extract<23:16>(v2048)
  t237 = extract<15:8>(v2048)
  t238 = extract<63:56>(v2050)
  t239 = extract<55:48>(v2050)
  t240 = extract<47:40>(v2050)
  t241 = extract<39:32>(v2050)
  t242 = extract<31:24>(v2050)
  t243 = extract<23:16>(v2050)
  t244 = extract<15:8>(v2050)
  t245 = extract<63:56>(v2054)
  t246 = extract<55:48>(v2054)
  t247 = extract<47:40>(v2054)
  t248 = extract<39:32>(v2054)
  t249 = extract<31:24>(v2054)
  t250 = extract<23:16>(v2054)
  t251 = extract<15:8>(v2054)
  t252 = extract<63:56>(v2058)
  t253 = extract<55:48>(v2058)
  t254 = extract<47:40>(v2058)
  t255 = extract<39:32>(v2058)
  t256 = extract<31:24>(v2058)
  t257 = extract<23:16>(v2058)
  t258 = extract<15:8>(v2058)
  t259 = extract<63:56>(v2056)
  t260 = extract<55:48>(v2056)
  t261 = extract<47:40>(v2056)
  t262 = extract<39:32>(v2056)
  t263 = extract<31:24>(v2056)
  t264 = extract<23:16>(v2056)
  t265 = extract<15:8>(v2056)
  t266 = extract<63:56>(v2051)
  t267 = extract<55:48>(v2051)
  t268 = extract<47:40>(v2051)
  t269 = extract<39:32>(v2051)
  t270 = extract<31:24>(v2051)
  t271 = extract<23:16>(v2051)
  t272 = extract<15:8>(v2051)
  t273 = extract<63:56>(v2053)
  t274 = extract<55:48>(v2053)
  t275 = extract<47:40>(v2053)
  t276 = extract<39:32>(v2053)
  t277 = extract<31:24>(v2053)
  t278 = extract<23:16>(v2053)
  t279 = extract<15:8>(v2053)
  t280 = extract<63:56>(v2055)
  t281 = extract<55:48>(v2055)
  t282 = extract<47:40>(v2055)
  t283 = extract<39:32>(v2055)
  t284 = extract<31:24>(v2055)
  t285 = extract<23:16>(v2055)
  t286 = extract<15:8>(v2055)
  t287 = extract<63:56>(v2057)
  t288 = extract<55:48>(v2057)
  t289 = extract<47:40>(v2057)
  t290 = extract<39:32>(v2057)
  t291 = extract<31:24>(v2057)
  t292 = extract<23:16>(v2057)
  t293 = extract<15:8>(v2057)
  t294 = extract<63:56>(v2403)
  t295 = extract<55:48>(v2403)
  t296 = extract<47:40>(v2403)
  t297 = extract<39:32>(v2403)
  t298 = extract<31:24>(v2403)
  t299 = extract<23:16>(v2403)
  t300 = extract<15:8>(v2403)
  t301 = extract<63:56>(v2059)
  t302 = extract<55:48>(v2059)
  t303 = extract<47:40>(v2059)
  t304 = extract<39:32>(v2059)
  t305 = extract<31:24>(v2059)
  t306 = extract<23:16>(v2059)
  t307 = extract<15:8>(v2059)
  t308 = extract<63:56>(v2049)
  t309 = extract<55:48>(v2049)
  t310 = extract<47:40>(v2049)
  t311 = extract<39:32>(v2049)
  t312 = extract<31:24>(v2049)
  t313 = extract<23:16>(v2049)
  t314 = extract<15:8>(v2049)
  t315 = extract<63:56>(v2803)
  t316 = extract<55:48>(v2803)
  t317 = extract<47:40>(v2803)
  t318 = extract<39:32>(v2803)
  t319 = extract<31:24>(v2803)
  t320 = extract<23:16>(v2803)
  t321 = extract<15:8>(v2803)
  t322 = extract<63:56>(v2816)
  t323 = extract<55:48>(v2816)
  t324 = extract<47:40>(v2816)
  t325 = extract<39:32>(v2816)
  t326 = extract<31:24>(v2816)
  t327 = extract<23:16>(v2816)
  t328 = extract<15:8>(v2816)
  t329 = extract<63:56>(v2982)
  t330 = extract<55:48>(v2982)
  t331 = extract<47:40>(v2982)
  t332 = extract<39:32>(v2982)
  t333 = extract<31:24>(v2982)
  t334 = extract<23:16>(v2982)
  t335 = extract<15:8>(v2982)
  t336 = extract<63:56>(v3049)
  t337 = extract<55:48>(v3049)
  t338 = extract<47:40>(v3049)
  t339 = extract<39:32>(v3049)
  t340 = extract<31:24>(v3049)
  t341 = extract<23:16>(v3049)
  t342 = extract<15:8>(v3049)
  t343 = extract<31:0>(v2403)
  t344 = extract<63:56>(v3067)
  t345 = extract<55:48>(v3067)
  t346 = extract<47:40>(v3067)
  t347 = extract<39:32>(v3067)
  t348 = extract<31:24>(v3067)
  t349 = extract<23:16>(v3067)
  t350 = extract<15:8>(v3067)
  t351 = extract<63:56>(v3047)
  t352 = extract<55:48>(v3047)
  t353 = extract<47:40>(v3047)
  t354 = extract<39:32>(v3047)
  t355 = extract<31:24>(v3047)
  t356 = extract<23:16>(v3047)
  t357 = extract<15:8>(v3047)
  t358 = extract<63:56>(v3065)
  t359 = extract<55:48>(v3065)
  t360 = extract<47:40>(v3065)
  t361 = extract<39:32>(v3065)
  t362 = extract<31:24>(v3065)
  t363 = extract<23:16>(v3065)
  t364 = extract<15:8>(v3065)
  t365 = (0x7d392b9d - extract<31:0>(v3065))
  t366 = (v3723 + 0x9cf9e5c3)
  t367 = (v3062 - extract<31:0>(v3065))
  t368 = extract<31:0>(v3065)
  t369 = extract<7:0>(v3065)
  t370 = extract<63:56>(v4251)
  t371 = extract<55:48>(v4251)
  t372 = extract<47:40>(v4251)
  t373 = extract<39:32>(v4251)
  t374 = extract<31:24>(v4251)
  t375 = extract<23:16>(v4251)
  t376 = extract<15:8>(v4251)
  t377 = extract<63:56>(v4291)
  t378 = extract<55:48>(v4291)
  t379 = extract<47:40>(v4291)
  t380 = extract<39:32>(v4291)
  t381 = extract<31:24>(v4291)
  t382 = extract<23:16>(v4291)
  t383 = extract<15:8>(v4291)
  t384 = extract<63:56>(v4385)
  t385 = extract<55:48>(v4385)
  t386 = extract<47:40>(v4385)
  t387 = extract<39:32>(v4385)
  t388 = extract<31:24>(v4385)
  t389 = extract<23:16>(v4385)
  t390 = extract<15:8>(v4385)
  t391 = (extract<31:0>(v4405) & extract<31:0>(v4323))
  t392 = extract<63:56>(v4408)
  t393 = extract<55:48>(v4408)
  t394 = extract<47:40>(v4408)
  t395 = extract<39:32>(v4408)
  t396 = extract<31:24>(v4407)
  t397 = extract<23:16>(v4407)
  t398 = extract<15:8>(v4407)
  t399 = extract<63:56>(v4579)
  t400 = extract<55:48>(v4579)
  t401 = extract<47:40>(v4579)
  t402 = extract<39:32>(v4579)
  t403 = extract<31:24>(v4579)
  t404 = extract<23:16>(v4579)
  t405 = extract<15:8>(v4579)
  t406 = extract<63:56>(v4619)
  t407 = extract<55:48>(v4619)
  t408 = extract<47:40>(v4619)
  t409 = extract<39:32>(v4619)
  t410 = extract<31:24>(v4619)
  t411 = extract<23:16>(v4619)
  t412 = extract<15:8>(v4619)
  t413 = extract<63:56>(v5347)
  t414 = extract<55:48>(v5347)
  t415 = extract<47:40>(v5347)
  t416 = extract<39:32>(v5347)
  t417 = extract<31:24>(v5347)
  t418 = extract<23:16>(v5347)
  t419 = extract<15:8>(v5347)
  t420 = extract<31:0>(v5452)
  t421 = (0x1 | ((v5414 == 0) ? 0x1 : 0x0))
  t422 = zext<?>(v5464)
  t423 = (v5465 & v5456)
  t424 = extract<63:56>(v5355)
  t425 = extract<55:48>(v5355)
  t426 = extract<47:40>(v5355)
  t427 = extract<39:32>(v5355)
  t428 = extract<31:24>(v5355)
  t429 = extract<23:16>(v5355)
  t430 = extract<15:8>(v5355)
  t431 = extract<63:56>(v5487)
  t432 = extract<55:48>(v5487)
  t433 = extract<47:40>(v5487)
  t434 = extract<39:32>(v5487)
  t435 = extract<31:24>(v5487)
  t436 = extract<23:16>(v5487)
  t437 = extract<15:8>(v5487)
  t438 = extract<63:56>(v5760)
  t439 = extract<55:48>(v5760)
  t440 = extract<47:40>(v5760)
  t441 = extract<39:32>(v5760)
  t442 = extract<31:24>(v5760)
  t443 = extract<23:16>(v5760)
  t444 = extract<15:8>(v5760)
  t445 = extract<63:56>(v5952)
  t446 = extract<55:48>(v5952)
  t447 = extract<47:40>(v5952)
  t448 = extract<39:32>(v5952)
  t449 = extract<31:24>(v5952)
  t450 = extract<23:16>(v5952)
  t451 = extract<15:8>(v5952)
  t452 = extract<63:56>(v6217)
  t453 = extract<55:48>(v6217)
  t454 = extract<47:40>(v6217)
  t455 = extract<39:32>(v6217)
  t456 = extract<31:24>(v6217)
  t457 = extract<23:16>(v6217)
  t458 = extract<15:8>(v6217)
  t459 = extract<63:56>(v6248)
  t460 = extract<55:48>(v6248)
  t461 = extract<47:40>(v6248)
  t462 = extract<39:32>(v6248)
  t463 = extract<31:24>(v6248)
  t464 = extract<23:16>(v6248)
  t465 = extract<15:8>(v6248)
  t466 = extract<63:56>(v6385)
  t467 = extract<55:48>(v6385)
  t468 = extract<47:40>(v6385)
  t469 = extract<39:32>(v6385)
  t470 = extract<31:24>(v6385)
  t471 = extract<23:16>(v6385)
  t472 = extract<15:8>(v6385)
  t473 = extract<63:56>(v6444)
  t474 = extract<55:48>(v6444)
  t475 = extract<47:40>(v6444)
  t476 = extract<39:32>(v6444)
  t477 = extract<31:24>(v6444)
  t478 = extract<23:16>(v6444)
  t479 = extract<15:8>(v6444)
  t480 = extract<63:56>(v6675)
  t481 = extract<55:48>(v6675)
  t482 = extract<47:40>(v6675)
  t483 = extract<39:32>(v6675)
  t484 = extract<31:24>(v6675)
  t485 = extract<23:16>(v6675)
  t486 = extract<15:8>(v6675)
  t487 = extract<63:56>(v6651)
  t488 = extract<55:48>(v6651)
  t489 = extract<47:40>(v6651)
  t490 = extract<39:32>(v6651)
  t491 = extract<31:24>(v6651)
  t492 = extract<23:16>(v6651)
  t493 = extract<15:8>(v6651)
  t494 = extract<63:56>(v6673)
  t495 = extract<55:48>(v6673)
  t496 = extract<47:40>(v6673)
  t497 = extract<39:32>(v6673)
  t498 = extract<31:24>(v6673)
  t499 = extract<23:16>(v6673)
  t500 = extract<15:8>(v6673)
  t501 = extract<63:56>(v6659)
  t502 = extract<55:48>(v6659)
  t503 = extract<47:40>(v6659)
  t504 = extract<39:32>(v6659)
  t505 = extract<31:24>(v6659)
  t506 = extract<23:16>(v6659)
  t507 = extract<15:8>(v6659)
  t508 = extract<63:56>(v6691)
  t509 = extract<55:48>(v6691)
  t510 = extract<47:40>(v6691)
  t511 = extract<39:32>(v6691)
  t512 = extract<31:24>(v6691)
  t513 = extract<23:16>(v6691)
  t514 = extract<15:8>(v6691)
  t515 = extract<63:56>(v6681)
  t516 = extract<55:48>(v6681)
  t517 = extract<47:40>(v6681)
  t518 = extract<39:32>(v6681)
  t519 = extract<31:24>(v6681)
  t520 = extract<23:16>(v6681)
  t521 = extract<15:8>(v6681)
  t522 = extract<63:56>(v6689)
  t523 = extract<55:48>(v6689)
  t524 = extract<47:40>(v6689)
  t525 = extract<39:32>(v6689)
  t526 = extract<31:24>(v6689)
  t527 = extract<23:16>(v6689)
  t528 = extract<15:8>(v6689)
  t529 = extract<63:56>(v6695)
  t530 = extract<55:48>(v6695)
  t531 = extract<47:40>(v6695)
  t532 = extract<39:32>(v6695)
  t533 = extract<31:24>(v6695)
  t534 = extract<23:16>(v6695)
  t535 = extract<15:8>(v6695)
  t536 = extract<7:0>(v6996)
  t537 = (0x2 * extract<7:0>(v6996))
  t538 = (0x3 * extract<7:0>(v6996))
  t539 = (0x4 * extract<7:0>(v6996))
  t540 = (0x5 * extract<7:0>(v6996))
  t541 = (0x6 * extract<7:0>(v6996))
  t542 = (0x7 * extract<7:0>(v6996))
  t543 = (0x8 * extract<7:0>(v6996))
  t544 = (0x9 * extract<7:0>(v6996))
  t545 = (0xa * extract<7:0>(v6996))
  t546 = (0xb * extract<7:0>(v6996))
  t547 = (0xc * extract<7:0>(v6996))
  t548 = (0xd * extract<7:0>(v6996))
  t549 = (0xe * extract<7:0>(v6996))
  t550 = (0xf * extract<7:0>(v6996))
  t551 = (0x10 * extract<7:0>(v6996))
  t552 = (0x11 * extract<7:0>(v6996))
  t553 = (0x12 * extract<7:0>(v6996))
  t554 = (0x13 * extract<7:0>(v6996))
  t555 = (0x14 * extract<7:0>(v6996))
  t556 = (0x15 * extract<7:0>(v6996))
  t557 = (0x16 * extract<7:0>(v6996))
  t558 = (0x17 * extract<7:0>(v6996))
  t559 = (0x18 * extract<7:0>(v6996))
  t560 = (0x19 * extract<7:0>(v6996))
  t561 = (0x1a * extract<7:0>(v6996))
  t562 = (0x1b * extract<7:0>(v6996))
  t563 = (0x1c * extract<7:0>(v6996))
  t564 = (0x1d * extract<7:0>(v6996))
  t565 = (0x1e * extract<7:0>(v6996))
  t566 = (0x1f * extract<7:0>(v6996))
  t567 = (0x20 * extract<7:0>(v6996))
  t568 = (0x21 * extract<7:0>(v6996))
  t569 = (0x22 * extract<7:0>(v6996))
  t570 = (0x23 * extract<7:0>(v6996))
  t571 = (0x24 * extract<7:0>(v6996))
  t572 = (0x25 * extract<7:0>(v6996))
  t573 = (0x26 * extract<7:0>(v6996))
  t574 = (0x27 * extract<7:0>(v6996))
  t575 = (0x28 * extract<7:0>(v6996))
  t576 = (0x29 * extract<7:0>(v6996))
  t577 = (0x2a * extract<7:0>(v6996))
  t578 = (0x2b * extract<7:0>(v6996))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140092cc8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14202842e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142028437: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142028444: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142028451: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x142028459: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142028461: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1420284a1: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x1420284de: mov rbp, r9
    rbp = v2943;

    // 0x1420284f1: sub rcx, rdi
    rcx = v2956;

    // 0x142028501: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x142028519: add rdx, rdi
    rdx = v2995;

    // 0x14202851c: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x142028530: add rdx, r9
    rdx = v3014;

    // 0x142028533: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x14202853b: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14202854b: mov ecx, dword ptr [r12 + 0x150]
    rcx = t1;

    // 0x142028553: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x14202855b: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x1420285bc: sub r9, r10
    r9 = v3144;

    // 0x1420285cf: add rdx, r10
    rdx = v3170;

    // 0x1420285d6: add rdx, r11
    rdx = v3178;

    // 0x142028625: sub rdi, r9
    rdi = v3260;

    // 0x142028638: add rdx, r9
    rdx = v3286;

    // 0x14202863f: add rdx, r10
    rdx = v3294;

    // 0x14202865f: mov r10, r8
    r10 = v3316;

    // 0x142028677: mov r9, r8
    r9 = v3355;

    // 0x1420286a7: mov rdi, r9
    rdi = v3363;

    // 0x1420286ae: mov r9, r8
    r9 = v3395;

    // 0x1420286b1: sub r9, rdi
    r9 = v3420;

    // 0x1420286cd: add rdi, r8
    rdi = v3436;

    // 0x1420286d0: add rdi, r9
    rdi = v3430;

    // 0x14202871f: sub r9, r10
    r9 = v3533;

    // 0x142028732: add rdx, r10
    rdx = v3559;

    // 0x142028739: add rdx, r11
    rdx = v3567;

    // 0x142028788: sub rdi, r9
    rdi = v3649;

    // 0x14202879b: add rdx, r9
    rdx = v3675;

    // 0x1420287a2: add rdx, r10
    rdx = v3683;

    // 0x1420287b3: sub edi, ebx
    rdi = t2;

    // 0x1420287b5: add edi, 0x9cf9e5c3
    rdi = t3;

    // 0x1420287be: sub ecx, ebx
    rcx = t4;

    // 0x1420287c0: sub ecx, edi
    rcx = t4;

    // 0x1420287c2: add edi, ebx
    rdi = t5;

    // 0x1420287c7: add ecx, edi
    rcx = t5;

    // 0x142028814: sub rcx, rdi
    rcx = v3841;

    // 0x142028827: add rdx, rdi
    rdx = v3867;

    // 0x142028832: add rdx, r9
    rdx = v3875;

    // 0x142028873: sub rcx, rdi
    rcx = v3955;

    // 0x142028886: add rax, rdi
    rax = v3981;

    // 0x14202889a: add r10, r9
    r10 = v3999;

    // 0x1420288a7: mov r9, r13
    r9 = v2829;

    // 0x1420288aa: xor r9, rax
    r9 = t6;

    // 0x1420288ad: imul r9, rax
    r9 = t7;

    // 0x1420288b1: mov rcx, r9
    rcx = v4030;

    // 0x1420288b4: shr rcx, 0x3c
    rcx = t8;

    // 0x1420288b8: mov rdi, r9
    rdi = v4030;

    // 0x1420288bb: shr rdi, 0x20
    rdi = t9;

    // 0x1420288bf: shr rdi, cl
    rdi = t10;

    // 0x1420288d0: xor rdi, r9
    rdi = t11;

    // 0x1420288d3: imul rdi, rax
    rdi = t12;

    // 0x1420288e1: mov r9, r13
    r9 = v2829;

    // 0x1420288e4: xor r9, rdx
    r9 = t13;

    // 0x1420288e7: imul r9, rdx
    r9 = t14;

    // 0x1420288eb: mov rcx, r9
    rcx = v4094;

    // 0x1420288ee: shr rcx, 0x3c
    rcx = t15;

    // 0x1420288f2: mov rax, r9
    rax = v4094;

    // 0x1420288f5: shr rax, 0x20
    rax = t16;

    // 0x1420288f9: shr rax, cl
    rax = t17;

    // 0x1420288fc: xor rax, r9
    rax = t18;

    // 0x1420288ff: imul rax, rdx
    rax = t19;

    // 0x142028903: xor rdi, rax
    rdi = t20;

    // 0x142028910: mov r11, r13
    r11 = v2829;

    // 0x142028913: xor r11, r10
    r11 = t21;

    // 0x142028916: imul r11, r10
    r11 = t22;

    // 0x14202891a: mov rcx, r11
    rcx = v4152;

    // 0x14202891d: shr rcx, 0x3c
    rcx = t23;

    // 0x142028921: mov rdx, r11
    rdx = v4152;

    // 0x142028924: shr rdx, 0x20
    rdx = t24;

    // 0x142028928: shr rdx, cl
    rdx = t25;

    // 0x142028935: add r9, rdi
    r9 = t26;

    // 0x142028938: xor rdx, r11
    rdx = t27;

    // 0x14202893b: imul rdx, r10
    rdx = t28;

    // 0x14202893f: xor rdx, rax
    rdx = t29;

    // 0x14202894c: mov r10, r13
    r10 = v2829;

    // 0x14202894f: xor r10, rdi
    r10 = t30;

    // 0x142028952: imul r10, rdi
    r10 = t31;

    // 0x142028956: mov rcx, r10
    rcx = v4220;

    // 0x142028959: shr rcx, 0x3c
    rcx = t32;

    // 0x14202895d: mov r11, r10
    r11 = v4220;

    // 0x142028960: shr r11, 0x20
    r11 = t33;

    // 0x142028964: shr r11, cl
    r11 = t34;

    // 0x142028971: xor rcx, rdx
    rcx = t35;

    // 0x142028974: mov r8, rcx
    r8 = v4251;

    // 0x14202897c: xor r11, r10
    r11 = t36;

    // 0x14202897f: imul r11, rdi
    r11 = t37;

    // 0x142028983: xor r11, rax
    r11 = t38;

    // 0x142028990: xor rcx, r11
    rcx = t39;

    // 0x14202899a: or rcx, r8
    rcx = t40;

    // 0x14202899d: sete dl
    rdx = t41;

    // 0x1420289aa: mov r10, r13
    r10 = v2829;

    // 0x1420289ad: xor r10, rdi
    r10 = t42;

    // 0x1420289b0: imul r10, rdi
    r10 = t43;

    // 0x1420289b4: mov rcx, r10
    rcx = v4336;

    // 0x1420289b7: shr rcx, 0x3c
    rcx = t44;

    // 0x1420289bb: mov r11, r10
    r11 = v4336;

    // 0x1420289be: shr r11, 0x20
    r11 = t45;

    // 0x1420289c2: shr r11, cl
    r11 = t46;

    // 0x1420289c5: xor r11, r10
    r11 = t47;

    // 0x1420289c8: imul r11, rdi
    r11 = t48;

    // 0x1420289cc: xor r11, rax
    r11 = t49;

    // 0x1420289d9: xor rax, r11
    rax = t50;

    // 0x1420289e6: sete al
    rax = t51;

    // 0x1420289e9: and eax, edx
    rax = t52;

    // 0x1420289eb: mov r8, rax
    r8 = v4408;

    // 0x1420289fd: mov rax, r13
    rax = v2829;

    // 0x142028a00: xor rax, rdi
    rax = t53;

    // 0x142028a03: imul rax, rdi
    rax = t54;

    // 0x142028a07: mov rcx, rax
    rcx = v4439;

    // 0x142028a0a: shr rcx, 0x3c
    rcx = t55;

    // 0x142028a0e: mov rdx, rax
    rdx = v4439;

    // 0x142028a11: shr rdx, 0x20
    rdx = t56;

    // 0x142028a15: shr rdx, cl
    rdx = t57;

    // 0x142028a18: xor rdx, rax
    rdx = t58;

    // 0x142028a25: mov r11, r13
    r11 = v2829;

    // 0x142028a28: xor r11, r10
    r11 = t59;

    // 0x142028a2b: imul r11, r10
    r11 = t60;

    // 0x142028a2f: mov rcx, r11
    rcx = v4486;

    // 0x142028a32: shr rcx, 0x3c
    rcx = t61;

    // 0x142028a36: mov rax, r11
    rax = v4486;

    // 0x142028a39: shr rax, 0x20
    rax = t62;

    // 0x142028a3d: shr rax, cl
    rax = t63;

    // 0x142028a40: imul rdx, rdi
    rdx = t64;

    // 0x142028a44: xor rax, r11
    rax = t65;

    // 0x142028a47: imul rax, r10
    rax = t66;

    // 0x142028a4b: xor rdx, rax
    rdx = t67;

    // 0x142028a58: mov r10, r13
    r10 = v2829;

    // 0x142028a5b: xor r10, rdi
    r10 = t68;

    // 0x142028a5e: imul r10, rdi
    r10 = t69;

    // 0x142028a62: mov rcx, r10
    rcx = v4548;

    // 0x142028a65: shr rcx, 0x3c
    rcx = t70;

    // 0x142028a69: mov r11, r10
    r11 = v4548;

    // 0x142028a6c: shr r11, 0x20
    r11 = t71;

    // 0x142028a70: shr r11, cl
    r11 = t72;

    // 0x142028a7d: xor rcx, rdx
    rcx = t73;

    // 0x142028a80: mov rbx, rcx
    rbx = v4579;

    // 0x142028a88: xor r11, r10
    r11 = t74;

    // 0x142028a8b: imul r11, rdi
    r11 = t75;

    // 0x142028a8f: xor r11, rax
    r11 = t76;

    // 0x142028a9c: xor rcx, r11
    rcx = t77;

    // 0x142028a9f: mov r14, rcx
    r14 = v4619;

    // 0x142028ab1: mov rdi, r13
    rdi = v2829;

    // 0x142028ab4: xor rdi, rdx
    rdi = t78;

    // 0x142028ab7: imul rdi, rdx
    rdi = t79;

    // 0x142028abb: mov rcx, rdi
    rcx = v4650;

    // 0x142028abe: shr rcx, 0x3c
    rcx = t80;

    // 0x142028ac2: mov r11, rdi
    r11 = v4650;

    // 0x142028ac5: shr r11, 0x20
    r11 = t81;

    // 0x142028ac9: shr r11, cl
    r11 = t82;

    // 0x142028acc: xor r11, rdi
    r11 = t83;

    // 0x142028acf: imul r11, rdx
    r11 = t84;

    // 0x142028ad3: xor r11, rax
    r11 = t85;

    // 0x142028ae0: xor r10, r11
    r10 = t86;

    // 0x142028ae3: imul r9, r8
    r9 = t87;

    // 0x142028afb: sub rdx, r9
    rdx = t88;

    // 0x142028b02: mov rcx, r14
    rcx = v4626;

    // 0x142028b05: or rcx, rbx
    rcx = t89;

    // 0x142028b08: or rcx, r10
    rcx = t90;

    // 0x142028b10: sete cl
    rcx = t91;

    // 0x142028b15: mov r8, rcx
    r8 = v4764;

    // 0x142028b27: mov rdi, r13
    rdi = v2829;

    // 0x142028b2a: xor rdi, rsi
    rdi = t92;

    // 0x142028b2d: imul rdi, rsi
    rdi = t93;

    // 0x142028b31: mov rcx, rdi
    rcx = v4795;

    // 0x142028b34: shr rcx, 0x3c
    rcx = t94;

    // 0x142028b38: mov r11, rdi
    r11 = v4795;

    // 0x142028b3b: shr r11, 0x20
    r11 = t95;

    // 0x142028b3f: shr r11, cl
    r11 = t96;

    // 0x142028b42: xor r11, rdi
    r11 = t97;

    // 0x142028b45: imul r11, rsi
    r11 = t98;

    // 0x142028b49: xor r11, rax
    r11 = t99;

    // 0x142028b4c: add rdx, r9
    rdx = v4706;

    // 0x142028b4f: mov rax, r11
    rax = v4835;

    // 0x142028b52: sub rax, rdx
    rax = t100;

    // 0x142028b5f: add rdi, rax
    rdi = t101;

    // 0x142028b70: sub r8, rdx
    r8 = t102;

    // 0x142028b73: sub r8, rdi
    r8 = v4876;

    // 0x142028b80: mov r14, r13
    r14 = v2829;

    // 0x142028b83: xor r14, r9
    r14 = t103;

    // 0x142028b86: imul r14, r9
    r14 = t104;

    // 0x142028b8a: mov rcx, r14
    rcx = v4903;

    // 0x142028b8d: shr rcx, 0x3c
    rcx = t105;

    // 0x142028b91: mov rax, r14
    rax = v4903;

    // 0x142028b94: shr rax, 0x20
    rax = t106;

    // 0x142028b98: shr rax, cl
    rax = t107;

    // 0x142028ba5: mov rbp, r13
    rbp = v2829;

    // 0x142028ba8: xor rbp, rsi
    rbp = t108;

    // 0x142028bab: imul rbp, rsi
    rbp = t109;

    // 0x142028baf: mov rcx, rbp
    rcx = v4943;

    // 0x142028bb2: shr rcx, 0x3c
    rcx = t110;

    // 0x142028bb6: mov rbx, rbp
    rbx = v4943;

    // 0x142028bb9: shr rbx, 0x20
    rbx = t111;

    // 0x142028bbd: shr rbx, cl
    rbx = t112;

    // 0x142028bc0: xor rax, r14
    rax = t113;

    // 0x142028bc3: imul rax, r9
    rax = t114;

    // 0x142028bc7: xor rbx, rbp
    rbx = t115;

    // 0x142028bca: imul rbx, rsi
    rbx = t116;

    // 0x142028bce: xor rbx, rax
    rbx = t117;

    // 0x142028bdb: xor r14, rbx
    r14 = t118;

    // 0x142028be8: mov r9, r13
    r9 = v2829;

    // 0x142028beb: xor r9, rsi
    r9 = t119;

    // 0x142028bee: imul r9, rsi
    r9 = t120;

    // 0x142028bf2: mov rcx, r9
    rcx = v5021;

    // 0x142028bf5: shr rcx, 0x3c
    rcx = t121;

    // 0x142028bf9: mov rbx, r9
    rbx = v5021;

    // 0x142028bfc: shr rbx, 0x20
    rbx = t122;

    // 0x142028c00: shr rbx, cl
    rbx = t123;

    // 0x142028c03: xor rbx, r9
    rbx = t124;

    // 0x142028c06: imul rbx, rsi
    rbx = t125;

    // 0x142028c0a: xor rbx, rax
    rbx = t126;

    // 0x142028c17: xor r9, rbx
    r9 = t127;

    // 0x142028c24: mov rbx, r13
    rbx = v2829;

    // 0x142028c27: xor rbx, rsi
    rbx = t128;

    // 0x142028c2a: imul rbx, rsi
    rbx = t129;

    // 0x142028c2e: mov rcx, rbx
    rcx = v5088;

    // 0x142028c31: shr rcx, 0x3c
    rcx = t130;

    // 0x142028c35: mov rbp, rbx
    rbp = v5088;

    // 0x142028c38: shr rbp, 0x20
    rbp = t131;

    // 0x142028c3c: shr rbp, cl
    rbp = t132;

    // 0x142028c3f: or r9, r14
    r9 = t133;

    // 0x142028c42: xor rbp, rbx
    rbp = t134;

    // 0x142028c45: imul rbp, rsi
    rbp = t135;

    // 0x142028c49: xor rbp, rax
    rbp = t136;

    // 0x142028c56: xor rcx, rbp
    rcx = t137;

    // 0x142028c59: mov rbp, qword ptr [rsp]
    rbp = v2945;

    // 0x142028c69: mov rbx, rsi
    rbx = v5162;

    // 0x142028c73: or rcx, r9
    rcx = t138;

    // 0x142028c76: sete sil
    rsi = t139;

    // 0x142028c7a: mov r14, rsi
    r14 = v5195;

    // 0x142028c87: xor r13, rsi
    r13 = t140;

    // 0x142028c8a: imul r13, rsi
    r13 = t141;

    // 0x142028c8e: mov rcx, r13
    rcx = v5208;

    // 0x142028c91: shr rcx, 0x3c
    rcx = t142;

    // 0x142028c95: mov r9, r13
    r9 = v5208;

    // 0x142028c98: shr r9, 0x20
    r9 = t143;

    // 0x142028c9c: shr r9, cl
    r9 = t144;

    // 0x142028ca2: xor r9, r13
    r9 = t145;

    // 0x142028ca5: imul r9, rsi
    r9 = t146;

    // 0x142028ca9: xor r9, rax
    r9 = t147;

    // 0x142028cac: mov rax, r9
    rax = v5255;

    // 0x142028caf: sub rax, rdx
    rax = t148;

    // 0x142028cb2: sub rax, rdi
    rax = v5264;

    // 0x142028cb5: sub rax, r8
    rax = v5272;

    // 0x142028cc2: add rsi, rax
    rsi = t149;

    // 0x142028cc5: add rdx, qword ptr [rsp + 0x38]
    rdx = t150;

    // 0x142028cca: add rdx, rdi
    rdx = v5298;

    // 0x142028ccd: add rdx, r8
    rdx = v5306;

    // 0x142028cda: add rax, rdx
    rax = t151;

    // 0x142028ce5: add rax, rsi
    rax = v5324;

    // 0x142028ce8: mov rdi, rax
    rdi = v5347;

    // 0x142028cf0: or r10, qword ptr [rsp + 0x40]
    r10 = t152;

    // 0x142028cf5: mov rax, qword ptr [rsp + 0x88]
    rax = v2803;

    // 0x142028cfd: mov rcx, qword ptr [rsp + 8]
    rcx = v3082;

    // 0x142028d02: sub rcx, rax
    rcx = t153;

    // 0x142028d05: mov rdx, r14
    rdx = v5237;

    // 0x142028d08: or rdx, rbx
    rdx = v5168;

    // 0x142028d0b: mov r14, rdx
    r14 = v5389;

    // 0x142028d13: or r10, qword ptr [rsp + 0x48]
    r10 = t154;

    // 0x142028d18: setne dl
    rdx = t155;

    // 0x142028d1b: mov r8, qword ptr [rsp + 0x60]
    r8 = v4385;

    // 0x142028d20: or r8, qword ptr [rsp + 0x68]
    r8 = t156;

    // 0x142028d25: mov rsi, qword ptr [rsp + 0x30]
    rsi = v2861;

    // 0x142028d2c: or bl, dl
    rbx = t157;

    // 0x142028d30: or r8, qword ptr [rsp + 0x70]
    r8 = t158;

    // 0x142028d35: setne dl
    rdx = t159;

    // 0x142028d38: mov r13, qword ptr [rsp + 0x18]
    r13 = v4712;

    // 0x142028d3d: or edx, r13d
    rdx = t160;

    // 0x142028d40: movzx esi, bl
    rsi = t161;

    // 0x142028d43: and esi, edx
    rsi = t162;

    // 0x142028d45: or rsi, r14
    rsi = v5469;

    // 0x142028d48: imul rsi, rcx
    rsi = t163;

    // 0x142028d4c: add rsi, rax
    rsi = t164;

    // 0x142028d65: mov rbp, qword ptr [rsp + 0x28]
    rbp = v2893;

    // 0x142028d6a: mov rax, qword ptr [rsp + 0xa8]
    rax = v2816;

    // 0x142028d72: sub rax, rbp
    rax = t165;

    // 0x142028d75: sub rax, rdx
    rax = t166;

    // 0x142028d82: add rsi, rax
    rsi = t167;

    // 0x142028d85: mov rdi, rsi
    rdi = v5548;

    // 0x142028d88: mov rcx, qword ptr [rsp + 0x20]
    rcx = v4408;

    // 0x142028d8d: imul rdi, rcx
    rdi = t168;

    // 0x142028d9e: lea r10, [rdx + rdi]
    r10 = t169;

    // 0x142028da2: sub r8, r10
    r8 = t170;

    // 0x142028daf: add rbx, r8
    rbx = t171;

    // 0x142028db6: add rdi, rbx
    rdi = v5560;

    // 0x142028db9: sub rsi, rdi
    rsi = t172;

    // 0x142028dbc: mov r14, qword ptr [rsp + 0x50]
    r14 = v4764;

    // 0x142028dd2: sub r8, r10
    r8 = t173;

    // 0x142028dd5: sub r8, rbx
    r8 = v5628;

    // 0x142028dd8: sub r8, rsi
    r8 = v5636;

    // 0x142028de5: add r13, r8
    r13 = t174;

    // 0x142028df6: sub r8, r10
    r8 = t175;

    // 0x142028df9: sub r8, rbx
    r8 = v5668;

    // 0x142028e02: sub r8, rsi
    r8 = v5676;

    // 0x142028e05: sub r8, r13
    r8 = v5688;

    // 0x142028e12: add r10, r8
    r10 = t176;

    // 0x142028e18: add rdx, rdi
    rdx = t177;

    // 0x142028e1b: add rdx, rsi
    rdx = v5722;

    // 0x142028e1e: add rdx, r13
    rdx = v5730;

    // 0x142028e2b: add rsi, rdx
    rsi = t178;

    // 0x142028e33: add rsi, r10
    rsi = v5748;

    // 0x142028e48: mov rax, qword ptr [rsp + 0xb0]
    rax = v2982;

    // 0x142028e50: sub rax, rdx
    rax = t179;

    // 0x142028e5d: add rsi, rax
    rsi = t180;

    // 0x142028e60: mov r8, rsi
    r8 = v5800;

    // 0x142028e63: mov rbx, rcx
    rbx = v5558;

    // 0x142028e66: imul r8, rcx
    r8 = t181;

    // 0x142028e77: add rdx, r8
    rdx = t182;

    // 0x142028e7a: sub r10, rdx
    r10 = t183;

    // 0x142028e87: add rdi, r10
    rdi = t184;

    // 0x142028e8a: sub rsi, r8
    rsi = t185;

    // 0x142028e8d: mov r13, qword ptr [rsp + 0x18]
    r13 = v4712;

    // 0x142028e96: sub rsi, rdi
    rsi = v5851;

    // 0x142028eaa: sub r8, rdx
    r8 = t186;

    // 0x142028ead: sub r8, rdi
    r8 = v5886;

    // 0x142028eb0: sub r8, rsi
    r8 = v5894;

    // 0x142028ebd: add r10, r8
    r10 = t187;

    // 0x142028ec0: add rdi, rdx
    rdi = v5825;

    // 0x142028ec3: add rdi, rsi
    rdi = v5920;

    // 0x142028ed0: add rdx, rdi
    rdx = t188;

    // 0x142028ed3: mov rcx, qword ptr [rsp + 8]
    rcx = v5389;

    // 0x142028edc: add rdx, r10
    rdx = v5938;

    // 0x142028ee7: mov r10, qword ptr [rsp + 0xb8]
    r10 = v3022;

    // 0x142028eef: mov rdx, qword ptr [rsp + 0x80]
    rdx = v3316;

    // 0x142028f07: mov rsi, r10
    rsi = v5985;

    // 0x142028f0e: mov rbx, qword ptr [rsp + 0x90]
    rbx = v3355;

    // 0x142028f16: mov rdi, rbx
    rdi = v5999;

    // 0x142028f19: sub rdi, rsi
    rdi = v6001;

    // 0x142028f20: mov rbp, qword ptr [rsp + 0x98]
    rbp = v3395;

    // 0x142028f28: mov r8, rbp
    r8 = v6015;

    // 0x142028f2b: sub r8, rsi
    r8 = v6017;

    // 0x142028f2e: add rsi, rdi
    rsi = v6011;

    // 0x142028f31: sub r8, rdi
    r8 = v6019;

    // 0x142028f34: sub r10, rsi
    r10 = v5985;

    // 0x142028f37: mov rdi, r10
    rdi = v6043;

    // 0x142028f3e: mov rax, r14
    rax = v5613;

    // 0x142028f41: sub r8, rdi
    r8 = v6035;

    // 0x142028f44: sub r10, rdi
    r10 = v6043;

    // 0x142028f47: mov r13, qword ptr [rsp + 0xa0]
    r13 = v3436;

    // 0x142028f4f: add rsi, r13
    rsi = v6075;

    // 0x142028f52: add rsi, rdi
    rsi = v6053;

    // 0x142028f5b: sub r10, r8
    r10 = v6067;

    // 0x142028f5e: add rsi, r8
    rsi = v6093;

    // 0x142028f61: mov r14, qword ptr [rsp]
    r14 = v5237;

    // 0x142028f69: add rsi, r10
    rsi = v6115;

    // 0x142028f81: mov r8, qword ptr [rsp + 0xc0]
    r8 = v3049;

    // 0x142028f89: sub r8, rsi
    r8 = t189;

    // 0x142028f96: add rdi, r8
    rdi = t190;

    // 0x142028fa4: or r8, qword ptr [rsp + 0x30]
    r8 = v2861;

    // 0x142028fa9: mov r10, rax
    r10 = v6057;

    // 0x142028fac: or r8, rax
    r8 = v6178;

    // 0x142028faf: mov rax, rcx
    rax = v5946;

    // 0x142028fb2: or r8, rcx
    r8 = v6187;

    // 0x142028fb5: imul r8, rdi
    r8 = v6159;

    // 0x142028fc6: add rdi, r8
    rdi = t191;

    // 0x142028fdb: mov rdi, qword ptr [rsp + 0x78]
    rdi = v3065;

    // 0x142028fe0: imul rsi, rdi
    rsi = t192;

    // 0x142028fe8: add rsi, rdi
    rsi = v6238;

    // 0x142028ff3: mov rsi, qword ptr [rsp + 0xc8]
    rsi = v3067;

    // 0x142028ffb: sub rsi, rdx
    rsi = t193;

    // 0x142029008: add rsi, rcx
    rsi = t194;

    // 0x14202900b: mov rdx, rsi
    rdx = v6279;

    // 0x14202900e: mov rcx, qword ptr [rsp + 0x20]
    rcx = v4408;

    // 0x142029013: imul rdx, rcx
    rdx = t195;

    // 0x142029017: mov rdi, rbx
    rdi = v5999;

    // 0x14202901a: sub rdi, rdx
    rdi = t196;

    // 0x14202901d: mov rbx, qword ptr [rsp + 0x18]
    rbx = v4712;

    // 0x142029026: sub rsi, rdx
    rsi = t197;

    // 0x142029029: sub rsi, rdi
    rsi = v6311;

    // 0x142029030: mov r8, rbp
    r8 = v6015;

    // 0x142029033: sub r8, rdx
    r8 = t198;

    // 0x142029036: sub r8, rdi
    r8 = v6333;

    // 0x142029039: sub r8, rsi
    r8 = v6341;

    // 0x142029040: add rdx, r13
    rdx = v6291;

    // 0x142029043: add rdx, rdi
    rdx = v6361;

    // 0x142029046: add rdx, rsi
    rdx = v6369;

    // 0x142029049: add rdx, r8
    rdx = v6377;

    // 0x142029054: sub r9, r11
    r9 = t199;

    // 0x142029061: add rax, r9
    rax = t200;

    // 0x142029064: add r11, qword ptr [rsp + 0x38]
    r11 = t201;

    // 0x142029073: add rdx, r11
    rdx = t202;

    // 0x14202907a: add rdx, rax
    rdx = v6432;

    // 0x14202908f: imul rax, rcx
    rax = t203;

    // 0x14202909d: imul rdx, rcx
    rdx = t204;

    // 0x1420290ab: add rsi, rdx
    rsi = t205;

    // 0x1420290b2: sub rdx, rsi
    rdx = v6471;

    // 0x1420290bf: add rdi, rdx
    rdi = t206;

    // 0x1420290c6: sub rdx, rdi
    rdx = v6489;

    // 0x1420290d3: add r8, rdx
    r8 = t207;

    // 0x1420290dc: sub rdx, r8
    rdx = v6511;

    // 0x1420290e9: add r9, rdx
    r9 = t208;

    // 0x1420290f0: add rax, qword ptr [rsp + 0x28]
    rax = t209;

    // 0x1420290f5: add rax, rsi
    rax = v6555;

    // 0x1420290f8: add rax, rdi
    rax = v6563;

    // 0x1420290fb: add rax, r8
    rax = v6571;

    // 0x1420290fe: add rax, r9
    rax = v6579;

    // 0x14202910b: add rdx, rax
    rdx = t210;

    // 0x14202910e: add rdx, qword ptr [rsp + 0x58]
    rdx = t211;

    // 0x14202911a: pop rbp
    rbp = v2057;

    // 0x1403bdb54: mov rsp, r12
    rsp = v2673;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5487;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5760;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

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
    r9 = v5952;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6119;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6217;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6248;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6385;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v6669;

    // 0x1401c07ec: mov rsi, r8
    rsi = v6645;

    // 0x1401c07f4: mov r15, rcx
    r15 = v6639;

    // 0x1401c07f7: mov eax, dword ptr [rsp + 0x140]
    rax = t5;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v3047;

    // 0x1401c0810: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x1401c0824: mov r8, rbx
    r8 = v6840;

    // 0x1401c0827: imul r8, rdx
    r8 = t212;

    // 0x1401c082b: mov r13, r8
    r13 = v6850;

    // 0x1401c082e: shr r13, 0x20
    r13 = t213;

    // 0x1401c0832: mov rcx, r8
    rcx = v6850;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t214;

    // 0x1401c0839: shr r13, cl
    r13 = t215;

    // 0x1401c083c: xor r13, r8
    r13 = t216;

    // 0x1401c083f: imul r13, rdx
    r13 = t217;

    // 0x1401c0843: xor r13, rbx
    r13 = t218;

    // 0x1401c0850: imul rcx, r13
    rcx = t219;

    // 0x1401c085e: xor r14, rcx
    r14 = t220;

    // 0x1401c0861: imul r14, rax
    r14 = t221;

    // 0x1401c086f: imul rax, r13
    rax = t222;

    // 0x1401c087a: neg rax
    rax = t223;

    // 0x1401c088b: imul rax, r13
    rax = t224;

    // 0x1401c0896: neg rax
    rax = t225;

    // 0x1401c0899: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401c08a7: imul rax, r13
    rax = t226;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t227;

    // 0x1401c08b8: xor rbp, rax
    rbp = t228;

    // 0x1401c08bb: mov r9, rcx
    r9 = v6932;

    // 0x1401c08be: and r9, r10
    r9 = 0x0;

    // 0x1401c08c1: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401c08c5: imul r12, r13
    r12 = t229;

    // 0x1401c08d0: sub rax, r12
    rax = t230;

    // 0x1401c08d3: mov r8, rbp
    r8 = v6967;

    // 0x1401c08d6: call rax
    rsp = 0x7fff001feed8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t231;
    *(uint8_t*)0x7fff001fee4e = t232;
    *(uint8_t*)0x7fff001fee4d = t233;
    *(uint8_t*)0x7fff001fee4c = t234;
    *(uint8_t*)0x7fff001fee4b = t235;
    *(uint8_t*)0x7fff001fee4a = t236;
    *(uint8_t*)0x7fff001fee49 = t237;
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
    *(uint8_t*)0x7fff001fee77 = t238;
    *(uint8_t*)0x7fff001fee76 = t239;
    *(uint8_t*)0x7fff001fee75 = t240;
    *(uint8_t*)0x7fff001fee74 = t241;
    *(uint8_t*)0x7fff001fee73 = t242;
    *(uint8_t*)0x7fff001fee72 = t243;
    *(uint8_t*)0x7fff001fee71 = t244;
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
    *(uint8_t*)0x7fff001fee97 = t245;
    *(uint8_t*)0x7fff001fee96 = t246;
    *(uint8_t*)0x7fff001fee95 = t247;
    *(uint8_t*)0x7fff001fee94 = t248;
    *(uint8_t*)0x7fff001fee93 = t249;
    *(uint8_t*)0x7fff001fee92 = t250;
    *(uint8_t*)0x7fff001fee91 = t251;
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
    *(uint8_t*)0x7fff001feecf = t252;
    *(uint8_t*)0x7fff001feece = t253;
    *(uint8_t*)0x7fff001feecd = t254;
    *(uint8_t*)0x7fff001feecc = t255;
    *(uint8_t*)0x7fff001feecb = t256;
    *(uint8_t*)0x7fff001feeca = t257;
    *(uint8_t*)0x7fff001feec9 = t258;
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
    *(uint8_t*)0x7fff001fee27 = t259;
    *(uint8_t*)0x7fff001fee26 = t260;
    *(uint8_t*)0x7fff001fee25 = t261;
    *(uint8_t*)0x7fff001fee24 = t262;
    *(uint8_t*)0x7fff001fee23 = t263;
    *(uint8_t*)0x7fff001fee22 = t264;
    *(uint8_t*)0x7fff001fee21 = t265;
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
    *(uint8_t*)0x7fff001fef2f = t266;
    *(uint8_t*)0x7fff001fef2e = t267;
    *(uint8_t*)0x7fff001fef2d = t268;
    *(uint8_t*)0x7fff001fef2c = t269;
    *(uint8_t*)0x7fff001fef2b = t270;
    *(uint8_t*)0x7fff001fef2a = t271;
    *(uint8_t*)0x7fff001fef29 = t272;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t273;
    *(uint8_t*)0x7fff001fef3e = t274;
    *(uint8_t*)0x7fff001fef3d = t275;
    *(uint8_t*)0x7fff001fef3c = t276;
    *(uint8_t*)0x7fff001fef3b = t277;
    *(uint8_t*)0x7fff001fef3a = t278;
    *(uint8_t*)0x7fff001fef39 = t279;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t280;
    *(uint8_t*)0x7fff001fef46 = t281;
    *(uint8_t*)0x7fff001fef45 = t282;
    *(uint8_t*)0x7fff001fef44 = t283;
    *(uint8_t*)0x7fff001fef43 = t284;
    *(uint8_t*)0x7fff001fef42 = t285;
    *(uint8_t*)0x7fff001fef41 = t286;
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
    *(uint8_t*)0x7fff001fef67 = t287;
    *(uint8_t*)0x7fff001fef66 = t288;
    *(uint8_t*)0x7fff001fef65 = t289;
    *(uint8_t*)0x7fff001fef64 = t290;
    *(uint8_t*)0x7fff001fef63 = t291;
    *(uint8_t*)0x7fff001fef62 = t292;
    *(uint8_t*)0x7fff001fef61 = t293;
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
    *(uint8_t*)0x7fff001fef97 = t294;
    *(uint8_t*)0x7fff001fef96 = t295;
    *(uint8_t*)0x7fff001fef95 = t296;
    *(uint8_t*)0x7fff001fef94 = t297;
    *(uint8_t*)0x7fff001fef93 = t298;
    *(uint8_t*)0x7fff001fef92 = t299;
    *(uint8_t*)0x7fff001fef91 = t300;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t301;
    *(uint8_t*)0x7fff001fef9e = t302;
    *(uint8_t*)0x7fff001fef9d = t303;
    *(uint8_t*)0x7fff001fef9c = t304;
    *(uint8_t*)0x7fff001fef9b = t305;
    *(uint8_t*)0x7fff001fef9a = t306;
    *(uint8_t*)0x7fff001fef99 = t307;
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
    *(uint8_t*)0x7fff001fefb7 = t308;
    *(uint8_t*)0x7fff001fefb6 = t309;
    *(uint8_t*)0x7fff001fefb5 = t310;
    *(uint8_t*)0x7fff001fefb4 = t311;
    *(uint8_t*)0x7fff001fefb3 = t312;
    *(uint8_t*)0x7fff001fefb2 = t313;
    *(uint8_t*)0x7fff001fefb1 = t314;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403f3574: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140092cd9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140092cea: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142028426: push rbp
    *(uint8_t*)0x7fff001fee37 = t287;
    *(uint8_t*)0x7fff001fee36 = t288;
    *(uint8_t*)0x7fff001fee35 = t289;
    *(uint8_t*)0x7fff001fee34 = t290;
    *(uint8_t*)0x7fff001fee33 = t291;
    *(uint8_t*)0x7fff001fee32 = t292;
    *(uint8_t*)0x7fff001fee31 = t293;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142028432: mov qword ptr [rsp + 0x38], rax
    *(uint8_t*)0x7fff001fed9f = 0xf9;
    *(uint8_t*)0x7fff001fed9e = 0x6c;
    *(uint8_t*)0x7fff001fed9d = 0x7;
    *(uint8_t*)0x7fff001fed9c = 0xd5;
    *(uint8_t*)0x7fff001fed9b = 0xb4;
    *(uint8_t*)0x7fff001fed9a = 0x13;
    *(uint8_t*)0x7fff001fed99 = 0x94;
    *(uint64_t*)0x7fff001fed98 = v2790;

    // 0x14202843c: mov qword ptr [rsp + 0x88], rax
    *(uint8_t*)0x7fff001fedef = t315;
    *(uint8_t*)0x7fff001fedee = t316;
    *(uint8_t*)0x7fff001feded = t317;
    *(uint8_t*)0x7fff001fedec = t318;
    *(uint8_t*)0x7fff001fedeb = t319;
    *(uint8_t*)0x7fff001fedea = t320;
    *(uint8_t*)0x7fff001fede9 = t321;
    *(uint64_t*)0x7fff001fede8 = v2803;

    // 0x142028449: mov qword ptr [rsp + 0xa8], rax
    *(uint8_t*)0x7fff001fee0f = t322;
    *(uint8_t*)0x7fff001fee0e = t323;
    *(uint8_t*)0x7fff001fee0d = t324;
    *(uint8_t*)0x7fff001fee0c = t325;
    *(uint8_t*)0x7fff001fee0b = t326;
    *(uint8_t*)0x7fff001fee0a = t327;
    *(uint8_t*)0x7fff001fee09 = t328;
    *(uint64_t*)0x7fff001fee08 = v2816;

    // 0x142028482: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf1a2d8d7025b5db5;

    // 0x142028489: mov qword ptr [rsp + 0x30], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2861;

    // 0x14202849a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf1a2d8d7025b5db6;

    // 0x1420284d7: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc64086d49fa4e9a2;

    // 0x142028509: mov qword ptr [rsp + 0xb0], rcx
    *(uint8_t*)0x7fff001fee17 = t329;
    *(uint8_t*)0x7fff001fee16 = t330;
    *(uint8_t*)0x7fff001fee15 = t331;
    *(uint8_t*)0x7fff001fee14 = t332;
    *(uint8_t*)0x7fff001fee13 = t333;
    *(uint8_t*)0x7fff001fee12 = t334;
    *(uint8_t*)0x7fff001fee11 = t335;
    *(uint64_t*)0x7fff001fee10 = v2982;

    // 0x142028514: mov qword ptr [rsp + 0x28], r14
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v2893;

    // 0x142028524: mov qword ptr [rsp + 0xb8], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v3022;

    // 0x142028543: mov qword ptr [rsp + 0xc0], rcx
    *(uint8_t*)0x7fff001fee27 = t336;
    *(uint8_t*)0x7fff001fee26 = t337;
    *(uint8_t*)0x7fff001fee25 = t338;
    *(uint8_t*)0x7fff001fee24 = t339;
    *(uint8_t*)0x7fff001fee23 = t340;
    *(uint8_t*)0x7fff001fee22 = t341;
    *(uint8_t*)0x7fff001fee21 = t342;
    *(uint64_t*)0x7fff001fee20 = v3049;

    // 0x14202854b: mov ecx, dword ptr [r12 + 0x150]
    *(bytes<0>*)<sym> = t343;

    // 0x142028563: mov qword ptr [rsp + 0xc8], r8
    *(uint8_t*)0x7fff001fee2f = t344;
    *(uint8_t*)0x7fff001fee2e = t345;
    *(uint8_t*)0x7fff001fee2d = t346;
    *(uint8_t*)0x7fff001fee2c = t347;
    *(uint8_t*)0x7fff001fee2b = t348;
    *(uint8_t*)0x7fff001fee2a = t349;
    *(uint8_t*)0x7fff001fee29 = t350;
    *(uint64_t*)0x7fff001fee28 = v3067;

    // 0x142028579: mov qword ptr [rsp + 8], rdx
    *(uint64_t*)0x7fff001fed68 = v3082;

    // 0x1420285e3: mov qword ptr [r9 + rdx], rdi
    *(uint8_t*)0x7fff001ff03f = t351;
    *(uint8_t*)0x7fff001ff03e = t352;
    *(uint8_t*)0x7fff001ff03d = t353;
    *(uint8_t*)0x7fff001ff03c = t354;
    *(uint8_t*)0x7fff001ff03b = t355;
    *(uint8_t*)0x7fff001ff03a = t356;
    *(uint8_t*)0x7fff001ff039 = t357;
    *(uint64_t*)0x7fff001ff038 = v3047;

    // 0x142028662: mov qword ptr [rsp + 0x80], r8
    *(uint8_t*)0x7fff001fede7 = 0x51;
    *(uint8_t*)0x7fff001fede6 = 0x1a;
    *(uint8_t*)0x7fff001fede5 = 0x86;
    *(uint8_t*)0x7fff001fede4 = 0xb7;
    *(uint8_t*)0x7fff001fede3 = 0xb9;
    *(uint8_t*)0x7fff001fede2 = 0x2b;
    *(uint8_t*)0x7fff001fede1 = 0x93;
    *(uint64_t*)0x7fff001fede0 = v3316;

    // 0x14202867a: mov qword ptr [rsp + 0x90], r8
    *(uint8_t*)0x7fff001fedf7 = 0xdb;
    *(uint8_t*)0x7fff001fedf6 = 0x71;
    *(uint8_t*)0x7fff001fedf5 = 0x9c;
    *(uint8_t*)0x7fff001fedf4 = 0xca;
    *(uint8_t*)0x7fff001fedf3 = 0x6;
    *(uint8_t*)0x7fff001fedf2 = 0x2f;
    *(uint8_t*)0x7fff001fedf1 = 0x83;
    *(uint64_t*)0x7fff001fedf0 = v3355;

    // 0x14202869f: mov qword ptr [rsp + 0x98], r8
    *(uint8_t*)0x7fff001fedff = 0xa7;
    *(uint8_t*)0x7fff001fedfe = 0x96;
    *(uint8_t*)0x7fff001fedfd = 0xc9;
    *(uint8_t*)0x7fff001fedfc = 0xcb;
    *(uint8_t*)0x7fff001fedfb = 0xf5;
    *(uint8_t*)0x7fff001fedfa = 0x2d;
    *(uint8_t*)0x7fff001fedf9 = 0x2e;
    *(uint64_t*)0x7fff001fedf8 = v3395;

    // 0x1420286c5: mov qword ptr [rsp + 0xa0], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3436;

    // 0x1420286dd: mov qword ptr [r9 + rdx], rdi
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v3463;

    // 0x142028746: mov qword ptr [r9 + rdx], rdi
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v3463;

    // 0x1420287ae: mov qword ptr [rsp + 0x78], rbx
    *(uint8_t*)0x7fff001feddf = t358;
    *(uint8_t*)0x7fff001fedde = t359;
    *(uint8_t*)0x7fff001feddd = t360;
    *(uint8_t*)0x7fff001feddc = t361;
    *(uint8_t*)0x7fff001feddb = t362;
    *(uint8_t*)0x7fff001fedda = t363;
    *(uint8_t*)0x7fff001fedd9 = t364;
    *(uint64_t*)0x7fff001fedd8 = v3065;

    // 0x1420287b3: sub edi, ebx
    *(bytes<0>*)<sym> = t365;

    // 0x1420287b5: add edi, 0x9cf9e5c3
    *(bytes<0>*)<sym> = t366;

    // 0x1420287be: sub ecx, ebx
    *(bytes<0>*)<sym> = t367;

    // 0x1420287c2: add edi, ebx
    *(bytes<0>*)<sym> = t368;

    // 0x1420287d3: mov dword ptr [rdi + rdx], ecx
    *(uint8_t*)0x7fff001ff023 = t362;
    *(uint8_t*)0x7fff001ff022 = t363;
    *(uint8_t*)0x7fff001ff021 = t364;
    *(uint8_t*)0x7fff001ff020 = t369;
    *(uint32_t*)0x7fff001ff020 = v3762;

    // 0x14202882e: mov qword ptr [rsp], rbp
    *(uint64_t*)0x7fff001fed60 = v2945;

    // 0x1420288cc: mov qword ptr [rcx + rdx], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v4011;

    // 0x142028977: mov qword ptr [rsp + 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t370;
    *(uint8_t*)0x7fff001fedce = t371;
    *(uint8_t*)0x7fff001fedcd = t372;
    *(uint8_t*)0x7fff001fedcc = t373;
    *(uint8_t*)0x7fff001fedcb = t374;
    *(uint8_t*)0x7fff001fedca = t375;
    *(uint8_t*)0x7fff001fedc9 = t376;
    *(uint64_t*)0x7fff001fedc8 = v4251;

    // 0x142028993: mov qword ptr [rsp + 0x70], rcx
    *(uint8_t*)0x7fff001fedd7 = t377;
    *(uint8_t*)0x7fff001fedd6 = t378;
    *(uint8_t*)0x7fff001fedd5 = t379;
    *(uint8_t*)0x7fff001fedd4 = t380;
    *(uint8_t*)0x7fff001fedd3 = t381;
    *(uint8_t*)0x7fff001fedd2 = t382;
    *(uint8_t*)0x7fff001fedd1 = t383;
    *(uint64_t*)0x7fff001fedd0 = v4291;

    // 0x1420289dc: mov qword ptr [rsp + 0x60], rax
    *(uint8_t*)0x7fff001fedc7 = t384;
    *(uint8_t*)0x7fff001fedc6 = t385;
    *(uint8_t*)0x7fff001fedc5 = t386;
    *(uint8_t*)0x7fff001fedc4 = t387;
    *(uint8_t*)0x7fff001fedc3 = t388;
    *(uint8_t*)0x7fff001fedc2 = t389;
    *(uint8_t*)0x7fff001fedc1 = t390;
    *(uint64_t*)0x7fff001fedc0 = v4385;

    // 0x1420289e9: and eax, edx
    *(bytes<0>*)<sym> = t391;

    // 0x1420289ee: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fed87 = t392;
    *(uint8_t*)0x7fff001fed86 = t393;
    *(uint8_t*)0x7fff001fed85 = t394;
    *(uint8_t*)0x7fff001fed84 = t395;
    *(uint8_t*)0x7fff001fed83 = t396;
    *(uint8_t*)0x7fff001fed82 = t397;
    *(uint8_t*)0x7fff001fed81 = t398;
    *(uint64_t*)0x7fff001fed80 = v4408;

    // 0x142028a83: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fedaf = t399;
    *(uint8_t*)0x7fff001fedae = t400;
    *(uint8_t*)0x7fff001fedad = t401;
    *(uint8_t*)0x7fff001fedac = t402;
    *(uint8_t*)0x7fff001fedab = t403;
    *(uint8_t*)0x7fff001fedaa = t404;
    *(uint8_t*)0x7fff001feda9 = t405;
    *(uint64_t*)0x7fff001feda8 = v4579;

    // 0x142028aa2: mov qword ptr [rsp + 0x40], rcx
    *(uint8_t*)0x7fff001feda7 = t406;
    *(uint8_t*)0x7fff001feda6 = t407;
    *(uint8_t*)0x7fff001feda5 = t408;
    *(uint8_t*)0x7fff001feda4 = t409;
    *(uint8_t*)0x7fff001feda3 = t410;
    *(uint8_t*)0x7fff001feda2 = t411;
    *(uint8_t*)0x7fff001feda1 = t412;
    *(uint64_t*)0x7fff001feda0 = v4619;

    // 0x142028aec: mov qword ptr [rsp + 0x18], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4712;

    // 0x142028b18: mov qword ptr [rsp + 0x50], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4764;

    // 0x142028c6c: mov qword ptr [rsp + 0x10], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5162;

    // 0x142028cdd: mov qword ptr [rsp], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5237;

    // 0x142028ceb: mov qword ptr [rsp + 0x58], rax
    *(uint8_t*)0x7fff001fedbf = t413;
    *(uint8_t*)0x7fff001fedbe = t414;
    *(uint8_t*)0x7fff001fedbd = t415;
    *(uint8_t*)0x7fff001fedbc = t416;
    *(uint8_t*)0x7fff001fedbb = t417;
    *(uint8_t*)0x7fff001fedba = t418;
    *(uint8_t*)0x7fff001fedb9 = t419;
    *(uint64_t*)0x7fff001fedb8 = v5347;

    // 0x142028d0e: mov qword ptr [rsp + 8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5389;

    // 0x142028d3d: or edx, r13d
    *(bytes<0>*)<sym> = t420;

    // 0x142028d40: movzx esi, bl
    *(bytes<0>*)<sym> = t421;
    *(bytes<0>*)<sym> = t422;

    // 0x142028d43: and esi, edx
    *(bytes<0>*)<sym> = t423;

    // 0x142028d4f: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t424;
    *(uint8_t*)0x7fff001fee46 = t425;
    *(uint8_t*)0x7fff001fee45 = t426;
    *(uint8_t*)0x7fff001fee44 = t427;
    *(uint8_t*)0x7fff001fee43 = t428;
    *(uint8_t*)0x7fff001fee42 = t429;
    *(uint8_t*)0x7fff001fee41 = t430;
    *(uint64_t*)0x7fff001fee40 = v5355;

    // 0x142028d53: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t431;
    *(uint8_t*)0x7fff001fee4e = t432;
    *(uint8_t*)0x7fff001fee4d = t433;
    *(uint8_t*)0x7fff001fee4c = t434;
    *(uint8_t*)0x7fff001fee4b = t435;
    *(uint8_t*)0x7fff001fee4a = t436;
    *(uint8_t*)0x7fff001fee49 = t437;
    *(uint64_t*)0x7fff001fee48 = v5487;

    // 0x142028e36: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t438;
    *(uint8_t*)0x7fff001fee76 = t439;
    *(uint8_t*)0x7fff001fee75 = t440;
    *(uint8_t*)0x7fff001fee74 = t441;
    *(uint8_t*)0x7fff001fee73 = t442;
    *(uint8_t*)0x7fff001fee72 = t443;
    *(uint8_t*)0x7fff001fee71 = t444;
    *(uint64_t*)0x7fff001fee70 = v5760;

    // 0x142028edf: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t445;
    *(uint8_t*)0x7fff001fef2e = t446;
    *(uint8_t*)0x7fff001fef2d = t447;
    *(uint8_t*)0x7fff001fef2c = t448;
    *(uint8_t*)0x7fff001fef2b = t449;
    *(uint8_t*)0x7fff001fef2a = t450;
    *(uint8_t*)0x7fff001fef29 = t451;
    *(uint64_t*)0x7fff001fef28 = v5952;

    // 0x142028f6c: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6119;

    // 0x142028fc9: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t452;
    *(uint8_t*)0x7fff001fef66 = t453;
    *(uint8_t*)0x7fff001fef65 = t454;
    *(uint8_t*)0x7fff001fef64 = t455;
    *(uint8_t*)0x7fff001fef63 = t456;
    *(uint8_t*)0x7fff001fef62 = t457;
    *(uint8_t*)0x7fff001fef61 = t458;
    *(uint64_t*)0x7fff001fef60 = v6217;

    // 0x142028feb: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t459;
    *(uint8_t*)0x7fff001fef9e = t460;
    *(uint8_t*)0x7fff001fef9d = t461;
    *(uint8_t*)0x7fff001fef9c = t462;
    *(uint8_t*)0x7fff001fef9b = t463;
    *(uint8_t*)0x7fff001fef9a = t464;
    *(uint8_t*)0x7fff001fef99 = t465;
    *(uint64_t*)0x7fff001fef98 = v6248;

    // 0x14202904c: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t466;
    *(uint8_t*)0x7fff001fefb6 = t467;
    *(uint8_t*)0x7fff001fefb5 = t468;
    *(uint8_t*)0x7fff001fefb4 = t469;
    *(uint8_t*)0x7fff001fefb3 = t470;
    *(uint8_t*)0x7fff001fefb2 = t471;
    *(uint8_t*)0x7fff001fefb1 = t472;
    *(uint64_t*)0x7fff001fefb0 = v6385;

    // 0x14202907d: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t473;
    *(uint8_t*)0x7fff001fefde = t474;
    *(uint8_t*)0x7fff001fefdd = t475;
    *(uint8_t*)0x7fff001fefdc = t476;
    *(uint8_t*)0x7fff001fefdb = t477;
    *(uint8_t*)0x7fff001fefda = t478;
    *(uint8_t*)0x7fff001fefd9 = t479;
    *(uint64_t*)0x7fff001fefd8 = v6444;

    // 0x1403bdb57: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xdb;
    *(uint64_t*)0x7fff001fee38 = 0x1403bdb5c;

    // 0x1403bdb64: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xdb;
    *(uint64_t*)0x7fff001feff8 = 0x1403bdb68;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t480;
    *(uint8_t*)0x7fff001feff6 = t481;
    *(uint8_t*)0x7fff001feff5 = t482;
    *(uint8_t*)0x7fff001feff4 = t483;
    *(uint8_t*)0x7fff001feff3 = t484;
    *(uint8_t*)0x7fff001feff2 = t485;
    *(uint8_t*)0x7fff001feff1 = t486;
    *(uint64_t*)0x7fff001feff0 = v6675;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t487;
    *(uint8_t*)0x7fff001fefee = t488;
    *(uint8_t*)0x7fff001fefed = t489;
    *(uint8_t*)0x7fff001fefec = t490;
    *(uint8_t*)0x7fff001fefeb = t491;
    *(uint8_t*)0x7fff001fefea = t492;
    *(uint8_t*)0x7fff001fefe9 = t493;
    *(uint64_t*)0x7fff001fefe8 = v6651;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t494;
    *(uint8_t*)0x7fff001fefe6 = t495;
    *(uint8_t*)0x7fff001fefe5 = t496;
    *(uint8_t*)0x7fff001fefe4 = t497;
    *(uint8_t*)0x7fff001fefe3 = t498;
    *(uint8_t*)0x7fff001fefe2 = t499;
    *(uint8_t*)0x7fff001fefe1 = t500;
    *(uint64_t*)0x7fff001fefe0 = v6673;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6649;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t501;
    *(uint8_t*)0x7fff001fefd6 = t502;
    *(uint8_t*)0x7fff001fefd5 = t503;
    *(uint8_t*)0x7fff001fefd4 = t504;
    *(uint8_t*)0x7fff001fefd3 = t505;
    *(uint8_t*)0x7fff001fefd2 = t506;
    *(uint8_t*)0x7fff001fefd1 = t507;
    *(uint64_t*)0x7fff001fefd0 = v6659;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t508;
    *(uint8_t*)0x7fff001fefce = t509;
    *(uint8_t*)0x7fff001fefcd = t510;
    *(uint8_t*)0x7fff001fefcc = t511;
    *(uint8_t*)0x7fff001fefcb = t512;
    *(uint8_t*)0x7fff001fefca = t513;
    *(uint8_t*)0x7fff001fefc9 = t514;
    *(uint64_t*)0x7fff001fefc8 = v6691;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t515;
    *(uint8_t*)0x7fff001fefc6 = t516;
    *(uint8_t*)0x7fff001fefc5 = t517;
    *(uint8_t*)0x7fff001fefc4 = t518;
    *(uint8_t*)0x7fff001fefc3 = t519;
    *(uint8_t*)0x7fff001fefc2 = t520;
    *(uint8_t*)0x7fff001fefc1 = t521;
    *(uint64_t*)0x7fff001fefc0 = v6681;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t522;
    *(uint8_t*)0x7fff001fefbe = t523;
    *(uint8_t*)0x7fff001fefbd = t524;
    *(uint8_t*)0x7fff001fefbc = t525;
    *(uint8_t*)0x7fff001fefbb = t526;
    *(uint8_t*)0x7fff001fefba = t527;
    *(uint8_t*)0x7fff001fefb9 = t528;
    *(uint64_t*)0x7fff001fefb8 = v6689;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t529;
    *(uint8_t*)0x7fff001fef16 = t530;
    *(uint8_t*)0x7fff001fef15 = t531;
    *(uint8_t*)0x7fff001fef14 = t532;
    *(uint8_t*)0x7fff001fef13 = t533;
    *(uint8_t*)0x7fff001fef12 = t534;
    *(uint8_t*)0x7fff001fef11 = t535;
    *(uint64_t*)0x7fff001fef10 = v6695;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0xc7ac146427047829: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t536;
    *(uint8_t*)0xc7ac146427047829 = t536;

    // 0xc7ac14642704782b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t537;
    *(uint8_t*)0xc7ac146427047829 = t537;

    // 0xc7ac14642704782d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t538;
    *(uint8_t*)0xc7ac146427047829 = t538;

    // 0xc7ac14642704782f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t539;
    *(uint8_t*)0xc7ac146427047829 = t539;

    // 0xc7ac146427047831: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t540;
    *(uint8_t*)0xc7ac146427047829 = t540;

    // 0xc7ac146427047833: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t541;
    *(uint8_t*)0xc7ac146427047829 = t541;

    // 0xc7ac146427047835: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t542;
    *(uint8_t*)0xc7ac146427047829 = t542;

    // 0xc7ac146427047837: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t543;
    *(uint8_t*)0xc7ac146427047829 = t543;

    // 0xc7ac146427047839: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t544;
    *(uint8_t*)0xc7ac146427047829 = t544;

    // 0xc7ac14642704783b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t545;
    *(uint8_t*)0xc7ac146427047829 = t545;

    // 0xc7ac14642704783d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t546;
    *(uint8_t*)0xc7ac146427047829 = t546;

    // 0xc7ac14642704783f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t547;
    *(uint8_t*)0xc7ac146427047829 = t547;

    // 0xc7ac146427047841: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t548;
    *(uint8_t*)0xc7ac146427047829 = t548;

    // 0xc7ac146427047843: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t549;
    *(uint8_t*)0xc7ac146427047829 = t549;

    // 0xc7ac146427047845: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t550;
    *(uint8_t*)0xc7ac146427047829 = t550;

    // 0xc7ac146427047847: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t551;
    *(uint8_t*)0xc7ac146427047829 = t551;

    // 0xc7ac146427047849: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t552;
    *(uint8_t*)0xc7ac146427047829 = t552;

    // 0xc7ac14642704784b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t553;
    *(uint8_t*)0xc7ac146427047829 = t553;

    // 0xc7ac14642704784d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t554;
    *(uint8_t*)0xc7ac146427047829 = t554;

    // 0xc7ac14642704784f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t555;
    *(uint8_t*)0xc7ac146427047829 = t555;

    // 0xc7ac146427047851: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t556;
    *(uint8_t*)0xc7ac146427047829 = t556;

    // 0xc7ac146427047853: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t557;
    *(uint8_t*)0xc7ac146427047829 = t557;

    // 0xc7ac146427047855: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t558;
    *(uint8_t*)0xc7ac146427047829 = t558;

    // 0xc7ac146427047857: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t559;
    *(uint8_t*)0xc7ac146427047829 = t559;

    // 0xc7ac146427047859: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t560;
    *(uint8_t*)0xc7ac146427047829 = t560;

    // 0xc7ac14642704785b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t561;
    *(uint8_t*)0xc7ac146427047829 = t561;

    // 0xc7ac14642704785d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t562;
    *(uint8_t*)0xc7ac146427047829 = t562;

    // 0xc7ac14642704785f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t563;
    *(uint8_t*)0xc7ac146427047829 = t563;

    // 0xc7ac146427047861: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t564;
    *(uint8_t*)0xc7ac146427047829 = t564;

    // 0xc7ac146427047863: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t565;
    *(uint8_t*)0xc7ac146427047829 = t565;

    // 0xc7ac146427047865: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t566;
    *(uint8_t*)0xc7ac146427047829 = t566;

    // 0xc7ac146427047867: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t567;
    *(uint8_t*)0xc7ac146427047829 = t567;

    // 0xc7ac146427047869: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t568;
    *(uint8_t*)0xc7ac146427047829 = t568;

    // 0xc7ac14642704786b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t569;
    *(uint8_t*)0xc7ac146427047829 = t569;

    // 0xc7ac14642704786d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t570;
    *(uint8_t*)0xc7ac146427047829 = t570;

    // 0xc7ac14642704786f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t571;
    *(uint8_t*)0xc7ac146427047829 = t571;

    // 0xc7ac146427047871: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t572;
    *(uint8_t*)0xc7ac146427047829 = t572;

    // 0xc7ac146427047873: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t573;
    *(uint8_t*)0xc7ac146427047829 = t573;

    // 0xc7ac146427047875: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t574;
    *(uint8_t*)0xc7ac146427047829 = t574;

    // 0xc7ac146427047877: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t575;
    *(uint8_t*)0xc7ac146427047829 = t575;

    // 0xc7ac146427047879: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t576;
    *(uint8_t*)0xc7ac146427047829 = t576;

    // 0xc7ac14642704787b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t577;
    *(uint8_t*)0xc7ac146427047829 = t577;

    // 0xc7ac14642704787d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t578;
    *(uint8_t*)0xc7ac146427047829 = t578;
```
