# Devirtualized pseudocode — chain driver_140410f1f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140410f1f` |
| seed | `0x841b76f2a1c38b42` |
| insns_emulated | `3509` |
| expected_insns | `845` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1e22dfc3fe6e1c13` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 801 |
| raw mem_writes | 6266 |
| stmts after lifting | 1947 |
| constant-only writes before fold | 1076 |
| constant-only writes after fold  | 1076 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 517 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0x1e22dfc3fe6e07bf
   rcx = 0x0
   rdx = 0x140134451
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1e22dfc3fe6e1c15
```

## CSE common sub-expressions

```
    t1 = (v3888 ^ v3886)
    t2 = (v3892 * v3886)
    t3 = (v3903 >> 0x3c)
    t4 = (v3912 >> 0x20)
    t5 = (v3914 >> (zext<64>(extract<7:0>(v3905)) & 0x3f))
    t6 = (v3930 ^ v3928)
    t7 = (v3932 * v3928)
    t8 = (v3943 >> 0x3c)
    t9 = (v3952 >> 0x20)
   t10 = (v3954 >> (zext<64>(extract<7:0>(v3945)) & 0x3f))
   t11 = (v3921 ^ v3899)
   t12 = (v3968 * v3886)
   t13 = (v3961 ^ v3939)
   t14 = (v3979 * v3928)
   t15 = (v3986 ^ v3975)
   t16 = (v3997 + v3990)
   t17 = (v4009 ^ v4007)
   t18 = (v4011 * v4007)
   t19 = (v4022 >> 0x3c)
   t20 = (v4031 >> 0x20)
   t21 = (v4033 >> (zext<64>(extract<7:0>(v4024)) & 0x3f))
   t22 = (v4040 ^ v4018)
   t23 = (v4047 * v4007)
   t24 = (v4054 ^ v3975)
   t25 = (v4065 ^ v4058)
   t26 = (v4076 ^ v4074)
   t27 = (v4089 * v4074)
   t28 = (v4100 >> 0x3c)
   t29 = (v4109 >> 0x20)
   t30 = (v4111 >> (zext<64>(extract<7:0>(v4102)) & 0x3f))
   t31 = (v4118 ^ v4096)
   t32 = (v4125 * v4074)
   t33 = (v4132 ^ v3975)
   t34 = (v4143 ^ v4136)
   t35 = (v4145 | v4067)
   t36 = concat(0x0, ((v4164 == 1) ? 0x1 : 0x0))
   t37 = (v4170 ^ v4168)
   t38 = (v4172 * v4168)
   t39 = (v4183 >> 0x3c)
   t40 = (v4192 >> 0x20)
   t41 = (v4194 >> (zext<64>(extract<7:0>(v4185)) & 0x3f))
   t42 = (v4201 ^ v4179)
   t43 = (v4208 * v4168)
   t44 = (v4215 ^ v3975)
   t45 = concat(0x0, ((v4241 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4245)
   t47 = (v4246 * v3999)
   t48 = (v4261 ^ v4259)
   t49 = (v4263 * v4259)
   t50 = (v4274 >> 0x3c)
   t51 = (v4283 >> 0x20)
   t52 = (v4285 >> (zext<64>(extract<7:0>(v4276)) & 0x3f))
   t53 = (v4292 ^ v4270)
   t54 = (v4308 ^ v4306)
   t55 = (v4310 * v4306)
   t56 = (v4321 >> 0x3c)
   t57 = (v4330 >> 0x20)
   t58 = (v4332 >> (zext<64>(extract<7:0>(v4323)) & 0x3f))
   t59 = (v4299 * v4259)
   t60 = (v4339 ^ v4317)
   t61 = (v4350 * v4306)
   t62 = (v4346 ^ v4357)
   t63 = (v4370 ^ v4368)
   t64 = (v4372 * v4368)
   t65 = (v4383 >> 0x3c)
   t66 = (v4392 >> 0x20)
   t67 = (v4394 >> (zext<64>(extract<7:0>(v4385)) & 0x3f))
   t68 = (v4408 ^ v4361)
   t69 = (v4401 ^ v4379)
   t70 = (v4417 * v4368)
   t71 = (v4424 ^ v4357)
   t72 = (v4435 ^ v4428)
   t73 = (v4453 - v4253)
   t74 = (v4455 + 0xcb8df)
   t75 = (v4437 | v4410)
   t76 = concat(0x0, ((v4480 == 1) ? 0x1 : 0x0))
   t77 = (v4486 ^ v4484)
   t78 = (v4488 * v4484)
   t79 = (v4499 >> 0x3c)
   t80 = (v4508 >> 0x20)
   t81 = (v4510 >> (zext<64>(extract<7:0>(v4501)) & 0x3f))
   t82 = (v4517 ^ v4495)
   t83 = (v4658 * v4484)
   t84 = concat(0x0, (0x1 & ((v4480 == 1) ? 0x1 : 0x0)))
   t85 = (v4665 ^ v4357)
   t86 = concat(0x0, ((v4693 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v4700)
   t88 = zext<?>(v4703)
   t89 = (v4257 ^ v4724)
   t90 = (v4726 * v4724)
   t91 = (v4737 >> 0x3c)
   t92 = (v4746 >> 0x20)
   t93 = (v4748 >> (zext<64>(extract<7:0>(v4739)) & 0x3f))
   t94 = (v4755 ^ v4733)
   t95 = (v4762 * v4724)
   t96 = (v4769 ^ v4357)
   t97 = (v4471 + v4253)
   t98 = (v4799 - v4791)
   t99 = (v4809 + v4801)
  t100 = (v4811 * v4711)
  t101 = (v4819 + v4791)
  t102 = (v4831 * v4552)
  t103 = (v4839 ^ v4837)
  t104 = (v4843 * v4837)
  t105 = (v4854 >> 0x3c)
  t106 = (v4863 >> 0x20)
  t107 = (v4865 >> (zext<64>(extract<7:0>(v4856)) & 0x3f))
  t108 = (v4872 ^ v4850)
  t109 = (v4888 ^ v4886)
  t110 = (v4890 * v4886)
  t111 = (v4901 >> 0x3c)
  t112 = (v4910 >> 0x20)
  t113 = (v4912 >> (zext<64>(extract<7:0>(v4903)) & 0x3f))
  t114 = (v4879 * v4837)
  t115 = (v4919 ^ v4897)
  t116 = (v4930 * v4886)
  t117 = (v4926 ^ v4937)
  t118 = (v4950 ^ v4948)
  t119 = (v4952 * v4948)
  t120 = (v4963 >> 0x3c)
  t121 = (v4972 >> 0x20)
  t122 = (v4974 >> (zext<64>(extract<7:0>(v4965)) & 0x3f))
  t123 = (v4988 ^ v4941)
  t124 = (v4981 ^ v4959)
  t125 = (v4997 * v4948)
  t126 = (v5004 ^ v4937)
  t127 = (v5015 ^ v5008)
  t128 = (v5017 | v4990)
  t129 = (v5033 ^ v5031)
  t130 = (v5046 * v5031)
  t131 = (v5057 >> 0x3c)
  t132 = (v5066 >> 0x20)
  t133 = (v5068 >> (zext<64>(extract<7:0>(v5059)) & 0x3f))
  t134 = (v5075 ^ v5053)
  t135 = (v5082 * v5031)
  t136 = (v5089 ^ v4937)
  t137 = (v5100 ^ v5093)
  t138 = (v5122 - v4823)
  t139 = (v5102 | v5024)
  t140 = concat(0x0, ((v5154 == 1) ? 0x1 : 0x0))
  t141 = (v5182 ^ v5180)
  t142 = (v5184 * v5180)
  t143 = (v5195 >> 0x3c)
  t144 = (v5204 >> 0x20)
  t145 = (v5206 >> (zext<64>(extract<7:0>(v5197)) & 0x3f))
  t146 = (v5213 ^ v5191)
  t147 = (v5220 * v5180)
  t148 = (v5227 ^ v4937)
  t149 = (v5231 - v4823)
  t150 = (v5302 + v5246)
  t151 = (v5556 - v5548)
  t152 = (v5662 - v4823)
  t153 = (v5696 + v5688)
  t154 = (v5548 + v4526)
  t155 = (v5722 + v5714)
  t156 = (v5867 - v5865)
  t157 = (v5897 * v5869)
  t158 = (v5766 ^ v5903)
  t159 = (v5865 + v5899)
  t160 = (v5905 - v5912)
  t161 = (v5869 - v5934)
  t162 = (v5655 - v4773)
  t163 = (v5969 + v5961)
  t164 = (v5997 * v5886)
  t165 = (v5991 - v6005)
  t166 = (v6028 + v6020)
  t167 = (v6063 + v6055)
  t168 = (v6098 + v6090)
  t169 = (v6133 + v6125)
  t170 = (v6223 ^ v5903)
  t171 = (v6231 - v5912)
  t172 = (v6345 * v5890)
  t173 = (v6359 + v6378)
  t174 = (v6380 - v5838)
  t175 = (v6382 * v5890)
  t176 = (v6394 - v6396)
  t177 = (v6398 + v6406)
  t178 = (v5890 * v6408)
  t179 = (v6420 - v6416)
  t180 = (v6422 - v6396)
  t181 = (v6430 + v6406)
  t182 = (v6450 - v6416)
  t183 = (v6416 + v6396)
  t184 = (v6482 + v6474)
  t185 = (v6546 * v6548)
  t186 = (v6579 - v6577)
  t187 = (v6581 - v6589)
  t188 = (v6601 + v6599)
  t189 = (v6622 * v6603)
  t190 = (v6643 + v6629)
  t191 = (v6353 + v3768)
  t192 = -(v6670)
  t193 = (v6737 | v6620)
  t194 = (v6753 - v6751)
  t195 = (v6744 * v6755)
  t196 = (v6763 + v6751)
  t197 = (v6786 * v6788)
  t198 = (v6790 + v6794)
  t199 = (v6796 - v6804)
  t200 = (v6806 - v6390)
  t201 = (v6826 * v6788)
  t202 = (v6828 + v6794)
  t203 = (v6832 - v6804)
  t204 = (v6840 - v6390)
  t205 = (v6868 + v6390)
  t206 = (v6892 + v6884)
  t207 = (v6921 + v4526)
  t208 = (v6931 + v6923)
  t209 = (v6960 + v6005)
  t210 = (v7008 + v7000)
  t211 = (v7010 + v5736)
  t212 = extract<63:56>(v2048)
  t213 = extract<55:48>(v2048)
  t214 = extract<47:40>(v2048)
  t215 = extract<39:32>(v2048)
  t216 = extract<31:24>(v2048)
  t217 = extract<23:16>(v2048)
  t218 = extract<15:8>(v2048)
  t219 = extract<63:56>(v2050)
  t220 = extract<55:48>(v2050)
  t221 = extract<47:40>(v2050)
  t222 = extract<39:32>(v2050)
  t223 = extract<31:24>(v2050)
  t224 = extract<23:16>(v2050)
  t225 = extract<15:8>(v2050)
  t226 = extract<63:56>(v2054)
  t227 = extract<55:48>(v2054)
  t228 = extract<47:40>(v2054)
  t229 = extract<39:32>(v2054)
  t230 = extract<31:24>(v2054)
  t231 = extract<23:16>(v2054)
  t232 = extract<15:8>(v2054)
  t233 = extract<63:56>(v2058)
  t234 = extract<55:48>(v2058)
  t235 = extract<47:40>(v2058)
  t236 = extract<39:32>(v2058)
  t237 = extract<31:24>(v2058)
  t238 = extract<23:16>(v2058)
  t239 = extract<15:8>(v2058)
  t240 = extract<63:56>(v2056)
  t241 = extract<55:48>(v2056)
  t242 = extract<47:40>(v2056)
  t243 = extract<39:32>(v2056)
  t244 = extract<31:24>(v2056)
  t245 = extract<23:16>(v2056)
  t246 = extract<15:8>(v2056)
  t247 = extract<63:56>(v2051)
  t248 = extract<55:48>(v2051)
  t249 = extract<47:40>(v2051)
  t250 = extract<39:32>(v2051)
  t251 = extract<31:24>(v2051)
  t252 = extract<23:16>(v2051)
  t253 = extract<15:8>(v2051)
  t254 = extract<63:56>(v2053)
  t255 = extract<55:48>(v2053)
  t256 = extract<47:40>(v2053)
  t257 = extract<39:32>(v2053)
  t258 = extract<31:24>(v2053)
  t259 = extract<23:16>(v2053)
  t260 = extract<15:8>(v2053)
  t261 = extract<63:56>(v2055)
  t262 = extract<55:48>(v2055)
  t263 = extract<47:40>(v2055)
  t264 = extract<39:32>(v2055)
  t265 = extract<31:24>(v2055)
  t266 = extract<23:16>(v2055)
  t267 = extract<15:8>(v2055)
  t268 = extract<63:56>(v2057)
  t269 = extract<55:48>(v2057)
  t270 = extract<47:40>(v2057)
  t271 = extract<39:32>(v2057)
  t272 = extract<31:24>(v2057)
  t273 = extract<23:16>(v2057)
  t274 = extract<15:8>(v2057)
  t275 = extract<63:56>(v2403)
  t276 = extract<55:48>(v2403)
  t277 = extract<47:40>(v2403)
  t278 = extract<39:32>(v2403)
  t279 = extract<31:24>(v2403)
  t280 = extract<23:16>(v2403)
  t281 = extract<15:8>(v2403)
  t282 = extract<63:56>(v2059)
  t283 = extract<55:48>(v2059)
  t284 = extract<47:40>(v2059)
  t285 = extract<39:32>(v2059)
  t286 = extract<31:24>(v2059)
  t287 = extract<23:16>(v2059)
  t288 = extract<15:8>(v2059)
  t289 = extract<63:56>(v2049)
  t290 = extract<55:48>(v2049)
  t291 = extract<47:40>(v2049)
  t292 = extract<39:32>(v2049)
  t293 = extract<31:24>(v2049)
  t294 = extract<23:16>(v2049)
  t295 = extract<15:8>(v2049)
  t296 = extract<63:56>(v3890)
  t297 = extract<55:48>(v3890)
  t298 = extract<47:40>(v3890)
  t299 = extract<39:32>(v3890)
  t300 = extract<31:24>(v3890)
  t301 = extract<23:16>(v3890)
  t302 = extract<15:8>(v3890)
  t303 = (v4219 - v4226)
  t304 = (extract<31:0>(v4243) & extract<31:0>(v4166))
  t305 = extract<63:56>(v4539)
  t306 = extract<55:48>(v4539)
  t307 = extract<47:40>(v4539)
  t308 = extract<39:32>(v4539)
  t309 = extract<31:24>(v4539)
  t310 = extract<23:16>(v4539)
  t311 = extract<15:8>(v4539)
  t312 = extract<63:56>(v4552)
  t313 = extract<55:48>(v4552)
  t314 = extract<47:40>(v4552)
  t315 = extract<39:32>(v4552)
  t316 = extract<31:24>(v4552)
  t317 = extract<23:16>(v4552)
  t318 = extract<15:8>(v4552)
  t319 = extract<63:56>(v4578)
  t320 = extract<55:48>(v4578)
  t321 = extract<47:40>(v4578)
  t322 = extract<39:32>(v4578)
  t323 = extract<31:24>(v4578)
  t324 = extract<23:16>(v4578)
  t325 = extract<15:8>(v4578)
  t326 = extract<63:56>(v4591)
  t327 = extract<55:48>(v4591)
  t328 = extract<47:40>(v4591)
  t329 = extract<39:32>(v4591)
  t330 = extract<31:24>(v4591)
  t331 = extract<23:16>(v4591)
  t332 = extract<15:8>(v4591)
  t333 = extract<63:56>(v4604)
  t334 = extract<55:48>(v4604)
  t335 = extract<47:40>(v4604)
  t336 = extract<39:32>(v4604)
  t337 = extract<31:24>(v4604)
  t338 = extract<23:16>(v4604)
  t339 = extract<15:8>(v4604)
  t340 = extract<63:56>(v4617)
  t341 = extract<55:48>(v4617)
  t342 = extract<47:40>(v4617)
  t343 = extract<39:32>(v4617)
  t344 = extract<31:24>(v4617)
  t345 = extract<23:16>(v4617)
  t346 = extract<15:8>(v4617)
  t347 = (v4678 - v4685)
  t348 = (0x1 & ((v4480 == 1) ? 0x1 : 0x0))
  t349 = zext<?>(v4699)
  t350 = (extract<31:0>(v4697) & v4700)
  t351 = extract<63:56>(v4704)
  t352 = extract<55:48>(v4704)
  t353 = extract<47:40>(v4704)
  t354 = extract<39:32>(v4704)
  t355 = extract<31:24>(v4703)
  t356 = extract<23:16>(v4703)
  t357 = extract<15:8>(v4703)
  t358 = extract<63:56>(v4773)
  t359 = extract<55:48>(v4773)
  t360 = extract<47:40>(v4773)
  t361 = extract<39:32>(v4773)
  t362 = extract<31:24>(v4773)
  t363 = extract<23:16>(v4773)
  t364 = extract<15:8>(v4773)
  t365 = extract<63:56>(v4841)
  t366 = extract<55:48>(v4841)
  t367 = extract<47:40>(v4841)
  t368 = extract<39:32>(v4841)
  t369 = extract<31:24>(v4841)
  t370 = extract<23:16>(v4841)
  t371 = extract<15:8>(v4841)
  t372 = extract<63:56>(v5736)
  t373 = extract<55:48>(v5736)
  t374 = extract<47:40>(v5736)
  t375 = extract<39:32>(v5736)
  t376 = extract<31:24>(v5736)
  t377 = extract<23:16>(v5736)
  t378 = extract<15:8>(v5736)
  t379 = extract<63:56>(v5942)
  t380 = extract<55:48>(v5942)
  t381 = extract<47:40>(v5942)
  t382 = extract<39:32>(v5942)
  t383 = extract<31:24>(v5942)
  t384 = extract<23:16>(v5942)
  t385 = extract<15:8>(v5942)
  t386 = extract<63:56>(v6005)
  t387 = extract<55:48>(v6005)
  t388 = extract<47:40>(v6005)
  t389 = extract<39:32>(v6005)
  t390 = extract<31:24>(v6005)
  t391 = extract<23:16>(v6005)
  t392 = extract<15:8>(v6005)
  t393 = extract<63:56>(v6300)
  t394 = extract<55:48>(v6300)
  t395 = extract<47:40>(v6300)
  t396 = extract<39:32>(v6300)
  t397 = extract<31:24>(v6300)
  t398 = extract<23:16>(v6300)
  t399 = extract<15:8>(v6300)
  t400 = extract<63:56>(v6290)
  t401 = extract<55:48>(v6290)
  t402 = extract<47:40>(v6290)
  t403 = extract<39:32>(v6290)
  t404 = extract<31:24>(v6290)
  t405 = extract<23:16>(v6290)
  t406 = extract<15:8>(v6290)
  t407 = extract<63:56>(v6496)
  t408 = extract<55:48>(v6496)
  t409 = extract<47:40>(v6496)
  t410 = extract<39:32>(v6496)
  t411 = extract<31:24>(v6496)
  t412 = extract<23:16>(v6496)
  t413 = extract<15:8>(v6496)
  t414 = extract<63:56>(v6558)
  t415 = extract<55:48>(v6558)
  t416 = extract<47:40>(v6558)
  t417 = extract<39:32>(v6558)
  t418 = extract<31:24>(v6558)
  t419 = extract<23:16>(v6558)
  t420 = extract<15:8>(v6558)
  t421 = extract<63:56>(v6651)
  t422 = extract<55:48>(v6651)
  t423 = extract<47:40>(v6651)
  t424 = extract<39:32>(v6651)
  t425 = extract<31:24>(v6651)
  t426 = extract<23:16>(v6651)
  t427 = extract<15:8>(v6651)
  t428 = extract<63:56>(v6718)
  t429 = extract<55:48>(v6718)
  t430 = extract<47:40>(v6718)
  t431 = extract<39:32>(v6718)
  t432 = extract<31:24>(v6718)
  t433 = extract<23:16>(v6718)
  t434 = extract<15:8>(v6718)
  t435 = extract<63:56>(v6767)
  t436 = extract<55:48>(v6767)
  t437 = extract<47:40>(v6767)
  t438 = extract<39:32>(v6767)
  t439 = extract<31:24>(v6767)
  t440 = extract<23:16>(v6767)
  t441 = extract<15:8>(v6767)
  t442 = extract<63:56>(v6902)
  t443 = extract<55:48>(v6902)
  t444 = extract<47:40>(v6902)
  t445 = extract<39:32>(v6902)
  t446 = extract<31:24>(v6902)
  t447 = extract<23:16>(v6902)
  t448 = extract<15:8>(v6902)
  t449 = extract<63:56>(v6941)
  t450 = extract<55:48>(v6941)
  t451 = extract<47:40>(v6941)
  t452 = extract<39:32>(v6941)
  t453 = extract<31:24>(v6941)
  t454 = extract<23:16>(v6941)
  t455 = extract<15:8>(v6941)
  t456 = extract<7:0>(v7086)
  t457 = (0x2 * extract<7:0>(v7086))
  t458 = (0x3 * extract<7:0>(v7086))
  t459 = (0x4 * extract<7:0>(v7086))
  t460 = (0x5 * extract<7:0>(v7086))
  t461 = (0x6 * extract<7:0>(v7086))
  t462 = (0x7 * extract<7:0>(v7086))
  t463 = (0x8 * extract<7:0>(v7086))
  t464 = (0x9 * extract<7:0>(v7086))
  t465 = (0xa * extract<7:0>(v7086))
  t466 = (0xb * extract<7:0>(v7086))
  t467 = (0xc * extract<7:0>(v7086))
  t468 = (0xd * extract<7:0>(v7086))
  t469 = (0xe * extract<7:0>(v7086))
  t470 = (0xf * extract<7:0>(v7086))
  t471 = (0x10 * extract<7:0>(v7086))
  t472 = (0x11 * extract<7:0>(v7086))
  t473 = (0x12 * extract<7:0>(v7086))
  t474 = (0x13 * extract<7:0>(v7086))
  t475 = (0x14 * extract<7:0>(v7086))
  t476 = (0x15 * extract<7:0>(v7086))
  t477 = (0x16 * extract<7:0>(v7086))
  t478 = (0x17 * extract<7:0>(v7086))
  t479 = (0x18 * extract<7:0>(v7086))
  t480 = (0x19 * extract<7:0>(v7086))
  t481 = (0x1a * extract<7:0>(v7086))
  t482 = (0x1b * extract<7:0>(v7086))
  t483 = (0x1c * extract<7:0>(v7086))
  t484 = (0x1d * extract<7:0>(v7086))
  t485 = (0x1e * extract<7:0>(v7086))
  t486 = (0x1f * extract<7:0>(v7086))
  t487 = (0x20 * extract<7:0>(v7086))
  t488 = (0x21 * extract<7:0>(v7086))
  t489 = (0x22 * extract<7:0>(v7086))
  t490 = (0x23 * extract<7:0>(v7086))
  t491 = (0x24 * extract<7:0>(v7086))
  t492 = (0x25 * extract<7:0>(v7086))
  t493 = (0x26 * extract<7:0>(v7086))
  t494 = (0x27 * extract<7:0>(v7086))
  t495 = (0x28 * extract<7:0>(v7086))
  t496 = (0x29 * extract<7:0>(v7086))
  t497 = (0x2a * extract<7:0>(v7086))
  t498 = (0x2b * extract<7:0>(v7086))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142b8fa2a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14231319f: mov rbp, rsp
    rbp = v2783;

    // 0x1423131a9: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1423131b1: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2744;

    // 0x14231320c: imul rdx, rsi
    rdx = v2893;

    // 0x14231322a: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x14231325d: add rdi, rdx
    rdi = v2905;

    // 0x14231328b: sub rcx, rdx
    rcx = v3053;

    // 0x1423132ad: mov rsi, r8
    rsi = v2943;

    // 0x1423132be: mov rax, rsi
    rax = v3098;

    // 0x1423132c4: mov rdi, rax
    rdi = v3109;

    // 0x1423132df: mov rax, rcx
    rax = v3116;

    // 0x1423132e5: mov rsi, rax
    rsi = v3139;

    // 0x1423132e8: add rsi, rdi
    rsi = v3114;

    // 0x1423132f1: mov r9, rdx
    r9 = v3162;

    // 0x14231331f: mov rax, rsi
    rax = v3146;

    // 0x142313326: mov r11, rsi
    r11 = v3146;

    // 0x142313369: mov r8, rsi
    r8 = v3146;

    // 0x14231337f: mov r9, rsi
    r9 = v3146;

    // 0x142313407: mov rdi, qword ptr [rbp - 8]
    rdi = v3162;

    // 0x142313446: mov r14, qword ptr [rbp - 0x68]
    r14 = v2673;

    // 0x14231344a: mov rsi, qword ptr [r14 + 0xc0]
    rsi = v2390;

    // 0x142313463: btr r8, 0x3f
    r8 = v3599;

    // 0x142313468: or r8, rax
    r8 = v3766;

    // 0x142313475: mov r13, qword ptr [rbp - 0x20]
    r13 = v2807;

    // 0x142313489: mov rax, rsi
    rax = v3727;

    // 0x1423134ab: sub rdx, rcx
    rdx = v3834;

    // 0x1423134bb: add rcx, r8
    rcx = v3768;

    // 0x1423134c3: add r12, rcx
    r12 = v3864;

    // 0x1423134c6: mov rcx, qword ptr [r14 + 0x50]
    rcx = v2054;

    // 0x1423134d4: mov rdi, rcx
    rdi = v3884;

    // 0x1423134d7: mov r11, rcx
    r11 = v3884;

    // 0x1423134da: xor rdi, rsi
    rdi = t1;

    // 0x1423134dd: imul rdi, rsi
    rdi = t2;

    // 0x1423134e1: mov rcx, rdi
    rcx = v3899;

    // 0x1423134e4: shr rcx, 0x3c
    rcx = t3;

    // 0x1423134e8: mov rdx, rdi
    rdx = v3899;

    // 0x1423134eb: shr rdx, 0x20
    rdx = t4;

    // 0x1423134ef: shr rdx, cl
    rdx = t5;

    // 0x1423134fc: mov r9, r11
    r9 = v3890;

    // 0x1423134ff: xor r9, r8
    r9 = t6;

    // 0x142313502: imul r9, r8
    r9 = t7;

    // 0x142313506: mov rcx, r9
    rcx = v3939;

    // 0x142313509: shr rcx, 0x3c
    rcx = t8;

    // 0x14231350d: mov r10, r9
    r10 = v3939;

    // 0x142313510: shr r10, 0x20
    r10 = t9;

    // 0x142313514: shr r10, cl
    r10 = t10;

    // 0x142313517: xor rdx, rdi
    rdx = t11;

    // 0x14231351a: imul rdx, rsi
    rdx = t12;

    // 0x14231351e: xor r10, r9
    r10 = t13;

    // 0x142313521: imul r10, r8
    r10 = t14;

    // 0x142313525: xor r10, rdx
    r10 = t15;

    // 0x142313532: add rsi, r10
    rsi = t16;

    // 0x14231353f: mov r8, r11
    r8 = v3890;

    // 0x142313542: xor r8, rdi
    r8 = t17;

    // 0x142313545: imul r8, rdi
    r8 = t18;

    // 0x142313549: mov rcx, r8
    rcx = v4018;

    // 0x14231354c: shr rcx, 0x3c
    rcx = t19;

    // 0x142313550: mov r9, r8
    r9 = v4018;

    // 0x142313553: shr r9, 0x20
    r9 = t20;

    // 0x142313557: shr r9, cl
    r9 = t21;

    // 0x14231355a: xor r9, r8
    r9 = t22;

    // 0x14231355d: imul r9, rdi
    r9 = t23;

    // 0x142313561: xor r9, rdx
    r9 = t24;

    // 0x14231356e: xor r8, r9
    r8 = t25;

    // 0x14231357b: mov r9, r11
    r9 = v3890;

    // 0x142313585: xor r9, rdi
    r9 = t26;

    // 0x142313588: imul r9, rdi
    r9 = t27;

    // 0x14231358c: mov rcx, r9
    rcx = v4096;

    // 0x14231358f: shr rcx, 0x3c
    rcx = t28;

    // 0x142313593: mov r10, r9
    r10 = v4096;

    // 0x142313596: shr r10, 0x20
    r10 = t29;

    // 0x14231359a: shr r10, cl
    r10 = t30;

    // 0x14231359d: xor r10, r9
    r10 = t31;

    // 0x1423135a0: imul r10, rdi
    r10 = t32;

    // 0x1423135a4: xor r10, rdx
    r10 = t33;

    // 0x1423135b1: xor rcx, r10
    rcx = t34;

    // 0x1423135b6: or rcx, r8
    rcx = t35;

    // 0x1423135b9: sete dil
    rdi = t36;

    // 0x1423135c7: mov r9, r11
    r9 = v3890;

    // 0x1423135ca: xor r9, r8
    r9 = t37;

    // 0x1423135cd: imul r9, r8
    r9 = t38;

    // 0x1423135d1: mov rcx, r9
    rcx = v4179;

    // 0x1423135d4: shr rcx, 0x3c
    rcx = t39;

    // 0x1423135d8: mov r10, r9
    r10 = v4179;

    // 0x1423135db: shr r10, 0x20
    r10 = t40;

    // 0x1423135df: shr r10, cl
    r10 = t41;

    // 0x1423135e2: xor r10, r9
    r10 = t42;

    // 0x1423135e5: imul r10, r8
    r10 = t43;

    // 0x1423135e9: xor r10, rdx
    r10 = t44;

    // 0x1423135fb: sete dl
    rdx = t45;

    // 0x1423135fe: and edx, edi
    rdx = t46;

    // 0x142313600: imul rdx, rsi
    rdx = t47;

    // 0x142313604: mov rsi, qword ptr [r14 + 0x158]
    rsi = v2059;

    // 0x142313615: mov rdi, rsi
    rdi = v4257;

    // 0x142313618: xor rdi, r9
    rdi = t48;

    // 0x14231361b: imul rdi, r9
    rdi = t49;

    // 0x14231361f: mov rcx, rdi
    rcx = v4270;

    // 0x142313622: shr rcx, 0x3c
    rcx = t50;

    // 0x142313626: mov r8, rdi
    r8 = v4270;

    // 0x142313629: shr r8, 0x20
    r8 = t51;

    // 0x14231362d: shr r8, cl
    r8 = t52;

    // 0x142313630: xor r8, rdi
    r8 = t53;

    // 0x14231363d: mov r11, rsi
    r11 = v4257;

    // 0x142313640: xor r11, r10
    r11 = t54;

    // 0x142313643: imul r11, r10
    r11 = t55;

    // 0x142313647: mov rcx, r11
    rcx = v4317;

    // 0x14231364a: shr rcx, 0x3c
    rcx = t56;

    // 0x14231364e: mov rdi, r11
    rdi = v4317;

    // 0x142313651: shr rdi, 0x20
    rdi = t57;

    // 0x142313655: shr rdi, cl
    rdi = t58;

    // 0x142313658: imul r8, r9
    r8 = t59;

    // 0x14231365c: xor rdi, r11
    rdi = t60;

    // 0x14231365f: imul rdi, r10
    rdi = t61;

    // 0x142313663: xor r8, rdi
    r8 = t62;

    // 0x142313670: mov r10, rsi
    r10 = v4257;

    // 0x142313673: xor r10, r9
    r10 = t63;

    // 0x142313676: imul r10, r9
    r10 = t64;

    // 0x14231367a: mov rcx, r10
    rcx = v4379;

    // 0x14231367d: shr rcx, 0x3c
    rcx = t65;

    // 0x142313681: mov r11, r10
    r11 = v4379;

    // 0x142313684: shr r11, 0x20
    r11 = t66;

    // 0x142313688: shr r11, cl
    r11 = t67;

    // 0x142313695: xor rcx, r8
    rcx = t68;

    // 0x142313698: xor r11, r10
    r11 = t69;

    // 0x14231369b: imul r11, r9
    r11 = t70;

    // 0x14231369f: xor r11, rdi
    r11 = t71;

    // 0x1423136ac: xor r8, r11
    r8 = t72;

    // 0x1423136af: mov rax, qword ptr [rbp - 0x28]
    rax = v2840;

    // 0x1423136c0: sub r10, rdx
    r10 = t73;

    // 0x1423136c3: add r10, 0xcb8df
    r10 = t74;

    // 0x1423136ca: imul r10, r13
    r10 = v4463;

    // 0x1423136ce: or r8, rcx
    r8 = t75;

    // 0x1423136d1: sete bl
    rbx = t76;

    // 0x1423136de: mov r9, rsi
    r9 = v4257;

    // 0x1423136e1: xor r9, r8
    r9 = t77;

    // 0x1423136e4: imul r9, r8
    r9 = t78;

    // 0x1423136e8: mov rcx, r9
    rcx = v4495;

    // 0x1423136eb: shr rcx, 0x3c
    rcx = t79;

    // 0x1423136ef: mov r11, r9
    r11 = v4495;

    // 0x1423136f2: shr r11, 0x20
    r11 = t80;

    // 0x1423136f6: shr r11, cl
    r11 = t81;

    // 0x1423136f9: mov rcx, r14
    rcx = v3725;

    // 0x1423136fc: mov r14, qword ptr [r14]
    r14 = v2710;

    // 0x142313703: mov r14, qword ptr [rcx + 8]
    r14 = v2048;

    // 0x14231370b: mov r15, qword ptr [rcx + 0x30]
    r15 = v2050;

    // 0x14231371e: mov r14, qword ptr [rcx + 0xe8]
    r14 = v2051;

    // 0x14231372c: mov r14, qword ptr [rcx + 0x100]
    r14 = v2055;

    // 0x142313737: mov r14, qword ptr [rcx + 0x150]
    r14 = v2403;

    // 0x142313745: mov r14, qword ptr [rcx + 0x170]
    r14 = v2049;

    // 0x142313750: mov r14, qword ptr [rcx + 0x198]
    r14 = v2729;

    // 0x14231375e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2995;

    // 0x142313762: mov r14, qword ptr [rbp - 0x48]
    r14 = v3079;

    // 0x14231376a: xor r11, r9
    r11 = t82;

    // 0x14231376d: imul r11, r8
    r11 = t83;

    // 0x142313771: mov r8, rax
    r8 = v4444;

    // 0x142313774: and r8b, bl
    r8 = t84;

    // 0x142313777: xor r11, rdi
    r11 = t85;

    // 0x14231378c: sete cl
    rcx = t86;

    // 0x14231378f: movzx eax, r8b
    rax = t87;

    // 0x142313793: and ecx, eax
    rcx = t88;

    // 0x142313795: mov r9, rcx
    r9 = v4704;

    // 0x1423137a6: xor rsi, rax
    rsi = t89;

    // 0x1423137a9: imul rsi, rax
    rsi = t90;

    // 0x1423137ad: mov rcx, rsi
    rcx = v4733;

    // 0x1423137b0: shr rcx, 0x3c
    rcx = t91;

    // 0x1423137b4: mov r8, rsi
    r8 = v4733;

    // 0x1423137b7: shr r8, 0x20
    r8 = t92;

    // 0x1423137bb: shr r8, cl
    r8 = t93;

    // 0x1423137be: xor r8, rsi
    r8 = t94;

    // 0x1423137c1: imul r8, rax
    r8 = t95;

    // 0x1423137c5: xor r8, rdi
    r8 = t96;

    // 0x1423137cc: add r10, rdx
    r10 = t97;

    // 0x1423137cf: mov rcx, r8
    rcx = v4773;

    // 0x1423137d2: sub rcx, r10
    rcx = t98;

    // 0x1423137df: add rax, rcx
    rax = t99;

    // 0x1423137e2: imul rax, r9
    rax = t100;

    // 0x1423137e6: add rax, r10
    rax = t101;

    // 0x1423137f3: imul rcx, r15
    rcx = t102;

    // 0x142313801: mov rdx, rcx
    rdx = v4833;

    // 0x142313804: mov r10, rcx
    r10 = v4833;

    // 0x142313807: xor rdx, rdi
    rdx = t103;

    // 0x14231380a: imul rdx, rdi
    rdx = t104;

    // 0x14231380e: mov rcx, rdx
    rcx = v4850;

    // 0x142313811: shr rcx, 0x3c
    rcx = t105;

    // 0x142313815: mov rsi, rdx
    rsi = v4850;

    // 0x142313818: shr rsi, 0x20
    rsi = t106;

    // 0x14231381c: shr rsi, cl
    rsi = t107;

    // 0x14231381f: xor rsi, rdx
    rsi = t108;

    // 0x14231382c: mov r9, r10
    r9 = v4841;

    // 0x14231382f: xor r9, r8
    r9 = t109;

    // 0x142313832: imul r9, r8
    r9 = t110;

    // 0x142313836: mov rcx, r9
    rcx = v4897;

    // 0x142313839: shr rcx, 0x3c
    rcx = t111;

    // 0x14231383d: mov rdx, r9
    rdx = v4897;

    // 0x142313840: shr rdx, 0x20
    rdx = t112;

    // 0x142313844: shr rdx, cl
    rdx = t113;

    // 0x142313847: imul rsi, rdi
    rsi = t114;

    // 0x14231384b: xor rdx, r9
    rdx = t115;

    // 0x14231384e: imul rdx, r8
    rdx = t116;

    // 0x142313852: xor rsi, rdx
    rsi = t117;

    // 0x14231385f: mov r8, r10
    r8 = v4841;

    // 0x142313862: xor r8, rdi
    r8 = t118;

    // 0x142313865: imul r8, rdi
    r8 = t119;

    // 0x142313869: mov rcx, r8
    rcx = v4959;

    // 0x14231386c: shr rcx, 0x3c
    rcx = t120;

    // 0x142313870: mov r9, r8
    r9 = v4959;

    // 0x142313873: shr r9, 0x20
    r9 = t121;

    // 0x142313877: shr r9, cl
    r9 = t122;

    // 0x142313884: xor rcx, rsi
    rcx = t123;

    // 0x142313887: xor r9, r8
    r9 = t124;

    // 0x14231388a: imul r9, rdi
    r9 = t125;

    // 0x14231388e: xor r9, rdx
    r9 = t126;

    // 0x14231389b: xor rsi, r9
    rsi = t127;

    // 0x14231389e: or rsi, rcx
    rsi = t128;

    // 0x1423138ab: mov r8, r10
    r8 = v4841;

    // 0x1423138b2: xor r8, rdi
    r8 = t129;

    // 0x1423138b5: imul r8, rdi
    r8 = t130;

    // 0x1423138b9: mov rcx, r8
    rcx = v5053;

    // 0x1423138bc: shr rcx, 0x3c
    rcx = t131;

    // 0x1423138c0: mov r9, r8
    r9 = v5053;

    // 0x1423138c3: shr r9, 0x20
    r9 = t132;

    // 0x1423138c7: shr r9, cl
    r9 = t133;

    // 0x1423138ca: xor r9, r8
    r9 = t134;

    // 0x1423138cd: imul r9, rdi
    r9 = t135;

    // 0x1423138d1: xor r9, rdx
    r9 = t136;

    // 0x1423138de: xor rcx, r9
    rcx = t137;

    // 0x1423138e1: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2930;

    // 0x1423138e7: mov r15, qword ptr [rbp - 0x20]
    r15 = v2807;

    // 0x1423138f8: sub r8, rax
    r8 = t138;

    // 0x14231390a: or rcx, rsi
    rcx = t139;

    // 0x142313912: sete cl
    rcx = t140;

    // 0x142313917: mov r12, rcx
    r12 = v5160;

    // 0x14231392b: mov rdi, r10
    rdi = v4841;

    // 0x14231392e: xor rdi, rsi
    rdi = t141;

    // 0x142313931: imul rdi, rsi
    rdi = t142;

    // 0x142313935: mov rcx, rdi
    rcx = v5191;

    // 0x142313938: shr rcx, 0x3c
    rcx = t143;

    // 0x14231393c: mov r10, rdi
    r10 = v5191;

    // 0x14231393f: shr r10, 0x20
    r10 = t144;

    // 0x142313943: shr r10, cl
    r10 = t145;

    // 0x142313946: xor r10, rdi
    r10 = t146;

    // 0x142313949: imul r10, rsi
    r10 = t147;

    // 0x14231394d: xor r10, rdx
    r10 = t148;

    // 0x142313950: sub r10, rax
    r10 = t149;

    // 0x142313953: sub r10, r8
    r10 = v5238;

    // 0x142313973: mov r11, rsi
    r11 = v5258;

    // 0x14231397d: mov rcx, r11
    rcx = v5273;

    // 0x142313984: mov r9, r11
    r9 = v5273;

    // 0x142313998: add rdi, r10
    rdi = t150;

    // 0x1423139ac: mov r10, rsi
    r10 = v5258;

    // 0x1423139b6: mov rcx, r10
    rcx = v5334;

    // 0x1423139bd: mov r11, r10
    r11 = v5334;

    // 0x1423139e8: mov rbx, rsi
    rbx = v5258;

    // 0x1423139f2: mov rcx, rbx
    rcx = v5401;

    // 0x1423139f9: mov r10, rbx
    r10 = v5401;

    // 0x142313a17: mov rbx, rsi
    rbx = v5258;

    // 0x142313a21: mov rcx, rbx
    rcx = v5459;

    // 0x142313a28: mov r14, rbx
    r14 = v5459;

    // 0x142313a5d: mov r14, qword ptr [rbp - 0x18]
    r14 = v3031;

    // 0x142313a6b: add r10, rax
    r10 = v4823;

    // 0x142313a78: sub r11, r10
    r11 = t151;

    // 0x142313aa7: mov rcx, rsi
    rcx = v5615;

    // 0x142313aae: mov rdx, rsi
    rdx = v5615;

    // 0x142313ac2: mov rcx, rdx
    rcx = v5655;

    // 0x142313ac5: sub rcx, rax
    rcx = t152;

    // 0x142313ac8: sub rcx, r8
    rcx = v5664;

    // 0x142313acb: sub rcx, rdi
    rcx = v5672;

    // 0x142313ace: sub rcx, r11
    rcx = v5680;

    // 0x142313adb: add rax, rcx
    rax = t153;

    // 0x142313ade: add r10, qword ptr [rbp - 0x78]
    r10 = t154;

    // 0x142313ae2: add r10, r11
    r10 = v5706;

    // 0x142313aef: add rcx, r10
    rcx = t155;

    // 0x142313af6: add rcx, rax
    rcx = v5724;

    // 0x142313b2b: mov rcx, r15
    rcx = v5113;

    // 0x142313b6c: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4591;

    // 0x142313b70: mov rdi, qword ptr [rbp - 8]
    rdi = v4539;

    // 0x142313b74: sub rdi, rsi
    rdi = t156;

    // 0x142313b7d: mov r8, qword ptr [rbp - 0x28]
    r8 = v4704;

    // 0x142313b81: mov r14, r8
    r14 = v5886;

    // 0x142313b84: or r14, rbx
    r14 = v5888;

    // 0x142313b87: mov rcx, r14
    rcx = v5890;

    // 0x142313b8a: imul rcx, rdi
    rcx = t157;

    // 0x142313b8e: mov r10, qword ptr [rbp - 0xd8]
    r10 = v4604;

    // 0x142313b95: xor rax, r10
    rax = t158;

    // 0x142313b98: add rsi, rcx
    rsi = t159;

    // 0x142313b9b: sub rax, rsi
    rax = t160;

    // 0x142313b9e: mov r11, qword ptr [rbp - 0xd0]
    r11 = v5132;

    // 0x142313ba9: add rcx, rax
    rcx = v5899;

    // 0x142313bac: sub rdi, rcx
    rdi = t161;

    // 0x142313bb3: sub rdx, qword ptr [rbp - 0x30]
    rdx = t162;

    // 0x142313bc1: add rcx, rdx
    rcx = t163;

    // 0x142313bc4: mov rdx, rcx
    rdx = v5971;

    // 0x142313bd1: imul r9, r13
    r9 = v5981;

    // 0x142313bd5: mov r15, r13
    r15 = v4446;

    // 0x142313be2: imul r13, rcx
    r13 = v5989;

    // 0x142313bf3: imul rcx, r8
    rcx = t164;

    // 0x142313bfb: sub r13, rcx
    r13 = t165;

    // 0x142313c08: add rcx, r13
    rcx = t166;

    // 0x142313c0b: mov rdi, r11
    rdi = v5928;

    // 0x142313c16: sub r13, rcx
    r13 = v6020;

    // 0x142313c23: add rcx, r13
    rcx = t167;

    // 0x142313c26: mov r8, qword ptr [rbp - 0xc8]
    r8 = v5160;

    // 0x142313c38: sub r13, rcx
    r13 = v6055;

    // 0x142313c45: add r11, r13
    r11 = t168;

    // 0x142313c48: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5566;

    // 0x142313c5a: sub r13, r11
    r13 = v6090;

    // 0x142313c67: add r11, r13
    r11 = t169;

    // 0x142313c6a: or rbx, rcx
    rbx = v6108;

    // 0x142313c6d: or rbx, r12
    rbx = v5599;

    // 0x142313c74: or r15, rcx
    r15 = v5987;

    // 0x142313c77: or r15, r12
    r15 = v6168;

    // 0x142313c90: mov r13, r12
    r13 = v5599;

    // 0x142313c93: or r13, rcx
    r13 = v6108;

    // 0x142313ca7: xor rcx, r10
    rcx = t170;

    // 0x142313caa: sub rcx, rsi
    rcx = t171;

    // 0x142313cad: sub rcx, rax
    rcx = v6238;

    // 0x142313cb0: add rax, rsi
    rax = v5912;

    // 0x142313cb3: mov rdx, qword ptr [rbp - 8]
    rdx = v5942;

    // 0x142313cbb: mov r11, r8
    r11 = v6073;

    // 0x142313cbe: sub rcx, rdx
    rcx = v6246;

    // 0x142313cc1: add rax, rdx
    rax = v6254;

    // 0x142313cc8: add rax, rcx
    rax = v6278;

    // 0x142313ccb: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2673;

    // 0x142313ccf: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5736;

    // 0x142313cda: or r11, rdi
    r11 = v6038;

    // 0x142313ce7: mov rdx, qword ptr [rbp - 0x100]
    rdx = v2943;

    // 0x142313d04: imul rdx, r14
    rdx = t172;

    // 0x142313d1a: mov r10, qword ptr [rbp - 0x70]
    r10 = v4617;

    // 0x142313d1e: lea r12, [rax + r10]
    r12 = t173;

    // 0x142313d22: sub r12, qword ptr [rbp - 0x18]
    r12 = t174;

    // 0x142313d26: imul r12, r14
    r12 = t175;

    // 0x142313d2a: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4552;

    // 0x142313d31: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v5798;

    // 0x142313d38: sub rcx, rdi
    rcx = t176;

    // 0x142313d45: add rcx, r10
    rcx = t177;

    // 0x142313d48: imul r14, rcx
    r14 = t178;

    // 0x142313d4c: mov rax, qword ptr [rbp - 0x48]
    rax = v4841;

    // 0x142313d50: sub rax, r14
    rax = t179;

    // 0x142313d53: sub rax, rdi
    rax = t180;

    // 0x142313d56: add rax, r10
    rax = t181;

    // 0x142313d5d: sub rcx, rax
    rcx = v6408;

    // 0x142313d60: sub rcx, r14
    rcx = t182;

    // 0x142313d63: add r14, rdi
    r14 = t183;

    // 0x142313d66: add r14, rax
    r14 = v6466;

    // 0x142313d73: add r10, r14
    r10 = t184;

    // 0x142313d7a: add r10, rcx
    r10 = v6484;

    // 0x142313d81: mov r10, qword ptr [rbp - 0x58]
    r10 = v4565;

    // 0x142313d97: add rax, r10
    rax = v6515;

    // 0x142313da8: mov r14, qword ptr [rbp - 0xf8]
    r14 = v3890;

    // 0x142313daf: imul r10, r14
    r10 = t185;

    // 0x142313db7: add r10, r14
    r10 = v6548;

    // 0x142313dbe: mov r14, qword ptr [rbp - 0x38]
    r14 = v3727;

    // 0x142313dc2: mov r10, qword ptr [rbp - 0xe8]
    r10 = v4578;

    // 0x142313dc9: sub r10, r14
    r10 = t186;

    // 0x142313dcc: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5818;

    // 0x142313dd3: sub r10, rcx
    r10 = t187;

    // 0x142313dd6: mov rax, r10
    rax = v6591;

    // 0x142313de3: add r10, rax
    r10 = t188;

    // 0x142313de6: mov rdi, qword ptr [rbp - 0x80]
    rdi = v6150;

    // 0x142313dea: or rdi, r11
    rdi = v6324;

    // 0x142313ded: mov rax, qword ptr [rbp - 0x28]
    rax = v4704;

    // 0x142313df1: or rdi, rax
    rdi = v6620;

    // 0x142313df4: imul rdi, r10
    rdi = t189;

    // 0x142313e08: add r10, rdi
    r10 = t190;

    // 0x142313e12: add rdx, qword ptr [rbp - 0x40]
    rdx = t191;

    // 0x142313e16: sub r8, rdx
    r8 = t192;

    // 0x142313e1d: sub rsi, rdx
    rsi = t192;

    // 0x142313e20: add rdx, r8
    rdx = v6670;

    // 0x142313e23: sub rsi, r8
    rsi = v6690;

    // 0x142313e2a: add rsi, rdx
    rsi = v6698;

    // 0x142313e34: or r15, r11
    r15 = v6175;

    // 0x142313e37: or r15, rax
    r15 = t193;

    // 0x142313e3a: mov rax, qword ptr [rbp - 0xf0]
    rax = v4630;

    // 0x142313e41: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4591;

    // 0x142313e45: sub rcx, rax
    rcx = t194;

    // 0x142313e48: imul r15, rcx
    r15 = t195;

    // 0x142313e4c: add r15, rax
    r15 = t196;

    // 0x142313e60: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4617;

    // 0x142313e64: imul rax, rdx
    rax = t197;

    // 0x142313e68: mov rdi, qword ptr [rbp - 8]
    rdi = v6359;

    // 0x142313e6c: add rax, rdi
    rax = t198;

    // 0x142313e6f: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5838;

    // 0x142313e73: sub rax, rsi
    rax = t199;

    // 0x142313e76: sub rax, r12
    rax = t200;

    // 0x142313e87: imul rcx, rdx
    rcx = t201;

    // 0x142313e8b: add rcx, rdi
    rcx = t202;

    // 0x142313e8e: sub rcx, rsi
    rcx = t203;

    // 0x142313e91: sub rcx, r12
    rcx = t204;

    // 0x142313e94: sub rcx, rax
    rcx = v6848;

    // 0x142313e9e: add rsi, r12
    rsi = t205;

    // 0x142313ea1: add rsi, rax
    rsi = v6876;

    // 0x142313eae: add rax, rsi
    rax = t206;

    // 0x142313eb1: add rax, rcx
    rax = v6894;

    // 0x142313ebb: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4773;

    // 0x142313ebf: add rcx, qword ptr [rbp - 0x78]
    rcx = t207;

    // 0x142313ecd: add rax, rcx
    rax = t208;

    // 0x142313ed0: add rax, qword ptr [rbp - 0x88]
    rax = v6933;

    // 0x142313ee1: add r9, qword ptr [rbp - 0x20]
    r9 = t209;

    // 0x142313ee5: add r9, qword ptr [rbp - 0x50]
    r9 = v6968;

    // 0x142313ee9: add r9, qword ptr [rbp - 0xa0]
    r9 = v6976;

    // 0x142313ef0: add r9, qword ptr [rbp - 0x98]
    r9 = v6984;

    // 0x142313ef7: add r9, qword ptr [rbp - 0x90]
    r9 = v6992;

    // 0x142313f08: add rax, r9
    rax = t210;

    // 0x142313f0b: add rax, qword ptr [rbp - 0x10]
    rax = t211;

    // 0x142313f0f: mov r12, rbx
    r12 = v6298;

    // 0x142313f19: pop rbp
    rbp = v2057;

    // 0x14045e1b7: mov rsp, r12
    rsp = v7026;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6290;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6496;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6527;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6558;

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
    r9 = v6651;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6718;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6767;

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
    rdx = v6902;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14045e1c7: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t212;
    *(uint8_t*)0x7fff001fee4e = t213;
    *(uint8_t*)0x7fff001fee4d = t214;
    *(uint8_t*)0x7fff001fee4c = t215;
    *(uint8_t*)0x7fff001fee4b = t216;
    *(uint8_t*)0x7fff001fee4a = t217;
    *(uint8_t*)0x7fff001fee49 = t218;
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
    *(uint8_t*)0x7fff001fee77 = t219;
    *(uint8_t*)0x7fff001fee76 = t220;
    *(uint8_t*)0x7fff001fee75 = t221;
    *(uint8_t*)0x7fff001fee74 = t222;
    *(uint8_t*)0x7fff001fee73 = t223;
    *(uint8_t*)0x7fff001fee72 = t224;
    *(uint8_t*)0x7fff001fee71 = t225;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t226;
    *(uint8_t*)0x7fff001fee96 = t227;
    *(uint8_t*)0x7fff001fee95 = t228;
    *(uint8_t*)0x7fff001fee94 = t229;
    *(uint8_t*)0x7fff001fee93 = t230;
    *(uint8_t*)0x7fff001fee92 = t231;
    *(uint8_t*)0x7fff001fee91 = t232;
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
    *(uint8_t*)0x7fff001feecf = t233;
    *(uint8_t*)0x7fff001feece = t234;
    *(uint8_t*)0x7fff001feecd = t235;
    *(uint8_t*)0x7fff001feecc = t236;
    *(uint8_t*)0x7fff001feecb = t237;
    *(uint8_t*)0x7fff001feeca = t238;
    *(uint8_t*)0x7fff001feec9 = t239;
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
    *(uint8_t*)0x7fff001fee27 = t240;
    *(uint8_t*)0x7fff001fee26 = t241;
    *(uint8_t*)0x7fff001fee25 = t242;
    *(uint8_t*)0x7fff001fee24 = t243;
    *(uint8_t*)0x7fff001fee23 = t244;
    *(uint8_t*)0x7fff001fee22 = t245;
    *(uint8_t*)0x7fff001fee21 = t246;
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
    *(uint8_t*)0x7fff001fef2f = t247;
    *(uint8_t*)0x7fff001fef2e = t248;
    *(uint8_t*)0x7fff001fef2d = t249;
    *(uint8_t*)0x7fff001fef2c = t250;
    *(uint8_t*)0x7fff001fef2b = t251;
    *(uint8_t*)0x7fff001fef2a = t252;
    *(uint8_t*)0x7fff001fef29 = t253;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t254;
    *(uint8_t*)0x7fff001fef3e = t255;
    *(uint8_t*)0x7fff001fef3d = t256;
    *(uint8_t*)0x7fff001fef3c = t257;
    *(uint8_t*)0x7fff001fef3b = t258;
    *(uint8_t*)0x7fff001fef3a = t259;
    *(uint8_t*)0x7fff001fef39 = t260;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t261;
    *(uint8_t*)0x7fff001fef46 = t262;
    *(uint8_t*)0x7fff001fef45 = t263;
    *(uint8_t*)0x7fff001fef44 = t264;
    *(uint8_t*)0x7fff001fef43 = t265;
    *(uint8_t*)0x7fff001fef42 = t266;
    *(uint8_t*)0x7fff001fef41 = t267;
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
    *(uint8_t*)0x7fff001fef67 = t268;
    *(uint8_t*)0x7fff001fef66 = t269;
    *(uint8_t*)0x7fff001fef65 = t270;
    *(uint8_t*)0x7fff001fef64 = t271;
    *(uint8_t*)0x7fff001fef63 = t272;
    *(uint8_t*)0x7fff001fef62 = t273;
    *(uint8_t*)0x7fff001fef61 = t274;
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
    *(uint8_t*)0x7fff001fef97 = t275;
    *(uint8_t*)0x7fff001fef96 = t276;
    *(uint8_t*)0x7fff001fef95 = t277;
    *(uint8_t*)0x7fff001fef94 = t278;
    *(uint8_t*)0x7fff001fef93 = t279;
    *(uint8_t*)0x7fff001fef92 = t280;
    *(uint8_t*)0x7fff001fef91 = t281;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t282;
    *(uint8_t*)0x7fff001fef9e = t283;
    *(uint8_t*)0x7fff001fef9d = t284;
    *(uint8_t*)0x7fff001fef9c = t285;
    *(uint8_t*)0x7fff001fef9b = t286;
    *(uint8_t*)0x7fff001fef9a = t287;
    *(uint8_t*)0x7fff001fef99 = t288;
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
    *(uint8_t*)0x7fff001fefb7 = t289;
    *(uint8_t*)0x7fff001fefb6 = t290;
    *(uint8_t*)0x7fff001fefb5 = t291;
    *(uint8_t*)0x7fff001fefb4 = t292;
    *(uint8_t*)0x7fff001fefb3 = t293;
    *(uint8_t*)0x7fff001fefb2 = t294;
    *(uint8_t*)0x7fff001fefb1 = t295;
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

    // 0x140410f36: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142b8fa3b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142b8fa49: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142b8fa5e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x61;
    *(uint8_t*)0x7fff001fefe6 = 0x35;
    *(uint8_t*)0x7fff001fefe5 = 0xd6;
    *(uint8_t*)0x7fff001fefe4 = 0x37;
    *(uint8_t*)0x7fff001fefe3 = 0x31;
    *(uint8_t*)0x7fff001fefe2 = 0x6d;
    *(uint8_t*)0x7fff001fefe1 = 0xb4;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14231319e: push rbp
    *(uint8_t*)0x7fff001fee37 = t268;
    *(uint8_t*)0x7fff001fee36 = t269;
    *(uint8_t*)0x7fff001fee35 = t270;
    *(uint8_t*)0x7fff001fee34 = t271;
    *(uint8_t*)0x7fff001fee33 = t272;
    *(uint8_t*)0x7fff001fee32 = t273;
    *(uint8_t*)0x7fff001fee31 = t274;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1423131c3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x27e9dd9fe208972f;

    // 0x1423131d6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x27e9dd9fe2089730;

    // 0x1423131dd: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2840;

    // 0x1423131ee: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x14231321f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x99be6da36e3e2e0c;

    // 0x142313226: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2930;

    // 0x142313232: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2943;

    // 0x142313260: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2995;

    // 0x142313270: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x897ca8aec9cd3a3c;

    // 0x142313277: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3031;

    // 0x14231329f: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3079;

    // 0x1423132f4: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3162;

    // 0x142313336: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14231333d: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142313346: mov dword ptr [rbp - 0x38], ecx
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x14231334b: mov dword ptr [rbp - 0x40], ebx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x142313390: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14231339e: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x1423133a5: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423133b2: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423133c3: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14231340e: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14231341b: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142313436: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142313443: cmp r13d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142313451: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x3d;
    *(uint64_t*)0x7fff001fedf8 = v3727;

    // 0x14231348f: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x1e;
    *(uint8_t*)0x7fff001fedf6 = 0x22;
    *(uint8_t*)0x7fff001fedf5 = 0xdf;
    *(uint8_t*)0x7fff001fedf4 = 0xc3;
    *(uint8_t*)0x7fff001fedf3 = 0xfe;
    *(uint8_t*)0x7fff001fedf2 = 0x6e;
    *(uint8_t*)0x7fff001fedf1 = 0x7;
    *(uint64_t*)0x7fff001fedf0 = v3768;

    // 0x14231357e: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t296;
    *(uint8_t*)0x7fff001fed3e = t297;
    *(uint8_t*)0x7fff001fed3d = t298;
    *(uint8_t*)0x7fff001fed3c = t299;
    *(uint8_t*)0x7fff001fed3b = t300;
    *(uint8_t*)0x7fff001fed3a = t301;
    *(uint8_t*)0x7fff001fed39 = t302;
    *(uint64_t*)0x7fff001fed38 = v3890;

    // 0x1423135f8: cmp r10, rcx
    *(bytes<0>*)<sym> = t303;

    // 0x1423135fe: and edx, edi
    *(bytes<0>*)<sym> = t304;

    // 0x1423136ff: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x93;
    *(uint8_t*)0x7fff001fedbe = 0x73;
    *(uint8_t*)0x7fff001fedbd = 0xa;
    *(uint8_t*)0x7fff001fedbc = 0x73;
    *(uint8_t*)0x7fff001fedbb = 0x77;
    *(uint8_t*)0x7fff001fedba = 0x2f;
    *(uint8_t*)0x7fff001fedb9 = 0xb0;
    *(uint64_t*)0x7fff001fedb8 = v4526;

    // 0x142313707: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2f = t305;
    *(uint8_t*)0x7fff001fee2e = t306;
    *(uint8_t*)0x7fff001fee2d = t307;
    *(uint8_t*)0x7fff001fee2c = t308;
    *(uint8_t*)0x7fff001fee2b = t309;
    *(uint8_t*)0x7fff001fee2a = t310;
    *(uint8_t*)0x7fff001fee29 = t311;
    *(uint64_t*)0x7fff001fee28 = v4539;

    // 0x14231370f: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = t312;
    *(uint8_t*)0x7fff001fed56 = t313;
    *(uint8_t*)0x7fff001fed55 = t314;
    *(uint8_t*)0x7fff001fed54 = t315;
    *(uint8_t*)0x7fff001fed53 = t316;
    *(uint8_t*)0x7fff001fed52 = t317;
    *(uint8_t*)0x7fff001fed51 = t318;
    *(uint64_t*)0x7fff001fed50 = v4552;

    // 0x14231371a: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v4565;

    // 0x142313725: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = t319;
    *(uint8_t*)0x7fff001fed4e = t320;
    *(uint8_t*)0x7fff001fed4d = t321;
    *(uint8_t*)0x7fff001fed4c = t322;
    *(uint8_t*)0x7fff001fed4b = t323;
    *(uint8_t*)0x7fff001fed4a = t324;
    *(uint8_t*)0x7fff001fed49 = t325;
    *(uint64_t*)0x7fff001fed48 = v4578;

    // 0x142313733: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = t326;
    *(uint8_t*)0x7fff001fedd6 = t327;
    *(uint8_t*)0x7fff001fedd5 = t328;
    *(uint8_t*)0x7fff001fedd4 = t329;
    *(uint8_t*)0x7fff001fedd3 = t330;
    *(uint8_t*)0x7fff001fedd2 = t331;
    *(uint8_t*)0x7fff001fedd1 = t332;
    *(uint64_t*)0x7fff001fedd0 = v4591;

    // 0x14231373e: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = t333;
    *(uint8_t*)0x7fff001fed5e = t334;
    *(uint8_t*)0x7fff001fed5d = t335;
    *(uint8_t*)0x7fff001fed5c = t336;
    *(uint8_t*)0x7fff001fed5b = t337;
    *(uint8_t*)0x7fff001fed5a = t338;
    *(uint8_t*)0x7fff001fed59 = t339;
    *(uint64_t*)0x7fff001fed58 = v4604;

    // 0x14231374c: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = t340;
    *(uint8_t*)0x7fff001fedc6 = t341;
    *(uint8_t*)0x7fff001fedc5 = t342;
    *(uint8_t*)0x7fff001fedc4 = t343;
    *(uint8_t*)0x7fff001fedc3 = t344;
    *(uint8_t*)0x7fff001fedc2 = t345;
    *(uint8_t*)0x7fff001fedc1 = t346;
    *(uint64_t*)0x7fff001fedc0 = v4617;

    // 0x142313757: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x4c;
    *(uint8_t*)0x7fff001fed46 = 0x21;
    *(uint8_t*)0x7fff001fed45 = 0x80;
    *(uint8_t*)0x7fff001fed44 = 0xb8;
    *(uint8_t*)0x7fff001fed43 = 0xcf;
    *(uint8_t*)0x7fff001fed42 = 0xb3;
    *(uint8_t*)0x7fff001fed41 = 0x46;
    *(uint64_t*)0x7fff001fed40 = v4630;

    // 0x142313766: mov qword ptr [r14 + rcx], r12
    *(uint8_t*)0x7fff001ff00f = 0x1e;
    *(uint8_t*)0x7fff001ff00e = 0x22;
    *(uint8_t*)0x7fff001ff00d = 0xdf;
    *(uint8_t*)0x7fff001ff00c = 0xc3;
    *(uint8_t*)0x7fff001ff00b = 0xfe;
    *(uint8_t*)0x7fff001ff00a = 0x6e;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v3876;

    // 0x142313784: cmp r11, rax
    *(bytes<0>*)<sym> = t347;

    // 0x14231378f: movzx eax, r8b
    *(bytes<0>*)<sym> = t348;
    *(bytes<0>*)<sym> = t349;

    // 0x142313793: and ecx, eax
    *(bytes<0>*)<sym> = t350;

    // 0x142313798: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t351;
    *(uint8_t*)0x7fff001fee0e = t352;
    *(uint8_t*)0x7fff001fee0d = t353;
    *(uint8_t*)0x7fff001fee0c = t354;
    *(uint8_t*)0x7fff001fee0b = t355;
    *(uint8_t*)0x7fff001fee0a = t356;
    *(uint8_t*)0x7fff001fee09 = t357;
    *(uint64_t*)0x7fff001fee08 = v4704;

    // 0x1423137c8: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t358;
    *(uint8_t*)0x7fff001fee06 = t359;
    *(uint8_t*)0x7fff001fee05 = t360;
    *(uint8_t*)0x7fff001fee04 = t361;
    *(uint8_t*)0x7fff001fee03 = t362;
    *(uint8_t*)0x7fff001fee02 = t363;
    *(uint8_t*)0x7fff001fee01 = t364;
    *(uint64_t*)0x7fff001fee00 = v4773;

    // 0x1423138ae: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t365;
    *(uint8_t*)0x7fff001fedee = t366;
    *(uint8_t*)0x7fff001feded = t367;
    *(uint8_t*)0x7fff001fedec = t368;
    *(uint8_t*)0x7fff001fedeb = t369;
    *(uint8_t*)0x7fff001fedea = t370;
    *(uint8_t*)0x7fff001fede9 = t371;
    *(uint64_t*)0x7fff001fede8 = v4841;

    // 0x1423138ff: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5132;

    // 0x14231391a: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5160;

    // 0x142313a7e: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5566;

    // 0x142313af9: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t372;
    *(uint8_t*)0x7fff001fee26 = t373;
    *(uint8_t*)0x7fff001fee25 = t374;
    *(uint8_t*)0x7fff001fee24 = t375;
    *(uint8_t*)0x7fff001fee23 = t376;
    *(uint8_t*)0x7fff001fee22 = t377;
    *(uint8_t*)0x7fff001fee21 = t378;
    *(uint64_t*)0x7fff001fee20 = v5736;

    // 0x142313b24: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xb8;
    *(uint8_t*)0x7fff001fed86 = 0x68;
    *(uint8_t*)0x7fff001fed85 = 0x84;
    *(uint8_t*)0x7fff001fed84 = 0x41;
    *(uint8_t*)0x7fff001fed83 = 0xa7;
    *(uint8_t*)0x7fff001fed82 = 0x60;
    *(uint8_t*)0x7fff001fed81 = 0x1c;
    *(uint64_t*)0x7fff001fed80 = v5776;

    // 0x142313b3b: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0xca;
    *(uint8_t*)0x7fff001fed7e = 0x54;
    *(uint8_t*)0x7fff001fed7d = 0x37;
    *(uint8_t*)0x7fff001fed7c = 0xeb;
    *(uint8_t*)0x7fff001fed7b = 0x1b;
    *(uint8_t*)0x7fff001fed7a = 0xbe;
    *(uint8_t*)0x7fff001fed79 = 0x49;
    *(uint64_t*)0x7fff001fed78 = v5798;

    // 0x142313b4f: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0xde;
    *(uint8_t*)0x7fff001fed8e = 0xe9;
    *(uint8_t*)0x7fff001fed8d = 0xa5;
    *(uint8_t*)0x7fff001fed8c = 0x7;
    *(uint8_t*)0x7fff001fed8b = 0xce;
    *(uint8_t*)0x7fff001fed8a = 0xb8;
    *(uint8_t*)0x7fff001fed89 = 0xc2;
    *(uint64_t*)0x7fff001fed88 = v5818;

    // 0x142313b63: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x15;
    *(uint8_t*)0x7fff001fee1e = 0x1b;
    *(uint8_t*)0x7fff001fee1d = 0x15;
    *(uint8_t*)0x7fff001fee1c = 0x68;
    *(uint8_t*)0x7fff001fee1b = 0x65;
    *(uint8_t*)0x7fff001fee1a = 0x17;
    *(uint8_t*)0x7fff001fee19 = 0xa5;
    *(uint64_t*)0x7fff001fee18 = v5838;

    // 0x142313baf: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t379;
    *(uint8_t*)0x7fff001fee2e = t380;
    *(uint8_t*)0x7fff001fee2d = t381;
    *(uint8_t*)0x7fff001fee2c = t382;
    *(uint8_t*)0x7fff001fee2b = t383;
    *(uint8_t*)0x7fff001fee2a = t384;
    *(uint8_t*)0x7fff001fee29 = t385;
    *(uint64_t*)0x7fff001fee28 = v5942;

    // 0x142313bf7: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t386;
    *(uint8_t*)0x7fff001fee16 = t387;
    *(uint8_t*)0x7fff001fee15 = t388;
    *(uint8_t*)0x7fff001fee14 = t389;
    *(uint8_t*)0x7fff001fee13 = t390;
    *(uint8_t*)0x7fff001fee12 = t391;
    *(uint8_t*)0x7fff001fee11 = t392;
    *(uint64_t*)0x7fff001fee10 = v6005;

    // 0x142313c12: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6040;

    // 0x142313c31: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6075;

    // 0x142313c53: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6110;

    // 0x142313c70: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6150;

    // 0x142313c7e: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6182;

    // 0x142313c89: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6197;

    // 0x142313cd3: mov qword ptr [rbx], rcx
    *(uint8_t*)0x7fff001fee47 = t393;
    *(uint8_t*)0x7fff001fee46 = t394;
    *(uint8_t*)0x7fff001fee45 = t395;
    *(uint8_t*)0x7fff001fee44 = t396;
    *(uint8_t*)0x7fff001fee43 = t397;
    *(uint8_t*)0x7fff001fee42 = t398;
    *(uint8_t*)0x7fff001fee41 = t399;
    *(uint64_t*)0x7fff001fee40 = v6300;

    // 0x142313cd6: mov qword ptr [rbx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t400;
    *(uint8_t*)0x7fff001fee4e = t401;
    *(uint8_t*)0x7fff001fee4d = t402;
    *(uint8_t*)0x7fff001fee4c = t403;
    *(uint8_t*)0x7fff001fee4b = t404;
    *(uint8_t*)0x7fff001fee4a = t405;
    *(uint8_t*)0x7fff001fee49 = t406;
    *(uint64_t*)0x7fff001fee48 = v6290;

    // 0x142313d16: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x15;
    *(uint8_t*)0x7fff001fee2e = 0x1b;
    *(uint8_t*)0x7fff001fee2d = 0x15;
    *(uint8_t*)0x7fff001fee2c = 0x67;
    *(uint8_t*)0x7fff001fee2b = 0x25;
    *(uint8_t*)0x7fff001fee2a = 0x4;
    *(uint8_t*)0x7fff001fee29 = 0x60;
    *(uint64_t*)0x7fff001fee28 = v6359;

    // 0x142313d7d: mov qword ptr [rbx + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t407;
    *(uint8_t*)0x7fff001fee76 = t408;
    *(uint8_t*)0x7fff001fee75 = t409;
    *(uint8_t*)0x7fff001fee74 = t410;
    *(uint8_t*)0x7fff001fee73 = t411;
    *(uint8_t*)0x7fff001fee72 = t412;
    *(uint8_t*)0x7fff001fee71 = t413;
    *(uint64_t*)0x7fff001fee70 = v6496;

    // 0x142313d9a: mov qword ptr [rbx + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6527;

    // 0x142313dba: mov qword ptr [rbx + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t414;
    *(uint8_t*)0x7fff001fee96 = t415;
    *(uint8_t*)0x7fff001fee95 = t416;
    *(uint8_t*)0x7fff001fee94 = t417;
    *(uint8_t*)0x7fff001fee93 = t418;
    *(uint8_t*)0x7fff001fee92 = t419;
    *(uint8_t*)0x7fff001fee91 = t420;
    *(uint64_t*)0x7fff001fee90 = v6558;

    // 0x142313e0b: mov qword ptr [rbx + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t421;
    *(uint8_t*)0x7fff001fef2e = t422;
    *(uint8_t*)0x7fff001fef2d = t423;
    *(uint8_t*)0x7fff001fef2c = t424;
    *(uint8_t*)0x7fff001fef2b = t425;
    *(uint8_t*)0x7fff001fef2a = t426;
    *(uint8_t*)0x7fff001fef29 = t427;
    *(uint64_t*)0x7fff001fef28 = v6651;

    // 0x142313e2d: mov qword ptr [rbx + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t428;
    *(uint8_t*)0x7fff001fef36 = t429;
    *(uint8_t*)0x7fff001fef35 = t430;
    *(uint8_t*)0x7fff001fef34 = t431;
    *(uint8_t*)0x7fff001fef33 = t432;
    *(uint8_t*)0x7fff001fef32 = t433;
    *(uint8_t*)0x7fff001fef31 = t434;
    *(uint64_t*)0x7fff001fef30 = v6718;

    // 0x142313e4f: mov qword ptr [rbx + 0x100], r15
    *(uint8_t*)0x7fff001fef47 = t435;
    *(uint8_t*)0x7fff001fef46 = t436;
    *(uint8_t*)0x7fff001fef45 = t437;
    *(uint8_t*)0x7fff001fef44 = t438;
    *(uint8_t*)0x7fff001fef43 = t439;
    *(uint8_t*)0x7fff001fef42 = t440;
    *(uint8_t*)0x7fff001fef41 = t441;
    *(uint64_t*)0x7fff001fef40 = v6767;

    // 0x142313eb4: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t442;
    *(uint8_t*)0x7fff001fefb6 = t443;
    *(uint8_t*)0x7fff001fefb5 = t444;
    *(uint8_t*)0x7fff001fefb4 = t445;
    *(uint8_t*)0x7fff001fefb3 = t446;
    *(uint8_t*)0x7fff001fefb2 = t447;
    *(uint8_t*)0x7fff001fefb1 = t448;
    *(uint64_t*)0x7fff001fefb0 = v6902;

    // 0x142313ed7: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t449;
    *(uint8_t*)0x7fff001fefde = t450;
    *(uint8_t*)0x7fff001fefdd = t451;
    *(uint8_t*)0x7fff001fefdc = t452;
    *(uint8_t*)0x7fff001fefdb = t453;
    *(uint8_t*)0x7fff001fefda = t454;
    *(uint8_t*)0x7fff001fefd9 = t455;
    *(uint64_t*)0x7fff001fefd8 = v6941;

    // 0x14045e1ba: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xe1;
    *(uint64_t*)0x7fff001fee38 = 0x14045e1bf;

    // 0x14045e1c7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xe1;
    *(uint64_t*)0x7fff001feff8 = 0x14045e1cb;

    // 0x1e22dfc3fe6e07bf: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t456;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t456;

    // 0x1e22dfc3fe6e07c1: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t457;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t457;

    // 0x1e22dfc3fe6e07c3: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t458;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t458;

    // 0x1e22dfc3fe6e07c5: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t459;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t459;

    // 0x1e22dfc3fe6e07c7: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t460;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t460;

    // 0x1e22dfc3fe6e07c9: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t461;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t461;

    // 0x1e22dfc3fe6e07cb: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t462;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t462;

    // 0x1e22dfc3fe6e07cd: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t463;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t463;

    // 0x1e22dfc3fe6e07cf: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t464;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t464;

    // 0x1e22dfc3fe6e07d1: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t465;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t465;

    // 0x1e22dfc3fe6e07d3: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t466;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t466;

    // 0x1e22dfc3fe6e07d5: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t467;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t467;

    // 0x1e22dfc3fe6e07d7: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t468;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t468;

    // 0x1e22dfc3fe6e07d9: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t469;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t469;

    // 0x1e22dfc3fe6e07db: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t470;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t470;

    // 0x1e22dfc3fe6e07dd: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t471;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t471;

    // 0x1e22dfc3fe6e07df: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t472;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t472;

    // 0x1e22dfc3fe6e07e1: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t473;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t473;

    // 0x1e22dfc3fe6e07e3: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t474;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t474;

    // 0x1e22dfc3fe6e07e5: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t475;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t475;

    // 0x1e22dfc3fe6e07e7: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t476;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t476;

    // 0x1e22dfc3fe6e07e9: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t477;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t477;

    // 0x1e22dfc3fe6e07eb: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t478;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t478;

    // 0x1e22dfc3fe6e07ed: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t479;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t479;

    // 0x1e22dfc3fe6e07ef: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t480;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t480;

    // 0x1e22dfc3fe6e07f1: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t481;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t481;

    // 0x1e22dfc3fe6e07f3: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t482;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t482;

    // 0x1e22dfc3fe6e07f5: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t483;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t483;

    // 0x1e22dfc3fe6e07f7: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t484;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t484;

    // 0x1e22dfc3fe6e07f9: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t485;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t485;

    // 0x1e22dfc3fe6e07fb: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t486;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t486;

    // 0x1e22dfc3fe6e07fd: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t487;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t487;

    // 0x1e22dfc3fe6e07ff: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t488;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t488;

    // 0x1e22dfc3fe6e0801: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t489;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t489;

    // 0x1e22dfc3fe6e0803: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t490;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t490;

    // 0x1e22dfc3fe6e0805: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t491;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t491;

    // 0x1e22dfc3fe6e0807: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t492;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t492;

    // 0x1e22dfc3fe6e0809: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t493;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t493;

    // 0x1e22dfc3fe6e080b: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t494;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t494;

    // 0x1e22dfc3fe6e080d: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t495;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t495;

    // 0x1e22dfc3fe6e080f: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t496;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t496;

    // 0x1e22dfc3fe6e0811: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t497;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t497;

    // 0x1e22dfc3fe6e0813: add byte ptr [rax], al
    *(uint8_t*)0x1e22dfc3fe6e07bf = t498;
    *(uint8_t*)0x1e22dfc3fe6e07bf = t498;
```
