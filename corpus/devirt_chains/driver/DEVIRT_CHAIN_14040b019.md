# Devirtualized pseudocode — chain driver_14040b019

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040b019` |
| seed | `0x8c8755d6cd8e556a` |
| insns_emulated | `3736` |
| expected_insns | `1087` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1436` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1014 |
| raw mem_writes | 6407 |
| stmts after lifting | 2331 |
| constant-only writes before fold | 1299 |
| constant-only writes after fold  | 1299 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 696 |
| CSE duplicate RHS avoided | 78 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1438
```

## CSE common sub-expressions

```
    t1 = (v3711 & v3696)
    t2 = (v3698 >> 0x19)
    t3 = (v3756 & v3696)
    t4 = zext<?>(v3864)
    t5 = zext<?>(v3939)
    t6 = zext<?>(v3942)
    t7 = zext<?>(v3950)
    t8 = zext<?>(v3958)
    t9 = (v3862 >> 0x1e)
   t10 = zext<?>(v3973)
   t11 = zext<?>(v3976)
   t12 = zext<?>(v4008)
   t13 = (v4038 >> 0x32)
   t14 = (v4193 >> 0x1d)
   t15 = (v4238 << 0x1e)
   t16 = (v3959 | v4248)
   t17 = (v4262 >> 0x3b)
   t18 = zext<?>(v4289)
   t19 = zext<?>(v4305)
   t20 = (v4191 >> 0x3c)
   t21 = concat(extract<63:8>(v4290), 0x0)
   t22 = concat(0x0, extract<7:0>(v4313))
   t23 = (v4433 & v4255)
   t24 = zext<?>(v4443)
   t25 = (v4444 << 0x3c)
   t26 = (v4435 | v4446)
   t27 = (v4481 - v4453)
   t28 = (v4473 + v4483)
   t29 = (v4520 + v4483)
   t30 = (v4543 + v4535)
   t31 = (v4555 + v4483)
   t32 = (v4606 + v4598)
   t33 = (v5074 ^ v5070)
   t34 = (v5076 * v5070)
   t35 = (v5087 >> 0x3c)
   t36 = (v5096 >> 0x20)
   t37 = (v5098 >> (zext<64>(extract<7:0>(v5089)) & 0x3f))
   t38 = (v5114 ^ v5112)
   t39 = (v5116 * v5112)
   t40 = (v5127 >> 0x3c)
   t41 = (v5136 >> 0x20)
   t42 = (v5138 >> (zext<64>(extract<7:0>(v5129)) & 0x3f))
   t43 = (v5105 ^ v5083)
   t44 = (v5152 * v5070)
   t45 = (v5145 ^ v5123)
   t46 = (v5163 * v5112)
   t47 = (v5159 ^ v5170)
   t48 = (v5181 ^ v5174)
   t49 = (v5203 ^ v5201)
   t50 = (v5205 * v5201)
   t51 = (v5216 >> 0x3c)
   t52 = (v5225 >> 0x20)
   t53 = (v5227 >> (zext<64>(extract<7:0>(v5218)) & 0x3f))
   t54 = (v5234 ^ v5212)
   t55 = (v5241 * v5201)
   t56 = (v5248 ^ v5170)
   t57 = (v5259 ^ v5252)
   t58 = (v5283 ^ v5281)
   t59 = (v5285 * v5281)
   t60 = (v5296 >> 0x3c)
   t61 = (v5305 >> 0x20)
   t62 = (v5307 >> (zext<64>(extract<7:0>(v5298)) & 0x3f))
   t63 = (v5314 ^ v5292)
   t64 = (v5321 * v5281)
   t65 = (v5328 ^ v5170)
   t66 = (v5339 ^ v5332)
   t67 = (v5416 | v5183)
   t68 = (v5418 | v5348)
   t69 = concat(0x0, ((v5430 == 1) ? 0x1 : 0x0))
   t70 = (v5072 ^ v5456)
   t71 = (v5458 * v5456)
   t72 = (v5469 >> 0x3c)
   t73 = (v5478 >> 0x20)
   t74 = (v5480 >> (zext<64>(extract<7:0>(v5471)) & 0x3f))
   t75 = (v5487 ^ v5465)
   t76 = (v5494 * v5456)
   t77 = (v5501 ^ v5170)
   t78 = (v5528 + v5520)
   t79 = (v6497 - v6499)
   t80 = -(v6543)
   t81 = (v6771 | v5183)
   t82 = (v6782 - v6780)
   t83 = (v6773 | v5261)
   t84 = concat(extract<63:8>(v6792), ((v6797 == 0) ? 0x1 : 0x0))
   t85 = concat(extract<63:8>(v6792), (((v6797 == 0) ? 0x1 : 0x0) | 0x1))
   t86 = zext<?>(v6809)
   t87 = zext<?>(v7030)
   t88 = zext<?>(v7038)
   t89 = zext<?>(v7062)
   t90 = (v7095 >> 0x1a)
   t91 = zext<?>(v7104)
   t92 = zext<?>(v7107)
   t93 = concat(0x0, (((~(v7124) & ~(v7128)) == 1) ? 0x1 : 0x0))
   t94 = concat(0x0, (((~(v7141) & ~(v7145)) == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v7149)
   t96 = zext<?>(v7160)
   t97 = zext<?>(v7168)
   t98 = zext<?>(v7177)
   t99 = zext<?>(v7186)
  t100 = (v7178 << 0x1a)
  t101 = (v7028 >> 0x34)
  t102 = zext<?>(v7226)
  t103 = concat(0x0, (((~(v7243) & ~(v7247)) == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v7251)
  t105 = concat(0x0, ((v7272 == 1) ? 0x1 : 0x0))
  t106 = zext<?>(v7276)
  t107 = zext<?>(v7284)
  t108 = concat(0x0, (((~(v7301) & ~(v7305)) == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v7326)
  t110 = zext<?>(v7335)
  t111 = concat(0x0, ((v7356 == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v7360)
  t113 = zext<?>(v7368)
  t114 = zext<?>(v7376)
  t115 = zext<?>(v7385)
  t116 = zext<?>(v7394)
  t117 = zext<?>(v7403)
  t118 = (v7412 & v7201)
  t119 = (v7404 << 0x34)
  t120 = (v7414 | v7421)
  t121 = concat(extract<63:8>(v7377), 0x24)
  t122 = concat(extract<63:8>(v7377), 0x25)
  t123 = (v7460 - v7428)
  t124 = (v7470 + v7428)
  t125 = (v7505 & v7507)
  t126 = (v7495 & v7507)
  t127 = (v7484 >> 0x24)
  t128 = zext<?>(v7541)
  t129 = zext<?>(v7557)
  t130 = zext<?>(v7581)
  t131 = (v7582 << 0x24)
  t132 = -(v7474)
  t133 = (v7597 + v7590)
  t134 = zext<?>(v7617)
  t135 = zext<?>(v7625)
  t136 = zext<?>(v7653)
  t137 = zext<?>(v7688)
  t138 = zext<?>(v7691)
  t139 = concat(0x0, (((~(v7708) & ~(v7712)) == 1) ? 0x1 : 0x0))
  t140 = concat(0x0, (((~(v7725) & ~(v7729)) == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v7733)
  t142 = zext<?>(v7744)
  t143 = zext<?>(v7752)
  t144 = zext<?>(v7761)
  t145 = zext<?>(v7770)
  t146 = (v7762 << 0x1d)
  t147 = (v7615 >> 0x3a)
  t148 = concat(0x0, extract<7:0>(v7799))
  t149 = concat(0x0, (((~(v7817) & ~(v7821)) == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v7825)
  t151 = concat(extract<63:8>(v7778), ((v7839 == 1) ? 0x1 : 0x0))
  t152 = concat(0x0, ((((~(v7708) & ~(v7712)) == 1) ? 0x1 : 0x0) & ((v7839 == 1) ? 0x1 : 0x0)))
  t153 = concat(0x0, (((((~(v7708) & ~(v7712)) == 1) ? 0x1 : 0x0) & ((v7839 == 1) ? 0x1 : 0x0)) | (((~(v7817) & ~(v7821)) == 1) ? 0x1 : 0x0)))
  t154 = concat(0x6000000004, (((~(v7859) & ~(v7863)) == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v7921)
  t156 = zext<?>(v7930)
  t157 = concat(extract<63:8>(v7745), ((v7944 == 1) ? 0x1 : 0x0))
  t158 = concat(0x0, (extract<7:0>(v7799) + (((((~(v7708) & ~(v7712)) == 1) ? 0x1 : 0x0) & ((v7839 == 1) ? 0x1 : 0x0)) | (((~(v7817) & ~(v7821)) == 1) ? 0x1 : 0x0))))
  t159 = concat(0x0, ((((~(v7725) & ~(v7729)) == 1) ? 0x1 : 0x0) & ((v7944 == 1) ? 0x1 : 0x0)))
  t160 = concat(0x0, (((((~(v7725) & ~(v7729)) == 1) ? 0x1 : 0x0) & ((v7944 == 1) ? 0x1 : 0x0)) | (((~(v7859) & ~(v7863)) == 1) ? 0x1 : 0x0)))
  t161 = concat(0x0, ((((((~(v7725) & ~(v7729)) == 1) ? 0x1 : 0x0) & ((v7944 == 1) ? 0x1 : 0x0)) | (((~(v7859) & ~(v7863)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7799)))
  t162 = concat(0x0, ((extract<7:0>(v7799) + (((((~(v7708) & ~(v7712)) == 1) ? 0x1 : 0x0) & ((v7839 == 1) ? 0x1 : 0x0)) | (((~(v7817) & ~(v7821)) == 1) ? 0x1 : 0x0))) - ((((((~(v7725) & ~(v7729)) == 1) ? 0x1 : 0x0) & ((v7944 == 1) ? 0x1 : 0x0)) | (((~(v7859) & ~(v7863)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7799))))
  t163 = (v7994 & v7785)
  t164 = zext<?>(v8004)
  t165 = (v8005 << 0x3a)
  t166 = (v7996 - v7474)
  t167 = (v8014 + v8007)
  t168 = -(v8113)
  t169 = -(v8204)
  t170 = extract<63:56>(v2048)
  t171 = extract<55:48>(v2048)
  t172 = extract<47:40>(v2048)
  t173 = extract<39:32>(v2048)
  t174 = extract<31:24>(v2048)
  t175 = extract<23:16>(v2048)
  t176 = extract<15:8>(v2048)
  t177 = extract<63:56>(v2050)
  t178 = extract<55:48>(v2050)
  t179 = extract<47:40>(v2050)
  t180 = extract<39:32>(v2050)
  t181 = extract<31:24>(v2050)
  t182 = extract<23:16>(v2050)
  t183 = extract<15:8>(v2050)
  t184 = extract<63:56>(v2054)
  t185 = extract<55:48>(v2054)
  t186 = extract<47:40>(v2054)
  t187 = extract<39:32>(v2054)
  t188 = extract<31:24>(v2054)
  t189 = extract<23:16>(v2054)
  t190 = extract<15:8>(v2054)
  t191 = extract<63:56>(v2058)
  t192 = extract<55:48>(v2058)
  t193 = extract<47:40>(v2058)
  t194 = extract<39:32>(v2058)
  t195 = extract<31:24>(v2058)
  t196 = extract<23:16>(v2058)
  t197 = extract<15:8>(v2058)
  t198 = extract<63:56>(v2056)
  t199 = extract<55:48>(v2056)
  t200 = extract<47:40>(v2056)
  t201 = extract<39:32>(v2056)
  t202 = extract<31:24>(v2056)
  t203 = extract<23:16>(v2056)
  t204 = extract<15:8>(v2056)
  t205 = extract<63:56>(v2051)
  t206 = extract<55:48>(v2051)
  t207 = extract<47:40>(v2051)
  t208 = extract<39:32>(v2051)
  t209 = extract<31:24>(v2051)
  t210 = extract<23:16>(v2051)
  t211 = extract<15:8>(v2051)
  t212 = extract<63:56>(v2053)
  t213 = extract<55:48>(v2053)
  t214 = extract<47:40>(v2053)
  t215 = extract<39:32>(v2053)
  t216 = extract<31:24>(v2053)
  t217 = extract<23:16>(v2053)
  t218 = extract<15:8>(v2053)
  t219 = extract<63:56>(v2055)
  t220 = extract<55:48>(v2055)
  t221 = extract<47:40>(v2055)
  t222 = extract<39:32>(v2055)
  t223 = extract<31:24>(v2055)
  t224 = extract<23:16>(v2055)
  t225 = extract<15:8>(v2055)
  t226 = extract<63:56>(v2057)
  t227 = extract<55:48>(v2057)
  t228 = extract<47:40>(v2057)
  t229 = extract<39:32>(v2057)
  t230 = extract<31:24>(v2057)
  t231 = extract<23:16>(v2057)
  t232 = extract<15:8>(v2057)
  t233 = extract<63:56>(v2403)
  t234 = extract<55:48>(v2403)
  t235 = extract<47:40>(v2403)
  t236 = extract<39:32>(v2403)
  t237 = extract<31:24>(v2403)
  t238 = extract<23:16>(v2403)
  t239 = extract<15:8>(v2403)
  t240 = extract<63:56>(v2059)
  t241 = extract<55:48>(v2059)
  t242 = extract<47:40>(v2059)
  t243 = extract<39:32>(v2059)
  t244 = extract<31:24>(v2059)
  t245 = extract<23:16>(v2059)
  t246 = extract<15:8>(v2059)
  t247 = extract<63:56>(v2049)
  t248 = extract<55:48>(v2049)
  t249 = extract<47:40>(v2049)
  t250 = extract<39:32>(v2049)
  t251 = extract<31:24>(v2049)
  t252 = extract<23:16>(v2049)
  t253 = extract<15:8>(v2049)
  t254 = extract<63:56>(v2805)
  t255 = extract<55:48>(v2805)
  t256 = extract<47:40>(v2805)
  t257 = extract<39:32>(v2805)
  t258 = extract<31:24>(v2805)
  t259 = extract<23:16>(v2805)
  t260 = extract<15:8>(v2805)
  t261 = extract<63:56>(v2880)
  t262 = extract<55:48>(v2880)
  t263 = extract<47:40>(v2880)
  t264 = extract<39:32>(v2880)
  t265 = extract<31:24>(v2880)
  t266 = extract<23:16>(v2880)
  t267 = extract<15:8>(v2880)
  t268 = extract<63:56>(v2977)
  t269 = extract<55:48>(v2977)
  t270 = extract<47:40>(v2977)
  t271 = extract<39:32>(v2977)
  t272 = extract<31:24>(v2977)
  t273 = extract<23:16>(v2977)
  t274 = extract<15:8>(v2977)
  t275 = extract<63:56>(v2990)
  t276 = extract<55:48>(v2990)
  t277 = extract<47:40>(v2990)
  t278 = extract<39:32>(v2990)
  t279 = extract<31:24>(v2990)
  t280 = extract<23:16>(v2990)
  t281 = extract<15:8>(v2990)
  t282 = extract<63:56>(v3016)
  t283 = extract<55:48>(v3016)
  t284 = extract<47:40>(v3016)
  t285 = extract<39:32>(v3016)
  t286 = extract<31:24>(v3016)
  t287 = extract<23:16>(v3016)
  t288 = extract<15:8>(v3016)
  t289 = extract<63:56>(v3033)
  t290 = extract<55:48>(v3033)
  t291 = extract<47:40>(v3033)
  t292 = extract<39:32>(v3033)
  t293 = extract<31:24>(v3033)
  t294 = extract<23:16>(v3033)
  t295 = extract<15:8>(v3033)
  t296 = extract<63:56>(v3046)
  t297 = extract<55:48>(v3046)
  t298 = extract<47:40>(v3046)
  t299 = extract<39:32>(v3046)
  t300 = extract<31:24>(v3046)
  t301 = extract<23:16>(v3046)
  t302 = extract<15:8>(v3046)
  t303 = extract<63:56>(v3059)
  t304 = extract<55:48>(v3059)
  t305 = extract<47:40>(v3059)
  t306 = extract<39:32>(v3059)
  t307 = extract<31:24>(v3059)
  t308 = extract<23:16>(v3059)
  t309 = extract<15:8>(v3059)
  t310 = extract<63:56>(v3031)
  t311 = extract<55:48>(v3031)
  t312 = extract<47:40>(v3031)
  t313 = extract<39:32>(v3031)
  t314 = extract<31:24>(v3031)
  t315 = extract<23:16>(v3031)
  t316 = extract<15:8>(v3031)
  t317 = extract<31:0>(v3862)
  t318 = (v3939 & 0x3fffffff)
  t319 = (v3864 & 0x3fffffff)
  t320 = extract<31:0>(v3966)
  t321 = (v3973 & 0x3fffffff)
  t322 = extract<31:24>(v3976)
  t323 = extract<23:16>(v3976)
  t324 = extract<15:8>(v3976)
  t325 = extract<63:56>(v4195)
  t326 = extract<55:48>(v4195)
  t327 = extract<47:40>(v4195)
  t328 = extract<39:32>(v4195)
  t329 = extract<31:24>(v4195)
  t330 = extract<23:16>(v4195)
  t331 = extract<15:8>(v4195)
  t332 = (v4008 & 0x3fffffff)
  t333 = extract<7:0>(v4313)
  t334 = zext<?>(v4442)
  t335 = extract<63:56>(v4453)
  t336 = extract<55:48>(v4453)
  t337 = extract<47:40>(v4453)
  t338 = extract<39:32>(v4453)
  t339 = extract<31:24>(v4453)
  t340 = extract<23:16>(v4453)
  t341 = extract<15:8>(v4453)
  t342 = extract<63:56>(v4620)
  t343 = extract<55:48>(v4620)
  t344 = extract<47:40>(v4620)
  t345 = extract<39:32>(v4620)
  t346 = extract<31:24>(v4620)
  t347 = extract<23:16>(v4620)
  t348 = extract<15:8>(v4620)
  t349 = extract<63:56>(v5183)
  t350 = extract<55:48>(v5183)
  t351 = extract<47:40>(v5183)
  t352 = extract<39:32>(v5183)
  t353 = extract<31:24>(v5183)
  t354 = extract<23:16>(v5183)
  t355 = extract<15:8>(v5183)
  t356 = extract<63:56>(v5261)
  t357 = extract<55:48>(v5261)
  t358 = extract<47:40>(v5261)
  t359 = extract<39:32>(v5261)
  t360 = extract<31:24>(v5261)
  t361 = extract<23:16>(v5261)
  t362 = extract<15:8>(v5261)
  t363 = extract<63:56>(v5341)
  t364 = extract<55:48>(v5341)
  t365 = extract<47:40>(v5341)
  t366 = extract<39:32>(v5341)
  t367 = extract<31:24>(v5341)
  t368 = extract<23:16>(v5341)
  t369 = extract<15:8>(v5341)
  t370 = extract<63:56>(v6752)
  t371 = extract<55:48>(v6752)
  t372 = extract<47:40>(v6752)
  t373 = extract<39:32>(v6752)
  t374 = extract<31:24>(v6752)
  t375 = extract<23:16>(v6752)
  t376 = extract<15:8>(v6752)
  t377 = (((v6797 == 0) ? 0x1 : 0x0) | 0x1)
  t378 = zext<?>(v6808)
  t379 = extract<63:56>(v6870)
  t380 = extract<55:48>(v6870)
  t381 = extract<47:40>(v6870)
  t382 = extract<39:32>(v6870)
  t383 = extract<31:24>(v6870)
  t384 = extract<23:16>(v6870)
  t385 = extract<15:8>(v6870)
  t386 = extract<31:0>(v7028)
  t387 = (v7038 & 0x3ffffff)
  t388 = extract<31:0>(v7097)
  t389 = -(v7062)
  t390 = (v7104 + extract<31:0>(v7130))
  t391 = (v7149 & 0x3ffffff)
  t392 = (v7149 - v7107)
  t393 = (v7168 - extract<31:0>(v7147))
  t394 = (0x3ffffff & v7177)
  t395 = extract<31:0>(v7208)
  t396 = -(v7160)
  t397 = (extract<31:0>(v7097) + extract<31:0>(v7130))
  t398 = (v7251 & 0x3ffffff)
  t399 = (extract<31:0>(v7274) & extract<31:0>(v7130))
  t400 = (v7276 | extract<31:0>(v7249))
  t401 = (v7186 - v7160)
  t402 = extract<63:56>(v7313)
  t403 = extract<55:48>(v7313)
  t404 = extract<47:40>(v7313)
  t405 = extract<39:32>(v7313)
  t406 = extract<31:24>(v7313)
  t407 = extract<23:16>(v7313)
  t408 = extract<15:8>(v7313)
  t409 = (v7107 + extract<31:0>(v7147))
  t410 = -(v7326)
  t411 = (v7335 & 0x3ffffff)
  t412 = (extract<31:0>(v7358) & extract<31:0>(v7147))
  t413 = (v7360 | extract<31:0>(v7307))
  t414 = (v7368 + v7226)
  t415 = (v7385 + v7284)
  t416 = (v7394 - v7376)
  t417 = extract<31:0>(v7532)
  t418 = (v7516 - v7509)
  t419 = (extract<31:0>(v7532) + zext<?>(v7551))
  t420 = (v7557 - (v7541 + zext<?>(v7575)))
  t421 = extract<31:0>(v7615)
  t422 = (v7625 & 0x1fffffff)
  t423 = extract<31:0>(v7686)
  t424 = -(v7653)
  t425 = (v7688 + extract<31:0>(v7714))
  t426 = (v7733 & 0x1fffffff)
  t427 = (v7733 - v7691)
  t428 = (v7752 - extract<31:0>(v7731))
  t429 = (0x1fffffff & v7761)
  t430 = -(v7744)
  t431 = (extract<31:0>(v7686) + extract<31:0>(v7714))
  t432 = (v7825 & 0x1fffffff)
  t433 = (v7770 - v7744)
  t434 = extract<63:56>(v7880)
  t435 = extract<55:48>(v7880)
  t436 = extract<47:40>(v7880)
  t437 = extract<39:32>(v7880)
  t438 = extract<31:24>(v7880)
  t439 = extract<23:16>(v7880)
  t440 = extract<15:8>(v7880)
  t441 = extract<63:56>(v7893)
  t442 = extract<55:48>(v7893)
  t443 = extract<47:40>(v7893)
  t444 = extract<39:32>(v7893)
  t445 = extract<31:24>(v7893)
  t446 = extract<23:16>(v7893)
  t447 = extract<15:8>(v7893)
  t448 = (v7691 + extract<31:0>(v7731))
  t449 = -(v7921)
  t450 = (v7930 & 0x1fffffff)
  t451 = ((extract<7:0>(v7799) + (((((~(v7708) & ~(v7712)) == 1) ? 0x1 : 0x0) & ((v7839 == 1) ? 0x1 : 0x0)) | (((~(v7817) & ~(v7821)) == 1) ? 0x1 : 0x0))) - ((((((~(v7725) & ~(v7729)) == 1) ? 0x1 : 0x0) & ((v7944 == 1) ? 0x1 : 0x0)) | (((~(v7859) & ~(v7863)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7799)))
  t452 = zext<?>(v8003)
  t453 = extract<63:56>(v8052)
  t454 = extract<55:48>(v8052)
  t455 = extract<47:40>(v8052)
  t456 = extract<39:32>(v8052)
  t457 = extract<31:24>(v8052)
  t458 = extract<23:16>(v8052)
  t459 = extract<15:8>(v8052)
  t460 = extract<63:56>(v8185)
  t461 = extract<55:48>(v8185)
  t462 = extract<47:40>(v8185)
  t463 = extract<39:32>(v8185)
  t464 = extract<31:24>(v8185)
  t465 = extract<23:16>(v8185)
  t466 = extract<15:8>(v8185)
  t467 = extract<63:56>(v8220)
  t468 = extract<55:48>(v8220)
  t469 = extract<47:40>(v8220)
  t470 = extract<39:32>(v8220)
  t471 = extract<31:24>(v8220)
  t472 = extract<23:16>(v8220)
  t473 = extract<15:8>(v8220)
  t474 = extract<7:0>(v8518)
  t475 = (0x2 * extract<7:0>(v8518))
  t476 = (0x3 * extract<7:0>(v8518))
  t477 = (0x4 * extract<7:0>(v8518))
  t478 = (0x5 * extract<7:0>(v8518))
  t479 = (0x6 * extract<7:0>(v8518))
  t480 = (0x7 * extract<7:0>(v8518))
  t481 = (0x8 * extract<7:0>(v8518))
  t482 = (0x9 * extract<7:0>(v8518))
  t483 = (0xa * extract<7:0>(v8518))
  t484 = (0xb * extract<7:0>(v8518))
  t485 = (0xc * extract<7:0>(v8518))
  t486 = (0xd * extract<7:0>(v8518))
  t487 = (0xe * extract<7:0>(v8518))
  t488 = (0xf * extract<7:0>(v8518))
  t489 = (0x10 * extract<7:0>(v8518))
  t490 = (0x11 * extract<7:0>(v8518))
  t491 = (0x12 * extract<7:0>(v8518))
  t492 = (0x13 * extract<7:0>(v8518))
  t493 = (0x14 * extract<7:0>(v8518))
  t494 = (0x15 * extract<7:0>(v8518))
  t495 = (0x16 * extract<7:0>(v8518))
  t496 = (0x17 * extract<7:0>(v8518))
  t497 = (0x18 * extract<7:0>(v8518))
  t498 = (0x19 * extract<7:0>(v8518))
  t499 = (0x1a * extract<7:0>(v8518))
  t500 = (0x1b * extract<7:0>(v8518))
  t501 = (0x1c * extract<7:0>(v8518))
  t502 = (0x1d * extract<7:0>(v8518))
  t503 = (0x1e * extract<7:0>(v8518))
  t504 = (0x1f * extract<7:0>(v8518))
  t505 = (0x20 * extract<7:0>(v8518))
  t506 = (0x21 * extract<7:0>(v8518))
  t507 = (0x22 * extract<7:0>(v8518))
  t508 = (0x23 * extract<7:0>(v8518))
  t509 = (0x24 * extract<7:0>(v8518))
  t510 = (0x25 * extract<7:0>(v8518))
  t511 = (0x26 * extract<7:0>(v8518))
  t512 = (0x27 * extract<7:0>(v8518))
  t513 = (0x28 * extract<7:0>(v8518))
  t514 = (0x29 * extract<7:0>(v8518))
  t515 = (0x2a * extract<7:0>(v8518))
  t516 = (0x2b * extract<7:0>(v8518))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140181bea: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142551c61: mov rbp, rsp
    rbp = v2770;

    // 0x142551c6b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142551c76: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142551c7f: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x142551c87: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x142551ca6: mov rax, r13
    rax = v2839;

    // 0x142551ccb: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142551cea: mov r11, rsi
    r11 = v2910;

    // 0x142551d08: imul rdi, rcx
    rdi = v2853;

    // 0x142551d0f: mov rsi, rdi
    rsi = v2943;

    // 0x142551d22: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x142551d2e: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x142551d3a: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x142551d49: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x142551d58: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x142551d60: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x142551d68: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x142551d77: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x142551d86: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x142551dad: mov rax, rdx
    rax = v3074;

    // 0x142551dc8: or rdx, rsi
    rdx = v3089;

    // 0x142551dcf: mov rax, r13
    rax = v2839;

    // 0x142551dd5: imul rax, rcx
    rax = v3146;

    // 0x142551e00: mov r10, rdx
    r10 = v3200;

    // 0x142551e10: mov rax, rdi
    rax = v3003;

    // 0x142551e3a: sub rsi, rdx
    rsi = v3254;

    // 0x142551e5a: sub rsi, rdx
    rsi = v3289;

    // 0x142551e5d: lea rcx, [rdx + r13]
    rcx = v2839;

    // 0x142551e65: add rcx, rdi
    rcx = v3305;

    // 0x142551e6c: sub rsi, rdi
    rsi = v3297;

    // 0x142551eb5: sub rdx, rsi
    rdx = v3410;

    // 0x142551ed5: add r13, rsi
    r13 = v2839;

    // 0x142551ed8: sub rdx, rsi
    rdx = v3445;

    // 0x142551ee3: add r13, rdi
    r13 = v3453;

    // 0x142551eea: sub rdx, rdi
    rdx = v3461;

    // 0x142551f30: add rdi, rax
    rdi = v3534;

    // 0x142551f64: sub rax, rdx
    rax = v3631;

    // 0x142551f77: add rdi, rdx
    rdi = v3657;

    // 0x142551f7e: add rdi, rsi
    rdi = v3665;

    // 0x142551f8d: mov rdi, r9
    rdi = v3031;

    // 0x142551f97: mov r13, r9
    r13 = v3031;

    // 0x142551f9a: and r13, rax
    r13 = t1;

    // 0x142551fa4: mov r10, r15
    r10 = v3029;

    // 0x142551faa: mov r8, r15
    r8 = v3029;

    // 0x142551fb4: shr rdi, 0x19
    rdi = t2;

    // 0x142551fb8: and rdi, rax
    rdi = t3;

    // 0x142551fbb: mov rax, r13
    rax = v3713;

    // 0x142551fc6: mov r9, r13
    r9 = v3713;

    // 0x142551fcd: mov r14, r9
    r14 = v3789;

    // 0x142551fd4: add r14, rax
    r14 = v3772;

    // 0x142551fd7: mov r11, rdi
    r11 = v3763;

    // 0x142551fde: mov rax, r11
    rax = v3812;

    // 0x142551fe5: add rax, r14
    rax = v3802;

    // 0x142551fef: mov r12, r14
    r12 = v3802;

    // 0x142552002: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3046;

    // 0x142552009: lea r15d, [rax + rsi]
    r15 = t4;

    // 0x142552011: mov ecx, r15d
    rcx = t4;

    // 0x142552014: sub r15d, eax
    r15 = t4;

    // 0x14255201b: mov rax, qword ptr [rbp - 0x10]
    rax = v3340;

    // 0x142552027: mov rax, qword ptr [rbp - 0x18]
    rax = v3513;

    // 0x142552038: mov ebx, esi
    rbx = t5;

    // 0x14255203a: and ebx, eax
    rbx = t6;

    // 0x14255203c: and ecx, eax
    rcx = t7;

    // 0x14255203e: and r15d, eax
    r15 = t8;

    // 0x142552041: shr rsi, 0x1e
    rsi = t9;

    // 0x142552045: mov r14d, esi
    r14 = t10;

    // 0x142552048: and r14d, eax
    r14 = t11;

    // 0x142552058: add esi, r14d
    rsi = t12;

    // 0x142552067: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3031;

    // 0x14255206e: shr rcx, 0x32
    rcx = t13;

    // 0x142552076: mov rax, qword ptr [rbp - 0x90]
    rax = v3029;

    // 0x142552085: mov r8, rdx
    r8 = v3855;

    // 0x1425520c4: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3046;

    // 0x1425520cb: mov rax, rdi
    rax = v4191;

    // 0x1425520ce: shr rax, 0x1d
    rax = t14;

    // 0x1425520da: mov ecx, esi
    rcx = t12;

    // 0x1425520dc: sub ecx, edx
    rcx = t12;

    // 0x1425520de: add ecx, r8d
    rcx = t12;

    // 0x1425520e1: mov eax, ecx
    rax = t12;

    // 0x1425520e3: shl rcx, 0x1e
    rcx = t15;

    // 0x1425520e7: or r15, rcx
    r15 = t16;

    // 0x1425520ea: mov r9, rdi
    r9 = v4191;

    // 0x1425520ed: shr r9, 0x3b
    r9 = t17;

    // 0x142552101: and eax, r10d
    rax = t18;

    // 0x142552104: add esi, r8d
    rsi = t12;

    // 0x142552107: and esi, r10d
    rsi = t19;

    // 0x14255210a: shr rdi, 0x3c
    rdi = t20;

    // 0x14255212e: seta al
    rax = t21;

    // 0x142552141: add cl, dil
    rcx = t22;

    // 0x142552144: add cl, r14b
    rcx = t22;

    // 0x142552147: sub cl, bl
    rcx = t22;

    // 0x142552153: and rdx, r15
    rdx = t23;

    // 0x142552156: movzx eax, cl
    rax = t24;

    // 0x142552159: shl rax, 0x3c
    rax = t25;

    // 0x14255215d: or rdx, rax
    rdx = t26;

    // 0x14255216a: mov r13, qword ptr [rbp - 0x60]
    r13 = v2820;

    // 0x14255217e: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3003;

    // 0x142552185: sub rcx, rdx
    rcx = t27;

    // 0x142552188: mov rdi, rdx
    rdi = v4453;

    // 0x14255218f: add rax, rcx
    rax = t28;

    // 0x142552192: mov r12, qword ptr [rbp - 0x68]
    r12 = v3202;

    // 0x1425521a7: add rdx, rcx
    rdx = t29;

    // 0x1425521aa: sub rdx, rax
    rdx = v4527;

    // 0x1425521b7: add rsi, rdx
    rsi = t30;

    // 0x1425521c7: add rdx, rcx
    rdx = t31;

    // 0x1425521ca: sub rdx, rax
    rdx = v4562;

    // 0x1425521cd: add rax, rdi
    rax = v4491;

    // 0x1425521d5: add rax, rsi
    rax = v4578;

    // 0x1425521d8: sub rdx, rsi
    rdx = v4570;

    // 0x1425521e5: add rcx, rdx
    rcx = t32;

    // 0x1425521ed: add rcx, rax
    rcx = v4590;

    // 0x142552201: mov r9, qword ptr [rbp - 0x90]
    r9 = v3029;

    // 0x142552208: mov rsi, r9
    rsi = v4641;

    // 0x14255220b: xor rsi, rdx
    rsi = v4639;

    // 0x142552212: mov rcx, rsi
    rcx = v4652;

    // 0x142552219: mov rax, rsi
    rax = v4652;

    // 0x14255222d: mov r8, r9
    r8 = v4641;

    // 0x142552230: mov r10, r9
    r10 = v4641;

    // 0x142552233: xor r8, rdi
    r8 = v4681;

    // 0x14255223a: mov rcx, r8
    rcx = v4694;

    // 0x142552241: mov r9, r8
    r9 = v4694;

    // 0x142552263: mov rdi, r10
    rdi = v4685;

    // 0x142552266: xor rdi, rsi
    rdi = v4745;

    // 0x14255226d: mov rcx, rdi
    rcx = v4756;

    // 0x142552274: mov rdx, rdi
    rdx = v4756;

    // 0x142552292: mov rdi, r10
    rdi = v4685;

    // 0x142552295: xor rdi, rsi
    rdi = v4803;

    // 0x14255229c: mov rcx, rdi
    rcx = v4814;

    // 0x1425522a3: mov r8, rdi
    r8 = v4814;

    // 0x1425522fb: mov r8, r10
    r8 = v4685;

    // 0x1425522fe: xor r8, rdi
    r8 = v4923;

    // 0x142552305: mov rcx, r8
    rcx = v4934;

    // 0x14255230c: mov r9, r8
    r9 = v4934;

    // 0x142552316: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3126;

    // 0x14255231a: mov r11, qword ptr [rbp - 0x48]
    r11 = v3154;

    // 0x142552343: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2943;

    // 0x142552347: mov rax, qword ptr [rax + rcx]
    rax = v4685;

    // 0x14255234f: mov rax, qword ptr [rbp - 0x40]
    rax = v3311;

    // 0x142552353: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3905;

    // 0x142552357: mov rax, qword ptr [rcx + rax]
    rax = v4685;

    // 0x142552362: mov rax, qword ptr [rbp - 0x38]
    rax = v3484;

    // 0x142552366: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3922;

    // 0x14255236a: mov r15, qword ptr [rcx + rax]
    r15 = v4685;

    // 0x142552378: mov r14, rax
    r14 = v5050;

    // 0x142552389: mov r10, qword ptr [rbp - 0x30]
    r10 = v2990;

    // 0x14255238d: mov r8, r10
    r8 = v5072;

    // 0x142552390: xor r8, rdi
    r8 = t33;

    // 0x142552393: imul r8, rdi
    r8 = t34;

    // 0x142552397: mov rcx, r8
    rcx = v5083;

    // 0x14255239a: shr rcx, 0x3c
    rcx = t35;

    // 0x14255239e: mov rsi, r8
    rsi = v5083;

    // 0x1425523a1: shr rsi, 0x20
    rsi = t36;

    // 0x1425523a5: shr rsi, cl
    rsi = t37;

    // 0x1425523b2: mov r11, r10
    r11 = v5072;

    // 0x1425523b5: xor r11, r9
    r11 = t38;

    // 0x1425523b8: imul r11, r9
    r11 = t39;

    // 0x1425523bc: mov rcx, r11
    rcx = v5123;

    // 0x1425523bf: shr rcx, 0x3c
    rcx = t40;

    // 0x1425523c3: mov rax, r11
    rax = v5123;

    // 0x1425523c6: shr rax, 0x20
    rax = t41;

    // 0x1425523ca: shr rax, cl
    rax = t42;

    // 0x1425523cd: xor rsi, r8
    rsi = t43;

    // 0x1425523d0: imul rsi, rdi
    rsi = t44;

    // 0x1425523d4: xor rax, r11
    rax = t45;

    // 0x1425523d7: imul rax, r9
    rax = t46;

    // 0x1425523db: xor rsi, rax
    rsi = t47;

    // 0x1425523e8: xor rdx, rsi
    rdx = t48;

    // 0x1425523fc: mov rdi, r10
    rdi = v5072;

    // 0x1425523ff: xor rdi, rsi
    rdi = t49;

    // 0x142552402: imul rdi, rsi
    rdi = t50;

    // 0x142552406: mov rcx, rdi
    rcx = v5212;

    // 0x142552409: shr rcx, 0x3c
    rcx = t51;

    // 0x14255240d: mov r8, rdi
    r8 = v5212;

    // 0x142552410: shr r8, 0x20
    r8 = t52;

    // 0x142552414: shr r8, cl
    r8 = t53;

    // 0x142552417: xor r8, rdi
    r8 = t54;

    // 0x14255241a: imul r8, rsi
    r8 = t55;

    // 0x14255241e: xor r8, rax
    r8 = t56;

    // 0x14255242b: xor rcx, r8
    rcx = t57;

    // 0x14255242e: mov r11, rcx
    r11 = v5261;

    // 0x142552442: mov rdi, r10
    rdi = v5072;

    // 0x142552445: xor rdi, rsi
    rdi = t58;

    // 0x142552448: imul rdi, rsi
    rdi = t59;

    // 0x14255244c: mov rcx, rdi
    rcx = v5292;

    // 0x14255244f: shr rcx, 0x3c
    rcx = t60;

    // 0x142552453: mov r9, rdi
    r9 = v5292;

    // 0x142552456: shr r9, 0x20
    r9 = t61;

    // 0x14255245a: shr r9, cl
    r9 = t62;

    // 0x14255245d: xor r9, rdi
    r9 = t63;

    // 0x142552460: imul r9, rsi
    r9 = t64;

    // 0x142552464: xor r9, rax
    r9 = t65;

    // 0x142552471: xor rcx, r9
    rcx = t66;

    // 0x142552474: mov r9, rcx
    r9 = v5341;

    // 0x142552482: mov rcx, r13
    rcx = v4462;

    // 0x142552491: mov r14, r13
    r14 = v4462;

    // 0x1425524a5: sub rsi, rbx
    rsi = v5402;

    // 0x1425524ac: mov rcx, r11
    rcx = v5268;

    // 0x1425524af: or rcx, rdx
    rcx = t67;

    // 0x1425524b2: or rcx, r9
    rcx = t68;

    // 0x1425524ba: sete cl
    rcx = t69;

    // 0x1425524c0: mov r8, rcx
    r8 = v5436;

    // 0x1425524d1: xor r10, rdi
    r10 = t70;

    // 0x1425524d4: imul r10, rdi
    r10 = t71;

    // 0x1425524d8: mov rcx, r10
    rcx = v5465;

    // 0x1425524db: shr rcx, 0x3c
    rcx = t72;

    // 0x1425524df: mov r11, r10
    r11 = v5465;

    // 0x1425524e2: shr r11, 0x20
    r11 = t73;

    // 0x1425524e6: shr r11, cl
    r11 = t74;

    // 0x1425524e9: xor r11, r10
    r11 = t75;

    // 0x1425524ec: imul r11, rdi
    r11 = t76;

    // 0x1425524f0: xor r11, rax
    r11 = t77;

    // 0x1425524f3: add rsi, rbx
    rsi = v5361;

    // 0x1425524f6: sub r11, rsi
    r11 = v5505;

    // 0x142552503: add r10, r11
    r10 = t78;

    // 0x14255250a: add r10, rsi
    r10 = v5512;

    // 0x142552517: mov r9, r15
    r9 = v5044;

    // 0x14255251a: xor r9, rdi
    r9 = v5550;

    // 0x142552521: mov rcx, r9
    rcx = v5561;

    // 0x142552528: mov rsi, r9
    rsi = v5561;

    // 0x14255253c: mov rbx, r15
    rbx = v5044;

    // 0x14255253f: xor rbx, r11
    rbx = v5590;

    // 0x142552546: mov rcx, rbx
    rcx = v5601;

    // 0x14255254d: mov rax, rbx
    rax = v5601;

    // 0x14255257f: mov r9, r15
    r9 = v5044;

    // 0x142552582: xor r9, rsi
    r9 = v5668;

    // 0x142552589: mov rcx, r9
    rcx = v5679;

    // 0x142552590: mov r11, r9
    r11 = v5679;

    // 0x1425525b4: mov r12, r13
    r12 = v4462;

    // 0x1425525b7: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2912;

    // 0x1425525c7: sub r9, r10
    r9 = v5748;

    // 0x1425525f4: mov rbx, r15
    rbx = v5044;

    // 0x1425525f7: xor rbx, r11
    rbx = v5795;

    // 0x1425525fe: mov rcx, rbx
    rcx = v5817;

    // 0x142552605: mov r14, rbx
    r14 = v5817;

    // 0x14255260c: shr r14, cl
    r14 = v5832;

    // 0x14255264c: xor r15, rdi
    r15 = v5915;

    // 0x142552653: mov rcx, r15
    rcx = v5924;

    // 0x14255265a: mov r11, r15
    r11 = v5924;

    // 0x14255266e: sub r11, r10
    r11 = v5964;

    // 0x142552671: sub r11, r9
    r11 = v5971;

    // 0x14255267e: mov r8, qword ptr [rbp - 0x108]
    r8 = v2964;

    // 0x142552685: mov r14, r8
    r14 = v5989;

    // 0x14255268f: mov rcx, r14
    rcx = v6000;

    // 0x142552696: mov rax, r14
    rax = v6000;

    // 0x1425526be: mov r14, r8
    r14 = v5989;

    // 0x1425526c8: mov rcx, r14
    rcx = v6061;

    // 0x1425526cf: mov rdi, r14
    rdi = v6061;

    // 0x1425526ed: mov r14, r8
    r14 = v5989;

    // 0x1425526f7: mov rcx, r14
    rcx = v6119;

    // 0x1425526fe: mov r15, r14
    r15 = v6119;

    // 0x142552739: mov r14, r8
    r14 = v5989;

    // 0x142552743: mov rcx, r14
    rcx = v6202;

    // 0x14255274a: mov r15, r14
    r15 = v6202;

    // 0x14255276f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2878;

    // 0x142552779: mov rbx, r12
    rbx = v5737;

    // 0x142552780: add r11, r10
    r11 = v5542;

    // 0x14255278d: sub r14, r11
    r14 = v6285;

    // 0x1425527af: mov r15, r8
    r15 = v5989;

    // 0x1425527b9: mov rcx, r15
    rcx = v6339;

    // 0x1425527c0: mov r12, r15
    r12 = v6339;

    // 0x1425527d6: sub r12, r10
    r12 = v6386;

    // 0x1425527d9: sub r12, r9
    r12 = v6393;

    // 0x1425527dc: sub r12, r13
    r12 = v6401;

    // 0x1425527df: sub r12, r14
    r12 = v6409;

    // 0x1425527ef: add r11, qword ptr [rbp - 0xb8]
    r11 = v2792;

    // 0x1425527f6: add r11, r14
    r11 = v6435;

    // 0x14255280a: mov r9, rsi
    r9 = v6368;

    // 0x142552811: add rcx, rax
    rcx = v6453;

    // 0x142552818: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2805;

    // 0x14255281c: mov r10, qword ptr [rbp - 0x30]
    r10 = v2990;

    // 0x142552820: sub rdi, r10
    rdi = t79;

    // 0x142552823: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5050;

    // 0x142552833: mov r13, qword ptr [rbp - 0xf0]
    r13 = v5027;

    // 0x14255283a: mov rdx, r13
    rdx = v6532;

    // 0x142552840: add r10, rsi
    r10 = v6499;

    // 0x142552843: sub rdx, r10
    rdx = t80;

    // 0x142552846: mov r11, qword ptr [rbp - 0x38]
    r11 = v5384;

    // 0x14255284e: add rsi, rdx
    rsi = v6561;

    // 0x142552859: mov rax, r13
    rax = v6532;

    // 0x14255285f: sub rdi, rsi
    rdi = v6501;

    // 0x142552868: mov r14, r13
    r14 = v6532;

    // 0x142552870: sub rax, r10
    rax = t80;

    // 0x142552873: sub r14, r10
    r14 = t80;

    // 0x142552876: lea rcx, [r10 + rdx]
    rcx = v6543;

    // 0x14255287a: sub rax, rdx
    rax = v6633;

    // 0x14255287d: sub r14, rdx
    r14 = v6641;

    // 0x142552880: mov rdx, rdi
    rdx = v6599;

    // 0x142552888: add rcx, rdx
    rcx = v6649;

    // 0x14255288b: sub rax, rdx
    rax = v6651;

    // 0x14255288e: sub r14, rdx
    r14 = v6659;

    // 0x142552891: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5897;

    // 0x142552895: mov rdx, rdi
    rdx = v6697;

    // 0x142552898: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5758;

    // 0x14255289c: or rdx, rsi
    rdx = v6701;

    // 0x1425528a7: add rcx, rax
    rcx = v6673;

    // 0x1425528aa: sub r14, rax
    r14 = v6689;

    // 0x1425528ad: or r9, qword ptr [rbp - 0x20]
    r9 = v6295;

    // 0x1425528b5: add r14, rcx
    r14 = v6725;

    // 0x1425528bc: mov rax, qword ptr [rbp - 0xd8]
    rax = v5341;

    // 0x1425528c3: or rax, qword ptr [rbp - 0xe0]
    rax = t81;

    // 0x1425528ca: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2880;

    // 0x1425528d1: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3033;

    // 0x1425528d8: sub rdx, rcx
    rdx = t82;

    // 0x1425528db: or rax, qword ptr [rbp - 0xe8]
    rax = t83;

    // 0x1425528e2: setne al
    rax = t84;

    // 0x1425528e5: or al, byte ptr [rbp - 1]
    rax = t85;

    // 0x1425528e8: movzx eax, al
    rax = t86;

    // 0x1425528ee: mov r10, r9
    r10 = v6741;

    // 0x1425528f8: or r10, rsi
    r10 = v6701;

    // 0x1425528fb: or r10, rax
    r10 = v6812;

    // 0x1425528fe: or r10, rdi
    r10 = v6697;

    // 0x142552905: mov rax, rdx
    rax = v6784;

    // 0x14255290c: add rax, rcx
    rax = v6780;

    // 0x142552916: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5010;

    // 0x14255291a: mov rcx, rsi
    rcx = v6889;

    // 0x142552934: mov rax, rsi
    rax = v6889;

    // 0x142552945: or rax, rdx
    rax = v6904;

    // 0x142552958: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5873;

    // 0x142552971: or rcx, r9
    rcx = v6994;

    // 0x142552974: imul rcx, r8
    rcx = v6950;

    // 0x142552985: mov rdi, qword ptr [rbp - 0x128]
    rdi = v2977;

    // 0x14255298c: or eax, edi
    rax = t87;

    // 0x14255298e: lea r8d, [rdi + r13]
    r8 = t88;

    // 0x142552992: mov ecx, r8d
    rcx = t88;

    // 0x1425529a2: and ecx, ebx
    rcx = t89;

    // 0x1425529a7: mov r9, r13
    r9 = v6532;

    // 0x1425529b3: mov r15, rdi
    r15 = v7028;

    // 0x1425529b6: shr r15, 0x1a
    r15 = t90;

    // 0x1425529ba: lea r14d, [r9 + r15]
    r14 = t91;

    // 0x1425529be: or r9d, r15d
    r9 = t92;

    // 0x1425529c6: seta r12b
    r12 = t93;

    // 0x1425529d0: seta r11b
    r11 = t94;

    // 0x1425529d4: add r14d, r12d
    r14 = t95;

    // 0x1425529d7: mov ecx, r14d
    rcx = t95;

    // 0x1425529da: and ecx, ebx
    rcx = t96;

    // 0x1425529dc: sub r14d, r9d
    r14 = t97;

    // 0x1425529df: sub r14d, r11d
    r14 = t98;

    // 0x1425529e2: and ebx, r14d
    rbx = t99;

    // 0x1425529e5: shl r14, 0x1a
    r14 = t100;

    // 0x1425529e9: or r8, r14
    r8 = v7194;

    // 0x1425529ec: shr rdi, 0x34
    rdi = t101;

    // 0x1425529f0: mov r14, r13
    r14 = v6532;

    // 0x1425529fa: or esi, edi
    rsi = t102;

    // 0x142552a00: seta al
    rax = t103;

    // 0x142552a03: add r15d, r12d
    r15 = t104;

    // 0x142552a0f: sete dl
    rdx = t105;

    // 0x142552a12: and edx, r12d
    rdx = t106;

    // 0x142552a15: or edx, eax
    rdx = t107;

    // 0x142552a1b: seta al
    rax = t108;

    // 0x142552a28: mov r10, qword ptr [rbp - 0x118]
    r10 = v3677;

    // 0x142552a2f: mov rbx, qword ptr [rbp - 0x100]
    rbx = v4620;

    // 0x142552a3a: add r9d, r11d
    r9 = t109;

    // 0x142552a3d: neg r9d
    r9 = t110;

    // 0x142552a49: sete cl
    rcx = t111;

    // 0x142552a4c: and ecx, r11d
    rcx = t112;

    // 0x142552a4f: or ecx, eax
    rcx = t113;

    // 0x142552a51: add ecx, esi
    rcx = t114;

    // 0x142552a53: add r14d, edi
    r14 = t115;

    // 0x142552a56: add r14d, edx
    r14 = t116;

    // 0x142552a59: sub r14d, ecx
    r14 = t117;

    // 0x142552a66: and rax, r8
    rax = t118;

    // 0x142552a69: shl r14, 0x34
    r14 = t119;

    // 0x142552a6d: or rax, r14
    rax = t120;

    // 0x142552a70: mov cl, byte ptr [rbp - 0x58]
    rcx = t121;

    // 0x142552a73: or cl, byte ptr [rbp - 1]
    rcx = t122;

    // 0x142552a7c: or rcx, qword ptr [rbp - 0x10]
    rcx = v7446;

    // 0x142552a80: mov r12, qword ptr [rbp - 0x138]
    r12 = v3016;

    // 0x142552a87: sub r12, rax
    r12 = t123;

    // 0x142552a8a: imul r12, rcx
    r12 = v7462;

    // 0x142552a8e: add r12, rax
    r12 = t124;

    // 0x142552a91: mov rax, r13
    rax = v6532;

    // 0x142552a94: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3031;

    // 0x142552a9b: or rax, rdi
    rax = v7484;

    // 0x142552a9e: lea r8, [rdi + r13]
    r8 = v7484;

    // 0x142552aa2: mov rcx, r8
    rcx = v7493;

    // 0x142552aa8: mov rax, rdi
    rax = v7484;

    // 0x142552ab5: and rax, r9
    rax = t125;

    // 0x142552ab8: and rcx, r9
    rcx = t126;

    // 0x142552abb: mov rdx, r13
    rdx = v6532;

    // 0x142552ac2: shr rdi, 0x24
    rdi = t127;

    // 0x142552ac8: or esi, edi
    rsi = t128;

    // 0x142552acd: adc edx, edi
    rdx = t129;

    // 0x142552ad5: sbb edx, esi
    rdx = t130;

    // 0x142552ad7: shl rdx, 0x24
    rdx = t131;

    // 0x142552adb: sub r8, r12
    r8 = t132;

    // 0x142552ade: add r8, rdx
    r8 = t133;

    // 0x142552ae4: mov r10, qword ptr [rbp - 0x98]
    r10 = v3046;

    // 0x142552aeb: or eax, r10d
    rax = t134;

    // 0x142552aee: lea r9d, [r10 + r13]
    r9 = t135;

    // 0x142552af2: mov ecx, r9d
    rcx = t135;

    // 0x142552b09: and ecx, r15d
    rcx = t136;

    // 0x142552b0f: mov r14, r13
    r14 = v6532;

    // 0x142552b1c: mov rax, qword ptr [rbp - 0x70]
    rax = v4195;

    // 0x142552b20: lea esi, [r14 + rax]
    rsi = t137;

    // 0x142552b24: or r14d, eax
    r14 = t138;

    // 0x142552b2b: seta bl
    rbx = t139;

    // 0x142552b34: seta r11b
    r11 = t140;

    // 0x142552b38: add esi, ebx
    rsi = t141;

    // 0x142552b3a: mov edx, esi
    rdx = t141;

    // 0x142552b3c: and edx, r15d
    rdx = t142;

    // 0x142552b3f: sub esi, r14d
    rsi = t143;

    // 0x142552b42: sub esi, r11d
    rsi = t144;

    // 0x142552b45: and r15d, esi
    r15 = t145;

    // 0x142552b48: shl rsi, 0x1d
    rsi = t146;

    // 0x142552b4c: or r9, rsi
    r9 = v7778;

    // 0x142552b53: shr r10, 0x3a
    r10 = t147;

    // 0x142552b5a: or cl, r10b
    rcx = t148;

    // 0x142552b5f: seta dil
    rdi = t149;

    // 0x142552b63: add eax, ebx
    rax = t150;

    // 0x142552b6a: sete sil
    rsi = t151;

    // 0x142552b6e: and bl, sil
    rbx = t152;

    // 0x142552b71: or bl, dil
    rbx = t153;

    // 0x142552b77: mov r15, qword ptr [rbp - 0x130]
    r15 = v2673;

    // 0x142552b7e: mov rax, qword ptr [rbp - 0x28]
    rax = v6478;

    // 0x142552b85: mov rax, qword ptr [rbp - 0x60]
    rax = v6752;

    // 0x142552b8d: mov rax, qword ptr [rbp - 0xa0]
    rax = v6870;

    // 0x142552b98: mov rax, qword ptr [rbp - 0x88]
    rax = v7007;

    // 0x142552ba3: seta al
    rax = t154;

    // 0x142552ba6: add r14d, r11d
    r14 = t155;

    // 0x142552ba9: neg r14d
    r14 = t156;

    // 0x142552bb3: sete dl
    rdx = t157;

    // 0x142552bb6: add r13b, r10b
    r13 = t148;

    // 0x142552bb9: add r13b, bl
    r13 = t158;

    // 0x142552bbc: and r11b, dl
    r11 = t159;

    // 0x142552bbf: or r11b, al
    r11 = t160;

    // 0x142552bc2: add r11b, cl
    r11 = t161;

    // 0x142552bc5: sub r13b, r11b
    r13 = t162;

    // 0x142552bd2: and rax, r9
    rax = t163;

    // 0x142552bd5: movzx ecx, r13b
    rcx = t164;

    // 0x142552bd9: shl rcx, 0x3a
    rcx = t165;

    // 0x142552bdd: sub rax, r12
    rax = t166;

    // 0x142552be0: add rax, rcx
    rax = t167;

    // 0x142552be3: sub rax, r8
    rax = v8022;

    // 0x142552be6: mov r11, qword ptr [rbp - 0xc0]
    r11 = v6741;

    // 0x142552bf1: add rax, r12
    rax = v7474;

    // 0x142552bf4: add rax, r8
    rax = v8044;

    // 0x142552c08: mov r8, qword ptr [rbp - 0x18]
    r8 = v5050;

    // 0x142552c1a: add rax, rsi
    rax = v8079;

    // 0x142552c1d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5384;

    // 0x142552c25: or rcx, r8
    rcx = v8073;

    // 0x142552c28: mov r10, qword ptr [rbp - 0x10]
    r10 = v5436;

    // 0x142552c2c: or rcx, r10
    rcx = v8102;

    // 0x142552c2f: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3029;

    // 0x142552c36: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4453;

    // 0x142552c3a: sub rdi, rdx
    rdi = t168;

    // 0x142552c41: mov r9, qword ptr [rbp - 0x50]
    r9 = v5010;

    // 0x142552c45: sub r9, rdx
    r9 = t168;

    // 0x142552c48: sub r9, rcx
    r9 = v8129;

    // 0x142552c50: add rdx, rcx
    rdx = v8113;

    // 0x142552c53: sub rdi, rcx
    rdi = v8115;

    // 0x142552c56: add rdx, r9
    rdx = v8149;

    // 0x142552c59: sub rdi, r9
    rdi = v8157;

    // 0x142552c60: add rdi, rdx
    rdi = v8165;

    // 0x142552c6a: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3059;

    // 0x142552c71: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5044;

    // 0x142552c78: sub rdx, rcx
    rdx = t169;

    // 0x142552c80: add rdx, rcx
    rdx = v8204;

    // 0x142552cb7: sub rsi, rax
    rsi = v8075;

    // 0x142552cc4: add rdx, rsi
    rdx = v8282;

    // 0x142552ccb: sub rsi, rdx
    rsi = v8274;

    // 0x142552cd8: add rdi, rsi
    rdi = v8304;

    // 0x142552ce0: sub rsi, rdi
    rsi = v8296;

    // 0x142552ced: add r8, rsi
    r8 = v8326;

    // 0x142552cf5: sub rsi, r8
    rsi = v8318;

    // 0x142552d02: add r9, rsi
    r9 = v8348;

    // 0x142552d0a: sub rsi, r9
    rsi = v8340;

    // 0x142552d17: add r10, rsi
    r10 = v8370;

    // 0x142552d1f: add rcx, qword ptr [rbp - 0xb0]
    rcx = v3003;

    // 0x142552d26: add rcx, rax
    rcx = v8384;

    // 0x142552d29: add rcx, rdx
    rcx = v8392;

    // 0x142552d2c: add rcx, rdi
    rcx = v8400;

    // 0x142552d2f: add rcx, r8
    rcx = v8408;

    // 0x142552d32: add rcx, r9
    rcx = v8416;

    // 0x142552d35: add rcx, r10
    rcx = v8424;

    // 0x142552d49: mov r12, r15
    r12 = v7865;

    // 0x142552d53: pop rbp
    rbp = v2057;

    // 0x1404379ae: mov rsp, r12
    rsp = v8458;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7880;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7893;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7906;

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
    r9 = v8052;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8185;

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
    rdx = v8220;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404379be: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t170;
    *(uint8_t*)0x7fff001fee4e = t171;
    *(uint8_t*)0x7fff001fee4d = t172;
    *(uint8_t*)0x7fff001fee4c = t173;
    *(uint8_t*)0x7fff001fee4b = t174;
    *(uint8_t*)0x7fff001fee4a = t175;
    *(uint8_t*)0x7fff001fee49 = t176;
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
    *(uint8_t*)0x7fff001fee77 = t177;
    *(uint8_t*)0x7fff001fee76 = t178;
    *(uint8_t*)0x7fff001fee75 = t179;
    *(uint8_t*)0x7fff001fee74 = t180;
    *(uint8_t*)0x7fff001fee73 = t181;
    *(uint8_t*)0x7fff001fee72 = t182;
    *(uint8_t*)0x7fff001fee71 = t183;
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
    *(uint8_t*)0x7fff001fee97 = t184;
    *(uint8_t*)0x7fff001fee96 = t185;
    *(uint8_t*)0x7fff001fee95 = t186;
    *(uint8_t*)0x7fff001fee94 = t187;
    *(uint8_t*)0x7fff001fee93 = t188;
    *(uint8_t*)0x7fff001fee92 = t189;
    *(uint8_t*)0x7fff001fee91 = t190;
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
    *(uint8_t*)0x7fff001feecf = t191;
    *(uint8_t*)0x7fff001feece = t192;
    *(uint8_t*)0x7fff001feecd = t193;
    *(uint8_t*)0x7fff001feecc = t194;
    *(uint8_t*)0x7fff001feecb = t195;
    *(uint8_t*)0x7fff001feeca = t196;
    *(uint8_t*)0x7fff001feec9 = t197;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t198;
    *(uint8_t*)0x7fff001fee26 = t199;
    *(uint8_t*)0x7fff001fee25 = t200;
    *(uint8_t*)0x7fff001fee24 = t201;
    *(uint8_t*)0x7fff001fee23 = t202;
    *(uint8_t*)0x7fff001fee22 = t203;
    *(uint8_t*)0x7fff001fee21 = t204;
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
    *(uint8_t*)0x7fff001fef2f = t205;
    *(uint8_t*)0x7fff001fef2e = t206;
    *(uint8_t*)0x7fff001fef2d = t207;
    *(uint8_t*)0x7fff001fef2c = t208;
    *(uint8_t*)0x7fff001fef2b = t209;
    *(uint8_t*)0x7fff001fef2a = t210;
    *(uint8_t*)0x7fff001fef29 = t211;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t212;
    *(uint8_t*)0x7fff001fef3e = t213;
    *(uint8_t*)0x7fff001fef3d = t214;
    *(uint8_t*)0x7fff001fef3c = t215;
    *(uint8_t*)0x7fff001fef3b = t216;
    *(uint8_t*)0x7fff001fef3a = t217;
    *(uint8_t*)0x7fff001fef39 = t218;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t219;
    *(uint8_t*)0x7fff001fef46 = t220;
    *(uint8_t*)0x7fff001fef45 = t221;
    *(uint8_t*)0x7fff001fef44 = t222;
    *(uint8_t*)0x7fff001fef43 = t223;
    *(uint8_t*)0x7fff001fef42 = t224;
    *(uint8_t*)0x7fff001fef41 = t225;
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
    *(uint8_t*)0x7fff001fef67 = t226;
    *(uint8_t*)0x7fff001fef66 = t227;
    *(uint8_t*)0x7fff001fef65 = t228;
    *(uint8_t*)0x7fff001fef64 = t229;
    *(uint8_t*)0x7fff001fef63 = t230;
    *(uint8_t*)0x7fff001fef62 = t231;
    *(uint8_t*)0x7fff001fef61 = t232;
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
    *(uint8_t*)0x7fff001fef97 = t233;
    *(uint8_t*)0x7fff001fef96 = t234;
    *(uint8_t*)0x7fff001fef95 = t235;
    *(uint8_t*)0x7fff001fef94 = t236;
    *(uint8_t*)0x7fff001fef93 = t237;
    *(uint8_t*)0x7fff001fef92 = t238;
    *(uint8_t*)0x7fff001fef91 = t239;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t240;
    *(uint8_t*)0x7fff001fef9e = t241;
    *(uint8_t*)0x7fff001fef9d = t242;
    *(uint8_t*)0x7fff001fef9c = t243;
    *(uint8_t*)0x7fff001fef9b = t244;
    *(uint8_t*)0x7fff001fef9a = t245;
    *(uint8_t*)0x7fff001fef99 = t246;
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
    *(uint8_t*)0x7fff001fefb7 = t247;
    *(uint8_t*)0x7fff001fefb6 = t248;
    *(uint8_t*)0x7fff001fefb5 = t249;
    *(uint8_t*)0x7fff001fefb4 = t250;
    *(uint8_t*)0x7fff001fefb3 = t251;
    *(uint8_t*)0x7fff001fefb2 = t252;
    *(uint8_t*)0x7fff001fefb1 = t253;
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

    // 0x14040b030: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140181bfb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140181c0c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142551c60: push rbp
    *(uint8_t*)0x7fff001fee37 = t226;
    *(uint8_t*)0x7fff001fee36 = t227;
    *(uint8_t*)0x7fff001fee35 = t228;
    *(uint8_t*)0x7fff001fee34 = t229;
    *(uint8_t*)0x7fff001fee33 = t230;
    *(uint8_t*)0x7fff001fee32 = t231;
    *(uint8_t*)0x7fff001fee31 = t232;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142551c6f: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xf1;
    *(uint8_t*)0x7fff001fed7e = 0xf0;
    *(uint8_t*)0x7fff001fed7d = 0xd4;
    *(uint8_t*)0x7fff001fed7c = 0xd1;
    *(uint8_t*)0x7fff001fed7b = 0xd5;
    *(uint8_t*)0x7fff001fed7a = 0xcb;
    *(uint8_t*)0x7fff001fed79 = 0x2;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x142551c7b: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t254;
    *(uint8_t*)0x7fff001fedbe = t255;
    *(uint8_t*)0x7fff001fedbd = t256;
    *(uint8_t*)0x7fff001fedbc = t257;
    *(uint8_t*)0x7fff001fedbb = t258;
    *(uint8_t*)0x7fff001fedba = t259;
    *(uint8_t*)0x7fff001fedb9 = t260;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x142551cc5: cmp r14, rax
    *(bytes<0>*)<sym> = 0x6eda4c43e6b6176c;

    // 0x142551cd0: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t261;
    *(uint8_t*)0x7fff001fed16 = t262;
    *(uint8_t*)0x7fff001fed15 = t263;
    *(uint8_t*)0x7fff001fed14 = t264;
    *(uint8_t*)0x7fff001fed13 = t265;
    *(uint8_t*)0x7fff001fed12 = t266;
    *(uint8_t*)0x7fff001fed11 = t267;
    *(uint64_t*)0x7fff001fed10 = v2880;

    // 0x142551ce3: cmp r14, rax
    *(bytes<0>*)<sym> = 0x99f6627f893ed442;

    // 0x142551cf7: cmp r14, rax
    *(bytes<0>*)<sym> = 0x99f6627f893ed441;

    // 0x142551d12: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x7b;
    *(uint8_t*)0x7fff001fedde = 0x64;
    *(uint8_t*)0x7fff001feddd = 0x4e;
    *(uint8_t*)0x7fff001feddc = 0xf6;
    *(uint8_t*)0x7fff001feddb = 0x9a;
    *(uint8_t*)0x7fff001fedda = 0xcc;
    *(uint8_t*)0x7fff001fedd9 = 0xa4;
    *(uint64_t*)0x7fff001fedd8 = v2943;

    // 0x142551d1b: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v2964;

    // 0x142551d27: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t268;
    *(uint8_t*)0x7fff001fed0e = t269;
    *(uint8_t*)0x7fff001fed0d = t270;
    *(uint8_t*)0x7fff001fed0c = t271;
    *(uint8_t*)0x7fff001fed0b = t272;
    *(uint8_t*)0x7fff001fed0a = t273;
    *(uint8_t*)0x7fff001fed09 = t274;
    *(uint64_t*)0x7fff001fed08 = v2977;

    // 0x142551d36: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t275;
    *(uint8_t*)0x7fff001fee06 = t276;
    *(uint8_t*)0x7fff001fee05 = t277;
    *(uint8_t*)0x7fff001fee04 = t278;
    *(uint8_t*)0x7fff001fee03 = t279;
    *(uint8_t*)0x7fff001fee02 = t280;
    *(uint8_t*)0x7fff001fee01 = t281;
    *(uint64_t*)0x7fff001fee00 = v2990;

    // 0x142551d42: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3003;

    // 0x142551d51: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t282;
    *(uint8_t*)0x7fff001fecfe = t283;
    *(uint8_t*)0x7fff001fecfd = t284;
    *(uint8_t*)0x7fff001fecfc = t285;
    *(uint8_t*)0x7fff001fecfb = t286;
    *(uint8_t*)0x7fff001fecfa = t287;
    *(uint8_t*)0x7fff001fecf9 = t288;
    *(uint64_t*)0x7fff001fecf8 = v3016;

    // 0x142551d70: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t289;
    *(uint8_t*)0x7fff001fed96 = t290;
    *(uint8_t*)0x7fff001fed95 = t291;
    *(uint8_t*)0x7fff001fed94 = t292;
    *(uint8_t*)0x7fff001fed93 = t293;
    *(uint8_t*)0x7fff001fed92 = t294;
    *(uint8_t*)0x7fff001fed91 = t295;
    *(uint64_t*)0x7fff001fed90 = v3033;

    // 0x142551d7f: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t296;
    *(uint8_t*)0x7fff001fed9e = t297;
    *(uint8_t*)0x7fff001fed9d = t298;
    *(uint8_t*)0x7fff001fed9c = t299;
    *(uint8_t*)0x7fff001fed9b = t300;
    *(uint8_t*)0x7fff001fed9a = t301;
    *(uint8_t*)0x7fff001fed99 = t302;
    *(uint64_t*)0x7fff001fed98 = v3046;

    // 0x142551d8e: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t303;
    *(uint8_t*)0x7fff001fecf6 = t304;
    *(uint8_t*)0x7fff001fecf5 = t305;
    *(uint8_t*)0x7fff001fecf4 = t306;
    *(uint8_t*)0x7fff001fecf3 = t307;
    *(uint8_t*)0x7fff001fecf2 = t308;
    *(uint8_t*)0x7fff001fecf1 = t309;
    *(uint64_t*)0x7fff001fecf0 = v3059;

    // 0x142551dbe: cmp rsi, rax
    *(bytes<0>*)<sym> = v3089;

    // 0x142551dcb: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3126;

    // 0x142551dd9: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3154;

    // 0x142551de7: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf15d8a4c18495213;

    // 0x142551dea: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x142551dfa: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf15d8a4c18495214;

    // 0x142551e68: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3311;

    // 0x142551e7c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3340;

    // 0x142551ea1: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v3202;

    // 0x142551edb: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v2912;

    // 0x142551ee6: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v3484;

    // 0x142551efa: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3513;

    // 0x142551f18: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v2820;

    // 0x142551f81: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x63;
    *(uint8_t*)0x7fff001fed1e = 0xca;
    *(uint8_t*)0x7fff001fed1d = 0xf5;
    *(uint8_t*)0x7fff001fed1c = 0x61;
    *(uint8_t*)0x7fff001fed1b = 0xc5;
    *(uint8_t*)0x7fff001fed1a = 0x72;
    *(uint8_t*)0x7fff001fed19 = 0xe5;
    *(uint64_t*)0x7fff001fed18 = v3677;

    // 0x142551f90: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t310;
    *(uint8_t*)0x7fff001fed8e = t311;
    *(uint8_t*)0x7fff001fed8d = t312;
    *(uint8_t*)0x7fff001fed8c = t313;
    *(uint8_t*)0x7fff001fed8b = t314;
    *(uint8_t*)0x7fff001fed8a = t315;
    *(uint8_t*)0x7fff001fed89 = t316;
    *(uint64_t*)0x7fff001fed88 = v3031;

    // 0x142551f9d: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3029;

    // 0x142551fc2: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3772;

    // 0x142551fe8: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x142552009: lea r15d, [rax + rsi]
    *(bytes<0>*)<sym> = t317;

    // 0x142552017: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v2878;

    // 0x142552023: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3905;

    // 0x14255202f: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3922;

    // 0x142552038: mov ebx, esi
    *(bytes<0>*)<sym> = t317;

    // 0x14255203a: and ebx, eax
    *(bytes<0>*)<sym> = t318;

    // 0x14255203c: and ecx, eax
    *(bytes<0>*)<sym> = t319;

    // 0x14255203e: and r15d, eax
    *(bytes<0>*)<sym> = t319;

    // 0x142552045: mov r14d, esi
    *(bytes<0>*)<sym> = t320;

    // 0x142552048: and r14d, eax
    *(bytes<0>*)<sym> = t321;

    // 0x14255204b: mov dword ptr [rbp - 0x80], r14d
    *(uint8_t*)0x7fff001fedb3 = t322;
    *(uint8_t*)0x7fff001fedb2 = t323;
    *(uint8_t*)0x7fff001fedb1 = t324;
    *(uint32_t*)0x7fff001fedb0 = v3976;

    // 0x142552052: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142552058: add esi, r14d
    *(bytes<0>*)<sym> = t320;

    // 0x14255205d: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142552097: cmp qword ptr [rbp - 0x70], r12
    *(bytes<0>*)<sym> = v3772;

    // 0x1425520a9: cmp rdx, r12
    *(bytes<0>*)<sym> = v3855;

    // 0x1425520d2: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t325;
    *(uint8_t*)0x7fff001fedc6 = t326;
    *(uint8_t*)0x7fff001fedc5 = t327;
    *(uint8_t*)0x7fff001fedc4 = t328;
    *(uint8_t*)0x7fff001fedc3 = t329;
    *(uint8_t*)0x7fff001fedc2 = t330;
    *(uint8_t*)0x7fff001fedc1 = t331;
    *(uint64_t*)0x7fff001fedc0 = v4195;

    // 0x142552101: and eax, r10d
    *(bytes<0>*)<sym> = t332;

    // 0x142552107: and esi, r10d
    *(bytes<0>*)<sym> = t332;

    // 0x142552111: cmp dword ptr [rbp - 0x80], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255211b: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14255212c: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142552131: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142552156: movzx eax, cl
    *(bytes<0>*)<sym> = t333;
    *(bytes<0>*)<sym> = t334;

    // 0x14255218b: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t335;
    *(uint8_t*)0x7fff001fedb6 = t336;
    *(uint8_t*)0x7fff001fedb5 = t337;
    *(uint8_t*)0x7fff001fedb4 = t338;
    *(uint8_t*)0x7fff001fedb3 = t339;
    *(uint8_t*)0x7fff001fedb2 = t340;
    *(uint8_t*)0x7fff001fedb1 = t341;
    *(uint64_t*)0x7fff001fedb0 = v4453;

    // 0x1425521f0: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t342;
    *(uint8_t*)0x7fff001fed36 = t343;
    *(uint8_t*)0x7fff001fed35 = t344;
    *(uint8_t*)0x7fff001fed34 = t345;
    *(uint8_t*)0x7fff001fed33 = t346;
    *(uint8_t*)0x7fff001fed32 = t347;
    *(uint8_t*)0x7fff001fed31 = t348;
    *(uint64_t*)0x7fff001fed30 = v4620;

    // 0x1425522d4: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0xbc;
    *(uint8_t*)0x7fff001fed26 = 0xc7;
    *(uint8_t*)0x7fff001fed25 = 0xed;
    *(uint8_t*)0x7fff001fed24 = 0x8d;
    *(uint8_t*)0x7fff001fed23 = 0xa0;
    *(uint8_t*)0x7fff001fed22 = 0xa3;
    *(uint8_t*)0x7fff001fed21 = 0x67;
    *(uint64_t*)0x7fff001fed20 = v4879;

    // 0x14255231e: mov qword ptr [r11 + rcx], r10
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4685;

    // 0x142552336: cmp r9, rax
    *(bytes<0>*)<sym> = 0x6a308ef8a0deb468;

    // 0x14255234b: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5010;

    // 0x14255235b: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5027;

    // 0x14255237b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5050;

    // 0x1425523eb: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t349;
    *(uint8_t*)0x7fff001fed56 = t350;
    *(uint8_t*)0x7fff001fed55 = t351;
    *(uint8_t*)0x7fff001fed54 = t352;
    *(uint8_t*)0x7fff001fed53 = t353;
    *(uint8_t*)0x7fff001fed52 = t354;
    *(uint8_t*)0x7fff001fed51 = t355;
    *(uint64_t*)0x7fff001fed50 = v5183;

    // 0x142552431: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t356;
    *(uint8_t*)0x7fff001fed4e = t357;
    *(uint8_t*)0x7fff001fed4d = t358;
    *(uint8_t*)0x7fff001fed4c = t359;
    *(uint8_t*)0x7fff001fed4b = t360;
    *(uint8_t*)0x7fff001fed4a = t361;
    *(uint8_t*)0x7fff001fed49 = t362;
    *(uint64_t*)0x7fff001fed48 = v5261;

    // 0x142552477: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t363;
    *(uint8_t*)0x7fff001fed5e = t364;
    *(uint8_t*)0x7fff001fed5d = t365;
    *(uint8_t*)0x7fff001fed5c = t366;
    *(uint8_t*)0x7fff001fed5b = t367;
    *(uint8_t*)0x7fff001fed5a = t368;
    *(uint8_t*)0x7fff001fed59 = t369;
    *(uint64_t*)0x7fff001fed58 = v5341;

    // 0x142552497: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5384;

    // 0x1425524c3: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5436;

    // 0x1425525cd: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5758;

    // 0x1425525d8: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0xed;
    *(uint8_t*)0x7fff001fed66 = 0xef;
    *(uint8_t*)0x7fff001fed65 = 0xdf;
    *(uint8_t*)0x7fff001fed64 = 0xcc;
    *(uint8_t*)0x7fff001fed63 = 0xef;
    *(uint8_t*)0x7fff001fed62 = 0xf7;
    *(uint8_t*)0x7fff001fed61 = 0xf5;
    *(uint64_t*)0x7fff001fed60 = v5775;

    // 0x1425525ed: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5044;

    // 0x142552629: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0xbf;
    *(uint8_t*)0x7fff001fed6e = 0xf5;
    *(uint8_t*)0x7fff001fed6d = 0xdf;
    *(uint8_t*)0x7fff001fed6c = 0x8f;
    *(uint8_t*)0x7fff001fed6b = 0x7e;
    *(uint8_t*)0x7fff001fed6a = 0x3c;
    *(uint8_t*)0x7fff001fed69 = 0x9a;
    *(uint64_t*)0x7fff001fed68 = v5873;

    // 0x14255263e: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5897;

    // 0x142552794: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6295;

    // 0x14255280d: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6368;

    // 0x142552814: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x21;
    *(uint8_t*)0x7fff001fee0e = 0x5f;
    *(uint8_t*)0x7fff001fee0d = 0x52;
    *(uint8_t*)0x7fff001fee0c = 0x9a;
    *(uint8_t*)0x7fff001fee0b = 0x73;
    *(uint8_t*)0x7fff001fee0a = 0xe4;
    *(uint8_t*)0x7fff001fee09 = 0x9d;
    *(uint64_t*)0x7fff001fee08 = v6478;

    // 0x14255289f: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6703;

    // 0x1425528b8: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = t370;
    *(uint8_t*)0x7fff001fedd6 = t371;
    *(uint8_t*)0x7fff001fedd5 = t372;
    *(uint8_t*)0x7fff001fedd4 = t373;
    *(uint8_t*)0x7fff001fedd3 = t374;
    *(uint8_t*)0x7fff001fedd2 = t375;
    *(uint8_t*)0x7fff001fedd1 = t376;
    *(uint64_t*)0x7fff001fedd0 = v6752;

    // 0x1425528e8: movzx eax, al
    *(bytes<0>*)<sym> = t377;
    *(bytes<0>*)<sym> = t378;

    // 0x1425528f1: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6741;

    // 0x142552901: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6846;

    // 0x14255290f: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t379;
    *(uint8_t*)0x7fff001fed96 = t380;
    *(uint8_t*)0x7fff001fed95 = t381;
    *(uint8_t*)0x7fff001fed94 = t382;
    *(uint8_t*)0x7fff001fed93 = t383;
    *(uint8_t*)0x7fff001fed92 = t384;
    *(uint8_t*)0x7fff001fed91 = t385;
    *(uint64_t*)0x7fff001fed90 = v6870;

    // 0x14255293b: cmp rdx, rcx
    *(bytes<0>*)<sym> = v6904;

    // 0x14255297b: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x60;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x4;
    *(uint64_t*)0x7fff001feda8 = v7007;

    // 0x14255298c: or eax, edi
    *(bytes<0>*)<sym> = t386;

    // 0x14255298e: lea r8d, [rdi + r13]
    *(bytes<0>*)<sym> = t386;

    // 0x1425529a2: and ecx, ebx
    *(bytes<0>*)<sym> = t387;

    // 0x1425529ba: lea r14d, [r9 + r15]
    *(bytes<0>*)<sym> = t388;

    // 0x1425529be: or r9d, r15d
    *(bytes<0>*)<sym> = t388;

    // 0x1425529c4: cmp eax, ecx
    *(bytes<0>*)<sym> = t389;

    // 0x1425529cd: cmp r8d, ecx
    *(bytes<0>*)<sym> = t389;

    // 0x1425529d4: add r14d, r12d
    *(bytes<0>*)<sym> = t390;

    // 0x1425529da: and ecx, ebx
    *(bytes<0>*)<sym> = t391;

    // 0x1425529dc: sub r14d, r9d
    *(bytes<0>*)<sym> = t392;

    // 0x1425529df: sub r14d, r11d
    *(bytes<0>*)<sym> = t393;

    // 0x1425529e2: and ebx, r14d
    *(bytes<0>*)<sym> = t394;

    // 0x1425529fa: or esi, edi
    *(bytes<0>*)<sym> = t395;

    // 0x1425529fe: cmp edx, ecx
    *(bytes<0>*)<sym> = t396;

    // 0x142552a03: add r15d, r12d
    *(bytes<0>*)<sym> = t397;

    // 0x142552a08: test r15d, 0x3ffffff
    *(bytes<0>*)<sym> = t398;

    // 0x142552a12: and edx, r12d
    *(bytes<0>*)<sym> = t399;

    // 0x142552a15: or edx, eax
    *(bytes<0>*)<sym> = t400;

    // 0x142552a19: cmp ebx, ecx
    *(bytes<0>*)<sym> = t401;

    // 0x142552a36: mov qword ptr [rcx + r10], rbx
    *(uint8_t*)0x7fff001ff00f = t402;
    *(uint8_t*)0x7fff001ff00e = t403;
    *(uint8_t*)0x7fff001ff00d = t404;
    *(uint8_t*)0x7fff001ff00c = t405;
    *(uint8_t*)0x7fff001ff00b = t406;
    *(uint8_t*)0x7fff001ff00a = t407;
    *(uint8_t*)0x7fff001ff009 = t408;
    *(uint64_t*)0x7fff001ff008 = v7313;

    // 0x142552a3a: add r9d, r11d
    *(bytes<0>*)<sym> = t409;

    // 0x142552a3d: neg r9d
    *(bytes<0>*)<sym> = t410;

    // 0x142552a42: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = t411;

    // 0x142552a4c: and ecx, r11d
    *(bytes<0>*)<sym> = t412;

    // 0x142552a4f: or ecx, eax
    *(bytes<0>*)<sym> = t413;

    // 0x142552a51: add ecx, esi
    *(bytes<0>*)<sym> = t414;

    // 0x142552a53: add r14d, edi
    *(bytes<0>*)<sym> = t395;

    // 0x142552a56: add r14d, edx
    *(bytes<0>*)<sym> = t415;

    // 0x142552a59: sub r14d, ecx
    *(bytes<0>*)<sym> = t416;

    // 0x142552ac8: or esi, edi
    *(bytes<0>*)<sym> = t417;

    // 0x142552aca: cmp rcx, rax
    *(bytes<0>*)<sym> = t418;

    // 0x142552acd: adc edx, edi
    *(bytes<0>*)<sym> = t419;

    // 0x142552ad2: cmp rcx, r8
    *(bytes<0>*)<sym> = v7516;

    // 0x142552ad5: sbb edx, esi
    *(bytes<0>*)<sym> = t420;

    // 0x142552aeb: or eax, r10d
    *(bytes<0>*)<sym> = t421;

    // 0x142552aee: lea r9d, [r10 + r13]
    *(bytes<0>*)<sym> = t421;

    // 0x142552b09: and ecx, r15d
    *(bytes<0>*)<sym> = t422;

    // 0x142552b20: lea esi, [r14 + rax]
    *(bytes<0>*)<sym> = t423;

    // 0x142552b24: or r14d, eax
    *(bytes<0>*)<sym> = t423;

    // 0x142552b29: cmp edx, ecx
    *(bytes<0>*)<sym> = t424;

    // 0x142552b31: cmp r9d, ecx
    *(bytes<0>*)<sym> = t424;

    // 0x142552b38: add esi, ebx
    *(bytes<0>*)<sym> = t425;

    // 0x142552b3c: and edx, r15d
    *(bytes<0>*)<sym> = t426;

    // 0x142552b3f: sub esi, r14d
    *(bytes<0>*)<sym> = t427;

    // 0x142552b42: sub esi, r11d
    *(bytes<0>*)<sym> = t428;

    // 0x142552b45: and r15d, esi
    *(bytes<0>*)<sym> = t429;

    // 0x142552b5d: cmp edi, edx
    *(bytes<0>*)<sym> = t430;

    // 0x142552b63: add eax, ebx
    *(bytes<0>*)<sym> = t431;

    // 0x142552b65: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t432;

    // 0x142552b74: cmp r15d, edx
    *(bytes<0>*)<sym> = t433;

    // 0x142552b82: mov qword ptr [r15], rax
    *(uint8_t*)0x7fff001fee47 = 0x21;
    *(uint8_t*)0x7fff001fee46 = 0x5f;
    *(uint8_t*)0x7fff001fee45 = 0x52;
    *(uint8_t*)0x7fff001fee44 = 0x9a;
    *(uint8_t*)0x7fff001fee43 = 0x73;
    *(uint8_t*)0x7fff001fee42 = 0xe4;
    *(uint8_t*)0x7fff001fee41 = 0x9d;
    *(uint64_t*)0x7fff001fee40 = v7867;

    // 0x142552b89: mov qword ptr [r15 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t434;
    *(uint8_t*)0x7fff001fee4e = t435;
    *(uint8_t*)0x7fff001fee4d = t436;
    *(uint8_t*)0x7fff001fee4c = t437;
    *(uint8_t*)0x7fff001fee4b = t438;
    *(uint8_t*)0x7fff001fee4a = t439;
    *(uint8_t*)0x7fff001fee49 = t440;
    *(uint64_t*)0x7fff001fee48 = v7880;

    // 0x142552b94: mov qword ptr [r15 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t441;
    *(uint8_t*)0x7fff001fee76 = t442;
    *(uint8_t*)0x7fff001fee75 = t443;
    *(uint8_t*)0x7fff001fee74 = t444;
    *(uint8_t*)0x7fff001fee73 = t445;
    *(uint8_t*)0x7fff001fee72 = t446;
    *(uint8_t*)0x7fff001fee71 = t447;
    *(uint64_t*)0x7fff001fee70 = v7893;

    // 0x142552b9f: mov qword ptr [r15 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7906;

    // 0x142552ba6: add r14d, r11d
    *(bytes<0>*)<sym> = t448;

    // 0x142552ba9: neg r14d
    *(bytes<0>*)<sym> = t449;

    // 0x142552bac: test r14d, 0x1fffffff
    *(bytes<0>*)<sym> = t450;

    // 0x142552bd5: movzx ecx, r13b
    *(bytes<0>*)<sym> = t451;
    *(bytes<0>*)<sym> = t452;

    // 0x142552bf7: mov qword ptr [r15 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t453;
    *(uint8_t*)0x7fff001fef2e = t454;
    *(uint8_t*)0x7fff001fef2d = t455;
    *(uint8_t*)0x7fff001fef2c = t456;
    *(uint8_t*)0x7fff001fef2b = t457;
    *(uint8_t*)0x7fff001fef2a = t458;
    *(uint8_t*)0x7fff001fef29 = t459;
    *(uint64_t*)0x7fff001fef28 = v8052;

    // 0x142552c63: mov qword ptr [r15 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t460;
    *(uint8_t*)0x7fff001fef36 = t461;
    *(uint8_t*)0x7fff001fef35 = t462;
    *(uint8_t*)0x7fff001fef34 = t463;
    *(uint8_t*)0x7fff001fef33 = t464;
    *(uint8_t*)0x7fff001fef32 = t465;
    *(uint8_t*)0x7fff001fef31 = t466;
    *(uint64_t*)0x7fff001fef30 = v8185;

    // 0x142552c83: mov qword ptr [r15 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t467;
    *(uint8_t*)0x7fff001fefb6 = t468;
    *(uint8_t*)0x7fff001fefb5 = t469;
    *(uint8_t*)0x7fff001fefb4 = t470;
    *(uint8_t*)0x7fff001fefb3 = t471;
    *(uint8_t*)0x7fff001fefb2 = t472;
    *(uint8_t*)0x7fff001fefb1 = t473;
    *(uint64_t*)0x7fff001fefb0 = v8220;

    // 0x142552ca2: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x8b;
    *(uint8_t*)0x7fff001fefde = 0x2b;
    *(uint8_t*)0x7fff001fefdd = 0xd0;
    *(uint8_t*)0x7fff001fefdc = 0x74;
    *(uint8_t*)0x7fff001fefdb = 0x5b;
    *(uint8_t*)0x7fff001fefda = 0xd9;
    *(uint8_t*)0x7fff001fefd9 = 0xb6;
    *(uint64_t*)0x7fff001fefd8 = v8249;

    // 0x1404379b1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x79;
    *(uint64_t*)0x7fff001fee38 = 0x1404379b6;

    // 0x1404379be: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x79;
    *(uint64_t*)0x7fff001feff8 = 0x1404379c2;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;
```
