# Devirtualized pseudocode — chain bdll_1803983b3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803983b3` |
| seed | `0xa31b2e6eb8368f95` |
| insns_emulated | `2124` |
| expected_insns | `2063` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18040a71f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1849 |
| raw mem_writes | 2311 |
| stmts after lifting | 4160 |
| constant-only writes before fold | 2735 |
| constant-only writes after fold  | 2735 |
| byte-stores coalesced | 242 |
| stmts killed by DCE | 1974 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff100
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v4055 ^ v4053)
    t2 = (v4057 * v4053)
    t3 = (v4068 >> 0x3c)
    t4 = (v4077 >> 0x20)
    t5 = (v4079 >> (zext<64>(extract<7:0>(v4070)) & 0x3f))
    t6 = (v4086 ^ v4064)
    t7 = (v4104 * v4053)
    t8 = (v4117 ^ v4115)
    t9 = (v4119 * v4115)
   t10 = (v4130 >> 0x3c)
   t11 = (v4139 >> 0x20)
   t12 = (v4141 >> (zext<64>(extract<7:0>(v4132)) & 0x3f))
   t13 = (v4148 ^ v4126)
   t14 = (v4155 * v4115)
   t15 = (v4111 ^ v4162)
   t16 = (v4220 ^ v4218)
   t17 = (v4222 * v4218)
   t18 = (v4233 >> 0x3c)
   t19 = (v4242 >> 0x20)
   t20 = (v4244 >> (zext<64>(extract<7:0>(v4235)) & 0x3f))
   t21 = (v4251 ^ v4229)
   t22 = (v4258 * v4218)
   t23 = (v4265 ^ v4162)
   t24 = concat(extract<63:8>(v4269), ((v4284 == 1) ? 0x1 : 0x0))
   t25 = (v4294 ^ v4292)
   t26 = (v4296 * v4292)
   t27 = (v4307 >> 0x3c)
   t28 = (v4316 >> 0x20)
   t29 = (v4318 >> (zext<64>(extract<7:0>(v4309)) & 0x3f))
   t30 = (v4325 ^ v4303)
   t31 = (v4332 * v4292)
   t32 = (v4339 ^ v4162)
   t33 = concat(0xb4dbeee72b7129, ((v4358 == 1) ? 0x1 : 0x0))
   t34 = (v4379 ^ v4377)
   t35 = (v4381 * v4377)
   t36 = (v4392 >> 0x3c)
   t37 = (v4401 >> 0x20)
   t38 = (v4403 >> (zext<64>(extract<7:0>(v4394)) & 0x3f))
   t39 = (v4410 ^ v4388)
   t40 = (v4417 * v4377)
   t41 = (v4424 ^ v4162)
   t42 = (v4451 + v4443)
   t43 = zext<?>(v4490)
   t44 = concat(0xb8ead53b9ab8a3, ((v4212 == 1) ? 0x1 : 0x0))
   t45 = concat(extract<63:8>(v4491), (((v4284 == 1) ? 0x1 : 0x0) & ((v4212 == 1) ? 0x1 : 0x0)))
   t46 = concat(extract<63:8>(v4491), ((((v4284 == 1) ? 0x1 : 0x0) & ((v4212 == 1) ? 0x1 : 0x0)) & ((v4358 == 1) ? 0x1 : 0x0)))
   t47 = zext<?>(v4510)
   t48 = (v4612 - v4614)
   t49 = (v4624 + v4614)
   t50 = (v4649 - v4647)
   t51 = (v4659 + v4647)
   t52 = concat(0xb4dbeee72b7129, (((v4358 == 1) ? 0x1 : 0x0) & ((v4284 == 1) ? 0x1 : 0x0)))
   t53 = concat(0xb4dbeee72b7129, ((((v4358 == 1) ? 0x1 : 0x0) & ((v4284 == 1) ? 0x1 : 0x0)) & ((v4212 == 1) ? 0x1 : 0x0)))
   t54 = zext<?>(v4889)
   t55 = zext<?>(v4892)
   t56 = zext<?>(v5568)
   t57 = zext<?>(v5629)
   t58 = zext<?>(v5690)
   t59 = zext<?>(v5721)
   t60 = zext<?>(v5842)
   t61 = (v7812 & v7808)
   t62 = (v7821 >> 0x2a)
   t63 = (0x8 + v7810)
   t64 = (v7830 & v7808)
   t65 = zext<?>(v7849)
   t66 = zext<?>(v7852)
   t67 = (v7853 << 0x2a)
   t68 = (v7861 | v7834)
   t69 = (v7877 - v7868)
   t70 = (0xc + v7832)
   t71 = (v7912 & v7808)
   t72 = zext<?>(v7931)
   t73 = (v7932 << 0x2a)
   t74 = (v7940 | v7916)
   t75 = (v7954 - v7947)
   t76 = (v8212 - v7914)
   t77 = (v9860 ^ v9856)
   t78 = (v9862 * v9856)
   t79 = (v9873 >> 0x3c)
   t80 = (v9882 >> 0x20)
   t81 = (v9884 >> (zext<64>(extract<7:0>(v9875)) & 0x3f))
   t82 = (v9891 ^ v9869)
   t83 = (v9906 * v9856)
   t84 = (v9919 ^ v9917)
   t85 = (v9921 * v9917)
   t86 = (v9932 >> 0x3c)
   t87 = (v9941 >> 0x20)
   t88 = (v9943 >> (zext<64>(extract<7:0>(v9934)) & 0x3f))
   t89 = (v9950 ^ v9928)
   t90 = (v9957 * v9917)
   t91 = (v9964 ^ v9913)
   t92 = (v9975 ^ v9968)
   t93 = (v9986 ^ v9984)
   t94 = (v9988 * v9984)
   t95 = (v9999 >> 0x3c)
   t96 = (v10008 >> 0x20)
   t97 = (v10010 >> (zext<64>(extract<7:0>(v10001)) & 0x3f))
   t98 = (v10017 ^ v9995)
   t99 = (v10024 * v9984)
  t100 = (v10031 ^ v9913)
  t101 = (v10044 ^ v10042)
  t102 = (v10048 * v10042)
  t103 = (v10059 >> 0x3c)
  t104 = (v10068 >> 0x20)
  t105 = (v10070 >> (zext<64>(extract<7:0>(v10061)) & 0x3f))
  t106 = (v10084 ^ v10035)
  t107 = (v10086 | v9977)
  t108 = (v10077 ^ v10055)
  t109 = (v10100 * v10042)
  t110 = (v10107 ^ v9913)
  t111 = (v10118 ^ v10111)
  t112 = (v10120 | v10093)
  t113 = concat(0x0, ((v10179 == 1) ? 0x1 : 0x0))
  t114 = (v10187 ^ v10185)
  t115 = (v10189 * v10185)
  t116 = (v10200 >> 0x3c)
  t117 = (v10209 >> 0x20)
  t118 = (v10211 >> (zext<64>(extract<7:0>(v10202)) & 0x3f))
  t119 = zext<?>(v10225)
  t120 = (v10218 ^ v10196)
  t121 = (v10246 * v10185)
  t122 = (v10253 ^ v9913)
  t123 = (v10257 - v9898)
  t124 = (v10264 - v10163)
  t125 = (v10280 + v10272)
  t126 = (v10282 * v10233)
  t127 = (v10163 + v10477)
  t128 = (v10509 + v9898)
  t129 = (v10519 - v10511)
  t130 = (v10699 - v10477)
  t131 = (v10707 - v10529)
  t132 = (v10723 + v10715)
  t133 = (v10511 + v6331)
  t134 = (v10733 + v10529)
  t135 = (v10741 + v10753)
  t136 = (v10763 + v10805)
  t137 = (v11148 | v10150)
  t138 = (v11161 - v11144)
  t139 = (v11169 * v11150)
  t140 = (v11177 + v11144)
  t141 = -(v11181)
  t142 = (v11206 + v11196)
  t143 = (v11157 - v11321)
  t144 = (v11364 - v11360)
  t145 = (v11360 + v11321)
  t146 = (v11125 - v11374)
  t147 = (v11374 + v11390)
  t148 = (v11366 - v11390)
  t149 = (v11410 | v11210)
  t150 = (v11402 * v11423)
  t151 = (v11441 + v11394)
  t152 = (v11625 | v11210)
  t153 = (v11653 - v11565)
  t154 = (v11655 * v11646)
  t155 = (v11663 + v11565)
  t156 = (v11719 * v11721)
  t157 = (v11741 * v11721)
  t158 = (v11721 * v11733)
  t159 = (v11830 + v11842)
  t160 = -(v11860)
  t161 = (v11864 + v11838)
  t162 = (v11150 | v11880)
  t163 = (v11882 * v11872)
  t164 = (v11893 - v11860)
  t165 = (v11901 + v11860)
  t166 = (v11909 - v11889)
  t167 = (v11917 + v11889)
  t168 = (v11933 + v11943)
  t169 = (v12109 * v10226)
  t170 = (v12143 - v12159)
  t171 = (v12151 + v12159)
  t172 = (v12171 + v12179)
  t173 = (v12544 | v12310)
  t174 = (v12536 * v12546)
  t175 = (v12564 + v12528)
  t176 = (v13022 * v13030)
  t177 = (v13032 + v13014)
  t178 = (v13189 * v13205)
  t179 = (v13181 + v13207)
  t180 = (v13197 - v13207)
  t181 = (v13229 + v13211)
  t182 = (v13354 * v13030)
  t183 = (v13362 + v13346)
  t184 = (v13545 * v13537)
  t185 = (v13537 - v13547)
  t186 = (v13563 + v13561)
  t187 = (v13595 + v13559)
  t188 = (v13603 + v13573)
  t189 = (v13619 + v13611)
  t190 = (v13621 + v10815)
  t191 = extract<63:56>(v2059)
  t192 = extract<55:48>(v2059)
  t193 = extract<47:40>(v2059)
  t194 = extract<39:32>(v2059)
  t195 = extract<31:24>(v2059)
  t196 = extract<23:16>(v2059)
  t197 = extract<15:8>(v2059)
  t198 = extract<63:56>(v2050)
  t199 = extract<55:48>(v2050)
  t200 = extract<47:40>(v2050)
  t201 = extract<39:32>(v2050)
  t202 = extract<31:24>(v2050)
  t203 = extract<23:16>(v2050)
  t204 = extract<15:8>(v2050)
  t205 = extract<63:56>(v2056)
  t206 = extract<55:48>(v2056)
  t207 = extract<47:40>(v2056)
  t208 = extract<39:32>(v2056)
  t209 = extract<31:24>(v2056)
  t210 = extract<23:16>(v2056)
  t211 = extract<15:8>(v2056)
  t212 = extract<63:56>(v2048)
  t213 = extract<55:48>(v2048)
  t214 = extract<47:40>(v2048)
  t215 = extract<39:32>(v2048)
  t216 = extract<31:24>(v2048)
  t217 = extract<23:16>(v2048)
  t218 = extract<15:8>(v2048)
  t219 = extract<63:56>(v2049)
  t220 = extract<55:48>(v2049)
  t221 = extract<47:40>(v2049)
  t222 = extract<39:32>(v2049)
  t223 = extract<31:24>(v2049)
  t224 = extract<23:16>(v2049)
  t225 = extract<15:8>(v2049)
  t226 = extract<63:56>(v2055)
  t227 = extract<55:48>(v2055)
  t228 = extract<47:40>(v2055)
  t229 = extract<39:32>(v2055)
  t230 = extract<31:24>(v2055)
  t231 = extract<23:16>(v2055)
  t232 = extract<15:8>(v2055)
  t233 = extract<63:56>(v2054)
  t234 = extract<55:48>(v2054)
  t235 = extract<47:40>(v2054)
  t236 = extract<39:32>(v2054)
  t237 = extract<31:24>(v2054)
  t238 = extract<23:16>(v2054)
  t239 = extract<15:8>(v2054)
  t240 = extract<63:56>(v2051)
  t241 = extract<55:48>(v2051)
  t242 = extract<47:40>(v2051)
  t243 = extract<39:32>(v2051)
  t244 = extract<31:24>(v2051)
  t245 = extract<23:16>(v2051)
  t246 = extract<15:8>(v2051)
  t247 = extract<63:56>(v2247)
  t248 = extract<55:48>(v2247)
  t249 = extract<47:40>(v2247)
  t250 = extract<39:32>(v2247)
  t251 = extract<31:24>(v2247)
  t252 = extract<23:16>(v2247)
  t253 = extract<15:8>(v2247)
  t254 = extract<63:56>(v2058)
  t255 = extract<55:48>(v2058)
  t256 = extract<47:40>(v2058)
  t257 = extract<39:32>(v2058)
  t258 = extract<31:24>(v2058)
  t259 = extract<23:16>(v2058)
  t260 = extract<15:8>(v2058)
  t261 = extract<63:56>(v2053)
  t262 = extract<55:48>(v2053)
  t263 = extract<47:40>(v2053)
  t264 = extract<39:32>(v2053)
  t265 = extract<31:24>(v2053)
  t266 = extract<23:16>(v2053)
  t267 = extract<15:8>(v2053)
  t268 = extract<63:56>(v2057)
  t269 = extract<55:48>(v2057)
  t270 = extract<47:40>(v2057)
  t271 = extract<39:32>(v2057)
  t272 = extract<31:24>(v2057)
  t273 = extract<23:16>(v2057)
  t274 = extract<15:8>(v2057)
  t275 = extract<63:56>(v2809)
  t276 = extract<55:48>(v2809)
  t277 = extract<47:40>(v2809)
  t278 = extract<39:32>(v2809)
  t279 = extract<31:24>(v2809)
  t280 = extract<23:16>(v2809)
  t281 = extract<15:8>(v2809)
  t282 = extract<63:56>(v2939)
  t283 = extract<55:48>(v2939)
  t284 = extract<47:40>(v2939)
  t285 = extract<39:32>(v2939)
  t286 = extract<31:24>(v2939)
  t287 = extract<23:16>(v2939)
  t288 = extract<15:8>(v2939)
  t289 = extract<63:56>(v2952)
  t290 = extract<55:48>(v2952)
  t291 = extract<47:40>(v2952)
  t292 = extract<39:32>(v2952)
  t293 = extract<31:24>(v2952)
  t294 = extract<23:16>(v2952)
  t295 = extract<15:8>(v2952)
  t296 = extract<63:56>(v2965)
  t297 = extract<55:48>(v2965)
  t298 = extract<47:40>(v2965)
  t299 = extract<39:32>(v2965)
  t300 = extract<31:24>(v2965)
  t301 = extract<23:16>(v2965)
  t302 = extract<15:8>(v2965)
  t303 = extract<63:56>(v2991)
  t304 = extract<55:48>(v2991)
  t305 = extract<47:40>(v2991)
  t306 = extract<39:32>(v2991)
  t307 = extract<31:24>(v2991)
  t308 = extract<23:16>(v2991)
  t309 = extract<15:8>(v2991)
  t310 = extract<63:56>(v3004)
  t311 = extract<55:48>(v3004)
  t312 = extract<47:40>(v3004)
  t313 = extract<39:32>(v3004)
  t314 = extract<31:24>(v3004)
  t315 = extract<23:16>(v3004)
  t316 = extract<15:8>(v3004)
  t317 = extract<63:56>(v3056)
  t318 = extract<55:48>(v3056)
  t319 = extract<47:40>(v3056)
  t320 = extract<39:32>(v3056)
  t321 = extract<31:24>(v3056)
  t322 = extract<23:16>(v3056)
  t323 = extract<15:8>(v3056)
  t324 = (v4197 - v4204)
  t325 = ((v4212 == 1) ? 0x1 : 0x0)
  t326 = (v4269 - v4276)
  t327 = ((v4284 == 1) ? 0x1 : 0x0)
  t328 = (v4343 - v4350)
  t329 = extract<31:0>(v4286)
  t330 = ((((v4284 == 1) ? 0x1 : 0x0) & ((v4212 == 1) ? 0x1 : 0x0)) & ((v4358 == 1) ? 0x1 : 0x0))
  t331 = zext<?>(v4509)
  t332 = extract<63:56>(v4628)
  t333 = extract<55:48>(v4628)
  t334 = extract<47:40>(v4628)
  t335 = extract<39:32>(v4628)
  t336 = extract<31:24>(v4628)
  t337 = extract<23:16>(v4628)
  t338 = extract<15:8>(v4628)
  t339 = extract<63:56>(v4663)
  t340 = extract<55:48>(v4663)
  t341 = extract<47:40>(v4663)
  t342 = extract<39:32>(v4663)
  t343 = extract<31:24>(v4663)
  t344 = extract<23:16>(v4663)
  t345 = extract<15:8>(v4663)
  t346 = ((((v4358 == 1) ? 0x1 : 0x0) & ((v4284 == 1) ? 0x1 : 0x0)) & ((v4212 == 1) ? 0x1 : 0x0))
  t347 = zext<?>(v4888)
  t348 = (v4889 | 0xb3b758e3)
  t349 = concat(v2415, v2416, v2417, v2418, v2419, v2420, v2421, v2422, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t350 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t351 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v4672, v4673, v4674, v4675, v4676, v4677, v4678, v4679)
  t352 = concat(v4637, v4638, v4639, v4640, v4641, v4642, v4643, v4644, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t353 = concat(v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t354 = extract<63:56>(v5148)
  t355 = extract<55:48>(v5148)
  t356 = extract<47:40>(v5148)
  t357 = extract<39:32>(v5148)
  t358 = extract<31:24>(v5148)
  t359 = extract<23:16>(v5148)
  t360 = extract<15:8>(v5148)
  t361 = extract<63:56>(v6370)
  t362 = extract<55:48>(v6370)
  t363 = extract<47:40>(v6370)
  t364 = extract<39:32>(v6370)
  t365 = extract<31:24>(v6370)
  t366 = extract<23:16>(v6370)
  t367 = extract<15:8>(v6370)
  t368 = extract<63:56>(v6383)
  t369 = extract<55:48>(v6383)
  t370 = extract<47:40>(v6383)
  t371 = extract<39:32>(v6383)
  t372 = extract<31:24>(v6383)
  t373 = extract<23:16>(v6383)
  t374 = extract<15:8>(v6383)
  t375 = extract<63:56>(v6396)
  t376 = extract<55:48>(v6396)
  t377 = extract<47:40>(v6396)
  t378 = extract<39:32>(v6396)
  t379 = extract<31:24>(v6396)
  t380 = extract<23:16>(v6396)
  t381 = extract<15:8>(v6396)
  t382 = (v7834 - 0x8)
  t383 = extract<31:0>(v7823)
  t384 = (v7849 + zext<?>(v7843))
  t385 = (v7916 - v7814)
  t386 = (extract<31:0>(v7823) + zext<?>(v7925))
  t387 = extract<63:56>(v9036)
  t388 = extract<55:48>(v9036)
  t389 = extract<47:40>(v9036)
  t390 = extract<39:32>(v9036)
  t391 = extract<31:24>(v9036)
  t392 = extract<23:16>(v9036)
  t393 = extract<15:8>(v9036)
  t394 = (extract<31:0>(v10183) & 0x1)
  t395 = extract<63:56>(v10226)
  t396 = extract<55:48>(v10226)
  t397 = extract<47:40>(v10226)
  t398 = extract<39:32>(v10226)
  t399 = extract<31:24>(v10225)
  t400 = extract<23:16>(v10225)
  t401 = extract<15:8>(v10225)
  t402 = extract<63:56>(v10815)
  t403 = extract<55:48>(v10815)
  t404 = extract<47:40>(v10815)
  t405 = extract<39:32>(v10815)
  t406 = extract<31:24>(v10815)
  t407 = extract<23:16>(v10815)
  t408 = extract<15:8>(v10815)
  t409 = extract<63:56>(v11212)
  t410 = extract<55:48>(v11212)
  t411 = extract<47:40>(v11212)
  t412 = extract<39:32>(v11212)
  t413 = extract<31:24>(v11212)
  t414 = extract<23:16>(v11212)
  t415 = extract<15:8>(v11212)
  t416 = extract<63:56>(v11423)
  t417 = extract<55:48>(v11423)
  t418 = extract<47:40>(v11423)
  t419 = extract<39:32>(v11423)
  t420 = extract<31:24>(v11423)
  t421 = extract<23:16>(v11423)
  t422 = extract<15:8>(v11423)
  t423 = extract<63:56>(v11445)
  t424 = extract<55:48>(v11445)
  t425 = extract<47:40>(v11445)
  t426 = extract<39:32>(v11445)
  t427 = extract<31:24>(v11445)
  t428 = extract<23:16>(v11445)
  t429 = extract<15:8>(v11445)
  t430 = extract<63:56>(v11667)
  t431 = extract<55:48>(v11667)
  t432 = extract<47:40>(v11667)
  t433 = extract<39:32>(v11667)
  t434 = extract<31:24>(v11667)
  t435 = extract<23:16>(v11667)
  t436 = extract<15:8>(v11667)
  t437 = extract<63:56>(v12546)
  t438 = extract<55:48>(v12546)
  t439 = extract<47:40>(v12546)
  t440 = extract<39:32>(v12546)
  t441 = extract<31:24>(v12546)
  t442 = extract<23:16>(v12546)
  t443 = extract<15:8>(v12546)
  t444 = extract<63:56>(v12568)
  t445 = extract<55:48>(v12568)
  t446 = extract<47:40>(v12568)
  t447 = extract<39:32>(v12568)
  t448 = extract<31:24>(v12568)
  t449 = extract<23:16>(v12568)
  t450 = extract<15:8>(v12568)
  t451 = extract<63:56>(v12817)
  t452 = extract<55:48>(v12817)
  t453 = extract<47:40>(v12817)
  t454 = extract<39:32>(v12817)
  t455 = extract<31:24>(v12817)
  t456 = extract<23:16>(v12817)
  t457 = extract<15:8>(v12817)
  t458 = extract<63:56>(v12830)
  t459 = extract<55:48>(v12830)
  t460 = extract<47:40>(v12830)
  t461 = extract<39:32>(v12830)
  t462 = extract<31:24>(v12830)
  t463 = extract<23:16>(v12830)
  t464 = extract<15:8>(v12830)
  t465 = extract<63:56>(v12843)
  t466 = extract<55:48>(v12843)
  t467 = extract<47:40>(v12843)
  t468 = extract<39:32>(v12843)
  t469 = extract<31:24>(v12843)
  t470 = extract<23:16>(v12843)
  t471 = extract<15:8>(v12843)
  t472 = extract<63:56>(v12856)
  t473 = extract<55:48>(v12856)
  t474 = extract<47:40>(v12856)
  t475 = extract<39:32>(v12856)
  t476 = extract<31:24>(v12856)
  t477 = extract<23:16>(v12856)
  t478 = extract<15:8>(v12856)
  t479 = extract<63:56>(v11947)
  t480 = extract<55:48>(v11947)
  t481 = extract<47:40>(v11947)
  t482 = extract<39:32>(v11947)
  t483 = extract<31:24>(v11947)
  t484 = extract<23:16>(v11947)
  t485 = extract<15:8>(v11947)
  t486 = extract<63:56>(v12183)
  t487 = extract<55:48>(v12183)
  t488 = extract<47:40>(v12183)
  t489 = extract<39:32>(v12183)
  t490 = extract<31:24>(v12183)
  t491 = extract<23:16>(v12183)
  t492 = extract<15:8>(v12183)
  t493 = extract<63:56>(v12902)
  t494 = extract<55:48>(v12902)
  t495 = extract<47:40>(v12902)
  t496 = extract<39:32>(v12902)
  t497 = extract<31:24>(v12902)
  t498 = extract<23:16>(v12902)
  t499 = extract<15:8>(v12902)
  t500 = extract<63:56>(v13036)
  t501 = extract<55:48>(v13036)
  t502 = extract<47:40>(v13036)
  t503 = extract<39:32>(v13036)
  t504 = extract<31:24>(v13036)
  t505 = extract<23:16>(v13036)
  t506 = extract<15:8>(v13036)
  t507 = extract<63:56>(v13233)
  t508 = extract<55:48>(v13233)
  t509 = extract<47:40>(v13233)
  t510 = extract<39:32>(v13233)
  t511 = extract<31:24>(v13233)
  t512 = extract<23:16>(v13233)
  t513 = extract<15:8>(v13233)
  t514 = extract<63:56>(v13366)
  t515 = extract<55:48>(v13366)
  t516 = extract<47:40>(v13366)
  t517 = extract<39:32>(v13366)
  t518 = extract<31:24>(v13366)
  t519 = extract<23:16>(v13366)
  t520 = extract<15:8>(v13366)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1813fedda: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180e94dc5: mov rbp, rsp
    rbp = v2770;

    // 0x180e94dcf: mov r9, qword ptr [r12]
    r9 = v2710;

    // 0x180e94dd3: mov r15, qword ptr [r12 + 8]
    r15 = v2059;

    // 0x180e94dd8: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180e94de4: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180e94df0: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180e94df8: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x180e94e31: mov r8, rsi
    r8 = v2866;

    // 0x180e94e3e: mov rdx, rsi
    rdx = v2872;

    // 0x180e94e58: add rax, rdi
    rax = v2904;

    // 0x180e94e75: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x180e94e81: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x180e94e8d: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x180e94ea5: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x180e94eb4: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x180e94ee1: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x180e94ef0: mov rdx, qword ptr [r12 + 0x178]
    rdx = v2057;

    // 0x180e94f17: mov rdx, rsi
    rdx = v2872;

    // 0x180e94f31: add rax, rdi
    rax = v3115;

    // 0x180e94f56: mov rdx, rsi
    rdx = v2872;

    // 0x180e94f70: add rax, rdi
    rax = v3179;

    // 0x180e94f8f: mov rdx, rsi
    rdx = v2872;

    // 0x180e94fa9: add rax, rdi
    rax = v3232;

    // 0x180e94fcb: mov rdx, rsi
    rdx = v2872;

    // 0x180e94fe5: add rax, rdi
    rax = v3296;

    // 0x180e95007: mov rdx, rsi
    rdx = v2872;

    // 0x180e95021: add rax, rdi
    rax = v3360;

    // 0x180e95043: mov rdx, rsi
    rdx = v2872;

    // 0x180e9505d: add rax, rdi
    rax = v3424;

    // 0x180e9507f: mov rdx, rsi
    rdx = v2872;

    // 0x180e95099: add rax, rdi
    rax = v3488;

    // 0x180e950bb: mov rdx, rsi
    rdx = v2872;

    // 0x180e950d5: add rax, rdi
    rax = v3552;

    // 0x180e950f7: mov rdx, rsi
    rdx = v2872;

    // 0x180e95111: add rax, rdi
    rax = v3616;

    // 0x180e95146: mov r11, r8
    r11 = v2868;

    // 0x180e9514d: add rdi, rax
    rdi = v3663;

    // 0x180e9515a: mov rsi, r14
    rsi = v3634;

    // 0x180e9515d: xor rsi, rdx
    rsi = v3696;

    // 0x180e95164: mov rcx, rsi
    rcx = v3707;

    // 0x180e9516b: mov rax, rsi
    rax = v3707;

    // 0x180e9517f: mov rbx, r14
    rbx = v3634;

    // 0x180e95182: xor rbx, r8
    rbx = v3736;

    // 0x180e95189: mov rcx, rbx
    rcx = v3747;

    // 0x180e95190: mov r13, rbx
    r13 = v3747;

    // 0x180e951c2: mov r8, r14
    r8 = v3634;

    // 0x180e951c5: xor r8, rsi
    r8 = v3815;

    // 0x180e951cc: mov rcx, r8
    rcx = v3826;

    // 0x180e951d3: mov rbx, r8
    rbx = v3826;

    // 0x180e951fe: mov rbx, r14
    rbx = v3634;

    // 0x180e95205: xor rbx, r8
    rbx = v3882;

    // 0x180e9520c: mov rcx, rbx
    rcx = v3904;

    // 0x180e95213: mov r13, rbx
    r13 = v3904;

    // 0x180e95248: mov rbx, r14
    rbx = v3634;

    // 0x180e9524b: xor rbx, rsi
    rbx = v3976;

    // 0x180e95252: mov rcx, rbx
    rcx = v3987;

    // 0x180e95259: mov r13, rbx
    r13 = v3987;

    // 0x180e9528a: mov rbx, r15
    rbx = v2794;

    // 0x180e9528d: xor rbx, rax
    rbx = t1;

    // 0x180e95290: imul rbx, rax
    rbx = t2;

    // 0x180e95294: mov rcx, rbx
    rcx = v4064;

    // 0x180e95297: shr rcx, 0x3c
    rcx = t3;

    // 0x180e9529b: mov r13, rbx
    r13 = v4064;

    // 0x180e9529e: shr r13, 0x20
    r13 = t4;

    // 0x180e952a2: shr r13, cl
    r13 = t5;

    // 0x180e952ac: xor r13, rbx
    r13 = t6;

    // 0x180e952af: imul r13, rax
    r13 = t7;

    // 0x180e952bd: mov r8, r15
    r8 = v2794;

    // 0x180e952c0: xor r8, rdx
    r8 = t8;

    // 0x180e952c3: imul r8, rdx
    r8 = t9;

    // 0x180e952c7: mov rcx, r8
    rcx = v4126;

    // 0x180e952ca: shr rcx, 0x3c
    rcx = t10;

    // 0x180e952ce: mov rax, r8
    rax = v4126;

    // 0x180e952d1: shr rax, 0x20
    rax = t11;

    // 0x180e952d5: shr rax, cl
    rax = t12;

    // 0x180e952d8: xor rax, r8
    rax = t13;

    // 0x180e952db: imul rax, rdx
    rax = t14;

    // 0x180e952df: add r9, rsi
    r9 = v2792;

    // 0x180e952f2: sub rdx, rsi
    rdx = v4183;

    // 0x180e952f9: xor r13, rax
    r13 = t15;

    // 0x180e95317: mov r11, r15
    r11 = v2794;

    // 0x180e9531a: xor r11, rbx
    r11 = t16;

    // 0x180e9531d: imul r11, rbx
    r11 = t17;

    // 0x180e95321: mov rcx, r11
    rcx = v4229;

    // 0x180e95324: shr rcx, 0x3c
    rcx = t18;

    // 0x180e95328: mov r13, r11
    r13 = v4229;

    // 0x180e9532b: shr r13, 0x20
    r13 = t19;

    // 0x180e9532f: shr r13, cl
    r13 = t20;

    // 0x180e95332: xor r13, r11
    r13 = t21;

    // 0x180e95335: imul r13, rbx
    r13 = t22;

    // 0x180e95339: xor r13, rax
    r13 = t23;

    // 0x180e95349: sete r13b
    r13 = t24;

    // 0x180e9535b: mov r14, r15
    r14 = v2794;

    // 0x180e9535e: xor r14, r11
    r14 = t25;

    // 0x180e95361: imul r14, r11
    r14 = t26;

    // 0x180e95365: mov rcx, r14
    rcx = v4303;

    // 0x180e95368: shr rcx, 0x3c
    rcx = t27;

    // 0x180e9536c: mov rbx, r14
    rbx = v4303;

    // 0x180e9536f: shr rbx, 0x20
    rbx = t28;

    // 0x180e95373: shr rbx, cl
    rbx = t29;

    // 0x180e95376: xor rbx, r14
    rbx = t30;

    // 0x180e95379: imul rbx, r11
    rbx = t31;

    // 0x180e9537d: xor rbx, rax
    rbx = t32;

    // 0x180e9539f: sete dil
    rdi = t33;

    // 0x180e953ad: mov rbx, r15
    rbx = v2794;

    // 0x180e953b0: xor rbx, r11
    rbx = t34;

    // 0x180e953b3: imul rbx, r11
    rbx = t35;

    // 0x180e953b7: mov rcx, rbx
    rcx = v4388;

    // 0x180e953ba: shr rcx, 0x3c
    rcx = t36;

    // 0x180e953be: mov r14, rbx
    r14 = v4388;

    // 0x180e953c1: shr r14, 0x20
    r14 = t37;

    // 0x180e953c5: shr r14, cl
    r14 = t38;

    // 0x180e953c8: xor r14, rbx
    r14 = t39;

    // 0x180e953cb: imul r14, r11
    r14 = t40;

    // 0x180e953cf: xor r14, rax
    r14 = t41;

    // 0x180e953d2: sub r14, rsi
    r14 = v4428;

    // 0x180e953d5: sub r14, rdx
    r14 = v4435;

    // 0x180e953e2: add rsi, r14
    rsi = t42;

    // 0x180e953e9: add rdx, r9
    rdx = v4166;

    // 0x180e953f9: mov eax, r13d
    rax = t43;

    // 0x180e953fc: mov r11b, byte ptr [rbp - 1]
    r11 = t44;

    // 0x180e95400: and al, r11b
    rax = t45;

    // 0x180e95403: and al, dil
    rax = t46;

    // 0x180e95406: movzx eax, al
    rax = t47;

    // 0x180e95409: mov r13, qword ptr [rbp - 0x10]
    r13 = v2868;

    // 0x180e95414: add r9, rsi
    r9 = v4482;

    // 0x180e95417: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3378;

    // 0x180e9541b: sub r15, rcx
    r15 = v2794;

    // 0x180e9541e: or r8, rax
    r8 = v4515;

    // 0x180e95425: add r15, rcx
    r15 = v4534;

    // 0x180e9543f: or rdx, rax
    rdx = v4598;

    // 0x180e95442: mov rax, qword ptr [rbp - 0xa0]
    rax = v2809;

    // 0x180e95449: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2978;

    // 0x180e9544d: sub rax, rcx
    rax = t48;

    // 0x180e95450: imul rax, rdx
    rax = v4616;

    // 0x180e95454: add rax, rcx
    rax = t49;

    // 0x180e9545c: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3056;

    // 0x180e95460: mov rax, qword ptr [rbp - 0x70]
    rax = v2939;

    // 0x180e95464: sub rax, rbx
    rax = t50;

    // 0x180e95467: imul rax, rdx
    rax = v4651;

    // 0x180e9546b: add rax, rbx
    rax = t51;

    // 0x180e95476: mov rax, qword ptr [rbp - 0x78]
    rax = v2952;

    // 0x180e9547a: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3634;

    // 0x180e9547e: sub rax, rdx
    rax = v4682;

    // 0x180e95485: add rax, rdx
    rax = v4684;

    // 0x180e95490: mov rax, qword ptr [rbp - 0x80]
    rax = v2965;

    // 0x180e95494: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3250;

    // 0x180e95498: sub rax, rdx
    rax = v4717;

    // 0x180e9549f: add rax, rdx
    rax = v4719;

    // 0x180e954aa: mov rax, rcx
    rax = v4614;

    // 0x180e954ad: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3506;

    // 0x180e954b1: sub rax, rcx
    rax = v4752;

    // 0x180e954b8: add rax, rcx
    rax = v4754;

    // 0x180e954c3: mov rax, qword ptr [rbp - 0x88]
    rax = v2991;

    // 0x180e954ca: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3442;

    // 0x180e954ce: sub rax, rcx
    rax = v4787;

    // 0x180e954d5: add rax, rcx
    rax = v4789;

    // 0x180e954e0: mov rax, qword ptr [rbp - 0x90]
    rax = v3004;

    // 0x180e954e7: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3570;

    // 0x180e954eb: sub rax, rcx
    rax = v4822;

    // 0x180e954f2: add rax, rcx
    rax = v4824;

    // 0x180e954f5: mov r15, rax
    r15 = v4838;

    // 0x180e95502: mov rax, qword ptr [rbp - 0x98]
    rax = v3030;

    // 0x180e95509: sub rax, rcx
    rax = v4852;

    // 0x180e95511: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3017;

    // 0x180e95518: sbb r14, rdx
    r14 = v4864;

    // 0x180e9551b: and dil, byte ptr [rbp - 2]
    rdi = t52;

    // 0x180e9551f: and dil, r11b
    rdi = t53;

    // 0x180e95522: movzx esi, dil
    rsi = t54;

    // 0x180e95526: or esi, r10d
    rsi = t55;

    // 0x180e95534: add rax, rcx
    rax = v4850;

    // 0x180e95552: mov rax, qword ptr [rbp - 0xb8]
    rax = v3043;

    // 0x180e95559: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3133;

    // 0x180e95560: sub rax, rcx
    rax = v4964;

    // 0x180e95567: add rax, rcx
    rax = v4966;

    // 0x180e95572: mov rax, rbx
    rax = v4647;

    // 0x180e95575: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3314;

    // 0x180e95579: sub rax, rcx
    rax = v4999;

    // 0x180e95580: add rax, rcx
    rax = v5001;

    // 0x180e9558b: mov rax, qword ptr [rbp - 0x20]
    rax = v4362;

    // 0x180e955c3: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2796;

    // 0x180e955e7: add rax, rdx
    rax = v5079;

    // 0x180e95601: pop rbp
    rbp = v2057;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v5058;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v5089;

    // 0x180390c4e: mov rsp, r12
    rsp = v2673;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t56;
    zmm0 = t57;
    zmm0 = t58;
    zmm0 = t59;
    zmm0 = t60;

    // 0x180390c85: mov r12, rsp
    r12 = v5955;

    // 0x1808fb7fa: mov rbp, rsp
    rbp = v6047;

    // 0x1808fb804: mov r14, r12
    r14 = v5964;

    // 0x1808fb80f: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v6008;

    // 0x1808fb86f: mov rsi, rcx
    rsi = v6166;

    // 0x1808fb894: mov rcx, r9
    rcx = v6071;

    // 0x1808fb897: sub rax, r9
    rax = v6200;

    // 0x1808fb89a: or rsi, r12
    rsi = v6198;

    // 0x1808fb89d: imul rsi, rax
    rsi = v6204;

    // 0x1808fb8ab: mov rax, r8
    rax = v6147;

    // 0x1808fb8cb: mov rax, r9
    rax = v6071;

    // 0x1808fb8ee: add r10, r8
    r10 = v6272;

    // 0x1808fb8f1: add r10, rax
    r10 = v6302;

    // 0x1808fb903: mov rax, qword ptr [r14]
    rax = v5987;

    // 0x1808fb920: mov rax, qword ptr [r14 + 0x78]
    rax = v4628;

    // 0x1808fb928: mov rax, qword ptr [r14 + 0x80]
    rax = v4663;

    // 0x1808fb933: mov rax, qword ptr [r14 + 0xa0]
    rax = v2055;

    // 0x1808fb9af: mov rsi, qword ptr [rsi + rcx]
    rsi = v3506;

    // 0x1808fb9be: imul r10, r11
    r10 = v6310;

    // 0x1808fb9c9: add r8, r9
    r8 = v6543;

    // 0x1808fb9cf: add r10, rdx
    r10 = v6539;

    // 0x1808fb9d2: imul r8, r12
    r8 = v6553;

    // 0x1808fb9d6: mov r14, r12
    r14 = v6198;

    // 0x1808fb9d9: mov rdx, qword ptr [r8 + r10]
    rdx = v3506;

    // 0x1808fb9f1: mov r10, r9
    r10 = v6543;

    // 0x1808fb9f7: mov r8, r10
    r8 = v6599;

    // 0x1808fba11: imul r9, r8
    r9 = v6619;

    // 0x1808fba18: mov r12, rdi
    r12 = v6409;

    // 0x1808fba39: mov rsi, r10
    rsi = v6599;

    // 0x1808fba4c: imul r9, r8
    r9 = v6692;

    // 0x1808fba71: mov rsi, r10
    rsi = v6599;

    // 0x1808fba84: imul r9, r8
    r9 = v6754;

    // 0x1808fbaa9: mov rsi, r10
    rsi = v6599;

    // 0x1808fbabc: imul r9, r8
    r9 = v6816;

    // 0x1808fbad0: mov rax, qword ptr [rbp - 0x80]
    rax = v6411;

    // 0x1808fbae5: mov rsi, r10
    rsi = v6599;

    // 0x1808fbaf8: imul r9, r8
    r9 = v6880;

    // 0x1808fbb0c: mov rax, qword ptr [rbp - 0xf8]
    rax = v6424;

    // 0x1808fbb24: mov rsi, r10
    rsi = v6599;

    // 0x1808fbb37: imul r9, r8
    r9 = v6944;

    // 0x1808fbb4b: mov rax, qword ptr [rbp - 0x78]
    rax = v6344;

    // 0x1808fbb60: mov r9, r10
    r9 = v6599;

    // 0x1808fbb73: mov r9, rsi
    r9 = v7008;

    // 0x1808fbb76: imul r9, qword ptr [rbp - 0x10]
    r9 = v7016;

    // 0x1808fbba4: mov rcx, r14
    rcx = v6573;

    // 0x1808fbba7: imul rbx, r14
    rbx = v7049;

    // 0x1808fbbb1: mov r14, qword ptr [rbp - 0x18]
    r14 = v6104;

    // 0x1808fbbb5: imul rsi, r14
    rsi = v7087;

    // 0x1808fbbbc: mov rsi, qword ptr [rbp - 0x108]
    rsi = v6489;

    // 0x1808fbbc3: mov rax, qword ptr [rbp - 0xb8]
    rax = v6575;

    // 0x1808fbbca: sub rsi, rax
    rsi = v7117;

    // 0x1808fbbd1: add rsi, rax
    rsi = v7119;

    // 0x1808fbbe7: mov r13, qword ptr [rbp - 0x20]
    r13 = v6238;

    // 0x1808fbbfc: mov r9, r13
    r9 = v7156;

    // 0x1808fbc21: mov r11, r9
    r11 = v7236;

    // 0x1808fbc28: or rdx, r11
    rdx = v7176;

    // 0x1808fbc2b: mov rax, r13
    rax = v7156;

    // 0x1808fbc5e: or rdx, r11
    rdx = v7320;

    // 0x1808fbc6b: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6134;

    // 0x1808fbc6f: imul rsi, rdi
    rsi = v7336;

    // 0x1808fbc83: mov r9, r10
    r9 = v6599;

    // 0x1808fbc96: mov r9, rsi
    r9 = v7373;

    // 0x1808fbc99: imul r9, rdi
    r9 = v7381;

    // 0x1808fbcc6: imul rbx, rcx
    rbx = v7414;

    // 0x1808fbcd0: imul rsi, r14
    rsi = v7450;

    // 0x1808fbcd7: mov r9, qword ptr [rbp - 0x100]
    r9 = v6147;

    // 0x1808fbce5: sub r9, rax
    r9 = v7478;

    // 0x1808fbcf0: add r9, rax
    r9 = v7350;

    // 0x1808fbd1c: mov r11, rax
    r11 = v7531;

    // 0x1808fbd4b: or rsi, r11
    rsi = v7548;

    // 0x1808fbd51: mov r9, rax
    r9 = v7531;

    // 0x1808fbd70: or rsi, r9
    rsi = v7672;

    // 0x1808fbd7a: mov rdx, r14
    rdx = v7686;

    // 0x1808fbd80: mov r9, rdx
    r9 = v7690;

    // 0x1808fbd83: imul r9, rdi
    r9 = v7698;

    // 0x1808fbdb0: imul rbx, rcx
    rbx = v7739;

    // 0x1808fbdba: mov r13, qword ptr [rbp - 0x18]
    r13 = v6104;

    // 0x1808fbdbe: imul rdx, r13
    rdx = v7775;

    // 0x1808fbdd0: mov rax, qword ptr [rbp - 0x50]
    rax = v6383;

    // 0x1808fbdd4: mov r9, rax
    r9 = v7810;

    // 0x1808fbdd7: and r9, rsi
    r9 = t61;

    // 0x1808fbdda: mov rdx, rax
    rdx = v7810;

    // 0x1808fbddd: shr rdx, 0x2a
    rdx = t62;

    // 0x1808fbde1: lea r11, [rax + 8]
    r11 = t63;

    // 0x1808fbde5: mov rcx, rax
    rcx = v7810;

    // 0x1808fbde8: and r11, rsi
    r11 = t64;

    // 0x1808fbdef: mov ebx, edx
    rbx = t65;

    // 0x1808fbdf1: adc ebx, 0
    rbx = t66;

    // 0x1808fbdf4: shl rbx, 0x2a
    rbx = t67;

    // 0x1808fbdf8: or rbx, r11
    rbx = t68;

    // 0x1808fbdfb: mov rax, r14
    rax = v7686;

    // 0x1808fbdfe: mov r11, r14
    r11 = v7686;

    // 0x1808fbe01: sub r11, rbx
    r11 = t69;

    // 0x1808fbe04: imul r11, r8
    r11 = v7879;

    // 0x1808fbe17: lea r11, [rcx + 0xc]
    r11 = t70;

    // 0x1808fbe1b: mov r14, rcx
    r14 = v7832;

    // 0x1808fbe1e: and r11, rsi
    r11 = t71;

    // 0x1808fbe24: adc edx, 0
    rdx = t72;

    // 0x1808fbe27: shl rdx, 0x2a
    rdx = t73;

    // 0x1808fbe2b: or rdx, r11
    rdx = t74;

    // 0x1808fbe2e: mov rsi, rax
    rsi = v7875;

    // 0x1808fbe31: sub rsi, rdx
    rsi = t75;

    // 0x1808fbe34: imul rsi, r8
    rsi = v7956;

    // 0x1808fbe57: mov rdi, r15
    rdi = v6073;

    // 0x1808fbe5a: mov rsi, r10
    rsi = v6599;

    // 0x1808fbe6d: imul r9, r8
    r9 = v8015;

    // 0x1808fbe8e: mov rax, qword ptr [rbp - 0xf0]
    rax = v6357;

    // 0x1808fbeb8: mov r15, rcx
    r15 = v8091;

    // 0x1808fbf04: mov rcx, rdi
    rcx = v8001;

    // 0x1808fbf11: mov r9, rdi
    r9 = v8190;

    // 0x1808fbf24: mov r10, rdi
    r10 = v8190;

    // 0x1808fbf27: sub r10, r14
    r10 = t76;

    // 0x1808fbf2a: imul r10, r8
    r10 = v8214;

    // 0x1808fbf2e: imul r15, r8
    r15 = v8099;

    // 0x1808fbf36: imul rax, r8
    rax = v8204;

    // 0x1808fbf4b: mov r14, rcx
    r14 = v8180;

    // 0x1808fbf7a: add rdi, rax
    rdi = v8190;

    // 0x1808fbf7d: mov r15, qword ptr [rbp - 0x10]
    r15 = v6134;

    // 0x1808fbf81: mov rsi, r15
    rsi = v8325;

    // 0x1808fbf84: imul rsi, rdi
    rsi = v8317;

    // 0x1808fbf88: add r8, rax
    r8 = v8285;

    // 0x1808fbf98: mov rax, qword ptr [rbp - 0xe8]
    rax = v7531;

    // 0x1808fbf9f: add rax, rsi
    rax = v8329;

    // 0x1808fbfa2: mov rbx, qword ptr [rbp - 0x28]
    rbx = v7081;

    // 0x1808fbfa6: imul r8, rbx
    r8 = v8352;

    // 0x1808fbfb7: imul rdi, r13
    rdi = v8403;

    // 0x1808fbfd3: mov r9, qword ptr [rbp - 0x48]
    r9 = v6450;

    // 0x1808fbfd7: sub rsi, r9
    rsi = v8428;

    // 0x1808fbfe4: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6463;

    // 0x1808fbfe8: sbb r8, rdi
    r8 = v8456;

    // 0x1808fc009: imul rcx, rbx
    rcx = v8470;

    // 0x1808fc00d: add rcx, r9
    rcx = v8492;

    // 0x1808fc021: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6238;

    // 0x1808fc025: mov r8, rdi
    r8 = v8534;

    // 0x1808fc032: xor r8, rax
    r8 = v8538;

    // 0x1808fc039: mov rcx, r8
    rcx = v8547;

    // 0x1808fc040: mov rsi, r8
    rsi = v8547;

    // 0x1808fc04a: mov r9, rdi
    r9 = v8534;

    // 0x1808fc04d: mov r13, rdi
    r13 = v8534;

    // 0x1808fc05a: xor r9, rbx
    r9 = v8580;

    // 0x1808fc061: mov rcx, r9
    rcx = v8589;

    // 0x1808fc068: mov rdi, r9
    rdi = v8589;

    // 0x1808fc080: mov r8, r13
    r8 = v8578;

    // 0x1808fc08d: xor r8, r9
    r8 = v8642;

    // 0x1808fc094: mov rcx, r8
    rcx = v8651;

    // 0x1808fc09b: mov rax, r8
    rax = v8651;

    // 0x1808fc0af: mov r8, r13
    r8 = v8578;

    // 0x1808fc0bc: xor r8, r9
    r8 = v8700;

    // 0x1808fc0c3: mov rcx, r8
    rcx = v8709;

    // 0x1808fc0ca: mov rbx, r8
    rbx = v8709;

    // 0x1808fc0d1: shr rbx, cl
    rbx = v8724;

    // 0x1808fc117: mov r8, r13
    r8 = v8578;

    // 0x1808fc124: xor r8, r9
    r8 = v8820;

    // 0x1808fc12b: mov rcx, r8
    rcx = v8829;

    // 0x1808fc132: mov r12, r8
    r12 = v8829;

    // 0x1808fc17c: sub r8, rax
    r8 = v8932;

    // 0x1808fc17f: imul r8, rcx
    r8 = v8934;

    // 0x1808fc183: mov r12, qword ptr [rbp - 0xb8]
    r12 = v6575;

    // 0x1808fc18a: mov rcx, r12
    rcx = v8946;

    // 0x1808fc19d: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v6515;

    // 0x1808fc1a4: mov r9, rsi
    r9 = v8967;

    // 0x1808fc1a7: sub r9, r12
    r9 = v8969;

    // 0x1808fc1ae: mov rbx, r12
    rbx = v8946;

    // 0x1808fc1cf: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6383;

    // 0x1808fc1dd: or rsi, r9
    rsi = v8995;

    // 0x1808fc1ea: mov rbx, rsi
    rbx = v9064;

    // 0x1808fc1ed: xor rbx, r9
    rbx = v9071;

    // 0x1808fc1f4: mov rcx, rbx
    rcx = v9082;

    // 0x1808fc1fb: mov rdx, rbx
    rdx = v9082;

    // 0x1808fc21a: mov r10, rsi
    r10 = v9064;

    // 0x1808fc21d: xor r10, r9
    r10 = v9133;

    // 0x1808fc224: mov rcx, r10
    rcx = v9144;

    // 0x1808fc22b: mov rbx, r10
    rbx = v9144;

    // 0x1808fc23c: add r8, rax
    r8 = v8942;

    // 0x1808fc24f: mov r12, qword ptr [rbp - 0x38]
    r12 = v6202;

    // 0x1808fc253: mov r14, r12
    r14 = v9209;

    // 0x1808fc256: xor r14, r9
    r14 = v9207;

    // 0x1808fc25d: mov rcx, r14
    rcx = v9220;

    // 0x1808fc264: mov rax, r14
    rax = v9220;

    // 0x1808fc28c: mov r14, r12
    r14 = v9209;

    // 0x1808fc28f: xor r14, rbx
    r14 = v9270;

    // 0x1808fc296: mov rcx, r14
    rcx = v9281;

    // 0x1808fc29d: mov r9, r14
    r9 = v9281;

    // 0x1808fc2bb: mov r14, r12
    r14 = v9209;

    // 0x1808fc2be: mov rdi, r12
    rdi = v9209;

    // 0x1808fc2c1: xor r14, rbx
    r14 = v9328;

    // 0x1808fc2c8: mov rcx, r14
    rcx = v9341;

    // 0x1808fc2cf: mov r12, r14
    r12 = v9341;

    // 0x1808fc300: mov r10, r9
    r10 = v9406;

    // 0x1808fc314: mov rbx, rdi
    rbx = v9332;

    // 0x1808fc317: xor rbx, r9
    rbx = v9426;

    // 0x1808fc31e: mov rcx, rbx
    rcx = v9437;

    // 0x1808fc325: mov r14, rbx
    r14 = v9437;

    // 0x1808fc362: mov rbx, rsi
    rbx = v9064;

    // 0x1808fc365: xor rbx, r9
    rbx = v9522;

    // 0x1808fc36c: mov rcx, rbx
    rcx = v9533;

    // 0x1808fc373: mov r14, rbx
    r14 = v9533;

    // 0x1808fc37d: mov rcx, qword ptr [rbp - 0x98]
    rcx = v8122;

    // 0x1808fc384: mov rdi, qword ptr [rbp - 0x40]
    rdi = v8152;

    // 0x1808fc388: mov r10, qword ptr [rbp - 0x68]
    r10 = v8226;

    // 0x1808fc3c3: mov r9, rsi
    r9 = v9064;

    // 0x1808fc3c6: xor r9, rdi
    r9 = v9643;

    // 0x1808fc3cd: mov rcx, r9
    rcx = v9654;

    // 0x1808fc3d4: mov r11, r9
    r11 = v9654;

    // 0x1808fc40f: mov r9, rsi
    r9 = v9064;

    // 0x1808fc412: xor r9, rdi
    r9 = v9733;

    // 0x1808fc419: mov rcx, r9
    rcx = v9744;

    // 0x1808fc420: mov r11, r9
    r11 = v9744;

    // 0x1808fc460: imul r13, rcx
    r13 = v9251;

    // 0x1808fc46e: mov r12, qword ptr [rbp - 0x70]
    r12 = v6370;

    // 0x1808fc472: mov rdi, r12
    rdi = v9858;

    // 0x1808fc475: xor rdi, rdx
    rdi = t77;

    // 0x1808fc478: imul rdi, rdx
    rdi = t78;

    // 0x1808fc47c: mov rcx, rdi
    rcx = v9869;

    // 0x1808fc47f: shr rcx, 0x3c
    rcx = t79;

    // 0x1808fc483: mov rax, rdi
    rax = v9869;

    // 0x1808fc486: shr rax, 0x20
    rax = t80;

    // 0x1808fc48a: shr rax, cl
    rax = t81;

    // 0x1808fc490: xor rax, rdi
    rax = t82;

    // 0x1808fc493: imul rax, rdx
    rax = t83;

    // 0x1808fc4a1: mov rdi, r12
    rdi = v9858;

    // 0x1808fc4a4: xor rdi, rdx
    rdi = t84;

    // 0x1808fc4a7: imul rdi, rdx
    rdi = t85;

    // 0x1808fc4ab: mov rcx, rdi
    rcx = v9928;

    // 0x1808fc4ae: shr rcx, 0x3c
    rcx = t86;

    // 0x1808fc4b2: mov r8, rdi
    r8 = v9928;

    // 0x1808fc4b5: shr r8, 0x20
    r8 = t87;

    // 0x1808fc4b9: shr r8, cl
    r8 = t88;

    // 0x1808fc4bc: xor r8, rdi
    r8 = t89;

    // 0x1808fc4bf: imul r8, rdx
    r8 = t90;

    // 0x1808fc4c3: xor r8, rax
    r8 = t91;

    // 0x1808fc4d0: xor rdx, r8
    rdx = t92;

    // 0x1808fc4dd: mov r9, r12
    r9 = v9858;

    // 0x1808fc4e0: xor r9, r8
    r9 = t93;

    // 0x1808fc4e3: imul r9, r8
    r9 = t94;

    // 0x1808fc4e7: mov rcx, r9
    rcx = v9995;

    // 0x1808fc4ea: shr rcx, 0x3c
    rcx = t95;

    // 0x1808fc4ee: mov rdi, r9
    rdi = v9995;

    // 0x1808fc4f1: shr rdi, 0x20
    rdi = t96;

    // 0x1808fc4f5: shr rdi, cl
    rdi = t97;

    // 0x1808fc4f8: xor rdi, r9
    rdi = t98;

    // 0x1808fc4fb: imul rdi, r8
    rdi = t99;

    // 0x1808fc4ff: xor rdi, rax
    rdi = t100;

    // 0x1808fc50c: mov r9, r12
    r9 = v9858;

    // 0x1808fc50f: mov r10, r12
    r10 = v9858;

    // 0x1808fc512: xor r9, r8
    r9 = t101;

    // 0x1808fc515: imul r9, r8
    r9 = t102;

    // 0x1808fc519: mov rcx, r9
    rcx = v10055;

    // 0x1808fc51c: shr rcx, 0x3c
    rcx = t103;

    // 0x1808fc520: mov r11, r9
    r11 = v10055;

    // 0x1808fc523: shr r11, 0x20
    r11 = t104;

    // 0x1808fc527: shr r11, cl
    r11 = t105;

    // 0x1808fc534: xor rcx, rdi
    rcx = t106;

    // 0x1808fc537: or rcx, rdx
    rcx = t107;

    // 0x1808fc53a: xor r11, r9
    r11 = t108;

    // 0x1808fc53d: imul r11, r8
    r11 = t109;

    // 0x1808fc541: xor r11, rax
    r11 = t110;

    // 0x1808fc54e: xor rdi, r11
    rdi = t111;

    // 0x1808fc551: mov r14, qword ptr [rbp - 0x28]
    r14 = v7081;

    // 0x1808fc558: mov r15, qword ptr [rbp - 0x60]
    r15 = v8180;

    // 0x1808fc573: imul r12, rdx
    r12 = v10142;

    // 0x1808fc57a: or rdi, rcx
    rdi = t112;

    // 0x1808fc57d: sete r8b
    r8 = t113;

    // 0x1808fc581: mov r11, r8
    r11 = v10181;

    // 0x1808fc58e: mov r8, r10
    r8 = v10046;

    // 0x1808fc591: xor r8, rdi
    r8 = t114;

    // 0x1808fc594: imul r8, rdi
    r8 = t115;

    // 0x1808fc598: mov rcx, r8
    rcx = v10196;

    // 0x1808fc59b: shr rcx, 0x3c
    rcx = t116;

    // 0x1808fc59f: mov r9, r8
    r9 = v10196;

    // 0x1808fc5a2: shr r9, 0x20
    r9 = t117;

    // 0x1808fc5a6: shr r9, cl
    r9 = t118;

    // 0x1808fc5a9: and r11d, r14d
    r11 = t119;

    // 0x1808fc5ac: mov rdx, r11
    rdx = v10226;

    // 0x1808fc5b3: xor r9, r8
    r9 = t120;

    // 0x1808fc5b6: imul r9, rdi
    r9 = t121;

    // 0x1808fc5ba: xor r9, rax
    r9 = t122;

    // 0x1808fc5bd: sub r9, r13
    r9 = t123;

    // 0x1808fc5c0: sub r9, r12
    r9 = t124;

    // 0x1808fc5cd: add r10, r9
    r10 = t125;

    // 0x1808fc5da: mov rax, qword ptr [rbp - 0xe0]
    rax = v6502;

    // 0x1808fc5e1: mov r9, rax
    r9 = v10292;

    // 0x1808fc5e4: xor r9, r8
    r9 = v10290;

    // 0x1808fc5eb: mov rcx, r9
    rcx = v10303;

    // 0x1808fc5f2: mov r11, r9
    r11 = v10303;

    // 0x1808fc606: mov r14, rax
    r14 = v10292;

    // 0x1808fc609: xor r14, rbx
    r14 = v10332;

    // 0x1808fc610: mov rcx, r14
    rcx = v10343;

    // 0x1808fc617: mov rdi, r14
    rdi = v10343;

    // 0x1808fc649: mov r11, rax
    r11 = v10292;

    // 0x1808fc64c: xor r11, r9
    r11 = v10410;

    // 0x1808fc653: mov rcx, r11
    rcx = v10421;

    // 0x1808fc65a: mov rbx, r11
    rbx = v10421;

    // 0x1808fc67b: imul r10, rdx
    r10 = t126;

    // 0x1808fc67f: mov rdx, r15
    rdx = v10131;

    // 0x1808fc685: mov r9, qword ptr [rbp - 0x18]
    r9 = v6104;

    // 0x1808fc696: lea rdx, [r12 + r10]
    rdx = t127;

    // 0x1808fc69a: add rdx, r13
    rdx = t128;

    // 0x1808fc6a7: sub r11, rdx
    r11 = t129;

    // 0x1808fc6aa: imul r11, rbx
    r11 = v10521;

    // 0x1808fc6c2: mov r14, rax
    r14 = v10292;

    // 0x1808fc6c5: xor r14, r9
    r14 = v10549;

    // 0x1808fc6cc: mov rcx, r14
    rcx = v10560;

    // 0x1808fc6d3: mov r15, r14
    r15 = v10560;

    // 0x1808fc703: xor rax, r9
    rax = v10626;

    // 0x1808fc70a: mov rcx, rax
    rcx = v10635;

    // 0x1808fc711: mov r15, rax
    r15 = v10635;

    // 0x1808fc731: sub r15, r10
    r15 = t130;

    // 0x1808fc734: sub r15, r11
    r15 = t131;

    // 0x1808fc741: add rax, r15
    rax = t132;

    // 0x1808fc744: add rdx, qword ptr [rbp - 0x118]
    rdx = t133;

    // 0x1808fc74b: add rdx, r11
    rdx = t134;

    // 0x1808fc75c: add rdx, rcx
    rdx = t135;

    // 0x1808fc75f: mov r9, rdx
    r9 = v10755;

    // 0x1808fc76c: mov r8, rsi
    r8 = v9064;

    // 0x1808fc76f: xor r8, rdi
    r8 = v10765;

    // 0x1808fc776: mov rcx, r8
    rcx = v10776;

    // 0x1808fc77d: mov rdx, r8
    rdx = v10776;

    // 0x1808fc78c: add r9, rcx
    r9 = t136;

    // 0x1808fc78f: add r9, rax
    r9 = v10807;

    // 0x1808fc7a7: xor rsi, rdi
    rsi = v10845;

    // 0x1808fc7ae: mov rcx, rsi
    rcx = v10854;

    // 0x1808fc7b5: mov rax, rsi
    rax = v10854;

    // 0x1808fc7ea: mov rdx, r9
    rdx = v10912;

    // 0x1808fc7ed: mov r8, qword ptr [rbp - 0x78]
    r8 = v6344;

    // 0x1808fc7f4: add rdx, rdx
    rdx = v10935;

    // 0x1808fc7f7: lea rcx, [r9 + r8]
    rcx = v10912;

    // 0x1808fc7fb: mov rsi, rcx
    rsi = v10950;

    // 0x1808fc7fe: sub rcx, rdx
    rcx = v10950;

    // 0x1808fc801: mov rdi, r8
    rdi = v10933;

    // 0x1808fc811: mov r15, rdi
    r15 = v10966;

    // 0x1808fc81e: mov rdx, r8
    rdx = v10933;

    // 0x1808fc825: mov r10, rdx
    r10 = v10995;

    // 0x1808fc82c: mov rdi, r9
    rdi = v10912;

    // 0x1808fc833: mov r11, r8
    r11 = v10933;

    // 0x1808fc836: mov r12, r8
    r12 = v10933;

    // 0x1808fc841: mov rdx, r9
    rdx = v10912;

    // 0x1808fc863: mov r8, qword ptr [rbp - 0x58]
    r8 = v8245;

    // 0x1808fc867: mov rsi, qword ptr [rbp - 0x98]
    rsi = v8122;

    // 0x1808fc879: mov rcx, rdi
    rcx = v11125;

    // 0x1808fc87c: sub rcx, r12
    rcx = v11132;

    // 0x1808fc87f: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9834;

    // 0x1808fc883: imul rcx, rsi
    rcx = v11134;

    // 0x1808fc887: mov r13, qword ptr [rbp - 0x28]
    r13 = v10226;

    // 0x1808fc88b: or r13, qword ptr [rbp - 0x48]
    r13 = t137;

    // 0x1808fc88f: mov r8, qword ptr [rbp - 0x70]
    r8 = v6370;

    // 0x1808fc893: mov rdx, r8
    rdx = v11157;

    // 0x1808fc896: sub rdx, r12
    rdx = v11159;

    // 0x1808fc899: sub rdx, rcx
    rdx = t138;

    // 0x1808fc89c: imul rdx, r13
    rdx = t139;

    // 0x1808fc8a0: add rdx, rcx
    rdx = t140;

    // 0x1808fc8a3: or rbx, qword ptr [rbp - 0x88]
    rbx = v10496;

    // 0x1808fc8aa: lea rcx, [rdx + r12]
    rcx = v11181;

    // 0x1808fc8ae: neg rdx
    rdx = t141;

    // 0x1808fc8b1: imul rdx, rbx
    rdx = v11198;

    // 0x1808fc8b5: mov r9, rbx
    r9 = v11189;

    // 0x1808fc8b8: add rdx, rcx
    rdx = t142;

    // 0x1808fc8c2: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6238;

    // 0x1808fc8d6: mov rcx, qword ptr [rbp - 0x188]
    rcx = v7185;

    // 0x1808fc8e6: or rbx, rcx
    rbx = v11237;

    // 0x1808fc8ff: mov rcx, qword ptr [rbp - 0x180]
    rcx = v7262;

    // 0x1808fc91a: or rbx, rcx
    rbx = v11307;

    // 0x1808fc91d: sub r8, rbx
    r8 = t143;

    // 0x1808fc920: mov r10, qword ptr [rbp - 0x30]
    r10 = v8890;

    // 0x1808fc924: mov rdx, r10
    rdx = v11336;

    // 0x1808fc927: or rdx, qword ptr [rbp - 0xa8]
    rdx = v8914;

    // 0x1808fc932: mov rcx, r8
    rcx = v11328;

    // 0x1808fc935: imul rcx, rdx
    rcx = v11358;

    // 0x1808fc939: mov rdx, r8
    rdx = v11328;

    // 0x1808fc93c: sub rdx, rcx
    rdx = t144;

    // 0x1808fc93f: add rcx, rbx
    rcx = t145;

    // 0x1808fc942: sub rdi, rcx
    rdi = t146;

    // 0x1808fc945: imul rdi, rsi
    rdi = v11382;

    // 0x1808fc949: add rcx, rdi
    rcx = t147;

    // 0x1808fc94c: sub rdx, rdi
    rdx = t148;

    // 0x1808fc94f: mov rsi, r13
    rsi = v11150;

    // 0x1808fc956: or rsi, r9
    rsi = t149;

    // 0x1808fc960: imul rdx, rsi
    rdx = t150;

    // 0x1808fc964: add rdx, rcx
    rdx = t151;

    // 0x1808fc985: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v6648;

    // 0x1808fc98c: mov rcx, rdi
    rcx = v11483;

    // 0x1808fc9a9: mov rcx, qword ptr [rbp - 0x168]
    rcx = v8384;

    // 0x1808fc9b0: mov rdx, qword ptr [rbp - 0x160]
    rdx = v8411;

    // 0x1808fc9cf: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v9500;

    // 0x1808fc9df: mov rcx, qword ptr [rbp - 0x68]
    rcx = v9621;

    // 0x1808fc9e3: or rcx, qword ptr [rbp - 0xc8]
    rcx = v9815;

    // 0x1808fc9ea: or rsi, qword ptr [rbp - 0x110]
    rsi = v6166;

    // 0x1808fc9f1: or rsi, r13
    rsi = v11150;

    // 0x1808fc9f4: or rsi, r9
    rsi = t152;

    // 0x1808fc9f7: or rsi, qword ptr [rbp - 0xd0]
    rsi = v11632;

    // 0x1808fc9fe: or rsi, rcx
    rsi = v11639;

    // 0x1808fca01: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6383;

    // 0x1808fca05: sub rcx, rax
    rcx = t153;

    // 0x1808fca08: imul rcx, rsi
    rcx = t154;

    // 0x1808fca0c: add rcx, rax
    rcx = t155;

    // 0x1808fca20: add rax, rax
    rax = v11688;

    // 0x1808fca2d: lea rcx, [r12 + r9]
    rcx = v11703;

    // 0x1808fca31: mov rsi, rcx
    rsi = v11705;

    // 0x1808fca34: sub rcx, rax
    rcx = v11705;

    // 0x1808fca46: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v6396;

    // 0x1808fca4d: imul r11, rdi
    r11 = t156;

    // 0x1808fca51: mov r8, r10
    r8 = v11336;

    // 0x1808fca62: mov r15, r8
    r15 = v11729;

    // 0x1808fca6d: imul rax, rdi
    rax = t157;

    // 0x1808fca7e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v11028;

    // 0x1808fca8b: mov r9, qword ptr [rbp - 0x18]
    r9 = v10995;

    // 0x1808fcabc: imul rdi, r14
    rdi = t158;

    // 0x1808fcac0: add rax, r8
    rax = v11743;

    // 0x1808fcac3: add rcx, rax
    rcx = t159;

    // 0x1808fcac6: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v8914;

    // 0x1808fcacd: imul rcx, rdx
    rcx = v11850;

    // 0x1808fcad1: sub r8, rcx
    r8 = t160;

    // 0x1808fcad4: add r8, rdi
    r8 = t161;

    // 0x1808fcad7: mov r9, qword ptr [rbp - 0x10]
    r9 = v9834;

    // 0x1808fcadb: or r13, r9
    r13 = t162;

    // 0x1808fcade: imul r13, r8
    r13 = t163;

    // 0x1808fcae2: add rax, qword ptr [rbp - 0xe0]
    rax = v11842;

    // 0x1808fcae9: add r15, r11
    r15 = v11723;

    // 0x1808fcaec: sub rax, rcx
    rax = t164;

    // 0x1808fcaef: add r15, rcx
    r15 = t165;

    // 0x1808fcaf2: sub rax, r13
    rax = t166;

    // 0x1808fcaf5: add r15, r13
    r15 = t167;

    // 0x1808fcaf8: mov r11, qword ptr [rbp - 0x58]
    r11 = v11210;

    // 0x1808fcafc: imul rax, r11
    rax = v11925;

    // 0x1808fcb00: add r15, rax
    r15 = t168;

    // 0x1808fcb03: mov r10, qword ptr [rbp - 0x30]
    r10 = v8890;

    // 0x1808fcb07: mov rax, r10
    rax = v11955;

    // 0x1808fcb0a: mov r8, qword ptr [rbp - 0x38]
    r8 = v6202;

    // 0x1808fcb12: mov r13, rax
    r13 = v11961;

    // 0x1808fcb2d: mov r14, qword ptr [rbp - 0xb0]
    r14 = v6648;

    // 0x1808fcb38: mov rsi, qword ptr [rbp - 0x170]
    rsi = v8302;

    // 0x1808fcb3f: add rcx, rsi
    rcx = v11977;

    // 0x1808fcb6f: add rcx, rsi
    rcx = v12013;

    // 0x1808fcb72: add rdi, rax
    rdi = v11993;

    // 0x1808fcb75: imul rdi, rdx
    rdi = v12025;

    // 0x1808fcb79: mov r14, rdx
    r14 = v11858;

    // 0x1808fcb7f: add r8, rax
    r8 = v12039;

    // 0x1808fcb82: mov rdx, r9
    rdx = v11880;

    // 0x1808fcb85: mov r12, r9
    r12 = v11880;

    // 0x1808fcb88: imul rdx, r8
    rdx = v12047;

    // 0x1808fcba6: imul rsi, qword ptr [rbp - 0x48]
    rsi = v12081;

    // 0x1808fcbb4: add r13, qword ptr [rbp - 0xe8]
    r13 = v7531;

    // 0x1808fcbbb: add r13, rdi
    r13 = v12033;

    // 0x1808fcbbe: mov rcx, r8
    rcx = v12047;

    // 0x1808fcbc7: imul rax, qword ptr [rbp - 0x28]
    rax = t169;

    // 0x1808fcbcc: sub rcx, rax
    rcx = t170;

    // 0x1808fcbcf: add r13, rax
    r13 = t171;

    // 0x1808fcbd2: imul rcx, r11
    rcx = v12163;

    // 0x1808fcbd6: add r13, rcx
    r13 = t172;

    // 0x1808fcbd9: mov rax, r10
    rax = v11955;

    // 0x1808fcbfc: add rax, rbx
    rax = v11321;

    // 0x1808fcc05: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v6515;

    // 0x1808fcc10: add rcx, r9
    rcx = v12217;

    // 0x1808fcc13: add rdx, r9
    rdx = v12217;

    // 0x1808fcc16: add r9, qword ptr [rbp - 0x100]
    r9 = v12217;

    // 0x1808fcc1d: imul rcx, r14
    rcx = v12238;

    // 0x1808fcc2e: add rax, rdx
    rax = v12290;

    // 0x1808fcc31: sub r9, rdx
    r9 = v12282;

    // 0x1808fcc34: mov rbx, qword ptr [rbp - 0x90]
    rbx = v11423;

    // 0x1808fcc3f: add r9, rax
    r9 = v12294;

    // 0x1808fcc50: mov r8, qword ptr [rbp - 0x80]
    r8 = v6411;

    // 0x1808fcc58: mov rax, r10
    rax = v11955;

    // 0x1808fcc69: mov rcx, rax
    rcx = v12336;

    // 0x1808fcc70: add rcx, rdx
    rcx = v12330;

    // 0x1808fcc7d: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6344;

    // 0x1808fcc84: add rdx, rdx
    rdx = v12360;

    // 0x1808fcc91: add rsi, rdi
    rsi = v12375;

    // 0x1808fcc94: mov r10, rsi
    r10 = v12377;

    // 0x1808fcc97: sub rsi, rdx
    rsi = v12377;

    // 0x1808fccaf: mov r11, qword ptr [rbp - 0x40]
    r11 = v11028;

    // 0x1808fccc1: mov r12, qword ptr [rbp - 0x18]
    r12 = v10995;

    // 0x1808fccee: add rsi, rdx
    rsi = v12484;

    // 0x1808fcd0d: add rsi, rax
    rsi = v12488;

    // 0x1808fcd10: add r8, rax
    r8 = v12498;

    // 0x1808fcd13: imul rsi, r14
    rsi = v12508;

    // 0x1808fcd17: add rcx, rsi
    rcx = v12524;

    // 0x1808fcd1d: mov rax, qword ptr [rbp - 0x10]
    rax = v9834;

    // 0x1808fcd21: or rax, rbx
    rax = t173;

    // 0x1808fcd28: imul r8, rax
    r8 = t174;

    // 0x1808fcd2c: add r8, rcx
    r8 = t175;

    // 0x1808fcd33: mov rax, qword ptr [rbp - 0x110]
    rax = v6166;

    // 0x1808fcd3a: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v11591;

    // 0x1808fcd49: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v9815;

    // 0x1808fcd64: or rax, rbx
    rax = v12310;

    // 0x1808fcd67: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v6424;

    // 0x1808fcd6e: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v6575;

    // 0x1808fcd75: sub rcx, rdx
    rcx = v12655;

    // 0x1808fcd7c: add rax, rdx
    rax = v12657;

    // 0x1808fcd8d: mov r8, qword ptr [rbp - 0x1b0]
    r8 = v6437;

    // 0x1808fcd98: mov rdi, qword ptr [rbp - 0x30]
    rdi = v8890;

    // 0x1808fcdaa: mov rcx, rdi
    rcx = v12691;

    // 0x1808fcdb1: add rcx, rsi
    rcx = v12685;

    // 0x1808fcdbe: mov r12, qword ptr [rbp - 0x78]
    r12 = v6344;

    // 0x1808fcdc2: mov rsi, r12
    rsi = v12713;

    // 0x1808fcdc8: add rsi, rsi
    rsi = v12717;

    // 0x1808fcdcb: add r12, r10
    r12 = v12711;

    // 0x1808fcdce: mov r11, r12
    r11 = v12732;

    // 0x1808fcdd1: sub r12, rsi
    r12 = v12732;

    // 0x1808fcde4: mov rdx, r12
    rdx = v12759;

    // 0x1808fcdef: mov r12, qword ptr [rbp - 0x40]
    r12 = v11028;

    // 0x1808fce08: mov r12, qword ptr [rbp - 0x190]
    r12 = v6069;

    // 0x1808fce0f: mov r10, qword ptr [rbp - 0x60]
    r10 = v10815;

    // 0x1808fce17: mov r10, qword ptr [rbp - 0x88]
    r10 = v11212;

    // 0x1808fce23: mov r10, qword ptr [rbp - 0x70]
    r10 = v11445;

    // 0x1808fce2c: mov r10, qword ptr [rbp - 0x50]
    r10 = v11667;

    // 0x1808fce50: mov r9, qword ptr [rbp - 0x80]
    r9 = v12568;

    // 0x1808fce64: mov rax, qword ptr [rbp - 0x18]
    rax = v10995;

    // 0x1808fce79: mov rdx, rax
    rdx = v12959;

    // 0x1808fce8a: add rax, rsi
    rax = v12970;

    // 0x1808fce9f: add rax, rdi
    rax = v12974;

    // 0x1808fcea2: add r8, rdi
    r8 = v12984;

    // 0x1808fcea5: mov r15, qword ptr [rbp - 0xa8]
    r15 = v8914;

    // 0x1808fceac: imul rax, r15
    rax = v12992;

    // 0x1808fceb0: add rcx, rax
    rcx = v13010;

    // 0x1808fceb6: mov rbx, qword ptr [rbp - 0x38]
    rbx = v12546;

    // 0x1808fceba: imul r8, rbx
    r8 = t176;

    // 0x1808fcebe: add r8, rcx
    r8 = t177;

    // 0x1808fcec9: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v6476;

    // 0x1808fced0: mov r8, qword ptr [rbp - 0x1a8]
    r8 = v7350;

    // 0x1808fced7: sub rdi, r8
    rdi = v13055;

    // 0x1808fceda: mov rcx, rdi
    rcx = v13059;

    // 0x1808fcee6: mov r9, qword ptr [rbp - 0x140]
    r9 = v10912;

    // 0x1808fceed: sub r9, rax
    r9 = v13075;

    // 0x1808fcef0: imul r9, qword ptr [rbp - 0x10]
    r9 = v13077;

    // 0x1808fceff: mov r13, qword ptr [rbp - 0xb0]
    r13 = v6648;

    // 0x1808fcf0a: sub rdx, rax
    rdx = v13093;

    // 0x1808fcf1d: mov rdx, qword ptr [rbp - 0x98]
    rdx = v8122;

    // 0x1808fcf24: sub rdx, r8
    rdx = v13123;

    // 0x1808fcf27: add rax, r9
    rax = v13085;

    // 0x1808fcf2a: sub rdx, rcx
    rdx = v13125;

    // 0x1808fcf30: add r9, rcx
    r9 = v13085;

    // 0x1808fcf33: mov rcx, rdi
    rcx = v13059;

    // 0x1808fcf39: mov r11, qword ptr [rbp - 0x48]
    r11 = v10150;

    // 0x1808fcf3d: imul rsi, r11
    rsi = v13115;

    // 0x1808fcf4a: mov r10, qword ptr [rbp - 0x28]
    r10 = v10226;

    // 0x1808fcf4e: imul rdx, r10
    rdx = t178;

    // 0x1808fcf52: add rax, rdx
    rax = t179;

    // 0x1808fcf55: sub rcx, rdx
    rcx = t180;

    // 0x1808fcf58: mov r14, qword ptr [rbp - 0x58]
    r14 = v11210;

    // 0x1808fcf5c: imul rcx, r14
    rcx = v13219;

    // 0x1808fcf60: add rcx, rax
    rcx = t181;

    // 0x1808fcf79: mov r9, qword ptr [rbp - 0x108]
    r9 = v6489;

    // 0x1808fcf84: mov rdi, qword ptr [rbp - 0x30]
    rdi = v8890;

    // 0x1808fcf96: mov rax, rdi
    rax = v13264;

    // 0x1808fcf99: mov r8, rdi
    r8 = v13264;

    // 0x1808fcfa0: add rax, rdx
    rax = v13258;

    // 0x1808fcfb9: add rdi, rdx
    rdi = v13288;

    // 0x1808fcfcd: mov rdx, r9
    rdx = v13256;

    // 0x1808fcfd4: add rcx, r8
    rcx = v13312;

    // 0x1808fcfd7: add rdx, r8
    rdx = v13306;

    // 0x1808fcfda: imul rcx, r15
    rcx = v13326;

    // 0x1808fcfde: add rax, rcx
    rax = v13342;

    // 0x1808fcfe4: imul rdx, rbx
    rdx = t182;

    // 0x1808fcfe8: add rdx, rax
    rdx = t183;

    // 0x1808fcffd: mov rdx, qword ptr [rbp - 0x118]
    rdx = v6331;

    // 0x1808fd007: imul rax, r11
    rax = v13389;

    // 0x1808fd02a: mov rcx, qword ptr [rbp - 0x198]
    rcx = v8774;

    // 0x1808fd034: imul rax, r15
    rax = v13426;

    // 0x1808fd03b: mov rdx, rcx
    rdx = v13438;

    // 0x1808fd072: mov rax, qword ptr [rbp - 0x20]
    rax = v11340;

    // 0x1808fd076: imul r8, rax
    r8 = v13489;

    // 0x1808fd07a: imul rdx, rax
    rdx = v13481;

    // 0x1808fd08b: imul rax, qword ptr [rbp - 0x10]
    rax = v13503;

    // 0x1808fd0a0: imul rcx, r11
    rcx = v13525;

    // 0x1808fd0a7: mov rsi, r10
    rsi = v13205;

    // 0x1808fd0aa: imul rsi, rdx
    rsi = t184;

    // 0x1808fd0ae: sub rdx, rsi
    rdx = t185;

    // 0x1808fd0b1: mov rdi, rsi
    rdi = v13547;

    // 0x1808fd0b4: mov rsi, rdx
    rsi = v13551;

    // 0x1808fd0c1: add rdx, rsi
    rdx = t186;

    // 0x1808fd0c4: imul rdx, r14
    rdx = v13565;

    // 0x1808fd0c8: mov rsi, r8
    rsi = v13493;

    // 0x1808fd0d8: add rsi, rdi
    rsi = t187;

    // 0x1808fd0db: add rsi, rdx
    rsi = t188;

    // 0x1808fd0e8: add rax, rsi
    rax = t189;

    // 0x1808fd0eb: add rax, qword ptr [rbp - 0x60]
    rax = t190;

    // 0x1808fd0f6: pop rbp
    rbp = v5148;

    // 0x18040a70f: mov rsp, r12
    rsp = v12815;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v12830;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v12843;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v12856;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v11947;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v12183;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v12316;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v12902;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v12671;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v13036;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v13233;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v13366;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18040a71f: ret
    rsp = 0x7fff001ff100;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t191;
    *(uint8_t*)0x7fff001fee4e = t192;
    *(uint8_t*)0x7fff001fee4d = t193;
    *(uint8_t*)0x7fff001fee4c = t194;
    *(uint8_t*)0x7fff001fee4b = t195;
    *(uint8_t*)0x7fff001fee4a = t196;
    *(uint8_t*)0x7fff001fee49 = t197;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t198;
    *(uint8_t*)0x7fff001fee7e = t199;
    *(uint8_t*)0x7fff001fee7d = t200;
    *(uint8_t*)0x7fff001fee7c = t201;
    *(uint8_t*)0x7fff001fee7b = t202;
    *(uint8_t*)0x7fff001fee7a = t203;
    *(uint8_t*)0x7fff001fee79 = t204;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t205;
    *(uint8_t*)0x7fff001fee26 = t206;
    *(uint8_t*)0x7fff001fee25 = t207;
    *(uint8_t*)0x7fff001fee24 = t208;
    *(uint8_t*)0x7fff001fee23 = t209;
    *(uint8_t*)0x7fff001fee22 = t210;
    *(uint8_t*)0x7fff001fee21 = t211;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t212;
    *(uint8_t*)0x7fff001feebe = t213;
    *(uint8_t*)0x7fff001feebd = t214;
    *(uint8_t*)0x7fff001feebc = t215;
    *(uint8_t*)0x7fff001feebb = t216;
    *(uint8_t*)0x7fff001feeba = t217;
    *(uint8_t*)0x7fff001feeb9 = t218;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t219;
    *(uint8_t*)0x7fff001feec6 = t220;
    *(uint8_t*)0x7fff001feec5 = t221;
    *(uint8_t*)0x7fff001feec4 = t222;
    *(uint8_t*)0x7fff001feec3 = t223;
    *(uint8_t*)0x7fff001feec2 = t224;
    *(uint8_t*)0x7fff001feec1 = t225;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t226;
    *(uint8_t*)0x7fff001feee6 = t227;
    *(uint8_t*)0x7fff001feee5 = t228;
    *(uint8_t*)0x7fff001feee4 = t229;
    *(uint8_t*)0x7fff001feee3 = t230;
    *(uint8_t*)0x7fff001feee2 = t231;
    *(uint8_t*)0x7fff001feee1 = t232;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t233;
    *(uint8_t*)0x7fff001feefe = t234;
    *(uint8_t*)0x7fff001feefd = t235;
    *(uint8_t*)0x7fff001feefc = t236;
    *(uint8_t*)0x7fff001feefb = t237;
    *(uint8_t*)0x7fff001feefa = t238;
    *(uint8_t*)0x7fff001feef9 = t239;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t240;
    *(uint8_t*)0x7fff001fef0e = t241;
    *(uint8_t*)0x7fff001fef0d = t242;
    *(uint8_t*)0x7fff001fef0c = t243;
    *(uint8_t*)0x7fff001fef0b = t244;
    *(uint8_t*)0x7fff001fef0a = t245;
    *(uint8_t*)0x7fff001fef09 = t246;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t247;
    *(uint8_t*)0x7fff001fef36 = t248;
    *(uint8_t*)0x7fff001fef35 = t249;
    *(uint8_t*)0x7fff001fef34 = t250;
    *(uint8_t*)0x7fff001fef33 = t251;
    *(uint8_t*)0x7fff001fef32 = t252;
    *(uint8_t*)0x7fff001fef31 = t253;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t254;
    *(uint8_t*)0x7fff001fef66 = t255;
    *(uint8_t*)0x7fff001fef65 = t256;
    *(uint8_t*)0x7fff001fef64 = t257;
    *(uint8_t*)0x7fff001fef63 = t258;
    *(uint8_t*)0x7fff001fef62 = t259;
    *(uint8_t*)0x7fff001fef61 = t260;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t261;
    *(uint8_t*)0x7fff001fef7e = t262;
    *(uint8_t*)0x7fff001fef7d = t263;
    *(uint8_t*)0x7fff001fef7c = t264;
    *(uint8_t*)0x7fff001fef7b = t265;
    *(uint8_t*)0x7fff001fef7a = t266;
    *(uint8_t*)0x7fff001fef79 = t267;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t268;
    *(uint8_t*)0x7fff001fefbe = t269;
    *(uint8_t*)0x7fff001fefbd = t270;
    *(uint8_t*)0x7fff001fefbc = t271;
    *(uint8_t*)0x7fff001fefbb = t272;
    *(uint8_t*)0x7fff001fefba = t273;
    *(uint8_t*)0x7fff001fefb9 = t274;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803983ca: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1813fedeb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1813fedfc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180e94dc4: push rbp
    *(uint8_t*)0x7fff001fee37 = t268;
    *(uint8_t*)0x7fff001fee36 = t269;
    *(uint8_t*)0x7fff001fee35 = t270;
    *(uint8_t*)0x7fff001fee34 = t271;
    *(uint8_t*)0x7fff001fee33 = t272;
    *(uint8_t*)0x7fff001fee32 = t273;
    *(uint8_t*)0x7fff001fee31 = t274;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180e94ddd: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v2796;

    // 0x180e94de9: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t275;
    *(uint8_t*)0x7fff001fed96 = t276;
    *(uint8_t*)0x7fff001fed95 = t277;
    *(uint8_t*)0x7fff001fed94 = t278;
    *(uint8_t*)0x7fff001fed93 = t279;
    *(uint8_t*)0x7fff001fed92 = t280;
    *(uint8_t*)0x7fff001fed91 = t281;
    *(uint64_t*)0x7fff001fed90 = v2809;

    // 0x180e94e17: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xd2003245fad7a975;

    // 0x180e94e2a: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xd2003245fad7a976;

    // 0x180e94e7d: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t282;
    *(uint8_t*)0x7fff001fedc6 = t283;
    *(uint8_t*)0x7fff001fedc5 = t284;
    *(uint8_t*)0x7fff001fedc4 = t285;
    *(uint8_t*)0x7fff001fedc3 = t286;
    *(uint8_t*)0x7fff001fedc2 = t287;
    *(uint8_t*)0x7fff001fedc1 = t288;
    *(uint64_t*)0x7fff001fedc0 = v2939;

    // 0x180e94e89: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t289;
    *(uint8_t*)0x7fff001fedbe = t290;
    *(uint8_t*)0x7fff001fedbd = t291;
    *(uint8_t*)0x7fff001fedbc = t292;
    *(uint8_t*)0x7fff001fedbb = t293;
    *(uint8_t*)0x7fff001fedba = t294;
    *(uint8_t*)0x7fff001fedb9 = t295;
    *(uint64_t*)0x7fff001fedb8 = v2952;

    // 0x180e94e95: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t296;
    *(uint8_t*)0x7fff001fedb6 = t297;
    *(uint8_t*)0x7fff001fedb5 = t298;
    *(uint8_t*)0x7fff001fedb4 = t299;
    *(uint8_t*)0x7fff001fedb3 = t300;
    *(uint8_t*)0x7fff001fedb2 = t301;
    *(uint8_t*)0x7fff001fedb1 = t302;
    *(uint64_t*)0x7fff001fedb0 = v2965;

    // 0x180e94ea1: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2978;

    // 0x180e94ead: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t303;
    *(uint8_t*)0x7fff001fedae = t304;
    *(uint8_t*)0x7fff001fedad = t305;
    *(uint8_t*)0x7fff001fedac = t306;
    *(uint8_t*)0x7fff001fedab = t307;
    *(uint8_t*)0x7fff001fedaa = t308;
    *(uint8_t*)0x7fff001feda9 = t309;
    *(uint64_t*)0x7fff001feda8 = v2991;

    // 0x180e94ebc: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t310;
    *(uint8_t*)0x7fff001feda6 = t311;
    *(uint8_t*)0x7fff001feda5 = t312;
    *(uint8_t*)0x7fff001feda4 = t313;
    *(uint8_t*)0x7fff001feda3 = t314;
    *(uint8_t*)0x7fff001feda2 = t315;
    *(uint8_t*)0x7fff001feda1 = t316;
    *(uint64_t*)0x7fff001feda0 = v3004;

    // 0x180e94ecb: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v3017;

    // 0x180e94eda: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v3030;

    // 0x180e94ee9: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v3043;

    // 0x180e94ef8: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t317;
    *(uint8_t*)0x7fff001fedd6 = t318;
    *(uint8_t*)0x7fff001fedd5 = t319;
    *(uint8_t*)0x7fff001fedd4 = t320;
    *(uint8_t*)0x7fff001fedd3 = t321;
    *(uint8_t*)0x7fff001fedd2 = t322;
    *(uint8_t*)0x7fff001fedd1 = t323;
    *(uint64_t*)0x7fff001fedd0 = v3056;

    // 0x180e94f06: mov qword ptr [rdx + rax], rdi
    *(uint64_t*)0x7fff001ff098 = v2931;

    // 0x180e94f42: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3133;

    // 0x180e94fba: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3250;

    // 0x180e94ff6: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3314;

    // 0x180e95032: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3378;

    // 0x180e9506e: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3442;

    // 0x180e950aa: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3506;

    // 0x180e950e6: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3570;

    // 0x180e95149: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2868;

    // 0x180e95201: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3634;

    // 0x180e95279: cmp r13, rax
    *(bytes<0>*)<sym> = 0x14f5d18d2d7c1ae;

    // 0x180e95306: cmp r13, rcx
    *(bytes<0>*)<sym> = t324;

    // 0x180e95309: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t325;
    *(uint8_t*)0x7fff001fee2f = t325;

    // 0x180e95346: cmp r13, rcx
    *(bytes<0>*)<sym> = t326;

    // 0x180e9534d: mov byte ptr [rbp - 2], r13b
    *(uint8_t*)0x7fff001fee2e = t327;
    *(uint8_t*)0x7fff001fee2e = t327;

    // 0x180e9538a: cmp rbx, rcx
    *(bytes<0>*)<sym> = t328;

    // 0x180e9539b: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4362;

    // 0x180e953e5: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v4166;

    // 0x180e953f9: mov eax, r13d
    *(bytes<0>*)<sym> = t329;

    // 0x180e95406: movzx eax, al
    *(bytes<0>*)<sym> = t330;
    *(bytes<0>*)<sym> = t331;

    // 0x180e95428: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fee40 = v4526;

    // 0x180e9542c: mov qword ptr [r12 + 8], r15
    *(uint64_t*)0x7fff001fee48 = v4555;

    // 0x180e95457: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t332;
    *(uint8_t*)0x7fff001feebe = t333;
    *(uint8_t*)0x7fff001feebd = t334;
    *(uint8_t*)0x7fff001feebc = t335;
    *(uint8_t*)0x7fff001feebb = t336;
    *(uint8_t*)0x7fff001feeba = t337;
    *(uint8_t*)0x7fff001feeb9 = t338;
    *(uint64_t*)0x7fff001feeb8 = v4628;

    // 0x180e9546e: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t339;
    *(uint8_t*)0x7fff001feec6 = t340;
    *(uint8_t*)0x7fff001feec5 = t341;
    *(uint8_t*)0x7fff001feec4 = t342;
    *(uint8_t*)0x7fff001feec3 = t343;
    *(uint8_t*)0x7fff001feec2 = t344;
    *(uint8_t*)0x7fff001feec1 = t345;
    *(uint64_t*)0x7fff001feec0 = v4663;

    // 0x180e95488: mov qword ptr [r12 + 0xb8], rax
    *(uint64_t*)0x7fff001feef8 = v4698;

    // 0x180e954a2: mov qword ptr [r12 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v4733;

    // 0x180e954bb: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fef38 = v4768;

    // 0x180e954d8: mov qword ptr [r12 + 0x120], rax
    *(uint64_t*)0x7fff001fef60 = v4803;

    // 0x180e95522: movzx esi, dil
    *(bytes<0>*)<sym> = t346;
    *(bytes<0>*)<sym> = t347;

    // 0x180e95526: or esi, r10d
    *(bytes<0>*)<sym> = t348;

    // 0x180e9553a: mov qword ptr [r12 + 0x138], r15
    *(uint64_t*)0x7fff001fef78 = v4846;

    // 0x180e95542: mov qword ptr [r12 + 0x150], rax
    *(uint64_t*)0x7fff001fef90 = v4915;

    // 0x180e9554a: mov qword ptr [r12 + 0x158], r14
    *(uint64_t*)0x7fff001fef98 = v4923;

    // 0x180e9556a: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v4980;

    // 0x180e95583: mov qword ptr [r12 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v5015;

    // 0x180e9558f: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v5034;

    // 0x180e955b1: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v5058;

    // 0x180e955d1: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v5089;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v5152;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint128_t*)0x7fff001ff0c8 = 0x0;
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint8_t*)0x7fff001ff0c0 = 0x0;
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint128_t*)0x7fff001ff0b8 = 0x0;
    *(uint128_t*)0x7fff001ff0a8 = 0x0;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint8_t*)0x7fff001ff0a0 = 0x0;
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint128_t*)0x7fff001ff098 = 0x0;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint8_t*)0x7fff001ff090 = 0x0;
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint128_t*)0x7fff001ff088 = 0x0;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint8_t*)0x7fff001ff060 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x0;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t349;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v2415;
    *(uint8_t*)0x7fff001ff006 = v2416;
    *(uint8_t*)0x7fff001ff005 = v2417;
    *(uint8_t*)0x7fff001ff004 = v2418;
    *(uint8_t*)0x7fff001ff003 = v2419;
    *(uint8_t*)0x7fff001ff002 = v2420;
    *(uint8_t*)0x7fff001ff001 = v2421;
    *(uint8_t*)0x7fff001ff000 = v2422;
    *(uint8_t*)0x7fff001fefff = v2401;
    *(uint8_t*)0x7fff001feffe = v2402;
    *(uint8_t*)0x7fff001feffd = v2403;
    *(uint8_t*)0x7fff001feffc = v2404;
    *(uint8_t*)0x7fff001feffb = v2405;
    *(uint8_t*)0x7fff001feffa = v2406;
    *(uint8_t*)0x7fff001feff9 = v2407;
    *(uint128_t*)0x7fff001feff8 = v5568;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t350;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v2365;
    *(uint8_t*)0x7fff001fefe6 = v2366;
    *(uint8_t*)0x7fff001fefe5 = v2367;
    *(uint8_t*)0x7fff001fefe4 = v2368;
    *(uint8_t*)0x7fff001fefe3 = v2369;
    *(uint8_t*)0x7fff001fefe2 = v2370;
    *(uint8_t*)0x7fff001fefe1 = v2371;
    *(uint8_t*)0x7fff001fefdf = v2346;
    *(uint8_t*)0x7fff001fefde = v2347;
    *(uint8_t*)0x7fff001fefdd = v2348;
    *(uint8_t*)0x7fff001fefdc = v2349;
    *(uint8_t*)0x7fff001fefdb = v2350;
    *(uint8_t*)0x7fff001fefda = v2351;
    *(uint8_t*)0x7fff001fefd9 = v2352;
    *(uint128_t*)0x7fff001fefd8 = v5629;
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t351;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2316;
    *(uint8_t*)0x7fff001fefc6 = v2317;
    *(uint8_t*)0x7fff001fefc5 = v2318;
    *(uint8_t*)0x7fff001fefc4 = v2319;
    *(uint8_t*)0x7fff001fefc3 = v2320;
    *(uint8_t*)0x7fff001fefc2 = v2321;
    *(uint8_t*)0x7fff001fefc1 = v2322;
    *(uint8_t*)0x7fff001fefbf = v4672;
    *(uint8_t*)0x7fff001fefbe = v4673;
    *(uint8_t*)0x7fff001fefbd = v4674;
    *(uint8_t*)0x7fff001fefbc = v4675;
    *(uint8_t*)0x7fff001fefbb = v4676;
    *(uint8_t*)0x7fff001fefba = v4677;
    *(uint8_t*)0x7fff001fefb9 = v4678;
    *(uint128_t*)0x7fff001fefb8 = v5690;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t352;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v4637;
    *(uint8_t*)0x7fff001fefb6 = v4638;
    *(uint8_t*)0x7fff001fefb5 = v4639;
    *(uint8_t*)0x7fff001fefb4 = v4640;
    *(uint8_t*)0x7fff001fefb3 = v4641;
    *(uint8_t*)0x7fff001fefb2 = v4642;
    *(uint8_t*)0x7fff001fefb1 = v4643;
    *(uint8_t*)0x7fff001fefaf = v2275;
    *(uint8_t*)0x7fff001fefae = v2276;
    *(uint8_t*)0x7fff001fefad = v2277;
    *(uint8_t*)0x7fff001fefac = v2278;
    *(uint8_t*)0x7fff001fefab = v2279;
    *(uint8_t*)0x7fff001fefaa = v2280;
    *(uint8_t*)0x7fff001fefa9 = v2281;
    *(uint128_t*)0x7fff001fefa8 = v5721;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;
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
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x7f;
    *(uint8_t*)0x7fff001fef8a = 0xff;
    *(uint8_t*)0x7fff001fef89 = 0xb6;
    *(uint128_t*)0x7fff001fef88 = 0x17fffb669;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t353;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v2165;
    *(uint8_t*)0x7fff001fef76 = v2166;
    *(uint8_t*)0x7fff001fef75 = v2167;
    *(uint8_t*)0x7fff001fef74 = v2168;
    *(uint8_t*)0x7fff001fef73 = v2169;
    *(uint8_t*)0x7fff001fef72 = v2170;
    *(uint8_t*)0x7fff001fef71 = v2171;
    *(uint8_t*)0x7fff001fef70 = v2172;
    *(uint8_t*)0x7fff001fef6f = v2146;
    *(uint8_t*)0x7fff001fef6e = v2147;
    *(uint8_t*)0x7fff001fef6d = v2148;
    *(uint8_t*)0x7fff001fef6c = v2149;
    *(uint8_t*)0x7fff001fef6b = v2150;
    *(uint8_t*)0x7fff001fef6a = v2151;
    *(uint8_t*)0x7fff001fef69 = v2152;
    *(uint128_t*)0x7fff001fef68 = v5842;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;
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
    *(uint128_t*)0x7fff001fef48 = 0x2;
    *(uint128_t*)0x7fff001fef38 = 0x3575d7cd56c99188;

    // 0x180f056cd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fef38 = v5987;

    // 0x180f056de: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff0d8 = v6008;

    // 0x1808fb7f9: push rbp
    *(uint8_t*)0x7fff001fef27 = t354;
    *(uint8_t*)0x7fff001fef26 = t355;
    *(uint8_t*)0x7fff001fef25 = t356;
    *(uint8_t*)0x7fff001fef24 = t357;
    *(uint8_t*)0x7fff001fef23 = t358;
    *(uint8_t*)0x7fff001fef22 = t359;
    *(uint8_t*)0x7fff001fef21 = t360;
    *(uint64_t*)0x7fff001fef20 = v5148;

    // 0x1808fb821: cmp r15, rax
    *(bytes<0>*)<sym> = 0x23bb6796535b089f;

    // 0x1808fb833: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd6d6623028aa56;

    // 0x1808fb839: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fef08 = v6104;

    // 0x1808fb84a: cmp r15, rax
    *(bytes<0>*)<sym> = 0x738af9feee4cc8aa;

    // 0x1808fb851: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fef10 = v6134;

    // 0x1808fb869: cmp r15, rax
    *(bytes<0>*)<sym> = 0x738af9feee4cc8a9;

    // 0x1808fb872: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6166;

    // 0x1808fb886: cmp r15, rax
    *(bytes<0>*)<sym> = 0x23bb6796535b08a0;

    // 0x1808fb8ae: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6147;

    // 0x1808fb8b9: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fef00 = v6238;

    // 0x1808fb8e3: cmp r10, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808fb8f4: mov qword ptr [rbp - 0x190], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xef;
    *(uint64_t*)0x7fff001fed90 = v6069;

    // 0x1808fb906: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fee0f = 0x6c;
    *(uint8_t*)0x7fff001fee0e = 0x5a;
    *(uint8_t*)0x7fff001fee0d = 0xde;
    *(uint8_t*)0x7fff001fee0c = 0x8f;
    *(uint8_t*)0x7fff001fee0b = 0x20;
    *(uint8_t*)0x7fff001fee0a = 0x5d;
    *(uint8_t*)0x7fff001fee09 = 0x17;
    *(uint64_t*)0x7fff001fee08 = v6331;

    // 0x1808fb911: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v6344;

    // 0x1808fb919: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x1;
    *(uint8_t*)0x7fff001fee33 = 0x7f;
    *(uint8_t*)0x7fff001fee32 = 0xff;
    *(uint8_t*)0x7fff001fee31 = 0xb6;
    *(uint64_t*)0x7fff001fee30 = v6357;

    // 0x1808fb924: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001feeb7 = t361;
    *(uint8_t*)0x7fff001feeb6 = t362;
    *(uint8_t*)0x7fff001feeb5 = t363;
    *(uint8_t*)0x7fff001feeb4 = t364;
    *(uint8_t*)0x7fff001feeb3 = t365;
    *(uint8_t*)0x7fff001feeb2 = t366;
    *(uint8_t*)0x7fff001feeb1 = t367;
    *(uint64_t*)0x7fff001feeb0 = v6370;

    // 0x1808fb92f: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001feed7 = t368;
    *(uint8_t*)0x7fff001feed6 = t369;
    *(uint8_t*)0x7fff001feed5 = t370;
    *(uint8_t*)0x7fff001feed4 = t371;
    *(uint8_t*)0x7fff001feed3 = t372;
    *(uint8_t*)0x7fff001feed2 = t373;
    *(uint8_t*)0x7fff001feed1 = t374;
    *(uint64_t*)0x7fff001feed0 = v6383;

    // 0x1808fb93a: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fed87 = t375;
    *(uint8_t*)0x7fff001fed86 = t376;
    *(uint8_t*)0x7fff001fed85 = t377;
    *(uint8_t*)0x7fff001fed84 = t378;
    *(uint8_t*)0x7fff001fed83 = t379;
    *(uint8_t*)0x7fff001fed82 = t380;
    *(uint8_t*)0x7fff001fed81 = t381;
    *(uint64_t*)0x7fff001fed80 = v6396;

    // 0x1808fb94f: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001feea0 = v6411;

    // 0x1808fb95a: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6424;

    // 0x1808fb968: mov qword ptr [rbp - 0x1b0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6437;

    // 0x1808fb976: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001feed8 = v6450;

    // 0x1808fb981: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001feef0 = v6463;

    // 0x1808fb98c: mov qword ptr [rbp - 0x1b8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6476;

    // 0x1808fb99a: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6489;

    // 0x1808fb9a8: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint64_t*)0x7fff001fee40 = v6502;

    // 0x1808fb9b3: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6515;

    // 0x1808fb9ba: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001feee8 = v6202;

    // 0x1808fb9dd: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v6575;

    // 0x1808fba28: mov qword ptr [rdx + rsi], rax
    *(uint8_t*)0x7fff001fedf7 = t375;
    *(uint8_t*)0x7fff001fedf6 = t376;
    *(uint8_t*)0x7fff001fedf5 = t377;
    *(uint8_t*)0x7fff001fedf4 = t378;
    *(uint8_t*)0x7fff001fedf3 = t379;
    *(uint8_t*)0x7fff001fedf2 = t380;
    *(uint8_t*)0x7fff001fedf1 = t381;
    *(uint64_t*)0x7fff001fedf0 = v6396;

    // 0x1808fba60: mov qword ptr [rsi + rdx], rcx
    *(uint64_t*)0x7fff001fedf0 = v6202;

    // 0x1808fba98: mov qword ptr [rsi + rdx], r13
    *(uint64_t*)0x7fff001fedf0 = v6437;

    // 0x1808fbad4: mov qword ptr [rsi + rdx], rax
    *(uint64_t*)0x7fff001fedf0 = v6846;

    // 0x1808fbb13: mov qword ptr [rsi + rdx], rax
    *(uint64_t*)0x7fff001fedf0 = v6910;

    // 0x1808fbb4f: mov qword ptr [rsi + rdx], rax
    *(uint64_t*)0x7fff001fedf0 = v6974;

    // 0x1808fbbde: mov qword ptr [r9 + rdx], rsi
    *(uint64_t*)0x7fff001fedf0 = v7133;

    // 0x1808fbbf0: mov dword ptr [rbp - 0xbc], edx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint32_t*)0x7fff001fee64 = 0x0;

    // 0x1808fbc06: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7185;

    // 0x1808fbc0f: mov dword ptr [rbp - 0x90], esi
    *(uint32_t*)0x7fff001fee90 = 0x0;

    // 0x1808fbc17: cmp edx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808fbc32: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7262;

    // 0x1808fbc3c: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808fbcde: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7350;

    // 0x1808fbcec: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001feef8 = v7081;

    // 0x1808fbd1f: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = v7531;

    // 0x1808fbd30: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x10;

    // 0x1808fbd40: mov qword ptr [rbx + rdx], r9
    *(uint64_t*)0x7fff001fedf0 = v7514;

    // 0x1808fbd58: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808fbdeb: cmp r11, 8
    *(bytes<0>*)<sym> = t382;

    // 0x1808fbdef: mov ebx, edx
    *(bytes<0>*)<sym> = t383;

    // 0x1808fbdf1: adc ebx, 0
    *(bytes<0>*)<sym> = t384;

    // 0x1808fbe21: cmp r11, r9
    *(bytes<0>*)<sym> = t385;

    // 0x1808fbe24: adc edx, 0
    *(bytes<0>*)<sym> = t386;

    // 0x1808fbe47: mov dword ptr [rsi + rdx], ebx
    *(uint32_t*)0x7fff001fedf0 = 0xdc3bf007;

    // 0x1808fbec8: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xf0;
    *(uint64_t*)0x7fff001fee70 = v6648;

    // 0x1808fbed2: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fee8f = 0xe9;
    *(uint8_t*)0x7fff001fee8e = 0xe1;
    *(uint8_t*)0x7fff001fee8d = 0xf5;
    *(uint8_t*)0x7fff001fee8c = 0x61;
    *(uint8_t*)0x7fff001fee8b = 0xd3;
    *(uint8_t*)0x7fff001fee8a = 0xe3;
    *(uint8_t*)0x7fff001fee89 = 0xdf;
    *(uint64_t*)0x7fff001fee88 = v8122;

    // 0x1808fbef3: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001feee0 = v8152;

    // 0x1808fbf32: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001feeb8 = v8226;

    // 0x1808fbf3d: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001feec8 = v8245;

    // 0x1808fbf73: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8302;

    // 0x1808fbf8b: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fedaf = 0xd2;
    *(uint8_t*)0x7fff001fedae = 0xe4;
    *(uint8_t*)0x7fff001fedad = 0xf5;
    *(uint8_t*)0x7fff001fedac = 0x12;
    *(uint8_t*)0x7fff001fedab = 0x5c;
    *(uint8_t*)0x7fff001fedaa = 0x5b;
    *(uint8_t*)0x7fff001feda9 = 0xff;
    *(uint64_t*)0x7fff001feda8 = v8333;

    // 0x1808fbfad: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001fedbf = 0xd2;
    *(uint8_t*)0x7fff001fedbe = 0xe4;
    *(uint8_t*)0x7fff001fedbd = 0xf5;
    *(uint8_t*)0x7fff001fedbc = 0x12;
    *(uint8_t*)0x7fff001fedbb = 0x5c;
    *(uint8_t*)0x7fff001fedba = 0x5b;
    *(uint8_t*)0x7fff001fedb9 = 0xff;
    *(uint64_t*)0x7fff001fedb8 = v8384;

    // 0x1808fbfbb: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x2d;
    *(uint8_t*)0x7fff001fedc6 = 0x1b;
    *(uint8_t*)0x7fff001fedc5 = 0x8a;
    *(uint8_t*)0x7fff001fedc4 = 0xec;
    *(uint8_t*)0x7fff001fedc3 = 0xa3;
    *(uint8_t*)0x7fff001fedc2 = 0xc3;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v8411;

    // 0x1808fbfcf: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001feec0 = v8180;

    // 0x1808fc010: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fedcf = 0x72;
    *(uint8_t*)0x7fff001fedce = 0xe7;
    *(uint8_t*)0x7fff001fedcd = 0x82;
    *(uint8_t*)0x7fff001fedcc = 0x1b;
    *(uint8_t*)0x7fff001fedcb = 0x1c;
    *(uint8_t*)0x7fff001fedca = 0x44;
    *(uint8_t*)0x7fff001fedc9 = 0x10;
    *(uint64_t*)0x7fff001fedc8 = v8496;

    // 0x1808fc01a: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8515;

    // 0x1808fc0fb: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fed8f = 0x47;
    *(uint8_t*)0x7fff001fed8e = 0x2;
    *(uint8_t*)0x7fff001fed8d = 0xb8;
    *(uint8_t*)0x7fff001fed8c = 0xc1;
    *(uint8_t*)0x7fff001fed8b = 0xa3;
    *(uint8_t*)0x7fff001fed8a = 0x32;
    *(uint8_t*)0x7fff001fed89 = 0xaa;
    *(uint64_t*)0x7fff001fed88 = v8774;

    // 0x1808fc150: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xaedd4ee20cabb035;

    // 0x1808fc15d: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v8890;

    // 0x1808fc16b: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v8914;

    // 0x1808fc1b8: cmp r9, rcx
    *(bytes<0>*)<sym> = v8995;

    // 0x1808fc1be: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1808fc1d3: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x7fff001fedf7 = t387;
    *(uint8_t*)0x7fff001fedf6 = t388;
    *(uint8_t*)0x7fff001fedf5 = t389;
    *(uint8_t*)0x7fff001fedf4 = t390;
    *(uint8_t*)0x7fff001fedf3 = t391;
    *(uint8_t*)0x7fff001fedf2 = t392;
    *(uint8_t*)0x7fff001fedf1 = t393;
    *(uint64_t*)0x7fff001fedf0 = v9036;

    // 0x1808fc205: mov qword ptr [r10 + rdi], r11
    *(uint64_t*)0x7fff001fedf0 = v8064;

    // 0x1808fc303: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001feddf = 0x9b;
    *(uint8_t*)0x7fff001fedde = 0x7f;
    *(uint8_t*)0x7fff001feddd = 0xff;
    *(uint8_t*)0x7fff001feddc = 0xed;
    *(uint8_t*)0x7fff001feddb = 0xef;
    *(uint8_t*)0x7fff001fedda = 0xdb;
    *(uint8_t*)0x7fff001fedd9 = 0xbd;
    *(uint64_t*)0x7fff001fedd8 = v9406;

    // 0x1808fc34b: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fee80 = v9500;

    // 0x1808fc38c: mov qword ptr [r10 + rcx], rdi
    *(uint64_t*)0x7fff001fedf0 = v9564;

    // 0x1808fc3a9: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808fc3af: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v9621;

    // 0x1808fc3f4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808fc3fb: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v9718;

    // 0x1808fc442: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808fc448: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v9815;

    // 0x1808fc45c: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint64_t*)0x7fff001fef10 = v9834;

    // 0x1808fc56f: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint64_t*)0x7fff001feed8 = v10150;

    // 0x1808fc5a9: and r11d, r14d
    *(bytes<0>*)<sym> = t394;

    // 0x1808fc5af: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001feeff = t395;
    *(uint8_t*)0x7fff001feefe = t396;
    *(uint8_t*)0x7fff001feefd = t397;
    *(uint8_t*)0x7fff001feefc = t398;
    *(uint8_t*)0x7fff001feefb = t399;
    *(uint8_t*)0x7fff001feefa = t400;
    *(uint8_t*)0x7fff001feef9 = t401;
    *(uint64_t*)0x7fff001feef8 = v10226;

    // 0x1808fc682: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fef1f = 0xc5;

    // 0x1808fc68f: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001fee98 = v10496;

    // 0x1808fc6f3: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7c0b38c928a9a99f;

    // 0x1808fc792: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001feec7 = t402;
    *(uint8_t*)0x7fff001feec6 = t403;
    *(uint8_t*)0x7fff001feec5 = t404;
    *(uint8_t*)0x7fff001feec4 = t405;
    *(uint8_t*)0x7fff001feec3 = t406;
    *(uint8_t*)0x7fff001feec2 = t407;
    *(uint8_t*)0x7fff001feec1 = t408;
    *(uint64_t*)0x7fff001feec0 = v10815;

    // 0x1808fc7e3: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fede7 = 0xe8;
    *(uint8_t*)0x7fff001fede6 = 0xc3;
    *(uint8_t*)0x7fff001fede5 = 0xac;
    *(uint8_t*)0x7fff001fede4 = 0x32;
    *(uint8_t*)0x7fff001fede3 = 0x29;
    *(uint8_t*)0x7fff001fede2 = 0x53;
    *(uint8_t*)0x7fff001fede1 = 0xb2;
    *(uint64_t*)0x7fff001fede0 = v10912;

    // 0x1808fc814: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10966;

    // 0x1808fc828: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v10995;

    // 0x1808fc83d: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v11028;

    // 0x1808fc84b: cmp rsi, r15
    *(bytes<0>*)<sym> = v10986;

    // 0x1808fc854: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808fc86e: mov qword ptr [rdx + r8], rsi
    *(uint64_t*)0x7fff001fedf0 = v11105;

    // 0x1808fc8bb: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fee9f = t409;
    *(uint8_t*)0x7fff001fee9e = t410;
    *(uint8_t*)0x7fff001fee9d = t411;
    *(uint8_t*)0x7fff001fee9c = t412;
    *(uint8_t*)0x7fff001fee9b = t413;
    *(uint8_t*)0x7fff001fee9a = t414;
    *(uint8_t*)0x7fff001fee99 = t415;
    *(uint64_t*)0x7fff001fee98 = v11212;

    // 0x1808fc8d0: cmp ebx, dword ptr [rbp - 0xbc]
    *(bytes<0>*)<sym> = 0x18;

    // 0x1808fc8e9: cmp edx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808fc92e: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint64_t*)0x7fff001fef00 = v11340;

    // 0x1808fc952: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v11210;

    // 0x1808fc959: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001fee97 = t416;
    *(uint8_t*)0x7fff001fee96 = t417;
    *(uint8_t*)0x7fff001fee95 = t418;
    *(uint8_t*)0x7fff001fee94 = t419;
    *(uint8_t*)0x7fff001fee93 = t420;
    *(uint8_t*)0x7fff001fee92 = t421;
    *(uint8_t*)0x7fff001fee91 = t422;
    *(uint64_t*)0x7fff001fee90 = v11423;

    // 0x1808fc967: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001feeb7 = t423;
    *(uint8_t*)0x7fff001feeb6 = t424;
    *(uint8_t*)0x7fff001feeb5 = t425;
    *(uint8_t*)0x7fff001feeb4 = t426;
    *(uint8_t*)0x7fff001feeb3 = t427;
    *(uint8_t*)0x7fff001feeb2 = t428;
    *(uint8_t*)0x7fff001feeb1 = t429;
    *(uint64_t*)0x7fff001feeb0 = v11445;

    // 0x1808fc9a1: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x60;

    // 0x1808fc9b7: movups xmmword ptr [rdx + rcx], xmm1
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint8_t*)0x7fff001fedf7 = 0x72;
    *(uint8_t*)0x7fff001fedf6 = 0xe7;
    *(uint8_t*)0x7fff001fedf5 = 0x82;
    *(uint8_t*)0x7fff001fedf4 = 0x1b;
    *(uint8_t*)0x7fff001fedf3 = 0x1c;
    *(uint8_t*)0x7fff001fedf2 = 0x44;
    *(uint8_t*)0x7fff001fedf1 = 0x10;
    *(uint128_t*)0x7fff001fedf0 = 0x72e7821b1c441056;

    // 0x1808fc9c4: cmp qword ptr [rbp - 0x148], 0
    *(bytes<0>*)<sym> = v9406;

    // 0x1808fc9d8: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v11591;

    // 0x1808fca0f: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001feed7 = t430;
    *(uint8_t*)0x7fff001feed6 = t431;
    *(uint8_t*)0x7fff001feed5 = t432;
    *(uint8_t*)0x7fff001feed4 = t433;
    *(uint8_t*)0x7fff001feed3 = t434;
    *(uint8_t*)0x7fff001feed2 = t435;
    *(uint8_t*)0x7fff001feed1 = t436;
    *(uint64_t*)0x7fff001feed0 = v11667;

    // 0x1808fca88: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808fca96: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808fccba: cmp r10, qword ptr [rbp - 0x138]
    *(bytes<0>*)<sym> = v12403;

    // 0x1808fcccc: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808fcd24: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001feeef = t437;
    *(uint8_t*)0x7fff001feeee = t438;
    *(uint8_t*)0x7fff001feeed = t439;
    *(uint8_t*)0x7fff001feeec = t440;
    *(uint8_t*)0x7fff001feeeb = t441;
    *(uint8_t*)0x7fff001feeea = t442;
    *(uint8_t*)0x7fff001feee9 = t443;
    *(uint64_t*)0x7fff001feee8 = v12546;

    // 0x1808fcd2f: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001feea7 = t444;
    *(uint8_t*)0x7fff001feea6 = t445;
    *(uint8_t*)0x7fff001feea5 = t446;
    *(uint8_t*)0x7fff001feea4 = t447;
    *(uint8_t*)0x7fff001feea3 = t448;
    *(uint8_t*)0x7fff001feea2 = t449;
    *(uint8_t*)0x7fff001feea1 = t450;
    *(uint64_t*)0x7fff001feea0 = v12568;

    // 0x1808fcdfc: cmp rdx, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808fce05: cmp r11, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808fce13: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fef3f = t451;
    *(uint8_t*)0x7fff001fef3e = t452;
    *(uint8_t*)0x7fff001fef3d = t453;
    *(uint8_t*)0x7fff001fef3c = t454;
    *(uint8_t*)0x7fff001fef3b = t455;
    *(uint8_t*)0x7fff001fef3a = t456;
    *(uint8_t*)0x7fff001fef39 = t457;
    *(uint64_t*)0x7fff001fef38 = v12817;

    // 0x1808fce1e: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fef47 = t458;
    *(uint8_t*)0x7fff001fef46 = t459;
    *(uint8_t*)0x7fff001fef45 = t460;
    *(uint8_t*)0x7fff001fef44 = t461;
    *(uint8_t*)0x7fff001fef43 = t462;
    *(uint8_t*)0x7fff001fef42 = t463;
    *(uint8_t*)0x7fff001fef41 = t464;
    *(uint64_t*)0x7fff001fef40 = v12830;

    // 0x1808fce27: mov qword ptr [r12 + 0x78], r10
    *(uint8_t*)0x7fff001fefb7 = t465;
    *(uint8_t*)0x7fff001fefb6 = t466;
    *(uint8_t*)0x7fff001fefb5 = t467;
    *(uint8_t*)0x7fff001fefb4 = t468;
    *(uint8_t*)0x7fff001fefb3 = t469;
    *(uint8_t*)0x7fff001fefb2 = t470;
    *(uint8_t*)0x7fff001fefb1 = t471;
    *(uint64_t*)0x7fff001fefb0 = v12843;

    // 0x1808fce30: mov qword ptr [r12 + 0x80], r10
    *(uint8_t*)0x7fff001fefbf = t472;
    *(uint8_t*)0x7fff001fefbe = t473;
    *(uint8_t*)0x7fff001fefbd = t474;
    *(uint8_t*)0x7fff001fefbc = t475;
    *(uint8_t*)0x7fff001fefbb = t476;
    *(uint8_t*)0x7fff001fefba = t477;
    *(uint8_t*)0x7fff001fefb9 = t478;
    *(uint64_t*)0x7fff001fefb8 = v12856;

    // 0x1808fce38: mov qword ptr [r12 + 0xa0], r15
    *(uint8_t*)0x7fff001fefdf = t479;
    *(uint8_t*)0x7fff001fefde = t480;
    *(uint8_t*)0x7fff001fefdd = t481;
    *(uint8_t*)0x7fff001fefdc = t482;
    *(uint8_t*)0x7fff001fefdb = t483;
    *(uint8_t*)0x7fff001fefda = t484;
    *(uint8_t*)0x7fff001fefd9 = t485;
    *(uint64_t*)0x7fff001fefd8 = v11947;

    // 0x1808fce40: mov qword ptr [r12 + 0xb8], r13
    *(uint8_t*)0x7fff001feff7 = t486;
    *(uint8_t*)0x7fff001feff6 = t487;
    *(uint8_t*)0x7fff001feff5 = t488;
    *(uint8_t*)0x7fff001feff4 = t489;
    *(uint8_t*)0x7fff001feff3 = t490;
    *(uint8_t*)0x7fff001feff2 = t491;
    *(uint8_t*)0x7fff001feff1 = t492;
    *(uint64_t*)0x7fff001feff0 = v12183;

    // 0x1808fce48: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v12316;

    // 0x1808fce54: mov qword ptr [r12 + 0xf8], r9
    *(uint8_t*)0x7fff001ff037 = t493;
    *(uint8_t*)0x7fff001ff036 = t494;
    *(uint8_t*)0x7fff001ff035 = t495;
    *(uint8_t*)0x7fff001ff034 = t496;
    *(uint8_t*)0x7fff001ff033 = t497;
    *(uint8_t*)0x7fff001ff032 = t498;
    *(uint8_t*)0x7fff001ff031 = t499;
    *(uint64_t*)0x7fff001ff030 = v12902;

    // 0x1808fce5c: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint64_t*)0x7fff001ff058 = v12671;

    // 0x1808fcec1: mov qword ptr [r12 + 0x138], r8
    *(uint8_t*)0x7fff001ff077 = t500;
    *(uint8_t*)0x7fff001ff076 = t501;
    *(uint8_t*)0x7fff001ff075 = t502;
    *(uint8_t*)0x7fff001ff074 = t503;
    *(uint8_t*)0x7fff001ff073 = t504;
    *(uint8_t*)0x7fff001ff072 = t505;
    *(uint8_t*)0x7fff001ff071 = t506;
    *(uint64_t*)0x7fff001ff070 = v13036;

    // 0x1808fcf63: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001ff0af = t507;
    *(uint8_t*)0x7fff001ff0ae = t508;
    *(uint8_t*)0x7fff001ff0ad = t509;
    *(uint8_t*)0x7fff001ff0ac = t510;
    *(uint8_t*)0x7fff001ff0ab = t511;
    *(uint8_t*)0x7fff001ff0aa = t512;
    *(uint8_t*)0x7fff001ff0a9 = t513;
    *(uint64_t*)0x7fff001ff0a8 = v13233;

    // 0x1808fcfeb: mov qword ptr [r12 + 0x178], rdx
    *(uint8_t*)0x7fff001ff0b7 = t514;
    *(uint8_t*)0x7fff001ff0b6 = t515;
    *(uint8_t*)0x7fff001ff0b5 = t516;
    *(uint8_t*)0x7fff001ff0b4 = t517;
    *(uint8_t*)0x7fff001ff0b3 = t518;
    *(uint8_t*)0x7fff001ff0b2 = t519;
    *(uint8_t*)0x7fff001ff0b1 = t520;
    *(uint64_t*)0x7fff001ff0b0 = v13366;

    // 0x1808fd018: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001ff0d7 = 0xe9;
    *(uint8_t*)0x7fff001ff0d6 = 0xa8;
    *(uint8_t*)0x7fff001ff0d5 = 0x1c;
    *(uint8_t*)0x7fff001ff0d4 = 0xce;
    *(uint8_t*)0x7fff001ff0d3 = 0x88;
    *(uint8_t*)0x7fff001ff0d2 = 0xa6;
    *(uint8_t*)0x7fff001ff0d1 = 0x4d;
    *(uint64_t*)0x7fff001ff0d0 = v13403;

    // 0x1808fd04e: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001ff0df = 0x3f;
    *(uint8_t*)0x7fff001ff0de = 0x2d;
    *(uint8_t*)0x7fff001ff0dd = 0xce;
    *(uint8_t*)0x7fff001ff0dc = 0x91;
    *(uint8_t*)0x7fff001ff0db = 0x3c;
    *(uint8_t*)0x7fff001ff0da = 0x45;
    *(uint8_t*)0x7fff001ff0d9 = 0x21;
    *(uint64_t*)0x7fff001ff0d8 = v13458;

    // 0x18040a712: call 0x180390039
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x1;
    *(uint8_t*)0x7fff001fef33 = 0x80;
    *(uint8_t*)0x7fff001fef32 = 0x40;
    *(uint8_t*)0x7fff001fef31 = 0xa7;
    *(uint64_t*)0x7fff001fef30 = 0x18040a717;
```
