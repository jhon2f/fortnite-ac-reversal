# Devirtualized pseudocode — chain driver_140415858

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140415858` |
| seed | `0xd0973e1cb349eea6` |
| insns_emulated | `4000` |
| expected_insns | `5329` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1413d07b1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3678 |
| raw mem_writes | 2151 |
| stmts after lifting | 5829 |
| constant-only writes before fold | 4292 |
| constant-only writes after fold  | 4292 |
| byte-stores coalesced | 228 |
| stmts killed by DCE | 2995 |
| CSE duplicate RHS avoided | 12 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0xbfeffeffdff3f3ff
   rcx = 0xafedfeffd4f3f3fd
   rdx = 0x488bbb2cb73234b3
   r12 = 0xd03ccef431c7e21f
   r13 = 0xebe7e2b16f0cf77c
   rsp = 0x7fff001fea30
   rip = 0x1413d07b4
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2054), 0x0)
    t2 = zext<?>(v3174)
    t3 = concat(extract<63:8>(v3175), 0x1)
    t4 = (v3774 ^ v3772)
    t5 = (v3778 * v3772)
    t6 = (v3789 >> 0x3c)
    t7 = (v3798 >> 0x20)
    t8 = (v3800 >> (zext<64>(extract<7:0>(v3791)) & 0x3f))
    t9 = (v3807 ^ v3785)
   t10 = (v3818 * v3772)
   t11 = (v3831 ^ v3829)
   t12 = (v3833 * v3829)
   t13 = (v3844 >> 0x3c)
   t14 = (v3853 >> 0x20)
   t15 = (v3855 >> (zext<64>(extract<7:0>(v3846)) & 0x3f))
   t16 = (v3862 ^ v3840)
   t17 = (v3878 ^ v3876)
   t18 = (v3880 * v3876)
   t19 = (v3891 >> 0x3c)
   t20 = (v3900 >> 0x20)
   t21 = (v3902 >> (zext<64>(extract<7:0>(v3893)) & 0x3f))
   t22 = (v3869 * v3829)
   t23 = (v3909 ^ v3887)
   t24 = (v3920 * v3876)
   t25 = (v3933 ^ v3931)
   t26 = (v3935 * v3931)
   t27 = (v3946 >> 0x3c)
   t28 = (v3955 >> 0x20)
   t29 = (v3957 >> (zext<64>(extract<7:0>(v3948)) & 0x3f))
   t30 = (v3964 ^ v3942)
   t31 = (v3971 * v3931)
   t32 = (v3825 ^ v3916)
   t33 = (v3927 ^ v3916)
   t34 = (v3978 ^ v3916)
   t35 = (v4021 ^ v4014)
   t36 = concat(0x0, ((v4035 == 1) ? 0x1 : 0x0))
   t37 = (v4046 ^ v4007)
   t38 = concat(0x0, ((v4060 == 1) ? 0x1 : 0x0))
   t39 = (v4075 ^ v4000)
   t40 = (v4132 ^ v4117)
   t41 = (v4134 * v4117)
   t42 = (v4145 >> 0x3c)
   t43 = (v4154 >> 0x20)
   t44 = (v4156 >> (zext<64>(extract<7:0>(v4147)) & 0x3f))
   t45 = (v4163 ^ v4141)
   t46 = (v4170 * v4117)
   t47 = (v4183 ^ v4181)
   t48 = (v4185 * v4181)
   t49 = (v4196 >> 0x3c)
   t50 = (v4205 >> 0x20)
   t51 = (v4207 >> (zext<64>(extract<7:0>(v4198)) & 0x3f))
   t52 = (v4214 ^ v4192)
   t53 = (v4221 * v4181)
   t54 = (v4177 ^ v4228)
   t55 = concat(0x0, ((v4265 == 1) ? 0x1 : 0x0))
   t56 = (v4282 ^ v4280)
   t57 = (v4295 * v4280)
   t58 = (v4306 >> 0x3c)
   t59 = (v4315 >> 0x20)
   t60 = (v4317 >> (zext<64>(extract<7:0>(v4308)) & 0x3f))
   t61 = (v4324 ^ v4302)
   t62 = (v4331 * v4280)
   t63 = (v4338 ^ v4228)
   t64 = concat(0x0, ((v4375 == 1) ? 0x1 : 0x0))
   t65 = (v4130 ^ v4386)
   t66 = (v4388 * v4386)
   t67 = (v4399 >> 0x3c)
   t68 = (v4408 >> 0x20)
   t69 = (v4410 >> (zext<64>(extract<7:0>(v4401)) & 0x3f))
   t70 = (v4417 ^ v4395)
   t71 = (v4424 * v4386)
   t72 = zext<?>(v4435)
   t73 = concat(extract<63:8>(v4436), (((v4265 == 1) ? 0x1 : 0x0) & ((v4375 == 1) ? 0x1 : 0x0)))
   t74 = concat(extract<63:8>(v4436), ((((v4265 == 1) ? 0x1 : 0x0) & ((v4375 == 1) ? 0x1 : 0x0)) & 0x1))
   t75 = (v4431 ^ v4228)
   t76 = concat(0x0, ((v4474 == 1) ? 0x1 : 0x0))
   t77 = (v4077 | v4030)
   t78 = zext<?>(v4493)
   t79 = zext<?>(v4496)
   t80 = (v4550 | v4537)
   t81 = (v4485 | v4055)
   t82 = concat(extract<63:8>(v4497), ((v4575 == 0) ? 0x1 : 0x0))
   t83 = concat(extract<63:8>(v4055), 0x1)
   t84 = zext<?>(v4614)
   t85 = zext<?>(v4630)
   t86 = (v4631 | v4552)
   t87 = (v4638 | v4524)
   t88 = (v4663 * v4656)
   t89 = (v4669 + v4665)
   t90 = (v4877 * v4709)
   t91 = (v4879 + v4894)
   t92 = (v5214 * v4709)
   t93 = (v15918 ^ v15914)
   t94 = (v15920 * v15914)
   t95 = (v15942 >> 0x3c)
   t96 = (v15927 >> 0x20)
   t97 = (v15951 >> (zext<64>(extract<7:0>(v15944)) & 0x3f))
   t98 = (v15967 ^ v15965)
   t99 = (v15969 * v15965)
  t100 = (v15991 >> 0x3c)
  t101 = (v15976 >> 0x20)
  t102 = (v16000 >> (zext<64>(extract<7:0>(v15993)) & 0x3f))
  t103 = (v16027 ^ v16025)
  t104 = (v16029 * v16025)
  t105 = (v16040 >> 0x3c)
  t106 = (v16049 >> 0x20)
  t107 = (v16051 >> (zext<64>(extract<7:0>(v16042)) & 0x3f))
  t108 = (v15916 ^ v16065)
  t109 = (v16067 * v16065)
  t110 = (v16078 >> 0x3c)
  t111 = (v16087 >> 0x20)
  t112 = (v16089 >> (zext<64>(extract<7:0>(v16080)) & 0x3f))
  t113 = (v15958 ^ v15927)
  t114 = (v16527 * v16534)
  t115 = (v16540 ^ v15976)
  t116 = (v16542 * v16549)
  t117 = (v16058 ^ v16036)
  t118 = (v16555 * v16562)
  t119 = (v16564 ^ v16536)
  t120 = (v16575 ^ v16568)
  t121 = (v16096 ^ v16074)
  t122 = (v16584 * v16591)
  t123 = (v16593 ^ v16536)
  t124 = (v16604 ^ v16597)
  t125 = (v16551 ^ v16536)
  t126 = (v16631 + v16613)
  t127 = (v16606 | v16577)
  t128 = concat(0x0, ((v16653 == 1) ? 0x1 : 0x0))
  t129 = (v16668 ^ v16664)
  t130 = (v16670 * v16664)
  t131 = (v16681 >> 0x3c)
  t132 = (v16690 >> 0x20)
  t133 = (v16692 >> (zext<64>(extract<7:0>(v16683)) & 0x3f))
  t134 = (v16699 ^ v16677)
  t135 = (v16706 * v16664)
  t136 = (v16713 ^ v16536)
  t137 = concat(0x0, ((v16739 == 1) ? 0x1 : 0x0))
  t138 = (v16785 ^ v16783)
  t139 = (v16787 * v16783)
  t140 = (v16798 >> 0x3c)
  t141 = (v16807 >> 0x20)
  t142 = (v16809 >> (zext<64>(extract<7:0>(v16800)) & 0x3f))
  t143 = (v16666 ^ v16823)
  t144 = (v16825 * v16823)
  t145 = (v16836 >> 0x3c)
  t146 = (v16845 >> 0x20)
  t147 = (v16847 >> (zext<64>(extract<7:0>(v16838)) & 0x3f))
  t148 = concat(0x0, ((v4082 == 1) ? 0x1 : 0x0))
  t149 = concat(0x0, (((v4082 == 1) ? 0x1 : 0x0) & v4072))
  t150 = concat(0x0, ((((v4082 == 1) ? 0x1 : 0x0) & v4072) & 0x1))
  t151 = zext<?>(v16929)
  t152 = zext<?>(v16961)
  t153 = (v16633 * v16962)
  t154 = (v17026 - v16989)
  t155 = (v17036 + v16989)
  t156 = (v16982 - v17040)
  t157 = (v17056 + v17048)
  t158 = (v16816 ^ v16794)
  t159 = (v17066 * v17073)
  t160 = (v17075 ^ v3916)
  t161 = (v17079 - v17121)
  t162 = (v17137 + v17129)
  t163 = (v16854 ^ v16832)
  t164 = (v17147 * v17154)
  t165 = (v17156 ^ v4228)
  t166 = zext<?>(v17167)
  t167 = (v17139 * v17168)
  t168 = (v17121 + v17186)
  t169 = (v17192 - v17190)
  t170 = (v17160 - v17121)
  t171 = (v17206 - v17186)
  t172 = (v17214 - v17202)
  t173 = (v17230 + v17222)
  t174 = (v17253 - v17121)
  t175 = (v17260 - v17186)
  t176 = (v17232 * v17276)
  t177 = (v17268 - v17202)
  t178 = (v17282 - v17278)
  t179 = (v17298 + v17290)
  t180 = (v17190 + v4696)
  t181 = (v17308 + v17202)
  t182 = (v17316 + v17278)
  t183 = (v17324 + v17336)
  t184 = (v17338 + v17332)
  t185 = (0x10 + v16938)
  t186 = (v17365 & v17367)
  t187 = (v17384 - v17382)
  t188 = (v16962 * v17386)
  t189 = (v17398 >> 0x25)
  t190 = zext<?>(v17417)
  t191 = (v17418 << 0x25)
  t192 = (v17481 | v17369)
  t193 = (v17495 * v17488)
  t194 = (v17382 + v17394)
  t195 = (v17497 - v17501)
  t196 = (v17394 + v17511)
  t197 = (v17386 - v17515)
  t198 = -(v17501)
  t199 = (v17546 - v17511)
  t200 = (v17562 - v17501)
  t201 = (v17564 - v17511)
  t202 = (v17580 - v17511)
  t203 = (v17511 + v17501)
  t204 = (v17608 * v17168)
  t205 = (v17618 - v17642)
  t206 = (v17626 - v17642)
  t207 = (v17634 + v17642)
  t208 = (v17646 * v4552)
  t209 = (v17654 - v17670)
  t210 = (v17662 + v17670)
  t211 = (v17682 + v17692)
  t212 = (v17717 * v17719)
  t213 = (v17727 * v17719)
  t214 = (v17735 * v17729)
  t215 = (v17737 + v17721)
  t216 = (v17719 * v17733)
  t217 = (v17729 * v17715)
  t218 = (v17753 + v17749)
  t219 = (v17773 + v17741)
  t220 = (v17805 | v17690)
  t221 = (v17837 * v17819)
  t222 = (v17843 + v17839)
  t223 = (v17845 * v4724)
  t224 = (v17870 * v17872)
  t225 = (v17725 * v17872)
  t226 = (v17884 * v17878)
  t227 = (v17886 + v17874)
  t228 = (v17872 * v17882)
  t229 = (v17878 * v18082)
  t230 = (v18084 + v17898)
  t231 = (v18121 + v17890)
  t232 = (v18252 * v18268)
  t233 = (v18244 + v18270)
  t234 = (v18260 - v18270)
  t235 = (v18274 + v18306)
  t236 = (v18282 - v18306)
  t237 = (v18330 + v18318)
  t238 = (v18318 * v18345)
  t239 = (v18310 + v18347)
  t240 = (v18337 - v18359)
  t241 = (v18375 + v18367)
  t242 = (v18385 + v18351)
  t243 = (v18408 | v18345)
  t244 = (v18410 | v18268)
  t245 = (v18417 | v18072)
  t246 = (v18424 * v18435)
  t247 = (v18449 * v17819)
  t248 = (v18455 + v18451)
  t249 = (v18457 * v3776)
  t250 = extract<63:56>(v2048)
  t251 = extract<55:48>(v2048)
  t252 = extract<47:40>(v2048)
  t253 = extract<39:32>(v2048)
  t254 = extract<31:24>(v2048)
  t255 = extract<23:16>(v2048)
  t256 = extract<15:8>(v2048)
  t257 = extract<63:56>(v2050)
  t258 = extract<55:48>(v2050)
  t259 = extract<47:40>(v2050)
  t260 = extract<39:32>(v2050)
  t261 = extract<31:24>(v2050)
  t262 = extract<23:16>(v2050)
  t263 = extract<15:8>(v2050)
  t264 = extract<63:56>(v2054)
  t265 = extract<55:48>(v2054)
  t266 = extract<47:40>(v2054)
  t267 = extract<39:32>(v2054)
  t268 = extract<31:24>(v2054)
  t269 = extract<23:16>(v2054)
  t270 = extract<15:8>(v2054)
  t271 = extract<63:56>(v2058)
  t272 = extract<55:48>(v2058)
  t273 = extract<47:40>(v2058)
  t274 = extract<39:32>(v2058)
  t275 = extract<31:24>(v2058)
  t276 = extract<23:16>(v2058)
  t277 = extract<15:8>(v2058)
  t278 = extract<63:56>(v2056)
  t279 = extract<55:48>(v2056)
  t280 = extract<47:40>(v2056)
  t281 = extract<39:32>(v2056)
  t282 = extract<31:24>(v2056)
  t283 = extract<23:16>(v2056)
  t284 = extract<15:8>(v2056)
  t285 = extract<63:56>(v2051)
  t286 = extract<55:48>(v2051)
  t287 = extract<47:40>(v2051)
  t288 = extract<39:32>(v2051)
  t289 = extract<31:24>(v2051)
  t290 = extract<23:16>(v2051)
  t291 = extract<15:8>(v2051)
  t292 = extract<63:56>(v2053)
  t293 = extract<55:48>(v2053)
  t294 = extract<47:40>(v2053)
  t295 = extract<39:32>(v2053)
  t296 = extract<31:24>(v2053)
  t297 = extract<23:16>(v2053)
  t298 = extract<15:8>(v2053)
  t299 = extract<63:56>(v2055)
  t300 = extract<55:48>(v2055)
  t301 = extract<47:40>(v2055)
  t302 = extract<39:32>(v2055)
  t303 = extract<31:24>(v2055)
  t304 = extract<23:16>(v2055)
  t305 = extract<15:8>(v2055)
  t306 = extract<63:56>(v2057)
  t307 = extract<55:48>(v2057)
  t308 = extract<47:40>(v2057)
  t309 = extract<39:32>(v2057)
  t310 = extract<31:24>(v2057)
  t311 = extract<23:16>(v2057)
  t312 = extract<15:8>(v2057)
  t313 = extract<63:56>(v2403)
  t314 = extract<55:48>(v2403)
  t315 = extract<47:40>(v2403)
  t316 = extract<39:32>(v2403)
  t317 = extract<31:24>(v2403)
  t318 = extract<23:16>(v2403)
  t319 = extract<15:8>(v2403)
  t320 = extract<63:56>(v2059)
  t321 = extract<55:48>(v2059)
  t322 = extract<47:40>(v2059)
  t323 = extract<39:32>(v2059)
  t324 = extract<31:24>(v2059)
  t325 = extract<23:16>(v2059)
  t326 = extract<15:8>(v2059)
  t327 = extract<63:56>(v2049)
  t328 = extract<55:48>(v2049)
  t329 = extract<47:40>(v2049)
  t330 = extract<39:32>(v2049)
  t331 = extract<31:24>(v2049)
  t332 = extract<23:16>(v2049)
  t333 = extract<15:8>(v2049)
  t334 = extract<31:0>(v3062)
  t335 = extract<63:56>(v3916)
  t336 = extract<55:48>(v3916)
  t337 = extract<47:40>(v3916)
  t338 = extract<39:32>(v3916)
  t339 = extract<31:24>(v3916)
  t340 = extract<23:16>(v3916)
  t341 = extract<15:8>(v3916)
  t342 = ((v4035 == 1) ? 0x1 : 0x0)
  t343 = extract<31:0>(v4037)
  t344 = ((v4082 == 1) ? 0x1 : 0x0)
  t345 = (v4243 - v4250)
  t346 = extract<63:56>(v3776)
  t347 = extract<55:48>(v3776)
  t348 = extract<47:40>(v3776)
  t349 = extract<39:32>(v3776)
  t350 = extract<31:24>(v3776)
  t351 = extract<23:16>(v3776)
  t352 = extract<15:8>(v3776)
  t353 = extract<63:56>(v4228)
  t354 = extract<55:48>(v4228)
  t355 = extract<47:40>(v4228)
  t356 = extract<39:32>(v4228)
  t357 = extract<31:24>(v4228)
  t358 = extract<23:16>(v4228)
  t359 = extract<15:8>(v4228)
  t360 = (v4342 - v4360)
  t361 = ((v4375 == 1) ? 0x1 : 0x0)
  t362 = extract<31:0>(v4377)
  t363 = extract<31:0>(v4267)
  t364 = (v4452 - v4459)
  t365 = ((v4474 == 1) ? 0x1 : 0x0)
  t366 = extract<31:0>(v4476)
  t367 = ((((v4265 == 1) ? 0x1 : 0x0) & ((v4375 == 1) ? 0x1 : 0x0)) & 0x1)
  t368 = zext<?>(v4492)
  t369 = (v4493 & extract<31:0>(v4476))
  t370 = extract<63:56>(v4497)
  t371 = extract<55:48>(v4497)
  t372 = extract<47:40>(v4497)
  t373 = extract<39:32>(v4497)
  t374 = extract<31:24>(v4496)
  t375 = extract<23:16>(v4496)
  t376 = extract<15:8>(v4496)
  t377 = extract<63:56>(v4552)
  t378 = extract<55:48>(v4552)
  t379 = extract<47:40>(v4552)
  t380 = extract<39:32>(v4552)
  t381 = extract<31:24>(v4552)
  t382 = extract<23:16>(v4552)
  t383 = extract<15:8>(v4552)
  t384 = ((v4575 == 0) ? 0x1 : 0x0)
  t385 = zext<?>(v4613)
  t386 = (v4614 & 0x1)
  t387 = extract<63:56>(v4638)
  t388 = extract<55:48>(v4638)
  t389 = extract<47:40>(v4638)
  t390 = extract<39:32>(v4638)
  t391 = extract<31:24>(v4638)
  t392 = extract<23:16>(v4638)
  t393 = extract<15:8>(v4638)
  t394 = extract<63:56>(v4711)
  t395 = extract<55:48>(v4711)
  t396 = extract<47:40>(v4711)
  t397 = extract<39:32>(v4711)
  t398 = extract<31:24>(v4711)
  t399 = extract<23:16>(v4711)
  t400 = extract<15:8>(v4711)
  t401 = extract<63:56>(v4765)
  t402 = extract<55:48>(v4765)
  t403 = extract<47:40>(v4765)
  t404 = extract<39:32>(v4765)
  t405 = extract<31:24>(v4765)
  t406 = extract<23:16>(v4765)
  t407 = extract<15:8>(v4765)
  t408 = extract<63:56>(v4791)
  t409 = extract<55:48>(v4791)
  t410 = extract<47:40>(v4791)
  t411 = extract<39:32>(v4791)
  t412 = extract<31:24>(v4791)
  t413 = extract<23:16>(v4791)
  t414 = extract<15:8>(v4791)
  t415 = extract<63:56>(v4830)
  t416 = extract<55:48>(v4830)
  t417 = extract<47:40>(v4830)
  t418 = extract<39:32>(v4830)
  t419 = extract<31:24>(v4830)
  t420 = extract<23:16>(v4830)
  t421 = extract<15:8>(v4830)
  t422 = extract<63:56>(v4709)
  t423 = extract<55:48>(v4709)
  t424 = extract<47:40>(v4709)
  t425 = extract<39:32>(v4709)
  t426 = extract<31:24>(v4709)
  t427 = extract<23:16>(v4709)
  t428 = extract<15:8>(v4709)
  t429 = extract<63:56>(v4982)
  t430 = extract<55:48>(v4982)
  t431 = extract<47:40>(v4982)
  t432 = extract<39:32>(v4982)
  t433 = extract<31:24>(v4982)
  t434 = extract<23:16>(v4982)
  t435 = extract<15:8>(v4982)
  t436 = extract<63:56>(v5216)
  t437 = extract<55:48>(v5216)
  t438 = extract<47:40>(v5216)
  t439 = extract<39:32>(v5216)
  t440 = extract<31:24>(v5216)
  t441 = extract<23:16>(v5216)
  t442 = extract<15:8>(v5216)
  t443 = extract<63:56>(v15927)
  t444 = extract<55:48>(v15927)
  t445 = extract<47:40>(v15927)
  t446 = extract<39:32>(v15927)
  t447 = extract<31:24>(v15927)
  t448 = extract<23:16>(v15927)
  t449 = extract<15:8>(v15927)
  t450 = extract<63:56>(v15976)
  t451 = extract<55:48>(v15976)
  t452 = extract<47:40>(v15976)
  t453 = extract<39:32>(v15976)
  t454 = extract<31:24>(v15976)
  t455 = extract<23:16>(v15976)
  t456 = extract<15:8>(v15976)
  t457 = extract<63:56>(v16007)
  t458 = extract<55:48>(v16007)
  t459 = extract<47:40>(v16007)
  t460 = extract<39:32>(v16007)
  t461 = extract<31:24>(v16007)
  t462 = extract<23:16>(v16007)
  t463 = extract<15:8>(v16007)
  t464 = extract<63:56>(v16613)
  t465 = extract<55:48>(v16613)
  t466 = extract<47:40>(v16613)
  t467 = extract<39:32>(v16613)
  t468 = extract<31:24>(v16613)
  t469 = extract<23:16>(v16613)
  t470 = extract<15:8>(v16613)
  t471 = extract<31:0>(v16655)
  t472 = (v16717 - v16724)
  t473 = ((((v4082 == 1) ? 0x1 : 0x0) & v4072) & 0x1)
  t474 = zext<?>(v16928)
  t475 = (extract<31:0>(v16741) & extract<31:0>(v16655))
  t476 = extract<63:56>(v16962)
  t477 = extract<55:48>(v16962)
  t478 = extract<47:40>(v16962)
  t479 = extract<39:32>(v16962)
  t480 = extract<31:24>(v16961)
  t481 = extract<23:16>(v16961)
  t482 = extract<15:8>(v16961)
  t483 = extract<63:56>(v17079)
  t484 = extract<55:48>(v17079)
  t485 = extract<47:40>(v17079)
  t486 = extract<39:32>(v17079)
  t487 = extract<31:24>(v17079)
  t488 = extract<23:16>(v17079)
  t489 = extract<15:8>(v17079)
  t490 = (v16929 & extract<31:0>(v4037))
  t491 = extract<63:56>(v17168)
  t492 = extract<55:48>(v17168)
  t493 = extract<47:40>(v17168)
  t494 = extract<39:32>(v17168)
  t495 = extract<31:24>(v17167)
  t496 = extract<23:16>(v17167)
  t497 = extract<15:8>(v17167)
  t498 = extract<63:56>(v17346)
  t499 = extract<55:48>(v17346)
  t500 = extract<47:40>(v17346)
  t501 = extract<39:32>(v17346)
  t502 = extract<31:24>(v17346)
  t503 = extract<23:16>(v17346)
  t504 = extract<15:8>(v17346)
  t505 = (v17369 - 0x10)
  t506 = (extract<31:0>(v17402) + zext<?>(v17411))
  t507 = extract<63:56>(v17696)
  t508 = extract<55:48>(v17696)
  t509 = extract<47:40>(v17696)
  t510 = extract<39:32>(v17696)
  t511 = extract<31:24>(v17696)
  t512 = extract<23:16>(v17696)
  t513 = extract<15:8>(v17696)
  t514 = extract<63:56>(v17777)
  t515 = extract<55:48>(v17777)
  t516 = extract<47:40>(v17777)
  t517 = extract<39:32>(v17777)
  t518 = extract<31:24>(v17777)
  t519 = extract<23:16>(v17777)
  t520 = extract<15:8>(v17777)
  t521 = extract<63:56>(v17819)
  t522 = extract<55:48>(v17819)
  t523 = extract<47:40>(v17819)
  t524 = extract<39:32>(v17819)
  t525 = extract<31:24>(v17819)
  t526 = extract<23:16>(v17819)
  t527 = extract<15:8>(v17819)
  t528 = extract<63:56>(v17853)
  t529 = extract<55:48>(v17853)
  t530 = extract<47:40>(v17853)
  t531 = extract<39:32>(v17853)
  t532 = extract<31:24>(v17853)
  t533 = extract<23:16>(v17853)
  t534 = extract<15:8>(v17853)
  t535 = extract<63:56>(v18125)
  t536 = extract<55:48>(v18125)
  t537 = extract<47:40>(v18125)
  t538 = extract<39:32>(v18125)
  t539 = extract<31:24>(v18125)
  t540 = extract<23:16>(v18125)
  t541 = extract<15:8>(v18125)
  t542 = extract<63:56>(v18389)
  t543 = extract<55:48>(v18389)
  t544 = extract<47:40>(v18389)
  t545 = extract<39:32>(v18389)
  t546 = extract<31:24>(v18389)
  t547 = extract<23:16>(v18389)
  t548 = extract<15:8>(v18389)
  t549 = extract<63:56>(v18465)
  t550 = extract<55:48>(v18465)
  t551 = extract<47:40>(v18465)
  t552 = extract<39:32>(v18465)
  t553 = extract<31:24>(v18465)
  t554 = extract<23:16>(v18465)
  t555 = extract<15:8>(v18465)
  t556 = extract<63:56>(v18487)
  t557 = extract<55:48>(v18487)
  t558 = extract<47:40>(v18487)
  t559 = extract<39:32>(v18487)
  t560 = extract<31:24>(v18487)
  t561 = extract<23:16>(v18487)
  t562 = extract<15:8>(v18487)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1411b55ea: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1413ccb16: mov rbp, rsp
    rbp = v2770;

    // 0x1413ccb19: sub rsp, 0x400
    rsp = 0x7fff001fea30;

    // 0x1413ccb25: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1413ccb50: mov rsi, rdi
    rsi = v2800;

    // 0x1413ccb56: lea rdx, [rdi + rcx]
    rdx = v2792;

    // 0x1413ccb5a: mov r11, rdi
    r11 = v2800;

    // 0x1413ccb5d: mov rdi, rdx
    rdi = v2826;

    // 0x1413ccb74: mov r10, r11
    r10 = v2828;

    // 0x1413ccb99: mov rbx, r10
    rbx = v2927;

    // 0x1413ccba0: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1413ccbd0: mov r15, rdx
    r15 = v2996;

    // 0x1413ccc07: setb r14b
    r14 = t1;

    // 0x1413ccc1c: mov rdi, rax
    rdi = v3068;

    // 0x1413ccc1f: xor rdi, rdx
    rdi = v3070;

    // 0x1413ccc26: mov rcx, rdi
    rcx = v3081;

    // 0x1413ccc2d: mov rsi, rdi
    rsi = v3081;

    // 0x1413ccc41: mov r9, rax
    r9 = v3068;

    // 0x1413ccc44: mov r10, rax
    r10 = v3068;

    // 0x1413ccc47: xor r9, r8
    r9 = v3110;

    // 0x1413ccc4e: mov rcx, r9
    rcx = v3123;

    // 0x1413ccc55: mov rax, r9
    rax = v3123;

    // 0x1413ccc6d: mov ecx, r14d
    rcx = t2;

    // 0x1413ccc70: or cl, r15b
    rcx = t3;

    // 0x1413ccc84: imul rdi, rcx
    rdi = v3186;

    // 0x1413cccb1: mov rbx, r10
    rbx = v3114;

    // 0x1413cccb8: mov r8, r10
    r8 = v3114;

    // 0x1413cccbb: xor r8, rsi
    r8 = v3255;

    // 0x1413cccc2: mov rcx, r8
    rcx = v3279;

    // 0x1413cccc9: mov r9, r8
    r9 = v3279;

    // 0x1413cccf7: mov r10, rsi
    r10 = v3354;

    // 0x1413ccd0b: mov r8, rbx
    r8 = v3257;

    // 0x1413ccd0e: xor r8, rsi
    r8 = v3369;

    // 0x1413ccd15: mov rcx, r8
    rcx = v3380;

    // 0x1413ccd1c: mov r9, r8
    r9 = v3380;

    // 0x1413ccd58: mov rax, r11
    rax = v2828;

    // 0x1413ccd5b: mov r9, r11
    r9 = v2828;

    // 0x1413ccd5e: xor r9, r8
    r9 = v3462;

    // 0x1413ccd65: mov rcx, r9
    rcx = v3475;

    // 0x1413ccd6c: mov r10, r9
    r10 = v3475;

    // 0x1413ccd7d: mov r11, r10
    r11 = v3511;

    // 0x1413ccd8a: mov r9, rax
    r9 = v3464;

    // 0x1413ccd8d: xor r9, r8
    r9 = v3517;

    // 0x1413ccd94: mov rcx, r9
    rcx = v3528;

    // 0x1413ccd9b: mov r10, r9
    r10 = v3528;

    // 0x1413ccddb: mov r10, rax
    r10 = v3464;

    // 0x1413ccde2: mov r8, rax
    r8 = v3464;

    // 0x1413ccde5: xor r8, rcx
    r8 = v3619;

    // 0x1413ccdec: mov rax, rcx
    rax = v3619;

    // 0x1413ccdef: mov rcx, r8
    rcx = v3643;

    // 0x1413ccdf6: mov r9, r8
    r9 = v3643;

    // 0x1413cce0a: mov rdx, r11
    rdx = v3515;

    // 0x1413cce1e: xor r10, r8
    r10 = v3705;

    // 0x1413cce25: mov rcx, r10
    rcx = v3714;

    // 0x1413cce2c: mov r14, r10
    r14 = v3714;

    // 0x1413cce4d: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1413cce5f: mov r11, rax
    r11 = v3770;

    // 0x1413cce62: mov rsi, rax
    rsi = v3770;

    // 0x1413cce65: xor r11, r10
    r11 = t4;

    // 0x1413cce68: imul r11, r10
    r11 = t5;

    // 0x1413cce6c: mov rcx, r11
    rcx = v3785;

    // 0x1413cce6f: shr rcx, 0x3c
    rcx = t6;

    // 0x1413cce73: mov r9, r11
    r9 = v3785;

    // 0x1413cce76: shr r9, 0x20
    r9 = t7;

    // 0x1413cce7a: shr r9, cl
    r9 = t8;

    // 0x1413cce81: xor r9, r11
    r9 = t9;

    // 0x1413cce84: imul r9, r10
    r9 = t10;

    // 0x1413cce92: mov r10, rax
    r10 = v3770;

    // 0x1413cce95: xor r10, r8
    r10 = t11;

    // 0x1413cce98: imul r10, r8
    r10 = t12;

    // 0x1413cce9c: mov rcx, r10
    rcx = v3840;

    // 0x1413cce9f: shr rcx, 0x3c
    rcx = t13;

    // 0x1413ccea3: mov rax, r10
    rax = v3840;

    // 0x1413ccea6: shr rax, 0x20
    rax = t14;

    // 0x1413cceaa: shr rax, cl
    rax = t15;

    // 0x1413ccead: xor rax, r10
    rax = t16;

    // 0x1413cceba: mov r15, rsi
    r15 = v3776;

    // 0x1413ccebd: xor r15, r10
    r15 = t17;

    // 0x1413ccec0: imul r15, r10
    r15 = t18;

    // 0x1413ccec4: mov rcx, r15
    rcx = v3887;

    // 0x1413ccec7: shr rcx, 0x3c
    rcx = t19;

    // 0x1413ccecb: mov r11, r15
    r11 = v3887;

    // 0x1413ccece: shr r11, 0x20
    r11 = t20;

    // 0x1413cced2: shr r11, cl
    r11 = t21;

    // 0x1413cced5: imul rax, r8
    rax = t22;

    // 0x1413cced9: xor r11, r15
    r11 = t23;

    // 0x1413ccedc: imul r11, r10
    r11 = t24;

    // 0x1413cceea: mov r10, rsi
    r10 = v3776;

    // 0x1413cceed: xor r10, r8
    r10 = t25;

    // 0x1413ccef0: imul r10, r8
    r10 = t26;

    // 0x1413ccef4: mov rcx, r10
    rcx = v3942;

    // 0x1413ccef7: shr rcx, 0x3c
    rcx = t27;

    // 0x1413ccefb: mov r15, r10
    r15 = v3942;

    // 0x1413ccefe: shr r15, 0x20
    r15 = t28;

    // 0x1413ccf02: shr r15, cl
    r15 = t29;

    // 0x1413ccf05: xor r15, r10
    r15 = t30;

    // 0x1413ccf08: imul r15, r8
    r15 = t31;

    // 0x1413ccf16: xor r9, rax
    r9 = t32;

    // 0x1413ccf19: xor r11, rax
    r11 = t33;

    // 0x1413ccf1c: xor r15, rax
    r15 = t34;

    // 0x1413ccf2b: xor r10, r15
    r10 = t35;

    // 0x1413ccf2e: sete cl
    rcx = t36;

    // 0x1413ccf43: xor rbx, r11
    rbx = t37;

    // 0x1413ccf46: sete cl
    rcx = t38;

    // 0x1413ccf5a: xor r11, r9
    r11 = t39;

    // 0x1413ccf8b: mov rdx, rsi
    rdx = v3776;

    // 0x1413ccf8e: mov r12, rsi
    r12 = v3776;

    // 0x1413ccf91: xor r12, r14
    r12 = t40;

    // 0x1413ccf94: imul r12, r14
    r12 = t41;

    // 0x1413ccf98: mov rcx, r12
    rcx = v4141;

    // 0x1413ccf9b: shr rcx, 0x3c
    rcx = t42;

    // 0x1413ccf9f: mov r15, r12
    r15 = v4141;

    // 0x1413ccfa2: shr r15, 0x20
    r15 = t43;

    // 0x1413ccfa6: shr r15, cl
    r15 = t44;

    // 0x1413ccfa9: xor r15, r12
    r15 = t45;

    // 0x1413ccfac: imul r15, r14
    r15 = t46;

    // 0x1413ccfba: mov r12, rsi
    r12 = v3776;

    // 0x1413ccfbd: xor r12, r14
    r12 = t47;

    // 0x1413ccfc0: imul r12, r14
    r12 = t48;

    // 0x1413ccfc4: mov rcx, r12
    rcx = v4192;

    // 0x1413ccfc7: shr rcx, 0x3c
    rcx = t49;

    // 0x1413ccfcb: mov rax, r12
    rax = v4192;

    // 0x1413ccfce: shr rax, 0x20
    rax = t50;

    // 0x1413ccfd2: shr rax, cl
    rax = t51;

    // 0x1413ccfd5: xor rax, r12
    rax = t52;

    // 0x1413ccfd8: imul rax, r14
    rax = t53;

    // 0x1413ccfdf: mov r8, qword ptr [rbp - 0xd8]
    r8 = v2996;

    // 0x1413ccfe9: xor r15, rax
    r15 = t54;

    // 0x1413ccffb: sete dil
    rdi = t55;

    // 0x1413cd010: mov r12, rsi
    r12 = v3776;

    // 0x1413cd017: xor r12, r15
    r12 = t56;

    // 0x1413cd01a: imul r12, r15
    r12 = t57;

    // 0x1413cd01e: mov rcx, r12
    rcx = v4302;

    // 0x1413cd021: shr rcx, 0x3c
    rcx = t58;

    // 0x1413cd025: mov r13, r12
    r13 = v4302;

    // 0x1413cd028: shr r13, 0x20
    r13 = t59;

    // 0x1413cd02c: shr r13, cl
    r13 = t60;

    // 0x1413cd02f: xor r13, r12
    r13 = t61;

    // 0x1413cd032: imul r13, r15
    r13 = t62;

    // 0x1413cd036: xor r13, rax
    r13 = t63;

    // 0x1413cd050: sete r15b
    r15 = t64;

    // 0x1413cd065: xor rdx, rsi
    rdx = t65;

    // 0x1413cd068: imul rdx, rsi
    rdx = t66;

    // 0x1413cd06c: mov rcx, rdx
    rcx = v4395;

    // 0x1413cd06f: shr rcx, 0x3c
    rcx = t67;

    // 0x1413cd073: mov r13, rdx
    r13 = v4395;

    // 0x1413cd076: shr r13, 0x20
    r13 = t68;

    // 0x1413cd07a: shr r13, cl
    r13 = t69;

    // 0x1413cd07d: xor r13, rdx
    r13 = t70;

    // 0x1413cd080: imul r13, rsi
    r13 = t71;

    // 0x1413cd084: mov ecx, edi
    rcx = t72;

    // 0x1413cd086: and cl, r15b
    rcx = t73;

    // 0x1413cd089: and cl, r8b
    rcx = t74;

    // 0x1413cd08c: xor r13, rax
    r13 = t75;

    // 0x1413cd09e: sete al
    rax = t76;

    // 0x1413cd0a7: or r11, r10
    r11 = t77;

    // 0x1413cd0aa: movzx ecx, cl
    rcx = t78;

    // 0x1413cd0ad: and ecx, eax
    rcx = t79;

    // 0x1413cd0b6: mov rax, qword ptr [rbp - 0x28]
    rax = v3570;

    // 0x1413cd0bd: mov rdx, rax
    rdx = v4517;

    // 0x1413cd0d2: mov r14, rcx
    r14 = v4497;

    // 0x1413cd0d5: or r14, rax
    r14 = t80;

    // 0x1413cd0df: or r11, rbx
    r11 = t81;

    // 0x1413cd0e2: setne cl
    rcx = t82;

    // 0x1413cd0e8: or cl, al
    rcx = t82;

    // 0x1413cd0f5: mov bl, byte ptr [rbp - 0x48]
    rbx = t83;

    // 0x1413cd0f8: or bl, al
    rbx = t83;

    // 0x1413cd0fa: or bl, r8b
    rbx = t83;

    // 0x1413cd0fd: movzx ecx, cl
    rcx = t84;

    // 0x1413cd10a: and ecx, eax
    rcx = t85;

    // 0x1413cd10c: or rcx, r14
    rcx = t86;

    // 0x1413cd116: or rcx, rdx
    rcx = t87;

    // 0x1413cd123: imul rsi, rcx
    rsi = t88;

    // 0x1413cd131: add rax, rsi
    rax = t89;

    // 0x1413cd134: mov rbx, qword ptr [rbp - 0x248]
    rbx = v2673;

    // 0x1413cd14a: mov rcx, qword ptr [rbx]
    rcx = v2710;

    // 0x1413cd154: mov r11, qword ptr [rbx + 8]
    r11 = v2048;

    // 0x1413cd158: mov rax, qword ptr [rbx + 0x30]
    rax = v2050;

    // 0x1413cd163: mov rax, qword ptr [rbx + 0xa8]
    rax = v2315;

    // 0x1413cd16e: mov rcx, qword ptr [rbx + 0xc0]
    rcx = v2390;

    // 0x1413cd18e: mov rax, qword ptr [rbx + 0xe8]
    rax = v2051;

    // 0x1413cd1aa: mov rax, qword ptr [rbx + 0x150]
    rax = v2403;

    // 0x1413cd1d4: mov rax, qword ptr [rbx + 0x170]
    rax = v2049;

    // 0x1413cd1fe: mov rax, qword ptr [rbp - 0x18]
    rax = v2927;

    // 0x1413cd202: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3207;

    // 0x1413cd21a: imul rcx, r11
    rcx = t90;

    // 0x1413cd22c: add rcx, rax
    rcx = t91;

    // 0x1413cd22f: mov rdx, rcx
    rdx = v4896;

    // 0x1413cd237: mov r14, r13
    r14 = v4906;

    // 0x1413cd23e: mov r10, r15
    r10 = v4763;

    // 0x1413cd258: mov r8, rax
    r8 = v4935;

    // 0x1413cd25b: xor r8, rdi
    r8 = v4942;

    // 0x1413cd262: mov rcx, r8
    rcx = v4953;

    // 0x1413cd269: mov rsi, r8
    rsi = v4953;

    // 0x1413cd273: imul rdx, qword ptr [rbp - 8]
    rdx = v4904;

    // 0x1413cd290: mov rdi, rax
    rdi = v4935;

    // 0x1413cd293: xor rdi, rdx
    rdi = v5008;

    // 0x1413cd29a: mov rcx, rdi
    rcx = v5019;

    // 0x1413cd2a1: mov r8, rdi
    r8 = v5019;

    // 0x1413cd2cc: mov r8, rax
    r8 = v4935;

    // 0x1413cd2cf: xor r8, rdi
    r8 = v5075;

    // 0x1413cd2d6: mov rcx, r8
    rcx = v5086;

    // 0x1413cd2dd: mov r9, r8
    r9 = v5086;

    // 0x1413cd308: xor rax, r8
    rax = v5142;

    // 0x1413cd30f: mov rcx, rax
    rcx = v5151;

    // 0x1413cd316: mov r9, rax
    r9 = v5151;

    // 0x1413cd344: imul rcx, r11
    rcx = t92;

    // 0x1413cd34f: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2947;

    // 0x1413cd372: mov rcx, r13
    rcx = v4906;

    // 0x1413cd380: mov rcx, r15
    rcx = v4763;

    // 0x1413cd387: mov rdi, rcx
    rdi = v5307;

    // 0x1413cd3d0: mov rsi, r15
    rsi = v4763;

    // 0x1413cd41e: mov r10, rdi
    r10 = v5551;

    // 0x1413cd421: xor r10, r9
    r10 = v5558;

    // 0x1413cd428: mov rcx, r10
    rcx = v5569;

    // 0x1413cd42f: mov r8, r10
    r8 = v5569;

    // 0x1413cd44e: mov r10, rdi
    r10 = v5551;

    // 0x1413cd451: xor r10, r9
    r10 = v5615;

    // 0x1413cd458: mov rcx, r10
    rcx = v5626;

    // 0x1413cd45f: mov rax, r10
    rax = v5626;

    // 0x1413cd48a: mov r10, rdi
    r10 = v5551;

    // 0x1413cd48d: xor r10, r8
    r10 = v5682;

    // 0x1413cd494: mov rcx, r10
    rcx = v5693;

    // 0x1413cd49b: mov r11, r10
    r11 = v5693;

    // 0x1413cd4c6: xor rdi, r10
    rdi = v5749;

    // 0x1413cd4cd: mov rcx, rdi
    rcx = v5758;

    // 0x1413cd4d4: mov r11, rdi
    r11 = v5758;

    // 0x1413cd52f: mov r10, qword ptr [rbp - 0x98]
    r10 = v4906;

    // 0x1413cd536: mov rdi, r10
    rdi = v5916;

    // 0x1413cd548: mov r12, qword ptr [rbp - 0xb0]
    r12 = v4763;

    // 0x1413cd54f: mov rsi, r12
    rsi = v5948;

    // 0x1413cd556: mov r8, rsi
    r8 = v5952;

    // 0x1413cd5a9: mov rsi, r12
    rsi = v5948;

    // 0x1413cd5fe: mov rax, r10
    rax = v5916;

    // 0x1413cd601: mov r13, r10
    r13 = v5916;

    // 0x1413cd608: mov r14, rax
    r14 = v6270;

    // 0x1413cd60b: mov rax, r12
    rax = v5948;

    // 0x1413cd634: mov r10, rsi
    r10 = v6317;

    // 0x1413cd637: xor r10, r9
    r10 = v6324;

    // 0x1413cd63e: mov rcx, r10
    rcx = v6335;

    // 0x1413cd645: mov r8, r10
    r8 = v6335;

    // 0x1413cd659: mov rbx, rsi
    rbx = v6317;

    // 0x1413cd65c: xor rbx, r11
    rbx = v6364;

    // 0x1413cd663: mov rcx, rbx
    rcx = v6375;

    // 0x1413cd66a: mov rdi, rbx
    rdi = v6375;

    // 0x1413cd69c: mov r10, rsi
    r10 = v6317;

    // 0x1413cd69f: xor r10, r8
    r10 = v6442;

    // 0x1413cd6a6: mov rcx, r10
    rcx = v6453;

    // 0x1413cd6ad: mov r11, r10
    r11 = v6453;

    // 0x1413cd6db: xor rsi, r9
    rsi = v6516;

    // 0x1413cd6e2: mov rcx, rsi
    rcx = v6525;

    // 0x1413cd6e9: mov r10, rsi
    r10 = v6525;

    // 0x1413cd716: mov rdi, r13
    rdi = v6268;

    // 0x1413cd72e: mov rax, r12
    rax = v5948;

    // 0x1413cd735: mov r8, rax
    r8 = v6643;

    // 0x1413cd779: mov rdi, r12
    rdi = v5948;

    // 0x1413cd79a: mov r8, rdi
    r8 = v6773;

    // 0x1413cd7aa: mov r15, r13
    r15 = v6268;

    // 0x1413cd7b7: mov rsi, r12
    rsi = v5948;

    // 0x1413cd805: mov r9, rdi
    r9 = v6993;

    // 0x1413cd808: xor r9, r8
    r9 = v7000;

    // 0x1413cd80f: mov rcx, r9
    rcx = v7011;

    // 0x1413cd816: mov rax, r9
    rax = v7011;

    // 0x1413cd833: mov r9, rdi
    r9 = v6993;

    // 0x1413cd836: xor r9, r8
    r9 = v7058;

    // 0x1413cd83d: mov rcx, r9
    rcx = v7069;

    // 0x1413cd844: mov r10, r9
    r10 = v7069;

    // 0x1413cd86f: mov r10, rdi
    r10 = v6993;

    // 0x1413cd872: xor r10, r9
    r10 = v7125;

    // 0x1413cd879: mov rcx, r10
    rcx = v7136;

    // 0x1413cd880: mov r11, r10
    r11 = v7136;

    // 0x1413cd8ab: xor rdi, r10
    rdi = v7192;

    // 0x1413cd8b2: mov rcx, rdi
    rcx = v7201;

    // 0x1413cd8b9: mov r11, rdi
    r11 = v7201;

    // 0x1413cd8e9: mov r11, r13
    r11 = v6268;

    // 0x1413cd8ec: mov rdi, r13
    rdi = v6268;

    // 0x1413cd8fe: mov r13, qword ptr [rbp - 0xb0]
    r13 = v4763;

    // 0x1413cd905: mov rsi, r13
    rsi = v7315;

    // 0x1413cd90c: mov r8, rsi
    r8 = v7319;

    // 0x1413cd918: mov r9, rdi
    r9 = v7308;

    // 0x1413cd951: mov rdi, r13
    rdi = v7315;

    // 0x1413cd9ae: mov rax, r11
    rax = v7283;

    // 0x1413cd9b7: mov r14, rax
    r14 = v7613;

    // 0x1413cd9bd: mov rbx, r13
    rbx = v7315;

    // 0x1413cd9e0: mov rsi, rax
    rsi = v7660;

    // 0x1413cd9e3: xor rsi, r8
    rsi = v7667;

    // 0x1413cd9ea: mov rcx, rsi
    rcx = v7678;

    // 0x1413cd9f1: mov rdi, rsi
    rdi = v7678;

    // 0x1413cda08: mov r10, rax
    r10 = v7660;

    // 0x1413cda0b: xor r10, r9
    r10 = v7714;

    // 0x1413cda12: mov rcx, r10
    rcx = v7725;

    // 0x1413cda19: mov rsi, r10
    rsi = v7725;

    // 0x1413cda3b: mov r9, rax
    r9 = v7660;

    // 0x1413cda3e: xor r9, r8
    r9 = v7776;

    // 0x1413cda45: mov rcx, r9
    rcx = v7787;

    // 0x1413cda4c: mov r10, r9
    r10 = v7787;

    // 0x1413cda87: xor rax, r8
    rax = v7859;

    // 0x1413cda8e: mov rcx, rax
    rcx = v7868;

    // 0x1413cda95: mov r9, rax
    r9 = v7868;

    // 0x1413cdac6: mov rsi, r13
    rsi = v7315;

    // 0x1413cdacd: mov r8, rsi
    r8 = v7947;

    // 0x1413cdb35: mov rdi, r13
    rdi = v7315;

    // 0x1413cdb87: or r12, rdx
    r12 = v7604;

    // 0x1413cdb8a: mov rax, r11
    rax = v7283;

    // 0x1413cdb8d: mov rbx, r11
    rbx = v7283;

    // 0x1413cdb96: mov r14, rax
    r14 = v8286;

    // 0x1413cdb9c: mov rax, r13
    rax = v7315;

    // 0x1413cdbbf: mov r8, rdx
    r8 = v8333;

    // 0x1413cdbc2: xor r8, rdi
    r8 = v8340;

    // 0x1413cdbc9: mov rcx, r8
    rcx = v8351;

    // 0x1413cdbd0: mov rsi, r8
    rsi = v8351;

    // 0x1413cdbe4: mov r10, rdx
    r10 = v8333;

    // 0x1413cdbe7: xor r10, r9
    r10 = v8380;

    // 0x1413cdbee: mov rcx, r10
    rcx = v8391;

    // 0x1413cdbf5: mov r11, r10
    r11 = v8391;

    // 0x1413cdc27: mov r9, rdx
    r9 = v8333;

    // 0x1413cdc2a: xor r9, rdi
    r9 = v8458;

    // 0x1413cdc31: mov rcx, r9
    rcx = v8469;

    // 0x1413cdc38: mov r10, r9
    r10 = v8469;

    // 0x1413cdc66: xor rdx, r8
    rdx = v8532;

    // 0x1413cdc6d: mov rcx, rdx
    rcx = v8541;

    // 0x1413cdc74: mov r9, rdx
    r9 = v8541;

    // 0x1413cdca1: mov r8, rbx
    r8 = v8284;

    // 0x1413cdd24: mov rbx, r8
    rbx = v8616;

    // 0x1413cdd30: mov rdx, r13
    rdx = v7315;

    // 0x1413cdd7d: mov r9, rsi
    r9 = v8987;

    // 0x1413cdd80: xor r9, r8
    r9 = v8994;

    // 0x1413cdd87: mov rcx, r9
    rcx = v9005;

    // 0x1413cdd8e: mov rdi, r9
    rdi = v9005;

    // 0x1413cdda5: or r12, rax
    r12 = v8978;

    // 0x1413cddb9: mov r9, rsi
    r9 = v8987;

    // 0x1413cddbc: xor r9, r8
    r9 = v9061;

    // 0x1413cddc3: mov rcx, r9
    rcx = v9072;

    // 0x1413cddca: mov rax, r9
    rax = v9072;

    // 0x1413cdde8: mov r10, rsi
    r10 = v8987;

    // 0x1413cddeb: xor r10, r9
    r10 = v9119;

    // 0x1413cddf2: mov rcx, r10
    rcx = v9130;

    // 0x1413cddf9: mov r8, r10
    r8 = v9130;

    // 0x1413cde24: xor rsi, r10
    rsi = v9186;

    // 0x1413cde2b: mov rcx, rsi
    rcx = v9195;

    // 0x1413cde32: mov rdi, rsi
    rdi = v9195;

    // 0x1413cde6e: mov r11, qword ptr [rbp - 0x98]
    r11 = v4906;

    // 0x1413cde96: mov r9, rsi
    r9 = v9311;

    // 0x1413cdea3: mov rdi, rbx
    rdi = v8873;

    // 0x1413cdecd: mov r10, r13
    r10 = v7315;

    // 0x1413cdefe: mov r13, r11
    r13 = v9286;

    // 0x1413cdf4d: mov r8, rdx
    r8 = v9630;

    // 0x1413cdf50: xor r8, rsi
    r8 = v9637;

    // 0x1413cdf57: mov rcx, r8
    rcx = v9648;

    // 0x1413cdf5e: mov rdi, r8
    rdi = v9648;

    // 0x1413cdf68: or r12, rax
    r12 = v9614;

    // 0x1413cdf7c: mov r8, rdx
    r8 = v9630;

    // 0x1413cdf7f: xor r8, rsi
    r8 = v9695;

    // 0x1413cdf86: mov rcx, r8
    rcx = v9706;

    // 0x1413cdf8d: mov rax, r8
    rax = v9706;

    // 0x1413cdfb8: mov rdi, rdx
    rdi = v9630;

    // 0x1413cdfbb: xor rdi, r9
    rdi = v9762;

    // 0x1413cdfc2: mov rcx, rdi
    rcx = v9773;

    // 0x1413cdfc9: mov r8, rdi
    r8 = v9773;

    // 0x1413cdfd0: shr r8, cl
    r8 = v9788;

    // 0x1413cdff4: xor rdx, r8
    rdx = v9829;

    // 0x1413cdffb: mov rcx, rdx
    rcx = v9838;

    // 0x1413ce002: mov r9, rdx
    r9 = v9838;

    // 0x1413ce029: mov r8, r13
    r8 = v9530;

    // 0x1413ce03b: mov r15, r10
    r15 = v9435;

    // 0x1413ce0c5: mov rsi, r13
    rsi = v9530;

    // 0x1413ce0e8: or r12, rax
    r12 = v10223;

    // 0x1413ce0f7: mov rax, rcx
    rax = v10257;

    // 0x1413ce0fa: mov r12, rcx
    r12 = v10257;

    // 0x1413ce101: mov r11, rax
    r11 = v10263;

    // 0x1413ce104: mov rbx, qword ptr [rbp - 0x78]
    rbx = v4750;

    // 0x1413ce108: mov r10, rbx
    r10 = v10272;

    // 0x1413ce122: mov rsi, rax
    rsi = v10292;

    // 0x1413ce125: mov r9, rax
    r9 = v10292;

    // 0x1413ce128: xor rsi, rdx
    rsi = v10299;

    // 0x1413ce12f: mov rcx, rsi
    rcx = v10312;

    // 0x1413ce136: mov rax, rsi
    rax = v10312;

    // 0x1413ce13d: shr rax, cl
    rax = v10327;

    // 0x1413ce14d: mov r8, r9
    r8 = v10303;

    // 0x1413ce150: xor r8, rdi
    r8 = v10348;

    // 0x1413ce157: mov rcx, r8
    rcx = v10359;

    // 0x1413ce15e: mov rsi, r8
    rsi = v10359;

    // 0x1413ce180: mov rdi, r9
    rdi = v10303;

    // 0x1413ce18a: xor rdi, rdx
    rdi = v10410;

    // 0x1413ce191: mov rcx, rdi
    rcx = v10432;

    // 0x1413ce198: mov r8, rdi
    r8 = v10432;

    // 0x1413ce19f: shr r8, cl
    r8 = v10447;

    // 0x1413ce1d3: mov rdi, r9
    rdi = v10303;

    // 0x1413ce1d6: xor rdi, rdx
    rdi = v10504;

    // 0x1413ce1dd: mov rcx, rdi
    rcx = v10515;

    // 0x1413ce1e4: mov r8, rdi
    r8 = v10515;

    // 0x1413ce1eb: shr r8, cl
    r8 = v10530;

    // 0x1413ce21f: mov r8, rbx
    r8 = v10272;

    // 0x1413ce222: mov rdx, rbx
    rdx = v10272;

    // 0x1413ce22b: mov rdi, rdx
    rdi = v10621;

    // 0x1413ce244: mov r11, r12
    r11 = v10261;

    // 0x1413ce24e: mov rsi, r12
    rsi = v10261;

    // 0x1413ce295: mov rdx, r15
    rdx = v9931;

    // 0x1413ce2bd: mov rcx, r8
    rcx = v10610;

    // 0x1413ce2eb: mov r8, rsi
    r8 = v10937;

    // 0x1413ce2ee: xor r8, rcx
    r8 = v10944;

    // 0x1413ce2f5: mov rcx, r8
    rcx = v10955;

    // 0x1413ce2fc: mov r9, r8
    r9 = v10955;

    // 0x1413ce310: mov r15, rsi
    r15 = v10937;

    // 0x1413ce313: xor r15, r13
    r15 = v10984;

    // 0x1413ce31a: mov rcx, r15
    rcx = v10995;

    // 0x1413ce321: mov r10, r15
    r10 = v10995;

    // 0x1413ce335: mov rbx, rsi
    rbx = v10937;

    // 0x1413ce338: xor rbx, rdi
    rbx = v11024;

    // 0x1413ce33f: mov rcx, rbx
    rcx = v11035;

    // 0x1413ce346: mov r12, rbx
    r12 = v11035;

    // 0x1413ce365: mov rdx, qword ptr [rbp - 0x190]
    rdx = v10270;

    // 0x1413ce384: xor rsi, rax
    rsi = v11134;

    // 0x1413ce38b: mov rcx, rsi
    rcx = v11143;

    // 0x1413ce392: mov rdx, rsi
    rdx = v11143;

    // 0x1413ce406: mov r10, qword ptr [rbp - 0x78]
    r10 = v4750;

    // 0x1413ce40a: mov rcx, r10
    rcx = v11301;

    // 0x1413ce414: mov rdi, rcx
    rdi = v11307;

    // 0x1413ce42d: mov r8, qword ptr [rbp - 0xa0]
    r8 = v10261;

    // 0x1413ce434: mov rsi, r8
    rsi = v11350;

    // 0x1413ce43b: mov rdx, qword ptr [rbp - 0x240]
    rdx = v10892;

    // 0x1413ce47f: mov rsi, r10
    rsi = v11301;

    // 0x1413ce49b: mov r11, rsi
    r11 = v11489;

    // 0x1413ce4a7: mov rcx, r8
    rcx = v11350;

    // 0x1413ce4dc: mov r14, r8
    r14 = v11623;

    // 0x1413ce4df: xor r14, rcx
    r14 = v11630;

    // 0x1413ce4e6: mov rcx, r14
    rcx = v11641;

    // 0x1413ce4ed: mov r15, r14
    r15 = v11641;

    // 0x1413ce501: mov rdi, r8
    rdi = v11623;

    // 0x1413ce504: xor rdi, r13
    rdi = v11670;

    // 0x1413ce50b: mov rcx, rdi
    rcx = v11681;

    // 0x1413ce512: mov r12, rdi
    r12 = v11681;

    // 0x1413ce526: mov rsi, r8
    rsi = v11623;

    // 0x1413ce529: xor rsi, rbx
    rsi = v11710;

    // 0x1413ce530: mov rcx, rsi
    rcx = v11721;

    // 0x1413ce537: mov rdx, rsi
    rdx = v11721;

    // 0x1413ce556: mov r11, qword ptr [rbp - 0x130]
    r11 = v10883;

    // 0x1413ce574: xor r8, r11
    r8 = v11816;

    // 0x1413ce57b: mov rcx, r8
    rcx = v11825;

    // 0x1413ce582: mov r9, r8
    r9 = v11825;

    // 0x1413ce5f9: mov rsi, qword ptr [rbp - 0x128]
    rsi = v11571;

    // 0x1413ce606: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v10261;

    // 0x1413ce60d: mov rdx, rdi
    rdx = v12003;

    // 0x1413ce621: mov r10, qword ptr [rbp - 0x78]
    r10 = v4750;

    // 0x1413ce625: mov rcx, r10
    rcx = v12037;

    // 0x1413ce62c: mov r8, rcx
    r8 = v12041;

    // 0x1413ce638: mov r9, rdx
    r9 = v12030;

    // 0x1413ce66a: mov rsi, r10
    rsi = v12037;

    // 0x1413ce68e: mov rcx, rdi
    rcx = v12003;

    // 0x1413ce6c7: mov r9, r10
    r9 = v12301;

    // 0x1413ce6ca: xor r9, rcx
    r9 = v12308;

    // 0x1413ce6d1: mov rcx, r9
    rcx = v12319;

    // 0x1413ce6d8: mov rdi, r9
    rdi = v12319;

    // 0x1413ce6ec: mov rbx, r10
    rbx = v12301;

    // 0x1413ce6ef: xor rbx, rcx
    rbx = v12348;

    // 0x1413ce6f6: mov rcx, rbx
    rcx = v12359;

    // 0x1413ce6fd: mov r15, rbx
    r15 = v12359;

    // 0x1413ce711: mov r8, r10
    r8 = v12301;

    // 0x1413ce714: xor r8, rcx
    r8 = v12388;

    // 0x1413ce71b: mov rcx, r8
    rcx = v12399;

    // 0x1413ce722: mov r13, r8
    r13 = v12399;

    // 0x1413ce736: xor r10, r12
    r10 = v12428;

    // 0x1413ce73d: mov rcx, r10
    rcx = v12437;

    // 0x1413ce744: mov rsi, r10
    rsi = v12437;

    // 0x1413ce74b: shr rsi, cl
    rsi = v12452;

    // 0x1413ce755: mov rax, qword ptr [rbp - 0x220]
    rax = v12165;

    // 0x1413ce76e: mov rdx, qword ptr [rbp - 0x128]
    rdx = v11571;

    // 0x1413ce78c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v11865;

    // 0x1413ce809: mov r12, qword ptr [rbp - 0x1a0]
    r12 = v12240;

    // 0x1413ce816: mov r10, qword ptr [rbp - 0xa0]
    r10 = v10261;

    // 0x1413ce81d: mov rsi, r10
    rsi = v12698;

    // 0x1413ce82b: mov rdx, qword ptr [rbp - 0x238]
    rdx = v12258;

    // 0x1413ce83c: mov r9, qword ptr [rbp - 0x78]
    r9 = v4750;

    // 0x1413ce840: mov rdx, r9
    rdx = v12729;

    // 0x1413ce847: mov rdi, rdx
    rdi = v12733;

    // 0x1413ce88d: mov rsi, r9
    rsi = v12729;

    // 0x1413ce8cf: mov rcx, r10
    rcx = v12698;

    // 0x1413ce8dd: mov rsi, r9
    rsi = v12729;

    // 0x1413ce906: mov rdi, rdx
    rdi = v13062;

    // 0x1413ce909: xor rdi, rcx
    rdi = v13069;

    // 0x1413ce910: mov rcx, rdi
    rcx = v13080;

    // 0x1413ce917: mov r9, rdi
    r9 = v13080;

    // 0x1413ce92b: mov r14, rdx
    r14 = v13062;

    // 0x1413ce92e: xor r14, rbx
    r14 = v13109;

    // 0x1413ce935: mov rcx, r14
    rcx = v13120;

    // 0x1413ce93c: mov r10, r14
    r10 = v13120;

    // 0x1413ce950: mov r15, rdx
    r15 = v13062;

    // 0x1413ce953: xor r15, r8
    r15 = v13149;

    // 0x1413ce95a: mov rcx, r15
    rcx = v13160;

    // 0x1413ce961: mov r12, r15
    r12 = v13160;

    // 0x1413ce979: xor rdx, rax
    rdx = v13191;

    // 0x1413ce980: mov rcx, rdx
    rcx = v13200;

    // 0x1413ce987: mov r11, rdx
    r11 = v13200;

    // 0x1413ce99a: mov rsi, qword ptr [rbp - 0x10]
    rsi = v12556;

    // 0x1413cea03: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v12999;

    // 0x1413cea10: mov r14, qword ptr [rbp - 0xa0]
    r14 = v10261;

    // 0x1413cea20: mov rsi, qword ptr [rbp - 0x230]
    rsi = v13019;

    // 0x1413cea2e: mov r10, qword ptr [rbp - 0x78]
    r10 = v4750;

    // 0x1413cea32: mov rcx, r10
    rcx = v13414;

    // 0x1413cea39: mov r8, rcx
    r8 = v13418;

    // 0x1413cea45: mov r9, rsi
    r9 = v13407;

    // 0x1413cea52: mov rsi, rdi
    rsi = v13368;

    // 0x1413cea7b: mov rsi, r10
    rsi = v13414;

    // 0x1413cea7e: mov r9, r10
    r9 = v13414;

    // 0x1413cea99: mov r11, rsi
    r11 = v13541;

    // 0x1413ceaa5: mov rcx, r14
    rcx = v13385;

    // 0x1413ceade: mov r14, rsi
    r14 = v13681;

    // 0x1413ceae1: xor r14, rcx
    r14 = v13688;

    // 0x1413ceae8: mov rcx, r14
    rcx = v13699;

    // 0x1413ceaef: mov rdi, r14
    rdi = v13699;

    // 0x1413ceb03: mov rbx, rsi
    rbx = v13681;

    // 0x1413ceb06: xor rbx, r10
    rbx = v13728;

    // 0x1413ceb0d: mov rcx, rbx
    rcx = v13739;

    // 0x1413ceb14: mov r15, rbx
    r15 = v13739;

    // 0x1413ceb28: mov r8, rsi
    r8 = v13681;

    // 0x1413ceb2b: xor r8, r12
    r8 = v13768;

    // 0x1413ceb32: mov rcx, r8
    rcx = v13779;

    // 0x1413ceb39: mov r13, r8
    r13 = v13779;

    // 0x1413ceb55: mov r11, qword ptr [rbp - 0xe0]
    r11 = v12999;

    // 0x1413ceb72: xor rsi, rdx
    rsi = v13874;

    // 0x1413ceb79: mov rcx, rsi
    rcx = v13883;

    // 0x1413ceb80: mov r11, rsi
    r11 = v13883;

    // 0x1413ceb91: add rax, qword ptr [rbp - 0x10]
    rax = v13247;

    // 0x1413cebf6: mov rsi, qword ptr [rbp - 0x120]
    rsi = v13618;

    // 0x1413cec03: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v10261;

    // 0x1413cec1d: mov r9, qword ptr [rbp - 0x78]
    r9 = v4750;

    // 0x1413cec31: mov r8, rdx
    r8 = v14089;

    // 0x1413cec88: mov rcx, rdi
    rcx = v14060;

    // 0x1413cecc1: mov r8, r9
    r8 = v14352;

    // 0x1413cecc4: xor r8, rcx
    r8 = v14359;

    // 0x1413ceccb: mov rcx, r8
    rcx = v14370;

    // 0x1413cecd2: mov rdi, r8
    rdi = v14370;

    // 0x1413cece6: mov rbx, r9
    rbx = v14352;

    // 0x1413cece9: xor rbx, rcx
    rbx = v14399;

    // 0x1413cecf0: mov rcx, rbx
    rcx = v14410;

    // 0x1413cecf7: mov r14, rbx
    r14 = v14410;

    // 0x1413ced0b: mov r11, r9
    r11 = v14352;

    // 0x1413ced0e: xor r11, rcx
    r11 = v14439;

    // 0x1413ced15: mov rcx, r11
    rcx = v14450;

    // 0x1413ced1c: mov r12, r11
    r12 = v14450;

    // 0x1413ced30: xor r9, r13
    r9 = v14479;

    // 0x1413ced37: mov rcx, r9
    rcx = v14488;

    // 0x1413ced3e: mov rdx, r9
    rdx = v14488;

    // 0x1413ced61: mov rsi, qword ptr [rbp - 0x120]
    rsi = v13618;

    // 0x1413ced86: mov rsi, qword ptr [rbp - 0x10]
    rsi = v13921;

    // 0x1413ced8d: or rsi, rax
    rsi = v14589;

    // 0x1413cee04: mov r11, qword ptr [rbp - 0x198]
    r11 = v14291;

    // 0x1413cee11: mov r10, qword ptr [rbp - 0xa0]
    r10 = v10261;

    // 0x1413cee25: mov rdx, qword ptr [rbp - 0x228]
    rdx = v14309;

    // 0x1413cee36: mov r9, qword ptr [rbp - 0x78]
    r9 = v4750;

    // 0x1413cee4a: mov r8, rsi
    r8 = v14773;

    // 0x1413ceeb1: mov r15, r11
    r15 = v14732;

    // 0x1413ceee3: mov rdi, rdx
    rdi = v15063;

    // 0x1413ceee6: xor rdi, rcx
    rdi = v15070;

    // 0x1413ceeed: mov rcx, rdi
    rcx = v15081;

    // 0x1413ceef4: mov r8, rdi
    r8 = v15081;

    // 0x1413cef08: mov r11, rdx
    r11 = v15063;

    // 0x1413cef0b: xor r11, r10
    r11 = v15110;

    // 0x1413cef12: mov rcx, r11
    rcx = v15121;

    // 0x1413cef19: mov r9, r11
    r9 = v15121;

    // 0x1413cef2d: mov r14, rdx
    r14 = v15063;

    // 0x1413cef30: xor r14, rbx
    r14 = v15150;

    // 0x1413cef37: mov rcx, r14
    rcx = v15161;

    // 0x1413cef3e: mov r15, r14
    r15 = v15161;

    // 0x1413cef55: xor rdx, r13
    rdx = v15192;

    // 0x1413cef5c: mov rcx, rdx
    rcx = v15201;

    // 0x1413cef63: mov rax, rdx
    rax = v15201;

    // 0x1413cef7b: mov r12, qword ptr [rbp - 0x10]
    r12 = v14607;

    // 0x1413cef82: or r12, rsi
    r12 = v15230;

    // 0x1413cefde: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v10261;

    // 0x1413ceff7: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4750;

    // 0x1413cf007: mov r8, rdx
    r8 = v15386;

    // 0x1413cf09c: or r12, rax
    r12 = v15647;

    // 0x1413cf0ad: mov r10, qword ptr [rbp - 0xb8]
    r10 = v2947;

    // 0x1413cf0be: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v4737;

    // 0x1413cf0f5: mov rax, rbx
    rax = v15692;

    // 0x1413cf102: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3570;

    // 0x1413cf106: imul rsi, rcx
    rsi = v15714;

    // 0x1413cf10d: imul rdx, rcx
    rdx = v15741;

    // 0x1413cf114: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4724;

    // 0x1413cf118: mov r15, rcx
    r15 = v15787;

    // 0x1413cf13b: mov rax, qword ptr [rbp - 0xd8]
    rax = v2996;

    // 0x1413cf142: imul rsi, rax
    rsi = v15767;

    // 0x1413cf14d: imul rdx, rax
    rdx = v15779;

    // 0x1413cf169: mov r14, rbx
    r14 = v15878;

    // 0x1413cf172: mov rax, qword ptr [rbp - 0xa8]
    rax = v3745;

    // 0x1413cf18e: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3776;

    // 0x1413cf192: mov r8, rdi
    r8 = v15916;

    // 0x1413cf195: xor r8, rcx
    r8 = t93;

    // 0x1413cf198: imul r8, rcx
    r8 = t94;

    // 0x1413cf1a3: mov rcx, r8
    rcx = v15927;

    // 0x1413cf1a6: shr rcx, 0x3c
    rcx = t95;

    // 0x1413cf1aa: shr r8, 0x20
    r8 = t96;

    // 0x1413cf1ae: shr r8, cl
    r8 = t97;

    // 0x1413cf1bb: mov rdx, rdi
    rdx = v15916;

    // 0x1413cf1be: xor rdx, rcx
    rdx = t98;

    // 0x1413cf1c1: imul rdx, rcx
    rdx = t99;

    // 0x1413cf1cc: mov rcx, rdx
    rcx = v15976;

    // 0x1413cf1cf: shr rcx, 0x3c
    rcx = t100;

    // 0x1413cf1d3: shr rdx, 0x20
    rdx = t101;

    // 0x1413cf1d7: shr rdx, cl
    rdx = t102;

    // 0x1413cf1eb: mov r9, rdi
    r9 = v15916;

    // 0x1413cf1ee: xor r9, rcx
    r9 = t103;

    // 0x1413cf1f1: imul r9, rcx
    r9 = t104;

    // 0x1413cf1f5: mov rcx, r9
    rcx = v16036;

    // 0x1413cf1f8: shr rcx, 0x3c
    rcx = t105;

    // 0x1413cf1fc: mov rdx, r9
    rdx = v16036;

    // 0x1413cf1ff: shr rdx, 0x20
    rdx = t106;

    // 0x1413cf203: shr rdx, cl
    rdx = t107;

    // 0x1413cf210: xor rdi, rax
    rdi = t108;

    // 0x1413cf213: imul rdi, rax
    rdi = t109;

    // 0x1413cf217: mov rcx, rdi
    rcx = v16074;

    // 0x1413cf21a: shr rcx, 0x3c
    rcx = t110;

    // 0x1413cf21e: mov rax, rdi
    rax = v16074;

    // 0x1413cf221: shr rax, 0x20
    rax = t111;

    // 0x1413cf225: shr rax, cl
    rax = t112;

    // 0x1413cf228: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4104;

    // 0x1413cf267: add r11, rcx
    r11 = v16125;

    // 0x1413cf26a: mov r12, qword ptr [rbp - 0x28]
    r12 = v3570;

    // 0x1413cf26e: imul r13, r12
    r13 = v16152;

    // 0x1413cf275: imul r11, qword ptr [rbp - 0x118]
    r11 = v16164;

    // 0x1413cf280: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4724;

    // 0x1413cf284: mov rcx, qword ptr [rbp - 8]
    rcx = v15860;

    // 0x1413cf28e: imul r13, qword ptr [rbp - 0xd8]
    r13 = v16190;

    // 0x1413cf2f4: imul rbx, r12
    rbx = v16314;

    // 0x1413cf300: add r14, rcx
    r14 = v16287;

    // 0x1413cf306: mov r15, qword ptr [rbp - 0x118]
    r15 = v3028;

    // 0x1413cf30d: imul r14, r15
    r14 = v16330;

    // 0x1413cf314: mov rcx, r13
    rcx = v16270;

    // 0x1413cf31d: mov r13, qword ptr [rbp - 0xd8]
    r13 = v2996;

    // 0x1413cf324: imul rbx, r13
    rbx = v16352;

    // 0x1413cf35c: imul rbx, r15
    rbx = v16431;

    // 0x1413cf397: imul r14, r13
    r14 = v16470;

    // 0x1413cf3a5: xor r8, qword ptr [rbp - 0x290]
    r8 = t113;

    // 0x1413cf3b6: imul r8, rcx
    r8 = t114;

    // 0x1413cf3ba: mov r12, qword ptr [rbp - 0xa8]
    r12 = v16007;

    // 0x1413cf3c1: xor r12, qword ptr [rbp - 0x288]
    r12 = t115;

    // 0x1413cf3d2: imul r12, rcx
    r12 = t116;

    // 0x1413cf3d6: xor rdx, r9
    rdx = t117;

    // 0x1413cf3e3: imul rdx, rcx
    rdx = t118;

    // 0x1413cf3e7: xor rdx, r8
    rdx = t119;

    // 0x1413cf3f4: xor rcx, rdx
    rcx = t120;

    // 0x1413cf3f7: xor rax, rdi
    rax = t121;

    // 0x1413cf404: imul rax, rdx
    rax = t122;

    // 0x1413cf408: xor rax, r8
    rax = t123;

    // 0x1413cf415: xor rsi, rax
    rsi = t124;

    // 0x1413cf418: xor r12, r8
    r12 = t125;

    // 0x1413cf42c: add rbx, r12
    rbx = t126;

    // 0x1413cf431: or rsi, rcx
    rsi = t127;

    // 0x1413cf434: sete al
    rax = t128;

    // 0x1413cf444: mov r14, qword ptr [rbp - 0x30]
    r14 = v3776;

    // 0x1413cf448: mov rsi, r14
    rsi = v16666;

    // 0x1413cf44b: xor rsi, rax
    rsi = t129;

    // 0x1413cf44e: imul rsi, rax
    rsi = t130;

    // 0x1413cf452: mov rcx, rsi
    rcx = v16677;

    // 0x1413cf455: shr rcx, 0x3c
    rcx = t131;

    // 0x1413cf459: mov rdi, rsi
    rdi = v16677;

    // 0x1413cf45c: shr rdi, 0x20
    rdi = t132;

    // 0x1413cf460: shr rdi, cl
    rdi = t133;

    // 0x1413cf463: xor rdi, rsi
    rdi = t134;

    // 0x1413cf466: imul rdi, rax
    rdi = t135;

    // 0x1413cf46a: xor rdi, r8
    rdi = t136;

    // 0x1413cf47d: sete r13b
    r13 = t137;

    // 0x1413cf48b: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3464;

    // 0x1413cf48f: xor rdx, rax
    rdx = v16743;

    // 0x1413cf496: mov rcx, rdx
    rcx = v16754;

    // 0x1413cf49d: mov r11, rdx
    r11 = v16754;

    // 0x1413cf4b1: mov r8, r14
    r8 = v16666;

    // 0x1413cf4b4: xor r8, rax
    r8 = t138;

    // 0x1413cf4b7: imul r8, rax
    r8 = t139;

    // 0x1413cf4bb: mov rcx, r8
    rcx = v16794;

    // 0x1413cf4be: shr rcx, 0x3c
    rcx = t140;

    // 0x1413cf4c2: mov rdi, r8
    rdi = v16794;

    // 0x1413cf4c5: shr rdi, 0x20
    rdi = t141;

    // 0x1413cf4c9: shr rdi, cl
    rdi = t142;

    // 0x1413cf4d6: xor r14, rax
    r14 = t143;

    // 0x1413cf4d9: imul r14, rax
    r14 = t144;

    // 0x1413cf4dd: mov rcx, r14
    rcx = v16832;

    // 0x1413cf4e0: shr rcx, 0x3c
    rcx = t145;

    // 0x1413cf4e4: mov r9, r14
    r9 = v16832;

    // 0x1413cf4e7: shr r9, 0x20
    r9 = t146;

    // 0x1413cf4eb: shr r9, cl
    r9 = t147;

    // 0x1413cf4f8: mov r15, qword ptr [rbp - 0x38]
    r15 = v3114;

    // 0x1413cf4fc: xor r15, rax
    r15 = v16861;

    // 0x1413cf507: mov rcx, r15
    rcx = v16872;

    // 0x1413cf515: mov cl, byte ptr [rbp - 0x19]
    rcx = t148;

    // 0x1413cf518: and cl, byte ptr [rbp - 0x260]
    rcx = t149;

    // 0x1413cf51e: mov rax, qword ptr [rbp - 0x118]
    rax = v3028;

    // 0x1413cf525: and cl, al
    rcx = t150;

    // 0x1413cf527: movzx r10d, cl
    r10 = t151;

    // 0x1413cf52b: movsd xmm0, qword ptr [rbp - 0x10]
    zmm0 = 0x0;

    // 0x1413cf538: movlhps xmm1, xmm0
    zmm1 = 0x0;

    // 0x1413cf53b: mov r12, qword ptr [rbp - 0x140]
    r12 = v5216;

    // 0x1413cf542: mov rcx, qword ptr [rbp - 0x168]
    rcx = v4982;

    // 0x1413cf54e: and r13d, dword ptr [rbp - 0x28]
    r13 = t152;

    // 0x1413cf56a: imul rbx, r13
    rbx = t153;

    // 0x1413cf575: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2947;

    // 0x1413cf585: mov rdx, rax
    rdx = v16919;

    // 0x1413cf592: sub rsi, rbx
    rsi = t154;

    // 0x1413cf595: imul rsi, rcx
    rsi = v17028;

    // 0x1413cf599: add rsi, rbx
    rsi = t155;

    // 0x1413cf59c: sub r11, rsi
    r11 = t156;

    // 0x1413cf5a9: add rcx, r11
    rcx = t157;

    // 0x1413cf5ac: xor rdi, r8
    rdi = t158;

    // 0x1413cf5b9: imul rdi, rax
    rdi = t159;

    // 0x1413cf5bd: xor rdi, qword ptr [rbp - 0xc0]
    rdi = t160;

    // 0x1413cf5cb: mov rax, qword ptr [rbp - 0x88]
    rax = v16105;

    // 0x1413cf5df: add rcx, rsi
    rcx = v17040;

    // 0x1413cf5e2: sub rdi, rcx
    rdi = t161;

    // 0x1413cf5ef: add rdx, rdi
    rdx = t162;

    // 0x1413cf5f2: xor r9, r14
    r9 = t163;

    // 0x1413cf5ff: imul r9, rax
    r9 = t164;

    // 0x1413cf603: xor r9, qword ptr [rbp - 0xf0]
    r9 = t165;

    // 0x1413cf60a: and r10d, dword ptr [rbp - 0xe4]
    r10 = t166;

    // 0x1413cf618: imul rdx, r10
    rdx = t167;

    // 0x1413cf61c: lea rdi, [rcx + rdx]
    rdi = t168;

    // 0x1413cf62a: sub rax, rdi
    rax = t169;

    // 0x1413cf62d: imul rax, qword ptr [rbp - 0x1a8]
    rax = v17194;

    // 0x1413cf635: sub r9, rcx
    r9 = t170;

    // 0x1413cf638: sub r9, rdx
    r9 = t171;

    // 0x1413cf63b: sub r9, rax
    r9 = t172;

    // 0x1413cf648: add rsi, r9
    rsi = t173;

    // 0x1413cf664: sub r15, rcx
    r15 = t174;

    // 0x1413cf667: sub r15, rdx
    r15 = t175;

    // 0x1413cf66a: mov r10, qword ptr [rbp - 0x180]
    r10 = v4497;

    // 0x1413cf671: imul rsi, r10
    rsi = t176;

    // 0x1413cf675: sub r15, rax
    r15 = t177;

    // 0x1413cf678: sub r15, rsi
    r15 = t178;

    // 0x1413cf685: add rcx, r15
    rcx = t179;

    // 0x1413cf688: add rdi, qword ptr [rbp - 0x268]
    rdi = t180;

    // 0x1413cf68f: add rdi, rax
    rdi = t181;

    // 0x1413cf692: add rdi, rsi
    rdi = t182;

    // 0x1413cf695: imul rcx, qword ptr [rbp - 0xd0]
    rcx = v17300;

    // 0x1413cf6a7: add rdi, rax
    rdi = t183;

    // 0x1413cf6aa: add rdi, rcx
    rdi = t184;

    // 0x1413cf6b4: lea rax, [r12 + 0x10]
    rax = t185;

    // 0x1413cf6c3: and rax, rcx
    rax = t186;

    // 0x1413cf6cd: mov rcx, qword ptr [rbp - 0x138]
    rcx = v15828;

    // 0x1413cf6d8: mov r11, qword ptr [rbp - 0x100]
    r11 = v4791;

    // 0x1413cf6df: mov r14, qword ptr [rbp - 0x148]
    r14 = v4709;

    // 0x1413cf6e6: sub r14, r11
    r14 = t187;

    // 0x1413cf6e9: imul r13, r14
    r13 = t188;

    // 0x1413cf6ed: mov rdi, r12
    rdi = v16938;

    // 0x1413cf6f0: mov r15, r12
    r15 = v16938;

    // 0x1413cf6f3: shr rdi, 0x25
    rdi = t189;

    // 0x1413cf6fb: adc edi, 0
    rdi = t190;

    // 0x1413cf6fe: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v2947;

    // 0x1413cf70d: mov r8, rdx
    r8 = v17380;

    // 0x1413cf71a: mov rbx, qword ptr [rbp - 0x18]
    rbx = v15843;

    // 0x1413cf733: mov rbx, qword ptr [rbp - 8]
    rbx = v16222;

    // 0x1413cf73b: shl rdi, 0x25
    rdi = t191;

    // 0x1413cf73f: or rdi, rax
    rdi = t192;

    // 0x1413cf74c: imul rbx, rdi
    rbx = t193;

    // 0x1413cf750: lea rax, [r11 + r13]
    rax = t194;

    // 0x1413cf754: sub rbx, rax
    rbx = t195;

    // 0x1413cf757: imul rbx, qword ptr [rbp - 0xc8]
    rbx = v17503;

    // 0x1413cf75f: add r13, rbx
    r13 = t196;

    // 0x1413cf762: sub r14, r13
    r14 = t197;

    // 0x1413cf765: mov rsi, r9
    rsi = v17479;

    // 0x1413cf768: mov r12, r9
    r12 = v17479;

    // 0x1413cf772: sub rsi, rax
    rsi = t198;

    // 0x1413cf775: sub rsi, rbx
    rsi = t199;

    // 0x1413cf778: mov rdi, r15
    rdi = v17400;

    // 0x1413cf77b: sub rdi, rax
    rdi = t200;

    // 0x1413cf77e: sub rdi, rbx
    rdi = t201;

    // 0x1413cf781: sub r8, rax
    r8 = t198;

    // 0x1413cf784: sub r8, rbx
    r8 = t202;

    // 0x1413cf787: add rbx, rax
    rbx = t203;

    // 0x1413cf792: sub rdi, rsi
    rdi = v17572;

    // 0x1413cf795: mov rax, r14
    rax = v17523;

    // 0x1413cf798: sub rax, rsi
    rax = v17616;

    // 0x1413cf79b: sub r8, rsi
    r8 = v17588;

    // 0x1413cf79e: add rbx, rsi
    rbx = v17596;

    // 0x1413cf7a1: imul rdi, qword ptr [rbp - 0xc0]
    rdi = t204;

    // 0x1413cf7a9: sub rax, rdi
    rax = t205;

    // 0x1413cf7ac: sub r8, rdi
    r8 = t206;

    // 0x1413cf7af: add rbx, rdi
    rbx = t207;

    // 0x1413cf7b2: imul rax, qword ptr [rbp - 0x258]
    rax = t208;

    // 0x1413cf7ba: sub r8, rax
    r8 = t209;

    // 0x1413cf7bd: add rbx, rax
    rbx = t210;

    // 0x1413cf7c0: mov r13, qword ptr [rbp - 0xd0]
    r13 = v4517;

    // 0x1413cf7c7: imul r8, r13
    r8 = v17674;

    // 0x1413cf7cb: add rbx, r8
    rbx = t211;

    // 0x1413cf7e3: mov r9, qword ptr [rbp - 0x160]
    r9 = v4711;

    // 0x1413cf7ea: imul rsi, r9
    rsi = t212;

    // 0x1413cf7ee: mov rbx, qword ptr [rbp - 0x188]
    rbx = v4638;

    // 0x1413cf7f5: mov r11, rbx
    r11 = v17725;

    // 0x1413cf7f8: imul r11, r9
    r11 = t213;

    // 0x1413cf80a: imul r8, r11
    r8 = t214;

    // 0x1413cf80e: add r8, rsi
    r8 = t215;

    // 0x1413cf811: imul r9, rdi
    r9 = t216;

    // 0x1413cf815: imul r11, rax
    r11 = t217;

    // 0x1413cf819: add r11, r9
    r11 = t218;

    // 0x1413cf81c: add r11, r12
    r11 = v17757;

    // 0x1413cf81f: imul r11, r13
    r11 = v17765;

    // 0x1413cf823: add r11, r8
    r11 = t219;

    // 0x1413cf830: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2966;

    // 0x1413cf834: or rsi, r10
    rsi = v17276;

    // 0x1413cf837: or rsi, r13
    rsi = t220;

    // 0x1413cf83a: or rsi, rcx
    rsi = v17812;

    // 0x1413cf84b: imul rax, rsi
    rax = t221;

    // 0x1413cf859: add rcx, rax
    rcx = t222;

    // 0x1413cf85c: imul rcx, qword ptr [rbp - 0x48]
    rcx = t223;

    // 0x1413cf876: mov rax, qword ptr [rbp - 0x170]
    rax = v4765;

    // 0x1413cf87d: imul rcx, rax
    rcx = t224;

    // 0x1413cf881: imul rbx, rax
    rbx = t225;

    // 0x1413cf893: imul rsi, rbx
    rsi = t226;

    // 0x1413cf897: add rsi, rcx
    rsi = t227;

    // 0x1413cf89a: imul rax, rdi
    rax = t228;

    // 0x1413cf89e: mov rcx, rdx
    rcx = v17380;

    // 0x1413cf8be: and r9, r10
    r9 = v17924;

    // 0x1413cf8e1: mov r9, qword ptr [rbp - 0x70]
    r9 = v3464;

    // 0x1413cf8e5: mov r10, r9
    r10 = v17983;

    // 0x1413cf8e8: xor r10, r15
    r10 = v17981;

    // 0x1413cf8ef: mov rcx, r10
    rcx = v17994;

    // 0x1413cf8f6: mov r12, r10
    r12 = v17994;

    // 0x1413cf90a: xor r9, r14
    r9 = v18023;

    // 0x1413cf911: mov rcx, r9
    rcx = v18032;

    // 0x1413cf918: mov rdi, r9
    rdi = v18032;

    // 0x1413cf922: mov r11, qword ptr [rbp - 0x1a8]
    r11 = v4537;

    // 0x1413cf942: imul rbx, r13
    rbx = t229;

    // 0x1413cf946: add rbx, rax
    rbx = t230;

    // 0x1413cf949: add rbx, rdx
    rbx = v18088;

    // 0x1413cf950: add rbx, r8
    rbx = v18096;

    // 0x1413cf953: mov r13, qword ptr [rbp - 0xd0]
    r13 = v4517;

    // 0x1413cf95a: imul rbx, r13
    rbx = v18111;

    // 0x1413cf95e: add rbx, rsi
    rbx = t231;

    // 0x1413cf976: mov rax, r12
    rax = v18151;

    // 0x1413cf989: mov r8, qword ptr [rbp - 0x178]
    r8 = v2794;

    // 0x1413cf9a8: mov r10, qword ptr [rbp - 0xc8]
    r10 = v17006;

    // 0x1413cf9af: imul rax, r10
    rax = v18192;

    // 0x1413cf9b3: add r9, rax
    r9 = v18196;

    // 0x1413cf9d0: imul rdx, r10
    rdx = v18226;

    // 0x1413cf9d4: add rdx, r8
    rdx = v18228;

    // 0x1413cf9df: add rdx, rsi
    rdx = v18232;

    // 0x1413cf9e2: sub r9, rsi
    r9 = v18200;

    // 0x1413cf9e5: sub rax, rsi
    rax = v18196;

    // 0x1413cf9e8: mov r10, qword ptr [rbp - 0xc0]
    r10 = v17168;

    // 0x1413cf9ef: imul r9, r10
    r9 = t232;

    // 0x1413cf9f3: add rdx, r9
    rdx = t233;

    // 0x1413cf9f6: sub rax, r9
    rax = t234;

    // 0x1413cfa07: mov r9, r8
    r9 = v18184;

    // 0x1413cfa0a: add rsi, rax
    rsi = v18282;

    // 0x1413cfa0d: imul rsi, r11
    rsi = v18298;

    // 0x1413cfa11: add rdx, rsi
    rdx = t235;

    // 0x1413cfa14: sub rax, rsi
    rax = t236;

    // 0x1413cfa21: mov r11, qword ptr [rbp - 0xb8]
    r11 = v2947;

    // 0x1413cfa2b: add rsi, rax
    rsi = t237;

    // 0x1413cfa2e: mov r8, qword ptr [rbp - 0x180]
    r8 = v4497;

    // 0x1413cfa35: imul rax, r8
    rax = t238;

    // 0x1413cfa39: add rdx, rax
    rdx = t239;

    // 0x1413cfa3c: add rax, r9
    rax = v18347;

    // 0x1413cfa3f: sub rsi, rax
    rsi = t240;

    // 0x1413cfa4c: add r9, rsi
    r9 = t241;

    // 0x1413cfa4f: imul r9, r13
    r9 = v18377;

    // 0x1413cfa53: add r9, rdx
    r9 = t242;

    // 0x1413cfa5d: mov rdx, r13
    rdx = v18119;

    // 0x1413cfa60: or rdx, r8
    rdx = t243;

    // 0x1413cfa63: or rdx, r10
    rdx = t244;

    // 0x1413cfa66: or rdx, rcx
    rdx = t245;

    // 0x1413cfa69: mov rax, qword ptr [rbp - 0x100]
    rax = v4791;

    // 0x1413cfa70: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v17479;

    // 0x1413cfa77: sub rax, rcx
    rax = v18431;

    // 0x1413cfa7a: imul rdx, rax
    rdx = t246;

    // 0x1413cfa7e: mov rsi, rdx
    rsi = v18443;

    // 0x1413cfa8b: imul rax, qword ptr [rbp - 0x40]
    rax = t247;

    // 0x1413cfa9a: add rdx, rax
    rdx = t248;

    // 0x1413cfa9d: imul rdx, qword ptr [rbp - 0x30]
    rdx = t249;

    // 0x1413cfaac: add rsi, rcx
    rsi = v18447;

    // 0x1413cfac5: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4910;

    // 0x1413cfaf2: mov rdi, qword ptr [rbp - 0x2a8]
    rdi = v5307;

    // 0x1413cfafe: mov rsi, rdx
    rsi = v18567;

    // 0x1413cfb06: mov r9, rax
    r9 = v18614;

    // 0x1413cfb2f: mov rsi, qword ptr [rbp - 0x2c0]
    rsi = v5298;

    // 0x1413cfb90: mov r11, r13
    r11 = v18816;

    // 0x1413cfb9a: mov rcx, r11
    rcx = v18834;

    // 0x1413cfba1: mov r10, r11
    r10 = v18834;

    // 0x1413cfbb5: mov r9, r13
    r9 = v18816;

    // 0x1413cfbbf: mov rcx, r9
    rcx = v18874;

    // 0x1413cfbc6: mov r8, r9
    r8 = v18874;

    // 0x1413cfbda: mov rdi, r13
    rdi = v18816;

    // 0x1413cfbe4: mov rcx, rdi
    rcx = v18914;

    // 0x1413cfbeb: mov rdx, rdi
    rdx = v18914;

    // 0x1413cfc0f: mov r15, qword ptr [rbp - 0x2a0]
    r15 = v5476;

    // 0x1413cfc39: mov rcx, r13
    rcx = v19031;

    // 0x1413cfc40: mov rax, r13
    rax = v19031;

    // 0x1413cfce0: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4910;

    // 0x1413cfcf8: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5408;

    // 0x1413cfd07: mov r8, qword ptr [rbp - 0x2b0]
    r8 = v5952;

    // 0x1413cfd12: mov rax, qword ptr [rbp - 0x40]
    rax = v18612;

    // 0x1413cfd23: mov rdx, qword ptr [rbp - 0x38]
    rdx = v18614;

    // 0x1413cfd29: mov rsi, qword ptr [rbp - 0x2d0]
    rsi = v5941;

    // 0x1413cfd35: mov rdi, rsi
    rdi = v19349;

    // 0x1413cfd81: mov rdi, rdx
    rdi = v19461;

    // 0x1413cfd8b: mov rcx, rdi
    rcx = v19479;

    // 0x1413cfd92: mov r13, rdi
    r13 = v19479;

    // 0x1413cfda6: mov r8, rdx
    r8 = v19461;

    // 0x1413cfdb0: mov rcx, r8
    rcx = v19519;

    // 0x1413cfdb7: mov rbx, r8
    rbx = v19519;

    // 0x1413cfdcb: mov r11, rdx
    r11 = v19461;

    // 0x1413cfdd5: mov rcx, r11
    rcx = v19559;

    // 0x1413cfddc: mov r15, r11
    r15 = v19559;

    // 0x1413cfdf7: mov rcx, rdx
    rcx = v19597;

    // 0x1413cfdfe: mov r10, rdx
    r10 = v19597;

    // 0x1413cfe10: mov r9, qword ptr [rbp - 0x368]
    r9 = v6100;

    // 0x1413cfead: mov rax, qword ptr [rbp - 8]
    rax = v19219;

    // 0x1413cfeb1: mov rdx, qword ptr [rbp - 0x110]
    rdx = v5408;

    // 0x1413cfed6: mov rax, qword ptr [rbp - 0x1f8]
    rax = v6277;

    // 0x1413cfee5: mov r8, qword ptr [rbp - 0x2b8]
    r8 = v6643;

    // 0x1413cfef0: mov rcx, qword ptr [rbp - 0x40]
    rcx = v18612;

    // 0x1413cff00: mov rdi, qword ptr [rbp - 0x2d8]
    rdi = v6623;

    // 0x1413cff07: mov rax, qword ptr [rbp - 0x38]
    rax = v18614;

    // 0x1413cff35: mov rdi, qword ptr [rbp - 0x80]
    rdi = v6773;

    // 0x1413cff76: mov rax, rdi
    rax = v20127;

    // 0x1413cff80: mov rcx, rax
    rcx = v20145;

    // 0x1413cff87: mov r13, rax
    r13 = v20145;

    // 0x1413cff9b: mov r9, rdi
    r9 = v20127;

    // 0x1413cffa5: mov rcx, r9
    rcx = v20185;

    // 0x1413cffac: mov rbx, r9
    rbx = v20185;

    // 0x1413cffc0: mov r14, rdi
    r14 = v20127;

    // 0x1413cffca: mov rcx, r14
    rcx = v20225;

    // 0x1413cffd1: mov r15, r14
    r15 = v20225;

    // 0x1413cffec: mov rcx, rdi
    rcx = v20263;

    // 0x1413cfff3: mov r12, rdi
    r12 = v20263;

    // 0x1413d0062: mov rax, qword ptr [rbp - 0x80]
    rax = v6773;

    // 0x1413d0077: mov rax, qword ptr [rbp - 8]
    rax = v19219;

    // 0x1413d007b: mov rdx, qword ptr [rbp - 0x1f8]
    rdx = v6277;

    // 0x1413d0099: mov rcx, qword ptr [rbp - 0x30]
    rcx = v19882;

    // 0x1413d00a9: mov rax, qword ptr [rbp - 0x208]
    rax = v6868;

    // 0x1413d00b5: mov r8, qword ptr [rbp - 0x2c8]
    r8 = v7319;

    // 0x1413d00c0: mov rcx, qword ptr [rbp - 0x40]
    rcx = v18612;

    // 0x1413d00cd: mov rdi, qword ptr [rbp - 0x2e8]
    rdi = v7308;

    // 0x1413d00d4: mov rax, qword ptr [rbp - 0x38]
    rax = v18614;

    // 0x1413d0127: mov rdi, rdx
    rdi = v20702;

    // 0x1413d0131: mov rcx, rdi
    rcx = v20720;

    // 0x1413d0138: mov r12, rdi
    r12 = v20720;

    // 0x1413d014c: mov r8, rdx
    r8 = v20702;

    // 0x1413d0156: mov rcx, r8
    rcx = v20760;

    // 0x1413d015d: mov r9, r8
    r9 = v20760;

    // 0x1413d0171: mov rbx, rdx
    rbx = v20702;

    // 0x1413d017b: mov rcx, rbx
    rcx = v20800;

    // 0x1413d0182: mov r14, rbx
    r14 = v20800;

    // 0x1413d019d: mov rcx, rdx
    rcx = v20838;

    // 0x1413d01a4: mov r10, rdx
    r10 = v20838;

    // 0x1413d01b3: mov r11, qword ptr [rbp - 0x390]
    r11 = v7438;

    // 0x1413d024d: mov rax, qword ptr [rbp - 8]
    rax = v19219;

    // 0x1413d0251: mov rdx, qword ptr [rbp - 0x208]
    rdx = v6868;

    // 0x1413d026e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v20507;

    // 0x1413d027d: mov rcx, qword ptr [rbp - 0x218]
    rcx = v7622;

    // 0x1413d0289: mov rsi, qword ptr [rbp - 0x2e0]
    rsi = v7947;

    // 0x1413d0294: mov rax, qword ptr [rbp - 0x40]
    rax = v18612;

    // 0x1413d02a5: mov rdx, qword ptr [rbp - 0x38]
    rdx = v18614;

    // 0x1413d02ab: mov rdi, qword ptr [rbp - 0x310]
    rdi = v8006;

    // 0x1413d0300: mov rsi, rdx
    rsi = v21327;

    // 0x1413d030a: mov rcx, rsi
    rcx = v21345;

    // 0x1413d0311: mov r10, rsi
    r10 = v21345;

    // 0x1413d0325: mov r8, rdx
    r8 = v21327;

    // 0x1413d032f: mov rcx, r8
    rcx = v21385;

    // 0x1413d0336: mov r9, r8
    r9 = v21385;

    // 0x1413d034a: mov rbx, rdx
    rbx = v21327;

    // 0x1413d0354: mov rcx, rbx
    rcx = v21425;

    // 0x1413d035b: mov r15, rbx
    r15 = v21425;

    // 0x1413d036e: mov r13, qword ptr [rbp - 0x388]
    r13 = v8118;

    // 0x1413d0399: mov rcx, rdx
    rcx = v21513;

    // 0x1413d03a0: mov rax, rdx
    rax = v21513;

    // 0x1413d042e: mov rax, qword ptr [rbp - 8]
    rax = v19219;

    // 0x1413d0432: mov rdx, qword ptr [rbp - 0x218]
    rdx = v7622;

    // 0x1413d0452: mov rax, qword ptr [rbp - 0x200]
    rax = v8295;

    // 0x1413d0469: mov rcx, qword ptr [rbp - 0x40]
    rcx = v18612;

    // 0x1413d0476: mov rsi, qword ptr [rbp - 0x340]
    rsi = v8641;

    // 0x1413d047d: mov rax, qword ptr [rbp - 0x38]
    rax = v18614;

    // 0x1413d04d0: mov rsi, r10
    rsi = v21944;

    // 0x1413d04e4: mov rcx, rsi
    rcx = v21962;

    // 0x1413d04eb: mov r12, rsi
    r12 = v21962;

    // 0x1413d04ff: mov r8, r10
    r8 = v21944;

    // 0x1413d0509: mov rcx, r8
    rcx = v22002;

    // 0x1413d0510: mov rbx, r8
    rbx = v22002;

    // 0x1413d0524: mov r11, r10
    r11 = v21944;

    // 0x1413d052e: mov rcx, r11
    rcx = v22042;

    // 0x1413d0535: mov r14, r11
    r14 = v22042;

    // 0x1413d0550: mov rcx, r10
    rcx = v22080;

    // 0x1413d0557: mov r13, r10
    r13 = v22080;

    // 0x1413d05fa: mov rax, qword ptr [rbp - 8]
    rax = v19219;

    // 0x1413d05fe: mov rdx, qword ptr [rbp - 0x200]
    rdx = v8295;

    // 0x1413d0621: mov rdx, qword ptr [rbp - 0x30]
    rdx = v21741;

    // 0x1413d0628: or rdx, rax
    rdx = v22356;

    // 0x1413d0632: mov rax, qword ptr [rbp - 0x210]
    rax = v9358;

    // 0x1413d0649: mov rcx, qword ptr [rbp - 0x40]
    rcx = v18612;

    // 0x1413d0659: mov rdi, qword ptr [rbp - 0x330]
    rdi = v9311;

    // 0x1413d0660: mov rax, qword ptr [rbp - 0x38]
    rax = v18614;

    // 0x1413d0696: xor sil, byte ptr [rbp - 0x10]
    rsi = 0x0;

    // 0x1413d06a3: xor r10b, al
    r10 = 0x1;

    // 0x1413d06d1: mov rax, rdi
    rax = v22619;

    // 0x1413d06db: mov rcx, rax
    rcx = v22637;

    // 0x1413d06e2: mov r13, rax
    r13 = v22637;

    // 0x1413d06ec: movabs r8, 0xe3669659ada911c7
    r8 = 0xe3669659ada911c7;

    // 0x1413d06f6: mov r9, rdi
    r9 = v22619;

    // 0x1413d06fc: imul r9, r8
    r9 = 0x2e9471034e49b375;

    // 0x1413d0700: mov rcx, r9
    rcx = v22677;

    // 0x1413d0707: mov rbx, r9
    rbx = v22677;

    // 0x1413d0711: movabs r11, 0x11dca73318bb9249
    r11 = 0x11dca73318bb9249;

    // 0x1413d071b: mov r14, rdi
    r14 = v22619;

    // 0x1413d0721: imul r14, r11
    r14 = 0xc18865dd270bb415;

    // 0x1413d0725: mov rcx, r14
    rcx = v22717;

    // 0x1413d072c: mov r15, r14
    r15 = v22717;

    // 0x1413d0736: movabs rdx, 0x488bbb2cb73234b3
    rdx = 0x488bbb2cb73234b3;

    // 0x1413d0743: imul rdi, rdx
    rdi = 0x39c38024cdd5a495;

    // 0x1413d0747: mov rcx, rdi
    rcx = v22755;

    // 0x1413d074e: mov r12, rdi
    r12 = v22755;

    // 0x1413d0765: imul r13, rax
    r13 = 0xebe7e2b16f0cf77c;

    // 0x1413d0770: xor rbx, r13
    rbx = 0x45b8c6f2e297404f;

    // 0x1413d0787: xor r15, r13
    r15 = 0x1c474fd537f1fc97;

    // 0x1413d0797: or rcx, rax
    rcx = 0xafedfeffd4f3f3fd;

    // 0x1413d07a1: xor r12, r13
    r12 = 0xd03ccef431c7e21f;

    // 0x1413d07b1: or rax, rcx
    rax = 0xbfeffeffdff3f3ff;

    // 0x140415860: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x58;
    *(uint64_t*)0x7fff001fee38 = 0x140415865;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t250;
    *(uint8_t*)0x7fff001fee4e = t251;
    *(uint8_t*)0x7fff001fee4d = t252;
    *(uint8_t*)0x7fff001fee4c = t253;
    *(uint8_t*)0x7fff001fee4b = t254;
    *(uint8_t*)0x7fff001fee4a = t255;
    *(uint8_t*)0x7fff001fee49 = t256;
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
    *(uint8_t*)0x7fff001fee77 = t257;
    *(uint8_t*)0x7fff001fee76 = t258;
    *(uint8_t*)0x7fff001fee75 = t259;
    *(uint8_t*)0x7fff001fee74 = t260;
    *(uint8_t*)0x7fff001fee73 = t261;
    *(uint8_t*)0x7fff001fee72 = t262;
    *(uint8_t*)0x7fff001fee71 = t263;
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
    *(uint8_t*)0x7fff001fee97 = t264;
    *(uint8_t*)0x7fff001fee96 = t265;
    *(uint8_t*)0x7fff001fee95 = t266;
    *(uint8_t*)0x7fff001fee94 = t267;
    *(uint8_t*)0x7fff001fee93 = t268;
    *(uint8_t*)0x7fff001fee92 = t269;
    *(uint8_t*)0x7fff001fee91 = t270;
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
    *(uint8_t*)0x7fff001feecf = t271;
    *(uint8_t*)0x7fff001feece = t272;
    *(uint8_t*)0x7fff001feecd = t273;
    *(uint8_t*)0x7fff001feecc = t274;
    *(uint8_t*)0x7fff001feecb = t275;
    *(uint8_t*)0x7fff001feeca = t276;
    *(uint8_t*)0x7fff001feec9 = t277;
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
    *(uint8_t*)0x7fff001fee27 = t278;
    *(uint8_t*)0x7fff001fee26 = t279;
    *(uint8_t*)0x7fff001fee25 = t280;
    *(uint8_t*)0x7fff001fee24 = t281;
    *(uint8_t*)0x7fff001fee23 = t282;
    *(uint8_t*)0x7fff001fee22 = t283;
    *(uint8_t*)0x7fff001fee21 = t284;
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
    *(uint8_t*)0x7fff001fef2f = t285;
    *(uint8_t*)0x7fff001fef2e = t286;
    *(uint8_t*)0x7fff001fef2d = t287;
    *(uint8_t*)0x7fff001fef2c = t288;
    *(uint8_t*)0x7fff001fef2b = t289;
    *(uint8_t*)0x7fff001fef2a = t290;
    *(uint8_t*)0x7fff001fef29 = t291;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t292;
    *(uint8_t*)0x7fff001fef3e = t293;
    *(uint8_t*)0x7fff001fef3d = t294;
    *(uint8_t*)0x7fff001fef3c = t295;
    *(uint8_t*)0x7fff001fef3b = t296;
    *(uint8_t*)0x7fff001fef3a = t297;
    *(uint8_t*)0x7fff001fef39 = t298;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t299;
    *(uint8_t*)0x7fff001fef46 = t300;
    *(uint8_t*)0x7fff001fef45 = t301;
    *(uint8_t*)0x7fff001fef44 = t302;
    *(uint8_t*)0x7fff001fef43 = t303;
    *(uint8_t*)0x7fff001fef42 = t304;
    *(uint8_t*)0x7fff001fef41 = t305;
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
    *(uint8_t*)0x7fff001fef67 = t306;
    *(uint8_t*)0x7fff001fef66 = t307;
    *(uint8_t*)0x7fff001fef65 = t308;
    *(uint8_t*)0x7fff001fef64 = t309;
    *(uint8_t*)0x7fff001fef63 = t310;
    *(uint8_t*)0x7fff001fef62 = t311;
    *(uint8_t*)0x7fff001fef61 = t312;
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
    *(uint8_t*)0x7fff001fef97 = t313;
    *(uint8_t*)0x7fff001fef96 = t314;
    *(uint8_t*)0x7fff001fef95 = t315;
    *(uint8_t*)0x7fff001fef94 = t316;
    *(uint8_t*)0x7fff001fef93 = t317;
    *(uint8_t*)0x7fff001fef92 = t318;
    *(uint8_t*)0x7fff001fef91 = t319;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t320;
    *(uint8_t*)0x7fff001fef9e = t321;
    *(uint8_t*)0x7fff001fef9d = t322;
    *(uint8_t*)0x7fff001fef9c = t323;
    *(uint8_t*)0x7fff001fef9b = t324;
    *(uint8_t*)0x7fff001fef9a = t325;
    *(uint8_t*)0x7fff001fef99 = t326;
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
    *(uint8_t*)0x7fff001fefb7 = t327;
    *(uint8_t*)0x7fff001fefb6 = t328;
    *(uint8_t*)0x7fff001fefb5 = t329;
    *(uint8_t*)0x7fff001fefb4 = t330;
    *(uint8_t*)0x7fff001fefb3 = t331;
    *(uint8_t*)0x7fff001fefb2 = t332;
    *(uint8_t*)0x7fff001fefb1 = t333;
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

    // 0x14041586f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1411b55fb: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xd8;
    *(uint8_t*)0x7fff001fee46 = 0xdc;
    *(uint8_t*)0x7fff001fee45 = 0xc6;
    *(uint8_t*)0x7fff001fee44 = 0xca;
    *(uint8_t*)0x7fff001fee43 = 0x3a;
    *(uint8_t*)0x7fff001fee42 = 0xfd;
    *(uint8_t*)0x7fff001fee41 = 0xfa;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1411b560c: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xdc;
    *(uint8_t*)0x7fff001fefde = 0x2d;
    *(uint8_t*)0x7fff001fefdd = 0xcf;
    *(uint8_t*)0x7fff001fefdc = 0x29;
    *(uint8_t*)0x7fff001fefdb = 0x47;
    *(uint8_t*)0x7fff001fefda = 0xf2;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1413ccb15: push rbp
    *(uint8_t*)0x7fff001fee37 = t306;
    *(uint8_t*)0x7fff001fee36 = t307;
    *(uint8_t*)0x7fff001fee35 = t308;
    *(uint8_t*)0x7fff001fee34 = t309;
    *(uint8_t*)0x7fff001fee33 = t310;
    *(uint8_t*)0x7fff001fee32 = t311;
    *(uint8_t*)0x7fff001fee31 = t312;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1413ccb3f: mov qword ptr [rbp - 0x178], rax
    *(uint64_t*)0x7fff001fecb8 = v2794;

    // 0x1413ccb7d: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0xfffffffffffffc00;

    // 0x1413ccb89: cmp rdx, r8
    *(bytes<0>*)<sym> = 0xffffffe000000400;

    // 0x1413ccb9c: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2927;

    // 0x1413ccbb4: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x11216bf34d3d03bb;

    // 0x1413ccbba: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2966;

    // 0x1413ccbca: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x11216bf34d3d03bc;

    // 0x1413ccbd3: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2996;

    // 0x1413ccbe6: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x7af52b8fc876ad7a;

    // 0x1413ccbec: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3028;

    // 0x1413ccbfd: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x7af52b8fc876ad79;

    // 0x1413ccc00: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0xdc;
    *(uint8_t*)0x7fff001fed7e = 0x2d;
    *(uint8_t*)0x7fff001fed7d = 0xcf;
    *(uint8_t*)0x7fff001fed7c = 0x29;
    *(uint8_t*)0x7fff001fed7b = 0x47;
    *(uint8_t*)0x7fff001fed7a = 0xf2;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2947;

    // 0x1413ccc6d: mov ecx, r14d
    *(bytes<0>*)<sym> = t334;

    // 0x1413ccc80: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3194;

    // 0x1413ccc88: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3207;

    // 0x1413ccc9b: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413ccca1: mov dword ptr [rbp - 0x1f0], edx
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint8_t*)0x7fff001fec40 = 0x1;
    *(uint32_t*)0x7fff001fec40 = 0x1;

    // 0x1413cccb4: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3114;

    // 0x1413cccdd: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v3170;

    // 0x1413cccf0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413cccfa: mov qword ptr [rbp - 0x3f0], rsi
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x0;
    *(uint8_t*)0x7fff001fea44 = 0x0;
    *(uint8_t*)0x7fff001fea43 = 0x0;
    *(uint8_t*)0x7fff001fea42 = 0x0;
    *(uint8_t*)0x7fff001fea41 = 0x0;
    *(uint64_t*)0x7fff001fea40 = v3354;

    // 0x1413ccd42: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413ccd48: mov dword ptr [rbp - 0x1ec], edx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x1;
    *(uint32_t*)0x7fff001fec44 = 0x1;

    // 0x1413ccdb2: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3570;

    // 0x1413ccdc6: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v3597;

    // 0x1413ccdde: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3464;

    // 0x1413cce0d: mov qword ptr [rbp - 0xc8], r11
    *(uint64_t*)0x7fff001fed68 = v3515;

    // 0x1413cce43: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3745;

    // 0x1413ccf0f: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t335;
    *(uint8_t*)0x7fff001fed76 = t336;
    *(uint8_t*)0x7fff001fed75 = t337;
    *(uint8_t*)0x7fff001fed74 = t338;
    *(uint8_t*)0x7fff001fed73 = t339;
    *(uint8_t*)0x7fff001fed72 = t340;
    *(uint8_t*)0x7fff001fed71 = t341;
    *(uint64_t*)0x7fff001fed70 = v3916;

    // 0x1413ccf31: mov dword ptr [rbp - 0xe4], ecx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = t342;
    *(uint32_t*)0x7fff001fed4c = t343;

    // 0x1413ccf49: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v4062;

    // 0x1413ccf5d: sete byte ptr [rbp - 0x19]
    *(uint8_t*)0x7fff001fee17 = t344;
    *(uint8_t*)0x7fff001fee17 = t344;

    // 0x1413ccf73: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4104;

    // 0x1413ccf84: mov qword ptr [rbp - 0x248], r12
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x7f;
    *(uint8_t*)0x7fff001febec = 0xff;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x1f;
    *(uint8_t*)0x7fff001febe9 = 0xee;
    *(uint64_t*)0x7fff001febe8 = v2673;

    // 0x1413ccff8: cmp r15, rcx
    *(bytes<0>*)<sym> = t345;

    // 0x1413ccfff: mov qword ptr [rbp - 0x3d0], rdi
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint64_t*)0x7fff001fea60 = v4267;

    // 0x1413cd013: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t346;
    *(uint8_t*)0x7fff001fee06 = t347;
    *(uint8_t*)0x7fff001fee05 = t348;
    *(uint8_t*)0x7fff001fee04 = t349;
    *(uint8_t*)0x7fff001fee03 = t350;
    *(uint8_t*)0x7fff001fee02 = t351;
    *(uint8_t*)0x7fff001fee01 = t352;
    *(uint64_t*)0x7fff001fee00 = v3776;

    // 0x1413cd039: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t353;
    *(uint8_t*)0x7fff001fed46 = t354;
    *(uint8_t*)0x7fff001fed45 = t355;
    *(uint8_t*)0x7fff001fed44 = t356;
    *(uint8_t*)0x7fff001fed43 = t357;
    *(uint8_t*)0x7fff001fed42 = t358;
    *(uint8_t*)0x7fff001fed41 = t359;
    *(uint64_t*)0x7fff001fed40 = v4228;

    // 0x1413cd04d: cmp r13, rcx
    *(bytes<0>*)<sym> = t360;

    // 0x1413cd054: mov dword ptr [rbp - 0x1e8], r15d
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = t361;
    *(uint32_t*)0x7fff001fec48 = t362;

    // 0x1413cd084: mov ecx, edi
    *(bytes<0>*)<sym> = t363;

    // 0x1413cd09b: cmp r13, r15
    *(bytes<0>*)<sym> = t364;

    // 0x1413cd0a1: mov dword ptr [rbp - 0x1e4], eax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = t365;
    *(uint32_t*)0x7fff001fec4c = t366;

    // 0x1413cd0aa: movzx ecx, cl
    *(bytes<0>*)<sym> = t367;
    *(bytes<0>*)<sym> = t368;

    // 0x1413cd0ad: and ecx, eax
    *(bytes<0>*)<sym> = t369;

    // 0x1413cd0af: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t370;
    *(uint8_t*)0x7fff001fecb6 = t371;
    *(uint8_t*)0x7fff001fecb5 = t372;
    *(uint8_t*)0x7fff001fecb4 = t373;
    *(uint8_t*)0x7fff001fecb3 = t374;
    *(uint8_t*)0x7fff001fecb2 = t375;
    *(uint8_t*)0x7fff001fecb1 = t376;
    *(uint64_t*)0x7fff001fecb0 = v4497;

    // 0x1413cd0c0: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4517;

    // 0x1413cd0cb: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4537;

    // 0x1413cd0d8: mov qword ptr [rbp - 0x258], r14
    *(uint8_t*)0x7fff001febdf = t377;
    *(uint8_t*)0x7fff001febde = t378;
    *(uint8_t*)0x7fff001febdd = t379;
    *(uint8_t*)0x7fff001febdc = t380;
    *(uint8_t*)0x7fff001febdb = t381;
    *(uint8_t*)0x7fff001febda = t382;
    *(uint8_t*)0x7fff001febd9 = t383;
    *(uint64_t*)0x7fff001febd8 = v4552;

    // 0x1413cd0fd: movzx ecx, cl
    *(bytes<0>*)<sym> = t384;
    *(bytes<0>*)<sym> = t385;

    // 0x1413cd103: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v4617;

    // 0x1413cd10a: and ecx, eax
    *(bytes<0>*)<sym> = t386;

    // 0x1413cd10f: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t387;
    *(uint8_t*)0x7fff001fecae = t388;
    *(uint8_t*)0x7fff001fecad = t389;
    *(uint8_t*)0x7fff001fecac = t390;
    *(uint8_t*)0x7fff001fecab = t391;
    *(uint8_t*)0x7fff001fecaa = t392;
    *(uint8_t*)0x7fff001feca9 = t393;
    *(uint64_t*)0x7fff001feca8 = v4638;

    // 0x1413cd143: mov qword ptr [rbp - 0x3b0], rax
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v4681;

    // 0x1413cd14d: mov qword ptr [rbp - 0x268], rcx
    *(uint8_t*)0x7fff001febcf = 0xd8;
    *(uint8_t*)0x7fff001febce = 0xdc;
    *(uint8_t*)0x7fff001febcd = 0xc6;
    *(uint8_t*)0x7fff001febcc = 0xca;
    *(uint8_t*)0x7fff001febcb = 0x3a;
    *(uint8_t*)0x7fff001febca = 0xfd;
    *(uint8_t*)0x7fff001febc9 = 0xfa;
    *(uint64_t*)0x7fff001febc8 = v4696;

    // 0x1413cd15c: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t394;
    *(uint8_t*)0x7fff001fecd6 = t395;
    *(uint8_t*)0x7fff001fecd5 = t396;
    *(uint8_t*)0x7fff001fecd4 = t397;
    *(uint8_t*)0x7fff001fecd3 = t398;
    *(uint8_t*)0x7fff001fecd2 = t399;
    *(uint8_t*)0x7fff001fecd1 = t400;
    *(uint64_t*)0x7fff001fecd0 = v4711;

    // 0x1413cd16a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xf0;
    *(uint64_t*)0x7fff001fede8 = v4724;

    // 0x1413cd175: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x1;
    *(uint8_t*)0x7fff001fec83 = 0x40;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x3d;
    *(uint64_t*)0x7fff001fec80 = v4737;

    // 0x1413cd183: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4750;

    // 0x1413cd195: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t401;
    *(uint8_t*)0x7fff001fecc6 = t402;
    *(uint8_t*)0x7fff001fecc5 = t403;
    *(uint8_t*)0x7fff001fecc4 = t404;
    *(uint8_t*)0x7fff001fecc3 = t405;
    *(uint8_t*)0x7fff001fecc2 = t406;
    *(uint8_t*)0x7fff001fecc1 = t407;
    *(uint64_t*)0x7fff001fecc0 = v4765;

    // 0x1413cd1a3: mov qword ptr [rbp - 0x3d8], rax
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v4778;

    // 0x1413cd1b1: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t408;
    *(uint8_t*)0x7fff001fed36 = t409;
    *(uint8_t*)0x7fff001fed35 = t410;
    *(uint8_t*)0x7fff001fed34 = t411;
    *(uint8_t*)0x7fff001fed33 = t412;
    *(uint8_t*)0x7fff001fed32 = t413;
    *(uint8_t*)0x7fff001fed31 = t414;
    *(uint64_t*)0x7fff001fed30 = v4791;

    // 0x1413cd1bf: mov qword ptr [rbp - 0x3c0], rax
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v4804;

    // 0x1413cd1cd: mov qword ptr [rbp - 0x3b8], rax
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v4817;

    // 0x1413cd1db: mov qword ptr [rbp - 0x3c8], rax
    *(uint8_t*)0x7fff001fea6f = t415;
    *(uint8_t*)0x7fff001fea6e = t416;
    *(uint8_t*)0x7fff001fea6d = t417;
    *(uint8_t*)0x7fff001fea6c = t418;
    *(uint8_t*)0x7fff001fea6b = t419;
    *(uint8_t*)0x7fff001fea6a = t420;
    *(uint8_t*)0x7fff001fea69 = t421;
    *(uint64_t*)0x7fff001fea68 = v4830;

    // 0x1413cd1e9: mov qword ptr [rbp - 0x3e8], rcx
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint64_t*)0x7fff001fea48 = v4843;

    // 0x1413cd1f7: mov qword ptr [rbp - 0x3e0], rcx
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v4856;

    // 0x1413cd21e: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = t422;
    *(uint8_t*)0x7fff001fecee = t423;
    *(uint8_t*)0x7fff001feced = t424;
    *(uint8_t*)0x7fff001fecec = t425;
    *(uint8_t*)0x7fff001feceb = t426;
    *(uint8_t*)0x7fff001fecea = t427;
    *(uint8_t*)0x7fff001fece9 = t428;
    *(uint64_t*)0x7fff001fece8 = v4709;

    // 0x1413cd278: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t429;
    *(uint8_t*)0x7fff001fecce = t430;
    *(uint8_t*)0x7fff001feccd = t431;
    *(uint8_t*)0x7fff001feccc = t432;
    *(uint8_t*)0x7fff001feccb = t433;
    *(uint8_t*)0x7fff001fecca = t434;
    *(uint8_t*)0x7fff001fecc9 = t435;
    *(uint64_t*)0x7fff001fecc8 = v4982;

    // 0x1413cd348: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t436;
    *(uint8_t*)0x7fff001fecf6 = t437;
    *(uint8_t*)0x7fff001fecf5 = t438;
    *(uint8_t*)0x7fff001fecf4 = t439;
    *(uint8_t*)0x7fff001fecf3 = t440;
    *(uint8_t*)0x7fff001fecf2 = t441;
    *(uint8_t*)0x7fff001fecf1 = t442;
    *(uint64_t*)0x7fff001fecf0 = v5216;

    // 0x1413cd36b: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4906;

    // 0x1413cd38a: mov qword ptr [rbp - 0x2a8], rcx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v5307;

    // 0x1413cd394: mov qword ptr [rbp - 0x2c0], r10
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v5298;

    // 0x1413cd3ac: cmp sil, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1413cd3b8: cmp bl, cl
    *(bytes<0>*)<sym> = 0x3c;

    // 0x1413cd3c9: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v4763;

    // 0x1413cd404: mov qword ptr [rbp - 0x2a0], r15
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v5476;

    // 0x1413cd509: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4910;

    // 0x1413cd559: mov qword ptr [rbp - 0x2b0], rsi
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v5952;

    // 0x1413cd562: mov qword ptr [rbp - 0x2d0], rdi
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v5941;

    // 0x1413cd56c: mov byte ptr [rbp - 0x4a], bl
    *(uint8_t*)0x7fff001fede6 = 0x0;

    // 0x1413cd575: mov byte ptr [rbp - 0x49], bl
    *(uint8_t*)0x7fff001fede7 = 0x0;

    // 0x1413cd578: cmp bl, 0x3f
    *(bytes<0>*)<sym> = 0xc1;

    // 0x1413cd587: cmp bl, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413cd58d: test dil, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413cd5c6: mov qword ptr [rbp - 0x368], rsi
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v6100;

    // 0x1413cd5da: mov byte ptr [rbp - 0x58], bl
    *(uint8_t*)0x7fff001fedd8 = 0x0;

    // 0x1413cd5e0: mov qword ptr [rbp - 0x110], r13
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5408;

    // 0x1413cd727: mov qword ptr [rbp - 0x2d8], rdi
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v6623;

    // 0x1413cd738: mov qword ptr [rbp - 0x2b8], rax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v6643;

    // 0x1413cd74a: cmp sil, 1
    *(bytes<0>*)<sym> = 0x3e;

    // 0x1413cd75f: cmp sil, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413cd767: test al, 0x3f
    *(bytes<0>*)<sym> = 0x3f;

    // 0x1413cd79d: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6773;

    // 0x1413cd7cf: mov byte ptr [rbp - 0x56], bl
    *(uint8_t*)0x7fff001fedda = 0x0;

    // 0x1413cd7d9: mov qword ptr [rbp - 0x1f8], r14
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v6277;

    // 0x1413cd90f: mov qword ptr [rbp - 0x2c8], rsi
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v7319;

    // 0x1413cd91b: mov qword ptr [rbp - 0x2e8], rdi
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v7308;

    // 0x1413cd934: cmp dil, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x1413cd942: cmp sil, bl
    *(bytes<0>*)<sym> = 0x3c;

    // 0x1413cd971: mov qword ptr [rbp - 0x390], rdi
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v7438;

    // 0x1413cd986: mov byte ptr [rbp - 0x5c], bl
    *(uint8_t*)0x7fff001fedd4 = 0x0;

    // 0x1413cd98c: mov qword ptr [rbp - 0x208], r15
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v6868;

    // 0x1413cdad0: mov qword ptr [rbp - 0x2e0], rsi
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v7947;

    // 0x1413cdade: mov byte ptr [rbp - 0x4d], sil
    *(uint8_t*)0x7fff001fede3 = 0x0;

    // 0x1413cdae2: cmp sil, 0x3f
    *(bytes<0>*)<sym> = 0xc1;

    // 0x1413cdaf6: mov qword ptr [rbp - 0x310], rbx
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v8006;

    // 0x1413cdb03: mov byte ptr [rbp - 0x4c], dil
    *(uint8_t*)0x7fff001fede4 = 0x0;

    // 0x1413cdb0a: test dil, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413cdb1c: cmp dil, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413cdb52: mov qword ptr [rbp - 0x388], rdi
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v8118;

    // 0x1413cdb66: mov byte ptr [rbp - 0x5f], bl
    *(uint8_t*)0x7fff001fedd1 = 0x0;

    // 0x1413cdb6c: mov qword ptr [rbp - 0x218], r14
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v7622;

    // 0x1413cdcb4: mov qword ptr [rbp - 0x340], rsi
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v8641;

    // 0x1413cdcc3: mov dword ptr [rbp - 0x1c4], eax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint32_t*)0x7fff001fec6c = 0x0;

    // 0x1413cdcd3: cmp bl, 1
    *(bytes<0>*)<sym> = 0x3e;

    // 0x1413cdce3: cmp bl, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413cdce9: test al, 0x3f
    *(bytes<0>*)<sym> = 0x3f;

    // 0x1413cdd16: mov dword ptr [rbp - 0x1d4], esi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint32_t*)0x7fff001fec5c = 0x0;

    // 0x1413cdd48: mov byte ptr [rbp - 0x5a], dil
    *(uint8_t*)0x7fff001fedd6 = 0x0;

    // 0x1413cdd4f: mov qword ptr [rbp - 0x200], r14
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v8295;

    // 0x1413cde8e: mov dword ptr [rbp - 0x1cc], edx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint32_t*)0x7fff001fec64 = 0x0;

    // 0x1413cde99: mov qword ptr [rbp - 0x330], rsi
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v9311;

    // 0x1413cdeb0: cmp sil, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1413cdebc: cmp bl, dl
    *(bytes<0>*)<sym> = 0x3c;

    // 0x1413cdee7: mov dword ptr [rbp - 0x8c], esi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x1413cdf0f: mov byte ptr [rbp - 0x5e], bl
    *(uint8_t*)0x7fff001fedd2 = 0x0;

    // 0x1413cdf19: mov qword ptr [rbp - 0x210], rdi
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v9358;

    // 0x1413ce049: mov qword ptr [rbp - 0x370], rdi
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v9935;

    // 0x1413ce058: mov dword ptr [rbp - 0x1d0], edx
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint8_t*)0x7fff001fec60 = 0x0;
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x1413ce068: cmp bl, 1
    *(bytes<0>*)<sym> = 0x3e;

    // 0x1413ce078: cmp bl, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413ce07e: test dl, 0x3f
    *(bytes<0>*)<sym> = 0x3f;

    // 0x1413ce0ac: mov dword ptr [rbp - 0x1e0], esi
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint8_t*)0x7fff001fec50 = 0x0;
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x1413ce0bf: mov byte ptr [rbp - 0x61], dl
    *(uint8_t*)0x7fff001fedcf = 0x0;

    // 0x1413ce0eb: mov qword ptr [rbp - 0x150], r12
    *(uint64_t*)0x7fff001fece0 = v10239;

    // 0x1413ce183: mov qword ptr [rbp - 0x3a8], r9
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v10303;

    // 0x1413ce209: mov qword ptr [rbp - 0x190], r11
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v10270;

    // 0x1413ce22e: mov qword ptr [rbp - 0x348], rdx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v10621;

    // 0x1413ce23b: mov byte ptr [rbp - 0x54], cl
    *(uint8_t*)0x7fff001feddc = 0x0;

    // 0x1413ce23e: cmp cl, 0x3f
    *(bytes<0>*)<sym> = 0xc1;

    // 0x1413ce247: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v10261;

    // 0x1413ce25c: mov qword ptr [rbp - 0x380], r10
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v10693;

    // 0x1413ce269: mov byte ptr [rbp - 0x55], dl
    *(uint8_t*)0x7fff001feddb = 0x0;

    // 0x1413ce270: test sil, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413ce281: cmp sil, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413ce2b0: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10805;

    // 0x1413ce2c4: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v10892;

    // 0x1413ce35e: mov byte ptr [rbp - 0x59], r14b
    *(uint8_t*)0x7fff001fedd7 = 0x0;

    // 0x1413ce3f9: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v10883;

    // 0x1413ce417: mov qword ptr [rbp - 0x328], rcx
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v11307;

    // 0x1413ce424: mov byte ptr [rbp - 0x53], cl
    *(uint8_t*)0x7fff001feddd = 0x0;

    // 0x1413ce427: cmp cl, 0x3f
    *(bytes<0>*)<sym> = 0xc1;

    // 0x1413ce44c: mov qword ptr [rbp - 0x378], rsi
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v11377;

    // 0x1413ce458: mov byte ptr [rbp - 0x51], dl
    *(uint8_t*)0x7fff001feddf = 0x0;

    // 0x1413ce45e: test dl, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413ce46c: cmp dl, 0x3c
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413ce49e: mov qword ptr [rbp - 0x360], rsi
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v11489;

    // 0x1413ce4ae: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v11571;

    // 0x1413ce54f: mov byte ptr [rbp - 0x57], r9b
    *(uint8_t*)0x7fff001fedd9 = 0x0;

    // 0x1413ce598: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v11865;

    // 0x1413ce62f: mov qword ptr [rbp - 0x318], rcx
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v12041;

    // 0x1413ce63b: mov qword ptr [rbp - 0x358], rdx
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v12030;

    // 0x1413ce650: cmp sil, dl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1413ce65c: cmp dl, cl
    *(bytes<0>*)<sym> = 0x3c;

    // 0x1413ce671: mov qword ptr [rbp - 0x220], rsi
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v12165;

    // 0x1413ce695: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v12240;

    // 0x1413ce6a0: mov qword ptr [rbp - 0x238], r10
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v12258;

    // 0x1413ce763: mov byte ptr [rbp - 0x50], r14b
    *(uint8_t*)0x7fff001fede0 = 0x0;

    // 0x1413ce795: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v12556;

    // 0x1413ce84a: mov qword ptr [rbp - 0x300], rdx
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v12733;

    // 0x1413ce853: mov qword ptr [rbp - 0x338], rsi
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v12722;

    // 0x1413ce85f: mov byte ptr [rbp - 0x4e], dl
    *(uint8_t*)0x7fff001fede2 = 0x0;

    // 0x1413ce869: mov byte ptr [rbp - 0x4b], r8b
    *(uint8_t*)0x7fff001fede5 = 0x0;

    // 0x1413ce875: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1413ce880: cmp dl, bl
    *(bytes<0>*)<sym> = 0x3c;

    // 0x1413ce8a8: mov qword ptr [rbp - 0x398], rsi
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v12860;

    // 0x1413ce8bc: mov byte ptr [rbp - 0x60], dl
    *(uint8_t*)0x7fff001fedd0 = 0x0;

    // 0x1413ce8d6: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v12999;

    // 0x1413ce8e4: mov qword ptr [rbp - 0x230], rsi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v13019;

    // 0x1413ce9a3: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v13247;

    // 0x1413cea3c: mov qword ptr [rbp - 0x2f8], rcx
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v13418;

    // 0x1413cea48: mov qword ptr [rbp - 0x320], rsi
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v13407;

    // 0x1413cea61: cmp sil, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1413cea6d: cmp bl, cl
    *(bytes<0>*)<sym> = 0x3c;

    // 0x1413cea9c: mov qword ptr [rbp - 0x350], rsi
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v13541;

    // 0x1413ceaac: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v13618;

    // 0x1413ceabd: mov qword ptr [rbp - 0x3a0], r9
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v13636;

    // 0x1413ceb4f: mov byte ptr [rbp - 0x52], dl
    *(uint8_t*)0x7fff001fedde = 0x0;

    // 0x1413ceb95: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v13921;

    // 0x1413cec29: mov dword ptr [rbp - 0x1bc], ecx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint32_t*)0x7fff001fec74 = 0x0;

    // 0x1413cec34: mov qword ptr [rbp - 0x308], rdx
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v14089;

    // 0x1413cec49: cmp sil, dl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1413cec55: cmp dl, cl
    *(bytes<0>*)<sym> = 0x3c;

    // 0x1413cec7f: mov dword ptr [rbp - 0x1c8], r10d
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x1413cec8f: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v14291;

    // 0x1413cec9a: mov qword ptr [rbp - 0x228], r9
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v14309;

    // 0x1413ced57: mov byte ptr [rbp - 0x4f], al
    *(uint8_t*)0x7fff001fede1 = 0x0;

    // 0x1413ced90: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v14607;

    // 0x1413cee42: mov dword ptr [rbp - 0x1b4], edx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint32_t*)0x7fff001fec7c = 0x0;

    // 0x1413cee4d: mov qword ptr [rbp - 0x2f0], rsi
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v14773;

    // 0x1413cee65: cmp sil, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1413cee71: cmp bl, dl
    *(bytes<0>*)<sym> = 0x3c;

    // 0x1413cee98: mov dword ptr [rbp - 0x1d8], esi
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x1413ceeab: mov byte ptr [rbp - 0x5b], dl
    *(uint8_t*)0x7fff001fedd5 = 0x0;

    // 0x1413cf010: mov dword ptr [rbp - 0x1b8], ecx
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x1413cf01a: mov dword ptr [rbp - 0x1c0], esi
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint8_t*)0x7fff001fec70 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x1413cf02f: cmp sil, dl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1413cf03a: cmp dl, cl
    *(bytes<0>*)<sym> = 0x3c;

    // 0x1413cf062: mov dword ptr [rbp - 0x1dc], esi
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint32_t*)0x7fff001fec54 = 0x0;

    // 0x1413cf076: mov byte ptr [rbp - 0x5d], dl
    *(uint8_t*)0x7fff001fedd3 = 0x0;

    // 0x1413cf09f: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v15663;

    // 0x1413cf146: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v15828;

    // 0x1413cf151: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0xff;
    *(uint8_t*)0x7fff001fee1e = 0xff;
    *(uint8_t*)0x7fff001fee1d = 0x80;
    *(uint8_t*)0x7fff001fee1c = 0x2;
    *(uint8_t*)0x7fff001fee1b = 0x40;
    *(uint8_t*)0x7fff001fee1a = 0x13;
    *(uint8_t*)0x7fff001fee19 = 0x8f;
    *(uint64_t*)0x7fff001fee18 = v15843;

    // 0x1413cf162: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v15860;

    // 0x1413cf19c: mov qword ptr [rbp - 0x290], r8
    *(uint8_t*)0x7fff001feba7 = t443;
    *(uint8_t*)0x7fff001feba6 = t444;
    *(uint8_t*)0x7fff001feba5 = t445;
    *(uint8_t*)0x7fff001feba4 = t446;
    *(uint8_t*)0x7fff001feba3 = t447;
    *(uint8_t*)0x7fff001feba2 = t448;
    *(uint8_t*)0x7fff001feba1 = t449;
    *(uint64_t*)0x7fff001feba0 = v15927;

    // 0x1413cf1c5: mov qword ptr [rbp - 0x288], rdx
    *(uint8_t*)0x7fff001febaf = t450;
    *(uint8_t*)0x7fff001febae = t451;
    *(uint8_t*)0x7fff001febad = t452;
    *(uint8_t*)0x7fff001febac = t453;
    *(uint8_t*)0x7fff001febab = t454;
    *(uint8_t*)0x7fff001febaa = t455;
    *(uint8_t*)0x7fff001feba9 = t456;
    *(uint64_t*)0x7fff001feba8 = v15976;

    // 0x1413cf1da: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t457;
    *(uint8_t*)0x7fff001fed8e = t458;
    *(uint8_t*)0x7fff001fed8d = t459;
    *(uint8_t*)0x7fff001fed8c = t460;
    *(uint8_t*)0x7fff001fed8b = t461;
    *(uint8_t*)0x7fff001fed8a = t462;
    *(uint8_t*)0x7fff001fed89 = t463;
    *(uint64_t*)0x7fff001fed88 = v16007;

    // 0x1413cf232: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v16105;

    // 0x1413cf299: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v16222;

    // 0x1413cf32b: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0xb4;
    *(uint8_t*)0x7fff001fecde = 0x12;
    *(uint8_t*)0x7fff001fecdd = 0x19;
    *(uint8_t*)0x7fff001fecdc = 0xbf;
    *(uint8_t*)0x7fff001fecdb = 0x66;
    *(uint8_t*)0x7fff001fecda = 0x8;
    *(uint8_t*)0x7fff001fecd9 = 0x37;
    *(uint64_t*)0x7fff001fecd8 = v16384;

    // 0x1413cf39e: mov qword ptr [rbp - 0x298], r10
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x1;
    *(uint8_t*)0x7fff001feb9b = 0x40;
    *(uint8_t*)0x7fff001feb9a = 0x14;
    *(uint8_t*)0x7fff001feb99 = 0xff;
    *(uint64_t*)0x7fff001feb98 = v16508;

    // 0x1413cf41b: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = t464;
    *(uint8_t*)0x7fff001fed8e = t465;
    *(uint8_t*)0x7fff001fed8d = t466;
    *(uint8_t*)0x7fff001fed8c = t467;
    *(uint8_t*)0x7fff001fed8b = t468;
    *(uint8_t*)0x7fff001fed8a = t469;
    *(uint8_t*)0x7fff001fed89 = t470;
    *(uint64_t*)0x7fff001fed88 = v16613;

    // 0x1413cf437: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = t471;

    // 0x1413cf47a: cmp rdi, rax
    *(bytes<0>*)<sym> = t472;

    // 0x1413cf503: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v16872;

    // 0x1413cf527: movzx r10d, cl
    *(bytes<0>*)<sym> = t473;
    *(bytes<0>*)<sym> = t474;

    // 0x1413cf549: movups xmmword ptr [rcx + r12], xmm1
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint8_t*)0x7fff001febb8 = 0x0;
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint128_t*)0x7fff001febb0 = 0x0;

    // 0x1413cf54e: and r13d, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t475;

    // 0x1413cf56e: mov qword ptr [rbp - 0x150], r13
    *(uint8_t*)0x7fff001fece7 = t476;
    *(uint8_t*)0x7fff001fece6 = t477;
    *(uint8_t*)0x7fff001fece5 = t478;
    *(uint8_t*)0x7fff001fece4 = t479;
    *(uint8_t*)0x7fff001fece3 = t480;
    *(uint8_t*)0x7fff001fece2 = t481;
    *(uint8_t*)0x7fff001fece1 = t482;
    *(uint64_t*)0x7fff001fece0 = v16962;

    // 0x1413cf57e: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v17006;

    // 0x1413cf5c4: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = t483;
    *(uint8_t*)0x7fff001fecce = t484;
    *(uint8_t*)0x7fff001feccd = t485;
    *(uint8_t*)0x7fff001feccc = t486;
    *(uint8_t*)0x7fff001feccb = t487;
    *(uint8_t*)0x7fff001fecca = t488;
    *(uint8_t*)0x7fff001fecc9 = t489;
    *(uint64_t*)0x7fff001fecc8 = v17079;

    // 0x1413cf5d4: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v17099;

    // 0x1413cf60a: and r10d, dword ptr [rbp - 0xe4]
    *(bytes<0>*)<sym> = t490;

    // 0x1413cf611: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t491;
    *(uint8_t*)0x7fff001fed76 = t492;
    *(uint8_t*)0x7fff001fed75 = t493;
    *(uint8_t*)0x7fff001fed74 = t494;
    *(uint8_t*)0x7fff001fed73 = t495;
    *(uint8_t*)0x7fff001fed72 = t496;
    *(uint8_t*)0x7fff001fed71 = t497;
    *(uint64_t*)0x7fff001fed70 = v17168;

    // 0x1413cf6ad: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t498;
    *(uint8_t*)0x7fff001fed3e = t499;
    *(uint8_t*)0x7fff001fed3d = t500;
    *(uint8_t*)0x7fff001fed3c = t501;
    *(uint8_t*)0x7fff001fed3b = t502;
    *(uint8_t*)0x7fff001fed3a = t503;
    *(uint8_t*)0x7fff001fed39 = t504;
    *(uint64_t*)0x7fff001fed38 = v17346;

    // 0x1413cf6f7: cmp rax, 0x10
    *(bytes<0>*)<sym> = t505;

    // 0x1413cf6fb: adc edi, 0
    *(bytes<0>*)<sym> = t506;

    // 0x1413cf722: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v17462;

    // 0x1413cf76b: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v17479;

    // 0x1413cf7ce: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = t507;
    *(uint8_t*)0x7fff001fecf6 = t508;
    *(uint8_t*)0x7fff001fecf5 = t509;
    *(uint8_t*)0x7fff001fecf4 = t510;
    *(uint8_t*)0x7fff001fecf3 = t511;
    *(uint8_t*)0x7fff001fecf2 = t512;
    *(uint8_t*)0x7fff001fecf1 = t513;
    *(uint64_t*)0x7fff001fecf0 = v17696;

    // 0x1413cf826: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = t514;
    *(uint8_t*)0x7fff001fecd6 = t515;
    *(uint8_t*)0x7fff001fecd5 = t516;
    *(uint8_t*)0x7fff001fecd4 = t517;
    *(uint8_t*)0x7fff001fecd3 = t518;
    *(uint8_t*)0x7fff001fecd2 = t519;
    *(uint8_t*)0x7fff001fecd1 = t520;
    *(uint64_t*)0x7fff001fecd0 = v17777;

    // 0x1413cf83d: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t521;
    *(uint8_t*)0x7fff001fedf6 = t522;
    *(uint8_t*)0x7fff001fedf5 = t523;
    *(uint8_t*)0x7fff001fedf4 = t524;
    *(uint8_t*)0x7fff001fedf3 = t525;
    *(uint8_t*)0x7fff001fedf2 = t526;
    *(uint8_t*)0x7fff001fedf1 = t527;
    *(uint64_t*)0x7fff001fedf0 = v17819;

    // 0x1413cf861: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t528;
    *(uint8_t*)0x7fff001fecfe = t529;
    *(uint8_t*)0x7fff001fecfd = t530;
    *(uint8_t*)0x7fff001fecfc = t531;
    *(uint8_t*)0x7fff001fecfb = t532;
    *(uint8_t*)0x7fff001fecfa = t533;
    *(uint8_t*)0x7fff001fecf9 = t534;
    *(uint64_t*)0x7fff001fecf8 = v17853;

    // 0x1413cf8c4: cmp r9, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413cf8d1: cmp r9, rdx
    *(bytes<0>*)<sym> = v17926;

    // 0x1413cf961: mov qword ptr [rbp - 0x188], rbx
    *(uint8_t*)0x7fff001fecaf = t535;
    *(uint8_t*)0x7fff001fecae = t536;
    *(uint8_t*)0x7fff001fecad = t537;
    *(uint8_t*)0x7fff001fecac = t538;
    *(uint8_t*)0x7fff001fecab = t539;
    *(uint8_t*)0x7fff001fecaa = t540;
    *(uint8_t*)0x7fff001feca9 = t541;
    *(uint64_t*)0x7fff001feca8 = v18125;

    // 0x1413cfa56: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = t542;
    *(uint8_t*)0x7fff001fecbe = t543;
    *(uint8_t*)0x7fff001fecbd = t544;
    *(uint8_t*)0x7fff001fecbc = t545;
    *(uint8_t*)0x7fff001fecbb = t546;
    *(uint8_t*)0x7fff001fecba = t547;
    *(uint8_t*)0x7fff001fecb9 = t548;
    *(uint64_t*)0x7fff001fecb8 = v18389;

    // 0x1413cfaa2: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t549;
    *(uint8_t*)0x7fff001fed36 = t550;
    *(uint8_t*)0x7fff001fed35 = t551;
    *(uint8_t*)0x7fff001fed34 = t552;
    *(uint8_t*)0x7fff001fed33 = t553;
    *(uint8_t*)0x7fff001fed32 = t554;
    *(uint8_t*)0x7fff001fed31 = t555;
    *(uint64_t*)0x7fff001fed30 = v18465;

    // 0x1413cfaaf: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t556;
    *(uint8_t*)0x7fff001fecc6 = t557;
    *(uint8_t*)0x7fff001fecc5 = t558;
    *(uint8_t*)0x7fff001fecc4 = t559;
    *(uint8_t*)0x7fff001fecc3 = t560;
    *(uint8_t*)0x7fff001fecc2 = t561;
    *(uint8_t*)0x7fff001fecc1 = t562;
    *(uint64_t*)0x7fff001fecc0 = v18487;

    // 0x1413cfaef: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x8;

    // 0x1413cfb09: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x1;
    *(uint8_t*)0x7fff001fedfa = 0x26;
    *(uint8_t*)0x7fff001fedf9 = 0xce;
    *(uint64_t*)0x7fff001fedf8 = v18614;

    // 0x1413cfb16: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x49;
    *(uint8_t*)0x7fff001fedf2 = 0xb3;
    *(uint8_t*)0x7fff001fedf1 = 0x81;
    *(uint64_t*)0x7fff001fedf0 = v18612;

    // 0x1413cfb2a: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413cfb41: cmp r8b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413cfb4a: test sil, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413cfc0b: mov dword ptr [rbp - 0x10], r14d
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1413cfcd9: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0xb6;
    *(uint8_t*)0x7fff001fee2a = 0x4c;
    *(uint8_t*)0x7fff001fee29 = 0xaa;
    *(uint64_t*)0x7fff001fee28 = v19219;

    // 0x1413cfd1d: cmp byte ptr [rbp - 0x49], cl
    *(bytes<0>*)<sym> = 0xdc;

    // 0x1413cfd3b: cmp byte ptr [rbp - 0x4a], bl
    *(bytes<0>*)<sym> = 0xfc;

    // 0x1413cfd41: test dl, 0x3f
    *(bytes<0>*)<sym> = 0x4;

    // 0x1413cfecf: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v19882;

    // 0x1413cfefa: cmp byte ptr [rbp - 0x48], al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413cff14: cmp byte ptr [rbp - 0x70], al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413cff1e: test dil, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413d00a2: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v20507;

    // 0x1413d00ca: cmp byte ptr [rbp - 0x48], al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413d00e4: cmp byte ptr [rbp - 0x70], al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413d00ee: test dil, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413d0276: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v21132;

    // 0x1413d029f: cmp byte ptr [rbp - 0x4d], cl
    *(bytes<0>*)<sym> = 0xdc;

    // 0x1413d02ba: cmp byte ptr [rbp - 0x4c], bl
    *(bytes<0>*)<sym> = 0xfc;

    // 0x1413d02c0: test dl, 0x3f
    *(bytes<0>*)<sym> = 0x4;

    // 0x1413d044b: add qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v21741;

    // 0x1413d0473: cmp byte ptr [rbp - 0x48], al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413d048d: cmp byte ptr [rbp - 0x70], al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413d0497: test sil, 0x3f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413d062b: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v22374;

    // 0x1413d0653: cmp byte ptr [rbp - 0x48], al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413d066d: cmp byte ptr [rbp - 0x70], al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413d0677: test dil, 0x3f
    *(bytes<0>*)<sym> = 0x0;
```
