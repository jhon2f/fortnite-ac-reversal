# Devirtualized pseudocode — chain driver_1403d408c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d408c` |
| seed | `0xda07133670d85a1` |
| insns_emulated | `3592` |
| expected_insns | `1129` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2588a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1098 |
| raw mem_writes | 5938 |
| stmts after lifting | 2392 |
| constant-only writes before fold | 1404 |
| constant-only writes after fold  | 1404 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 729 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.75 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2588c
```

## CSE common sub-expressions

```
    t1 = (v5024 ^ v5022)
    t2 = (v5026 * v5022)
    t3 = (v5037 >> 0x3c)
    t4 = (v5046 >> 0x20)
    t5 = (v5048 >> (zext<64>(extract<7:0>(v5039)) & 0x3f))
    t6 = (v5055 ^ v5033)
    t7 = (v5082 * v5022)
    t8 = (v5095 ^ v5093)
    t9 = (v5097 * v5093)
   t10 = (v5108 >> 0x3c)
   t11 = (v5117 >> 0x20)
   t12 = (v5119 >> (zext<64>(extract<7:0>(v5110)) & 0x3f))
   t13 = (v5126 ^ v5104)
   t14 = (v5133 * v5093)
   t15 = (v5140 ^ v5089)
   t16 = (v5153 ^ v5151)
   t17 = (v5157 * v5151)
   t18 = (v5168 >> 0x3c)
   t19 = (v5177 >> 0x20)
   t20 = (v5179 >> (zext<64>(extract<7:0>(v5170)) & 0x3f))
   t21 = (v5193 ^ v5144)
   t22 = (v5186 ^ v5164)
   t23 = (v5202 * v5151)
   t24 = (v5209 ^ v5089)
   t25 = (v5220 ^ v5213)
   t26 = (v5222 | v5195)
   t27 = concat(0x62573e, ((v5291 == 1) ? 0x1 : 0x0))
   t28 = (v5297 ^ v5295)
   t29 = (v5310 * v5295)
   t30 = (v5321 >> 0x3c)
   t31 = (v5330 >> 0x20)
   t32 = (v5332 >> (zext<64>(extract<7:0>(v5323)) & 0x3f))
   t33 = (v5339 ^ v5317)
   t34 = (v5346 * v5295)
   t35 = (v5353 ^ v5089)
   t36 = concat(0x0, ((v5381 == 1) ? 0x1 : 0x0))
   t37 = (v5411 ^ v5409)
   t38 = (v5413 * v5409)
   t39 = (v5424 >> 0x3c)
   t40 = (v5433 >> 0x20)
   t41 = (v5435 >> (zext<64>(extract<7:0>(v5426)) & 0x3f))
   t42 = (v5442 ^ v5420)
   t43 = (v5449 * v5409)
   t44 = (v5456 ^ v5089)
   t45 = (v5496 + v5488)
   t46 = (v5514 ^ v5510)
   t47 = (v5516 * v5510)
   t48 = (v5527 >> 0x3c)
   t49 = (v5536 >> 0x20)
   t50 = (v5538 >> (zext<64>(extract<7:0>(v5529)) & 0x3f))
   t51 = (v5545 ^ v5523)
   t52 = (v5560 * v5510)
   t53 = (v5573 ^ v5571)
   t54 = (v5575 * v5571)
   t55 = (v5586 >> 0x3c)
   t56 = (v5595 >> 0x20)
   t57 = (v5597 >> (zext<64>(extract<7:0>(v5588)) & 0x3f))
   t58 = (v5604 ^ v5582)
   t59 = (v5611 * v5571)
   t60 = (v5618 ^ v5567)
   t61 = (v5629 ^ v5622)
   t62 = (v5640 ^ v5638)
   t63 = (v5642 * v5638)
   t64 = (v5653 >> 0x3c)
   t65 = (v5662 >> 0x20)
   t66 = (v5664 >> (zext<64>(extract<7:0>(v5655)) & 0x3f))
   t67 = (v5671 ^ v5649)
   t68 = (v5678 * v5638)
   t69 = (v5685 ^ v5567)
   t70 = (v5698 ^ v5696)
   t71 = (v5711 * v5696)
   t72 = (v5722 >> 0x3c)
   t73 = (v5731 >> 0x20)
   t74 = (v5733 >> (zext<64>(extract<7:0>(v5724)) & 0x3f))
   t75 = (v5747 ^ v5689)
   t76 = (v5749 | v5631)
   t77 = (v5740 ^ v5718)
   t78 = (v5763 * v5696)
   t79 = (v5770 ^ v5567)
   t80 = (v5781 ^ v5774)
   t81 = (v5783 | v5756)
   t82 = concat(0x0, ((v5842 == 1) ? 0x1 : 0x0))
   t83 = (v5850 ^ v5848)
   t84 = (v5852 * v5848)
   t85 = (v5863 >> 0x3c)
   t86 = (v5872 >> 0x20)
   t87 = (v5874 >> (zext<64>(extract<7:0>(v5865)) & 0x3f))
   t88 = (v5881 ^ v5859)
   t89 = (v5908 * v5848)
   t90 = (v5915 ^ v5567)
   t91 = (v5997 + v5947)
   t92 = (v7136 - v7138)
   t93 = (v7154 - v7138)
   t94 = zext<?>(v7347)
   t95 = zext<?>(v7355)
   t96 = zext<?>(v7368)
   t97 = zext<?>(v7373)
   t98 = zext<?>(v7381)
   t99 = (v7407 >> 0x1d)
  t100 = zext<?>(v7416)
  t101 = zext<?>(v7419)
  t102 = zext<?>(v7427)
  t103 = zext<?>(v7430)
  t104 = concat(0x0, (((~(v7464) & ~(v7468)) == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v7499)
  t106 = zext<?>(v7515)
  t107 = zext<?>(v7524)
  t108 = (v7516 << 0x1d)
  t109 = (v7345 >> 0x3a)
  t110 = concat(0x0, extract<7:0>(v7553))
  t111 = concat(extract<63:8>(v7420), 0x0)
  t112 = concat(extract<63:8>(v7500), (((~(v7612) & ~(v7616)) == 1) ? 0x1 : 0x0))
  t113 = zext<?>(v7672)
  t114 = zext<?>(v7681)
  t115 = concat(extract<63:8>(v7657), ((v7695 == 1) ? 0x1 : 0x0))
  t116 = concat(0x0, ((((~(v7464) & ~(v7468)) == 1) ? 0x1 : 0x0) & ((v7695 == 1) ? 0x1 : 0x0)))
  t117 = concat(0x0, (((((~(v7464) & ~(v7468)) == 1) ? 0x1 : 0x0) & ((v7695 == 1) ? 0x1 : 0x0)) | (((~(v7612) & ~(v7616)) == 1) ? 0x1 : 0x0)))
  t118 = concat(0x0, ((((((~(v7464) & ~(v7468)) == 1) ? 0x1 : 0x0) & ((v7695 == 1) ? 0x1 : 0x0)) | (((~(v7612) & ~(v7616)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7553)))
  t119 = concat(0x0, (extract<7:0>(v7553) - ((((((~(v7464) & ~(v7468)) == 1) ? 0x1 : 0x0) & ((v7695 == 1) ? 0x1 : 0x0)) | (((~(v7612) & ~(v7616)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7553))))
  t120 = (v7539 & v7745)
  t121 = zext<?>(v7755)
  t122 = (v7756 << 0x3a)
  t123 = (v7747 | v7758)
  t124 = (v7852 - v7765)
  t125 = (v8093 & v8095)
  t126 = (v8097 + v8097)
  t127 = (v8112 + v8095)
  t128 = (v8114 - v8104)
  t129 = (v8177 & v8175)
  t130 = (v8122 & v8175)
  t131 = (v8193 >> 0x22)
  t132 = (v8095 >> 0x21)
  t133 = zext<?>(v8209)
  t134 = zext<?>(v8225)
  t135 = (v8124 & v8175)
  t136 = zext<?>(v8249)
  t137 = zext<?>(v8269)
  t138 = (v8270 << 0x22)
  t139 = (v8278 | v8234)
  t140 = (v8365 - v8363)
  t141 = (v8375 + v8367)
  t142 = (v8363 + v4369)
  t143 = (v8401 + v8399)
  t144 = (v8798 * v8796)
  t145 = (v8804 >> 0x20)
  t146 = (v8813 >> 0x3c)
  t147 = (v8806 >> (zext<64>(extract<7:0>(v8815)) & 0x3f))
  t148 = (v8822 ^ v8800)
  t149 = (v8831 * v8796)
  t150 = (v8838 ^ v8792)
  t151 = (v8863 * v8842)
  t152 = -(v8865)
  t153 = (v8881 * v8842)
  t154 = (v8887 ^ v8792)
  t155 = (v8889 ^ v8883)
  t156 = (v8903 * v8842)
  t157 = (v8909 - v8905)
  t158 = extract<63:56>(v2048)
  t159 = extract<55:48>(v2048)
  t160 = extract<47:40>(v2048)
  t161 = extract<39:32>(v2048)
  t162 = extract<31:24>(v2048)
  t163 = extract<23:16>(v2048)
  t164 = extract<15:8>(v2048)
  t165 = extract<63:56>(v2050)
  t166 = extract<55:48>(v2050)
  t167 = extract<47:40>(v2050)
  t168 = extract<39:32>(v2050)
  t169 = extract<31:24>(v2050)
  t170 = extract<23:16>(v2050)
  t171 = extract<15:8>(v2050)
  t172 = extract<63:56>(v2054)
  t173 = extract<55:48>(v2054)
  t174 = extract<47:40>(v2054)
  t175 = extract<39:32>(v2054)
  t176 = extract<31:24>(v2054)
  t177 = extract<23:16>(v2054)
  t178 = extract<15:8>(v2054)
  t179 = extract<63:56>(v2058)
  t180 = extract<55:48>(v2058)
  t181 = extract<47:40>(v2058)
  t182 = extract<39:32>(v2058)
  t183 = extract<31:24>(v2058)
  t184 = extract<23:16>(v2058)
  t185 = extract<15:8>(v2058)
  t186 = extract<63:56>(v2056)
  t187 = extract<55:48>(v2056)
  t188 = extract<47:40>(v2056)
  t189 = extract<39:32>(v2056)
  t190 = extract<31:24>(v2056)
  t191 = extract<23:16>(v2056)
  t192 = extract<15:8>(v2056)
  t193 = extract<63:56>(v2051)
  t194 = extract<55:48>(v2051)
  t195 = extract<47:40>(v2051)
  t196 = extract<39:32>(v2051)
  t197 = extract<31:24>(v2051)
  t198 = extract<23:16>(v2051)
  t199 = extract<15:8>(v2051)
  t200 = extract<63:56>(v2053)
  t201 = extract<55:48>(v2053)
  t202 = extract<47:40>(v2053)
  t203 = extract<39:32>(v2053)
  t204 = extract<31:24>(v2053)
  t205 = extract<23:16>(v2053)
  t206 = extract<15:8>(v2053)
  t207 = extract<63:56>(v2055)
  t208 = extract<55:48>(v2055)
  t209 = extract<47:40>(v2055)
  t210 = extract<39:32>(v2055)
  t211 = extract<31:24>(v2055)
  t212 = extract<23:16>(v2055)
  t213 = extract<15:8>(v2055)
  t214 = extract<63:56>(v2057)
  t215 = extract<55:48>(v2057)
  t216 = extract<47:40>(v2057)
  t217 = extract<39:32>(v2057)
  t218 = extract<31:24>(v2057)
  t219 = extract<23:16>(v2057)
  t220 = extract<15:8>(v2057)
  t221 = extract<63:56>(v2403)
  t222 = extract<55:48>(v2403)
  t223 = extract<47:40>(v2403)
  t224 = extract<39:32>(v2403)
  t225 = extract<31:24>(v2403)
  t226 = extract<23:16>(v2403)
  t227 = extract<15:8>(v2403)
  t228 = extract<63:56>(v2059)
  t229 = extract<55:48>(v2059)
  t230 = extract<47:40>(v2059)
  t231 = extract<39:32>(v2059)
  t232 = extract<31:24>(v2059)
  t233 = extract<23:16>(v2059)
  t234 = extract<15:8>(v2059)
  t235 = extract<63:56>(v2049)
  t236 = extract<55:48>(v2049)
  t237 = extract<47:40>(v2049)
  t238 = extract<39:32>(v2049)
  t239 = extract<31:24>(v2049)
  t240 = extract<23:16>(v2049)
  t241 = extract<15:8>(v2049)
  t242 = extract<63:56>(v4382)
  t243 = extract<55:48>(v4382)
  t244 = extract<47:40>(v4382)
  t245 = extract<39:32>(v4382)
  t246 = extract<31:24>(v4382)
  t247 = extract<23:16>(v4382)
  t248 = extract<15:8>(v4382)
  t249 = extract<63:56>(v4395)
  t250 = extract<55:48>(v4395)
  t251 = extract<47:40>(v4395)
  t252 = extract<39:32>(v4395)
  t253 = extract<31:24>(v4395)
  t254 = extract<23:16>(v4395)
  t255 = extract<15:8>(v4395)
  t256 = extract<63:56>(v4423)
  t257 = extract<55:48>(v4423)
  t258 = extract<47:40>(v4423)
  t259 = extract<39:32>(v4423)
  t260 = extract<31:24>(v4423)
  t261 = extract<23:16>(v4423)
  t262 = extract<15:8>(v4423)
  t263 = extract<63:56>(v4436)
  t264 = extract<55:48>(v4436)
  t265 = extract<47:40>(v4436)
  t266 = extract<39:32>(v4436)
  t267 = extract<31:24>(v4436)
  t268 = extract<23:16>(v4436)
  t269 = extract<15:8>(v4436)
  t270 = extract<63:56>(v4449)
  t271 = extract<55:48>(v4449)
  t272 = extract<47:40>(v4449)
  t273 = extract<39:32>(v4449)
  t274 = extract<31:24>(v4449)
  t275 = extract<23:16>(v4449)
  t276 = extract<15:8>(v4449)
  t277 = extract<63:56>(v4462)
  t278 = extract<55:48>(v4462)
  t279 = extract<47:40>(v4462)
  t280 = extract<39:32>(v4462)
  t281 = extract<31:24>(v4462)
  t282 = extract<23:16>(v4462)
  t283 = extract<15:8>(v4462)
  t284 = extract<63:56>(v4475)
  t285 = extract<55:48>(v4475)
  t286 = extract<47:40>(v4475)
  t287 = extract<39:32>(v4475)
  t288 = extract<31:24>(v4475)
  t289 = extract<23:16>(v4475)
  t290 = extract<15:8>(v4475)
  t291 = extract<63:56>(v4488)
  t292 = extract<55:48>(v4488)
  t293 = extract<47:40>(v4488)
  t294 = extract<39:32>(v4488)
  t295 = extract<31:24>(v4488)
  t296 = extract<23:16>(v4488)
  t297 = extract<15:8>(v4488)
  t298 = extract<63:56>(v4503)
  t299 = extract<55:48>(v4503)
  t300 = extract<47:40>(v4503)
  t301 = extract<39:32>(v4503)
  t302 = extract<31:24>(v4503)
  t303 = extract<23:16>(v4503)
  t304 = extract<15:8>(v4503)
  t305 = extract<63:56>(v5155)
  t306 = extract<55:48>(v5155)
  t307 = extract<47:40>(v5155)
  t308 = extract<39:32>(v5155)
  t309 = extract<31:24>(v5155)
  t310 = extract<23:16>(v5155)
  t311 = extract<15:8>(v5155)
  t312 = (v5366 - v5373)
  t313 = extract<63:56>(v5460)
  t314 = extract<55:48>(v5460)
  t315 = extract<47:40>(v5460)
  t316 = extract<39:32>(v5460)
  t317 = extract<31:24>(v5460)
  t318 = extract<23:16>(v5460)
  t319 = extract<15:8>(v5460)
  t320 = extract<63:56>(v4421)
  t321 = extract<55:48>(v4421)
  t322 = extract<47:40>(v4421)
  t323 = extract<39:32>(v4421)
  t324 = extract<31:24>(v4421)
  t325 = extract<23:16>(v4421)
  t326 = extract<15:8>(v4421)
  t327 = extract<63:56>(v5919)
  t328 = extract<55:48>(v5919)
  t329 = extract<47:40>(v5919)
  t330 = extract<39:32>(v5919)
  t331 = extract<31:24>(v5919)
  t332 = extract<23:16>(v5919)
  t333 = extract<15:8>(v5919)
  t334 = extract<63:56>(v7322)
  t335 = extract<55:48>(v7322)
  t336 = extract<47:40>(v7322)
  t337 = extract<39:32>(v7322)
  t338 = extract<31:24>(v7322)
  t339 = extract<23:16>(v7322)
  t340 = extract<15:8>(v7322)
  t341 = extract<31:0>(v7345)
  t342 = (v7368 & 0x1fffffff)
  t343 = (v7355 & 0x1fffffff)
  t344 = extract<31:0>(v7409)
  t345 = (v7416 & 0x1fffffff)
  t346 = -(v7381)
  t347 = (v7427 & 0x1fffffff)
  t348 = -(extract<31:0>(v7470))
  t349 = (0x1fffffff & v7515)
  t350 = (v7524 - v7499)
  t351 = extract<63:56>(v7255)
  t352 = extract<55:48>(v7255)
  t353 = extract<47:40>(v7255)
  t354 = extract<39:32>(v7255)
  t355 = extract<31:24>(v7255)
  t356 = extract<23:16>(v7255)
  t357 = extract<15:8>(v7255)
  t358 = extract<63:56>(v7657)
  t359 = extract<55:48>(v7657)
  t360 = extract<47:40>(v7657)
  t361 = extract<39:32>(v7657)
  t362 = extract<31:24>(v7657)
  t363 = extract<23:16>(v7657)
  t364 = extract<15:8>(v7657)
  t365 = (v7430 + extract<31:0>(v7470))
  t366 = -(v7672)
  t367 = (v7681 & 0x1fffffff)
  t368 = (extract<7:0>(v7553) - ((((((~(v7464) & ~(v7468)) == 1) ? 0x1 : 0x0) & ((v7695 == 1) ? 0x1 : 0x0)) | (((~(v7612) & ~(v7616)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7553)))
  t369 = zext<?>(v7754)
  t370 = extract<63:56>(v7866)
  t371 = extract<55:48>(v7866)
  t372 = extract<47:40>(v7866)
  t373 = extract<39:32>(v7866)
  t374 = extract<31:24>(v7866)
  t375 = extract<23:16>(v7866)
  t376 = extract<15:8>(v7866)
  t377 = (extract<31:0>(v8202) & 0x327f9e8b)
  t378 = (v8186 - v8179)
  t379 = (extract<31:0>(v8195) + zext<?>(v8219))
  t380 = (v8186 - v8234)
  t381 = (v8225 - (v8209 + zext<?>(v8243)))
  t382 = (v8249 + 0x193fcf45)
  t383 = extract<63:56>(v8411)
  t384 = extract<55:48>(v8411)
  t385 = extract<47:40>(v8411)
  t386 = extract<39:32>(v8411)
  t387 = extract<31:24>(v8411)
  t388 = extract<23:16>(v8411)
  t389 = extract<15:8>(v8411)
  t390 = extract<63:56>(v8670)
  t391 = extract<55:48>(v8670)
  t392 = extract<47:40>(v8670)
  t393 = extract<39:32>(v8670)
  t394 = extract<31:24>(v8670)
  t395 = extract<23:16>(v8670)
  t396 = extract<15:8>(v8670)
  t397 = extract<63:56>(v8678)
  t398 = extract<55:48>(v8678)
  t399 = extract<47:40>(v8678)
  t400 = extract<39:32>(v8678)
  t401 = extract<31:24>(v8678)
  t402 = extract<23:16>(v8678)
  t403 = extract<15:8>(v8678)
  t404 = extract<7:0>(v8856)
  t405 = (0x2 * extract<7:0>(v8856))
  t406 = (0x3 * extract<7:0>(v8856))
  t407 = (0x4 * extract<7:0>(v8856))
  t408 = (0x5 * extract<7:0>(v8856))
  t409 = (0x6 * extract<7:0>(v8856))
  t410 = (0x7 * extract<7:0>(v8856))
  t411 = (0x8 * extract<7:0>(v8856))
  t412 = (0x9 * extract<7:0>(v8856))
  t413 = (0xa * extract<7:0>(v8856))
  t414 = (0xb * extract<7:0>(v8856))
  t415 = (0xc * extract<7:0>(v8856))
  t416 = (0xd * extract<7:0>(v8856))
  t417 = (0xe * extract<7:0>(v8856))
  t418 = (0xf * extract<7:0>(v8856))
  t419 = (0x10 * extract<7:0>(v8856))
  t420 = (0x11 * extract<7:0>(v8856))
  t421 = (0x12 * extract<7:0>(v8856))
  t422 = (0x13 * extract<7:0>(v8856))
  t423 = (0x14 * extract<7:0>(v8856))
  t424 = (0x15 * extract<7:0>(v8856))
  t425 = (0x16 * extract<7:0>(v8856))
  t426 = (0x17 * extract<7:0>(v8856))
  t427 = (0x18 * extract<7:0>(v8856))
  t428 = (0x19 * extract<7:0>(v8856))
  t429 = (0x1a * extract<7:0>(v8856))
  t430 = (0x1b * extract<7:0>(v8856))
  t431 = (0x1c * extract<7:0>(v8856))
  t432 = (0x1d * extract<7:0>(v8856))
  t433 = (0x1e * extract<7:0>(v8856))
  t434 = (0x1f * extract<7:0>(v8856))
  t435 = (0x20 * extract<7:0>(v8856))
  t436 = (0x21 * extract<7:0>(v8856))
  t437 = (0x22 * extract<7:0>(v8856))
  t438 = (0x23 * extract<7:0>(v8856))
  t439 = (0x24 * extract<7:0>(v8856))
  t440 = (0x25 * extract<7:0>(v8856))
  t441 = (0x26 * extract<7:0>(v8856))
  t442 = (0x27 * extract<7:0>(v8856))
  t443 = (0x28 * extract<7:0>(v8856))
  t444 = (0x29 * extract<7:0>(v8856))
  t445 = (0x2a * extract<7:0>(v8856))
  t446 = (0x2b * extract<7:0>(v8856))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1410ab8d1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140fb3124: mov rbp, rsp
    rbp = v2770;

    // 0x140fb312e: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x140fb313b: mov r10, r13
    r10 = v2792;

    // 0x140fb314f: mov r8, rdi
    r8 = v2809;

    // 0x140fb3156: add r8, rdx
    r8 = v2805;

    // 0x140fb3163: mov r11, r13
    r11 = v2792;

    // 0x140fb3174: mov rcx, rsi
    rcx = v2848;

    // 0x140fb317b: add rcx, r8
    rcx = v2822;

    // 0x140fb31d4: mov r11, r13
    r11 = v2792;

    // 0x140fb31e8: mov r10, rax
    r10 = v2876;

    // 0x140fb322c: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x140fb3260: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x140fb32e4: mov rdi, r9
    rdi = v3142;

    // 0x140fb32ea: mov rcx, rdx
    rcx = v3385;

    // 0x140fb32fd: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x140fb3309: add r9, rax
    r9 = v3398;

    // 0x140fb331d: mov rbx, rdx
    rbx = v3385;

    // 0x140fb3323: mov rax, rdx
    rax = v3462;

    // 0x140fb333d: add r9, rcx
    r9 = v3494;

    // 0x140fb3351: mov rcx, rdi
    rcx = v3396;

    // 0x140fb3354: mov r9, rdi
    r9 = v3396;

    // 0x140fb33c2: sub rdx, rax
    rdx = v3675;

    // 0x140fb33d5: add r10, rax
    r10 = v3701;

    // 0x140fb33dc: add r10, rcx
    r10 = v3709;

    // 0x140fb3415: add rdx, rax
    rdx = v3742;

    // 0x140fb3428: mov rsi, rdx
    rsi = v3791;

    // 0x140fb3452: mov rdi, rdx
    rdi = v3860;

    // 0x140fb3469: sub rax, rcx
    rax = v3884;

    // 0x140fb347c: add rsi, rcx
    rsi = v3910;

    // 0x140fb3483: add rsi, rdx
    rsi = v3918;

    // 0x140fb34bf: add rsi, rax
    rsi = v3951;

    // 0x140fb34e4: mov r10, r13
    r10 = v2792;

    // 0x140fb34ea: mov rax, r13
    rax = v2792;

    // 0x140fb34ff: mov rdx, r14
    rdx = v4073;

    // 0x140fb350d: add rdx, r8
    rdx = v4086;

    // 0x140fb3517: mov rdi, rcx
    rdi = v4098;

    // 0x140fb351e: add rdi, rdx
    rdi = v4090;

    // 0x140fb352b: mov rbx, rdi
    rbx = v4111;

    // 0x140fb3531: add rbx, rbx
    rbx = v4123;

    // 0x140fb3534: add r11, rdi
    r11 = v4119;

    // 0x140fb3537: mov r15, r11
    r15 = v4138;

    // 0x140fb353a: sub r11, rbx
    r11 = v4138;

    // 0x140fb358e: mov r10, r12
    r10 = v4185;

    // 0x140fb35c6: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2673;

    // 0x140fb35cd: mov rdx, qword ptr [rcx]
    rdx = v2710;

    // 0x140fb35d7: mov rdx, qword ptr [rcx + 8]
    rdx = v2048;

    // 0x140fb35df: mov rdx, qword ptr [rcx + 0x30]
    rdx = v2050;

    // 0x140fb35ef: mov r12, qword ptr [rcx + 0x50]
    r12 = v2054;

    // 0x140fb35f3: mov rdx, qword ptr [rcx + 0x88]
    rdx = v2058;

    // 0x140fb3601: mov rdx, qword ptr [rcx + 0xe8]
    rdx = v2051;

    // 0x140fb360f: mov rdx, qword ptr [rcx + 0xf8]
    rdx = v2053;

    // 0x140fb361d: mov rdx, qword ptr [rcx + 0x100]
    rdx = v2055;

    // 0x140fb3628: mov rdx, qword ptr [rcx + 0x120]
    rdx = v2057;

    // 0x140fb3636: mov rdx, qword ptr [rcx + 0x150]
    rdx = v2403;

    // 0x140fb3644: mov rbx, qword ptr [rcx + 0x158]
    rbx = v2059;

    // 0x140fb364b: mov rdx, qword ptr [rcx + 0x170]
    rdx = v2049;

    // 0x140fb3659: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3334;

    // 0x140fb3660: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3607;

    // 0x140fb3679: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3432;

    // 0x140fb36a3: add rsi, r9
    rsi = v4588;

    // 0x140fb36a6: mov rax, r10
    rax = v4570;

    // 0x140fb36c6: mov r15, qword ptr [rbp - 0x50]
    r15 = v3860;

    // 0x140fb36ce: add rax, rcx
    rax = v4626;

    // 0x140fb36e2: mov r9, rdx
    r9 = v4537;

    // 0x140fb36e5: mov rsi, rdx
    rsi = v4537;

    // 0x140fb36e8: xor rsi, rax
    rsi = v4659;

    // 0x140fb36ef: mov rcx, rsi
    rcx = v4672;

    // 0x140fb36f6: mov rdx, rsi
    rdx = v4672;

    // 0x140fb370a: mov r8, r9
    r8 = v4661;

    // 0x140fb370d: mov r10, r9
    r10 = v4661;

    // 0x140fb3710: xor r8, rdi
    r8 = v4701;

    // 0x140fb3717: mov rcx, r8
    rcx = v4714;

    // 0x140fb371e: mov r9, r8
    r9 = v4714;

    // 0x140fb3750: mov rdi, r10
    rdi = v4705;

    // 0x140fb3753: xor rdi, rsi
    rdi = v4782;

    // 0x140fb375a: mov rcx, rdi
    rcx = v4793;

    // 0x140fb3761: mov r8, rdi
    r8 = v4793;

    // 0x140fb378c: mov r8, r10
    r8 = v4705;

    // 0x140fb3796: xor r8, rdi
    r8 = v4849;

    // 0x140fb379d: mov rcx, r8
    rcx = v4871;

    // 0x140fb37a4: mov r9, r8
    r9 = v4871;

    // 0x140fb37d8: mov r8, r10
    r8 = v4705;

    // 0x140fb37db: xor r8, rsi
    r8 = v4943;

    // 0x140fb37e2: mov rcx, r8
    rcx = v4954;

    // 0x140fb37e9: mov r9, r8
    r9 = v4954;

    // 0x140fb380f: mov r10, rdx
    r10 = v5018;

    // 0x140fb381c: mov r8, rbx
    r8 = v4501;

    // 0x140fb381f: xor r8, rsi
    r8 = t1;

    // 0x140fb3822: imul r8, rsi
    r8 = t2;

    // 0x140fb3826: mov rcx, r8
    rcx = v5033;

    // 0x140fb3829: shr rcx, 0x3c
    rcx = t3;

    // 0x140fb382d: mov rdx, r8
    rdx = v5033;

    // 0x140fb3830: shr rdx, 0x20
    rdx = t4;

    // 0x140fb3834: shr rdx, cl
    rdx = t5;

    // 0x140fb383a: mov r11, r10
    r11 = v5062;

    // 0x140fb3841: xor rdx, r8
    rdx = t6;

    // 0x140fb3844: imul rdx, rsi
    rdx = t7;

    // 0x140fb3852: mov r8, rbx
    r8 = v4501;

    // 0x140fb3855: xor r8, rdi
    r8 = t8;

    // 0x140fb3858: imul r8, rdi
    r8 = t9;

    // 0x140fb385c: mov rcx, r8
    rcx = v5104;

    // 0x140fb385f: shr rcx, 0x3c
    rcx = t10;

    // 0x140fb3863: mov rsi, r8
    rsi = v5104;

    // 0x140fb3866: shr rsi, 0x20
    rsi = t11;

    // 0x140fb386a: shr rsi, cl
    rsi = t12;

    // 0x140fb386d: xor rsi, r8
    rsi = t13;

    // 0x140fb3870: imul rsi, rdi
    rsi = t14;

    // 0x140fb3874: xor rsi, rdx
    rsi = t15;

    // 0x140fb3881: mov r8, rbx
    r8 = v4501;

    // 0x140fb3884: mov r10, rbx
    r10 = v4501;

    // 0x140fb3887: xor r8, rdi
    r8 = t16;

    // 0x140fb388a: imul r8, rdi
    r8 = t17;

    // 0x140fb388e: mov rcx, r8
    rcx = v5164;

    // 0x140fb3891: shr rcx, 0x3c
    rcx = t18;

    // 0x140fb3895: mov r9, r8
    r9 = v5164;

    // 0x140fb3898: shr r9, 0x20
    r9 = t19;

    // 0x140fb389c: shr r9, cl
    r9 = t20;

    // 0x140fb38a9: xor rcx, rsi
    rcx = t21;

    // 0x140fb38ac: xor r9, r8
    r9 = t22;

    // 0x140fb38af: imul r9, rdi
    r9 = t23;

    // 0x140fb38b3: xor r9, rdx
    r9 = t24;

    // 0x140fb38c0: xor rsi, r9
    rsi = t25;

    // 0x140fb38c7: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3225;

    // 0x140fb38d6: mov r11, rdi
    r11 = v5233;

    // 0x140fb38d9: mov r14, qword ptr [rbp - 0x40]
    r14 = v3383;

    // 0x140fb38ee: sub r9, rax
    r9 = v5272;

    // 0x140fb38f5: or rsi, rcx
    rsi = t26;

    // 0x140fb38f8: sete bl
    rbx = t27;

    // 0x140fb3905: mov rdi, r10
    rdi = v5155;

    // 0x140fb390f: xor rdi, rsi
    rdi = t28;

    // 0x140fb3912: imul rdi, rsi
    rdi = t29;

    // 0x140fb3916: mov rcx, rdi
    rcx = v5317;

    // 0x140fb3919: shr rcx, 0x3c
    rcx = t30;

    // 0x140fb391d: mov r8, rdi
    r8 = v5317;

    // 0x140fb3920: shr r8, 0x20
    r8 = t31;

    // 0x140fb3924: shr r8, cl
    r8 = t32;

    // 0x140fb3927: xor r8, rdi
    r8 = t33;

    // 0x140fb392a: imul r8, rsi
    r8 = t34;

    // 0x140fb392e: mov rdi, r14
    rdi = v5252;

    // 0x140fb3934: xor r8, rdx
    r8 = t35;

    // 0x140fb3949: sete sil
    rsi = t36;

    // 0x140fb3953: mov r8, rsi
    r8 = v5389;

    // 0x140fb3964: mov rdi, r10
    rdi = v5155;

    // 0x140fb3967: xor rdi, rsi
    rdi = t37;

    // 0x140fb396a: imul rdi, rsi
    rdi = t38;

    // 0x140fb396e: mov rcx, rdi
    rcx = v5420;

    // 0x140fb3971: shr rcx, 0x3c
    rcx = t39;

    // 0x140fb3975: mov r10, rdi
    r10 = v5420;

    // 0x140fb3978: shr r10, 0x20
    r10 = t40;

    // 0x140fb397c: shr r10, cl
    r10 = t41;

    // 0x140fb397f: xor r10, rdi
    r10 = t42;

    // 0x140fb3982: imul r10, rsi
    r10 = t43;

    // 0x140fb3986: xor r10, rdx
    r10 = t44;

    // 0x140fb3990: add r9, rax
    r9 = v5229;

    // 0x140fb3993: mov rax, r10
    rax = v5460;

    // 0x140fb3996: sub rax, r9
    rax = v5486;

    // 0x140fb39a3: add r14, rax
    r14 = t45;

    // 0x140fb39b4: mov rdi, r12
    rdi = v4421;

    // 0x140fb39b7: mov rsi, r12
    rsi = v4421;

    // 0x140fb39ba: xor rsi, rdx
    rsi = t46;

    // 0x140fb39bd: imul rsi, rdx
    rsi = t47;

    // 0x140fb39c1: mov rcx, rsi
    rcx = v5523;

    // 0x140fb39c4: shr rcx, 0x3c
    rcx = t48;

    // 0x140fb39c8: mov rax, rsi
    rax = v5523;

    // 0x140fb39cb: shr rax, 0x20
    rax = t49;

    // 0x140fb39cf: shr rax, cl
    rax = t50;

    // 0x140fb39d2: add r14, r9
    r14 = v5478;

    // 0x140fb39d5: xor rax, rsi
    rax = t51;

    // 0x140fb39d8: imul rax, rdx
    rax = t52;

    // 0x140fb39e6: mov rsi, r12
    rsi = v4421;

    // 0x140fb39e9: xor rsi, rdx
    rsi = t53;

    // 0x140fb39ec: imul rsi, rdx
    rsi = t54;

    // 0x140fb39f0: mov rcx, rsi
    rcx = v5582;

    // 0x140fb39f3: shr rcx, 0x3c
    rcx = t55;

    // 0x140fb39f7: mov r8, rsi
    r8 = v5582;

    // 0x140fb39fa: shr r8, 0x20
    r8 = t56;

    // 0x140fb39fe: shr r8, cl
    r8 = t57;

    // 0x140fb3a01: xor r8, rsi
    r8 = t58;

    // 0x140fb3a04: imul r8, rdx
    r8 = t59;

    // 0x140fb3a08: xor r8, rax
    r8 = t60;

    // 0x140fb3a15: xor rdx, r8
    rdx = t61;

    // 0x140fb3a22: mov r9, r12
    r9 = v4421;

    // 0x140fb3a25: xor r9, r8
    r9 = t62;

    // 0x140fb3a28: imul r9, r8
    r9 = t63;

    // 0x140fb3a2c: mov rcx, r9
    rcx = v5649;

    // 0x140fb3a2f: shr rcx, 0x3c
    rcx = t64;

    // 0x140fb3a33: mov rsi, r9
    rsi = v5649;

    // 0x140fb3a36: shr rsi, 0x20
    rsi = t65;

    // 0x140fb3a3a: shr rsi, cl
    rsi = t66;

    // 0x140fb3a3d: xor rsi, r9
    rsi = t67;

    // 0x140fb3a40: imul rsi, r8
    rsi = t68;

    // 0x140fb3a44: xor rsi, rax
    rsi = t69;

    // 0x140fb3a51: mov r9, r12
    r9 = v4421;

    // 0x140fb3a5b: xor r9, r8
    r9 = t70;

    // 0x140fb3a5e: imul r9, r8
    r9 = t71;

    // 0x140fb3a62: mov rcx, r9
    rcx = v5718;

    // 0x140fb3a65: shr rcx, 0x3c
    rcx = t72;

    // 0x140fb3a69: mov r10, r9
    r10 = v5718;

    // 0x140fb3a6c: shr r10, 0x20
    r10 = t73;

    // 0x140fb3a70: shr r10, cl
    r10 = t74;

    // 0x140fb3a7d: xor rcx, rsi
    rcx = t75;

    // 0x140fb3a80: or rcx, rdx
    rcx = t76;

    // 0x140fb3a83: xor r10, r9
    r10 = t77;

    // 0x140fb3a86: imul r10, r8
    r10 = t78;

    // 0x140fb3a8a: xor r10, rax
    r10 = t79;

    // 0x140fb3a97: xor rdx, r10
    rdx = t80;

    // 0x140fb3a9a: mov r13, qword ptr [rbp - 0x20]
    r13 = v3673;

    // 0x140fb3aa4: mov r12, r11
    r12 = v5250;

    // 0x140fb3ab1: sub rsi, r14
    rsi = v5803;

    // 0x140fb3ac6: or rdx, rcx
    rdx = t81;

    // 0x140fb3ac9: sete r8b
    r8 = t82;

    // 0x140fb3acd: mov r9, r8
    r9 = v5844;

    // 0x140fb3ada: mov r8, rdi
    r8 = v5512;

    // 0x140fb3add: xor r8, rdx
    r8 = t83;

    // 0x140fb3ae0: imul r8, rdx
    r8 = t84;

    // 0x140fb3ae4: mov rcx, r8
    rcx = v5859;

    // 0x140fb3ae7: shr rcx, 0x3c
    rcx = t85;

    // 0x140fb3aeb: mov r10, r8
    r10 = v5859;

    // 0x140fb3aee: shr r10, 0x20
    r10 = t86;

    // 0x140fb3af2: shr r10, cl
    r10 = t87;

    // 0x140fb3af8: mov rdi, r9
    rdi = v5888;

    // 0x140fb3b02: xor r10, r8
    r10 = t88;

    // 0x140fb3b05: imul r10, rdx
    r10 = t89;

    // 0x140fb3b09: xor r10, rax
    r10 = t90;

    // 0x140fb3b13: mov rax, r10
    rax = v5919;

    // 0x140fb3b16: sub rax, r14
    rax = v5937;

    // 0x140fb3b19: sub rax, rsi
    rax = v5939;

    // 0x140fb3b26: mov r11, qword ptr [rbp - 0x10]
    r11 = v4408;

    // 0x140fb3b2a: mov r10, r11
    r10 = v5957;

    // 0x140fb3b34: mov rcx, r10
    rcx = v5968;

    // 0x140fb3b3b: mov r8, r10
    r8 = v5968;

    // 0x140fb3b4f: add rdx, rax
    rdx = t91;

    // 0x140fb3b63: mov r10, r11
    r10 = v5957;

    // 0x140fb3b6d: mov rcx, r10
    rcx = v6029;

    // 0x140fb3b74: mov rax, r10
    rax = v6029;

    // 0x140fb3b92: mov r10, r11
    r10 = v5957;

    // 0x140fb3b9c: mov rcx, r10
    rcx = v6087;

    // 0x140fb3ba3: mov rbx, r10
    rbx = v6087;

    // 0x140fb3bde: mov r9, r11
    r9 = v5957;

    // 0x140fb3be1: mov r13, r11
    r13 = v5957;

    // 0x140fb3beb: mov rcx, r9
    rcx = v6172;

    // 0x140fb3bf2: mov rbx, r9
    rbx = v6172;

    // 0x140fb3c17: mov r11, r15
    r11 = v4634;

    // 0x140fb3c24: add r8, r14
    r8 = v5552;

    // 0x140fb3c31: sub r9, r8
    r9 = v6253;

    // 0x140fb3c4e: mov r10, qword ptr [rbp - 0x30]
    r10 = v3502;

    // 0x140fb3c67: mov r10, qword ptr [rbp - 0x28]
    r10 = v3721;

    // 0x140fb3c79: mov r10, rbx
    r10 = v6328;

    // 0x140fb3c86: mov r12, r13
    r12 = v6163;

    // 0x140fb3c90: mov rcx, r12
    rcx = v6343;

    // 0x140fb3c97: mov r13, r12
    r13 = v6343;

    // 0x140fb3cb2: sub r13, r14
    r13 = v6401;

    // 0x140fb3cb5: sub r13, rsi
    r13 = v6408;

    // 0x140fb3cb8: sub r13, rdx
    r13 = v6416;

    // 0x140fb3cbb: sub r13, r9
    r13 = v6424;

    // 0x140fb3ccb: add r8, qword ptr [rbp - 0xa0]
    r8 = v4369;

    // 0x140fb3cd2: add r8, r9
    r8 = v6450;

    // 0x140fb3ce6: add rcx, rax
    rcx = v6468;

    // 0x140fb3cf2: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2792;

    // 0x140fb3cf6: mov rdx, rsi
    rdx = v6501;

    // 0x140fb3cfc: mov rcx, rsi
    rcx = v6501;

    // 0x140fb3cff: mov r11, rsi
    r11 = v6501;

    // 0x140fb3d10: mov rax, rdi
    rax = v6530;

    // 0x140fb3d1e: mov r13, rsi
    r13 = v6543;

    // 0x140fb3d2c: add r13, r14
    r13 = v6556;

    // 0x140fb3d2f: mov r8, r13
    r8 = v6560;

    // 0x140fb3d32: add r13, rax
    r13 = v6536;

    // 0x140fb3d3f: add r12, r12
    r12 = v6580;

    // 0x140fb3d4c: add r9, r13
    r9 = v6595;

    // 0x140fb3d4f: mov r10, r9
    r10 = v6597;

    // 0x140fb3d52: sub r9, r12
    r9 = v6597;

    // 0x140fb3d5b: mov r12, r11
    r12 = v6514;

    // 0x140fb3d7c: mov rax, qword ptr [rbp - 0x48]
    rax = v3225;

    // 0x140fb3d88: mov rdx, r15
    rdx = v6298;

    // 0x140fb3d94: mov r11, qword ptr [rbp - 0x58]
    r11 = v4382;

    // 0x140fb3d98: sub r11, rdx
    r11 = v6710;

    // 0x140fb3d9b: mov r15, qword ptr [rbp - 0x38]
    r15 = v5062;

    // 0x140fb3d9f: mov rcx, r15
    rcx = v6720;

    // 0x140fb3da6: add rdx, rcx
    rdx = v6724;

    // 0x140fb3dc9: mov rsi, r12
    rsi = v6745;

    // 0x140fb3e0b: sub r9, rdx
    r9 = v6863;

    // 0x140fb3e11: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5254;

    // 0x140fb3e19: add rcx, r9
    rcx = v6919;

    // 0x140fb3e1c: sub r11, rcx
    r11 = v6712;

    // 0x140fb3e1f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4408;

    // 0x140fb3e23: sub rcx, rdx
    rcx = v6939;

    // 0x140fb3e26: mov r8, qword ptr [rbp - 0x78]
    r8 = v4462;

    // 0x140fb3e2a: sub r8, rdx
    r8 = v6949;

    // 0x140fb3e31: sub rcx, r9
    rcx = v6941;

    // 0x140fb3e34: sub r8, r9
    r8 = v6951;

    // 0x140fb3e37: mov r10, qword ptr [rbp - 0x40]
    r10 = v5389;

    // 0x140fb3e3f: add rax, r11
    rax = v6979;

    // 0x140fb3e42: sub rcx, r11
    rcx = v6961;

    // 0x140fb3e45: sub r8, r11
    r8 = v6969;

    // 0x140fb3e48: mov r9, qword ptr [rbp - 0x88]
    r9 = v5888;

    // 0x140fb3e4f: mov rdx, r9
    rdx = v7007;

    // 0x140fb3e52: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5813;

    // 0x140fb3e59: or rdx, rsi
    rdx = v7011;

    // 0x140fb3e64: add rax, rcx
    rax = v7031;

    // 0x140fb3e67: sub r8, rcx
    r8 = v6999;

    // 0x140fb3e6a: mov r11, qword ptr [rbp - 0x30]
    r11 = v6372;

    // 0x140fb3e6e: mov rcx, r11
    rcx = v7051;

    // 0x140fb3e71: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6263;

    // 0x140fb3e75: or rcx, rbx
    rcx = v7055;

    // 0x140fb3e80: add r8, rax
    r8 = v7035;

    // 0x140fb3eaa: mov r8, qword ptr [rbp - 0x60]
    r8 = v4395;

    // 0x140fb3eae: mov rax, qword ptr [rbp - 0xd8]
    rax = v4475;

    // 0x140fb3eb5: sub r8, rax
    r8 = t92;

    // 0x140fb3eb8: mov rcx, r15
    rcx = v6720;

    // 0x140fb3ebf: mov rdx, r14
    rdx = v7117;

    // 0x140fb3ec2: sub rdx, rax
    rdx = t93;

    // 0x140fb3ec5: add rax, rcx
    rax = v7138;

    // 0x140fb3ec8: sub rdx, rcx
    rdx = v7156;

    // 0x140fb3ecb: sub r8, rcx
    r8 = v7140;

    // 0x140fb3ed2: add rax, rdx
    rax = v7164;

    // 0x140fb3ed5: sub r8, rdx
    r8 = v7180;

    // 0x140fb3ed8: mov rdi, rbx
    rdi = v7055;

    // 0x140fb3edb: or rdi, rsi
    rdi = v7011;

    // 0x140fb3ede: mov rcx, r9
    rcx = v7007;

    // 0x140fb3ee1: or rcx, r11
    rcx = v7051;

    // 0x140fb3ee4: or rdi, r10
    rdi = v6977;

    // 0x140fb3ee7: or rdi, rcx
    rdi = v7219;

    // 0x140fb3ef2: add r8, rax
    r8 = v7192;

    // 0x140fb3f00: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3643;

    // 0x140fb3f04: or rsi, rax
    rsi = v7283;

    // 0x140fb3f07: or rsi, rbx
    rsi = v7285;

    // 0x140fb3f0a: or rsi, rcx
    rsi = v7292;

    // 0x140fb3f10: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4421;

    // 0x140fb3f17: sub rcx, rax
    rcx = v7308;

    // 0x140fb3f1a: imul rsi, rcx
    rsi = v7310;

    // 0x140fb3f1e: add rsi, rax
    rsi = v7318;

    // 0x140fb3f25: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v6298;

    // 0x140fb3f2e: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4449;

    // 0x140fb3f35: or eax, edx
    rax = t94;

    // 0x140fb3f37: lea ebx, [rsi + rdx]
    rbx = t95;

    // 0x140fb3f3a: mov r10d, ebx
    r10 = t95;

    // 0x140fb3f3f: mov eax, edx
    rax = t96;

    // 0x140fb3f46: and eax, ecx
    rax = t97;

    // 0x140fb3f48: and r10d, ecx
    r10 = t98;

    // 0x140fb3f53: mov r9, rsi
    r9 = v7341;

    // 0x140fb3f5a: mov r13, rdx
    r13 = v7345;

    // 0x140fb3f5d: shr r13, 0x1d
    r13 = t99;

    // 0x140fb3f61: mov ecx, r13d
    rcx = t100;

    // 0x140fb3f64: and ecx, r11d
    rcx = t101;

    // 0x140fb3f67: lea r12d, [r9 + r13]
    r12 = t102;

    // 0x140fb3f6b: or r13d, r9d
    r13 = t103;

    // 0x140fb3f7d: seta r14b
    r14 = t104;

    // 0x140fb3f8b: mov r10, qword ptr [rbp - 0x110]
    r10 = v3930;

    // 0x140fb3f92: mov r15, qword ptr [rbp - 0xe8]
    r15 = v4640;

    // 0x140fb3f9d: add r12d, edi
    r12 = t102;

    // 0x140fb3fa0: mov eax, r12d
    rax = t102;

    // 0x140fb3fa3: and eax, r11d
    rax = t105;

    // 0x140fb3fa9: sub r12d, r14d
    r12 = t106;

    // 0x140fb3fac: and r11d, r12d
    r11 = t107;

    // 0x140fb3faf: shl r12, 0x1d
    r12 = t108;

    // 0x140fb3fb3: or rbx, r12
    rbx = v7532;

    // 0x140fb3fba: shr rdx, 0x3a
    rdx = t109;

    // 0x140fb3fc1: or r12b, dl
    r12 = t110;

    // 0x140fb3fc6: seta cl
    rcx = t111;

    // 0x140fb3fe0: mov r9, qword ptr [rbp - 0x98]
    r9 = v2673;

    // 0x140fb3fe7: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6480;

    // 0x140fb3fee: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7079;

    // 0x140fb3ffa: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7322;

    // 0x140fb4002: seta al
    rax = t112;

    // 0x140fb4005: add r13d, r14d
    r13 = t113;

    // 0x140fb4008: neg r13d
    r13 = t114;

    // 0x140fb4012: sete cl
    rcx = t115;

    // 0x140fb4015: add sil, dl
    rsi = t110;

    // 0x140fb4018: add sil, dil
    rsi = t110;

    // 0x140fb401b: and r14b, cl
    r14 = t116;

    // 0x140fb401e: or r14b, al
    r14 = t117;

    // 0x140fb4021: add r14b, r12b
    r14 = t118;

    // 0x140fb4024: sub sil, r14b
    rsi = t119;

    // 0x140fb4031: and rbx, rax
    rbx = t120;

    // 0x140fb4034: movzx eax, sil
    rax = t121;

    // 0x140fb4038: shl rax, 0x3a
    rax = t122;

    // 0x140fb403c: or rbx, rax
    rbx = t123;

    // 0x140fb403f: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4488;

    // 0x140fb4046: mov r15, qword ptr [rbp - 0x100]
    r15 = v4705;

    // 0x140fb404d: sub rsi, r15
    rsi = v7772;

    // 0x140fb4050: mov r11, qword ptr [rbp - 0x38]
    r11 = v5062;

    // 0x140fb4054: mov rdi, r11
    rdi = v7784;

    // 0x140fb405b: mov r13, qword ptr [rbp - 0x50]
    r13 = v7117;

    // 0x140fb405f: sub r13, r15
    r13 = v7792;

    // 0x140fb4062: sub r13, rdi
    r13 = v7794;

    // 0x140fb4065: mov r8, qword ptr [rbp - 0x18]
    r8 = v5254;

    // 0x140fb406d: sub rsi, rdi
    rsi = v7776;

    // 0x140fb4070: sub rsi, r13
    rsi = v7816;

    // 0x140fb4073: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7233;

    // 0x140fb407b: or rcx, r8
    rcx = v7810;

    // 0x140fb407e: or rcx, r11
    rcx = v7784;

    // 0x140fb4081: mov rax, qword ptr [rbp - 0x120]
    rax = v4436;

    // 0x140fb4088: sub rax, rbx
    rax = t124;

    // 0x140fb408f: add rax, rbx
    rax = v7765;

    // 0x140fb4092: mov r12, r9
    r12 = v7618;

    // 0x140fb40aa: mov r10, qword ptr [rbp - 0x70]
    r10 = v2792;

    // 0x140fb40ae: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3334;

    // 0x140fb40b8: mov rdx, r10
    rdx = v7900;

    // 0x140fb40bf: mov r14, r11
    r14 = v7784;

    // 0x140fb40c2: add r9, rdx
    r9 = v7898;

    // 0x140fb40c8: mov r11, r9
    r11 = v7916;

    // 0x140fb40dc: add rdx, r9
    rdx = v7944;

    // 0x140fb40df: sub r10, rdx
    r10 = v7900;

    // 0x140fb40e2: mov r8, qword ptr [rbp - 0x40]
    r8 = v5389;

    // 0x140fb40e6: mov rax, r8
    rax = v7964;

    // 0x140fb40e9: mov rbx, qword ptr [rbp - 0x58]
    rbx = v7013;

    // 0x140fb40ed: or rax, rbx
    rax = v7968;

    // 0x140fb40f4: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4570;

    // 0x140fb40fe: lea rax, [r11 + r9]
    rax = v7932;

    // 0x140fb4102: sub rdx, r9
    rdx = v7983;

    // 0x140fb4105: add rax, r10
    rax = v7991;

    // 0x140fb4108: sub rdx, r10
    rdx = v7993;

    // 0x140fb4110: add rdx, rax
    rdx = v8001;

    // 0x140fb411f: add rax, r13
    rax = v7812;

    // 0x140fb4122: add rsi, rax
    rsi = v8042;

    // 0x140fb412d: mov r11, qword ptr [rbp - 0xe0]
    r11 = v5155;

    // 0x140fb4134: mov rax, qword ptr [rbp - 0x128]
    rax = v4520;

    // 0x140fb413b: sub r11, rax
    r11 = v8069;

    // 0x140fb4142: add r11, rax
    r11 = v8071;

    // 0x140fb414f: mov r10, qword ptr [rbp - 0x130]
    r10 = v4423;

    // 0x140fb4156: and rax, r10
    rax = t125;

    // 0x140fb4159: add rax, rax
    rax = t126;

    // 0x140fb4166: add rcx, r10
    rcx = t127;

    // 0x140fb4169: mov rdi, rcx
    rdi = v8114;

    // 0x140fb416c: sub rcx, rax
    rcx = t128;

    // 0x140fb416f: mov rax, qword ptr [rbp - 0x68]
    rax = v7263;

    // 0x140fb4176: mov r9, qword ptr [rbp - 0x138]
    r9 = v4503;

    // 0x140fb417d: mov r13, qword ptr [rbp - 0xc8]
    r13 = v6315;

    // 0x140fb4184: sub r9, r13
    r9 = v8141;

    // 0x140fb4190: mov r15, r8
    r15 = v7964;

    // 0x140fb41a1: mov r8, r10
    r8 = v8095;

    // 0x140fb41a4: and r8, rsi
    r8 = t129;

    // 0x140fb41a7: and rdi, rsi
    rdi = t130;

    // 0x140fb41aa: mov rdx, r10
    rdx = v8095;

    // 0x140fb41ad: shr rdx, 0x22
    rdx = t131;

    // 0x140fb41b1: shr r10, 0x21
    r10 = t132;

    // 0x140fb41b5: and r10d, 0x327f9e8b
    r10 = t133;

    // 0x140fb41bf: adc edx, 0
    rdx = t134;

    // 0x140fb41c2: and rcx, rsi
    rcx = t135;

    // 0x140fb41c8: sbb edx, r10d
    rdx = t136;

    // 0x140fb41d3: add edx, 0x193fcf45
    rdx = t137;

    // 0x140fb41d9: shl rdx, 0x22
    rdx = t138;

    // 0x140fb41dd: or rdx, rcx
    rdx = t139;

    // 0x140fb41e0: sub rdx, r13
    rdx = v8285;

    // 0x140fb41e3: sub rdx, rax
    rdx = v8292;

    // 0x140fb41ee: mov rsi, r9
    rsi = v8145;

    // 0x140fb41f1: sub rsi, rax
    rsi = v8314;

    // 0x140fb41f4: add rcx, rdx
    rcx = v8308;

    // 0x140fb41f7: sub rsi, rdx
    rsi = v8316;

    // 0x140fb41ff: add rsi, rcx
    rsi = v8324;

    // 0x140fb420a: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5460;

    // 0x140fb4211: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5919;

    // 0x140fb4218: sub rdx, rcx
    rdx = t140;

    // 0x140fb4225: add rax, rdx
    rax = t141;

    // 0x140fb4228: mov r10, qword ptr [rbp - 0x88]
    r10 = v5888;

    // 0x140fb4233: add rcx, qword ptr [rbp - 0xa0]
    rcx = t142;

    // 0x140fb423a: mov rdx, rcx
    rdx = v8391;

    // 0x140fb4247: add rcx, rdx
    rcx = t143;

    // 0x140fb424a: add rcx, rax
    rcx = v8403;

    // 0x140fb427b: lea rdx, [rcx + rdi]
    rdx = v8442;

    // 0x140fb4284: sub rcx, rdx
    rcx = v8438;

    // 0x140fb4291: add rsi, rcx
    rsi = v8458;

    // 0x140fb4298: sub rcx, rsi
    rcx = v8450;

    // 0x140fb42a5: add r8, rcx
    r8 = v8480;

    // 0x140fb42b0: sub rcx, r8
    rcx = v8472;

    // 0x140fb42bd: add r9, rcx
    r9 = v8502;

    // 0x140fb42c4: sub rcx, r9
    rcx = v8494;

    // 0x140fb42d1: add r10, rcx
    r10 = v8524;

    // 0x140fb42d9: sub rcx, r10
    rcx = v8516;

    // 0x140fb42dc: add rcx, rdi
    rcx = v8442;

    // 0x140fb42e4: add rax, qword ptr [rbp - 0xb0]
    rax = v3426;

    // 0x140fb42eb: add rax, rdx
    rax = v8558;

    // 0x140fb42ee: add rax, rsi
    rax = v8566;

    // 0x140fb42f1: add rax, r8
    rax = v8574;

    // 0x140fb42f4: add rax, r9
    rax = v8582;

    // 0x140fb42f7: add rax, r10
    rax = v8590;

    // 0x140fb42fa: add rax, rcx
    rax = v8598;

    // 0x140fb4315: pop rbp
    rbp = v2057;

    // 0x14048e96d: mov rsp, r12
    rsp = v7874;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7633;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7255;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7657;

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
    r9 = v7866;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8021;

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
    rbx = v8050;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8085;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8344;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8664;

    // 0x14014ff7b: mov rax, rcx
    rax = v8658;

    // 0x14014ff88: mov r10, rsi
    r10 = v8792;

    // 0x14014ff8b: imul r10, r8
    r10 = t144;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8800;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t145;

    // 0x14014ff96: mov rcx, r10
    rcx = v8800;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t146;

    // 0x14014ff9d: shr rbx, cl
    rbx = t147;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8714;

    // 0x14014ffa3: xor rbx, r10
    rbx = t148;

    // 0x14014ffa6: imul rbx, r8
    rbx = t149;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t150;

    // 0x14014ffb1: or rax, r9
    rax = v8688;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t151;

    // 0x14014ffc9: neg rcx
    rcx = t152;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t153;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t154;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t155;

    // 0x14014fff8: imul rdx, rbx
    rdx = t156;

    // 0x140150003: sub r9, rdx
    r9 = t157;

    // 0x140150006: mov rdx, rax
    rdx = v8856;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t158;
    *(uint8_t*)0x7fff001fee4e = t159;
    *(uint8_t*)0x7fff001fee4d = t160;
    *(uint8_t*)0x7fff001fee4c = t161;
    *(uint8_t*)0x7fff001fee4b = t162;
    *(uint8_t*)0x7fff001fee4a = t163;
    *(uint8_t*)0x7fff001fee49 = t164;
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
    *(uint8_t*)0x7fff001fee77 = t165;
    *(uint8_t*)0x7fff001fee76 = t166;
    *(uint8_t*)0x7fff001fee75 = t167;
    *(uint8_t*)0x7fff001fee74 = t168;
    *(uint8_t*)0x7fff001fee73 = t169;
    *(uint8_t*)0x7fff001fee72 = t170;
    *(uint8_t*)0x7fff001fee71 = t171;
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
    *(uint8_t*)0x7fff001fee97 = t172;
    *(uint8_t*)0x7fff001fee96 = t173;
    *(uint8_t*)0x7fff001fee95 = t174;
    *(uint8_t*)0x7fff001fee94 = t175;
    *(uint8_t*)0x7fff001fee93 = t176;
    *(uint8_t*)0x7fff001fee92 = t177;
    *(uint8_t*)0x7fff001fee91 = t178;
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
    *(uint8_t*)0x7fff001feecf = t179;
    *(uint8_t*)0x7fff001feece = t180;
    *(uint8_t*)0x7fff001feecd = t181;
    *(uint8_t*)0x7fff001feecc = t182;
    *(uint8_t*)0x7fff001feecb = t183;
    *(uint8_t*)0x7fff001feeca = t184;
    *(uint8_t*)0x7fff001feec9 = t185;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t186;
    *(uint8_t*)0x7fff001fee26 = t187;
    *(uint8_t*)0x7fff001fee25 = t188;
    *(uint8_t*)0x7fff001fee24 = t189;
    *(uint8_t*)0x7fff001fee23 = t190;
    *(uint8_t*)0x7fff001fee22 = t191;
    *(uint8_t*)0x7fff001fee21 = t192;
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
    *(uint8_t*)0x7fff001fef2f = t193;
    *(uint8_t*)0x7fff001fef2e = t194;
    *(uint8_t*)0x7fff001fef2d = t195;
    *(uint8_t*)0x7fff001fef2c = t196;
    *(uint8_t*)0x7fff001fef2b = t197;
    *(uint8_t*)0x7fff001fef2a = t198;
    *(uint8_t*)0x7fff001fef29 = t199;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t200;
    *(uint8_t*)0x7fff001fef3e = t201;
    *(uint8_t*)0x7fff001fef3d = t202;
    *(uint8_t*)0x7fff001fef3c = t203;
    *(uint8_t*)0x7fff001fef3b = t204;
    *(uint8_t*)0x7fff001fef3a = t205;
    *(uint8_t*)0x7fff001fef39 = t206;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t207;
    *(uint8_t*)0x7fff001fef46 = t208;
    *(uint8_t*)0x7fff001fef45 = t209;
    *(uint8_t*)0x7fff001fef44 = t210;
    *(uint8_t*)0x7fff001fef43 = t211;
    *(uint8_t*)0x7fff001fef42 = t212;
    *(uint8_t*)0x7fff001fef41 = t213;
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
    *(uint8_t*)0x7fff001fef67 = t214;
    *(uint8_t*)0x7fff001fef66 = t215;
    *(uint8_t*)0x7fff001fef65 = t216;
    *(uint8_t*)0x7fff001fef64 = t217;
    *(uint8_t*)0x7fff001fef63 = t218;
    *(uint8_t*)0x7fff001fef62 = t219;
    *(uint8_t*)0x7fff001fef61 = t220;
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
    *(uint8_t*)0x7fff001fef97 = t221;
    *(uint8_t*)0x7fff001fef96 = t222;
    *(uint8_t*)0x7fff001fef95 = t223;
    *(uint8_t*)0x7fff001fef94 = t224;
    *(uint8_t*)0x7fff001fef93 = t225;
    *(uint8_t*)0x7fff001fef92 = t226;
    *(uint8_t*)0x7fff001fef91 = t227;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t228;
    *(uint8_t*)0x7fff001fef9e = t229;
    *(uint8_t*)0x7fff001fef9d = t230;
    *(uint8_t*)0x7fff001fef9c = t231;
    *(uint8_t*)0x7fff001fef9b = t232;
    *(uint8_t*)0x7fff001fef9a = t233;
    *(uint8_t*)0x7fff001fef99 = t234;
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
    *(uint8_t*)0x7fff001fefb7 = t235;
    *(uint8_t*)0x7fff001fefb6 = t236;
    *(uint8_t*)0x7fff001fefb5 = t237;
    *(uint8_t*)0x7fff001fefb4 = t238;
    *(uint8_t*)0x7fff001fefb3 = t239;
    *(uint8_t*)0x7fff001fefb2 = t240;
    *(uint8_t*)0x7fff001fefb1 = t241;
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

    // 0x1403d40a3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1410ab8e2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1410ab8f3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140fb3123: push rbp
    *(uint8_t*)0x7fff001fee37 = t214;
    *(uint8_t*)0x7fff001fee36 = t215;
    *(uint8_t*)0x7fff001fee35 = t216;
    *(uint8_t*)0x7fff001fee34 = t217;
    *(uint8_t*)0x7fff001fee33 = t218;
    *(uint8_t*)0x7fff001fee32 = t219;
    *(uint8_t*)0x7fff001fee31 = t220;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140fb31b9: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fb31f8: cmp rdx, r8
    *(bytes<0>*)<sym> = v2805;

    // 0x140fb31ff: cmp rax, r8
    *(bytes<0>*)<sym> = v2876;

    // 0x140fb3222: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x1d3617df;

    // 0x140fb3259: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fb3268: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x140fb3273: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fb3283: cmp esi, edx
    *(bytes<0>*)<sym> = 0x8889a4b;

    // 0x140fb32a4: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x7d;
    *(uint8_t*)0x7fff001fed8e = 0x11;
    *(uint8_t*)0x7fff001fed8d = 0x13;
    *(uint8_t*)0x7fff001fed8c = 0x49;
    *(uint8_t*)0x7fff001fed8b = 0x7d;
    *(uint8_t*)0x7fff001fed8a = 0x36;
    *(uint8_t*)0x7fff001fed89 = 0x17;
    *(uint64_t*)0x7fff001fed88 = v3334;

    // 0x140fb32b5: cmp r11, rax
    *(bytes<0>*)<sym> = 0xee401972cd2246a5;

    // 0x140fb32b8: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x140fb32c9: cmp r11, rax
    *(bytes<0>*)<sym> = 0xee401972cd2246a6;

    // 0x140fb330c: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3432;

    // 0x140fb3340: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3502;

    // 0x140fb3357: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v3396;

    // 0x140fb335e: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3426;

    // 0x140fb338c: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3607;

    // 0x140fb33a0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc9d671927a699ba1;

    // 0x140fb33a7: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v3643;

    // 0x140fb33b8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc9d671927a699ba2;

    // 0x140fb33df: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3721;

    // 0x140fb340d: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3383;

    // 0x140fb343c: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v3673;

    // 0x140fb344c: cmp r11, rax
    *(bytes<0>*)<sym> = 0x7994d7e8c5525860;

    // 0x140fb3455: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3860;

    // 0x140fb3486: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0xb5;
    *(uint8_t*)0x7fff001fed26 = 0x58;
    *(uint8_t*)0x7fff001fed25 = 0x8a;
    *(uint8_t*)0x7fff001fed24 = 0xe6;
    *(uint8_t*)0x7fff001fed23 = 0x5e;
    *(uint8_t*)0x7fff001fed22 = 0x89;
    *(uint8_t*)0x7fff001fed21 = 0x74;
    *(uint64_t*)0x7fff001fed20 = v3930;

    // 0x140fb34a7: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x5a;
    *(uint8_t*)0x7fff001fedee = 0x1e;
    *(uint8_t*)0x7fff001feded = 0xd2;
    *(uint8_t*)0x7fff001fedec = 0x2c;
    *(uint8_t*)0x7fff001fedeb = 0x62;
    *(uint8_t*)0x7fff001fedea = 0x57;
    *(uint8_t*)0x7fff001fede9 = 0x3e;
    *(uint64_t*)0x7fff001fede8 = v3225;

    // 0x140fb34ed: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x140fb3563: cmp r11, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fb3597: cmp r8, rdx
    *(bytes<0>*)<sym> = v4086;

    // 0x140fb35a2: cmp rdx, r12
    *(bytes<0>*)<sym> = v4178;

    // 0x140fb35c3: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fb35d0: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x7e;
    *(uint8_t*)0x7fff001fed96 = 0x63;
    *(uint8_t*)0x7fff001fed95 = 0xf5;
    *(uint8_t*)0x7fff001fed94 = 0x5e;
    *(uint8_t*)0x7fff001fed93 = 0xf5;
    *(uint8_t*)0x7fff001fed92 = 0x50;
    *(uint8_t*)0x7fff001fed91 = 0x6b;
    *(uint64_t*)0x7fff001fed90 = v4369;

    // 0x140fb35db: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t242;
    *(uint8_t*)0x7fff001fedde = t243;
    *(uint8_t*)0x7fff001feddd = t244;
    *(uint8_t*)0x7fff001feddc = t245;
    *(uint8_t*)0x7fff001feddb = t246;
    *(uint8_t*)0x7fff001fedda = t247;
    *(uint8_t*)0x7fff001fedd9 = t248;
    *(uint64_t*)0x7fff001fedd8 = v4382;

    // 0x140fb35e3: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t249;
    *(uint8_t*)0x7fff001fedd6 = t250;
    *(uint8_t*)0x7fff001fedd5 = t251;
    *(uint8_t*)0x7fff001fedd4 = t252;
    *(uint8_t*)0x7fff001fedd3 = t253;
    *(uint8_t*)0x7fff001fedd2 = t254;
    *(uint8_t*)0x7fff001fedd1 = t255;
    *(uint64_t*)0x7fff001fedd0 = v4395;

    // 0x140fb35eb: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4408;

    // 0x140fb35fa: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t256;
    *(uint8_t*)0x7fff001fed06 = t257;
    *(uint8_t*)0x7fff001fed05 = t258;
    *(uint8_t*)0x7fff001fed04 = t259;
    *(uint8_t*)0x7fff001fed03 = t260;
    *(uint8_t*)0x7fff001fed02 = t261;
    *(uint8_t*)0x7fff001fed01 = t262;
    *(uint64_t*)0x7fff001fed00 = v4423;

    // 0x140fb3608: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t263;
    *(uint8_t*)0x7fff001fed16 = t264;
    *(uint8_t*)0x7fff001fed15 = t265;
    *(uint8_t*)0x7fff001fed14 = t266;
    *(uint8_t*)0x7fff001fed13 = t267;
    *(uint8_t*)0x7fff001fed12 = t268;
    *(uint8_t*)0x7fff001fed11 = t269;
    *(uint64_t*)0x7fff001fed10 = v4436;

    // 0x140fb3616: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t270;
    *(uint8_t*)0x7fff001fed3e = t271;
    *(uint8_t*)0x7fff001fed3d = t272;
    *(uint8_t*)0x7fff001fed3c = t273;
    *(uint8_t*)0x7fff001fed3b = t274;
    *(uint8_t*)0x7fff001fed3a = t275;
    *(uint8_t*)0x7fff001fed39 = t276;
    *(uint64_t*)0x7fff001fed38 = v4449;

    // 0x140fb3624: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t277;
    *(uint8_t*)0x7fff001fedbe = t278;
    *(uint8_t*)0x7fff001fedbd = t279;
    *(uint8_t*)0x7fff001fedbc = t280;
    *(uint8_t*)0x7fff001fedbb = t281;
    *(uint8_t*)0x7fff001fedba = t282;
    *(uint8_t*)0x7fff001fedb9 = t283;
    *(uint64_t*)0x7fff001fedb8 = v4462;

    // 0x140fb362f: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t284;
    *(uint8_t*)0x7fff001fed5e = t285;
    *(uint8_t*)0x7fff001fed5d = t286;
    *(uint8_t*)0x7fff001fed5c = t287;
    *(uint8_t*)0x7fff001fed5b = t288;
    *(uint8_t*)0x7fff001fed5a = t289;
    *(uint8_t*)0x7fff001fed59 = t290;
    *(uint64_t*)0x7fff001fed58 = v4475;

    // 0x140fb363d: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t291;
    *(uint8_t*)0x7fff001fed2e = t292;
    *(uint8_t*)0x7fff001fed2d = t293;
    *(uint8_t*)0x7fff001fed2c = t294;
    *(uint8_t*)0x7fff001fed2b = t295;
    *(uint8_t*)0x7fff001fed2a = t296;
    *(uint8_t*)0x7fff001fed29 = t297;
    *(uint64_t*)0x7fff001fed28 = v4488;

    // 0x140fb3652: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t298;
    *(uint8_t*)0x7fff001fecfe = t299;
    *(uint8_t*)0x7fff001fecfd = t300;
    *(uint8_t*)0x7fff001fecfc = t301;
    *(uint8_t*)0x7fff001fecfb = t302;
    *(uint8_t*)0x7fff001fecfa = t303;
    *(uint8_t*)0x7fff001fecf9 = t304;
    *(uint64_t*)0x7fff001fecf8 = v4503;

    // 0x140fb3668: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4520;

    // 0x140fb3695: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x8c;
    *(uint8_t*)0x7fff001fed1e = 0x6;
    *(uint8_t*)0x7fff001fed1d = 0x26;
    *(uint8_t*)0x7fff001fed1c = 0xd6;
    *(uint8_t*)0x7fff001fed1b = 0x46;
    *(uint8_t*)0x7fff001fed1a = 0x2b;
    *(uint8_t*)0x7fff001fed19 = 0xe5;
    *(uint64_t*)0x7fff001fed18 = v4570;

    // 0x140fb36d1: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x14;
    *(uint8_t*)0x7fff001fed49 = 0xff;
    *(uint64_t*)0x7fff001fed48 = v4640;

    // 0x140fb378f: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4705;

    // 0x140fb3809: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7081f8bf619c8dae;

    // 0x140fb383d: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5062;

    // 0x140fb38d0: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x1c;

    // 0x140fb38e0: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5254;

    // 0x140fb3908: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t305;
    *(uint8_t*)0x7fff001fed56 = t306;
    *(uint8_t*)0x7fff001fed55 = t307;
    *(uint8_t*)0x7fff001fed54 = t308;
    *(uint8_t*)0x7fff001fed53 = t309;
    *(uint8_t*)0x7fff001fed52 = t310;
    *(uint8_t*)0x7fff001fed51 = t311;
    *(uint64_t*)0x7fff001fed50 = v5155;

    // 0x140fb3941: cmp r8, rcx
    *(bytes<0>*)<sym> = t312;

    // 0x140fb3956: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5389;

    // 0x140fb3989: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t313;
    *(uint8_t*)0x7fff001fed46 = t314;
    *(uint8_t*)0x7fff001fed45 = t315;
    *(uint8_t*)0x7fff001fed44 = t316;
    *(uint8_t*)0x7fff001fed43 = t317;
    *(uint8_t*)0x7fff001fed42 = t318;
    *(uint8_t*)0x7fff001fed41 = t319;
    *(uint64_t*)0x7fff001fed40 = v5460;

    // 0x140fb3a54: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = t320;
    *(uint8_t*)0x7fff001fed76 = t321;
    *(uint8_t*)0x7fff001fed75 = t322;
    *(uint8_t*)0x7fff001fed74 = t323;
    *(uint8_t*)0x7fff001fed73 = t324;
    *(uint8_t*)0x7fff001fed72 = t325;
    *(uint8_t*)0x7fff001fed71 = t326;
    *(uint64_t*)0x7fff001fed70 = v4421;

    // 0x140fb3ab8: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5813;

    // 0x140fb3afb: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5888;

    // 0x140fb3b0c: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t327;
    *(uint8_t*)0x7fff001fed66 = t328;
    *(uint8_t*)0x7fff001fed65 = t329;
    *(uint8_t*)0x7fff001fed64 = t330;
    *(uint8_t*)0x7fff001fed63 = t331;
    *(uint8_t*)0x7fff001fed62 = t332;
    *(uint8_t*)0x7fff001fed61 = t333;
    *(uint64_t*)0x7fff001fed60 = v5919;

    // 0x140fb3c37: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6263;

    // 0x140fb3c56: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6298;

    // 0x140fb3c6f: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6315;

    // 0x140fb3ca4: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6372;

    // 0x140fb3ce9: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x23;
    *(uint8_t*)0x7fff001fee0e = 0x33;
    *(uint8_t*)0x7fff001fee0d = 0x67;
    *(uint8_t*)0x7fff001fee0c = 0xf2;
    *(uint8_t*)0x7fff001fee0b = 0xd0;
    *(uint8_t*)0x7fff001fee0a = 0x7c;
    *(uint8_t*)0x7fff001fee09 = 0x4c;
    *(uint64_t*)0x7fff001fee08 = v6480;

    // 0x140fb3dd2: cmp r14, r8
    *(bytes<0>*)<sym> = v6556;

    // 0x140fb3dd8: cmp r12, r8
    *(bytes<0>*)<sym> = v6745;

    // 0x140fb3df3: cmp r10, r13
    *(bytes<0>*)<sym> = v6761;

    // 0x140fb3dfb: cmp r10, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fb3e5c: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7013;

    // 0x140fb3e78: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7057;

    // 0x140fb3e83: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7079;

    // 0x140fb3ea6: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x19;
    *(uint8_t*)0x7fff001fede6 = 0x49;
    *(uint8_t*)0x7fff001fede5 = 0x52;
    *(uint8_t*)0x7fff001fede4 = 0xe7;
    *(uint8_t*)0x7fff001fede3 = 0xa4;
    *(uint8_t*)0x7fff001fede2 = 0x41;
    *(uint8_t*)0x7fff001fede1 = 0x1d;
    *(uint64_t*)0x7fff001fede0 = v7117;

    // 0x140fb3eea: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7233;

    // 0x140fb3ef9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7263;

    // 0x140fb3f21: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t334;
    *(uint8_t*)0x7fff001fedb6 = t335;
    *(uint8_t*)0x7fff001fedb5 = t336;
    *(uint8_t*)0x7fff001fedb4 = t337;
    *(uint8_t*)0x7fff001fedb3 = t338;
    *(uint8_t*)0x7fff001fedb2 = t339;
    *(uint8_t*)0x7fff001fedb1 = t340;
    *(uint64_t*)0x7fff001fedb0 = v7322;

    // 0x140fb3f35: or eax, edx
    *(bytes<0>*)<sym> = t341;

    // 0x140fb3f37: lea ebx, [rsi + rdx]
    *(bytes<0>*)<sym> = t341;

    // 0x140fb3f3f: mov eax, edx
    *(bytes<0>*)<sym> = t341;

    // 0x140fb3f46: and eax, ecx
    *(bytes<0>*)<sym> = t342;

    // 0x140fb3f48: and r10d, ecx
    *(bytes<0>*)<sym> = t343;

    // 0x140fb3f61: mov ecx, r13d
    *(bytes<0>*)<sym> = t344;

    // 0x140fb3f64: and ecx, r11d
    *(bytes<0>*)<sym> = t345;

    // 0x140fb3f67: lea r12d, [r9 + r13]
    *(bytes<0>*)<sym> = t344;

    // 0x140fb3f6b: or r13d, r9d
    *(bytes<0>*)<sym> = t344;

    // 0x140fb3f70: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fb3f7a: cmp ebx, r10d
    *(bytes<0>*)<sym> = t346;

    // 0x140fb3f99: mov qword ptr [rax + r10], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7476;

    // 0x140fb3fa3: and eax, r11d
    *(bytes<0>*)<sym> = t347;

    // 0x140fb3fa9: sub r12d, r14d
    *(bytes<0>*)<sym> = t348;

    // 0x140fb3fac: and r11d, r12d
    *(bytes<0>*)<sym> = t349;

    // 0x140fb3fc4: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fb3fcc: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fb3fdd: cmp r11d, eax
    *(bytes<0>*)<sym> = t350;

    // 0x140fb3feb: mov qword ptr [r9], rcx
    *(uint8_t*)0x7fff001fee47 = 0x23;
    *(uint8_t*)0x7fff001fee46 = 0x33;
    *(uint8_t*)0x7fff001fee45 = 0x67;
    *(uint8_t*)0x7fff001fee44 = 0xf2;
    *(uint8_t*)0x7fff001fee43 = 0xd0;
    *(uint8_t*)0x7fff001fee42 = 0x7c;
    *(uint8_t*)0x7fff001fee41 = 0x4c;
    *(uint64_t*)0x7fff001fee40 = v7620;

    // 0x140fb3ff2: mov qword ptr [r9 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7633;

    // 0x140fb3ff6: mov qword ptr [r9 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t351;
    *(uint8_t*)0x7fff001fee76 = t352;
    *(uint8_t*)0x7fff001fee75 = t353;
    *(uint8_t*)0x7fff001fee74 = t354;
    *(uint8_t*)0x7fff001fee73 = t355;
    *(uint8_t*)0x7fff001fee72 = t356;
    *(uint8_t*)0x7fff001fee71 = t357;
    *(uint64_t*)0x7fff001fee70 = v7255;

    // 0x140fb3ffe: mov qword ptr [r9 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t358;
    *(uint8_t*)0x7fff001fee96 = t359;
    *(uint8_t*)0x7fff001fee95 = t360;
    *(uint8_t*)0x7fff001fee94 = t361;
    *(uint8_t*)0x7fff001fee93 = t362;
    *(uint8_t*)0x7fff001fee92 = t363;
    *(uint8_t*)0x7fff001fee91 = t364;
    *(uint64_t*)0x7fff001fee90 = v7657;

    // 0x140fb4005: add r13d, r14d
    *(bytes<0>*)<sym> = t365;

    // 0x140fb4008: neg r13d
    *(bytes<0>*)<sym> = t366;

    // 0x140fb400b: test r13d, 0x1fffffff
    *(bytes<0>*)<sym> = t367;

    // 0x140fb4034: movzx eax, sil
    *(bytes<0>*)<sym> = t368;
    *(bytes<0>*)<sym> = t369;

    // 0x140fb4095: mov qword ptr [r9 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t370;
    *(uint8_t*)0x7fff001fef2e = t371;
    *(uint8_t*)0x7fff001fef2d = t372;
    *(uint8_t*)0x7fff001fef2c = t373;
    *(uint8_t*)0x7fff001fef2b = t374;
    *(uint8_t*)0x7fff001fef2a = t375;
    *(uint8_t*)0x7fff001fef29 = t376;
    *(uint64_t*)0x7fff001fef28 = v7866;

    // 0x140fb4113: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x7d;
    *(uint8_t*)0x7fff001fef36 = 0x11;
    *(uint8_t*)0x7fff001fef35 = 0x13;
    *(uint8_t*)0x7fff001fef34 = 0x49;
    *(uint8_t*)0x7fff001fef33 = 0x7d;
    *(uint8_t*)0x7fff001fef32 = 0x36;
    *(uint8_t*)0x7fff001fef31 = 0x17;
    *(uint64_t*)0x7fff001fef30 = v8021;

    // 0x140fb4125: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v8050;

    // 0x140fb41b5: and r10d, 0x327f9e8b
    *(bytes<0>*)<sym> = t377;

    // 0x140fb41bc: cmp rdi, r8
    *(bytes<0>*)<sym> = t378;

    // 0x140fb41bf: adc edx, 0
    *(bytes<0>*)<sym> = t379;

    // 0x140fb41c5: cmp rdi, rcx
    *(bytes<0>*)<sym> = t380;

    // 0x140fb41c8: sbb edx, r10d
    *(bytes<0>*)<sym> = t381;

    // 0x140fb41cb: mov qword ptr [r12 + 0x158], r11
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v8085;

    // 0x140fb41d3: add edx, 0x193fcf45
    *(bytes<0>*)<sym> = t382;

    // 0x140fb4202: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8344;

    // 0x140fb424d: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t383;
    *(uint8_t*)0x7fff001fefde = t384;
    *(uint8_t*)0x7fff001fefdd = t385;
    *(uint8_t*)0x7fff001fefdc = t386;
    *(uint8_t*)0x7fff001fefdb = t387;
    *(uint8_t*)0x7fff001fefda = t388;
    *(uint8_t*)0x7fff001fefd9 = t389;
    *(uint64_t*)0x7fff001fefd8 = v8411;

    // 0x14048e970: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xe9;
    *(uint64_t*)0x7fff001fee38 = 0x14048e975;

    // 0x14048e97d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xe9;
    *(uint64_t*)0x7fff001feff8 = 0x14048e981;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t390;
    *(uint8_t*)0x7fff001feff6 = t391;
    *(uint8_t*)0x7fff001feff5 = t392;
    *(uint8_t*)0x7fff001feff4 = t393;
    *(uint8_t*)0x7fff001feff3 = t394;
    *(uint8_t*)0x7fff001feff2 = t395;
    *(uint8_t*)0x7fff001feff1 = t396;
    *(uint64_t*)0x7fff001feff0 = v8670;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t397;
    *(uint8_t*)0x7fff001fefee = t398;
    *(uint8_t*)0x7fff001fefed = t399;
    *(uint8_t*)0x7fff001fefec = t400;
    *(uint8_t*)0x7fff001fefeb = t401;
    *(uint8_t*)0x7fff001fefea = t402;
    *(uint8_t*)0x7fff001fefe9 = t403;
    *(uint64_t*)0x7fff001fefe8 = v8678;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v8710;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v8708;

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
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;
```
