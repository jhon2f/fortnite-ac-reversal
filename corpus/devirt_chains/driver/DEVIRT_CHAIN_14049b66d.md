# Devirtualized pseudocode — chain driver_14049b66d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049b66d` |
| seed | `0xcd9c1d13440577db` |
| insns_emulated | `1383` |
| expected_insns | `1322` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14044fe89` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1195 |
| raw mem_writes | 1688 |
| stmts after lifting | 2883 |
| constant-only writes before fold | 1734 |
| constant-only writes after fold  | 1734 |
| byte-stores coalesced | 168 |
| stmts killed by DCE | 1190 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff040
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3400 >> 0x37)
    t2 = (v3970 ^ v3968)
    t3 = (v3974 * v3968)
    t4 = (v3985 >> 0x3c)
    t5 = (v3994 >> 0x20)
    t6 = (v3996 >> (zext<64>(extract<7:0>(v3987)) & 0x3f))
    t7 = (v4003 ^ v3981)
    t8 = (v4019 ^ v4017)
    t9 = (v4021 * v4017)
   t10 = (v4032 >> 0x3c)
   t11 = (v4041 >> 0x20)
   t12 = (v4043 >> (zext<64>(extract<7:0>(v4034)) & 0x3f))
   t13 = (v4010 * v3968)
   t14 = (v4050 ^ v4028)
   t15 = (v4061 * v4017)
   t16 = (v4057 ^ v4068)
   t17 = (v4081 ^ v4079)
   t18 = (v4083 * v4079)
   t19 = (v4094 >> 0x3c)
   t20 = (v4103 >> 0x20)
   t21 = (v4105 >> (zext<64>(extract<7:0>(v4096)) & 0x3f))
   t22 = (v4119 ^ v4072)
   t23 = (v4112 ^ v4090)
   t24 = (v4128 * v4079)
   t25 = (v4135 ^ v4068)
   t26 = (v4146 ^ v4139)
   t27 = (v4148 | v4121)
   t28 = concat(extract<63:8>(v4210), ((v4215 == 1) ? 0x1 : 0x0))
   t29 = (v4221 ^ v4219)
   t30 = (v4223 * v4219)
   t31 = (v4234 >> 0x3c)
   t32 = (v4243 >> 0x20)
   t33 = (v4245 >> (zext<64>(extract<7:0>(v4236)) & 0x3f))
   t34 = (v4252 ^ v4230)
   t35 = (v4313 * v4219)
   t36 = concat(extract<63:8>(v4210), 0x0)
   t37 = (v4320 ^ v4068)
   t38 = concat(0x0, ((v4346 == 1) ? 0x1 : 0x0))
   t39 = (v4376 ^ v4374)
   t40 = (v4378 * v4374)
   t41 = (v4389 >> 0x3c)
   t42 = (v4398 >> 0x20)
   t43 = (v4400 >> (zext<64>(extract<7:0>(v4391)) & 0x3f))
   t44 = (v4407 ^ v4385)
   t45 = (v4414 * v4374)
   t46 = (v4421 ^ v4068)
   t47 = (v4479 ^ v4477)
   t48 = (v4481 * v4477)
   t49 = (v4492 >> 0x3c)
   t50 = (v4501 >> 0x20)
   t51 = (v4503 >> (zext<64>(extract<7:0>(v4494)) & 0x3f))
   t52 = (v4517 + v4469)
   t53 = (v4510 ^ v4488)
   t54 = (v4562 * v4477)
   t55 = (v4575 ^ v4573)
   t56 = (v4577 * v4573)
   t57 = (v4588 >> 0x3c)
   t58 = (v4597 >> 0x20)
   t59 = (v4599 >> (zext<64>(extract<7:0>(v4590)) & 0x3f))
   t60 = (v4606 ^ v4584)
   t61 = (v4613 * v4573)
   t62 = (v4569 ^ v4620)
   t63 = (v4633 ^ v4631)
   t64 = (v4635 * v4631)
   t65 = (v4646 >> 0x3c)
   t66 = (v4655 >> 0x20)
   t67 = (v4657 >> (zext<64>(extract<7:0>(v4648)) & 0x3f))
   t68 = (v4671 ^ v4624)
   t69 = (v4664 ^ v4642)
   t70 = (v4680 * v4631)
   t71 = (v4687 ^ v4620)
   t72 = (v4698 ^ v4691)
   t73 = (v4700 | v4673)
   t74 = concat(0xa6b144, ((v4742 == 1) ? 0x1 : 0x0))
   t75 = (v4748 ^ v4746)
   t76 = (v4752 * v4746)
   t77 = (v4763 >> 0x3c)
   t78 = (v4772 >> 0x20)
   t79 = (v4774 >> (zext<64>(extract<7:0>(v4765)) & 0x3f))
   t80 = (v4781 ^ v4759)
   t81 = (v4812 * v4746)
   t82 = (v4819 ^ v4620)
   t83 = concat(0x0, ((v4845 == 1) ? 0x1 : 0x0))
   t84 = (v4860 ^ v4858)
   t85 = (v4864 * v4858)
   t86 = (v4875 >> 0x3c)
   t87 = (v4884 >> 0x20)
   t88 = (v4886 >> (zext<64>(extract<7:0>(v4877)) & 0x3f))
   t89 = (v4893 ^ v4871)
   t90 = (v4900 * v4858)
   t91 = (v4907 ^ v4620)
   t92 = (v4950 + v4942)
   t93 = (v5012 >> 0x2a)
   t94 = zext<?>(v5023)
   t95 = zext<?>(v5026)
   t96 = (0xffffffffffffffff + v5010)
   t97 = (v5034 & v5036)
   t98 = concat(0x0, ((v5058 == 0) ? 0x1 : 0x0))
   t99 = zext<?>(v5062)
  t100 = (v5071 & v5036)
  t101 = zext<?>(v5088)
  t102 = zext<?>(v5114)
  t103 = (v5115 << 0x2a)
  t104 = (v5073 - v5130)
  t105 = (v5132 + v5123)
  t106 = (v5186 >> 0x20)
  t107 = (v5219 - v5010)
  t108 = zext<?>(v5252)
  t109 = (v5257 | v5255)
  t110 = -(v5259)
  t111 = (v5266 + v5253)
  t112 = (v5274 + 0x3ffffff)
  t113 = (v5253 + v5255)
  t114 = concat(0x0, ((v5307 == 1) ? 0x1 : 0x0))
  t115 = zext<?>(v5323)
  t116 = (v5282 & v5036)
  t117 = (v5324 << 0x2a)
  t118 = (v5332 - v5346)
  t119 = (v5348 + v5339)
  t120 = (v5422 - v4862)
  t121 = (v5437 + v5429)
  t122 = (v5530 + v5522)
  t123 = zext<?>(v5838)
  t124 = zext<?>(v5899)
  t125 = zext<?>(v5990)
  t126 = zext<?>(v6051)
  t127 = zext<?>(v6082)
  t128 = zext<?>(v6113)
  t129 = zext<?>(v6294)
  t130 = zext<?>(v6385)
  t131 = zext<?>(v6446)
  t132 = zext<?>(v6537)
  t133 = (v7282 >> 0xf)
  t134 = (v7852 ^ v7850)
  t135 = (v7856 * v7850)
  t136 = (v7867 >> 0x3c)
  t137 = (v7876 >> 0x20)
  t138 = (v7878 >> (zext<64>(extract<7:0>(v7869)) & 0x3f))
  t139 = (v7885 ^ v7863)
  t140 = (v7901 ^ v7899)
  t141 = (v7903 * v7899)
  t142 = (v7914 >> 0x3c)
  t143 = (v7923 >> 0x20)
  t144 = (v7925 >> (zext<64>(extract<7:0>(v7916)) & 0x3f))
  t145 = (v7892 * v7850)
  t146 = (v7932 ^ v7910)
  t147 = (v7943 * v7899)
  t148 = (v7939 ^ v7950)
  t149 = (v7963 ^ v7961)
  t150 = (v7965 * v7961)
  t151 = (v7976 >> 0x3c)
  t152 = (v7985 >> 0x20)
  t153 = (v7987 >> (zext<64>(extract<7:0>(v7978)) & 0x3f))
  t154 = (v8001 ^ v7954)
  t155 = (v7994 ^ v7972)
  t156 = (v8010 * v7961)
  t157 = (v8017 ^ v7950)
  t158 = (v8028 ^ v8021)
  t159 = (v8030 | v8003)
  t160 = concat(extract<63:8>(v8092), ((v8097 == 1) ? 0x1 : 0x0))
  t161 = (v8103 ^ v8101)
  t162 = (v8105 * v8101)
  t163 = (v8116 >> 0x3c)
  t164 = (v8125 >> 0x20)
  t165 = (v8127 >> (zext<64>(extract<7:0>(v8118)) & 0x3f))
  t166 = (v8134 ^ v8112)
  t167 = (v8195 * v8101)
  t168 = concat(extract<63:8>(v8092), 0x0)
  t169 = (v8202 ^ v7950)
  t170 = concat(0x0, ((v8228 == 1) ? 0x1 : 0x0))
  t171 = (v8258 ^ v8256)
  t172 = (v8260 * v8256)
  t173 = (v8271 >> 0x3c)
  t174 = (v8280 >> 0x20)
  t175 = (v8282 >> (zext<64>(extract<7:0>(v8273)) & 0x3f))
  t176 = (v8289 ^ v8267)
  t177 = (v8296 * v8256)
  t178 = (v8303 ^ v7950)
  t179 = (v8341 - v8314)
  t180 = (v8361 ^ v8359)
  t181 = (v8363 * v8359)
  t182 = (v8374 >> 0x3c)
  t183 = (v8383 >> 0x20)
  t184 = (v8385 >> (zext<64>(extract<7:0>(v8376)) & 0x3f))
  t185 = (v8399 + v8351)
  t186 = (v8392 ^ v8370)
  t187 = (v8444 * v8359)
  t188 = (v8457 ^ v8455)
  t189 = (v8459 * v8455)
  t190 = (v8470 >> 0x3c)
  t191 = (v8479 >> 0x20)
  t192 = (v8481 >> (zext<64>(extract<7:0>(v8472)) & 0x3f))
  t193 = (v8488 ^ v8466)
  t194 = (v8495 * v8455)
  t195 = (v8451 ^ v8502)
  t196 = (v8515 ^ v8513)
  t197 = (v8517 * v8513)
  t198 = (v8528 >> 0x3c)
  t199 = (v8537 >> 0x20)
  t200 = (v8539 >> (zext<64>(extract<7:0>(v8530)) & 0x3f))
  t201 = (v8553 ^ v8506)
  t202 = (v8546 ^ v8524)
  t203 = (v8562 * v8513)
  t204 = (v8569 ^ v8502)
  t205 = (v8580 ^ v8573)
  t206 = (v8582 | v8555)
  t207 = concat(0xdb2ad3, ((v8624 == 1) ? 0x1 : 0x0))
  t208 = (v8630 ^ v8628)
  t209 = (v8634 * v8628)
  t210 = (v8645 >> 0x3c)
  t211 = (v8654 >> 0x20)
  t212 = (v8656 >> (zext<64>(extract<7:0>(v8647)) & 0x3f))
  t213 = (v8663 ^ v8641)
  t214 = (v8694 * v8628)
  t215 = (v8701 ^ v8502)
  t216 = concat(0x0, ((v8727 == 1) ? 0x1 : 0x0))
  t217 = (v8742 ^ v8740)
  t218 = (v8746 * v8740)
  t219 = (v8757 >> 0x3c)
  t220 = (v8766 >> 0x20)
  t221 = (v8768 >> (zext<64>(extract<7:0>(v8759)) & 0x3f))
  t222 = (v8775 ^ v8753)
  t223 = (v8782 * v8740)
  t224 = (v8789 ^ v8502)
  t225 = (v8793 - v8046)
  t226 = (v8832 + v8824)
  t227 = (v8894 >> 0x2a)
  t228 = zext<?>(v8905)
  t229 = zext<?>(v8908)
  t230 = (0xffffffffffffffff + v8892)
  t231 = (v8916 & v8918)
  t232 = concat(0x0, ((v8940 == 0) ? 0x1 : 0x0))
  t233 = zext<?>(v8944)
  t234 = (v8953 & v8918)
  t235 = zext<?>(v8970)
  t236 = zext<?>(v8996)
  t237 = (v8997 << 0x2a)
  t238 = (v8955 - v9012)
  t239 = (v9014 + v9005)
  t240 = (v9068 >> 0x28)
  t241 = (v9101 - v8892)
  t242 = zext<?>(v9134)
  t243 = (v9139 | v9137)
  t244 = -(v9141)
  t245 = (v9148 + v9135)
  t246 = (v9156 + 0x3ffffff)
  t247 = (v9135 + v9137)
  t248 = concat(0x0, ((v9189 == 1) ? 0x1 : 0x0))
  t249 = zext<?>(v9205)
  t250 = (v9164 & v8918)
  t251 = (v9206 << 0x2a)
  t252 = (v9214 - v9228)
  t253 = (v9230 + v9221)
  t254 = (v9304 - v8744)
  t255 = (v9319 + v9311)
  t256 = (v9412 + v9404)
  t257 = extract<63:56>(v2048)
  t258 = extract<55:48>(v2048)
  t259 = extract<47:40>(v2048)
  t260 = extract<39:32>(v2048)
  t261 = extract<31:24>(v2048)
  t262 = extract<23:16>(v2048)
  t263 = extract<15:8>(v2048)
  t264 = extract<63:56>(v2050)
  t265 = extract<55:48>(v2050)
  t266 = extract<47:40>(v2050)
  t267 = extract<39:32>(v2050)
  t268 = extract<31:24>(v2050)
  t269 = extract<23:16>(v2050)
  t270 = extract<15:8>(v2050)
  t271 = extract<63:56>(v2054)
  t272 = extract<55:48>(v2054)
  t273 = extract<47:40>(v2054)
  t274 = extract<39:32>(v2054)
  t275 = extract<31:24>(v2054)
  t276 = extract<23:16>(v2054)
  t277 = extract<15:8>(v2054)
  t278 = extract<63:56>(v2058)
  t279 = extract<55:48>(v2058)
  t280 = extract<47:40>(v2058)
  t281 = extract<39:32>(v2058)
  t282 = extract<31:24>(v2058)
  t283 = extract<23:16>(v2058)
  t284 = extract<15:8>(v2058)
  t285 = extract<63:56>(v2056)
  t286 = extract<55:48>(v2056)
  t287 = extract<47:40>(v2056)
  t288 = extract<39:32>(v2056)
  t289 = extract<31:24>(v2056)
  t290 = extract<23:16>(v2056)
  t291 = extract<15:8>(v2056)
  t292 = extract<63:56>(v2051)
  t293 = extract<55:48>(v2051)
  t294 = extract<47:40>(v2051)
  t295 = extract<39:32>(v2051)
  t296 = extract<31:24>(v2051)
  t297 = extract<23:16>(v2051)
  t298 = extract<15:8>(v2051)
  t299 = extract<63:56>(v2053)
  t300 = extract<55:48>(v2053)
  t301 = extract<47:40>(v2053)
  t302 = extract<39:32>(v2053)
  t303 = extract<31:24>(v2053)
  t304 = extract<23:16>(v2053)
  t305 = extract<15:8>(v2053)
  t306 = extract<63:56>(v2055)
  t307 = extract<55:48>(v2055)
  t308 = extract<47:40>(v2055)
  t309 = extract<39:32>(v2055)
  t310 = extract<31:24>(v2055)
  t311 = extract<23:16>(v2055)
  t312 = extract<15:8>(v2055)
  t313 = extract<63:56>(v2057)
  t314 = extract<55:48>(v2057)
  t315 = extract<47:40>(v2057)
  t316 = extract<39:32>(v2057)
  t317 = extract<31:24>(v2057)
  t318 = extract<23:16>(v2057)
  t319 = extract<15:8>(v2057)
  t320 = extract<63:56>(v2403)
  t321 = extract<55:48>(v2403)
  t322 = extract<47:40>(v2403)
  t323 = extract<39:32>(v2403)
  t324 = extract<31:24>(v2403)
  t325 = extract<23:16>(v2403)
  t326 = extract<15:8>(v2403)
  t327 = extract<63:56>(v2059)
  t328 = extract<55:48>(v2059)
  t329 = extract<47:40>(v2059)
  t330 = extract<39:32>(v2059)
  t331 = extract<31:24>(v2059)
  t332 = extract<23:16>(v2059)
  t333 = extract<15:8>(v2059)
  t334 = extract<63:56>(v2049)
  t335 = extract<55:48>(v2049)
  t336 = extract<47:40>(v2049)
  t337 = extract<39:32>(v2049)
  t338 = extract<31:24>(v2049)
  t339 = extract<23:16>(v2049)
  t340 = extract<15:8>(v2049)
  t341 = extract<63:56>(v3400)
  t342 = extract<55:48>(v3400)
  t343 = extract<47:40>(v3400)
  t344 = extract<39:32>(v3400)
  t345 = extract<31:24>(v3400)
  t346 = extract<23:16>(v3400)
  t347 = extract<15:8>(v3400)
  t348 = extract<63:56>(v3413)
  t349 = extract<55:48>(v3413)
  t350 = extract<47:40>(v3413)
  t351 = extract<39:32>(v3413)
  t352 = extract<31:24>(v3413)
  t353 = extract<23:16>(v3413)
  t354 = extract<15:8>(v3413)
  t355 = extract<63:56>(v4270)
  t356 = extract<55:48>(v4270)
  t357 = extract<47:40>(v4270)
  t358 = extract<39:32>(v4270)
  t359 = extract<31:24>(v4270)
  t360 = extract<23:16>(v4270)
  t361 = extract<15:8>(v4270)
  t362 = extract<63:56>(v4283)
  t363 = extract<55:48>(v4283)
  t364 = extract<47:40>(v4283)
  t365 = extract<39:32>(v4283)
  t366 = extract<31:24>(v4283)
  t367 = extract<23:16>(v4283)
  t368 = extract<15:8>(v4283)
  t369 = (v4331 - v4338)
  t370 = extract<63:56>(v4788)
  t371 = extract<55:48>(v4788)
  t372 = extract<47:40>(v4788)
  t373 = extract<39:32>(v4788)
  t374 = extract<31:24>(v4788)
  t375 = extract<23:16>(v4788)
  t376 = extract<15:8>(v4788)
  t377 = (v4823 - v4830)
  t378 = extract<31:0>(v5014)
  t379 = (v5023 | 0x7ffff)
  t380 = (v5038 - v5036)
  t381 = (extract<31:0>(v5060) + extract<31:0>(v5014))
  t382 = (v5038 - v5073)
  t383 = (v5062 - (v5026 + zext<?>(v5082)))
  t384 = (v5088 + 0x7ffff)
  t385 = extract<63:56>(v5159)
  t386 = extract<55:48>(v5159)
  t387 = extract<47:40>(v5159)
  t388 = extract<39:32>(v5159)
  t389 = extract<31:24>(v5159)
  t390 = extract<23:16>(v5159)
  t391 = extract<15:8>(v5159)
  t392 = extract<63:56>(v5233)
  t393 = extract<55:48>(v5233)
  t394 = extract<47:40>(v5233)
  t395 = extract<39:32>(v5233)
  t396 = extract<31:24>(v5233)
  t397 = extract<23:16>(v5233)
  t398 = extract<15:8>(v5233)
  t399 = extract<31:0>(v5130)
  t400 = (v5290 - v5255)
  t401 = (v5290 - v5282)
  t402 = (extract<31:0>(v5313) - zext<?>(v5317))
  t403 = extract<63:56>(v5368)
  t404 = extract<55:48>(v5368)
  t405 = extract<47:40>(v5368)
  t406 = extract<39:32>(v5368)
  t407 = extract<31:24>(v5368)
  t408 = extract<23:16>(v5368)
  t409 = extract<15:8>(v5368)
  t410 = extract<63:56>(v5451)
  t411 = extract<55:48>(v5451)
  t412 = extract<47:40>(v5451)
  t413 = extract<39:32>(v5451)
  t414 = extract<31:24>(v5451)
  t415 = extract<23:16>(v5451)
  t416 = extract<15:8>(v5451)
  t417 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v5460, v5461, v5462, v5463, v5464, v5465, v5466, v5467)
  t418 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t419 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t420 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t421 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v5410, v5411, v5412, v5413, v5414, v5415, v5416, v5417)
  t422 = concat(v5377, v5378, v5379, v5380, v5381, v5382, v5383, v5384, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t423 = concat(v2233, v2234, v2235, v2236, v2237, v2238, v2239, v2240, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t424 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t425 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v5242, v5243, v5244, v5245, v5246, v5247, v5248, v5249)
  t426 = concat(v5209, v5210, v5211, v5212, v5213, v5214, v5215, v5216, v5198, v5199, v5200, v5201, v5202, v5203, v5204, v5205)
  t427 = extract<63:56>(v5748)
  t428 = extract<55:48>(v5748)
  t429 = extract<47:40>(v5748)
  t430 = extract<39:32>(v5748)
  t431 = extract<31:24>(v5748)
  t432 = extract<23:16>(v5748)
  t433 = extract<15:8>(v5748)
  t434 = extract<63:56>(v7282)
  t435 = extract<55:48>(v7282)
  t436 = extract<47:40>(v7282)
  t437 = extract<39:32>(v7282)
  t438 = extract<31:24>(v7282)
  t439 = extract<23:16>(v7282)
  t440 = extract<15:8>(v7282)
  t441 = extract<63:56>(v7295)
  t442 = extract<55:48>(v7295)
  t443 = extract<47:40>(v7295)
  t444 = extract<39:32>(v7295)
  t445 = extract<31:24>(v7295)
  t446 = extract<23:16>(v7295)
  t447 = extract<15:8>(v7295)
  t448 = extract<63:56>(v8152)
  t449 = extract<55:48>(v8152)
  t450 = extract<47:40>(v8152)
  t451 = extract<39:32>(v8152)
  t452 = extract<31:24>(v8152)
  t453 = extract<23:16>(v8152)
  t454 = extract<15:8>(v8152)
  t455 = extract<63:56>(v8165)
  t456 = extract<55:48>(v8165)
  t457 = extract<47:40>(v8165)
  t458 = extract<39:32>(v8165)
  t459 = extract<31:24>(v8165)
  t460 = extract<23:16>(v8165)
  t461 = extract<15:8>(v8165)
  t462 = (v8213 - v8220)
  t463 = extract<63:56>(v8670)
  t464 = extract<55:48>(v8670)
  t465 = extract<47:40>(v8670)
  t466 = extract<39:32>(v8670)
  t467 = extract<31:24>(v8670)
  t468 = extract<23:16>(v8670)
  t469 = extract<15:8>(v8670)
  t470 = (v8705 - v8712)
  t471 = extract<31:0>(v8896)
  t472 = (v8905 | 0x7ffff)
  t473 = (v8920 - v8918)
  t474 = (extract<31:0>(v8942) + extract<31:0>(v8896))
  t475 = (v8920 - v8955)
  t476 = (v8944 - (v8908 + zext<?>(v8964)))
  t477 = (v8970 + 0x7ffff)
  t478 = extract<63:56>(v9041)
  t479 = extract<55:48>(v9041)
  t480 = extract<47:40>(v9041)
  t481 = extract<39:32>(v9041)
  t482 = extract<31:24>(v9041)
  t483 = extract<23:16>(v9041)
  t484 = extract<15:8>(v9041)
  t485 = extract<63:56>(v9115)
  t486 = extract<55:48>(v9115)
  t487 = extract<47:40>(v9115)
  t488 = extract<39:32>(v9115)
  t489 = extract<31:24>(v9115)
  t490 = extract<23:16>(v9115)
  t491 = extract<15:8>(v9115)
  t492 = extract<31:0>(v9012)
  t493 = (v9172 - v9137)
  t494 = (v9172 - v9164)
  t495 = (extract<31:0>(v9195) - zext<?>(v9199))
  t496 = extract<63:56>(v9250)
  t497 = extract<55:48>(v9250)
  t498 = extract<47:40>(v9250)
  t499 = extract<39:32>(v9250)
  t500 = extract<31:24>(v9250)
  t501 = extract<23:16>(v9250)
  t502 = extract<15:8>(v9250)
  t503 = extract<63:56>(v9333)
  t504 = extract<55:48>(v9333)
  t505 = extract<47:40>(v9333)
  t506 = extract<39:32>(v9333)
  t507 = extract<31:24>(v9333)
  t508 = extract<23:16>(v9333)
  t509 = extract<15:8>(v9333)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140ef8f62: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141e4e9ff: mov rbp, rsp
    rbp = v2770;

    // 0x141e4ea09: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141e4ea11: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x141e4ea19: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x141e4ea81: mov rsi, r14
    rsi = v2794;

    // 0x141e4ea84: xor rsi, rdi
    rsi = v2884;

    // 0x141e4ea8b: mov rcx, rsi
    rcx = v2895;

    // 0x141e4ea92: mov r8, rsi
    r8 = v2895;

    // 0x141e4eaa9: mov r10, r14
    r10 = v2794;

    // 0x141e4eaac: xor r10, r9
    r10 = v2931;

    // 0x141e4eab3: mov rcx, r10
    rcx = v2942;

    // 0x141e4eaba: mov rsi, r10
    rsi = v2942;

    // 0x141e4eadc: mov r10, r14
    r10 = v2794;

    // 0x141e4eadf: xor r10, r9
    r10 = v2993;

    // 0x141e4eae6: mov rcx, r10
    rcx = v3004;

    // 0x141e4eaed: mov r11, r10
    r11 = v3004;

    // 0x141e4eb25: mov r10, r14
    r10 = v2794;

    // 0x141e4eb28: xor r10, r9
    r10 = v3070;

    // 0x141e4eb2f: mov rcx, r10
    rcx = v3081;

    // 0x141e4eb36: mov r11, r10
    r11 = v3081;

    // 0x141e4eb71: mov r9, r14
    r9 = v2794;

    // 0x141e4eb74: xor r9, r8
    r9 = v3168;

    // 0x141e4eb7b: mov rcx, r9
    rcx = v3179;

    // 0x141e4eb82: mov r10, r9
    r10 = v3179;

    // 0x141e4eba3: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x141e4ebc0: mov r11, rcx
    r11 = v3260;

    // 0x141e4ebe0: mov r8, rdi
    r8 = v3285;

    // 0x141e4ec00: mov rdi, rax
    rdi = v3314;

    // 0x141e4ec27: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141e4ec2b: add rax, r11
    rax = v3362;

    // 0x141e4ec3d: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141e4ec49: shr rax, cl
    rax = t1;

    // 0x141e4ec84: mov r8, r14
    r8 = v2794;

    // 0x141e4ec87: xor r8, rax
    r8 = v3491;

    // 0x141e4ec8e: mov rcx, r8
    rcx = v3502;

    // 0x141e4ec95: mov rdi, r8
    rdi = v3502;

    // 0x141e4ecac: mov r10, r14
    r10 = v2794;

    // 0x141e4ecaf: xor r10, r9
    r10 = v3538;

    // 0x141e4ecb6: mov rcx, r10
    rcx = v3549;

    // 0x141e4ecbd: mov r8, r10
    r8 = v3549;

    // 0x141e4ecdf: mov r9, r14
    r9 = v2794;

    // 0x141e4ece2: xor r9, rax
    r9 = v3600;

    // 0x141e4ece9: mov rcx, r9
    rcx = v3611;

    // 0x141e4ecf0: mov r10, r9
    r10 = v3611;

    // 0x141e4ed39: sub rax, r11
    rax = v3696;

    // 0x141e4ed56: mov r9, r14
    r9 = v2794;

    // 0x141e4ed5d: xor r9, r8
    r9 = v3738;

    // 0x141e4ed64: mov rcx, r9
    rcx = v3760;

    // 0x141e4ed6b: mov r10, r9
    r10 = v3760;

    // 0x141e4ed96: mov rbx, r8
    rbx = v3831;

    // 0x141e4eda3: mov r9, r14
    r9 = v2794;

    // 0x141e4eda6: xor r9, r8
    r9 = v3835;

    // 0x141e4edad: mov rcx, r9
    rcx = v3846;

    // 0x141e4edb4: mov r10, r9
    r10 = v3846;

    // 0x141e4edd9: sub r10, r13
    r10 = v3906;

    // 0x141e4eded: mov r8, rcx
    r8 = v3933;

    // 0x141e4edfd: mov r11, rdx
    r11 = v2796;

    // 0x141e4ee07: mov rbx, r12
    rbx = v2673;

    // 0x141e4ee0a: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141e4ee1c: mov rsi, rcx
    rsi = v3966;

    // 0x141e4ee1f: mov r12, rcx
    r12 = v3966;

    // 0x141e4ee22: xor rsi, r9
    rsi = t2;

    // 0x141e4ee25: imul rsi, r9
    rsi = t3;

    // 0x141e4ee29: mov rcx, rsi
    rcx = v3981;

    // 0x141e4ee2c: shr rcx, 0x3c
    rcx = t4;

    // 0x141e4ee30: mov rdi, rsi
    rdi = v3981;

    // 0x141e4ee33: shr rdi, 0x20
    rdi = t5;

    // 0x141e4ee37: shr rdi, cl
    rdi = t6;

    // 0x141e4ee3a: xor rdi, rsi
    rdi = t7;

    // 0x141e4ee47: mov r14, r12
    r14 = v3972;

    // 0x141e4ee4a: xor r14, r10
    r14 = t8;

    // 0x141e4ee4d: imul r14, r10
    r14 = t9;

    // 0x141e4ee51: mov rcx, r14
    rcx = v4028;

    // 0x141e4ee54: shr rcx, 0x3c
    rcx = t10;

    // 0x141e4ee58: mov rsi, r14
    rsi = v4028;

    // 0x141e4ee5b: shr rsi, 0x20
    rsi = t11;

    // 0x141e4ee5f: shr rsi, cl
    rsi = t12;

    // 0x141e4ee62: imul rdi, r9
    rdi = t13;

    // 0x141e4ee66: xor rsi, r14
    rsi = t14;

    // 0x141e4ee69: imul rsi, r10
    rsi = t15;

    // 0x141e4ee6d: xor rdi, rsi
    rdi = t16;

    // 0x141e4ee7a: mov r10, r12
    r10 = v3972;

    // 0x141e4ee7d: xor r10, r9
    r10 = t17;

    // 0x141e4ee80: imul r10, r9
    r10 = t18;

    // 0x141e4ee84: mov rcx, r10
    rcx = v4090;

    // 0x141e4ee87: shr rcx, 0x3c
    rcx = t19;

    // 0x141e4ee8b: mov r14, r10
    r14 = v4090;

    // 0x141e4ee8e: shr r14, 0x20
    r14 = t20;

    // 0x141e4ee92: shr r14, cl
    r14 = t21;

    // 0x141e4ee9f: xor rcx, rdi
    rcx = t22;

    // 0x141e4eea2: xor r14, r10
    r14 = t23;

    // 0x141e4eea5: imul r14, r9
    r14 = t24;

    // 0x141e4eea9: xor r14, rsi
    r14 = t25;

    // 0x141e4eeb6: xor rdi, r14
    rdi = t26;

    // 0x141e4eebf: add r13, r8
    r13 = v3937;

    // 0x141e4eecc: sub r10, r13
    r10 = v4172;

    // 0x141e4eedf: or rdi, rcx
    rdi = t27;

    // 0x141e4eee2: sete dil
    rdi = t28;

    // 0x141e4eef0: mov r11, r12
    r11 = v3972;

    // 0x141e4eef3: xor r11, r9
    r11 = t29;

    // 0x141e4eef6: imul r11, r9
    r11 = t30;

    // 0x141e4eefa: mov rcx, r11
    rcx = v4230;

    // 0x141e4eefd: shr rcx, 0x3c
    rcx = t31;

    // 0x141e4ef01: mov r14, r11
    r14 = v4230;

    // 0x141e4ef04: shr r14, 0x20
    r14 = t32;

    // 0x141e4ef08: shr r14, cl
    r14 = t33;

    // 0x141e4ef0f: mov rcx, qword ptr [rbx + 8]
    rcx = v2048;

    // 0x141e4ef17: mov rcx, qword ptr [rbx + 0xe8]
    rcx = v2051;

    // 0x141e4ef26: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2865;

    // 0x141e4ef2a: mov r15, qword ptr [rbp - 8]
    r15 = v3117;

    // 0x141e4ef32: xor r14, r11
    r14 = t34;

    // 0x141e4ef35: imul r14, r9
    r14 = t35;

    // 0x141e4ef39: and dil, dl
    rdi = t36;

    // 0x141e4ef3c: xor r14, rsi
    r14 = t37;

    // 0x141e4ef51: sete dl
    rdx = t38;

    // 0x141e4ef5a: mov r11, rdx
    r11 = v4354;

    // 0x141e4ef6b: mov r9, r12
    r9 = v3972;

    // 0x141e4ef6e: xor r9, rdx
    r9 = t39;

    // 0x141e4ef71: imul r9, rdx
    r9 = t40;

    // 0x141e4ef75: mov rcx, r9
    rcx = v4385;

    // 0x141e4ef78: shr rcx, 0x3c
    rcx = t41;

    // 0x141e4ef7c: mov rdi, r9
    rdi = v4385;

    // 0x141e4ef7f: shr rdi, 0x20
    rdi = t42;

    // 0x141e4ef83: shr rdi, cl
    rdi = t43;

    // 0x141e4ef86: xor rdi, r9
    rdi = t44;

    // 0x141e4ef89: imul rdi, rdx
    rdi = t45;

    // 0x141e4ef8d: xor rdi, rsi
    rdi = t46;

    // 0x141e4ef90: add r8, rax
    r8 = v3725;

    // 0x141e4ef97: sub rdi, qword ptr [rbp - 0x28]
    rdi = v4425;

    // 0x141e4ef9b: mov rax, rdi
    rax = v4451;

    // 0x141e4ef9e: sub rax, r8
    rax = v4459;

    // 0x141e4efa1: sub rax, r10
    rax = v4461;

    // 0x141e4efae: mov rbx, r12
    rbx = v3972;

    // 0x141e4efb1: xor rbx, r14
    rbx = t47;

    // 0x141e4efb4: imul rbx, r14
    rbx = t48;

    // 0x141e4efb8: mov rcx, rbx
    rcx = v4488;

    // 0x141e4efbb: shr rcx, 0x3c
    rcx = t49;

    // 0x141e4efbf: mov rdx, rbx
    rdx = v4488;

    // 0x141e4efc2: shr rdx, 0x20
    rdx = t50;

    // 0x141e4efc6: shr rdx, cl
    rdx = t51;

    // 0x141e4efd3: add r8, rax
    r8 = t52;

    // 0x141e4efe2: add rax, r13
    rax = v4164;

    // 0x141e4efef: sub r9, rax
    r9 = v4552;

    // 0x141e4eff2: xor rdx, rbx
    rdx = t53;

    // 0x141e4eff5: imul rdx, r14
    rdx = t54;

    // 0x141e4f003: mov r14, r12
    r14 = v3972;

    // 0x141e4f006: xor r14, rbx
    r14 = t55;

    // 0x141e4f009: imul r14, rbx
    r14 = t56;

    // 0x141e4f00d: mov rcx, r14
    rcx = v4584;

    // 0x141e4f010: shr rcx, 0x3c
    rcx = t57;

    // 0x141e4f014: mov rax, r14
    rax = v4584;

    // 0x141e4f017: shr rax, 0x20
    rax = t58;

    // 0x141e4f01b: shr rax, cl
    rax = t59;

    // 0x141e4f01e: xor rax, r14
    rax = t60;

    // 0x141e4f021: imul rax, rbx
    rax = t61;

    // 0x141e4f025: xor rdx, rax
    rdx = t62;

    // 0x141e4f032: mov r15, r12
    r15 = v3972;

    // 0x141e4f035: xor r15, rbx
    r15 = t63;

    // 0x141e4f038: imul r15, rbx
    r15 = t64;

    // 0x141e4f03c: mov rcx, r15
    rcx = v4642;

    // 0x141e4f03f: shr rcx, 0x3c
    rcx = t65;

    // 0x141e4f043: mov r14, r15
    r14 = v4642;

    // 0x141e4f046: shr r14, 0x20
    r14 = t66;

    // 0x141e4f04a: shr r14, cl
    r14 = t67;

    // 0x141e4f057: xor rcx, rdx
    rcx = t68;

    // 0x141e4f05a: xor r14, r15
    r14 = t69;

    // 0x141e4f05d: imul r14, rbx
    r14 = t70;

    // 0x141e4f061: xor r14, rax
    r14 = t71;

    // 0x141e4f06e: xor rdx, r14
    rdx = t72;

    // 0x141e4f071: mov r11, qword ptr [rbp - 0x20]
    r11 = v2796;

    // 0x141e4f078: mov r11, qword ptr [rbp - 0x68]
    r11 = v2815;

    // 0x141e4f08a: or rdx, rcx
    rdx = t73;

    // 0x141e4f08d: sete bl
    rbx = t74;

    // 0x141e4f09a: mov r13, r12
    r13 = v3972;

    // 0x141e4f09d: mov rsi, r12
    rsi = v3972;

    // 0x141e4f0a0: xor r13, rdx
    r13 = t75;

    // 0x141e4f0a3: imul r13, rdx
    r13 = t76;

    // 0x141e4f0a7: mov rcx, r13
    rcx = v4759;

    // 0x141e4f0aa: shr rcx, 0x3c
    rcx = t77;

    // 0x141e4f0ae: mov r15, r13
    r15 = v4759;

    // 0x141e4f0b1: shr r15, 0x20
    r15 = t78;

    // 0x141e4f0b5: shr r15, cl
    r15 = t79;

    // 0x141e4f0b8: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3413;

    // 0x141e4f0bc: mov r14, qword ptr [rbp - 0x70]
    r14 = v3442;

    // 0x141e4f0cb: xor r15, r13
    r15 = t80;

    // 0x141e4f0ce: imul r15, rdx
    r15 = t81;

    // 0x141e4f0d2: xor r15, rax
    r15 = t82;

    // 0x141e4f0e4: sete dl
    rdx = t83;

    // 0x141e4f0f6: mov r15, rsi
    r15 = v4750;

    // 0x141e4f0f9: mov r12, rsi
    r12 = v4750;

    // 0x141e4f0fc: xor r15, rbx
    r15 = t84;

    // 0x141e4f0ff: imul r15, rbx
    r15 = t85;

    // 0x141e4f103: mov rcx, r15
    rcx = v4871;

    // 0x141e4f106: shr rcx, 0x3c
    rcx = t86;

    // 0x141e4f10a: mov r13, r15
    r13 = v4871;

    // 0x141e4f10d: shr r13, 0x20
    r13 = t87;

    // 0x141e4f111: shr r13, cl
    r13 = t88;

    // 0x141e4f114: xor r13, r15
    r13 = t89;

    // 0x141e4f117: imul r13, rbx
    r13 = t90;

    // 0x141e4f11b: xor r13, rax
    r13 = t91;

    // 0x141e4f11e: sub r13, qword ptr [rbp - 0x30]
    r13 = v4911;

    // 0x141e4f122: sub r13, r10
    r13 = v4918;

    // 0x141e4f125: sub r13, r8
    r13 = v4926;

    // 0x141e4f128: sub r13, r9
    r13 = v4934;

    // 0x141e4f135: add rax, r13
    rax = t92;

    // 0x141e4f138: mov r13, qword ptr [rbp - 0x88]
    r13 = v3364;

    // 0x141e4f13f: mov rcx, qword ptr [rbp - 8]
    rcx = v4432;

    // 0x141e4f143: add rcx, r13
    rcx = v4960;

    // 0x141e4f146: add rcx, qword ptr [rbp - 0x40]
    rcx = v4964;

    // 0x141e4f14a: add rcx, r9
    rcx = v4972;

    // 0x141e4f15e: add rsi, rax
    rsi = v4990;

    // 0x141e4f161: mov rax, qword ptr [rbp - 0x90]
    rax = v3400;

    // 0x141e4f168: mov rcx, rax
    rcx = v5010;

    // 0x141e4f16b: shr rcx, 0x2a
    rcx = t93;

    // 0x141e4f174: mov r8d, ecx
    r8 = t94;

    // 0x141e4f177: or r8d, ebx
    r8 = t95;

    // 0x141e4f17a: lea r10, [rax - 1]
    r10 = t96;

    // 0x141e4f188: and r10, r11
    r10 = t97;

    // 0x141e4f191: setne r15b
    r15 = t98;

    // 0x141e4f195: add r15d, ecx
    r15 = t99;

    // 0x141e4f198: mov r9, rax
    r9 = v5010;

    // 0x141e4f19b: and r9, r11
    r9 = t100;

    // 0x141e4f1a1: sbb r15d, r8d
    r15 = t101;

    // 0x141e4f1a4: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3343;

    // 0x141e4f1ab: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3457;

    // 0x141e4f1ba: add r15d, ebx
    r15 = t102;

    // 0x141e4f1bd: shl r15, 0x2a
    r15 = t103;

    // 0x141e4f1c1: mov r10, qword ptr [rbp - 0x48]
    r10 = v4270;

    // 0x141e4f1c5: sub r9, r10
    r9 = t104;

    // 0x141e4f1c8: add r9, r15
    r9 = t105;

    // 0x141e4f1cb: or rdx, qword ptr [rbp - 0x38]
    rdx = v4720;

    // 0x141e4f1d3: add r9, r10
    r9 = v5130;

    // 0x141e4f1d6: mov r15, qword ptr [rbp - 0x20]
    r15 = v2796;

    // 0x141e4f1e3: mov r8, r10
    r8 = v5130;

    // 0x141e4f1e6: shr r8, cl
    r8 = t106;

    // 0x141e4f1e9: mov r14, qword ptr [rbp - 0x50]
    r14 = v3964;

    // 0x141e4f1f4: mov rcx, r8
    rcx = v5188;

    // 0x141e4f1f7: sub rcx, rax
    rcx = t107;

    // 0x141e4f1fe: add rcx, rax
    rcx = v5010;

    // 0x141e4f205: mov ecx, r10d
    rcx = t108;

    // 0x141e4f20e: mov r10, rcx
    r10 = v5253;

    // 0x141e4f211: or r10, r9
    r10 = t109;

    // 0x141e4f214: neg r10
    r10 = t110;

    // 0x141e4f217: add r10, rcx
    r10 = t111;

    // 0x141e4f21a: add r10, 0x3ffffff
    r10 = t112;

    // 0x141e4f221: add rcx, r9
    rcx = t113;

    // 0x141e4f229: setb bl
    rbx = t114;

    // 0x141e4f22f: sbb ebx, 0
    rbx = t115;

    // 0x141e4f232: and r10, r11
    r10 = t116;

    // 0x141e4f235: shl rbx, 0x2a
    rbx = t117;

    // 0x141e4f239: mov rax, qword ptr [rbp - 0x58]
    rax = v4283;

    // 0x141e4f23d: sub r10, rax
    r10 = t118;

    // 0x141e4f240: add r10, rbx
    r10 = t119;

    // 0x141e4f247: add r10, rax
    r10 = v5346;

    // 0x141e4f251: mov rax, qword ptr [rbp - 0x80]
    rax = v2794;

    // 0x141e4f255: sub r8, rax
    r8 = v5188;

    // 0x141e4f25c: add r8, rax
    r8 = v5387;

    // 0x141e4f273: sub rax, r12
    rax = t120;

    // 0x141e4f280: add rcx, rax
    rcx = t121;

    // 0x141e4f287: add rcx, r12
    rcx = v4862;

    // 0x141e4f2c1: sub r8, qword ptr [rbp - 0x28]
    r8 = v5506;

    // 0x141e4f2c5: mov r10, qword ptr [rbp - 0x60]
    r10 = v4193;

    // 0x141e4f2cd: sub rdi, r8
    rdi = v4451;

    // 0x141e4f2da: add r9, rdi
    r9 = t122;

    // 0x141e4f2dd: mov r11, qword ptr [rbp - 0x10]
    r11 = v4354;

    // 0x141e4f2e5: or r11, r10
    r11 = v5516;

    // 0x141e4f2f9: add rdi, rcx
    rdi = v5555;

    // 0x141e4f303: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3236;

    // 0x141e4f30a: mov rax, r13
    rax = v4960;

    // 0x141e4f310: add rax, r8
    rax = v5590;

    // 0x141e4f313: mov rcx, rax
    rcx = v5598;

    // 0x141e4f323: add rax, r9
    rax = v5610;

    // 0x141e4f32d: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3877;

    // 0x141e4f334: or rdi, qword ptr [rbp - 0xb0]
    rdi = v3678;

    // 0x141e4f361: add rcx, rdi
    rcx = v5658;

    // 0x141e4f368: sub rdi, rcx
    rdi = v5654;

    // 0x141e4f36b: mov r8, rdi
    r8 = v5672;

    // 0x141e4f378: add rdi, r8
    rdi = v5682;

    // 0x141e4f37f: add rax, r10
    rax = v5586;

    // 0x141e4f382: add rax, rcx
    rax = v5696;

    // 0x141e4f385: add rax, rdi
    rax = v5704;

    // 0x141e4f398: mov r12, r14
    r12 = v5195;

    // 0x141e4f3a2: pop rbp
    rbp = v2057;

    // 0x14038d51d: mov rax, qword ptr [r12 + 0x198]
    rax = v5567;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v5618;

    // 0x14038d534: mov rsp, r12
    rsp = v5738;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t123;
    zmm0 = t124;
    zmm0 = t125;
    zmm0 = t126;
    zmm0 = t127;
    zmm0 = t128;
    zmm0 = t129;
    zmm0 = t130;
    zmm0 = t131;
    zmm0 = t132;

    // 0x14038d56b: mov r12, rsp
    r12 = v6560;

    // 0x141e4e9ff: mov rbp, rsp
    rbp = v6652;

    // 0x141e4ea19: mov rdx, qword ptr [r12 + 0x198]
    rdx = v6613;

    // 0x141e4ea81: mov rsi, r14
    rsi = v6676;

    // 0x141e4ea84: xor rsi, rdi
    rsi = v6766;

    // 0x141e4ea8b: mov rcx, rsi
    rcx = v6777;

    // 0x141e4ea92: mov r8, rsi
    r8 = v6777;

    // 0x141e4eaa9: mov r10, r14
    r10 = v6676;

    // 0x141e4eaac: xor r10, r9
    r10 = v6813;

    // 0x141e4eab3: mov rcx, r10
    rcx = v6824;

    // 0x141e4eaba: mov rsi, r10
    rsi = v6824;

    // 0x141e4eadc: mov r10, r14
    r10 = v6676;

    // 0x141e4eadf: xor r10, r9
    r10 = v6875;

    // 0x141e4eae6: mov rcx, r10
    rcx = v6886;

    // 0x141e4eaed: mov r11, r10
    r11 = v6886;

    // 0x141e4eb25: mov r10, r14
    r10 = v6676;

    // 0x141e4eb28: xor r10, r9
    r10 = v6952;

    // 0x141e4eb2f: mov rcx, r10
    rcx = v6963;

    // 0x141e4eb36: mov r11, r10
    r11 = v6963;

    // 0x141e4eb71: mov r9, r14
    r9 = v6676;

    // 0x141e4eb74: xor r9, r8
    r9 = v7050;

    // 0x141e4eb7b: mov rcx, r9
    rcx = v7061;

    // 0x141e4eb82: mov r10, r9
    r10 = v7061;

    // 0x141e4ebc0: mov r11, rcx
    r11 = v7142;

    // 0x141e4ebe0: mov r8, rdi
    r8 = v7167;

    // 0x141e4ec00: mov rdi, rax
    rdi = v7196;

    // 0x141e4ec27: mov rax, qword ptr [r12]
    rax = v6592;

    // 0x141e4ec2b: add rax, r11
    rax = v7244;

    // 0x141e4ec3d: mov rax, qword ptr [r12 + 0x30]
    rax = v5233;

    // 0x141e4ec49: shr rax, cl
    rax = t133;

    // 0x141e4ec84: mov r8, r14
    r8 = v6676;

    // 0x141e4ec87: xor r8, rax
    r8 = v7373;

    // 0x141e4ec8e: mov rcx, r8
    rcx = v7384;

    // 0x141e4ec95: mov rdi, r8
    rdi = v7384;

    // 0x141e4ecac: mov r10, r14
    r10 = v6676;

    // 0x141e4ecaf: xor r10, r9
    r10 = v7420;

    // 0x141e4ecb6: mov rcx, r10
    rcx = v7431;

    // 0x141e4ecbd: mov r8, r10
    r8 = v7431;

    // 0x141e4ecdf: mov r9, r14
    r9 = v6676;

    // 0x141e4ece2: xor r9, rax
    r9 = v7482;

    // 0x141e4ece9: mov rcx, r9
    rcx = v7493;

    // 0x141e4ecf0: mov r10, r9
    r10 = v7493;

    // 0x141e4ed39: sub rax, r11
    rax = v7578;

    // 0x141e4ed42: imul rax, r9
    rax = v7599;

    // 0x141e4ed56: mov r9, r14
    r9 = v6676;

    // 0x141e4ed5d: xor r9, r8
    r9 = v7620;

    // 0x141e4ed64: mov rcx, r9
    rcx = v7642;

    // 0x141e4ed6b: mov r10, r9
    r10 = v7642;

    // 0x141e4ed96: mov rbx, r8
    rbx = v7713;

    // 0x141e4eda3: mov r9, r14
    r9 = v6676;

    // 0x141e4eda6: xor r9, r8
    r9 = v7717;

    // 0x141e4edad: mov rcx, r9
    rcx = v7728;

    // 0x141e4edb4: mov r10, r9
    r10 = v7728;

    // 0x141e4edd5: lea r13, [r11 + rax]
    r13 = v7607;

    // 0x141e4eded: mov r8, rcx
    r8 = v7815;

    // 0x141e4edfd: mov r11, rdx
    r11 = v6678;

    // 0x141e4ee07: mov rbx, r12
    rbx = v6569;

    // 0x141e4ee0a: mov rcx, qword ptr [r12 + 0x170]
    rcx = v5451;

    // 0x141e4ee1c: mov rsi, rcx
    rsi = v7848;

    // 0x141e4ee1f: mov r12, rcx
    r12 = v7848;

    // 0x141e4ee22: xor rsi, r9
    rsi = t134;

    // 0x141e4ee25: imul rsi, r9
    rsi = t135;

    // 0x141e4ee29: mov rcx, rsi
    rcx = v7863;

    // 0x141e4ee2c: shr rcx, 0x3c
    rcx = t136;

    // 0x141e4ee30: mov rdi, rsi
    rdi = v7863;

    // 0x141e4ee33: shr rdi, 0x20
    rdi = t137;

    // 0x141e4ee37: shr rdi, cl
    rdi = t138;

    // 0x141e4ee3a: xor rdi, rsi
    rdi = t139;

    // 0x141e4ee47: mov r14, r12
    r14 = v7854;

    // 0x141e4ee4a: xor r14, r10
    r14 = t140;

    // 0x141e4ee4d: imul r14, r10
    r14 = t141;

    // 0x141e4ee51: mov rcx, r14
    rcx = v7910;

    // 0x141e4ee54: shr rcx, 0x3c
    rcx = t142;

    // 0x141e4ee58: mov rsi, r14
    rsi = v7910;

    // 0x141e4ee5b: shr rsi, 0x20
    rsi = t143;

    // 0x141e4ee5f: shr rsi, cl
    rsi = t144;

    // 0x141e4ee62: imul rdi, r9
    rdi = t145;

    // 0x141e4ee66: xor rsi, r14
    rsi = t146;

    // 0x141e4ee69: imul rsi, r10
    rsi = t147;

    // 0x141e4ee6d: xor rdi, rsi
    rdi = t148;

    // 0x141e4ee7a: mov r10, r12
    r10 = v7854;

    // 0x141e4ee7d: xor r10, r9
    r10 = t149;

    // 0x141e4ee80: imul r10, r9
    r10 = t150;

    // 0x141e4ee84: mov rcx, r10
    rcx = v7972;

    // 0x141e4ee87: shr rcx, 0x3c
    rcx = t151;

    // 0x141e4ee8b: mov r14, r10
    r14 = v7972;

    // 0x141e4ee8e: shr r14, 0x20
    r14 = t152;

    // 0x141e4ee92: shr r14, cl
    r14 = t153;

    // 0x141e4ee9f: xor rcx, rdi
    rcx = t154;

    // 0x141e4eea2: xor r14, r10
    r14 = t155;

    // 0x141e4eea5: imul r14, r9
    r14 = t156;

    // 0x141e4eea9: xor r14, rsi
    r14 = t157;

    // 0x141e4eeb6: xor rdi, r14
    rdi = t158;

    // 0x141e4eebf: add r13, r8
    r13 = v7795;

    // 0x141e4eedf: or rdi, rcx
    rdi = t159;

    // 0x141e4eee2: sete dil
    rdi = t160;

    // 0x141e4eef0: mov r11, r12
    r11 = v7854;

    // 0x141e4eef3: xor r11, r9
    r11 = t161;

    // 0x141e4eef6: imul r11, r9
    r11 = t162;

    // 0x141e4eefa: mov rcx, r11
    rcx = v8112;

    // 0x141e4eefd: shr rcx, 0x3c
    rcx = t163;

    // 0x141e4ef01: mov r14, r11
    r14 = v8112;

    // 0x141e4ef04: shr r14, 0x20
    r14 = t164;

    // 0x141e4ef08: shr r14, cl
    r14 = t165;

    // 0x141e4ef0f: mov rcx, qword ptr [rbx + 8]
    rcx = v5159;

    // 0x141e4ef17: mov rcx, qword ptr [rbx + 0xe8]
    rcx = v5368;

    // 0x141e4ef26: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6747;

    // 0x141e4ef2a: mov r15, qword ptr [rbp - 8]
    r15 = v6999;

    // 0x141e4ef32: xor r14, r11
    r14 = t166;

    // 0x141e4ef35: imul r14, r9
    r14 = t167;

    // 0x141e4ef39: and dil, dl
    rdi = t168;

    // 0x141e4ef3c: xor r14, rsi
    r14 = t169;

    // 0x141e4ef51: sete dl
    rdx = t170;

    // 0x141e4ef5a: mov r11, rdx
    r11 = v8236;

    // 0x141e4ef6b: mov r9, r12
    r9 = v7854;

    // 0x141e4ef6e: xor r9, rdx
    r9 = t171;

    // 0x141e4ef71: imul r9, rdx
    r9 = t172;

    // 0x141e4ef75: mov rcx, r9
    rcx = v8267;

    // 0x141e4ef78: shr rcx, 0x3c
    rcx = t173;

    // 0x141e4ef7c: mov rdi, r9
    rdi = v8267;

    // 0x141e4ef7f: shr rdi, 0x20
    rdi = t174;

    // 0x141e4ef83: shr rdi, cl
    rdi = t175;

    // 0x141e4ef86: xor rdi, r9
    rdi = t176;

    // 0x141e4ef89: imul rdi, rdx
    rdi = t177;

    // 0x141e4ef8d: xor rdi, rsi
    rdi = t178;

    // 0x141e4ef90: add r8, rax
    r8 = v7607;

    // 0x141e4ef97: sub rdi, qword ptr [rbp - 0x28]
    rdi = v8307;

    // 0x141e4ef9b: mov rax, rdi
    rax = v8333;

    // 0x141e4ef9e: sub rax, r8
    rax = t179;

    // 0x141e4efa1: sub rax, r10
    rax = v8343;

    // 0x141e4efae: mov rbx, r12
    rbx = v7854;

    // 0x141e4efb1: xor rbx, r14
    rbx = t180;

    // 0x141e4efb4: imul rbx, r14
    rbx = t181;

    // 0x141e4efb8: mov rcx, rbx
    rcx = v8370;

    // 0x141e4efbb: shr rcx, 0x3c
    rcx = t182;

    // 0x141e4efbf: mov rdx, rbx
    rdx = v8370;

    // 0x141e4efc2: shr rdx, 0x20
    rdx = t183;

    // 0x141e4efc6: shr rdx, cl
    rdx = t184;

    // 0x141e4efd3: add r8, rax
    r8 = t185;

    // 0x141e4efe2: add rax, r13
    rax = v8046;

    // 0x141e4eff2: xor rdx, rbx
    rdx = t186;

    // 0x141e4eff5: imul rdx, r14
    rdx = t187;

    // 0x141e4f003: mov r14, r12
    r14 = v7854;

    // 0x141e4f006: xor r14, rbx
    r14 = t188;

    // 0x141e4f009: imul r14, rbx
    r14 = t189;

    // 0x141e4f00d: mov rcx, r14
    rcx = v8466;

    // 0x141e4f010: shr rcx, 0x3c
    rcx = t190;

    // 0x141e4f014: mov rax, r14
    rax = v8466;

    // 0x141e4f017: shr rax, 0x20
    rax = t191;

    // 0x141e4f01b: shr rax, cl
    rax = t192;

    // 0x141e4f01e: xor rax, r14
    rax = t193;

    // 0x141e4f021: imul rax, rbx
    rax = t194;

    // 0x141e4f025: xor rdx, rax
    rdx = t195;

    // 0x141e4f032: mov r15, r12
    r15 = v7854;

    // 0x141e4f035: xor r15, rbx
    r15 = t196;

    // 0x141e4f038: imul r15, rbx
    r15 = t197;

    // 0x141e4f03c: mov rcx, r15
    rcx = v8524;

    // 0x141e4f03f: shr rcx, 0x3c
    rcx = t198;

    // 0x141e4f043: mov r14, r15
    r14 = v8524;

    // 0x141e4f046: shr r14, 0x20
    r14 = t199;

    // 0x141e4f04a: shr r14, cl
    r14 = t200;

    // 0x141e4f057: xor rcx, rdx
    rcx = t201;

    // 0x141e4f05a: xor r14, r15
    r14 = t202;

    // 0x141e4f05d: imul r14, rbx
    r14 = t203;

    // 0x141e4f061: xor r14, rax
    r14 = t204;

    // 0x141e4f06e: xor rdx, r14
    rdx = t205;

    // 0x141e4f071: mov r11, qword ptr [rbp - 0x20]
    r11 = v6678;

    // 0x141e4f078: mov r11, qword ptr [rbp - 0x68]
    r11 = v6697;

    // 0x141e4f08a: or rdx, rcx
    rdx = t206;

    // 0x141e4f08d: sete bl
    rbx = t207;

    // 0x141e4f09a: mov r13, r12
    r13 = v7854;

    // 0x141e4f09d: mov rsi, r12
    rsi = v7854;

    // 0x141e4f0a0: xor r13, rdx
    r13 = t208;

    // 0x141e4f0a3: imul r13, rdx
    r13 = t209;

    // 0x141e4f0a7: mov rcx, r13
    rcx = v8641;

    // 0x141e4f0aa: shr rcx, 0x3c
    rcx = t210;

    // 0x141e4f0ae: mov r15, r13
    r15 = v8641;

    // 0x141e4f0b1: shr r15, 0x20
    r15 = t211;

    // 0x141e4f0b5: shr r15, cl
    r15 = t212;

    // 0x141e4f0b8: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7295;

    // 0x141e4f0bc: mov r14, qword ptr [rbp - 0x70]
    r14 = v7324;

    // 0x141e4f0cb: xor r15, r13
    r15 = t213;

    // 0x141e4f0ce: imul r15, rdx
    r15 = t214;

    // 0x141e4f0d2: xor r15, rax
    r15 = t215;

    // 0x141e4f0e4: sete dl
    rdx = t216;

    // 0x141e4f0f6: mov r15, rsi
    r15 = v8632;

    // 0x141e4f0f9: mov r12, rsi
    r12 = v8632;

    // 0x141e4f0fc: xor r15, rbx
    r15 = t217;

    // 0x141e4f0ff: imul r15, rbx
    r15 = t218;

    // 0x141e4f103: mov rcx, r15
    rcx = v8753;

    // 0x141e4f106: shr rcx, 0x3c
    rcx = t219;

    // 0x141e4f10a: mov r13, r15
    r13 = v8753;

    // 0x141e4f10d: shr r13, 0x20
    r13 = t220;

    // 0x141e4f111: shr r13, cl
    r13 = t221;

    // 0x141e4f114: xor r13, r15
    r13 = t222;

    // 0x141e4f117: imul r13, rbx
    r13 = t223;

    // 0x141e4f11b: xor r13, rax
    r13 = t224;

    // 0x141e4f11e: sub r13, qword ptr [rbp - 0x30]
    r13 = t225;

    // 0x141e4f122: sub r13, r10
    r13 = v8800;

    // 0x141e4f125: sub r13, r8
    r13 = v8808;

    // 0x141e4f128: sub r13, r9
    r13 = v8816;

    // 0x141e4f135: add rax, r13
    rax = t226;

    // 0x141e4f138: mov r13, qword ptr [rbp - 0x88]
    r13 = v7246;

    // 0x141e4f13f: mov rcx, qword ptr [rbp - 8]
    rcx = v8314;

    // 0x141e4f146: add rcx, qword ptr [rbp - 0x40]
    rcx = v8846;

    // 0x141e4f14a: add rcx, r9
    rcx = v8854;

    // 0x141e4f15e: add rsi, rax
    rsi = v8872;

    // 0x141e4f161: mov rax, qword ptr [rbp - 0x90]
    rax = v7282;

    // 0x141e4f168: mov rcx, rax
    rcx = v8892;

    // 0x141e4f16b: shr rcx, 0x2a
    rcx = t227;

    // 0x141e4f174: mov r8d, ecx
    r8 = t228;

    // 0x141e4f177: or r8d, ebx
    r8 = t229;

    // 0x141e4f17a: lea r10, [rax - 1]
    r10 = t230;

    // 0x141e4f188: and r10, r11
    r10 = t231;

    // 0x141e4f191: setne r15b
    r15 = t232;

    // 0x141e4f195: add r15d, ecx
    r15 = t233;

    // 0x141e4f198: mov r9, rax
    r9 = v8892;

    // 0x141e4f19b: and r9, r11
    r9 = t234;

    // 0x141e4f1a1: sbb r15d, r8d
    r15 = t235;

    // 0x141e4f1a4: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7225;

    // 0x141e4f1ab: mov r8, qword ptr [rbp - 0xa0]
    r8 = v7339;

    // 0x141e4f1ba: add r15d, ebx
    r15 = t236;

    // 0x141e4f1bd: shl r15, 0x2a
    r15 = t237;

    // 0x141e4f1c1: mov r10, qword ptr [rbp - 0x48]
    r10 = v8152;

    // 0x141e4f1c5: sub r9, r10
    r9 = t238;

    // 0x141e4f1c8: add r9, r15
    r9 = t239;

    // 0x141e4f1cb: or rdx, qword ptr [rbp - 0x38]
    rdx = v8602;

    // 0x141e4f1d3: add r9, r10
    r9 = v9012;

    // 0x141e4f1d6: mov r15, qword ptr [rbp - 0x20]
    r15 = v6678;

    // 0x141e4f1e3: mov r8, r10
    r8 = v9012;

    // 0x141e4f1e6: shr r8, cl
    r8 = t240;

    // 0x141e4f1e9: mov r14, qword ptr [rbp - 0x50]
    r14 = v7846;

    // 0x141e4f1f4: mov rcx, r8
    rcx = v9070;

    // 0x141e4f1f7: sub rcx, rax
    rcx = t241;

    // 0x141e4f1fe: add rcx, rax
    rcx = v8892;

    // 0x141e4f205: mov ecx, r10d
    rcx = t242;

    // 0x141e4f20e: mov r10, rcx
    r10 = v9135;

    // 0x141e4f211: or r10, r9
    r10 = t243;

    // 0x141e4f214: neg r10
    r10 = t244;

    // 0x141e4f217: add r10, rcx
    r10 = t245;

    // 0x141e4f21a: add r10, 0x3ffffff
    r10 = t246;

    // 0x141e4f221: add rcx, r9
    rcx = t247;

    // 0x141e4f229: setb bl
    rbx = t248;

    // 0x141e4f22f: sbb ebx, 0
    rbx = t249;

    // 0x141e4f232: and r10, r11
    r10 = t250;

    // 0x141e4f235: shl rbx, 0x2a
    rbx = t251;

    // 0x141e4f239: mov rax, qword ptr [rbp - 0x58]
    rax = v8165;

    // 0x141e4f23d: sub r10, rax
    r10 = t252;

    // 0x141e4f240: add r10, rbx
    r10 = t253;

    // 0x141e4f247: add r10, rax
    r10 = v9228;

    // 0x141e4f251: mov rax, qword ptr [rbp - 0x80]
    rax = v6676;

    // 0x141e4f255: sub r8, rax
    r8 = v9070;

    // 0x141e4f25c: add r8, rax
    r8 = v9269;

    // 0x141e4f273: sub rax, r12
    rax = t254;

    // 0x141e4f280: add rcx, rax
    rcx = t255;

    // 0x141e4f287: add rcx, r12
    rcx = v8744;

    // 0x141e4f2c1: sub r8, qword ptr [rbp - 0x28]
    r8 = v9388;

    // 0x141e4f2c5: mov r10, qword ptr [rbp - 0x60]
    r10 = v8075;

    // 0x141e4f2cd: sub rdi, r8
    rdi = v8333;

    // 0x141e4f2da: add r9, rdi
    r9 = t256;

    // 0x141e4f2dd: mov r11, qword ptr [rbp - 0x10]
    r11 = v8236;

    // 0x141e4f2e5: or r11, r10
    r11 = v9398;

    // 0x141e4f2f9: add rdi, rcx
    rdi = v9437;

    // 0x141e4f303: mov r10, qword ptr [rbp - 0xb8]
    r10 = v7118;

    // 0x141e4f30a: mov rax, r13
    rax = v8842;

    // 0x141e4f310: add rax, r8
    rax = v9472;

    // 0x141e4f313: mov rcx, rax
    rcx = v9480;

    // 0x141e4f323: add rax, r9
    rax = v9492;

    // 0x141e4f32d: mov rdi, qword ptr [rbp - 0x98]
    rdi = v7759;

    // 0x141e4f334: or rdi, qword ptr [rbp - 0xb0]
    rdi = v7560;

    // 0x141e4f345: imul rax, rdi
    rax = v9528;

    // 0x141e4f353: imul rdi, rcx
    rdi = v9534;

    // 0x141e4f368: sub rdi, rcx
    rdi = v9536;

    // 0x141e4f36b: mov r8, rdi
    r8 = v9554;

    // 0x141e4f382: add rax, rcx
    rax = v9578;

    // 0x141e4f385: add rax, rdi
    rax = v9586;

    // 0x141e4f398: mov r12, r14
    r12 = v9077;

    // 0x141e4f3a2: pop rbp
    rbp = v5748;

    // 0x14044fe79: mov rsp, r12
    rsp = v9620;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9041;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9115;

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
    r9 = v9250;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9283;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9333;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14044fe89: ret
    rsp = 0x7fff001ff040;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t257;
    *(uint8_t*)0x7fff001fee4e = t258;
    *(uint8_t*)0x7fff001fee4d = t259;
    *(uint8_t*)0x7fff001fee4c = t260;
    *(uint8_t*)0x7fff001fee4b = t261;
    *(uint8_t*)0x7fff001fee4a = t262;
    *(uint8_t*)0x7fff001fee49 = t263;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t264;
    *(uint8_t*)0x7fff001fee76 = t265;
    *(uint8_t*)0x7fff001fee75 = t266;
    *(uint8_t*)0x7fff001fee74 = t267;
    *(uint8_t*)0x7fff001fee73 = t268;
    *(uint8_t*)0x7fff001fee72 = t269;
    *(uint8_t*)0x7fff001fee71 = t270;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t271;
    *(uint8_t*)0x7fff001fee96 = t272;
    *(uint8_t*)0x7fff001fee95 = t273;
    *(uint8_t*)0x7fff001fee94 = t274;
    *(uint8_t*)0x7fff001fee93 = t275;
    *(uint8_t*)0x7fff001fee92 = t276;
    *(uint8_t*)0x7fff001fee91 = t277;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t278;
    *(uint8_t*)0x7fff001feece = t279;
    *(uint8_t*)0x7fff001feecd = t280;
    *(uint8_t*)0x7fff001feecc = t281;
    *(uint8_t*)0x7fff001feecb = t282;
    *(uint8_t*)0x7fff001feeca = t283;
    *(uint8_t*)0x7fff001feec9 = t284;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t285;
    *(uint8_t*)0x7fff001fee26 = t286;
    *(uint8_t*)0x7fff001fee25 = t287;
    *(uint8_t*)0x7fff001fee24 = t288;
    *(uint8_t*)0x7fff001fee23 = t289;
    *(uint8_t*)0x7fff001fee22 = t290;
    *(uint8_t*)0x7fff001fee21 = t291;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t292;
    *(uint8_t*)0x7fff001fef2e = t293;
    *(uint8_t*)0x7fff001fef2d = t294;
    *(uint8_t*)0x7fff001fef2c = t295;
    *(uint8_t*)0x7fff001fef2b = t296;
    *(uint8_t*)0x7fff001fef2a = t297;
    *(uint8_t*)0x7fff001fef29 = t298;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t299;
    *(uint8_t*)0x7fff001fef3e = t300;
    *(uint8_t*)0x7fff001fef3d = t301;
    *(uint8_t*)0x7fff001fef3c = t302;
    *(uint8_t*)0x7fff001fef3b = t303;
    *(uint8_t*)0x7fff001fef3a = t304;
    *(uint8_t*)0x7fff001fef39 = t305;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t306;
    *(uint8_t*)0x7fff001fef46 = t307;
    *(uint8_t*)0x7fff001fef45 = t308;
    *(uint8_t*)0x7fff001fef44 = t309;
    *(uint8_t*)0x7fff001fef43 = t310;
    *(uint8_t*)0x7fff001fef42 = t311;
    *(uint8_t*)0x7fff001fef41 = t312;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t313;
    *(uint8_t*)0x7fff001fef66 = t314;
    *(uint8_t*)0x7fff001fef65 = t315;
    *(uint8_t*)0x7fff001fef64 = t316;
    *(uint8_t*)0x7fff001fef63 = t317;
    *(uint8_t*)0x7fff001fef62 = t318;
    *(uint8_t*)0x7fff001fef61 = t319;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t320;
    *(uint8_t*)0x7fff001fef96 = t321;
    *(uint8_t*)0x7fff001fef95 = t322;
    *(uint8_t*)0x7fff001fef94 = t323;
    *(uint8_t*)0x7fff001fef93 = t324;
    *(uint8_t*)0x7fff001fef92 = t325;
    *(uint8_t*)0x7fff001fef91 = t326;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t327;
    *(uint8_t*)0x7fff001fef9e = t328;
    *(uint8_t*)0x7fff001fef9d = t329;
    *(uint8_t*)0x7fff001fef9c = t330;
    *(uint8_t*)0x7fff001fef9b = t331;
    *(uint8_t*)0x7fff001fef9a = t332;
    *(uint8_t*)0x7fff001fef99 = t333;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t334;
    *(uint8_t*)0x7fff001fefb6 = t335;
    *(uint8_t*)0x7fff001fefb5 = t336;
    *(uint8_t*)0x7fff001fefb4 = t337;
    *(uint8_t*)0x7fff001fefb3 = t338;
    *(uint8_t*)0x7fff001fefb2 = t339;
    *(uint8_t*)0x7fff001fefb1 = t340;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14049b684: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140ef8f73: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140ef8f84: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141e4e9fe: push rbp
    *(uint8_t*)0x7fff001fee37 = t313;
    *(uint8_t*)0x7fff001fee36 = t314;
    *(uint8_t*)0x7fff001fee35 = t315;
    *(uint8_t*)0x7fff001fee34 = t316;
    *(uint8_t*)0x7fff001fee33 = t317;
    *(uint8_t*)0x7fff001fee32 = t318;
    *(uint8_t*)0x7fff001fee31 = t319;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141e4ea2e: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xb4eb7c391bd6f356;

    // 0x141e4ea73: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2865;

    // 0x141e4eb47: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v3117;

    // 0x141e4eba0: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd46af19a8eac850d;

    // 0x141e4ebab: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3236;

    // 0x141e4ec20: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xa3;
    *(uint8_t*)0x7fff001fed8e = 0xcb;
    *(uint8_t*)0x7fff001fed8d = 0x84;
    *(uint8_t*)0x7fff001fed8c = 0x23;
    *(uint8_t*)0x7fff001fed8b = 0xe4;
    *(uint8_t*)0x7fff001fed8a = 0x9f;
    *(uint8_t*)0x7fff001fed89 = 0x25;
    *(uint64_t*)0x7fff001fed88 = v3343;

    // 0x141e4ec2e: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3364;

    // 0x141e4ec42: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t341;
    *(uint8_t*)0x7fff001feda6 = t342;
    *(uint8_t*)0x7fff001feda5 = t343;
    *(uint8_t*)0x7fff001feda4 = t344;
    *(uint8_t*)0x7fff001feda3 = t345;
    *(uint8_t*)0x7fff001feda2 = t346;
    *(uint8_t*)0x7fff001feda1 = t347;
    *(uint64_t*)0x7fff001feda0 = v3400;

    // 0x141e4ec4c: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t348;
    *(uint8_t*)0x7fff001fedbe = t349;
    *(uint8_t*)0x7fff001fedbd = t350;
    *(uint8_t*)0x7fff001fedbc = t351;
    *(uint8_t*)0x7fff001fedbb = t352;
    *(uint8_t*)0x7fff001fedba = t353;
    *(uint8_t*)0x7fff001fedb9 = t354;
    *(uint64_t*)0x7fff001fedb8 = v3413;

    // 0x141e4ec50: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v2815;

    // 0x141e4ec58: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v3442;

    // 0x141e4ec60: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3457;

    // 0x141e4ec73: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xdc58bc991d463d8c;

    // 0x141e4ed24: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3678;

    // 0x141e4ed35: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3264;

    // 0x141e4ed59: mov qword ptr [rbp - 0x80], r14
    *(uint64_t*)0x7fff001fedb0 = v2794;

    // 0x141e4ed8f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x30454827840ba880;

    // 0x141e4edc4: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3877;

    // 0x141e4edfa: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xc75cc977af360ab8;

    // 0x141e4ee00: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2796;

    // 0x141e4eecf: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v4164;

    // 0x141e4eed7: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v4193;

    // 0x141e4ef0b: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v3964;

    // 0x141e4ef13: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t355;
    *(uint8_t*)0x7fff001fedee = t356;
    *(uint8_t*)0x7fff001feded = t357;
    *(uint8_t*)0x7fff001fedec = t358;
    *(uint8_t*)0x7fff001fedeb = t359;
    *(uint8_t*)0x7fff001fedea = t360;
    *(uint8_t*)0x7fff001fede9 = t361;
    *(uint64_t*)0x7fff001fede8 = v4270;

    // 0x141e4ef1e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t362;
    *(uint8_t*)0x7fff001fedde = t363;
    *(uint8_t*)0x7fff001feddd = t364;
    *(uint8_t*)0x7fff001feddc = t365;
    *(uint8_t*)0x7fff001feddb = t366;
    *(uint8_t*)0x7fff001fedda = t367;
    *(uint8_t*)0x7fff001fedd9 = t368;
    *(uint64_t*)0x7fff001fedd8 = v4283;

    // 0x141e4ef2e: mov qword ptr [r15 + rcx], rbx
    *(uint64_t*)0x7fff001fee18 = v4298;

    // 0x141e4ef49: cmp r14, rcx
    *(bytes<0>*)<sym> = t369;

    // 0x141e4ef5d: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4354;

    // 0x141e4ef93: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v4432;

    // 0x141e4efde: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4531;

    // 0x141e4f082: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v4720;

    // 0x141e4f0c4: mov qword ptr [r14 + r12], rcx
    *(uint8_t*)0x7fff001fee1f = t370;
    *(uint8_t*)0x7fff001fee1e = t371;
    *(uint8_t*)0x7fff001fee1d = t372;
    *(uint8_t*)0x7fff001fee1c = t373;
    *(uint8_t*)0x7fff001fee1b = t374;
    *(uint8_t*)0x7fff001fee1a = t375;
    *(uint8_t*)0x7fff001fee19 = t376;
    *(uint64_t*)0x7fff001fee18 = v4788;

    // 0x141e4f0e1: cmp r15, rcx
    *(bytes<0>*)<sym> = t377;

    // 0x141e4f174: mov r8d, ecx
    *(bytes<0>*)<sym> = t378;

    // 0x141e4f177: or r8d, ebx
    *(bytes<0>*)<sym> = t379;

    // 0x141e4f18e: cmp r10, r11
    *(bytes<0>*)<sym> = t380;

    // 0x141e4f195: add r15d, ecx
    *(bytes<0>*)<sym> = t381;

    // 0x141e4f19e: cmp r10, r9
    *(bytes<0>*)<sym> = t382;

    // 0x141e4f1a1: sbb r15d, r8d
    *(bytes<0>*)<sym> = t383;

    // 0x141e4f1b6: mov qword ptr [r8 + r10], rcx
    *(uint64_t*)0x7fff001fee18 = v5097;

    // 0x141e4f1ba: add r15d, ebx
    *(bytes<0>*)<sym> = t384;

    // 0x141e4f1ed: mov qword ptr [r14], rsi
    *(uint64_t*)0x7fff001fee40 = v5002;

    // 0x141e4f1f0: mov qword ptr [r14 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t385;
    *(uint8_t*)0x7fff001fee4e = t386;
    *(uint8_t*)0x7fff001fee4d = t387;
    *(uint8_t*)0x7fff001fee4c = t388;
    *(uint8_t*)0x7fff001fee4b = t389;
    *(uint8_t*)0x7fff001fee4a = t390;
    *(uint8_t*)0x7fff001fee49 = t391;
    *(uint64_t*)0x7fff001fee48 = v5159;

    // 0x141e4f201: mov qword ptr [r14 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t392;
    *(uint8_t*)0x7fff001fee76 = t393;
    *(uint8_t*)0x7fff001fee75 = t394;
    *(uint8_t*)0x7fff001fee74 = t395;
    *(uint8_t*)0x7fff001fee73 = t396;
    *(uint8_t*)0x7fff001fee72 = t397;
    *(uint8_t*)0x7fff001fee71 = t398;
    *(uint64_t*)0x7fff001fee70 = v5233;

    // 0x141e4f205: mov ecx, r10d
    *(bytes<0>*)<sym> = t399;

    // 0x141e4f226: cmp rcx, r9
    *(bytes<0>*)<sym> = t400;

    // 0x141e4f22c: cmp rcx, r10
    *(bytes<0>*)<sym> = t401;

    // 0x141e4f22f: sbb ebx, 0
    *(bytes<0>*)<sym> = t402;

    // 0x141e4f24a: mov qword ptr [r14 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t403;
    *(uint8_t*)0x7fff001fef2e = t404;
    *(uint8_t*)0x7fff001fef2d = t405;
    *(uint8_t*)0x7fff001fef2c = t406;
    *(uint8_t*)0x7fff001fef2b = t407;
    *(uint8_t*)0x7fff001fef2a = t408;
    *(uint8_t*)0x7fff001fef29 = t409;
    *(uint64_t*)0x7fff001fef28 = v5368;

    // 0x141e4f25f: mov qword ptr [r14 + 0xf0], r8
    *(uint64_t*)0x7fff001fef30 = v5401;

    // 0x141e4f28a: mov qword ptr [r14 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t410;
    *(uint8_t*)0x7fff001fefb6 = t411;
    *(uint8_t*)0x7fff001fefb5 = t412;
    *(uint8_t*)0x7fff001fefb4 = t413;
    *(uint8_t*)0x7fff001fefb3 = t414;
    *(uint8_t*)0x7fff001fefb2 = t415;
    *(uint8_t*)0x7fff001fefb1 = t416;
    *(uint64_t*)0x7fff001fefb0 = v5451;

    // 0x141e4f2fc: mov qword ptr [r14 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v5567;

    // 0x141e4f326: mov qword ptr [r14 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v5618;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v5752;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x380000000000000000;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t417;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feff7 = v2644;
    *(uint8_t*)0x7fff001feff6 = v2645;
    *(uint8_t*)0x7fff001feff5 = v2646;
    *(uint8_t*)0x7fff001feff4 = v2647;
    *(uint8_t*)0x7fff001feff3 = v2648;
    *(uint8_t*)0x7fff001feff2 = v2649;
    *(uint8_t*)0x7fff001feff1 = v2650;
    *(uint8_t*)0x7fff001feff0 = v2651;
    *(uint8_t*)0x7fff001fefef = v5460;
    *(uint8_t*)0x7fff001fefee = v5461;
    *(uint8_t*)0x7fff001fefed = v5462;
    *(uint8_t*)0x7fff001fefec = v5463;
    *(uint8_t*)0x7fff001fefeb = v5464;
    *(uint8_t*)0x7fff001fefea = v5465;
    *(uint8_t*)0x7fff001fefe9 = v5466;
    *(uint128_t*)0x7fff001fefe8 = v5838;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t418;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v2595;
    *(uint8_t*)0x7fff001fefd6 = v2596;
    *(uint8_t*)0x7fff001fefd5 = v2597;
    *(uint8_t*)0x7fff001fefd4 = v2598;
    *(uint8_t*)0x7fff001fefd3 = v2599;
    *(uint8_t*)0x7fff001fefd2 = v2600;
    *(uint8_t*)0x7fff001fefd1 = v2601;
    *(uint8_t*)0x7fff001fefd0 = v2602;
    *(uint8_t*)0x7fff001fefcf = v2584;
    *(uint8_t*)0x7fff001fefce = v2585;
    *(uint8_t*)0x7fff001fefcd = v2586;
    *(uint8_t*)0x7fff001fefcc = v2587;
    *(uint8_t*)0x7fff001fefcb = v2588;
    *(uint8_t*)0x7fff001fefca = v2589;
    *(uint8_t*)0x7fff001fefc9 = v2590;
    *(uint128_t*)0x7fff001fefc8 = v5899;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t419;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2535;
    *(uint8_t*)0x7fff001fefa6 = v2536;
    *(uint8_t*)0x7fff001fefa5 = v2537;
    *(uint8_t*)0x7fff001fefa4 = v2538;
    *(uint8_t*)0x7fff001fefa3 = v2539;
    *(uint8_t*)0x7fff001fefa2 = v2540;
    *(uint8_t*)0x7fff001fefa1 = v2541;
    *(uint8_t*)0x7fff001fef9f = v2524;
    *(uint8_t*)0x7fff001fef9e = v2525;
    *(uint8_t*)0x7fff001fef9d = v2526;
    *(uint8_t*)0x7fff001fef9c = v2527;
    *(uint8_t*)0x7fff001fef9b = v2528;
    *(uint8_t*)0x7fff001fef9a = v2529;
    *(uint8_t*)0x7fff001fef99 = v2530;
    *(uint128_t*)0x7fff001fef98 = v5990;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t420;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2494;
    *(uint8_t*)0x7fff001fef86 = v2495;
    *(uint8_t*)0x7fff001fef85 = v2496;
    *(uint8_t*)0x7fff001fef84 = v2497;
    *(uint8_t*)0x7fff001fef83 = v2498;
    *(uint8_t*)0x7fff001fef82 = v2499;
    *(uint8_t*)0x7fff001fef81 = v2500;
    *(uint8_t*)0x7fff001fef7f = v2483;
    *(uint8_t*)0x7fff001fef7e = v2484;
    *(uint8_t*)0x7fff001fef7d = v2485;
    *(uint8_t*)0x7fff001fef7c = v2486;
    *(uint8_t*)0x7fff001fef7b = v2487;
    *(uint8_t*)0x7fff001fef7a = v2488;
    *(uint8_t*)0x7fff001fef79 = v2489;
    *(uint128_t*)0x7fff001fef78 = v6051;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t421;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v2472;
    *(uint8_t*)0x7fff001fef76 = v2473;
    *(uint8_t*)0x7fff001fef75 = v2474;
    *(uint8_t*)0x7fff001fef74 = v2475;
    *(uint8_t*)0x7fff001fef73 = v2476;
    *(uint8_t*)0x7fff001fef72 = v2477;
    *(uint8_t*)0x7fff001fef71 = v2478;
    *(uint8_t*)0x7fff001fef6f = v5410;
    *(uint8_t*)0x7fff001fef6e = v5411;
    *(uint8_t*)0x7fff001fef6d = v5412;
    *(uint8_t*)0x7fff001fef6c = v5413;
    *(uint8_t*)0x7fff001fef6b = v5414;
    *(uint8_t*)0x7fff001fef6a = v5415;
    *(uint8_t*)0x7fff001fef69 = v5416;
    *(uint128_t*)0x7fff001fef68 = v6082;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t422;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef67 = v5377;
    *(uint8_t*)0x7fff001fef66 = v5378;
    *(uint8_t*)0x7fff001fef65 = v5379;
    *(uint8_t*)0x7fff001fef64 = v5380;
    *(uint8_t*)0x7fff001fef63 = v5381;
    *(uint8_t*)0x7fff001fef62 = v5382;
    *(uint8_t*)0x7fff001fef61 = v5383;
    *(uint8_t*)0x7fff001fef5f = v2431;
    *(uint8_t*)0x7fff001fef5e = v2432;
    *(uint8_t*)0x7fff001fef5d = v2433;
    *(uint8_t*)0x7fff001fef5c = v2434;
    *(uint8_t*)0x7fff001fef5b = v2435;
    *(uint8_t*)0x7fff001fef5a = v2436;
    *(uint8_t*)0x7fff001fef59 = v2437;
    *(uint128_t*)0x7fff001fef58 = v6113;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x3d;
    *(uint128_t*)0x7fff001fef38 = 0x140003dc3;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x7f;
    *(uint8_t*)0x7fff001fef24 = 0xff;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x1f;
    *(uint8_t*)0x7fff001fef21 = 0xf0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001fef08 = 0x2;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t423;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v2233;
    *(uint8_t*)0x7fff001fef06 = v2234;
    *(uint8_t*)0x7fff001fef05 = v2235;
    *(uint8_t*)0x7fff001fef04 = v2236;
    *(uint8_t*)0x7fff001fef03 = v2237;
    *(uint8_t*)0x7fff001fef02 = v2238;
    *(uint8_t*)0x7fff001fef01 = v2239;
    *(uint8_t*)0x7fff001feeff = v2214;
    *(uint8_t*)0x7fff001feefe = v2215;
    *(uint8_t*)0x7fff001feefd = v2216;
    *(uint8_t*)0x7fff001feefc = v2217;
    *(uint8_t*)0x7fff001feefb = v2218;
    *(uint8_t*)0x7fff001feefa = v2219;
    *(uint8_t*)0x7fff001feef9 = v2220;
    *(uint128_t*)0x7fff001feef8 = v6294;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t424;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v2184;
    *(uint8_t*)0x7fff001feed6 = v2185;
    *(uint8_t*)0x7fff001feed5 = v2186;
    *(uint8_t*)0x7fff001feed4 = v2187;
    *(uint8_t*)0x7fff001feed3 = v2188;
    *(uint8_t*)0x7fff001feed2 = v2189;
    *(uint8_t*)0x7fff001feed1 = v2190;
    *(uint8_t*)0x7fff001feecf = v2165;
    *(uint8_t*)0x7fff001feece = v2166;
    *(uint8_t*)0x7fff001feecd = v2167;
    *(uint8_t*)0x7fff001feecc = v2168;
    *(uint8_t*)0x7fff001feecb = v2169;
    *(uint8_t*)0x7fff001feeca = v2170;
    *(uint8_t*)0x7fff001feec9 = v2171;
    *(uint128_t*)0x7fff001feec8 = v6385;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x60;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x4;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x6000000004000000000000000000;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t425;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feeb7 = v2143;
    *(uint8_t*)0x7fff001feeb6 = v2144;
    *(uint8_t*)0x7fff001feeb5 = v2145;
    *(uint8_t*)0x7fff001feeb4 = v2146;
    *(uint8_t*)0x7fff001feeb3 = v2147;
    *(uint8_t*)0x7fff001feeb2 = v2148;
    *(uint8_t*)0x7fff001feeb1 = v2149;
    *(uint8_t*)0x7fff001feeb0 = v2150;
    *(uint8_t*)0x7fff001feeaf = v5242;
    *(uint8_t*)0x7fff001feeae = v5243;
    *(uint8_t*)0x7fff001feead = v5244;
    *(uint8_t*)0x7fff001feeac = v5245;
    *(uint8_t*)0x7fff001feeab = v5246;
    *(uint8_t*)0x7fff001feeaa = v5247;
    *(uint8_t*)0x7fff001feea9 = v5248;
    *(uint128_t*)0x7fff001feea8 = v6446;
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
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t426;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee87 = v5209;
    *(uint8_t*)0x7fff001fee86 = v5210;
    *(uint8_t*)0x7fff001fee85 = v5211;
    *(uint8_t*)0x7fff001fee84 = v5212;
    *(uint8_t*)0x7fff001fee83 = v5213;
    *(uint8_t*)0x7fff001fee82 = v5214;
    *(uint8_t*)0x7fff001fee81 = v5215;
    *(uint8_t*)0x7fff001fee7f = v5198;
    *(uint8_t*)0x7fff001fee7e = v5199;
    *(uint8_t*)0x7fff001fee7d = v5200;
    *(uint8_t*)0x7fff001fee7c = v5201;
    *(uint8_t*)0x7fff001fee7b = v5202;
    *(uint8_t*)0x7fff001fee7a = v5203;
    *(uint8_t*)0x7fff001fee79 = v5204;
    *(uint128_t*)0x7fff001fee78 = v6537;

    // 0x1414f9328: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee78 = v6592;

    // 0x1414f9339: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001ff010 = v6613;

    // 0x141e4e9fe: push rbp
    *(uint8_t*)0x7fff001fee67 = t427;
    *(uint8_t*)0x7fff001fee66 = t428;
    *(uint8_t*)0x7fff001fee65 = t429;
    *(uint8_t*)0x7fff001fee64 = t430;
    *(uint8_t*)0x7fff001fee63 = t431;
    *(uint8_t*)0x7fff001fee62 = t432;
    *(uint8_t*)0x7fff001fee61 = t433;
    *(uint64_t*)0x7fff001fee60 = v5748;

    // 0x141e4ea2e: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xe55eb897505081ee;

    // 0x141e4ea73: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee50 = v6747;

    // 0x141e4eb47: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee58 = v6999;

    // 0x141e4eba0: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd46af19a8eac850d;

    // 0x141e4ebab: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v7118;

    // 0x141e4ec20: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fedbf = 0x93;
    *(uint8_t*)0x7fff001fedbe = 0x38;
    *(uint8_t*)0x7fff001fedbd = 0x48;
    *(uint8_t*)0x7fff001fedbc = 0x85;
    *(uint8_t*)0x7fff001fedbb = 0x88;
    *(uint8_t*)0x7fff001fedba = 0x18;
    *(uint8_t*)0x7fff001fedb9 = 0xba;
    *(uint64_t*)0x7fff001fedb8 = v7225;

    // 0x141e4ec2e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001feddf = 0x26;
    *(uint8_t*)0x7fff001fedde = 0x3;
    *(uint8_t*)0x7fff001feddd = 0x63;
    *(uint8_t*)0x7fff001feddc = 0x75;
    *(uint8_t*)0x7fff001feddb = 0xa5;
    *(uint8_t*)0x7fff001fedda = 0x58;
    *(uint8_t*)0x7fff001fedd9 = 0x5f;
    *(uint64_t*)0x7fff001fedd8 = v7246;

    // 0x141e4ec42: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001fedd7 = t434;
    *(uint8_t*)0x7fff001fedd6 = t435;
    *(uint8_t*)0x7fff001fedd5 = t436;
    *(uint8_t*)0x7fff001fedd4 = t437;
    *(uint8_t*)0x7fff001fedd3 = t438;
    *(uint8_t*)0x7fff001fedd2 = t439;
    *(uint8_t*)0x7fff001fedd1 = t440;
    *(uint64_t*)0x7fff001fedd0 = v7282;

    // 0x141e4ec4c: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedef = t441;
    *(uint8_t*)0x7fff001fedee = t442;
    *(uint8_t*)0x7fff001feded = t443;
    *(uint8_t*)0x7fff001fedec = t444;
    *(uint8_t*)0x7fff001fedeb = t445;
    *(uint8_t*)0x7fff001fedea = t446;
    *(uint8_t*)0x7fff001fede9 = t447;
    *(uint64_t*)0x7fff001fede8 = v7295;

    // 0x141e4ec50: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6697;

    // 0x141e4ec58: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7324;

    // 0x141e4ec60: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7339;

    // 0x141e4ec73: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xccbf8f751bfcc24;

    // 0x141e4ed24: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7560;

    // 0x141e4ed35: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = v7146;

    // 0x141e4ed59: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6676;

    // 0x141e4ed8f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x30454827840ba880;

    // 0x141e4edc4: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7759;

    // 0x141e4edfa: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf7d005d5e3af9950;

    // 0x141e4ee00: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee47 = 0x7f;
    *(uint8_t*)0x7fff001fee46 = 0xd6;
    *(uint8_t*)0x7fff001fee45 = 0xdb;
    *(uint8_t*)0x7fff001fee44 = 0xcc;
    *(uint8_t*)0x7fff001fee43 = 0xdb;
    *(uint8_t*)0x7fff001fee42 = 0x2a;
    *(uint8_t*)0x7fff001fee41 = 0xd3;
    *(uint64_t*)0x7fff001fee40 = v6678;

    // 0x141e4eecf: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee37 = 0xbf;
    *(uint8_t*)0x7fff001fee36 = 0x44;
    *(uint8_t*)0x7fff001fee35 = 0x9d;
    *(uint8_t*)0x7fff001fee34 = 0x46;
    *(uint8_t*)0x7fff001fee33 = 0x70;
    *(uint8_t*)0x7fff001fee32 = 0xa9;
    *(uint8_t*)0x7fff001fee31 = 0xff;
    *(uint64_t*)0x7fff001fee30 = v8046;

    // 0x141e4eed7: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8075;

    // 0x141e4ef0b: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xee;
    *(uint64_t*)0x7fff001fee10 = v7846;

    // 0x141e4ef13: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fee1f = t448;
    *(uint8_t*)0x7fff001fee1e = t449;
    *(uint8_t*)0x7fff001fee1d = t450;
    *(uint8_t*)0x7fff001fee1c = t451;
    *(uint8_t*)0x7fff001fee1b = t452;
    *(uint8_t*)0x7fff001fee1a = t453;
    *(uint8_t*)0x7fff001fee19 = t454;
    *(uint64_t*)0x7fff001fee18 = v8152;

    // 0x141e4ef1e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001fee0f = t455;
    *(uint8_t*)0x7fff001fee0e = t456;
    *(uint8_t*)0x7fff001fee0d = t457;
    *(uint8_t*)0x7fff001fee0c = t458;
    *(uint8_t*)0x7fff001fee0b = t459;
    *(uint8_t*)0x7fff001fee0a = t460;
    *(uint8_t*)0x7fff001fee09 = t461;
    *(uint64_t*)0x7fff001fee08 = v8165;

    // 0x141e4ef2e: mov qword ptr [r15 + rcx], rbx
    *(uint64_t*)0x7fff001fee48 = v8180;

    // 0x141e4ef49: cmp r14, rcx
    *(bytes<0>*)<sym> = t462;

    // 0x141e4ef5d: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v8236;

    // 0x141e4ef93: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee5f = 0xbf;
    *(uint8_t*)0x7fff001fee5e = 0x44;
    *(uint8_t*)0x7fff001fee5d = 0x9d;
    *(uint8_t*)0x7fff001fee5c = 0x46;
    *(uint8_t*)0x7fff001fee5b = 0x70;
    *(uint8_t*)0x7fff001fee5a = 0xa9;
    *(uint8_t*)0x7fff001fee59 = 0xff;
    *(uint64_t*)0x7fff001fee58 = v8314;

    // 0x141e4efde: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8413;

    // 0x141e4f082: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8602;

    // 0x141e4f0c4: mov qword ptr [r14 + r12], rcx
    *(uint8_t*)0x7fff001fee4f = t463;
    *(uint8_t*)0x7fff001fee4e = t464;
    *(uint8_t*)0x7fff001fee4d = t465;
    *(uint8_t*)0x7fff001fee4c = t466;
    *(uint8_t*)0x7fff001fee4b = t467;
    *(uint8_t*)0x7fff001fee4a = t468;
    *(uint8_t*)0x7fff001fee49 = t469;
    *(uint64_t*)0x7fff001fee48 = v8670;

    // 0x141e4f0e1: cmp r15, rcx
    *(bytes<0>*)<sym> = t470;

    // 0x141e4f174: mov r8d, ecx
    *(bytes<0>*)<sym> = t471;

    // 0x141e4f177: or r8d, ebx
    *(bytes<0>*)<sym> = t472;

    // 0x141e4f18e: cmp r10, r11
    *(bytes<0>*)<sym> = t473;

    // 0x141e4f195: add r15d, ecx
    *(bytes<0>*)<sym> = t474;

    // 0x141e4f19e: cmp r10, r9
    *(bytes<0>*)<sym> = t475;

    // 0x141e4f1a1: sbb r15d, r8d
    *(bytes<0>*)<sym> = t476;

    // 0x141e4f1b6: mov qword ptr [r8 + r10], rcx
    *(uint8_t*)0x7fff001fee4f = 0x93;
    *(uint8_t*)0x7fff001fee4e = 0x38;
    *(uint8_t*)0x7fff001fee4d = 0x48;
    *(uint8_t*)0x7fff001fee4c = 0x85;
    *(uint8_t*)0x7fff001fee4b = 0x88;
    *(uint8_t*)0x7fff001fee4a = 0x18;
    *(uint8_t*)0x7fff001fee49 = 0xba;
    *(uint64_t*)0x7fff001fee48 = v8979;

    // 0x141e4f1ba: add r15d, ebx
    *(bytes<0>*)<sym> = t477;

    // 0x141e4f1ed: mov qword ptr [r14], rsi
    *(uint8_t*)0x7fff001fee7f = 0xb7;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x98;
    *(uint8_t*)0x7fff001fee7c = 0x55;
    *(uint8_t*)0x7fff001fee7b = 0x35;
    *(uint8_t*)0x7fff001fee7a = 0xd4;
    *(uint8_t*)0x7fff001fee79 = 0x86;
    *(uint64_t*)0x7fff001fee78 = v8884;

    // 0x141e4f1f0: mov qword ptr [r14 + 8], r9
    *(uint8_t*)0x7fff001fee87 = t478;
    *(uint8_t*)0x7fff001fee86 = t479;
    *(uint8_t*)0x7fff001fee85 = t480;
    *(uint8_t*)0x7fff001fee84 = t481;
    *(uint8_t*)0x7fff001fee83 = t482;
    *(uint8_t*)0x7fff001fee82 = t483;
    *(uint8_t*)0x7fff001fee81 = t484;
    *(uint64_t*)0x7fff001fee80 = v9041;

    // 0x141e4f201: mov qword ptr [r14 + 0x30], rcx
    *(uint8_t*)0x7fff001feeaf = t485;
    *(uint8_t*)0x7fff001feeae = t486;
    *(uint8_t*)0x7fff001feead = t487;
    *(uint8_t*)0x7fff001feeac = t488;
    *(uint8_t*)0x7fff001feeab = t489;
    *(uint8_t*)0x7fff001feeaa = t490;
    *(uint8_t*)0x7fff001feea9 = t491;
    *(uint64_t*)0x7fff001feea8 = v9115;

    // 0x141e4f205: mov ecx, r10d
    *(bytes<0>*)<sym> = t492;

    // 0x141e4f226: cmp rcx, r9
    *(bytes<0>*)<sym> = t493;

    // 0x141e4f22c: cmp rcx, r10
    *(bytes<0>*)<sym> = t494;

    // 0x141e4f22f: sbb ebx, 0
    *(bytes<0>*)<sym> = t495;

    // 0x141e4f24a: mov qword ptr [r14 + 0xe8], r10
    *(uint8_t*)0x7fff001fef67 = t496;
    *(uint8_t*)0x7fff001fef66 = t497;
    *(uint8_t*)0x7fff001fef65 = t498;
    *(uint8_t*)0x7fff001fef64 = t499;
    *(uint8_t*)0x7fff001fef63 = t500;
    *(uint8_t*)0x7fff001fef62 = t501;
    *(uint8_t*)0x7fff001fef61 = t502;
    *(uint64_t*)0x7fff001fef60 = v9250;

    // 0x141e4f25f: mov qword ptr [r14 + 0xf0], r8
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9283;

    // 0x141e4f28a: mov qword ptr [r14 + 0x170], rcx
    *(uint8_t*)0x7fff001fefef = t503;
    *(uint8_t*)0x7fff001fefee = t504;
    *(uint8_t*)0x7fff001fefed = t505;
    *(uint8_t*)0x7fff001fefec = t506;
    *(uint8_t*)0x7fff001fefeb = t507;
    *(uint8_t*)0x7fff001fefea = t508;
    *(uint8_t*)0x7fff001fefe9 = t509;
    *(uint64_t*)0x7fff001fefe8 = v9333;

    // 0x141e4f2fc: mov qword ptr [r14 + 0x198], rdi
    *(uint8_t*)0x7fff001ff017 = 0xcf;
    *(uint8_t*)0x7fff001ff016 = 0x8b;
    *(uint8_t*)0x7fff001ff015 = 0x3b;
    *(uint8_t*)0x7fff001ff014 = 0xa2;
    *(uint8_t*)0x7fff001ff013 = 0x1c;
    *(uint8_t*)0x7fff001ff012 = 0x77;
    *(uint8_t*)0x7fff001ff011 = 0x8b;
    *(uint64_t*)0x7fff001ff010 = v9449;

    // 0x141e4f326: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x1;
    *(uint8_t*)0x7fff001ff01b = 0x40;
    *(uint8_t*)0x7fff001ff01a = 0x40;
    *(uint8_t*)0x7fff001ff019 = 0x87;
    *(uint64_t*)0x7fff001ff018 = v9500;

    // 0x14044fe7c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x40;
    *(uint8_t*)0x7fff001fee72 = 0x44;
    *(uint8_t*)0x7fff001fee71 = 0xfe;
    *(uint64_t*)0x7fff001fee70 = 0x14044fe81;
```
