# Devirtualized pseudocode — chain driver_14040dbf6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040dbf6` |
| seed | `0x154bb0728fcb7bcb` |
| insns_emulated | `3423` |
| expected_insns | `721` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a68` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 727 |
| raw mem_writes | 6249 |
| stmts after lifting | 1854 |
| constant-only writes before fold | 1003 |
| constant-only writes after fold  | 1003 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 429 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a6a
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
   t43 = (v4167 ^ v4145)
   t44 = (v4192 * v4134)
   t45 = (v4199 ^ v3909)
   t46 = (v4239 + v4231)
   t47 = (v4265 ^ v4263)
   t48 = (v4267 * v4263)
   t49 = (v4278 >> 0x3c)
   t50 = (v4287 >> 0x20)
   t51 = (v4289 >> (zext<64>(extract<7:0>(v4280)) & 0x3f))
   t52 = (v4305 ^ v4303)
   t53 = (v4307 * v4303)
   t54 = (v4318 >> 0x3c)
   t55 = (v4327 >> 0x20)
   t56 = (v4329 >> (zext<64>(extract<7:0>(v4320)) & 0x3f))
   t57 = (v4296 ^ v4274)
   t58 = (v4343 * v4263)
   t59 = (v4336 ^ v4314)
   t60 = (v4354 * v4303)
   t61 = (v4361 ^ v4350)
   t62 = (v4372 ^ v4365)
   t63 = (v4396 ^ v4394)
   t64 = (v4398 * v4394)
   t65 = (v4409 >> 0x3c)
   t66 = (v4418 >> 0x20)
   t67 = (v4420 >> (zext<64>(extract<7:0>(v4411)) & 0x3f))
   t68 = (v4427 ^ v4405)
   t69 = (v4434 * v4394)
   t70 = (v4441 ^ v4350)
   t71 = (v4452 ^ v4445)
   t72 = (v4476 ^ v4474)
   t73 = (v4489 * v4474)
   t74 = (v4500 >> 0x3c)
   t75 = (v4509 >> 0x20)
   t76 = (v4511 >> (zext<64>(extract<7:0>(v4502)) & 0x3f))
   t77 = (v4518 ^ v4496)
   t78 = (v4525 * v4474)
   t79 = (v4532 ^ v4350)
   t80 = (v4543 ^ v4536)
   t81 = (v4605 | v4381)
   t82 = (v4607 | v4552)
   t83 = concat(0x0, ((v4626 == 1) ? 0x1 : 0x0))
   t84 = (v4634 ^ v4632)
   t85 = (v4636 * v4632)
   t86 = (v4647 >> 0x3c)
   t87 = (v4656 >> 0x20)
   t88 = (v4658 >> (zext<64>(extract<7:0>(v4649)) & 0x3f))
   t89 = (v4665 ^ v4643)
   t90 = (v4690 * v4632)
   t91 = (v4697 ^ v4350)
   t92 = (v4759 + v4740)
   t93 = (v4831 ^ v4829)
   t94 = (v4835 * v4829)
   t95 = (v4846 >> 0x3c)
   t96 = (v4855 >> 0x20)
   t97 = (v4857 >> (zext<64>(extract<7:0>(v4848)) & 0x3f))
   t98 = (v4864 ^ v4842)
   t99 = (v4871 * v4829)
  t100 = (v4884 ^ v4882)
  t101 = (v4886 * v4882)
  t102 = (v4897 >> 0x3c)
  t103 = (v4906 >> 0x20)
  t104 = (v4908 >> (zext<64>(extract<7:0>(v4899)) & 0x3f))
  t105 = (v4915 ^ v4893)
  t106 = (v4922 * v4882)
  t107 = (v4878 ^ v4929)
  t108 = (v4942 ^ v4940)
  t109 = (v4946 * v4940)
  t110 = (v4957 >> 0x3c)
  t111 = (v4966 >> 0x20)
  t112 = (v4968 >> (zext<64>(extract<7:0>(v4959)) & 0x3f))
  t113 = (v4982 ^ v4933)
  t114 = (v4975 ^ v4953)
  t115 = (v4991 * v4940)
  t116 = (v4998 ^ v4929)
  t117 = (v5009 ^ v5002)
  t118 = (v5011 | v4984)
  t119 = concat(0x7fff001fee, ((v5069 == 1) ? 0x1 : 0x0))
  t120 = (v5167 ^ v5165)
  t121 = (v5182 * v5165)
  t122 = (v5193 >> 0x3c)
  t123 = (v5202 >> 0x20)
  t124 = (v5204 >> (zext<64>(extract<7:0>(v5195)) & 0x3f))
  t125 = (v5211 ^ v5189)
  t126 = (v5235 * v5165)
  t127 = (v5242 ^ v4929)
  t128 = concat(0x0, ((v5277 == 1) ? 0x1 : 0x0))
  t129 = (v5169 ^ v5290)
  t130 = (v5292 * v5290)
  t131 = (v5303 >> 0x3c)
  t132 = (v5312 >> 0x20)
  t133 = (v5314 >> (zext<64>(extract<7:0>(v5305)) & 0x3f))
  t134 = (v5321 ^ v5299)
  t135 = (v5328 * v5290)
  t136 = (v5335 ^ v4929)
  t137 = (v5378 + v5370)
  t138 = (v5138 - v5547)
  t139 = (v5635 - v5637)
  t140 = (v5661 | v4454)
  t141 = concat(extract<63:8>(v5637), 0x1)
  t142 = (v5663 | v4374)
  t143 = concat(extract<63:8>(v5681), ((v5686 == 0) ? 0x1 : 0x0))
  t144 = concat(extract<63:8>(v5681), (((v5686 == 0) ? 0x1 : 0x0) | 0x1))
  t145 = concat(extract<63:8>(v5681), ((((v5686 == 0) ? 0x1 : 0x0) | 0x1) & 0x63))
  t146 = zext<?>(v5751)
  t147 = (v5761 * v5754)
  t148 = (v5767 + v5763)
  t149 = (v5769 * v3055)
  t150 = (v5806 & v5804)
  t151 = (v5794 & v5804)
  t152 = (v5829 >> 0x23)
  t153 = zext<?>(v5840)
  t154 = zext<?>(v5856)
  t155 = zext<?>(v5880)
  t156 = (v5881 << 0x23)
  t157 = (v5914 - v5907)
  t158 = (v6030 - v5907)
  t159 = (v6114 + v6100)
  t160 = (v6132 + v6124)
  t161 = (v6177 + v4203)
  t162 = (v6502 * v6500)
  t163 = (v6508 >> 0x20)
  t164 = (v6517 >> 0x3c)
  t165 = (v6510 >> (zext<64>(extract<7:0>(v6519)) & 0x3f))
  t166 = (v6526 ^ v6504)
  t167 = (v6535 * v6500)
  t168 = (v6542 ^ v6496)
  t169 = (v6567 * v6546)
  t170 = -(v6569)
  t171 = (v6585 * v6546)
  t172 = (v6591 ^ v6496)
  t173 = (v6593 ^ v6587)
  t174 = (v6607 * v6546)
  t175 = (v6613 - v6609)
  t176 = extract<63:56>(v2048)
  t177 = extract<55:48>(v2048)
  t178 = extract<47:40>(v2048)
  t179 = extract<39:32>(v2048)
  t180 = extract<31:24>(v2048)
  t181 = extract<23:16>(v2048)
  t182 = extract<15:8>(v2048)
  t183 = extract<63:56>(v2050)
  t184 = extract<55:48>(v2050)
  t185 = extract<47:40>(v2050)
  t186 = extract<39:32>(v2050)
  t187 = extract<31:24>(v2050)
  t188 = extract<23:16>(v2050)
  t189 = extract<15:8>(v2050)
  t190 = extract<63:56>(v2054)
  t191 = extract<55:48>(v2054)
  t192 = extract<47:40>(v2054)
  t193 = extract<39:32>(v2054)
  t194 = extract<31:24>(v2054)
  t195 = extract<23:16>(v2054)
  t196 = extract<15:8>(v2054)
  t197 = extract<63:56>(v2058)
  t198 = extract<55:48>(v2058)
  t199 = extract<47:40>(v2058)
  t200 = extract<39:32>(v2058)
  t201 = extract<31:24>(v2058)
  t202 = extract<23:16>(v2058)
  t203 = extract<15:8>(v2058)
  t204 = extract<63:56>(v2056)
  t205 = extract<55:48>(v2056)
  t206 = extract<47:40>(v2056)
  t207 = extract<39:32>(v2056)
  t208 = extract<31:24>(v2056)
  t209 = extract<23:16>(v2056)
  t210 = extract<15:8>(v2056)
  t211 = extract<63:56>(v2051)
  t212 = extract<55:48>(v2051)
  t213 = extract<47:40>(v2051)
  t214 = extract<39:32>(v2051)
  t215 = extract<31:24>(v2051)
  t216 = extract<23:16>(v2051)
  t217 = extract<15:8>(v2051)
  t218 = extract<63:56>(v2053)
  t219 = extract<55:48>(v2053)
  t220 = extract<47:40>(v2053)
  t221 = extract<39:32>(v2053)
  t222 = extract<31:24>(v2053)
  t223 = extract<23:16>(v2053)
  t224 = extract<15:8>(v2053)
  t225 = extract<63:56>(v2055)
  t226 = extract<55:48>(v2055)
  t227 = extract<47:40>(v2055)
  t228 = extract<39:32>(v2055)
  t229 = extract<31:24>(v2055)
  t230 = extract<23:16>(v2055)
  t231 = extract<15:8>(v2055)
  t232 = extract<63:56>(v2057)
  t233 = extract<55:48>(v2057)
  t234 = extract<47:40>(v2057)
  t235 = extract<39:32>(v2057)
  t236 = extract<31:24>(v2057)
  t237 = extract<23:16>(v2057)
  t238 = extract<15:8>(v2057)
  t239 = extract<63:56>(v2403)
  t240 = extract<55:48>(v2403)
  t241 = extract<47:40>(v2403)
  t242 = extract<39:32>(v2403)
  t243 = extract<31:24>(v2403)
  t244 = extract<23:16>(v2403)
  t245 = extract<15:8>(v2403)
  t246 = extract<63:56>(v2059)
  t247 = extract<55:48>(v2059)
  t248 = extract<47:40>(v2059)
  t249 = extract<39:32>(v2059)
  t250 = extract<31:24>(v2059)
  t251 = extract<23:16>(v2059)
  t252 = extract<15:8>(v2059)
  t253 = extract<63:56>(v2049)
  t254 = extract<55:48>(v2049)
  t255 = extract<47:40>(v2049)
  t256 = extract<39:32>(v2049)
  t257 = extract<31:24>(v2049)
  t258 = extract<23:16>(v2049)
  t259 = extract<15:8>(v2049)
  t260 = extract<63:56>(v4203)
  t261 = extract<55:48>(v4203)
  t262 = extract<47:40>(v4203)
  t263 = extract<39:32>(v4203)
  t264 = extract<31:24>(v4203)
  t265 = extract<23:16>(v4203)
  t266 = extract<15:8>(v4203)
  t267 = extract<63:56>(v4374)
  t268 = extract<55:48>(v4374)
  t269 = extract<47:40>(v4374)
  t270 = extract<39:32>(v4374)
  t271 = extract<31:24>(v4374)
  t272 = extract<23:16>(v4374)
  t273 = extract<15:8>(v4374)
  t274 = extract<63:56>(v4454)
  t275 = extract<55:48>(v4454)
  t276 = extract<47:40>(v4454)
  t277 = extract<39:32>(v4454)
  t278 = extract<31:24>(v4454)
  t279 = extract<23:16>(v4454)
  t280 = extract<15:8>(v4454)
  t281 = extract<63:56>(v3809)
  t282 = extract<55:48>(v3809)
  t283 = extract<47:40>(v3809)
  t284 = extract<39:32>(v3809)
  t285 = extract<31:24>(v3809)
  t286 = extract<23:16>(v3809)
  t287 = extract<15:8>(v3809)
  t288 = extract<63:56>(v4545)
  t289 = extract<55:48>(v4545)
  t290 = extract<47:40>(v4545)
  t291 = extract<39:32>(v4545)
  t292 = extract<31:24>(v4545)
  t293 = extract<23:16>(v4545)
  t294 = extract<15:8>(v4545)
  t295 = extract<63:56>(v4701)
  t296 = extract<55:48>(v4701)
  t297 = extract<47:40>(v4701)
  t298 = extract<39:32>(v4701)
  t299 = extract<31:24>(v4701)
  t300 = extract<23:16>(v4701)
  t301 = extract<15:8>(v4701)
  t302 = extract<63:56>(v5086)
  t303 = extract<55:48>(v5086)
  t304 = extract<47:40>(v5086)
  t305 = extract<39:32>(v5086)
  t306 = extract<31:24>(v5086)
  t307 = extract<23:16>(v5086)
  t308 = extract<15:8>(v5086)
  t309 = extract<63:56>(v5099)
  t310 = extract<55:48>(v5099)
  t311 = extract<47:40>(v5099)
  t312 = extract<39:32>(v5099)
  t313 = extract<31:24>(v5099)
  t314 = extract<23:16>(v5099)
  t315 = extract<15:8>(v5099)
  t316 = extract<63:56>(v5112)
  t317 = extract<55:48>(v5112)
  t318 = extract<47:40>(v5112)
  t319 = extract<39:32>(v5112)
  t320 = extract<31:24>(v5112)
  t321 = extract<23:16>(v5112)
  t322 = extract<15:8>(v5112)
  t323 = extract<63:56>(v5125)
  t324 = extract<55:48>(v5125)
  t325 = extract<47:40>(v5125)
  t326 = extract<39:32>(v5125)
  t327 = extract<31:24>(v5125)
  t328 = extract<23:16>(v5125)
  t329 = extract<15:8>(v5125)
  t330 = extract<63:56>(v4944)
  t331 = extract<55:48>(v4944)
  t332 = extract<47:40>(v4944)
  t333 = extract<39:32>(v4944)
  t334 = extract<31:24>(v4944)
  t335 = extract<23:16>(v4944)
  t336 = extract<15:8>(v4944)
  t337 = (v5255 - v5262)
  t338 = extract<63:56>(v5659)
  t339 = extract<55:48>(v5659)
  t340 = extract<47:40>(v5659)
  t341 = extract<39:32>(v5659)
  t342 = extract<31:24>(v5659)
  t343 = extract<23:16>(v5659)
  t344 = extract<15:8>(v5659)
  t345 = extract<63:56>(v5563)
  t346 = extract<55:48>(v5563)
  t347 = extract<47:40>(v5563)
  t348 = extract<39:32>(v5563)
  t349 = extract<31:24>(v5563)
  t350 = extract<23:16>(v5563)
  t351 = extract<15:8>(v5563)
  t352 = ((((v5686 == 0) ? 0x1 : 0x0) | 0x1) & 0x63)
  t353 = zext<?>(v5750)
  t354 = extract<31:0>(v5831)
  t355 = (v5815 - v5808)
  t356 = (extract<31:0>(v5831) + zext<?>(v5850))
  t357 = (v5856 - (v5840 + zext<?>(v5874)))
  t358 = extract<63:56>(v5777)
  t359 = extract<55:48>(v5777)
  t360 = extract<47:40>(v5777)
  t361 = extract<39:32>(v5777)
  t362 = extract<31:24>(v5777)
  t363 = extract<23:16>(v5777)
  t364 = extract<15:8>(v5777)
  t365 = extract<63:56>(v5928)
  t366 = extract<55:48>(v5928)
  t367 = extract<47:40>(v5928)
  t368 = extract<39:32>(v5928)
  t369 = extract<31:24>(v5928)
  t370 = extract<23:16>(v5928)
  t371 = extract<15:8>(v5928)
  t372 = extract<63:56>(v6044)
  t373 = extract<55:48>(v6044)
  t374 = extract<47:40>(v6044)
  t375 = extract<39:32>(v6044)
  t376 = extract<31:24>(v6044)
  t377 = extract<23:16>(v6044)
  t378 = extract<15:8>(v6044)
  t379 = extract<63:56>(v6185)
  t380 = extract<55:48>(v6185)
  t381 = extract<47:40>(v6185)
  t382 = extract<39:32>(v6185)
  t383 = extract<31:24>(v6185)
  t384 = extract<23:16>(v6185)
  t385 = extract<15:8>(v6185)
  t386 = extract<63:56>(v6374)
  t387 = extract<55:48>(v6374)
  t388 = extract<47:40>(v6374)
  t389 = extract<39:32>(v6374)
  t390 = extract<31:24>(v6374)
  t391 = extract<23:16>(v6374)
  t392 = extract<15:8>(v6374)
  t393 = extract<63:56>(v6382)
  t394 = extract<55:48>(v6382)
  t395 = extract<47:40>(v6382)
  t396 = extract<39:32>(v6382)
  t397 = extract<31:24>(v6382)
  t398 = extract<23:16>(v6382)
  t399 = extract<15:8>(v6382)
  t400 = extract<63:56>(v6414)
  t401 = extract<55:48>(v6414)
  t402 = extract<47:40>(v6414)
  t403 = extract<39:32>(v6414)
  t404 = extract<31:24>(v6414)
  t405 = extract<23:16>(v6414)
  t406 = extract<15:8>(v6414)
  t407 = extract<63:56>(v6412)
  t408 = extract<55:48>(v6412)
  t409 = extract<47:40>(v6412)
  t410 = extract<39:32>(v6412)
  t411 = extract<31:24>(v6412)
  t412 = extract<23:16>(v6412)
  t413 = extract<15:8>(v6412)
  t414 = extract<7:0>(v6560)
  t415 = (0x2 * extract<7:0>(v6560))
  t416 = (0x3 * extract<7:0>(v6560))
  t417 = (0x4 * extract<7:0>(v6560))
  t418 = (0x5 * extract<7:0>(v6560))
  t419 = (0x6 * extract<7:0>(v6560))
  t420 = (0x7 * extract<7:0>(v6560))
  t421 = (0x8 * extract<7:0>(v6560))
  t422 = (0x9 * extract<7:0>(v6560))
  t423 = (0xa * extract<7:0>(v6560))
  t424 = (0xb * extract<7:0>(v6560))
  t425 = (0xc * extract<7:0>(v6560))
  t426 = (0xd * extract<7:0>(v6560))
  t427 = (0xe * extract<7:0>(v6560))
  t428 = (0xf * extract<7:0>(v6560))
  t429 = (0x10 * extract<7:0>(v6560))
  t430 = (0x11 * extract<7:0>(v6560))
  t431 = (0x12 * extract<7:0>(v6560))
  t432 = (0x13 * extract<7:0>(v6560))
  t433 = (0x14 * extract<7:0>(v6560))
  t434 = (0x15 * extract<7:0>(v6560))
  t435 = (0x16 * extract<7:0>(v6560))
  t436 = (0x17 * extract<7:0>(v6560))
  t437 = (0x18 * extract<7:0>(v6560))
  t438 = (0x19 * extract<7:0>(v6560))
  t439 = (0x1a * extract<7:0>(v6560))
  t440 = (0x1b * extract<7:0>(v6560))
  t441 = (0x1c * extract<7:0>(v6560))
  t442 = (0x1d * extract<7:0>(v6560))
  t443 = (0x1e * extract<7:0>(v6560))
  t444 = (0x1f * extract<7:0>(v6560))
  t445 = (0x20 * extract<7:0>(v6560))
  t446 = (0x21 * extract<7:0>(v6560))
  t447 = (0x22 * extract<7:0>(v6560))
  t448 = (0x23 * extract<7:0>(v6560))
  t449 = (0x24 * extract<7:0>(v6560))
  t450 = (0x25 * extract<7:0>(v6560))
  t451 = (0x26 * extract<7:0>(v6560))
  t452 = (0x27 * extract<7:0>(v6560))
  t453 = (0x28 * extract<7:0>(v6560))
  t454 = (0x29 * extract<7:0>(v6560))
  t455 = (0x2a * extract<7:0>(v6560))
  t456 = (0x2b * extract<7:0>(v6560))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14195b7e7: mov rax, qword ptr [r12]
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

    // 0x1421f333f: add r9, rsi
    r9 = v2873;

    // 0x1421f3371: add rsi, rdx
    rsi = v2931;

    // 0x1421f33ca: mov r8, rsi
    r8 = v3040;

    // 0x1421f33d1: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1421f33e3: sub rax, rcx
    rax = v3068;

    // 0x1421f33f6: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x1421f3409: add r9, rcx
    r9 = v3119;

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

    // 0x1421f34e9: add rax, rdx
    rax = v3406;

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

    // 0x1421f377d: xor r10, r8
    r10 = t43;

    // 0x1421f3780: imul r10, rdi
    r10 = t44;

    // 0x1421f3784: xor r10, rdx
    r10 = t45;

    // 0x1421f378e: add rsi, rax
    rsi = v4070;

    // 0x1421f3791: mov rax, r10
    rax = v4203;

    // 0x1421f3794: sub rax, rsi
    rax = v4229;

    // 0x1421f37a1: add rcx, rax
    rcx = t46;

    // 0x1421f37a8: add rcx, rsi
    rcx = v4221;

    // 0x1421f37ab: mov r11, rcx
    r11 = v4253;

    // 0x1421f37b8: mov rsi, rbx
    rsi = v3809;

    // 0x1421f37bb: xor rsi, rdx
    rsi = t47;

    // 0x1421f37be: imul rsi, rdx
    rsi = t48;

    // 0x1421f37c2: mov rcx, rsi
    rcx = v4274;

    // 0x1421f37c5: shr rcx, 0x3c
    rcx = t49;

    // 0x1421f37c9: mov rax, rsi
    rax = v4274;

    // 0x1421f37cc: shr rax, 0x20
    rax = t50;

    // 0x1421f37d0: shr rax, cl
    rax = t51;

    // 0x1421f37dd: mov r8, rbx
    r8 = v3809;

    // 0x1421f37e0: xor r8, rdi
    r8 = t52;

    // 0x1421f37e3: imul r8, rdi
    r8 = t53;

    // 0x1421f37e7: mov rcx, r8
    rcx = v4314;

    // 0x1421f37ea: shr rcx, 0x3c
    rcx = t54;

    // 0x1421f37ee: mov r9, r8
    r9 = v4314;

    // 0x1421f37f1: shr r9, 0x20
    r9 = t55;

    // 0x1421f37f5: shr r9, cl
    r9 = t56;

    // 0x1421f37f8: xor rax, rsi
    rax = t57;

    // 0x1421f37fb: imul rax, rdx
    rax = t58;

    // 0x1421f37ff: xor r9, r8
    r9 = t59;

    // 0x1421f3802: imul r9, rdi
    r9 = t60;

    // 0x1421f3806: xor r9, rax
    r9 = t61;

    // 0x1421f3813: xor rcx, r9
    rcx = t62;

    // 0x1421f3816: mov r9, rcx
    r9 = v4374;

    // 0x1421f382a: mov rsi, rbx
    rsi = v3809;

    // 0x1421f382d: xor rsi, rdx
    rsi = t63;

    // 0x1421f3830: imul rsi, rdx
    rsi = t64;

    // 0x1421f3834: mov rcx, rsi
    rcx = v4405;

    // 0x1421f3837: shr rcx, 0x3c
    rcx = t65;

    // 0x1421f383b: mov rdi, rsi
    rdi = v4405;

    // 0x1421f383e: shr rdi, 0x20
    rdi = t66;

    // 0x1421f3842: shr rdi, cl
    rdi = t67;

    // 0x1421f3845: xor rdi, rsi
    rdi = t68;

    // 0x1421f3848: imul rdi, rdx
    rdi = t69;

    // 0x1421f384c: xor rdi, rax
    rdi = t70;

    // 0x1421f3859: xor rcx, rdi
    rcx = t71;

    // 0x1421f385c: mov r10, rcx
    r10 = v4454;

    // 0x1421f3870: mov rsi, rbx
    rsi = v3809;

    // 0x1421f387a: xor rsi, rdx
    rsi = t72;

    // 0x1421f387d: imul rsi, rdx
    rsi = t73;

    // 0x1421f3881: mov rcx, rsi
    rcx = v4496;

    // 0x1421f3884: shr rcx, 0x3c
    rcx = t74;

    // 0x1421f3888: mov rdi, rsi
    rdi = v4496;

    // 0x1421f388b: shr rdi, 0x20
    rdi = t75;

    // 0x1421f388f: shr rdi, cl
    rdi = t76;

    // 0x1421f3892: xor rdi, rsi
    rdi = t77;

    // 0x1421f3895: imul rdi, rdx
    rdi = t78;

    // 0x1421f3899: xor rdi, rax
    rdi = t79;

    // 0x1421f38a6: xor rcx, rdi
    rcx = t80;

    // 0x1421f38a9: mov rsi, rcx
    rsi = v4545;

    // 0x1421f38b3: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3040;

    // 0x1421f38b9: mov r8, r15
    r8 = v2807;

    // 0x1421f38c9: sub r13, r11
    r13 = v4578;

    // 0x1421f38d7: mov rcx, r10
    rcx = v4461;

    // 0x1421f38da: or rcx, r9
    rcx = t81;

    // 0x1421f38df: or rcx, rsi
    rcx = t82;

    // 0x1421f38e2: sete dl
    rdx = t83;

    // 0x1421f38e5: mov r9, rdx
    r9 = v4628;

    // 0x1421f38f2: mov rsi, rbx
    rsi = v3809;

    // 0x1421f38f5: xor rsi, rdx
    rsi = t84;

    // 0x1421f38f8: imul rsi, rdx
    rsi = t85;

    // 0x1421f38fc: mov rcx, rsi
    rcx = v4643;

    // 0x1421f38ff: shr rcx, 0x3c
    rcx = t86;

    // 0x1421f3903: mov r10, rsi
    r10 = v4643;

    // 0x1421f3906: shr r10, 0x20
    r10 = t87;

    // 0x1421f390a: shr r10, cl
    r10 = t88;

    // 0x1421f3914: xor r10, rsi
    r10 = t89;

    // 0x1421f3917: imul r10, rdx
    r10 = t90;

    // 0x1421f391b: xor r10, rax
    r10 = t91;

    // 0x1421f3925: mov rax, r10
    rax = v4701;

    // 0x1421f392c: sub rax, r11
    rax = v4719;

    // 0x1421f392f: sub rax, r13
    rax = v4732;

    // 0x1421f3940: add rcx, rax
    rcx = t92;

    // 0x1421f3947: mov r15, rcx
    r15 = v4769;

    // 0x1421f395e: mov rdi, r8
    rdi = v4569;

    // 0x1421f396d: mov r14, qword ptr [rbp - 0x30]
    r14 = v2673;

    // 0x1421f3971: mov rcx, qword ptr [r14 + 0x150]
    rcx = v2403;

    // 0x1421f3982: mov r8, rcx
    r8 = v4827;

    // 0x1421f3985: mov rsi, rcx
    rsi = v4827;

    // 0x1421f3988: xor r8, rax
    r8 = t93;

    // 0x1421f398b: imul r8, rax
    r8 = t94;

    // 0x1421f398f: mov rcx, r8
    rcx = v4842;

    // 0x1421f3992: shr rcx, 0x3c
    rcx = t95;

    // 0x1421f3996: mov rdx, r8
    rdx = v4842;

    // 0x1421f3999: shr rdx, 0x20
    rdx = t96;

    // 0x1421f399d: shr rdx, cl
    rdx = t97;

    // 0x1421f39a0: xor rdx, r8
    rdx = t98;

    // 0x1421f39a3: imul rdx, rax
    rdx = t99;

    // 0x1421f39b1: mov r9, rsi
    r9 = v4833;

    // 0x1421f39b4: xor r9, r8
    r9 = t100;

    // 0x1421f39b7: imul r9, r8
    r9 = t101;

    // 0x1421f39bb: mov rcx, r9
    rcx = v4893;

    // 0x1421f39be: shr rcx, 0x3c
    rcx = t102;

    // 0x1421f39c2: mov rax, r9
    rax = v4893;

    // 0x1421f39c5: shr rax, 0x20
    rax = t103;

    // 0x1421f39c9: shr rax, cl
    rax = t104;

    // 0x1421f39cc: xor rax, r9
    rax = t105;

    // 0x1421f39cf: imul rax, r8
    rax = t106;

    // 0x1421f39d3: xor rdx, rax
    rdx = t107;

    // 0x1421f39e0: mov r9, rsi
    r9 = v4833;

    // 0x1421f39e3: mov rbx, rsi
    rbx = v4833;

    // 0x1421f39e6: xor r9, r8
    r9 = t108;

    // 0x1421f39e9: imul r9, r8
    r9 = t109;

    // 0x1421f39ed: mov rcx, r9
    rcx = v4953;

    // 0x1421f39f0: shr rcx, 0x3c
    rcx = t110;

    // 0x1421f39f4: mov r10, r9
    r10 = v4953;

    // 0x1421f39f7: shr r10, 0x20
    r10 = t111;

    // 0x1421f39fb: shr r10, cl
    r10 = t112;

    // 0x1421f3a08: xor rcx, rdx
    rcx = t113;

    // 0x1421f3a0b: xor r10, r9
    r10 = t114;

    // 0x1421f3a0e: imul r10, r8
    r10 = t115;

    // 0x1421f3a12: xor r10, rax
    r10 = t116;

    // 0x1421f3a1f: xor r8, r10
    r8 = t117;

    // 0x1421f3a32: add rdx, r11
    rdx = v4261;

    // 0x1421f3a3f: sub r9, rdx
    r9 = v5050;

    // 0x1421f3a46: or r8, rcx
    r8 = t118;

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
    r14 = t119;

    // 0x1421f3ac6: mov r13, rbx
    r13 = v4944;

    // 0x1421f3ac9: mov rsi, rbx
    rsi = v4944;

    // 0x1421f3ad3: xor r13, rdi
    r13 = t120;

    // 0x1421f3ad6: imul r13, rdi
    r13 = t121;

    // 0x1421f3ada: mov rcx, r13
    rcx = v5189;

    // 0x1421f3add: shr rcx, 0x3c
    rcx = t122;

    // 0x1421f3ae1: mov r12, r13
    r12 = v5189;

    // 0x1421f3ae4: shr r12, 0x20
    r12 = t123;

    // 0x1421f3ae8: shr r12, cl
    r12 = t124;

    // 0x1421f3af5: mov r15, qword ptr [rbp - 0x18]
    r15 = v3155;

    // 0x1421f3af9: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v3418;

    // 0x1421f3b04: xor r12, r13
    r12 = t125;

    // 0x1421f3b07: imul r12, rdi
    r12 = t126;

    // 0x1421f3b11: xor r12, rax
    r12 = t127;

    // 0x1421f3b24: sete r14b
    r14 = t128;

    // 0x1421f3b39: xor rsi, rbx
    rsi = t129;

    // 0x1421f3b3c: imul rsi, rbx
    rsi = t130;

    // 0x1421f3b40: mov rcx, rsi
    rcx = v5299;

    // 0x1421f3b43: shr rcx, 0x3c
    rcx = t131;

    // 0x1421f3b47: mov r12, rsi
    r12 = v5299;

    // 0x1421f3b4a: shr r12, 0x20
    r12 = t132;

    // 0x1421f3b4e: shr r12, cl
    r12 = t133;

    // 0x1421f3b51: xor r12, rsi
    r12 = t134;

    // 0x1421f3b54: imul r12, rbx
    r12 = t135;

    // 0x1421f3b58: xor r12, rax
    r12 = t136;

    // 0x1421f3b5b: sub r12, qword ptr [rbp - 0x58]
    r12 = v5339;

    // 0x1421f3b5f: sub r12, qword ptr [rbp - 0x60]
    r12 = v5346;

    // 0x1421f3b63: sub r12, qword ptr [rbp - 0x68]
    r12 = v5354;

    // 0x1421f3b67: sub r12, r9
    r12 = v5362;

    // 0x1421f3b74: add rax, r12
    rax = t137;

    // 0x1421f3b77: add rdx, qword ptr [rbp - 0x40]
    rdx = v5071;

    // 0x1421f3b7b: add rdx, r9
    rdx = v5388;

    // 0x1421f3b82: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4569;

    // 0x1421f3b8e: mov rdi, r11
    rdi = v5144;

    // 0x1421f3ba1: add rdx, rax
    rdx = v5438;

    // 0x1421f3ba4: mov r9, rdx
    r9 = v5446;

    // 0x1421f3bab: sub r8, rdi
    r8 = v5084;

    // 0x1421f3bae: mov r15, r8
    r15 = v5467;

    // 0x1421f3bb1: mov r13, qword ptr [rbp - 0xd0]
    r13 = v3789;

    // 0x1421f3bbc: mov rax, qword ptr [rbp - 0x50]
    rax = v4174;

    // 0x1421f3bc0: or rax, qword ptr [rbp - 0x48]
    rax = v4076;

    // 0x1421f3bc4: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4672;

    // 0x1421f3bc8: or rdx, qword ptr [rbp - 0x38]
    rdx = v4588;

    // 0x1421f3bcc: mov rsi, rdx
    rsi = v5494;

    // 0x1421f3bcf: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5027;

    // 0x1421f3bd3: or rsi, rcx
    rsi = v5503;

    // 0x1421f3bd6: or r13, rax
    r13 = v5485;

    // 0x1421f3bd9: or r13, rsi
    r13 = v5505;

    // 0x1421f3bdc: or rsi, r14
    rsi = v5283;

    // 0x1421f3bdf: or r13, r14
    r13 = v5283;

    // 0x1421f3be2: or r14, rcx
    r14 = v5503;

    // 0x1421f3be5: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3809;

    // 0x1421f3bec: sub r10, r12
    r10 = t138;

    // 0x1421f3bf3: mov rcx, r14
    rcx = v5540;

    // 0x1421f3bf6: add r10, r12
    r10 = v5547;

    // 0x1421f3bf9: sub r12, rdi
    r12 = v5547;

    // 0x1421f3bfc: add rdi, r15
    rdi = v5479;

    // 0x1421f3bff: sub r12, r15
    r12 = v5571;

    // 0x1421f3c02: sub r8, r15
    r8 = v5467;

    // 0x1421f3c09: add rdi, r12
    rdi = v5603;

    // 0x1421f3c0c: sub r8, r12
    r8 = v5595;

    // 0x1421f3c13: add r8, rdi
    r8 = v5607;

    // 0x1421f3c16: mov rsi, qword ptr [rbp - 0x98]
    rsi = v5086;

    // 0x1421f3c1d: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5112;

    // 0x1421f3c24: sub rsi, rdi
    rsi = t139;

    // 0x1421f3c2b: add rsi, rdi
    rsi = v5637;

    // 0x1421f3c2e: mov r15, rsi
    r15 = v5651;

    // 0x1421f3c31: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4545;

    // 0x1421f3c38: or rsi, qword ptr [rbp - 0xc0]
    rsi = t140;

    // 0x1421f3c41: mov dil, byte ptr [rbp - 1]
    rdi = t141;

    // 0x1421f3c48: or rsi, qword ptr [rbp - 0xc8]
    rsi = t142;

    // 0x1421f3c4f: mov r14, qword ptr [rbp - 0x30]
    r14 = v2673;

    // 0x1421f3c65: setne sil
    rsi = t143;

    // 0x1421f3c69: or sil, dil
    rsi = t144;

    // 0x1421f3c6c: and sil, bl
    rsi = t145;

    // 0x1421f3c6f: movzx esi, sil
    rsi = t146;

    // 0x1421f3c73: or rsi, rcx
    rsi = v5752;

    // 0x1421f3c80: imul r8, rsi
    r8 = t147;

    // 0x1421f3c8e: add rdi, r8
    rdi = t148;

    // 0x1421f3c91: imul rdi, qword ptr [rbp - 0x100]
    rdi = t149;

    // 0x1421f3c99: mov rsi, r11
    rsi = v5144;

    // 0x1421f3c9c: mov r12, qword ptr [rbp - 0x88]
    r12 = v4944;

    // 0x1421f3ca3: or rsi, r12
    rsi = v5783;

    // 0x1421f3ca6: lea r8, [r11 + r12]
    r8 = v5783;

    // 0x1421f3caa: mov r9, r8
    r9 = v5792;

    // 0x1421f3cba: mov r10, r12
    r10 = v5783;

    // 0x1421f3cbd: and r10, rsi
    r10 = t150;

    // 0x1421f3cc0: and r9, rsi
    r9 = t151;

    // 0x1421f3cc7: mov rbx, r12
    rbx = v5783;

    // 0x1421f3cca: shr rbx, 0x23
    rbx = t152;

    // 0x1421f3cd1: or r15d, ebx
    r15 = t153;

    // 0x1421f3cd7: adc r11d, ebx
    r11 = t154;

    // 0x1421f3ce0: sbb r11d, r15d
    r11 = t155;

    // 0x1421f3cea: shl r11, 0x23
    r11 = t156;

    // 0x1421f3cee: or r11, r8
    r11 = v5900;

    // 0x1421f3cf1: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v5099;

    // 0x1421f3cf8: sub rsi, r11
    rsi = t157;

    // 0x1421f3cff: add rsi, r11
    rsi = v5907;

    // 0x1421f3d09: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3102;

    // 0x1421f3d10: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3358;

    // 0x1421f3d17: sub rdi, rsi
    rdi = v5949;

    // 0x1421f3d2c: sub rax, rdi
    rax = v5965;

    // 0x1421f3d33: add rax, rdi
    rax = v5959;

    // 0x1421f3d36: add rsi, rax
    rsi = v5981;

    // 0x1421f3d3c: mov r9, rcx
    r9 = v5561;

    // 0x1421f3d43: add rax, rsi
    rax = v5989;

    // 0x1421f3d4d: mov rax, r12
    rax = v5783;

    // 0x1421f3d50: sub rax, r11
    rax = t158;

    // 0x1421f3d57: add rax, r11
    rax = v5907;

    // 0x1421f3d61: mov rax, qword ptr [rbp - 0xa8]
    rax = v5125;

    // 0x1421f3d68: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5150;

    // 0x1421f3d6c: sub rax, rsi
    rax = v6063;

    // 0x1421f3d73: add rax, rsi
    rax = v6065;

    // 0x1421f3d87: mov r8, qword ptr [rbp - 0x40]
    r8 = v5071;

    // 0x1421f3d93: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4701;

    // 0x1421f3d9a: add rcx, r8
    rcx = t159;

    // 0x1421f3d9d: sub rcx, rax
    rcx = v6116;

    // 0x1421f3daa: add rsi, rcx
    rsi = t160;

    // 0x1421f3dbc: add rdi, rax
    rdi = v6146;

    // 0x1421f3dbf: add rdi, rsi
    rdi = v6148;

    // 0x1421f3dd6: add rax, qword ptr [rbp - 0xe8]
    rax = t161;

    // 0x1421f3dee: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4076;

    // 0x1421f3e0e: add rcx, rdi
    rcx = v6218;

    // 0x1421f3e1d: sub rdi, rcx
    rdi = v6214;

    // 0x1421f3e2a: add rsi, rdi
    rsi = v6248;

    // 0x1421f3e31: sub rdi, rsi
    rdi = v6240;

    // 0x1421f3e3e: add rdx, rdi
    rdx = v6270;

    // 0x1421f3e45: add rax, qword ptr [rbp - 0x108]
    rax = v2805;

    // 0x1421f3e4c: add rax, rcx
    rax = v6284;

    // 0x1421f3e4f: add rax, rsi
    rax = v6292;

    // 0x1421f3e52: add rax, rdx
    rax = v6300;

    // 0x1421f3e66: mov r12, r14
    r12 = v5688;

    // 0x1421f3e70: pop rbp
    rbp = v2057;

    // 0x14040ca68: mov rsp, r12
    rsp = v6334;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5627;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5659;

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
    rsi = v5563;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v5928;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6011;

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
    rbx = v6044;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6079;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v6368;

    // 0x14014ff7b: mov rax, rcx
    rax = v6362;

    // 0x14014ff88: mov r10, rsi
    r10 = v6496;

    // 0x14014ff8b: imul r10, r8
    r10 = t162;

    // 0x14014ff8f: mov rbx, r10
    rbx = v6504;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t163;

    // 0x14014ff96: mov rcx, r10
    rcx = v6504;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t164;

    // 0x14014ff9d: shr rbx, cl
    rbx = t165;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v6418;

    // 0x14014ffa3: xor rbx, r10
    rbx = t166;

    // 0x14014ffa6: imul rbx, r8
    rbx = t167;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t168;

    // 0x14014ffb1: or rax, r9
    rax = v6392;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t169;

    // 0x14014ffc9: neg rcx
    rcx = t170;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t171;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t172;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t173;

    // 0x14014fff8: imul rdx, rbx
    rdx = t174;

    // 0x140150003: sub r9, rdx
    r9 = t175;

    // 0x140150006: mov rdx, rax
    rdx = v6560;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t176;
    *(uint8_t*)0x7fff001fee4e = t177;
    *(uint8_t*)0x7fff001fee4d = t178;
    *(uint8_t*)0x7fff001fee4c = t179;
    *(uint8_t*)0x7fff001fee4b = t180;
    *(uint8_t*)0x7fff001fee4a = t181;
    *(uint8_t*)0x7fff001fee49 = t182;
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
    *(uint8_t*)0x7fff001fee77 = t183;
    *(uint8_t*)0x7fff001fee76 = t184;
    *(uint8_t*)0x7fff001fee75 = t185;
    *(uint8_t*)0x7fff001fee74 = t186;
    *(uint8_t*)0x7fff001fee73 = t187;
    *(uint8_t*)0x7fff001fee72 = t188;
    *(uint8_t*)0x7fff001fee71 = t189;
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
    *(uint8_t*)0x7fff001fee97 = t190;
    *(uint8_t*)0x7fff001fee96 = t191;
    *(uint8_t*)0x7fff001fee95 = t192;
    *(uint8_t*)0x7fff001fee94 = t193;
    *(uint8_t*)0x7fff001fee93 = t194;
    *(uint8_t*)0x7fff001fee92 = t195;
    *(uint8_t*)0x7fff001fee91 = t196;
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
    *(uint8_t*)0x7fff001feecf = t197;
    *(uint8_t*)0x7fff001feece = t198;
    *(uint8_t*)0x7fff001feecd = t199;
    *(uint8_t*)0x7fff001feecc = t200;
    *(uint8_t*)0x7fff001feecb = t201;
    *(uint8_t*)0x7fff001feeca = t202;
    *(uint8_t*)0x7fff001feec9 = t203;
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
    *(uint8_t*)0x7fff001fee27 = t204;
    *(uint8_t*)0x7fff001fee26 = t205;
    *(uint8_t*)0x7fff001fee25 = t206;
    *(uint8_t*)0x7fff001fee24 = t207;
    *(uint8_t*)0x7fff001fee23 = t208;
    *(uint8_t*)0x7fff001fee22 = t209;
    *(uint8_t*)0x7fff001fee21 = t210;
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
    *(uint8_t*)0x7fff001fef2f = t211;
    *(uint8_t*)0x7fff001fef2e = t212;
    *(uint8_t*)0x7fff001fef2d = t213;
    *(uint8_t*)0x7fff001fef2c = t214;
    *(uint8_t*)0x7fff001fef2b = t215;
    *(uint8_t*)0x7fff001fef2a = t216;
    *(uint8_t*)0x7fff001fef29 = t217;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t218;
    *(uint8_t*)0x7fff001fef3e = t219;
    *(uint8_t*)0x7fff001fef3d = t220;
    *(uint8_t*)0x7fff001fef3c = t221;
    *(uint8_t*)0x7fff001fef3b = t222;
    *(uint8_t*)0x7fff001fef3a = t223;
    *(uint8_t*)0x7fff001fef39 = t224;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t225;
    *(uint8_t*)0x7fff001fef46 = t226;
    *(uint8_t*)0x7fff001fef45 = t227;
    *(uint8_t*)0x7fff001fef44 = t228;
    *(uint8_t*)0x7fff001fef43 = t229;
    *(uint8_t*)0x7fff001fef42 = t230;
    *(uint8_t*)0x7fff001fef41 = t231;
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
    *(uint8_t*)0x7fff001fef67 = t232;
    *(uint8_t*)0x7fff001fef66 = t233;
    *(uint8_t*)0x7fff001fef65 = t234;
    *(uint8_t*)0x7fff001fef64 = t235;
    *(uint8_t*)0x7fff001fef63 = t236;
    *(uint8_t*)0x7fff001fef62 = t237;
    *(uint8_t*)0x7fff001fef61 = t238;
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
    *(uint8_t*)0x7fff001fef97 = t239;
    *(uint8_t*)0x7fff001fef96 = t240;
    *(uint8_t*)0x7fff001fef95 = t241;
    *(uint8_t*)0x7fff001fef94 = t242;
    *(uint8_t*)0x7fff001fef93 = t243;
    *(uint8_t*)0x7fff001fef92 = t244;
    *(uint8_t*)0x7fff001fef91 = t245;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t246;
    *(uint8_t*)0x7fff001fef9e = t247;
    *(uint8_t*)0x7fff001fef9d = t248;
    *(uint8_t*)0x7fff001fef9c = t249;
    *(uint8_t*)0x7fff001fef9b = t250;
    *(uint8_t*)0x7fff001fef9a = t251;
    *(uint8_t*)0x7fff001fef99 = t252;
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
    *(uint8_t*)0x7fff001fefb7 = t253;
    *(uint8_t*)0x7fff001fefb6 = t254;
    *(uint8_t*)0x7fff001fefb5 = t255;
    *(uint8_t*)0x7fff001fefb4 = t256;
    *(uint8_t*)0x7fff001fefb3 = t257;
    *(uint8_t*)0x7fff001fefb2 = t258;
    *(uint8_t*)0x7fff001fefb1 = t259;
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

    // 0x14040dc0d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14195b7f8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14195b806: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14195b81b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1421f32dc: push rbp
    *(uint8_t*)0x7fff001fee37 = t232;
    *(uint8_t*)0x7fff001fee36 = t233;
    *(uint8_t*)0x7fff001fee35 = t234;
    *(uint8_t*)0x7fff001fee34 = t235;
    *(uint8_t*)0x7fff001fee33 = t236;
    *(uint8_t*)0x7fff001fee32 = t237;
    *(uint8_t*)0x7fff001fee31 = t238;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1421f3311: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd8e887ade534dfe8;

    // 0x1421f3342: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0xa0;
    *(uint8_t*)0x7fff001fedb6 = 0x59;
    *(uint8_t*)0x7fff001fedb5 = 0x77;
    *(uint8_t*)0x7fff001fedb4 = 0x3d;
    *(uint8_t*)0x7fff001fedb3 = 0xdf;
    *(uint8_t*)0x7fff001fedb2 = 0x4e;
    *(uint8_t*)0x7fff001fedb1 = 0x94;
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
    *(bytes<0>*)<sym> = 0x8732c6fc3fb90c01;

    // 0x1421f33b3: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1421f33c3: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x8732c6fc3fb90c02;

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
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x14;
    *(uint8_t*)0x7fff001fed51 = 0xff;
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

    // 0x1421f3779: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4174;

    // 0x1421f3787: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t260;
    *(uint8_t*)0x7fff001fed4e = t261;
    *(uint8_t*)0x7fff001fed4d = t262;
    *(uint8_t*)0x7fff001fed4c = t263;
    *(uint8_t*)0x7fff001fed4b = t264;
    *(uint8_t*)0x7fff001fed4a = t265;
    *(uint8_t*)0x7fff001fed49 = t266;
    *(uint64_t*)0x7fff001fed48 = v4203;

    // 0x1421f3819: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t267;
    *(uint8_t*)0x7fff001fed6e = t268;
    *(uint8_t*)0x7fff001fed6d = t269;
    *(uint8_t*)0x7fff001fed6c = t270;
    *(uint8_t*)0x7fff001fed6b = t271;
    *(uint8_t*)0x7fff001fed6a = t272;
    *(uint8_t*)0x7fff001fed69 = t273;
    *(uint64_t*)0x7fff001fed68 = v4374;

    // 0x1421f385f: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t274;
    *(uint8_t*)0x7fff001fed76 = t275;
    *(uint8_t*)0x7fff001fed75 = t276;
    *(uint8_t*)0x7fff001fed74 = t277;
    *(uint8_t*)0x7fff001fed73 = t278;
    *(uint8_t*)0x7fff001fed72 = t279;
    *(uint8_t*)0x7fff001fed71 = t280;
    *(uint64_t*)0x7fff001fed70 = v4454;

    // 0x1421f3873: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t281;
    *(uint8_t*)0x7fff001fed86 = t282;
    *(uint8_t*)0x7fff001fed85 = t283;
    *(uint8_t*)0x7fff001fed84 = t284;
    *(uint8_t*)0x7fff001fed83 = t285;
    *(uint8_t*)0x7fff001fed82 = t286;
    *(uint8_t*)0x7fff001fed81 = t287;
    *(uint64_t*)0x7fff001fed80 = v3809;

    // 0x1421f38ac: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t288;
    *(uint8_t*)0x7fff001fed7e = t289;
    *(uint8_t*)0x7fff001fed7d = t290;
    *(uint8_t*)0x7fff001fed7c = t291;
    *(uint8_t*)0x7fff001fed7b = t292;
    *(uint8_t*)0x7fff001fed7a = t293;
    *(uint8_t*)0x7fff001fed79 = t294;
    *(uint64_t*)0x7fff001fed78 = v4545;

    // 0x1421f38cf: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4588;

    // 0x1421f3910: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4672;

    // 0x1421f391e: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t295;
    *(uint8_t*)0x7fff001fed5e = t296;
    *(uint8_t*)0x7fff001fed5d = t297;
    *(uint8_t*)0x7fff001fed5c = t298;
    *(uint8_t*)0x7fff001fed5b = t299;
    *(uint8_t*)0x7fff001fed5a = t300;
    *(uint8_t*)0x7fff001fed59 = t301;
    *(uint64_t*)0x7fff001fed58 = v4701;

    // 0x1421f3928: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4261;

    // 0x1421f3932: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4601;

    // 0x1421f394a: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4769;

    // 0x1421f395b: cmp r8, rax
    *(bytes<0>*)<sym> = 0x6ca99175acd1924a;

    // 0x1421f3961: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x46;
    *(uint8_t*)0x7fff001fedc6 = 0x43;
    *(uint8_t*)0x7fff001fedc5 = 0xef;
    *(uint8_t*)0x7fff001fedc4 = 0xd;
    *(uint8_t*)0x7fff001fedc3 = 0x5e;
    *(uint8_t*)0x7fff001fedc2 = 0xb4;
    *(uint8_t*)0x7fff001fedc1 = 0x3c;
    *(uint64_t*)0x7fff001fedc0 = v4569;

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
    *(uint64_t*)0x7fff001fedb8 = v5027;

    // 0x1421f3a4c: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x61;
    *(uint8_t*)0x7fff001fedf6 = 0x38;
    *(uint8_t*)0x7fff001fedf5 = 0xf3;
    *(uint8_t*)0x7fff001fedf4 = 0x63;
    *(uint8_t*)0x7fff001fedf3 = 0x7e;
    *(uint8_t*)0x7fff001fedf2 = 0xe3;
    *(uint8_t*)0x7fff001fedf1 = 0x9f;
    *(uint64_t*)0x7fff001fedf0 = v5071;

    // 0x1421f3a58: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t302;
    *(uint8_t*)0x7fff001fed9e = t303;
    *(uint8_t*)0x7fff001fed9d = t304;
    *(uint8_t*)0x7fff001fed9c = t305;
    *(uint8_t*)0x7fff001fed9b = t306;
    *(uint8_t*)0x7fff001fed9a = t307;
    *(uint8_t*)0x7fff001fed99 = t308;
    *(uint64_t*)0x7fff001fed98 = v5086;

    // 0x1421f3a66: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t309;
    *(uint8_t*)0x7fff001fed96 = t310;
    *(uint8_t*)0x7fff001fed95 = t311;
    *(uint8_t*)0x7fff001fed94 = t312;
    *(uint8_t*)0x7fff001fed93 = t313;
    *(uint8_t*)0x7fff001fed92 = t314;
    *(uint8_t*)0x7fff001fed91 = t315;
    *(uint64_t*)0x7fff001fed90 = v5099;

    // 0x1421f3a74: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t316;
    *(uint8_t*)0x7fff001feda6 = t317;
    *(uint8_t*)0x7fff001feda5 = t318;
    *(uint8_t*)0x7fff001feda4 = t319;
    *(uint8_t*)0x7fff001feda3 = t320;
    *(uint8_t*)0x7fff001feda2 = t321;
    *(uint8_t*)0x7fff001feda1 = t322;
    *(uint64_t*)0x7fff001feda0 = v5112;

    // 0x1421f3a82: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t323;
    *(uint8_t*)0x7fff001fed8e = t324;
    *(uint8_t*)0x7fff001fed8d = t325;
    *(uint8_t*)0x7fff001fed8c = t326;
    *(uint8_t*)0x7fff001fed8b = t327;
    *(uint8_t*)0x7fff001fed8a = t328;
    *(uint8_t*)0x7fff001fed89 = t329;
    *(uint64_t*)0x7fff001fed88 = v5125;

    // 0x1421f3ab4: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5150;

    // 0x1421f3acc: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t330;
    *(uint8_t*)0x7fff001fedae = t331;
    *(uint8_t*)0x7fff001fedad = t332;
    *(uint8_t*)0x7fff001fedac = t333;
    *(uint8_t*)0x7fff001fedab = t334;
    *(uint8_t*)0x7fff001fedaa = t335;
    *(uint8_t*)0x7fff001feda9 = t336;
    *(uint64_t*)0x7fff001feda8 = v4944;

    // 0x1421f3b00: mov qword ptr [rcx + r15], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5222;

    // 0x1421f3b21: cmp r12, rcx
    *(bytes<0>*)<sym> = t337;

    // 0x1421f3ba7: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x73;
    *(uint8_t*)0x7fff001fee1e = 0xb7;
    *(uint8_t*)0x7fff001fee1d = 0xce;
    *(uint8_t*)0x7fff001fee1c = 0x53;
    *(uint8_t*)0x7fff001fee1b = 0x6f;
    *(uint8_t*)0x7fff001fee1a = 0x44;
    *(uint8_t*)0x7fff001fee19 = 0x45;
    *(uint64_t*)0x7fff001fee18 = v5446;

    // 0x1421f3c53: mov qword ptr [r14], r9
    *(uint8_t*)0x7fff001fee47 = 0x73;
    *(uint8_t*)0x7fff001fee46 = 0xb7;
    *(uint8_t*)0x7fff001fee45 = 0xce;
    *(uint8_t*)0x7fff001fee44 = 0x53;
    *(uint8_t*)0x7fff001fee43 = 0x6f;
    *(uint8_t*)0x7fff001fee42 = 0x44;
    *(uint8_t*)0x7fff001fee41 = 0x45;
    *(uint64_t*)0x7fff001fee40 = v5454;

    // 0x1421f3c56: mov qword ptr [r14 + 8], r8
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v5627;

    // 0x1421f3c5a: mov qword ptr [r14 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t338;
    *(uint8_t*)0x7fff001fee76 = t339;
    *(uint8_t*)0x7fff001fee75 = t340;
    *(uint8_t*)0x7fff001fee74 = t341;
    *(uint8_t*)0x7fff001fee73 = t342;
    *(uint8_t*)0x7fff001fee72 = t343;
    *(uint8_t*)0x7fff001fee71 = t344;
    *(uint64_t*)0x7fff001fee70 = v5659;

    // 0x1421f3c5e: mov qword ptr [r14 + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t345;
    *(uint8_t*)0x7fff001feece = t346;
    *(uint8_t*)0x7fff001feecd = t347;
    *(uint8_t*)0x7fff001feecc = t348;
    *(uint8_t*)0x7fff001feecb = t349;
    *(uint8_t*)0x7fff001feeca = t350;
    *(uint8_t*)0x7fff001feec9 = t351;
    *(uint64_t*)0x7fff001feec8 = v5563;

    // 0x1421f3c6f: movzx esi, sil
    *(bytes<0>*)<sym> = t352;
    *(bytes<0>*)<sym> = t353;

    // 0x1421f3cd1: or r15d, ebx
    *(bytes<0>*)<sym> = t354;

    // 0x1421f3cd4: cmp r9, r10
    *(bytes<0>*)<sym> = t355;

    // 0x1421f3cd7: adc r11d, ebx
    *(bytes<0>*)<sym> = t356;

    // 0x1421f3cdd: cmp r9, r8
    *(bytes<0>*)<sym> = v5815;

    // 0x1421f3ce0: sbb r11d, r15d
    *(bytes<0>*)<sym> = t357;

    // 0x1421f3ce3: mov qword ptr [r14 + 0xa8], rdi
    *(uint8_t*)0x7fff001feeef = t358;
    *(uint8_t*)0x7fff001feeee = t359;
    *(uint8_t*)0x7fff001feeed = t360;
    *(uint8_t*)0x7fff001feeec = t361;
    *(uint8_t*)0x7fff001feeeb = t362;
    *(uint8_t*)0x7fff001feeea = t363;
    *(uint8_t*)0x7fff001feee9 = t364;
    *(uint64_t*)0x7fff001feee8 = v5777;

    // 0x1421f3d02: mov qword ptr [r14 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t365;
    *(uint8_t*)0x7fff001fef2e = t366;
    *(uint8_t*)0x7fff001fef2d = t367;
    *(uint8_t*)0x7fff001fef2c = t368;
    *(uint8_t*)0x7fff001fef2b = t369;
    *(uint8_t*)0x7fff001fef2a = t370;
    *(uint8_t*)0x7fff001fef29 = t371;
    *(uint64_t*)0x7fff001fef28 = v5928;

    // 0x1421f3d46: mov qword ptr [r14 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6011;

    // 0x1421f3d5a: mov qword ptr [r14 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t372;
    *(uint8_t*)0x7fff001fef96 = t373;
    *(uint8_t*)0x7fff001fef95 = t374;
    *(uint8_t*)0x7fff001fef94 = t375;
    *(uint8_t*)0x7fff001fef93 = t376;
    *(uint8_t*)0x7fff001fef92 = t377;
    *(uint8_t*)0x7fff001fef91 = t378;
    *(uint64_t*)0x7fff001fef90 = v6044;

    // 0x1421f3d76: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6079;

    // 0x1421f3dc2: mov qword ptr [r14 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v6156;

    // 0x1421f3ddd: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t379;
    *(uint8_t*)0x7fff001fefe6 = t380;
    *(uint8_t*)0x7fff001fefe5 = t381;
    *(uint8_t*)0x7fff001fefe4 = t382;
    *(uint8_t*)0x7fff001fefe3 = t383;
    *(uint8_t*)0x7fff001fefe2 = t384;
    *(uint8_t*)0x7fff001fefe1 = t385;
    *(uint64_t*)0x7fff001fefe0 = v6185;

    // 0x14040ca6b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xca;
    *(uint64_t*)0x7fff001fee38 = 0x14040ca70;

    // 0x14040ca78: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xca;
    *(uint64_t*)0x7fff001feff8 = 0x14040ca7c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t386;
    *(uint8_t*)0x7fff001feff6 = t387;
    *(uint8_t*)0x7fff001feff5 = t388;
    *(uint8_t*)0x7fff001feff4 = t389;
    *(uint8_t*)0x7fff001feff3 = t390;
    *(uint8_t*)0x7fff001feff2 = t391;
    *(uint8_t*)0x7fff001feff1 = t392;
    *(uint64_t*)0x7fff001feff0 = v6374;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t393;
    *(uint8_t*)0x7fff001fefee = t394;
    *(uint8_t*)0x7fff001fefed = t395;
    *(uint8_t*)0x7fff001fefec = t396;
    *(uint8_t*)0x7fff001fefeb = t397;
    *(uint8_t*)0x7fff001fefea = t398;
    *(uint8_t*)0x7fff001fefe9 = t399;
    *(uint64_t*)0x7fff001fefe8 = v6382;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t400;
    *(uint8_t*)0x7fff001fefe6 = t401;
    *(uint8_t*)0x7fff001fefe5 = t402;
    *(uint8_t*)0x7fff001fefe4 = t403;
    *(uint8_t*)0x7fff001fefe3 = t404;
    *(uint8_t*)0x7fff001fefe2 = t405;
    *(uint8_t*)0x7fff001fefe1 = t406;
    *(uint64_t*)0x7fff001fefe0 = v6414;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t407;
    *(uint8_t*)0x7fff001fefde = t408;
    *(uint8_t*)0x7fff001fefdd = t409;
    *(uint8_t*)0x7fff001fefdc = t410;
    *(uint8_t*)0x7fff001fefdb = t411;
    *(uint8_t*)0x7fff001fefda = t412;
    *(uint8_t*)0x7fff001fefd9 = t413;
    *(uint64_t*)0x7fff001fefd8 = v6412;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;
```
