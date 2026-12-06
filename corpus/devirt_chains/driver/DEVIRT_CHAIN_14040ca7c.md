# Devirtualized pseudocode — chain driver_14040ca7c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040ca7c` |
| seed | `0x73b7ce536f444539` |
| insns_emulated | `3390` |
| expected_insns | `721` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8c0626d6462bf9d6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 690 |
| raw mem_writes | 6213 |
| stmts after lifting | 1773 |
| constant-only writes before fold | 910 |
| constant-only writes after fold  | 910 |
| byte-stores coalesced | 94 |
| stmts killed by DCE | 385 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.36 |

## Final register state (meta.final_regs)

```
   rax = 0x8c0626d6462be578
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x8c0626d6462bf9d8
```

## CSE common sub-expressions

```
    t1 = (v3813 ^ v3811)
    t2 = (v3815 * v3811)
    t3 = (v3826 >> 0x3c)
    t4 = (v3835 >> 0x20)
    t5 = (v3837 >> (zext<64>(extract<7:0>(v3828)) & 0x3f))
    t6 = (v3844 ^ v3822)
    t7 = (v3860 ^ v3858)
    t8 = (v3862 * v3858)
    t9 = (v3873 >> 0x3c)
   t10 = (v3882 >> 0x20)
   t11 = (v3884 >> (zext<64>(extract<7:0>(v3875)) & 0x3f))
   t12 = (v3851 * v3811)
   t13 = (v3891 ^ v3869)
   t14 = (v3902 * v3858)
   t15 = (v3898 ^ v3909)
   t16 = (v3922 ^ v3920)
   t17 = (v3924 * v3920)
   t18 = (v3935 >> 0x3c)
   t19 = (v3944 >> 0x20)
   t20 = (v3946 >> (zext<64>(extract<7:0>(v3937)) & 0x3f))
   t21 = (v3960 ^ v3913)
   t22 = (v3953 ^ v3931)
   t23 = (v3969 * v3920)
   t24 = (v3976 ^ v3909)
   t25 = (v3987 ^ v3980)
   t26 = (v3989 | v3962)
   t27 = (v4005 ^ v4003)
   t28 = (v4007 * v4003)
   t29 = (v4018 >> 0x3c)
   t30 = (v4027 >> 0x20)
   t31 = (v4029 >> (zext<64>(extract<7:0>(v4020)) & 0x3f))
   t32 = (v4036 ^ v4014)
   t33 = (v4043 * v4003)
   t34 = (v4050 ^ v3909)
   t35 = (v4061 ^ v4054)
   t36 = (v4063 | v3996)
   t37 = concat(0x0, ((v4128 == 1) ? 0x1 : 0x0))
   t38 = (v4136 ^ v4134)
   t39 = (v4138 * v4134)
   t40 = (v4149 >> 0x3c)
   t41 = (v4158 >> 0x20)
   t42 = (v4160 >> (zext<64>(extract<7:0>(v4151)) & 0x3f))
   t43 = zext<?>(v4174)
   t44 = (v4167 ^ v4145)
   t45 = (v4193 * v4134)
   t46 = (v4200 ^ v3909)
   t47 = (v4230 - v4222)
   t48 = (v4240 + v4232)
   t49 = (v4242 * v4175)
   t50 = (v4250 + v4222)
   t51 = (v4266 ^ v4264)
   t52 = (v4268 * v4264)
   t53 = (v4279 >> 0x3c)
   t54 = (v4288 >> 0x20)
   t55 = (v4290 >> (zext<64>(extract<7:0>(v4281)) & 0x3f))
   t56 = (v4306 ^ v4304)
   t57 = (v4308 * v4304)
   t58 = (v4319 >> 0x3c)
   t59 = (v4328 >> 0x20)
   t60 = (v4330 >> (zext<64>(extract<7:0>(v4321)) & 0x3f))
   t61 = (v4297 ^ v4275)
   t62 = (v4344 * v4264)
   t63 = (v4337 ^ v4315)
   t64 = (v4355 * v4304)
   t65 = (v4362 ^ v4351)
   t66 = (v4373 ^ v4366)
   t67 = (v4397 ^ v4395)
   t68 = (v4399 * v4395)
   t69 = (v4410 >> 0x3c)
   t70 = (v4419 >> 0x20)
   t71 = (v4421 >> (zext<64>(extract<7:0>(v4412)) & 0x3f))
   t72 = (v4428 ^ v4406)
   t73 = (v4435 * v4395)
   t74 = (v4442 ^ v4351)
   t75 = (v4453 ^ v4446)
   t76 = (v4477 ^ v4475)
   t77 = (v4490 * v4475)
   t78 = (v4501 >> 0x3c)
   t79 = (v4510 >> 0x20)
   t80 = (v4512 >> (zext<64>(extract<7:0>(v4503)) & 0x3f))
   t81 = (v4519 ^ v4497)
   t82 = (v4526 * v4475)
   t83 = (v4533 ^ v4351)
   t84 = (v4544 ^ v4537)
   t85 = (v4579 - v4262)
   t86 = (v4606 | v4382)
   t87 = (v4608 | v4553)
   t88 = concat(0x0, ((v4627 == 1) ? 0x1 : 0x0))
   t89 = (v4635 ^ v4633)
   t90 = (v4637 * v4633)
   t91 = (v4648 >> 0x3c)
   t92 = (v4657 >> 0x20)
   t93 = (v4659 >> (zext<64>(extract<7:0>(v4650)) & 0x3f))
   t94 = (v4666 ^ v4644)
   t95 = (v4691 * v4633)
   t96 = (v4698 ^ v4351)
   t97 = (v4720 - v4262)
   t98 = (v4760 + v4741)
   t99 = (v4832 ^ v4830)
  t100 = (v4836 * v4830)
  t101 = (v4847 >> 0x3c)
  t102 = (v4856 >> 0x20)
  t103 = (v4858 >> (zext<64>(extract<7:0>(v4849)) & 0x3f))
  t104 = (v4865 ^ v4843)
  t105 = (v4872 * v4830)
  t106 = (v4885 ^ v4883)
  t107 = (v4887 * v4883)
  t108 = (v4898 >> 0x3c)
  t109 = (v4907 >> 0x20)
  t110 = (v4909 >> (zext<64>(extract<7:0>(v4900)) & 0x3f))
  t111 = (v4916 ^ v4894)
  t112 = (v4923 * v4883)
  t113 = (v4879 ^ v4930)
  t114 = (v4943 ^ v4941)
  t115 = (v4947 * v4941)
  t116 = (v4958 >> 0x3c)
  t117 = (v4967 >> 0x20)
  t118 = (v4969 >> (zext<64>(extract<7:0>(v4960)) & 0x3f))
  t119 = (v4983 ^ v4934)
  t120 = (v4976 ^ v4954)
  t121 = (v4992 * v4941)
  t122 = (v4999 ^ v4930)
  t123 = (v5010 ^ v5003)
  t124 = (v5051 - v5043)
  t125 = (v5012 | v4985)
  t126 = concat(0x7fff001fee, ((v5070 == 1) ? 0x1 : 0x0))
  t127 = (v5168 ^ v5166)
  t128 = (v5183 * v5166)
  t129 = (v5194 >> 0x3c)
  t130 = (v5203 >> 0x20)
  t131 = (v5205 >> (zext<64>(extract<7:0>(v5196)) & 0x3f))
  t132 = (v5212 ^ v5190)
  t133 = (v5236 * v5166)
  t134 = (v5243 ^ v4930)
  t135 = concat(0x0, ((v5278 == 1) ? 0x1 : 0x0))
  t136 = (v5170 ^ v5291)
  t137 = (v5293 * v5291)
  t138 = (v5304 >> 0x3c)
  t139 = (v5313 >> 0x20)
  t140 = (v5315 >> (zext<64>(extract<7:0>(v5306)) & 0x3f))
  t141 = (v5322 ^ v5300)
  t142 = (v5329 * v5291)
  t143 = (v5336 ^ v4930)
  t144 = (v5340 - v4262)
  t145 = (v5379 + v5371)
  t146 = (v5043 + v5072)
  t147 = (v5397 + v5437)
  t148 = (v5484 | v4076)
  t149 = (v5139 - v5548)
  t150 = (v5588 * v5486)
  t151 = (v5596 - v5604)
  t152 = (v5636 - v5638)
  t153 = (v5640 * v5534)
  t154 = (v5648 + v5638)
  t155 = (v5662 | v4455)
  t156 = concat(extract<63:8>(v5638), 0x1)
  t157 = (v5664 | v4375)
  t158 = concat(extract<63:8>(v5682), ((v5687 == 0) ? 0x1 : 0x0))
  t159 = concat(extract<63:8>(v5682), (((v5687 == 0) ? 0x1 : 0x0) | 0x1))
  t160 = concat(extract<63:8>(v5682), ((((v5687 == 0) ? 0x1 : 0x0) | 0x1) & 0x69))
  t161 = zext<?>(v5752)
  t162 = (v5762 * v5755)
  t163 = (v5768 + v5764)
  t164 = (v5770 * v3055)
  t165 = (v5807 & v5805)
  t166 = (v5795 & v5805)
  t167 = (v5830 >> 0x23)
  t168 = zext<?>(v5841)
  t169 = zext<?>(v5857)
  t170 = zext<?>(v5881)
  t171 = (v5882 << 0x23)
  t172 = (v5915 - v5908)
  t173 = (v5917 * v5534)
  t174 = (v5925 + v5908)
  t175 = (v5952 * v5486)
  t176 = -(v5960)
  t177 = -(v5982)
  t178 = (v6031 - v5908)
  t179 = (v6033 * v5534)
  t180 = (v6041 + v5908)
  t181 = (v6068 * v5534)
  t182 = (v6115 + v6101)
  t183 = (v6133 + v6125)
  t184 = (v6178 + v4204)
  t185 = (v6229 * v4175)
  t186 = (v6215 - v6237)
  t187 = (v6249 + v6241)
  t188 = (v6271 + v6263)
  t189 = (v6285 + v6237)
  t190 = (v6317 + v6309)
  t191 = (v6319 + v5447)
  t192 = extract<63:56>(v2048)
  t193 = extract<55:48>(v2048)
  t194 = extract<47:40>(v2048)
  t195 = extract<39:32>(v2048)
  t196 = extract<31:24>(v2048)
  t197 = extract<23:16>(v2048)
  t198 = extract<15:8>(v2048)
  t199 = extract<63:56>(v2050)
  t200 = extract<55:48>(v2050)
  t201 = extract<47:40>(v2050)
  t202 = extract<39:32>(v2050)
  t203 = extract<31:24>(v2050)
  t204 = extract<23:16>(v2050)
  t205 = extract<15:8>(v2050)
  t206 = extract<63:56>(v2054)
  t207 = extract<55:48>(v2054)
  t208 = extract<47:40>(v2054)
  t209 = extract<39:32>(v2054)
  t210 = extract<31:24>(v2054)
  t211 = extract<23:16>(v2054)
  t212 = extract<15:8>(v2054)
  t213 = extract<63:56>(v2058)
  t214 = extract<55:48>(v2058)
  t215 = extract<47:40>(v2058)
  t216 = extract<39:32>(v2058)
  t217 = extract<31:24>(v2058)
  t218 = extract<23:16>(v2058)
  t219 = extract<15:8>(v2058)
  t220 = extract<63:56>(v2056)
  t221 = extract<55:48>(v2056)
  t222 = extract<47:40>(v2056)
  t223 = extract<39:32>(v2056)
  t224 = extract<31:24>(v2056)
  t225 = extract<23:16>(v2056)
  t226 = extract<15:8>(v2056)
  t227 = extract<63:56>(v2051)
  t228 = extract<55:48>(v2051)
  t229 = extract<47:40>(v2051)
  t230 = extract<39:32>(v2051)
  t231 = extract<31:24>(v2051)
  t232 = extract<23:16>(v2051)
  t233 = extract<15:8>(v2051)
  t234 = extract<63:56>(v2053)
  t235 = extract<55:48>(v2053)
  t236 = extract<47:40>(v2053)
  t237 = extract<39:32>(v2053)
  t238 = extract<31:24>(v2053)
  t239 = extract<23:16>(v2053)
  t240 = extract<15:8>(v2053)
  t241 = extract<63:56>(v2055)
  t242 = extract<55:48>(v2055)
  t243 = extract<47:40>(v2055)
  t244 = extract<39:32>(v2055)
  t245 = extract<31:24>(v2055)
  t246 = extract<23:16>(v2055)
  t247 = extract<15:8>(v2055)
  t248 = extract<63:56>(v2057)
  t249 = extract<55:48>(v2057)
  t250 = extract<47:40>(v2057)
  t251 = extract<39:32>(v2057)
  t252 = extract<31:24>(v2057)
  t253 = extract<23:16>(v2057)
  t254 = extract<15:8>(v2057)
  t255 = extract<63:56>(v2403)
  t256 = extract<55:48>(v2403)
  t257 = extract<47:40>(v2403)
  t258 = extract<39:32>(v2403)
  t259 = extract<31:24>(v2403)
  t260 = extract<23:16>(v2403)
  t261 = extract<15:8>(v2403)
  t262 = extract<63:56>(v2059)
  t263 = extract<55:48>(v2059)
  t264 = extract<47:40>(v2059)
  t265 = extract<39:32>(v2059)
  t266 = extract<31:24>(v2059)
  t267 = extract<23:16>(v2059)
  t268 = extract<15:8>(v2059)
  t269 = extract<63:56>(v2049)
  t270 = extract<55:48>(v2049)
  t271 = extract<47:40>(v2049)
  t272 = extract<39:32>(v2049)
  t273 = extract<31:24>(v2049)
  t274 = extract<23:16>(v2049)
  t275 = extract<15:8>(v2049)
  t276 = (extract<31:0>(v4132) & 0x1)
  t277 = extract<63:56>(v4175)
  t278 = extract<55:48>(v4175)
  t279 = extract<47:40>(v4175)
  t280 = extract<39:32>(v4175)
  t281 = extract<31:24>(v4174)
  t282 = extract<23:16>(v4174)
  t283 = extract<15:8>(v4174)
  t284 = extract<63:56>(v4204)
  t285 = extract<55:48>(v4204)
  t286 = extract<47:40>(v4204)
  t287 = extract<39:32>(v4204)
  t288 = extract<31:24>(v4204)
  t289 = extract<23:16>(v4204)
  t290 = extract<15:8>(v4204)
  t291 = extract<63:56>(v4375)
  t292 = extract<55:48>(v4375)
  t293 = extract<47:40>(v4375)
  t294 = extract<39:32>(v4375)
  t295 = extract<31:24>(v4375)
  t296 = extract<23:16>(v4375)
  t297 = extract<15:8>(v4375)
  t298 = extract<63:56>(v4455)
  t299 = extract<55:48>(v4455)
  t300 = extract<47:40>(v4455)
  t301 = extract<39:32>(v4455)
  t302 = extract<31:24>(v4455)
  t303 = extract<23:16>(v4455)
  t304 = extract<15:8>(v4455)
  t305 = extract<63:56>(v3809)
  t306 = extract<55:48>(v3809)
  t307 = extract<47:40>(v3809)
  t308 = extract<39:32>(v3809)
  t309 = extract<31:24>(v3809)
  t310 = extract<23:16>(v3809)
  t311 = extract<15:8>(v3809)
  t312 = extract<63:56>(v4546)
  t313 = extract<55:48>(v4546)
  t314 = extract<47:40>(v4546)
  t315 = extract<39:32>(v4546)
  t316 = extract<31:24>(v4546)
  t317 = extract<23:16>(v4546)
  t318 = extract<15:8>(v4546)
  t319 = extract<63:56>(v4702)
  t320 = extract<55:48>(v4702)
  t321 = extract<47:40>(v4702)
  t322 = extract<39:32>(v4702)
  t323 = extract<31:24>(v4702)
  t324 = extract<23:16>(v4702)
  t325 = extract<15:8>(v4702)
  t326 = extract<63:56>(v4262)
  t327 = extract<55:48>(v4262)
  t328 = extract<47:40>(v4262)
  t329 = extract<39:32>(v4262)
  t330 = extract<31:24>(v4262)
  t331 = extract<23:16>(v4262)
  t332 = extract<15:8>(v4262)
  t333 = extract<63:56>(v5087)
  t334 = extract<55:48>(v5087)
  t335 = extract<47:40>(v5087)
  t336 = extract<39:32>(v5087)
  t337 = extract<31:24>(v5087)
  t338 = extract<23:16>(v5087)
  t339 = extract<15:8>(v5087)
  t340 = extract<63:56>(v5100)
  t341 = extract<55:48>(v5100)
  t342 = extract<47:40>(v5100)
  t343 = extract<39:32>(v5100)
  t344 = extract<31:24>(v5100)
  t345 = extract<23:16>(v5100)
  t346 = extract<15:8>(v5100)
  t347 = extract<63:56>(v5113)
  t348 = extract<55:48>(v5113)
  t349 = extract<47:40>(v5113)
  t350 = extract<39:32>(v5113)
  t351 = extract<31:24>(v5113)
  t352 = extract<23:16>(v5113)
  t353 = extract<15:8>(v5113)
  t354 = extract<63:56>(v5126)
  t355 = extract<55:48>(v5126)
  t356 = extract<47:40>(v5126)
  t357 = extract<39:32>(v5126)
  t358 = extract<31:24>(v5126)
  t359 = extract<23:16>(v5126)
  t360 = extract<15:8>(v5126)
  t361 = extract<63:56>(v4945)
  t362 = extract<55:48>(v4945)
  t363 = extract<47:40>(v4945)
  t364 = extract<39:32>(v4945)
  t365 = extract<31:24>(v4945)
  t366 = extract<23:16>(v4945)
  t367 = extract<15:8>(v4945)
  t368 = (v5256 - v5263)
  t369 = extract<63:56>(v5447)
  t370 = extract<55:48>(v5447)
  t371 = extract<47:40>(v5447)
  t372 = extract<39:32>(v5447)
  t373 = extract<31:24>(v5447)
  t374 = extract<23:16>(v5447)
  t375 = extract<15:8>(v5447)
  t376 = extract<63:56>(v5455)
  t377 = extract<55:48>(v5455)
  t378 = extract<47:40>(v5455)
  t379 = extract<39:32>(v5455)
  t380 = extract<31:24>(v5455)
  t381 = extract<23:16>(v5455)
  t382 = extract<15:8>(v5455)
  t383 = extract<63:56>(v5628)
  t384 = extract<55:48>(v5628)
  t385 = extract<47:40>(v5628)
  t386 = extract<39:32>(v5628)
  t387 = extract<31:24>(v5628)
  t388 = extract<23:16>(v5628)
  t389 = extract<15:8>(v5628)
  t390 = extract<63:56>(v5660)
  t391 = extract<55:48>(v5660)
  t392 = extract<47:40>(v5660)
  t393 = extract<39:32>(v5660)
  t394 = extract<31:24>(v5660)
  t395 = extract<23:16>(v5660)
  t396 = extract<15:8>(v5660)
  t397 = extract<63:56>(v5564)
  t398 = extract<55:48>(v5564)
  t399 = extract<47:40>(v5564)
  t400 = extract<39:32>(v5564)
  t401 = extract<31:24>(v5564)
  t402 = extract<23:16>(v5564)
  t403 = extract<15:8>(v5564)
  t404 = ((((v5687 == 0) ? 0x1 : 0x0) | 0x1) & 0x69)
  t405 = zext<?>(v5751)
  t406 = extract<31:0>(v5832)
  t407 = (v5816 - v5809)
  t408 = (extract<31:0>(v5832) + zext<?>(v5851))
  t409 = (v5857 - (v5841 + zext<?>(v5875)))
  t410 = extract<63:56>(v5778)
  t411 = extract<55:48>(v5778)
  t412 = extract<47:40>(v5778)
  t413 = extract<39:32>(v5778)
  t414 = extract<31:24>(v5778)
  t415 = extract<23:16>(v5778)
  t416 = extract<15:8>(v5778)
  t417 = extract<63:56>(v5929)
  t418 = extract<55:48>(v5929)
  t419 = extract<47:40>(v5929)
  t420 = extract<39:32>(v5929)
  t421 = extract<31:24>(v5929)
  t422 = extract<23:16>(v5929)
  t423 = extract<15:8>(v5929)
  t424 = extract<63:56>(v6012)
  t425 = extract<55:48>(v6012)
  t426 = extract<47:40>(v6012)
  t427 = extract<39:32>(v6012)
  t428 = extract<31:24>(v6012)
  t429 = extract<23:16>(v6012)
  t430 = extract<15:8>(v6012)
  t431 = extract<63:56>(v6045)
  t432 = extract<55:48>(v6045)
  t433 = extract<47:40>(v6045)
  t434 = extract<39:32>(v6045)
  t435 = extract<31:24>(v6045)
  t436 = extract<23:16>(v6045)
  t437 = extract<15:8>(v6045)
  t438 = extract<63:56>(v6080)
  t439 = extract<55:48>(v6080)
  t440 = extract<47:40>(v6080)
  t441 = extract<39:32>(v6080)
  t442 = extract<31:24>(v6080)
  t443 = extract<23:16>(v6080)
  t444 = extract<15:8>(v6080)
  t445 = extract<63:56>(v6186)
  t446 = extract<55:48>(v6186)
  t447 = extract<47:40>(v6186)
  t448 = extract<39:32>(v6186)
  t449 = extract<31:24>(v6186)
  t450 = extract<23:16>(v6186)
  t451 = extract<15:8>(v6186)
  t452 = extract<7:0>(v6395)
  t453 = (0x2 * extract<7:0>(v6395))
  t454 = (0x3 * extract<7:0>(v6395))
  t455 = (0x4 * extract<7:0>(v6395))
  t456 = (0x5 * extract<7:0>(v6395))
  t457 = (0x6 * extract<7:0>(v6395))
  t458 = (0x7 * extract<7:0>(v6395))
  t459 = (0x8 * extract<7:0>(v6395))
  t460 = (0x9 * extract<7:0>(v6395))
  t461 = (0xa * extract<7:0>(v6395))
  t462 = (0xb * extract<7:0>(v6395))
  t463 = (0xc * extract<7:0>(v6395))
  t464 = (0xd * extract<7:0>(v6395))
  t465 = (0xe * extract<7:0>(v6395))
  t466 = (0xf * extract<7:0>(v6395))
  t467 = (0x10 * extract<7:0>(v6395))
  t468 = (0x11 * extract<7:0>(v6395))
  t469 = (0x12 * extract<7:0>(v6395))
  t470 = (0x13 * extract<7:0>(v6395))
  t471 = (0x14 * extract<7:0>(v6395))
  t472 = (0x15 * extract<7:0>(v6395))
  t473 = (0x16 * extract<7:0>(v6395))
  t474 = (0x17 * extract<7:0>(v6395))
  t475 = (0x18 * extract<7:0>(v6395))
  t476 = (0x19 * extract<7:0>(v6395))
  t477 = (0x1a * extract<7:0>(v6395))
  t478 = (0x1b * extract<7:0>(v6395))
  t479 = (0x1c * extract<7:0>(v6395))
  t480 = (0x1d * extract<7:0>(v6395))
  t481 = (0x1e * extract<7:0>(v6395))
  t482 = (0x1f * extract<7:0>(v6395))
  t483 = (0x20 * extract<7:0>(v6395))
  t484 = (0x21 * extract<7:0>(v6395))
  t485 = (0x22 * extract<7:0>(v6395))
  t486 = (0x23 * extract<7:0>(v6395))
  t487 = (0x24 * extract<7:0>(v6395))
  t488 = (0x25 * extract<7:0>(v6395))
  t489 = (0x26 * extract<7:0>(v6395))
  t490 = (0x27 * extract<7:0>(v6395))
  t491 = (0x28 * extract<7:0>(v6395))
  t492 = (0x29 * extract<7:0>(v6395))
  t493 = (0x2a * extract<7:0>(v6395))
  t494 = (0x2b * extract<7:0>(v6395))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1412ab057: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1421f32dd: mov rbp, rsp
    rbp = v2783;

    // 0x1421f32e7: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x1421f32ef: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x1421f331f: mov rcx, rax
    rcx = v2837;

    // 0x1421f3325: mov rdx, rcx
    rdx = v2841;

    // 0x1421f3338: imul rsi, r11
    rsi = v2861;

    // 0x1421f3363: imul rdx, r11
    rdx = v2919;

    // 0x1421f33a2: imul rcx, r11
    rcx = v2997;

    // 0x1421f33ca: mov r8, rsi
    r8 = v3040;

    // 0x1421f33d1: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1421f33f6: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x1421f340c: mov rcx, r14
    rcx = v3102;

    // 0x1421f341d: mov rax, rcx
    rax = v3137;

    // 0x1421f3423: mov rdi, rax
    rdi = v3148;

    // 0x1421f3426: add r9, rsi
    r9 = v3127;

    // 0x1421f344c: mov rax, r14
    rax = v3102;

    // 0x1421f345f: add rax, rdi
    rax = v3153;

    // 0x1421f3471: add rdi, rdi
    rdi = v3231;

    // 0x1421f347e: lea rbx, [rax + r8]
    rbx = v3246;

    // 0x1421f3482: mov r9, rbx
    r9 = v3248;

    // 0x1421f3485: sub rbx, rdi
    rbx = v3248;

    // 0x1421f3488: mov rdi, rax
    rdi = v3213;

    // 0x1421f34c5: mov rax, rdx
    rax = v3358;

    // 0x1421f34e5: imul rdx, r11
    rdx = v3396;

    // 0x1421f34fd: mov rsi, r14
    rsi = v3102;

    // 0x1421f3500: xor rsi, rax
    rsi = v3437;

    // 0x1421f3507: mov rcx, rsi
    rcx = v3448;

    // 0x1421f350e: mov rdx, rsi
    rdx = v3448;

    // 0x1421f3522: mov r8, r14
    r8 = v3102;

    // 0x1421f3525: xor r8, rdi
    r8 = v3477;

    // 0x1421f352c: mov rcx, r8
    rcx = v3488;

    // 0x1421f3533: mov r9, r8
    r9 = v3488;

    // 0x1421f3565: mov rdi, r14
    rdi = v3102;

    // 0x1421f3568: xor rdi, rsi
    rdi = v3556;

    // 0x1421f356f: mov rcx, rdi
    rcx = v3567;

    // 0x1421f3576: mov r8, rdi
    r8 = v3567;

    // 0x1421f35a1: mov r8, r14
    r8 = v3102;

    // 0x1421f35ab: xor r8, rsi
    r8 = v3623;

    // 0x1421f35b2: mov rcx, r8
    rcx = v3645;

    // 0x1421f35b9: mov r9, r8
    r9 = v3645;

    // 0x1421f35ed: mov r8, r14
    r8 = v3102;

    // 0x1421f35f0: xor r8, rdi
    r8 = v3717;

    // 0x1421f35f7: mov rcx, r8
    rcx = v3728;

    // 0x1421f35fe: mov r9, r8
    r9 = v3728;

    // 0x1421f3629: mov r10, rcx
    r10 = v3789;

    // 0x1421f3633: mov rbx, qword ptr [r12 + 0x88]
    rbx = v2058;

    // 0x1421f3645: mov rdx, rbx
    rdx = v3809;

    // 0x1421f3648: xor rdx, rdi
    rdx = t1;

    // 0x1421f364b: imul rdx, rdi
    rdx = t2;

    // 0x1421f364f: mov rcx, rdx
    rcx = v3822;

    // 0x1421f3652: shr rcx, 0x3c
    rcx = t3;

    // 0x1421f3656: mov rsi, rdx
    rsi = v3822;

    // 0x1421f3659: shr rsi, 0x20
    rsi = t4;

    // 0x1421f365d: shr rsi, cl
    rsi = t5;

    // 0x1421f3660: xor rsi, rdx
    rsi = t6;

    // 0x1421f366d: mov r9, rbx
    r9 = v3809;

    // 0x1421f3670: xor r9, r8
    r9 = t7;

    // 0x1421f3673: imul r9, r8
    r9 = t8;

    // 0x1421f3677: mov rcx, r9
    rcx = v3869;

    // 0x1421f367a: shr rcx, 0x3c
    rcx = t9;

    // 0x1421f367e: mov rdx, r9
    rdx = v3869;

    // 0x1421f3681: shr rdx, 0x20
    rdx = t10;

    // 0x1421f3685: shr rdx, cl
    rdx = t11;

    // 0x1421f3688: imul rsi, rdi
    rsi = t12;

    // 0x1421f368c: xor rdx, r9
    rdx = t13;

    // 0x1421f368f: imul rdx, r8
    rdx = t14;

    // 0x1421f3693: xor rsi, rdx
    rsi = t15;

    // 0x1421f36a0: mov r8, rbx
    r8 = v3809;

    // 0x1421f36a3: xor r8, rdi
    r8 = t16;

    // 0x1421f36a6: imul r8, rdi
    r8 = t17;

    // 0x1421f36aa: mov rcx, r8
    rcx = v3931;

    // 0x1421f36ad: shr rcx, 0x3c
    rcx = t18;

    // 0x1421f36b1: mov r9, r8
    r9 = v3931;

    // 0x1421f36b4: shr r9, 0x20
    r9 = t19;

    // 0x1421f36b8: shr r9, cl
    r9 = t20;

    // 0x1421f36c5: xor rcx, rsi
    rcx = t21;

    // 0x1421f36c8: xor r9, r8
    r9 = t22;

    // 0x1421f36cb: imul r9, rdi
    r9 = t23;

    // 0x1421f36cf: xor r9, rdx
    r9 = t24;

    // 0x1421f36dc: xor rdi, r9
    rdi = t25;

    // 0x1421f36df: or rdi, rcx
    rdi = t26;

    // 0x1421f36ec: mov r8, rbx
    r8 = v3809;

    // 0x1421f36ef: xor r8, rsi
    r8 = t27;

    // 0x1421f36f2: imul r8, rsi
    r8 = t28;

    // 0x1421f36f6: mov rcx, r8
    rcx = v4014;

    // 0x1421f36f9: shr rcx, 0x3c
    rcx = t29;

    // 0x1421f36fd: mov r9, r8
    r9 = v4014;

    // 0x1421f3700: shr r9, 0x20
    r9 = t30;

    // 0x1421f3704: shr r9, cl
    r9 = t31;

    // 0x1421f3707: xor r9, r8
    r9 = t32;

    // 0x1421f370a: imul r9, rsi
    r9 = t33;

    // 0x1421f370e: xor r9, rdx
    r9 = t34;

    // 0x1421f371b: xor rcx, r9
    rcx = t35;

    // 0x1421f3736: sub rsi, rax
    rsi = v4094;

    // 0x1421f3740: imul rsi, r8
    rsi = v4104;

    // 0x1421f3747: or rcx, rdi
    rcx = t36;

    // 0x1421f374a: sete r8b
    r8 = t37;

    // 0x1421f374e: mov r9, r8
    r9 = v4130;

    // 0x1421f375b: mov r8, rbx
    r8 = v3809;

    // 0x1421f375e: xor r8, rdi
    r8 = t38;

    // 0x1421f3761: imul r8, rdi
    r8 = t39;

    // 0x1421f3765: mov rcx, r8
    rcx = v4145;

    // 0x1421f3768: shr rcx, 0x3c
    rcx = t40;

    // 0x1421f376c: mov r10, r8
    r10 = v4145;

    // 0x1421f376f: shr r10, 0x20
    r10 = t41;

    // 0x1421f3773: shr r10, cl
    r10 = t42;

    // 0x1421f3776: and r9d, r11d
    r9 = t43;

    // 0x1421f377d: xor r10, r8
    r10 = t44;

    // 0x1421f3780: imul r10, rdi
    r10 = t45;

    // 0x1421f3784: xor r10, rdx
    r10 = t46;

    // 0x1421f378e: add rsi, rax
    rsi = v4112;

    // 0x1421f3791: mov rax, r10
    rax = v4204;

    // 0x1421f3794: sub rax, rsi
    rax = t47;

    // 0x1421f37a1: add rcx, rax
    rcx = t48;

    // 0x1421f37a4: imul rcx, r9
    rcx = t49;

    // 0x1421f37a8: add rcx, rsi
    rcx = t50;

    // 0x1421f37ab: mov r11, rcx
    r11 = v4254;

    // 0x1421f37b8: mov rsi, rbx
    rsi = v3809;

    // 0x1421f37bb: xor rsi, rdx
    rsi = t51;

    // 0x1421f37be: imul rsi, rdx
    rsi = t52;

    // 0x1421f37c2: mov rcx, rsi
    rcx = v4275;

    // 0x1421f37c5: shr rcx, 0x3c
    rcx = t53;

    // 0x1421f37c9: mov rax, rsi
    rax = v4275;

    // 0x1421f37cc: shr rax, 0x20
    rax = t54;

    // 0x1421f37d0: shr rax, cl
    rax = t55;

    // 0x1421f37dd: mov r8, rbx
    r8 = v3809;

    // 0x1421f37e0: xor r8, rdi
    r8 = t56;

    // 0x1421f37e3: imul r8, rdi
    r8 = t57;

    // 0x1421f37e7: mov rcx, r8
    rcx = v4315;

    // 0x1421f37ea: shr rcx, 0x3c
    rcx = t58;

    // 0x1421f37ee: mov r9, r8
    r9 = v4315;

    // 0x1421f37f1: shr r9, 0x20
    r9 = t59;

    // 0x1421f37f5: shr r9, cl
    r9 = t60;

    // 0x1421f37f8: xor rax, rsi
    rax = t61;

    // 0x1421f37fb: imul rax, rdx
    rax = t62;

    // 0x1421f37ff: xor r9, r8
    r9 = t63;

    // 0x1421f3802: imul r9, rdi
    r9 = t64;

    // 0x1421f3806: xor r9, rax
    r9 = t65;

    // 0x1421f3813: xor rcx, r9
    rcx = t66;

    // 0x1421f3816: mov r9, rcx
    r9 = v4375;

    // 0x1421f382a: mov rsi, rbx
    rsi = v3809;

    // 0x1421f382d: xor rsi, rdx
    rsi = t67;

    // 0x1421f3830: imul rsi, rdx
    rsi = t68;

    // 0x1421f3834: mov rcx, rsi
    rcx = v4406;

    // 0x1421f3837: shr rcx, 0x3c
    rcx = t69;

    // 0x1421f383b: mov rdi, rsi
    rdi = v4406;

    // 0x1421f383e: shr rdi, 0x20
    rdi = t70;

    // 0x1421f3842: shr rdi, cl
    rdi = t71;

    // 0x1421f3845: xor rdi, rsi
    rdi = t72;

    // 0x1421f3848: imul rdi, rdx
    rdi = t73;

    // 0x1421f384c: xor rdi, rax
    rdi = t74;

    // 0x1421f3859: xor rcx, rdi
    rcx = t75;

    // 0x1421f385c: mov r10, rcx
    r10 = v4455;

    // 0x1421f3870: mov rsi, rbx
    rsi = v3809;

    // 0x1421f387a: xor rsi, rdx
    rsi = t76;

    // 0x1421f387d: imul rsi, rdx
    rsi = t77;

    // 0x1421f3881: mov rcx, rsi
    rcx = v4497;

    // 0x1421f3884: shr rcx, 0x3c
    rcx = t78;

    // 0x1421f3888: mov rdi, rsi
    rdi = v4497;

    // 0x1421f388b: shr rdi, 0x20
    rdi = t79;

    // 0x1421f388f: shr rdi, cl
    rdi = t80;

    // 0x1421f3892: xor rdi, rsi
    rdi = t81;

    // 0x1421f3895: imul rdi, rdx
    rdi = t82;

    // 0x1421f3899: xor rdi, rax
    rdi = t83;

    // 0x1421f38a6: xor rcx, rdi
    rcx = t84;

    // 0x1421f38a9: mov rsi, rcx
    rsi = v4546;

    // 0x1421f38b3: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3040;

    // 0x1421f38b9: mov r8, r15
    r8 = v2807;

    // 0x1421f38c9: sub r13, r11
    r13 = t85;

    // 0x1421f38d7: mov rcx, r10
    rcx = v4462;

    // 0x1421f38da: or rcx, r9
    rcx = t86;

    // 0x1421f38df: or rcx, rsi
    rcx = t87;

    // 0x1421f38e2: sete dl
    rdx = t88;

    // 0x1421f38e5: mov r9, rdx
    r9 = v4629;

    // 0x1421f38f2: mov rsi, rbx
    rsi = v3809;

    // 0x1421f38f5: xor rsi, rdx
    rsi = t89;

    // 0x1421f38f8: imul rsi, rdx
    rsi = t90;

    // 0x1421f38fc: mov rcx, rsi
    rcx = v4644;

    // 0x1421f38ff: shr rcx, 0x3c
    rcx = t91;

    // 0x1421f3903: mov r10, rsi
    r10 = v4644;

    // 0x1421f3906: shr r10, 0x20
    r10 = t92;

    // 0x1421f390a: shr r10, cl
    r10 = t93;

    // 0x1421f3914: xor r10, rsi
    r10 = t94;

    // 0x1421f3917: imul r10, rdx
    r10 = t95;

    // 0x1421f391b: xor r10, rax
    r10 = t96;

    // 0x1421f3925: mov rax, r10
    rax = v4702;

    // 0x1421f392c: sub rax, r11
    rax = t97;

    // 0x1421f392f: sub rax, r13
    rax = v4733;

    // 0x1421f3940: add rcx, rax
    rcx = t98;

    // 0x1421f3947: mov r15, rcx
    r15 = v4770;

    // 0x1421f395e: mov rdi, r8
    rdi = v4570;

    // 0x1421f396d: mov r14, qword ptr [rbp - 0x30]
    r14 = v2673;

    // 0x1421f3971: mov rcx, qword ptr [r14 + 0x150]
    rcx = v2403;

    // 0x1421f3982: mov r8, rcx
    r8 = v4828;

    // 0x1421f3985: mov rsi, rcx
    rsi = v4828;

    // 0x1421f3988: xor r8, rax
    r8 = t99;

    // 0x1421f398b: imul r8, rax
    r8 = t100;

    // 0x1421f398f: mov rcx, r8
    rcx = v4843;

    // 0x1421f3992: shr rcx, 0x3c
    rcx = t101;

    // 0x1421f3996: mov rdx, r8
    rdx = v4843;

    // 0x1421f3999: shr rdx, 0x20
    rdx = t102;

    // 0x1421f399d: shr rdx, cl
    rdx = t103;

    // 0x1421f39a0: xor rdx, r8
    rdx = t104;

    // 0x1421f39a3: imul rdx, rax
    rdx = t105;

    // 0x1421f39b1: mov r9, rsi
    r9 = v4834;

    // 0x1421f39b4: xor r9, r8
    r9 = t106;

    // 0x1421f39b7: imul r9, r8
    r9 = t107;

    // 0x1421f39bb: mov rcx, r9
    rcx = v4894;

    // 0x1421f39be: shr rcx, 0x3c
    rcx = t108;

    // 0x1421f39c2: mov rax, r9
    rax = v4894;

    // 0x1421f39c5: shr rax, 0x20
    rax = t109;

    // 0x1421f39c9: shr rax, cl
    rax = t110;

    // 0x1421f39cc: xor rax, r9
    rax = t111;

    // 0x1421f39cf: imul rax, r8
    rax = t112;

    // 0x1421f39d3: xor rdx, rax
    rdx = t113;

    // 0x1421f39e0: mov r9, rsi
    r9 = v4834;

    // 0x1421f39e3: mov rbx, rsi
    rbx = v4834;

    // 0x1421f39e6: xor r9, r8
    r9 = t114;

    // 0x1421f39e9: imul r9, r8
    r9 = t115;

    // 0x1421f39ed: mov rcx, r9
    rcx = v4954;

    // 0x1421f39f0: shr rcx, 0x3c
    rcx = t116;

    // 0x1421f39f4: mov r10, r9
    r10 = v4954;

    // 0x1421f39f7: shr r10, 0x20
    r10 = t117;

    // 0x1421f39fb: shr r10, cl
    r10 = t118;

    // 0x1421f3a08: xor rcx, rdx
    rcx = t119;

    // 0x1421f3a0b: xor r10, r9
    r10 = t120;

    // 0x1421f3a0e: imul r10, r8
    r10 = t121;

    // 0x1421f3a12: xor r10, rax
    r10 = t122;

    // 0x1421f3a1f: xor r8, r10
    r8 = t123;

    // 0x1421f3a32: add rdx, r11
    rdx = v4262;

    // 0x1421f3a3f: sub r9, rdx
    r9 = t124;

    // 0x1421f3a46: or r8, rcx
    r8 = t125;

    // 0x1421f3a49: mov rcx, qword ptr [r14]
    rcx = v2710;

    // 0x1421f3a50: mov r8, qword ptr [r14 + 8]
    r8 = v2048;

    // 0x1421f3a54: mov rcx, qword ptr [r14 + 0x30]
    rcx = v2050;

    // 0x1421f3a5f: mov rcx, qword ptr [r14 + 0xe8]
    rcx = v2051;

    // 0x1421f3a6d: mov rcx, qword ptr [r14 + 0x158]
    rcx = v2059;

    // 0x1421f3a7b: mov rcx, qword ptr [r14 + 0x170]
    rcx = v2049;

    // 0x1421f3a89: mov r10, qword ptr [r14 + 0x198]
    r10 = v2729;

    // 0x1421f3a9a: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2881;

    // 0x1421f3aac: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2950;

    // 0x1421f3ab8: sete r14b
    r14 = t126;

    // 0x1421f3ac6: mov r13, rbx
    r13 = v4945;

    // 0x1421f3ac9: mov rsi, rbx
    rsi = v4945;

    // 0x1421f3ad3: xor r13, rdi
    r13 = t127;

    // 0x1421f3ad6: imul r13, rdi
    r13 = t128;

    // 0x1421f3ada: mov rcx, r13
    rcx = v5190;

    // 0x1421f3add: shr rcx, 0x3c
    rcx = t129;

    // 0x1421f3ae1: mov r12, r13
    r12 = v5190;

    // 0x1421f3ae4: shr r12, 0x20
    r12 = t130;

    // 0x1421f3ae8: shr r12, cl
    r12 = t131;

    // 0x1421f3af5: mov r15, qword ptr [rbp - 0x18]
    r15 = v3155;

    // 0x1421f3af9: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v3418;

    // 0x1421f3b04: xor r12, r13
    r12 = t132;

    // 0x1421f3b07: imul r12, rdi
    r12 = t133;

    // 0x1421f3b11: xor r12, rax
    r12 = t134;

    // 0x1421f3b24: sete r14b
    r14 = t135;

    // 0x1421f3b39: xor rsi, rbx
    rsi = t136;

    // 0x1421f3b3c: imul rsi, rbx
    rsi = t137;

    // 0x1421f3b40: mov rcx, rsi
    rcx = v5300;

    // 0x1421f3b43: shr rcx, 0x3c
    rcx = t138;

    // 0x1421f3b47: mov r12, rsi
    r12 = v5300;

    // 0x1421f3b4a: shr r12, 0x20
    r12 = t139;

    // 0x1421f3b4e: shr r12, cl
    r12 = t140;

    // 0x1421f3b51: xor r12, rsi
    r12 = t141;

    // 0x1421f3b54: imul r12, rbx
    r12 = t142;

    // 0x1421f3b58: xor r12, rax
    r12 = t143;

    // 0x1421f3b5b: sub r12, qword ptr [rbp - 0x58]
    r12 = t144;

    // 0x1421f3b5f: sub r12, qword ptr [rbp - 0x60]
    r12 = v5347;

    // 0x1421f3b63: sub r12, qword ptr [rbp - 0x68]
    r12 = v5355;

    // 0x1421f3b67: sub r12, r9
    r12 = v5363;

    // 0x1421f3b74: add rax, r12
    rax = t145;

    // 0x1421f3b77: add rdx, qword ptr [rbp - 0x40]
    rdx = t146;

    // 0x1421f3b7b: add rdx, r9
    rdx = v5389;

    // 0x1421f3b82: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4570;

    // 0x1421f3b8e: mov rdi, r11
    rdi = v5145;

    // 0x1421f3b9e: add rdx, rcx
    rdx = t147;

    // 0x1421f3ba1: add rdx, rax
    rdx = v5439;

    // 0x1421f3ba4: mov r9, rdx
    r9 = v5447;

    // 0x1421f3bab: sub r8, rdi
    r8 = v5085;

    // 0x1421f3bae: mov r15, r8
    r15 = v5468;

    // 0x1421f3bb1: mov r13, qword ptr [rbp - 0xd0]
    r13 = v3789;

    // 0x1421f3bbc: mov rax, qword ptr [rbp - 0x50]
    rax = v4175;

    // 0x1421f3bc0: or rax, qword ptr [rbp - 0x48]
    rax = t148;

    // 0x1421f3bc4: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4673;

    // 0x1421f3bc8: or rdx, qword ptr [rbp - 0x38]
    rdx = v4589;

    // 0x1421f3bcc: mov rsi, rdx
    rsi = v5495;

    // 0x1421f3bcf: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5028;

    // 0x1421f3bd3: or rsi, rcx
    rsi = v5504;

    // 0x1421f3bd6: or r13, rax
    r13 = v5486;

    // 0x1421f3bd9: or r13, rsi
    r13 = v5513;

    // 0x1421f3bdc: or rsi, r14
    rsi = v5284;

    // 0x1421f3bdf: or r13, r14
    r13 = v5520;

    // 0x1421f3be2: or r14, rcx
    r14 = v5504;

    // 0x1421f3be5: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3809;

    // 0x1421f3bec: sub r10, r12
    r10 = t149;

    // 0x1421f3bf3: mov rcx, r14
    rcx = v5541;

    // 0x1421f3bf6: add r10, r12
    r10 = v5548;

    // 0x1421f3bf9: sub r12, rdi
    r12 = v5548;

    // 0x1421f3bfc: add rdi, r15
    rdi = v5480;

    // 0x1421f3bff: sub r12, r15
    r12 = v5572;

    // 0x1421f3c02: sub r8, r15
    r8 = v5468;

    // 0x1421f3c05: imul r12, rax
    r12 = t150;

    // 0x1421f3c09: add rdi, r12
    rdi = v5604;

    // 0x1421f3c0c: sub r8, r12
    r8 = t151;

    // 0x1421f3c13: add r8, rdi
    r8 = v5608;

    // 0x1421f3c16: mov rsi, qword ptr [rbp - 0x98]
    rsi = v5087;

    // 0x1421f3c1d: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5113;

    // 0x1421f3c24: sub rsi, rdi
    rsi = t152;

    // 0x1421f3c27: imul rsi, r13
    rsi = t153;

    // 0x1421f3c2b: add rsi, rdi
    rsi = t154;

    // 0x1421f3c2e: mov r15, rsi
    r15 = v5652;

    // 0x1421f3c31: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4546;

    // 0x1421f3c38: or rsi, qword ptr [rbp - 0xc0]
    rsi = t155;

    // 0x1421f3c41: mov dil, byte ptr [rbp - 1]
    rdi = t156;

    // 0x1421f3c48: or rsi, qword ptr [rbp - 0xc8]
    rsi = t157;

    // 0x1421f3c4f: mov r14, qword ptr [rbp - 0x30]
    r14 = v2673;

    // 0x1421f3c65: setne sil
    rsi = t158;

    // 0x1421f3c69: or sil, dil
    rsi = t159;

    // 0x1421f3c6c: and sil, bl
    rsi = t160;

    // 0x1421f3c6f: movzx esi, sil
    rsi = t161;

    // 0x1421f3c73: or rsi, rcx
    rsi = v5753;

    // 0x1421f3c80: imul r8, rsi
    r8 = t162;

    // 0x1421f3c8e: add rdi, r8
    rdi = t163;

    // 0x1421f3c91: imul rdi, qword ptr [rbp - 0x100]
    rdi = t164;

    // 0x1421f3c99: mov rsi, r11
    rsi = v5145;

    // 0x1421f3c9c: mov r12, qword ptr [rbp - 0x88]
    r12 = v4945;

    // 0x1421f3ca3: or rsi, r12
    rsi = v5784;

    // 0x1421f3ca6: lea r8, [r11 + r12]
    r8 = v5784;

    // 0x1421f3caa: mov r9, r8
    r9 = v5793;

    // 0x1421f3cba: mov r10, r12
    r10 = v5784;

    // 0x1421f3cbd: and r10, rsi
    r10 = t165;

    // 0x1421f3cc0: and r9, rsi
    r9 = t166;

    // 0x1421f3cc7: mov rbx, r12
    rbx = v5784;

    // 0x1421f3cca: shr rbx, 0x23
    rbx = t167;

    // 0x1421f3cd1: or r15d, ebx
    r15 = t168;

    // 0x1421f3cd7: adc r11d, ebx
    r11 = t169;

    // 0x1421f3ce0: sbb r11d, r15d
    r11 = t170;

    // 0x1421f3cea: shl r11, 0x23
    r11 = t171;

    // 0x1421f3cee: or r11, r8
    r11 = v5901;

    // 0x1421f3cf1: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v5100;

    // 0x1421f3cf8: sub rsi, r11
    rsi = t172;

    // 0x1421f3cfb: imul rsi, r13
    rsi = t173;

    // 0x1421f3cff: add rsi, r11
    rsi = t174;

    // 0x1421f3d09: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3102;

    // 0x1421f3d10: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3358;

    // 0x1421f3d17: sub rdi, rsi
    rdi = v5950;

    // 0x1421f3d1a: imul rdi, rax
    rdi = t175;

    // 0x1421f3d2c: sub rax, rdi
    rax = t176;

    // 0x1421f3d33: add rax, rdi
    rax = v5960;

    // 0x1421f3d36: add rsi, rax
    rsi = v5982;

    // 0x1421f3d39: neg rax
    rax = t177;

    // 0x1421f3d3c: mov r9, rcx
    r9 = v5562;

    // 0x1421f3d43: add rax, rsi
    rax = v5990;

    // 0x1421f3d4d: mov rax, r12
    rax = v5784;

    // 0x1421f3d50: sub rax, r11
    rax = t178;

    // 0x1421f3d53: imul rax, r13
    rax = t179;

    // 0x1421f3d57: add rax, r11
    rax = t180;

    // 0x1421f3d61: mov rax, qword ptr [rbp - 0xa8]
    rax = v5126;

    // 0x1421f3d68: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5151;

    // 0x1421f3d6c: sub rax, rsi
    rax = v6064;

    // 0x1421f3d6f: imul rax, r13
    rax = t181;

    // 0x1421f3d73: add rax, rsi
    rax = v6076;

    // 0x1421f3d87: mov r8, qword ptr [rbp - 0x40]
    r8 = v5072;

    // 0x1421f3d93: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4702;

    // 0x1421f3d9a: add rcx, r8
    rcx = t182;

    // 0x1421f3d9d: sub rcx, rax
    rcx = v6117;

    // 0x1421f3daa: add rsi, rcx
    rsi = t183;

    // 0x1421f3dbc: add rdi, rax
    rdi = v6147;

    // 0x1421f3dbf: add rdi, rsi
    rdi = v6149;

    // 0x1421f3dd6: add rax, qword ptr [rbp - 0xe8]
    rax = t184;

    // 0x1421f3dee: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4076;

    // 0x1421f3df2: imul rax, rdi
    rax = v6205;

    // 0x1421f3e00: imul rdi, rsi
    rdi = v6213;

    // 0x1421f3e18: imul rcx, qword ptr [rbp - 0x50]
    rcx = t185;

    // 0x1421f3e1d: sub rdi, rcx
    rdi = t186;

    // 0x1421f3e2a: add rsi, rdi
    rsi = t187;

    // 0x1421f3e31: sub rdi, rsi
    rdi = v6241;

    // 0x1421f3e3e: add rdx, rdi
    rdx = t188;

    // 0x1421f3e4c: add rax, rcx
    rax = t189;

    // 0x1421f3e4f: add rax, rsi
    rax = v6293;

    // 0x1421f3e52: add rax, rdx
    rax = v6301;

    // 0x1421f3e5f: add rcx, rax
    rcx = t190;

    // 0x1421f3e62: add rcx, qword ptr [rbp - 0x18]
    rcx = t191;

    // 0x1421f3e66: mov r12, r14
    r12 = v5689;

    // 0x1421f3e70: pop rbp
    rbp = v2057;

    // 0x14049e6e2: mov rsp, r12
    rsp = v6335;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5628;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5660;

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
    rsi = v5564;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v5929;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6012;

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
    rbx = v6045;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6080;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14049e6f2: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t192;
    *(uint8_t*)0x7fff001fee4e = t193;
    *(uint8_t*)0x7fff001fee4d = t194;
    *(uint8_t*)0x7fff001fee4c = t195;
    *(uint8_t*)0x7fff001fee4b = t196;
    *(uint8_t*)0x7fff001fee4a = t197;
    *(uint8_t*)0x7fff001fee49 = t198;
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
    *(uint8_t*)0x7fff001fee77 = t199;
    *(uint8_t*)0x7fff001fee76 = t200;
    *(uint8_t*)0x7fff001fee75 = t201;
    *(uint8_t*)0x7fff001fee74 = t202;
    *(uint8_t*)0x7fff001fee73 = t203;
    *(uint8_t*)0x7fff001fee72 = t204;
    *(uint8_t*)0x7fff001fee71 = t205;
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
    *(uint8_t*)0x7fff001fee97 = t206;
    *(uint8_t*)0x7fff001fee96 = t207;
    *(uint8_t*)0x7fff001fee95 = t208;
    *(uint8_t*)0x7fff001fee94 = t209;
    *(uint8_t*)0x7fff001fee93 = t210;
    *(uint8_t*)0x7fff001fee92 = t211;
    *(uint8_t*)0x7fff001fee91 = t212;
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
    *(uint8_t*)0x7fff001feecf = t213;
    *(uint8_t*)0x7fff001feece = t214;
    *(uint8_t*)0x7fff001feecd = t215;
    *(uint8_t*)0x7fff001feecc = t216;
    *(uint8_t*)0x7fff001feecb = t217;
    *(uint8_t*)0x7fff001feeca = t218;
    *(uint8_t*)0x7fff001feec9 = t219;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t220;
    *(uint8_t*)0x7fff001fee26 = t221;
    *(uint8_t*)0x7fff001fee25 = t222;
    *(uint8_t*)0x7fff001fee24 = t223;
    *(uint8_t*)0x7fff001fee23 = t224;
    *(uint8_t*)0x7fff001fee22 = t225;
    *(uint8_t*)0x7fff001fee21 = t226;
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
    *(uint8_t*)0x7fff001fef2f = t227;
    *(uint8_t*)0x7fff001fef2e = t228;
    *(uint8_t*)0x7fff001fef2d = t229;
    *(uint8_t*)0x7fff001fef2c = t230;
    *(uint8_t*)0x7fff001fef2b = t231;
    *(uint8_t*)0x7fff001fef2a = t232;
    *(uint8_t*)0x7fff001fef29 = t233;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t234;
    *(uint8_t*)0x7fff001fef3e = t235;
    *(uint8_t*)0x7fff001fef3d = t236;
    *(uint8_t*)0x7fff001fef3c = t237;
    *(uint8_t*)0x7fff001fef3b = t238;
    *(uint8_t*)0x7fff001fef3a = t239;
    *(uint8_t*)0x7fff001fef39 = t240;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t241;
    *(uint8_t*)0x7fff001fef46 = t242;
    *(uint8_t*)0x7fff001fef45 = t243;
    *(uint8_t*)0x7fff001fef44 = t244;
    *(uint8_t*)0x7fff001fef43 = t245;
    *(uint8_t*)0x7fff001fef42 = t246;
    *(uint8_t*)0x7fff001fef41 = t247;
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
    *(uint8_t*)0x7fff001fef67 = t248;
    *(uint8_t*)0x7fff001fef66 = t249;
    *(uint8_t*)0x7fff001fef65 = t250;
    *(uint8_t*)0x7fff001fef64 = t251;
    *(uint8_t*)0x7fff001fef63 = t252;
    *(uint8_t*)0x7fff001fef62 = t253;
    *(uint8_t*)0x7fff001fef61 = t254;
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
    *(uint8_t*)0x7fff001fef97 = t255;
    *(uint8_t*)0x7fff001fef96 = t256;
    *(uint8_t*)0x7fff001fef95 = t257;
    *(uint8_t*)0x7fff001fef94 = t258;
    *(uint8_t*)0x7fff001fef93 = t259;
    *(uint8_t*)0x7fff001fef92 = t260;
    *(uint8_t*)0x7fff001fef91 = t261;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t262;
    *(uint8_t*)0x7fff001fef9e = t263;
    *(uint8_t*)0x7fff001fef9d = t264;
    *(uint8_t*)0x7fff001fef9c = t265;
    *(uint8_t*)0x7fff001fef9b = t266;
    *(uint8_t*)0x7fff001fef9a = t267;
    *(uint8_t*)0x7fff001fef99 = t268;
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
    *(uint8_t*)0x7fff001fefb7 = t269;
    *(uint8_t*)0x7fff001fefb6 = t270;
    *(uint8_t*)0x7fff001fefb5 = t271;
    *(uint8_t*)0x7fff001fefb4 = t272;
    *(uint8_t*)0x7fff001fefb3 = t273;
    *(uint8_t*)0x7fff001fefb2 = t274;
    *(uint8_t*)0x7fff001fefb1 = t275;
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

    // 0x14040ca93: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1412ab068: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1412ab076: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1412ab08b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1421f32dc: push rbp
    *(uint8_t*)0x7fff001fee37 = t248;
    *(uint8_t*)0x7fff001fee36 = t249;
    *(uint8_t*)0x7fff001fee35 = t250;
    *(uint8_t*)0x7fff001fee34 = t251;
    *(uint8_t*)0x7fff001fee33 = t252;
    *(uint8_t*)0x7fff001fee32 = t253;
    *(uint8_t*)0x7fff001fee31 = t254;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1421f3311: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4232a84ac0c8b1e2;

    // 0x1421f3342: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0xa0;
    *(uint8_t*)0x7fff001fedb6 = 0x59;
    *(uint8_t*)0x7fff001fedb5 = 0xf7;
    *(uint8_t*)0x7fff001fedb4 = 0x3b;
    *(uint8_t*)0x7fff001fedb3 = 0x9f;
    *(uint8_t*)0x7fff001fedb2 = 0x3b;
    *(uint8_t*)0x7fff001fedb1 = 0x3b;
    *(uint64_t*)0x7fff001fedb0 = v2881;

    // 0x1421f336a: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v2805;

    // 0x1421f3374: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2950;

    // 0x1421f33b0: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xf07ce7991b4cddfb;

    // 0x1421f33b3: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1421f33c3: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xf07ce7991b4cddfc;

    // 0x1421f33cd: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3040;

    // 0x1421f33d9: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v3055;

    // 0x1421f33fe: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x1421f3429: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3155;

    // 0x1421f34a0: cmp r9, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421f34a9: cmp r9, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421f34bb: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x8c;
    *(uint8_t*)0x7fff001fed3e = 0x6;
    *(uint8_t*)0x7fff001fed3d = 0x26;
    *(uint8_t*)0x7fff001fed3c = 0xd6;
    *(uint8_t*)0x7fff001fed3b = 0x46;
    *(uint8_t*)0x7fff001fed3a = 0x2b;
    *(uint8_t*)0x7fff001fed39 = 0xe5;
    *(uint64_t*)0x7fff001fed38 = v3358;

    // 0x1421f34ec: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x8c;
    *(uint8_t*)0x7fff001fed56 = 0x6;
    *(uint8_t*)0x7fff001fed55 = 0x26;
    *(uint8_t*)0x7fff001fed54 = 0xd6;
    *(uint8_t*)0x7fff001fed53 = 0x46;
    *(uint8_t*)0x7fff001fed52 = 0x2b;
    *(uint8_t*)0x7fff001fed51 = 0xe5;
    *(uint64_t*)0x7fff001fed50 = v3418;

    // 0x1421f35a4: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3102;

    // 0x1421f361c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf5f738adb24e6e4e;

    // 0x1421f362c: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3789;

    // 0x1421f3728: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4076;

    // 0x1421f3776: and r9d, r11d
    *(bytes<0>*)<sym> = t276;

    // 0x1421f3779: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t277;
    *(uint8_t*)0x7fff001fede6 = t278;
    *(uint8_t*)0x7fff001fede5 = t279;
    *(uint8_t*)0x7fff001fede4 = t280;
    *(uint8_t*)0x7fff001fede3 = t281;
    *(uint8_t*)0x7fff001fede2 = t282;
    *(uint8_t*)0x7fff001fede1 = t283;
    *(uint64_t*)0x7fff001fede0 = v4175;

    // 0x1421f3787: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t284;
    *(uint8_t*)0x7fff001fed4e = t285;
    *(uint8_t*)0x7fff001fed4d = t286;
    *(uint8_t*)0x7fff001fed4c = t287;
    *(uint8_t*)0x7fff001fed4b = t288;
    *(uint8_t*)0x7fff001fed4a = t289;
    *(uint8_t*)0x7fff001fed49 = t290;
    *(uint64_t*)0x7fff001fed48 = v4204;

    // 0x1421f3819: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t291;
    *(uint8_t*)0x7fff001fed6e = t292;
    *(uint8_t*)0x7fff001fed6d = t293;
    *(uint8_t*)0x7fff001fed6c = t294;
    *(uint8_t*)0x7fff001fed6b = t295;
    *(uint8_t*)0x7fff001fed6a = t296;
    *(uint8_t*)0x7fff001fed69 = t297;
    *(uint64_t*)0x7fff001fed68 = v4375;

    // 0x1421f385f: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t298;
    *(uint8_t*)0x7fff001fed76 = t299;
    *(uint8_t*)0x7fff001fed75 = t300;
    *(uint8_t*)0x7fff001fed74 = t301;
    *(uint8_t*)0x7fff001fed73 = t302;
    *(uint8_t*)0x7fff001fed72 = t303;
    *(uint8_t*)0x7fff001fed71 = t304;
    *(uint64_t*)0x7fff001fed70 = v4455;

    // 0x1421f3873: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t305;
    *(uint8_t*)0x7fff001fed86 = t306;
    *(uint8_t*)0x7fff001fed85 = t307;
    *(uint8_t*)0x7fff001fed84 = t308;
    *(uint8_t*)0x7fff001fed83 = t309;
    *(uint8_t*)0x7fff001fed82 = t310;
    *(uint8_t*)0x7fff001fed81 = t311;
    *(uint64_t*)0x7fff001fed80 = v3809;

    // 0x1421f38ac: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t312;
    *(uint8_t*)0x7fff001fed7e = t313;
    *(uint8_t*)0x7fff001fed7d = t314;
    *(uint8_t*)0x7fff001fed7c = t315;
    *(uint8_t*)0x7fff001fed7b = t316;
    *(uint8_t*)0x7fff001fed7a = t317;
    *(uint8_t*)0x7fff001fed79 = t318;
    *(uint64_t*)0x7fff001fed78 = v4546;

    // 0x1421f38cf: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4589;

    // 0x1421f3910: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4673;

    // 0x1421f391e: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t319;
    *(uint8_t*)0x7fff001fed5e = t320;
    *(uint8_t*)0x7fff001fed5d = t321;
    *(uint8_t*)0x7fff001fed5c = t322;
    *(uint8_t*)0x7fff001fed5b = t323;
    *(uint8_t*)0x7fff001fed5a = t324;
    *(uint8_t*)0x7fff001fed59 = t325;
    *(uint64_t*)0x7fff001fed58 = v4702;

    // 0x1421f3928: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t326;
    *(uint8_t*)0x7fff001fedde = t327;
    *(uint8_t*)0x7fff001feddd = t328;
    *(uint8_t*)0x7fff001feddc = t329;
    *(uint8_t*)0x7fff001feddb = t330;
    *(uint8_t*)0x7fff001fedda = t331;
    *(uint8_t*)0x7fff001fedd9 = t332;
    *(uint64_t*)0x7fff001fedd8 = v4262;

    // 0x1421f3932: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4602;

    // 0x1421f394a: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4770;

    // 0x1421f395b: cmp r8, rax
    *(bytes<0>*)<sym> = 0xd5f3b21288656444;

    // 0x1421f3961: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0xaf;
    *(uint8_t*)0x7fff001fedc6 = 0x8e;
    *(uint8_t*)0x7fff001fedc5 = 0xf;
    *(uint8_t*)0x7fff001fedc4 = 0xaa;
    *(uint8_t*)0x7fff001fedc3 = 0x3a;
    *(uint8_t*)0x7fff001fedc2 = 0x48;
    *(uint8_t*)0x7fff001fedc1 = 0xe;
    *(uint64_t*)0x7fff001fedc0 = v4570;

    // 0x1421f3969: mov dword ptr [rbp - 0x24], r12d
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint32_t*)0x7fff001fee0c = 0x0;

    // 0x1421f3a2a: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5028;

    // 0x1421f3a4c: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x61;
    *(uint8_t*)0x7fff001fedf6 = 0x38;
    *(uint8_t*)0x7fff001fedf5 = 0xf3;
    *(uint8_t*)0x7fff001fedf4 = 0x63;
    *(uint8_t*)0x7fff001fedf3 = 0x7e;
    *(uint8_t*)0x7fff001fedf2 = 0xe3;
    *(uint8_t*)0x7fff001fedf1 = 0x9f;
    *(uint64_t*)0x7fff001fedf0 = v5072;

    // 0x1421f3a58: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t333;
    *(uint8_t*)0x7fff001fed9e = t334;
    *(uint8_t*)0x7fff001fed9d = t335;
    *(uint8_t*)0x7fff001fed9c = t336;
    *(uint8_t*)0x7fff001fed9b = t337;
    *(uint8_t*)0x7fff001fed9a = t338;
    *(uint8_t*)0x7fff001fed99 = t339;
    *(uint64_t*)0x7fff001fed98 = v5087;

    // 0x1421f3a66: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t340;
    *(uint8_t*)0x7fff001fed96 = t341;
    *(uint8_t*)0x7fff001fed95 = t342;
    *(uint8_t*)0x7fff001fed94 = t343;
    *(uint8_t*)0x7fff001fed93 = t344;
    *(uint8_t*)0x7fff001fed92 = t345;
    *(uint8_t*)0x7fff001fed91 = t346;
    *(uint64_t*)0x7fff001fed90 = v5100;

    // 0x1421f3a74: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t347;
    *(uint8_t*)0x7fff001feda6 = t348;
    *(uint8_t*)0x7fff001feda5 = t349;
    *(uint8_t*)0x7fff001feda4 = t350;
    *(uint8_t*)0x7fff001feda3 = t351;
    *(uint8_t*)0x7fff001feda2 = t352;
    *(uint8_t*)0x7fff001feda1 = t353;
    *(uint64_t*)0x7fff001feda0 = v5113;

    // 0x1421f3a82: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t354;
    *(uint8_t*)0x7fff001fed8e = t355;
    *(uint8_t*)0x7fff001fed8d = t356;
    *(uint8_t*)0x7fff001fed8c = t357;
    *(uint8_t*)0x7fff001fed8b = t358;
    *(uint8_t*)0x7fff001fed8a = t359;
    *(uint8_t*)0x7fff001fed89 = t360;
    *(uint64_t*)0x7fff001fed88 = v5126;

    // 0x1421f3ab4: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5151;

    // 0x1421f3acc: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t361;
    *(uint8_t*)0x7fff001fedae = t362;
    *(uint8_t*)0x7fff001fedad = t363;
    *(uint8_t*)0x7fff001fedac = t364;
    *(uint8_t*)0x7fff001fedab = t365;
    *(uint8_t*)0x7fff001fedaa = t366;
    *(uint8_t*)0x7fff001feda9 = t367;
    *(uint64_t*)0x7fff001feda8 = v4945;

    // 0x1421f3b00: mov qword ptr [rcx + r15], rbx
    *(uint8_t*)0x7fff001ff00f = 0x8c;
    *(uint8_t*)0x7fff001ff00e = 0x6;
    *(uint8_t*)0x7fff001ff00d = 0x26;
    *(uint8_t*)0x7fff001ff00c = 0xd6;
    *(uint8_t*)0x7fff001ff00b = 0x46;
    *(uint8_t*)0x7fff001ff00a = 0x2b;
    *(uint8_t*)0x7fff001ff009 = 0xe5;
    *(uint64_t*)0x7fff001ff008 = v5223;

    // 0x1421f3b21: cmp r12, rcx
    *(bytes<0>*)<sym> = t368;

    // 0x1421f3ba7: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t369;
    *(uint8_t*)0x7fff001fee1e = t370;
    *(uint8_t*)0x7fff001fee1d = t371;
    *(uint8_t*)0x7fff001fee1c = t372;
    *(uint8_t*)0x7fff001fee1b = t373;
    *(uint8_t*)0x7fff001fee1a = t374;
    *(uint8_t*)0x7fff001fee19 = t375;
    *(uint64_t*)0x7fff001fee18 = v5447;

    // 0x1421f3c53: mov qword ptr [r14], r9
    *(uint8_t*)0x7fff001fee47 = t376;
    *(uint8_t*)0x7fff001fee46 = t377;
    *(uint8_t*)0x7fff001fee45 = t378;
    *(uint8_t*)0x7fff001fee44 = t379;
    *(uint8_t*)0x7fff001fee43 = t380;
    *(uint8_t*)0x7fff001fee42 = t381;
    *(uint8_t*)0x7fff001fee41 = t382;
    *(uint64_t*)0x7fff001fee40 = v5455;

    // 0x1421f3c56: mov qword ptr [r14 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t383;
    *(uint8_t*)0x7fff001fee4e = t384;
    *(uint8_t*)0x7fff001fee4d = t385;
    *(uint8_t*)0x7fff001fee4c = t386;
    *(uint8_t*)0x7fff001fee4b = t387;
    *(uint8_t*)0x7fff001fee4a = t388;
    *(uint8_t*)0x7fff001fee49 = t389;
    *(uint64_t*)0x7fff001fee48 = v5628;

    // 0x1421f3c5a: mov qword ptr [r14 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t390;
    *(uint8_t*)0x7fff001fee76 = t391;
    *(uint8_t*)0x7fff001fee75 = t392;
    *(uint8_t*)0x7fff001fee74 = t393;
    *(uint8_t*)0x7fff001fee73 = t394;
    *(uint8_t*)0x7fff001fee72 = t395;
    *(uint8_t*)0x7fff001fee71 = t396;
    *(uint64_t*)0x7fff001fee70 = v5660;

    // 0x1421f3c5e: mov qword ptr [r14 + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t397;
    *(uint8_t*)0x7fff001feece = t398;
    *(uint8_t*)0x7fff001feecd = t399;
    *(uint8_t*)0x7fff001feecc = t400;
    *(uint8_t*)0x7fff001feecb = t401;
    *(uint8_t*)0x7fff001feeca = t402;
    *(uint8_t*)0x7fff001feec9 = t403;
    *(uint64_t*)0x7fff001feec8 = v5564;

    // 0x1421f3c6f: movzx esi, sil
    *(bytes<0>*)<sym> = t404;
    *(bytes<0>*)<sym> = t405;

    // 0x1421f3cd1: or r15d, ebx
    *(bytes<0>*)<sym> = t406;

    // 0x1421f3cd4: cmp r9, r10
    *(bytes<0>*)<sym> = t407;

    // 0x1421f3cd7: adc r11d, ebx
    *(bytes<0>*)<sym> = t408;

    // 0x1421f3cdd: cmp r9, r8
    *(bytes<0>*)<sym> = v5816;

    // 0x1421f3ce0: sbb r11d, r15d
    *(bytes<0>*)<sym> = t409;

    // 0x1421f3ce3: mov qword ptr [r14 + 0xa8], rdi
    *(uint8_t*)0x7fff001feeef = t410;
    *(uint8_t*)0x7fff001feeee = t411;
    *(uint8_t*)0x7fff001feeed = t412;
    *(uint8_t*)0x7fff001feeec = t413;
    *(uint8_t*)0x7fff001feeeb = t414;
    *(uint8_t*)0x7fff001feeea = t415;
    *(uint8_t*)0x7fff001feee9 = t416;
    *(uint64_t*)0x7fff001feee8 = v5778;

    // 0x1421f3d02: mov qword ptr [r14 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t417;
    *(uint8_t*)0x7fff001fef2e = t418;
    *(uint8_t*)0x7fff001fef2d = t419;
    *(uint8_t*)0x7fff001fef2c = t420;
    *(uint8_t*)0x7fff001fef2b = t421;
    *(uint8_t*)0x7fff001fef2a = t422;
    *(uint8_t*)0x7fff001fef29 = t423;
    *(uint64_t*)0x7fff001fef28 = v5929;

    // 0x1421f3d46: mov qword ptr [r14 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t424;
    *(uint8_t*)0x7fff001fef36 = t425;
    *(uint8_t*)0x7fff001fef35 = t426;
    *(uint8_t*)0x7fff001fef34 = t427;
    *(uint8_t*)0x7fff001fef33 = t428;
    *(uint8_t*)0x7fff001fef32 = t429;
    *(uint8_t*)0x7fff001fef31 = t430;
    *(uint64_t*)0x7fff001fef30 = v6012;

    // 0x1421f3d5a: mov qword ptr [r14 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t431;
    *(uint8_t*)0x7fff001fef96 = t432;
    *(uint8_t*)0x7fff001fef95 = t433;
    *(uint8_t*)0x7fff001fef94 = t434;
    *(uint8_t*)0x7fff001fef93 = t435;
    *(uint8_t*)0x7fff001fef92 = t436;
    *(uint8_t*)0x7fff001fef91 = t437;
    *(uint64_t*)0x7fff001fef90 = v6045;

    // 0x1421f3d76: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t438;
    *(uint8_t*)0x7fff001fefb6 = t439;
    *(uint8_t*)0x7fff001fefb5 = t440;
    *(uint8_t*)0x7fff001fefb4 = t441;
    *(uint8_t*)0x7fff001fefb3 = t442;
    *(uint8_t*)0x7fff001fefb2 = t443;
    *(uint8_t*)0x7fff001fefb1 = t444;
    *(uint64_t*)0x7fff001fefb0 = v6080;

    // 0x1421f3dc2: mov qword ptr [r14 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = 0x66;
    *(uint8_t*)0x7fff001fefde = 0xc;
    *(uint8_t*)0x7fff001fefdd = 0xc7;
    *(uint8_t*)0x7fff001fefdc = 0x72;
    *(uint8_t*)0x7fff001fefdb = 0x9a;
    *(uint8_t*)0x7fff001fefda = 0xd2;
    *(uint8_t*)0x7fff001fefd9 = 0x7a;
    *(uint64_t*)0x7fff001fefd8 = v6157;

    // 0x1421f3ddd: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t445;
    *(uint8_t*)0x7fff001fefe6 = t446;
    *(uint8_t*)0x7fff001fefe5 = t447;
    *(uint8_t*)0x7fff001fefe4 = t448;
    *(uint8_t*)0x7fff001fefe3 = t449;
    *(uint8_t*)0x7fff001fefe2 = t450;
    *(uint8_t*)0x7fff001fefe1 = t451;
    *(uint64_t*)0x7fff001fefe0 = v6186;

    // 0x14049e6e5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xe6;
    *(uint64_t*)0x7fff001fee38 = 0x14049e6ea;

    // 0x14049e6f2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xe6;
    *(uint64_t*)0x7fff001feff8 = 0x14049e6f6;

    // 0x8c0626d6462be578: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t452;
    *(uint8_t*)0x8c0626d6462be578 = t452;

    // 0x8c0626d6462be57a: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t453;
    *(uint8_t*)0x8c0626d6462be578 = t453;

    // 0x8c0626d6462be57c: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t454;
    *(uint8_t*)0x8c0626d6462be578 = t454;

    // 0x8c0626d6462be57e: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t455;
    *(uint8_t*)0x8c0626d6462be578 = t455;

    // 0x8c0626d6462be580: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t456;
    *(uint8_t*)0x8c0626d6462be578 = t456;

    // 0x8c0626d6462be582: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t457;
    *(uint8_t*)0x8c0626d6462be578 = t457;

    // 0x8c0626d6462be584: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t458;
    *(uint8_t*)0x8c0626d6462be578 = t458;

    // 0x8c0626d6462be586: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t459;
    *(uint8_t*)0x8c0626d6462be578 = t459;

    // 0x8c0626d6462be588: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t460;
    *(uint8_t*)0x8c0626d6462be578 = t460;

    // 0x8c0626d6462be58a: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t461;
    *(uint8_t*)0x8c0626d6462be578 = t461;

    // 0x8c0626d6462be58c: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t462;
    *(uint8_t*)0x8c0626d6462be578 = t462;

    // 0x8c0626d6462be58e: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t463;
    *(uint8_t*)0x8c0626d6462be578 = t463;

    // 0x8c0626d6462be590: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t464;
    *(uint8_t*)0x8c0626d6462be578 = t464;

    // 0x8c0626d6462be592: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t465;
    *(uint8_t*)0x8c0626d6462be578 = t465;

    // 0x8c0626d6462be594: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t466;
    *(uint8_t*)0x8c0626d6462be578 = t466;

    // 0x8c0626d6462be596: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t467;
    *(uint8_t*)0x8c0626d6462be578 = t467;

    // 0x8c0626d6462be598: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t468;
    *(uint8_t*)0x8c0626d6462be578 = t468;

    // 0x8c0626d6462be59a: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t469;
    *(uint8_t*)0x8c0626d6462be578 = t469;

    // 0x8c0626d6462be59c: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t470;
    *(uint8_t*)0x8c0626d6462be578 = t470;

    // 0x8c0626d6462be59e: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t471;
    *(uint8_t*)0x8c0626d6462be578 = t471;

    // 0x8c0626d6462be5a0: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t472;
    *(uint8_t*)0x8c0626d6462be578 = t472;

    // 0x8c0626d6462be5a2: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t473;
    *(uint8_t*)0x8c0626d6462be578 = t473;

    // 0x8c0626d6462be5a4: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t474;
    *(uint8_t*)0x8c0626d6462be578 = t474;

    // 0x8c0626d6462be5a6: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t475;
    *(uint8_t*)0x8c0626d6462be578 = t475;

    // 0x8c0626d6462be5a8: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t476;
    *(uint8_t*)0x8c0626d6462be578 = t476;

    // 0x8c0626d6462be5aa: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t477;
    *(uint8_t*)0x8c0626d6462be578 = t477;

    // 0x8c0626d6462be5ac: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t478;
    *(uint8_t*)0x8c0626d6462be578 = t478;

    // 0x8c0626d6462be5ae: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t479;
    *(uint8_t*)0x8c0626d6462be578 = t479;

    // 0x8c0626d6462be5b0: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t480;
    *(uint8_t*)0x8c0626d6462be578 = t480;

    // 0x8c0626d6462be5b2: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t481;
    *(uint8_t*)0x8c0626d6462be578 = t481;

    // 0x8c0626d6462be5b4: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t482;
    *(uint8_t*)0x8c0626d6462be578 = t482;

    // 0x8c0626d6462be5b6: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t483;
    *(uint8_t*)0x8c0626d6462be578 = t483;

    // 0x8c0626d6462be5b8: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t484;
    *(uint8_t*)0x8c0626d6462be578 = t484;

    // 0x8c0626d6462be5ba: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t485;
    *(uint8_t*)0x8c0626d6462be578 = t485;

    // 0x8c0626d6462be5bc: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t486;
    *(uint8_t*)0x8c0626d6462be578 = t486;

    // 0x8c0626d6462be5be: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t487;
    *(uint8_t*)0x8c0626d6462be578 = t487;

    // 0x8c0626d6462be5c0: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t488;
    *(uint8_t*)0x8c0626d6462be578 = t488;

    // 0x8c0626d6462be5c2: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t489;
    *(uint8_t*)0x8c0626d6462be578 = t489;

    // 0x8c0626d6462be5c4: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t490;
    *(uint8_t*)0x8c0626d6462be578 = t490;

    // 0x8c0626d6462be5c6: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t491;
    *(uint8_t*)0x8c0626d6462be578 = t491;

    // 0x8c0626d6462be5c8: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t492;
    *(uint8_t*)0x8c0626d6462be578 = t492;

    // 0x8c0626d6462be5ca: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t493;
    *(uint8_t*)0x8c0626d6462be578 = t493;

    // 0x8c0626d6462be5cc: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t494;
    *(uint8_t*)0x8c0626d6462be578 = t494;
```
