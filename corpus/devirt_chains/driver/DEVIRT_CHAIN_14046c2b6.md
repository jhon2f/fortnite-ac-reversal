# Devirtualized pseudocode — chain driver_14046c2b6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046c2b6` |
| seed | `0xa2b844794bad29ba` |
| insns_emulated | `4000` |
| expected_insns | `1399` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2599e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1331 |
| raw mem_writes | 6578 |
| stmts after lifting | 2985 |
| constant-only writes before fold | 1544 |
| constant-only writes after fold  | 1544 |
| byte-stores coalesced | 141 |
| stmts killed by DCE | 774 |
| CSE duplicate RHS avoided | 78 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd259a0
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3255)
    t2 = (v5139 ^ v5137)
    t3 = (v5141 * v5137)
    t4 = (v5152 >> 0x3c)
    t5 = (v5161 >> 0x20)
    t6 = (v5163 >> (zext<64>(extract<7:0>(v5154)) & 0x3f))
    t7 = (v5170 ^ v5148)
    t8 = (v5186 ^ v5184)
    t9 = (v5190 * v5184)
   t10 = (v5201 >> 0x3c)
   t11 = (v5210 >> 0x20)
   t12 = (v5212 >> (zext<64>(extract<7:0>(v5203)) & 0x3f))
   t13 = (v5177 * v5137)
   t14 = (v5219 ^ v5197)
   t15 = (v5230 * v5184)
   t16 = (v5245 ^ v5243)
   t17 = (v5247 * v5243)
   t18 = (v5258 >> 0x3c)
   t19 = (v5267 >> 0x20)
   t20 = (v5269 >> (zext<64>(extract<7:0>(v5260)) & 0x3f))
   t21 = (v5276 ^ v5254)
   t22 = (v5283 * v5243)
   t23 = (v5290 ^ v5226)
   t24 = (v5301 ^ v5294)
   t25 = (v5312 ^ v5310)
   t26 = (v5314 * v5310)
   t27 = (v5325 >> 0x3c)
   t28 = (v5334 >> 0x20)
   t29 = (v5336 >> (zext<64>(extract<7:0>(v5327)) & 0x3f))
   t30 = (v5343 ^ v5321)
   t31 = (v5350 * v5310)
   t32 = (v5357 ^ v5226)
   t33 = (v5368 ^ v5361)
   t34 = (v5241 ^ v5226)
   t35 = (v5395 + v5377)
   t36 = (v5370 | v5303)
   t37 = concat(0x0, ((v5417 == 1) ? 0x1 : 0x0))
   t38 = (v5423 ^ v5421)
   t39 = (v5425 * v5421)
   t40 = (v5436 >> 0x3c)
   t41 = (v5445 >> 0x20)
   t42 = (v5447 >> (zext<64>(extract<7:0>(v5438)) & 0x3f))
   t43 = (v5454 ^ v5432)
   t44 = (v5461 * v5421)
   t45 = (v5468 ^ v5226)
   t46 = concat(0x0, ((v5487 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v5493)
   t48 = (v5397 * v5501)
   t49 = (v5657 - v5618)
   t50 = (v5667 + v5618)
   t51 = (v5944 - v5951)
   t52 = (v5967 + v5959)
   t53 = (v5985 ^ v5981)
   t54 = (v5987 * v5981)
   t55 = (v5998 >> 0x3c)
   t56 = (v6007 >> 0x20)
   t57 = (v6009 >> (zext<64>(extract<7:0>(v6000)) & 0x3f))
   t58 = (v6016 ^ v5994)
   t59 = (v6031 * v5981)
   t60 = (v6044 ^ v6042)
   t61 = (v6046 * v6042)
   t62 = (v6057 >> 0x3c)
   t63 = (v6066 >> 0x20)
   t64 = (v6068 >> (zext<64>(extract<7:0>(v6059)) & 0x3f))
   t65 = (v6075 ^ v6053)
   t66 = (v6082 * v6042)
   t67 = (v6038 ^ v6089)
   t68 = (v6100 ^ v6093)
   t69 = (v6124 ^ v6122)
   t70 = (v6126 * v6122)
   t71 = (v6137 >> 0x3c)
   t72 = (v6146 >> 0x20)
   t73 = (v6148 >> (zext<64>(extract<7:0>(v6139)) & 0x3f))
   t74 = (v6155 ^ v6133)
   t75 = (v6162 * v6122)
   t76 = (v6169 ^ v6089)
   t77 = (v6182 ^ v6180)
   t78 = (v6184 * v6180)
   t79 = (v6195 >> 0x3c)
   t80 = (v6204 >> 0x20)
   t81 = (v6206 >> (zext<64>(extract<7:0>(v6197)) & 0x3f))
   t82 = (v6220 ^ v6173)
   t83 = (v6213 ^ v6191)
   t84 = (v6242 * v6180)
   t85 = (v6249 ^ v6089)
   t86 = (v6260 ^ v6253)
   t87 = -(v6304)
   t88 = (v6314 - v6023)
   t89 = (v6341 | v6109)
   t90 = (v6343 | v6269)
   t91 = concat(0x0, ((v6362 == 1) ? 0x1 : 0x0))
   t92 = (v6381 ^ v6379)
   t93 = (v6383 * v6379)
   t94 = (v6394 >> 0x3c)
   t95 = (v6403 >> 0x20)
   t96 = (v6405 >> (zext<64>(extract<7:0>(v6396)) & 0x3f))
   t97 = (v6412 ^ v6390)
   t98 = (v6423 * v6379)
   t99 = (v6430 ^ v6089)
  t100 = zext<?>(v6452)
  t101 = (v6483 + v6434)
  t102 = (v6485 + v6475)
  t103 = (v6521 + v6513)
  t104 = (v6970 + v6960)
  t105 = (v6023 + v3164)
  t106 = (v7010 + v7002)
  t107 = zext<?>(v7065)
  t108 = zext<?>(v7068)
  t109 = zext<?>(v7076)
  t110 = zext<?>(v7087)
  t111 = zext<?>(v7092)
  t112 = zext<?>(v7100)
  t113 = zext<?>(v7109)
  t114 = zext<?>(v7112)
  t115 = zext<?>(v7121)
  t116 = (v7129 >> 0x15)
  t117 = (v7149 >> 0x14)
  t118 = zext<?>(v7158)
  t119 = concat(0x0, ((v7175 == 1) ? 0x1 : 0x0))
  t120 = concat(0x0, (((~(v7192) & ~(v7196)) == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v7200)
  t122 = zext<?>(v7211)
  t123 = zext<?>(v7216)
  t124 = zext<?>(v7225)
  t125 = (v7226 << 0x15)
  t126 = (v7122 | v7236)
  t127 = zext<?>(v7250)
  t128 = zext<?>(v7258)
  t129 = (v7266 >> 0x2a)
  t130 = (v7063 >> 0x29)
  t131 = zext<?>(v7282)
  t132 = concat(0x0, ((v7299 == 1) ? 0x1 : 0x0))
  t133 = concat(0x0, ((v7319 == 1) ? 0x1 : 0x0))
  t134 = zext<?>(v7323)
  t135 = zext<?>(v7326)
  t136 = zext<?>(v7334)
  t137 = concat(0x0, (((~(v7351) & ~(v7355)) == 1) ? 0x1 : 0x0))
  t138 = zext<?>(v7359)
  t139 = zext<?>(v7368)
  t140 = concat(0x0, ((v7389 == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v7393)
  t142 = (v7402 & v7243)
  t143 = zext<?>(v7411)
  t144 = zext<?>(v7414)
  t145 = zext<?>(v7422)
  t146 = zext<?>(v7432)
  t147 = zext<?>(v7437)
  t148 = zext<?>(v7445)
  t149 = zext<?>(v7454)
  t150 = zext<?>(v7463)
  t151 = (v7455 << 0x2a)
  t152 = (v7404 | v7471)
  t153 = (v7485 >> 0x3f)
  t154 = concat(0x4a1, ((v7496 == 1) ? 0x1 : 0x0))
  t155 = concat(0x0, (((v7319 == 1) ? 0x1 : 0x0) & ((v7175 == 1) ? 0x1 : 0x0)))
  t156 = concat(0x0, (((v7299 == 1) ? 0x1 : 0x0) | (((v7319 == 1) ? 0x1 : 0x0) & ((v7175 == 1) ? 0x1 : 0x0))))
  t157 = concat(extract<63:8>(v7394), ((v7523 == 1) ? 0x1 : 0x0))
  t158 = concat(extract<63:8>(v7394), (((v7523 == 1) ? 0x1 : 0x0) & (((v7299 == 1) ? 0x1 : 0x0) | (((v7319 == 1) ? 0x1 : 0x0) & ((v7175 == 1) ? 0x1 : 0x0)))))
  t159 = concat(extract<63:8>(v7394), ((((v7523 == 1) ? 0x1 : 0x0) & (((v7299 == 1) ? 0x1 : 0x0) | (((v7319 == 1) ? 0x1 : 0x0) & ((v7175 == 1) ? 0x1 : 0x0)))) | ((v7496 == 1) ? 0x1 : 0x0)))
  t160 = concat(extract<63:8>(v7394), (((((v7523 == 1) ? 0x1 : 0x0) & (((v7299 == 1) ? 0x1 : 0x0) | (((v7319 == 1) ? 0x1 : 0x0) & ((v7175 == 1) ? 0x1 : 0x0)))) | ((v7496 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7487)))
  t161 = concat(extract<63:8>(v7438), (((~(v7550) & ~(v7554)) == 1) ? 0x1 : 0x0))
  t162 = concat(0x0, (((v7389 == 1) ? 0x1 : 0x0) & (((~(v7192) & ~(v7196)) == 1) ? 0x1 : 0x0)))
  t163 = concat(0x0, ((((~(v7351) & ~(v7355)) == 1) ? 0x1 : 0x0) | (((v7389 == 1) ? 0x1 : 0x0) & (((~(v7192) & ~(v7196)) == 1) ? 0x1 : 0x0))))
  t164 = zext<?>(v7572)
  t165 = zext<?>(v7581)
  t166 = concat(0x0, ((v7595 == 1) ? 0x1 : 0x0))
  t167 = concat(0x0, (((v7595 == 1) ? 0x1 : 0x0) & ((((~(v7351) & ~(v7355)) == 1) ? 0x1 : 0x0) | (((v7389 == 1) ? 0x1 : 0x0) & (((~(v7192) & ~(v7196)) == 1) ? 0x1 : 0x0)))))
  t168 = concat(0x0, ((((v7595 == 1) ? 0x1 : 0x0) & ((((~(v7351) & ~(v7355)) == 1) ? 0x1 : 0x0) | (((v7389 == 1) ? 0x1 : 0x0) & (((~(v7192) & ~(v7196)) == 1) ? 0x1 : 0x0)))) | (((~(v7550) & ~(v7554)) == 1) ? 0x1 : 0x0)))
  t169 = concat(0x0, (((((v7595 == 1) ? 0x1 : 0x0) & ((((~(v7351) & ~(v7355)) == 1) ? 0x1 : 0x0) | (((v7389 == 1) ? 0x1 : 0x0) & (((~(v7192) & ~(v7196)) == 1) ? 0x1 : 0x0)))) | (((~(v7550) & ~(v7554)) == 1) ? 0x1 : 0x0)) ^ (((((v7523 == 1) ? 0x1 : 0x0) & (((v7299 == 1) ? 0x1 : 0x0) | (((v7319 == 1) ? 0x1 : 0x0) & ((v7175 == 1) ? 0x1 : 0x0)))) | ((v7496 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7487))))
  t170 = zext<?>(v7621)
  t171 = (v7622 << 0x3f)
  t172 = ((extract<0:0>((v7478 >> 0x3f)) == 0) ? v7478 : (v7478 & (v7478 - 0x8000000000000000)))
  t173 = (v7632 | v7624)
  t174 = -(v7634)
  t175 = zext<?>(v7694)
  t176 = zext<?>(v7697)
  t177 = zext<?>(v7705)
  t178 = zext<?>(v7714)
  t179 = zext<?>(v7719)
  t180 = zext<?>(v7727)
  t181 = zext<?>(v7736)
  t182 = zext<?>(v7745)
  t183 = zext<?>(v7754)
  t184 = (v7762 >> 0x16)
  t185 = zext<?>(v7775)
  t186 = concat(0x0, ((v7792 == 1) ? 0x1 : 0x0))
  t187 = concat(0x0, (((~(v7809) & ~(v7813)) == 1) ? 0x1 : 0x0))
  t188 = zext<?>(v7817)
  t189 = zext<?>(v7828)
  t190 = zext<?>(v7833)
  t191 = zext<?>(v7841)
  t192 = zext<?>(v7850)
  t193 = zext<?>(v7859)
  t194 = (v7851 << 0x16)
  t195 = (v7755 | v7867)
  t196 = (v7881 >> 0x2c)
  t197 = (v7764 >> 0x2b)
  t198 = zext<?>(v7897)
  t199 = concat(0x0, ((v7917 == 1) ? 0x1 : 0x0))
  t200 = zext<?>(v7921)
  t201 = concat(0x0, ((v7938 == 1) ? 0x1 : 0x0))
  t202 = zext<?>(v7946)
  t203 = concat(0x0, (((~(v7963) & ~(v7967)) == 1) ? 0x1 : 0x0))
  t204 = zext<?>(v7971)
  t205 = zext<?>(v7979)
  t206 = concat(0x0, ((v8000 == 1) ? 0x1 : 0x0))
  t207 = zext<?>(v8004)
  t208 = zext<?>(v8012)
  t209 = zext<?>(v8020)
  t210 = zext<?>(v8028)
  t211 = zext<?>(v8037)
  t212 = (v8046 & v7874)
  t213 = zext<?>(v8055)
  t214 = (v8056 << 0x2c)
  t215 = (v7686 + v7634)
  t216 = (v8048 - v8071)
  t217 = (v8079 + v8064)
  t218 = (v8137 - v8101)
  t219 = -(v8101)
  t220 = (v8215 | v6102)
  t221 = (v8226 - v8224)
  t222 = (v8217 | v6222)
  t223 = concat(extract<63:8>(v8247), ((v8252 == 0) ? 0x1 : 0x0))
  t224 = concat(extract<63:8>(v8247), (((v8252 == 0) ? 0x1 : 0x0) | 0x1))
  t225 = concat(extract<63:8>(v8247), ((((v8252 == 0) ? 0x1 : 0x0) | 0x1) & 0xb3))
  t226 = zext<?>(v8271)
  t227 = zext<?>(v8274)
  t228 = (v8311 * v8293)
  t229 = (v8313 + v8224)
  t230 = (v8338 - v8336)
  t231 = (v8417 - v7634)
  t232 = (v8427 + v7634)
  t233 = zext<?>(v8456)
  t234 = zext<?>(v8464)
  t235 = zext<?>(v8501)
  t236 = (v8516 >> 0x19)
  t237 = zext<?>(v8543)
  t238 = zext<?>(v8546)
  t239 = concat(0x0, (((~(v8563) & ~(v8567)) == 1) ? 0x1 : 0x0))
  t240 = concat(0x0, (((~(v8580) & ~(v8584)) == 1) ? 0x1 : 0x0))
  t241 = zext<?>(v8588)
  t242 = zext<?>(v8599)
  t243 = zext<?>(v8607)
  t244 = zext<?>(v8616)
  t245 = zext<?>(v8625)
  t246 = (v8617 << 0x19)
  t247 = (v8654 >> 0x32)
  t248 = zext<?>(v8665)
  t249 = concat(0x0, (((~(v8682) & ~(v8686)) == 1) ? 0x1 : 0x0))
  t250 = zext<?>(v8690)
  t251 = concat(0x0, ((v8711 == 1) ? 0x1 : 0x0))
  t252 = zext<?>(v8715)
  t253 = zext<?>(v8723)
  t254 = concat(0x0, (((~(v8740) & ~(v8744)) == 1) ? 0x1 : 0x0))
  t255 = zext<?>(v8765)
  t256 = zext<?>(v8774)
  t257 = concat(0x0, ((v8795 == 1) ? 0x1 : 0x0))
  t258 = zext<?>(v8799)
  t259 = zext<?>(v8807)
  t260 = zext<?>(v8815)
  t261 = zext<?>(v8824)
  t262 = zext<?>(v8833)
  t263 = zext<?>(v8842)
  t264 = (v8851 & v8640)
  t265 = (v8843 << 0x32)
  t266 = (v8853 | v8860)
  t267 = concat(extract<63:8>(v8656), 0xb2)
  t268 = (v8939 - v8867)
  t269 = zext<?>(v8966)
  t270 = zext<?>(v8969)
  t271 = zext<?>(v8977)
  t272 = (v8994 >> 0x1b)
  t273 = zext<?>(v9003)
  t274 = zext<?>(v9006)
  t275 = zext<?>(v9025)
  t276 = zext<?>(v9028)
  t277 = concat(0x0, (((~(v9064) & ~(v9068)) == 1) ? 0x1 : 0x0))
  t278 = zext<?>(v9082)
  t279 = zext<?>(v9098)
  t280 = zext<?>(v9107)
  t281 = (v9099 << 0x1b)
  t282 = (v8454 >> 0x36)
  t283 = zext<?>(v9158)
  t284 = concat(0x0, (((~(v9230) & ~(v9234)) == 1) ? 0x1 : 0x0))
  t285 = zext<?>(v9305)
  t286 = zext<?>(v9314)
  t287 = concat(0x0, ((v9335 == 1) ? 0x1 : 0x0))
  t288 = zext<?>(v9339)
  t289 = zext<?>(v9347)
  t290 = zext<?>(v9355)
  t291 = zext<?>(v9364)
  t292 = zext<?>(v9381)
  t293 = (v9390 & v9122)
  t294 = (v9382 << 0x36)
  t295 = (v9392 | v9399)
  t296 = (v9413 - v8867)
  t297 = (v9499 | v9505)
  t298 = (v9507 * v9489)
  t299 = (v9520 + v9514)
  t300 = (v9406 - v9572)
  t301 = zext<?>(v9607)
  t302 = concat(extract<63:8>(v9528), 0x1)
  t303 = -(v9802)
  t304 = (v9806 * v8293)
  t305 = (v9814 + v9802)
  t306 = (v9837 + v9839)
  t307 = (v9843 - v9841)
  t308 = (v9867 - v9859)
  t309 = (v9877 + v9869)
  t310 = (v9895 + v9887)
  t311 = (v9932 + v6434)
  t312 = (v9959 * v9505)
  t313 = (v9965 * v9505)
  t314 = (v9971 + v9967)
  t315 = (v9967 - v9981)
  t316 = (v9993 + v9985)
  t317 = (v10015 + v10007)
  t318 = (v10037 + v10029)
  t319 = (v10059 + v10051)
  t320 = (v10081 + v10073)
  t321 = (v9961 + v4731)
  t322 = (v10095 + v9981)
  t323 = (v10151 + v10143)
  t324 = (v10153 + v9238)
  t325 = (v10335 * v10333)
  t326 = (v10341 >> 0x20)
  t327 = (v10350 >> 0x3c)
  t328 = (v10343 >> (zext<64>(extract<7:0>(v10352)) & 0x3f))
  t329 = (v10359 ^ v10337)
  t330 = (v10368 * v10333)
  t331 = (v10375 ^ v10329)
  t332 = (v10331 << 0x30)
  t333 = (v10386 | v10225)
  t334 = (v10400 * v10379)
  t335 = -(v10402)
  t336 = (v10418 * v10379)
  t337 = (v10424 ^ v10329)
  t338 = (v10426 ^ v10420)
  t339 = (v10440 * v10379)
  t340 = (v10446 - v10442)
  t341 = extract<63:56>(v2048)
  t342 = extract<55:48>(v2048)
  t343 = extract<47:40>(v2048)
  t344 = extract<39:32>(v2048)
  t345 = extract<31:24>(v2048)
  t346 = extract<23:16>(v2048)
  t347 = extract<15:8>(v2048)
  t348 = extract<63:56>(v2050)
  t349 = extract<55:48>(v2050)
  t350 = extract<47:40>(v2050)
  t351 = extract<39:32>(v2050)
  t352 = extract<31:24>(v2050)
  t353 = extract<23:16>(v2050)
  t354 = extract<15:8>(v2050)
  t355 = extract<63:56>(v2054)
  t356 = extract<55:48>(v2054)
  t357 = extract<47:40>(v2054)
  t358 = extract<39:32>(v2054)
  t359 = extract<31:24>(v2054)
  t360 = extract<23:16>(v2054)
  t361 = extract<15:8>(v2054)
  t362 = extract<63:56>(v2058)
  t363 = extract<55:48>(v2058)
  t364 = extract<47:40>(v2058)
  t365 = extract<39:32>(v2058)
  t366 = extract<31:24>(v2058)
  t367 = extract<23:16>(v2058)
  t368 = extract<15:8>(v2058)
  t369 = extract<63:56>(v2056)
  t370 = extract<55:48>(v2056)
  t371 = extract<47:40>(v2056)
  t372 = extract<39:32>(v2056)
  t373 = extract<31:24>(v2056)
  t374 = extract<23:16>(v2056)
  t375 = extract<15:8>(v2056)
  t376 = extract<63:56>(v2051)
  t377 = extract<55:48>(v2051)
  t378 = extract<47:40>(v2051)
  t379 = extract<39:32>(v2051)
  t380 = extract<31:24>(v2051)
  t381 = extract<23:16>(v2051)
  t382 = extract<15:8>(v2051)
  t383 = extract<63:56>(v2053)
  t384 = extract<55:48>(v2053)
  t385 = extract<47:40>(v2053)
  t386 = extract<39:32>(v2053)
  t387 = extract<31:24>(v2053)
  t388 = extract<23:16>(v2053)
  t389 = extract<15:8>(v2053)
  t390 = extract<63:56>(v2055)
  t391 = extract<55:48>(v2055)
  t392 = extract<47:40>(v2055)
  t393 = extract<39:32>(v2055)
  t394 = extract<31:24>(v2055)
  t395 = extract<23:16>(v2055)
  t396 = extract<15:8>(v2055)
  t397 = extract<63:56>(v2057)
  t398 = extract<55:48>(v2057)
  t399 = extract<47:40>(v2057)
  t400 = extract<39:32>(v2057)
  t401 = extract<31:24>(v2057)
  t402 = extract<23:16>(v2057)
  t403 = extract<15:8>(v2057)
  t404 = extract<63:56>(v2403)
  t405 = extract<55:48>(v2403)
  t406 = extract<47:40>(v2403)
  t407 = extract<39:32>(v2403)
  t408 = extract<31:24>(v2403)
  t409 = extract<23:16>(v2403)
  t410 = extract<15:8>(v2403)
  t411 = extract<63:56>(v2059)
  t412 = extract<55:48>(v2059)
  t413 = extract<47:40>(v2059)
  t414 = extract<39:32>(v2059)
  t415 = extract<31:24>(v2059)
  t416 = extract<23:16>(v2059)
  t417 = extract<15:8>(v2059)
  t418 = extract<63:56>(v2049)
  t419 = extract<55:48>(v2049)
  t420 = extract<47:40>(v2049)
  t421 = extract<39:32>(v2049)
  t422 = extract<31:24>(v2049)
  t423 = extract<23:16>(v2049)
  t424 = extract<15:8>(v2049)
  t425 = extract<63:56>(v3177)
  t426 = extract<55:48>(v3177)
  t427 = extract<47:40>(v3177)
  t428 = extract<39:32>(v3177)
  t429 = extract<31:24>(v3177)
  t430 = extract<23:16>(v3177)
  t431 = extract<15:8>(v3177)
  t432 = extract<63:56>(v3190)
  t433 = extract<55:48>(v3190)
  t434 = extract<47:40>(v3190)
  t435 = extract<39:32>(v3190)
  t436 = extract<31:24>(v3190)
  t437 = extract<23:16>(v3190)
  t438 = extract<15:8>(v3190)
  t439 = extract<63:56>(v3203)
  t440 = extract<55:48>(v3203)
  t441 = extract<47:40>(v3203)
  t442 = extract<39:32>(v3203)
  t443 = extract<31:24>(v3203)
  t444 = extract<23:16>(v3203)
  t445 = extract<15:8>(v3203)
  t446 = extract<63:56>(v3216)
  t447 = extract<55:48>(v3216)
  t448 = extract<47:40>(v3216)
  t449 = extract<39:32>(v3216)
  t450 = extract<31:24>(v3216)
  t451 = extract<23:16>(v3216)
  t452 = extract<15:8>(v3216)
  t453 = extract<63:56>(v3229)
  t454 = extract<55:48>(v3229)
  t455 = extract<47:40>(v3229)
  t456 = extract<39:32>(v3229)
  t457 = extract<31:24>(v3229)
  t458 = extract<23:16>(v3229)
  t459 = extract<15:8>(v3229)
  t460 = extract<31:0>(v2055)
  t461 = extract<63:56>(v3265)
  t462 = extract<55:48>(v3265)
  t463 = extract<47:40>(v3265)
  t464 = extract<39:32>(v3265)
  t465 = extract<31:24>(v3265)
  t466 = extract<23:16>(v3265)
  t467 = extract<15:8>(v3265)
  t468 = extract<63:56>(v3278)
  t469 = extract<55:48>(v3278)
  t470 = extract<47:40>(v3278)
  t471 = extract<39:32>(v3278)
  t472 = extract<31:24>(v3278)
  t473 = extract<23:16>(v3278)
  t474 = extract<15:8>(v3278)
  t475 = extract<63:56>(v3291)
  t476 = extract<55:48>(v3291)
  t477 = extract<47:40>(v3291)
  t478 = extract<39:32>(v3291)
  t479 = extract<31:24>(v3291)
  t480 = extract<23:16>(v3291)
  t481 = extract<15:8>(v3291)
  t482 = extract<63:56>(v3304)
  t483 = extract<55:48>(v3304)
  t484 = extract<47:40>(v3304)
  t485 = extract<39:32>(v3304)
  t486 = extract<31:24>(v3304)
  t487 = extract<23:16>(v3304)
  t488 = extract<15:8>(v3304)
  t489 = extract<7:0>(v2055)
  t490 = extract<63:56>(v4580)
  t491 = extract<55:48>(v4580)
  t492 = extract<47:40>(v4580)
  t493 = extract<39:32>(v4580)
  t494 = extract<31:24>(v4580)
  t495 = extract<23:16>(v4580)
  t496 = extract<15:8>(v4580)
  t497 = extract<7:0>(v4580)
  t498 = extract<31:0>(v4580)
  t499 = extract<63:56>(v5377)
  t500 = extract<55:48>(v5377)
  t501 = extract<47:40>(v5377)
  t502 = extract<39:32>(v5377)
  t503 = extract<31:24>(v5377)
  t504 = extract<23:16>(v5377)
  t505 = extract<15:8>(v5377)
  t506 = (v5472 - v5479)
  t507 = (extract<31:0>(v5491) & extract<31:0>(v5419))
  t508 = extract<63:56>(v5494)
  t509 = extract<55:48>(v5494)
  t510 = extract<47:40>(v5494)
  t511 = extract<39:32>(v5494)
  t512 = extract<31:24>(v5493)
  t513 = extract<23:16>(v5493)
  t514 = extract<15:8>(v5493)
  t515 = extract<63:56>(v6102)
  t516 = extract<55:48>(v6102)
  t517 = extract<47:40>(v6102)
  t518 = extract<39:32>(v6102)
  t519 = extract<31:24>(v6102)
  t520 = extract<23:16>(v6102)
  t521 = extract<15:8>(v6102)
  t522 = extract<63:56>(v6222)
  t523 = extract<55:48>(v6222)
  t524 = extract<47:40>(v6222)
  t525 = extract<39:32>(v6222)
  t526 = extract<31:24>(v6222)
  t527 = extract<23:16>(v6222)
  t528 = extract<15:8>(v6222)
  t529 = extract<63:56>(v6262)
  t530 = extract<55:48>(v6262)
  t531 = extract<47:40>(v6262)
  t532 = extract<39:32>(v6262)
  t533 = extract<31:24>(v6262)
  t534 = extract<23:16>(v6262)
  t535 = extract<15:8>(v6262)
  t536 = extract<63:56>(v6434)
  t537 = extract<55:48>(v6434)
  t538 = extract<47:40>(v6434)
  t539 = extract<39:32>(v6434)
  t540 = extract<31:24>(v6434)
  t541 = extract<23:16>(v6434)
  t542 = extract<15:8>(v6434)
  t543 = extract<31:0>(v6366)
  t544 = extract<63:56>(v7044)
  t545 = extract<55:48>(v7044)
  t546 = extract<47:40>(v7044)
  t547 = extract<39:32>(v7044)
  t548 = extract<31:24>(v7044)
  t549 = extract<23:16>(v7044)
  t550 = extract<15:8>(v7044)
  t551 = extract<31:0>(v7063)
  t552 = (v7065 & 0x2b6d4)
  t553 = (v7068 + v7068)
  t554 = extract<31:0>((v7063 + v7085))
  t555 = (v7087 & 0x1fffff)
  t556 = -(v7076)
  t557 = extract<31:0>((v7063 + v7101))
  t558 = (v7109 + 0x12b6d4)
  t559 = (v7112 & 0x1fffff)
  t560 = extract<63:56>(v7131)
  t561 = extract<55:48>(v7131)
  t562 = extract<47:40>(v7131)
  t563 = extract<39:32>(v7131)
  t564 = extract<31:24>(v7131)
  t565 = extract<23:16>(v7131)
  t566 = extract<15:8>(v7131)
  t567 = (extract<31:0>(v7151) & 0x81063)
  t568 = (v7092 - 0x12b6d4)
  t569 = (v7121 - v7092)
  t570 = (extract<31:0>(v7131) + extract<31:0>(v7181))
  t571 = extract<31:0>((v7201 + v7209))
  t572 = (v7211 - v7158)
  t573 = (v7216 - extract<31:0>(v7198))
  t574 = (v7211 & 0x1fffff)
  t575 = (v7225 & 0x1fffff)
  t576 = (extract<31:0>(v7275) & 0x943ab)
  t577 = (v7250 - 0x140831)
  t578 = (v7200 & 0x1fffff)
  t579 = extract<31:0>(v7321)
  t580 = (v7323 & extract<31:0>(v7181))
  t581 = (v7326 | extract<31:0>(v7305))
  t582 = (v7258 - v7250)
  t583 = (v7158 + extract<31:0>(v7198))
  t584 = -(v7359)
  t585 = (v7368 & 0x1fffff)
  t586 = (v7334 + extract<31:0>(v7268))
  t587 = extract<31:0>(v7391)
  t588 = (v7411 & extract<31:0>(v7198))
  t589 = (v7414 | extract<31:0>(v7357))
  t590 = extract<31:0>((v7394 + v7430))
  t591 = (v7432 & 0x1fffff)
  t592 = (v7432 - v7282)
  t593 = (v7445 - v7422)
  t594 = (0x1fffff & v7454)
  t595 = (v7437 - 0x4a1d5)
  t596 = (v7393 & 0x1fffff)
  t597 = (v7463 - v7437)
  t598 = (v7422 + v7282)
  t599 = -(v7572)
  t600 = (v7581 & 0x1fffff)
  t601 = (((((v7595 == 1) ? 0x1 : 0x0) & ((((~(v7351) & ~(v7355)) == 1) ? 0x1 : 0x0) | (((v7389 == 1) ? 0x1 : 0x0) & (((~(v7192) & ~(v7196)) == 1) ? 0x1 : 0x0)))) | (((~(v7550) & ~(v7554)) == 1) ? 0x1 : 0x0)) ^ (((((v7523 == 1) ? 0x1 : 0x0) & (((v7299 == 1) ? 0x1 : 0x0) | (((v7319 == 1) ? 0x1 : 0x0) & ((v7175 == 1) ? 0x1 : 0x0)))) | ((v7496 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7487)))
  t602 = zext<?>(v7620)
  t603 = extract<31:0>(v7692)
  t604 = (v7694 & 0x1bfe22)
  t605 = (v7697 + v7697)
  t606 = extract<31:0>((v7692 + v7690))
  t607 = (v7714 & 0x3fffff)
  t608 = -(v7705)
  t609 = (v7727 + extract<31:0>(v7692))
  t610 = (v7736 + 0x1bfe22)
  t611 = (v7745 & 0x3fffff)
  t612 = (extract<31:0>(v7773) & 0x299096)
  t613 = (v7719 - 0x1bfe22)
  t614 = (v7754 - v7719)
  t615 = (extract<31:0>(v7766) + extract<31:0>(v7798))
  t616 = extract<31:0>((v7818 + v7826))
  t617 = (v7828 & 0x3fffff)
  t618 = (v7828 - v7775)
  t619 = (v7841 - extract<31:0>(v7815))
  t620 = (0x3fffff & v7850)
  t621 = (extract<31:0>(v7890) & 0xd0fea)
  t622 = (v7817 & 0x3fffff)
  t623 = (extract<31:0>(v7919) & extract<31:0>(v7798))
  t624 = (v7833 - 0x14c84b)
  t625 = (extract<31:0>(v7944) | v7921)
  t626 = (v7859 - v7833)
  t627 = (v7775 | extract<31:0>(v7815))
  t628 = -(v7971)
  t629 = (v7979 & 0x3fffff)
  t630 = (extract<31:0>(v8002) & extract<31:0>(v7815))
  t631 = (v8004 | extract<31:0>(v7969))
  t632 = (v8012 | v7897)
  t633 = (v7946 + extract<31:0>(v7883))
  t634 = (v8028 - v8020)
  t635 = (v8037 + 0xe87f5)
  t636 = extract<63:56>(v8196)
  t637 = extract<55:48>(v8196)
  t638 = extract<47:40>(v8196)
  t639 = extract<39:32>(v8196)
  t640 = extract<31:24>(v8196)
  t641 = extract<23:16>(v8196)
  t642 = extract<15:8>(v8196)
  t643 = ((((v8252 == 0) ? 0x1 : 0x0) | 0x1) & 0xb3)
  t644 = zext<?>(v8270)
  t645 = (0x1 & v8271)
  t646 = extract<63:56>(v8293)
  t647 = extract<55:48>(v8293)
  t648 = extract<47:40>(v8293)
  t649 = extract<39:32>(v8293)
  t650 = extract<31:24>(v8274)
  t651 = extract<23:16>(v8274)
  t652 = extract<15:8>(v8274)
  t653 = extract<63:56>(v8317)
  t654 = extract<55:48>(v8317)
  t655 = extract<47:40>(v8317)
  t656 = extract<39:32>(v8317)
  t657 = extract<31:24>(v8317)
  t658 = extract<23:16>(v8317)
  t659 = extract<15:8>(v8317)
  t660 = extract<63:56>(v8352)
  t661 = extract<55:48>(v8352)
  t662 = extract<47:40>(v8352)
  t663 = extract<39:32>(v8352)
  t664 = extract<31:24>(v8352)
  t665 = extract<23:16>(v8352)
  t666 = extract<15:8>(v8352)
  t667 = extract<63:56>(v8431)
  t668 = extract<55:48>(v8431)
  t669 = extract<47:40>(v8431)
  t670 = extract<39:32>(v8431)
  t671 = extract<31:24>(v8431)
  t672 = extract<23:16>(v8431)
  t673 = extract<15:8>(v8431)
  t674 = extract<31:0>(v8454)
  t675 = (v8464 & 0x1ffffff)
  t676 = extract<31:0>(v8518)
  t677 = -(v8501)
  t678 = (v8543 + extract<31:0>(v8569))
  t679 = (v8588 & 0x1ffffff)
  t680 = (v8588 - v8546)
  t681 = (v8607 - extract<31:0>(v8586))
  t682 = (0x1ffffff & v8616)
  t683 = extract<31:0>(v8656)
  t684 = -(v8599)
  t685 = (extract<31:0>(v8518) + extract<31:0>(v8569))
  t686 = (v8690 & 0x1ffffff)
  t687 = (extract<31:0>(v8713) & extract<31:0>(v8569))
  t688 = (v8715 | extract<31:0>(v8688))
  t689 = (v8625 - v8599)
  t690 = (v8546 + extract<31:0>(v8586))
  t691 = -(v8765)
  t692 = (v8774 & 0x1ffffff)
  t693 = (extract<31:0>(v8797) & extract<31:0>(v8586))
  t694 = (v8799 | extract<31:0>(v8746))
  t695 = (v8807 + v8665)
  t696 = (v8824 + v8723)
  t697 = (v8833 - v8815)
  t698 = (v8966 & 0x7ffffff)
  t699 = (v8464 & 0x7ffffff)
  t700 = extract<31:0>(v8996)
  t701 = (v9003 & 0x7ffffff)
  t702 = -(v8977)
  t703 = (v9025 & 0x7ffffff)
  t704 = -(extract<31:0>(v9070))
  t705 = (0x7ffffff & v9098)
  t706 = extract<63:56>(v9122)
  t707 = extract<55:48>(v9122)
  t708 = extract<47:40>(v9122)
  t709 = extract<39:32>(v9122)
  t710 = extract<31:24>(v9122)
  t711 = extract<23:16>(v9122)
  t712 = extract<15:8>(v9122)
  t713 = extract<31:0>(v9149)
  t714 = (v9107 - v9082)
  t715 = extract<63:56>(v9238)
  t716 = extract<55:48>(v9238)
  t717 = extract<47:40>(v9238)
  t718 = extract<39:32>(v9238)
  t719 = extract<31:24>(v9238)
  t720 = extract<23:16>(v9238)
  t721 = extract<15:8>(v9238)
  t722 = extract<63:56>(v9251)
  t723 = extract<55:48>(v9251)
  t724 = extract<47:40>(v9251)
  t725 = extract<39:32>(v9251)
  t726 = extract<31:24>(v9251)
  t727 = extract<23:16>(v9251)
  t728 = extract<15:8>(v9251)
  t729 = extract<63:56>(v9264)
  t730 = extract<55:48>(v9264)
  t731 = extract<47:40>(v9264)
  t732 = extract<39:32>(v9264)
  t733 = extract<31:24>(v9264)
  t734 = extract<23:16>(v9264)
  t735 = extract<15:8>(v9264)
  t736 = extract<63:56>(v9277)
  t737 = extract<55:48>(v9277)
  t738 = extract<47:40>(v9277)
  t739 = extract<39:32>(v9277)
  t740 = extract<31:24>(v9277)
  t741 = extract<23:16>(v9277)
  t742 = extract<15:8>(v9277)
  t743 = extract<63:56>(v9290)
  t744 = extract<55:48>(v9290)
  t745 = extract<47:40>(v9290)
  t746 = extract<39:32>(v9290)
  t747 = extract<31:24>(v9290)
  t748 = extract<23:16>(v9290)
  t749 = extract<15:8>(v9290)
  t750 = (v9028 + extract<31:0>(v9070))
  t751 = -(v9305)
  t752 = (v9314 & 0x7ffffff)
  t753 = (extract<31:0>(v9337) & extract<31:0>(v9070))
  t754 = (v9339 | extract<31:0>(v9303))
  t755 = (v9347 + v9158)
  t756 = (v9364 - v9355)
  t757 = extract<63:56>(v9447)
  t758 = extract<55:48>(v9447)
  t759 = extract<47:40>(v9447)
  t760 = extract<39:32>(v9447)
  t761 = extract<31:24>(v9447)
  t762 = extract<23:16>(v9447)
  t763 = extract<15:8>(v9447)
  t764 = extract<63:56>(v9528)
  t765 = extract<55:48>(v9528)
  t766 = extract<47:40>(v9528)
  t767 = extract<39:32>(v9528)
  t768 = extract<31:24>(v9528)
  t769 = extract<23:16>(v9528)
  t770 = extract<15:8>(v9528)
  t771 = extract<63:56>(v9557)
  t772 = extract<55:48>(v9557)
  t773 = extract<47:40>(v9557)
  t774 = extract<39:32>(v9557)
  t775 = extract<31:24>(v9557)
  t776 = extract<23:16>(v9557)
  t777 = extract<15:8>(v9557)
  t778 = extract<63:56>(v9586)
  t779 = extract<55:48>(v9586)
  t780 = extract<47:40>(v9586)
  t781 = extract<39:32>(v9586)
  t782 = extract<31:24>(v9586)
  t783 = extract<23:16>(v9586)
  t784 = extract<15:8>(v9586)
  t785 = (extract<31:0>(v9605) | 0x6f8a19b3)
  t786 = extract<63:56>(v9818)
  t787 = extract<55:48>(v9818)
  t788 = extract<47:40>(v9818)
  t789 = extract<39:32>(v9818)
  t790 = extract<31:24>(v9818)
  t791 = extract<23:16>(v9818)
  t792 = extract<15:8>(v9818)
  t793 = extract<63:56>(v9911)
  t794 = extract<55:48>(v9911)
  t795 = extract<47:40>(v9911)
  t796 = extract<39:32>(v9911)
  t797 = extract<31:24>(v9911)
  t798 = extract<23:16>(v9911)
  t799 = extract<15:8>(v9911)
  t800 = extract<63:56>(v9940)
  t801 = extract<55:48>(v9940)
  t802 = extract<47:40>(v9940)
  t803 = extract<39:32>(v9940)
  t804 = extract<31:24>(v9940)
  t805 = extract<23:16>(v9940)
  t806 = extract<15:8>(v9940)
  t807 = extract<63:56>(v10207)
  t808 = extract<55:48>(v10207)
  t809 = extract<47:40>(v10207)
  t810 = extract<39:32>(v10207)
  t811 = extract<31:24>(v10207)
  t812 = extract<23:16>(v10207)
  t813 = extract<15:8>(v10207)
  t814 = extract<63:56>(v10215)
  t815 = extract<55:48>(v10215)
  t816 = extract<47:40>(v10215)
  t817 = extract<39:32>(v10215)
  t818 = extract<31:24>(v10215)
  t819 = extract<23:16>(v10215)
  t820 = extract<15:8>(v10215)
  t821 = extract<63:56>(v10247)
  t822 = extract<55:48>(v10247)
  t823 = extract<47:40>(v10247)
  t824 = extract<39:32>(v10247)
  t825 = extract<31:24>(v10247)
  t826 = extract<23:16>(v10247)
  t827 = extract<15:8>(v10247)
  t828 = extract<63:56>(v10245)
  t829 = extract<55:48>(v10245)
  t830 = extract<47:40>(v10245)
  t831 = extract<39:32>(v10245)
  t832 = extract<31:24>(v10245)
  t833 = extract<23:16>(v10245)
  t834 = extract<15:8>(v10245)
  t835 = extract<7:0>(v10393)
  t836 = (0x2 * extract<7:0>(v10393))
  t837 = (0x3 * extract<7:0>(v10393))
  t838 = (0x4 * extract<7:0>(v10393))
  t839 = (0x5 * extract<7:0>(v10393))
  t840 = (0x6 * extract<7:0>(v10393))
  t841 = (0x7 * extract<7:0>(v10393))
  t842 = (0x8 * extract<7:0>(v10393))
  t843 = (0x9 * extract<7:0>(v10393))
  t844 = (0xa * extract<7:0>(v10393))
  t845 = (0xb * extract<7:0>(v10393))
  t846 = (0xc * extract<7:0>(v10393))
  t847 = (0xd * extract<7:0>(v10393))
  t848 = (0xe * extract<7:0>(v10393))
  t849 = (0xf * extract<7:0>(v10393))
  t850 = (0x10 * extract<7:0>(v10393))
  t851 = (0x11 * extract<7:0>(v10393))
  t852 = (0x12 * extract<7:0>(v10393))
  t853 = (0x13 * extract<7:0>(v10393))
  t854 = (0x14 * extract<7:0>(v10393))
  t855 = (0x15 * extract<7:0>(v10393))
  t856 = (0x16 * extract<7:0>(v10393))
  t857 = (0x17 * extract<7:0>(v10393))
  t858 = (0x18 * extract<7:0>(v10393))
  t859 = (0x19 * extract<7:0>(v10393))
  t860 = (0x1a * extract<7:0>(v10393))
  t861 = (0x1b * extract<7:0>(v10393))
  t862 = (0x1c * extract<7:0>(v10393))
  t863 = (0x1d * extract<7:0>(v10393))
  t864 = (0x1e * extract<7:0>(v10393))
  t865 = (0x1f * extract<7:0>(v10393))
  t866 = (0x20 * extract<7:0>(v10393))
  t867 = (0x21 * extract<7:0>(v10393))
  t868 = (0x22 * extract<7:0>(v10393))
  t869 = (0x23 * extract<7:0>(v10393))
  t870 = (0x24 * extract<7:0>(v10393))
  t871 = (0x25 * extract<7:0>(v10393))
  t872 = (0x26 * extract<7:0>(v10393))
  t873 = (0x27 * extract<7:0>(v10393))
  t874 = (0x28 * extract<7:0>(v10393))
  t875 = (0x29 * extract<7:0>(v10393))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141851b07: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140c8b5b4: mov rbp, rsp
    rbp = v2770;

    // 0x140c8b5be: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x140c8b5c6: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x140c8b63c: mov rsi, rcx
    rsi = v2906;

    // 0x140c8b656: add r15, rdi
    r15 = v2938;

    // 0x140c8b675: mov r14, r9
    r14 = v2972;

    // 0x140c8b683: mov r13, rdi
    r13 = v2993;

    // 0x140c8b6a7: mov rsi, rax
    rsi = v3026;

    // 0x140c8b6d4: imul rax, r8
    rax = v3064;

    // 0x140c8b6ed: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x140c8b704: add r9, rdi
    r9 = v3016;

    // 0x140c8b720: mov r9, qword ptr [r12]
    r9 = v2710;

    // 0x140c8b72b: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140c8b734: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140c8b73d: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140c8b746: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140c8b752: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140c8b761: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140c8b770: mov eax, dword ptr [r12 + 0x100]
    rax = t1;

    // 0x140c8b77b: mov r10, qword ptr [r12 + 0x120]
    r10 = v2057;

    // 0x140c8b78a: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140c8b799: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140c8b7a8: mov r10, qword ptr [r12 + 0x170]
    r10 = v2049;

    // 0x140c8b7d4: mov r14, rcx
    r14 = v2906;

    // 0x140c8b7ee: add r10, r15
    r10 = v3371;

    // 0x140c8b80e: mov r14, rcx
    r14 = v2906;

    // 0x140c8b828: add r10, r15
    r10 = v3441;

    // 0x140c8b848: mov r14, rcx
    r14 = v2906;

    // 0x140c8b862: add r10, r15
    r10 = v3511;

    // 0x140c8b894: mov r13, r11
    r13 = v2792;

    // 0x140c8b8c8: mov r14, rcx
    r14 = v2906;

    // 0x140c8b8df: mov r8, rdx
    r8 = v2902;

    // 0x140c8b8f2: sub r14, r15
    r14 = v3656;

    // 0x140c8b90c: add r10, r15
    r10 = v3693;

    // 0x140c8b913: add r10, r12
    r10 = v3701;

    // 0x140c8b920: add r14, rdi
    r14 = v3016;

    // 0x140c8b928: mov r9, rsi
    r9 = v3034;

    // 0x140c8b936: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2972;

    // 0x140c8b93d: add r14, rsi
    r14 = v3753;

    // 0x140c8b940: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2993;

    // 0x140c8b9a3: mov r14, rcx
    r14 = v2906;

    // 0x140c8b9ca: sub r14, r15
    r14 = v3877;

    // 0x140c8b9dd: add r10, r15
    r10 = v3903;

    // 0x140c8b9e4: add r10, r12
    r10 = v3911;

    // 0x140c8b9f1: add r14, rdi
    r14 = v3016;

    // 0x140c8ba04: add r14, rsi
    r14 = v3753;

    // 0x140c8ba63: mov r14, rcx
    r14 = v2906;

    // 0x140c8ba8a: sub r14, r15
    r14 = v4081;

    // 0x140c8ba9d: add r10, r15
    r10 = v4107;

    // 0x140c8baa4: add r10, r12
    r10 = v4115;

    // 0x140c8bab1: add r14, rdi
    r14 = v3016;

    // 0x140c8bac4: mov r13, rsi
    r13 = v3753;

    // 0x140c8bac7: add r14, rsi
    r14 = v3753;

    // 0x140c8baca: mov r12, rdx
    r12 = v3763;

    // 0x140c8bb0f: mov r10, rdx
    r10 = v4231;

    // 0x140c8bb33: mov r10, rcx
    r10 = v2906;

    // 0x140c8bb5a: sub r10, r14
    r10 = v4310;

    // 0x140c8bb6d: add rdx, r14
    rdx = v4336;

    // 0x140c8bb74: add rdx, r15
    rdx = v4344;

    // 0x140c8bb7c: add r10, rdi
    r10 = v3016;

    // 0x140c8bb9a: mov rsi, rdi
    rsi = v4389;

    // 0x140c8bba5: mov r14, rax
    r14 = v3565;

    // 0x140c8bba8: add r10, r13
    r10 = v4165;

    // 0x140c8bbd8: mov rsi, rcx
    rsi = v2906;

    // 0x140c8bbeb: mov rax, r8
    rax = v3645;

    // 0x140c8bbf2: mov r8, r11
    r8 = v2792;

    // 0x140c8bbf8: add rdx, r10
    rdx = v4500;

    // 0x140c8bc05: mov edi, dword ptr [rbp - 0x28]
    rdi = t1;

    // 0x140c8bc18: mov rsi, rcx
    rsi = v2906;

    // 0x140c8bc2f: mov r11, rax
    r11 = v4492;

    // 0x140c8bc35: add rdx, r9
    rdx = v4562;

    // 0x140c8bc42: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3203;

    // 0x140c8bc57: mov rsi, rcx
    rsi = v2906;

    // 0x140c8bc71: mov rax, r8
    rax = v4498;

    // 0x140c8bc74: add rdx, r9
    rdx = v4626;

    // 0x140c8bc84: mov r10, rdi
    r10 = v4580;

    // 0x140c8bc94: mov rdx, rcx
    rdx = v2906;

    // 0x140c8bcbb: sub rdx, rsi
    rdx = v4697;

    // 0x140c8bcce: mov rdi, rax
    rdi = v4634;

    // 0x140c8bcd1: add r8, rsi
    r8 = v4723;

    // 0x140c8bcd8: add r8, r9
    r8 = v4733;

    // 0x140c8bd0c: sub rax, rdx
    rax = v4793;

    // 0x140c8bd1f: mov r9, rdi
    r9 = v4731;

    // 0x140c8bd29: add rsi, rdx
    rsi = v4819;

    // 0x140c8bd30: add rsi, rcx
    rsi = v4840;

    // 0x140c8bd40: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3076;

    // 0x140c8bd64: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2836;

    // 0x140c8bd6c: sub rax, rdx
    rax = v4898;

    // 0x140c8bd7c: add rdx, qword ptr [rbp - 0x20]
    rdx = v3103;

    // 0x140c8bd8b: add rdx, rcx
    rdx = v4930;

    // 0x140c8bdbf: mov r15, qword ptr [rbp - 0x38]
    r15 = v2866;

    // 0x140c8bdc3: imul rax, r15
    rax = v5000;

    // 0x140c8bdfb: sub rcx, rdx
    rcx = v5062;

    // 0x140c8be0e: add rax, rdx
    rax = v5088;

    // 0x140c8be22: add rcx, rdi
    rcx = v5106;

    // 0x140c8be36: mov rdi, r10
    rdi = v4653;

    // 0x140c8be39: xor rdi, rax
    rdi = t2;

    // 0x140c8be3c: imul rdi, rax
    rdi = t3;

    // 0x140c8be40: mov rcx, rdi
    rcx = v5148;

    // 0x140c8be43: shr rcx, 0x3c
    rcx = t4;

    // 0x140c8be47: mov rdx, rdi
    rdx = v5148;

    // 0x140c8be4a: shr rdx, 0x20
    rdx = t5;

    // 0x140c8be4e: shr rdx, cl
    rdx = t6;

    // 0x140c8be51: xor rdx, rdi
    rdx = t7;

    // 0x140c8be5e: mov r9, r10
    r9 = v4653;

    // 0x140c8be61: mov r14, r10
    r14 = v4653;

    // 0x140c8be64: xor r9, rdi
    r9 = t8;

    // 0x140c8be67: imul r9, rdi
    r9 = t9;

    // 0x140c8be6b: mov rcx, r9
    rcx = v5197;

    // 0x140c8be6e: shr rcx, 0x3c
    rcx = t10;

    // 0x140c8be72: mov r10, r9
    r10 = v5197;

    // 0x140c8be75: shr r10, 0x20
    r10 = t11;

    // 0x140c8be79: shr r10, cl
    r10 = t12;

    // 0x140c8be7c: imul rdx, rax
    rdx = t13;

    // 0x140c8be80: xor r10, r9
    r10 = t14;

    // 0x140c8be83: imul r10, rdi
    r10 = t15;

    // 0x140c8be87: mov r11, r10
    r11 = v5237;

    // 0x140c8be94: mov rdi, r14
    rdi = v5188;

    // 0x140c8be97: xor rdi, rax
    rdi = t16;

    // 0x140c8be9a: imul rdi, rax
    rdi = t17;

    // 0x140c8be9e: mov rcx, rdi
    rcx = v5254;

    // 0x140c8bea1: shr rcx, 0x3c
    rcx = t18;

    // 0x140c8bea5: mov r10, rdi
    r10 = v5254;

    // 0x140c8bea8: shr r10, 0x20
    r10 = t19;

    // 0x140c8beac: shr r10, cl
    r10 = t20;

    // 0x140c8beaf: xor r10, rdi
    r10 = t21;

    // 0x140c8beb2: imul r10, rax
    r10 = t22;

    // 0x140c8beb6: xor r10, rdx
    r10 = t23;

    // 0x140c8bec3: xor r9, r10
    r9 = t24;

    // 0x140c8bed0: mov rdi, r14
    rdi = v5188;

    // 0x140c8bed3: xor rdi, rax
    rdi = t25;

    // 0x140c8bed6: imul rdi, rax
    rdi = t26;

    // 0x140c8beda: mov rcx, rdi
    rcx = v5321;

    // 0x140c8bedd: shr rcx, 0x3c
    rcx = t27;

    // 0x140c8bee1: mov r10, rdi
    r10 = v5321;

    // 0x140c8bee4: shr r10, 0x20
    r10 = t28;

    // 0x140c8bee8: shr r10, cl
    r10 = t29;

    // 0x140c8beeb: xor r10, rdi
    r10 = t30;

    // 0x140c8beee: imul r10, rax
    r10 = t31;

    // 0x140c8bef2: xor r10, rdx
    r10 = t32;

    // 0x140c8beff: xor rcx, r10
    rcx = t33;

    // 0x140c8bf02: xor r11, rdx
    r11 = t34;

    // 0x140c8bf16: add rax, r11
    rax = t35;

    // 0x140c8bf1b: or rcx, r9
    rcx = t36;

    // 0x140c8bf1e: sete dil
    rdi = t37;

    // 0x140c8bf2c: mov r10, r14
    r10 = v5188;

    // 0x140c8bf2f: xor r10, r9
    r10 = t38;

    // 0x140c8bf32: imul r10, r9
    r10 = t39;

    // 0x140c8bf36: mov rcx, r10
    rcx = v5432;

    // 0x140c8bf39: shr rcx, 0x3c
    rcx = t40;

    // 0x140c8bf3d: mov r11, r10
    r11 = v5432;

    // 0x140c8bf40: shr r11, 0x20
    r11 = t41;

    // 0x140c8bf44: shr r11, cl
    r11 = t42;

    // 0x140c8bf47: xor r11, r10
    r11 = t43;

    // 0x140c8bf4a: imul r11, r9
    r11 = t44;

    // 0x140c8bf4e: xor r11, rdx
    r11 = t45;

    // 0x140c8bf63: sete cl
    rcx = t46;

    // 0x140c8bf66: and ecx, edi
    rcx = t47;

    // 0x140c8bf68: mov r13, rcx
    r13 = v5494;

    // 0x140c8bf7c: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3242;

    // 0x140c8bf83: mov rdx, r14
    rdx = v5516;

    // 0x140c8bf86: xor rdx, r9
    rdx = v5514;

    // 0x140c8bf8d: mov rcx, rdx
    rcx = v5527;

    // 0x140c8bf94: mov rdi, rdx
    rdi = v5527;

    // 0x140c8bfab: mov r11, r14
    r11 = v5516;

    // 0x140c8bfae: xor r11, r10
    r11 = v5563;

    // 0x140c8bfb5: mov rcx, r11
    rcx = v5574;

    // 0x140c8bfbc: mov rdx, r11
    rdx = v5574;

    // 0x140c8bfd1: imul rax, r13
    rax = t48;

    // 0x140c8bfd5: mov r12, rbx
    r12 = v2794;

    // 0x140c8bff5: sub r9, rax
    r9 = t49;

    // 0x140c8bff8: imul r9, rcx
    r9 = v5659;

    // 0x140c8c01a: mov rbx, r14
    rbx = v5516;

    // 0x140c8c01d: mov r11, r14
    r11 = v5516;

    // 0x140c8c020: xor r11, rdi
    r11 = v5691;

    // 0x140c8c027: mov rcx, r11
    rcx = v5704;

    // 0x140c8c02e: mov r14, r11
    r14 = v5704;

    // 0x140c8c035: shr r14, cl
    r14 = v5719;

    // 0x140c8c064: mov r11, rbx
    r11 = v5693;

    // 0x140c8c067: xor r11, r10
    r11 = v5773;

    // 0x140c8c06e: mov rcx, r11
    rcx = v5784;

    // 0x140c8c075: mov r14, r11
    r14 = v5784;

    // 0x140c8c0be: mov r11, rdi
    r11 = v5873;

    // 0x140c8c0cf: mov r8, rbx
    r8 = v5693;

    // 0x140c8c0d2: xor r8, rdi
    r8 = v5893;

    // 0x140c8c0d9: mov rcx, r8
    rcx = v5904;

    // 0x140c8c0e0: mov r10, r8
    r10 = v5904;

    // 0x140c8c0f4: add r9, rax
    r9 = t50;

    // 0x140c8c0f7: sub r10, r9
    r10 = t51;

    // 0x140c8c104: add rdx, r10
    rdx = t52;

    // 0x140c8c115: mov r13, qword ptr [rbp - 0x10]
    r13 = v3216;

    // 0x140c8c119: mov r8, r13
    r8 = v5983;

    // 0x140c8c11c: xor r8, rax
    r8 = t53;

    // 0x140c8c11f: imul r8, rax
    r8 = t54;

    // 0x140c8c123: mov rcx, r8
    rcx = v5994;

    // 0x140c8c126: shr rcx, 0x3c
    rcx = t55;

    // 0x140c8c12a: mov rdi, r8
    rdi = v5994;

    // 0x140c8c12d: shr rdi, 0x20
    rdi = t56;

    // 0x140c8c131: shr rdi, cl
    rdi = t57;

    // 0x140c8c134: add rdx, r9
    rdx = v5951;

    // 0x140c8c137: xor rdi, r8
    rdi = t58;

    // 0x140c8c13a: imul rdi, rax
    rdi = t59;

    // 0x140c8c148: mov r9, r13
    r9 = v5983;

    // 0x140c8c14b: xor r9, r8
    r9 = t60;

    // 0x140c8c14e: imul r9, r8
    r9 = t61;

    // 0x140c8c152: mov rcx, r9
    rcx = v6053;

    // 0x140c8c155: shr rcx, 0x3c
    rcx = t62;

    // 0x140c8c159: mov rax, r9
    rax = v6053;

    // 0x140c8c15c: shr rax, 0x20
    rax = t63;

    // 0x140c8c160: shr rax, cl
    rax = t64;

    // 0x140c8c163: xor rax, r9
    rax = t65;

    // 0x140c8c166: imul rax, r8
    rax = t66;

    // 0x140c8c16a: xor rdi, rax
    rdi = t67;

    // 0x140c8c177: xor rcx, rdi
    rcx = t68;

    // 0x140c8c17a: mov r11, rcx
    r11 = v6102;

    // 0x140c8c18e: mov r9, r13
    r9 = v5983;

    // 0x140c8c191: xor r9, r8
    r9 = t69;

    // 0x140c8c194: imul r9, r8
    r9 = t70;

    // 0x140c8c198: mov rcx, r9
    rcx = v6133;

    // 0x140c8c19b: shr rcx, 0x3c
    rcx = t71;

    // 0x140c8c19f: mov rdi, r9
    rdi = v6133;

    // 0x140c8c1a2: shr rdi, 0x20
    rdi = t72;

    // 0x140c8c1a6: shr rdi, cl
    rdi = t73;

    // 0x140c8c1a9: xor rdi, r9
    rdi = t74;

    // 0x140c8c1ac: imul rdi, r8
    rdi = t75;

    // 0x140c8c1b0: xor rdi, rax
    rdi = t76;

    // 0x140c8c1bd: mov r9, r13
    r9 = v5983;

    // 0x140c8c1c0: xor r9, r8
    r9 = t77;

    // 0x140c8c1c3: imul r9, r8
    r9 = t78;

    // 0x140c8c1c7: mov rcx, r9
    rcx = v6191;

    // 0x140c8c1ca: shr rcx, 0x3c
    rcx = t79;

    // 0x140c8c1ce: mov r10, r9
    r10 = v6191;

    // 0x140c8c1d1: shr r10, 0x20
    r10 = t80;

    // 0x140c8c1d5: shr r10, cl
    r10 = t81;

    // 0x140c8c1e2: xor rcx, rdi
    rcx = t82;

    // 0x140c8c1e5: mov rbx, rcx
    rbx = v6222;

    // 0x140c8c1ef: xor r10, r9
    r10 = t83;

    // 0x140c8c1f2: imul r10, r8
    r10 = t84;

    // 0x140c8c1f6: xor r10, rax
    r10 = t85;

    // 0x140c8c203: xor rcx, r10
    rcx = t86;

    // 0x140c8c206: mov r10, rcx
    r10 = v6262;

    // 0x140c8c210: mov r15, qword ptr [rbp - 0x70]
    r15 = v2836;

    // 0x140c8c21e: mov rdi, rdx
    rdi = v6023;

    // 0x140c8c221: neg rdi
    rdi = t87;

    // 0x140c8c22e: sub r8, rdx
    r8 = t88;

    // 0x140c8c23c: mov rcx, rbx
    rcx = v6229;

    // 0x140c8c23f: or rcx, r11
    rcx = t89;

    // 0x140c8c245: or rcx, r10
    rcx = t90;

    // 0x140c8c248: sete r9b
    r9 = t91;

    // 0x140c8c24c: mov rbx, r9
    rbx = v6364;

    // 0x140c8c260: mov r10, r13
    r10 = v5983;

    // 0x140c8c263: xor r10, r9
    r10 = t92;

    // 0x140c8c266: imul r10, r9
    r10 = t93;

    // 0x140c8c26a: mov rcx, r10
    rcx = v6390;

    // 0x140c8c26d: shr rcx, 0x3c
    rcx = t94;

    // 0x140c8c271: mov r11, r10
    r11 = v6390;

    // 0x140c8c274: shr r11, 0x20
    r11 = t95;

    // 0x140c8c278: shr r11, cl
    r11 = t96;

    // 0x140c8c289: xor r11, r10
    r11 = t97;

    // 0x140c8c28c: imul r11, r9
    r11 = t98;

    // 0x140c8c290: xor r11, rax
    r11 = t99;

    // 0x140c8c29a: mov ecx, ebx
    rcx = t100;

    // 0x140c8c2a3: mov r9, rdi
    r9 = v6306;

    // 0x140c8c2a6: sub r9, r8
    r9 = v6473;

    // 0x140c8c2b3: add rax, r11
    rax = t101;

    // 0x140c8c2b6: add rax, r9
    rax = t102;

    // 0x140c8c2bd: add r8, rax
    r8 = v6501;

    // 0x140c8c2c0: sub rdi, r8
    rdi = v6306;

    // 0x140c8c2cd: add rsi, rdi
    rsi = t103;

    // 0x140c8c2da: mov r11, r13
    r11 = v6421;

    // 0x140c8c2dd: xor r11, r10
    r11 = v6531;

    // 0x140c8c2e4: mov rcx, r11
    rcx = v6542;

    // 0x140c8c2eb: mov rdi, r11
    rdi = v6542;

    // 0x140c8c2ff: mov r15, r13
    r15 = v6421;

    // 0x140c8c302: xor r15, rbx
    r15 = v6571;

    // 0x140c8c309: mov rcx, r15
    rcx = v6582;

    // 0x140c8c310: mov r14, r15
    r14 = v6582;

    // 0x140c8c328: mov r12, qword ptr [rbp - 0xb0]
    r12 = v4418;

    // 0x140c8c365: mov r10, r13
    r10 = v6421;

    // 0x140c8c368: xor r10, rdi
    r10 = v6684;

    // 0x140c8c36f: mov rcx, r10
    rcx = v6695;

    // 0x140c8c376: mov r11, r10
    r11 = v6695;

    // 0x140c8c3ae: mov r10, r13
    r10 = v6421;

    // 0x140c8c3b8: xor r10, rbx
    r10 = v6772;

    // 0x140c8c3bf: mov rcx, r10
    rcx = v6794;

    // 0x140c8c3c6: mov r11, r10
    r11 = v6794;

    // 0x140c8c409: xor r13, rdi
    r13 = v6885;

    // 0x140c8c410: mov rcx, r13
    rcx = v6894;

    // 0x140c8c417: mov r11, r13
    r11 = v6894;

    // 0x140c8c432: sub r9, rax
    r9 = v6475;

    // 0x140c8c435: sub r9, rsi
    r9 = v6952;

    // 0x140c8c445: add rax, r9
    rax = t104;

    // 0x140c8c448: add rdx, qword ptr [rbp - 0xd8]
    rdx = t105;

    // 0x140c8c44f: add rdx, r8
    rdx = v6986;

    // 0x140c8c452: add rdx, rsi
    rdx = v6994;

    // 0x140c8c45f: add rcx, rdx
    rcx = t106;

    // 0x140c8c473: add rcx, rax
    rcx = v7012;

    // 0x140c8c47d: mov r14, qword ptr [rbp - 0x10]
    r14 = v3216;

    // 0x140c8c481: mov eax, r14d
    rax = t107;

    // 0x140c8c484: and eax, 0x2b6d4
    rax = t108;

    // 0x140c8c489: add eax, eax
    rax = t109;

    // 0x140c8c490: lea edx, [r14 + rcx]
    rdx = t110;

    // 0x140c8c49a: and edx, r9d
    rdx = t111;

    // 0x140c8c49d: neg eax
    rax = t112;

    // 0x140c8c49f: lea r8d, [r14 + rax]
    r8 = t113;

    // 0x140c8c4a3: add r8d, 0x12b6d4
    r8 = t114;

    // 0x140c8c4aa: and r8d, r9d
    r8 = t115;

    // 0x140c8c4ad: mov rax, r14
    rax = v7063;

    // 0x140c8c4b0: shr rax, 0x15
    rax = t116;

    // 0x140c8c4b8: mov r10, r14
    r10 = v7063;

    // 0x140c8c4bb: shr r10, 0x14
    r10 = t117;

    // 0x140c8c4bf: and r10d, 0x81063
    r10 = t118;

    // 0x140c8c4cb: setb r15b
    r15 = t119;

    // 0x140c8c4d5: seta r11b
    r11 = t120;

    // 0x140c8c4d9: add eax, r15d
    rax = t121;

    // 0x140c8c4e1: lea esi, [rax + rdx]
    rsi = t122;

    // 0x140c8c4e4: mov ecx, esi
    rcx = t122;

    // 0x140c8c4e6: sub esi, r10d
    rsi = t123;

    // 0x140c8c4e9: sub esi, r11d
    rsi = t124;

    // 0x140c8c4ec: mov r12d, esi
    r12 = t124;

    // 0x140c8c4ef: shl rsi, 0x15
    rsi = t125;

    // 0x140c8c4f3: or r8, rsi
    r8 = t126;

    // 0x140c8c4f6: and ecx, r9d
    rcx = t127;

    // 0x140c8c4f9: and r12d, r9d
    r12 = t128;

    // 0x140c8c4fc: mov r13, r14
    r13 = v7063;

    // 0x140c8c4ff: shr r13, 0x2a
    r13 = t129;

    // 0x140c8c503: shr r14, 0x29
    r14 = t130;

    // 0x140c8c507: and r14d, 0x943ab
    r14 = t131;

    // 0x140c8c512: setb dil
    rdi = t132;

    // 0x140c8c51d: sete sil
    rsi = t133;

    // 0x140c8c521: mov eax, esi
    rax = t134;

    // 0x140c8c523: and eax, r15d
    rax = t135;

    // 0x140c8c526: or eax, edi
    rax = t136;

    // 0x140c8c52d: seta bl
    rbx = t137;

    // 0x140c8c530: add r10d, r11d
    r10 = t138;

    // 0x140c8c533: neg r10d
    r10 = t139;

    // 0x140c8c53f: sete dl
    rdx = t140;

    // 0x140c8c542: add eax, r13d
    rax = t141;

    // 0x140c8c54f: and r10, r8
    r10 = t142;

    // 0x140c8c552: mov r8d, edx
    r8 = t143;

    // 0x140c8c555: and r8d, r11d
    r8 = t144;

    // 0x140c8c558: or r8d, ebx
    r8 = t145;

    // 0x140c8c561: lea r13d, [rax + r12]
    r13 = t146;

    // 0x140c8c565: mov ecx, r13d
    rcx = t146;

    // 0x140c8c568: and ecx, r9d
    rcx = t147;

    // 0x140c8c56b: sub r13d, r14d
    r13 = t148;

    // 0x140c8c56e: sub r13d, r8d
    r13 = t149;

    // 0x140c8c571: and r9d, r13d
    r9 = t150;

    // 0x140c8c574: shl r13, 0x2a
    r13 = t151;

    // 0x140c8c578: or r10, r13
    r10 = t152;

    // 0x140c8c57b: mov r13, qword ptr [rbp - 0x10]
    r13 = v3216;

    // 0x140c8c57f: shr r13, 0x3f
    r13 = t153;

    // 0x140c8c586: setb r12b
    r12 = t154;

    // 0x140c8c58a: and sil, r15b
    rsi = t155;

    // 0x140c8c58d: or dil, sil
    rdi = t156;

    // 0x140c8c595: sete al
    rax = t157;

    // 0x140c8c598: and al, dil
    rax = t158;

    // 0x140c8c59b: or al, r12b
    rax = t159;

    // 0x140c8c59e: xor al, r13b
    rax = t160;

    // 0x140c8c5a4: seta cl
    rcx = t161;

    // 0x140c8c5a7: and dl, r11b
    rdx = t162;

    // 0x140c8c5aa: or bl, dl
    rbx = t163;

    // 0x140c8c5ac: add r8d, r14d
    r8 = t164;

    // 0x140c8c5af: neg r8d
    r8 = t165;

    // 0x140c8c5b9: sete dl
    rdx = t166;

    // 0x140c8c5bc: and dl, bl
    rdx = t167;

    // 0x140c8c5be: or dl, cl
    rdx = t168;

    // 0x140c8c5c0: xor dl, al
    rdx = t169;

    // 0x140c8c5c2: movzx eax, dl
    rax = t170;

    // 0x140c8c5c5: shl rax, 0x3f
    rax = t171;

    // 0x140c8c5c9: btr r10, 0x3f
    r10 = t172;

    // 0x140c8c5ce: or r10, rax
    r10 = t173;

    // 0x140c8c5d1: mov rax, qword ptr [rbp - 0x40]
    rax = v5622;

    // 0x140c8c5dd: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5850;

    // 0x140c8c5e4: mov r12, qword ptr [rbp - 0x68]
    r12 = v5873;

    // 0x140c8c5e8: or r12, qword ptr [rbp - 0x30]
    r12 = v5639;

    // 0x140c8c5ec: sub rdx, r10
    rdx = t174;

    // 0x140c8c5ef: imul rdx, r12
    rdx = v7678;

    // 0x140c8c5f8: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3216;

    // 0x140c8c5fc: mov ecx, edi
    rcx = t175;

    // 0x140c8c5fe: and ecx, esi
    rcx = t176;

    // 0x140c8c600: add ecx, ecx
    rcx = t177;

    // 0x140c8c602: lea ebx, [rdi + rsi]
    rbx = t178;

    // 0x140c8c60a: and ebx, eax
    rbx = t179;

    // 0x140c8c60c: neg ecx
    rcx = t180;

    // 0x140c8c60e: add ecx, edi
    rcx = t181;

    // 0x140c8c610: add ecx, 0x1bfe22
    rcx = t182;

    // 0x140c8c616: and ecx, eax
    rcx = t183;

    // 0x140c8c618: mov r8, rdi
    r8 = v7692;

    // 0x140c8c61b: mov r11, rdi
    r11 = v7692;

    // 0x140c8c61e: shr r8, 0x16
    r8 = t184;

    // 0x140c8c622: mov r14, qword ptr [rbp - 0x48]
    r14 = v7131;

    // 0x140c8c626: and r14d, 0x299096
    r14 = t185;

    // 0x140c8c631: setb dil
    rdi = t186;

    // 0x140c8c639: seta sil
    rsi = t187;

    // 0x140c8c63d: add r8d, edi
    r8 = t188;

    // 0x140c8c646: lea r9d, [r8 + r13]
    r9 = t189;

    // 0x140c8c64a: mov ebx, r9d
    rbx = t189;

    // 0x140c8c64d: and ebx, eax
    rbx = t190;

    // 0x140c8c64f: sub r9d, r14d
    r9 = t191;

    // 0x140c8c652: sub r9d, esi
    r9 = t192;

    // 0x140c8c655: and eax, r9d
    rax = t193;

    // 0x140c8c658: shl r9, 0x16
    r9 = t194;

    // 0x140c8c65c: or rcx, r9
    rcx = t195;

    // 0x140c8c65f: mov r9, r11
    r9 = v7764;

    // 0x140c8c662: shr r9, 0x2c
    r9 = t196;

    // 0x140c8c666: shr r11, 0x2b
    r11 = t197;

    // 0x140c8c66a: and r11d, 0xd0fea
    r11 = t198;

    // 0x140c8c67b: sete r15b
    r15 = t199;

    // 0x140c8c67f: and r15d, edi
    r15 = t200;

    // 0x140c8c687: setb dil
    rdi = t201;

    // 0x140c8c68b: or edi, r15d
    rdi = t202;

    // 0x140c8c693: seta r8b
    r8 = t203;

    // 0x140c8c697: or r14d, esi
    r14 = t204;

    // 0x140c8c69a: neg r14d
    r14 = t205;

    // 0x140c8c6a6: sete al
    rax = t206;

    // 0x140c8c6a9: and eax, esi
    rax = t207;

    // 0x140c8c6ab: or eax, r8d
    rax = t208;

    // 0x140c8c6ae: or eax, r11d
    rax = t209;

    // 0x140c8c6b1: add edi, r9d
    rdi = t210;

    // 0x140c8c6b4: sub edi, eax
    rdi = t211;

    // 0x140c8c6c0: and rax, rcx
    rax = t212;

    // 0x140c8c6c3: add edi, 0xe87f5
    rdi = t213;

    // 0x140c8c6c9: shl rdi, 0x2c
    rdi = t214;

    // 0x140c8c6cd: add rdx, r10
    rdx = t215;

    // 0x140c8c6d0: sub rax, rdx
    rax = t216;

    // 0x140c8c6d3: add rax, rdi
    rax = t217;

    // 0x140c8c6d6: mov r8, qword ptr [rbp - 0x28]
    r8 = v6324;

    // 0x140c8c6de: add rax, rdx
    rax = v8071;

    // 0x140c8c6e1: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5622;

    // 0x140c8c6eb: mov r15, qword ptr [rbp - 0x38]
    r15 = v5850;

    // 0x140c8c6ef: mov rdx, r15
    rdx = v8126;

    // 0x140c8c6f5: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3177;

    // 0x140c8c6f9: sub rcx, rax
    rcx = t218;

    // 0x140c8c6fc: mov r9, qword ptr [rbp - 0x60]
    r9 = v6455;

    // 0x140c8c704: sub rdx, rax
    rdx = t219;

    // 0x140c8c707: sub rdx, rcx
    rdx = v8153;

    // 0x140c8c70a: add rcx, rax
    rcx = v8101;

    // 0x140c8c70d: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v7022;

    // 0x140c8c714: mov rax, rbx
    rax = v8177;

    // 0x140c8c717: mov r11, qword ptr [rbp - 0xa8]
    r11 = v6644;

    // 0x140c8c71e: or rax, r11
    rax = v8181;

    // 0x140c8c725: mov r14, rax
    r14 = v8183;

    // 0x140c8c728: add rcx, rdx
    rcx = v8169;

    // 0x140c8c72f: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v6262;

    // 0x140c8c736: or rcx, qword ptr [rbp - 0x100]
    rcx = t220;

    // 0x140c8c73d: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3190;

    // 0x140c8c741: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3278;

    // 0x140c8c748: sub rdi, rsi
    rdi = t221;

    // 0x140c8c753: or rcx, qword ptr [rbp - 0x108]
    rcx = t222;

    // 0x140c8c75a: setne cl
    rcx = t223;

    // 0x140c8c75d: or cl, dl
    rcx = t224;

    // 0x140c8c75f: and cl, al
    rcx = t225;

    // 0x140c8c761: movzx eax, cl
    rax = t226;

    // 0x140c8c764: and r12d, eax
    r12 = t227;

    // 0x140c8c76b: or r12, r14
    r12 = v8275;

    // 0x140c8c772: mov rax, rdi
    rax = v8228;

    // 0x140c8c775: imul rax, r12
    rax = t228;

    // 0x140c8c779: add rax, rsi
    rax = t229;

    // 0x140c8c783: mov rax, qword ptr [rbp - 0x18]
    rax = v3203;

    // 0x140c8c787: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4231;

    // 0x140c8c78b: sub rcx, rax
    rcx = t230;

    // 0x140c8c792: add rcx, rax
    rcx = v8336;

    // 0x140c8c799: or r11, r8
    r11 = v8095;

    // 0x140c8c79c: or r11, qword ptr [rbp - 0x30]
    r11 = v5639;

    // 0x140c8c7a0: or r11, qword ptr [rbp - 0x68]
    r11 = v8378;

    // 0x140c8c7a4: or r11, r9
    r11 = v8385;

    // 0x140c8c7a7: or r11, rbx
    r11 = v8392;

    // 0x140c8c7ae: mov rax, qword ptr [rbp - 0x10]
    rax = v3216;

    // 0x140c8c7b2: sub rax, r10
    rax = t231;

    // 0x140c8c7b5: imul rax, r11
    rax = v8419;

    // 0x140c8c7b9: add rax, r10
    rax = t232;

    // 0x140c8c7c0: mov rdx, r15
    rdx = v8126;

    // 0x140c8c7c5: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3291;

    // 0x140c8c7cc: or eax, r11d
    rax = t233;

    // 0x140c8c7cf: lea r13d, [r15 + r11]
    r13 = t234;

    // 0x140c8c7d3: mov r12d, r13d
    r12 = t234;

    // 0x140c8c7e6: mov ecx, r13d
    rcx = t234;

    // 0x140c8c7e9: and ecx, edi
    rcx = t235;

    // 0x140c8c7ee: mov r14, r11
    r14 = v8454;

    // 0x140c8c7f1: shr r14, 0x19
    r14 = t236;

    // 0x140c8c7f5: mov r10, r15
    r10 = v8126;

    // 0x140c8c802: lea esi, [rdx + r14]
    rsi = t237;

    // 0x140c8c806: or edx, r14d
    rdx = t238;

    // 0x140c8c80e: seta r15b
    r15 = t239;

    // 0x140c8c817: seta bl
    rbx = t240;

    // 0x140c8c81a: add esi, r15d
    rsi = t241;

    // 0x140c8c81d: mov ecx, esi
    rcx = t241;

    // 0x140c8c81f: and ecx, edi
    rcx = t242;

    // 0x140c8c821: sub esi, edx
    rsi = t243;

    // 0x140c8c823: sub esi, ebx
    rsi = t244;

    // 0x140c8c825: and edi, esi
    rdi = t245;

    // 0x140c8c827: shl rsi, 0x19
    rsi = t246;

    // 0x140c8c82b: or r12, rsi
    r12 = v8633;

    // 0x140c8c832: mov rsi, r11
    rsi = v8454;

    // 0x140c8c835: shr rsi, 0x32
    rsi = t247;

    // 0x140c8c83c: or r9d, esi
    r9 = t248;

    // 0x140c8c844: seta al
    rax = t249;

    // 0x140c8c847: add r14d, r15d
    r14 = t250;

    // 0x140c8c854: sete r8b
    r8 = t251;

    // 0x140c8c858: and r8d, r15d
    r8 = t252;

    // 0x140c8c85b: or r8d, eax
    r8 = t253;

    // 0x140c8c862: seta al
    rax = t254;

    // 0x140c8c86f: mov rdi, qword ptr [rbp - 0x150]
    rdi = v4953;

    // 0x140c8c876: mov r14, qword ptr [rbp - 0x140]
    r14 = v5118;

    // 0x140c8c881: add edx, ebx
    rdx = t255;

    // 0x140c8c883: neg edx
    rdx = t256;

    // 0x140c8c88d: sete cl
    rcx = t257;

    // 0x140c8c890: and ecx, ebx
    rcx = t258;

    // 0x140c8c892: or ecx, eax
    rcx = t259;

    // 0x140c8c894: add ecx, r9d
    rcx = t260;

    // 0x140c8c897: add r10d, esi
    r10 = t261;

    // 0x140c8c89a: add r10d, r8d
    r10 = t262;

    // 0x140c8c89d: sub r10d, ecx
    r10 = t263;

    // 0x140c8c8aa: and rdx, r12
    rdx = t264;

    // 0x140c8c8ad: shl r10, 0x32
    r10 = t265;

    // 0x140c8c8b1: or rdx, r10
    rdx = t266;

    // 0x140c8c8c4: mov rax, qword ptr [rbp - 0x60]
    rax = v6455;

    // 0x140c8c8c8: or rax, qword ptr [rbp - 0x28]
    rax = v6324;

    // 0x140c8c8cc: mov sil, byte ptr [rbp - 0x20]
    rsi = t267;

    // 0x140c8c8d0: or sil, bl
    rsi = t267;

    // 0x140c8c8dd: or rcx, rax
    rcx = v8903;

    // 0x140c8c8e0: mov rax, qword ptr [rbp - 0x90]
    rax = v3229;

    // 0x140c8c8e7: sub rax, rdx
    rax = t268;

    // 0x140c8c8fa: mov eax, r11d
    rax = t269;

    // 0x140c8c8fd: and eax, edi
    rax = t270;

    // 0x140c8c8ff: and r13d, edi
    r13 = t271;

    // 0x140c8c902: mov r12, qword ptr [rbp - 0x18]
    r12 = v8469;

    // 0x140c8c909: mov rsi, r11
    rsi = v8454;

    // 0x140c8c90c: shr rsi, 0x1b
    rsi = t272;

    // 0x140c8c910: mov r15d, esi
    r15 = t273;

    // 0x140c8c913: and r15d, edi
    r15 = t274;

    // 0x140c8c916: mov r9, qword ptr [rbp - 0x38]
    r9 = v5850;

    // 0x140c8c91a: mov r10, r9
    r10 = v9014;

    // 0x140c8c921: lea r8d, [r10 + rsi]
    r8 = t275;

    // 0x140c8c925: or esi, r10d
    rsi = t276;

    // 0x140c8c934: mov rax, r12
    rax = v8987;

    // 0x140c8c93a: seta bl
    rbx = t277;

    // 0x140c8c93d: add r8d, r14d
    r8 = t275;

    // 0x140c8c940: mov ecx, r8d
    rcx = t275;

    // 0x140c8c943: and ecx, edi
    rcx = t278;

    // 0x140c8c948: sub r8d, ebx
    r8 = t279;

    // 0x140c8c94b: and edi, r8d
    rdi = t280;

    // 0x140c8c94e: shl r8, 0x1b
    r8 = t281;

    // 0x140c8c952: or rax, r8
    rax = v9115;

    // 0x140c8c959: mov r13, r9
    r13 = v9014;

    // 0x140c8c960: shr r11, 0x36
    r11 = t282;

    // 0x140c8c967: or eax, r11d
    rax = t283;

    // 0x140c8c990: mov r12, qword ptr [rbp - 0x178]
    r12 = v2673;

    // 0x140c8c997: mov r14, qword ptr [rbp - 0x110]
    r14 = v7044;

    // 0x140c8c9a2: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8196;

    // 0x140c8c9ab: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8317;

    // 0x140c8c9b7: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8352;

    // 0x140c8c9c0: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8431;

    // 0x140c8c9cc: seta r10b
    r10 = t284;

    // 0x140c8c9d0: add esi, ebx
    rsi = t285;

    // 0x140c8c9d2: neg esi
    rsi = t286;

    // 0x140c8c9dc: sete cl
    rcx = t287;

    // 0x140c8c9df: and ecx, ebx
    rcx = t288;

    // 0x140c8c9e1: or ecx, r10d
    rcx = t289;

    // 0x140c8c9e4: add ecx, eax
    rcx = t290;

    // 0x140c8c9e6: add r13d, r11d
    r13 = t291;

    // 0x140c8c9e9: add r13d, r8d
    r13 = t291;

    // 0x140c8c9ec: sub r13d, ecx
    r13 = t292;

    // 0x140c8c9f9: and rsi, qword ptr [rbp - 0x18]
    rsi = t293;

    // 0x140c8c9fd: shl r13, 0x36
    r13 = t294;

    // 0x140c8ca01: or rsi, r13
    rsi = t295;

    // 0x140c8ca04: mov rax, rsi
    rax = v9406;

    // 0x140c8ca07: sub rax, rdx
    rax = t296;

    // 0x140c8ca0a: mov rdi, qword ptr [rbp - 0x90]
    rdi = v8949;

    // 0x140c8ca11: sub rax, rdi
    rax = v9415;

    // 0x140c8ca14: mov r9, qword ptr [rbp - 0x48]
    r9 = v8194;

    // 0x140c8ca1c: add rax, rdi
    rax = v9423;

    // 0x140c8ca1f: add rax, rdx
    rax = v8867;

    // 0x140c8ca34: mov r8, qword ptr [rbp - 0x40]
    r8 = v5622;

    // 0x140c8ca3b: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3242;

    // 0x140c8ca5c: mov r11, qword ptr [rbp - 0x50]
    r11 = v8399;

    // 0x140c8ca60: imul rdx, r11
    rdx = v9497;

    // 0x140c8ca64: mov rdi, qword ptr [rbp - 0x148]
    rdi = v5494;

    // 0x140c8ca6b: or r11, rdi
    r11 = t297;

    // 0x140c8ca6e: imul r11, rcx
    r11 = t298;

    // 0x140c8ca7f: add rcx, r11
    rcx = t299;

    // 0x140c8ca97: imul rax, qword ptr [rbp - 0x180]
    rax = v3265;

    // 0x140c8caa7: mov rax, qword ptr [rbp - 0xc0]
    rax = v3291;

    // 0x140c8caae: sub rsi, rax
    rsi = t300;

    // 0x140c8cab5: add rsi, rax
    rsi = v9572;

    // 0x140c8cac0: mov rax, qword ptr [rbp - 0x130]
    rax = v6364;

    // 0x140c8cac7: or eax, r8d
    rax = t301;

    // 0x140c8cacd: mov rdx, rax
    rdx = v9615;

    // 0x140c8cad0: mov cl, byte ptr [rbp - 1]
    rcx = t302;

    // 0x140c8cad3: or cl, byte ptr [rbp - 2]
    rcx = t302;

    // 0x140c8cae4: or rax, rdx
    rax = v9622;

    // 0x140c8cae7: mov rsi, qword ptr [rbp - 0x188]
    rsi = v3145;

    // 0x140c8cb03: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4418;

    // 0x140c8cb12: mov r8, qword ptr [rbp - 0x120]
    r8 = v6759;

    // 0x140c8cb1f: mov rdx, qword ptr [rbp - 0x168]
    rdx = v4366;

    // 0x140c8cb26: sub rdx, rax
    rdx = v9718;

    // 0x140c8cb29: mov rcx, rsi
    rcx = v9667;

    // 0x140c8cb2c: mov rsi, qword ptr [rbp - 0x170]
    rsi = v4389;

    // 0x140c8cb33: sbb rsi, rcx
    rsi = v9730;

    // 0x140c8cb3e: add rax, qword ptr [rbp - 0xc8]
    rax = v2972;

    // 0x140c8cb4c: add rax, rdx
    rax = v9744;

    // 0x140c8cb62: mov rax, qword ptr [rbp - 0x198]
    rax = v3304;

    // 0x140c8cb69: mov rcx, qword ptr [rbp - 0x128]
    rcx = v6421;

    // 0x140c8cb70: sub rcx, rax
    rcx = t303;

    // 0x140c8cb73: imul rcx, qword ptr [rbp - 0x58]
    rcx = t304;

    // 0x140c8cb78: add rcx, rax
    rcx = t305;

    // 0x140c8cb83: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3164;

    // 0x140c8cb8a: mov rdx, qword ptr [rbp - 0x158]
    rdx = v5377;

    // 0x140c8cb91: lea rax, [rsi + rdx]
    rax = t306;

    // 0x140c8cb9f: sub rcx, rax
    rcx = t307;

    // 0x140c8cba2: mov r9, qword ptr [rbp - 0x60]
    r9 = v6455;

    // 0x140c8cbaa: add rdx, rcx
    rdx = v9839;

    // 0x140c8cbad: mov r8, qword ptr [rbp - 0x118]
    r8 = v6934;

    // 0x140c8cbb4: sub r8, rdx
    r8 = t308;

    // 0x140c8cbc1: add rdx, r8
    rdx = t309;

    // 0x140c8cbc4: add rcx, rax
    rcx = v9841;

    // 0x140c8cbd1: add rax, rcx
    rax = t310;

    // 0x140c8cbd4: mov r11, qword ptr [rbp - 0xa0]
    r11 = v7022;

    // 0x140c8cbdf: add rax, rdx
    rax = v9897;

    // 0x140c8cbf7: add rax, qword ptr [rbp - 0x138]
    rax = t311;

    // 0x140c8cc10: imul rax, rdi
    rax = t312;

    // 0x140c8cc1e: imul rdx, rdi
    rdx = t313;

    // 0x140c8cc2c: add rcx, rdx
    rcx = t314;

    // 0x140c8cc2f: imul rcx, qword ptr [rbp - 0x30]
    rcx = v9973;

    // 0x140c8cc34: sub rdx, rcx
    rdx = t315;

    // 0x140c8cc41: add rsi, rdx
    rsi = t316;

    // 0x140c8cc49: sub rdx, rsi
    rdx = v9985;

    // 0x140c8cc56: add rdi, rdx
    rdi = t317;

    // 0x140c8cc5e: sub rdx, rdi
    rdx = v10007;

    // 0x140c8cc6b: add r8, rdx
    r8 = t318;

    // 0x140c8cc72: sub rdx, r8
    rdx = v10029;

    // 0x140c8cc7f: add r9, rdx
    r9 = t319;

    // 0x140c8cc8a: sub rdx, r9
    rdx = v10051;

    // 0x140c8cc97: add r10, rdx
    r10 = t320;

    // 0x140c8cc9e: add rax, qword ptr [rbp - 0x160]
    rax = t321;

    // 0x140c8cca5: add rax, rcx
    rax = t322;

    // 0x140c8cca8: add rax, rsi
    rax = v10103;

    // 0x140c8ccab: add rax, rdi
    rax = v10111;

    // 0x140c8ccae: add rax, r8
    rax = v10119;

    // 0x140c8ccb1: add rax, r9
    rax = v10127;

    // 0x140c8ccb4: add rax, r10
    rax = v10135;

    // 0x140c8ccc1: add rcx, rax
    rcx = t323;

    // 0x140c8ccc4: add rcx, r14
    rcx = t324;

    // 0x140c8ccce: pop rbp
    rbp = v2057;

    // 0x14044e489: mov rsp, r12
    rsp = v9236;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9251;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9264;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9277;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9290;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9447;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9528;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9557;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9586;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9818;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10201;

    // 0x14014ff7b: mov rax, rcx
    rax = v10195;

    // 0x14014ff88: mov r10, rsi
    r10 = v10329;

    // 0x14014ff8b: imul r10, r8
    r10 = t325;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10337;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t326;

    // 0x14014ff96: mov rcx, r10
    rcx = v10337;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t327;

    // 0x14014ff9d: shr rbx, cl
    rbx = t328;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10251;

    // 0x14014ffa3: xor rbx, r10
    rbx = t329;

    // 0x14014ffa6: imul rbx, r8
    rbx = t330;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t331;

    // 0x14014ffad: shl rax, 0x30
    rax = t332;

    // 0x14014ffb1: or rax, r9
    rax = t333;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t334;

    // 0x14014ffc9: neg rcx
    rcx = t335;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t336;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t337;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t338;

    // 0x14014fff8: imul rdx, rbx
    rdx = t339;

    // 0x140150003: sub r9, rdx
    r9 = t340;

    // 0x140150006: mov rdx, rax
    rdx = v10393;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t341;
    *(uint8_t*)0x7fff001fee4e = t342;
    *(uint8_t*)0x7fff001fee4d = t343;
    *(uint8_t*)0x7fff001fee4c = t344;
    *(uint8_t*)0x7fff001fee4b = t345;
    *(uint8_t*)0x7fff001fee4a = t346;
    *(uint8_t*)0x7fff001fee49 = t347;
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
    *(uint8_t*)0x7fff001fee77 = t348;
    *(uint8_t*)0x7fff001fee76 = t349;
    *(uint8_t*)0x7fff001fee75 = t350;
    *(uint8_t*)0x7fff001fee74 = t351;
    *(uint8_t*)0x7fff001fee73 = t352;
    *(uint8_t*)0x7fff001fee72 = t353;
    *(uint8_t*)0x7fff001fee71 = t354;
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
    *(uint8_t*)0x7fff001fee97 = t355;
    *(uint8_t*)0x7fff001fee96 = t356;
    *(uint8_t*)0x7fff001fee95 = t357;
    *(uint8_t*)0x7fff001fee94 = t358;
    *(uint8_t*)0x7fff001fee93 = t359;
    *(uint8_t*)0x7fff001fee92 = t360;
    *(uint8_t*)0x7fff001fee91 = t361;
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
    *(uint8_t*)0x7fff001feecf = t362;
    *(uint8_t*)0x7fff001feece = t363;
    *(uint8_t*)0x7fff001feecd = t364;
    *(uint8_t*)0x7fff001feecc = t365;
    *(uint8_t*)0x7fff001feecb = t366;
    *(uint8_t*)0x7fff001feeca = t367;
    *(uint8_t*)0x7fff001feec9 = t368;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t369;
    *(uint8_t*)0x7fff001fee26 = t370;
    *(uint8_t*)0x7fff001fee25 = t371;
    *(uint8_t*)0x7fff001fee24 = t372;
    *(uint8_t*)0x7fff001fee23 = t373;
    *(uint8_t*)0x7fff001fee22 = t374;
    *(uint8_t*)0x7fff001fee21 = t375;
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
    *(uint8_t*)0x7fff001fef2f = t376;
    *(uint8_t*)0x7fff001fef2e = t377;
    *(uint8_t*)0x7fff001fef2d = t378;
    *(uint8_t*)0x7fff001fef2c = t379;
    *(uint8_t*)0x7fff001fef2b = t380;
    *(uint8_t*)0x7fff001fef2a = t381;
    *(uint8_t*)0x7fff001fef29 = t382;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t383;
    *(uint8_t*)0x7fff001fef3e = t384;
    *(uint8_t*)0x7fff001fef3d = t385;
    *(uint8_t*)0x7fff001fef3c = t386;
    *(uint8_t*)0x7fff001fef3b = t387;
    *(uint8_t*)0x7fff001fef3a = t388;
    *(uint8_t*)0x7fff001fef39 = t389;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t390;
    *(uint8_t*)0x7fff001fef46 = t391;
    *(uint8_t*)0x7fff001fef45 = t392;
    *(uint8_t*)0x7fff001fef44 = t393;
    *(uint8_t*)0x7fff001fef43 = t394;
    *(uint8_t*)0x7fff001fef42 = t395;
    *(uint8_t*)0x7fff001fef41 = t396;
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
    *(uint8_t*)0x7fff001fef67 = t397;
    *(uint8_t*)0x7fff001fef66 = t398;
    *(uint8_t*)0x7fff001fef65 = t399;
    *(uint8_t*)0x7fff001fef64 = t400;
    *(uint8_t*)0x7fff001fef63 = t401;
    *(uint8_t*)0x7fff001fef62 = t402;
    *(uint8_t*)0x7fff001fef61 = t403;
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
    *(uint8_t*)0x7fff001fef97 = t404;
    *(uint8_t*)0x7fff001fef96 = t405;
    *(uint8_t*)0x7fff001fef95 = t406;
    *(uint8_t*)0x7fff001fef94 = t407;
    *(uint8_t*)0x7fff001fef93 = t408;
    *(uint8_t*)0x7fff001fef92 = t409;
    *(uint8_t*)0x7fff001fef91 = t410;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t411;
    *(uint8_t*)0x7fff001fef9e = t412;
    *(uint8_t*)0x7fff001fef9d = t413;
    *(uint8_t*)0x7fff001fef9c = t414;
    *(uint8_t*)0x7fff001fef9b = t415;
    *(uint8_t*)0x7fff001fef9a = t416;
    *(uint8_t*)0x7fff001fef99 = t417;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t418;
    *(uint8_t*)0x7fff001fefb6 = t419;
    *(uint8_t*)0x7fff001fefb5 = t420;
    *(uint8_t*)0x7fff001fefb4 = t421;
    *(uint8_t*)0x7fff001fefb3 = t422;
    *(uint8_t*)0x7fff001fefb2 = t423;
    *(uint8_t*)0x7fff001fefb1 = t424;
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

    // 0x14046c2cd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141851b18: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141851b29: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140c8b5b3: push rbp
    *(uint8_t*)0x7fff001fee37 = t397;
    *(uint8_t*)0x7fff001fee36 = t398;
    *(uint8_t*)0x7fff001fee35 = t399;
    *(uint8_t*)0x7fff001fee34 = t400;
    *(uint8_t*)0x7fff001fee33 = t401;
    *(uint8_t*)0x7fff001fee32 = t402;
    *(uint8_t*)0x7fff001fee31 = t403;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140c8b5e5: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf16ba25bee41c1ab;

    // 0x140c8b5f8: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf16ba25bee41c1ac;

    // 0x140c8b5fe: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2836;

    // 0x140c8b60f: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x110950c2169ebce8;

    // 0x140c8b616: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v2866;

    // 0x140c8b624: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x110950c2169ebce7;

    // 0x140c8b62a: mov byte ptr [rbp - 4], al
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x140c8b678: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2972;

    // 0x140c8b686: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2993;

    // 0x140c8b6db: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3076;

    // 0x140c8b6f8: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x50;
    *(uint8_t*)0x7fff001fee16 = 0x93;
    *(uint8_t*)0x7fff001fee15 = 0x9a;
    *(uint8_t*)0x7fff001fee14 = 0xe0;
    *(uint8_t*)0x7fff001fee13 = 0x91;
    *(uint8_t*)0x7fff001fee12 = 0x1;
    *(uint8_t*)0x7fff001fee11 = 0x44;
    *(uint64_t*)0x7fff001fee10 = v3103;

    // 0x140c8b707: mov qword ptr [rbp - 0x190], r9
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3124;

    // 0x140c8b719: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3145;

    // 0x140c8b724: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x18;
    *(uint8_t*)0x7fff001fed5e = 0x39;
    *(uint8_t*)0x7fff001fed5d = 0x10;
    *(uint8_t*)0x7fff001fed5c = 0x62;
    *(uint8_t*)0x7fff001fed5b = 0xab;
    *(uint8_t*)0x7fff001fed5a = 0x5f;
    *(uint8_t*)0x7fff001fed59 = 0x3b;
    *(uint64_t*)0x7fff001fed58 = v3164;

    // 0x140c8b730: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t425;
    *(uint8_t*)0x7fff001fedb6 = t426;
    *(uint8_t*)0x7fff001fedb5 = t427;
    *(uint8_t*)0x7fff001fedb4 = t428;
    *(uint8_t*)0x7fff001fedb3 = t429;
    *(uint8_t*)0x7fff001fedb2 = t430;
    *(uint8_t*)0x7fff001fedb1 = t431;
    *(uint64_t*)0x7fff001fedb0 = v3177;

    // 0x140c8b739: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t432;
    *(uint8_t*)0x7fff001fede6 = t433;
    *(uint8_t*)0x7fff001fede5 = t434;
    *(uint8_t*)0x7fff001fede4 = t435;
    *(uint8_t*)0x7fff001fede3 = t436;
    *(uint8_t*)0x7fff001fede2 = t437;
    *(uint8_t*)0x7fff001fede1 = t438;
    *(uint64_t*)0x7fff001fede0 = v3190;

    // 0x140c8b742: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t439;
    *(uint8_t*)0x7fff001fee1e = t440;
    *(uint8_t*)0x7fff001fee1d = t441;
    *(uint8_t*)0x7fff001fee1c = t442;
    *(uint8_t*)0x7fff001fee1b = t443;
    *(uint8_t*)0x7fff001fee1a = t444;
    *(uint8_t*)0x7fff001fee19 = t445;
    *(uint64_t*)0x7fff001fee18 = v3203;

    // 0x140c8b74e: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t446;
    *(uint8_t*)0x7fff001fee26 = t447;
    *(uint8_t*)0x7fff001fee25 = t448;
    *(uint8_t*)0x7fff001fee24 = t449;
    *(uint8_t*)0x7fff001fee23 = t450;
    *(uint8_t*)0x7fff001fee22 = t451;
    *(uint8_t*)0x7fff001fee21 = t452;
    *(uint64_t*)0x7fff001fee20 = v3216;

    // 0x140c8b75a: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t453;
    *(uint8_t*)0x7fff001feda6 = t454;
    *(uint8_t*)0x7fff001feda5 = t455;
    *(uint8_t*)0x7fff001feda4 = t456;
    *(uint8_t*)0x7fff001feda3 = t457;
    *(uint8_t*)0x7fff001feda2 = t458;
    *(uint8_t*)0x7fff001feda1 = t459;
    *(uint64_t*)0x7fff001feda0 = v3229;

    // 0x140c8b769: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3242;

    // 0x140c8b770: mov eax, dword ptr [r12 + 0x100]
    *(bytes<0>*)<sym> = t460;

    // 0x140c8b778: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001fee0b = t394;
    *(uint8_t*)0x7fff001fee0a = t395;
    *(uint8_t*)0x7fff001fee09 = t396;
    *(uint32_t*)0x7fff001fee08 = v3255;

    // 0x140c8b783: mov qword ptr [rbp - 0x180], r10
    *(uint8_t*)0x7fff001fecb7 = t461;
    *(uint8_t*)0x7fff001fecb6 = t462;
    *(uint8_t*)0x7fff001fecb5 = t463;
    *(uint8_t*)0x7fff001fecb4 = t464;
    *(uint8_t*)0x7fff001fecb3 = t465;
    *(uint8_t*)0x7fff001fecb2 = t466;
    *(uint8_t*)0x7fff001fecb1 = t467;
    *(uint64_t*)0x7fff001fecb0 = v3265;

    // 0x140c8b792: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t468;
    *(uint8_t*)0x7fff001fedae = t469;
    *(uint8_t*)0x7fff001fedad = t470;
    *(uint8_t*)0x7fff001fedac = t471;
    *(uint8_t*)0x7fff001fedab = t472;
    *(uint8_t*)0x7fff001fedaa = t473;
    *(uint8_t*)0x7fff001feda9 = t474;
    *(uint64_t*)0x7fff001feda8 = v3278;

    // 0x140c8b7a1: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t475;
    *(uint8_t*)0x7fff001fed76 = t476;
    *(uint8_t*)0x7fff001fed75 = t477;
    *(uint8_t*)0x7fff001fed74 = t478;
    *(uint8_t*)0x7fff001fed73 = t479;
    *(uint8_t*)0x7fff001fed72 = t480;
    *(uint8_t*)0x7fff001fed71 = t481;
    *(uint64_t*)0x7fff001fed70 = v3291;

    // 0x140c8b7b0: mov qword ptr [rbp - 0x198], r10
    *(uint8_t*)0x7fff001fec9f = t482;
    *(uint8_t*)0x7fff001fec9e = t483;
    *(uint8_t*)0x7fff001fec9d = t484;
    *(uint8_t*)0x7fff001fec9c = t485;
    *(uint8_t*)0x7fff001fec9b = t486;
    *(uint8_t*)0x7fff001fec9a = t487;
    *(uint8_t*)0x7fff001fec99 = t488;
    *(uint64_t*)0x7fff001fec98 = v3304;

    // 0x140c8b7c1: movdqu xmmword ptr [r10 + r15], xmm0
    *(uint8_t*)0x14032be7f = 0x0;
    *(uint8_t*)0x14032be7e = 0x0;
    *(uint8_t*)0x14032be7d = 0x0;
    *(uint8_t*)0x14032be7c = 0x0;
    *(uint8_t*)0x14032be7b = 0x0;
    *(uint8_t*)0x14032be7a = 0x0;
    *(uint8_t*)0x14032be79 = 0x0;
    *(uint8_t*)0x14032be78 = 0x0;
    *(uint8_t*)0x14032be77 = 0x0;
    *(uint8_t*)0x14032be76 = 0x0;
    *(uint8_t*)0x14032be75 = 0x0;
    *(uint8_t*)0x14032be74 = 0x0;
    *(uint8_t*)0x14032be73 = 0x0;
    *(uint8_t*)0x14032be72 = 0x0;
    *(uint8_t*)0x14032be71 = 0x0;
    *(uint128_t*)0x14032be70 = 0x0;

    // 0x140c8b7fb: movdqu xmmword ptr [r14 + r10], xmm0
    *(uint8_t*)0x14032be6f = 0x0;
    *(uint8_t*)0x14032be6e = 0x0;
    *(uint8_t*)0x14032be6d = 0x0;
    *(uint8_t*)0x14032be6c = 0x0;
    *(uint8_t*)0x14032be6b = 0x0;
    *(uint8_t*)0x14032be6a = 0x0;
    *(uint8_t*)0x14032be69 = 0x0;
    *(uint8_t*)0x14032be68 = 0x0;
    *(uint8_t*)0x14032be67 = 0x0;
    *(uint8_t*)0x14032be66 = 0x0;
    *(uint8_t*)0x14032be65 = 0x0;
    *(uint8_t*)0x14032be64 = 0x0;
    *(uint8_t*)0x14032be63 = 0x0;
    *(uint8_t*)0x14032be62 = 0x0;
    *(uint8_t*)0x14032be61 = 0x0;
    *(uint128_t*)0x14032be60 = 0x0;

    // 0x140c8b835: movdqu xmmword ptr [r14 + r10], xmm0
    *(uint8_t*)0x14032be5f = 0x0;
    *(uint8_t*)0x14032be5e = 0x0;
    *(uint8_t*)0x14032be5d = 0x0;
    *(uint8_t*)0x14032be5c = 0x0;
    *(uint8_t*)0x14032be5b = 0x0;
    *(uint8_t*)0x14032be5a = 0x0;
    *(uint8_t*)0x14032be59 = 0x0;
    *(uint8_t*)0x14032be58 = 0x0;
    *(uint8_t*)0x14032be57 = 0x0;
    *(uint8_t*)0x14032be56 = 0x0;
    *(uint8_t*)0x14032be55 = 0x0;
    *(uint8_t*)0x14032be54 = 0x0;
    *(uint8_t*)0x14032be53 = 0x0;
    *(uint8_t*)0x14032be52 = 0x0;
    *(uint8_t*)0x14032be51 = 0x0;
    *(uint128_t*)0x14032be50 = 0x0;

    // 0x140c8b86f: movdqu xmmword ptr [r14 + r10], xmm0
    *(uint8_t*)0x14032be4f = 0x0;
    *(uint8_t*)0x14032be4e = 0x0;
    *(uint8_t*)0x14032be4d = 0x0;
    *(uint8_t*)0x14032be4c = 0x0;
    *(uint8_t*)0x14032be4b = 0x0;
    *(uint8_t*)0x14032be4a = 0x0;
    *(uint8_t*)0x14032be49 = 0x0;
    *(uint8_t*)0x14032be48 = 0x0;
    *(uint8_t*)0x14032be47 = 0x0;
    *(uint8_t*)0x14032be46 = 0x0;
    *(uint8_t*)0x14032be45 = 0x0;
    *(uint8_t*)0x14032be44 = 0x0;
    *(uint8_t*)0x14032be43 = 0x0;
    *(uint8_t*)0x14032be42 = 0x0;
    *(uint8_t*)0x14032be41 = 0x0;
    *(uint128_t*)0x14032be40 = 0x0;

    // 0x140c8b881: cmp rbx, r10
    *(bytes<0>*)<sym> = 0xc94589390cd08e40;

    // 0x140c8b8f5: mov qword ptr [rbp - 0x178], r12
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x7f;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x1f;
    *(uint8_t*)0x7fff001fecb9 = 0xee;
    *(uint64_t*)0x7fff001fecb8 = v2673;

    // 0x140c8b962: movdqu xmmword ptr [r14 + r10], xmm1
    *(uint8_t*)0x14032be3f = 0x0;
    *(uint8_t*)0x14032be3e = 0x0;
    *(uint8_t*)0x14032be3d = 0x0;
    *(uint8_t*)0x14032be3c = 0x0;
    *(uint8_t*)0x14032be3b = 0x0;
    *(uint8_t*)0x14032be3a = 0x0;
    *(uint8_t*)0x14032be39 = 0x0;
    *(uint8_t*)0x14032be38 = 0x0;
    *(uint8_t*)0x14032be37 = 0x0;
    *(uint8_t*)0x14032be36 = 0x0;
    *(uint8_t*)0x14032be35 = 0x0;
    *(uint8_t*)0x14032be34 = 0x0;
    *(uint8_t*)0x14032be33 = 0x0;
    *(uint8_t*)0x14032be32 = 0x0;
    *(uint8_t*)0x14032be31 = 0x0;
    *(uint128_t*)0x14032be30 = 0x0;

    // 0x140c8ba22: movdqu xmmword ptr [r14 + r10], xmm1
    *(uint8_t*)0x14032be2f = 0x0;
    *(uint8_t*)0x14032be2e = 0x0;
    *(uint8_t*)0x14032be2d = 0x0;
    *(uint8_t*)0x14032be2c = 0x0;
    *(uint8_t*)0x14032be2b = 0x0;
    *(uint8_t*)0x14032be2a = 0x0;
    *(uint8_t*)0x14032be29 = 0x0;
    *(uint8_t*)0x14032be28 = 0x0;
    *(uint8_t*)0x14032be27 = 0x0;
    *(uint8_t*)0x14032be26 = 0x0;
    *(uint8_t*)0x14032be25 = 0x0;
    *(uint8_t*)0x14032be24 = 0x0;
    *(uint8_t*)0x14032be23 = 0x0;
    *(uint8_t*)0x14032be22 = 0x0;
    *(uint8_t*)0x14032be21 = 0x0;
    *(uint128_t*)0x14032be20 = 0x0;

    // 0x140c8bae8: movdqu xmmword ptr [r14 + r10], xmm1
    *(uint8_t*)0x14032be1f = 0x0;
    *(uint8_t*)0x14032be1e = 0x0;
    *(uint8_t*)0x14032be1d = 0x0;
    *(uint8_t*)0x14032be1c = 0x0;
    *(uint8_t*)0x14032be1b = 0x0;
    *(uint8_t*)0x14032be1a = 0x0;
    *(uint8_t*)0x14032be19 = 0x0;
    *(uint8_t*)0x14032be18 = 0x0;
    *(uint8_t*)0x14032be17 = 0x0;
    *(uint8_t*)0x14032be16 = 0x0;
    *(uint8_t*)0x14032be15 = 0x0;
    *(uint8_t*)0x14032be14 = 0x0;
    *(uint8_t*)0x14032be13 = 0x0;
    *(uint8_t*)0x14032be12 = 0x0;
    *(uint8_t*)0x14032be11 = 0x0;
    *(uint128_t*)0x14032be10 = 0x0;

    // 0x140c8bb0b: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v4231;

    // 0x140c8bb7f: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4366;

    // 0x140c8bb93: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4389;

    // 0x140c8bbc6: movdqu xmmword ptr [rsi + rdx], xmm1
    *(uint8_t*)0x14032be0f = 0x0;
    *(uint8_t*)0x14032be0e = 0x0;
    *(uint8_t*)0x14032be0d = 0x0;
    *(uint8_t*)0x14032be0c = 0x0;
    *(uint8_t*)0x14032be0b = 0x0;
    *(uint8_t*)0x14032be0a = 0x0;
    *(uint8_t*)0x14032be09 = 0x0;
    *(uint8_t*)0x14032be08 = 0x0;
    *(uint8_t*)0x14032be07 = 0x0;
    *(uint8_t*)0x14032be06 = 0x0;
    *(uint8_t*)0x14032be05 = 0x0;
    *(uint8_t*)0x14032be04 = 0x0;
    *(uint8_t*)0x14032be03 = 0x0;
    *(uint8_t*)0x14032be02 = 0x0;
    *(uint8_t*)0x14032be01 = 0x0;
    *(uint128_t*)0x14032be00 = 0x0;

    // 0x140c8bc08: mov dword ptr [rsi + rdx], edi
    *(uint8_t*)0x14032d2f3 = t394;
    *(uint8_t*)0x14032d2f2 = t395;
    *(uint8_t*)0x14032d2f1 = t396;
    *(uint8_t*)0x14032d2f0 = t489;
    *(uint32_t*)0x14032d2f0 = v3255;

    // 0x140c8bc46: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x14032d2ff = t490;
    *(uint8_t*)0x14032d2fe = t491;
    *(uint8_t*)0x14032d2fd = t492;
    *(uint8_t*)0x14032d2fc = t493;
    *(uint8_t*)0x14032d2fb = t494;
    *(uint8_t*)0x14032d2fa = t495;
    *(uint8_t*)0x14032d2f9 = t496;
    *(uint64_t*)0x14032d2f8 = v4580;

    // 0x140c8bc81: mov dword ptr [rsi + rdx], edi
    *(uint8_t*)0x14032d303 = t494;
    *(uint8_t*)0x14032d302 = t495;
    *(uint8_t*)0x14032d301 = t496;
    *(uint8_t*)0x14032d300 = t497;
    *(uint32_t*)0x14032d300 = t498;

    // 0x140c8bd22: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x40;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x3d;
    *(uint64_t*)0x7fff001fecd0 = v4731;

    // 0x140c8bd84: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4418;

    // 0x140c8bd8e: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x50;
    *(uint8_t*)0x7fff001fece6 = 0x93;
    *(uint8_t*)0x7fff001fece5 = 0x9a;
    *(uint8_t*)0x7fff001fece4 = 0xe0;
    *(uint8_t*)0x7fff001fece3 = 0x91;
    *(uint8_t*)0x7fff001fece2 = 0x1;
    *(uint8_t*)0x7fff001fece1 = 0x44;
    *(uint64_t*)0x7fff001fece0 = v4953;

    // 0x140c8be25: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x14;
    *(uint8_t*)0x7fff001fecf1 = 0xff;
    *(uint64_t*)0x7fff001fecf0 = v5118;

    // 0x140c8bf05: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = t499;
    *(uint8_t*)0x7fff001fecde = t500;
    *(uint8_t*)0x7fff001fecdd = t501;
    *(uint8_t*)0x7fff001fecdc = t502;
    *(uint8_t*)0x7fff001fecdb = t503;
    *(uint8_t*)0x7fff001fecda = t504;
    *(uint8_t*)0x7fff001fecd9 = t505;
    *(uint64_t*)0x7fff001fecd8 = v5377;

    // 0x140c8bf5b: cmp r11, rcx
    *(bytes<0>*)<sym> = t506;

    // 0x140c8bf66: and ecx, edi
    *(bytes<0>*)<sym> = t507;

    // 0x140c8bf6b: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t508;
    *(uint8_t*)0x7fff001fecee = t509;
    *(uint8_t*)0x7fff001feced = t510;
    *(uint8_t*)0x7fff001fecec = t511;
    *(uint8_t*)0x7fff001feceb = t512;
    *(uint8_t*)0x7fff001fecea = t513;
    *(uint8_t*)0x7fff001fece9 = t514;
    *(uint64_t*)0x7fff001fece8 = v5494;

    // 0x140c8bfe7: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5639;

    // 0x140c8c00c: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x140c8c04f: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x140c8c096: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9f373b847819ec93;

    // 0x140c8c0a7: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5850;

    // 0x140c8c0b8: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140c8c0c1: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5873;

    // 0x140c8c17d: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t515;
    *(uint8_t*)0x7fff001fed36 = t516;
    *(uint8_t*)0x7fff001fed35 = t517;
    *(uint8_t*)0x7fff001fed34 = t518;
    *(uint8_t*)0x7fff001fed33 = t519;
    *(uint8_t*)0x7fff001fed32 = t520;
    *(uint8_t*)0x7fff001fed31 = t521;
    *(uint64_t*)0x7fff001fed30 = v6102;

    // 0x140c8c1e8: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t522;
    *(uint8_t*)0x7fff001fed2e = t523;
    *(uint8_t*)0x7fff001fed2d = t524;
    *(uint8_t*)0x7fff001fed2c = t525;
    *(uint8_t*)0x7fff001fed2b = t526;
    *(uint8_t*)0x7fff001fed2a = t527;
    *(uint8_t*)0x7fff001fed29 = t528;
    *(uint64_t*)0x7fff001fed28 = v6222;

    // 0x140c8c209: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t529;
    *(uint8_t*)0x7fff001fed3e = t530;
    *(uint8_t*)0x7fff001fed3d = t531;
    *(uint8_t*)0x7fff001fed3c = t532;
    *(uint8_t*)0x7fff001fed3b = t533;
    *(uint8_t*)0x7fff001fed3a = t534;
    *(uint8_t*)0x7fff001fed39 = t535;
    *(uint64_t*)0x7fff001fed38 = v6262;

    // 0x140c8c217: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x6c;
    *(uint8_t*)0x7fff001fedf6 = 0x6f;
    *(uint8_t*)0x7fff001fedf5 = 0x21;
    *(uint8_t*)0x7fff001fedf4 = 0xbf;
    *(uint8_t*)0x7fff001fedf3 = 0x6f;
    *(uint8_t*)0x7fff001fedf2 = 0x8a;
    *(uint8_t*)0x7fff001fedf1 = 0x19;
    *(uint64_t*)0x7fff001fedf0 = v5622;

    // 0x140c8c234: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6324;

    // 0x140c8c24f: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6364;

    // 0x140c8c293: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = t536;
    *(uint8_t*)0x7fff001fecfe = t537;
    *(uint8_t*)0x7fff001fecfd = t538;
    *(uint8_t*)0x7fff001fecfc = t539;
    *(uint8_t*)0x7fff001fecfb = t540;
    *(uint8_t*)0x7fff001fecfa = t541;
    *(uint8_t*)0x7fff001fecf9 = t542;
    *(uint64_t*)0x7fff001fecf8 = v6434;

    // 0x140c8c29a: mov ecx, ebx
    *(bytes<0>*)<sym> = t543;

    // 0x140c8c29f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6455;

    // 0x140c8c338: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6644;

    // 0x140c8c350: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x9788ab7ed4547041;

    // 0x140c8c357: mov byte ptr [rbp - 5], r15b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x140c8c396: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1250323002dd2e2;

    // 0x140c8c39d: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6759;

    // 0x140c8c3b1: mov qword ptr [rbp - 0x128], r13
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6421;

    // 0x140c8c3ef: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5285ff52ea4815d8;

    // 0x140c8c3f9: mov dword ptr [rbp - 0x94], edi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x140c8c42b: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0xd;
    *(uint8_t*)0x7fff001fed1e = 0x63;
    *(uint8_t*)0x7fff001fed1d = 0x19;
    *(uint8_t*)0x7fff001fed1c = 0xb1;
    *(uint8_t*)0x7fff001fed1b = 0xbe;
    *(uint8_t*)0x7fff001fed1a = 0x40;
    *(uint8_t*)0x7fff001fed19 = 0x6e;
    *(uint64_t*)0x7fff001fed18 = v6934;

    // 0x140c8c468: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7022;

    // 0x140c8c476: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t544;
    *(uint8_t*)0x7fff001fed26 = t545;
    *(uint8_t*)0x7fff001fed25 = t546;
    *(uint8_t*)0x7fff001fed24 = t547;
    *(uint8_t*)0x7fff001fed23 = t548;
    *(uint8_t*)0x7fff001fed22 = t549;
    *(uint8_t*)0x7fff001fed21 = t550;
    *(uint64_t*)0x7fff001fed20 = v7044;

    // 0x140c8c481: mov eax, r14d
    *(bytes<0>*)<sym> = t551;

    // 0x140c8c484: and eax, 0x2b6d4
    *(bytes<0>*)<sym> = t552;

    // 0x140c8c489: add eax, eax
    *(bytes<0>*)<sym> = t553;

    // 0x140c8c490: lea edx, [r14 + rcx]
    *(bytes<0>*)<sym> = t554;

    // 0x140c8c49a: and edx, r9d
    *(bytes<0>*)<sym> = t555;

    // 0x140c8c49d: neg eax
    *(bytes<0>*)<sym> = t556;

    // 0x140c8c49f: lea r8d, [r14 + rax]
    *(bytes<0>*)<sym> = t557;

    // 0x140c8c4a3: add r8d, 0x12b6d4
    *(bytes<0>*)<sym> = t558;

    // 0x140c8c4aa: and r8d, r9d
    *(bytes<0>*)<sym> = t559;

    // 0x140c8c4b4: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t560;
    *(uint8_t*)0x7fff001fedee = t561;
    *(uint8_t*)0x7fff001feded = t562;
    *(uint8_t*)0x7fff001fedec = t563;
    *(uint8_t*)0x7fff001fedeb = t564;
    *(uint8_t*)0x7fff001fedea = t565;
    *(uint8_t*)0x7fff001fede9 = t566;
    *(uint64_t*)0x7fff001fede8 = v7131;

    // 0x140c8c4bf: and r10d, 0x81063
    *(bytes<0>*)<sym> = t567;

    // 0x140c8c4c9: cmp edx, ecx
    *(bytes<0>*)<sym> = t568;

    // 0x140c8c4d2: cmp r8d, edx
    *(bytes<0>*)<sym> = t569;

    // 0x140c8c4d9: add eax, r15d
    *(bytes<0>*)<sym> = t570;

    // 0x140c8c4e1: lea esi, [rax + rdx]
    *(bytes<0>*)<sym> = t571;

    // 0x140c8c4e6: sub esi, r10d
    *(bytes<0>*)<sym> = t572;

    // 0x140c8c4e9: sub esi, r11d
    *(bytes<0>*)<sym> = t573;

    // 0x140c8c4f6: and ecx, r9d
    *(bytes<0>*)<sym> = t574;

    // 0x140c8c4f9: and r12d, r9d
    *(bytes<0>*)<sym> = t575;

    // 0x140c8c507: and r14d, 0x943ab
    *(bytes<0>*)<sym> = t576;

    // 0x140c8c510: cmp ecx, edx
    *(bytes<0>*)<sym> = t577;

    // 0x140c8c518: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t578;

    // 0x140c8c521: mov eax, esi
    *(bytes<0>*)<sym> = t579;

    // 0x140c8c523: and eax, r15d
    *(bytes<0>*)<sym> = t580;

    // 0x140c8c526: or eax, edi
    *(bytes<0>*)<sym> = t581;

    // 0x140c8c52a: cmp r12d, ecx
    *(bytes<0>*)<sym> = t582;

    // 0x140c8c530: add r10d, r11d
    *(bytes<0>*)<sym> = t583;

    // 0x140c8c533: neg r10d
    *(bytes<0>*)<sym> = t584;

    // 0x140c8c538: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = t585;

    // 0x140c8c542: add eax, r13d
    *(bytes<0>*)<sym> = t586;

    // 0x140c8c552: mov r8d, edx
    *(bytes<0>*)<sym> = t587;

    // 0x140c8c555: and r8d, r11d
    *(bytes<0>*)<sym> = t588;

    // 0x140c8c558: or r8d, ebx
    *(bytes<0>*)<sym> = t589;

    // 0x140c8c561: lea r13d, [rax + r12]
    *(bytes<0>*)<sym> = t590;

    // 0x140c8c568: and ecx, r9d
    *(bytes<0>*)<sym> = t591;

    // 0x140c8c56b: sub r13d, r14d
    *(bytes<0>*)<sym> = t592;

    // 0x140c8c56e: sub r13d, r8d
    *(bytes<0>*)<sym> = t593;

    // 0x140c8c571: and r9d, r13d
    *(bytes<0>*)<sym> = t594;

    // 0x140c8c583: cmp ecx, r12d
    *(bytes<0>*)<sym> = t595;

    // 0x140c8c590: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t596;

    // 0x140c8c5a1: cmp r9d, ecx
    *(bytes<0>*)<sym> = t597;

    // 0x140c8c5ac: add r8d, r14d
    *(bytes<0>*)<sym> = t598;

    // 0x140c8c5af: neg r8d
    *(bytes<0>*)<sym> = t599;

    // 0x140c8c5b2: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = t600;

    // 0x140c8c5c2: movzx eax, dl
    *(bytes<0>*)<sym> = t601;
    *(bytes<0>*)<sym> = t602;

    // 0x140c8c5fc: mov ecx, edi
    *(bytes<0>*)<sym> = t603;

    // 0x140c8c5fe: and ecx, esi
    *(bytes<0>*)<sym> = t604;

    // 0x140c8c600: add ecx, ecx
    *(bytes<0>*)<sym> = t605;

    // 0x140c8c602: lea ebx, [rdi + rsi]
    *(bytes<0>*)<sym> = t606;

    // 0x140c8c60a: and ebx, eax
    *(bytes<0>*)<sym> = t607;

    // 0x140c8c60c: neg ecx
    *(bytes<0>*)<sym> = t608;

    // 0x140c8c60e: add ecx, edi
    *(bytes<0>*)<sym> = t609;

    // 0x140c8c610: add ecx, 0x1bfe22
    *(bytes<0>*)<sym> = t610;

    // 0x140c8c616: and ecx, eax
    *(bytes<0>*)<sym> = t611;

    // 0x140c8c626: and r14d, 0x299096
    *(bytes<0>*)<sym> = t612;

    // 0x140c8c62f: cmp ebx, esi
    *(bytes<0>*)<sym> = t613;

    // 0x140c8c637: cmp ecx, ebx
    *(bytes<0>*)<sym> = t614;

    // 0x140c8c63d: add r8d, edi
    *(bytes<0>*)<sym> = t615;

    // 0x140c8c646: lea r9d, [r8 + r13]
    *(bytes<0>*)<sym> = t616;

    // 0x140c8c64d: and ebx, eax
    *(bytes<0>*)<sym> = t617;

    // 0x140c8c64f: sub r9d, r14d
    *(bytes<0>*)<sym> = t618;

    // 0x140c8c652: sub r9d, esi
    *(bytes<0>*)<sym> = t619;

    // 0x140c8c655: and eax, r9d
    *(bytes<0>*)<sym> = t620;

    // 0x140c8c66a: and r11d, 0xd0fea
    *(bytes<0>*)<sym> = t621;

    // 0x140c8c674: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = t622;

    // 0x140c8c67f: and r15d, edi
    *(bytes<0>*)<sym> = t623;

    // 0x140c8c684: cmp ebx, r13d
    *(bytes<0>*)<sym> = t624;

    // 0x140c8c68b: or edi, r15d
    *(bytes<0>*)<sym> = t625;

    // 0x140c8c691: cmp eax, ebx
    *(bytes<0>*)<sym> = t626;

    // 0x140c8c697: or r14d, esi
    *(bytes<0>*)<sym> = t627;

    // 0x140c8c69a: neg r14d
    *(bytes<0>*)<sym> = t628;

    // 0x140c8c69f: test r14d, 0x3fffff
    *(bytes<0>*)<sym> = t629;

    // 0x140c8c6a9: and eax, esi
    *(bytes<0>*)<sym> = t630;

    // 0x140c8c6ab: or eax, r8d
    *(bytes<0>*)<sym> = t631;

    // 0x140c8c6ae: or eax, r11d
    *(bytes<0>*)<sym> = t632;

    // 0x140c8c6b1: add edi, r9d
    *(bytes<0>*)<sym> = t633;

    // 0x140c8c6b4: sub edi, eax
    *(bytes<0>*)<sym> = t634;

    // 0x140c8c6c3: add edi, 0xe87f5
    *(bytes<0>*)<sym> = t635;

    // 0x140c8c72b: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t636;
    *(uint8_t*)0x7fff001fedb6 = t637;
    *(uint8_t*)0x7fff001fedb5 = t638;
    *(uint8_t*)0x7fff001fedb4 = t639;
    *(uint8_t*)0x7fff001fedb3 = t640;
    *(uint8_t*)0x7fff001fedb2 = t641;
    *(uint8_t*)0x7fff001fedb1 = t642;
    *(uint64_t*)0x7fff001fedb0 = v8196;

    // 0x140c8c761: movzx eax, cl
    *(bytes<0>*)<sym> = t643;
    *(bytes<0>*)<sym> = t644;

    // 0x140c8c764: and r12d, eax
    *(bytes<0>*)<sym> = t645;

    // 0x140c8c767: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8194;

    // 0x140c8c76e: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = t646;
    *(uint8_t*)0x7fff001fedde = t647;
    *(uint8_t*)0x7fff001feddd = t648;
    *(uint8_t*)0x7fff001feddc = t649;
    *(uint8_t*)0x7fff001feddb = t650;
    *(uint8_t*)0x7fff001fedda = t651;
    *(uint8_t*)0x7fff001fedd9 = t652;
    *(uint64_t*)0x7fff001fedd8 = v8293;

    // 0x140c8c77c: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t653;
    *(uint8_t*)0x7fff001fedae = t654;
    *(uint8_t*)0x7fff001fedad = t655;
    *(uint8_t*)0x7fff001fedac = t656;
    *(uint8_t*)0x7fff001fedab = t657;
    *(uint8_t*)0x7fff001fedaa = t658;
    *(uint8_t*)0x7fff001feda9 = t659;
    *(uint64_t*)0x7fff001feda8 = v8317;

    // 0x140c8c795: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t660;
    *(uint8_t*)0x7fff001fedbe = t661;
    *(uint8_t*)0x7fff001fedbd = t662;
    *(uint8_t*)0x7fff001fedbc = t663;
    *(uint8_t*)0x7fff001fedbb = t664;
    *(uint8_t*)0x7fff001fedba = t665;
    *(uint8_t*)0x7fff001fedb9 = t666;
    *(uint64_t*)0x7fff001fedb8 = v8352;

    // 0x140c8c7aa: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8399;

    // 0x140c8c7bc: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t667;
    *(uint8_t*)0x7fff001fee26 = t668;
    *(uint8_t*)0x7fff001fee25 = t669;
    *(uint8_t*)0x7fff001fee24 = t670;
    *(uint8_t*)0x7fff001fee23 = t671;
    *(uint8_t*)0x7fff001fee22 = t672;
    *(uint8_t*)0x7fff001fee21 = t673;
    *(uint64_t*)0x7fff001fee20 = v8431;

    // 0x140c8c7cc: or eax, r11d
    *(bytes<0>*)<sym> = t674;

    // 0x140c8c7cf: lea r13d, [r15 + r11]
    *(bytes<0>*)<sym> = t674;

    // 0x140c8c7d9: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v8469;

    // 0x140c8c7e9: and ecx, edi
    *(bytes<0>*)<sym> = t675;

    // 0x140c8c802: lea esi, [rdx + r14]
    *(bytes<0>*)<sym> = t676;

    // 0x140c8c806: or edx, r14d
    *(bytes<0>*)<sym> = t676;

    // 0x140c8c80c: cmp eax, ecx
    *(bytes<0>*)<sym> = t677;

    // 0x140c8c814: cmp r12d, ecx
    *(bytes<0>*)<sym> = t677;

    // 0x140c8c81a: add esi, r15d
    *(bytes<0>*)<sym> = t678;

    // 0x140c8c81f: and ecx, edi
    *(bytes<0>*)<sym> = t679;

    // 0x140c8c821: sub esi, edx
    *(bytes<0>*)<sym> = t680;

    // 0x140c8c823: sub esi, ebx
    *(bytes<0>*)<sym> = t681;

    // 0x140c8c825: and edi, esi
    *(bytes<0>*)<sym> = t682;

    // 0x140c8c83c: or r9d, esi
    *(bytes<0>*)<sym> = t683;

    // 0x140c8c841: cmp r8d, ecx
    *(bytes<0>*)<sym> = t684;

    // 0x140c8c847: add r14d, r15d
    *(bytes<0>*)<sym> = t685;

    // 0x140c8c84d: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = t686;

    // 0x140c8c858: and r8d, r15d
    *(bytes<0>*)<sym> = t687;

    // 0x140c8c85b: or r8d, eax
    *(bytes<0>*)<sym> = t688;

    // 0x140c8c860: cmp edi, ecx
    *(bytes<0>*)<sym> = t689;

    // 0x140c8c87d: mov qword ptr [rcx + rdi], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8752;

    // 0x140c8c881: add edx, ebx
    *(bytes<0>*)<sym> = t690;

    // 0x140c8c883: neg edx
    *(bytes<0>*)<sym> = t691;

    // 0x140c8c887: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = t692;

    // 0x140c8c890: and ecx, ebx
    *(bytes<0>*)<sym> = t693;

    // 0x140c8c892: or ecx, eax
    *(bytes<0>*)<sym> = t694;

    // 0x140c8c894: add ecx, r9d
    *(bytes<0>*)<sym> = t695;

    // 0x140c8c897: add r10d, esi
    *(bytes<0>*)<sym> = t683;

    // 0x140c8c89a: add r10d, r8d
    *(bytes<0>*)<sym> = t696;

    // 0x140c8c89d: sub r10d, ecx
    *(bytes<0>*)<sym> = t697;

    // 0x140c8c8ee: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8949;

    // 0x140c8c8fa: mov eax, r11d
    *(bytes<0>*)<sym> = t674;

    // 0x140c8c8fd: and eax, edi
    *(bytes<0>*)<sym> = t698;

    // 0x140c8c8ff: and r13d, edi
    *(bytes<0>*)<sym> = t699;

    // 0x140c8c910: mov r15d, esi
    *(bytes<0>*)<sym> = t700;

    // 0x140c8c913: and r15d, edi
    *(bytes<0>*)<sym> = t701;

    // 0x140c8c921: lea r8d, [r10 + rsi]
    *(bytes<0>*)<sym> = t700;

    // 0x140c8c925: or esi, r10d
    *(bytes<0>*)<sym> = t700;

    // 0x140c8c92b: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c8c937: cmp eax, r13d
    *(bytes<0>*)<sym> = t702;

    // 0x140c8c943: and ecx, edi
    *(bytes<0>*)<sym> = t703;

    // 0x140c8c948: sub r8d, ebx
    *(bytes<0>*)<sym> = t704;

    // 0x140c8c94b: and edi, r8d
    *(bytes<0>*)<sym> = t705;

    // 0x140c8c955: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t706;
    *(uint8_t*)0x7fff001fee1e = t707;
    *(uint8_t*)0x7fff001fee1d = t708;
    *(uint8_t*)0x7fff001fee1c = t709;
    *(uint8_t*)0x7fff001fee1b = t710;
    *(uint8_t*)0x7fff001fee1a = t711;
    *(uint8_t*)0x7fff001fee19 = t712;
    *(uint64_t*)0x7fff001fee18 = v9122;

    // 0x140c8c967: or eax, r11d
    *(bytes<0>*)<sym> = t713;

    // 0x140c8c96d: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c8c97a: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c8c98e: cmp edi, ecx
    *(bytes<0>*)<sym> = t714;

    // 0x140c8c99e: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t715;
    *(uint8_t*)0x7fff001fee46 = t716;
    *(uint8_t*)0x7fff001fee45 = t717;
    *(uint8_t*)0x7fff001fee44 = t718;
    *(uint8_t*)0x7fff001fee43 = t719;
    *(uint8_t*)0x7fff001fee42 = t720;
    *(uint8_t*)0x7fff001fee41 = t721;
    *(uint64_t*)0x7fff001fee40 = v9238;

    // 0x140c8c9a6: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t722;
    *(uint8_t*)0x7fff001fee4e = t723;
    *(uint8_t*)0x7fff001fee4d = t724;
    *(uint8_t*)0x7fff001fee4c = t725;
    *(uint8_t*)0x7fff001fee4b = t726;
    *(uint8_t*)0x7fff001fee4a = t727;
    *(uint8_t*)0x7fff001fee49 = t728;
    *(uint64_t*)0x7fff001fee48 = v9251;

    // 0x140c8c9b2: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t729;
    *(uint8_t*)0x7fff001fee76 = t730;
    *(uint8_t*)0x7fff001fee75 = t731;
    *(uint8_t*)0x7fff001fee74 = t732;
    *(uint8_t*)0x7fff001fee73 = t733;
    *(uint8_t*)0x7fff001fee72 = t734;
    *(uint8_t*)0x7fff001fee71 = t735;
    *(uint64_t*)0x7fff001fee70 = v9264;

    // 0x140c8c9bb: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t736;
    *(uint8_t*)0x7fff001fee96 = t737;
    *(uint8_t*)0x7fff001fee95 = t738;
    *(uint8_t*)0x7fff001fee94 = t739;
    *(uint8_t*)0x7fff001fee93 = t740;
    *(uint8_t*)0x7fff001fee92 = t741;
    *(uint8_t*)0x7fff001fee91 = t742;
    *(uint64_t*)0x7fff001fee90 = v9277;

    // 0x140c8c9c4: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t743;
    *(uint8_t*)0x7fff001feece = t744;
    *(uint8_t*)0x7fff001feecd = t745;
    *(uint8_t*)0x7fff001feecc = t746;
    *(uint8_t*)0x7fff001feecb = t747;
    *(uint8_t*)0x7fff001feeca = t748;
    *(uint8_t*)0x7fff001feec9 = t749;
    *(uint64_t*)0x7fff001feec8 = v9290;

    // 0x140c8c9d0: add esi, ebx
    *(bytes<0>*)<sym> = t750;

    // 0x140c8c9d2: neg esi
    *(bytes<0>*)<sym> = t751;

    // 0x140c8c9d6: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = t752;

    // 0x140c8c9df: and ecx, ebx
    *(bytes<0>*)<sym> = t753;

    // 0x140c8c9e1: or ecx, r10d
    *(bytes<0>*)<sym> = t754;

    // 0x140c8c9e4: add ecx, eax
    *(bytes<0>*)<sym> = t755;

    // 0x140c8c9e6: add r13d, r11d
    *(bytes<0>*)<sym> = t713;

    // 0x140c8c9ec: sub r13d, ecx
    *(bytes<0>*)<sym> = t756;

    // 0x140c8ca22: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t757;
    *(uint8_t*)0x7fff001fef2e = t758;
    *(uint8_t*)0x7fff001fef2d = t759;
    *(uint8_t*)0x7fff001fef2c = t760;
    *(uint8_t*)0x7fff001fef2b = t761;
    *(uint8_t*)0x7fff001fef2a = t762;
    *(uint8_t*)0x7fff001fef29 = t763;
    *(uint64_t*)0x7fff001fef28 = v9447;

    // 0x140c8ca82: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t764;
    *(uint8_t*)0x7fff001fef36 = t765;
    *(uint8_t*)0x7fff001fef35 = t766;
    *(uint8_t*)0x7fff001fef34 = t767;
    *(uint8_t*)0x7fff001fef33 = t768;
    *(uint8_t*)0x7fff001fef32 = t769;
    *(uint8_t*)0x7fff001fef31 = t770;
    *(uint64_t*)0x7fff001fef30 = v9528;

    // 0x140c8ca9f: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t771;
    *(uint8_t*)0x7fff001fef66 = t772;
    *(uint8_t*)0x7fff001fef65 = t773;
    *(uint8_t*)0x7fff001fef64 = t774;
    *(uint8_t*)0x7fff001fef63 = t775;
    *(uint8_t*)0x7fff001fef62 = t776;
    *(uint8_t*)0x7fff001fef61 = t777;
    *(uint64_t*)0x7fff001fef60 = v9557;

    // 0x140c8cab8: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t778;
    *(uint8_t*)0x7fff001fef9e = t779;
    *(uint8_t*)0x7fff001fef9d = t780;
    *(uint8_t*)0x7fff001fef9c = t781;
    *(uint8_t*)0x7fff001fef9b = t782;
    *(uint8_t*)0x7fff001fef9a = t783;
    *(uint8_t*)0x7fff001fef99 = t784;
    *(uint64_t*)0x7fff001fef98 = v9586;

    // 0x140c8cac7: or eax, r8d
    *(bytes<0>*)<sym> = t785;

    // 0x140c8cb52: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9764;

    // 0x140c8cb5a: mov qword ptr [r12 + 0x168], rcx
    *(uint64_t*)0x7fff001fefa8 = v9772;

    // 0x140c8cb7b: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t786;
    *(uint8_t*)0x7fff001fefb6 = t787;
    *(uint8_t*)0x7fff001fefb5 = t788;
    *(uint8_t*)0x7fff001fefb4 = t789;
    *(uint8_t*)0x7fff001fefb3 = t790;
    *(uint8_t*)0x7fff001fefb2 = t791;
    *(uint8_t*)0x7fff001fefb1 = t792;
    *(uint64_t*)0x7fff001fefb0 = v9818;

    // 0x140c8cbe2: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t793;
    *(uint8_t*)0x7fff001fefde = t794;
    *(uint8_t*)0x7fff001fefdd = t795;
    *(uint8_t*)0x7fff001fefdc = t796;
    *(uint8_t*)0x7fff001fefdb = t797;
    *(uint8_t*)0x7fff001fefda = t798;
    *(uint8_t*)0x7fff001fefd9 = t799;
    *(uint64_t*)0x7fff001fefd8 = v9911;

    // 0x140c8cbfe: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t800;
    *(uint8_t*)0x7fff001fefe6 = t801;
    *(uint8_t*)0x7fff001fefe5 = t802;
    *(uint8_t*)0x7fff001fefe4 = t803;
    *(uint8_t*)0x7fff001fefe3 = t804;
    *(uint8_t*)0x7fff001fefe2 = t805;
    *(uint8_t*)0x7fff001fefe1 = t806;
    *(uint64_t*)0x7fff001fefe0 = v9940;

    // 0x14044e48c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xe4;
    *(uint64_t*)0x7fff001fee38 = 0x14044e491;

    // 0x14044e499: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xe4;
    *(uint64_t*)0x7fff001feff8 = 0x14044e49d;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t807;
    *(uint8_t*)0x7fff001feff6 = t808;
    *(uint8_t*)0x7fff001feff5 = t809;
    *(uint8_t*)0x7fff001feff4 = t810;
    *(uint8_t*)0x7fff001feff3 = t811;
    *(uint8_t*)0x7fff001feff2 = t812;
    *(uint8_t*)0x7fff001feff1 = t813;
    *(uint64_t*)0x7fff001feff0 = v10207;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t814;
    *(uint8_t*)0x7fff001fefee = t815;
    *(uint8_t*)0x7fff001fefed = t816;
    *(uint8_t*)0x7fff001fefec = t817;
    *(uint8_t*)0x7fff001fefeb = t818;
    *(uint8_t*)0x7fff001fefea = t819;
    *(uint8_t*)0x7fff001fefe9 = t820;
    *(uint64_t*)0x7fff001fefe8 = v10215;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t821;
    *(uint8_t*)0x7fff001fefe6 = t822;
    *(uint8_t*)0x7fff001fefe5 = t823;
    *(uint8_t*)0x7fff001fefe4 = t824;
    *(uint8_t*)0x7fff001fefe3 = t825;
    *(uint8_t*)0x7fff001fefe2 = t826;
    *(uint8_t*)0x7fff001fefe1 = t827;
    *(uint64_t*)0x7fff001fefe0 = v10247;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t828;
    *(uint8_t*)0x7fff001fefde = t829;
    *(uint8_t*)0x7fff001fefdd = t830;
    *(uint8_t*)0x7fff001fefdc = t831;
    *(uint8_t*)0x7fff001fefdb = t832;
    *(uint8_t*)0x7fff001fefda = t833;
    *(uint8_t*)0x7fff001fefd9 = t834;
    *(uint64_t*)0x7fff001fefd8 = v10245;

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
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t844;
    *(uint8_t*)0x0 = t844;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t845;
    *(uint8_t*)0x0 = t845;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t846;
    *(uint8_t*)0x0 = t846;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t847;
    *(uint8_t*)0x0 = t847;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t848;
    *(uint8_t*)0x0 = t848;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t849;
    *(uint8_t*)0x0 = t849;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t850;
    *(uint8_t*)0x0 = t850;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t851;
    *(uint8_t*)0x0 = t851;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t856;
    *(uint8_t*)0x0 = t856;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t857;
    *(uint8_t*)0x0 = t857;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t860;
    *(uint8_t*)0x0 = t860;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t861;
    *(uint8_t*)0x0 = t861;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t862;
    *(uint8_t*)0x0 = t862;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t863;
    *(uint8_t*)0x0 = t863;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t864;
    *(uint8_t*)0x0 = t864;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t865;
    *(uint8_t*)0x0 = t865;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t866;
    *(uint8_t*)0x0 = t866;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t867;
    *(uint8_t*)0x0 = t867;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t868;
    *(uint8_t*)0x0 = t868;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t869;
    *(uint8_t*)0x0 = t869;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t870;
    *(uint8_t*)0x0 = t870;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t872;
    *(uint8_t*)0x0 = t872;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t873;
    *(uint8_t*)0x0 = t873;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t874;
    *(uint8_t*)0x0 = t874;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t875;
    *(uint8_t*)0x0 = t875;
```
