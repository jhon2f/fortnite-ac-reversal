# Devirtualized pseudocode — chain driver_140492416

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140492416` |
| seed | `0x1bfb656f1ca2616e` |
| insns_emulated | `4000` |
| expected_insns | `883` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1405bd17d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3546 |
| raw mem_writes | 3145 |
| stmts after lifting | 6691 |
| constant-only writes before fold | 4657 |
| constant-only writes after fold  | 4657 |
| byte-stores coalesced | 321 |
| stmts killed by DCE | 3414 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x1
   r13 = 0x0
   rsp = 0x7fff001fed60
   rip = 0x1405bd181
```

## CSE common sub-expressions

```
    t1 = (v4410 * v2818)
    t2 = (v4423 ^ v4421)
    t3 = (v4425 * v4421)
    t4 = (v4436 >> 0x3c)
    t5 = (v4445 >> 0x20)
    t6 = (v4447 >> (zext<64>(extract<7:0>(v4438)) & 0x3f))
    t7 = (v4454 ^ v4432)
    t8 = (v4470 ^ v4468)
    t9 = (v4472 * v4468)
   t10 = (v4483 >> 0x3c)
   t11 = (v4492 >> 0x20)
   t12 = (v4494 >> (zext<64>(extract<7:0>(v4485)) & 0x3f))
   t13 = (v4461 * v4421)
   t14 = (v4501 ^ v4479)
   t15 = (v4512 * v4468)
   t16 = (v4508 ^ v4519)
   t17 = (v4532 ^ v4530)
   t18 = (v4534 * v4530)
   t19 = (v4545 >> 0x3c)
   t20 = (v4554 >> 0x20)
   t21 = (v4556 >> (zext<64>(extract<7:0>(v4547)) & 0x3f))
   t22 = (v4570 ^ v4523)
   t23 = (v4563 ^ v4541)
   t24 = (v4579 * v4530)
   t25 = (v4586 ^ v4519)
   t26 = (v4597 ^ v4590)
   t27 = (v4599 | v4572)
   t28 = (v4615 ^ v4613)
   t29 = (v4617 * v4613)
   t30 = (v4628 >> 0x3c)
   t31 = (v4637 >> 0x20)
   t32 = (v4639 >> (zext<64>(extract<7:0>(v4630)) & 0x3f))
   t33 = (v4646 ^ v4624)
   t34 = (v4653 * v4613)
   t35 = (v4660 ^ v4519)
   t36 = (v4671 ^ v4664)
   t37 = (v4673 | v4606)
   t38 = concat(0x0, ((v4726 == 1) ? 0x1 : 0x0))
   t39 = (v4417 ^ v4730)
   t40 = (v4732 * v4730)
   t41 = (v4743 >> 0x3c)
   t42 = (v4752 >> 0x20)
   t43 = (v4754 >> (zext<64>(extract<7:0>(v4745)) & 0x3f))
   t44 = (v4761 ^ v4739)
   t45 = (v4768 * v4730)
   t46 = (v4775 ^ v4519)
   t47 = (v4779 - v4400)
   t48 = (v4802 + v4794)
   t49 = (v4989 ^ v4985)
   t50 = (v4991 * v4985)
   t51 = (v5002 >> 0x3c)
   t52 = (v5011 >> 0x20)
   t53 = (v5013 >> (zext<64>(extract<7:0>(v5004)) & 0x3f))
   t54 = (v5020 ^ v4998)
   t55 = (v5036 ^ v5034)
   t56 = (v5038 * v5034)
   t57 = (v5049 >> 0x3c)
   t58 = (v5058 >> 0x20)
   t59 = (v5060 >> (zext<64>(extract<7:0>(v5051)) & 0x3f))
   t60 = (v5027 * v4985)
   t61 = (v5067 ^ v5045)
   t62 = (v5078 * v5034)
   t63 = (v5074 ^ v5085)
   t64 = (v5098 ^ v5096)
   t65 = (v5100 * v5096)
   t66 = (v5111 >> 0x3c)
   t67 = (v5120 >> 0x20)
   t68 = (v5122 >> (zext<64>(extract<7:0>(v5113)) & 0x3f))
   t69 = (v5136 ^ v5089)
   t70 = (v5129 ^ v5107)
   t71 = (v5145 * v5096)
   t72 = (v5152 ^ v5085)
   t73 = (v5163 ^ v5156)
   t74 = (v5165 | v5138)
   t75 = concat(extract<63:8>(v5107), ((v5205 == 1) ? 0x1 : 0x0))
   t76 = (v5211 ^ v5209)
   t77 = (v5213 * v5209)
   t78 = (v5224 >> 0x3c)
   t79 = (v5233 >> 0x20)
   t80 = (v5235 >> (zext<64>(extract<7:0>(v5226)) & 0x3f))
   t81 = concat(extract<63:8>(v5107), 0x0)
   t82 = (v5242 ^ v5220)
   t83 = (v5256 * v5209)
   t84 = (v5263 ^ v5085)
   t85 = concat(0x0, ((v5289 == 1) ? 0x1 : 0x0))
   t86 = (v5297 ^ v5295)
   t87 = (v5299 * v5295)
   t88 = (v5310 >> 0x3c)
   t89 = (v5319 >> 0x20)
   t90 = (v5321 >> (zext<64>(extract<7:0>(v5312)) & 0x3f))
   t91 = (v5328 ^ v5306)
   t92 = (v5355 * v5295)
   t93 = (v5362 ^ v5085)
   t94 = (v5384 - v4400)
   t95 = (v5426 + v5418)
   t96 = (v5503 & v5505)
   t97 = (v5507 + v5507)
   t98 = (v5501 + v5505)
   t99 = (v5522 - v5514)
  t100 = (v5543 >> 0x24)
  t101 = zext<?>(v5552)
  t102 = (v5524 & v5560)
  t103 = (v5587 >> 0x25)
  t104 = zext<?>(v5604)
  t105 = (v5526 & v5560)
  t106 = zext<?>(v5628)
  t107 = (v5629 << 0x25)
  t108 = (v5637 | v5613)
  t109 = zext<?>(v5655)
  t110 = zext<?>(v5663)
  t111 = zext<?>(v5672)
  t112 = zext<?>(v5685)
  t113 = (v5694 >> 0x1c)
  t114 = zext<?>(v5712)
  t115 = (v5722 * v2805)
  t116 = (v5724 - v5644)
  t117 = (v5720 * v5644)
  t118 = (v5751 - v5747)
  t119 = (v5747 + v5644)
  t120 = zext<?>(v5797)
  t121 = zext<?>(v5805)
  t122 = (v5681 >> 0x1d)
  t123 = zext<?>(v5831)
  t124 = concat(0x0, (((~(v5850) & ~(v5854)) == 1) ? 0x1 : 0x0))
  t125 = concat(0x0, (((~(v5867) & ~(v5871)) == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v5875)
  t127 = zext<?>(v5886)
  t128 = zext<?>(v5894)
  t129 = zext<?>(v5903)
  t130 = zext<?>(v5912)
  t131 = (v5904 << 0x1d)
  t132 = (v5806 | v5920)
  t133 = (v5945 >> 0x39)
  t134 = (v5943 >> 0x3a)
  t135 = concat(0x300, (((~(v5977) & ~(v5981)) == 1) ? 0x1 : 0x0))
  t136 = zext<?>(v5985)
  t137 = concat(extract<63:8>(v5986), ((v5999 == 1) ? 0x1 : 0x0))
  t138 = concat(0x0, ((((~(v5850) & ~(v5854)) == 1) ? 0x1 : 0x0) & ((v5999 == 1) ? 0x1 : 0x0)))
  t139 = concat(0x0, (((((~(v5850) & ~(v5854)) == 1) ? 0x1 : 0x0) & ((v5999 == 1) ? 0x1 : 0x0)) | (((~(v5977) & ~(v5981)) == 1) ? 0x1 : 0x0)))
  t140 = concat(extract<63:8>(v5986), (((~(v6019) & ~(v6023)) == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v6044)
  t142 = zext<?>(v6053)
  t143 = concat(0x1401b0d, ((v6067 == 1) ? 0x1 : 0x0))
  t144 = concat(0x0, ((((~(v5867) & ~(v5871)) == 1) ? 0x1 : 0x0) & ((v6067 == 1) ? 0x1 : 0x0)))
  t145 = concat(0x0, (((((~(v5867) & ~(v5871)) == 1) ? 0x1 : 0x0) & ((v6067 == 1) ? 0x1 : 0x0)) | (((~(v6019) & ~(v6023)) == 1) ? 0x1 : 0x0)))
  t146 = concat(extract<63:8>(v6093), (extract<7:0>(v6093) + (((((~(v5850) & ~(v5854)) == 1) ? 0x1 : 0x0) & ((v5999 == 1) ? 0x1 : 0x0)) | (((~(v5977) & ~(v5981)) == 1) ? 0x1 : 0x0))))
  t147 = concat(extract<63:8>(v6093), ((extract<7:0>(v6093) + (((((~(v5850) & ~(v5854)) == 1) ? 0x1 : 0x0) & ((v5999 == 1) ? 0x1 : 0x0)) | (((~(v5977) & ~(v5981)) == 1) ? 0x1 : 0x0))) - (((((~(v5867) & ~(v5871)) == 1) ? 0x1 : 0x0) & ((v6067 == 1) ? 0x1 : 0x0)) | (((~(v6019) & ~(v6023)) == 1) ? 0x1 : 0x0))))
  t148 = (v6117 & v5927)
  t149 = zext<?>(v6127)
  t150 = (v6128 << 0x3a)
  t151 = (v6119 - v5763)
  t152 = (v6137 + v6130)
  t153 = (v6383 * v6385)
  t154 = (v6385 - v5763)
  t155 = (v6387 - v5763)
  t156 = (v6534 * v6536)
  t157 = (v6589 * v6563)
  t158 = (v6595 * v6563)
  t159 = (v6669 - v6671)
  t160 = (v6681 + v6671)
  t161 = (v6730 * v6704)
  t162 = (v6736 * v6704)
  t163 = (v6809 * v6536)
  t164 = (v7012 - v6181)
  t165 = (v7040 + v7038)
  t166 = (v15006 * v15008)
  t167 = (v15016 * v15014)
  t168 = (v15022 * v15008)
  t169 = (v15008 & v15033)
  t170 = (v15068 | v15035)
  t171 = (v15079 * v15077)
  t172 = (v15044 * v15085)
  t173 = (v15077 * v15070)
  t174 = (v15070 * v15085)
  t175 = (v15081 + v15018)
  t176 = (v15087 + v15111)
  t177 = zext<?>(v15161)
  t178 = zext<?>(v15166)
  t179 = zext<?>(v15174)
  t180 = zext<?>(v15183)
  t181 = zext<?>(v15188)
  t182 = (v15197 >> 0x1d)
  t183 = zext<?>(v15215)
  t184 = (v15091 + v15127)
  t185 = (v15095 + v15127)
  t186 = zext<?>(v15390)
  t187 = zext<?>(v15398)
  t188 = (v15415 >> 0x1e)
  t189 = zext<?>(v15424)
  t190 = concat(0x0, (((~(v15443) & ~(v15447)) == 1) ? 0x1 : 0x0))
  t191 = concat(0x0, (((~(v15460) & ~(v15464)) == 1) ? 0x1 : 0x0))
  t192 = zext<?>(v15468)
  t193 = zext<?>(v15479)
  t194 = zext<?>(v15488)
  t195 = (v15489 << 0x1e)
  t196 = (v15399 | v15504)
  t197 = (v15159 >> 0x3b)
  t198 = zext<?>(v15545)
  t199 = zext<?>(v15555)
  t200 = (v15570 >> 0x3c)
  t201 = concat(extract<63:8>(v15518), (((~(v15581) & ~(v15585)) == 1) ? 0x1 : 0x0))
  t202 = zext<?>(v15589)
  t203 = concat(0x180, ((v15603 == 1) ? 0x1 : 0x0))
  t204 = concat(0x0, ((((~(v15443) & ~(v15447)) == 1) ? 0x1 : 0x0) & ((v15603 == 1) ? 0x1 : 0x0)))
  t205 = concat(0x0, (((((~(v15443) & ~(v15447)) == 1) ? 0x1 : 0x0) & ((v15603 == 1) ? 0x1 : 0x0)) | (((~(v15581) & ~(v15585)) == 1) ? 0x1 : 0x0)))
  t206 = concat(extract<63:8>(v15518), (((~(v15623) & ~(v15627)) == 1) ? 0x1 : 0x0))
  t207 = zext<?>(v15631)
  t208 = zext<?>(v15640)
  t209 = concat(extract<63:8>(v15546), ((v15654 == 1) ? 0x1 : 0x0))
  t210 = concat(0x0, ((((~(v15460) & ~(v15464)) == 1) ? 0x1 : 0x0) & ((v15654 == 1) ? 0x1 : 0x0)))
  t211 = concat(0x0, (((((~(v15460) & ~(v15464)) == 1) ? 0x1 : 0x0) & ((v15654 == 1) ? 0x1 : 0x0)) | (((~(v15623) & ~(v15627)) == 1) ? 0x1 : 0x0)))
  t212 = concat(extract<63:8>(v15680), (extract<7:0>(v15680) + (((((~(v15443) & ~(v15447)) == 1) ? 0x1 : 0x0) & ((v15603 == 1) ? 0x1 : 0x0)) | (((~(v15581) & ~(v15585)) == 1) ? 0x1 : 0x0))))
  t213 = concat(extract<63:8>(v15680), ((extract<7:0>(v15680) + (((((~(v15443) & ~(v15447)) == 1) ? 0x1 : 0x0) & ((v15603 == 1) ? 0x1 : 0x0)) | (((~(v15581) & ~(v15585)) == 1) ? 0x1 : 0x0))) - (((((~(v15460) & ~(v15464)) == 1) ? 0x1 : 0x0) & ((v15654 == 1) ? 0x1 : 0x0)) | (((~(v15623) & ~(v15627)) == 1) ? 0x1 : 0x0))))
  t214 = zext<?>(v15705)
  t215 = (v15706 << 0x3c)
  t216 = (v15511 & v15715)
  t217 = (v15717 + v15708)
  t218 = (v15724 + v15127)
  t219 = (v15839 - v15865)
  t220 = (v15845 - v15881)
  t221 = -(v15881)
  t222 = (v16334 - v16338)
  t223 = (v16576 - v16582)
  t224 = (v16584 + v16592)
  t225 = (v16606 & v16338)
  t226 = (v16332 * v16617)
  t227 = -(v16338)
  t228 = (v16635 + v16657)
  t229 = (v16882 + v16657)
  t230 = (v16894 + v16902)
  t231 = (v16912 * v16617)
  t232 = (v16914 + v16657)
  t233 = (v16926 * v16580)
  t234 = zext<?>(v19320)
  t235 = zext<?>(v19381)
  t236 = zext<?>(v19412)
  t237 = zext<?>(v19443)
  t238 = zext<?>(v19774)
  t239 = zext<?>(v19865)
  t240 = extract<63:56>(v2048)
  t241 = extract<55:48>(v2048)
  t242 = extract<47:40>(v2048)
  t243 = extract<39:32>(v2048)
  t244 = extract<31:24>(v2048)
  t245 = extract<23:16>(v2048)
  t246 = extract<15:8>(v2048)
  t247 = extract<63:56>(v2050)
  t248 = extract<55:48>(v2050)
  t249 = extract<47:40>(v2050)
  t250 = extract<39:32>(v2050)
  t251 = extract<31:24>(v2050)
  t252 = extract<23:16>(v2050)
  t253 = extract<15:8>(v2050)
  t254 = extract<63:56>(v2054)
  t255 = extract<55:48>(v2054)
  t256 = extract<47:40>(v2054)
  t257 = extract<39:32>(v2054)
  t258 = extract<31:24>(v2054)
  t259 = extract<23:16>(v2054)
  t260 = extract<15:8>(v2054)
  t261 = extract<63:56>(v2058)
  t262 = extract<55:48>(v2058)
  t263 = extract<47:40>(v2058)
  t264 = extract<39:32>(v2058)
  t265 = extract<31:24>(v2058)
  t266 = extract<23:16>(v2058)
  t267 = extract<15:8>(v2058)
  t268 = extract<63:56>(v2056)
  t269 = extract<55:48>(v2056)
  t270 = extract<47:40>(v2056)
  t271 = extract<39:32>(v2056)
  t272 = extract<31:24>(v2056)
  t273 = extract<23:16>(v2056)
  t274 = extract<15:8>(v2056)
  t275 = extract<63:56>(v2051)
  t276 = extract<55:48>(v2051)
  t277 = extract<47:40>(v2051)
  t278 = extract<39:32>(v2051)
  t279 = extract<31:24>(v2051)
  t280 = extract<23:16>(v2051)
  t281 = extract<15:8>(v2051)
  t282 = extract<63:56>(v2053)
  t283 = extract<55:48>(v2053)
  t284 = extract<47:40>(v2053)
  t285 = extract<39:32>(v2053)
  t286 = extract<31:24>(v2053)
  t287 = extract<23:16>(v2053)
  t288 = extract<15:8>(v2053)
  t289 = extract<63:56>(v2055)
  t290 = extract<55:48>(v2055)
  t291 = extract<47:40>(v2055)
  t292 = extract<39:32>(v2055)
  t293 = extract<31:24>(v2055)
  t294 = extract<23:16>(v2055)
  t295 = extract<15:8>(v2055)
  t296 = extract<63:56>(v2057)
  t297 = extract<55:48>(v2057)
  t298 = extract<47:40>(v2057)
  t299 = extract<39:32>(v2057)
  t300 = extract<31:24>(v2057)
  t301 = extract<23:16>(v2057)
  t302 = extract<15:8>(v2057)
  t303 = extract<63:56>(v2403)
  t304 = extract<55:48>(v2403)
  t305 = extract<47:40>(v2403)
  t306 = extract<39:32>(v2403)
  t307 = extract<31:24>(v2403)
  t308 = extract<23:16>(v2403)
  t309 = extract<15:8>(v2403)
  t310 = extract<63:56>(v2059)
  t311 = extract<55:48>(v2059)
  t312 = extract<47:40>(v2059)
  t313 = extract<39:32>(v2059)
  t314 = extract<31:24>(v2059)
  t315 = extract<23:16>(v2059)
  t316 = extract<15:8>(v2059)
  t317 = extract<63:56>(v2049)
  t318 = extract<55:48>(v2049)
  t319 = extract<47:40>(v2049)
  t320 = extract<39:32>(v2049)
  t321 = extract<31:24>(v2049)
  t322 = extract<23:16>(v2049)
  t323 = extract<15:8>(v2049)
  t324 = extract<63:56>(v2805)
  t325 = extract<55:48>(v2805)
  t326 = extract<47:40>(v2805)
  t327 = extract<39:32>(v2805)
  t328 = extract<31:24>(v2805)
  t329 = extract<23:16>(v2805)
  t330 = extract<15:8>(v2805)
  t331 = extract<63:56>(v2818)
  t332 = extract<55:48>(v2818)
  t333 = extract<47:40>(v2818)
  t334 = extract<39:32>(v2818)
  t335 = extract<31:24>(v2818)
  t336 = extract<23:16>(v2818)
  t337 = extract<15:8>(v2818)
  t338 = extract<63:56>(v3022)
  t339 = extract<55:48>(v3022)
  t340 = extract<47:40>(v3022)
  t341 = extract<39:32>(v3022)
  t342 = extract<31:24>(v3022)
  t343 = extract<23:16>(v3022)
  t344 = extract<15:8>(v3022)
  t345 = extract<63:56>(v3060)
  t346 = extract<55:48>(v3060)
  t347 = extract<47:40>(v3060)
  t348 = extract<39:32>(v3060)
  t349 = extract<31:24>(v3060)
  t350 = extract<23:16>(v3060)
  t351 = extract<15:8>(v3060)
  t352 = extract<63:56>(v3099)
  t353 = extract<55:48>(v3099)
  t354 = extract<47:40>(v3099)
  t355 = extract<39:32>(v3099)
  t356 = extract<31:24>(v3099)
  t357 = extract<23:16>(v3099)
  t358 = extract<15:8>(v3099)
  t359 = (v5267 - v5274)
  t360 = extract<63:56>(v5366)
  t361 = extract<55:48>(v5366)
  t362 = extract<47:40>(v5366)
  t363 = extract<39:32>(v5366)
  t364 = extract<31:24>(v5366)
  t365 = extract<23:16>(v5366)
  t366 = extract<15:8>(v5366)
  t367 = (extract<31:0>(v5545) & 0x600)
  t368 = (v5571 - v5564)
  t369 = ((extract<31:0>(v5589) + 0x300) + zext<?>(v5598))
  t370 = (v5571 - v5613)
  t371 = (v5604 - (v5552 + zext<?>(v5622)))
  t372 = (0x400 & extract<31:0>(v5653))
  t373 = (v5655 + v5655)
  t374 = (extract<31:0>(v5501) + 0x400)
  t375 = (v5672 - v5663)
  t376 = (extract<31:0>(v5696) & 0x60000)
  t377 = extract<63:56>(v5644)
  t378 = extract<55:48>(v5644)
  t379 = extract<47:40>(v5644)
  t380 = extract<39:32>(v5644)
  t381 = extract<31:24>(v5644)
  t382 = extract<23:16>(v5644)
  t383 = extract<15:8>(v5644)
  t384 = (v5672 & 0x1fffffff)
  t385 = (v5685 & 0x1fffffff)
  t386 = extract<31:0>((v5815 + v5824))
  t387 = (0x400 - v5797)
  t388 = (v5805 - v5797)
  t389 = (v5831 + extract<31:0>(v5856))
  t390 = (v5875 & 0x1fffffff)
  t391 = (v5875 - v5712)
  t392 = (v5894 - extract<31:0>(v5873))
  t393 = (0x1fffffff & v5903)
  t394 = (0x30000 - v5886)
  t395 = (extract<31:0>(v5815) + extract<31:0>(v5856))
  t396 = (v5985 & 0x1fffffff)
  t397 = (v5912 - v5886)
  t398 = (v5712 + extract<31:0>(v5873))
  t399 = -(v6044)
  t400 = (v6053 & 0x1fffffff)
  t401 = ((extract<7:0>(v6093) + (((((~(v5850) & ~(v5854)) == 1) ? 0x1 : 0x0) & ((v5999 == 1) ? 0x1 : 0x0)) | (((~(v5977) & ~(v5981)) == 1) ? 0x1 : 0x0))) - (((((~(v5867) & ~(v5871)) == 1) ? 0x1 : 0x0) & ((v6067 == 1) ? 0x1 : 0x0)) | (((~(v6019) & ~(v6023)) == 1) ? 0x1 : 0x0)))
  t402 = zext<?>(v6126)
  t403 = extract<63:56>(v6500)
  t404 = extract<55:48>(v6500)
  t405 = extract<47:40>(v6500)
  t406 = extract<39:32>(v6500)
  t407 = extract<31:24>(v6500)
  t408 = extract<23:16>(v6500)
  t409 = extract<15:8>(v6500)
  t410 = extract<63:56>(v6643)
  t411 = extract<55:48>(v6643)
  t412 = extract<47:40>(v6643)
  t413 = extract<39:32>(v6643)
  t414 = extract<31:24>(v6643)
  t415 = extract<23:16>(v6643)
  t416 = extract<15:8>(v6643)
  t417 = extract<63:56>(v6685)
  t418 = extract<55:48>(v6685)
  t419 = extract<47:40>(v6685)
  t420 = extract<39:32>(v6685)
  t421 = extract<31:24>(v6685)
  t422 = extract<23:16>(v6685)
  t423 = extract<15:8>(v6685)
  t424 = extract<63:56>(v6782)
  t425 = extract<55:48>(v6782)
  t426 = extract<47:40>(v6782)
  t427 = extract<39:32>(v6782)
  t428 = extract<31:24>(v6782)
  t429 = extract<23:16>(v6782)
  t430 = extract<15:8>(v6782)
  t431 = extract<63:56>(v7203)
  t432 = extract<55:48>(v7203)
  t433 = extract<47:40>(v7203)
  t434 = extract<39:32>(v7203)
  t435 = extract<31:24>(v7203)
  t436 = extract<23:16>(v7203)
  t437 = extract<15:8>(v7203)
  t438 = extract<63:56>(v7243)
  t439 = extract<55:48>(v7243)
  t440 = extract<47:40>(v7243)
  t441 = extract<39:32>(v7243)
  t442 = extract<31:24>(v7243)
  t443 = extract<23:16>(v7243)
  t444 = extract<15:8>(v7243)
  t445 = extract<63:56>(v7256)
  t446 = extract<55:48>(v7256)
  t447 = extract<47:40>(v7256)
  t448 = extract<39:32>(v7256)
  t449 = extract<31:24>(v7256)
  t450 = extract<23:16>(v7256)
  t451 = extract<15:8>(v7256)
  t452 = extract<63:56>(v7424)
  t453 = extract<55:48>(v7424)
  t454 = extract<47:40>(v7424)
  t455 = extract<39:32>(v7424)
  t456 = extract<31:24>(v7424)
  t457 = extract<23:16>(v7424)
  t458 = extract<15:8>(v7424)
  t459 = extract<63:56>(v7437)
  t460 = extract<55:48>(v7437)
  t461 = extract<47:40>(v7437)
  t462 = extract<39:32>(v7437)
  t463 = extract<31:24>(v7437)
  t464 = extract<23:16>(v7437)
  t465 = extract<15:8>(v7437)
  t466 = extract<63:56>(v7463)
  t467 = extract<55:48>(v7463)
  t468 = extract<47:40>(v7463)
  t469 = extract<39:32>(v7463)
  t470 = extract<31:24>(v7463)
  t471 = extract<23:16>(v7463)
  t472 = extract<15:8>(v7463)
  t473 = extract<63:56>(v7515)
  t474 = extract<55:48>(v7515)
  t475 = extract<47:40>(v7515)
  t476 = extract<39:32>(v7515)
  t477 = extract<31:24>(v7515)
  t478 = extract<23:16>(v7515)
  t479 = extract<15:8>(v7515)
  t480 = extract<63:56>(v7528)
  t481 = extract<55:48>(v7528)
  t482 = extract<47:40>(v7528)
  t483 = extract<39:32>(v7528)
  t484 = extract<31:24>(v7528)
  t485 = extract<23:16>(v7528)
  t486 = extract<15:8>(v7528)
  t487 = extract<31:0>(v15159)
  t488 = (v15161 & 0x400)
  t489 = (v15166 + v15166)
  t490 = extract<31:0>((v15159 + v15164))
  t491 = (v15183 - v15174)
  t492 = (extract<31:0>(v15199) & 0x30000)
  t493 = extract<63:56>(v15127)
  t494 = extract<55:48>(v15127)
  t495 = extract<47:40>(v15127)
  t496 = extract<39:32>(v15127)
  t497 = extract<31:24>(v15127)
  t498 = extract<23:16>(v15127)
  t499 = extract<15:8>(v15127)
  t500 = extract<63:56>(v15326)
  t501 = extract<55:48>(v15326)
  t502 = extract<47:40>(v15326)
  t503 = extract<39:32>(v15326)
  t504 = extract<31:24>(v15326)
  t505 = extract<23:16>(v15326)
  t506 = extract<15:8>(v15326)
  t507 = extract<63:56>(v15360)
  t508 = extract<55:48>(v15360)
  t509 = extract<47:40>(v15360)
  t510 = extract<39:32>(v15360)
  t511 = extract<31:24>(v15360)
  t512 = extract<23:16>(v15360)
  t513 = extract<15:8>(v15360)
  t514 = (v15183 & 0x3fffffff)
  t515 = (v15188 & 0x3fffffff)
  t516 = extract<31:0>((v15417 + v15408))
  t517 = (0x400 - v15390)
  t518 = (v15398 - v15390)
  t519 = (v15424 + extract<31:0>(v15449))
  t520 = (v15468 - v15215)
  t521 = (v15479 - extract<31:0>(v15466))
  t522 = extract<31:24>(v15488)
  t523 = extract<23:16>(v15488)
  t524 = extract<15:8>(v15488)
  t525 = extract<7:0>(v15488)
  t526 = (v15468 & 0x3fffffff)
  t527 = (v15488 & 0x3fffffff)
  t528 = (0x18000 - v15545)
  t529 = (extract<31:0>(v15417) + extract<31:0>(v15449))
  t530 = (v15589 & 0x3fffffff)
  t531 = (v15555 - v15545)
  t532 = (v15215 + extract<31:0>(v15466))
  t533 = -(v15631)
  t534 = (v15640 & 0x3fffffff)
  t535 = ((extract<7:0>(v15680) + (((((~(v15443) & ~(v15447)) == 1) ? 0x1 : 0x0) & ((v15603 == 1) ? 0x1 : 0x0)) | (((~(v15581) & ~(v15585)) == 1) ? 0x1 : 0x0))) - (((((~(v15460) & ~(v15464)) == 1) ? 0x1 : 0x0) & ((v15654 == 1) ? 0x1 : 0x0)) | (((~(v15623) & ~(v15627)) == 1) ? 0x1 : 0x0)))
  t536 = zext<?>(v15704)
  t537 = extract<63:56>(v15814)
  t538 = extract<55:48>(v15814)
  t539 = extract<47:40>(v15814)
  t540 = extract<39:32>(v15814)
  t541 = extract<31:24>(v15814)
  t542 = extract<23:16>(v15814)
  t543 = extract<15:8>(v15814)
  t544 = extract<63:56>(v16102)
  t545 = extract<55:48>(v16102)
  t546 = extract<47:40>(v16102)
  t547 = extract<39:32>(v16102)
  t548 = extract<31:24>(v16102)
  t549 = extract<23:16>(v16102)
  t550 = extract<15:8>(v16102)
  t551 = extract<63:56>(v16617)
  t552 = extract<55:48>(v16617)
  t553 = extract<47:40>(v16617)
  t554 = extract<39:32>(v16617)
  t555 = extract<31:24>(v16617)
  t556 = extract<23:16>(v16617)
  t557 = extract<15:8>(v16617)
  t558 = extract<63:56>(v17756)
  t559 = extract<55:48>(v17756)
  t560 = extract<47:40>(v17756)
  t561 = extract<39:32>(v17756)
  t562 = extract<31:24>(v17756)
  t563 = extract<23:16>(v17756)
  t564 = extract<15:8>(v17756)
  t565 = extract<63:56>(v17769)
  t566 = extract<55:48>(v17769)
  t567 = extract<47:40>(v17769)
  t568 = extract<39:32>(v17769)
  t569 = extract<31:24>(v17769)
  t570 = extract<23:16>(v17769)
  t571 = extract<15:8>(v17769)
  t572 = extract<63:56>(v17050)
  t573 = extract<55:48>(v17050)
  t574 = extract<47:40>(v17050)
  t575 = extract<39:32>(v17050)
  t576 = extract<31:24>(v17050)
  t577 = extract<23:16>(v17050)
  t578 = extract<15:8>(v17050)
  t579 = concat(v18149, v18150, v18151, v18152, v18153, v18154, v18155, v18156, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t580 = concat(v17846, v17847, v17848, v17849, v17850, v17851, v17852, v17853, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t581 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v17835, v17836, v17837, v17838, v17839, v17840, v17841, v17842)
  t582 = concat(v17822, v17823, v17824, v17825, v17826, v17827, v17828, v17829, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t583 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v17772, v17773, v17774, v17775, v17776, v17777, v17778, v17779)
  t584 = concat(v17759, v17760, v17761, v17762, v17763, v17764, v17765, v17766, v17746, v17747, v17748, v17749, v17750, v17751, v17752, v17753)
  t585 = extract<63:56>(v19080)
  t586 = extract<55:48>(v19080)
  t587 = extract<47:40>(v19080)
  t588 = extract<39:32>(v19080)
  t589 = extract<31:24>(v19080)
  t590 = extract<23:16>(v19080)
  t591 = extract<15:8>(v19080)
  t592 = extract<63:56>(v20254)
  t593 = extract<55:48>(v20254)
  t594 = extract<47:40>(v20254)
  t595 = extract<39:32>(v20254)
  t596 = extract<31:24>(v20254)
  t597 = extract<23:16>(v20254)
  t598 = extract<15:8>(v20254)
  t599 = extract<63:56>(v20267)
  t600 = extract<55:48>(v20267)
  t601 = extract<47:40>(v20267)
  t602 = extract<39:32>(v20267)
  t603 = extract<31:24>(v20267)
  t604 = extract<23:16>(v20267)
  t605 = extract<15:8>(v20267)
  t606 = extract<63:56>(v20319)
  t607 = extract<55:48>(v20319)
  t608 = extract<47:40>(v20319)
  t609 = extract<39:32>(v20319)
  t610 = extract<31:24>(v20319)
  t611 = extract<23:16>(v20319)
  t612 = extract<15:8>(v20319)
  t613 = extract<63:56>(v20332)
  t614 = extract<55:48>(v20332)
  t615 = extract<47:40>(v20332)
  t616 = extract<39:32>(v20332)
  t617 = extract<31:24>(v20332)
  t618 = extract<23:16>(v20332)
  t619 = extract<15:8>(v20332)
  t620 = extract<63:56>(v20345)
  t621 = extract<55:48>(v20345)
  t622 = extract<47:40>(v20345)
  t623 = extract<39:32>(v20345)
  t624 = extract<31:24>(v20345)
  t625 = extract<23:16>(v20345)
  t626 = extract<15:8>(v20345)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141172c97: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141cd2445: mov rbp, rsp
    rbp = v2770;

    // 0x141cd244f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141cd2457: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141cd2460: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141cd2469: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x141cd2471: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x141cd24e4: sub rcx, rsi
    rcx = v2956;

    // 0x141cd2504: add rax, rsi
    rax = v2995;

    // 0x141cd2507: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141cd2517: add rax, r8
    rax = v3014;

    // 0x141cd251a: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141cd2526: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141cd2535: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141cd2553: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141cd2577: mov r8, rdi
    r8 = v3114;

    // 0x141cd257a: xor r8, rax
    r8 = v3116;

    // 0x141cd2581: mov rcx, r8
    rcx = v3127;

    // 0x141cd2588: mov rsi, r8
    rsi = v3127;

    // 0x141cd259f: mov r11, rdi
    r11 = v3114;

    // 0x141cd25a2: xor r11, r10
    r11 = v3163;

    // 0x141cd25a9: mov rcx, r11
    rcx = v3174;

    // 0x141cd25b0: mov r8, r11
    r8 = v3174;

    // 0x141cd25d2: mov r10, rdi
    r10 = v3114;

    // 0x141cd25d5: xor r10, rax
    r10 = v3225;

    // 0x141cd25dc: mov rcx, r10
    rcx = v3236;

    // 0x141cd25e3: mov r11, r10
    r11 = v3236;

    // 0x141cd263b: or r8, rcx
    r8 = v3267;

    // 0x141cd264b: mov r11, rdi
    r11 = v3114;

    // 0x141cd264e: xor r11, r8
    r11 = v3357;

    // 0x141cd2655: mov rcx, r11
    rcx = v3368;

    // 0x141cd265c: mov r14, r11
    r14 = v3368;

    // 0x141cd26bd: mov r12, rdi
    r12 = v3114;

    // 0x141cd26c0: xor r12, r11
    r12 = v3476;

    // 0x141cd26c7: mov rcx, r12
    rcx = v3498;

    // 0x141cd26ce: mov r10, r12
    r10 = v3498;

    // 0x141cd26e2: mov rbx, rdi
    rbx = v3114;

    // 0x141cd26e5: xor rbx, rdx
    rbx = v3527;

    // 0x141cd26ec: mov rcx, rbx
    rcx = v3538;

    // 0x141cd26f3: mov r9, rbx
    r9 = v3538;

    // 0x141cd2725: mov r11, rdi
    r11 = v3114;

    // 0x141cd2728: xor r11, r10
    r11 = v3605;

    // 0x141cd272f: mov rcx, r11
    rcx = v3616;

    // 0x141cd2736: mov rbx, r11
    rbx = v3616;

    // 0x141cd2757: mov r12, qword ptr [rbp - 8]
    r12 = v3429;

    // 0x141cd275b: imul r8, r12
    r8 = v3456;

    // 0x141cd2762: or rcx, rdx
    rcx = v3598;

    // 0x141cd2773: mov rbx, rdi
    rbx = v3114;

    // 0x141cd2776: xor rbx, rdx
    rbx = v3694;

    // 0x141cd277d: mov rcx, rbx
    rcx = v3705;

    // 0x141cd2784: mov r10, rbx
    r10 = v3705;

    // 0x141cd2795: mov rcx, r9
    rcx = v3585;

    // 0x141cd27b3: imul r15, rcx
    r15 = v3468;

    // 0x141cd27b7: mov r11, rcx
    r11 = v3768;

    // 0x141cd27db: mov r15, qword ptr [rbp - 0x30]
    r15 = v2861;

    // 0x141cd27e3: sub rax, rcx
    rax = v3823;

    // 0x141cd27e6: add r13, rcx
    r13 = v3831;

    // 0x141cd27ee: add r13, rax
    r13 = v3853;

    // 0x141cd2802: mov r13, qword ptr [rbp - 0x20]
    r13 = v2833;

    // 0x141cd283b: add rcx, rdx
    rcx = v3932;

    // 0x141cd284f: mov rdx, rdi
    rdx = v3114;

    // 0x141cd2852: xor rdx, rax
    rdx = v3963;

    // 0x141cd2859: mov rcx, rdx
    rcx = v3974;

    // 0x141cd2860: mov r8, rdx
    r8 = v3974;

    // 0x141cd2874: mov rbx, r8
    rbx = v4014;

    // 0x141cd2885: mov rsi, rdi
    rsi = v3114;

    // 0x141cd2888: mov r8, rdi
    r8 = v3114;

    // 0x141cd288b: xor rsi, rdx
    rsi = v4034;

    // 0x141cd2892: mov rcx, rsi
    rcx = v4047;

    // 0x141cd2899: mov rax, rsi
    rax = v4047;

    // 0x141cd28c4: mov r10, r8
    r10 = v4038;

    // 0x141cd28c7: mov rsi, r8
    rsi = v4038;

    // 0x141cd28ca: xor rsi, rdx
    rsi = v4103;

    // 0x141cd28d1: mov rcx, rsi
    rcx = v4116;

    // 0x141cd28d8: mov r8, rsi
    r8 = v4116;

    // 0x141cd2906: imul rdx, r12
    rdx = v4174;

    // 0x141cd291d: mov r8, r10
    r8 = v4105;

    // 0x141cd2920: mov rbx, r10
    rbx = v4105;

    // 0x141cd2923: xor r8, rdi
    r8 = v4202;

    // 0x141cd292a: mov rcx, r8
    rcx = v4215;

    // 0x141cd2931: mov r10, r8
    r10 = v4215;

    // 0x141cd295c: mov r8, rcx
    r8 = v4276;

    // 0x141cd296d: mov rdi, rbx
    rdi = v4206;

    // 0x141cd2974: xor rdi, rsi
    rdi = v4296;

    // 0x141cd297b: mov rcx, rdi
    rcx = v4318;

    // 0x141cd2982: mov r10, rdi
    r10 = v4318;

    // 0x141cd299a: mov rax, r10
    rax = v4358;

    // 0x141cd29b1: add r14, rdx
    r14 = v4182;

    // 0x141cd29c1: imul rax, qword ptr [rbp - 0x68]
    rax = t1;

    // 0x141cd29d0: mov rdx, rax
    rdx = v4417;

    // 0x141cd29d3: xor rdx, rdi
    rdx = t2;

    // 0x141cd29d6: imul rdx, rdi
    rdx = t3;

    // 0x141cd29da: mov rcx, rdx
    rcx = v4432;

    // 0x141cd29dd: shr rcx, 0x3c
    rcx = t4;

    // 0x141cd29e1: mov rsi, rdx
    rsi = v4432;

    // 0x141cd29e4: shr rsi, 0x20
    rsi = t5;

    // 0x141cd29e8: shr rsi, cl
    rsi = t6;

    // 0x141cd29eb: xor rsi, rdx
    rsi = t7;

    // 0x141cd29f8: mov r10, rax
    r10 = v4417;

    // 0x141cd29fb: xor r10, r8
    r10 = t8;

    // 0x141cd29fe: imul r10, r8
    r10 = t9;

    // 0x141cd2a02: mov rcx, r10
    rcx = v4479;

    // 0x141cd2a05: shr rcx, 0x3c
    rcx = t10;

    // 0x141cd2a09: mov rdx, r10
    rdx = v4479;

    // 0x141cd2a0c: shr rdx, 0x20
    rdx = t11;

    // 0x141cd2a10: shr rdx, cl
    rdx = t12;

    // 0x141cd2a13: imul rsi, rdi
    rsi = t13;

    // 0x141cd2a17: xor rdx, r10
    rdx = t14;

    // 0x141cd2a1a: imul rdx, r8
    rdx = t15;

    // 0x141cd2a1e: xor rsi, rdx
    rsi = t16;

    // 0x141cd2a2b: mov r8, rax
    r8 = v4417;

    // 0x141cd2a2e: xor r8, rdi
    r8 = t17;

    // 0x141cd2a31: imul r8, rdi
    r8 = t18;

    // 0x141cd2a35: mov rcx, r8
    rcx = v4541;

    // 0x141cd2a38: shr rcx, 0x3c
    rcx = t19;

    // 0x141cd2a3c: mov r10, r8
    r10 = v4541;

    // 0x141cd2a3f: shr r10, 0x20
    r10 = t20;

    // 0x141cd2a43: shr r10, cl
    r10 = t21;

    // 0x141cd2a50: xor rcx, rsi
    rcx = t22;

    // 0x141cd2a53: xor r10, r8
    r10 = t23;

    // 0x141cd2a56: imul r10, rdi
    r10 = t24;

    // 0x141cd2a5a: xor r10, rdx
    r10 = t25;

    // 0x141cd2a67: xor rsi, r10
    rsi = t26;

    // 0x141cd2a6a: or rsi, rcx
    rsi = t27;

    // 0x141cd2a77: mov r8, rax
    r8 = v4417;

    // 0x141cd2a7a: xor r8, rdi
    r8 = t28;

    // 0x141cd2a7d: imul r8, rdi
    r8 = t29;

    // 0x141cd2a81: mov rcx, r8
    rcx = v4624;

    // 0x141cd2a84: shr rcx, 0x3c
    rcx = t30;

    // 0x141cd2a88: mov r10, r8
    r10 = v4624;

    // 0x141cd2a8b: shr r10, 0x20
    r10 = t31;

    // 0x141cd2a8f: shr r10, cl
    r10 = t32;

    // 0x141cd2a92: xor r10, r8
    r10 = t33;

    // 0x141cd2a95: imul r10, rdi
    r10 = t34;

    // 0x141cd2a99: xor r10, rdx
    r10 = t35;

    // 0x141cd2aa6: xor rcx, r10
    rcx = t36;

    // 0x141cd2ac9: or rcx, rsi
    rcx = t37;

    // 0x141cd2acc: sete dil
    rdi = t38;

    // 0x141cd2ada: xor rax, rsi
    rax = t39;

    // 0x141cd2add: imul rax, rsi
    rax = t40;

    // 0x141cd2ae1: mov rcx, rax
    rcx = v4739;

    // 0x141cd2ae4: shr rcx, 0x3c
    rcx = t41;

    // 0x141cd2ae8: mov r10, rax
    r10 = v4739;

    // 0x141cd2aeb: shr r10, 0x20
    r10 = t42;

    // 0x141cd2aef: shr r10, cl
    r10 = t43;

    // 0x141cd2af2: xor r10, rax
    r10 = t44;

    // 0x141cd2af5: imul r10, rsi
    r10 = t45;

    // 0x141cd2af9: xor r10, rdx
    r10 = t46;

    // 0x141cd2afc: sub r10, r14
    r10 = t47;

    // 0x141cd2aff: sub r10, r13
    r10 = v4786;

    // 0x141cd2b0c: add r8, r10
    r8 = t48;

    // 0x141cd2b0f: mov rax, r15
    rax = v3839;

    // 0x141cd2b2c: mov rdx, rbx
    rdx = v4206;

    // 0x141cd2b2f: xor rdx, rax
    rdx = v4850;

    // 0x141cd2b36: mov rcx, rdx
    rcx = v4861;

    // 0x141cd2b3d: mov rsi, rdx
    rsi = v4861;

    // 0x141cd2b5c: mov rax, rsi
    rax = v4901;

    // 0x141cd2b62: sub rax, r13
    rax = v4925;

    // 0x141cd2b65: sub rax, r8
    rax = v4933;

    // 0x141cd2b7d: lea rax, [r10 + r14]
    rax = v4400;

    // 0x141cd2b81: add rax, rsi
    rax = v4965;

    // 0x141cd2b9b: mov r15, qword ptr [rbp - 0x48]
    r15 = v3022;

    // 0x141cd2b9f: mov rax, r15
    rax = v4987;

    // 0x141cd2ba2: xor rax, rbx
    rax = t49;

    // 0x141cd2ba5: imul rax, rbx
    rax = t50;

    // 0x141cd2ba9: mov rcx, rax
    rcx = v4998;

    // 0x141cd2bac: shr rcx, 0x3c
    rcx = t51;

    // 0x141cd2bb0: mov r11, rax
    r11 = v4998;

    // 0x141cd2bb3: shr r11, 0x20
    r11 = t52;

    // 0x141cd2bb7: shr r11, cl
    r11 = t53;

    // 0x141cd2bba: xor r11, rax
    r11 = t54;

    // 0x141cd2bc7: mov r12, r15
    r12 = v4987;

    // 0x141cd2bca: xor r12, r9
    r12 = t55;

    // 0x141cd2bcd: imul r12, r9
    r12 = t56;

    // 0x141cd2bd1: mov rcx, r12
    rcx = v5045;

    // 0x141cd2bd4: shr rcx, 0x3c
    rcx = t57;

    // 0x141cd2bd8: mov rax, r12
    rax = v5045;

    // 0x141cd2bdb: shr rax, 0x20
    rax = t58;

    // 0x141cd2bdf: shr rax, cl
    rax = t59;

    // 0x141cd2be2: imul r11, rbx
    r11 = t60;

    // 0x141cd2be6: xor rax, r12
    rax = t61;

    // 0x141cd2be9: imul rax, r9
    rax = t62;

    // 0x141cd2bed: xor r11, rax
    r11 = t63;

    // 0x141cd2bfa: mov rbx, r15
    rbx = v4987;

    // 0x141cd2bfd: xor rbx, r9
    rbx = t64;

    // 0x141cd2c00: imul rbx, r9
    rbx = t65;

    // 0x141cd2c04: mov rcx, rbx
    rcx = v5107;

    // 0x141cd2c07: shr rcx, 0x3c
    rcx = t66;

    // 0x141cd2c0b: mov r12, rbx
    r12 = v5107;

    // 0x141cd2c0e: shr r12, 0x20
    r12 = t67;

    // 0x141cd2c12: shr r12, cl
    r12 = t68;

    // 0x141cd2c1f: xor rcx, r11
    rcx = t69;

    // 0x141cd2c22: xor r12, rbx
    r12 = t70;

    // 0x141cd2c25: imul r12, r9
    r12 = t71;

    // 0x141cd2c29: xor r12, rax
    r12 = t72;

    // 0x141cd2c36: xor r9, r12
    r9 = t73;

    // 0x141cd2c39: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2922;

    // 0x141cd2c3d: mov r11, qword ptr [rbp - 0x20]
    r11 = v2833;

    // 0x141cd2c53: or r9, rcx
    r9 = t74;

    // 0x141cd2c56: sete bl
    rbx = t75;

    // 0x141cd2c63: mov r11, r15
    r11 = v4987;

    // 0x141cd2c66: xor r11, r9
    r11 = t76;

    // 0x141cd2c69: imul r11, r9
    r11 = t77;

    // 0x141cd2c6d: mov rcx, r11
    rcx = v5220;

    // 0x141cd2c70: shr rcx, 0x3c
    rcx = t78;

    // 0x141cd2c74: mov r12, r11
    r12 = v5220;

    // 0x141cd2c77: shr r12, 0x20
    r12 = t79;

    // 0x141cd2c7b: shr r12, cl
    r12 = t80;

    // 0x141cd2c7e: and bl, dl
    rbx = t81;

    // 0x141cd2c80: xor r12, r11
    r12 = t82;

    // 0x141cd2c83: imul r12, r9
    r12 = t83;

    // 0x141cd2c87: xor r12, rax
    r12 = t84;

    // 0x141cd2c99: sete dl
    rdx = t85;

    // 0x141cd2c9c: mov r12, rdx
    r12 = v5291;

    // 0x141cd2ca9: mov r11, r15
    r11 = v4987;

    // 0x141cd2cac: xor r11, r9
    r11 = t86;

    // 0x141cd2caf: imul r11, r9
    r11 = t87;

    // 0x141cd2cb3: mov rcx, r11
    rcx = v5306;

    // 0x141cd2cb6: shr rcx, 0x3c
    rcx = t88;

    // 0x141cd2cba: mov rdx, r11
    rdx = v5306;

    // 0x141cd2cbd: shr rdx, 0x20
    rdx = t89;

    // 0x141cd2cc1: shr rdx, cl
    rdx = t90;

    // 0x141cd2cce: xor rdx, r11
    rdx = t91;

    // 0x141cd2cd1: imul rdx, r9
    rdx = t92;

    // 0x141cd2cd5: xor rdx, rax
    rdx = t93;

    // 0x141cd2cdf: mov rax, rdx
    rax = v5366;

    // 0x141cd2ce2: sub rax, r14
    rax = t94;

    // 0x141cd2ce5: sub rax, r13
    rax = v5386;

    // 0x141cd2ce8: sub rax, r8
    rax = v5394;

    // 0x141cd2ceb: sub rax, rsi
    rax = v5402;

    // 0x141cd2cee: sub rax, rdi
    rax = v5410;

    // 0x141cd2cfb: add rcx, rax
    rcx = t95;

    // 0x141cd2d02: add r14, r10
    r14 = v5436;

    // 0x141cd2d05: add r14, rsi
    r14 = v5444;

    // 0x141cd2d08: add r14, rdi
    r14 = v5452;

    // 0x141cd2d1c: add rax, rcx
    rax = v5470;

    // 0x141cd2d23: mov r9, r15
    r9 = v4987;

    // 0x141cd2d26: mov rdx, r15
    rdx = v4987;

    // 0x141cd2d29: mov r15, qword ptr [rbp - 0x40]
    r15 = v2982;

    // 0x141cd2d2d: and rdx, r15
    rdx = t96;

    // 0x141cd2d30: add rdx, rdx
    rdx = t97;

    // 0x141cd2d33: lea rax, [r9 + r15]
    rax = t98;

    // 0x141cd2d37: mov rcx, rax
    rcx = v5522;

    // 0x141cd2d3a: sub rax, rdx
    rax = t99;

    // 0x141cd2d3d: mov rdx, r15
    rdx = v5505;

    // 0x141cd2d44: mov rsi, r9
    rsi = v5501;

    // 0x141cd2d47: shr rsi, 0x24
    rsi = t100;

    // 0x141cd2d4b: and esi, edx
    rsi = t101;

    // 0x141cd2d57: mov rdi, r15
    rdi = v5505;

    // 0x141cd2d5d: and rcx, rdx
    rcx = t102;

    // 0x141cd2d60: mov r8, r15
    r8 = v5505;

    // 0x141cd2d67: mov r10, r9
    r10 = v5501;

    // 0x141cd2d6a: shr r10, 0x25
    r10 = t103;

    // 0x141cd2d71: adc r10d, r8d
    r10 = t104;

    // 0x141cd2d74: and rax, rdx
    rax = t105;

    // 0x141cd2d7a: sbb r10d, esi
    r10 = t106;

    // 0x141cd2d7d: shl r10, 0x25
    r10 = t107;

    // 0x141cd2d81: or r10, rax
    r10 = t108;

    // 0x141cd2d87: mov rax, r9
    rax = v5501;

    // 0x141cd2d8a: and ecx, eax
    rcx = t109;

    // 0x141cd2d8c: add ecx, ecx
    rcx = t110;

    // 0x141cd2d8e: add r9d, r15d
    r9 = t111;

    // 0x141cd2d91: mov rdx, rax
    rdx = v5653;

    // 0x141cd2d94: mov eax, r9d
    rax = t111;

    // 0x141cd2d97: sub r9d, ecx
    r9 = t112;

    // 0x141cd2d9a: mov rsi, rdx
    rsi = v5681;

    // 0x141cd2d9d: shr rsi, 0x1c
    rsi = t113;

    // 0x141cd2da1: mov rcx, r15
    rcx = v5505;

    // 0x141cd2da8: and esi, ecx
    rsi = t114;

    // 0x141cd2db8: imul r12, qword ptr [rbp - 0x60]
    r12 = t115;

    // 0x141cd2dc4: sub r12, r10
    r12 = t116;

    // 0x141cd2dc7: imul r12, qword ptr [rbp - 8]
    r12 = v5739;

    // 0x141cd2dcc: imul rcx, r10
    rcx = t117;

    // 0x141cd2dd0: sub rcx, r12
    rcx = t118;

    // 0x141cd2dd3: add r12, r10
    r12 = t119;

    // 0x141cd2deb: and eax, r10d
    rax = t120;

    // 0x141cd2dee: and r9d, r10d
    r9 = t121;

    // 0x141cd2df1: mov r13, rdx
    r13 = v5681;

    // 0x141cd2df4: shr rdx, 0x1d
    rdx = t122;

    // 0x141cd2df8: mov r11, r15
    r11 = v5505;

    // 0x141cd2dff: lea r14d, [rdx + r11]
    r14 = t123;

    // 0x141cd2e0a: seta dil
    rdi = t124;

    // 0x141cd2e14: seta r8b
    r8 = t125;

    // 0x141cd2e18: add r14d, edi
    r14 = t126;

    // 0x141cd2e1b: mov ebx, r14d
    rbx = t126;

    // 0x141cd2e1e: and ebx, r10d
    rbx = t127;

    // 0x141cd2e21: sub r14d, esi
    r14 = t128;

    // 0x141cd2e24: sub r14d, r8d
    r14 = t129;

    // 0x141cd2e27: and r10d, r14d
    r10 = t130;

    // 0x141cd2e2a: shl r14, 0x1d
    r14 = t131;

    // 0x141cd2e2e: or r9, r14
    r9 = t132;

    // 0x141cd2e31: mov r14, r15
    r14 = v5505;

    // 0x141cd2e38: mov rax, r13
    rax = v5813;

    // 0x141cd2e3b: mov rcx, r13
    rcx = v5813;

    // 0x141cd2e3e: shr rcx, 0x39
    rcx = t133;

    // 0x141cd2e49: shr rax, 0x3a
    rax = t134;

    // 0x141cd2e50: seta r11b
    r11 = t135;

    // 0x141cd2e54: add edx, edi
    rdx = t136;

    // 0x141cd2e5c: sete dl
    rdx = t137;

    // 0x141cd2e5f: and dil, dl
    rdi = t138;

    // 0x141cd2e62: or dil, r11b
    rdi = t139;

    // 0x141cd2e68: seta dl
    rdx = t140;

    // 0x141cd2e75: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3865;

    // 0x141cd2e7c: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v3944;

    // 0x141cd2e87: add esi, r8d
    rsi = t141;

    // 0x141cd2e8a: neg esi
    rsi = t142;

    // 0x141cd2e92: sete bl
    rbx = t143;

    // 0x141cd2e95: and r8b, bl
    r8 = t144;

    // 0x141cd2e98: or r8b, dl
    r8 = t145;

    // 0x141cd2e9b: add r8b, cl
    r8 = t145;

    // 0x141cd2e9e: add al, r14b
    rax = v5968;

    // 0x141cd2ea1: add al, dil
    rax = t146;

    // 0x141cd2ea4: sub al, r8b
    rax = t147;

    // 0x141cd2eb1: and r10, r9
    r10 = t148;

    // 0x141cd2eb4: movzx eax, al
    rax = t149;

    // 0x141cd2eb7: shl rax, 0x3a
    rax = t150;

    // 0x141cd2ebb: sub r10, r12
    r10 = t151;

    // 0x141cd2ebe: add r10, rax
    r10 = t152;

    // 0x141cd2ec1: mov rax, qword ptr [rbp - 0x18]
    rax = v4014;

    // 0x141cd2ec5: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4358;

    // 0x141cd2ed9: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4276;

    // 0x141cd2ee1: add r11, rax
    r11 = v6153;

    // 0x141cd2ee4: mov rax, qword ptr [rbp - 0x98]
    rax = v4901;

    // 0x141cd2efb: mov rdi, rdx
    rdi = v6201;

    // 0x141cd2efe: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4682;

    // 0x141cd2f05: mov r13, rdx
    r13 = v6211;

    // 0x141cd2f08: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5337;

    // 0x141cd2f0c: or r13, rsi
    r13 = v6215;

    // 0x141cd2f0f: mov rax, qword ptr [rbp - 8]
    rax = v3429;

    // 0x141cd2f13: or r13, rax
    r13 = v6224;

    // 0x141cd2f16: or r13, rcx
    r13 = v6226;

    // 0x141cd2f19: or rcx, rax
    rcx = v6224;

    // 0x141cd2f20: mov r9, qword ptr [rbp - 0x30]
    r9 = v4832;

    // 0x141cd2f36: imul r8, rcx
    r8 = v6275;

    // 0x141cd2f47: mov rcx, rdx
    rcx = v6211;

    // 0x141cd2f52: sub r8, rax
    r8 = v6277;

    // 0x141cd2f62: mov rax, qword ptr [rbp - 0xa8]
    rax = v4814;

    // 0x141cd2f71: sub r8, rdx
    r8 = v6308;

    // 0x141cd2f89: or r9, rax
    r9 = v6326;

    // 0x141cd2f96: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2805;

    // 0x141cd2f9a: imul rax, rbx
    rax = t153;

    // 0x141cd2f9e: sub rbx, r12
    rbx = t154;

    // 0x141cd2fa1: sub rax, r12
    rax = t155;

    // 0x141cd2fa4: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5771;

    // 0x141cd2fa8: lea r14, [r12 + rdx]
    r14 = v5763;

    // 0x141cd2fac: sub r10, rdx
    r10 = v6145;

    // 0x141cd2faf: sub rbx, rdx
    rbx = v6391;

    // 0x141cd2fb2: sub rax, rdx
    rax = v6399;

    // 0x141cd2fb9: mov r12, rcx
    r12 = v6291;

    // 0x141cd2fbc: add r14, r10
    r14 = v6409;

    // 0x141cd2fbf: sub rbx, r10
    rbx = v6419;

    // 0x141cd2fc2: sub rax, r10
    rax = v6427;

    // 0x141cd2fc5: mov rcx, r9
    rcx = v6376;

    // 0x141cd2fc8: mov r15, qword ptr [rbp - 0x90]
    r15 = v5183;

    // 0x141cd2fcf: or rcx, r15
    rcx = v6467;

    // 0x141cd2fd6: add r14, rbx
    r14 = v6441;

    // 0x141cd2fd9: sub rax, rbx
    rax = v6457;

    // 0x141cd2fe0: add rax, r14
    rax = v6480;

    // 0x141cd2fe3: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2673;

    // 0x141cd2fea: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5482;

    // 0x141cd2fff: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3099;

    // 0x141cd3003: imul rax, rsi
    rax = t156;

    // 0x141cd3007: sub rax, qword ptr [rbp - 0x50]
    rax = v6538;

    // 0x141cd300f: or r9, r12
    r9 = v6439;

    // 0x141cd3012: mov r10, r9
    r10 = v6554;

    // 0x141cd3015: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2818;

    // 0x141cd3039: add r12, rdx
    r12 = v6563;

    // 0x141cd3046: imul r10, rdx
    r10 = t157;

    // 0x141cd3054: imul r14, rdx
    r14 = t158;

    // 0x141cd3058: add r10, rbx
    r10 = v6591;

    // 0x141cd305b: add r14, rbx
    r14 = v6597;

    // 0x141cd3062: add r12, r10
    r12 = v6581;

    // 0x141cd3065: sub r14, r10
    r14 = v6609;

    // 0x141cd3068: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5337;

    // 0x141cd3070: add r14, r12
    r14 = v6621;

    // 0x141cd3077: or r13, rcx
    r13 = v6233;

    // 0x141cd307a: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3022;

    // 0x141cd307e: mov r10, qword ptr [rbp - 0x88]
    r10 = v5644;

    // 0x141cd3085: sub rcx, r10
    rcx = t159;

    // 0x141cd3088: imul r13, rcx
    r13 = v6673;

    // 0x141cd308c: add r13, r10
    r13 = t160;

    // 0x141cd3096: mov r14, qword ptr [rbp - 0xd0]
    r14 = v3060;

    // 0x141cd30bd: add rcx, r14
    rcx = v6704;

    // 0x141cd30ca: imul r9, r14
    r9 = t161;

    // 0x141cd30d8: imul rbx, r14
    rbx = t162;

    // 0x141cd30dc: add r9, r10
    r9 = v6732;

    // 0x141cd30df: add rbx, r10
    rbx = v6738;

    // 0x141cd30e6: add rcx, r9
    rcx = v6722;

    // 0x141cd30e9: sub rbx, r9
    rbx = v6750;

    // 0x141cd30f0: add rbx, rcx
    rbx = v6762;

    // 0x141cd30fa: add rax, qword ptr [rbp - 0x50]
    rax = v4206;

    // 0x141cd3108: imul rbx, rsi
    rbx = t163;

    // 0x141cd310c: sub rbx, rax
    rbx = v6811;

    // 0x141cd310f: mov r14, r15
    r14 = v6467;

    // 0x141cd3116: mov r15, qword ptr [rbp - 0x38]
    r15 = v6260;

    // 0x141cd311a: lea r9, [r11 + r15]
    r9 = v6181;

    // 0x141cd312f: sub r8, qword ptr [rbp - 8]
    r8 = v6343;

    // 0x141cd3144: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3073;

    // 0x141cd315d: add r12, rsi
    r12 = v6869;

    // 0x141cd317c: add rsi, r13
    rsi = v6891;

    // 0x141cd3183: add rsi, r12
    rsi = v6881;

    // 0x141cd3197: mov r14, qword ptr [rbp - 0xe0]
    r14 = v3086;

    // 0x141cd31a6: add rsi, r14
    rsi = v6934;

    // 0x141cd31b0: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3099;

    // 0x141cd31b4: sub rsi, rax
    rsi = v6963;

    // 0x141cd31b7: sub rsi, rbx
    rsi = v6965;

    // 0x141cd31ba: add rbx, rax
    rbx = v6801;

    // 0x141cd31c1: add rbx, rsi
    rbx = v6989;

    // 0x141cd31cb: mov rax, qword ptr [rbp - 0xa0]
    rax = v5366;

    // 0x141cd31d2: sub rax, r11
    rax = t164;

    // 0x141cd31d5: sub rax, r15
    rax = v7014;

    // 0x141cd31d8: sub rax, r10
    rax = v7022;

    // 0x141cd31db: mov rsi, rax
    rsi = v7030;

    // 0x141cd31e8: add rax, rsi
    rax = t165;

    // 0x141cd31ef: add r9, r10
    r9 = v7050;

    // 0x141cd3203: add rsi, rax
    rsi = v7068;

    // 0x141cd3217: imul rax, qword ptr [rbp - 0x10]
    rax = v7099;

    // 0x141cd321c: sub r8, rcx
    r8 = v6847;

    // 0x141cd3234: add rax, qword ptr [rbp - 0x18]
    rax = v7127;

    // 0x141cd3238: add rax, qword ptr [rbp - 0x40]
    rax = v7135;

    // 0x141cd323c: add rax, qword ptr [rbp - 8]
    rax = v7143;

    // 0x141cd3240: add rax, rcx
    rax = v7151;

    // 0x141cd3243: add rax, rsi
    rax = v7159;

    // 0x141cd3257: mov r12, rdi
    r12 = v6508;

    // 0x141cd3261: pop rbp
    rbp = v2057;

    // 0x140a43386: mov rbp, rsp
    rbp = v7208;

    // 0x140a43390: mov rax, qword ptr [r12]
    rax = v6510;

    // 0x140a4339b: mov rax, qword ptr [r12 + 8]
    rax = v6500;

    // 0x140a433a7: mov rax, qword ptr [r12 + 0x30]
    rax = v6643;

    // 0x140a433b3: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x140a433bb: mov rdi, qword ptr [r12 + 0x198]
    rdi = v7080;

    // 0x140a43404: mov rax, rdx
    rax = v7327;

    // 0x140a43407: mov rbx, rdx
    rbx = v7327;

    // 0x140a4340d: mov rdx, rax
    rdx = v7333;

    // 0x140a43427: add rcx, rsi
    rcx = v7365;

    // 0x140a43454: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x140a43460: mov rdx, qword ptr [r12 + 0x88]
    rdx = v6685;

    // 0x140a4346c: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140a4347b: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v6782;

    // 0x140a4348a: mov r8, qword ptr [r12 + 0xf0]
    r8 = v6913;

    // 0x140a434a8: mov rdx, qword ptr [r12 + 0x128]
    rdx = v6944;

    // 0x140a434b7: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x140a434c6: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x140a434d5: mov rdx, qword ptr [r12 + 0x170]
    rdx = v6993;

    // 0x140a434ff: mov rdx, rax
    rdx = v7333;

    // 0x140a43519: add rcx, rsi
    rcx = v7600;

    // 0x140a4353e: mov rdx, rax
    rdx = v7333;

    // 0x140a43558: add rcx, rsi
    rcx = v7664;

    // 0x140a43594: add rcx, rdx
    rcx = v7726;

    // 0x140a435c7: mov rax, r15
    rax = v7779;

    // 0x140a435da: mov r11, rcx
    r11 = v7799;

    // 0x140a435ee: mov r13, rdi
    r13 = v7271;

    // 0x140a435f1: mov rcx, rdx
    rcx = v7759;

    // 0x140a4360e: mov rcx, r11
    rcx = v7807;

    // 0x140a43615: add rdx, rcx
    rdx = v7843;

    // 0x140a43626: add rax, rdx
    rax = v7889;

    // 0x140a43644: mov rdx, r15
    rdx = v7779;

    // 0x140a43654: mov rdi, r11
    rdi = v7918;

    // 0x140a43657: xor rdi, rsi
    rdi = v7939;

    // 0x140a4365e: mov rcx, rdi
    rcx = v7950;

    // 0x140a43665: mov r8, rdi
    r8 = v7950;

    // 0x140a4366c: shr r8, cl
    r8 = v7965;

    // 0x140a43694: mov rsi, r11
    rsi = v7918;

    // 0x140a43697: xor rsi, rdx
    rsi = v8011;

    // 0x140a4369e: mov rcx, rsi
    rcx = v8022;

    // 0x140a436a5: mov rdi, rsi
    rdi = v8022;

    // 0x140a436b6: mov rcx, r10
    rcx = v7269;

    // 0x140a436bc: mov rbx, rcx
    rbx = v8064;

    // 0x140a436e0: mov rdx, r11
    rdx = v7918;

    // 0x140a436ea: xor rdx, r10
    rdx = v8094;

    // 0x140a436f1: mov rcx, rdx
    rcx = v8116;

    // 0x140a436f8: mov rdi, rdx
    rdi = v8116;

    // 0x140a4370c: mov r10, r8
    r10 = v8007;

    // 0x140a4372c: or rcx, rsi
    rcx = v8083;

    // 0x140a4373c: xor r11, rsi
    r11 = v8205;

    // 0x140a43743: mov rcx, r11
    rcx = v8214;

    // 0x140a4374a: mov r8, r11
    r8 = v8214;

    // 0x140a4377c: mov rdx, rcx
    rdx = v8279;

    // 0x140a43797: mov r8, rcx
    r8 = v8320;

    // 0x140a437bc: mov rcx, r15
    rcx = v7779;

    // 0x140a437cf: mov r10, rsi
    r10 = v8384;

    // 0x140a437e6: mov r11, rcx
    r11 = v8415;

    // 0x140a4380d: mov rax, qword ptr [rbp - 0x20]
    rax = v7853;

    // 0x140a43813: mov rcx, rax
    rcx = v8465;

    // 0x140a43816: imul rcx, r14
    rcx = v7981;

    // 0x140a4381d: mov r13, r9
    r13 = v7325;

    // 0x140a43834: mov rcx, rax
    rcx = v8465;

    // 0x140a43837: imul rcx, r10
    rcx = v8392;

    // 0x140a43854: mov r8, r14
    r8 = v8536;

    // 0x140a43857: xor r8, rdi
    r8 = v8538;

    // 0x140a4385e: mov rcx, r8
    rcx = v8549;

    // 0x140a43865: mov rdx, r8
    rdx = v8549;

    // 0x140a43879: mov r10, r14
    r10 = v8536;

    // 0x140a4387c: xor r10, r9
    r10 = v8578;

    // 0x140a43883: mov rcx, r10
    rcx = v8589;

    // 0x140a4388a: mov r11, r10
    r11 = v8589;

    // 0x140a438bc: mov r9, r14
    r9 = v8536;

    // 0x140a438bf: xor r9, r8
    r9 = v8656;

    // 0x140a438c6: mov rcx, r9
    rcx = v8667;

    // 0x140a438cd: mov r10, r9
    r10 = v8667;

    // 0x140a438ee: mov r11, rcx
    r11 = v8716;

    // 0x140a438fb: mov r9, r14
    r9 = v8536;

    // 0x140a438fe: xor r9, r8
    r9 = v8725;

    // 0x140a43905: mov rcx, r9
    rcx = v8736;

    // 0x140a4390c: mov r10, r9
    r10 = v8736;

    // 0x140a43978: mov rdx, rcx
    rdx = v8899;

    // 0x140a439c1: imul rbx, rdx
    rbx = v8455;

    // 0x140a439fc: mov rcx, rax
    rcx = v9129;

    // 0x140a43a0a: mov rdi, rcx
    rdi = v9136;

    // 0x140a43a14: mov r9, rdx
    r9 = v9072;

    // 0x140a43a24: mov r8, rdx
    r8 = v9190;

    // 0x140a43d69: mov rax, qword ptr [rbp - 0x88]
    rax = v7918;

    // 0x140a43d79: mov r10, qword ptr [rbp - 0x148]
    r10 = v8536;

    // 0x140a43d86: mov rsi, rax
    rsi = v10547;

    // 0x140a43d89: mov r8, rax
    r8 = v10547;

    // 0x140a43d9b: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v8903;

    // 0x140a43da6: mov r11, rdx
    r11 = v10610;

    // 0x140a43daf: or rcx, rsi
    rcx = v10630;

    // 0x140a43db4: mov rsi, r8
    rsi = v10573;

    // 0x140a43de1: or rcx, rax
    rcx = v10703;

    // 0x140a43deb: sub r12, rcx
    r12 = v10726;

    // 0x140a43df8: imul r12, qword ptr [rbp - 0x38]
    r12 = v10728;

    // 0x140a43e00: mov rcx, r10
    rcx = v10560;

    // 0x140a43e15: mov r8, qword ptr [rbp - 0x28]
    r8 = v8494;

    // 0x140a43e44: mov rdx, qword ptr [rbp - 0x30]
    rdx = v9057;

    // 0x140a43e52: mov rax, r8
    rax = v10785;

    // 0x140a43f1f: mov r9, qword ptr [rbp - 0x30]
    r9 = v9057;

    // 0x140a43f5e: mov rax, qword ptr [rbp - 0x80]
    rax = v8384;

    // 0x140a43f62: mov rsi, qword ptr [rbp - 0x38]
    rsi = v8991;

    // 0x140a43f66: imul rax, rsi
    rax = v11338;

    // 0x140a43f71: mov r12, qword ptr [rbp - 0x58]
    r12 = v7325;

    // 0x140a43f7d: mov rdx, rax
    rdx = v11356;

    // 0x140a43f9f: mov rax, qword ptr [rbp - 0xd0]
    rax = v7981;

    // 0x140a43fa6: mov rcx, rsi
    rcx = v11340;

    // 0x140a43fa9: imul rax, rsi
    rax = v11428;

    // 0x140a43fb4: mov r9, rax
    r9 = v11436;

    // 0x140a43fb7: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7799;

    // 0x140a43fbb: imul rsi, rcx
    rsi = v11446;

    // 0x140a43fc9: mov rdx, qword ptr [rbp - 0x118]
    rdx = v7829;

    // 0x140a43fd3: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7759;

    // 0x140a43fee: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v7269;

    // 0x140a43ff8: add rax, rcx
    rax = v11497;

    // 0x140a44023: mov rdi, rdx
    rdi = v11454;

    // 0x140a44026: mov r8, qword ptr [rbp - 0xe0]
    r8 = v7779;

    // 0x140a4402d: mov rcx, r8
    rcx = v11545;

    // 0x140a44033: mov rdx, rsi
    rdx = v11495;

    // 0x140a4406c: mov r14, qword ptr [rbp - 0x20]
    r14 = v7853;

    // 0x140a4408f: add rsi, rdx
    rsi = v11639;

    // 0x140a44096: add rax, rsi
    rax = v11559;

    // 0x140a440b4: mov r11, rdi
    r11 = v11543;

    // 0x140a440b7: mov rsi, r8
    rsi = v11545;

    // 0x140a440d4: mov rdi, rcx
    rdi = v11669;

    // 0x140a440d7: mov r10, rcx
    r10 = v11669;

    // 0x140a440da: xor rdi, rsi
    rdi = v11702;

    // 0x140a440e1: mov rcx, rdi
    rcx = v11715;

    // 0x140a440e8: mov r15, rdi
    r15 = v11715;

    // 0x140a440fc: mov r9, r10
    r9 = v11706;

    // 0x140a440ff: mov rbx, r10
    rbx = v11706;

    // 0x140a44102: xor r9, r8
    r9 = v11744;

    // 0x140a44109: mov rcx, r9
    rcx = v11757;

    // 0x140a44110: mov r10, r9
    r10 = v11757;

    // 0x140a44142: mov r10, rbx
    r10 = v11748;

    // 0x140a4414c: mov r8, rbx
    r8 = v11748;

    // 0x140a4414f: xor r8, rsi
    r8 = v11824;

    // 0x140a44156: mov rcx, r8
    rcx = v11848;

    // 0x140a4415d: mov r9, r8
    r9 = v11848;

    // 0x140a4418a: or rcx, rdi
    rcx = v11817;

    // 0x140a44191: mov rdi, r10
    rdi = v11826;

    // 0x140a4419e: xor rdi, r9
    rdi = v11942;

    // 0x140a441a5: mov rcx, rdi
    rcx = v11951;

    // 0x140a441ac: mov r8, rdi
    r8 = v11951;

    // 0x140a441df: or rcx, rdi
    rcx = v12030;

    // 0x140a441e2: imul rcx, rdx
    rcx = v11694;

    // 0x140a441fa: mov r10, rdx
    r10 = v12061;

    // 0x140a44214: mov r15, qword ptr [rbp - 0x110]
    r15 = v7476;

    // 0x140a4421b: mov rdi, r15
    rdi = v12082;

    // 0x140a4421e: xor rdi, rsi
    rdi = v12080;

    // 0x140a44225: mov rcx, rdi
    rcx = v12093;

    // 0x140a4422c: mov rax, rdi
    rax = v12093;

    // 0x140a44262: mov rsi, r15
    rsi = v12082;

    // 0x140a44265: xor rsi, rdx
    rsi = v12162;

    // 0x140a4426c: mov rcx, rsi
    rcx = v12173;

    // 0x140a44273: mov rdi, rsi
    rdi = v12173;

    // 0x140a44291: mov r9, r15
    r9 = v12082;

    // 0x140a44294: xor r9, r8
    r9 = v12220;

    // 0x140a4429b: mov rcx, r9
    rcx = v12231;

    // 0x140a442a2: mov rsi, r9
    rsi = v12231;

    // 0x140a442cd: mov r8, r15
    r8 = v12082;

    // 0x140a442d0: xor r8, rdi
    r8 = v12288;

    // 0x140a442d7: mov rcx, r8
    rcx = v12299;

    // 0x140a442de: mov r9, r8
    r9 = v12299;

    // 0x140a4432a: mov r8, r15
    r8 = v12082;

    // 0x140a4432d: xor r8, rdi
    r8 = v12395;

    // 0x140a44334: mov rcx, r8
    rcx = v12406;

    // 0x140a4433b: mov r9, r8
    r9 = v12406;

    // 0x140a4436a: mov rbx, rax
    rbx = v12474;

    // 0x140a44377: mov rsi, r13
    rsi = v11532;

    // 0x140a4437a: xor rsi, rdx
    rsi = v12480;

    // 0x140a44381: mov rcx, rsi
    rcx = v12491;

    // 0x140a44388: mov rax, rsi
    rax = v12491;

    // 0x140a4439c: mov r8, r13
    r8 = v11532;

    // 0x140a4439f: mov r14, r13
    r14 = v11532;

    // 0x140a443a2: xor r8, rdi
    r8 = v12520;

    // 0x140a443a9: mov rcx, r8
    rcx = v12533;

    // 0x140a443b0: mov r9, r8
    r9 = v12533;

    // 0x140a443df: sub r10, rbx
    r10 = v12593;

    // 0x140a443ed: add r10, rbx
    r10 = v12478;

    // 0x140a4441c: mov rsi, r14
    rsi = v12524;

    // 0x140a4441f: xor rsi, rdx
    rsi = v12662;

    // 0x140a44426: mov rcx, rsi
    rcx = v12684;

    // 0x140a4442d: mov rdi, rsi
    rdi = v12684;

    // 0x140a44463: mov rsi, r14
    rsi = v12524;

    // 0x140a44466: xor rsi, rdx
    rsi = v12747;

    // 0x140a4446d: mov rcx, rsi
    rcx = v12758;

    // 0x140a44474: mov rdi, rsi
    rdi = v12758;

    // 0x140a444aa: mov rax, qword ptr [rbp - 0x18]
    rax = v11517;

    // 0x140a444ae: mov rdi, rax
    rdi = v12823;

    // 0x140a444b8: mov rcx, rdi
    rcx = v12834;

    // 0x140a444bf: mov rdx, rdi
    rdx = v12834;

    // 0x140a444d3: mov r9, rax
    r9 = v12823;

    // 0x140a444d6: mov r11, rax
    r11 = v12823;

    // 0x140a444e0: mov rcx, r9
    rcx = v12876;

    // 0x140a444e7: mov rax, r9
    rax = v12876;

    // 0x140a4451f: mov rsi, r11
    rsi = v12867;

    // 0x140a44529: mov rcx, rsi
    rcx = v12961;

    // 0x140a44530: mov rdi, rsi
    rdi = v12961;

    // 0x140a44563: mov rsi, r11
    rsi = v12867;

    // 0x140a4456d: mov rcx, rsi
    rcx = v13035;

    // 0x140a44574: mov rdi, rsi
    rdi = v13035;

    // 0x140a445f3: mov rdx, rcx
    rdx = v13236;

    // 0x140a445f6: mov r8, rcx
    r8 = v13236;

    // 0x140a445f9: xor rdx, rax
    rdx = v13238;

    // 0x140a44600: mov rcx, rdx
    rcx = v13251;

    // 0x140a44607: mov rsi, rdx
    rsi = v13251;

    // 0x140a44618: mov rdi, rsi
    rdi = v13287;

    // 0x140a44625: mov rsi, r8
    rsi = v13242;

    // 0x140a44628: xor rsi, rdx
    rsi = v13293;

    // 0x140a4462f: mov rcx, rsi
    rcx = v13304;

    // 0x140a44636: mov rax, rsi
    rax = v13304;

    // 0x140a44647: mov rcx, rdi
    rcx = v13291;

    // 0x140a44654: sub rcx, r10
    rcx = v13346;

    // 0x140a4466e: mov rsi, r8
    rsi = v13242;

    // 0x140a44671: xor rsi, rdx
    rsi = v13382;

    // 0x140a44678: mov rcx, rsi
    rcx = v13393;

    // 0x140a4467f: mov rdi, rsi
    rdi = v13393;

    // 0x140a446b8: mov rdi, r8
    rdi = v13242;

    // 0x140a446c2: xor rdi, rsi
    rdi = v13475;

    // 0x140a446c9: mov rcx, rdi
    rcx = v13497;

    // 0x140a446d0: mov r9, rdi
    r9 = v13497;

    // 0x140a44711: mov r9, r8
    r9 = v13242;

    // 0x140a44714: xor r9, rdi
    r9 = v13590;

    // 0x140a4471b: mov rcx, r9
    rcx = v13601;

    // 0x140a44722: mov r11, r9
    r11 = v13601;

    // 0x140a44757: mov r8, rax
    r8 = v13685;

    // 0x140a44768: mov rdi, qword ptr [rbp - 0x28]
    rdi = v8494;

    // 0x140a4476c: mov rsi, rdi
    rsi = v13707;

    // 0x140a4476f: xor rsi, rdx
    rsi = v13705;

    // 0x140a44776: mov rcx, rsi
    rcx = v13718;

    // 0x140a4477d: mov rax, rsi
    rax = v13718;

    // 0x140a44787: mov r15, qword ptr [rbp - 0x40]
    r15 = v8971;

    // 0x140a447a3: mov rsi, rdi
    rsi = v13707;

    // 0x140a447a6: mov rbx, rdi
    rbx = v13707;

    // 0x140a447a9: xor rsi, rdx
    rsi = v13774;

    // 0x140a447b0: mov rcx, rsi
    rcx = v13787;

    // 0x140a447b7: mov rdi, rsi
    rdi = v13787;

    // 0x140a447da: sub r14, rdx
    r14 = v13833;

    // 0x140a4480a: mov r11, rbx
    r11 = v13778;

    // 0x140a4480d: xor r11, r9
    r11 = v13890;

    // 0x140a44814: mov rcx, r11
    rcx = v13901;

    // 0x140a4481b: mov rdi, r11
    rdi = v13901;

    // 0x140a44839: mov r11, rbx
    r11 = v13778;

    // 0x140a4483c: xor r11, r9
    r11 = v13948;

    // 0x140a44843: mov rcx, r11
    rcx = v13959;

    // 0x140a4484a: mov rbx, r11
    rbx = v13959;

    // 0x140a44851: shr rbx, cl
    rbx = v13974;

    // 0x140a44878: or rax, rcx
    rax = v13990;

    // 0x140a44884: or rsi, rax
    rsi = v14024;

    // 0x140a4488a: mov r8, rcx
    r8 = v14056;

    // 0x140a4489e: mov rbx, qword ptr [rbp - 0x110]
    rbx = v7476;

    // 0x140a448a5: mov rsi, rbx
    rsi = v14073;

    // 0x140a448a8: xor rsi, rax
    rsi = v14071;

    // 0x140a448af: mov rcx, rsi
    rcx = v14084;

    // 0x140a448b6: mov r9, rsi
    r9 = v14084;

    // 0x140a448cd: mov r11, rbx
    r11 = v14073;

    // 0x140a448d0: xor r11, rdi
    r11 = v14120;

    // 0x140a448d7: mov rcx, r11
    rcx = v14131;

    // 0x140a448de: mov rsi, r11
    rsi = v14131;

    // 0x140a448fd: add rdx, r14
    rdx = v13843;

    // 0x140a4490a: sub r8, rdx
    r8 = v14203;

    // 0x140a44934: mov r11, rbx
    r11 = v14073;

    // 0x140a44937: mov rax, rbx
    rax = v14073;

    // 0x140a4493a: xor r11, r9
    r11 = v14251;

    // 0x140a44941: mov rcx, r11
    rcx = v14264;

    // 0x140a44948: mov r15, r11
    r15 = v14264;

    // 0x140a4497b: mov r11, rax
    r11 = v14255;

    // 0x140a4497e: xor r11, r9
    r11 = v14337;

    // 0x140a44985: mov rcx, r11
    rcx = v14348;

    // 0x140a4498c: mov r15, r11
    r15 = v14348;

    // 0x140a449b9: mov r15, rcx
    r15 = v14416;

    // 0x140a449ca: xor rax, rdi
    rax = v14436;

    // 0x140a449d1: mov rcx, rax
    rcx = v14445;

    // 0x140a449d8: mov r11, rax
    r11 = v14445;

    // 0x140a449f3: mov rsi, r11
    rsi = v14485;

    // 0x140a449f6: sub rsi, r10
    rsi = v14503;

    // 0x140a449f9: sub rsi, r13
    rsi = v14505;

    // 0x140a449fc: sub rsi, r14
    rsi = v14513;

    // 0x140a449ff: sub rsi, r8
    rsi = v14521;

    // 0x140a44a0c: mov r11, qword ptr [rbp - 0x88]
    r11 = v7918;

    // 0x140a44a13: xor r11, r9
    r11 = v14537;

    // 0x140a44a1a: mov rcx, r11
    rcx = v14548;

    // 0x140a44a21: mov rbx, r11
    rbx = v14548;

    // 0x140a44a51: mov rcx, rbx
    rcx = v14598;

    // 0x140a44a54: sub rcx, r10
    rcx = v14620;

    // 0x140a44a57: sub rcx, r13
    rcx = v14622;

    // 0x140a44a5a: sub rcx, r14
    rcx = v14630;

    // 0x140a44a5d: sub rcx, r8
    rcx = v14638;

    // 0x140a44a60: sub rcx, rdi
    rcx = v14646;

    // 0x140a44a70: mov rax, qword ptr [rbp - 0x48]
    rax = v8279;

    // 0x140a44a7f: mov r15, r12
    r15 = v14692;

    // 0x140a44a8a: sub rdx, r9
    rdx = v14213;

    // 0x140a44a8d: sub rdx, rsi
    rdx = v14707;

    // 0x140a44a9a: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v11748;

    // 0x140a44aa1: xor rbx, r11
    rbx = v14723;

    // 0x140a44aa8: mov rcx, rbx
    rcx = v14734;

    // 0x140a44aaf: mov r12, rbx
    r12 = v14734;

    // 0x140a44ac3: add rcx, rdx
    rcx = v14763;

    // 0x140a44ad5: mov rdx, r12
    rdx = v14784;

    // 0x140a44ad8: sub rdx, r10
    rdx = v14802;

    // 0x140a44adb: sub rdx, r13
    rdx = v14804;

    // 0x140a44ade: sub rdx, r14
    rdx = v14812;

    // 0x140a44ae1: sub rdx, r8
    rdx = v14820;

    // 0x140a44ae4: sub rdx, rdi
    rdx = v14828;

    // 0x140a44aef: mov rdi, rax
    rdi = v14844;

    // 0x140a44af6: sub rdx, rsi
    rdx = v14836;

    // 0x140a44af9: sub rdx, rcx
    rdx = v14863;

    // 0x140a44b09: add r10, qword ptr [rbp - 0x128]
    r10 = v7230;

    // 0x140a44b10: add r10, r13
    r10 = v14889;

    // 0x140a44b13: add r10, r14
    r10 = v14897;

    // 0x140a44b16: add r10, r9
    r10 = v14905;

    // 0x140a44b19: add r10, rsi
    r10 = v14913;

    // 0x140a44b1c: add r10, rcx
    r10 = v14921;

    // 0x140a44b2c: mov rdx, qword ptr [rbp - 0x30]
    rdx = v12012;

    // 0x140a44b3a: add rcx, rax
    rcx = v14939;

    // 0x140a44b60: mov rax, qword ptr [rbp - 0x108]
    rax = v7243;

    // 0x140a44b67: imul rsi, rax
    rsi = t166;

    // 0x140a44b75: mov rdi, rax
    rdi = v15008;

    // 0x140a44b78: imul rdi, r11
    rdi = t167;

    // 0x140a44b7f: imul r11, rax
    r11 = t168;

    // 0x140a44b8a: and rax, rdx
    rax = t169;

    // 0x140a44b90: or rdx, rax
    rdx = v15035;

    // 0x140a44b93: mov rcx, qword ptr [rbp - 0x118]
    rcx = v7829;

    // 0x140a44ba4: or r14, rax
    r14 = t170;

    // 0x140a44bb1: mov rax, rdx
    rax = v15044;

    // 0x140a44bb4: imul rax, r13
    rax = t171;

    // 0x140a44bc2: imul rdx, rcx
    rdx = t172;

    // 0x140a44bc6: imul r13, r14
    r13 = t173;

    // 0x140a44bca: imul r14, rcx
    r14 = t174;

    // 0x140a44bce: add rax, rdi
    rax = t175;

    // 0x140a44bd6: sub rdi, rax
    rdi = v15018;

    // 0x140a44bd9: add rdx, rdi
    rdx = t176;

    // 0x140a44bdc: mov r10, rdi
    r10 = v15111;

    // 0x140a44be4: add rax, rdx
    rax = v15129;

    // 0x140a44be7: mov rbx, rdx
    rbx = v15129;

    // 0x140a44bea: add rsi, rax
    rsi = v15010;

    // 0x140a44bed: sub r11, rax
    r11 = v15029;

    // 0x140a44bf0: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7437;

    // 0x140a44bf4: mov ecx, edx
    rcx = t177;

    // 0x140a44bf6: mov r12, qword ptr [rbp - 0x78]
    r12 = v7411;

    // 0x140a44bfa: and ecx, r12d
    rcx = t178;

    // 0x140a44bfd: add ecx, ecx
    rcx = t179;

    // 0x140a44bff: lea r15d, [rdx + r12]
    r15 = t180;

    // 0x140a44c03: mov eax, r15d
    rax = t180;

    // 0x140a44c06: sub r15d, ecx
    r15 = t181;

    // 0x140a44c09: mov rdi, rdx
    rdi = v15159;

    // 0x140a44c0c: shr rdi, 0x1d
    rdi = t182;

    // 0x140a44c10: mov rcx, r12
    rcx = v15164;

    // 0x140a44c17: and edi, ecx
    rdi = t183;

    // 0x140a44c20: add r13, r10
    r13 = t184;

    // 0x140a44c2a: sub r13, rbx
    r13 = v15234;

    // 0x140a44c32: add rsi, r13
    rsi = v15143;

    // 0x140a44c35: add r14, r10
    r14 = t185;

    // 0x140a44c38: sub r14, rbx
    r14 = v15273;

    // 0x140a44c3b: sub r14, r13
    r14 = v15281;

    // 0x140a44c43: add rsi, r14
    rsi = v15265;

    // 0x140a44c46: mov rcx, qword ptr [rbp - 0x48]
    rcx = v14674;

    // 0x140a44c4a: or rcx, qword ptr [rbp - 0x10]
    rcx = v14416;

    // 0x140a44c4e: sub r11, r13
    r11 = v15151;

    // 0x140a44c51: sub r11, r14
    r11 = v15318;

    // 0x140a44c63: add rsi, rcx
    rsi = v15301;

    // 0x140a44c77: and eax, ebx
    rax = t186;

    // 0x140a44c79: and r15d, ebx
    r15 = t187;

    // 0x140a44c7c: mov rsi, r12
    rsi = v15164;

    // 0x140a44c83: mov r10, rdx
    r10 = v15159;

    // 0x140a44c86: shr r10, 0x1e
    r10 = t188;

    // 0x140a44c8a: lea r11d, [r10 + rsi]
    r11 = t189;

    // 0x140a44c95: seta r8b
    r8 = t190;

    // 0x140a44c9f: seta r9b
    r9 = t191;

    // 0x140a44ca3: add r11d, r8d
    r11 = t192;

    // 0x140a44ca6: mov ebx, r11d
    rbx = t192;

    // 0x140a44ca9: sub r11d, edi
    r11 = t193;

    // 0x140a44cac: sub r11d, r9d
    r11 = t194;

    // 0x140a44cb6: shl r11, 0x1e
    r11 = t195;

    // 0x140a44cba: or r15, r11
    r15 = t196;

    // 0x140a44cbd: mov rcx, rdx
    rcx = v15159;

    // 0x140a44cc0: shr rdx, 0x3b
    rdx = t197;

    // 0x140a44cc4: mov rax, r12
    rax = v15164;

    // 0x140a44cd2: and ebx, eax
    rbx = t198;

    // 0x140a44cd4: mov r11d, dword ptr [rbp - 0x12c]
    r11 = t194;

    // 0x140a44cdb: and r11d, eax
    r11 = t199;

    // 0x140a44ce2: mov rax, rcx
    rax = v15518;

    // 0x140a44ce5: shr rax, 0x3c
    rax = t200;

    // 0x140a44ceb: seta cl
    rcx = t201;

    // 0x140a44cee: add r10d, r8d
    r10 = t202;

    // 0x140a44cf8: sete sil
    rsi = t203;

    // 0x140a44cfc: and r8b, sil
    r8 = t204;

    // 0x140a44cff: or r8b, cl
    r8 = t205;

    // 0x140a44d05: seta cl
    rcx = t206;

    // 0x140a44d08: add edi, r9d
    rdi = t207;

    // 0x140a44d0b: neg edi
    rdi = t208;

    // 0x140a44d13: sete bl
    rbx = t209;

    // 0x140a44d16: and r9b, bl
    r9 = t210;

    // 0x140a44d19: or r9b, cl
    r9 = t211;

    // 0x140a44d1c: add r9b, dl
    r9 = t211;

    // 0x140a44d1f: add al, r12b
    rax = v15572;

    // 0x140a44d22: add al, r8b
    rax = t212;

    // 0x140a44d25: sub al, r9b
    rax = t213;

    // 0x140a44d28: movzx eax, al
    rax = t214;

    // 0x140a44d2b: shl rax, 0x3c
    rax = t215;

    // 0x140a44d39: and r15, r9
    r15 = t216;

    // 0x140a44d3c: add r15, rax
    r15 = t217;

    // 0x140a44d3f: add r15, qword ptr [rbp - 0xb8]
    r15 = t218;

    // 0x140a44d46: sub r15, qword ptr [rbp - 0xc0]
    r15 = v15732;

    // 0x140a44d4d: sub r15, r13
    r15 = v15740;

    // 0x140a44d50: sub r15, r14
    r15 = v15748;

    // 0x140a44d53: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v15345;

    // 0x140a44d5a: sub r15, rcx
    r15 = v15756;

    // 0x140a44d5d: mov rax, qword ptr [rbp - 0x58]
    rax = v15326;

    // 0x140a44d61: sub rax, rcx
    rax = v15774;

    // 0x140a44d64: mov r12, qword ptr [rbp - 0x20]
    r12 = v14844;

    // 0x140a44d6c: mov rcx, qword ptr [rbp - 0x108]
    rcx = v15360;

    // 0x140a44d73: add rcx, r15
    rcx = v15790;

    // 0x140a44d76: sub rax, r15
    rax = v15776;

    // 0x140a44d79: mov r15, qword ptr [rbp - 0x30]
    r15 = v14949;

    // 0x140a44d81: add rax, rcx
    rax = v15792;

    // 0x140a44d92: mov r10, qword ptr [rbp - 0x18]
    r10 = v11517;

    // 0x140a44d96: mov rdx, r10
    rdx = v15835;

    // 0x140a44dab: mov rdi, qword ptr [rbp - 0x28]
    rdi = v8494;

    // 0x140a44dc5: mov rdi, qword ptr [rbp - 0x198]
    rdi = v7256;

    // 0x140a44dcc: sub rdx, rdi
    rdx = t219;

    // 0x140a44dcf: mov r8, qword ptr [rbp - 0x38]
    r8 = v12614;

    // 0x140a44dd7: add rdi, rdx
    rdi = v15865;

    // 0x140a44dda: sub r10, rdi
    r10 = t220;

    // 0x140a44ddd: mov r11, qword ptr [rbp - 0x68]
    r11 = v13685;

    // 0x140a44de5: sub rax, rdi
    rax = t221;

    // 0x140a44de8: sub rcx, rdi
    rcx = t221;

    // 0x140a44deb: sub rsi, rdi
    rsi = t221;

    // 0x140a44dee: add rdi, r10
    rdi = v15881;

    // 0x140a44df1: sub rax, r10
    rax = v15903;

    // 0x140a44df4: sub rcx, r10
    rcx = v15911;

    // 0x140a44df7: sub rsi, r10
    rsi = v15919;

    // 0x140a44dfa: add r10, rdx
    r10 = v15877;

    // 0x140a44dfd: mov rdx, qword ptr [rbp - 0x40]
    rdx = v13756;

    // 0x140a44e05: add rdi, rax
    rdi = v15927;

    // 0x140a44e08: sub rcx, rax
    rcx = v15943;

    // 0x140a44e0b: sub rsi, rax
    rsi = v15951;

    // 0x140a44e0e: add r10, rax
    r10 = v15969;

    // 0x140a44e11: mov rbx, qword ptr [rbp - 0x60]
    rbx = v14177;

    // 0x140a44e19: add rdi, rcx
    rdi = v15973;

    // 0x140a44e1c: sub rsi, rcx
    rsi = v15989;

    // 0x140a44e1f: add r10, rcx
    r10 = v16007;

    // 0x140a44e22: mov rcx, r10
    rcx = v16027;

    // 0x140a44e25: mov r14, qword ptr [rbp - 0x10]
    r14 = v14416;

    // 0x140a44e2d: add rdi, rsi
    rdi = v16011;

    // 0x140a44e30: add rcx, rsi
    rcx = v16039;

    // 0x140a44e33: or r15, r12
    r15 = v15784;

    // 0x140a44e36: mov rax, r15
    rax = v16059;

    // 0x140a44e39: mov r12, r15
    r12 = v16059;

    // 0x140a44e40: mov rsi, qword ptr [rbp - 0x48]
    rsi = v14674;

    // 0x140a44e44: or rax, rsi
    rax = v16081;

    // 0x140a44e4e: add rcx, rdi
    rcx = v16043;

    // 0x140a44e55: mov rax, qword ptr [rbp - 0x88]
    rax = v7918;

    // 0x140a44e5c: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7411;

    // 0x140a44e60: sub rcx, rax
    rcx = v16123;

    // 0x140a44e63: mov r10, r8
    r10 = v15875;

    // 0x140a44e66: mov r15, r8
    r15 = v15875;

    // 0x140a44e69: or r10, r14
    r10 = v16037;

    // 0x140a44e6c: or r10, rsi
    r10 = v16081;

    // 0x140a44e6f: or r10, rdx
    r10 = v15967;

    // 0x140a44e72: or r10, r12
    r10 = v16068;

    // 0x140a44e75: or r10, rbx
    r10 = v16005;

    // 0x140a44e78: or r10, r11
    r10 = v15897;

    // 0x140a44e7b: mov rbx, r11
    rbx = v15897;

    // 0x140a44e82: add rcx, rax
    rcx = v16121;

    // 0x140a44e89: mov rcx, qword ptr [rbp - 0x120]
    rcx = v7424;

    // 0x140a44e90: mov rax, qword ptr [rbp - 0x188]
    rax = v12524;

    // 0x140a44e97: sub rcx, rax
    rcx = v16204;

    // 0x140a44e9e: add rcx, rax
    rcx = v16206;

    // 0x140a44ea8: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7437;

    // 0x140a44eac: mov rax, qword ptr [rbp - 0x190]
    rax = v7744;

    // 0x140a44eb3: sub rcx, rax
    rcx = v16239;

    // 0x140a44eba: add rcx, rax
    rcx = v16241;

    // 0x140a44ec1: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v10875;

    // 0x140a44ece: add rdi, qword ptr [rbp - 0x170]
    rdi = v16276;

    // 0x140a44f03: mov r11, qword ptr [rbp - 0x1c0]
    r11 = v7463;

    // 0x140a44f0a: sub rdi, r11
    rdi = t222;

    // 0x140a44f20: mov rdx, rax
    rdx = v16379;

    // 0x140a44f2f: or r8, rdx
    r8 = v16389;

    // 0x140a44f3b: sbb rax, rax
    rax = v16427;

    // 0x140a44f45: or r8, rax
    r8 = v16437;

    // 0x140a44f52: mov rax, r8
    rax = v16451;

    // 0x140a44f55: xor rax, r12
    rax = v16458;

    // 0x140a44f5c: mov rcx, rax
    rcx = v16469;

    // 0x140a44f63: mov r9, rax
    r9 = v16469;

    // 0x140a44f7a: xor r8, r15
    r8 = v16505;

    // 0x140a44f81: mov rcx, r8
    rcx = v16514;

    // 0x140a44f88: mov rax, r8
    rax = v16514;

    // 0x140a44fbb: mov r8, r11
    r8 = v16338;

    // 0x140a44fbe: lea r13, [r11 + rdi]
    r13 = v16338;

    // 0x140a44fc2: sub rax, r13
    rax = t223;

    // 0x140a44fcf: add rax, rcx
    rax = t224;

    // 0x140a44fdd: and rcx, r11
    rcx = t225;

    // 0x140a44fe0: mov rdx, qword ptr [rbp - 0x168]
    rdx = v14056;

    // 0x140a44fe7: or rcx, rdx
    rcx = v16608;

    // 0x140a44ff1: imul r14, rcx
    r14 = t226;

    // 0x140a44ff5: add rdi, rax
    rdi = v16602;

    // 0x140a44ffb: mov r9, rdi
    r9 = v16647;

    // 0x140a44ffe: sub r9, r11
    r9 = t227;

    // 0x140a45001: add r14, r9
    r14 = t228;

    // 0x140a4501b: mov rbx, r11
    rbx = v16705;

    // 0x140a45022: or rbx, rdx
    rbx = v16615;

    // 0x140a45028: sbb rsi, rsi
    rsi = v16412;

    // 0x140a4503c: or r11, rsi
    r11 = v16754;

    // 0x140a4503f: mov rdx, r11
    rdx = v16761;

    // 0x140a45042: xor rdx, r12
    rdx = v16458;

    // 0x140a45049: mov rcx, rdx
    rcx = v16777;

    // 0x140a45050: mov rbx, rdx
    rbx = v16777;

    // 0x140a45061: xor r11, r15
    r11 = v16505;

    // 0x140a45068: mov rcx, r11
    rcx = v16824;

    // 0x140a4506f: mov rdx, r11
    rdx = v16824;

    // 0x140a4509e: add rdx, r9
    rdx = t229;

    // 0x140a450a1: sub rdx, r14
    rdx = v16886;

    // 0x140a450ae: add rdx, rcx
    rdx = t230;

    // 0x140a450bb: imul rcx, qword ptr [rbp - 0x88]
    rcx = t231;

    // 0x140a450c3: add rcx, r9
    rcx = t232;

    // 0x140a450d0: imul rsi, r8
    rsi = t233;

    // 0x140a450d4: add rax, r13
    rax = v16582;

    // 0x140a450d7: sub rcx, r14
    rcx = v16918;

    // 0x140a450da: sub rdi, r14
    rdi = v16647;

    // 0x140a450dd: add rax, r14
    rax = v16932;

    // 0x140a450e0: mov r14, qword ptr [rbp - 0x60]
    r14 = v14177;

    // 0x140a450e8: sub rcx, rdx
    rcx = v16940;

    // 0x140a450eb: sub rdi, rdx
    rdi = v16948;

    // 0x140a450ee: add rax, rdx
    rax = v16956;

    // 0x140a450f6: sub rdi, rcx
    rdi = v16978;

    // 0x140a450f9: add rax, rcx
    rax = v16986;

    // 0x140a450fc: add rsi, rdi
    rsi = v16928;

    // 0x140a450ff: mov rbx, qword ptr [rbp - 0x48]
    rbx = v14674;

    // 0x140a45107: sub rdi, rsi
    rdi = v16998;

    // 0x140a4510a: add rax, rsi
    rax = v17006;

    // 0x140a4510d: mov r13, qword ptr [rbp - 0x28]
    r13 = v16059;

    // 0x140a45115: add rax, rdi
    rax = v17036;

    // 0x140a45122: mov r12, qword ptr [rbp - 0x90]
    r12 = v11403;

    // 0x140a45129: mov rcx, r12
    rcx = v17060;

    // 0x140a4513e: mov r8, qword ptr [rbp - 0x148]
    r8 = v8536;

    // 0x140a4515b: mov r11, qword ptr [rbp - 0x110]
    r11 = v7476;

    // 0x140a45162: sub rcx, r11
    rcx = v17064;

    // 0x140a4516e: sub r12, r9
    r12 = v17070;

    // 0x140a45176: add rcx, r12
    rcx = v17114;

    // 0x140a4517c: mov r8, rcx
    r8 = v17126;

    // 0x140a4517f: sub r8, r11
    r8 = v17134;

    // 0x140a45182: add rdx, r8
    rdx = v17136;

    // 0x140a45185: add rsi, r8
    rsi = v17136;

    // 0x140a45188: add rdi, r8
    rdi = v17136;

    // 0x140a45199: mov r11, r12
    r11 = v17114;

    // 0x140a4519c: add r11, r9
    r11 = v17104;

    // 0x140a4519f: mov r15, qword ptr [rbp - 0x40]
    r15 = v13756;

    // 0x140a451a7: sub rsi, rdx
    rsi = v17152;

    // 0x140a451aa: sub rdi, rdx
    rdi = v17160;

    // 0x140a451ad: sub rcx, rdx
    rcx = v17126;

    // 0x140a451b0: add r11, rdx
    r11 = v17186;

    // 0x140a451b7: sub rdi, rsi
    rdi = v17198;

    // 0x140a451ba: sub rcx, rsi
    rcx = v17206;

    // 0x140a451bd: add r11, rsi
    r11 = v17222;

    // 0x140a451c0: mov r9, qword ptr [rbp - 0x10]
    r9 = v14416;

    // 0x140a451c8: sub rcx, rdi
    rcx = v17234;

    // 0x140a451cb: add r11, rdi
    r11 = v17252;

    // 0x140a451ce: add r8, rcx
    r8 = v17256;

    // 0x140a451d5: mov r12, rbx
    r12 = v17022;

    // 0x140a451d8: sub rcx, r8
    rcx = v17256;

    // 0x140a451db: add r11, r8
    r11 = v17280;

    // 0x140a451e2: add r11, rcx
    r11 = v17302;

    // 0x140a451fa: mov r11, qword ptr [rbp - 0x1d0]
    r11 = v7489;

    // 0x140a4524f: mov r8, qword ptr [rbp - 0xc8]
    r8 = v13575;

    // 0x140a45271: mov rsi, r8
    rsi = v17460;

    // 0x140a45278: add rsi, rdx
    rsi = v17331;

    // 0x140a45291: add rcx, r8
    rcx = v17480;

    // 0x140a45294: add r11, r8
    r11 = v17480;

    // 0x140a4529b: add rsi, rcx
    rsi = v17510;

    // 0x140a4529e: sub r11, rcx
    r11 = v17502;

    // 0x140a452a5: add r11, rsi
    r11 = v17514;

    // 0x140a452a8: mov rbx, qword ptr [rbp - 0x1a8]
    rbx = v9072;

    // 0x140a452c0: mov r15, qword ptr [rbp - 0x1a0]
    r15 = v9190;

    // 0x140a452cd: mov r14, qword ptr [rbp - 0x1b0]
    r14 = v9136;

    // 0x140a452e8: mov r8, qword ptr [rbp - 0xf8]
    r8 = v12132;

    // 0x140a452ef: mov r9, qword ptr [rbp - 0xf0]
    r9 = v12364;

    // 0x140a4531b: mov r9, r8
    r9 = v17676;

    // 0x140a45322: or r15, r9
    r15 = v17686;

    // 0x140a45338: mov r13, qword ptr [rbp - 0x150]
    r13 = v7193;

    // 0x140a4533f: mov rdi, qword ptr [rbp - 0x98]
    rdi = v14971;

    // 0x140a4534a: mov rdi, qword ptr [rbp - 0x58]
    rdi = v15814;

    // 0x140a45352: mov rdi, qword ptr [rbp - 0x18]
    rdi = v16102;

    // 0x140a4535a: mov rdi, qword ptr [rbp - 0x78]
    rdi = v16185;

    // 0x140a45362: mov rdi, qword ptr [rbp - 0x120]
    rdi = v16220;

    // 0x140a4536d: mov rdi, qword ptr [rbp - 0x70]
    rdi = v16255;

    // 0x140a4537f: mov rax, qword ptr [rbp - 0x90]
    rax = v17306;

    // 0x140a453a3: mov rdx, r15
    rdx = v17693;

    // 0x140a453ba: or rdx, rax
    rdx = v17902;

    // 0x140a453cf: mov rdi, rdx
    rdi = v17909;

    // 0x140a453e4: mov r8, qword ptr [rbp - 0x1d8]
    r8 = v7502;

    // 0x140a453eb: sub rax, r8
    rax = v17920;

    // 0x140a453ee: mov r11, qword ptr [rbp - 0x38]
    r11 = v12614;

    // 0x140a453f6: sub rdx, r8
    rdx = v17930;

    // 0x140a4540f: add r8, rax
    r8 = v17946;

    // 0x140a45412: sub rdx, rax
    rdx = v17950;

    // 0x140a45415: mov r14, qword ptr [rbp - 0x68]
    r14 = v13685;

    // 0x140a4541d: add rax, rdx
    rax = v17990;

    // 0x140a45420: sub rcx, rax
    rcx = v17958;

    // 0x140a45423: mov rbx, qword ptr [rbp - 0x40]
    rbx = v13756;

    // 0x140a4542b: add rax, rcx
    rax = v18012;

    // 0x140a4542e: sub rsi, rax
    rsi = v17962;

    // 0x140a45431: mov r15, qword ptr [rbp - 0x60]
    r15 = v14177;

    // 0x140a4543c: sub rax, rsi
    rax = v18038;

    // 0x140a4543f: mov r9, rax
    r9 = v18046;

    // 0x140a45447: add rdi, rax
    rdi = v18046;

    // 0x140a4544a: sub rdi, r9
    rdi = v18060;

    // 0x140a45451: sub rax, r9
    rax = v18046;

    // 0x140a45454: sub rax, rdi
    rax = v18080;

    // 0x140a4545c: add rdx, r8
    rdx = v17972;

    // 0x140a4545f: add rdx, rcx
    rdx = v18012;

    // 0x140a45462: add rdx, rsi
    rdx = v18034;

    // 0x140a45465: add rdx, r9
    rdx = v18056;

    // 0x140a45468: add rdx, rdi
    rdx = v18076;

    // 0x140a4546b: add rdx, rax
    rdx = v18096;

    // 0x140a45475: mov rax, qword ptr [rbp - 0x1f0]
    rax = v7515;

    // 0x140a4547c: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v7618;

    // 0x140a45483: sub rax, rcx
    rax = v18159;

    // 0x140a4548a: add rax, rcx
    rax = v18161;

    // 0x140a45494: mov rax, qword ptr [rbp - 0x1f8]
    rax = v7528;

    // 0x140a4549b: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v7682;

    // 0x140a454a2: sub rax, rcx
    rax = v18194;

    // 0x140a454a9: add rax, rcx
    rax = v18196;

    // 0x140a454b3: mov r8, qword ptr [rbp - 0x128]
    r8 = v7230;

    // 0x140a454ba: mov rax, qword ptr [rbp - 0xa0]
    rax = v11748;

    // 0x140a454c1: sub r8, rax
    r8 = v18229;

    // 0x140a454d2: mov r9, r11
    r9 = v17944;

    // 0x140a454d9: sub r8, rsi
    r8 = v18233;

    // 0x140a454f4: sub r8, rdi
    r8 = v18251;

    // 0x140a454fe: mov r12, rbx
    r12 = v18010;

    // 0x140a4550b: mov rdx, r11
    rdx = v17944;

    // 0x140a45527: mov rbx, r9
    rbx = v18245;

    // 0x140a45534: lea r9, [r11 + r10]
    r9 = v18327;

    // 0x140a45540: sub r11, r9
    r11 = v18321;

    // 0x140a45547: add r13, r11
    r13 = v18303;

    // 0x140a4554a: mov r11, r12
    r11 = v18301;

    // 0x140a45555: or r11, rbx
    r11 = v18325;

    // 0x140a45558: mov r13, r15
    r13 = v18032;

    // 0x140a4555b: or r11, r15
    r11 = v18032;

    // 0x140a4555e: or r11, r14
    r11 = v17988;

    // 0x140a45561: mov rbx, rax
    rbx = v18231;

    // 0x140a45564: mov r12, qword ptr [rbp - 0x200]
    r12 = v7541;

    // 0x140a4556b: sub rbx, r12
    rbx = v18413;

    // 0x140a45580: sub r14, r12
    r14 = v18431;

    // 0x140a45583: sub r14, r11
    r14 = v18435;

    // 0x140a45586: mov r15, qword ptr [rbp - 0x10]
    r15 = v14416;

    // 0x140a4558e: add r14, r11
    r14 = v18425;

    // 0x140a45591: add r12, r14
    r12 = v18457;

    // 0x140a45594: sub rbx, r14
    rbx = v18417;

    // 0x140a4559a: mov r11, r14
    r11 = v18481;

    // 0x140a455a2: add r12, r11
    r12 = v18491;

    // 0x140a455a5: sub rbx, r11
    rbx = v18473;

    // 0x140a455a8: sub r14, r11
    r14 = v18481;

    // 0x140a455b0: add r12, rbx
    r12 = v18519;

    // 0x140a455b3: sub r14, rbx
    r14 = v18511;

    // 0x140a455b6: mov r9, qword ptr [rbp - 0x30]
    r9 = v14949;

    // 0x140a455be: add r14, r12
    r14 = v18523;

    // 0x140a455c1: mov r12, qword ptr [rbp - 0x150]
    r12 = v7193;

    // 0x140a455d0: mov rbx, rax
    rbx = v18231;

    // 0x140a455d3: add rbx, rsi
    rbx = v18247;

    // 0x140a455d6: add rbx, rdi
    rbx = v18277;

    // 0x140a455d9: mov rsi, r8
    rsi = v18281;

    // 0x140a455dc: sub rsi, rcx
    rsi = v18584;

    // 0x140a455f0: mov rax, qword ptr [rbp - 0xd8]
    rax = v14485;

    // 0x140a455fa: sub rax, rcx
    rax = v18610;

    // 0x140a455fd: sub rax, rdi
    rax = v18618;

    // 0x140a45611: mov rax, qword ptr [rbp - 0xd0]
    rax = v14598;

    // 0x140a4561b: sub rax, rcx
    rax = v18650;

    // 0x140a4561e: sub rax, rdi
    rax = v18658;

    // 0x140a45621: sub rax, rsi
    rax = v18666;

    // 0x140a45635: add rbx, rcx
    rbx = v18297;

    // 0x140a45638: sub r8, rcx
    r8 = v18692;

    // 0x140a4563b: add rbx, rdi
    rbx = v18604;

    // 0x140a4563e: sub r8, rdi
    r8 = v18708;

    // 0x140a45641: add rbx, rsi
    rbx = v18644;

    // 0x140a45644: sub r8, rsi
    r8 = v18724;

    // 0x140a45647: mov rsi, qword ptr [rbp - 0x48]
    rsi = v14674;

    // 0x140a4564f: add rbx, r11
    rbx = v18750;

    // 0x140a45652: sub r8, r11
    r8 = v18740;

    // 0x140a45666: mov r14, r9
    r14 = v18539;

    // 0x140a45669: add rcx, rbx
    rcx = v18754;

    // 0x140a4569a: mov rcx, qword ptr [rbp - 0x128]
    rcx = v7230;

    // 0x140a456a1: mov r11, qword ptr [rbp - 0x158]
    r11 = v7450;

    // 0x140a456b8: add rax, qword ptr [rbp - 0x100]
    rax = v18849;

    // 0x140a456c7: mov rdi, qword ptr [rbp - 0x70]
    rdi = v18346;

    // 0x140a456cb: mov r9, qword ptr [rbp - 0x18]
    r9 = v18375;

    // 0x140a456cf: sub rdi, r9
    rdi = v18876;

    // 0x140a456d2: add r10, rdi
    r10 = v18327;

    // 0x140a456d9: sub rdi, r10
    rdi = v18880;

    // 0x140a456e6: add rax, rdi
    rax = v18908;

    // 0x140a456ed: sub rdi, rax
    rdi = v18900;

    // 0x140a456fa: add rcx, rdi
    rcx = v18930;

    // 0x140a45701: sub rdi, rcx
    rdi = v18922;

    // 0x140a4570e: add rsi, rdi
    rsi = v18952;

    // 0x140a45716: sub rdi, rsi
    rdi = v18944;

    // 0x140a45719: mov r8, rdi
    r8 = v18966;

    // 0x140a45726: add rdi, r8
    rdi = v18976;

    // 0x140a4572d: add rdx, r11
    rdx = v18837;

    // 0x140a45730: add rdx, qword ptr [rbp - 0x78]
    rdx = v18990;

    // 0x140a45734: add rdx, r9
    rdx = v18998;

    // 0x140a45737: add rdx, r10
    rdx = v19006;

    // 0x140a4573a: add rdx, rax
    rdx = v19014;

    // 0x140a4573d: add rdx, rcx
    rdx = v19022;

    // 0x140a45740: add rdx, rsi
    rdx = v19030;

    // 0x140a45743: add rdx, rdi
    rdx = v19038;

    // 0x140a45761: pop rbp
    rbp = v7203;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v18816;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v18857;

    // 0x14038d65a: mov rsp, r12
    rsp = v18553;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t234;
    zmm0 = t235;
    zmm0 = t236;
    zmm0 = t237;
    zmm0 = t238;
    zmm0 = t239;

    // 0x14038d691: mov r12, rsp
    r12 = v19888;

    // 0x1405bc615: mov rbp, rsp
    rbp = v19980;

    // 0x1405bc618: sub rsp, 0x210
    rsp = 0x7fff001fed60;

    // 0x1405bc63d: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v19941;

    // 0x1405bc655: mov rsi, rax
    rsi = v20039;

    // 0x1405bc666: mov r8, rax
    r8 = v20061;

    // 0x1405bc669: mov r11, rax
    r11 = v20061;

    // 0x1405bc683: mov rax, r8
    rax = v20083;

    // 0x1405bc6b0: mov rdi, rsi
    rdi = v20151;

    // 0x1405bc6b3: mov r14, rsi
    r14 = v20151;

    // 0x1405bc6d7: mov rcx, rdi
    rcx = v20171;

    // 0x1405bc6da: sub rcx, rax
    rcx = v20219;

    // 0x1405bc6dd: imul rcx, r8
    rcx = v20221;

    // 0x1405bc6e1: add rax, rdx
    rax = v20200;

    // 0x1405bc6e4: mov rdx, qword ptr [r12]
    rdx = v19920;

    // 0x1405bc6ef: mov rdx, qword ptr [r12 + 8]
    rdx = v17756;

    // 0x1405bc6fb: mov rdx, qword ptr [r12 + 0x30]
    rdx = v17769;

    // 0x1405bc731: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v17050;

    // 0x1405bc740: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x1405bc74f: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x1405bc79a: mov rcx, qword ptr [rcx + rax]
    rcx = v14416;

    // 0x1405bc7a8: mov rdx, rcx
    rdx = v20410;

    // 0x1405bc7ab: mov r9, rcx
    r9 = v20410;

    // 0x1405bc7ae: xor rdx, rax
    rdx = v20412;

    // 0x1405bc7b5: mov rcx, rdx
    rcx = v20425;

    // 0x1405bc7bc: mov rdi, rdx
    rdi = v20425;

    // 0x1405bc7d0: mov r8, r9
    r8 = v20416;

    // 0x1405bc7d3: mov rbx, r9
    rbx = v20416;

    // 0x1405bc7d6: xor r8, rsi
    r8 = v20454;

    // 0x1405bc7dd: mov rcx, r8
    rcx = v20467;

    // 0x1405bc7e4: mov r9, r8
    r9 = v20467;

    // 0x1405bc809: mov r10, r11
    r10 = v20071;

    // 0x1405bc80c: mov r12, r11
    r12 = v20071;

    // 0x1405bc82d: mov r11, r9
    r11 = v20514;

    // 0x1405bc854: mov rax, rbx
    rax = v20458;

    // 0x1405bc85b: mov r8, rbx
    r8 = v20458;

    // 0x1405bc85e: xor r8, rdi
    r8 = v20603;

    // 0x1405bc865: mov rcx, r8
    rcx = v20627;

    // 0x1405bc86c: mov r9, r8
    r9 = v20627;

    // 0x1405bc873: shr r9, cl
    r9 = v20642;

    // 0x1405bc8aa: xor rax, rdi
    rax = v20710;

    // 0x1405bc8b1: mov rcx, rax
    rcx = v20719;

    // 0x1405bc8b8: mov r9, rax
    r9 = v20719;

    // 0x1405bc8f4: mov rcx, r14
    rcx = v20161;

    // 0x1405bc8fd: mov rdi, rcx
    rdi = v20820;

    // 0x1405bc911: mov r15, qword ptr [rbp - 0x20]
    r15 = v20013;

    // 0x1405bc91b: mov r8, rcx
    r8 = v20853;

    // 0x1405bc92d: mov rcx, rax
    rcx = v20876;

    // 0x1405bc930: or rcx, qword ptr [rbp - 0x30]
    rcx = v20894;

    // 0x1405bc934: mov rax, rcx
    rax = v20896;

    // 0x1405bc937: mov rdx, rcx
    rdx = v20896;

    // 0x1405bc93a: imul rax, r10
    rax = v20552;

    // 0x1405bc93e: mov rcx, rdi
    rcx = v20828;

    // 0x1405bc944: mov rsi, qword ptr [rbp - 0x18]
    rsi = v20125;

    // 0x1405bc948: imul rcx, rsi
    rcx = v20913;

    // 0x1405bc964: mov rdi, r13
    rdi = v20028;

    // 0x1405bc96e: mov r8, r12
    r8 = v20529;

    // 0x1405bc988: mov r9, r14
    r9 = v20161;

    // 0x1405bc98b: mov r12, r14
    r12 = v20161;

    // 0x1405bc99b: mov rcx, r9
    rcx = v21024;

    // 0x1405bc9b9: mov rax, rdx
    rax = v20905;

    // 0x1405bc9bc: mov r11, rdx
    r11 = v20905;

    // 0x1405bc9c6: imul rax, r8
    rax = v20982;

    // 0x1405bc9cd: imul rcx, rsi
    rcx = v21093;

    // 0x1405bc9d1: mov r14, rsi
    r14 = v20921;

    // 0x1405bc9fe: lea rdx, [rsi + rcx]
    rdx = v21136;

    // 0x1405bca02: mov r8, rsi
    r8 = v21115;

    // 0x1405bca24: mov rdi, r8
    rdi = v21140;

    // 0x1405bca27: mov r9, r8
    r9 = v21140;

    // 0x1405bca2a: xor rdi, rdx
    rdi = v21168;

    // 0x1405bca31: mov rcx, rdi
    rcx = v21181;

    // 0x1405bca38: mov rsi, rdi
    rsi = v21181;

    // 0x1405bca53: xor r8, rdi
    r8 = v21221;

    // 0x1405bca5a: mov rcx, r8
    rcx = v21230;

    // 0x1405bca61: mov rdx, r8
    rdx = v21230;

    // 0x1405bca82: mov r10, rcx
    r10 = v21279;

    // 0x1405bca96: mov r8, r9
    r8 = v21172;

    // 0x1405bcaa0: xor r8, rdi
    r8 = v21299;

    // 0x1405bcaa7: mov rcx, r8
    rcx = v21321;

    // 0x1405bcaae: mov rsi, r8
    rsi = v21321;

    // 0x1405bcacc: mov r8, r9
    r8 = v21172;

    // 0x1405bcacf: xor r8, rdi
    r8 = v21368;

    // 0x1405bcad6: mov rcx, r8
    rcx = v21379;

    // 0x1405bcadd: mov r9, r8
    r9 = v21379;

    // 0x1405bcb3c: mov rdx, rcx
    rdx = v21510;

    // 0x1405bcb3f: or rdx, r11
    rdx = v21076;

    // 0x1405bcb49: mov rcx, qword ptr [rbp - 0x28]
    rcx = v20071;

    // 0x1405bcb50: imul rcx, rdx
    rcx = v21545;

    // 0x1405bcb60: imul rax, r14
    rax = v21565;

    // 0x1405bcb8d: mov rcx, rax
    rcx = v21614;

    // 0x1405bcb95: mov r11, rcx
    r11 = v21638;

    // 0x1405bcb9b: mov rbx, rdx
    rbx = v21640;

    // 0x1405bcbbb: mov r13, r11
    r13 = v21655;

    // 0x1405bcbcc: mov r11, r9
    r11 = v21629;

    // 0x1405bcca5: add rsi, rdx
    rsi = v22078;

    // 0x1405bce92: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v22368;

    // 0x1405bcef5: mov rax, qword ptr [rbp - 0x58]
    rax = v22301;

    // 0x1405bcf1e: mov rax, qword ptr [rbp - 0x68]
    rax = v22647;

    // 0x1405bcf2a: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v22674;

    // 0x1405bcfb5: and r10d, r14d
    r10 = 0x3e23;

    // 0x1405bcfbf: mov r15, rax
    r15 = v23239;

    // 0x1405bcfcf: and r13b, bl
    r13 = 0x0;

    // 0x1405bd034: mov rdx, r15
    rdx = v23246;

    // 0x1405bd06e: shr ebx, 6
    rbx = 0xc7;

    // 0x1405bd107: or r9d, eax
    r9 = 0xcb8c4cc7;

    // 0x1405bd10a: mov rdi, qword ptr [rbp - 0x138]
    rdi = v21172;

    // 0x1405bd111: mov rsi, qword ptr [rbp - 0x38]
    rsi = v20458;

    // 0x1405bd123: and rcx, rax
    rcx = 0x0;

    // 0x1405bd126: mov rax, rsi
    rax = v23815;

    // 0x1405bd137: or rax, rcx
    rax = v23821;

    // 0x1405bd141: sub r11, rax
    r11 = v23867;

    // 0x1405bd144: mov r12, qword ptr [rbp - 0xc0]
    r12 = v21525;

    // 0x1405bd14b: imul r11, r12
    r11 = v23869;

    // 0x1405bd156: sub rsi, rax
    rsi = v23883;

    // 0x1405bd15c: mov r15, qword ptr [rbp - 0x18]
    r15 = v20125;

    // 0x1405bd160: imul rsi, r15
    rsi = v23893;

    // 0x1405bd164: mov rdx, qword ptr [rbp - 0x110]
    rdx = v20935;

    // 0x1405bd16e: and r14b, 0x1f
    r14 = 0x0;

    // 0x1405bd172: lea edi, [rdi*8]
    rdi = 0x0;

    // 0x1405bd17d: and r8b, 0x1f
    r8 = 0xffffff1f;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t240;
    *(uint8_t*)0x7fff001fee4e = t241;
    *(uint8_t*)0x7fff001fee4d = t242;
    *(uint8_t*)0x7fff001fee4c = t243;
    *(uint8_t*)0x7fff001fee4b = t244;
    *(uint8_t*)0x7fff001fee4a = t245;
    *(uint8_t*)0x7fff001fee49 = t246;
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
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t247;
    *(uint8_t*)0x7fff001fee76 = t248;
    *(uint8_t*)0x7fff001fee75 = t249;
    *(uint8_t*)0x7fff001fee74 = t250;
    *(uint8_t*)0x7fff001fee73 = t251;
    *(uint8_t*)0x7fff001fee72 = t252;
    *(uint8_t*)0x7fff001fee71 = t253;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t254;
    *(uint8_t*)0x7fff001fee96 = t255;
    *(uint8_t*)0x7fff001fee95 = t256;
    *(uint8_t*)0x7fff001fee94 = t257;
    *(uint8_t*)0x7fff001fee93 = t258;
    *(uint8_t*)0x7fff001fee92 = t259;
    *(uint8_t*)0x7fff001fee91 = t260;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t261;
    *(uint8_t*)0x7fff001feece = t262;
    *(uint8_t*)0x7fff001feecd = t263;
    *(uint8_t*)0x7fff001feecc = t264;
    *(uint8_t*)0x7fff001feecb = t265;
    *(uint8_t*)0x7fff001feeca = t266;
    *(uint8_t*)0x7fff001feec9 = t267;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t268;
    *(uint8_t*)0x7fff001fee26 = t269;
    *(uint8_t*)0x7fff001fee25 = t270;
    *(uint8_t*)0x7fff001fee24 = t271;
    *(uint8_t*)0x7fff001fee23 = t272;
    *(uint8_t*)0x7fff001fee22 = t273;
    *(uint8_t*)0x7fff001fee21 = t274;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t275;
    *(uint8_t*)0x7fff001fef2e = t276;
    *(uint8_t*)0x7fff001fef2d = t277;
    *(uint8_t*)0x7fff001fef2c = t278;
    *(uint8_t*)0x7fff001fef2b = t279;
    *(uint8_t*)0x7fff001fef2a = t280;
    *(uint8_t*)0x7fff001fef29 = t281;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t282;
    *(uint8_t*)0x7fff001fef3e = t283;
    *(uint8_t*)0x7fff001fef3d = t284;
    *(uint8_t*)0x7fff001fef3c = t285;
    *(uint8_t*)0x7fff001fef3b = t286;
    *(uint8_t*)0x7fff001fef3a = t287;
    *(uint8_t*)0x7fff001fef39 = t288;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t289;
    *(uint8_t*)0x7fff001fef46 = t290;
    *(uint8_t*)0x7fff001fef45 = t291;
    *(uint8_t*)0x7fff001fef44 = t292;
    *(uint8_t*)0x7fff001fef43 = t293;
    *(uint8_t*)0x7fff001fef42 = t294;
    *(uint8_t*)0x7fff001fef41 = t295;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t296;
    *(uint8_t*)0x7fff001fef66 = t297;
    *(uint8_t*)0x7fff001fef65 = t298;
    *(uint8_t*)0x7fff001fef64 = t299;
    *(uint8_t*)0x7fff001fef63 = t300;
    *(uint8_t*)0x7fff001fef62 = t301;
    *(uint8_t*)0x7fff001fef61 = t302;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t303;
    *(uint8_t*)0x7fff001fef96 = t304;
    *(uint8_t*)0x7fff001fef95 = t305;
    *(uint8_t*)0x7fff001fef94 = t306;
    *(uint8_t*)0x7fff001fef93 = t307;
    *(uint8_t*)0x7fff001fef92 = t308;
    *(uint8_t*)0x7fff001fef91 = t309;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t310;
    *(uint8_t*)0x7fff001fef9e = t311;
    *(uint8_t*)0x7fff001fef9d = t312;
    *(uint8_t*)0x7fff001fef9c = t313;
    *(uint8_t*)0x7fff001fef9b = t314;
    *(uint8_t*)0x7fff001fef9a = t315;
    *(uint8_t*)0x7fff001fef99 = t316;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t317;
    *(uint8_t*)0x7fff001fefb6 = t318;
    *(uint8_t*)0x7fff001fefb5 = t319;
    *(uint8_t*)0x7fff001fefb4 = t320;
    *(uint8_t*)0x7fff001fefb3 = t321;
    *(uint8_t*)0x7fff001fefb2 = t322;
    *(uint8_t*)0x7fff001fefb1 = t323;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14049242d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141172ca8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141172cb9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141cd2444: push rbp
    *(uint8_t*)0x7fff001fee37 = t296;
    *(uint8_t*)0x7fff001fee36 = t297;
    *(uint8_t*)0x7fff001fee35 = t298;
    *(uint8_t*)0x7fff001fee34 = t299;
    *(uint8_t*)0x7fff001fee33 = t300;
    *(uint8_t*)0x7fff001fee32 = t301;
    *(uint8_t*)0x7fff001fee31 = t302;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141cd2453: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x141cd245c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t324;
    *(uint8_t*)0x7fff001fedd6 = t325;
    *(uint8_t*)0x7fff001fedd5 = t326;
    *(uint8_t*)0x7fff001fedd4 = t327;
    *(uint8_t*)0x7fff001fedd3 = t328;
    *(uint8_t*)0x7fff001fedd2 = t329;
    *(uint8_t*)0x7fff001fedd1 = t330;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x141cd2465: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t331;
    *(uint8_t*)0x7fff001fedce = t332;
    *(uint8_t*)0x7fff001fedcd = t333;
    *(uint8_t*)0x7fff001fedcc = t334;
    *(uint8_t*)0x7fff001fedcb = t335;
    *(uint8_t*)0x7fff001fedca = t336;
    *(uint8_t*)0x7fff001fedc9 = t337;
    *(uint64_t*)0x7fff001fedc8 = v2818;

    // 0x141cd2492: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb25fd3d51bd4f75e;

    // 0x141cd2498: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2861;

    // 0x141cd24c9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x703dbbe940b4159c;

    // 0x141cd24cf: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2922;

    // 0x141cd24dd: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2937;

    // 0x141cd24f9: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2982;

    // 0x141cd2500: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v2831;

    // 0x141cd250f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t338;
    *(uint8_t*)0x7fff001fedee = t339;
    *(uint8_t*)0x7fff001feded = t340;
    *(uint8_t*)0x7fff001fedec = t341;
    *(uint8_t*)0x7fff001fedeb = t342;
    *(uint8_t*)0x7fff001fedea = t343;
    *(uint8_t*)0x7fff001fede9 = t344;
    *(uint64_t*)0x7fff001fede8 = v3022;

    // 0x141cd2522: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3047;

    // 0x141cd252e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t345;
    *(uint8_t*)0x7fff001fed66 = t346;
    *(uint8_t*)0x7fff001fed65 = t347;
    *(uint8_t*)0x7fff001fed64 = t348;
    *(uint8_t*)0x7fff001fed63 = t349;
    *(uint8_t*)0x7fff001fed62 = t350;
    *(uint8_t*)0x7fff001fed61 = t351;
    *(uint64_t*)0x7fff001fed60 = v3060;

    // 0x141cd253d: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v3073;

    // 0x141cd254c: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v3086;

    // 0x141cd255b: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t352;
    *(uint8_t*)0x7fff001fedde = t353;
    *(uint8_t*)0x7fff001feddd = t354;
    *(uint8_t*)0x7fff001feddc = t355;
    *(uint8_t*)0x7fff001feddb = t356;
    *(uint8_t*)0x7fff001fedda = t357;
    *(uint8_t*)0x7fff001fedd9 = t358;
    *(uint64_t*)0x7fff001fedd8 = v3099;

    // 0x141cd261b: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2833;

    // 0x141cd267a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cd2687: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3429;

    // 0x141cd26b6: mov qword ptr [rbp - 0xc8], r12
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x141cd27a5: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cd27f1: mov qword ptr [rbp - 0xc0], r13
    *(uint64_t*)0x7fff001fed70 = v3865;

    // 0x141cd283e: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3944;

    // 0x141cd2877: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v4014;

    // 0x141cd294f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbf7b6bc2cef7c961;

    // 0x141cd295f: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4276;

    // 0x141cd2970: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v4206;

    // 0x141cd2996: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v4358;

    // 0x141cd2aaf: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v4682;

    // 0x141cd2b14: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v4814;

    // 0x141cd2b1e: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v4832;

    // 0x141cd2b51: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v4901;

    // 0x141cd2c48: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v5183;

    // 0x141cd2c96: cmp r12, rcx
    *(bytes<0>*)<sym> = t359;

    // 0x141cd2cca: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v5337;

    // 0x141cd2cd8: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t360;
    *(uint8_t*)0x7fff001fed96 = t361;
    *(uint8_t*)0x7fff001fed95 = t362;
    *(uint8_t*)0x7fff001fed94 = t363;
    *(uint8_t*)0x7fff001fed93 = t364;
    *(uint8_t*)0x7fff001fed92 = t365;
    *(uint8_t*)0x7fff001fed91 = t366;
    *(uint64_t*)0x7fff001fed90 = v5366;

    // 0x141cd2d1f: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5482;

    // 0x141cd2d4b: and esi, edx
    *(bytes<0>*)<sym> = t367;

    // 0x141cd2d6e: cmp rcx, rdi
    *(bytes<0>*)<sym> = t368;

    // 0x141cd2d71: adc r10d, r8d
    *(bytes<0>*)<sym> = t369;

    // 0x141cd2d77: cmp rcx, rax
    *(bytes<0>*)<sym> = t370;

    // 0x141cd2d7a: sbb r10d, esi
    *(bytes<0>*)<sym> = t371;

    // 0x141cd2d8a: and ecx, eax
    *(bytes<0>*)<sym> = t372;

    // 0x141cd2d8c: add ecx, ecx
    *(bytes<0>*)<sym> = t373;

    // 0x141cd2d8e: add r9d, r15d
    *(bytes<0>*)<sym> = t374;

    // 0x141cd2d97: sub r9d, ecx
    *(bytes<0>*)<sym> = t375;

    // 0x141cd2da8: and esi, ecx
    *(bytes<0>*)<sym> = t376;

    // 0x141cd2dbd: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t377;
    *(uint8_t*)0x7fff001fedae = t378;
    *(uint8_t*)0x7fff001fedad = t379;
    *(uint8_t*)0x7fff001fedac = t380;
    *(uint8_t*)0x7fff001fedab = t381;
    *(uint8_t*)0x7fff001fedaa = t382;
    *(uint8_t*)0x7fff001feda9 = t383;
    *(uint64_t*)0x7fff001feda8 = v5644;

    // 0x141cd2ddb: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v5771;

    // 0x141cd2deb: and eax, r10d
    *(bytes<0>*)<sym> = t384;

    // 0x141cd2dee: and r9d, r10d
    *(bytes<0>*)<sym> = t385;

    // 0x141cd2dff: lea r14d, [rdx + r11]
    *(bytes<0>*)<sym> = t386;

    // 0x141cd2e08: cmp ecx, eax
    *(bytes<0>*)<sym> = t387;

    // 0x141cd2e11: cmp r9d, eax
    *(bytes<0>*)<sym> = t388;

    // 0x141cd2e18: add r14d, edi
    *(bytes<0>*)<sym> = t389;

    // 0x141cd2e1e: and ebx, r10d
    *(bytes<0>*)<sym> = t390;

    // 0x141cd2e21: sub r14d, esi
    *(bytes<0>*)<sym> = t391;

    // 0x141cd2e24: sub r14d, r8d
    *(bytes<0>*)<sym> = t392;

    // 0x141cd2e27: and r10d, r14d
    *(bytes<0>*)<sym> = t393;

    // 0x141cd2e4d: cmp r11d, ebx
    *(bytes<0>*)<sym> = t394;

    // 0x141cd2e54: add edx, edi
    *(bytes<0>*)<sym> = t395;

    // 0x141cd2e56: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = t396;

    // 0x141cd2e65: cmp r10d, ebx
    *(bytes<0>*)<sym> = t397;

    // 0x141cd2e83: mov qword ptr [r10 + r11], rbx
    *(uint64_t*)0x7fff001fed48 = v6031;

    // 0x141cd2e87: add esi, r8d
    *(bytes<0>*)<sym> = t398;

    // 0x141cd2e8a: neg esi
    *(bytes<0>*)<sym> = t399;

    // 0x141cd2e8c: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = t400;

    // 0x141cd2eb4: movzx eax, al
    *(bytes<0>*)<sym> = t401;
    *(bytes<0>*)<sym> = t402;

    // 0x141cd2f1c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6240;

    // 0x141cd2f28: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v6260;

    // 0x141cd2f4e: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6293;

    // 0x141cd2f6d: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v6328;

    // 0x141cd2f85: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6361;

    // 0x141cd2fee: mov qword ptr [rdi], rsi
    *(uint64_t*)0x7fff001fee40 = v6510;

    // 0x141cd2ff1: mov qword ptr [rdi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t403;
    *(uint8_t*)0x7fff001fee4e = t404;
    *(uint8_t*)0x7fff001fee4d = t405;
    *(uint8_t*)0x7fff001fee4c = t406;
    *(uint8_t*)0x7fff001fee4b = t407;
    *(uint8_t*)0x7fff001fee4a = t408;
    *(uint8_t*)0x7fff001fee49 = t409;
    *(uint64_t*)0x7fff001fee48 = v6500;

    // 0x141cd3073: mov qword ptr [rdi + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t410;
    *(uint8_t*)0x7fff001fee76 = t411;
    *(uint8_t*)0x7fff001fee75 = t412;
    *(uint8_t*)0x7fff001fee74 = t413;
    *(uint8_t*)0x7fff001fee73 = t414;
    *(uint8_t*)0x7fff001fee72 = t415;
    *(uint8_t*)0x7fff001fee71 = t416;
    *(uint64_t*)0x7fff001fee70 = v6643;

    // 0x141cd308f: mov qword ptr [rdi + 0x88], r13
    *(uint8_t*)0x7fff001feecf = t417;
    *(uint8_t*)0x7fff001feece = t418;
    *(uint8_t*)0x7fff001feecd = t419;
    *(uint8_t*)0x7fff001feecc = t420;
    *(uint8_t*)0x7fff001feecb = t421;
    *(uint8_t*)0x7fff001feeca = t422;
    *(uint8_t*)0x7fff001feec9 = t423;
    *(uint64_t*)0x7fff001feec8 = v6685;

    // 0x141cd30f3: mov qword ptr [rdi + 0xe8], rbx
    *(uint8_t*)0x7fff001fef2f = t424;
    *(uint8_t*)0x7fff001fef2e = t425;
    *(uint8_t*)0x7fff001fef2d = t426;
    *(uint8_t*)0x7fff001fef2c = t427;
    *(uint8_t*)0x7fff001fef2b = t428;
    *(uint8_t*)0x7fff001fef2a = t429;
    *(uint8_t*)0x7fff001fef29 = t430;
    *(uint64_t*)0x7fff001fef28 = v6782;

    // 0x141cd3186: mov qword ptr [rdi + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v6913;

    // 0x141cd31a9: mov qword ptr [rdi + 0x128], rsi
    *(uint64_t*)0x7fff001fef68 = v6944;

    // 0x141cd31c4: mov qword ptr [rdi + 0x170], rbx
    *(uint64_t*)0x7fff001fefb0 = v6993;

    // 0x141cd3206: mov qword ptr [rdi + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v7080;

    // 0x140a43385: push rbp
    *(uint8_t*)0x7fff001fee37 = t431;
    *(uint8_t*)0x7fff001fee36 = t432;
    *(uint8_t*)0x7fff001fee35 = t433;
    *(uint8_t*)0x7fff001fee34 = t434;
    *(uint8_t*)0x7fff001fee33 = t435;
    *(uint8_t*)0x7fff001fee32 = t436;
    *(uint8_t*)0x7fff001fee31 = t437;
    *(uint64_t*)0x7fff001fee30 = v7203;

    // 0x140a43394: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x35;
    *(uint8_t*)0x7fff001fed0e = 0x11;
    *(uint8_t*)0x7fff001fed0d = 0xcc;
    *(uint8_t*)0x7fff001fed0c = 0xaf;
    *(uint8_t*)0x7fff001fed0b = 0x9;
    *(uint8_t*)0x7fff001fed0a = 0x97;
    *(uint8_t*)0x7fff001fed09 = 0xc3;
    *(uint64_t*)0x7fff001fed08 = v7230;

    // 0x140a433a0: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t438;
    *(uint8_t*)0x7fff001fed2e = t439;
    *(uint8_t*)0x7fff001fed2d = t440;
    *(uint8_t*)0x7fff001fed2c = t441;
    *(uint8_t*)0x7fff001fed2b = t442;
    *(uint8_t*)0x7fff001fed2a = t443;
    *(uint8_t*)0x7fff001fed29 = t444;
    *(uint64_t*)0x7fff001fed28 = v7243;

    // 0x140a433ac: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t445;
    *(uint8_t*)0x7fff001fec9e = t446;
    *(uint8_t*)0x7fff001fec9d = t447;
    *(uint8_t*)0x7fff001fec9c = t448;
    *(uint8_t*)0x7fff001fec9b = t449;
    *(uint8_t*)0x7fff001fec9a = t450;
    *(uint8_t*)0x7fff001fec99 = t451;
    *(uint64_t*)0x7fff001fec98 = v7256;

    // 0x140a433dc: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xcfea7bdaa5015513;

    // 0x140a433e3: mov dword ptr [rbp - 0x13c], esi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint32_t*)0x7fff001fecf4 = 0x1;

    // 0x140a433f6: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xcfea7bdaa5015514;

    // 0x140a43444: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xee;
    *(uint64_t*)0x7fff001fece0 = v7193;

    // 0x140a43450: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v7411;

    // 0x140a43459: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t452;
    *(uint8_t*)0x7fff001fed16 = t453;
    *(uint8_t*)0x7fff001fed15 = t454;
    *(uint8_t*)0x7fff001fed14 = t455;
    *(uint8_t*)0x7fff001fed13 = t456;
    *(uint8_t*)0x7fff001fed12 = t457;
    *(uint8_t*)0x7fff001fed11 = t458;
    *(uint64_t*)0x7fff001fed10 = v7424;

    // 0x140a43468: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t459;
    *(uint8_t*)0x7fff001fedc6 = t460;
    *(uint8_t*)0x7fff001fedc5 = t461;
    *(uint8_t*)0x7fff001fedc4 = t462;
    *(uint8_t*)0x7fff001fedc3 = t463;
    *(uint8_t*)0x7fff001fedc2 = t464;
    *(uint8_t*)0x7fff001fedc1 = t465;
    *(uint64_t*)0x7fff001fedc0 = v7437;

    // 0x140a43474: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x40;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x3d;
    *(uint64_t*)0x7fff001fecd8 = v7450;

    // 0x140a43483: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = t466;
    *(uint8_t*)0x7fff001fec76 = t467;
    *(uint8_t*)0x7fff001fec75 = t468;
    *(uint8_t*)0x7fff001fec74 = t469;
    *(uint8_t*)0x7fff001fec73 = t470;
    *(uint8_t*)0x7fff001fec72 = t471;
    *(uint8_t*)0x7fff001fec71 = t472;
    *(uint64_t*)0x7fff001fec70 = v7463;

    // 0x140a43492: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v7476;

    // 0x140a434a1: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v7489;

    // 0x140a434b0: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v7502;

    // 0x140a434bf: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = t473;
    *(uint8_t*)0x7fff001fec46 = t474;
    *(uint8_t*)0x7fff001fec45 = t475;
    *(uint8_t*)0x7fff001fec44 = t476;
    *(uint8_t*)0x7fff001fec43 = t477;
    *(uint8_t*)0x7fff001fec42 = t478;
    *(uint8_t*)0x7fff001fec41 = t479;
    *(uint64_t*)0x7fff001fec40 = v7515;

    // 0x140a434ce: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = t480;
    *(uint8_t*)0x7fff001fec3e = t481;
    *(uint8_t*)0x7fff001fec3d = t482;
    *(uint8_t*)0x7fff001fec3c = t483;
    *(uint8_t*)0x7fff001fec3b = t484;
    *(uint8_t*)0x7fff001fec3a = t485;
    *(uint8_t*)0x7fff001fec39 = t486;
    *(uint64_t*)0x7fff001fec38 = v7528;

    // 0x140a434dd: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v7541;

    // 0x140a434ee: mov qword ptr [rdx + rcx], rsi
    *(uint64_t*)0x7fff001ff110 = v7392;

    // 0x140a4352a: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v7618;

    // 0x140a43569: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v7682;

    // 0x140a435a5: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v7744;

    // 0x140a435b9: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v7759;

    // 0x140a435dd: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v7799;

    // 0x140a4360a: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v7853;

    // 0x140a4361f: mov qword ptr [rbp - 0xf8], r10
    *(uint64_t*)0x7fff001fed38 = v7269;

    // 0x140a4367c: mov qword ptr [rbp - 0xd0], r14
    *(uint64_t*)0x7fff001fed60 = v7981;

    // 0x140a436e3: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001feda8 = v7918;

    // 0x140a4370f: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v8007;

    // 0x140a43768: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a4377f: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v8279;

    // 0x140a43783: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v8072;

    // 0x140a4379a: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v8320;

    // 0x140a437ab: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = 0x6e;
    *(uint8_t*)0x7fff001fed1e = 0x9f;
    *(uint8_t*)0x7fff001fed1d = 0x5d;
    *(uint8_t*)0x7fff001fed1c = 0xc7;
    *(uint8_t*)0x7fff001fed1b = 0xed;
    *(uint8_t*)0x7fff001fed1a = 0x56;
    *(uint8_t*)0x7fff001fed19 = 0x7c;
    *(uint64_t*)0x7fff001fed18 = v7829;

    // 0x140a437b5: mov qword ptr [rbp - 0xe0], r15
    *(uint64_t*)0x7fff001fed50 = v7779;

    // 0x140a437d2: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v8384;

    // 0x140a437e9: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v8415;

    // 0x140a43830: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v8494;

    // 0x140a43842: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v7325;

    // 0x140a43919: mov qword ptr [rbp - 0x1b8], r11
    *(uint8_t*)0x7fff001fec7f = 0x76;
    *(uint8_t*)0x7fff001fec7e = 0xfd;
    *(uint8_t*)0x7fff001fec7d = 0x75;
    *(uint8_t*)0x7fff001fec7c = 0xde;
    *(uint8_t*)0x7fff001fec7b = 0xcf;
    *(uint8_t*)0x7fff001fec7a = 0x96;
    *(uint8_t*)0x7fff001fec79 = 0x32;
    *(uint64_t*)0x7fff001fec78 = v8765;

    // 0x140a4393c: mov dword ptr [rbp - 0x138], edx
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x140a4394d: mov dword ptr [rbp - 0x60], edx
    *(uint32_t*)0x7fff001fedd0 = 0x1;

    // 0x140a43956: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v8536;

    // 0x140a4396f: cmp ecx, edx
    *(bytes<0>*)<sym> = 0xc0007fff;

    // 0x140a4397e: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v8903;

    // 0x140a4398d: cmp edx, ecx
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x140a439a3: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v8971;

    // 0x140a439ac: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v8991;

    // 0x140a439ce: mov byte ptr [rbp - 4], cl
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x140a439d5: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v9057;

    // 0x140a439e2: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v9076;

    // 0x140a439ee: cmp cl, al
    *(bytes<0>*)<sym> = 0xfe;

    // 0x140a43a04: mov dword ptr [rbp - 0x134], esi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint32_t*)0x7fff001fecfc = 0x0;

    // 0x140a43a0d: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v9136;

    // 0x140a43a17: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v9072;

    // 0x140a43a27: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v9190;

    // 0x140a43a57: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a43a5d: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a43a8f: mov dword ptr [rbp - 0xc8], ecx
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x140a43b23: cmp dword ptr [rbp - 0xc8], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a43b2f: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a43b4b: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a43ba1: cmp eax, esi
    *(bytes<0>*)<sym> = 0xfff84000;

    // 0x140a43ba8: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xfffb3027;

    // 0x140a43c37: cmp edx, r15d
    *(bytes<0>*)<sym> = 0xfff82040;

    // 0x140a43c3f: cmp edx, r9d
    *(bytes<0>*)<sym> = 0xffffd027;

    // 0x140a43c85: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x40000;

    // 0x140a43c8c: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xffffef87;

    // 0x140a43d1f: cmp edi, esi
    *(bytes<0>*)<sym> = 0x16008000;

    // 0x140a43d2a: cmp esi, ebx
    *(bytes<0>*)<sym> = 0xebbf8000;

    // 0x140a43d35: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0xffffe3cd;

    // 0x140a43d96: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a43dbb: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a43dc0: test r11d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a43e2b: cmp sil, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a43e33: cmp sil, dl
    *(bytes<0>*)<sym> = 0x3;

    // 0x140a43e81: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0xcb;
    *(uint8_t*)0x7fff001fed4a = 0x8c;
    *(uint8_t*)0x7fff001fed49 = 0x4c;
    *(uint64_t*)0x7fff001fed48 = v10875;

    // 0x140a43e8d: cmp bl, r11b
    *(bytes<0>*)<sym> = 0xf9;

    // 0x140a43e98: cmp dil, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a43ecb: cmp r9b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a43ed5: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a43ee3: cmp r15b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a43ef0: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a43f42: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x44cc7;

    // 0x140a43f4f: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a43f88: cmp eax, 1
    *(bytes<0>*)<sym> = 0x44cc7;

    // 0x140a43f94: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v11403;

    // 0x140a43f9b: mov dword ptr [rdx + r8], ecx
    *(uint32_t*)0x7fff001fed88 = 0xcb8c4cc8;

    // 0x140a44004: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v11517;

    // 0x140a44145: mov qword ptr [rbp - 0xa0], rbx
    *(uint64_t*)0x7fff001fed90 = v11748;

    // 0x140a44171: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v11793;

    // 0x140a441ca: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a441d8: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v12012;

    // 0x140a4424a: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x9b;
    *(uint8_t*)0x7fff001fed3e = 0x12;
    *(uint8_t*)0x7fff001fed3d = 0xf3;
    *(uint8_t*)0x7fff001fed3c = 0x94;
    *(uint8_t*)0x7fff001fed3b = 0xed;
    *(uint8_t*)0x7fff001fed3a = 0xf0;
    *(uint8_t*)0x7fff001fed39 = 0xc5;
    *(uint64_t*)0x7fff001fed38 = v12132;

    // 0x140a44310: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v12364;

    // 0x140a44359: cmp r9, rax
    *(bytes<0>*)<sym> = 0xafbf239268534db9;

    // 0x140a443d8: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v12478;

    // 0x140a443e5: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12614;

    // 0x140a443fd: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a44415: mov qword ptr [rbp - 0x188], r14
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v12524;

    // 0x140a4444b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a44492: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a4450c: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x9c861cae90e22ec7;

    // 0x140a44512: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x140a4454e: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb19d13c36737bfe9;

    // 0x140a44555: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x140a44597: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x2b09341cee631a72;

    // 0x140a4459d: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140a445ab: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v13123;

    // 0x140a445bc: cmp sil, cl
    *(bytes<0>*)<sym> = 0xff;

    // 0x140a445c5: cmp cl, dl
    *(bytes<0>*)<sym> = 0x1;

    // 0x140a445d6: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a4464d: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x19;
    *(uint8_t*)0x7fff001fed56 = 0xfc;
    *(uint8_t*)0x7fff001fed55 = 0x5a;
    *(uint8_t*)0x7fff001fed54 = 0x5;
    *(uint8_t*)0x7fff001fed53 = 0x58;
    *(uint8_t*)0x7fff001fed52 = 0x3e;
    *(uint8_t*)0x7fff001fed51 = 0xea;
    *(uint64_t*)0x7fff001fed50 = v13346;

    // 0x140a446a1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x86fbcd66cd494472;

    // 0x140a446a8: mov dword ptr [rbp - 0x50], esi
    *(uint32_t*)0x7fff001fede0 = 0x1;

    // 0x140a446bb: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v13242;

    // 0x140a446f5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9044aeb73335bea8;

    // 0x140a446fc: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v13575;

    // 0x140a44742: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf6b23655d222f922;

    // 0x140a44748: mov dword ptr [rbp - 0x4c], ecx
    *(uint32_t*)0x7fff001fede4 = 0x1;

    // 0x140a4475a: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v13685;

    // 0x140a447e1: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v13756;

    // 0x140a447fa: mov dword ptr [rbp - 0x130], ecx
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint8_t*)0x7fff001fed00 = 0x1;
    *(uint32_t*)0x7fff001fed00 = 0x1;

    // 0x140a4487b: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v14024;

    // 0x140a4488d: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v14056;

    // 0x140a448f9: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v14177;

    // 0x140a44923: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5f3d36cf20f127a8;

    // 0x140a4496b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xce38af4f032d0c6;

    // 0x140a449aa: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc3e5c581850fec91;

    // 0x140a449bc: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v14416;

    // 0x140a449ec: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0xfd;
    *(uint8_t*)0x7fff001fed5e = 0x4e;
    *(uint8_t*)0x7fff001fed5d = 0xce;
    *(uint8_t*)0x7fff001fed5c = 0x34;
    *(uint8_t*)0x7fff001fed5b = 0x4d;
    *(uint8_t*)0x7fff001fed5a = 0x7a;
    *(uint8_t*)0x7fff001fed59 = 0x99;
    *(uint64_t*)0x7fff001fed58 = v14485;

    // 0x140a44a46: mov qword ptr [rbp - 0xd0], rbx
    *(uint64_t*)0x7fff001fed60 = v14598;

    // 0x140a44a77: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v14674;

    // 0x140a44ad1: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v14784;

    // 0x140a44af2: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v14844;

    // 0x140a44b32: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v14949;

    // 0x140a44b3d: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v14971;

    // 0x140a44bf4: mov ecx, edx
    *(bytes<0>*)<sym> = t487;

    // 0x140a44bfa: and ecx, r12d
    *(bytes<0>*)<sym> = t488;

    // 0x140a44bfd: add ecx, ecx
    *(bytes<0>*)<sym> = t489;

    // 0x140a44bff: lea r15d, [rdx + r12]
    *(bytes<0>*)<sym> = t490;

    // 0x140a44c06: sub r15d, ecx
    *(bytes<0>*)<sym> = t491;

    // 0x140a44c17: and edi, ecx
    *(bytes<0>*)<sym> = t492;

    // 0x140a44c19: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t493;
    *(uint8_t*)0x7fff001fed7e = t494;
    *(uint8_t*)0x7fff001fed7d = t495;
    *(uint8_t*)0x7fff001fed7c = t496;
    *(uint8_t*)0x7fff001fed7b = t497;
    *(uint8_t*)0x7fff001fed7a = t498;
    *(uint8_t*)0x7fff001fed79 = t499;
    *(uint64_t*)0x7fff001fed78 = v15127;

    // 0x140a44c23: mov qword ptr [rbp - 0xc0], rbx
    *(uint64_t*)0x7fff001fed70 = v15141;

    // 0x140a44c54: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t500;
    *(uint8_t*)0x7fff001fedde = t501;
    *(uint8_t*)0x7fff001feddd = t502;
    *(uint8_t*)0x7fff001feddc = t503;
    *(uint8_t*)0x7fff001feddb = t504;
    *(uint8_t*)0x7fff001fedda = t505;
    *(uint8_t*)0x7fff001fedd9 = t506;
    *(uint64_t*)0x7fff001fedd8 = v15326;

    // 0x140a44c5c: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v15345;

    // 0x140a44c66: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t507;
    *(uint8_t*)0x7fff001fed2e = t508;
    *(uint8_t*)0x7fff001fed2d = t509;
    *(uint8_t*)0x7fff001fed2c = t510;
    *(uint8_t*)0x7fff001fed2b = t511;
    *(uint8_t*)0x7fff001fed2a = t512;
    *(uint8_t*)0x7fff001fed29 = t513;
    *(uint64_t*)0x7fff001fed28 = v15360;

    // 0x140a44c77: and eax, ebx
    *(bytes<0>*)<sym> = t514;

    // 0x140a44c79: and r15d, ebx
    *(bytes<0>*)<sym> = t515;

    // 0x140a44c8a: lea r11d, [r10 + rsi]
    *(bytes<0>*)<sym> = t516;

    // 0x140a44c93: cmp ecx, eax
    *(bytes<0>*)<sym> = t517;

    // 0x140a44c9c: cmp r15d, eax
    *(bytes<0>*)<sym> = t518;

    // 0x140a44ca3: add r11d, r8d
    *(bytes<0>*)<sym> = t519;

    // 0x140a44ca9: sub r11d, edi
    *(bytes<0>*)<sym> = t520;

    // 0x140a44cac: sub r11d, r9d
    *(bytes<0>*)<sym> = t521;

    // 0x140a44caf: mov dword ptr [rbp - 0x12c], r11d
    *(uint8_t*)0x7fff001fed07 = t522;
    *(uint8_t*)0x7fff001fed06 = t523;
    *(uint8_t*)0x7fff001fed05 = t524;
    *(uint8_t*)0x7fff001fed04 = t525;
    *(uint32_t*)0x7fff001fed04 = v15488;

    // 0x140a44cd2: and ebx, eax
    *(bytes<0>*)<sym> = t526;

    // 0x140a44cdb: and r11d, eax
    *(bytes<0>*)<sym> = t527;

    // 0x140a44ce9: cmp esi, ebx
    *(bytes<0>*)<sym> = t528;

    // 0x140a44cee: add r10d, r8d
    *(bytes<0>*)<sym> = t529;

    // 0x140a44cf1: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = t530;

    // 0x140a44d02: cmp r11d, ebx
    *(bytes<0>*)<sym> = t531;

    // 0x140a44d08: add edi, r9d
    *(bytes<0>*)<sym> = t532;

    // 0x140a44d0b: neg edi
    *(bytes<0>*)<sym> = t533;

    // 0x140a44d0d: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t534;

    // 0x140a44d28: movzx eax, al
    *(bytes<0>*)<sym> = t535;
    *(bytes<0>*)<sym> = t536;

    // 0x140a44d84: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t537;
    *(uint8_t*)0x7fff001fedde = t538;
    *(uint8_t*)0x7fff001feddd = t539;
    *(uint8_t*)0x7fff001feddc = t540;
    *(uint8_t*)0x7fff001feddb = t541;
    *(uint8_t*)0x7fff001fedda = t542;
    *(uint8_t*)0x7fff001fedd9 = t543;
    *(uint64_t*)0x7fff001fedd8 = v15814;

    // 0x140a44e3c: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v16059;

    // 0x140a44e51: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t544;
    *(uint8_t*)0x7fff001fee1e = t545;
    *(uint8_t*)0x7fff001fee1d = t546;
    *(uint8_t*)0x7fff001fee1c = t547;
    *(uint8_t*)0x7fff001fee1b = t548;
    *(uint8_t*)0x7fff001fee1a = t549;
    *(uint8_t*)0x7fff001fee19 = t550;
    *(uint64_t*)0x7fff001fee18 = v16102;

    // 0x140a44e85: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v16185;

    // 0x140a44ea1: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v16220;

    // 0x140a44ebd: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v16255;

    // 0x140a44f13: cmp eax, edx
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x140a44f18: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x1;

    // 0x140a44f34: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a44fea: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t551;
    *(uint8_t*)0x7fff001fedae = t552;
    *(uint8_t*)0x7fff001fedad = t553;
    *(uint8_t*)0x7fff001fedac = t554;
    *(uint8_t*)0x7fff001fedab = t555;
    *(uint8_t*)0x7fff001fedaa = t556;
    *(uint8_t*)0x7fff001feda9 = t557;
    *(uint64_t*)0x7fff001feda8 = v16617;

    // 0x140a45012: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x1;

    // 0x140a45025: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a451e5: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v17306;

    // 0x140a45207: cmp qword ptr [rbp - 0x1b8], 0
    *(bytes<0>*)<sym> = v8765;

    // 0x140a4521d: cmp qword ptr [rbp - 0x180], 0
    *(bytes<0>*)<sym> = v14024;

    // 0x140a452dc: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a452f6: mov qword ptr [r9 + rdx], r8
    *(uint64_t*)0x7fff001fed88 = v17610;

    // 0x140a45309: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a45325: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a4532a: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a45335: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a45346: mov qword ptr [r13], rdi
    *(uint8_t*)0x7fff001fee43 = 0x89;
    *(uint8_t*)0x7fff001fee42 = 0xf4;
    *(uint8_t*)0x7fff001fee41 = 0x39;
    *(uint64_t*)0x7fff001fee40 = v17743;

    // 0x140a4534e: mov qword ptr [r13 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t558;
    *(uint8_t*)0x7fff001fee4e = t559;
    *(uint8_t*)0x7fff001fee4d = t560;
    *(uint8_t*)0x7fff001fee4c = t561;
    *(uint8_t*)0x7fff001fee4b = t562;
    *(uint8_t*)0x7fff001fee4a = t563;
    *(uint8_t*)0x7fff001fee49 = t564;
    *(uint64_t*)0x7fff001fee48 = v17756;

    // 0x140a45356: mov qword ptr [r13 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t565;
    *(uint8_t*)0x7fff001fee76 = t566;
    *(uint8_t*)0x7fff001fee75 = t567;
    *(uint8_t*)0x7fff001fee74 = t568;
    *(uint8_t*)0x7fff001fee73 = t569;
    *(uint8_t*)0x7fff001fee72 = t570;
    *(uint8_t*)0x7fff001fee71 = t571;
    *(uint64_t*)0x7fff001fee70 = v17769;

    // 0x140a4535e: mov qword ptr [r13 + 0x48], rdi
    *(uint64_t*)0x7fff001fee88 = v17782;

    // 0x140a45369: mov qword ptr [r13 + 0x50], rdi
    *(uint64_t*)0x7fff001fee90 = v17795;

    // 0x140a45371: mov qword ptr [r13 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint64_t*)0x7fff001feec8 = v17808;

    // 0x140a45378: mov qword ptr [r13 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t572;
    *(uint8_t*)0x7fff001fef2e = t573;
    *(uint8_t*)0x7fff001fef2d = t574;
    *(uint8_t*)0x7fff001fef2c = t575;
    *(uint8_t*)0x7fff001fef2b = t576;
    *(uint8_t*)0x7fff001fef2a = t577;
    *(uint8_t*)0x7fff001fef29 = t578;
    *(uint64_t*)0x7fff001fef28 = v17050;

    // 0x140a45386: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v17832;

    // 0x140a4538d: mov qword ptr [r13 + 0x108], r11
    *(uint64_t*)0x7fff001fef48 = v17534;

    // 0x140a45397: test r14d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a4546e: mov qword ptr [r13 + 0x128], rdx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v18140;

    // 0x140a4548d: mov qword ptr [r13 + 0x150], rax
    *(uint64_t*)0x7fff001fef90 = v18175;

    // 0x140a454ac: mov qword ptr [r13 + 0x158], rax
    *(uint64_t*)0x7fff001fef98 = v18210;

    // 0x140a4553c: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v18331;

    // 0x140a45543: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v18346;

    // 0x140a45551: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v18375;

    // 0x140a455c8: mov qword ptr [r12 + 0x170], r14
    *(uint64_t*)0x7fff001fefb0 = v18545;

    // 0x140a4566c: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v18786;

    // 0x140a45692: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v18816;

    // 0x140a456bf: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v18857;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v19084;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint8_t*)0x7fff001ff120 = 0x0;
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x0;
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint128_t*)0x7fff001ff118 = 0x0;
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint8_t*)0x7fff001ff10f = 0x0;
    *(uint8_t*)0x7fff001ff10e = 0x0;
    *(uint8_t*)0x7fff001ff10d = 0x0;
    *(uint8_t*)0x7fff001ff10c = 0x0;
    *(uint8_t*)0x7fff001ff10b = 0x0;
    *(uint8_t*)0x7fff001ff10a = 0x0;
    *(uint8_t*)0x7fff001ff109 = 0x0;
    *(uint128_t*)0x7fff001ff108 = 0x0;
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x0;
    *(uint8_t*)0x7fff001ff104 = 0x0;
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x0;
    *(uint8_t*)0x7fff001ff101 = 0x0;
    *(uint8_t*)0x7fff001ff100 = 0x0;
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint128_t*)0x7fff001ff0f8 = 0x0;
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint8_t*)0x7fff001ff0f0 = 0x0;
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint128_t*)0x7fff001ff0e8 = 0x0;
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint8_t*)0x7fff001ff0e0 = 0x0;
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint128_t*)0x7fff001ff0d8 = 0x0;
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint8_t*)0x7fff001ff0d0 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t579;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0b7 = v18149;
    *(uint8_t*)0x7fff001ff0b6 = v18150;
    *(uint8_t*)0x7fff001ff0b5 = v18151;
    *(uint8_t*)0x7fff001ff0b4 = v18152;
    *(uint8_t*)0x7fff001ff0b3 = v18153;
    *(uint8_t*)0x7fff001ff0b2 = v18154;
    *(uint8_t*)0x7fff001ff0b1 = v18155;
    *(uint8_t*)0x7fff001ff0b0 = v18156;
    *(uint8_t*)0x7fff001ff0af = v2524;
    *(uint8_t*)0x7fff001ff0ae = v2525;
    *(uint8_t*)0x7fff001ff0ad = v2526;
    *(uint8_t*)0x7fff001ff0ac = v2527;
    *(uint8_t*)0x7fff001ff0ab = v2528;
    *(uint8_t*)0x7fff001ff0aa = v2529;
    *(uint8_t*)0x7fff001ff0a9 = v2530;
    *(uint128_t*)0x7fff001ff0a8 = v19320;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t580;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff097 = v17846;
    *(uint8_t*)0x7fff001ff096 = v17847;
    *(uint8_t*)0x7fff001ff095 = v17848;
    *(uint8_t*)0x7fff001ff094 = v17849;
    *(uint8_t*)0x7fff001ff093 = v17850;
    *(uint8_t*)0x7fff001ff092 = v17851;
    *(uint8_t*)0x7fff001ff091 = v17852;
    *(uint8_t*)0x7fff001ff090 = v17853;
    *(uint8_t*)0x7fff001ff08f = v2483;
    *(uint8_t*)0x7fff001ff08e = v2484;
    *(uint8_t*)0x7fff001ff08d = v2485;
    *(uint8_t*)0x7fff001ff08c = v2486;
    *(uint8_t*)0x7fff001ff08b = v2487;
    *(uint8_t*)0x7fff001ff08a = v2488;
    *(uint8_t*)0x7fff001ff089 = v2489;
    *(uint128_t*)0x7fff001ff088 = v19381;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t581;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff087 = v2472;
    *(uint8_t*)0x7fff001ff086 = v2473;
    *(uint8_t*)0x7fff001ff085 = v2474;
    *(uint8_t*)0x7fff001ff084 = v2475;
    *(uint8_t*)0x7fff001ff083 = v2476;
    *(uint8_t*)0x7fff001ff082 = v2477;
    *(uint8_t*)0x7fff001ff081 = v2478;
    *(uint8_t*)0x7fff001ff080 = v2479;
    *(uint8_t*)0x7fff001ff07f = v17835;
    *(uint8_t*)0x7fff001ff07e = v17836;
    *(uint8_t*)0x7fff001ff07d = v17837;
    *(uint8_t*)0x7fff001ff07c = v17838;
    *(uint8_t*)0x7fff001ff07b = v17839;
    *(uint8_t*)0x7fff001ff07a = v17840;
    *(uint8_t*)0x7fff001ff079 = v17841;
    *(uint128_t*)0x7fff001ff078 = v19412;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t582;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff077 = v17822;
    *(uint8_t*)0x7fff001ff076 = v17823;
    *(uint8_t*)0x7fff001ff075 = v17824;
    *(uint8_t*)0x7fff001ff074 = v17825;
    *(uint8_t*)0x7fff001ff073 = v17826;
    *(uint8_t*)0x7fff001ff072 = v17827;
    *(uint8_t*)0x7fff001ff071 = v17828;
    *(uint8_t*)0x7fff001ff070 = v17829;
    *(uint8_t*)0x7fff001ff06f = v2431;
    *(uint8_t*)0x7fff001ff06e = v2432;
    *(uint8_t*)0x7fff001ff06d = v2433;
    *(uint8_t*)0x7fff001ff06c = v2434;
    *(uint8_t*)0x7fff001ff06b = v2435;
    *(uint8_t*)0x7fff001ff06a = v2436;
    *(uint8_t*)0x7fff001ff069 = v2437;
    *(uint128_t*)0x7fff001ff068 = v19443;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint8_t*)0x7fff001ff060 = 0x0;
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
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
    *(uint8_t*)0x7fff001ff04c = 0x1;
    *(uint8_t*)0x7fff001ff04b = 0x40;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x3d;
    *(uint128_t*)0x7fff001ff048 = 0x140003dc3;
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
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x7f;
    *(uint8_t*)0x7fff001ff034 = 0xff;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x1f;
    *(uint8_t*)0x7fff001ff031 = 0xf0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001ff018 = 0x2;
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
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t583;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2143;
    *(uint8_t*)0x7fff001fefc6 = v2144;
    *(uint8_t*)0x7fff001fefc5 = v2145;
    *(uint8_t*)0x7fff001fefc4 = v2146;
    *(uint8_t*)0x7fff001fefc3 = v2147;
    *(uint8_t*)0x7fff001fefc2 = v2148;
    *(uint8_t*)0x7fff001fefc1 = v2149;
    *(uint8_t*)0x7fff001fefc0 = v2150;
    *(uint8_t*)0x7fff001fefbf = v17772;
    *(uint8_t*)0x7fff001fefbe = v17773;
    *(uint8_t*)0x7fff001fefbd = v17774;
    *(uint8_t*)0x7fff001fefbc = v17775;
    *(uint8_t*)0x7fff001fefbb = v17776;
    *(uint8_t*)0x7fff001fefba = v17777;
    *(uint8_t*)0x7fff001fefb9 = v17778;
    *(uint128_t*)0x7fff001fefb8 = v19774;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t584;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v17759;
    *(uint8_t*)0x7fff001fef96 = v17760;
    *(uint8_t*)0x7fff001fef95 = v17761;
    *(uint8_t*)0x7fff001fef94 = v17762;
    *(uint8_t*)0x7fff001fef93 = v17763;
    *(uint8_t*)0x7fff001fef92 = v17764;
    *(uint8_t*)0x7fff001fef91 = v17765;
    *(uint8_t*)0x7fff001fef8f = v17746;
    *(uint8_t*)0x7fff001fef8e = v17747;
    *(uint8_t*)0x7fff001fef8d = v17748;
    *(uint8_t*)0x7fff001fef8c = v17749;
    *(uint8_t*)0x7fff001fef8b = v17750;
    *(uint8_t*)0x7fff001fef8a = v17751;
    *(uint8_t*)0x7fff001fef89 = v17752;
    *(uint128_t*)0x7fff001fef88 = v19865;

    // 0x1429961a9: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fef8f = 0xcc;
    *(uint8_t*)0x7fff001fef8e = 0x1b;
    *(uint8_t*)0x7fff001fef8d = 0x92;
    *(uint8_t*)0x7fff001fef8c = 0xc2;
    *(uint8_t*)0x7fff001fef8b = 0x71;
    *(uint8_t*)0x7fff001fef8a = 0x8f;
    *(uint8_t*)0x7fff001fef89 = 0x60;
    *(uint64_t*)0x7fff001fef88 = v19920;

    // 0x1429961ba: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff12f = 0xfb;
    *(uint8_t*)0x7fff001ff12e = 0x2d;
    *(uint8_t*)0x7fff001ff12d = 0xfd;
    *(uint8_t*)0x7fff001ff12c = 0xaf;
    *(uint8_t*)0x7fff001ff12b = 0x8f;
    *(uint8_t*)0x7fff001ff12a = 0xb8;
    *(uint8_t*)0x7fff001ff129 = 0x52;
    *(uint64_t*)0x7fff001ff128 = v19941;

    // 0x1405bc614: push rbp
    *(uint8_t*)0x7fff001fef77 = t585;
    *(uint8_t*)0x7fff001fef76 = t586;
    *(uint8_t*)0x7fff001fef75 = t587;
    *(uint8_t*)0x7fff001fef74 = t588;
    *(uint8_t*)0x7fff001fef73 = t589;
    *(uint8_t*)0x7fff001fef72 = t590;
    *(uint8_t*)0x7fff001fef71 = t591;
    *(uint64_t*)0x7fff001fef70 = v19080;

    // 0x1405bc61f: mov qword ptr [rbp - 0x1c0], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xef;
    *(uint64_t*)0x7fff001fedb0 = v19897;

    // 0x1405bc636: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v20015;

    // 0x1405bc658: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v20039;

    // 0x1405bc67c: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feee7 = 0x93;
    *(uint8_t*)0x7fff001feee6 = 0x70;
    *(uint8_t*)0x7fff001feee5 = 0xe8;
    *(uint8_t*)0x7fff001feee4 = 0x53;
    *(uint8_t*)0x7fff001feee3 = 0xb9;
    *(uint8_t*)0x7fff001feee2 = 0x7c;
    *(uint8_t*)0x7fff001feee1 = 0xfb;
    *(uint64_t*)0x7fff001feee0 = v20083;

    // 0x1405bc697: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x1828e5d0a75341ae;

    // 0x1405bc69e: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = v20125;

    // 0x1405bc6a9: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x7f;
    *(uint8_t*)0x7fff001fef54 = 0xff;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x1f;
    *(uint8_t*)0x7fff001fef51 = 0xf0;
    *(uint64_t*)0x7fff001fef50 = v20013;

    // 0x1405bc6bc: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fef2f = 0x93;
    *(uint8_t*)0x7fff001fef2e = 0x70;
    *(uint8_t*)0x7fff001fef2d = 0xe8;
    *(uint8_t*)0x7fff001fef2c = 0x53;
    *(uint8_t*)0x7fff001fef2b = 0xb9;
    *(uint8_t*)0x7fff001fef2a = 0x7c;
    *(uint8_t*)0x7fff001fef29 = 0xfb;
    *(uint64_t*)0x7fff001fef28 = v20171;

    // 0x1405bc6d0: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001feeef = 0x6c;
    *(uint8_t*)0x7fff001feeee = 0x8f;
    *(uint8_t*)0x7fff001feeed = 0x97;
    *(uint8_t*)0x7fff001feeec = 0xab;
    *(uint8_t*)0x7fff001feeeb = 0x46;
    *(uint8_t*)0x7fff001feeea = 0xa2;
    *(uint8_t*)0x7fff001feee9 = 0xf2;
    *(uint64_t*)0x7fff001feee8 = v20200;

    // 0x1405bc6e8: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fee57 = 0xcc;
    *(uint8_t*)0x7fff001fee56 = 0x1b;
    *(uint8_t*)0x7fff001fee55 = 0x92;
    *(uint8_t*)0x7fff001fee54 = 0xc2;
    *(uint8_t*)0x7fff001fee53 = 0x71;
    *(uint8_t*)0x7fff001fee52 = 0x8f;
    *(uint8_t*)0x7fff001fee51 = 0x60;
    *(uint64_t*)0x7fff001fee50 = v20241;

    // 0x1405bc6f4: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001fede7 = t592;
    *(uint8_t*)0x7fff001fede6 = t593;
    *(uint8_t*)0x7fff001fede5 = t594;
    *(uint8_t*)0x7fff001fede4 = t595;
    *(uint8_t*)0x7fff001fede3 = t596;
    *(uint8_t*)0x7fff001fede2 = t597;
    *(uint8_t*)0x7fff001fede1 = t598;
    *(uint64_t*)0x7fff001fede0 = v20254;

    // 0x1405bc700: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fedcf = t599;
    *(uint8_t*)0x7fff001fedce = t600;
    *(uint8_t*)0x7fff001fedcd = t601;
    *(uint8_t*)0x7fff001fedcc = t602;
    *(uint8_t*)0x7fff001fedcb = t603;
    *(uint8_t*)0x7fff001fedca = t604;
    *(uint8_t*)0x7fff001fedc9 = t605;
    *(uint64_t*)0x7fff001fedc8 = v20267;

    // 0x1405bc70c: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v20280;

    // 0x1405bc71b: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v20293;

    // 0x1405bc72a: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x1;
    *(uint8_t*)0x7fff001fee33 = 0x40;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x3d;
    *(uint64_t*)0x7fff001fee30 = v20306;

    // 0x1405bc739: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fed8f = t606;
    *(uint8_t*)0x7fff001fed8e = t607;
    *(uint8_t*)0x7fff001fed8d = t608;
    *(uint8_t*)0x7fff001fed8c = t609;
    *(uint8_t*)0x7fff001fed8b = t610;
    *(uint8_t*)0x7fff001fed8a = t611;
    *(uint8_t*)0x7fff001fed89 = t612;
    *(uint64_t*)0x7fff001fed88 = v20319;

    // 0x1405bc748: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fedf7 = t613;
    *(uint8_t*)0x7fff001fedf6 = t614;
    *(uint8_t*)0x7fff001fedf5 = t615;
    *(uint8_t*)0x7fff001fedf4 = t616;
    *(uint8_t*)0x7fff001fedf3 = t617;
    *(uint8_t*)0x7fff001fedf2 = t618;
    *(uint8_t*)0x7fff001fedf1 = t619;
    *(uint64_t*)0x7fff001fedf0 = v20332;

    // 0x1405bc757: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fed7f = t620;
    *(uint8_t*)0x7fff001fed7e = t621;
    *(uint8_t*)0x7fff001fed7d = t622;
    *(uint8_t*)0x7fff001fed7c = t623;
    *(uint8_t*)0x7fff001fed7b = t624;
    *(uint8_t*)0x7fff001fed7a = t625;
    *(uint8_t*)0x7fff001fed79 = t626;
    *(uint64_t*)0x7fff001fed78 = v20345;

    // 0x1405bc766: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v20358;

    // 0x1405bc775: mov qword ptr [rbp - 0x208], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v20371;

    // 0x1405bc784: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v20384;

    // 0x1405bc793: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v20397;

    // 0x1405bc80f: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fef4f = 0xff;
    *(uint8_t*)0x7fff001fef4e = 0xff;
    *(uint8_t*)0x7fff001fef4d = 0xff;
    *(uint8_t*)0x7fff001fef4c = 0xff;
    *(uint8_t*)0x7fff001fef4b = 0xff;
    *(uint8_t*)0x7fff001fef4a = 0xff;
    *(uint8_t*)0x7fff001fef49 = 0xfe;
    *(uint64_t*)0x7fff001fef48 = v20071;

    // 0x1405bc823: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fee9f = 0x71;
    *(uint8_t*)0x7fff001fee9e = 0x72;
    *(uint8_t*)0x7fff001fee9d = 0xed;
    *(uint8_t*)0x7fff001fee9c = 0xb3;
    *(uint8_t*)0x7fff001fee9b = 0xc8;
    *(uint8_t*)0x7fff001fee9a = 0x7c;
    *(uint8_t*)0x7fff001fee99 = 0xfb;
    *(uint64_t*)0x7fff001fee98 = v20552;

    // 0x1405bc83c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bc843: setne byte ptr [rbp - 0x108]
    *(uint8_t*)0x7fff001fee68 = 0x0;

    // 0x1405bc857: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v20458;

    // 0x1405bc880: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fef27 = 0x39;
    *(uint8_t*)0x7fff001fef26 = 0x43;
    *(uint8_t*)0x7fff001fef25 = 0x78;
    *(uint8_t*)0x7fff001fef24 = 0xbd;
    *(uint8_t*)0x7fff001fef23 = 0x60;
    *(uint8_t*)0x7fff001fef22 = 0x12;
    *(uint8_t*)0x7fff001fef21 = 0x4e;
    *(uint64_t*)0x7fff001fef20 = v20578;

    // 0x1405bc890: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bc8c4: mov dword ptr [rbp - 0x12c], ebx
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x1;
    *(uint32_t*)0x7fff001fee44 = 0x1;

    // 0x1405bc8e0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bc8e7: mov dword ptr [rbp - 0x128], esi
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint32_t*)0x7fff001fee48 = 0x1;

    // 0x1405bc8ed: setne byte ptr [rbp - 0xf0]
    *(uint8_t*)0x7fff001fee80 = 0x0;

    // 0x1405bc900: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fee97 = 0x71;
    *(uint8_t*)0x7fff001fee96 = 0x72;
    *(uint8_t*)0x7fff001fee95 = 0xed;
    *(uint8_t*)0x7fff001fee94 = 0xb3;
    *(uint8_t*)0x7fff001fee93 = 0xc8;
    *(uint8_t*)0x7fff001fee92 = 0x7c;
    *(uint8_t*)0x7fff001fee91 = 0xfb;
    *(uint64_t*)0x7fff001fee90 = v20820;

    // 0x1405bc91e: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001feeff = 0x8e;
    *(uint8_t*)0x7fff001feefe = 0x8d;
    *(uint8_t*)0x7fff001feefd = 0x92;
    *(uint8_t*)0x7fff001feefc = 0x4b;
    *(uint8_t*)0x7fff001feefb = 0x37;
    *(uint8_t*)0x7fff001feefa = 0xa2;
    *(uint8_t*)0x7fff001feef9 = 0xf2;
    *(uint64_t*)0x7fff001feef8 = v20853;

    // 0x1405bc926: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint64_t*)0x7fff001feed8 = v20876;

    // 0x1405bc953: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v20935;

    // 0x1405bc967: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001feef7 = 0xfb;
    *(uint8_t*)0x7fff001feef6 = 0x2d;
    *(uint8_t*)0x7fff001feef5 = 0xfd;
    *(uint8_t*)0x7fff001feef4 = 0xaf;
    *(uint8_t*)0x7fff001feef3 = 0x8f;
    *(uint8_t*)0x7fff001feef2 = 0xb8;
    *(uint8_t*)0x7fff001feef1 = 0x52;
    *(uint64_t*)0x7fff001feef0 = v20028;

    // 0x1405bc981: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001feea7 = 0x94;
    *(uint8_t*)0x7fff001feea6 = 0x88;
    *(uint8_t*)0x7fff001feea5 = 0xed;
    *(uint8_t*)0x7fff001feea4 = 0x33;
    *(uint8_t*)0x7fff001feea3 = 0xb6;
    *(uint8_t*)0x7fff001feea2 = 0x85;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v20982;

    // 0x1405bc98e: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fee8f = 0xff;
    *(uint8_t*)0x7fff001fee8e = 0xff;
    *(uint8_t*)0x7fff001fee8d = 0xff;
    *(uint8_t*)0x7fff001fee8c = 0xff;
    *(uint8_t*)0x7fff001fee8b = 0xff;
    *(uint8_t*)0x7fff001fee8a = 0xff;
    *(uint8_t*)0x7fff001fee89 = 0xfe;
    *(uint64_t*)0x7fff001fee88 = v20161;

    // 0x1405bc99e: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fef17 = 0x94;
    *(uint8_t*)0x7fff001fef16 = 0x88;
    *(uint8_t*)0x7fff001fef15 = 0xed;
    *(uint8_t*)0x7fff001fef14 = 0x33;
    *(uint8_t*)0x7fff001fef13 = 0xb6;
    *(uint8_t*)0x7fff001fef12 = 0x85;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint64_t*)0x7fff001fef10 = v21024;

    // 0x1405bc9b2: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fee77 = 0x6b;
    *(uint8_t*)0x7fff001fee76 = 0x77;
    *(uint8_t*)0x7fff001fee75 = 0x92;
    *(uint8_t*)0x7fff001fee74 = 0xcb;
    *(uint8_t*)0x7fff001fee73 = 0x49;
    *(uint8_t*)0x7fff001fee72 = 0x9a;
    *(uint8_t*)0x7fff001fee71 = 0xed;
    *(uint64_t*)0x7fff001fee70 = v21055;

    // 0x1405bc9bf: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v20905;

    // 0x1405bca14: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bca85: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fed9f = 0x74;
    *(uint8_t*)0x7fff001fed9e = 0xdd;
    *(uint8_t*)0x7fff001fed9d = 0xd;
    *(uint8_t*)0x7fff001fed9c = 0x64;
    *(uint8_t*)0x7fff001fed9b = 0xff;
    *(uint8_t*)0x7fff001fed9a = 0x14;
    *(uint8_t*)0x7fff001fed99 = 0x59;
    *(uint64_t*)0x7fff001fed98 = v21279;

    // 0x1405bca99: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = v21172;

    // 0x1405bcaf4: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x30;
    *(uint8_t*)0x7fff001fed96 = 0x8b;
    *(uint8_t*)0x7fff001fed95 = 0x8c;
    *(uint8_t*)0x7fff001fed94 = 0xde;
    *(uint8_t*)0x7fff001fed93 = 0xf1;
    *(uint8_t*)0x7fff001fed92 = 0x21;
    *(uint8_t*)0x7fff001fed91 = 0x88;
    *(uint64_t*)0x7fff001fed90 = v21410;

    // 0x1405bcb12: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001feda7 = 0x9f;
    *(uint8_t*)0x7fff001feda6 = 0xf7;
    *(uint8_t*)0x7fff001feda5 = 0xb;
    *(uint8_t*)0x7fff001feda4 = 0x29;
    *(uint8_t*)0x7fff001feda3 = 0x7e;
    *(uint8_t*)0x7fff001feda2 = 0x16;
    *(uint8_t*)0x7fff001feda1 = 0x8d;
    *(uint64_t*)0x7fff001feda0 = v21448;

    // 0x1405bcb20: mov dword ptr [rbp - 0x124], ebx
    *(uint8_t*)0x7fff001fee4f = 0x3f;
    *(uint8_t*)0x7fff001fee4e = 0xff;
    *(uint8_t*)0x7fff001fee4d = 0xff;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint32_t*)0x7fff001fee4c = 0x3fffffff;

    // 0x1405bcb38: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint64_t*)0x7fff001fef00 = v21510;

    // 0x1405bcb42: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v21525;

    // 0x1405bcb67: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001feeaf = 0xab;
    *(uint8_t*)0x7fff001feeae = 0x2d;
    *(uint8_t*)0x7fff001feead = 0x3c;
    *(uint8_t*)0x7fff001feeac = 0x13;
    *(uint8_t*)0x7fff001feeab = 0x8a;
    *(uint8_t*)0x7fff001feeaa = 0xa3;
    *(uint8_t*)0x7fff001feea9 = 0x47;
    *(uint64_t*)0x7fff001feea8 = v21593;

    // 0x1405bcb9e: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v21640;

    // 0x1405bcbbe: mov qword ptr [rbp - 0x1b8], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v21655;

    // 0x1405bcbe6: cmp di, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bcbef: cmp ax, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bcbf7: mov qword ptr [rbp - 0x1b0], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v21737;

    // 0x1405bcc2c: cmp r12w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bcc37: test r8d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bcc48: cmp r15w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bcc54: test ebx, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bccfe: cmp bx, cx
    *(bytes<0>*)<sym> = 0x3027;

    // 0x1405bcd3b: mov dword ptr [rbp - 0xb0], eax
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x4c;
    *(uint8_t*)0x7fff001feec0 = 0x36;
    *(uint32_t*)0x7fff001feec0 = 0x4c36;

    // 0x1405bcd4e: mov dword ptr [rbp - 0x68], edx
    *(uint32_t*)0x7fff001fef08 = 0x6055027;

    // 0x1405bcd5f: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x50;
    *(uint64_t*)0x7fff001fef18 = v22301;

    // 0x1405bcd76: cmp bx, r8w
    *(bytes<0>*)<sym> = 0x2000;

    // 0x1405bcd7d: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v22368;

    // 0x1405bcd86: cmp r10w, r8w
    *(bytes<0>*)<sym> = 0x4000;

    // 0x1405bcd9c: cmp cx, r15w
    *(bytes<0>*)<sym> = 0x1813;

    // 0x1405bcdac: cmp ax, r12w
    *(bytes<0>*)<sym> = 0x4c36;

    // 0x1405bce17: and dword ptr [rbp - 0x10], r9d
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x6f;
    *(uint32_t*)0x7fff001fef60 = 0x6f87;

    // 0x1405bce21: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x6f;
    *(uint64_t*)0x7fff001fef08 = v22647;

    // 0x1405bce2e: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v22674;

    // 0x1405bce41: cmp word ptr [rbp - 0x58], r14w
    *(bytes<0>*)<sym> = 0x4060;

    // 0x1405bce49: mov dword ptr [rbp - 0xa8], edx
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint32_t*)0x7fff001feec8 = 0x1;

    // 0x1405bce8b: cmp dx, cx
    *(bytes<0>*)<sym> = 0x33f6;

    // 0x1405bce9c: test r12d, 0x7fff
    *(bytes<0>*)<sym> = 0x4c0a;

    // 0x1405bcead: mov dword ptr [rbp - 0x3c], r10d
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x3f;
    *(uint32_t*)0x7fff001fef34 = 0x3f;

    // 0x1405bceb1: cmp r10w, cx
    *(bytes<0>*)<sym> = 0xe7ff;

    // 0x1405bceb8: test eax, 0x7fff
    *(bytes<0>*)<sym> = 0x67ff;

    // 0x1405bcf22: cmp ax, r14w
    *(bytes<0>*)<sym> = 0x5fc0;

    // 0x1405bcf53: cmp r9w, dx
    *(bytes<0>*)<sym> = 0x3c00;

    // 0x1405bcfc2: test bx, bx
    *(bytes<0>*)<sym> = 0x1;

    // 0x1405bcfd5: cmp word ptr [rbp - 0x3c], cx
    *(bytes<0>*)<sym> = 0xffff;

    // 0x1405bcfe2: test si, si
    *(bytes<0>*)<sym> = 0x1;

    // 0x1405bcfec: cmp dx, cx
    *(bytes<0>*)<sym> = 0xffff;

    // 0x1405bd011: cmp r11w, dx
    *(bytes<0>*)<sym> = 0x3e1c;

    // 0x1405bd018: cmp r11w, r10w
    *(bytes<0>*)<sym> = 0x38;

    // 0x1405bd07e: cmp di, si
    *(bytes<0>*)<sym> = 0xce25;

    // 0x1405bd0a6: cmp si, r8w
    *(bytes<0>*)<sym> = 0xf6d7;

    // 0x1405bd0f4: cmp si, cx
    *(bytes<0>*)<sym> = 0x718;

    // 0x1405bd12d: cmp rcx, rdi
    *(bytes<0>*)<sym> = v23821;
```
