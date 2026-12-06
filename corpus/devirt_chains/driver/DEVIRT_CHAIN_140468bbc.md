# Devirtualized pseudocode — chain driver_140468bbc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140468bbc` |
| seed | `0x927a0f64f10a2687` |
| insns_emulated | `3787` |
| expected_insns | `1110` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb75025aa16b43337` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1040 |
| raw mem_writes | 6444 |
| stmts after lifting | 2338 |
| constant-only writes before fold | 1220 |
| constant-only writes after fold  | 1220 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 617 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.47 |

## Final register state (meta.final_regs)

```
   rax = 0xb75025aa16b41ec9
   rcx = 0x600000000400
   rdx = 0x7fff001ff050
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb75025aa16b43339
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
   t87 = concat(0x0, (0x1 & ((v4683 == 1) ? 0x1 : 0x0)))
   t88 = (v4734 ^ v4509)
   t89 = concat(0x0, ((v4774 == 0) ? 0x1 : 0x0))
   t90 = concat(0x0, ((v4774 == 1) ? 0x1 : 0x0))
   t91 = (v4047 ^ v4793)
   t92 = (v4795 * v4793)
   t93 = (v4806 >> 0x3c)
   t94 = (v4815 >> 0x20)
   t95 = (v4817 >> (zext<64>(extract<7:0>(v4808)) & 0x3f))
   t96 = zext<?>(v4832)
   t97 = zext<?>(v4835)
   t98 = (v4824 ^ v4802)
   t99 = (v4854 * v4793)
  t100 = (v4861 ^ v4509)
  t101 = (v4551 + v4513)
  t102 = (v4891 - v4883)
  t103 = (v4901 + v4893)
  t104 = (v4903 * v4836)
  t105 = (v4921 ^ v4919)
  t106 = (v4925 * v4919)
  t107 = (v4936 >> 0x3c)
  t108 = (v4945 >> 0x20)
  t109 = (v4947 >> (zext<64>(extract<7:0>(v4938)) & 0x3f))
  t110 = (v4911 + v4883)
  t111 = (v4954 ^ v4932)
  t112 = (v4969 * v4919)
  t113 = (v4982 ^ v4980)
  t114 = (v4986 * v4980)
  t115 = (v4997 >> 0x3c)
  t116 = (v5006 >> 0x20)
  t117 = (v5008 >> (zext<64>(extract<7:0>(v4999)) & 0x3f))
  t118 = (v5015 ^ v4993)
  t119 = (v5022 * v4980)
  t120 = (v4976 ^ v5029)
  t121 = (v5040 ^ v5033)
  t122 = (v4923 ^ v5049)
  t123 = (v5051 * v5049)
  t124 = (v5062 >> 0x3c)
  t125 = (v5071 >> 0x20)
  t126 = (v5073 >> (zext<64>(extract<7:0>(v5064)) & 0x3f))
  t127 = (v5080 ^ v5058)
  t128 = (v5087 * v5049)
  t129 = (v5094 ^ v5029)
  t130 = (v5107 ^ v5105)
  t131 = (v5122 * v5105)
  t132 = (v5133 >> 0x3c)
  t133 = (v5142 >> 0x20)
  t134 = (v5144 >> (zext<64>(extract<7:0>(v5135)) & 0x3f))
  t135 = (v5158 ^ v5098)
  t136 = (v5160 | v5042)
  t137 = (v5151 ^ v5129)
  t138 = (v5174 * v5105)
  t139 = (v5181 ^ v5029)
  t140 = (v5192 ^ v5185)
  t141 = (v5212 - v4961)
  t142 = (v5194 | v5167)
  t143 = concat(0x0, ((v5251 == 1) ? 0x1 : 0x0))
  t144 = (v5259 ^ v5257)
  t145 = (v5261 * v5257)
  t146 = (v5272 >> 0x3c)
  t147 = (v5281 >> 0x20)
  t148 = (v5283 >> (zext<64>(extract<7:0>(v5274)) & 0x3f))
  t149 = zext<?>(v5297)
  t150 = (v5290 ^ v5268)
  t151 = (v5318 * v5257)
  t152 = (v5325 ^ v5029)
  t153 = (v5329 - v4961)
  t154 = (v5336 - v5235)
  t155 = (v5394 + v5344)
  t156 = (v5396 * v5305)
  t157 = (v5235 + v5634)
  t158 = (v5649 + v4961)
  t159 = (v5659 - v5651)
  t160 = (v5789 - v4961)
  t161 = (v5791 - v5235)
  t162 = (v5799 - v5634)
  t163 = (v5807 - v5682)
  t164 = (v5823 + v5815)
  t165 = (v5651 + v5835)
  t166 = (v5848 + v5682)
  t167 = (v5864 + v5856)
  t168 = (v5897 & v5910)
  t169 = (v5923 >> 0x24)
  t170 = (v6428 - v6421)
  t171 = (v6449 * v6453)
  t172 = (v6455 + v6421)
  t173 = -(v6485)
  t174 = (v6455 + v6497)
  t175 = (v6451 - v6501)
  t176 = (v6517 - v6485)
  t177 = (v6485 + v6497)
  t178 = (v6519 - v6497)
  t179 = (v6543 | v5222)
  t180 = (v6552 | v6567)
  t181 = (v6587 * v6569)
  t182 = (v6527 + v6589)
  t183 = (v6535 - v6589)
  t184 = (v6509 - v6589)
  t185 = (v6593 + v6619)
  t186 = (v6609 - v6619)
  t187 = (v6664 + v4984)
  t188 = (v6453 * v6695)
  t189 = (v6666 - v6697)
  t190 = (v6695 - v6697)
  t191 = (v6713 - v6709)
  t192 = (v6697 + v6676)
  t193 = (v6729 + v6709)
  t194 = (v6747 | v6554)
  t195 = (v6754 | v6567)
  t196 = (v6721 * v6772)
  t197 = (v6737 + v6790)
  t198 = zext<?>(v6817)
  t199 = zext<?>(v6825)
  t200 = zext<?>(v6830)
  t201 = zext<?>(v6841)
  t202 = zext<?>(v6844)
  t203 = zext<?>(v6852)
  t204 = zext<?>(v6860)
  t205 = (v6868 >> 0x1a)
  t206 = zext<?>(v6888)
  t207 = zext<?>(v6891)
  t208 = zext<?>(v6908)
  t209 = zext<?>(v6911)
  t210 = concat(0x0, (((~(v6928) & ~(v6932)) == 1) ? 0x1 : 0x0))
  t211 = concat(0x0, (((~(v6945) & ~(v6949)) == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v6953)
  t213 = zext<?>(v6964)
  t214 = zext<?>(v6973)
  t215 = (v6974 << 0x1a)
  t216 = (v6861 | v6984)
  t217 = zext<?>(v7000)
  t218 = zext<?>(v7008)
  t219 = (v6815 >> 0x34)
  t220 = zext<?>(v7032)
  t221 = concat(0x0, (((~(v7049) & ~(v7053)) == 1) ? 0x1 : 0x0))
  t222 = zext<?>(v7057)
  t223 = concat(0x0, ((v7078 == 1) ? 0x1 : 0x0))
  t224 = zext<?>(v7082)
  t225 = zext<?>(v7090)
  t226 = concat(0x0, (((~(v7107) & ~(v7111)) == 1) ? 0x1 : 0x0))
  t227 = zext<?>(v7121)
  t228 = zext<?>(v7130)
  t229 = concat(0x0, ((v7151 == 1) ? 0x1 : 0x0))
  t230 = zext<?>(v7155)
  t231 = zext<?>(v7163)
  t232 = zext<?>(v7171)
  t233 = zext<?>(v7180)
  t234 = zext<?>(v7189)
  t235 = zext<?>(v7198)
  t236 = (v7207 & v6991)
  t237 = (v7199 << 0x34)
  t238 = (v7209 | v7216)
  t239 = (v7259 | v5298)
  t240 = (v7273 | v7266)
  t241 = (v7287 - v7223)
  t242 = (v7289 * v7280)
  t243 = (v7301 | v4578)
  t244 = (v7310 | v7303)
  t245 = (v7312 | v7266)
  t246 = (v7328 * v7326)
  t247 = (v7334 + v7330)
  t248 = (v7297 + v7223)
  t249 = (v7336 * v2858)
  t250 = concat(extract<63:8>(v7399), 0x0)
  t251 = (v7728 - v7721)
  t252 = (v7738 * v7740)
  t253 = (v7223 - v7721)
  t254 = (v7721 + v7742)
  t255 = (v7746 - v7742)
  t256 = (v7730 - v7742)
  t257 = (v7754 + v7780)
  t258 = (v7770 - v7780)
  t259 = (v7792 * v6772)
  t260 = (v7800 + v7784)
  t261 = (v7860 | v7778)
  t262 = (v7869 * v7852)
  t263 = (v7827 + v7871)
  t264 = (v7850 - v7875)
  t265 = (v7891 * v7899)
  t266 = (v7871 + v7901)
  t267 = (v7852 - v7905)
  t268 = (v7921 * v7913)
  t269 = (v7883 - v7901)
  t270 = (v7927 - v7923)
  t271 = (v7935 + v3958)
  t272 = (v7901 + v7875)
  t273 = (v7913 - v7923)
  t274 = (v7951 + v7923)
  t275 = (v7959 - v7977)
  t276 = (v7967 + v7977)
  t277 = (v7997 + v7989)
  t278 = (v8032 | v7899)
  t279 = (v8034 | v6754)
  t280 = (v8048 - v8050)
  t281 = (v8052 * v8041)
  t282 = (v8060 + v8050)
  t283 = (v8041 * v3199)
  t284 = (v8083 + v6676)
  t285 = (v8108 - v8106)
  t286 = (v8118 * v8110)
  t287 = (v8106 + v8120)
  t288 = -(v8124)
  t289 = (v8120 + v8140)
  t290 = (v8110 - v8144)
  t291 = (v8169 - v8124)
  t292 = (v8171 + v8162)
  t293 = (v8187 * v8152)
  t294 = (v8179 - v8140)
  t295 = (v8193 - v8189)
  t296 = (v8211 + v8201)
  t297 = (v8140 + v8124)
  t298 = (v8229 - v8209)
  t299 = (v8221 + v8209)
  t300 = (v8231 - v8247)
  t301 = (v8239 + v8247)
  t302 = (v8292 - v8294)
  t303 = (v8294 + v8310)
  t304 = (v8312 + v8306)
  t305 = (v8328 - v8320)
  t306 = (v8340 + v8338)
  t307 = (v8393 * v7862)
  t308 = (v8416 + v8401)
  t309 = (v8418 * v7899)
  t310 = (v8401 - v8426)
  t311 = (v8438 + v8430)
  t312 = (v7862 * v8452)
  t313 = (v8430 - v8448)
  t314 = (v8452 + v8458)
  t315 = (v8466 * v5298)
  t316 = (v8458 - v8474)
  t317 = (v8486 + v8478)
  t318 = (v8478 - v8496)
  t319 = (v8510 + v8508)
  t320 = (v8454 + v2792)
  t321 = (v8524 + v8426)
  t322 = (v8532 + v8448)
  t323 = (v8540 + v8474)
  t324 = (v8548 + v8496)
  t325 = (v8572 + v8564)
  t326 = (v8574 + v5878)
  t327 = extract<63:56>(v2048)
  t328 = extract<55:48>(v2048)
  t329 = extract<47:40>(v2048)
  t330 = extract<39:32>(v2048)
  t331 = extract<31:24>(v2048)
  t332 = extract<23:16>(v2048)
  t333 = extract<15:8>(v2048)
  t334 = extract<63:56>(v2050)
  t335 = extract<55:48>(v2050)
  t336 = extract<47:40>(v2050)
  t337 = extract<39:32>(v2050)
  t338 = extract<31:24>(v2050)
  t339 = extract<23:16>(v2050)
  t340 = extract<15:8>(v2050)
  t341 = extract<63:56>(v2054)
  t342 = extract<55:48>(v2054)
  t343 = extract<47:40>(v2054)
  t344 = extract<39:32>(v2054)
  t345 = extract<31:24>(v2054)
  t346 = extract<23:16>(v2054)
  t347 = extract<15:8>(v2054)
  t348 = extract<63:56>(v2058)
  t349 = extract<55:48>(v2058)
  t350 = extract<47:40>(v2058)
  t351 = extract<39:32>(v2058)
  t352 = extract<31:24>(v2058)
  t353 = extract<23:16>(v2058)
  t354 = extract<15:8>(v2058)
  t355 = extract<63:56>(v2056)
  t356 = extract<55:48>(v2056)
  t357 = extract<47:40>(v2056)
  t358 = extract<39:32>(v2056)
  t359 = extract<31:24>(v2056)
  t360 = extract<23:16>(v2056)
  t361 = extract<15:8>(v2056)
  t362 = extract<63:56>(v2051)
  t363 = extract<55:48>(v2051)
  t364 = extract<47:40>(v2051)
  t365 = extract<39:32>(v2051)
  t366 = extract<31:24>(v2051)
  t367 = extract<23:16>(v2051)
  t368 = extract<15:8>(v2051)
  t369 = extract<63:56>(v2053)
  t370 = extract<55:48>(v2053)
  t371 = extract<47:40>(v2053)
  t372 = extract<39:32>(v2053)
  t373 = extract<31:24>(v2053)
  t374 = extract<23:16>(v2053)
  t375 = extract<15:8>(v2053)
  t376 = extract<63:56>(v2055)
  t377 = extract<55:48>(v2055)
  t378 = extract<47:40>(v2055)
  t379 = extract<39:32>(v2055)
  t380 = extract<31:24>(v2055)
  t381 = extract<23:16>(v2055)
  t382 = extract<15:8>(v2055)
  t383 = extract<63:56>(v2057)
  t384 = extract<55:48>(v2057)
  t385 = extract<47:40>(v2057)
  t386 = extract<39:32>(v2057)
  t387 = extract<31:24>(v2057)
  t388 = extract<23:16>(v2057)
  t389 = extract<15:8>(v2057)
  t390 = extract<63:56>(v2403)
  t391 = extract<55:48>(v2403)
  t392 = extract<47:40>(v2403)
  t393 = extract<39:32>(v2403)
  t394 = extract<31:24>(v2403)
  t395 = extract<23:16>(v2403)
  t396 = extract<15:8>(v2403)
  t397 = extract<63:56>(v2059)
  t398 = extract<55:48>(v2059)
  t399 = extract<47:40>(v2059)
  t400 = extract<39:32>(v2059)
  t401 = extract<31:24>(v2059)
  t402 = extract<23:16>(v2059)
  t403 = extract<15:8>(v2059)
  t404 = extract<63:56>(v2049)
  t405 = extract<55:48>(v2049)
  t406 = extract<47:40>(v2049)
  t407 = extract<39:32>(v2049)
  t408 = extract<31:24>(v2049)
  t409 = extract<23:16>(v2049)
  t410 = extract<15:8>(v2049)
  t411 = extract<63:56>(v3178)
  t412 = extract<55:48>(v3178)
  t413 = extract<47:40>(v3178)
  t414 = extract<39:32>(v3178)
  t415 = extract<31:24>(v3178)
  t416 = extract<23:16>(v3178)
  t417 = extract<15:8>(v3178)
  t418 = extract<63:56>(v3199)
  t419 = extract<55:48>(v3199)
  t420 = extract<47:40>(v3199)
  t421 = extract<39:32>(v3199)
  t422 = extract<31:24>(v3199)
  t423 = extract<23:16>(v3199)
  t424 = extract<15:8>(v3199)
  t425 = (v4369 - v4376)
  t426 = (extract<31:0>(v4388) & extract<31:0>(v4316))
  t427 = extract<63:56>(v4391)
  t428 = extract<55:48>(v4391)
  t429 = extract<47:40>(v4391)
  t430 = extract<39:32>(v4391)
  t431 = extract<31:24>(v4390)
  t432 = extract<23:16>(v4390)
  t433 = extract<15:8>(v4390)
  t434 = (v4745 - v4752)
  t435 = (0x1 & ((v4683 == 1) ? 0x1 : 0x0))
  t436 = zext<?>(v4831)
  t437 = (extract<31:0>(v4791) & v4832)
  t438 = extract<63:56>(v4836)
  t439 = extract<55:48>(v4836)
  t440 = extract<47:40>(v4836)
  t441 = extract<39:32>(v4836)
  t442 = extract<31:24>(v4835)
  t443 = extract<23:16>(v4835)
  t444 = extract<15:8>(v4835)
  t445 = extract<63:56>(v4865)
  t446 = extract<55:48>(v4865)
  t447 = extract<47:40>(v4865)
  t448 = extract<39:32>(v4865)
  t449 = extract<31:24>(v4865)
  t450 = extract<23:16>(v4865)
  t451 = extract<15:8>(v4865)
  t452 = extract<63:56>(v4984)
  t453 = extract<55:48>(v4984)
  t454 = extract<47:40>(v4984)
  t455 = extract<39:32>(v4984)
  t456 = extract<31:24>(v4984)
  t457 = extract<23:16>(v4984)
  t458 = extract<15:8>(v4984)
  t459 = (extract<31:0>(v5255) & 0x1)
  t460 = extract<63:56>(v5298)
  t461 = extract<55:48>(v5298)
  t462 = extract<47:40>(v5298)
  t463 = extract<39:32>(v5298)
  t464 = extract<31:24>(v5297)
  t465 = extract<23:16>(v5297)
  t466 = extract<15:8>(v5297)
  t467 = extract<63:56>(v5878)
  t468 = extract<55:48>(v5878)
  t469 = extract<47:40>(v5878)
  t470 = extract<39:32>(v5878)
  t471 = extract<31:24>(v5878)
  t472 = extract<23:16>(v5878)
  t473 = extract<15:8>(v5878)
  t474 = extract<63:56>(v5910)
  t475 = extract<55:48>(v5910)
  t476 = extract<47:40>(v5910)
  t477 = extract<39:32>(v5910)
  t478 = extract<31:24>(v5910)
  t479 = extract<23:16>(v5910)
  t480 = extract<15:8>(v5910)
  t481 = extract<63:56>(v6322)
  t482 = extract<55:48>(v6322)
  t483 = extract<47:40>(v6322)
  t484 = extract<39:32>(v6322)
  t485 = extract<31:24>(v6322)
  t486 = extract<23:16>(v6322)
  t487 = extract<15:8>(v6322)
  t488 = extract<63:56>(v6335)
  t489 = extract<55:48>(v6335)
  t490 = extract<47:40>(v6335)
  t491 = extract<39:32>(v6335)
  t492 = extract<31:24>(v6335)
  t493 = extract<23:16>(v6335)
  t494 = extract<15:8>(v6335)
  t495 = extract<63:56>(v6545)
  t496 = extract<55:48>(v6545)
  t497 = extract<47:40>(v6545)
  t498 = extract<39:32>(v6545)
  t499 = extract<31:24>(v6545)
  t500 = extract<23:16>(v6545)
  t501 = extract<15:8>(v6545)
  t502 = extract<63:56>(v6569)
  t503 = extract<55:48>(v6569)
  t504 = extract<47:40>(v6569)
  t505 = extract<39:32>(v6569)
  t506 = extract<31:24>(v6569)
  t507 = extract<23:16>(v6569)
  t508 = extract<15:8>(v6569)
  t509 = extract<63:56>(v6645)
  t510 = extract<55:48>(v6645)
  t511 = extract<47:40>(v6645)
  t512 = extract<39:32>(v6645)
  t513 = extract<31:24>(v6645)
  t514 = extract<23:16>(v6645)
  t515 = extract<15:8>(v6645)
  t516 = extract<63:56>(v6754)
  t517 = extract<55:48>(v6754)
  t518 = extract<47:40>(v6754)
  t519 = extract<39:32>(v6754)
  t520 = extract<31:24>(v6754)
  t521 = extract<23:16>(v6754)
  t522 = extract<15:8>(v6754)
  t523 = extract<63:56>(v6772)
  t524 = extract<55:48>(v6772)
  t525 = extract<47:40>(v6772)
  t526 = extract<39:32>(v6772)
  t527 = extract<31:24>(v6772)
  t528 = extract<23:16>(v6772)
  t529 = extract<15:8>(v6772)
  t530 = extract<63:56>(v6794)
  t531 = extract<55:48>(v6794)
  t532 = extract<47:40>(v6794)
  t533 = extract<39:32>(v6794)
  t534 = extract<31:24>(v6794)
  t535 = extract<23:16>(v6794)
  t536 = extract<15:8>(v6794)
  t537 = extract<31:0>(v6815)
  t538 = extract<31:0>(v6320)
  t539 = (v6825 - v6817)
  t540 = (v6841 & 0x3ffffff)
  t541 = (v6825 & 0x3ffffff)
  t542 = (v6830 & 0x3ffffff)
  t543 = extract<63:56>(v6320)
  t544 = extract<55:48>(v6320)
  t545 = extract<47:40>(v6320)
  t546 = extract<39:32>(v6320)
  t547 = extract<31:24>(v6320)
  t548 = extract<23:16>(v6320)
  t549 = extract<15:8>(v6320)
  t550 = extract<31:0>(v6881)
  t551 = (v6888 & 0x3ffffff)
  t552 = (v6844 - v6852)
  t553 = (v6860 - v6852)
  t554 = (v6908 + extract<31:0>(v6934))
  t555 = (v6953 - v6911)
  t556 = (v6964 - extract<31:0>(v6951))
  t557 = (v6953 & 0x3ffffff)
  t558 = (v6973 & 0x3ffffff)
  t559 = extract<31:0>(v7023)
  t560 = (v6891 - v7000)
  t561 = extract<31:0>(v6934)
  t562 = (v7057 & 0x3ffffff)
  t563 = (extract<31:0>(v7080) & extract<31:0>(v6934))
  t564 = (v7082 | extract<31:0>(v7055))
  t565 = (v7008 - v7000)
  t566 = (v6911 + extract<31:0>(v6951))
  t567 = -(v7121)
  t568 = (v7130 & 0x3ffffff)
  t569 = (extract<31:0>(v7153) & extract<31:0>(v6951))
  t570 = (v7155 | extract<31:0>(v7113))
  t571 = (v7163 + v7032)
  t572 = (v7180 + v7090)
  t573 = (v7189 - v7171)
  t574 = extract<63:56>(v7584)
  t575 = extract<55:48>(v7584)
  t576 = extract<47:40>(v7584)
  t577 = extract<39:32>(v7584)
  t578 = extract<31:24>(v7584)
  t579 = extract<23:16>(v7584)
  t580 = extract<15:8>(v7584)
  t581 = extract<63:56>(v7597)
  t582 = extract<55:48>(v7597)
  t583 = extract<47:40>(v7597)
  t584 = extract<39:32>(v7597)
  t585 = extract<31:24>(v7597)
  t586 = extract<23:16>(v7597)
  t587 = extract<15:8>(v7597)
  t588 = extract<63:56>(v7610)
  t589 = extract<55:48>(v7610)
  t590 = extract<47:40>(v7610)
  t591 = extract<39:32>(v7610)
  t592 = extract<31:24>(v7610)
  t593 = extract<23:16>(v7610)
  t594 = extract<15:8>(v7610)
  t595 = extract<63:56>(v7391)
  t596 = extract<55:48>(v7391)
  t597 = extract<47:40>(v7391)
  t598 = extract<39:32>(v7391)
  t599 = extract<31:24>(v7391)
  t600 = extract<23:16>(v7391)
  t601 = extract<15:8>(v7391)
  t602 = extract<63:56>(v7399)
  t603 = extract<55:48>(v7399)
  t604 = extract<47:40>(v7399)
  t605 = extract<39:32>(v7399)
  t606 = extract<31:24>(v7399)
  t607 = extract<23:16>(v7399)
  t608 = extract<15:8>(v7399)
  t609 = extract<63:56>(v7804)
  t610 = extract<55:48>(v7804)
  t611 = extract<47:40>(v7804)
  t612 = extract<39:32>(v7804)
  t613 = extract<31:24>(v7804)
  t614 = extract<23:16>(v7804)
  t615 = extract<15:8>(v7804)
  t616 = extract<63:56>(v8013)
  t617 = extract<55:48>(v8013)
  t618 = extract<47:40>(v8013)
  t619 = extract<39:32>(v8013)
  t620 = extract<31:24>(v8013)
  t621 = extract<23:16>(v8013)
  t622 = extract<15:8>(v8013)
  t623 = extract<63:56>(v8064)
  t624 = extract<55:48>(v8064)
  t625 = extract<47:40>(v8064)
  t626 = extract<39:32>(v8064)
  t627 = extract<31:24>(v8064)
  t628 = extract<23:16>(v8064)
  t629 = extract<15:8>(v8064)
  t630 = extract<63:56>(v8087)
  t631 = extract<55:48>(v8087)
  t632 = extract<47:40>(v8087)
  t633 = extract<39:32>(v8087)
  t634 = extract<31:24>(v8087)
  t635 = extract<23:16>(v8087)
  t636 = extract<15:8>(v8087)
  t637 = extract<63:56>(v8273)
  t638 = extract<55:48>(v8273)
  t639 = extract<47:40>(v8273)
  t640 = extract<39:32>(v8273)
  t641 = extract<31:24>(v8273)
  t642 = extract<23:16>(v8273)
  t643 = extract<15:8>(v8273)
  t644 = extract<63:56>(v8354)
  t645 = extract<55:48>(v8354)
  t646 = extract<47:40>(v8354)
  t647 = extract<39:32>(v8354)
  t648 = extract<31:24>(v8354)
  t649 = extract<23:16>(v8354)
  t650 = extract<15:8>(v8354)
  t651 = extract<7:0>(v8648)
  t652 = (0x2 * extract<7:0>(v8648))
  t653 = (0x3 * extract<7:0>(v8648))
  t654 = (0x4 * extract<7:0>(v8648))
  t655 = (0x5 * extract<7:0>(v8648))
  t656 = (0x6 * extract<7:0>(v8648))
  t657 = (0x7 * extract<7:0>(v8648))
  t658 = (0x8 * extract<7:0>(v8648))
  t659 = (0x9 * extract<7:0>(v8648))
  t660 = (0xa * extract<7:0>(v8648))
  t661 = (0xb * extract<7:0>(v8648))
  t662 = (0xc * extract<7:0>(v8648))
  t663 = (0xd * extract<7:0>(v8648))
  t664 = (0xe * extract<7:0>(v8648))
  t665 = (0xf * extract<7:0>(v8648))
  t666 = (0x10 * extract<7:0>(v8648))
  t667 = (0x11 * extract<7:0>(v8648))
  t668 = (0x12 * extract<7:0>(v8648))
  t669 = (0x13 * extract<7:0>(v8648))
  t670 = (0x14 * extract<7:0>(v8648))
  t671 = (0x15 * extract<7:0>(v8648))
  t672 = (0x16 * extract<7:0>(v8648))
  t673 = (0x17 * extract<7:0>(v8648))
  t674 = (0x18 * extract<7:0>(v8648))
  t675 = (0x19 * extract<7:0>(v8648))
  t676 = (0x1a * extract<7:0>(v8648))
  t677 = (0x1b * extract<7:0>(v8648))
  t678 = (0x1c * extract<7:0>(v8648))
  t679 = (0x1d * extract<7:0>(v8648))
  t680 = (0x1e * extract<7:0>(v8648))
  t681 = (0x1f * extract<7:0>(v8648))
  t682 = (0x20 * extract<7:0>(v8648))
  t683 = (0x21 * extract<7:0>(v8648))
  t684 = (0x22 * extract<7:0>(v8648))
  t685 = (0x23 * extract<7:0>(v8648))
  t686 = (0x24 * extract<7:0>(v8648))
  t687 = (0x25 * extract<7:0>(v8648))
  t688 = (0x26 * extract<7:0>(v8648))
  t689 = (0x27 * extract<7:0>(v8648))
  t690 = (0x28 * extract<7:0>(v8648))
  t691 = (0x29 * extract<7:0>(v8648))
  t692 = (0x2a * extract<7:0>(v8648))
  t693 = (0x2b * extract<7:0>(v8648))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14010a75a: mov rax, qword ptr [r12]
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
    rdx = v2856;

    // 0x141765bc8: imul rsi, rdx
    rsi = v2829;

    // 0x141765bfa: imul rsi, rdx
    rsi = v2992;

    // 0x141765c4d: imul rsi, r14
    rsi = v3059;

    // 0x141765c7f: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141765c84: add rcx, rdi
    rcx = t1;

    // 0x141765c8b: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141765c93: add rcx, rdi
    rcx = t2;

    // 0x141765c9d: imul rax, rbx
    rax = v3147;

    // 0x141765cb3: mov rdi, rdx
    rdi = v3239;

    // 0x141765ce0: imul rdx, rdi
    rdx = v3281;

    // 0x141765d1c: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x141765d31: mov r12, r13
    r12 = v3375;

    // 0x141765d3e: imul rcx, r14
    rcx = v3367;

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

    // 0x141765eba: mov r12, qword ptr [rbp - 0x10]
    r12 = v3239;

    // 0x141765ebe: imul rcx, r12
    rcx = v4002;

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

    // 0x141766089: imul r8, rcx
    r8 = v4543;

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

    // 0x141766123: and bl, al
    rbx = t87;

    // 0x141766125: xor r11, r9
    r11 = t88;

    // 0x141766139: setne dl
    rdx = t89;

    // 0x141766143: sete cl
    rcx = t90;

    // 0x141766146: mov r10, rcx
    r10 = v4789;

    // 0x141766153: xor rsi, rax
    rsi = t91;

    // 0x141766156: imul rsi, rax
    rsi = t92;

    // 0x14176615a: mov rcx, rsi
    rcx = v4802;

    // 0x14176615d: shr rcx, 0x3c
    rcx = t93;

    // 0x141766161: mov rdx, rsi
    rdx = v4802;

    // 0x141766164: shr rdx, 0x20
    rdx = t94;

    // 0x141766168: shr rdx, cl
    rdx = t95;

    // 0x14176616b: movzx ecx, bl
    rcx = t96;

    // 0x14176616e: and r10d, ecx
    r10 = t97;

    // 0x141766175: xor rdx, rsi
    rdx = t98;

    // 0x141766178: imul rdx, rax
    rdx = t99;

    // 0x14176617c: xor rdx, r9
    rdx = t100;

    // 0x141766186: add r8, rdi
    r8 = t101;

    // 0x141766189: mov rax, rdx
    rax = v4865;

    // 0x14176618c: sub rax, r8
    rax = t102;

    // 0x141766199: add r15, rax
    r15 = t103;

    // 0x14176619c: imul r15, r10
    r15 = t104;

    // 0x1417661a0: mov rdx, r14
    rdx = v4045;

    // 0x1417661a3: mov rcx, qword ptr [r14 + 0x50]
    rcx = v2054;

    // 0x1417661b1: mov rdi, rcx
    rdi = v4917;

    // 0x1417661b4: mov r9, rcx
    r9 = v4917;

    // 0x1417661b7: xor rdi, rax
    rdi = t105;

    // 0x1417661ba: imul rdi, rax
    rdi = t106;

    // 0x1417661be: mov rcx, rdi
    rcx = v4932;

    // 0x1417661c1: shr rcx, 0x3c
    rcx = t107;

    // 0x1417661c5: mov rsi, rdi
    rsi = v4932;

    // 0x1417661c8: shr rsi, 0x20
    rsi = t108;

    // 0x1417661cc: shr rsi, cl
    rsi = t109;

    // 0x1417661cf: add r15, r8
    r15 = t110;

    // 0x1417661d2: xor rsi, rdi
    rsi = t111;

    // 0x1417661d5: imul rsi, rax
    rsi = t112;

    // 0x1417661e3: mov r8, r9
    r8 = v4923;

    // 0x1417661e6: mov r10, r9
    r10 = v4923;

    // 0x1417661e9: xor r8, rax
    r8 = t113;

    // 0x1417661ec: imul r8, rax
    r8 = t114;

    // 0x1417661f0: mov rcx, r8
    rcx = v4993;

    // 0x1417661f3: shr rcx, 0x3c
    rcx = t115;

    // 0x1417661f7: mov rdi, r8
    rdi = v4993;

    // 0x1417661fa: shr rdi, 0x20
    rdi = t116;

    // 0x1417661fe: shr rdi, cl
    rdi = t117;

    // 0x141766201: xor rdi, r8
    rdi = t118;

    // 0x141766204: imul rdi, rax
    rdi = t119;

    // 0x141766208: xor rsi, rdi
    rsi = t120;

    // 0x141766215: xor rax, rsi
    rax = t121;

    // 0x141766222: xor r9, r8
    r9 = t122;

    // 0x141766225: imul r9, r8
    r9 = t123;

    // 0x141766229: mov rcx, r9
    rcx = v5058;

    // 0x14176622c: shr rcx, 0x3c
    rcx = t124;

    // 0x141766230: mov rsi, r9
    rsi = v5058;

    // 0x141766233: shr rsi, 0x20
    rsi = t125;

    // 0x141766237: shr rsi, cl
    rsi = t126;

    // 0x14176623a: xor rsi, r9
    rsi = t127;

    // 0x14176623d: imul rsi, r8
    rsi = t128;

    // 0x141766241: xor rsi, rdi
    rsi = t129;

    // 0x14176624e: mov r9, r10
    r9 = v4984;

    // 0x141766251: mov r11, r10
    r11 = v4984;

    // 0x141766258: xor r9, r8
    r9 = t130;

    // 0x14176625b: imul r9, r8
    r9 = t131;

    // 0x14176625f: mov rcx, r9
    rcx = v5129;

    // 0x141766262: shr rcx, 0x3c
    rcx = t132;

    // 0x141766266: mov r10, r9
    r10 = v5129;

    // 0x141766269: shr r10, 0x20
    r10 = t133;

    // 0x14176626d: shr r10, cl
    r10 = t134;

    // 0x14176627a: xor rcx, rsi
    rcx = t135;

    // 0x14176627d: or rcx, rax
    rcx = t136;

    // 0x141766280: xor r10, r9
    r10 = t137;

    // 0x141766283: imul r10, r8
    r10 = t138;

    // 0x141766287: xor r10, rdi
    r10 = t139;

    // 0x141766294: xor rax, r10
    rax = t140;

    // 0x141766297: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2856;

    // 0x1417662aa: sub r14, r15
    r14 = t141;

    // 0x1417662b5: imul r14, r8
    r14 = v5214;

    // 0x1417662bc: or rax, rcx
    rax = t142;

    // 0x1417662bf: sete r8b
    r8 = t143;

    // 0x1417662c3: mov r10, r8
    r10 = v5253;

    // 0x1417662d0: mov r9, r11
    r9 = v5109;

    // 0x1417662d3: xor r9, rax
    r9 = t144;

    // 0x1417662d6: imul r9, rax
    r9 = t145;

    // 0x1417662da: mov rcx, r9
    rcx = v5268;

    // 0x1417662dd: shr rcx, 0x3c
    rcx = t146;

    // 0x1417662e1: mov r8, r9
    r8 = v5268;

    // 0x1417662e4: shr r8, 0x20
    r8 = t147;

    // 0x1417662e8: shr r8, cl
    r8 = t148;

    // 0x1417662eb: and r10d, esi
    r10 = t149;

    // 0x1417662ee: mov rbx, r10
    rbx = v5298;

    // 0x1417662f5: xor r8, r9
    r8 = t150;

    // 0x1417662f8: imul r8, rax
    r8 = t151;

    // 0x1417662fc: xor r8, rdi
    r8 = t152;

    // 0x1417662ff: sub r8, r15
    r8 = t153;

    // 0x141766302: sub r8, r14
    r8 = t154;

    // 0x141766313: mov r10, rsi
    r10 = v5352;

    // 0x14176631d: mov rcx, r10
    rcx = v5365;

    // 0x141766324: mov rdi, r10
    rdi = v5365;

    // 0x141766338: add rdx, r8
    rdx = t155;

    // 0x14176634c: mov r10, rsi
    r10 = v5352;

    // 0x141766356: mov rcx, r10
    rcx = v5426;

    // 0x14176635d: mov r8, r10
    r8 = v5426;

    // 0x14176637b: mov r10, rsi
    r10 = v5352;

    // 0x141766385: mov rcx, r10
    rcx = v5484;

    // 0x14176638c: mov r11, r10
    r11 = v5484;

    // 0x141766393: shr r11, cl
    r11 = v5499;

    // 0x1417663c7: mov r9, rsi
    r9 = v5352;

    // 0x1417663d5: mov rcx, r9
    rcx = v5578;

    // 0x1417663dc: mov r11, r9
    r11 = v5578;

    // 0x1417663fd: imul rdx, rbx
    rdx = t156;

    // 0x141766401: mov rax, r12
    rax = v4020;

    // 0x141766409: lea r8, [r14 + rdx]
    r8 = t157;

    // 0x14176640d: add r8, r15
    r8 = t158;

    // 0x14176641a: sub r9, r8
    r9 = t159;

    // 0x141766425: imul r9, r11
    r9 = v5661;

    // 0x141766433: mov r12, r11
    r12 = v5700;

    // 0x141766447: mov rcx, rsi
    rcx = v5713;

    // 0x14176644e: mov rbx, rsi
    rbx = v5713;

    // 0x141766470: mov rcx, rbx
    rcx = v5771;

    // 0x141766473: sub rcx, r15
    rcx = t160;

    // 0x141766476: sub rcx, r14
    rcx = t161;

    // 0x141766479: sub rcx, rdx
    rcx = t162;

    // 0x14176647c: sub rcx, r9
    rcx = t163;

    // 0x141766489: add rax, rcx
    rax = t164;

    // 0x14176648c: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2673;

    // 0x141766490: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x14176649a: add r8, rcx
    r8 = t165;

    // 0x14176649d: add r8, r9
    r8 = t166;

    // 0x1417664aa: add rcx, r8
    rcx = t167;

    // 0x1417664b1: add rcx, rax
    rcx = v5866;

    // 0x1417664c5: mov r12, qword ptr [rbp - 0x70]
    r12 = v3375;

    // 0x1417664c9: mov rcx, r12
    rcx = v5899;

    // 0x1417664cf: mov rsi, qword ptr [rdx + 0x100]
    rsi = v2055;

    // 0x1417664d6: and rax, rsi
    rax = t168;

    // 0x1417664dd: mov rcx, rsi
    rcx = v5910;

    // 0x1417664e7: shr rcx, 0x24
    rcx = t169;

    // 0x1417664fe: add r12, rax
    r12 = v5919;

    // 0x141766534: mov rax, r12
    rax = v5973;

    // 0x14176653b: mov r8, rax
    r8 = v6066;

    // 0x141766545: mov rax, r12
    rax = v5973;

    // 0x14176659b: mov rsi, r12
    rsi = v5973;

    // 0x1417665a2: mov r8, r12
    r8 = v5973;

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
    rcx = v6318;

    // 0x141766649: sub rcx, r14
    rcx = t170;

    // 0x141766653: mov rax, rcx
    rax = v6430;

    // 0x141766656: mov r9, rcx
    r9 = v6430;

    // 0x141766659: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4391;

    // 0x141766660: imul rax, rsi
    rax = t171;

    // 0x14176666d: mov rdx, r15
    rdx = v6352;

    // 0x141766673: lea rcx, [rax + r14]
    rcx = t172;

    // 0x141766677: sub rdx, rcx
    rdx = t173;

    // 0x14176667a: mov r11, qword ptr [rbp - 0x30]
    r11 = v4523;

    // 0x14176667e: imul rdx, r11
    rdx = v6487;

    // 0x141766682: add rax, rdx
    rax = t174;

    // 0x141766685: sub r9, rax
    r9 = t175;

    // 0x141766688: mov rax, qword ptr [rbp - 0x80]
    rax = v5352;

    // 0x14176668c: sub rax, rcx
    rax = t176;

    // 0x14176668f: add rcx, rdx
    rcx = t177;

    // 0x141766692: sub rax, rdx
    rax = t178;

    // 0x141766695: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5298;

    // 0x141766699: or rdx, qword ptr [rbp - 0x28]
    rdx = t179;

    // 0x14176669d: mov r8, rdx
    r8 = v6545;

    // 0x1417666a0: mov r10, rdx
    r10 = v6545;

    // 0x1417666aa: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4836;

    // 0x1417666ae: or r8, rdi
    r8 = t180;

    // 0x1417666b5: mov rdx, r9
    rdx = v6509;

    // 0x1417666b8: imul rdx, r8
    rdx = t181;

    // 0x1417666bc: add rcx, rdx
    rcx = t182;

    // 0x1417666bf: sub rax, rdx
    rax = t183;

    // 0x1417666c2: sub r9, rdx
    r9 = t184;

    // 0x1417666c5: mov rdx, qword ptr [rbp - 8]
    rdx = v5669;

    // 0x1417666c9: imul rax, rdx
    rax = v6601;

    // 0x1417666cd: add rcx, rax
    rcx = t185;

    // 0x1417666d0: sub r9, rax
    r9 = t186;

    // 0x1417666d3: mov r8, qword ptr [rbp - 0x10]
    r8 = v5742;

    // 0x1417666db: add r9, rcx
    r9 = v6623;

    // 0x1417666e5: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3157;

    // 0x1417666e9: add rcx, qword ptr [rbp - 0x40]
    rcx = t187;

    // 0x1417666ff: mov rax, qword ptr [rbp - 0x58]
    rax = v3178;

    // 0x141766703: imul rsi, rax
    rsi = t188;

    // 0x141766707: sub rcx, rsi
    rcx = t189;

    // 0x14176670a: imul rcx, r11
    rcx = v6701;

    // 0x14176670e: sub rax, rsi
    rax = t190;

    // 0x141766711: sub rax, rcx
    rax = t191;

    // 0x141766714: add rsi, r9
    rsi = t192;

    // 0x141766717: add rsi, rcx
    rsi = t193;

    // 0x14176671a: mov rcx, rdx
    rcx = v6617;

    // 0x14176671d: or rcx, r8
    rcx = v6745;

    // 0x141766720: or rcx, r10
    rcx = t194;

    // 0x141766727: or rcx, rdi
    rcx = t195;

    // 0x14176672e: imul rax, rcx
    rax = t196;

    // 0x141766732: add rsi, rax
    rsi = t197;

    // 0x14176673c: mov r11, rbx
    r11 = v6320;

    // 0x14176673f: or eax, r11d
    rax = t198;

    // 0x141766742: lea r9d, [r15 + rbx]
    r9 = t199;

    // 0x141766746: mov edx, r9d
    rdx = t199;

    // 0x141766749: sub r9d, eax
    r9 = t200;

    // 0x141766751: mov edi, r11d
    rdi = t201;

    // 0x141766754: and edi, esi
    rdi = t202;

    // 0x141766756: and edx, esi
    rdx = t203;

    // 0x141766758: and r9d, esi
    r9 = t204;

    // 0x14176675b: mov rax, rbx
    rax = v6320;

    // 0x141766765: shr rax, 0x1a
    rax = t205;

    // 0x141766769: mov r14d, eax
    r14 = t206;

    // 0x14176676c: and r14d, esi
    r14 = t207;

    // 0x14176676f: mov r8, r15
    r8 = v6352;

    // 0x141766776: lea r10d, [r8 + rax]
    r10 = t208;

    // 0x14176677a: or eax, r8d
    rax = t209;

    // 0x141766781: seta sil
    rsi = t210;

    // 0x14176678a: seta bl
    rbx = t211;

    // 0x14176678d: add r10d, esi
    r10 = t212;

    // 0x141766790: mov edx, r10d
    rdx = t212;

    // 0x141766793: sub r10d, eax
    r10 = t213;

    // 0x141766796: sub r10d, ebx
    r10 = t214;

    // 0x141766799: mov edi, r10d
    rdi = t214;

    // 0x14176679c: shl r10, 0x1a
    r10 = t215;

    // 0x1417667a0: or r9, r10
    r9 = t216;

    // 0x1417667a8: and edx, ecx
    rdx = t217;

    // 0x1417667aa: and edi, ecx
    rdi = t218;

    // 0x1417667b0: shr r11, 0x34
    r11 = t219;

    // 0x1417667b7: or r10d, r11d
    r10 = t220;

    // 0x1417667bf: seta cl
    rcx = t221;

    // 0x1417667c2: add r8d, esi
    r8 = t222;

    // 0x1417667cf: sete r14b
    r14 = t223;

    // 0x1417667d3: and r14d, esi
    r14 = t224;

    // 0x1417667d6: or r14d, ecx
    r14 = t225;

    // 0x1417667dd: seta cl
    rcx = t226;

    // 0x1417667ea: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3012;

    // 0x1417667f5: add eax, ebx
    rax = t227;

    // 0x1417667f7: neg eax
    rax = t228;

    // 0x141766800: sete dl
    rdx = t229;

    // 0x141766803: and edx, ebx
    rdx = t230;

    // 0x141766805: or edx, ecx
    rdx = t231;

    // 0x141766807: add edx, r10d
    rdx = t232;

    // 0x14176680a: add r15d, r11d
    r15 = t233;

    // 0x14176680d: add r15d, r14d
    r15 = t234;

    // 0x141766810: sub r15d, edx
    r15 = t235;

    // 0x14176681d: and rax, r9
    rax = t236;

    // 0x141766820: shl r15, 0x34
    r15 = t237;

    // 0x141766824: or rax, r15
    rax = t238;

    // 0x141766827: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2794;

    // 0x14176682d: mov rdx, qword ptr [rbp - 0x150]
    rdx = v2898;

    // 0x141766834: or rdx, qword ptr [rbp - 0x28]
    rdx = v5222;

    // 0x141766842: or rdx, qword ptr [rbp - 0x10]
    rdx = v7252;

    // 0x141766846: or rdx, qword ptr [rbp - 0x20]
    rdx = t239;

    // 0x14176684a: or rcx, qword ptr [rbp - 0x18]
    rcx = v4836;

    // 0x14176684e: or rcx, rdx
    rcx = t240;

    // 0x141766851: mov r15, qword ptr [rbp - 0xa8]
    r15 = v6320;

    // 0x141766858: sub r15, rax
    r15 = t241;

    // 0x14176685b: imul r15, rcx
    r15 = t242;

    // 0x14176685f: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4776;

    // 0x141766866: or rsi, qword ptr [rbp - 0x120]
    rsi = t243;

    // 0x14176686d: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4665;

    // 0x141766874: or rcx, rsi
    rcx = t244;

    // 0x141766877: or rcx, rdx
    rcx = t245;

    // 0x14176687a: mov rdx, rcx
    rdx = v7319;

    // 0x141766887: imul rcx, rdx
    rcx = t246;

    // 0x141766895: add rdx, rcx
    rdx = t247;

    // 0x141766898: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v6009;

    // 0x1417668ba: add r15, rax
    r15 = t248;

    // 0x1417668bd: imul rdx, qword ptr [rbp - 0x98]
    rdx = t249;

    // 0x1417668ef: mov r10, qword ptr [rbp - 0x148]
    r10 = v3309;

    // 0x1417668f6: mov rbx, qword ptr [rbp - 0x130]
    rbx = v4026;

    // 0x141766907: mov r10, r9
    r10 = v7474;

    // 0x14176690e: or rcx, r10
    rcx = v7412;

    // 0x141766911: mov r14, qword ptr [rbp - 0xd0]
    r14 = v6066;

    // 0x141766923: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v6088;

    // 0x14176693a: mov r11, rbx
    r11 = v7517;

    // 0x141766959: mov r12, qword ptr [rbp - 0x38]
    r12 = v2673;

    // 0x14176695d: mov r9, qword ptr [rbp - 0x88]
    r9 = v5878;

    // 0x141766968: mov r9, qword ptr [rbp - 0xb0]
    r9 = v6645;

    // 0x141766974: mov r9, qword ptr [rbp - 0x40]
    r9 = v6794;

    // 0x14176698d: seta dl
    rdx = t250;

    // 0x1417669be: or rcx, rdx
    rcx = v7705;

    // 0x1417669c1: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v6322;

    // 0x1417669c8: sub rsi, rcx
    rsi = t251;

    // 0x1417669cb: mov rdx, rsi
    rdx = v7730;

    // 0x1417669ce: mov r10, qword ptr [rbp - 0x90]
    r10 = v4391;

    // 0x1417669d5: imul rdx, r10
    rdx = t252;

    // 0x1417669d9: sub rax, rcx
    rax = t253;

    // 0x1417669dc: add rcx, rdx
    rcx = t254;

    // 0x1417669df: sub rax, rdx
    rax = t255;

    // 0x1417669e2: sub rsi, rdx
    rsi = t256;

    // 0x1417669e5: mov rbx, qword ptr [rbp - 0x30]
    rbx = v4523;

    // 0x1417669e9: imul rax, rbx
    rax = v7762;

    // 0x1417669ed: add rcx, rax
    rcx = t257;

    // 0x1417669f0: sub rsi, rax
    rsi = t258;

    // 0x1417669f3: imul rsi, qword ptr [rbp - 0x50]
    rsi = t259;

    // 0x1417669f8: add rsi, rcx
    rsi = t260;

    // 0x141766a0d: mov r11, qword ptr [rbp - 0x68]
    r11 = v2794;

    // 0x141766a1e: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3375;

    // 0x141766a36: mov rax, r10
    rax = v7740;

    // 0x141766a39: or rax, rbx
    rax = t261;

    // 0x141766a3c: mov r9, rax
    r9 = v7862;

    // 0x141766a3f: imul r9, rdx
    r9 = t262;

    // 0x141766a43: add rcx, r9
    rcx = t263;

    // 0x141766a46: sub rdi, rcx
    rdi = t264;

    // 0x141766a49: add rsi, rdi
    rsi = v7883;

    // 0x141766a4c: mov r14, qword ptr [rbp - 0x18]
    r14 = v4836;

    // 0x141766a50: imul rsi, r14
    rsi = t265;

    // 0x141766a54: add r9, rsi
    r9 = t266;

    // 0x141766a57: sub rdx, r9
    rdx = t267;

    // 0x141766a5a: mov r9, qword ptr [rbp - 0xb8]
    r9 = v6545;

    // 0x141766a61: imul r9, rdx
    r9 = t268;

    // 0x141766a65: sub rdi, rsi
    rdi = t269;

    // 0x141766a68: sub rdi, r9
    rdi = t270;

    // 0x141766a6b: add rdi, qword ptr [rbp - 0x138]
    rdi = t271;

    // 0x141766a72: add rsi, rcx
    rsi = t272;

    // 0x141766a75: sub rdx, r9
    rdx = t273;

    // 0x141766a78: add rsi, r9
    rsi = t274;

    // 0x141766a7b: mov r8, qword ptr [rbp - 8]
    r8 = v5669;

    // 0x141766a7f: imul rdi, r8
    rdi = v7943;

    // 0x141766a83: sub rdx, rdi
    rdx = t275;

    // 0x141766a86: add rsi, rdi
    rsi = t276;

    // 0x141766a93: add rcx, rsi
    rcx = t277;

    // 0x141766a96: mov r15, qword ptr [rbp - 0x10]
    r15 = v5742;

    // 0x141766a9e: add rcx, rdx
    rcx = v7999;

    // 0x141766aa9: mov rcx, rax
    rcx = v7862;

    // 0x141766aac: or rcx, r14
    rcx = t278;

    // 0x141766aaf: or rcx, qword ptr [rbp - 0x58]
    rcx = t279;

    // 0x141766ab3: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5910;

    // 0x141766aba: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v6421;

    // 0x141766ac1: sub rdx, rdi
    rdx = t280;

    // 0x141766ac4: imul rdx, rcx
    rdx = t281;

    // 0x141766ac8: add rdx, rdi
    rdx = t282;

    // 0x141766ad3: imul rcx, qword ptr [rbp - 0x158]
    rcx = t283;

    // 0x141766adb: add rcx, qword ptr [rbp - 0x60]
    rcx = t284;

    // 0x141766ae7: mov rdi, qword ptr [rbp - 0x80]
    rdi = v5352;

    // 0x141766aeb: mov r9, qword ptr [rbp - 0xf0]
    r9 = v6335;

    // 0x141766af2: sub r9, rdi
    r9 = t285;

    // 0x141766af5: mov rcx, r10
    rcx = v7740;

    // 0x141766af8: imul rcx, r9
    rcx = t286;

    // 0x141766afc: add rdi, rcx
    rdi = t287;

    // 0x141766aff: sub r13, rdi
    r13 = t288;

    // 0x141766b02: imul r13, rbx
    r13 = v8132;

    // 0x141766b06: add rcx, r13
    rcx = t289;

    // 0x141766b09: sub r9, rcx
    r9 = t290;

    // 0x141766b19: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2858;

    // 0x141766b20: sub rdx, rdi
    rdx = t291;

    // 0x141766b23: add rdx, rcx
    rdx = t292;

    // 0x141766b26: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6569;

    // 0x141766b2a: imul rcx, r9
    rcx = t293;

    // 0x141766b2e: sub rdx, r13
    rdx = t294;

    // 0x141766b31: sub rdx, rcx
    rdx = t295;

    // 0x141766b34: mov r10, rcx
    r10 = v8189;

    // 0x141766b41: add rcx, rdx
    rcx = t296;

    // 0x141766b44: add r13, rdi
    r13 = t297;

    // 0x141766b47: mov rdx, r9
    rdx = v8152;

    // 0x141766b4a: sub rdx, r10
    rdx = t298;

    // 0x141766b4d: add r13, r10
    r13 = t299;

    // 0x141766b50: imul rcx, r8
    rcx = v8213;

    // 0x141766b54: mov r11, r8
    r11 = v7975;

    // 0x141766b57: sub rdx, rcx
    rdx = t300;

    // 0x141766b5a: add r13, rcx
    r13 = t301;

    // 0x141766b61: add r13, rdx
    r13 = v8261;

    // 0x141766b76: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4865;

    // 0x141766b7d: sub rcx, rdx
    rcx = t302;

    // 0x141766b80: mov r9, qword ptr [rbp - 0x28]
    r9 = v5222;

    // 0x141766b84: imul rcx, r9
    rcx = v8296;

    // 0x141766b88: mov r8, qword ptr [rbp - 0x100]
    r8 = v5835;

    // 0x141766b8f: add rdx, r8
    rdx = t303;

    // 0x141766b92: add rdx, rcx
    rdx = t304;

    // 0x141766b9f: sub rcx, rdx
    rcx = t305;

    // 0x141766ba2: mov rdi, rdx
    rdi = v8320;

    // 0x141766baf: add rdx, rdi
    rdx = t306;

    // 0x141766bb6: add rdx, rcx
    rdx = v8342;

    // 0x141766be6: imul r8, rax
    r8 = t307;

    // 0x141766bfc: add rcx, r8
    rcx = t308;

    // 0x141766bff: imul rcx, r14
    rcx = t309;

    // 0x141766c03: sub r8, rcx
    r8 = t310;

    // 0x141766c10: add rdx, r8
    rdx = t311;

    // 0x141766c13: imul rdx, r9
    rdx = v8440;

    // 0x141766c21: imul rax, rsi
    rax = t312;

    // 0x141766c25: sub r8, rdx
    r8 = t313;

    // 0x141766c28: add rsi, r8
    rsi = t314;

    // 0x141766c2b: imul rsi, qword ptr [rbp - 0x20]
    rsi = t315;

    // 0x141766c30: sub r8, rsi
    r8 = t316;

    // 0x141766c3d: add rdi, r8
    rdi = t317;

    // 0x141766c40: imul rdi, r11
    rdi = v8488;

    // 0x141766c44: sub r8, rdi
    r8 = t318;

    // 0x141766c47: mov r9, r8
    r9 = v8500;

    // 0x141766c54: add r8, r9
    r8 = t319;

    // 0x141766c5b: add rax, qword ptr [rbp - 0xa0]
    rax = t320;

    // 0x141766c62: add rax, rcx
    rax = t321;

    // 0x141766c65: add rax, rdx
    rax = t322;

    // 0x141766c68: add rax, rsi
    rax = t323;

    // 0x141766c6b: add rax, rdi
    rax = t324;

    // 0x141766c6e: add rax, r8
    rax = v8556;

    // 0x141766c7b: add rcx, rax
    rcx = t325;

    // 0x141766c7e: add rcx, qword ptr [rbp - 0x88]
    rcx = t326;

    // 0x141766c8c: pop rbp
    rbp = v2057;

    // 0x14040e0cb: mov rsp, r12
    rsp = v7582;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7597;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7610;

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
    rsi = v7391;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7804;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8013;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8064;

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
    rbx = v8087;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8273;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14040e0db: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t327;
    *(uint8_t*)0x7fff001fee4e = t328;
    *(uint8_t*)0x7fff001fee4d = t329;
    *(uint8_t*)0x7fff001fee4c = t330;
    *(uint8_t*)0x7fff001fee4b = t331;
    *(uint8_t*)0x7fff001fee4a = t332;
    *(uint8_t*)0x7fff001fee49 = t333;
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
    *(uint8_t*)0x7fff001fee77 = t334;
    *(uint8_t*)0x7fff001fee76 = t335;
    *(uint8_t*)0x7fff001fee75 = t336;
    *(uint8_t*)0x7fff001fee74 = t337;
    *(uint8_t*)0x7fff001fee73 = t338;
    *(uint8_t*)0x7fff001fee72 = t339;
    *(uint8_t*)0x7fff001fee71 = t340;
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
    *(uint8_t*)0x7fff001fee97 = t341;
    *(uint8_t*)0x7fff001fee96 = t342;
    *(uint8_t*)0x7fff001fee95 = t343;
    *(uint8_t*)0x7fff001fee94 = t344;
    *(uint8_t*)0x7fff001fee93 = t345;
    *(uint8_t*)0x7fff001fee92 = t346;
    *(uint8_t*)0x7fff001fee91 = t347;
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
    *(uint8_t*)0x7fff001feecf = t348;
    *(uint8_t*)0x7fff001feece = t349;
    *(uint8_t*)0x7fff001feecd = t350;
    *(uint8_t*)0x7fff001feecc = t351;
    *(uint8_t*)0x7fff001feecb = t352;
    *(uint8_t*)0x7fff001feeca = t353;
    *(uint8_t*)0x7fff001feec9 = t354;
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
    *(uint8_t*)0x7fff001fee27 = t355;
    *(uint8_t*)0x7fff001fee26 = t356;
    *(uint8_t*)0x7fff001fee25 = t357;
    *(uint8_t*)0x7fff001fee24 = t358;
    *(uint8_t*)0x7fff001fee23 = t359;
    *(uint8_t*)0x7fff001fee22 = t360;
    *(uint8_t*)0x7fff001fee21 = t361;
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
    *(uint8_t*)0x7fff001fef2f = t362;
    *(uint8_t*)0x7fff001fef2e = t363;
    *(uint8_t*)0x7fff001fef2d = t364;
    *(uint8_t*)0x7fff001fef2c = t365;
    *(uint8_t*)0x7fff001fef2b = t366;
    *(uint8_t*)0x7fff001fef2a = t367;
    *(uint8_t*)0x7fff001fef29 = t368;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t369;
    *(uint8_t*)0x7fff001fef3e = t370;
    *(uint8_t*)0x7fff001fef3d = t371;
    *(uint8_t*)0x7fff001fef3c = t372;
    *(uint8_t*)0x7fff001fef3b = t373;
    *(uint8_t*)0x7fff001fef3a = t374;
    *(uint8_t*)0x7fff001fef39 = t375;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t376;
    *(uint8_t*)0x7fff001fef46 = t377;
    *(uint8_t*)0x7fff001fef45 = t378;
    *(uint8_t*)0x7fff001fef44 = t379;
    *(uint8_t*)0x7fff001fef43 = t380;
    *(uint8_t*)0x7fff001fef42 = t381;
    *(uint8_t*)0x7fff001fef41 = t382;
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
    *(uint8_t*)0x7fff001fef67 = t383;
    *(uint8_t*)0x7fff001fef66 = t384;
    *(uint8_t*)0x7fff001fef65 = t385;
    *(uint8_t*)0x7fff001fef64 = t386;
    *(uint8_t*)0x7fff001fef63 = t387;
    *(uint8_t*)0x7fff001fef62 = t388;
    *(uint8_t*)0x7fff001fef61 = t389;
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
    *(uint8_t*)0x7fff001fef97 = t390;
    *(uint8_t*)0x7fff001fef96 = t391;
    *(uint8_t*)0x7fff001fef95 = t392;
    *(uint8_t*)0x7fff001fef94 = t393;
    *(uint8_t*)0x7fff001fef93 = t394;
    *(uint8_t*)0x7fff001fef92 = t395;
    *(uint8_t*)0x7fff001fef91 = t396;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t397;
    *(uint8_t*)0x7fff001fef9e = t398;
    *(uint8_t*)0x7fff001fef9d = t399;
    *(uint8_t*)0x7fff001fef9c = t400;
    *(uint8_t*)0x7fff001fef9b = t401;
    *(uint8_t*)0x7fff001fef9a = t402;
    *(uint8_t*)0x7fff001fef99 = t403;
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
    *(uint8_t*)0x7fff001fefb7 = t404;
    *(uint8_t*)0x7fff001fefb6 = t405;
    *(uint8_t*)0x7fff001fefb5 = t406;
    *(uint8_t*)0x7fff001fefb4 = t407;
    *(uint8_t*)0x7fff001fefb3 = t408;
    *(uint8_t*)0x7fff001fefb2 = t409;
    *(uint8_t*)0x7fff001fefb1 = t410;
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

    // 0x140468bd3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14010a76b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14010a77c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141765b25: push rbp
    *(uint8_t*)0x7fff001fee37 = t383;
    *(uint8_t*)0x7fff001fee36 = t384;
    *(uint8_t*)0x7fff001fee35 = t385;
    *(uint8_t*)0x7fff001fee34 = t386;
    *(uint8_t*)0x7fff001fee33 = t387;
    *(uint8_t*)0x7fff001fee32 = t388;
    *(uint8_t*)0x7fff001fee31 = t389;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141765b7a: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x4d16519610db286c;

    // 0x141765b99: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x71522c0953b34624;

    // 0x141765bb0: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x71522c0953b34623;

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
    *(uint8_t*)0x7fff001feddf = t411;
    *(uint8_t*)0x7fff001fedde = t412;
    *(uint8_t*)0x7fff001feddd = t413;
    *(uint8_t*)0x7fff001feddc = t414;
    *(uint8_t*)0x7fff001feddb = t415;
    *(uint8_t*)0x7fff001fedda = t416;
    *(uint8_t*)0x7fff001fedd9 = t417;
    *(uint64_t*)0x7fff001fedd8 = v3178;

    // 0x141765c96: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t418;
    *(uint8_t*)0x7fff001fecde = t419;
    *(uint8_t*)0x7fff001fecdd = t420;
    *(uint8_t*)0x7fff001fecdc = t421;
    *(uint8_t*)0x7fff001fecdb = t422;
    *(uint8_t*)0x7fff001fecda = t423;
    *(uint8_t*)0x7fff001fecd9 = t424;
    *(uint64_t*)0x7fff001fecd8 = v3199;

    // 0x141765cad: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x592c5dfb6aa52e2;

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
    *(uint8_t*)0x7fff001fedcf = 0xfe;
    *(uint8_t*)0x7fff001fedce = 0x10;
    *(uint8_t*)0x7fff001fedcd = 0xdf;
    *(uint8_t*)0x7fff001fedcc = 0x95;
    *(uint8_t*)0x7fff001fedcb = 0xad;
    *(uint8_t*)0x7fff001fedca = 0xa2;
    *(uint8_t*)0x7fff001fedc9 = 0x6;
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
    *(uint8_t*)0x7fff001fed07 = 0xb7;
    *(uint8_t*)0x7fff001fed06 = 0x50;
    *(uint8_t*)0x7fff001fed05 = 0x25;
    *(uint8_t*)0x7fff001fed04 = 0xaa;
    *(uint8_t*)0x7fff001fed03 = 0x16;
    *(uint8_t*)0x7fff001fed02 = 0xb4;
    *(uint8_t*)0x7fff001fed01 = 0x1e;
    *(uint64_t*)0x7fff001fed00 = v4026;

    // 0x141765ff8: cmp r10, rcx
    *(bytes<0>*)<sym> = t425;

    // 0x141766003: and ecx, eax
    *(bytes<0>*)<sym> = t426;

    // 0x141766008: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t427;
    *(uint8_t*)0x7fff001feda6 = t428;
    *(uint8_t*)0x7fff001feda5 = t429;
    *(uint8_t*)0x7fff001feda4 = t430;
    *(uint8_t*)0x7fff001feda3 = t431;
    *(uint8_t*)0x7fff001feda2 = t432;
    *(uint8_t*)0x7fff001feda1 = t433;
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
    *(bytes<0>*)<sym> = t434;

    // 0x14176613c: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4776;

    // 0x14176616b: movzx ecx, bl
    *(bytes<0>*)<sym> = t435;
    *(bytes<0>*)<sym> = t436;

    // 0x14176616e: and r10d, ecx
    *(bytes<0>*)<sym> = t437;

    // 0x141766171: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t438;
    *(uint8_t*)0x7fff001fee1e = t439;
    *(uint8_t*)0x7fff001fee1d = t440;
    *(uint8_t*)0x7fff001fee1c = t441;
    *(uint8_t*)0x7fff001fee1b = t442;
    *(uint8_t*)0x7fff001fee1a = t443;
    *(uint8_t*)0x7fff001fee19 = t444;
    *(uint64_t*)0x7fff001fee18 = v4836;

    // 0x14176617f: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t445;
    *(uint8_t*)0x7fff001fed0e = t446;
    *(uint8_t*)0x7fff001fed0d = t447;
    *(uint8_t*)0x7fff001fed0c = t448;
    *(uint8_t*)0x7fff001fed0b = t449;
    *(uint8_t*)0x7fff001fed0a = t450;
    *(uint8_t*)0x7fff001fed09 = t451;
    *(uint64_t*)0x7fff001fed08 = v4865;

    // 0x141766254: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t452;
    *(uint8_t*)0x7fff001fedf6 = t453;
    *(uint8_t*)0x7fff001fedf5 = t454;
    *(uint8_t*)0x7fff001fedf4 = t455;
    *(uint8_t*)0x7fff001fedf3 = t456;
    *(uint8_t*)0x7fff001fedf2 = t457;
    *(uint8_t*)0x7fff001fedf1 = t458;
    *(uint64_t*)0x7fff001fedf0 = v4984;

    // 0x1417662b1: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5222;

    // 0x1417662eb: and r10d, esi
    *(bytes<0>*)<sym> = t459;

    // 0x1417662f1: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t460;
    *(uint8_t*)0x7fff001fee16 = t461;
    *(uint8_t*)0x7fff001fee15 = t462;
    *(uint8_t*)0x7fff001fee14 = t463;
    *(uint8_t*)0x7fff001fee13 = t464;
    *(uint8_t*)0x7fff001fee12 = t465;
    *(uint8_t*)0x7fff001fee11 = t466;
    *(uint64_t*)0x7fff001fee10 = v5298;

    // 0x1417663ca: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x60;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x4;
    *(uint64_t*)0x7fff001fedb0 = v5352;

    // 0x141766421: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5669;

    // 0x14176645b: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5742;

    // 0x141766469: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0xf3;
    *(uint8_t*)0x7fff001fed2e = 0x97;
    *(uint8_t*)0x7fff001fed2d = 0x18;
    *(uint8_t*)0x7fff001fed2c = 0x8a;
    *(uint8_t*)0x7fff001fed2b = 0x7e;
    *(uint8_t*)0x7fff001fed2a = 0x52;
    *(uint8_t*)0x7fff001fed29 = 0x3f;
    *(uint64_t*)0x7fff001fed28 = v5771;

    // 0x141766493: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x55;
    *(uint8_t*)0x7fff001fed36 = 0x5e;
    *(uint8_t*)0x7fff001fed35 = 0x10;
    *(uint8_t*)0x7fff001fed34 = 0xb1;
    *(uint8_t*)0x7fff001fed33 = 0xf;
    *(uint8_t*)0x7fff001fed32 = 0xb8;
    *(uint8_t*)0x7fff001fed31 = 0xe;
    *(uint64_t*)0x7fff001fed30 = v5835;

    // 0x1417664b4: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t467;
    *(uint8_t*)0x7fff001fedae = t468;
    *(uint8_t*)0x7fff001fedad = t469;
    *(uint8_t*)0x7fff001fedac = t470;
    *(uint8_t*)0x7fff001fedab = t471;
    *(uint8_t*)0x7fff001fedaa = t472;
    *(uint8_t*)0x7fff001feda9 = t473;
    *(uint64_t*)0x7fff001feda8 = v5878;

    // 0x1417664e0: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t474;
    *(uint8_t*)0x7fff001fed3e = t475;
    *(uint8_t*)0x7fff001fed3d = t476;
    *(uint8_t*)0x7fff001fed3c = t477;
    *(uint8_t*)0x7fff001fed3b = t478;
    *(uint8_t*)0x7fff001fed3a = t479;
    *(uint8_t*)0x7fff001fed39 = t480;
    *(uint64_t*)0x7fff001fed38 = v5910;

    // 0x141766518: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6009;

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
    *(uint64_t*)0x7fff001fed60 = v6066;

    // 0x14176654c: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6088;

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
    *(uint64_t*)0x7fff001fed70 = v6137;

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
    *(uint8_t*)0x7fff001fed5f = t481;
    *(uint8_t*)0x7fff001fed5e = t482;
    *(uint8_t*)0x7fff001fed5d = t483;
    *(uint8_t*)0x7fff001fed5c = t484;
    *(uint8_t*)0x7fff001fed5b = t485;
    *(uint8_t*)0x7fff001fed5a = t486;
    *(uint8_t*)0x7fff001fed59 = t487;
    *(uint64_t*)0x7fff001fed58 = v6322;

    // 0x1417665fc: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t488;
    *(uint8_t*)0x7fff001fed46 = t489;
    *(uint8_t*)0x7fff001fed45 = t490;
    *(uint8_t*)0x7fff001fed44 = t491;
    *(uint8_t*)0x7fff001fed43 = t492;
    *(uint8_t*)0x7fff001fed42 = t493;
    *(uint8_t*)0x7fff001fed41 = t494;
    *(uint64_t*)0x7fff001fed40 = v6335;

    // 0x14176664c: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x7e;
    *(uint8_t*)0x7fff001fed49 = 0x1;
    *(uint64_t*)0x7fff001fed48 = v6421;

    // 0x1417666a3: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t495;
    *(uint8_t*)0x7fff001fed7e = t496;
    *(uint8_t*)0x7fff001fed7d = t497;
    *(uint8_t*)0x7fff001fed7c = t498;
    *(uint8_t*)0x7fff001fed7b = t499;
    *(uint8_t*)0x7fff001fed7a = t500;
    *(uint8_t*)0x7fff001fed79 = t501;
    *(uint64_t*)0x7fff001fed78 = v6545;

    // 0x1417666b1: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t502;
    *(uint8_t*)0x7fff001fedee = t503;
    *(uint8_t*)0x7fff001feded = t504;
    *(uint8_t*)0x7fff001fedec = t505;
    *(uint8_t*)0x7fff001fedeb = t506;
    *(uint8_t*)0x7fff001fedea = t507;
    *(uint8_t*)0x7fff001fede9 = t508;
    *(uint64_t*)0x7fff001fede8 = v6569;

    // 0x1417666de: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t509;
    *(uint8_t*)0x7fff001fed86 = t510;
    *(uint8_t*)0x7fff001fed85 = t511;
    *(uint8_t*)0x7fff001fed84 = t512;
    *(uint8_t*)0x7fff001fed83 = t513;
    *(uint8_t*)0x7fff001fed82 = t514;
    *(uint8_t*)0x7fff001fed81 = t515;
    *(uint64_t*)0x7fff001fed80 = v6645;

    // 0x1417666fb: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x1a;
    *(uint8_t*)0x7fff001fedd6 = 0x6d;
    *(uint8_t*)0x7fff001fedd5 = 0x7c;
    *(uint8_t*)0x7fff001fedd4 = 0x6d;
    *(uint8_t*)0x7fff001fedd3 = 0xb2;
    *(uint8_t*)0x7fff001fedd2 = 0x1e;
    *(uint8_t*)0x7fff001fedd1 = 0x2;
    *(uint64_t*)0x7fff001fedd0 = v6676;

    // 0x141766723: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t516;
    *(uint8_t*)0x7fff001fedde = t517;
    *(uint8_t*)0x7fff001feddd = t518;
    *(uint8_t*)0x7fff001feddc = t519;
    *(uint8_t*)0x7fff001feddb = t520;
    *(uint8_t*)0x7fff001fedda = t521;
    *(uint8_t*)0x7fff001fedd9 = t522;
    *(uint64_t*)0x7fff001fedd8 = v6754;

    // 0x14176672a: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t523;
    *(uint8_t*)0x7fff001fede6 = t524;
    *(uint8_t*)0x7fff001fede5 = t525;
    *(uint8_t*)0x7fff001fede4 = t526;
    *(uint8_t*)0x7fff001fede3 = t527;
    *(uint8_t*)0x7fff001fede2 = t528;
    *(uint8_t*)0x7fff001fede1 = t529;
    *(uint64_t*)0x7fff001fede0 = v6772;

    // 0x141766735: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t530;
    *(uint8_t*)0x7fff001fedf6 = t531;
    *(uint8_t*)0x7fff001fedf5 = t532;
    *(uint8_t*)0x7fff001fedf4 = t533;
    *(uint8_t*)0x7fff001fedf3 = t534;
    *(uint8_t*)0x7fff001fedf2 = t535;
    *(uint8_t*)0x7fff001fedf1 = t536;
    *(uint64_t*)0x7fff001fedf0 = v6794;

    // 0x14176673f: or eax, r11d
    *(bytes<0>*)<sym> = t537;

    // 0x141766742: lea r9d, [r15 + rbx]
    *(bytes<0>*)<sym> = t538;

    // 0x141766749: sub r9d, eax
    *(bytes<0>*)<sym> = t539;

    // 0x141766751: mov edi, r11d
    *(bytes<0>*)<sym> = t537;

    // 0x141766754: and edi, esi
    *(bytes<0>*)<sym> = t540;

    // 0x141766756: and edx, esi
    *(bytes<0>*)<sym> = t541;

    // 0x141766758: and r9d, esi
    *(bytes<0>*)<sym> = t542;

    // 0x14176675e: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = t543;
    *(uint8_t*)0x7fff001fed8e = t544;
    *(uint8_t*)0x7fff001fed8d = t545;
    *(uint8_t*)0x7fff001fed8c = t546;
    *(uint8_t*)0x7fff001fed8b = t547;
    *(uint8_t*)0x7fff001fed8a = t548;
    *(uint8_t*)0x7fff001fed89 = t549;
    *(uint64_t*)0x7fff001fed88 = v6320;

    // 0x141766769: mov r14d, eax
    *(bytes<0>*)<sym> = t550;

    // 0x14176676c: and r14d, esi
    *(bytes<0>*)<sym> = t551;

    // 0x141766776: lea r10d, [r8 + rax]
    *(bytes<0>*)<sym> = t550;

    // 0x14176677a: or eax, r8d
    *(bytes<0>*)<sym> = t550;

    // 0x14176677f: cmp edi, edx
    *(bytes<0>*)<sym> = t552;

    // 0x141766787: cmp r9d, edx
    *(bytes<0>*)<sym> = t553;

    // 0x14176678d: add r10d, esi
    *(bytes<0>*)<sym> = t554;

    // 0x141766793: sub r10d, eax
    *(bytes<0>*)<sym> = t555;

    // 0x141766796: sub r10d, ebx
    *(bytes<0>*)<sym> = t556;

    // 0x1417667a8: and edx, ecx
    *(bytes<0>*)<sym> = t557;

    // 0x1417667aa: and edi, ecx
    *(bytes<0>*)<sym> = t558;

    // 0x1417667b7: or r10d, r11d
    *(bytes<0>*)<sym> = t559;

    // 0x1417667bc: cmp r14d, edx
    *(bytes<0>*)<sym> = t560;

    // 0x1417667c2: add r8d, esi
    *(bytes<0>*)<sym> = t561;

    // 0x1417667c8: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t562;

    // 0x1417667d3: and r14d, esi
    *(bytes<0>*)<sym> = t563;

    // 0x1417667d6: or r14d, ecx
    *(bytes<0>*)<sym> = t564;

    // 0x1417667db: cmp edi, edx
    *(bytes<0>*)<sym> = t565;

    // 0x1417667f5: add eax, ebx
    *(bytes<0>*)<sym> = t566;

    // 0x1417667f7: neg eax
    *(bytes<0>*)<sym> = t567;

    // 0x1417667fb: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t568;

    // 0x141766803: and edx, ebx
    *(bytes<0>*)<sym> = t569;

    // 0x141766805: or edx, ecx
    *(bytes<0>*)<sym> = t570;

    // 0x141766807: add edx, r10d
    *(bytes<0>*)<sym> = t571;

    // 0x14176680a: add r15d, r11d
    *(bytes<0>*)<sym> = t559;

    // 0x14176680d: add r15d, r14d
    *(bytes<0>*)<sym> = t572;

    // 0x141766810: sub r15d, edx
    *(bytes<0>*)<sym> = t573;

    // 0x1417668d6: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x78c87a2;

    // 0x1417668df: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0xf8000001;

    // 0x1417668fd: mov qword ptr [r9 + r10], rbx
    *(uint8_t*)0x7fff001ff00f = 0xb7;
    *(uint8_t*)0x7fff001ff00e = 0x50;
    *(uint8_t*)0x7fff001ff00d = 0x25;
    *(uint8_t*)0x7fff001ff00c = 0xaa;
    *(uint8_t*)0x7fff001ff00b = 0x16;
    *(uint8_t*)0x7fff001ff00a = 0xb4;
    *(uint8_t*)0x7fff001ff009 = 0x1e;
    *(uint64_t*)0x7fff001ff008 = v7459;

    // 0x141766944: cmp ebx, 0xffffff7
    *(bytes<0>*)<sym> = 0xf0000009;

    // 0x141766956: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0xfffffff7;

    // 0x141766964: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t574;
    *(uint8_t*)0x7fff001fee46 = t575;
    *(uint8_t*)0x7fff001fee45 = t576;
    *(uint8_t*)0x7fff001fee44 = t577;
    *(uint8_t*)0x7fff001fee43 = t578;
    *(uint8_t*)0x7fff001fee42 = t579;
    *(uint8_t*)0x7fff001fee41 = t580;
    *(uint64_t*)0x7fff001fee40 = v7584;

    // 0x14176696f: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t581;
    *(uint8_t*)0x7fff001fee4e = t582;
    *(uint8_t*)0x7fff001fee4d = t583;
    *(uint8_t*)0x7fff001fee4c = t584;
    *(uint8_t*)0x7fff001fee4b = t585;
    *(uint8_t*)0x7fff001fee4a = t586;
    *(uint8_t*)0x7fff001fee49 = t587;
    *(uint64_t*)0x7fff001fee48 = v7597;

    // 0x141766978: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t588;
    *(uint8_t*)0x7fff001fee76 = t589;
    *(uint8_t*)0x7fff001fee75 = t590;
    *(uint8_t*)0x7fff001fee74 = t591;
    *(uint8_t*)0x7fff001fee73 = t592;
    *(uint8_t*)0x7fff001fee72 = t593;
    *(uint8_t*)0x7fff001fee71 = t594;
    *(uint64_t*)0x7fff001fee70 = v7610;

    // 0x14176697d: mov qword ptr [r12 + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t595;
    *(uint8_t*)0x7fff001feece = t596;
    *(uint8_t*)0x7fff001feecd = t597;
    *(uint8_t*)0x7fff001feecc = t598;
    *(uint8_t*)0x7fff001feecb = t599;
    *(uint8_t*)0x7fff001feeca = t600;
    *(uint8_t*)0x7fff001feec9 = t601;
    *(uint64_t*)0x7fff001feec8 = v7391;

    // 0x141766985: mov qword ptr [r12 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t602;
    *(uint8_t*)0x7fff001feeee = t603;
    *(uint8_t*)0x7fff001feeed = t604;
    *(uint8_t*)0x7fff001feeec = t605;
    *(uint8_t*)0x7fff001feeeb = t606;
    *(uint8_t*)0x7fff001feeea = t607;
    *(uint8_t*)0x7fff001feee9 = t608;
    *(uint64_t*)0x7fff001feee8 = v7399;

    // 0x141766999: cmp r11d, 9
    *(bytes<0>*)<sym> = 0xfffffff7;

    // 0x1417669fb: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t609;
    *(uint8_t*)0x7fff001fef2e = t610;
    *(uint8_t*)0x7fff001fef2d = t611;
    *(uint8_t*)0x7fff001fef2c = t612;
    *(uint8_t*)0x7fff001fef2b = t613;
    *(uint8_t*)0x7fff001fef2a = t614;
    *(uint8_t*)0x7fff001fef29 = t615;
    *(uint64_t*)0x7fff001fef28 = v7804;

    // 0x141766aa1: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t616;
    *(uint8_t*)0x7fff001fef36 = t617;
    *(uint8_t*)0x7fff001fef35 = t618;
    *(uint8_t*)0x7fff001fef34 = t619;
    *(uint8_t*)0x7fff001fef33 = t620;
    *(uint8_t*)0x7fff001fef32 = t621;
    *(uint8_t*)0x7fff001fef31 = t622;
    *(uint64_t*)0x7fff001fef30 = v8013;

    // 0x141766acb: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t623;
    *(uint8_t*)0x7fff001fef46 = t624;
    *(uint8_t*)0x7fff001fef45 = t625;
    *(uint8_t*)0x7fff001fef44 = t626;
    *(uint8_t*)0x7fff001fef43 = t627;
    *(uint8_t*)0x7fff001fef42 = t628;
    *(uint8_t*)0x7fff001fef41 = t629;
    *(uint64_t*)0x7fff001fef40 = v8064;

    // 0x141766adf: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t630;
    *(uint8_t*)0x7fff001fef96 = t631;
    *(uint8_t*)0x7fff001fef95 = t632;
    *(uint8_t*)0x7fff001fef94 = t633;
    *(uint8_t*)0x7fff001fef93 = t634;
    *(uint8_t*)0x7fff001fef92 = t635;
    *(uint8_t*)0x7fff001fef91 = t636;
    *(uint64_t*)0x7fff001fef90 = v8087;

    // 0x141766b64: mov qword ptr [r12 + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = t637;
    *(uint8_t*)0x7fff001fefb6 = t638;
    *(uint8_t*)0x7fff001fefb5 = t639;
    *(uint8_t*)0x7fff001fefb4 = t640;
    *(uint8_t*)0x7fff001fefb3 = t641;
    *(uint8_t*)0x7fff001fefb2 = t642;
    *(uint8_t*)0x7fff001fefb1 = t643;
    *(uint64_t*)0x7fff001fefb0 = v8273;

    // 0x141766bb9: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t644;
    *(uint8_t*)0x7fff001fefde = t645;
    *(uint8_t*)0x7fff001fefdd = t646;
    *(uint8_t*)0x7fff001fefdc = t647;
    *(uint8_t*)0x7fff001fefdb = t648;
    *(uint8_t*)0x7fff001fefda = t649;
    *(uint8_t*)0x7fff001fefd9 = t650;
    *(uint64_t*)0x7fff001fefd8 = v8354;

    // 0x141766bea: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xeb;
    *(uint8_t*)0x7fff001fefe6 = 0xd5;
    *(uint8_t*)0x7fff001fefe5 = 0x3a;
    *(uint8_t*)0x7fff001fefe4 = 0x86;
    *(uint8_t*)0x7fff001fefe3 = 0x39;
    *(uint8_t*)0x7fff001fefe2 = 0x68;
    *(uint8_t*)0x7fff001fefe1 = 0x9b;
    *(uint64_t*)0x7fff001fefe0 = v8383;

    // 0x14040e0ce: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xe0;
    *(uint64_t*)0x7fff001fee38 = 0x14040e0d3;

    // 0x14040e0db: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xe0;
    *(uint64_t*)0x7fff001feff8 = 0x14040e0df;

    // 0xb75025aa16b41ec9: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t651;
    *(uint8_t*)0xb75025aa16b41ec9 = t651;

    // 0xb75025aa16b41ecb: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t652;
    *(uint8_t*)0xb75025aa16b41ec9 = t652;

    // 0xb75025aa16b41ecd: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t653;
    *(uint8_t*)0xb75025aa16b41ec9 = t653;

    // 0xb75025aa16b41ecf: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t654;
    *(uint8_t*)0xb75025aa16b41ec9 = t654;

    // 0xb75025aa16b41ed1: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t655;
    *(uint8_t*)0xb75025aa16b41ec9 = t655;

    // 0xb75025aa16b41ed3: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t656;
    *(uint8_t*)0xb75025aa16b41ec9 = t656;

    // 0xb75025aa16b41ed5: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t657;
    *(uint8_t*)0xb75025aa16b41ec9 = t657;

    // 0xb75025aa16b41ed7: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t658;
    *(uint8_t*)0xb75025aa16b41ec9 = t658;

    // 0xb75025aa16b41ed9: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t659;
    *(uint8_t*)0xb75025aa16b41ec9 = t659;

    // 0xb75025aa16b41edb: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t660;
    *(uint8_t*)0xb75025aa16b41ec9 = t660;

    // 0xb75025aa16b41edd: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t661;
    *(uint8_t*)0xb75025aa16b41ec9 = t661;

    // 0xb75025aa16b41edf: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t662;
    *(uint8_t*)0xb75025aa16b41ec9 = t662;

    // 0xb75025aa16b41ee1: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t663;
    *(uint8_t*)0xb75025aa16b41ec9 = t663;

    // 0xb75025aa16b41ee3: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t664;
    *(uint8_t*)0xb75025aa16b41ec9 = t664;

    // 0xb75025aa16b41ee5: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t665;
    *(uint8_t*)0xb75025aa16b41ec9 = t665;

    // 0xb75025aa16b41ee7: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t666;
    *(uint8_t*)0xb75025aa16b41ec9 = t666;

    // 0xb75025aa16b41ee9: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t667;
    *(uint8_t*)0xb75025aa16b41ec9 = t667;

    // 0xb75025aa16b41eeb: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t668;
    *(uint8_t*)0xb75025aa16b41ec9 = t668;

    // 0xb75025aa16b41eed: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t669;
    *(uint8_t*)0xb75025aa16b41ec9 = t669;

    // 0xb75025aa16b41eef: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t670;
    *(uint8_t*)0xb75025aa16b41ec9 = t670;

    // 0xb75025aa16b41ef1: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t671;
    *(uint8_t*)0xb75025aa16b41ec9 = t671;

    // 0xb75025aa16b41ef3: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t672;
    *(uint8_t*)0xb75025aa16b41ec9 = t672;

    // 0xb75025aa16b41ef5: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t673;
    *(uint8_t*)0xb75025aa16b41ec9 = t673;

    // 0xb75025aa16b41ef7: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t674;
    *(uint8_t*)0xb75025aa16b41ec9 = t674;

    // 0xb75025aa16b41ef9: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t675;
    *(uint8_t*)0xb75025aa16b41ec9 = t675;

    // 0xb75025aa16b41efb: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t676;
    *(uint8_t*)0xb75025aa16b41ec9 = t676;

    // 0xb75025aa16b41efd: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t677;
    *(uint8_t*)0xb75025aa16b41ec9 = t677;

    // 0xb75025aa16b41eff: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t678;
    *(uint8_t*)0xb75025aa16b41ec9 = t678;

    // 0xb75025aa16b41f01: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t679;
    *(uint8_t*)0xb75025aa16b41ec9 = t679;

    // 0xb75025aa16b41f03: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t680;
    *(uint8_t*)0xb75025aa16b41ec9 = t680;

    // 0xb75025aa16b41f05: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t681;
    *(uint8_t*)0xb75025aa16b41ec9 = t681;

    // 0xb75025aa16b41f07: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t682;
    *(uint8_t*)0xb75025aa16b41ec9 = t682;

    // 0xb75025aa16b41f09: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t683;
    *(uint8_t*)0xb75025aa16b41ec9 = t683;

    // 0xb75025aa16b41f0b: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t684;
    *(uint8_t*)0xb75025aa16b41ec9 = t684;

    // 0xb75025aa16b41f0d: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t685;
    *(uint8_t*)0xb75025aa16b41ec9 = t685;

    // 0xb75025aa16b41f0f: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t686;
    *(uint8_t*)0xb75025aa16b41ec9 = t686;

    // 0xb75025aa16b41f11: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t687;
    *(uint8_t*)0xb75025aa16b41ec9 = t687;

    // 0xb75025aa16b41f13: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t688;
    *(uint8_t*)0xb75025aa16b41ec9 = t688;

    // 0xb75025aa16b41f15: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t689;
    *(uint8_t*)0xb75025aa16b41ec9 = t689;

    // 0xb75025aa16b41f17: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t690;
    *(uint8_t*)0xb75025aa16b41ec9 = t690;

    // 0xb75025aa16b41f19: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t691;
    *(uint8_t*)0xb75025aa16b41ec9 = t691;

    // 0xb75025aa16b41f1b: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t692;
    *(uint8_t*)0xb75025aa16b41ec9 = t692;

    // 0xb75025aa16b41f1d: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t693;
    *(uint8_t*)0xb75025aa16b41ec9 = t693;
```
