# Devirtualized pseudocode — chain driver_1403d796a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d796a` |
| seed | `0xc67e2a4049ebd616` |
| insns_emulated | `3403` |
| expected_insns | `961` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x458b65c3046ef24e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 905 |
| raw mem_writes | 5894 |
| stmts after lifting | 2123 |
| constant-only writes before fold | 1075 |
| constant-only writes after fold  | 1075 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 552 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.77 |

## Final register state (meta.final_regs)

```
   rax = 0x458b65c3046edfb6
   rcx = 0x0
   rdx = 0x2
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x458b65c3046ef250
```

## CSE common sub-expressions

```
    t1 = (v4043 ^ v4041)
    t2 = (v4045 * v4041)
    t3 = (v4056 >> 0x3c)
    t4 = (v4065 >> 0x20)
    t5 = (v4067 >> (zext<64>(extract<7:0>(v4058)) & 0x3f))
    t6 = (v4074 ^ v4052)
    t7 = (v4090 ^ v4088)
    t8 = (v4092 * v4088)
    t9 = (v4103 >> 0x3c)
   t10 = (v4112 >> 0x20)
   t11 = (v4114 >> (zext<64>(extract<7:0>(v4105)) & 0x3f))
   t12 = (v4081 * v4041)
   t13 = (v4121 ^ v4099)
   t14 = (v4132 * v4088)
   t15 = (v4128 ^ v4139)
   t16 = (v4152 ^ v4150)
   t17 = (v4165 * v4150)
   t18 = (v4176 >> 0x3c)
   t19 = (v4185 >> 0x20)
   t20 = (v4187 >> (zext<64>(extract<7:0>(v4178)) & 0x3f))
   t21 = (v4201 ^ v4143)
   t22 = (v4194 ^ v4172)
   t23 = (v4210 * v4150)
   t24 = (v4217 ^ v4139)
   t25 = (v4239 ^ v4221)
   t26 = (v4241 | v4203)
   t27 = (v4257 ^ v4255)
   t28 = (v4259 * v4255)
   t29 = (v4270 >> 0x3c)
   t30 = (v4279 >> 0x20)
   t31 = (v4281 >> (zext<64>(extract<7:0>(v4272)) & 0x3f))
   t32 = (v4288 ^ v4266)
   t33 = (v4295 * v4255)
   t34 = (v4302 ^ v4139)
   t35 = (v4313 ^ v4306)
   t36 = (v4315 | v4248)
   t37 = concat(0x0, ((v4340 == 1) ? 0x1 : 0x0))
   t38 = (v4368 ^ v4366)
   t39 = (v4370 * v4366)
   t40 = (v4381 >> 0x3c)
   t41 = (v4390 >> 0x20)
   t42 = (v4392 >> (zext<64>(extract<7:0>(v4383)) & 0x3f))
   t43 = (v4408 ^ v4406)
   t44 = (v4410 * v4406)
   t45 = (v4421 >> 0x3c)
   t46 = (v4430 >> 0x20)
   t47 = (v4432 >> (zext<64>(extract<7:0>(v4423)) & 0x3f))
   t48 = (v4399 ^ v4377)
   t49 = (v4446 * v4366)
   t50 = (v4439 ^ v4417)
   t51 = (v4457 * v4406)
   t52 = (v4464 ^ v4453)
   t53 = (v4475 ^ v4468)
   t54 = (v4486 ^ v4484)
   t55 = (v4499 * v4484)
   t56 = (v4510 >> 0x3c)
   t57 = (v4519 >> 0x20)
   t58 = (v4521 >> (zext<64>(extract<7:0>(v4512)) & 0x3f))
   t59 = (v4528 ^ v4506)
   t60 = (v4535 * v4484)
   t61 = (v4542 ^ v4453)
   t62 = (v4553 ^ v4546)
   t63 = (v4555 | v4477)
   t64 = concat(extract<63:8>(v4477), ((v4578 == 1) ? 0x1 : 0x0))
   t65 = (v4364 ^ v4582)
   t66 = (v4584 * v4582)
   t67 = (v4595 >> 0x3c)
   t68 = (v4604 >> 0x20)
   t69 = (v4606 >> (zext<64>(extract<7:0>(v4597)) & 0x3f))
   t70 = (v4613 ^ v4591)
   t71 = (v4620 * v4582)
   t72 = concat(extract<63:8>(v4477), 0x0)
   t73 = (v4627 ^ v4453)
   t74 = concat(0x0, ((v4653 == 1) ? 0x1 : 0x0))
   t75 = concat(extract<63:8>(v4638), 0x1)
   t76 = zext<?>(v4936)
   t77 = zext<?>(v4939)
   t78 = zext<?>(v4947)
   t79 = zext<?>(v4950)
   t80 = (v4958 >> 0x18)
   t81 = zext<?>(v4980)
   t82 = zext<?>(v4983)
   t83 = concat(0x0, (((~(v5000) & ~(v5004)) == 1) ? 0x1 : 0x0))
   t84 = zext<?>(v5079)
   t85 = zext<?>(v5082)
   t86 = zext<?>(v5092)
   t87 = (v5083 << 0x18)
   t88 = (v5100 | v4951)
   t89 = (v5114 >> 0x30)
   t90 = concat(extract<63:8>(v5093), (((~(v5125) & ~(v5129)) == 1) ? 0x1 : 0x0))
   t91 = concat(0x0, ((((~(v5000) & ~(v5004)) == 1) ? 0x1 : 0x0) | (((~(v5125) & ~(v5129)) == 1) ? 0x1 : 0x0)))
   t92 = zext<?>(v5141)
   t93 = zext<?>(v5144)
   t94 = zext<?>(v5153)
   t95 = (v5161 & v5107)
   t96 = (v5154 << 0x30)
   t97 = (v5163 - v5177)
   t98 = (v5179 + v5170)
   t99 = (v5201 ^ v5199)
  t100 = (v5203 * v5199)
  t101 = (v5214 >> 0x3c)
  t102 = (v5223 >> 0x20)
  t103 = (v5225 >> (zext<64>(extract<7:0>(v5216)) & 0x3f))
  t104 = (v5241 ^ v5239)
  t105 = (v5243 * v5239)
  t106 = (v5254 >> 0x3c)
  t107 = (v5263 >> 0x20)
  t108 = (v5265 >> (zext<64>(extract<7:0>(v5256)) & 0x3f))
  t109 = (v5232 ^ v5210)
  t110 = (v5279 * v5199)
  t111 = (v5272 ^ v5250)
  t112 = (v5290 * v5239)
  t113 = (v5297 ^ v5286)
  t114 = (v5308 + v5301)
  t115 = (v5320 ^ v5318)
  t116 = (v5322 * v5318)
  t117 = (v5333 >> 0x3c)
  t118 = (v5342 >> 0x20)
  t119 = (v5344 >> (zext<64>(extract<7:0>(v5335)) & 0x3f))
  t120 = (v5351 ^ v5329)
  t121 = (v5358 * v5318)
  t122 = (v5365 ^ v5286)
  t123 = (v5376 ^ v5369)
  t124 = (v5387 ^ v5385)
  t125 = (v5400 * v5385)
  t126 = (v5411 >> 0x3c)
  t127 = (v5420 >> 0x20)
  t128 = (v5422 >> (zext<64>(extract<7:0>(v5413)) & 0x3f))
  t129 = (v5429 ^ v5407)
  t130 = (v5436 * v5385)
  t131 = (v5443 ^ v5286)
  t132 = (v5454 ^ v5447)
  t133 = (v5456 | v5378)
  t134 = concat(0x0, ((v5475 == 1) ? 0x1 : 0x0))
  t135 = (v5481 ^ v5479)
  t136 = (v5483 * v5479)
  t137 = (v5494 >> 0x3c)
  t138 = (v5503 >> 0x20)
  t139 = (v5505 >> (zext<64>(extract<7:0>(v5496)) & 0x3f))
  t140 = (v5512 ^ v5490)
  t141 = (v5519 * v5479)
  t142 = (v5526 ^ v5286)
  t143 = concat(0x0, ((v5545 == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v5564)
  t145 = (v5310 * v5565)
  t146 = (v5602 - v5572)
  t147 = (v5732 - v5724)
  t148 = (v5742 + v5734)
  t149 = (v5780 ^ v5797)
  t150 = (v5799 * v5797)
  t151 = (v5810 >> 0x3c)
  t152 = (v5819 >> 0x20)
  t153 = (v5821 >> (zext<64>(extract<7:0>(v5812)) & 0x3f))
  t154 = (v5828 ^ v5806)
  t155 = (v5835 * v5797)
  t156 = (v5842 ^ v4139)
  t157 = (v5853 - v5756)
  t158 = (v5869 - v5756)
  t159 = (v5889 ^ v5887)
  t160 = (v5891 * v5887)
  t161 = (v5902 >> 0x3c)
  t162 = (v5911 >> 0x20)
  t163 = (v5913 >> (zext<64>(extract<7:0>(v5904)) & 0x3f))
  t164 = (v5927 + v5879)
  t165 = (v5920 ^ v5898)
  t166 = (v5937 * v5887)
  t167 = (v5944 ^ v4453)
  t168 = (v5948 - v5756)
  t169 = (v5995 - v5963)
  t170 = (v6017 + v6009)
  t171 = (v5963 + v5008)
  t172 = (v6043 + v6035)
  t173 = (v6095 * v6097)
  t174 = (v6097 - v6103)
  t175 = (v6115 * v6105)
  t176 = (v6117 + v6103)
  t177 = (v6123 - v6121)
  t178 = (v6087 + v6125)
  t179 = (v6105 - v6147)
  t180 = (v6099 - v6121)
  t181 = -(v6121)
  t182 = (v6276 * v6278)
  t183 = (v6299 * v6297)
  t184 = (v6301 + v6280)
  t185 = (v6293 * v6274)
  t186 = (v6317 * v6278)
  t187 = (v6278 * v6297)
  t188 = (v6319 + v6313)
  t189 = (v6323 + v6313)
  t190 = (v6412 * v6113)
  t191 = (v6402 + v6414)
  t192 = -(v6429)
  t193 = (v6404 - v6451)
  t194 = (v6618 * v6103)
  t195 = (v6697 - v6679)
  t196 = (v6699 + v6718)
  t197 = (v6720 * v6113)
  t198 = zext<?>(v6728)
  t199 = zext<?>(v6731)
  t200 = zext<?>(v6739)
  t201 = zext<?>(v6750)
  t202 = zext<?>(v6755)
  t203 = zext<?>(v6763)
  t204 = zext<?>(v6772)
  t205 = zext<?>(v6775)
  t206 = zext<?>(v6784)
  t207 = (v6794 >> 0x1d)
  t208 = (v6803 >> 0x1c)
  t209 = zext<?>(v6812)
  t210 = concat(0x0, ((v6829 == 1) ? 0x1 : 0x0))
  t211 = concat(0x0, (((~(v6846) & ~(v6850)) == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v6854)
  t213 = zext<?>(v6865)
  t214 = zext<?>(v6870)
  t215 = zext<?>(v6878)
  t216 = zext<?>(v6887)
  t217 = zext<?>(v6896)
  t218 = (v6888 << 0x1d)
  t219 = (v6785 | v6904)
  t220 = (v6918 >> 0x3a)
  t221 = (v6726 >> 0x39)
  t222 = concat(extract<63:8>(v6927), (extract<7:0>(v6927) & 0x2e))
  t223 = concat(extract<63:8>(v6855), ((v6946 == 1) ? 0x1 : 0x0))
  t224 = concat(0x0, (((v6829 == 1) ? 0x1 : 0x0) & ((v6946 == 1) ? 0x1 : 0x0)))
  t225 = concat(0x6f8ab, ((v6961 == 1) ? 0x1 : 0x0))
  t226 = concat(0x6f8ab, (((v6961 == 1) ? 0x1 : 0x0) | (((v6829 == 1) ? 0x1 : 0x0) & ((v6946 == 1) ? 0x1 : 0x0))))
  t227 = concat(0x0, (((~(v6978) & ~(v6982)) == 1) ? 0x1 : 0x0))
  t228 = zext<?>(v7101)
  t229 = zext<?>(v7110)
  t230 = concat(extract<63:8>(v7086), ((v7124 == 1) ? 0x1 : 0x0))
  t231 = concat(0x0, ((((~(v6846) & ~(v6850)) == 1) ? 0x1 : 0x0) & ((v7124 == 1) ? 0x1 : 0x0)))
  t232 = concat(0x0, (((((~(v6846) & ~(v6850)) == 1) ? 0x1 : 0x0) & ((v7124 == 1) ? 0x1 : 0x0)) | (((~(v6978) & ~(v6982)) == 1) ? 0x1 : 0x0)))
  t233 = concat(0x0, ((((((~(v6846) & ~(v6850)) == 1) ? 0x1 : 0x0) & ((v7124 == 1) ? 0x1 : 0x0)) | (((~(v6978) & ~(v6982)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6927) & 0x2e)))
  t234 = concat(0x6f8ab, ((((v6961 == 1) ? 0x1 : 0x0) | (((v6829 == 1) ? 0x1 : 0x0) & ((v6946 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6920)))
  t235 = concat(0x6f8ab, (((((v6961 == 1) ? 0x1 : 0x0) | (((v6829 == 1) ? 0x1 : 0x0) & ((v6946 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6920)) - ((((((~(v6846) & ~(v6850)) == 1) ? 0x1 : 0x0) & ((v7124 == 1) ? 0x1 : 0x0)) | (((~(v6978) & ~(v6982)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6927) & 0x2e))))
  t236 = (v6911 & v7165)
  t237 = concat(0x6f8ab, ((((((v6961 == 1) ? 0x1 : 0x0) | (((v6829 == 1) ? 0x1 : 0x0) & ((v6946 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6920)) - ((((((~(v6846) & ~(v6850)) == 1) ? 0x1 : 0x0) & ((v7124 == 1) ? 0x1 : 0x0)) | (((~(v6978) & ~(v6982)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6927) & 0x2e))) + 0x37))
  t238 = zext<?>(v7183)
  t239 = (v7184 << 0x3a)
  t240 = (v7167 + v7186)
  t241 = (v7201 * v4364)
  t242 = (v6718 - v6722)
  t243 = (v7215 - v7217)
  t244 = (v7193 + v7219)
  t245 = (v7203 + v7219)
  t246 = (v7207 + v6699)
  t247 = (v6722 + v7217)
  t248 = (v7315 + v7307)
  t249 = (v5846 - v7362)
  t250 = (v7378 + v7370)
  t251 = (v7455 * v7457)
  t252 = (v7463 * v7457)
  t253 = (v7469 + v7465)
  t254 = (v7491 + v7483)
  t255 = (v7513 + v7505)
  t256 = (v7535 + v7527)
  t257 = (v7557 + v7549)
  t258 = (v7579 + v7571)
  t259 = (v7459 + v3571)
  t260 = (v7649 + v7641)
  t261 = (v7651 + v6057)
  t262 = extract<63:56>(v2048)
  t263 = extract<55:48>(v2048)
  t264 = extract<47:40>(v2048)
  t265 = extract<39:32>(v2048)
  t266 = extract<31:24>(v2048)
  t267 = extract<23:16>(v2048)
  t268 = extract<15:8>(v2048)
  t269 = extract<63:56>(v2050)
  t270 = extract<55:48>(v2050)
  t271 = extract<47:40>(v2050)
  t272 = extract<39:32>(v2050)
  t273 = extract<31:24>(v2050)
  t274 = extract<23:16>(v2050)
  t275 = extract<15:8>(v2050)
  t276 = extract<63:56>(v2054)
  t277 = extract<55:48>(v2054)
  t278 = extract<47:40>(v2054)
  t279 = extract<39:32>(v2054)
  t280 = extract<31:24>(v2054)
  t281 = extract<23:16>(v2054)
  t282 = extract<15:8>(v2054)
  t283 = extract<63:56>(v2058)
  t284 = extract<55:48>(v2058)
  t285 = extract<47:40>(v2058)
  t286 = extract<39:32>(v2058)
  t287 = extract<31:24>(v2058)
  t288 = extract<23:16>(v2058)
  t289 = extract<15:8>(v2058)
  t290 = extract<63:56>(v2056)
  t291 = extract<55:48>(v2056)
  t292 = extract<47:40>(v2056)
  t293 = extract<39:32>(v2056)
  t294 = extract<31:24>(v2056)
  t295 = extract<23:16>(v2056)
  t296 = extract<15:8>(v2056)
  t297 = extract<63:56>(v2051)
  t298 = extract<55:48>(v2051)
  t299 = extract<47:40>(v2051)
  t300 = extract<39:32>(v2051)
  t301 = extract<31:24>(v2051)
  t302 = extract<23:16>(v2051)
  t303 = extract<15:8>(v2051)
  t304 = extract<63:56>(v2053)
  t305 = extract<55:48>(v2053)
  t306 = extract<47:40>(v2053)
  t307 = extract<39:32>(v2053)
  t308 = extract<31:24>(v2053)
  t309 = extract<23:16>(v2053)
  t310 = extract<15:8>(v2053)
  t311 = extract<63:56>(v2055)
  t312 = extract<55:48>(v2055)
  t313 = extract<47:40>(v2055)
  t314 = extract<39:32>(v2055)
  t315 = extract<31:24>(v2055)
  t316 = extract<23:16>(v2055)
  t317 = extract<15:8>(v2055)
  t318 = extract<63:56>(v2057)
  t319 = extract<55:48>(v2057)
  t320 = extract<47:40>(v2057)
  t321 = extract<39:32>(v2057)
  t322 = extract<31:24>(v2057)
  t323 = extract<23:16>(v2057)
  t324 = extract<15:8>(v2057)
  t325 = extract<63:56>(v2403)
  t326 = extract<55:48>(v2403)
  t327 = extract<47:40>(v2403)
  t328 = extract<39:32>(v2403)
  t329 = extract<31:24>(v2403)
  t330 = extract<23:16>(v2403)
  t331 = extract<15:8>(v2403)
  t332 = extract<63:56>(v2059)
  t333 = extract<55:48>(v2059)
  t334 = extract<47:40>(v2059)
  t335 = extract<39:32>(v2059)
  t336 = extract<31:24>(v2059)
  t337 = extract<23:16>(v2059)
  t338 = extract<15:8>(v2059)
  t339 = extract<63:56>(v2049)
  t340 = extract<55:48>(v2049)
  t341 = extract<47:40>(v2049)
  t342 = extract<39:32>(v2049)
  t343 = extract<31:24>(v2049)
  t344 = extract<23:16>(v2049)
  t345 = extract<15:8>(v2049)
  t346 = extract<63:56>(v4039)
  t347 = extract<55:48>(v4039)
  t348 = extract<47:40>(v4039)
  t349 = extract<39:32>(v4039)
  t350 = extract<31:24>(v4039)
  t351 = extract<23:16>(v4039)
  t352 = extract<15:8>(v4039)
  t353 = extract<63:56>(v4139)
  t354 = extract<55:48>(v4139)
  t355 = extract<47:40>(v4139)
  t356 = extract<39:32>(v4139)
  t357 = extract<31:24>(v4139)
  t358 = extract<23:16>(v4139)
  t359 = extract<15:8>(v4139)
  t360 = extract<63:56>(v4364)
  t361 = extract<55:48>(v4364)
  t362 = extract<47:40>(v4364)
  t363 = extract<39:32>(v4364)
  t364 = extract<31:24>(v4364)
  t365 = extract<23:16>(v4364)
  t366 = extract<15:8>(v4364)
  t367 = (v4638 - v4645)
  t368 = extract<63:56>(v4887)
  t369 = extract<55:48>(v4887)
  t370 = extract<47:40>(v4887)
  t371 = extract<39:32>(v4887)
  t372 = extract<31:24>(v4887)
  t373 = extract<23:16>(v4887)
  t374 = extract<15:8>(v4887)
  t375 = extract<63:56>(v4902)
  t376 = extract<55:48>(v4902)
  t377 = extract<47:40>(v4902)
  t378 = extract<39:32>(v4902)
  t379 = extract<31:24>(v4902)
  t380 = extract<23:16>(v4902)
  t381 = extract<15:8>(v4902)
  t382 = extract<63:56>(v4917)
  t383 = extract<55:48>(v4917)
  t384 = extract<47:40>(v4917)
  t385 = extract<39:32>(v4917)
  t386 = extract<31:24>(v4917)
  t387 = extract<23:16>(v4917)
  t388 = extract<15:8>(v4917)
  t389 = extract<31:0>(v4932)
  t390 = (v4936 & 0xffffff)
  t391 = extract<31:0>((0xffffffffffffffd0 + v4932))
  t392 = (v4947 & 0xffffff)
  t393 = extract<63:56>(v4932)
  t394 = extract<55:48>(v4932)
  t395 = extract<47:40>(v4932)
  t396 = extract<39:32>(v4932)
  t397 = extract<31:24>(v4932)
  t398 = extract<23:16>(v4932)
  t399 = extract<15:8>(v4932)
  t400 = extract<31:0>(v4973)
  t401 = (v4980 & 0xffffff)
  t402 = (v4939 - v4950)
  t403 = extract<63:56>(v5021)
  t404 = extract<55:48>(v5021)
  t405 = extract<47:40>(v5021)
  t406 = extract<39:32>(v5021)
  t407 = extract<31:24>(v5021)
  t408 = extract<23:16>(v5021)
  t409 = extract<15:8>(v5021)
  t410 = extract<63:56>(v5036)
  t411 = extract<55:48>(v5036)
  t412 = extract<47:40>(v5036)
  t413 = extract<39:32>(v5036)
  t414 = extract<31:24>(v5036)
  t415 = extract<23:16>(v5036)
  t416 = extract<15:8>(v5036)
  t417 = extract<63:56>(v5049)
  t418 = extract<55:48>(v5049)
  t419 = extract<47:40>(v5049)
  t420 = extract<39:32>(v5049)
  t421 = extract<31:24>(v5049)
  t422 = extract<23:16>(v5049)
  t423 = extract<15:8>(v5049)
  t424 = extract<31:0>((v4973 + v5006))
  t425 = (v5079 - 0x1)
  t426 = (v5082 & 0xffffff)
  t427 = (v4983 - v5092)
  t428 = ((((~(v5000) & ~(v5004)) == 1) ? 0x1 : 0x0) | (((~(v5125) & ~(v5129)) == 1) ? 0x1 : 0x0))
  t429 = zext<?>(v5140)
  t430 = (extract<31:0>(v5116) + v5141)
  t431 = (v5144 - 0x1)
  t432 = extract<63:56>(v5034)
  t433 = extract<55:48>(v5034)
  t434 = extract<47:40>(v5034)
  t435 = extract<39:32>(v5034)
  t436 = extract<31:24>(v5034)
  t437 = extract<23:16>(v5034)
  t438 = extract<15:8>(v5034)
  t439 = (v5530 - v5537)
  t440 = (extract<31:0>(v5562) & extract<31:0>(v5477))
  t441 = extract<63:56>(v5782)
  t442 = extract<55:48>(v5782)
  t443 = extract<47:40>(v5782)
  t444 = extract<39:32>(v5782)
  t445 = extract<31:24>(v5782)
  t446 = extract<23:16>(v5782)
  t447 = extract<15:8>(v5782)
  t448 = extract<63:56>(v6057)
  t449 = extract<55:48>(v6057)
  t450 = extract<47:40>(v6057)
  t451 = extract<39:32>(v6057)
  t452 = extract<31:24>(v6057)
  t453 = extract<23:16>(v6057)
  t454 = extract<15:8>(v6057)
  t455 = extract<63:56>(v6255)
  t456 = extract<55:48>(v6255)
  t457 = extract<47:40>(v6255)
  t458 = extract<39:32>(v6255)
  t459 = extract<31:24>(v6255)
  t460 = extract<23:16>(v6255)
  t461 = extract<15:8>(v6255)
  t462 = extract<63:56>(v6369)
  t463 = extract<55:48>(v6369)
  t464 = extract<47:40>(v6369)
  t465 = extract<39:32>(v6369)
  t466 = extract<31:24>(v6369)
  t467 = extract<23:16>(v6369)
  t468 = extract<15:8>(v6369)
  t469 = extract<63:56>(v6113)
  t470 = extract<55:48>(v6113)
  t471 = extract<47:40>(v6113)
  t472 = extract<39:32>(v6113)
  t473 = extract<31:24>(v5564)
  t474 = extract<23:16>(v5564)
  t475 = extract<15:8>(v5564)
  t476 = extract<63:56>(v6699)
  t477 = extract<55:48>(v6699)
  t478 = extract<47:40>(v6699)
  t479 = extract<39:32>(v6699)
  t480 = extract<31:24>(v6699)
  t481 = extract<23:16>(v6699)
  t482 = extract<15:8>(v6699)
  t483 = extract<31:0>(v6726)
  t484 = (v6728 & 0x716bef0)
  t485 = (v6731 + v6731)
  t486 = extract<31:0>((v6726 + v6748))
  t487 = (v6750 & 0x1fffffff)
  t488 = -(v6739)
  t489 = extract<31:0>((v6726 + v6764))
  t490 = (v6772 + 0x1716bef0)
  t491 = (v6775 & 0x1fffffff)
  t492 = (extract<31:0>(v6805) & 0xdf15629)
  t493 = (v6755 - 0x1716bef0)
  t494 = (v6784 - v6755)
  t495 = (extract<31:0>(v6796) + extract<31:0>(v6835))
  t496 = extract<31:0>((v6855 + v6863))
  t497 = (v6865 & 0x1fffffff)
  t498 = (v6865 - v6812)
  t499 = (v6878 - extract<31:0>(v6852))
  t500 = (0x1fffffff & v6887)
  t501 = (v6854 & 0x1fffffff)
  t502 = (v6870 - 0x6f8ab14)
  t503 = (v6896 - v6870)
  t504 = extract<63:56>(v6986)
  t505 = extract<55:48>(v6986)
  t506 = extract<47:40>(v6986)
  t507 = extract<39:32>(v6986)
  t508 = extract<31:24>(v6986)
  t509 = extract<23:16>(v6986)
  t510 = extract<15:8>(v6986)
  t511 = extract<63:56>(v6999)
  t512 = extract<55:48>(v6999)
  t513 = extract<47:40>(v6999)
  t514 = extract<39:32>(v6999)
  t515 = extract<31:24>(v6999)
  t516 = extract<23:16>(v6999)
  t517 = extract<15:8>(v6999)
  t518 = extract<63:56>(v7012)
  t519 = extract<55:48>(v7012)
  t520 = extract<47:40>(v7012)
  t521 = extract<39:32>(v7012)
  t522 = extract<31:24>(v7012)
  t523 = extract<23:16>(v7012)
  t524 = extract<15:8>(v7012)
  t525 = extract<63:56>(v7025)
  t526 = extract<55:48>(v7025)
  t527 = extract<47:40>(v7025)
  t528 = extract<39:32>(v7025)
  t529 = extract<31:24>(v7025)
  t530 = extract<23:16>(v7025)
  t531 = extract<15:8>(v7025)
  t532 = extract<63:56>(v7038)
  t533 = extract<55:48>(v7038)
  t534 = extract<47:40>(v7038)
  t535 = extract<39:32>(v7038)
  t536 = extract<31:24>(v7038)
  t537 = extract<23:16>(v7038)
  t538 = extract<15:8>(v7038)
  t539 = extract<63:56>(v6585)
  t540 = extract<55:48>(v6585)
  t541 = extract<47:40>(v6585)
  t542 = extract<39:32>(v6585)
  t543 = extract<31:24>(v6585)
  t544 = extract<23:16>(v6585)
  t545 = extract<15:8>(v6585)
  t546 = extract<63:56>(v6669)
  t547 = extract<55:48>(v6669)
  t548 = extract<47:40>(v6669)
  t549 = extract<39:32>(v6669)
  t550 = extract<31:24>(v6669)
  t551 = extract<23:16>(v6669)
  t552 = extract<15:8>(v6669)
  t553 = extract<63:56>(v7073)
  t554 = extract<55:48>(v7073)
  t555 = extract<47:40>(v7073)
  t556 = extract<39:32>(v7073)
  t557 = extract<31:24>(v7073)
  t558 = extract<23:16>(v7073)
  t559 = extract<15:8>(v7073)
  t560 = extract<63:56>(v7086)
  t561 = extract<55:48>(v7086)
  t562 = extract<47:40>(v7086)
  t563 = extract<39:32>(v7086)
  t564 = extract<31:24>(v7086)
  t565 = extract<23:16>(v7086)
  t566 = extract<15:8>(v7086)
  t567 = (v6812 + extract<31:0>(v6852))
  t568 = -(v7101)
  t569 = (v7110 & 0x1fffffff)
  t570 = ((((((v6961 == 1) ? 0x1 : 0x0) | (((v6829 == 1) ? 0x1 : 0x0) & ((v6946 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6920)) - ((((((~(v6846) & ~(v6850)) == 1) ? 0x1 : 0x0) & ((v7124 == 1) ? 0x1 : 0x0)) | (((~(v6978) & ~(v6982)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v6927) & 0x2e))) + 0x37)
  t571 = zext<?>(v7182)
  t572 = extract<63:56>(v7325)
  t573 = extract<55:48>(v7325)
  t574 = extract<47:40>(v7325)
  t575 = extract<39:32>(v7325)
  t576 = extract<31:24>(v7325)
  t577 = extract<23:16>(v7325)
  t578 = extract<15:8>(v7325)
  t579 = extract<7:0>(v7727)
  t580 = (0x2 * extract<7:0>(v7727))
  t581 = (0x3 * extract<7:0>(v7727))
  t582 = (0x4 * extract<7:0>(v7727))
  t583 = (0x5 * extract<7:0>(v7727))
  t584 = (0x6 * extract<7:0>(v7727))
  t585 = (0x7 * extract<7:0>(v7727))
  t586 = (0x8 * extract<7:0>(v7727))
  t587 = (0x9 * extract<7:0>(v7727))
  t588 = (0xa * extract<7:0>(v7727))
  t589 = (0xb * extract<7:0>(v7727))
  t590 = (0xc * extract<7:0>(v7727))
  t591 = (0xd * extract<7:0>(v7727))
  t592 = (0xe * extract<7:0>(v7727))
  t593 = (0xf * extract<7:0>(v7727))
  t594 = (0x10 * extract<7:0>(v7727))
  t595 = (0x11 * extract<7:0>(v7727))
  t596 = (0x12 * extract<7:0>(v7727))
  t597 = (0x13 * extract<7:0>(v7727))
  t598 = (0x14 * extract<7:0>(v7727))
  t599 = (0x15 * extract<7:0>(v7727))
  t600 = (0x16 * extract<7:0>(v7727))
  t601 = (0x17 * extract<7:0>(v7727))
  t602 = (0x18 * extract<7:0>(v7727))
  t603 = (0x19 * extract<7:0>(v7727))
  t604 = (0x1a * extract<7:0>(v7727))
  t605 = (0x1b * extract<7:0>(v7727))
  t606 = (0x1c * extract<7:0>(v7727))
  t607 = (0x1d * extract<7:0>(v7727))
  t608 = (0x1e * extract<7:0>(v7727))
  t609 = (0x1f * extract<7:0>(v7727))
  t610 = (0x20 * extract<7:0>(v7727))
  t611 = (0x21 * extract<7:0>(v7727))
  t612 = (0x22 * extract<7:0>(v7727))
  t613 = (0x23 * extract<7:0>(v7727))
  t614 = (0x24 * extract<7:0>(v7727))
  t615 = (0x25 * extract<7:0>(v7727))
  t616 = (0x26 * extract<7:0>(v7727))
  t617 = (0x27 * extract<7:0>(v7727))
  t618 = (0x28 * extract<7:0>(v7727))
  t619 = (0x29 * extract<7:0>(v7727))
  t620 = (0x2a * extract<7:0>(v7727))
  t621 = (0x2b * extract<7:0>(v7727))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1418801b2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14133adcd: mov rbp, rsp
    rbp = v2770;

    // 0x14133add7: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14133addf: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x14133ade7: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x14133ae20: mov rdi, rsi
    rdi = v2838;

    // 0x14133ae6c: sub rdi, rsi
    rdi = v2927;

    // 0x14133ae86: add r9, rsi
    r9 = v2965;

    // 0x14133ae89: add r9, rcx
    r9 = v2973;

    // 0x14133ae95: mov rsi, r8
    rsi = v2794;

    // 0x14133aea2: mov rdi, r11
    rdi = v3011;

    // 0x14133aea9: mov r15, r8
    r15 = v2794;

    // 0x14133aeac: mov rdx, r8
    rdx = v2794;

    // 0x14133aec1: mov rcx, r9
    rcx = v3053;

    // 0x14133aecf: add rcx, r13
    rcx = v3066;

    // 0x14133aed2: mov r14, rcx
    r14 = v3070;

    // 0x14133aed5: add rcx, rdi
    rcx = v3017;

    // 0x14133af1b: mov rdi, rax
    rdi = v3097;

    // 0x14133af2d: mov rsi, rdx
    rsi = v3026;

    // 0x14133b001: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2673;

    // 0x14133b005: mov rdx, qword ptr [rbx + 0xc0]
    rdx = v2390;

    // 0x14133b041: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2796;

    // 0x14133b060: add rax, r10
    rax = v3618;

    // 0x14133b076: mov r10, rsi
    r10 = v3638;

    // 0x14133b099: mov rdx, rax
    rdx = v3730;

    // 0x14133b09c: xor rdx, r9
    rdx = v3734;

    // 0x14133b0a3: mov rcx, rdx
    rcx = v3745;

    // 0x14133b0aa: mov rdi, rdx
    rdi = v3745;

    // 0x14133b0c1: mov r8, rax
    r8 = v3730;

    // 0x14133b0c4: xor r8, rdx
    r8 = v3781;

    // 0x14133b0cb: mov rcx, r8
    rcx = v3792;

    // 0x14133b0d2: mov r12, r8
    r12 = v3792;

    // 0x14133b0f4: mov r8, rax
    r8 = v3730;

    // 0x14133b0fb: xor r8, rdx
    r8 = v3843;

    // 0x14133b102: mov rcx, r8
    rcx = v3865;

    // 0x14133b109: mov r9, r8
    r9 = v3865;

    // 0x14133b149: mov rdi, rax
    rdi = v3730;

    // 0x14133b14c: xor rdi, rdx
    rdi = v3952;

    // 0x14133b153: mov rcx, rdi
    rcx = v3963;

    // 0x14133b15a: mov r8, rdi
    r8 = v3963;

    // 0x14133b184: mov rax, qword ptr [rbx + 0x50]
    rax = v2054;

    // 0x14133b192: mov rdx, rax
    rdx = v4039;

    // 0x14133b195: xor rdx, r11
    rdx = t1;

    // 0x14133b198: imul rdx, r11
    rdx = t2;

    // 0x14133b19c: mov rcx, rdx
    rcx = v4052;

    // 0x14133b19f: shr rcx, 0x3c
    rcx = t3;

    // 0x14133b1a3: mov rdi, rdx
    rdi = v4052;

    // 0x14133b1a6: shr rdi, 0x20
    rdi = t4;

    // 0x14133b1aa: shr rdi, cl
    rdi = t5;

    // 0x14133b1ad: xor rdi, rdx
    rdi = t6;

    // 0x14133b1ba: mov r8, rax
    r8 = v4039;

    // 0x14133b1bd: xor r8, rdx
    r8 = t7;

    // 0x14133b1c0: imul r8, rdx
    r8 = t8;

    // 0x14133b1c4: mov rcx, r8
    rcx = v4099;

    // 0x14133b1c7: shr rcx, 0x3c
    rcx = t9;

    // 0x14133b1cb: mov rsi, r8
    rsi = v4099;

    // 0x14133b1ce: shr rsi, 0x20
    rsi = t10;

    // 0x14133b1d2: shr rsi, cl
    rsi = t11;

    // 0x14133b1d5: imul rdi, r11
    rdi = t12;

    // 0x14133b1d9: xor rsi, r8
    rsi = t13;

    // 0x14133b1dc: imul rsi, rdx
    rsi = t14;

    // 0x14133b1e0: xor rdi, rsi
    rdi = t15;

    // 0x14133b1ed: mov r8, rax
    r8 = v4039;

    // 0x14133b1f7: xor r8, rdx
    r8 = t16;

    // 0x14133b1fa: imul r8, rdx
    r8 = t17;

    // 0x14133b1fe: mov rcx, r8
    rcx = v4172;

    // 0x14133b201: shr rcx, 0x3c
    rcx = t18;

    // 0x14133b205: mov r11, r8
    r11 = v4172;

    // 0x14133b208: shr r11, 0x20
    r11 = t19;

    // 0x14133b20c: shr r11, cl
    r11 = t20;

    // 0x14133b219: xor rcx, rdi
    rcx = t21;

    // 0x14133b21c: xor r11, r8
    r11 = t22;

    // 0x14133b21f: imul r11, rdx
    r11 = t23;

    // 0x14133b223: xor r11, rsi
    r11 = t24;

    // 0x14133b237: xor r15, r11
    r15 = t25;

    // 0x14133b23a: or r15, rcx
    r15 = t26;

    // 0x14133b247: mov rdi, rax
    rdi = v4039;

    // 0x14133b24a: xor rdi, rdx
    rdi = t27;

    // 0x14133b24d: imul rdi, rdx
    rdi = t28;

    // 0x14133b251: mov rcx, rdi
    rcx = v4266;

    // 0x14133b254: shr rcx, 0x3c
    rcx = t29;

    // 0x14133b258: mov r8, rdi
    r8 = v4266;

    // 0x14133b25b: shr r8, 0x20
    r8 = t30;

    // 0x14133b25f: shr r8, cl
    r8 = t31;

    // 0x14133b262: xor r8, rdi
    r8 = t32;

    // 0x14133b265: imul r8, rdx
    r8 = t33;

    // 0x14133b269: xor r8, rsi
    r8 = t34;

    // 0x14133b276: xor rcx, r8
    rcx = t35;

    // 0x14133b279: mov rax, qword ptr [rbp - 0x30]
    rax = v2912;

    // 0x14133b280: mov rdi, r10
    rdi = v3713;

    // 0x14133b286: or rcx, r15
    rcx = t36;

    // 0x14133b28f: sete r9b
    r9 = t37;

    // 0x14133b29a: mov rsi, qword ptr [rbx + 0x170]
    rsi = v2049;

    // 0x14133b2ab: mov r11, rsi
    r11 = v4364;

    // 0x14133b2ae: xor r11, r15
    r11 = t38;

    // 0x14133b2b1: imul r11, r15
    r11 = t39;

    // 0x14133b2b5: mov rcx, r11
    rcx = v4377;

    // 0x14133b2b8: shr rcx, 0x3c
    rcx = t40;

    // 0x14133b2bc: mov r13, r11
    r13 = v4377;

    // 0x14133b2bf: shr r13, 0x20
    r13 = t41;

    // 0x14133b2c3: shr r13, cl
    r13 = t42;

    // 0x14133b2d0: mov r10, rsi
    r10 = v4364;

    // 0x14133b2d3: xor r10, rdx
    r10 = t43;

    // 0x14133b2d6: imul r10, rdx
    r10 = t44;

    // 0x14133b2da: mov rcx, r10
    rcx = v4417;

    // 0x14133b2dd: shr rcx, 0x3c
    rcx = t45;

    // 0x14133b2e1: mov rbx, r10
    rbx = v4417;

    // 0x14133b2e4: shr rbx, 0x20
    rbx = t46;

    // 0x14133b2e8: shr rbx, cl
    rbx = t47;

    // 0x14133b2eb: xor r13, r11
    r13 = t48;

    // 0x14133b2ee: imul r13, r15
    r13 = t49;

    // 0x14133b2f2: xor rbx, r10
    rbx = t50;

    // 0x14133b2f5: imul rbx, rdx
    rbx = t51;

    // 0x14133b2f9: xor rbx, r13
    rbx = t52;

    // 0x14133b306: xor rdx, rbx
    rdx = t53;

    // 0x14133b313: mov r11, rsi
    r11 = v4364;

    // 0x14133b31a: xor r11, r10
    r11 = t54;

    // 0x14133b31d: imul r11, r10
    r11 = t55;

    // 0x14133b321: mov rcx, r11
    rcx = v4506;

    // 0x14133b324: shr rcx, 0x3c
    rcx = t56;

    // 0x14133b328: mov rbx, r11
    rbx = v4506;

    // 0x14133b32b: shr rbx, 0x20
    rbx = t57;

    // 0x14133b32f: shr rbx, cl
    rbx = t58;

    // 0x14133b332: xor rbx, r11
    rbx = t59;

    // 0x14133b335: imul rbx, r10
    rbx = t60;

    // 0x14133b339: xor rbx, r13
    rbx = t61;

    // 0x14133b346: xor rcx, rbx
    rcx = t62;

    // 0x14133b34c: mov rax, qword ptr [rbp - 0x10]
    rax = v3715;

    // 0x14133b353: or rcx, rdx
    rcx = t63;

    // 0x14133b356: sete dl
    rdx = t64;

    // 0x14133b363: xor rsi, r10
    rsi = t65;

    // 0x14133b366: imul rsi, r10
    rsi = t66;

    // 0x14133b36a: mov rcx, rsi
    rcx = v4591;

    // 0x14133b36d: shr rcx, 0x3c
    rcx = t67;

    // 0x14133b371: mov rbx, rsi
    rbx = v4591;

    // 0x14133b374: shr rbx, 0x20
    rbx = t68;

    // 0x14133b378: shr rbx, cl
    rbx = t69;

    // 0x14133b37b: xor rbx, rsi
    rbx = t70;

    // 0x14133b37e: imul rbx, r10
    rbx = t71;

    // 0x14133b382: and dl, al
    rdx = t72;

    // 0x14133b384: xor rbx, r13
    rbx = t73;

    // 0x14133b399: sete al
    rax = t74;

    // 0x14133b3a5: mov r10, qword ptr [rbp - 8]
    r10 = v3934;

    // 0x14133b3bd: or r9, rdx
    r9 = v4703;

    // 0x14133b3d2: or rdx, rax
    rdx = v4661;

    // 0x14133b3dc: or r9, rdx
    r9 = v4747;

    // 0x14133b3e6: mov bl, byte ptr [rbp - 0x28]
    rbx = t75;

    // 0x14133b3ff: mov r8, r9
    r8 = v4765;

    // 0x14133b402: or r8, rcx
    r8 = v4815;

    // 0x14133b40f: imul rcx, r8
    rcx = v4837;

    // 0x14133b42a: imul rcx, r8
    rcx = v4853;

    // 0x14133b445: imul rcx, r8
    rcx = v4869;

    // 0x14133b456: mov r14, qword ptr [rbp - 0x60]
    r14 = v2673;

    // 0x14133b45a: imul rax, qword ptr [r14 + 0x30]
    rax = v2050;

    // 0x14133b466: imul rdx, qword ptr [r14 + 0x150]
    rdx = v2403;

    // 0x14133b475: imul rsi, qword ptr [r14 + 0x158]
    rsi = v2059;

    // 0x14133b484: mov rax, qword ptr [r14 + 0x120]
    rax = v2057;

    // 0x14133b490: mov edx, eax
    rdx = t76;

    // 0x14133b492: and edx, ecx
    rdx = t77;

    // 0x14133b494: lea r9d, [rax - 0x30]
    r9 = t78;

    // 0x14133b498: and r9d, ecx
    r9 = t79;

    // 0x14133b49b: mov r11, rax
    r11 = v4932;

    // 0x14133b49e: mov rsi, rax
    rsi = v4932;

    // 0x14133b4a8: shr r11, 0x18
    r11 = t80;

    // 0x14133b4ac: mov ebx, r11d
    rbx = t81;

    // 0x14133b4af: and ebx, ecx
    rbx = t82;

    // 0x14133b4b6: seta dil
    rdi = t83;

    // 0x14133b4ba: mov rax, qword ptr [r14]
    rax = v2710;

    // 0x14133b4c1: mov rax, qword ptr [r14 + 8]
    rax = v2048;

    // 0x14133b4cc: mov r15, qword ptr [r14 + 0x88]
    r15 = v2058;

    // 0x14133b4d3: mov rax, qword ptr [r14 + 0xe8]
    rax = v2051;

    // 0x14133b4de: mov rax, qword ptr [r14 + 0x100]
    rax = v2055;

    // 0x14133b4f6: mov rax, qword ptr [rbp - 0x38]
    rax = v2981;

    // 0x14133b4fa: mov r14, qword ptr [rbp - 0x58]
    r14 = v3677;

    // 0x14133b502: lea eax, [r11 + rdi]
    rax = t84;

    // 0x14133b506: dec eax
    rax = t85;

    // 0x14133b508: mov edx, eax
    rdx = t85;

    // 0x14133b50a: and edx, ecx
    rdx = t86;

    // 0x14133b50c: shl rax, 0x18
    rax = t87;

    // 0x14133b510: or rax, r9
    rax = t88;

    // 0x14133b513: mov rcx, rsi
    rcx = v4960;

    // 0x14133b516: shr rcx, 0x30
    rcx = t89;

    // 0x14133b51c: seta dl
    rdx = t90;

    // 0x14133b51f: or dil, dl
    rdi = t91;

    // 0x14133b522: movzx edx, dil
    rdx = t92;

    // 0x14133b526: add ecx, edx
    rcx = t93;

    // 0x14133b528: dec ecx
    rcx = t94;

    // 0x14133b534: and rdx, rax
    rdx = t95;

    // 0x14133b537: shl rcx, 0x30
    rcx = t96;

    // 0x14133b542: sub rdx, rsi
    rdx = t97;

    // 0x14133b545: add rdx, rcx
    rdx = t98;

    // 0x14133b557: mov rdi, r15
    rdi = v5034;

    // 0x14133b55a: xor rdi, rax
    rdi = t99;

    // 0x14133b55d: imul rdi, rax
    rdi = t100;

    // 0x14133b561: mov rcx, rdi
    rcx = v5210;

    // 0x14133b564: shr rcx, 0x3c
    rcx = t101;

    // 0x14133b568: mov r14, rdi
    r14 = v5210;

    // 0x14133b56b: shr r14, 0x20
    r14 = t102;

    // 0x14133b56f: shr r14, cl
    r14 = t103;

    // 0x14133b57c: mov r11, r15
    r11 = v5034;

    // 0x14133b57f: xor r11, r9
    r11 = t104;

    // 0x14133b582: imul r11, r9
    r11 = t105;

    // 0x14133b586: mov rcx, r11
    rcx = v5250;

    // 0x14133b589: shr rcx, 0x3c
    rcx = t106;

    // 0x14133b58d: mov rbx, r11
    rbx = v5250;

    // 0x14133b590: shr rbx, 0x20
    rbx = t107;

    // 0x14133b594: shr rbx, cl
    rbx = t108;

    // 0x14133b597: xor r14, rdi
    r14 = t109;

    // 0x14133b59a: imul r14, rax
    r14 = t110;

    // 0x14133b59e: xor rbx, r11
    rbx = t111;

    // 0x14133b5a1: imul rbx, r9
    rbx = t112;

    // 0x14133b5a5: xor rbx, r14
    rbx = t113;

    // 0x14133b5b2: add rax, rbx
    rax = t114;

    // 0x14133b5bf: mov r9, r15
    r9 = v5034;

    // 0x14133b5c2: xor r9, rdi
    r9 = t115;

    // 0x14133b5c5: imul r9, rdi
    r9 = t116;

    // 0x14133b5c9: mov rcx, r9
    rcx = v5329;

    // 0x14133b5cc: shr rcx, 0x3c
    rcx = t117;

    // 0x14133b5d0: mov r11, r9
    r11 = v5329;

    // 0x14133b5d3: shr r11, 0x20
    r11 = t118;

    // 0x14133b5d7: shr r11, cl
    r11 = t119;

    // 0x14133b5da: xor r11, r9
    r11 = t120;

    // 0x14133b5dd: imul r11, rdi
    r11 = t121;

    // 0x14133b5e1: xor r11, r14
    r11 = t122;

    // 0x14133b5ee: xor r9, r11
    r9 = t123;

    // 0x14133b5fb: mov r11, r15
    r11 = v5034;

    // 0x14133b605: xor r11, rdi
    r11 = t124;

    // 0x14133b608: imul r11, rdi
    r11 = t125;

    // 0x14133b60c: mov rcx, r11
    rcx = v5407;

    // 0x14133b60f: shr rcx, 0x3c
    rcx = t126;

    // 0x14133b613: mov rbx, r11
    rbx = v5407;

    // 0x14133b616: shr rbx, 0x20
    rbx = t127;

    // 0x14133b61a: shr rbx, cl
    rbx = t128;

    // 0x14133b61d: xor rbx, r11
    rbx = t129;

    // 0x14133b620: imul rbx, rdi
    rbx = t130;

    // 0x14133b624: xor rbx, r14
    rbx = t131;

    // 0x14133b631: xor rcx, rbx
    rcx = t132;

    // 0x14133b636: or rcx, r9
    rcx = t133;

    // 0x14133b639: sete dil
    rdi = t134;

    // 0x14133b647: mov r11, r15
    r11 = v5034;

    // 0x14133b64a: xor r11, r9
    r11 = t135;

    // 0x14133b64d: imul r11, r9
    r11 = t136;

    // 0x14133b651: mov rcx, r11
    rcx = v5490;

    // 0x14133b654: shr rcx, 0x3c
    rcx = t137;

    // 0x14133b658: mov rbx, r11
    rbx = v5490;

    // 0x14133b65b: shr rbx, 0x20
    rbx = t138;

    // 0x14133b65f: shr rbx, cl
    rbx = t139;

    // 0x14133b662: xor rbx, r11
    rbx = t140;

    // 0x14133b665: imul rbx, r9
    rbx = t141;

    // 0x14133b669: xor rbx, r14
    rbx = t142;

    // 0x14133b686: sete cl
    rcx = t143;

    // 0x14133b689: and ecx, edi
    rcx = t144;

    // 0x14133b68b: imul rax, rcx
    rax = t145;

    // 0x14133b68f: mov r10, rcx
    r10 = v5565;

    // 0x14133b692: mov r15, qword ptr [rbp - 0x18]
    r15 = v2796;

    // 0x14133b699: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2838;

    // 0x14133b6ad: sub rdx, rax
    rdx = t146;

    // 0x14133b6c3: mov r11, qword ptr [rbp - 0x50]
    r11 = v4026;

    // 0x14133b6d8: mov r9, qword ptr [rbp - 0x70]
    r9 = v3730;

    // 0x14133b6dc: xor r9, rdi
    r9 = v5655;

    // 0x14133b6e3: mov rcx, r9
    rcx = v5666;

    // 0x14133b6ea: mov rsi, r9
    rsi = v5666;

    // 0x14133b702: add rdx, rax
    rdx = v5572;

    // 0x14133b705: mov rcx, rsi
    rcx = v5706;

    // 0x14133b708: sub rcx, rdx
    rcx = t147;

    // 0x14133b715: add rax, rcx
    rax = t148;

    // 0x14133b71c: add rax, rdx
    rax = v5724;

    // 0x14133b729: imul rcx, r8
    rcx = v5764;

    // 0x14133b73a: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4039;

    // 0x14133b741: imul rsi, rdx
    rsi = v5780;

    // 0x14133b753: xor rdx, rsi
    rdx = t149;

    // 0x14133b756: imul rdx, rsi
    rdx = t150;

    // 0x14133b75a: mov rcx, rdx
    rcx = v5806;

    // 0x14133b75d: shr rcx, 0x3c
    rcx = t151;

    // 0x14133b761: mov r14, rdx
    r14 = v5806;

    // 0x14133b764: shr r14, 0x20
    r14 = t152;

    // 0x14133b768: shr r14, cl
    r14 = t153;

    // 0x14133b76b: xor r14, rdx
    r14 = t154;

    // 0x14133b76e: imul r14, rsi
    r14 = t155;

    // 0x14133b772: xor r14, qword ptr [rbp - 0xb8]
    r14 = t156;

    // 0x14133b783: sub rdx, rax
    rdx = t157;

    // 0x14133b786: mov r11, qword ptr [rbp - 0x20]
    r11 = v4703;

    // 0x14133b78e: mov rsi, r14
    rsi = v5846;

    // 0x14133b791: sub rsi, rax
    rsi = t158;

    // 0x14133b794: sub rsi, rdx
    rsi = v5871;

    // 0x14133b7a1: mov r9, qword ptr [rbp - 0x30]
    r9 = v4364;

    // 0x14133b7a5: xor r9, rdi
    r9 = t159;

    // 0x14133b7a8: imul r9, rdi
    r9 = t160;

    // 0x14133b7ac: mov rcx, r9
    rcx = v5898;

    // 0x14133b7af: shr rcx, 0x3c
    rcx = t161;

    // 0x14133b7b3: mov rbx, r9
    rbx = v5898;

    // 0x14133b7b6: shr rbx, 0x20
    rbx = t162;

    // 0x14133b7ba: shr rbx, cl
    rbx = t163;

    // 0x14133b7c7: add rcx, rsi
    rcx = t164;

    // 0x14133b7ca: xor rbx, r9
    rbx = t165;

    // 0x14133b7cd: imul rbx, rdi
    rbx = t166;

    // 0x14133b7d1: xor rbx, r13
    rbx = t167;

    // 0x14133b7d4: mov r8, qword ptr [rbp - 0x68]
    r8 = v4346;

    // 0x14133b7e0: add rsi, rax
    rsi = v5756;

    // 0x14133b7e3: sub rbx, rax
    rbx = t168;

    // 0x14133b7e6: sub rbx, rdx
    rbx = v5971;

    // 0x14133b7e9: sub rbx, rcx
    rbx = v5979;

    // 0x14133b7f6: sub rax, rsi
    rax = t169;

    // 0x14133b801: sub rbx, rax
    rbx = v5987;

    // 0x14133b80e: add rcx, rbx
    rcx = t170;

    // 0x14133b811: add rsi, qword ptr [rbp - 0x78]
    rsi = t171;

    // 0x14133b815: add rsi, rax
    rsi = v6027;

    // 0x14133b822: add rax, rsi
    rax = t172;

    // 0x14133b82a: add rax, rcx
    rax = v6045;

    // 0x14133b855: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5021;

    // 0x14133b85c: imul rax, rdx
    rax = t173;

    // 0x14133b860: mov r12, qword ptr [rbp - 0xa8]
    r12 = v5049;

    // 0x14133b867: sub rdx, r12
    rdx = t174;

    // 0x14133b86a: mov rbx, r10
    rbx = v5576;

    // 0x14133b86d: mov rsi, r10
    rsi = v5576;

    // 0x14133b870: imul rsi, rdx
    rsi = t175;

    // 0x14133b874: lea r9, [rsi + r12]
    r9 = t176;

    // 0x14133b878: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4932;

    // 0x14133b87f: sub rdi, r9
    rdi = t177;

    // 0x14133b882: add rcx, rdi
    rcx = t178;

    // 0x14133b885: mov r10, qword ptr [rbp - 0x38]
    r10 = v5584;

    // 0x14133b88d: add rsi, rcx
    rsi = v6117;

    // 0x14133b890: sub rdx, rsi
    rdx = t179;

    // 0x14133b893: sub rax, r9
    rax = t180;

    // 0x14133b896: sub rax, rcx
    rax = v6163;

    // 0x14133b899: mov r15, qword ptr [rbp - 0x50]
    r15 = v5637;

    // 0x14133b8a1: sub rdx, rax
    rdx = v6155;

    // 0x14133b8ac: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5547;

    // 0x14133b8b0: sub rdi, r9
    rdi = t181;

    // 0x14133b8b3: lea rsi, [r9 + rcx]
    rsi = v6121;

    // 0x14133b8b7: sub rdi, rcx
    rdi = v6199;

    // 0x14133b8ba: add rsi, rax
    rsi = v6207;

    // 0x14133b8bd: sub rdi, rax
    rdi = v6209;

    // 0x14133b8c0: add rsi, rdx
    rsi = v6217;

    // 0x14133b8c3: sub rdi, rdx
    rdi = v6225;

    // 0x14133b8c6: mov r9, qword ptr [rbp - 0xd0]
    r9 = v4747;

    // 0x14133b8d1: add rdi, rsi
    rdi = v6233;

    // 0x14133b8e6: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5036;

    // 0x14133b8ea: imul rdx, rdi
    rdx = t182;

    // 0x14133b8ee: mov rax, qword ptr [rbp - 0x98]
    rax = v4815;

    // 0x14133b8f5: or rax, r11
    rax = v6284;

    // 0x14133b8f8: imul rax, rdi
    rax = v6278;

    // 0x14133b906: mov rsi, rax
    rsi = v6293;

    // 0x14133b909: imul rsi, r11
    rsi = t183;

    // 0x14133b90d: add rsi, rdx
    rsi = t184;

    // 0x14133b910: imul rax, rcx
    rax = t185;

    // 0x14133b91e: imul rcx, rdi
    rcx = t186;

    // 0x14133b922: imul rdi, r11
    rdi = t187;

    // 0x14133b926: add rcx, rax
    rcx = t188;

    // 0x14133b929: add rdi, rax
    rdi = t189;

    // 0x14133b930: add rsi, rcx
    rsi = v6305;

    // 0x14133b933: sub rdi, rcx
    rdi = v6335;

    // 0x14133b93a: mov r11, r9
    r11 = v6249;

    // 0x14133b93d: add rdi, rsi
    rdi = v6347;

    // 0x14133b94e: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2794;

    // 0x14133b964: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3618;

    // 0x14133b96e: mov rsi, rdx
    rsi = v6404;

    // 0x14133b971: imul rsi, rbx
    rsi = t190;

    // 0x14133b97c: add rdi, rsi
    rdi = t191;

    // 0x14133b97f: mov r9, qword ptr [rbp - 0x70]
    r9 = v3730;

    // 0x14133b983: sub r9, rdi
    r9 = t192;

    // 0x14133b98a: add rsi, r9
    rsi = v6414;

    // 0x14133b98d: sub rdx, rsi
    rdx = t193;

    // 0x14133b990: sub rax, rdi
    rax = t192;

    // 0x14133b993: sub rcx, rdi
    rcx = t192;

    // 0x14133b996: lea rsi, [rdi + r9]
    rsi = v6429;

    // 0x14133b99a: sub rax, r9
    rax = v6467;

    // 0x14133b99d: sub rcx, r9
    rcx = v6475;

    // 0x14133b9a4: add rsi, rax
    rsi = v6483;

    // 0x14133b9a7: sub rdx, rax
    rdx = v6459;

    // 0x14133b9aa: sub rcx, rax
    rcx = v6493;

    // 0x14133b9ad: mov rax, rdx
    rax = v6513;

    // 0x14133b9b0: mov r9, qword ptr [rbp - 0x20]
    r9 = v4703;

    // 0x14133b9b8: add rsi, rax
    rsi = v6505;

    // 0x14133b9bb: sub rcx, rax
    rcx = v6521;

    // 0x14133b9be: sub rdx, rax
    rdx = v6513;

    // 0x14133b9c5: add rsi, rcx
    rsi = v6537;

    // 0x14133b9c8: sub rdx, rcx
    rdx = v6553;

    // 0x14133b9cf: add rdx, rsi
    rdx = v6565;

    // 0x14133b9d2: or r15, r10
    r15 = v6141;

    // 0x14133b9e7: add rcx, r12
    rcx = v6103;

    // 0x14133b9f4: imul rsi, r12
    rsi = t194;

    // 0x14133ba06: add rsi, rdi
    rsi = v6620;

    // 0x14133ba0d: add rcx, rsi
    rcx = v6610;

    // 0x14133ba10: sub rdi, rsi
    rdi = v6626;

    // 0x14133ba13: or r11, r8
    r11 = v5955;

    // 0x14133ba1a: add rdi, rcx
    rdi = v6642;

    // 0x14133ba2f: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4364;

    // 0x14133ba33: sub rsi, rcx
    rsi = t195;

    // 0x14133ba44: lea r11, [rsi + r10]
    r11 = t196;

    // 0x14133ba48: imul r11, rbx
    r11 = t197;

    // 0x14133ba4c: mov r8, qword ptr [rbp - 0xc0]
    r8 = v5034;

    // 0x14133ba53: mov eax, r8d
    rax = t198;

    // 0x14133ba56: and eax, 0x716bef0
    rax = t199;

    // 0x14133ba5b: add eax, eax
    rax = t200;

    // 0x14133ba62: lea r12d, [r8 + rsi]
    r12 = t201;

    // 0x14133ba6b: and r12d, ecx
    r12 = t202;

    // 0x14133ba6e: neg eax
    rax = t203;

    // 0x14133ba70: lea r13d, [r8 + rax]
    r13 = t204;

    // 0x14133ba74: add r13d, 0x1716bef0
    r13 = t205;

    // 0x14133ba7b: and r13d, ecx
    r13 = t206;

    // 0x14133ba83: mov r15, r8
    r15 = v6726;

    // 0x14133ba86: shr r15, 0x1d
    r15 = t207;

    // 0x14133ba8a: mov r9, r8
    r9 = v6726;

    // 0x14133ba8d: shr r9, 0x1c
    r9 = t208;

    // 0x14133ba91: and r9d, 0xdf15629
    r9 = t209;

    // 0x14133ba9d: setb cl
    rcx = t210;

    // 0x14133baa5: seta al
    rax = t211;

    // 0x14133baa8: add r15d, ecx
    r15 = t212;

    // 0x14133bab0: lea r12d, [r15 + rsi]
    r12 = t213;

    // 0x14133bab4: mov esi, r12d
    rsi = t213;

    // 0x14133bab7: and esi, ebx
    rsi = t214;

    // 0x14133bab9: sub r12d, r9d
    r12 = t215;

    // 0x14133babc: sub r12d, eax
    r12 = t216;

    // 0x14133babf: and ebx, r12d
    rbx = t217;

    // 0x14133bac2: shl r12, 0x1d
    r12 = t218;

    // 0x14133bac6: or r13, r12
    r13 = t219;

    // 0x14133bac9: mov r12, r8
    r12 = v6726;

    // 0x14133bacc: shr r12, 0x3a
    r12 = t220;

    // 0x14133bad0: shr r8, 0x39
    r8 = t221;

    // 0x14133bad4: and r8b, 0x2e
    r8 = t222;

    // 0x14133badf: sete r15b
    r15 = t223;

    // 0x14133bae3: and cl, r15b
    rcx = t224;

    // 0x14133baef: setb r15b
    r15 = t225;

    // 0x14133baf3: or r15b, cl
    r15 = t226;

    // 0x14133baf8: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2673;

    // 0x14133bafc: mov rsi, qword ptr [rbp - 8]
    rsi = v6057;

    // 0x14133bb03: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6255;

    // 0x14133bb0b: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4887;

    // 0x14133bb16: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5782;

    // 0x14133bb1e: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6369;

    // 0x14133bb37: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4902;

    // 0x14133bb45: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4917;

    // 0x14133bb53: seta cl
    rcx = t227;

    // 0x14133bb56: add r9d, eax
    r9 = t228;

    // 0x14133bb59: neg r9d
    r9 = t229;

    // 0x14133bb63: sete dl
    rdx = t230;

    // 0x14133bb66: and al, dl
    rax = t231;

    // 0x14133bb68: or al, cl
    rax = t232;

    // 0x14133bb6a: or al, r8b
    rax = t233;

    // 0x14133bb6d: add r15b, r12b
    r15 = t234;

    // 0x14133bb70: sub r15b, al
    r15 = t235;

    // 0x14133bb7d: and r13, rax
    r13 = t236;

    // 0x14133bb80: add r15b, 0x37
    r15 = t237;

    // 0x14133bb84: movzx eax, r15b
    rax = t238;

    // 0x14133bb88: shl rax, 0x3a
    rax = t239;

    // 0x14133bb8c: add r13, rax
    r13 = t240;

    // 0x14133bb99: imul rax, qword ptr [rbp - 0x30]
    rax = t241;

    // 0x14133bb9e: sub r10, r11
    r10 = t242;

    // 0x14133bba1: mov rcx, r10
    rcx = v7207;

    // 0x14133bba4: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6679;

    // 0x14133bba8: sub rcx, rdx
    rcx = t243;

    // 0x14133bbab: add r13, rcx
    r13 = t244;

    // 0x14133bbae: add rax, rcx
    rax = t245;

    // 0x14133bbb1: add r10, qword ptr [rbp - 0x18]
    r10 = t246;

    // 0x14133bbb5: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5584;

    // 0x14133bbbd: sub rax, r13
    rax = v7235;

    // 0x14133bbc0: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5637;

    // 0x14133bbc8: sub r10, r13
    r10 = v7243;

    // 0x14133bbcb: sub r10, rax
    r10 = v7271;

    // 0x14133bbd6: add r11, rdx
    r11 = t247;

    // 0x14133bbd9: add r11, r13
    r11 = v7291;

    // 0x14133bbdc: add r11, rax
    r11 = v7299;

    // 0x14133bbe9: add rax, r11
    rax = t248;

    // 0x14133bbec: add rax, r10
    rax = v7317;

    // 0x14133bc00: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5706;

    // 0x14133bc07: mov r8, qword ptr [rbp - 0x20]
    r8 = v4703;

    // 0x14133bc0f: add rax, rcx
    rax = v7346;

    // 0x14133bc12: sub r14, rax
    r14 = t249;

    // 0x14133bc1f: add rcx, r14
    rcx = t250;

    // 0x14133bc22: mov r9, qword ptr [rbp - 0x68]
    r9 = v4346;

    // 0x14133bc2a: add rcx, rax
    rcx = v7362;

    // 0x14133bc4b: mov r10, qword ptr [rbp - 0x88]
    r10 = v4734;

    // 0x14133bc56: add rdx, rax
    rdx = v7422;

    // 0x14133bc6a: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6113;

    // 0x14133bc71: imul rax, rcx
    rax = t251;

    // 0x14133bc7f: imul rdx, rcx
    rdx = t252;

    // 0x14133bc8d: add rcx, rdx
    rcx = t253;

    // 0x14133bc94: sub rdx, rcx
    rdx = v7465;

    // 0x14133bca1: add rsi, rdx
    rsi = t254;

    // 0x14133bca8: sub rdx, rsi
    rdx = v7483;

    // 0x14133bcb5: add rdi, rdx
    rdi = t255;

    // 0x14133bcbc: sub rdx, rdi
    rdx = v7505;

    // 0x14133bcc9: add r8, rdx
    r8 = t256;

    // 0x14133bcd0: sub rdx, r8
    rdx = v7527;

    // 0x14133bcdd: add r9, rdx
    r9 = t257;

    // 0x14133bce4: sub rdx, r9
    rdx = v7549;

    // 0x14133bcf1: add r10, rdx
    r10 = t258;

    // 0x14133bcf9: add rax, qword ptr [rbp - 0x108]
    rax = t259;

    // 0x14133bd00: add rax, rcx
    rax = v7593;

    // 0x14133bd03: add rax, rsi
    rax = v7601;

    // 0x14133bd06: add rax, rdi
    rax = v7609;

    // 0x14133bd09: add rax, r8
    rax = v7617;

    // 0x14133bd0c: add rax, r9
    rax = v7625;

    // 0x14133bd0f: add rax, r10
    rax = v7633;

    // 0x14133bd1c: add rcx, rax
    rcx = t260;

    // 0x14133bd1f: add rcx, qword ptr [rbp - 8]
    rcx = t261;

    // 0x14133bd23: mov r12, rbx
    r12 = v6984;

    // 0x14133bd2d: pop rbp
    rbp = v2057;

    // 0x14043b62d: mov rsp, r12
    rsp = v7667;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6999;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7012;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7025;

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
    r9 = v7038;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6585;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6669;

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
    rbx = v7073;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7086;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7325;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14043b63d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t262;
    *(uint8_t*)0x7fff001fee4e = t263;
    *(uint8_t*)0x7fff001fee4d = t264;
    *(uint8_t*)0x7fff001fee4c = t265;
    *(uint8_t*)0x7fff001fee4b = t266;
    *(uint8_t*)0x7fff001fee4a = t267;
    *(uint8_t*)0x7fff001fee49 = t268;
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
    *(uint8_t*)0x7fff001fee77 = t269;
    *(uint8_t*)0x7fff001fee76 = t270;
    *(uint8_t*)0x7fff001fee75 = t271;
    *(uint8_t*)0x7fff001fee74 = t272;
    *(uint8_t*)0x7fff001fee73 = t273;
    *(uint8_t*)0x7fff001fee72 = t274;
    *(uint8_t*)0x7fff001fee71 = t275;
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
    *(uint8_t*)0x7fff001fee97 = t276;
    *(uint8_t*)0x7fff001fee96 = t277;
    *(uint8_t*)0x7fff001fee95 = t278;
    *(uint8_t*)0x7fff001fee94 = t279;
    *(uint8_t*)0x7fff001fee93 = t280;
    *(uint8_t*)0x7fff001fee92 = t281;
    *(uint8_t*)0x7fff001fee91 = t282;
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
    *(uint8_t*)0x7fff001feecf = t283;
    *(uint8_t*)0x7fff001feece = t284;
    *(uint8_t*)0x7fff001feecd = t285;
    *(uint8_t*)0x7fff001feecc = t286;
    *(uint8_t*)0x7fff001feecb = t287;
    *(uint8_t*)0x7fff001feeca = t288;
    *(uint8_t*)0x7fff001feec9 = t289;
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
    *(uint8_t*)0x7fff001fee27 = t290;
    *(uint8_t*)0x7fff001fee26 = t291;
    *(uint8_t*)0x7fff001fee25 = t292;
    *(uint8_t*)0x7fff001fee24 = t293;
    *(uint8_t*)0x7fff001fee23 = t294;
    *(uint8_t*)0x7fff001fee22 = t295;
    *(uint8_t*)0x7fff001fee21 = t296;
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
    *(uint8_t*)0x7fff001fef2f = t297;
    *(uint8_t*)0x7fff001fef2e = t298;
    *(uint8_t*)0x7fff001fef2d = t299;
    *(uint8_t*)0x7fff001fef2c = t300;
    *(uint8_t*)0x7fff001fef2b = t301;
    *(uint8_t*)0x7fff001fef2a = t302;
    *(uint8_t*)0x7fff001fef29 = t303;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t304;
    *(uint8_t*)0x7fff001fef3e = t305;
    *(uint8_t*)0x7fff001fef3d = t306;
    *(uint8_t*)0x7fff001fef3c = t307;
    *(uint8_t*)0x7fff001fef3b = t308;
    *(uint8_t*)0x7fff001fef3a = t309;
    *(uint8_t*)0x7fff001fef39 = t310;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t311;
    *(uint8_t*)0x7fff001fef46 = t312;
    *(uint8_t*)0x7fff001fef45 = t313;
    *(uint8_t*)0x7fff001fef44 = t314;
    *(uint8_t*)0x7fff001fef43 = t315;
    *(uint8_t*)0x7fff001fef42 = t316;
    *(uint8_t*)0x7fff001fef41 = t317;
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
    *(uint8_t*)0x7fff001fef67 = t318;
    *(uint8_t*)0x7fff001fef66 = t319;
    *(uint8_t*)0x7fff001fef65 = t320;
    *(uint8_t*)0x7fff001fef64 = t321;
    *(uint8_t*)0x7fff001fef63 = t322;
    *(uint8_t*)0x7fff001fef62 = t323;
    *(uint8_t*)0x7fff001fef61 = t324;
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
    *(uint8_t*)0x7fff001fef97 = t325;
    *(uint8_t*)0x7fff001fef96 = t326;
    *(uint8_t*)0x7fff001fef95 = t327;
    *(uint8_t*)0x7fff001fef94 = t328;
    *(uint8_t*)0x7fff001fef93 = t329;
    *(uint8_t*)0x7fff001fef92 = t330;
    *(uint8_t*)0x7fff001fef91 = t331;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t332;
    *(uint8_t*)0x7fff001fef9e = t333;
    *(uint8_t*)0x7fff001fef9d = t334;
    *(uint8_t*)0x7fff001fef9c = t335;
    *(uint8_t*)0x7fff001fef9b = t336;
    *(uint8_t*)0x7fff001fef9a = t337;
    *(uint8_t*)0x7fff001fef99 = t338;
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
    *(uint8_t*)0x7fff001fefb7 = t339;
    *(uint8_t*)0x7fff001fefb6 = t340;
    *(uint8_t*)0x7fff001fefb5 = t341;
    *(uint8_t*)0x7fff001fefb4 = t342;
    *(uint8_t*)0x7fff001fefb3 = t343;
    *(uint8_t*)0x7fff001fefb2 = t344;
    *(uint8_t*)0x7fff001fefb1 = t345;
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

    // 0x1403d7981: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1418801c3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1418801d4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14133adcc: push rbp
    *(uint8_t*)0x7fff001fee37 = t318;
    *(uint8_t*)0x7fff001fee36 = t319;
    *(uint8_t*)0x7fff001fee35 = t320;
    *(uint8_t*)0x7fff001fee34 = t321;
    *(uint8_t*)0x7fff001fee33 = t322;
    *(uint8_t*)0x7fff001fee32 = t323;
    *(uint8_t*)0x7fff001fee31 = t324;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14133ae06: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfaeab50098366b3d;

    // 0x14133ae19: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfaeab50098366b3e;

    // 0x14133ae23: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2838;

    // 0x14133ae34: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2796;

    // 0x14133ae58: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xab728c41ff97fb12;

    // 0x14133ae5e: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2912;

    // 0x14133ae8c: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v2981;

    // 0x14133aeaf: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v2794;

    // 0x14133af00: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x14133af15: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14133af4b: cmp r13, r14
    *(bytes<0>*)<sym> = v3066;

    // 0x14133af6e: cmp rax, r14
    *(bytes<0>*)<sym> = v3097;

    // 0x14133af80: cmp r10d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14133afcd: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14133afd3: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14133afe2: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14133afed: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14133b00c: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v3571;

    // 0x14133b030: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x45;
    *(uint8_t*)0x7fff001fed36 = 0x8b;
    *(uint8_t*)0x7fff001fed35 = 0x65;
    *(uint8_t*)0x7fff001fed34 = 0xc3;
    *(uint8_t*)0x7fff001fed33 = 0x4;
    *(uint8_t*)0x7fff001fed32 = 0x6e;
    *(uint8_t*)0x7fff001fed31 = 0xdf;
    *(uint64_t*)0x7fff001fed30 = v3618;

    // 0x14133b063: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3677;

    // 0x14133b073: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x71f180adaccc06e2;

    // 0x14133b07c: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3715;

    // 0x14133b0f7: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3730;

    // 0x14133b120: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3896;

    // 0x14133b13b: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3934;

    // 0x14133b180: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4026;

    // 0x14133b1f0: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t346;
    *(uint8_t*)0x7fff001fed5e = t347;
    *(uint8_t*)0x7fff001fed5d = t348;
    *(uint8_t*)0x7fff001fed5c = t349;
    *(uint8_t*)0x7fff001fed5b = t350;
    *(uint8_t*)0x7fff001fed5a = t351;
    *(uint8_t*)0x7fff001fed59 = t352;
    *(uint64_t*)0x7fff001fed58 = v4039;

    // 0x14133b226: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t353;
    *(uint8_t*)0x7fff001fed7e = t354;
    *(uint8_t*)0x7fff001fed7d = t355;
    *(uint8_t*)0x7fff001fed7c = t356;
    *(uint8_t*)0x7fff001fed7b = t357;
    *(uint8_t*)0x7fff001fed7a = t358;
    *(uint8_t*)0x7fff001fed79 = t359;
    *(uint64_t*)0x7fff001fed78 = v4139;

    // 0x14133b296: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4346;

    // 0x14133b316: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t360;
    *(uint8_t*)0x7fff001fee06 = t361;
    *(uint8_t*)0x7fff001fee05 = t362;
    *(uint8_t*)0x7fff001fee04 = t363;
    *(uint8_t*)0x7fff001fee03 = t364;
    *(uint8_t*)0x7fff001fee02 = t365;
    *(uint8_t*)0x7fff001fee01 = t366;
    *(uint64_t*)0x7fff001fee00 = v4364;

    // 0x14133b391: cmp rbx, rcx
    *(bytes<0>*)<sym> = t367;

    // 0x14133b3a1: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4661;

    // 0x14133b3ad: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v4681;

    // 0x14133b3b9: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4703;

    // 0x14133b3c0: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4716;

    // 0x14133b3cb: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4734;

    // 0x14133b3d5: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4747;

    // 0x14133b3df: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4765;

    // 0x14133b3f8: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4815;

    // 0x14133b45f: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t368;
    *(uint8_t*)0x7fff001fed56 = t369;
    *(uint8_t*)0x7fff001fed55 = t370;
    *(uint8_t*)0x7fff001fed54 = t371;
    *(uint8_t*)0x7fff001fed53 = t372;
    *(uint8_t*)0x7fff001fed52 = t373;
    *(uint8_t*)0x7fff001fed51 = t374;
    *(uint64_t*)0x7fff001fed50 = v4887;

    // 0x14133b46e: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t375;
    *(uint8_t*)0x7fff001fed46 = t376;
    *(uint8_t*)0x7fff001fed45 = t377;
    *(uint8_t*)0x7fff001fed44 = t378;
    *(uint8_t*)0x7fff001fed43 = t379;
    *(uint8_t*)0x7fff001fed42 = t380;
    *(uint8_t*)0x7fff001fed41 = t381;
    *(uint64_t*)0x7fff001fed40 = v4902;

    // 0x14133b47d: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t382;
    *(uint8_t*)0x7fff001fed4e = t383;
    *(uint8_t*)0x7fff001fed4d = t384;
    *(uint8_t*)0x7fff001fed4c = t385;
    *(uint8_t*)0x7fff001fed4b = t386;
    *(uint8_t*)0x7fff001fed4a = t387;
    *(uint8_t*)0x7fff001fed49 = t388;
    *(uint64_t*)0x7fff001fed48 = v4917;

    // 0x14133b490: mov edx, eax
    *(bytes<0>*)<sym> = t389;

    // 0x14133b492: and edx, ecx
    *(bytes<0>*)<sym> = t390;

    // 0x14133b494: lea r9d, [rax - 0x30]
    *(bytes<0>*)<sym> = t391;

    // 0x14133b498: and r9d, ecx
    *(bytes<0>*)<sym> = t392;

    // 0x14133b4a1: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t393;
    *(uint8_t*)0x7fff001fed96 = t394;
    *(uint8_t*)0x7fff001fed95 = t395;
    *(uint8_t*)0x7fff001fed94 = t396;
    *(uint8_t*)0x7fff001fed93 = t397;
    *(uint8_t*)0x7fff001fed92 = t398;
    *(uint8_t*)0x7fff001fed91 = t399;
    *(uint64_t*)0x7fff001fed90 = v4932;

    // 0x14133b4ac: mov ebx, r11d
    *(bytes<0>*)<sym> = t400;

    // 0x14133b4af: and ebx, ecx
    *(bytes<0>*)<sym> = t401;

    // 0x14133b4b3: cmp edx, r9d
    *(bytes<0>*)<sym> = t402;

    // 0x14133b4bd: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x81;
    *(uint8_t*)0x7fff001fedbe = 0x38;
    *(uint8_t*)0x7fff001fedbd = 0x89;
    *(uint8_t*)0x7fff001fedbc = 0xb5;
    *(uint8_t*)0x7fff001fedbb = 0x3f;
    *(uint8_t*)0x7fff001fedba = 0xe9;
    *(uint8_t*)0x7fff001fedb9 = 0x8e;
    *(uint64_t*)0x7fff001fedb8 = v5008;

    // 0x14133b4c5: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t403;
    *(uint8_t*)0x7fff001fed86 = t404;
    *(uint8_t*)0x7fff001fed85 = t405;
    *(uint8_t*)0x7fff001fed84 = t406;
    *(uint8_t*)0x7fff001fed83 = t407;
    *(uint8_t*)0x7fff001fed82 = t408;
    *(uint8_t*)0x7fff001fed81 = t409;
    *(uint64_t*)0x7fff001fed80 = v5021;

    // 0x14133b4da: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t410;
    *(uint8_t*)0x7fff001fee0e = t411;
    *(uint8_t*)0x7fff001fee0d = t412;
    *(uint8_t*)0x7fff001fee0c = t413;
    *(uint8_t*)0x7fff001fee0b = t414;
    *(uint8_t*)0x7fff001fee0a = t415;
    *(uint8_t*)0x7fff001fee09 = t416;
    *(uint64_t*)0x7fff001fee08 = v5036;

    // 0x14133b4e5: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t417;
    *(uint8_t*)0x7fff001fed8e = t418;
    *(uint8_t*)0x7fff001fed8d = t419;
    *(uint8_t*)0x7fff001fed8c = t420;
    *(uint8_t*)0x7fff001fed8b = t421;
    *(uint8_t*)0x7fff001fed8a = t422;
    *(uint8_t*)0x7fff001fed89 = t423;
    *(uint64_t*)0x7fff001fed88 = v5049;

    // 0x14133b4fe: mov qword ptr [rdx + rax], r14
    *(uint8_t*)0x7fff001ff00f = 0x45;
    *(uint8_t*)0x7fff001ff00e = 0x8b;
    *(uint8_t*)0x7fff001ff00d = 0x65;
    *(uint8_t*)0x7fff001ff00c = 0xc3;
    *(uint8_t*)0x7fff001ff00b = 0x4;
    *(uint8_t*)0x7fff001ff00a = 0x6e;
    *(uint8_t*)0x7fff001ff009 = 0xdf;
    *(uint64_t*)0x7fff001ff008 = v5066;

    // 0x14133b502: lea eax, [r11 + rdi]
    *(bytes<0>*)<sym> = t424;

    // 0x14133b506: dec eax
    *(bytes<0>*)<sym> = t425;

    // 0x14133b50a: and edx, ecx
    *(bytes<0>*)<sym> = t426;

    // 0x14133b51a: cmp ebx, edx
    *(bytes<0>*)<sym> = t427;

    // 0x14133b522: movzx edx, dil
    *(bytes<0>*)<sym> = t428;
    *(bytes<0>*)<sym> = t429;

    // 0x14133b526: add ecx, edx
    *(bytes<0>*)<sym> = t430;

    // 0x14133b528: dec ecx
    *(bytes<0>*)<sym> = t431;

    // 0x14133b5fe: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = t432;
    *(uint8_t*)0x7fff001fed76 = t433;
    *(uint8_t*)0x7fff001fed75 = t434;
    *(uint8_t*)0x7fff001fed74 = t435;
    *(uint8_t*)0x7fff001fed73 = t436;
    *(uint8_t*)0x7fff001fed72 = t437;
    *(uint8_t*)0x7fff001fed71 = t438;
    *(uint64_t*)0x7fff001fed70 = v5034;

    // 0x14133b676: cmp rbx, rcx
    *(bytes<0>*)<sym> = t439;

    // 0x14133b67d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5547;

    // 0x14133b689: and ecx, edi
    *(bytes<0>*)<sym> = t440;

    // 0x14133b69f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5584;

    // 0x14133b6b4: cmp qword ptr [rbp - 8], 0
    *(bytes<0>*)<sym> = v4681;

    // 0x14133b6ca: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5637;

    // 0x14133b6fe: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x45;
    *(uint8_t*)0x7fff001fedf6 = 0x9e;
    *(uint8_t*)0x7fff001fedf5 = 0xc2;
    *(uint8_t*)0x7fff001fedf4 = 0x9c;
    *(uint8_t*)0x7fff001fedf3 = 0x77;
    *(uint8_t*)0x7fff001fedf2 = 0xdc;
    *(uint8_t*)0x7fff001fedf1 = 0xd1;
    *(uint64_t*)0x7fff001fedf0 = v5706;

    // 0x14133b745: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t441;
    *(uint8_t*)0x7fff001fedde = t442;
    *(uint8_t*)0x7fff001feddd = t443;
    *(uint8_t*)0x7fff001feddc = t444;
    *(uint8_t*)0x7fff001feddb = t445;
    *(uint8_t*)0x7fff001fedda = t446;
    *(uint8_t*)0x7fff001fedd9 = t447;
    *(uint64_t*)0x7fff001fedd8 = v5782;

    // 0x14133b82d: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t448;
    *(uint8_t*)0x7fff001fee2e = t449;
    *(uint8_t*)0x7fff001fee2d = t450;
    *(uint8_t*)0x7fff001fee2c = t451;
    *(uint8_t*)0x7fff001fee2b = t452;
    *(uint8_t*)0x7fff001fee2a = t453;
    *(uint8_t*)0x7fff001fee29 = t454;
    *(uint64_t*)0x7fff001fee28 = v6057;

    // 0x14133b8d4: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t455;
    *(uint8_t*)0x7fff001fee26 = t456;
    *(uint8_t*)0x7fff001fee25 = t457;
    *(uint8_t*)0x7fff001fee24 = t458;
    *(uint8_t*)0x7fff001fee23 = t459;
    *(uint8_t*)0x7fff001fee22 = t460;
    *(uint8_t*)0x7fff001fee21 = t461;
    *(uint64_t*)0x7fff001fee20 = v6255;

    // 0x14133b940: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t462;
    *(uint8_t*)0x7fff001fee0e = t463;
    *(uint8_t*)0x7fff001fee0d = t464;
    *(uint8_t*)0x7fff001fee0c = t465;
    *(uint8_t*)0x7fff001fee0b = t466;
    *(uint8_t*)0x7fff001fee0a = t467;
    *(uint8_t*)0x7fff001fee09 = t468;
    *(uint64_t*)0x7fff001fee08 = v6369;

    // 0x14133b975: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t469;
    *(uint8_t*)0x7fff001feda6 = t470;
    *(uint8_t*)0x7fff001feda5 = t471;
    *(uint8_t*)0x7fff001feda4 = t472;
    *(uint8_t*)0x7fff001feda3 = t473;
    *(uint8_t*)0x7fff001feda2 = t474;
    *(uint8_t*)0x7fff001feda1 = t475;
    *(uint64_t*)0x7fff001feda0 = v6113;

    // 0x14133ba2b: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xbb;
    *(uint8_t*)0x7fff001fedee = 0xf1;
    *(uint8_t*)0x7fff001feded = 0x46;
    *(uint8_t*)0x7fff001fedec = 0xa5;
    *(uint8_t*)0x7fff001fedeb = 0x62;
    *(uint8_t*)0x7fff001fedea = 0xcd;
    *(uint8_t*)0x7fff001fede9 = 0xb2;
    *(uint64_t*)0x7fff001fede8 = v6679;

    // 0x14133ba36: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t476;
    *(uint8_t*)0x7fff001fee1e = t477;
    *(uint8_t*)0x7fff001fee1d = t478;
    *(uint8_t*)0x7fff001fee1c = t479;
    *(uint8_t*)0x7fff001fee1b = t480;
    *(uint8_t*)0x7fff001fee1a = t481;
    *(uint8_t*)0x7fff001fee19 = t482;
    *(uint64_t*)0x7fff001fee18 = v6699;

    // 0x14133ba53: mov eax, r8d
    *(bytes<0>*)<sym> = t483;

    // 0x14133ba56: and eax, 0x716bef0
    *(bytes<0>*)<sym> = t484;

    // 0x14133ba5b: add eax, eax
    *(bytes<0>*)<sym> = t485;

    // 0x14133ba62: lea r12d, [r8 + rsi]
    *(bytes<0>*)<sym> = t486;

    // 0x14133ba6b: and r12d, ecx
    *(bytes<0>*)<sym> = t487;

    // 0x14133ba6e: neg eax
    *(bytes<0>*)<sym> = t488;

    // 0x14133ba70: lea r13d, [r8 + rax]
    *(bytes<0>*)<sym> = t489;

    // 0x14133ba74: add r13d, 0x1716bef0
    *(bytes<0>*)<sym> = t490;

    // 0x14133ba7b: and r13d, ecx
    *(bytes<0>*)<sym> = t491;

    // 0x14133ba91: and r9d, 0xdf15629
    *(bytes<0>*)<sym> = t492;

    // 0x14133ba9a: cmp r12d, esi
    *(bytes<0>*)<sym> = t493;

    // 0x14133baa2: cmp r13d, r12d
    *(bytes<0>*)<sym> = t494;

    // 0x14133baa8: add r15d, ecx
    *(bytes<0>*)<sym> = t495;

    // 0x14133bab0: lea r12d, [r15 + rsi]
    *(bytes<0>*)<sym> = t496;

    // 0x14133bab7: and esi, ebx
    *(bytes<0>*)<sym> = t497;

    // 0x14133bab9: sub r12d, r9d
    *(bytes<0>*)<sym> = t498;

    // 0x14133babc: sub r12d, eax
    *(bytes<0>*)<sym> = t499;

    // 0x14133babf: and ebx, r12d
    *(bytes<0>*)<sym> = t500;

    // 0x14133bad8: test r15d, 0x1fffffff
    *(bytes<0>*)<sym> = t501;

    // 0x14133baec: cmp esi, r15d
    *(bytes<0>*)<sym> = t502;

    // 0x14133baf6: cmp ebx, esi
    *(bytes<0>*)<sym> = t503;

    // 0x14133bb00: mov qword ptr [rbx], rsi
    *(uint8_t*)0x7fff001fee47 = t504;
    *(uint8_t*)0x7fff001fee46 = t505;
    *(uint8_t*)0x7fff001fee45 = t506;
    *(uint8_t*)0x7fff001fee44 = t507;
    *(uint8_t*)0x7fff001fee43 = t508;
    *(uint8_t*)0x7fff001fee42 = t509;
    *(uint8_t*)0x7fff001fee41 = t510;
    *(uint64_t*)0x7fff001fee40 = v6986;

    // 0x14133bb07: mov qword ptr [rbx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t511;
    *(uint8_t*)0x7fff001fee4e = t512;
    *(uint8_t*)0x7fff001fee4d = t513;
    *(uint8_t*)0x7fff001fee4c = t514;
    *(uint8_t*)0x7fff001fee4b = t515;
    *(uint8_t*)0x7fff001fee4a = t516;
    *(uint8_t*)0x7fff001fee49 = t517;
    *(uint64_t*)0x7fff001fee48 = v6999;

    // 0x14133bb12: mov qword ptr [rbx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t518;
    *(uint8_t*)0x7fff001fee76 = t519;
    *(uint8_t*)0x7fff001fee75 = t520;
    *(uint8_t*)0x7fff001fee74 = t521;
    *(uint8_t*)0x7fff001fee73 = t522;
    *(uint8_t*)0x7fff001fee72 = t523;
    *(uint8_t*)0x7fff001fee71 = t524;
    *(uint64_t*)0x7fff001fee70 = v7012;

    // 0x14133bb1a: mov qword ptr [rbx + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t525;
    *(uint8_t*)0x7fff001fee96 = t526;
    *(uint8_t*)0x7fff001fee95 = t527;
    *(uint8_t*)0x7fff001fee94 = t528;
    *(uint8_t*)0x7fff001fee93 = t529;
    *(uint8_t*)0x7fff001fee92 = t530;
    *(uint8_t*)0x7fff001fee91 = t531;
    *(uint64_t*)0x7fff001fee90 = v7025;

    // 0x14133bb22: mov qword ptr [rbx + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t532;
    *(uint8_t*)0x7fff001fef2e = t533;
    *(uint8_t*)0x7fff001fef2d = t534;
    *(uint8_t*)0x7fff001fef2c = t535;
    *(uint8_t*)0x7fff001fef2b = t536;
    *(uint8_t*)0x7fff001fef2a = t537;
    *(uint8_t*)0x7fff001fef29 = t538;
    *(uint64_t*)0x7fff001fef28 = v7038;

    // 0x14133bb29: mov qword ptr [rbx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t539;
    *(uint8_t*)0x7fff001fef36 = t540;
    *(uint8_t*)0x7fff001fef35 = t541;
    *(uint8_t*)0x7fff001fef34 = t542;
    *(uint8_t*)0x7fff001fef33 = t543;
    *(uint8_t*)0x7fff001fef32 = t544;
    *(uint8_t*)0x7fff001fef31 = t545;
    *(uint64_t*)0x7fff001fef30 = v6585;

    // 0x14133bb30: mov qword ptr [rbx + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t546;
    *(uint8_t*)0x7fff001fef46 = t547;
    *(uint8_t*)0x7fff001fef45 = t548;
    *(uint8_t*)0x7fff001fef44 = t549;
    *(uint8_t*)0x7fff001fef43 = t550;
    *(uint8_t*)0x7fff001fef42 = t551;
    *(uint8_t*)0x7fff001fef41 = t552;
    *(uint64_t*)0x7fff001fef40 = v6669;

    // 0x14133bb3e: mov qword ptr [rbx + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t553;
    *(uint8_t*)0x7fff001fef96 = t554;
    *(uint8_t*)0x7fff001fef95 = t555;
    *(uint8_t*)0x7fff001fef94 = t556;
    *(uint8_t*)0x7fff001fef93 = t557;
    *(uint8_t*)0x7fff001fef92 = t558;
    *(uint8_t*)0x7fff001fef91 = t559;
    *(uint64_t*)0x7fff001fef90 = v7073;

    // 0x14133bb4c: mov qword ptr [rbx + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t560;
    *(uint8_t*)0x7fff001fef9e = t561;
    *(uint8_t*)0x7fff001fef9d = t562;
    *(uint8_t*)0x7fff001fef9c = t563;
    *(uint8_t*)0x7fff001fef9b = t564;
    *(uint8_t*)0x7fff001fef9a = t565;
    *(uint8_t*)0x7fff001fef99 = t566;
    *(uint64_t*)0x7fff001fef98 = v7086;

    // 0x14133bb56: add r9d, eax
    *(bytes<0>*)<sym> = t567;

    // 0x14133bb59: neg r9d
    *(bytes<0>*)<sym> = t568;

    // 0x14133bb5c: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = t569;

    // 0x14133bb84: movzx eax, r15b
    *(bytes<0>*)<sym> = t570;
    *(bytes<0>*)<sym> = t571;

    // 0x14133bbef: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t572;
    *(uint8_t*)0x7fff001fefb6 = t573;
    *(uint8_t*)0x7fff001fefb5 = t574;
    *(uint8_t*)0x7fff001fefb4 = t575;
    *(uint8_t*)0x7fff001fefb3 = t576;
    *(uint8_t*)0x7fff001fefb2 = t577;
    *(uint8_t*)0x7fff001fefb1 = t578;
    *(uint64_t*)0x7fff001fefb0 = v7325;

    // 0x14133bc59: mov qword ptr [rbx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xa1;
    *(uint8_t*)0x7fff001fefde = 0x47;
    *(uint8_t*)0x7fff001fefdd = 0xf0;
    *(uint8_t*)0x7fff001fefdc = 0xd2;
    *(uint8_t*)0x7fff001fefdb = 0x8e;
    *(uint8_t*)0x7fff001fefda = 0x4e;
    *(uint8_t*)0x7fff001fefd9 = 0x68;
    *(uint64_t*)0x7fff001fefd8 = v7436;

    // 0x14043b630: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xb6;
    *(uint64_t*)0x7fff001fee38 = 0x14043b635;

    // 0x14043b63d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xb6;
    *(uint64_t*)0x7fff001feff8 = 0x14043b641;

    // 0x458b65c3046edfb6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t579;
    *(uint8_t*)0x458b65c3046edfb6 = t579;

    // 0x458b65c3046edfb8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t580;
    *(uint8_t*)0x458b65c3046edfb6 = t580;

    // 0x458b65c3046edfba: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t581;
    *(uint8_t*)0x458b65c3046edfb6 = t581;

    // 0x458b65c3046edfbc: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t582;
    *(uint8_t*)0x458b65c3046edfb6 = t582;

    // 0x458b65c3046edfbe: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t583;
    *(uint8_t*)0x458b65c3046edfb6 = t583;

    // 0x458b65c3046edfc0: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t584;
    *(uint8_t*)0x458b65c3046edfb6 = t584;

    // 0x458b65c3046edfc2: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t585;
    *(uint8_t*)0x458b65c3046edfb6 = t585;

    // 0x458b65c3046edfc4: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t586;
    *(uint8_t*)0x458b65c3046edfb6 = t586;

    // 0x458b65c3046edfc6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t587;
    *(uint8_t*)0x458b65c3046edfb6 = t587;

    // 0x458b65c3046edfc8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t588;
    *(uint8_t*)0x458b65c3046edfb6 = t588;

    // 0x458b65c3046edfca: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t589;
    *(uint8_t*)0x458b65c3046edfb6 = t589;

    // 0x458b65c3046edfcc: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t590;
    *(uint8_t*)0x458b65c3046edfb6 = t590;

    // 0x458b65c3046edfce: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t591;
    *(uint8_t*)0x458b65c3046edfb6 = t591;

    // 0x458b65c3046edfd0: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t592;
    *(uint8_t*)0x458b65c3046edfb6 = t592;

    // 0x458b65c3046edfd2: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t593;
    *(uint8_t*)0x458b65c3046edfb6 = t593;

    // 0x458b65c3046edfd4: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t594;
    *(uint8_t*)0x458b65c3046edfb6 = t594;

    // 0x458b65c3046edfd6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t595;
    *(uint8_t*)0x458b65c3046edfb6 = t595;

    // 0x458b65c3046edfd8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t596;
    *(uint8_t*)0x458b65c3046edfb6 = t596;

    // 0x458b65c3046edfda: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t597;
    *(uint8_t*)0x458b65c3046edfb6 = t597;

    // 0x458b65c3046edfdc: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t598;
    *(uint8_t*)0x458b65c3046edfb6 = t598;

    // 0x458b65c3046edfde: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t599;
    *(uint8_t*)0x458b65c3046edfb6 = t599;

    // 0x458b65c3046edfe0: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t600;
    *(uint8_t*)0x458b65c3046edfb6 = t600;

    // 0x458b65c3046edfe2: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t601;
    *(uint8_t*)0x458b65c3046edfb6 = t601;

    // 0x458b65c3046edfe4: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t602;
    *(uint8_t*)0x458b65c3046edfb6 = t602;

    // 0x458b65c3046edfe6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t603;
    *(uint8_t*)0x458b65c3046edfb6 = t603;

    // 0x458b65c3046edfe8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t604;
    *(uint8_t*)0x458b65c3046edfb6 = t604;

    // 0x458b65c3046edfea: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t605;
    *(uint8_t*)0x458b65c3046edfb6 = t605;

    // 0x458b65c3046edfec: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t606;
    *(uint8_t*)0x458b65c3046edfb6 = t606;

    // 0x458b65c3046edfee: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t607;
    *(uint8_t*)0x458b65c3046edfb6 = t607;

    // 0x458b65c3046edff0: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t608;
    *(uint8_t*)0x458b65c3046edfb6 = t608;

    // 0x458b65c3046edff2: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t609;
    *(uint8_t*)0x458b65c3046edfb6 = t609;

    // 0x458b65c3046edff4: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t610;
    *(uint8_t*)0x458b65c3046edfb6 = t610;

    // 0x458b65c3046edff6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t611;
    *(uint8_t*)0x458b65c3046edfb6 = t611;

    // 0x458b65c3046edff8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t612;
    *(uint8_t*)0x458b65c3046edfb6 = t612;

    // 0x458b65c3046edffa: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t613;
    *(uint8_t*)0x458b65c3046edfb6 = t613;

    // 0x458b65c3046edffc: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t614;
    *(uint8_t*)0x458b65c3046edfb6 = t614;

    // 0x458b65c3046edffe: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t615;
    *(uint8_t*)0x458b65c3046edfb6 = t615;

    // 0x458b65c3046ee000: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t616;
    *(uint8_t*)0x458b65c3046edfb6 = t616;

    // 0x458b65c3046ee002: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t617;
    *(uint8_t*)0x458b65c3046edfb6 = t617;

    // 0x458b65c3046ee004: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t618;
    *(uint8_t*)0x458b65c3046edfb6 = t618;

    // 0x458b65c3046ee006: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t619;
    *(uint8_t*)0x458b65c3046edfb6 = t619;

    // 0x458b65c3046ee008: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t620;
    *(uint8_t*)0x458b65c3046edfb6 = t620;

    // 0x458b65c3046ee00a: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t621;
    *(uint8_t*)0x458b65c3046edfb6 = t621;
```
