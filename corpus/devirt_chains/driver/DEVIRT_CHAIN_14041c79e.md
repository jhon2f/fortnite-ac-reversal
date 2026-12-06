# Devirtualized pseudocode — chain driver_14041c79e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041c79e` |
| seed | `0x529075ff7773a6d1` |
| insns_emulated | `3729` |
| expected_insns | `1046` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8c13d2c9cb03ea19` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1021 |
| raw mem_writes | 6275 |
| stmts after lifting | 2206 |
| constant-only writes before fold | 1250 |
| constant-only writes after fold  | 1250 |
| byte-stores coalesced | 103 |
| stmts killed by DCE | 671 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.64 |

## Final register state (meta.final_regs)

```
   rax = 0x24d57988e754e337
   rcx = 0xc4dbc6e41d09546c
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x8c13d2c9cb03ea1b
```

## CSE common sub-expressions

```
    t1 = (v4963 ^ v4961)
    t2 = (v4965 * v4961)
    t3 = (v4976 >> 0x3c)
    t4 = (v4985 >> 0x20)
    t5 = (v4987 >> (zext<64>(extract<7:0>(v4978)) & 0x3f))
    t6 = (v4994 ^ v4972)
    t7 = (v5011 * v4961)
    t8 = (v5024 ^ v5022)
    t9 = (v5026 * v5022)
   t10 = (v5037 >> 0x3c)
   t11 = (v5046 >> 0x20)
   t12 = (v5048 >> (zext<64>(extract<7:0>(v5039)) & 0x3f))
   t13 = (v5055 ^ v5033)
   t14 = (v5062 * v5022)
   t15 = (v5018 ^ v5069)
   t16 = (v5082 ^ v5080)
   t17 = (v5084 * v5080)
   t18 = (v5095 >> 0x3c)
   t19 = (v5104 >> 0x20)
   t20 = (v5106 >> (zext<64>(extract<7:0>(v5097)) & 0x3f))
   t21 = (v5120 + v5073)
   t22 = (v5113 ^ v5091)
   t23 = (v5130 * v5080)
   t24 = (v5137 ^ v5069)
   t25 = (v5150 ^ v5148)
   t26 = (v5152 * v5148)
   t27 = (v5163 >> 0x3c)
   t28 = (v5172 >> 0x20)
   t29 = (v5174 >> (zext<64>(extract<7:0>(v5165)) & 0x3f))
   t30 = (v5188 ^ v5141)
   t31 = (v5181 ^ v5159)
   t32 = (v5197 * v5148)
   t33 = (v5204 ^ v5069)
   t34 = (v5215 ^ v5208)
   t35 = (v5217 | v5190)
   t36 = concat(0x0, ((v5259 == 1) ? 0x1 : 0x0))
   t37 = (v5265 ^ v5263)
   t38 = (v5267 * v5263)
   t39 = (v5278 >> 0x3c)
   t40 = (v5287 >> 0x20)
   t41 = (v5289 >> (zext<64>(extract<7:0>(v5280)) & 0x3f))
   t42 = (v5296 ^ v5274)
   t43 = (v5303 * v5263)
   t44 = (v5310 ^ v5069)
   t45 = concat(0x0, ((v5336 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v5340)
   t47 = (v5341 * v5122)
   t48 = (v5375 ^ v5373)
   t49 = (v5379 * v5373)
   t50 = (v5390 >> 0x3c)
   t51 = (v5399 >> 0x20)
   t52 = (v5401 >> (zext<64>(extract<7:0>(v5392)) & 0x3f))
   t53 = (v5408 ^ v5386)
   t54 = (v5424 ^ v5422)
   t55 = (v5426 * v5422)
   t56 = (v5437 >> 0x3c)
   t57 = (v5446 >> 0x20)
   t58 = (v5448 >> (zext<64>(extract<7:0>(v5439)) & 0x3f))
   t59 = (v5415 * v5373)
   t60 = (v5455 ^ v5433)
   t61 = (v5466 * v5422)
   t62 = (v5473 ^ v5462)
   t63 = (v5486 ^ v5484)
   t64 = (v5488 * v5484)
   t65 = (v5499 >> 0x3c)
   t66 = (v5508 >> 0x20)
   t67 = (v5510 >> (zext<64>(extract<7:0>(v5501)) & 0x3f))
   t68 = (v5524 ^ v5477)
   t69 = (v5517 ^ v5495)
   t70 = (v5533 * v5484)
   t71 = (v5540 ^ v5462)
   t72 = (v5551 ^ v5544)
   t73 = (v5584 - v5348)
   t74 = (v5553 | v5526)
   t75 = concat(extract<63:8>(v5598), ((v5603 == 1) ? 0x1 : 0x0))
   t76 = (v5609 ^ v5607)
   t77 = (v5624 * v5607)
   t78 = (v5635 >> 0x3c)
   t79 = (v5644 >> 0x20)
   t80 = (v5646 >> (zext<64>(extract<7:0>(v5637)) & 0x3f))
   t81 = (v5653 ^ v5631)
   t82 = (v5660 * v5607)
   t83 = concat(0x0, (0x1 & ((v5603 == 1) ? 0x1 : 0x0)))
   t84 = (v5667 ^ v5462)
   t85 = concat(0x0, ((v5693 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v5700)
   t87 = zext<?>(v5703)
   t88 = (v5726 ^ v5724)
   t89 = (v5728 * v5724)
   t90 = (v5739 >> 0x3c)
   t91 = (v5748 >> 0x20)
   t92 = (v5750 >> (zext<64>(extract<7:0>(v5741)) & 0x3f))
   t93 = (v5757 ^ v5735)
   t94 = (v5764 * v5724)
   t95 = (v5771 ^ v5462)
   t96 = (v5594 + v5348)
   t97 = (v5801 - v5793)
   t98 = (v5811 + v5803)
   t99 = (v5813 * v5711)
  t100 = (v5821 + v5793)
  t101 = (v6046 - v5867)
  t102 = (v6232 - v5867)
  t103 = (v6239 - v6069)
  t104 = (v6255 + v6247)
  t105 = (v6267 ^ v6265)
  t106 = (v6269 * v6265)
  t107 = (v6280 >> 0x3c)
  t108 = (v6289 >> 0x20)
  t109 = (v6291 >> (zext<64>(extract<7:0>(v6282)) & 0x3f))
  t110 = (v6307 ^ v6305)
  t111 = (v6309 * v6305)
  t112 = (v6320 >> 0x3c)
  t113 = (v6329 >> 0x20)
  t114 = (v6331 >> (zext<64>(extract<7:0>(v6322)) & 0x3f))
  t115 = (v6298 ^ v6276)
  t116 = (v6345 * v6265)
  t117 = (v6338 ^ v6316)
  t118 = (v6356 * v6305)
  t119 = (v6352 ^ v6363)
  t120 = (v6374 ^ v6367)
  t121 = (v6385 ^ v6383)
  t122 = (v6387 * v6383)
  t123 = (v6398 >> 0x3c)
  t124 = (v6407 >> 0x20)
  t125 = (v6409 >> (zext<64>(extract<7:0>(v6400)) & 0x3f))
  t126 = (v6416 ^ v6394)
  t127 = (v6423 * v6383)
  t128 = (v6430 ^ v6363)
  t129 = (v6441 ^ v6434)
  t130 = (v6452 ^ v6450)
  t131 = (v6454 * v6450)
  t132 = (v6465 >> 0x3c)
  t133 = (v6474 >> 0x20)
  t134 = (v6476 >> (zext<64>(extract<7:0>(v6467)) & 0x3f))
  t135 = (v6443 | v6376)
  t136 = (v6483 ^ v6461)
  t137 = (v6497 * v6450)
  t138 = (v6504 ^ v6363)
  t139 = (v6515 ^ v6508)
  t140 = (v5867 + v6069)
  t141 = (v6560 - v6552)
  t142 = (v6517 | v6490)
  t143 = concat(0x0, ((v6599 == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v6603)
  t145 = zext<?>(v6611)
  t146 = (v6552 + v6583)
  t147 = (v6627 - v6619)
  t148 = (v5867 + v6639)
  t149 = (v6652 + v6069)
  t150 = (v6668 + v6583)
  t151 = (v6684 + v6676)
  t152 = (v6629 * v6612)
  t153 = (v6686 + v6694)
  t154 = (v6717 - v6719)
  t155 = concat(extract<63:8>(v6676), 0x0)
  t156 = concat(extract<63:8>(v6676), 0x9c)
  t157 = zext<?>(v6777)
  t158 = zext<?>(v6782)
  t159 = zext<?>(v6792)
  t160 = zext<?>(v6795)
  t161 = zext<?>(v6803)
  t162 = zext<?>(v6812)
  t163 = zext<?>(v6821)
  t164 = zext<?>(v6829)
  t165 = zext<?>(v6838)
  t166 = zext<?>(v6841)
  t167 = zext<?>(v6850)
  t168 = (v6858 >> 0x17)
  t169 = zext<?>(v6867)
  t170 = zext<?>(v6870)
  t171 = (v6880 >> 0x16)
  t172 = zext<?>(v6889)
  t173 = concat(0x0, (((~(v6906) & ~(v6910)) == 1) ? 0x1 : 0x0))
  t174 = zext<?>(v6922)
  t175 = zext<?>(v6933)
  t176 = zext<?>(v6942)
  t177 = (v6943 << 0x17)
  t178 = (v6851 | v6953)
  t179 = zext<?>(v6967)
  t180 = zext<?>(v6975)
  t181 = (v6983 >> 0x2e)
  t182 = (v4959 >> 0x2d)
  t183 = zext<?>(v6999)
  t184 = concat(0x0, (((~(v7016) & ~(v7020)) == 1) ? 0x1 : 0x0))
  t185 = zext<?>(v7031)
  t186 = concat(0x0, ((v7037 == 1) ? 0x1 : 0x0))
  t187 = zext<?>(v7041)
  t188 = zext<?>(v7049)
  t189 = zext<?>(v7057)
  t190 = zext<?>(v7074)
  t191 = zext<?>(v7083)
  t192 = (v6960 & v7092)
  t193 = zext<?>(v7101)
  t194 = (v7102 << 0x2e)
  t195 = (v7094 | v7110)
  t196 = (v7117 - v6769)
  t197 = (v7132 + v6769)
  t198 = concat(extract<63:8>(v7058), 0x0)
  t199 = zext<?>(v7244)
  t200 = concat(extract<63:8>(v7245), 0x0)
  t201 = zext<?>(v7255)
  t202 = concat(extract<63:8>(v7256), extract<7:0>((v7247 * 0x8)))
  t203 = concat(extract<63:8>(v7256), (extract<7:0>((v7247 * 0x8)) & 0x3f))
  t204 = zext<?>(v7307)
  t205 = (v7325 * v7317)
  t206 = (v7327 - v7136)
  t207 = (v7331 * v6612)
  t208 = (v7339 + v7136)
  t209 = (v7195 - v7379)
  t210 = (v7394 + v7386)
  t211 = concat(extract<63:8>(v7386), 0x9c)
  t212 = (v7422 * v7396)
  t213 = (v7435 + v7429)
  t214 = (v7464 - v7471)
  t215 = (v7481 + v7473)
  t216 = (v7483 * v6612)
  t217 = (v7491 + v7471)
  t218 = (v7638 * v6612)
  t219 = (v7646 + v7630)
  t220 = (v7197 - v7669)
  t221 = (v7679 | v7681)
  t222 = (v7690 * v7683)
  t223 = (v7702 + v7698)
  t224 = (v7727 | v7683)
  t225 = (v7734 | v6612)
  t226 = (v7743 * v7671)
  t227 = (v7750 + v7669)
  t228 = (v7775 - v7782)
  t229 = (v7792 + v7784)
  t230 = (v7806 - v7782)
  t231 = (v7808 - v7802)
  t232 = (v7816 * v6612)
  t233 = (v7824 + v7802)
  t234 = (v7828 + v7782)
  t235 = (v7878 * v6612)
  t236 = (v7888 + v7896)
  t237 = (v7919 + v5775)
  t238 = (v7921 * v7681)
  t239 = (v7947 + v7929)
  t240 = (v7974 * v7741)
  t241 = (v7698 - v7714)
  t242 = (v7988 + v7980)
  t243 = (v8010 + v8002)
  t244 = (v8002 - v8020)
  t245 = (v8032 + v8024)
  t246 = (v8034 * v6612)
  t247 = (v7976 + v7933)
  t248 = (v8046 + v7714)
  t249 = (v8062 + v8020)
  t250 = (v8070 + v8042)
  t251 = (v8086 + v8078)
  t252 = (v8088 + v7351)
  t253 = (v8272 * v8270)
  t254 = (v8278 >> 0x20)
  t255 = (v8287 >> 0x3c)
  t256 = (v8280 >> (zext<64>(extract<7:0>(v8289)) & 0x3f))
  t257 = (v8296 ^ v8274)
  t258 = (v8303 * v8270)
  t259 = (v8310 ^ v8268)
  t260 = (v8321 * v8314)
  t261 = (v8327 ^ v8268)
  t262 = (v8329 ^ v8323)
  t263 = (v8343 * v8314)
  t264 = (v8349 ^ v8345)
  t265 = (v8358 * v8314)
  t266 = (v8364 - v8360)
  t267 = extract<63:56>(v2048)
  t268 = extract<55:48>(v2048)
  t269 = extract<47:40>(v2048)
  t270 = extract<39:32>(v2048)
  t271 = extract<31:24>(v2048)
  t272 = extract<23:16>(v2048)
  t273 = extract<15:8>(v2048)
  t274 = extract<63:56>(v2050)
  t275 = extract<55:48>(v2050)
  t276 = extract<47:40>(v2050)
  t277 = extract<39:32>(v2050)
  t278 = extract<31:24>(v2050)
  t279 = extract<23:16>(v2050)
  t280 = extract<15:8>(v2050)
  t281 = extract<63:56>(v2054)
  t282 = extract<55:48>(v2054)
  t283 = extract<47:40>(v2054)
  t284 = extract<39:32>(v2054)
  t285 = extract<31:24>(v2054)
  t286 = extract<23:16>(v2054)
  t287 = extract<15:8>(v2054)
  t288 = extract<63:56>(v2058)
  t289 = extract<55:48>(v2058)
  t290 = extract<47:40>(v2058)
  t291 = extract<39:32>(v2058)
  t292 = extract<31:24>(v2058)
  t293 = extract<23:16>(v2058)
  t294 = extract<15:8>(v2058)
  t295 = extract<63:56>(v2056)
  t296 = extract<55:48>(v2056)
  t297 = extract<47:40>(v2056)
  t298 = extract<39:32>(v2056)
  t299 = extract<31:24>(v2056)
  t300 = extract<23:16>(v2056)
  t301 = extract<15:8>(v2056)
  t302 = extract<63:56>(v2051)
  t303 = extract<55:48>(v2051)
  t304 = extract<47:40>(v2051)
  t305 = extract<39:32>(v2051)
  t306 = extract<31:24>(v2051)
  t307 = extract<23:16>(v2051)
  t308 = extract<15:8>(v2051)
  t309 = extract<63:56>(v2053)
  t310 = extract<55:48>(v2053)
  t311 = extract<47:40>(v2053)
  t312 = extract<39:32>(v2053)
  t313 = extract<31:24>(v2053)
  t314 = extract<23:16>(v2053)
  t315 = extract<15:8>(v2053)
  t316 = extract<63:56>(v2055)
  t317 = extract<55:48>(v2055)
  t318 = extract<47:40>(v2055)
  t319 = extract<39:32>(v2055)
  t320 = extract<31:24>(v2055)
  t321 = extract<23:16>(v2055)
  t322 = extract<15:8>(v2055)
  t323 = extract<63:56>(v2057)
  t324 = extract<55:48>(v2057)
  t325 = extract<47:40>(v2057)
  t326 = extract<39:32>(v2057)
  t327 = extract<31:24>(v2057)
  t328 = extract<23:16>(v2057)
  t329 = extract<15:8>(v2057)
  t330 = extract<63:56>(v2403)
  t331 = extract<55:48>(v2403)
  t332 = extract<47:40>(v2403)
  t333 = extract<39:32>(v2403)
  t334 = extract<31:24>(v2403)
  t335 = extract<23:16>(v2403)
  t336 = extract<15:8>(v2403)
  t337 = extract<63:56>(v2059)
  t338 = extract<55:48>(v2059)
  t339 = extract<47:40>(v2059)
  t340 = extract<39:32>(v2059)
  t341 = extract<31:24>(v2059)
  t342 = extract<23:16>(v2059)
  t343 = extract<15:8>(v2059)
  t344 = extract<63:56>(v2049)
  t345 = extract<55:48>(v2049)
  t346 = extract<47:40>(v2049)
  t347 = extract<39:32>(v2049)
  t348 = extract<31:24>(v2049)
  t349 = extract<23:16>(v2049)
  t350 = extract<15:8>(v2049)
  t351 = (v5314 - v5321)
  t352 = (extract<31:0>(v5338) & extract<31:0>(v5261))
  t353 = extract<63:56>(v5377)
  t354 = extract<55:48>(v5377)
  t355 = extract<47:40>(v5377)
  t356 = extract<39:32>(v5377)
  t357 = extract<31:24>(v5377)
  t358 = extract<23:16>(v5377)
  t359 = extract<15:8>(v5377)
  t360 = (v5678 - v5685)
  t361 = (0x1 & ((v5603 == 1) ? 0x1 : 0x0))
  t362 = zext<?>(v5699)
  t363 = (extract<31:0>(v5697) & v5700)
  t364 = extract<63:56>(v5704)
  t365 = extract<55:48>(v5704)
  t366 = extract<47:40>(v5704)
  t367 = extract<39:32>(v5704)
  t368 = extract<31:24>(v5703)
  t369 = extract<23:16>(v5703)
  t370 = extract<15:8>(v5703)
  t371 = extract<63:56>(v5775)
  t372 = extract<55:48>(v5775)
  t373 = extract<47:40>(v5775)
  t374 = extract<39:32>(v5775)
  t375 = extract<31:24>(v5775)
  t376 = extract<23:16>(v5775)
  t377 = extract<15:8>(v5775)
  t378 = extract<31:0>(v6601)
  t379 = (v6603 & 0x1)
  t380 = extract<63:56>(v6698)
  t381 = extract<55:48>(v6698)
  t382 = extract<47:40>(v6698)
  t383 = extract<39:32>(v6698)
  t384 = extract<31:24>(v6698)
  t385 = extract<23:16>(v6698)
  t386 = extract<15:8>(v6698)
  t387 = extract<63:56>(v6719)
  t388 = extract<55:48>(v6719)
  t389 = extract<47:40>(v6719)
  t390 = extract<39:32>(v6719)
  t391 = extract<31:24>(v6719)
  t392 = extract<23:16>(v6719)
  t393 = extract<15:8>(v6719)
  t394 = extract<31:0>(v4959)
  t395 = (v6777 & 0x7fffff)
  t396 = (v6792 & 0x3cf7e1)
  t397 = (v6795 + v6795)
  t398 = (0x3cf7e1 + extract<31:0>(v4959))
  t399 = (v6812 & 0x7fffff)
  t400 = -(v6803)
  t401 = extract<31:0>((v4959 + v6830))
  t402 = (v6838 + 0x3cf7e1)
  t403 = (v6841 & 0x7fffff)
  t404 = extract<31:0>(v6860)
  t405 = (v6867 & 0x7fffff)
  t406 = (extract<31:0>(v6882) & 0x9de6e)
  t407 = (v6850 - v6821)
  t408 = (v6821 - v6782)
  t409 = ((extract<31:0>(v6860) + 0x44ef37) + zext<?>(v6916))
  t410 = (v6922 - v6889)
  t411 = (v6933 - extract<31:0>(v6912))
  t412 = (v6942 & 0x7fffff)
  t413 = (v6922 & 0x7fffff)
  t414 = (extract<31:0>(v6992) & 0x285fd)
  t415 = (v6967 - v6975)
  t416 = (v6889 | extract<31:0>(v6912))
  t417 = (extract<31:0>(v7039) & extract<31:0>(v6912))
  t418 = (v7041 | extract<31:0>(v7022))
  t419 = (v7049 + v6999)
  t420 = (v6975 - v6870)
  t421 = (extract<31:0>(v6985) + zext<?>(v7068))
  t422 = (v7074 - v7057)
  t423 = (v7083 + 0x142fe)
  t424 = extract<31:0>(v7191)
  t425 = extract<31:0>((v7247 * 0x8))
  t426 = (extract<7:0>((v7247 * 0x8)) & 0x3f)
  t427 = zext<?>(v7306)
  t428 = extract<63:56>(v7351)
  t429 = extract<55:48>(v7351)
  t430 = extract<47:40>(v7351)
  t431 = extract<39:32>(v7351)
  t432 = extract<31:24>(v7351)
  t433 = extract<23:16>(v7351)
  t434 = extract<15:8>(v7351)
  t435 = extract<63:56>(v7343)
  t436 = extract<55:48>(v7343)
  t437 = extract<47:40>(v7343)
  t438 = extract<39:32>(v7343)
  t439 = extract<31:24>(v7343)
  t440 = extract<23:16>(v7343)
  t441 = extract<15:8>(v7343)
  t442 = extract<63:56>(v7443)
  t443 = extract<55:48>(v7443)
  t444 = extract<47:40>(v7443)
  t445 = extract<39:32>(v7443)
  t446 = extract<31:24>(v7443)
  t447 = extract<23:16>(v7443)
  t448 = extract<15:8>(v7443)
  t449 = extract<63:56>(v7495)
  t450 = extract<55:48>(v7495)
  t451 = extract<47:40>(v7495)
  t452 = extract<39:32>(v7495)
  t453 = extract<31:24>(v7495)
  t454 = extract<23:16>(v7495)
  t455 = extract<15:8>(v7495)
  t456 = extract<63:56>(v7650)
  t457 = extract<55:48>(v7650)
  t458 = extract<47:40>(v7650)
  t459 = extract<39:32>(v7650)
  t460 = extract<31:24>(v7650)
  t461 = extract<23:16>(v7650)
  t462 = extract<15:8>(v7650)
  t463 = extract<63:56>(v7754)
  t464 = extract<55:48>(v7754)
  t465 = extract<47:40>(v7754)
  t466 = extract<39:32>(v7754)
  t467 = extract<31:24>(v7754)
  t468 = extract<23:16>(v7754)
  t469 = extract<15:8>(v7754)
  t470 = extract<63:56>(v7836)
  t471 = extract<55:48>(v7836)
  t472 = extract<47:40>(v7836)
  t473 = extract<39:32>(v7836)
  t474 = extract<31:24>(v7836)
  t475 = extract<23:16>(v7836)
  t476 = extract<15:8>(v7836)
  t477 = extract<63:56>(v7900)
  t478 = extract<55:48>(v7900)
  t479 = extract<47:40>(v7900)
  t480 = extract<39:32>(v7900)
  t481 = extract<31:24>(v7900)
  t482 = extract<23:16>(v7900)
  t483 = extract<15:8>(v7900)
  t484 = extract<63:56>(v7955)
  t485 = extract<55:48>(v7955)
  t486 = extract<47:40>(v7955)
  t487 = extract<39:32>(v7955)
  t488 = extract<31:24>(v7955)
  t489 = extract<23:16>(v7955)
  t490 = extract<15:8>(v7955)
  t491 = extract<63:56>(v8142)
  t492 = extract<55:48>(v8142)
  t493 = extract<47:40>(v8142)
  t494 = extract<39:32>(v8142)
  t495 = extract<31:24>(v8142)
  t496 = extract<23:16>(v8142)
  t497 = extract<15:8>(v8142)
  t498 = extract<63:56>(v8150)
  t499 = extract<55:48>(v8150)
  t500 = extract<47:40>(v8150)
  t501 = extract<39:32>(v8150)
  t502 = extract<31:24>(v8150)
  t503 = extract<23:16>(v8150)
  t504 = extract<15:8>(v8150)
  t505 = extract<63:56>(v8182)
  t506 = extract<55:48>(v8182)
  t507 = extract<47:40>(v8182)
  t508 = extract<39:32>(v8182)
  t509 = extract<31:24>(v8182)
  t510 = extract<23:16>(v8182)
  t511 = extract<15:8>(v8182)
  t512 = extract<63:56>(v8180)
  t513 = extract<55:48>(v8180)
  t514 = extract<47:40>(v8180)
  t515 = extract<39:32>(v8180)
  t516 = extract<31:24>(v8180)
  t517 = extract<23:16>(v8180)
  t518 = extract<15:8>(v8180)
  t519 = extract<7:0>(v8360)
  t520 = (0x2 * extract<7:0>(v8360))
  t521 = (0x3 * extract<7:0>(v8360))
  t522 = (0x4 * extract<7:0>(v8360))
  t523 = (0x5 * extract<7:0>(v8360))
  t524 = (0x6 * extract<7:0>(v8360))
  t525 = (0x7 * extract<7:0>(v8360))
  t526 = (0x8 * extract<7:0>(v8360))
  t527 = (0x9 * extract<7:0>(v8360))
  t528 = (0xa * extract<7:0>(v8360))
  t529 = (0xb * extract<7:0>(v8360))
  t530 = (0xc * extract<7:0>(v8360))
  t531 = (0xd * extract<7:0>(v8360))
  t532 = (0xe * extract<7:0>(v8360))
  t533 = (0xf * extract<7:0>(v8360))
  t534 = (0x10 * extract<7:0>(v8360))
  t535 = (0x11 * extract<7:0>(v8360))
  t536 = (0x12 * extract<7:0>(v8360))
  t537 = (0x13 * extract<7:0>(v8360))
  t538 = (0x14 * extract<7:0>(v8360))
  t539 = (0x15 * extract<7:0>(v8360))
  t540 = (0x16 * extract<7:0>(v8360))
  t541 = (0x17 * extract<7:0>(v8360))
  t542 = (0x18 * extract<7:0>(v8360))
  t543 = (0x19 * extract<7:0>(v8360))
  t544 = (0x1a * extract<7:0>(v8360))
  t545 = (0x1b * extract<7:0>(v8360))
  t546 = (0x1c * extract<7:0>(v8360))
  t547 = (0x1d * extract<7:0>(v8360))
  t548 = (0x1e * extract<7:0>(v8360))
  t549 = (0x1f * extract<7:0>(v8360))
  t550 = (0x20 * extract<7:0>(v8360))
  t551 = (0x21 * extract<7:0>(v8360))
  t552 = (0x22 * extract<7:0>(v8360))
  t553 = (0x23 * extract<7:0>(v8360))
  t554 = (0x24 * extract<7:0>(v8360))
  t555 = (0x25 * extract<7:0>(v8360))
  t556 = (0x26 * extract<7:0>(v8360))
  t557 = (0x27 * extract<7:0>(v8360))
  t558 = (0x28 * extract<7:0>(v8360))
  t559 = (0x29 * extract<7:0>(v8360))
  t560 = (0x2a * extract<7:0>(v8360))
  t561 = (0x2b * extract<7:0>(v8360))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14230c134: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14182ef30: mov rbp, rsp
    rbp = v2783;

    // 0x14182ef3a: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14182ef42: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2744;

    // 0x14182ef71: mov rdi, rdx
    rdi = v2851;

    // 0x14182ef8c: mov rsi, rax
    rsi = v2805;

    // 0x14182efa6: imul rsi, rdi
    rsi = v2908;

    // 0x14182efdf: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14182f019: mov rbx, rcx
    rbx = v2994;

    // 0x14182f01f: mov r8, rcx
    r8 = v2994;

    // 0x14182f022: mov r10, rcx
    r10 = v2994;

    // 0x14182f037: mov rsi, rdx
    rsi = v3098;

    // 0x14182f045: mov r11, r8
    r11 = v3091;

    // 0x14182f04c: mov r8, rdi
    r8 = v3111;

    // 0x14182f05a: mov r14, rbx
    r14 = v3062;

    // 0x14182f061: add r8, rcx
    r8 = v3137;

    // 0x14182f064: mov rax, r8
    rax = v3154;

    // 0x14182f067: add r8, rsi
    r8 = v3104;

    // 0x14182f06a: mov rbx, r8
    rbx = v3164;

    // 0x14182f084: add rdx, rdi
    rdx = v3182;

    // 0x14182f087: sub rsi, r14
    rsi = v3180;

    // 0x14182f08a: add rdx, rsi
    rdx = v3204;

    // 0x14182f09c: add rsi, rdx
    rsi = v3212;

    // 0x14182f0ac: mov r10, rbx
    r10 = v3172;

    // 0x14182f0c2: mov rax, r13
    rax = v3293;

    // 0x14182f0de: mov r8, rdi
    r8 = v3321;

    // 0x14182f0e1: xor r8, rdx
    r8 = v3323;

    // 0x14182f0e8: mov rcx, r8
    rcx = v3334;

    // 0x14182f0ef: mov rsi, r8
    rsi = v3334;

    // 0x14182f10a: mov r11, rdi
    r11 = v3321;

    // 0x14182f10d: xor r11, r8
    r11 = v3374;

    // 0x14182f114: mov rcx, r11
    rcx = v3385;

    // 0x14182f11b: mov rdx, r11
    rdx = v3385;

    // 0x14182f139: mov rax, rdi
    rax = v3321;

    // 0x14182f13c: xor rax, r8
    rax = v3432;

    // 0x14182f143: mov rcx, rax
    rcx = v3443;

    // 0x14182f14a: mov r11, rax
    r11 = v3443;

    // 0x14182f190: xor rdi, rax
    rdi = v3531;

    // 0x14182f197: mov rcx, rdi
    rcx = v3540;

    // 0x14182f19e: mov rsi, rdi
    rsi = v3540;

    // 0x14182f205: mov rsi, rcx
    rsi = v3658;

    // 0x14182f21c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2673;

    // 0x14182f220: mov rcx, qword ptr [rcx + 0xc0]
    rcx = v2390;

    // 0x14182f242: mov rcx, rdi
    rcx = v3713;

    // 0x14182f255: mov rax, rbx
    rax = v3172;

    // 0x14182f26a: mov rdx, rcx
    rdx = v3741;

    // 0x14182f2df: mov rdx, rsi
    rdx = v3974;

    // 0x14182f2e9: mov rcx, rdx
    rcx = v3992;

    // 0x14182f2f0: mov r10, rdx
    r10 = v3992;

    // 0x14182f307: mov r11, rsi
    r11 = v3974;

    // 0x14182f311: mov rcx, r11
    rcx = v4039;

    // 0x14182f318: mov rdx, r11
    rdx = v4039;

    // 0x14182f34d: mov rdi, rsi
    rdi = v3974;

    // 0x14182f357: mov rcx, rdi
    rcx = v4117;

    // 0x14182f35e: mov r10, rdi
    r10 = v4117;

    // 0x14182f398: mov rcx, rsi
    rcx = v4189;

    // 0x14182f39f: mov rdi, rsi
    rdi = v4189;

    // 0x14182f3df: mov rcx, rax
    rcx = v4286;

    // 0x14182f3fb: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3039;

    // 0x14182f403: add rax, rdx
    rax = v4324;

    // 0x14182f406: mov r12, qword ptr [rbp - 0x38]
    r12 = v3091;

    // 0x14182f411: mov rcx, r8
    rcx = v4348;

    // 0x14182f418: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3062;

    // 0x14182f423: mov r9, rbx
    r9 = v4363;

    // 0x14182f435: add r9, rsi
    r9 = v4376;

    // 0x14182f438: mov rdi, r9
    rdi = v4391;

    // 0x14182f43b: add r9, rcx
    r9 = v4354;

    // 0x14182f43e: imul rax, qword ptr [rbp - 0x20]
    rax = v4338;

    // 0x14182f477: mov rcx, r9
    rcx = v4401;

    // 0x14182f500: mov r11, r15
    r11 = v4431;

    // 0x14182f57d: mov r12, qword ptr [rbp - 0x70]
    r12 = v2807;

    // 0x14182f58b: mov r10, rcx
    r10 = v4910;

    // 0x14182f592: mov r11, qword ptr [rbp - 0x30]
    r11 = v2673;

    // 0x14182f596: mov rbx, qword ptr [r11 + 0x88]
    rbx = v2058;

    // 0x14182f5a7: mov rdi, rbx
    rdi = v4959;

    // 0x14182f5aa: xor rdi, rsi
    rdi = t1;

    // 0x14182f5ad: imul rdi, rsi
    rdi = t2;

    // 0x14182f5b1: mov rcx, rdi
    rcx = v4972;

    // 0x14182f5b4: shr rcx, 0x3c
    rcx = t3;

    // 0x14182f5b8: mov rdx, rdi
    rdx = v4972;

    // 0x14182f5bb: shr rdx, 0x20
    rdx = t4;

    // 0x14182f5bf: shr rdx, cl
    rdx = t5;

    // 0x14182f5cf: xor rdx, rdi
    rdx = t6;

    // 0x14182f5d2: imul rdx, rsi
    rdx = t7;

    // 0x14182f5e0: mov rdi, rbx
    rdi = v4959;

    // 0x14182f5e3: xor rdi, rsi
    rdi = t8;

    // 0x14182f5e6: imul rdi, rsi
    rdi = t9;

    // 0x14182f5ea: mov rcx, rdi
    rcx = v5033;

    // 0x14182f5ed: shr rcx, 0x3c
    rcx = t10;

    // 0x14182f5f1: mov rax, rdi
    rax = v5033;

    // 0x14182f5f4: shr rax, 0x20
    rax = t11;

    // 0x14182f5f8: shr rax, cl
    rax = t12;

    // 0x14182f5fb: xor rax, rdi
    rax = t13;

    // 0x14182f5fe: imul rax, rsi
    rax = t14;

    // 0x14182f602: xor rdx, rax
    rdx = t15;

    // 0x14182f60f: mov r9, rbx
    r9 = v4959;

    // 0x14182f612: xor r9, r8
    r9 = t16;

    // 0x14182f615: imul r9, r8
    r9 = t17;

    // 0x14182f619: mov rcx, r9
    rcx = v5091;

    // 0x14182f61c: shr rcx, 0x3c
    rcx = t18;

    // 0x14182f620: mov rdi, r9
    rdi = v5091;

    // 0x14182f623: shr rdi, 0x20
    rdi = t19;

    // 0x14182f627: shr rdi, cl
    rdi = t20;

    // 0x14182f634: add rsi, rdx
    rsi = t21;

    // 0x14182f637: xor rdi, r9
    rdi = t22;

    // 0x14182f63a: imul rdi, r8
    rdi = t23;

    // 0x14182f63e: xor rdi, rax
    rdi = t24;

    // 0x14182f64b: mov r8, rbx
    r8 = v4959;

    // 0x14182f64e: xor r8, rdx
    r8 = t25;

    // 0x14182f651: imul r8, rdx
    r8 = t26;

    // 0x14182f655: mov rcx, r8
    rcx = v5159;

    // 0x14182f658: shr rcx, 0x3c
    rcx = t27;

    // 0x14182f65c: mov r9, r8
    r9 = v5159;

    // 0x14182f65f: shr r9, 0x20
    r9 = t28;

    // 0x14182f663: shr r9, cl
    r9 = t29;

    // 0x14182f670: xor rcx, rdi
    rcx = t30;

    // 0x14182f673: xor r9, r8
    r9 = t31;

    // 0x14182f676: imul r9, rdx
    r9 = t32;

    // 0x14182f67a: xor r9, rax
    r9 = t33;

    // 0x14182f687: xor rdi, r9
    rdi = t34;

    // 0x14182f68a: imul r15, qword ptr [rbp - 0x20]
    r15 = v5003;

    // 0x14182f69b: or rdi, rcx
    rdi = t35;

    // 0x14182f69e: sete dl
    rdx = t36;

    // 0x14182f6ab: mov r8, rbx
    r8 = v4959;

    // 0x14182f6ae: xor r8, rdi
    r8 = t37;

    // 0x14182f6b1: imul r8, rdi
    r8 = t38;

    // 0x14182f6b5: mov rcx, r8
    rcx = v5274;

    // 0x14182f6b8: shr rcx, 0x3c
    rcx = t39;

    // 0x14182f6bc: mov r9, r8
    r9 = v5274;

    // 0x14182f6bf: shr r9, 0x20
    r9 = t40;

    // 0x14182f6c3: shr r9, cl
    r9 = t41;

    // 0x14182f6c6: xor r9, r8
    r9 = t42;

    // 0x14182f6c9: imul r9, rdi
    r9 = t43;

    // 0x14182f6cd: xor r9, rax
    r9 = t44;

    // 0x14182f6df: sete al
    rax = t45;

    // 0x14182f6e2: and eax, edx
    rax = t46;

    // 0x14182f6e4: imul rax, rsi
    rax = t47;

    // 0x14182f6fb: mov rcx, qword ptr [r11 + 0x170]
    rcx = v2049;

    // 0x14182f70c: mov rsi, rcx
    rsi = v5371;

    // 0x14182f70f: mov r11, rcx
    r11 = v5371;

    // 0x14182f712: xor rsi, rdx
    rsi = t48;

    // 0x14182f715: imul rsi, rdx
    rsi = t49;

    // 0x14182f719: mov rcx, rsi
    rcx = v5386;

    // 0x14182f71c: shr rcx, 0x3c
    rcx = t50;

    // 0x14182f720: mov r9, rsi
    r9 = v5386;

    // 0x14182f723: shr r9, 0x20
    r9 = t51;

    // 0x14182f727: shr r9, cl
    r9 = t52;

    // 0x14182f72a: xor r9, rsi
    r9 = t53;

    // 0x14182f737: mov r10, r11
    r10 = v5377;

    // 0x14182f73a: xor r10, r8
    r10 = t54;

    // 0x14182f73d: imul r10, r8
    r10 = t55;

    // 0x14182f741: mov rcx, r10
    rcx = v5433;

    // 0x14182f744: shr rcx, 0x3c
    rcx = t56;

    // 0x14182f748: mov rsi, r10
    rsi = v5433;

    // 0x14182f74b: shr rsi, 0x20
    rsi = t57;

    // 0x14182f74f: shr rsi, cl
    rsi = t58;

    // 0x14182f752: imul r9, rdx
    r9 = t59;

    // 0x14182f756: xor rsi, r10
    rsi = t60;

    // 0x14182f759: imul rsi, r8
    rsi = t61;

    // 0x14182f75d: xor rsi, r9
    rsi = t62;

    // 0x14182f76a: mov r8, r11
    r8 = v5377;

    // 0x14182f76d: xor r8, rdx
    r8 = t63;

    // 0x14182f770: imul r8, rdx
    r8 = t64;

    // 0x14182f774: mov rcx, r8
    rcx = v5495;

    // 0x14182f777: shr rcx, 0x3c
    rcx = t65;

    // 0x14182f77b: mov r10, r8
    r10 = v5495;

    // 0x14182f77e: shr r10, 0x20
    r10 = t66;

    // 0x14182f782: shr r10, cl
    r10 = t67;

    // 0x14182f78f: xor rcx, rsi
    rcx = t68;

    // 0x14182f792: xor r10, r8
    r10 = t69;

    // 0x14182f795: imul r10, rdx
    r10 = t70;

    // 0x14182f799: xor r10, r9
    r10 = t71;

    // 0x14182f7a6: xor rdx, r10
    rdx = t72;

    // 0x14182f7c0: mov r10, r13
    r10 = v5582;

    // 0x14182f7c3: sub r10, rax
    r10 = t73;

    // 0x14182f7c6: imul r10, rsi
    r10 = v5586;

    // 0x14182f7ca: or rdx, rcx
    rdx = t74;

    // 0x14182f7cd: sete dl
    rdx = t75;

    // 0x14182f7da: mov r8, r11
    r8 = v5377;

    // 0x14182f7dd: mov r15, r11
    r15 = v5377;

    // 0x14182f7e4: xor r8, rsi
    r8 = t76;

    // 0x14182f7e7: imul r8, rsi
    r8 = t77;

    // 0x14182f7eb: mov rcx, r8
    rcx = v5631;

    // 0x14182f7ee: shr rcx, 0x3c
    rcx = t78;

    // 0x14182f7f2: mov r11, r8
    r11 = v5631;

    // 0x14182f7f5: shr r11, 0x20
    r11 = t79;

    // 0x14182f7f9: shr r11, cl
    r11 = t80;

    // 0x14182f7fc: xor r11, r8
    r11 = t81;

    // 0x14182f7ff: imul r11, rsi
    r11 = t82;

    // 0x14182f803: and dil, dl
    rdi = t83;

    // 0x14182f806: xor r11, r9
    r11 = t84;

    // 0x14182f81b: sete dl
    rdx = t85;

    // 0x14182f81e: movzx ecx, dil
    rcx = t86;

    // 0x14182f822: and edx, ecx
    rdx = t87;

    // 0x14182f824: mov rdi, rdx
    rdi = v5704;

    // 0x14182f838: mov rsi, r15
    rsi = v5611;

    // 0x14182f83b: xor rsi, rdx
    rsi = t88;

    // 0x14182f83e: imul rsi, rdx
    rsi = t89;

    // 0x14182f842: mov rcx, rsi
    rcx = v5735;

    // 0x14182f845: shr rcx, 0x3c
    rcx = t90;

    // 0x14182f849: mov r8, rsi
    r8 = v5735;

    // 0x14182f84c: shr r8, 0x20
    r8 = t91;

    // 0x14182f850: shr r8, cl
    r8 = t92;

    // 0x14182f853: xor r8, rsi
    r8 = t93;

    // 0x14182f856: imul r8, rdx
    r8 = t94;

    // 0x14182f85a: xor r8, r9
    r8 = t95;

    // 0x14182f861: add r10, rax
    r10 = t96;

    // 0x14182f864: mov rcx, r8
    rcx = v5775;

    // 0x14182f867: sub rcx, r10
    rcx = t97;

    // 0x14182f874: add rax, rcx
    rax = t98;

    // 0x14182f877: imul rax, rdi
    rax = t99;

    // 0x14182f885: mov r8, qword ptr [rbp - 0x78]
    r8 = v2994;

    // 0x14182f889: mov rdi, r8
    rdi = v5827;

    // 0x14182f88c: xor rdi, rdx
    rdi = v5825;

    // 0x14182f893: mov rcx, rdi
    rcx = v5838;

    // 0x14182f89a: mov rsi, rdi
    rsi = v5838;

    // 0x14182f8a4: add rax, r10
    rax = t100;

    // 0x14182f8b8: mov rdi, r8
    rdi = v5827;

    // 0x14182f8bb: xor rdi, rdx
    rdi = v5886;

    // 0x14182f8c2: mov rcx, rdi
    rcx = v5897;

    // 0x14182f8c9: mov r9, rdi
    r9 = v5897;

    // 0x14182f8f4: mov rdi, r8
    rdi = v5827;

    // 0x14182f8f7: mov r10, r8
    r10 = v5827;

    // 0x14182f8fa: xor rdi, rsi
    rdi = v5953;

    // 0x14182f901: mov rcx, rdi
    rcx = v5966;

    // 0x14182f908: mov r8, rdi
    r8 = v5966;

    // 0x14182f937: mov r8, qword ptr [rbp - 0x28]
    r8 = v2851;

    // 0x14182f948: sub rdi, rax
    rdi = t101;

    // 0x14182f956: imul rdi, rsi
    rdi = v6048;

    // 0x14182f96d: mov r8, r10
    r8 = v5957;

    // 0x14182f970: mov r14, r10
    r14 = v5957;

    // 0x14182f973: xor r8, rsi
    r8 = v6089;

    // 0x14182f97a: mov rcx, r8
    rcx = v6102;

    // 0x14182f981: mov r10, r8
    r10 = v6102;

    // 0x14182f9a8: mov r11, rsi
    r11 = v6166;

    // 0x14182f9b5: mov r8, r14
    r8 = v6093;

    // 0x14182f9b8: xor r8, rsi
    r8 = v6170;

    // 0x14182f9bf: mov rcx, r8
    rcx = v6181;

    // 0x14182f9c6: mov r10, r8
    r10 = v6181;

    // 0x14182f9d6: mov r14, r11
    r14 = v6212;

    // 0x14182f9e3: sub r10, rax
    r10 = t102;

    // 0x14182f9e6: sub r10, rdi
    r10 = t103;

    // 0x14182f9f3: add r9, r10
    r9 = t104;

    // 0x14182fa00: mov r10, rbx
    r10 = v4959;

    // 0x14182fa03: xor r10, rsi
    r10 = t105;

    // 0x14182fa06: imul r10, rsi
    r10 = t106;

    // 0x14182fa0a: mov rcx, r10
    rcx = v6276;

    // 0x14182fa0d: shr rcx, 0x3c
    rcx = t107;

    // 0x14182fa11: mov r8, r10
    r8 = v6276;

    // 0x14182fa14: shr r8, 0x20
    r8 = t108;

    // 0x14182fa18: shr r8, cl
    r8 = t109;

    // 0x14182fa25: mov r15, rbx
    r15 = v4959;

    // 0x14182fa28: xor r15, r11
    r15 = t110;

    // 0x14182fa2b: imul r15, r11
    r15 = t111;

    // 0x14182fa2f: mov rcx, r15
    rcx = v6316;

    // 0x14182fa32: shr rcx, 0x3c
    rcx = t112;

    // 0x14182fa36: mov rdx, r15
    rdx = v6316;

    // 0x14182fa39: shr rdx, 0x20
    rdx = t113;

    // 0x14182fa3d: shr rdx, cl
    rdx = t114;

    // 0x14182fa40: xor r8, r10
    r8 = t115;

    // 0x14182fa43: imul r8, rsi
    r8 = t116;

    // 0x14182fa47: xor rdx, r15
    rdx = t117;

    // 0x14182fa4a: imul rdx, r11
    rdx = t118;

    // 0x14182fa4e: xor r8, rdx
    r8 = t119;

    // 0x14182fa5b: xor rsi, r8
    rsi = t120;

    // 0x14182fa68: mov r10, rbx
    r10 = v4959;

    // 0x14182fa6b: xor r10, r8
    r10 = t121;

    // 0x14182fa6e: imul r10, r8
    r10 = t122;

    // 0x14182fa72: mov rcx, r10
    rcx = v6394;

    // 0x14182fa75: shr rcx, 0x3c
    rcx = t123;

    // 0x14182fa79: mov r11, r10
    r11 = v6394;

    // 0x14182fa7c: shr r11, 0x20
    r11 = t124;

    // 0x14182fa80: shr r11, cl
    r11 = t125;

    // 0x14182fa83: xor r11, r10
    r11 = t126;

    // 0x14182fa86: imul r11, r8
    r11 = t127;

    // 0x14182fa8a: xor r11, rdx
    r11 = t128;

    // 0x14182fa97: xor r8, r11
    r8 = t129;

    // 0x14182faa4: mov r11, rbx
    r11 = v4959;

    // 0x14182faa7: xor r11, r10
    r11 = t130;

    // 0x14182faaa: imul r11, r10
    r11 = t131;

    // 0x14182faae: mov rcx, r11
    rcx = v6461;

    // 0x14182fab1: shr rcx, 0x3c
    rcx = t132;

    // 0x14182fab5: mov r15, r11
    r15 = v6461;

    // 0x14182fab8: shr r15, 0x20
    r15 = t133;

    // 0x14182fabc: shr r15, cl
    r15 = t134;

    // 0x14182fabf: or r8, rsi
    r8 = t135;

    // 0x14182fac2: xor r15, r11
    r15 = t136;

    // 0x14182fac5: imul r15, r10
    r15 = t137;

    // 0x14182fac9: xor r15, rdx
    r15 = t138;

    // 0x14182fad6: xor rdx, r15
    rdx = t139;

    // 0x14182fae4: mov r15, qword ptr [rbp - 0x20]
    r15 = v2981;

    // 0x14182faee: lea r11, [rax + rdi]
    r11 = t140;

    // 0x14182faf2: add r11, r9
    r11 = v6550;

    // 0x14182faff: sub rcx, r11
    rcx = t141;

    // 0x14182fb0a: imul rcx, rsi
    rcx = v6562;

    // 0x14182fb11: or rdx, r8
    rdx = t142;

    // 0x14182fb14: sete r10b
    r10 = t143;

    // 0x14182fb18: or r10d, dword ptr [rbp - 0x50]
    r10 = t144;

    // 0x14182fb1c: and r10d, r15d
    r10 = t145;

    // 0x14182fb1f: add r11, rcx
    r11 = t146;

    // 0x14182fb2c: sub rdx, r11
    rdx = t147;

    // 0x14182fb2f: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2673;

    // 0x14182fb33: mov r8, qword ptr [rsi]
    r8 = v2710;

    // 0x14182fb3a: add rax, r8
    rax = t148;

    // 0x14182fb3d: add rax, rdi
    rax = t149;

    // 0x14182fb40: add rax, r9
    rax = v6660;

    // 0x14182fb43: add rax, rcx
    rax = t150;

    // 0x14182fb50: add rcx, rax
    rcx = t151;

    // 0x14182fb53: imul rdx, r10
    rdx = t152;

    // 0x14182fb57: add rcx, rdx
    rcx = t153;

    // 0x14182fb61: mov r12, qword ptr [rsi + 8]
    r12 = v2048;

    // 0x14182fb65: mov rcx, qword ptr [rsi + 0x50]
    rcx = v2054;

    // 0x14182fb69: sub r12, rcx
    r12 = t154;

    // 0x14182fb70: mov al, byte ptr [rbp - 0x60]
    rax = t155;

    // 0x14182fb73: or al, byte ptr [rbp - 0x18]
    rax = t156;

    // 0x14182fb7e: or r9, r14
    r9 = v6219;

    // 0x14182fb85: add r12, rcx
    r12 = v6719;

    // 0x14182fb88: mov r11d, ebx
    r11 = t157;

    // 0x14182fb90: and r11d, esi
    r11 = t158;

    // 0x14182fb98: mov ecx, ebx
    rcx = t159;

    // 0x14182fb9a: and ecx, eax
    rcx = t160;

    // 0x14182fb9c: add ecx, ecx
    rcx = t161;

    // 0x14182fb9e: add eax, ebx
    rax = t162;

    // 0x14182fba0: and eax, esi
    rax = t163;

    // 0x14182fba2: neg ecx
    rcx = t164;

    // 0x14182fba4: lea r15d, [rbx + rcx]
    r15 = t165;

    // 0x14182fba8: add r15d, 0x3cf7e1
    r15 = t166;

    // 0x14182fbaf: and r15d, esi
    r15 = t167;

    // 0x14182fbb2: mov rdx, rbx
    rdx = v4959;

    // 0x14182fbb5: shr rdx, 0x17
    rdx = t168;

    // 0x14182fbb9: mov edi, edx
    rdi = t169;

    // 0x14182fbbb: and edi, esi
    rdi = t170;

    // 0x14182fbc3: mov r8, rbx
    r8 = v4959;

    // 0x14182fbc6: shr r8, 0x16
    r8 = t171;

    // 0x14182fbca: and r8d, 0x9de6e
    r8 = t172;

    // 0x14182fbd6: seta cl
    rcx = t173;

    // 0x14182fbdc: adc edx, 0x44ef37
    rdx = t174;

    // 0x14182fbe2: mov eax, edx
    rax = t174;

    // 0x14182fbe4: sub eax, r8d
    rax = t175;

    // 0x14182fbe7: sub eax, ecx
    rax = t176;

    // 0x14182fbe9: mov esi, eax
    rsi = t176;

    // 0x14182fbeb: shl rax, 0x17
    rax = t177;

    // 0x14182fbef: or r15, rax
    r15 = t178;

    // 0x14182fbf2: and esi, r14d
    rsi = t179;

    // 0x14182fbf5: and edx, r14d
    rdx = t180;

    // 0x14182fbf8: mov r11, rbx
    r11 = v4959;

    // 0x14182fbfb: shr r11, 0x2e
    r11 = t181;

    // 0x14182fbff: shr rbx, 0x2d
    rbx = t182;

    // 0x14182fc03: and ebx, 0x285fd
    rbx = t183;

    // 0x14182fc0d: seta al
    rax = t184;

    // 0x14182fc12: or r8d, ecx
    r8 = t185;

    // 0x14182fc15: sete sil
    rsi = t186;

    // 0x14182fc19: and esi, ecx
    rsi = t187;

    // 0x14182fc1b: or esi, eax
    rsi = t188;

    // 0x14182fc1d: add esi, ebx
    rsi = t189;

    // 0x14182fc21: adc r11d, 0
    r11 = t190;

    // 0x14182fc25: sub r11d, esi
    r11 = t191;

    // 0x14182fc32: and r15, rax
    r15 = t192;

    // 0x14182fc35: add r11d, 0x142fe
    r11 = t193;

    // 0x14182fc3c: shl r11, 0x2e
    r11 = t194;

    // 0x14182fc40: or r15, r11
    r15 = t195;

    // 0x14182fc43: sub r15, r12
    r15 = t196;

    // 0x14182fc46: imul r15, qword ptr [rbp - 0x28]
    r15 = v7124;

    // 0x14182fc4b: add r15, r12
    r15 = t197;

    // 0x14182fc4e: mov rax, qword ptr [rbp - 0xb8]
    rax = v3604;

    // 0x14182fc5c: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4266;

    // 0x14182fc71: seta sil
    rsi = t198;

    // 0x14182fc75: mov r12, qword ptr [rbp - 0x30]
    r12 = v2673;

    // 0x14182fc79: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14182fc7e: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x14182fc86: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2729;

    // 0x14182fc92: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v2931;

    // 0x14182fc99: mov r11, qword ptr [rbp - 0x58]
    r11 = v4409;

    // 0x14182fc9d: mov r14, qword ptr [rbp - 0xa8]
    r14 = v5228;

    // 0x14182fcad: mov ecx, esi
    rcx = t199;

    // 0x14182fcaf: sbb cl, 0
    rcx = t200;

    // 0x14182fcb2: lea edi, [rcx*8]
    rdi = t201;

    // 0x14182fcb9: or dil, bl
    rdi = t202;

    // 0x14182fcbf: seta cl
    rcx = t200;

    // 0x14182fcd3: and dil, 0x3f
    rdi = t203;

    // 0x14182fcd7: shl cl, 6
    rcx = t200;

    // 0x14182fcda: sub dil, cl
    rdi = t203;

    // 0x14182fcdd: movzx ecx, dil
    rcx = t204;

    // 0x14182fce1: or rcx, rsi
    rcx = v7308;

    // 0x14182fce4: add rcx, qword ptr [rbp - 0xd0]
    rcx = v7310;

    // 0x14182fcf5: imul rsi, rcx
    rsi = t205;

    // 0x14182fcf9: sub rsi, r15
    rsi = t206;

    // 0x14182fcfc: imul rsi, r10
    rsi = t207;

    // 0x14182fd00: add rsi, r15
    rsi = t208;

    // 0x14182fd03: mov r15, qword ptr [rbp - 0x88]
    r15 = v6698;

    // 0x14182fd1d: mov r11, qword ptr [rbp - 0x70]
    r11 = v2807;

    // 0x14182fd24: sub rax, rcx
    rax = t209;

    // 0x14182fd31: add rsi, rax
    rsi = t210;

    // 0x14182fd34: mov al, byte ptr [rbp - 0x18]
    rax = t211;

    // 0x14182fd37: or al, byte ptr [rbp - 3]
    rax = t211;

    // 0x14182fd40: or rax, r10
    rax = v6612;

    // 0x14182fd43: imul rax, rsi
    rax = t212;

    // 0x14182fd54: add rsi, rax
    rsi = t213;

    // 0x14182fd69: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6719;

    // 0x14182fd6d: sub rax, rsi
    rax = t214;

    // 0x14182fd7a: add rcx, rax
    rcx = t215;

    // 0x14182fd7d: imul rcx, r10
    rcx = t216;

    // 0x14182fd81: add rcx, rsi
    rcx = t217;

    // 0x14182fda9: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3713;

    // 0x14182fdba: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2994;

    // 0x14182fdbe: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4910;

    // 0x14182fdd0: sub rsi, r9
    rsi = v7588;

    // 0x14182fdd6: add rsi, rax
    rsi = v7596;

    // 0x14182fdd9: lea rax, [r9 + rdi]
    rax = v7567;

    // 0x14182fddd: sub rcx, r9
    rcx = v7569;

    // 0x14182fde0: mov r14, qword ptr [rbp - 0x28]
    r14 = v6570;

    // 0x14182fde4: imul rsi, r14
    rsi = v7606;

    // 0x14182fdee: imul rcx, r10
    rcx = t218;

    // 0x14182fdf2: add rcx, rax
    rcx = t219;

    // 0x14182fdfd: mov rdi, qword ptr [rbp - 0x60]
    rdi = v7199;

    // 0x14182fe01: sub rdx, rdi
    rdx = t220;

    // 0x14182fe04: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5569;

    // 0x14182fe08: mov r8, qword ptr [rbp - 0xa0]
    r8 = v5704;

    // 0x14182fe0f: or rsi, r8
    rsi = t221;

    // 0x14182fe19: imul r13, rsi
    r13 = t222;

    // 0x14182fe27: add rax, r13
    rax = t223;

    // 0x14182fe2a: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6056;

    // 0x14182fe31: imul rax, rcx
    rax = v7704;

    // 0x14182fe35: or rcx, r14
    rcx = v7712;

    // 0x14182fe38: mov rbx, qword ptr [rbp - 0x90]
    rbx = v6219;

    // 0x14182fe3f: or rcx, rbx
    rcx = v7718;

    // 0x14182fe42: or rcx, rsi
    rcx = t224;

    // 0x14182fe45: mov r9, rsi
    r9 = v7683;

    // 0x14182fe48: or rcx, r10
    rcx = t225;

    // 0x14182fe4b: imul rcx, rdx
    rcx = t226;

    // 0x14182fe4f: add rcx, rdi
    rcx = t227;

    // 0x14182fe67: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5377;

    // 0x14182fe6b: sub rcx, rdi
    rcx = t228;

    // 0x14182fe78: add rdx, rcx
    rdx = t229;

    // 0x14182fe7b: imul rdx, r14
    rdx = v7794;

    // 0x14182fe7f: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3658;

    // 0x14182fe86: sub rsi, rdi
    rsi = t230;

    // 0x14182fe89: sub rsi, rdx
    rsi = t231;

    // 0x14182fe8c: imul rsi, r10
    rsi = t232;

    // 0x14182fe90: add rsi, rdx
    rsi = t233;

    // 0x14182fe93: add rsi, rdi
    rsi = t234;

    // 0x14182feab: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6639;

    // 0x14182feaf: mov rdx, rdi
    rdx = v7864;

    // 0x14182fecf: imul rsi, r10
    rsi = t235;

    // 0x14182fed3: add rdx, rsi
    rdx = t236;

    // 0x14182fee8: add rcx, qword ptr [rbp - 0x10]
    rcx = t237;

    // 0x14182feec: imul rcx, r8
    rcx = t238;

    // 0x14182fef0: mov r8, qword ptr [rbp - 0x80]
    r8 = v3690;

    // 0x14182fef4: mov rsi, rdi
    rsi = v7864;

    // 0x14182ff07: add rdx, rcx
    rdx = t239;

    // 0x14182ff1c: imul rcx, r9
    rcx = t240;

    // 0x14182ff20: sub r13, rax
    r13 = t241;

    // 0x14182ff2d: add rdx, r13
    rdx = t242;

    // 0x14182ff34: sub r13, rdx
    r13 = v7980;

    // 0x14182ff41: add rsi, r13
    rsi = t243;

    // 0x14182ff44: imul rsi, r14
    rsi = v8012;

    // 0x14182ff48: sub r13, rsi
    r13 = t244;

    // 0x14182ff55: add rdi, r13
    rdi = t245;

    // 0x14182ff58: imul rdi, r10
    rdi = t246;

    // 0x14182ff5c: add rcx, r8
    rcx = t247;

    // 0x14182ff5f: add rcx, rax
    rcx = t248;

    // 0x14182ff62: add rcx, rdx
    rcx = v8054;

    // 0x14182ff65: add rcx, rsi
    rcx = t249;

    // 0x14182ff68: add rcx, rdi
    rcx = t250;

    // 0x14182ff75: add rax, rcx
    rax = t251;

    // 0x14182ff78: add rax, r15
    rax = t252;

    // 0x14182ff82: pop rbp
    rbp = v2057;

    // 0x140456a82: mov rsp, r12
    rsp = v7193;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7343;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7443;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7495;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7650;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7754;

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
    rdx = v7836;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0cbf: mov rbx, r8
    rbx = v8136;

    // 0x1401b0cc2: mov rsi, rdx
    rsi = v8186;

    // 0x1401b0cc5: mov rdi, rcx
    rdi = v8130;

    // 0x1401b0cd2: mov rdx, rcx
    rdx = v8130;

    // 0x1401b0cd5: imul rdx, rax
    rdx = t253;

    // 0x1401b0cd9: mov r14, rdx
    r14 = v8274;

    // 0x1401b0cdc: shr r14, 0x20
    r14 = t254;

    // 0x1401b0ce0: mov rcx, rdx
    rcx = v8274;

    // 0x1401b0ce3: shr rcx, 0x3c
    rcx = t255;

    // 0x1401b0ce7: shr r14, cl
    r14 = t256;

    // 0x1401b0cea: xor r14, rdx
    r14 = t257;

    // 0x1401b0ced: imul r14, rax
    r14 = t258;

    // 0x1401b0cf1: xor r14, rdi
    r14 = t259;

    // 0x1401b0cfe: imul rax, r14
    rax = t260;

    // 0x1401b0d0c: xor rcx, rdi
    rcx = t261;

    // 0x1401b0d0f: xor rcx, rax
    rcx = t262;

    // 0x1401b0d1c: imul rax, r14
    rax = t263;

    // 0x1401b0d2a: xor r8, rax
    r8 = t264;

    // 0x1401b0d37: imul rax, r14
    rax = t265;

    // 0x1401b0d42: sub r9, rax
    r9 = t266;

    // 0x1401b0d45: xor edx, edx
    rdx = 0x0;

    // 0x1401b0d47: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t267;
    *(uint8_t*)0x7fff001fee4e = t268;
    *(uint8_t*)0x7fff001fee4d = t269;
    *(uint8_t*)0x7fff001fee4c = t270;
    *(uint8_t*)0x7fff001fee4b = t271;
    *(uint8_t*)0x7fff001fee4a = t272;
    *(uint8_t*)0x7fff001fee49 = t273;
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
    *(uint8_t*)0x7fff001fee77 = t274;
    *(uint8_t*)0x7fff001fee76 = t275;
    *(uint8_t*)0x7fff001fee75 = t276;
    *(uint8_t*)0x7fff001fee74 = t277;
    *(uint8_t*)0x7fff001fee73 = t278;
    *(uint8_t*)0x7fff001fee72 = t279;
    *(uint8_t*)0x7fff001fee71 = t280;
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
    *(uint8_t*)0x7fff001fee97 = t281;
    *(uint8_t*)0x7fff001fee96 = t282;
    *(uint8_t*)0x7fff001fee95 = t283;
    *(uint8_t*)0x7fff001fee94 = t284;
    *(uint8_t*)0x7fff001fee93 = t285;
    *(uint8_t*)0x7fff001fee92 = t286;
    *(uint8_t*)0x7fff001fee91 = t287;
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
    *(uint8_t*)0x7fff001feecf = t288;
    *(uint8_t*)0x7fff001feece = t289;
    *(uint8_t*)0x7fff001feecd = t290;
    *(uint8_t*)0x7fff001feecc = t291;
    *(uint8_t*)0x7fff001feecb = t292;
    *(uint8_t*)0x7fff001feeca = t293;
    *(uint8_t*)0x7fff001feec9 = t294;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t295;
    *(uint8_t*)0x7fff001fee26 = t296;
    *(uint8_t*)0x7fff001fee25 = t297;
    *(uint8_t*)0x7fff001fee24 = t298;
    *(uint8_t*)0x7fff001fee23 = t299;
    *(uint8_t*)0x7fff001fee22 = t300;
    *(uint8_t*)0x7fff001fee21 = t301;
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
    *(uint8_t*)0x7fff001fef2f = t302;
    *(uint8_t*)0x7fff001fef2e = t303;
    *(uint8_t*)0x7fff001fef2d = t304;
    *(uint8_t*)0x7fff001fef2c = t305;
    *(uint8_t*)0x7fff001fef2b = t306;
    *(uint8_t*)0x7fff001fef2a = t307;
    *(uint8_t*)0x7fff001fef29 = t308;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t309;
    *(uint8_t*)0x7fff001fef3e = t310;
    *(uint8_t*)0x7fff001fef3d = t311;
    *(uint8_t*)0x7fff001fef3c = t312;
    *(uint8_t*)0x7fff001fef3b = t313;
    *(uint8_t*)0x7fff001fef3a = t314;
    *(uint8_t*)0x7fff001fef39 = t315;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t316;
    *(uint8_t*)0x7fff001fef46 = t317;
    *(uint8_t*)0x7fff001fef45 = t318;
    *(uint8_t*)0x7fff001fef44 = t319;
    *(uint8_t*)0x7fff001fef43 = t320;
    *(uint8_t*)0x7fff001fef42 = t321;
    *(uint8_t*)0x7fff001fef41 = t322;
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
    *(uint8_t*)0x7fff001fef67 = t323;
    *(uint8_t*)0x7fff001fef66 = t324;
    *(uint8_t*)0x7fff001fef65 = t325;
    *(uint8_t*)0x7fff001fef64 = t326;
    *(uint8_t*)0x7fff001fef63 = t327;
    *(uint8_t*)0x7fff001fef62 = t328;
    *(uint8_t*)0x7fff001fef61 = t329;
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
    *(uint8_t*)0x7fff001fef97 = t330;
    *(uint8_t*)0x7fff001fef96 = t331;
    *(uint8_t*)0x7fff001fef95 = t332;
    *(uint8_t*)0x7fff001fef94 = t333;
    *(uint8_t*)0x7fff001fef93 = t334;
    *(uint8_t*)0x7fff001fef92 = t335;
    *(uint8_t*)0x7fff001fef91 = t336;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t337;
    *(uint8_t*)0x7fff001fef9e = t338;
    *(uint8_t*)0x7fff001fef9d = t339;
    *(uint8_t*)0x7fff001fef9c = t340;
    *(uint8_t*)0x7fff001fef9b = t341;
    *(uint8_t*)0x7fff001fef9a = t342;
    *(uint8_t*)0x7fff001fef99 = t343;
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
    *(uint8_t*)0x7fff001fefb7 = t344;
    *(uint8_t*)0x7fff001fefb6 = t345;
    *(uint8_t*)0x7fff001fefb5 = t346;
    *(uint8_t*)0x7fff001fefb4 = t347;
    *(uint8_t*)0x7fff001fefb3 = t348;
    *(uint8_t*)0x7fff001fefb2 = t349;
    *(uint8_t*)0x7fff001fefb1 = t350;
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

    // 0x14041c7b5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14230c145: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14230c153: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14230c168: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14182ef2f: push rbp
    *(uint8_t*)0x7fff001fee37 = t323;
    *(uint8_t*)0x7fff001fee36 = t324;
    *(uint8_t*)0x7fff001fee35 = t325;
    *(uint8_t*)0x7fff001fee34 = t326;
    *(uint8_t*)0x7fff001fee33 = t327;
    *(uint8_t*)0x7fff001fee32 = t328;
    *(uint8_t*)0x7fff001fee31 = t329;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14182ef4a: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x14182ef58: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1ff817d5da35de65;

    // 0x14182ef6b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1ff817d5da35de66;

    // 0x14182ef74: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2851;

    // 0x14182ef92: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v2879;

    // 0x14182efaa: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2916;

    // 0x14182efb1: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x4;
    *(uint8_t*)0x7fff001fed5e = 0x52;
    *(uint8_t*)0x7fff001fed5d = 0x50;
    *(uint8_t*)0x7fff001fed5c = 0x69;
    *(uint8_t*)0x7fff001fed5b = 0x72;
    *(uint8_t*)0x7fff001fed5a = 0x69;
    *(uint8_t*)0x7fff001fed59 = 0x8e;
    *(uint64_t*)0x7fff001fed58 = v2931;

    // 0x14182efc2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1964ec98e7d3715;

    // 0x14182efc5: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x14182efd5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1964ec98e7d3716;

    // 0x14182efdb: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2981;

    // 0x14182f010: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3039;

    // 0x14182f025: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2994;

    // 0x14182f048: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3091;

    // 0x14182f05d: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v3062;

    // 0x14182f091: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v3220;

    // 0x14182f0b5: cmp rcx, rax
    *(bytes<0>*)<sym> = v3137;

    // 0x14182f0bc: cmp r10, rax
    *(bytes<0>*)<sym> = v3261;

    // 0x14182f0c9: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3303;

    // 0x14182f182: mov dword ptr [rbp - 0x68], r14d
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x14182f1bf: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xb66bb3d03d27748a;

    // 0x14182f1c6: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3604;

    // 0x14182f1d7: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0xec;
    *(uint8_t*)0x7fff001fedc6 = 0xc1;
    *(uint8_t*)0x7fff001fedc5 = 0xb9;
    *(uint8_t*)0x7fff001fedc4 = 0xf3;
    *(uint8_t*)0x7fff001fedc3 = 0x24;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xe3;
    *(uint64_t*)0x7fff001fedc0 = v2807;

    // 0x14182f208: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x7c;
    *(uint8_t*)0x7fff001fed56 = 0xce;
    *(uint8_t*)0x7fff001fed55 = 0x8c;
    *(uint8_t*)0x7fff001fed54 = 0xe8;
    *(uint8_t*)0x7fff001fed53 = 0xdd;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0xea;
    *(uint64_t*)0x7fff001fed50 = v3658;

    // 0x14182f227: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v3690;

    // 0x14182f23b: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x15;
    *(uint8_t*)0x7fff001fed69 = 0x1;
    *(uint64_t*)0x7fff001fed68 = v3713;

    // 0x14182f258: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3172;

    // 0x14182f27d: cmp edi, esi
    *(bytes<0>*)<sym> = 0xff95eb5b;

    // 0x14182f2a2: cmp ebx, edi
    *(bytes<0>*)<sym> = 0xff99d33b;

    // 0x14182f2a9: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x662cc5;

    // 0x14182f33a: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd7082302a2d11dba;

    // 0x14182f340: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14182f37c: cmp r10, rax
    *(bytes<0>*)<sym> = 0xce0ce601256cf34c;

    // 0x14182f383: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14182f3c2: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x4aac352ec22dd643;

    // 0x14182f3cd: mov dword ptr [rbp - 0x64], ecx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x14182f3d3: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4266;

    // 0x14182f3e2: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4286;

    // 0x14182f431: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4376;

    // 0x14182f443: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xfb;
    *(uint8_t*)0x7fff001fedde = 0xae;
    *(uint8_t*)0x7fff001feddd = 0x2f;
    *(uint8_t*)0x7fff001feddc = 0x95;
    *(uint8_t*)0x7fff001feddb = 0x8d;
    *(uint8_t*)0x7fff001fedda = 0xb6;
    *(uint8_t*)0x7fff001fedd9 = 0x61;
    *(uint64_t*)0x7fff001fedd8 = v4409;

    // 0x14182f48c: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14182f496: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14182f4c1: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14182f4cf: cmp r13d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14182f509: cmp qword ptr [rbp - 0x10], rdi
    *(bytes<0>*)<sym> = v4376;

    // 0x14182f510: cmp r15, rdi
    *(bytes<0>*)<sym> = v4431;

    // 0x14182f534: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14182f543: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14182f58e: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xe1;
    *(uint8_t*)0x7fff001fedee = 0x4b;
    *(uint8_t*)0x7fff001feded = 0xa3;
    *(uint8_t*)0x7fff001fedec = 0x53;
    *(uint8_t*)0x7fff001fedeb = 0xf1;
    *(uint8_t*)0x7fff001fedea = 0xcb;
    *(uint8_t*)0x7fff001fede9 = 0x11;
    *(uint64_t*)0x7fff001fede8 = v4910;

    // 0x14182f692: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x1b;
    *(uint8_t*)0x7fff001fed89 = 0xc;
    *(uint64_t*)0x7fff001fed88 = v5228;

    // 0x14182f6dc: cmp r9, rcx
    *(bytes<0>*)<sym> = t351;

    // 0x14182f6e2: and eax, edx
    *(bytes<0>*)<sym> = t352;

    // 0x14182f6f4: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x6f0f9a6858d18cba;

    // 0x14182f7b2: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5569;

    // 0x14182f7e0: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t353;
    *(uint8_t*)0x7fff001fedf6 = t354;
    *(uint8_t*)0x7fff001fedf5 = t355;
    *(uint8_t*)0x7fff001fedf4 = t356;
    *(uint8_t*)0x7fff001fedf3 = t357;
    *(uint8_t*)0x7fff001fedf2 = t358;
    *(uint8_t*)0x7fff001fedf1 = t359;
    *(uint64_t*)0x7fff001fedf0 = v5377;

    // 0x14182f813: cmp r11, rcx
    *(bytes<0>*)<sym> = t360;

    // 0x14182f81e: movzx ecx, dil
    *(bytes<0>*)<sym> = t361;
    *(bytes<0>*)<sym> = t362;

    // 0x14182f822: and edx, ecx
    *(bytes<0>*)<sym> = t363;

    // 0x14182f827: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t364;
    *(uint8_t*)0x7fff001fed96 = t365;
    *(uint8_t*)0x7fff001fed95 = t366;
    *(uint8_t*)0x7fff001fed94 = t367;
    *(uint8_t*)0x7fff001fed93 = t368;
    *(uint8_t*)0x7fff001fed92 = t369;
    *(uint8_t*)0x7fff001fed91 = t370;
    *(uint64_t*)0x7fff001fed90 = v5704;

    // 0x14182f85d: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t371;
    *(uint8_t*)0x7fff001fee26 = t372;
    *(uint8_t*)0x7fff001fee25 = t373;
    *(uint8_t*)0x7fff001fee24 = t374;
    *(uint8_t*)0x7fff001fee23 = t375;
    *(uint8_t*)0x7fff001fee22 = t376;
    *(uint8_t*)0x7fff001fee21 = t377;
    *(uint64_t*)0x7fff001fee20 = v5775;

    // 0x14182f94f: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6056;

    // 0x14182f9a1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x52aec7ed37f0b5bb;

    // 0x14182fad9: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6219;

    // 0x14182fb06: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6570;

    // 0x14182fb18: or r10d, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t378;

    // 0x14182fb1c: and r10d, r15d
    *(bytes<0>*)<sym> = t379;

    // 0x14182fb36: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x50;
    *(uint8_t*)0x7fff001fee16 = 0x9c;
    *(uint8_t*)0x7fff001fee15 = 0xc7;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0xc8;
    *(uint8_t*)0x7fff001fee12 = 0xfd;
    *(uint8_t*)0x7fff001fee11 = 0xe1;
    *(uint64_t*)0x7fff001fee10 = v6639;

    // 0x14182fb5a: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t380;
    *(uint8_t*)0x7fff001fedae = t381;
    *(uint8_t*)0x7fff001fedad = t382;
    *(uint8_t*)0x7fff001fedac = t383;
    *(uint8_t*)0x7fff001fedab = t384;
    *(uint8_t*)0x7fff001fedaa = t385;
    *(uint8_t*)0x7fff001feda9 = t386;
    *(uint64_t*)0x7fff001feda8 = v6698;

    // 0x14182fb6c: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t387;
    *(uint8_t*)0x7fff001fede6 = t388;
    *(uint8_t*)0x7fff001fede5 = t389;
    *(uint8_t*)0x7fff001fede4 = t390;
    *(uint8_t*)0x7fff001fede3 = t391;
    *(uint8_t*)0x7fff001fede2 = t392;
    *(uint8_t*)0x7fff001fede1 = t393;
    *(uint64_t*)0x7fff001fede0 = v6719;

    // 0x14182fb88: mov r11d, ebx
    *(bytes<0>*)<sym> = t394;

    // 0x14182fb90: and r11d, esi
    *(bytes<0>*)<sym> = t395;

    // 0x14182fb98: mov ecx, ebx
    *(bytes<0>*)<sym> = t394;

    // 0x14182fb9a: and ecx, eax
    *(bytes<0>*)<sym> = t396;

    // 0x14182fb9c: add ecx, ecx
    *(bytes<0>*)<sym> = t397;

    // 0x14182fb9e: add eax, ebx
    *(bytes<0>*)<sym> = t398;

    // 0x14182fba0: and eax, esi
    *(bytes<0>*)<sym> = t399;

    // 0x14182fba2: neg ecx
    *(bytes<0>*)<sym> = t400;

    // 0x14182fba4: lea r15d, [rbx + rcx]
    *(bytes<0>*)<sym> = t401;

    // 0x14182fba8: add r15d, 0x3cf7e1
    *(bytes<0>*)<sym> = t402;

    // 0x14182fbaf: and r15d, esi
    *(bytes<0>*)<sym> = t403;

    // 0x14182fbb9: mov edi, edx
    *(bytes<0>*)<sym> = t404;

    // 0x14182fbbb: and edi, esi
    *(bytes<0>*)<sym> = t405;

    // 0x14182fbca: and r8d, 0x9de6e
    *(bytes<0>*)<sym> = t406;

    // 0x14182fbd3: cmp r15d, eax
    *(bytes<0>*)<sym> = t407;

    // 0x14182fbd9: cmp eax, r11d
    *(bytes<0>*)<sym> = t408;

    // 0x14182fbdc: adc edx, 0x44ef37
    *(bytes<0>*)<sym> = t409;

    // 0x14182fbe4: sub eax, r8d
    *(bytes<0>*)<sym> = t410;

    // 0x14182fbe7: sub eax, ecx
    *(bytes<0>*)<sym> = t411;

    // 0x14182fbf2: and esi, r14d
    *(bytes<0>*)<sym> = t412;

    // 0x14182fbf5: and edx, r14d
    *(bytes<0>*)<sym> = t413;

    // 0x14182fc03: and ebx, 0x285fd
    *(bytes<0>*)<sym> = t414;

    // 0x14182fc0b: cmp esi, edx
    *(bytes<0>*)<sym> = t415;

    // 0x14182fc12: or r8d, ecx
    *(bytes<0>*)<sym> = t416;

    // 0x14182fc19: and esi, ecx
    *(bytes<0>*)<sym> = t417;

    // 0x14182fc1b: or esi, eax
    *(bytes<0>*)<sym> = t418;

    // 0x14182fc1d: add esi, ebx
    *(bytes<0>*)<sym> = t419;

    // 0x14182fc1f: cmp edx, edi
    *(bytes<0>*)<sym> = t420;

    // 0x14182fc21: adc r11d, 0
    *(bytes<0>*)<sym> = t421;

    // 0x14182fc25: sub r11d, esi
    *(bytes<0>*)<sym> = t422;

    // 0x14182fc35: add r11d, 0x142fe
    *(bytes<0>*)<sym> = t423;

    // 0x14182fc6f: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14182fc8e: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0xf5;
    *(uint8_t*)0x7fff001fedd6 = 0x5;
    *(uint8_t*)0x7fff001fedd5 = 0xd0;
    *(uint8_t*)0x7fff001fedd4 = 0xcf;
    *(uint8_t*)0x7fff001fedd3 = 0x7b;
    *(uint8_t*)0x7fff001fedd2 = 0x5d;
    *(uint8_t*)0x7fff001fedd1 = 0x5a;
    *(uint64_t*)0x7fff001fedd0 = v7199;

    // 0x14182fca4: mov qword ptr [r11 + rdi], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0xc;
    *(uint64_t*)0x7fff001ff008 = v7216;

    // 0x14182fcab: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14182fcad: mov ecx, esi
    *(bytes<0>*)<sym> = t424;

    // 0x14182fcb2: lea edi, [rcx*8]
    *(bytes<0>*)<sym> = t425;

    // 0x14182fcbc: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14182fcdd: movzx ecx, dil
    *(bytes<0>*)<sym> = t426;
    *(bytes<0>*)<sym> = t427;

    // 0x14182fd0a: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t428;
    *(uint8_t*)0x7fff001fee46 = t429;
    *(uint8_t*)0x7fff001fee45 = t430;
    *(uint8_t*)0x7fff001fee44 = t431;
    *(uint8_t*)0x7fff001fee43 = t432;
    *(uint8_t*)0x7fff001fee42 = t433;
    *(uint8_t*)0x7fff001fee41 = t434;
    *(uint64_t*)0x7fff001fee40 = v7351;

    // 0x14182fd0e: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t435;
    *(uint8_t*)0x7fff001fee4e = t436;
    *(uint8_t*)0x7fff001fee4d = t437;
    *(uint8_t*)0x7fff001fee4c = t438;
    *(uint8_t*)0x7fff001fee4b = t439;
    *(uint8_t*)0x7fff001fee4a = t440;
    *(uint8_t*)0x7fff001fee49 = t441;
    *(uint64_t*)0x7fff001fee48 = v7343;

    // 0x14182fd57: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t442;
    *(uint8_t*)0x7fff001fee76 = t443;
    *(uint8_t*)0x7fff001fee75 = t444;
    *(uint8_t*)0x7fff001fee74 = t445;
    *(uint8_t*)0x7fff001fee73 = t446;
    *(uint8_t*)0x7fff001fee72 = t447;
    *(uint8_t*)0x7fff001fee71 = t448;
    *(uint64_t*)0x7fff001fee70 = v7443;

    // 0x14182fd84: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t449;
    *(uint8_t*)0x7fff001fee96 = t450;
    *(uint8_t*)0x7fff001fee95 = t451;
    *(uint8_t*)0x7fff001fee94 = t452;
    *(uint8_t*)0x7fff001fee93 = t453;
    *(uint8_t*)0x7fff001fee92 = t454;
    *(uint8_t*)0x7fff001fee91 = t455;
    *(uint64_t*)0x7fff001fee90 = v7495;

    // 0x14182fdf5: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t456;
    *(uint8_t*)0x7fff001fef36 = t457;
    *(uint8_t*)0x7fff001fef35 = t458;
    *(uint8_t*)0x7fff001fef34 = t459;
    *(uint8_t*)0x7fff001fef33 = t460;
    *(uint8_t*)0x7fff001fef32 = t461;
    *(uint8_t*)0x7fff001fef31 = t462;
    *(uint64_t*)0x7fff001fef30 = v7650;

    // 0x14182fe52: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t463;
    *(uint8_t*)0x7fff001fef46 = t464;
    *(uint8_t*)0x7fff001fef45 = t465;
    *(uint8_t*)0x7fff001fef44 = t466;
    *(uint8_t*)0x7fff001fef43 = t467;
    *(uint8_t*)0x7fff001fef42 = t468;
    *(uint8_t*)0x7fff001fef41 = t469;
    *(uint64_t*)0x7fff001fef40 = v7754;

    // 0x14182fe96: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t470;
    *(uint8_t*)0x7fff001fefb6 = t471;
    *(uint8_t*)0x7fff001fefb5 = t472;
    *(uint8_t*)0x7fff001fefb4 = t473;
    *(uint8_t*)0x7fff001fefb3 = t474;
    *(uint8_t*)0x7fff001fefb2 = t475;
    *(uint8_t*)0x7fff001fefb1 = t476;
    *(uint64_t*)0x7fff001fefb0 = v7836;

    // 0x14182fed6: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t477;
    *(uint8_t*)0x7fff001fefde = t478;
    *(uint8_t*)0x7fff001fefdd = t479;
    *(uint8_t*)0x7fff001fefdc = t480;
    *(uint8_t*)0x7fff001fefdb = t481;
    *(uint8_t*)0x7fff001fefda = t482;
    *(uint8_t*)0x7fff001fefd9 = t483;
    *(uint64_t*)0x7fff001fefd8 = v7900;

    // 0x14182ff0a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t484;
    *(uint8_t*)0x7fff001fefe6 = t485;
    *(uint8_t*)0x7fff001fefe5 = t486;
    *(uint8_t*)0x7fff001fefe4 = t487;
    *(uint8_t*)0x7fff001fefe3 = t488;
    *(uint8_t*)0x7fff001fefe2 = t489;
    *(uint8_t*)0x7fff001fefe1 = t490;
    *(uint64_t*)0x7fff001fefe0 = v7955;

    // 0x140456a85: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x6a;
    *(uint64_t*)0x7fff001fee38 = 0x140456a8a;

    // 0x140456a92: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x6a;
    *(uint64_t*)0x7fff001feff8 = 0x140456a96;

    // 0x1401b0cb6: push r14
    *(uint8_t*)0x7fff001feff7 = t491;
    *(uint8_t*)0x7fff001feff6 = t492;
    *(uint8_t*)0x7fff001feff5 = t493;
    *(uint8_t*)0x7fff001feff4 = t494;
    *(uint8_t*)0x7fff001feff3 = t495;
    *(uint8_t*)0x7fff001feff2 = t496;
    *(uint8_t*)0x7fff001feff1 = t497;
    *(uint64_t*)0x7fff001feff0 = v8142;

    // 0x1401b0cb8: push rsi
    *(uint8_t*)0x7fff001fefef = t498;
    *(uint8_t*)0x7fff001fefee = t499;
    *(uint8_t*)0x7fff001fefed = t500;
    *(uint8_t*)0x7fff001fefec = t501;
    *(uint8_t*)0x7fff001fefeb = t502;
    *(uint8_t*)0x7fff001fefea = t503;
    *(uint8_t*)0x7fff001fefe9 = t504;
    *(uint64_t*)0x7fff001fefe8 = v8150;

    // 0x1401b0cb9: push rdi
    *(uint8_t*)0x7fff001fefe7 = t505;
    *(uint8_t*)0x7fff001fefe6 = t506;
    *(uint8_t*)0x7fff001fefe5 = t507;
    *(uint8_t*)0x7fff001fefe4 = t508;
    *(uint8_t*)0x7fff001fefe3 = t509;
    *(uint8_t*)0x7fff001fefe2 = t510;
    *(uint8_t*)0x7fff001fefe1 = t511;
    *(uint64_t*)0x7fff001fefe0 = v8182;

    // 0x1401b0cba: push rbx
    *(uint8_t*)0x7fff001fefdf = t512;
    *(uint8_t*)0x7fff001fefde = t513;
    *(uint8_t*)0x7fff001fefdd = t514;
    *(uint8_t*)0x7fff001fefdc = t515;
    *(uint8_t*)0x7fff001fefdb = t516;
    *(uint8_t*)0x7fff001fefda = t517;
    *(uint8_t*)0x7fff001fefd9 = t518;
    *(uint64_t*)0x7fff001fefd8 = v8180;

    // 0x1401b0d47: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1b;
    *(uint8_t*)0x7fff001fefa9 = 0xd;
    *(uint64_t*)0x7fff001fefa8 = 0x1401b0d4a;

    // 0x8c13d2c9cb03d5e3: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t519;
    *(uint8_t*)0x24d57988e754e337 = t519;

    // 0x8c13d2c9cb03d5e5: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t520;
    *(uint8_t*)0x24d57988e754e337 = t520;

    // 0x8c13d2c9cb03d5e7: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t521;
    *(uint8_t*)0x24d57988e754e337 = t521;

    // 0x8c13d2c9cb03d5e9: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t522;
    *(uint8_t*)0x24d57988e754e337 = t522;

    // 0x8c13d2c9cb03d5eb: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t523;
    *(uint8_t*)0x24d57988e754e337 = t523;

    // 0x8c13d2c9cb03d5ed: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t524;
    *(uint8_t*)0x24d57988e754e337 = t524;

    // 0x8c13d2c9cb03d5ef: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t525;
    *(uint8_t*)0x24d57988e754e337 = t525;

    // 0x8c13d2c9cb03d5f1: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t526;
    *(uint8_t*)0x24d57988e754e337 = t526;

    // 0x8c13d2c9cb03d5f3: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t527;
    *(uint8_t*)0x24d57988e754e337 = t527;

    // 0x8c13d2c9cb03d5f5: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t528;
    *(uint8_t*)0x24d57988e754e337 = t528;

    // 0x8c13d2c9cb03d5f7: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t529;
    *(uint8_t*)0x24d57988e754e337 = t529;

    // 0x8c13d2c9cb03d5f9: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t530;
    *(uint8_t*)0x24d57988e754e337 = t530;

    // 0x8c13d2c9cb03d5fb: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t531;
    *(uint8_t*)0x24d57988e754e337 = t531;

    // 0x8c13d2c9cb03d5fd: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t532;
    *(uint8_t*)0x24d57988e754e337 = t532;

    // 0x8c13d2c9cb03d5ff: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t533;
    *(uint8_t*)0x24d57988e754e337 = t533;

    // 0x8c13d2c9cb03d601: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t534;
    *(uint8_t*)0x24d57988e754e337 = t534;

    // 0x8c13d2c9cb03d603: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t535;
    *(uint8_t*)0x24d57988e754e337 = t535;

    // 0x8c13d2c9cb03d605: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t536;
    *(uint8_t*)0x24d57988e754e337 = t536;

    // 0x8c13d2c9cb03d607: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t537;
    *(uint8_t*)0x24d57988e754e337 = t537;

    // 0x8c13d2c9cb03d609: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t538;
    *(uint8_t*)0x24d57988e754e337 = t538;

    // 0x8c13d2c9cb03d60b: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t539;
    *(uint8_t*)0x24d57988e754e337 = t539;

    // 0x8c13d2c9cb03d60d: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t540;
    *(uint8_t*)0x24d57988e754e337 = t540;

    // 0x8c13d2c9cb03d60f: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t541;
    *(uint8_t*)0x24d57988e754e337 = t541;

    // 0x8c13d2c9cb03d611: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t542;
    *(uint8_t*)0x24d57988e754e337 = t542;

    // 0x8c13d2c9cb03d613: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t543;
    *(uint8_t*)0x24d57988e754e337 = t543;

    // 0x8c13d2c9cb03d615: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t544;
    *(uint8_t*)0x24d57988e754e337 = t544;

    // 0x8c13d2c9cb03d617: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t545;
    *(uint8_t*)0x24d57988e754e337 = t545;

    // 0x8c13d2c9cb03d619: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t546;
    *(uint8_t*)0x24d57988e754e337 = t546;

    // 0x8c13d2c9cb03d61b: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t547;
    *(uint8_t*)0x24d57988e754e337 = t547;

    // 0x8c13d2c9cb03d61d: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t548;
    *(uint8_t*)0x24d57988e754e337 = t548;

    // 0x8c13d2c9cb03d61f: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t549;
    *(uint8_t*)0x24d57988e754e337 = t549;

    // 0x8c13d2c9cb03d621: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t550;
    *(uint8_t*)0x24d57988e754e337 = t550;

    // 0x8c13d2c9cb03d623: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t551;
    *(uint8_t*)0x24d57988e754e337 = t551;

    // 0x8c13d2c9cb03d625: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t552;
    *(uint8_t*)0x24d57988e754e337 = t552;

    // 0x8c13d2c9cb03d627: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t553;
    *(uint8_t*)0x24d57988e754e337 = t553;

    // 0x8c13d2c9cb03d629: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t554;
    *(uint8_t*)0x24d57988e754e337 = t554;

    // 0x8c13d2c9cb03d62b: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t555;
    *(uint8_t*)0x24d57988e754e337 = t555;

    // 0x8c13d2c9cb03d62d: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t556;
    *(uint8_t*)0x24d57988e754e337 = t556;

    // 0x8c13d2c9cb03d62f: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t557;
    *(uint8_t*)0x24d57988e754e337 = t557;

    // 0x8c13d2c9cb03d631: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t558;
    *(uint8_t*)0x24d57988e754e337 = t558;

    // 0x8c13d2c9cb03d633: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t559;
    *(uint8_t*)0x24d57988e754e337 = t559;

    // 0x8c13d2c9cb03d635: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t560;
    *(uint8_t*)0x24d57988e754e337 = t560;

    // 0x8c13d2c9cb03d637: add byte ptr [rax], al
    *(uint8_t*)0x24d57988e754e337 = t561;
    *(uint8_t*)0x24d57988e754e337 = t561;
```
