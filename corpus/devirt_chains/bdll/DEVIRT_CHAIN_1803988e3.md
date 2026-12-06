# Devirtualized pseudocode — chain bdll_1803988e3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803988e3` |
| seed | `0xcca17cb06071d224` |
| insns_emulated | `3390` |
| expected_insns | `990` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa8851602342781bf` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 969 |
| raw mem_writes | 5903 |
| stmts after lifting | 2360 |
| constant-only writes before fold | 1162 |
| constant-only writes after fold  | 1162 |
| byte-stores coalesced | 127 |
| stmts killed by DCE | 627 |
| CSE duplicate RHS avoided | 86 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.67 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7c7a23010986480e
   rdx = 0x23e0
   r12 = 0x600000000400
   r13 = 0x23e0
   rsp = 0x7fff001feef8
   rip = 0xa8851602342781c1
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2059), 0x0)
    t2 = concat(extract<63:8>(v2059), 0x1)
    t3 = (v3370 - v3078)
    t4 = (v3383 + v3363)
    t5 = (v3401 + v3393)
    t6 = (v3455 - v3391)
    t7 = (v3468 - v3451)
    t8 = (v3451 + v3391)
    t9 = (v3738 >> 0x23)
   t10 = (0xc + v3736)
   t11 = (v3747 & v3749)
   t12 = zext<?>(v3766)
   t13 = (v3767 << 0x23)
   t14 = (v3775 | v3751)
   t15 = (v2905 - v3782)
   t16 = (v4754 ^ v4750)
   t17 = (v4756 * v4750)
   t18 = (v4767 >> 0x3c)
   t19 = (v4776 >> 0x20)
   t20 = (v4778 >> (zext<64>(extract<7:0>(v4769)) & 0x3f))
   t21 = (v4785 ^ v4763)
   t22 = (v4796 * v4750)
   t23 = (v4809 ^ v4807)
   t24 = (v4811 * v4807)
   t25 = (v4822 >> 0x3c)
   t26 = (v4831 >> 0x20)
   t27 = (v4833 >> (zext<64>(extract<7:0>(v4824)) & 0x3f))
   t28 = (v4840 ^ v4818)
   t29 = (v4847 * v4807)
   t30 = (v4803 ^ v4854)
   t31 = (v4865 ^ v4858)
   t32 = (v4889 ^ v4887)
   t33 = (v4891 * v4887)
   t34 = (v4902 >> 0x3c)
   t35 = (v4911 >> 0x20)
   t36 = (v4913 >> (zext<64>(extract<7:0>(v4904)) & 0x3f))
   t37 = (v4920 ^ v4898)
   t38 = (v4927 * v4887)
   t39 = (v4934 ^ v4854)
   t40 = (v4947 ^ v4945)
   t41 = (v4949 * v4945)
   t42 = (v4960 >> 0x3c)
   t43 = (v4969 >> 0x20)
   t44 = (v4971 >> (zext<64>(extract<7:0>(v4962)) & 0x3f))
   t45 = (v4985 ^ v4938)
   t46 = (v4978 ^ v4956)
   t47 = (v5007 * v4945)
   t48 = (v5014 ^ v4854)
   t49 = (v5025 ^ v5018)
   t50 = (v5102 | v4874)
   t51 = (v5104 | v5034)
   t52 = concat(0x0, ((v5116 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v5122)
   t54 = (v5145 ^ v5143)
   t55 = (v5147 * v5143)
   t56 = (v5158 >> 0x3c)
   t57 = (v5167 >> 0x20)
   t58 = (v5169 >> (zext<64>(extract<7:0>(v5160)) & 0x3f))
   t59 = (v5176 ^ v5154)
   t60 = (v5183 * v5143)
   t61 = (v5190 ^ v4854)
   t62 = (v5241 - v5233)
   t63 = (v5251 + v5243)
   t64 = (v5265 ^ v5261)
   t65 = (v5267 * v5261)
   t66 = (v5278 >> 0x3c)
   t67 = (v5287 >> 0x20)
   t68 = (v5289 >> (zext<64>(extract<7:0>(v5280)) & 0x3f))
   t69 = (v5305 ^ v5303)
   t70 = (v5307 * v5303)
   t71 = (v5318 >> 0x3c)
   t72 = (v5327 >> 0x20)
   t73 = (v5329 >> (zext<64>(extract<7:0>(v5320)) & 0x3f))
   t74 = (v5296 ^ v5274)
   t75 = (v5343 * v5261)
   t76 = (v5336 ^ v5314)
   t77 = (v5354 * v5303)
   t78 = (v5361 ^ v5350)
   t79 = (v5372 ^ v5365)
   t80 = (v5383 ^ v5381)
   t81 = (v5385 * v5381)
   t82 = (v5396 >> 0x3c)
   t83 = (v5405 >> 0x20)
   t84 = (v5407 >> (zext<64>(extract<7:0>(v5398)) & 0x3f))
   t85 = (v5414 ^ v5392)
   t86 = (v5421 * v5381)
   t87 = (v5428 ^ v5350)
   t88 = (v5439 ^ v5432)
   t89 = (v5253 * v5130)
   t90 = (v5233 + v5448)
   t91 = (v5482 - v5474)
   t92 = (v5441 | v5374)
   t93 = concat(extract<63:8>(v5374), ((v5514 == 1) ? 0x1 : 0x0))
   t94 = concat(extract<63:8>(v5374), (((v5514 == 1) ? 0x1 : 0x0) & 0x1))
   t95 = (v5527 ^ v5525)
   t96 = (v5529 * v5525)
   t97 = (v5540 >> 0x3c)
   t98 = (v5549 >> 0x20)
   t99 = (v5551 >> (zext<64>(extract<7:0>(v5542)) & 0x3f))
  t100 = (v5558 ^ v5536)
  t101 = (v5565 * v5525)
  t102 = (v5572 ^ v5350)
  t103 = concat(0x0, ((v5598 == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v5603)
  t105 = zext<?>(v5606)
  t106 = (v5616 ^ v5614)
  t107 = (v5618 * v5614)
  t108 = (v5629 >> 0x3c)
  t109 = (v5638 >> 0x20)
  t110 = (v5640 >> (zext<64>(extract<7:0>(v5631)) & 0x3f))
  t111 = (v5647 ^ v5625)
  t112 = (v5654 * v5614)
  t113 = (v5661 ^ v5350)
  t114 = (v5665 - v5474)
  t115 = (v5672 - v5505)
  t116 = (v5688 + v5680)
  t117 = (v5690 * v5607)
  t118 = (v5505 + v5698)
  t119 = (v5702 + v5474)
  t120 = (v5723 - v5715)
  t121 = (v6100 - v5474)
  t122 = (v6107 - v5505)
  t123 = (v6115 - v5698)
  t124 = (v6123 - v5946)
  t125 = (v6139 + v6131)
  t126 = (v6149 + v5448)
  t127 = (v6157 + v5702)
  t128 = (v6165 + v5946)
  t129 = (v6173 + v6196)
  t130 = (v6254 | v5062)
  t131 = (v6246 * v6256)
  t132 = (v6274 + v6234)
  t133 = (v5607 | v5492)
  t134 = (v6306 - v6278)
  t135 = (v6308 * v6286)
  t136 = (v6316 + v6278)
  t137 = zext<?>(v6330)
  t138 = zext<?>(v6338)
  t139 = zext<?>(v6373)
  t140 = zext<?>(v6376)
  t141 = zext<?>(v6384)
  t142 = (v6410 >> 0x1c)
  t143 = zext<?>(v6419)
  t144 = zext<?>(v6422)
  t145 = zext<?>(v6430)
  t146 = zext<?>(v6433)
  t147 = concat(0x0, (((~(v6467) & ~(v6471)) == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v6485)
  t149 = zext<?>(v6501)
  t150 = zext<?>(v6510)
  t151 = (v6502 << 0x1c)
  t152 = (v6304 >> 0x38)
  t153 = concat(0x0, extract<7:0>(v6541))
  t154 = concat(extract<63:8>(v6511), (((~(v6600) & ~(v6604)) == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v6608)
  t156 = zext<?>(v6617)
  t157 = concat(extract<63:8>(v6486), ((v6631 == 1) ? 0x1 : 0x0))
  t158 = concat(0x0, ((((~(v6467) & ~(v6471)) == 1) ? 0x1 : 0x0) & ((v6631 == 1) ? 0x1 : 0x0)))
  t159 = concat(0x0, (((((~(v6467) & ~(v6471)) == 1) ? 0x1 : 0x0) & ((v6631 == 1) ? 0x1 : 0x0)) | (((~(v6600) & ~(v6604)) == 1) ? 0x1 : 0x0)))
  t160 = concat(0x0, ((((((~(v6467) & ~(v6471)) == 1) ? 0x1 : 0x0) & ((v6631 == 1) ? 0x1 : 0x0)) | (((~(v6600) & ~(v6604)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6541)))
  t161 = concat(0x0, (extract<7:0>(v6541) - ((((((~(v6467) & ~(v6471)) == 1) ? 0x1 : 0x0) & ((v6631 == 1) ? 0x1 : 0x0)) | (((~(v6600) & ~(v6604)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6541))))
  t162 = (v6681 & v6525)
  t163 = zext<?>(v6691)
  t164 = (v6692 << 0x38)
  t165 = (v6683 | v6694)
  t166 = (v6708 - v6320)
  t167 = (v6718 + v6320)
  t168 = (v6730 | v4867)
  t169 = (v6732 | v4987)
  t170 = concat(0x0, ((v6813 == 0) ? 0x1 : 0x0))
  t171 = (v6864 + v2794)
  t172 = (v6884 + v6876)
  t173 = (v6886 * v6903)
  t174 = (v6988 * v6980)
  t175 = (v7009 - v6999)
  t176 = (v7024 + v7016)
  t177 = (v7068 * v6903)
  t178 = concat(0x0, (0x52 & ((v6813 == 0) ? 0x1 : 0x0)))
  t179 = zext<?>(v7108)
  t180 = (v7026 * v7111)
  t181 = (v7117 | v7111)
  t182 = (v7128 * v6256)
  t183 = (v7153 - v7136)
  t184 = (v7161 * v7111)
  t185 = (v7054 - v7080)
  t186 = (v7192 + v7184)
  t187 = (v7194 * v7111)
  t188 = (v7111 | v7109)
  t189 = (v2970 + v6752)
  t190 = (v7213 * v7206)
  t191 = (v6752 + v3026)
  t192 = (v7219 - v7215)
  t193 = (v7215 + v6845)
  t194 = (v7241 + v7237)
  t195 = (v7113 + v6999)
  t196 = (v6701 - v7270)
  t197 = (v7286 + v7270)
  t198 = (v7320 - v7313)
  t199 = (v7330 + v7322)
  t200 = (v7332 * v7206)
  t201 = (v7353 - v7340)
  t202 = (v7369 + v7361)
  t203 = (v7340 + v7313)
  t204 = (v7387 + v7379)
  t205 = (v7389 + v7397)
  t206 = (v7420 + v3391)
  t207 = (v7422 - v2880)
  t208 = (v7109 | v7438)
  t209 = (v7445 * v7430)
  t210 = (v7454 + v3331)
  t211 = (v7477 - v7479)
  t212 = (v7481 * v7206)
  t213 = zext<?>(v7495)
  t214 = (v7496 - v7479)
  t215 = (v7498 - v7489)
  t216 = (v7489 + v7479)
  t217 = (v7522 + v7514)
  t218 = (v7549 * v7557)
  t219 = (v7563 - v7545)
  t220 = (v7545 + v7559)
  t221 = (v7565 - v7559)
  t222 = (v7581 * v7452)
  t223 = (v7589 + v7573)
  t224 = (v7614 * v7557)
  t225 = (v7493 - v7612)
  t226 = (v7612 + v7622)
  t227 = (v7626 - v7622)
  t228 = (v7642 * v7452)
  t229 = (v7650 + v7634)
  t230 = (v7673 - v7681)
  t231 = (v7681 + v3504)
  t232 = (v7683 - v7699)
  t233 = (v7691 + v7699)
  t234 = (v7709 + v7717)
  t235 = (v7184 - v7202)
  t236 = (v7822 + v7814)
  t237 = (v7836 + v7076)
  t238 = (v7844 + v7202)
  t239 = (v7852 + v7832)
  t240 = (v7868 + v7860)
  t241 = (v7870 + v6206)
  t242 = concat(extract<63:8>(v7948), 0x1)
  t243 = (v7920 * v8106)
  t244 = (v8112 >> 0x20)
  t245 = (v8121 >> 0x3c)
  t246 = (v8114 >> (zext<64>(extract<7:0>(v8123)) & 0x3f))
  t247 = (v8130 ^ v8108)
  t248 = (v8137 * v8106)
  t249 = (v8144 ^ v8096)
  t250 = (0x23e0 + v8162)
  t251 = (v8185 * v8148)
  t252 = (v8191 ^ v8096)
  t253 = (v8193 ^ v8187)
  t254 = (v8207 * v8148)
  t255 = (v8213 - v8209)
  t256 = extract<63:56>(v2059)
  t257 = extract<55:48>(v2059)
  t258 = extract<47:40>(v2059)
  t259 = extract<39:32>(v2059)
  t260 = extract<31:24>(v2059)
  t261 = extract<23:16>(v2059)
  t262 = extract<15:8>(v2059)
  t263 = extract<63:56>(v2050)
  t264 = extract<55:48>(v2050)
  t265 = extract<47:40>(v2050)
  t266 = extract<39:32>(v2050)
  t267 = extract<31:24>(v2050)
  t268 = extract<23:16>(v2050)
  t269 = extract<15:8>(v2050)
  t270 = extract<63:56>(v2056)
  t271 = extract<55:48>(v2056)
  t272 = extract<47:40>(v2056)
  t273 = extract<39:32>(v2056)
  t274 = extract<31:24>(v2056)
  t275 = extract<23:16>(v2056)
  t276 = extract<15:8>(v2056)
  t277 = extract<63:56>(v2048)
  t278 = extract<55:48>(v2048)
  t279 = extract<47:40>(v2048)
  t280 = extract<39:32>(v2048)
  t281 = extract<31:24>(v2048)
  t282 = extract<23:16>(v2048)
  t283 = extract<15:8>(v2048)
  t284 = extract<63:56>(v2049)
  t285 = extract<55:48>(v2049)
  t286 = extract<47:40>(v2049)
  t287 = extract<39:32>(v2049)
  t288 = extract<31:24>(v2049)
  t289 = extract<23:16>(v2049)
  t290 = extract<15:8>(v2049)
  t291 = extract<63:56>(v2055)
  t292 = extract<55:48>(v2055)
  t293 = extract<47:40>(v2055)
  t294 = extract<39:32>(v2055)
  t295 = extract<31:24>(v2055)
  t296 = extract<23:16>(v2055)
  t297 = extract<15:8>(v2055)
  t298 = extract<63:56>(v2054)
  t299 = extract<55:48>(v2054)
  t300 = extract<47:40>(v2054)
  t301 = extract<39:32>(v2054)
  t302 = extract<31:24>(v2054)
  t303 = extract<23:16>(v2054)
  t304 = extract<15:8>(v2054)
  t305 = extract<63:56>(v2051)
  t306 = extract<55:48>(v2051)
  t307 = extract<47:40>(v2051)
  t308 = extract<39:32>(v2051)
  t309 = extract<31:24>(v2051)
  t310 = extract<23:16>(v2051)
  t311 = extract<15:8>(v2051)
  t312 = extract<63:56>(v2247)
  t313 = extract<55:48>(v2247)
  t314 = extract<47:40>(v2247)
  t315 = extract<39:32>(v2247)
  t316 = extract<31:24>(v2247)
  t317 = extract<23:16>(v2247)
  t318 = extract<15:8>(v2247)
  t319 = extract<63:56>(v2058)
  t320 = extract<55:48>(v2058)
  t321 = extract<47:40>(v2058)
  t322 = extract<39:32>(v2058)
  t323 = extract<31:24>(v2058)
  t324 = extract<23:16>(v2058)
  t325 = extract<15:8>(v2058)
  t326 = extract<63:56>(v2053)
  t327 = extract<55:48>(v2053)
  t328 = extract<47:40>(v2053)
  t329 = extract<39:32>(v2053)
  t330 = extract<31:24>(v2053)
  t331 = extract<23:16>(v2053)
  t332 = extract<15:8>(v2053)
  t333 = extract<63:56>(v2057)
  t334 = extract<55:48>(v2057)
  t335 = extract<47:40>(v2057)
  t336 = extract<39:32>(v2057)
  t337 = extract<31:24>(v2057)
  t338 = extract<23:16>(v2057)
  t339 = extract<15:8>(v2057)
  t340 = extract<63:56>(v2807)
  t341 = extract<55:48>(v2807)
  t342 = extract<47:40>(v2807)
  t343 = extract<39:32>(v2807)
  t344 = extract<31:24>(v2807)
  t345 = extract<23:16>(v2807)
  t346 = extract<15:8>(v2807)
  t347 = extract<63:56>(v2970)
  t348 = extract<55:48>(v2970)
  t349 = extract<47:40>(v2970)
  t350 = extract<39:32>(v2970)
  t351 = extract<31:24>(v2970)
  t352 = extract<23:16>(v2970)
  t353 = extract<15:8>(v2970)
  t354 = extract<63:56>(v2985)
  t355 = extract<55:48>(v2985)
  t356 = extract<47:40>(v2985)
  t357 = extract<39:32>(v2985)
  t358 = extract<31:24>(v2985)
  t359 = extract<23:16>(v2985)
  t360 = extract<15:8>(v2985)
  t361 = extract<63:56>(v2998)
  t362 = extract<55:48>(v2998)
  t363 = extract<47:40>(v2998)
  t364 = extract<39:32>(v2998)
  t365 = extract<31:24>(v2998)
  t366 = extract<23:16>(v2998)
  t367 = extract<15:8>(v2998)
  t368 = extract<63:56>(v3013)
  t369 = extract<55:48>(v3013)
  t370 = extract<47:40>(v3013)
  t371 = extract<39:32>(v3013)
  t372 = extract<31:24>(v3013)
  t373 = extract<23:16>(v3013)
  t374 = extract<15:8>(v3013)
  t375 = extract<63:56>(v3026)
  t376 = extract<55:48>(v3026)
  t377 = extract<47:40>(v3026)
  t378 = extract<39:32>(v3026)
  t379 = extract<31:24>(v3026)
  t380 = extract<23:16>(v3026)
  t381 = extract<15:8>(v3026)
  t382 = extract<63:56>(v3039)
  t383 = extract<55:48>(v3039)
  t384 = extract<47:40>(v3039)
  t385 = extract<39:32>(v3039)
  t386 = extract<31:24>(v3039)
  t387 = extract<23:16>(v3039)
  t388 = extract<15:8>(v3039)
  t389 = extract<63:56>(v3011)
  t390 = extract<55:48>(v3011)
  t391 = extract<47:40>(v3011)
  t392 = extract<39:32>(v3011)
  t393 = extract<31:24>(v3011)
  t394 = extract<23:16>(v3011)
  t395 = extract<15:8>(v3011)
  t396 = extract<63:56>(v3391)
  t397 = extract<55:48>(v3391)
  t398 = extract<47:40>(v3391)
  t399 = extract<39:32>(v3391)
  t400 = extract<31:24>(v3391)
  t401 = extract<23:16>(v3391)
  t402 = extract<15:8>(v3391)
  t403 = (v3751 - 0xc)
  t404 = (extract<31:0>(v3740) + zext<?>(v3760))
  t405 = extract<63:56>(v4867)
  t406 = extract<55:48>(v4867)
  t407 = extract<47:40>(v4867)
  t408 = extract<39:32>(v4867)
  t409 = extract<31:24>(v4867)
  t410 = extract<23:16>(v4867)
  t411 = extract<15:8>(v4867)
  t412 = extract<63:56>(v4987)
  t413 = extract<55:48>(v4987)
  t414 = extract<47:40>(v4987)
  t415 = extract<39:32>(v4987)
  t416 = extract<31:24>(v4987)
  t417 = extract<23:16>(v4987)
  t418 = extract<15:8>(v4987)
  t419 = extract<63:56>(v5027)
  t420 = extract<55:48>(v5027)
  t421 = extract<47:40>(v5027)
  t422 = extract<39:32>(v5027)
  t423 = extract<31:24>(v5027)
  t424 = extract<23:16>(v5027)
  t425 = extract<15:8>(v5027)
  t426 = (extract<31:0>(v5120) & 0x1)
  t427 = extract<63:56>(v5123)
  t428 = extract<55:48>(v5123)
  t429 = extract<47:40>(v5123)
  t430 = extract<39:32>(v5123)
  t431 = extract<31:24>(v5122)
  t432 = extract<23:16>(v5122)
  t433 = extract<15:8>(v5122)
  t434 = extract<63:56>(v5194)
  t435 = extract<55:48>(v5194)
  t436 = extract<47:40>(v5194)
  t437 = extract<39:32>(v5194)
  t438 = extract<31:24>(v5194)
  t439 = extract<23:16>(v5194)
  t440 = extract<15:8>(v5194)
  t441 = extract<63:56>(v5448)
  t442 = extract<55:48>(v5448)
  t443 = extract<47:40>(v5448)
  t444 = extract<39:32>(v5448)
  t445 = extract<31:24>(v5448)
  t446 = extract<23:16>(v5448)
  t447 = extract<15:8>(v5448)
  t448 = (v5576 - v5583)
  t449 = (((v5514 == 1) ? 0x1 : 0x0) & 0x1)
  t450 = zext<?>(v5602)
  t451 = (extract<31:0>(v5600) & v5603)
  t452 = extract<63:56>(v5702)
  t453 = extract<55:48>(v5702)
  t454 = extract<47:40>(v5702)
  t455 = extract<39:32>(v5702)
  t456 = extract<31:24>(v5702)
  t457 = extract<23:16>(v5702)
  t458 = extract<15:8>(v5702)
  t459 = extract<63:56>(v6206)
  t460 = extract<55:48>(v6206)
  t461 = extract<47:40>(v6206)
  t462 = extract<39:32>(v6206)
  t463 = extract<31:24>(v6206)
  t464 = extract<23:16>(v6206)
  t465 = extract<15:8>(v6206)
  t466 = extract<63:56>(v6256)
  t467 = extract<55:48>(v6256)
  t468 = extract<47:40>(v6256)
  t469 = extract<39:32>(v6256)
  t470 = extract<31:24>(v6256)
  t471 = extract<23:16>(v6256)
  t472 = extract<15:8>(v6256)
  t473 = extract<63:56>(v6286)
  t474 = extract<55:48>(v6286)
  t475 = extract<47:40>(v6286)
  t476 = extract<39:32>(v6286)
  t477 = extract<31:24>(v6286)
  t478 = extract<23:16>(v6286)
  t479 = extract<15:8>(v6286)
  t480 = extract<31:0>(v6304)
  t481 = (v6373 & 0xfffffff)
  t482 = (v6338 & 0xfffffff)
  t483 = extract<31:0>(v6412)
  t484 = (v6419 & 0xfffffff)
  t485 = -(v6384)
  t486 = (v6430 & 0xfffffff)
  t487 = -(extract<31:0>(v6473))
  t488 = (0xfffffff & v6501)
  t489 = (v6510 - v6485)
  t490 = (v6433 + extract<31:0>(v6473))
  t491 = -(v6608)
  t492 = (v6617 & 0xfffffff)
  t493 = (extract<7:0>(v6541) - ((((((~(v6467) & ~(v6471)) == 1) ? 0x1 : 0x0) & ((v6631 == 1) ? 0x1 : 0x0)) | (((~(v6600) & ~(v6604)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6541)))
  t494 = zext<?>(v6690)
  t495 = extract<63:56>((v2970 + v6752))
  t496 = extract<55:48>((v2970 + v6752))
  t497 = extract<47:40>((v2970 + v6752))
  t498 = extract<39:32>((v2970 + v6752))
  t499 = extract<31:24>((v2970 + v6752))
  t500 = extract<23:16>((v2970 + v6752))
  t501 = extract<15:8>((v2970 + v6752))
  t502 = extract<63:56>(v6817)
  t503 = extract<55:48>(v6817)
  t504 = extract<47:40>(v6817)
  t505 = extract<39:32>(v6817)
  t506 = extract<31:24>(v6817)
  t507 = extract<23:16>(v6817)
  t508 = extract<15:8>(v6817)
  t509 = extract<63:56>(v6722)
  t510 = extract<55:48>(v6722)
  t511 = extract<47:40>(v6722)
  t512 = extract<39:32>(v6722)
  t513 = extract<31:24>(v6722)
  t514 = extract<23:16>(v6722)
  t515 = extract<15:8>(v6722)
  t516 = extract<63:56>(v6909)
  t517 = extract<55:48>(v6909)
  t518 = extract<47:40>(v6909)
  t519 = extract<39:32>(v6909)
  t520 = extract<31:24>(v6909)
  t521 = extract<23:16>(v6909)
  t522 = extract<15:8>(v6909)
  t523 = extract<63:56>(v7076)
  t524 = extract<55:48>(v7076)
  t525 = extract<47:40>(v7076)
  t526 = extract<39:32>(v7076)
  t527 = extract<31:24>(v7076)
  t528 = extract<23:16>(v7076)
  t529 = extract<15:8>(v7076)
  t530 = (0x52 & ((v6813 == 0) ? 0x1 : 0x0))
  t531 = zext<?>(v7107)
  t532 = extract<63:56>(v7136)
  t533 = extract<55:48>(v7136)
  t534 = extract<47:40>(v7136)
  t535 = extract<39:32>(v7136)
  t536 = extract<31:24>(v7136)
  t537 = extract<23:16>(v7136)
  t538 = extract<15:8>(v7136)
  t539 = extract<63:56>(v7169)
  t540 = extract<55:48>(v7169)
  t541 = extract<47:40>(v7169)
  t542 = extract<39:32>(v7169)
  t543 = extract<31:24>(v7169)
  t544 = extract<23:16>(v7169)
  t545 = extract<15:8>(v7169)
  t546 = extract<63:56>(v7249)
  t547 = extract<55:48>(v7249)
  t548 = extract<47:40>(v7249)
  t549 = extract<39:32>(v7249)
  t550 = extract<31:24>(v7249)
  t551 = extract<23:16>(v7249)
  t552 = extract<15:8>(v7249)
  t553 = extract<63:56>(v7290)
  t554 = extract<55:48>(v7290)
  t555 = extract<47:40>(v7290)
  t556 = extract<39:32>(v7290)
  t557 = extract<31:24>(v7290)
  t558 = extract<23:16>(v7290)
  t559 = extract<15:8>(v7290)
  t560 = extract<63:56>(v7401)
  t561 = extract<55:48>(v7401)
  t562 = extract<47:40>(v7401)
  t563 = extract<39:32>(v7401)
  t564 = extract<31:24>(v7401)
  t565 = extract<23:16>(v7401)
  t566 = extract<15:8>(v7401)
  t567 = extract<63:56>(v7458)
  t568 = extract<55:48>(v7458)
  t569 = extract<47:40>(v7458)
  t570 = extract<39:32>(v7458)
  t571 = extract<31:24>(v7458)
  t572 = extract<23:16>(v7458)
  t573 = extract<15:8>(v7458)
  t574 = extract<31:0>(v7493)
  t575 = extract<63:56>(v7526)
  t576 = extract<55:48>(v7526)
  t577 = extract<47:40>(v7526)
  t578 = extract<39:32>(v7526)
  t579 = extract<31:24>(v7526)
  t580 = extract<23:16>(v7526)
  t581 = extract<15:8>(v7526)
  t582 = extract<63:56>(v7593)
  t583 = extract<55:48>(v7593)
  t584 = extract<47:40>(v7593)
  t585 = extract<39:32>(v7593)
  t586 = extract<31:24>(v7593)
  t587 = extract<23:16>(v7593)
  t588 = extract<15:8>(v7593)
  t589 = extract<63:56>(v7654)
  t590 = extract<55:48>(v7654)
  t591 = extract<47:40>(v7654)
  t592 = extract<39:32>(v7654)
  t593 = extract<31:24>(v7654)
  t594 = extract<23:16>(v7654)
  t595 = extract<15:8>(v7654)
  t596 = extract<63:56>(v7721)
  t597 = extract<55:48>(v7721)
  t598 = extract<47:40>(v7721)
  t599 = extract<39:32>(v7721)
  t600 = extract<31:24>(v7721)
  t601 = extract<23:16>(v7721)
  t602 = extract<15:8>(v7721)
  t603 = extract<63:56>(v7740)
  t604 = extract<55:48>(v7740)
  t605 = extract<47:40>(v7740)
  t606 = extract<39:32>(v7740)
  t607 = extract<31:24>(v7740)
  t608 = extract<23:16>(v7740)
  t609 = extract<15:8>(v7740)
  t610 = extract<63:56>(v7936)
  t611 = extract<55:48>(v7936)
  t612 = extract<47:40>(v7936)
  t613 = extract<39:32>(v7936)
  t614 = extract<31:24>(v7936)
  t615 = extract<23:16>(v7936)
  t616 = extract<15:8>(v7936)
  t617 = extract<63:56>(v7940)
  t618 = extract<55:48>(v7940)
  t619 = extract<47:40>(v7940)
  t620 = extract<39:32>(v7940)
  t621 = extract<31:24>(v7940)
  t622 = extract<23:16>(v7940)
  t623 = extract<15:8>(v7940)
  t624 = extract<63:56>(v7960)
  t625 = extract<55:48>(v7960)
  t626 = extract<47:40>(v7960)
  t627 = extract<39:32>(v7960)
  t628 = extract<31:24>(v7960)
  t629 = extract<23:16>(v7960)
  t630 = extract<15:8>(v7960)
  t631 = extract<63:56>(v7956)
  t632 = extract<55:48>(v7956)
  t633 = extract<47:40>(v7956)
  t634 = extract<39:32>(v7956)
  t635 = extract<31:24>(v7956)
  t636 = extract<23:16>(v7956)
  t637 = extract<15:8>(v7956)
  t638 = extract<63:56>(v7914)
  t639 = extract<55:48>(v7914)
  t640 = extract<47:40>(v7914)
  t641 = extract<39:32>(v7914)
  t642 = extract<31:24>(v7914)
  t643 = extract<23:16>(v7914)
  t644 = extract<15:8>(v7914)
  t645 = extract<63:56>(v7970)
  t646 = extract<55:48>(v7970)
  t647 = extract<47:40>(v7970)
  t648 = extract<39:32>(v7970)
  t649 = extract<31:24>(v7970)
  t650 = extract<23:16>(v7970)
  t651 = extract<15:8>(v7970)
  t652 = extract<63:56>(v7948)
  t653 = extract<55:48>(v7948)
  t654 = extract<47:40>(v7948)
  t655 = extract<39:32>(v7948)
  t656 = extract<31:24>(v7948)
  t657 = extract<23:16>(v7948)
  t658 = extract<15:8>(v7948)
  t659 = extract<31:24>(v7942)
  t660 = extract<23:16>(v7942)
  t661 = extract<15:8>(v7942)
  t662 = extract<31:0>(v7942)
  t663 = extract<7:0>(v7942)
  t664 = extract<7:0>(v8209)
  t665 = (0x2 * extract<7:0>(v8209))
  t666 = (0x3 * extract<7:0>(v8209))
  t667 = (0x4 * extract<7:0>(v8209))
  t668 = (0x5 * extract<7:0>(v8209))
  t669 = (0x6 * extract<7:0>(v8209))
  t670 = (0x7 * extract<7:0>(v8209))
  t671 = (0x8 * extract<7:0>(v8209))
  t672 = (0x9 * extract<7:0>(v8209))
  t673 = (0xa * extract<7:0>(v8209))
  t674 = (0xb * extract<7:0>(v8209))
  t675 = (0xc * extract<7:0>(v8209))
  t676 = (0xd * extract<7:0>(v8209))
  t677 = (0xe * extract<7:0>(v8209))
  t678 = (0xf * extract<7:0>(v8209))
  t679 = (0x10 * extract<7:0>(v8209))
  t680 = (0x11 * extract<7:0>(v8209))
  t681 = (0x12 * extract<7:0>(v8209))
  t682 = (0x13 * extract<7:0>(v8209))
  t683 = (0x14 * extract<7:0>(v8209))
  t684 = (0x15 * extract<7:0>(v8209))
  t685 = (0x16 * extract<7:0>(v8209))
  t686 = (0x17 * extract<7:0>(v8209))
  t687 = (0x18 * extract<7:0>(v8209))
  t688 = (0x19 * extract<7:0>(v8209))
  t689 = (0x1a * extract<7:0>(v8209))
  t690 = (0x1b * extract<7:0>(v8209))
  t691 = (0x1c * extract<7:0>(v8209))
  t692 = (0x1d * extract<7:0>(v8209))
  t693 = (0x1e * extract<7:0>(v8209))
  t694 = (0x1f * extract<7:0>(v8209))
  t695 = (0x20 * extract<7:0>(v8209))
  t696 = (0x21 * extract<7:0>(v8209))
  t697 = (0x22 * extract<7:0>(v8209))
  t698 = (0x23 * extract<7:0>(v8209))
  t699 = (0x24 * extract<7:0>(v8209))
  t700 = (0x25 * extract<7:0>(v8209))
  t701 = (0x26 * extract<7:0>(v8209))
  t702 = (0x27 * extract<7:0>(v8209))
  t703 = (0x28 * extract<7:0>(v8209))
  t704 = (0x29 * extract<7:0>(v8209))
  t705 = (0x2a * extract<7:0>(v8209))
  t706 = (0x2b * extract<7:0>(v8209))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1816c3689: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18089b6cd: mov rbp, rsp
    rbp = v2770;

    // 0x18089b6d7: mov r14, r12
    r14 = v2673;

    // 0x18089b6da: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18089b6e2: mov r12, qword ptr [r12 + 8]
    r12 = v2059;

    // 0x18089b6eb: mov rbx, qword ptr [r14 + 0x198]
    rbx = v2731;

    // 0x18089b729: mov r15, qword ptr [r14 + 0xc0]
    r15 = v2398;

    // 0x18089b73d: setb dil
    rdi = t1;

    // 0x18089b745: or dil, dl
    rdi = t2;

    // 0x18089b74f: mov r10, rdx
    r10 = v2905;

    // 0x18089b755: mov r8, r10
    r8 = v2909;

    // 0x18089b76c: imul r9, rdi
    r9 = v2929;

    // 0x18089b77a: mov rax, qword ptr [r14 + 0x38]
    rax = v2050;

    // 0x18089b782: mov r11, qword ptr [r14 + 0x50]
    r11 = v2234;

    // 0x18089b786: mov rax, qword ptr [r14 + 0x78]
    rax = v2048;

    // 0x18089b78e: mov r8, qword ptr [r14 + 0x80]
    r8 = v2049;

    // 0x18089b79c: mov r9, qword ptr [r14 + 0xb8]
    r9 = v2054;

    // 0x18089b7a3: mov r8, qword ptr [r14 + 0xc8]
    r8 = v2051;

    // 0x18089b7b1: mov rcx, qword ptr [r14 + 0xf0]
    rcx = v2247;

    // 0x18089b7bf: mov rax, qword ptr [r14 + 0x120]
    rax = v2058;

    // 0x18089b7cd: mov r8, qword ptr [r14 + 0x170]
    r8 = v2411;

    // 0x18089b7e6: mov r14, r9
    r14 = v3011;

    // 0x18089b7f6: mov r8, r10
    r8 = v2909;

    // 0x18089b809: imul r9, rdi
    r9 = v3101;

    // 0x18089b82e: mov r8, r10
    r8 = v2909;

    // 0x18089b841: imul r9, rdi
    r9 = v3163;

    // 0x18089b866: mov r8, r10
    r8 = v2909;

    // 0x18089b879: imul r9, rdi
    r9 = v3225;

    // 0x18089b8d3: imul r9, rdi
    r9 = v3323;

    // 0x18089b8fc: mov r9, r11
    r9 = v2983;

    // 0x18089b906: sub r9, r14
    r9 = t3;

    // 0x18089b909: mov r12, r14
    r12 = v3078;

    // 0x18089b90c: add r9, r8
    r9 = t4;

    // 0x18089b919: add r8, r9
    r8 = t5;

    // 0x18089b92c: mov r14, rcx
    r14 = v3413;

    // 0x18089b943: imul r8, r13
    r8 = v3403;

    // 0x18089b947: mov rsi, rdx
    rsi = v2905;

    // 0x18089b951: sub rsi, r12
    rsi = t6;

    // 0x18089b954: sub rsi, r8
    rsi = t7;

    // 0x18089b957: add r8, r12
    r8 = t8;

    // 0x18089b95a: mov r12, qword ptr [rbp - 0x10]
    r12 = v2848;

    // 0x18089b95e: imul rsi, r12
    rsi = v3476;

    // 0x18089b962: imul r9, r13
    r9 = v3443;

    // 0x18089b98e: mov r8, r10
    r8 = v2909;

    // 0x18089b9a1: imul r9, r13
    r9 = v3563;

    // 0x18089b9b5: mov rcx, qword ptr [r8 + rsi]
    rcx = v3523;

    // 0x18089b9cd: mov r8, r10
    r8 = v2909;

    // 0x18089b9e0: imul r9, r13
    r9 = v3627;

    // 0x18089b9f4: mov rcx, qword ptr [r8 + rsi]
    rcx = v3523;

    // 0x18089ba09: mov r8, r10
    r8 = v2909;

    // 0x18089ba1c: imul r9, r13
    r9 = v3691;

    // 0x18089ba20: mov rax, r13
    rax = v2878;

    // 0x18089ba33: mov rcx, qword ptr [r8 + rsi]
    rcx = v3523;

    // 0x18089ba3e: mov r13, qword ptr [rbp - 0x30]
    r13 = v2985;

    // 0x18089ba42: mov rsi, r13
    rsi = v3736;

    // 0x18089ba45: shr rsi, 0x23
    rsi = t9;

    // 0x18089ba49: lea r8, [r13 + 0xc]
    r8 = t10;

    // 0x18089ba57: and r8, rcx
    r8 = t11;

    // 0x18089ba5e: adc esi, 0
    rsi = t12;

    // 0x18089ba61: shl rsi, 0x23
    rsi = t13;

    // 0x18089ba65: or rsi, r8
    rsi = t14;

    // 0x18089ba68: sub rdx, rsi
    rdx = t15;

    // 0x18089ba6b: imul rdx, rdi
    rdx = v3789;

    // 0x18089ba86: mov r8, r11
    r8 = v2983;

    // 0x18089baac: imul r11, rax
    r11 = v3860;

    // 0x18089bab0: mov r13, rax
    r13 = v3703;

    // 0x18089bab7: mov r14, r10
    r14 = v2909;

    // 0x18089baca: imul r9, r12
    r9 = v3888;

    // 0x18089bae0: mov r12, rax
    r12 = v3917;

    // 0x18089bb0f: imul rsi, rax
    rsi = v3964;

    // 0x18089bb31: mov rcx, r10
    rcx = v2909;

    // 0x18089bb44: imul r9, rdi
    r9 = v4025;

    // 0x18089bb75: imul r8, rax
    r8 = v4064;

    // 0x18089bb85: mov r9, rdx
    r9 = v4002;

    // 0x18089bba0: mov rcx, rdx
    rcx = v4157;

    // 0x18089bba7: sub rcx, r9
    rcx = v4183;

    // 0x18089bbae: add rcx, r9
    rcx = v4133;

    // 0x18089bbdc: imul rsi, rdi
    rsi = v4248;

    // 0x18089bc0a: imul rdi, r12
    rdi = v4287;

    // 0x18089bc19: mov r10, rbx
    r10 = v2820;

    // 0x18089bc42: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3052;

    // 0x18089bc46: mov rdi, rdx
    rdi = v4397;

    // 0x18089bc49: xor rdi, rax
    rdi = v4395;

    // 0x18089bc50: mov rcx, rdi
    rcx = v4408;

    // 0x18089bc57: mov rsi, rdi
    rsi = v4408;

    // 0x18089bc6b: mov r9, rdx
    r9 = v4397;

    // 0x18089bc6e: xor r9, r8
    r9 = v4437;

    // 0x18089bc75: mov rcx, r9
    rcx = v4448;

    // 0x18089bc7c: mov r11, r9
    r11 = v4448;

    // 0x18089bcae: mov r8, rdx
    r8 = v4397;

    // 0x18089bcb1: xor r8, rdi
    r8 = v4516;

    // 0x18089bcb8: mov rcx, r8
    rcx = v4527;

    // 0x18089bcbf: mov r9, r8
    r9 = v4527;

    // 0x18089bcea: mov r9, rdx
    r9 = v4397;

    // 0x18089bced: xor r9, rdi
    r9 = v4583;

    // 0x18089bcf4: mov rcx, r9
    rcx = v4594;

    // 0x18089bcfb: mov r11, r9
    r11 = v4594;

    // 0x18089bd2f: mov r9, rdx
    r9 = v4397;

    // 0x18089bd32: xor r9, r8
    r9 = v4666;

    // 0x18089bd39: mov rcx, r9
    rcx = v4677;

    // 0x18089bd40: mov r11, r9
    r11 = v4677;

    // 0x18089bd72: mov r9, qword ptr [rbp - 0x60]
    r9 = v2970;

    // 0x18089bd76: mov r8, r9
    r8 = v4752;

    // 0x18089bd79: xor r8, rdi
    r8 = t16;

    // 0x18089bd7c: imul r8, rdi
    r8 = t17;

    // 0x18089bd80: mov rcx, r8
    rcx = v4763;

    // 0x18089bd83: shr rcx, 0x3c
    rcx = t18;

    // 0x18089bd87: mov rsi, r8
    rsi = v4763;

    // 0x18089bd8a: shr rsi, 0x20
    rsi = t19;

    // 0x18089bd8e: shr rsi, cl
    rsi = t20;

    // 0x18089bd95: xor rsi, r8
    rsi = t21;

    // 0x18089bd98: imul rsi, rdi
    rsi = t22;

    // 0x18089bda6: mov r8, r9
    r8 = v4752;

    // 0x18089bda9: xor r8, rdi
    r8 = t23;

    // 0x18089bdac: imul r8, rdi
    r8 = t24;

    // 0x18089bdb0: mov rcx, r8
    rcx = v4818;

    // 0x18089bdb3: shr rcx, 0x3c
    rcx = t25;

    // 0x18089bdb7: mov rax, r8
    rax = v4818;

    // 0x18089bdba: shr rax, 0x20
    rax = t26;

    // 0x18089bdbe: shr rax, cl
    rax = t27;

    // 0x18089bdc1: xor rax, r8
    rax = t28;

    // 0x18089bdc4: imul rax, rdi
    rax = t29;

    // 0x18089bdc8: xor rsi, rax
    rsi = t30;

    // 0x18089bdd5: xor rcx, rsi
    rcx = t31;

    // 0x18089bdd8: mov rdx, rcx
    rdx = v4867;

    // 0x18089bdec: mov r8, r9
    r8 = v4752;

    // 0x18089bdef: xor r8, rdi
    r8 = t32;

    // 0x18089bdf2: imul r8, rdi
    r8 = t33;

    // 0x18089bdf6: mov rcx, r8
    rcx = v4898;

    // 0x18089bdf9: shr rcx, 0x3c
    rcx = t34;

    // 0x18089bdfd: mov rsi, r8
    rsi = v4898;

    // 0x18089be00: shr rsi, 0x20
    rsi = t35;

    // 0x18089be04: shr rsi, cl
    rsi = t36;

    // 0x18089be07: xor rsi, r8
    rsi = t37;

    // 0x18089be0a: imul rsi, rdi
    rsi = t38;

    // 0x18089be0e: xor rsi, rax
    rsi = t39;

    // 0x18089be1b: mov r8, r9
    r8 = v4752;

    // 0x18089be1e: xor r8, rdi
    r8 = t40;

    // 0x18089be21: imul r8, rdi
    r8 = t41;

    // 0x18089be25: mov rcx, r8
    rcx = v4956;

    // 0x18089be28: shr rcx, 0x3c
    rcx = t42;

    // 0x18089be2c: mov r11, r8
    r11 = v4956;

    // 0x18089be2f: shr r11, 0x20
    r11 = t43;

    // 0x18089be33: shr r11, cl
    r11 = t44;

    // 0x18089be40: xor rcx, rsi
    rcx = t45;

    // 0x18089be43: mov rsi, rcx
    rsi = v4987;

    // 0x18089be4d: xor r11, r8
    r11 = t46;

    // 0x18089be50: imul r11, rdi
    r11 = t47;

    // 0x18089be54: xor r11, rax
    r11 = t48;

    // 0x18089be61: xor rcx, r11
    rcx = t49;

    // 0x18089be64: mov rdi, rcx
    rdi = v5027;

    // 0x18089be6e: mov r11, r10
    r11 = v4345;

    // 0x18089be8c: sub r12, rbx
    r12 = v5080;

    // 0x18089be96: imul r12, rcx
    r12 = v5090;

    // 0x18089be9a: mov rcx, rsi
    rcx = v4994;

    // 0x18089be9d: or rcx, rdx
    rcx = t50;

    // 0x18089bea0: or rcx, rdi
    rcx = t51;

    // 0x18089bea8: sete cl
    rcx = t52;

    // 0x18089beab: and ecx, r13d
    rcx = t53;

    // 0x18089beae: mov rdx, rcx
    rdx = v5123;

    // 0x18089bebf: mov rdi, r9
    rdi = v4752;

    // 0x18089bec2: xor rdi, rsi
    rdi = t54;

    // 0x18089bec5: imul rdi, rsi
    rdi = t55;

    // 0x18089bec9: mov rcx, rdi
    rcx = v5154;

    // 0x18089becc: shr rcx, 0x3c
    rcx = t56;

    // 0x18089bed0: mov r8, rdi
    r8 = v5154;

    // 0x18089bed3: shr r8, 0x20
    r8 = t57;

    // 0x18089bed7: shr r8, cl
    r8 = t58;

    // 0x18089beda: xor r8, rdi
    r8 = t59;

    // 0x18089bedd: imul r8, rsi
    r8 = t60;

    // 0x18089bee1: xor r8, rax
    r8 = t61;

    // 0x18089beeb: mov rax, qword ptr [rbp - 0x38]
    rax = v2794;

    // 0x18089beef: add rax, rbx
    rax = v5212;

    // 0x18089bef9: add rbx, r12
    rbx = v5098;

    // 0x18089befc: mov rax, r8
    rax = v5194;

    // 0x18089beff: sub rax, rbx
    rax = t62;

    // 0x18089bf0c: add r14, rax
    r14 = t63;

    // 0x18089bf19: mov r9, qword ptr [rbp - 0x88]
    r9 = v3391;

    // 0x18089bf20: mov rdi, r9
    rdi = v5263;

    // 0x18089bf23: xor rdi, rsi
    rdi = t64;

    // 0x18089bf26: imul rdi, rsi
    rdi = t65;

    // 0x18089bf2a: mov rcx, rdi
    rcx = v5274;

    // 0x18089bf2d: shr rcx, 0x3c
    rcx = t66;

    // 0x18089bf31: mov rax, rdi
    rax = v5274;

    // 0x18089bf34: shr rax, 0x20
    rax = t67;

    // 0x18089bf38: shr rax, cl
    rax = t68;

    // 0x18089bf45: mov r10, r9
    r10 = v5263;

    // 0x18089bf48: xor r10, r8
    r10 = t69;

    // 0x18089bf4b: imul r10, r8
    r10 = t70;

    // 0x18089bf4f: mov rcx, r10
    rcx = v5314;

    // 0x18089bf52: shr rcx, 0x3c
    rcx = t71;

    // 0x18089bf56: mov r15, r10
    r15 = v5314;

    // 0x18089bf59: shr r15, 0x20
    r15 = t72;

    // 0x18089bf5d: shr r15, cl
    r15 = t73;

    // 0x18089bf60: xor rax, rdi
    rax = t74;

    // 0x18089bf63: imul rax, rsi
    rax = t75;

    // 0x18089bf67: xor r15, r10
    r15 = t76;

    // 0x18089bf6a: imul r15, r8
    r15 = t77;

    // 0x18089bf6e: xor r15, rax
    r15 = t78;

    // 0x18089bf7b: xor rsi, r15
    rsi = t79;

    // 0x18089bf88: mov r8, r9
    r8 = v5263;

    // 0x18089bf8b: xor r8, rdi
    r8 = t80;

    // 0x18089bf8e: imul r8, rdi
    r8 = t81;

    // 0x18089bf92: mov rcx, r8
    rcx = v5392;

    // 0x18089bf95: shr rcx, 0x3c
    rcx = t82;

    // 0x18089bf99: mov r10, r8
    r10 = v5392;

    // 0x18089bf9c: shr r10, 0x20
    r10 = t83;

    // 0x18089bfa0: shr r10, cl
    r10 = t84;

    // 0x18089bfa3: xor r10, r8
    r10 = t85;

    // 0x18089bfa6: imul r10, rdi
    r10 = t86;

    // 0x18089bfaa: xor r10, rax
    r10 = t87;

    // 0x18089bfb7: xor rcx, r10
    rcx = t88;

    // 0x18089bfba: imul r14, rdx
    r14 = t89;

    // 0x18089bfc2: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2848;

    // 0x18089bfcc: add rbx, r14
    rbx = t90;

    // 0x18089bfd9: sub r14, rbx
    r14 = t91;

    // 0x18089bfe4: imul r14, rdi
    r14 = v5484;

    // 0x18089bfe8: or rcx, rsi
    rcx = t92;

    // 0x18089bfeb: sete sil
    rsi = t93;

    // 0x18089bfef: and sil, dl
    rsi = t94;

    // 0x18089bffc: mov r8, r9
    r8 = v5263;

    // 0x18089bfff: xor r8, rdx
    r8 = t95;

    // 0x18089c002: imul r8, rdx
    r8 = t96;

    // 0x18089c006: mov rcx, r8
    rcx = v5536;

    // 0x18089c009: shr rcx, 0x3c
    rcx = t97;

    // 0x18089c00d: mov r10, r8
    r10 = v5536;

    // 0x18089c010: shr r10, 0x20
    r10 = t98;

    // 0x18089c014: shr r10, cl
    r10 = t99;

    // 0x18089c017: xor r10, r8
    r10 = t100;

    // 0x18089c01a: imul r10, rdx
    r10 = t101;

    // 0x18089c01e: xor r10, rax
    r10 = t102;

    // 0x18089c031: sete r13b
    r13 = t103;

    // 0x18089c035: movzx ecx, sil
    rcx = t104;

    // 0x18089c039: and r13d, ecx
    r13 = t105;

    // 0x18089c046: mov rsi, r9
    rsi = v5263;

    // 0x18089c049: xor rsi, rdx
    rsi = t106;

    // 0x18089c04c: imul rsi, rdx
    rsi = t107;

    // 0x18089c050: mov rcx, rsi
    rcx = v5625;

    // 0x18089c053: shr rcx, 0x3c
    rcx = t108;

    // 0x18089c057: mov r8, rsi
    r8 = v5625;

    // 0x18089c05a: shr r8, 0x20
    r8 = t109;

    // 0x18089c05e: shr r8, cl
    r8 = t110;

    // 0x18089c061: xor r8, rsi
    r8 = t111;

    // 0x18089c064: imul r8, rdx
    r8 = t112;

    // 0x18089c068: xor r8, rax
    r8 = t113;

    // 0x18089c06b: sub r8, rbx
    r8 = t114;

    // 0x18089c06e: sub r8, r14
    r8 = t115;

    // 0x18089c07b: add r9, r8
    r9 = t116;

    // 0x18089c07e: imul r9, r13
    r9 = t117;

    // 0x18089c082: lea rax, [r14 + r9]
    rax = t118;

    // 0x18089c08d: add rax, rbx
    rax = t119;

    // 0x18089c09a: sub r11, rax
    r11 = t120;

    // 0x18089c0a7: mov r15, qword ptr [rbp - 0x70]
    r15 = v4002;

    // 0x18089c0ab: mov r10, r15
    r10 = v5735;

    // 0x18089c0ae: xor r10, r8
    r10 = v5733;

    // 0x18089c0b5: mov rcx, r10
    rcx = v5746;

    // 0x18089c0bc: mov rsi, r10
    rsi = v5746;

    // 0x18089c0d0: mov rdx, r15
    rdx = v5735;

    // 0x18089c0d3: xor rdx, rdi
    rdx = v5775;

    // 0x18089c0da: mov rcx, rdx
    rcx = v5786;

    // 0x18089c0e1: mov rax, rdx
    rax = v5786;

    // 0x18089c113: mov rdx, r15
    rdx = v5735;

    // 0x18089c116: xor rdx, rax
    rdx = v5853;

    // 0x18089c11d: mov rcx, rdx
    rcx = v5864;

    // 0x18089c124: mov rdi, rdx
    rdi = v5864;

    // 0x18089c145: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3919;

    // 0x18089c14b: mov r10, qword ptr [rbp - 0x40]
    r10 = v4345;

    // 0x18089c159: imul r11, rcx
    r11 = v5725;

    // 0x18089c16f: mov rdi, r15
    rdi = v5735;

    // 0x18089c172: xor rdi, rdx
    rdi = v5966;

    // 0x18089c179: mov rcx, rdi
    rcx = v5977;

    // 0x18089c180: mov r8, rdi
    r8 = v5977;

    // 0x18089c1ae: mov r8, rcx
    r8 = v6040;

    // 0x18089c1bb: mov rdx, r15
    rdx = v5735;

    // 0x18089c1be: xor rdx, rax
    rdx = v6049;

    // 0x18089c1c5: mov rcx, rdx
    rcx = v6060;

    // 0x18089c1cc: mov rdi, rdx
    rdi = v6060;

    // 0x18089c1e0: sub rdi, rbx
    rdi = t121;

    // 0x18089c1e3: sub rdi, r14
    rdi = t122;

    // 0x18089c1e6: sub rdi, r9
    rdi = t123;

    // 0x18089c1e9: sub rdi, r11
    rdi = t124;

    // 0x18089c1f6: add rax, rdi
    rax = t125;

    // 0x18089c200: add r12, qword ptr [rbp - 0x20]
    r12 = t126;

    // 0x18089c204: add r12, qword ptr [rbp - 0xa8]
    r12 = t127;

    // 0x18089c20b: add r12, r11
    r12 = t128;

    // 0x18089c223: add r12, rcx
    r12 = t129;

    // 0x18089c226: add r12, rax
    r12 = v6198;

    // 0x18089c23a: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3657;

    // 0x18089c24e: mov rax, qword ptr [rbp - 0x80]
    rax = v5123;

    // 0x18089c252: or rax, qword ptr [rbp - 0x90]
    rax = t130;

    // 0x18089c25d: imul rcx, rax
    rcx = t131;

    // 0x18089c261: add rcx, rdx
    rcx = t132;

    // 0x18089c264: or r13, qword ptr [rbp - 0x50]
    r13 = t133;

    // 0x18089c26c: mov r14, qword ptr [rbp - 0x18]
    r14 = v2807;

    // 0x18089c270: mov r10, r14
    r10 = v6304;

    // 0x18089c273: sub r10, rcx
    r10 = t134;

    // 0x18089c276: imul r10, r13
    r10 = t135;

    // 0x18089c27a: add r10, rcx
    r10 = t136;

    // 0x18089c280: or eax, r14d
    rax = t137;

    // 0x18089c283: lea edx, [r15 + r14]
    rdx = t138;

    // 0x18089c287: mov ecx, edx
    rcx = t138;

    // 0x18089c28b: mov r12, r8
    r12 = v6047;

    // 0x18089c28e: or r12, qword ptr [rbp - 0x10]
    r12 = v5933;

    // 0x18089c29b: mov edi, r14d
    rdi = t139;

    // 0x18089c29e: and edi, eax
    rdi = t140;

    // 0x18089c2a0: and ecx, eax
    rcx = t141;

    // 0x18089c2a4: mov r8, r15
    r8 = v5735;

    // 0x18089c2a7: mov rbx, r15
    rbx = v5735;

    // 0x18089c2ae: mov r11, r14
    r11 = v6304;

    // 0x18089c2b1: shr r11, 0x1c
    r11 = t142;

    // 0x18089c2b5: mov r15d, r11d
    r15 = t143;

    // 0x18089c2b8: and r15d, eax
    r15 = t144;

    // 0x18089c2bb: lea r9d, [r8 + r11]
    r9 = t145;

    // 0x18089c2bf: or r11d, r8d
    r11 = t146;

    // 0x18089c2ce: seta dil
    rdi = t147;

    // 0x18089c2d2: add r9d, esi
    r9 = t145;

    // 0x18089c2d5: mov ecx, r9d
    rcx = t145;

    // 0x18089c2d8: and ecx, eax
    rcx = t148;

    // 0x18089c2dd: sub r9d, edi
    r9 = t149;

    // 0x18089c2e0: and eax, r9d
    rax = t150;

    // 0x18089c2e3: shl r9, 0x1c
    r9 = t151;

    // 0x18089c2e7: or rdx, r9
    rdx = v6518;

    // 0x18089c2ea: mov r9, rbx
    r9 = v6401;

    // 0x18089c2f1: shr r14, 0x38
    r14 = t152;

    // 0x18089c2f8: or r13b, r14b
    r13 = t153;

    // 0x18089c317: seta al
    rax = t154;

    // 0x18089c31a: add r11d, edi
    r11 = t155;

    // 0x18089c31d: neg r11d
    r11 = t156;

    // 0x18089c327: sete cl
    rcx = t157;

    // 0x18089c32a: add r9b, r14b
    r9 = t153;

    // 0x18089c32d: add r9b, sil
    r9 = t153;

    // 0x18089c330: and dil, cl
    rdi = t158;

    // 0x18089c333: or dil, al
    rdi = t159;

    // 0x18089c336: add dil, r13b
    rdi = t160;

    // 0x18089c339: sub r9b, dil
    r9 = t161;

    // 0x18089c346: and rdi, rdx
    rdi = t162;

    // 0x18089c349: movzx eax, r9b
    rax = t163;

    // 0x18089c34d: shl rax, 0x38
    rax = t164;

    // 0x18089c351: or rdi, rax
    rdi = t165;

    // 0x18089c354: mov rax, rdi
    rax = v6701;

    // 0x18089c357: sub rax, r10
    rax = t166;

    // 0x18089c35a: imul rax, r12
    rax = v6710;

    // 0x18089c35e: add rax, r10
    rax = t167;

    // 0x18089c361: mov r10, qword ptr [rbp - 0xb8]
    r10 = v5027;

    // 0x18089c368: or r10, qword ptr [rbp - 0xc0]
    r10 = t168;

    // 0x18089c379: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4345;

    // 0x18089c393: mov r14, rsi
    r14 = v6741;

    // 0x18089c3a8: or r10, qword ptr [rbp - 0xc8]
    r10 = t169;

    // 0x18089c3af: mov r10, qword ptr [rbp - 0x78]
    r10 = v2792;

    // 0x18089c3b3: mov r11, qword ptr [rbp - 0x20]
    r11 = v6206;

    // 0x18089c3be: setne r12b
    r12 = t170;

    // 0x18089c3d3: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5194;

    // 0x18089c3da: add rcx, qword ptr [rbp - 0x38]
    rcx = t171;

    // 0x18089c3de: mov rax, qword ptr [rbp - 0x70]
    rax = v4002;

    // 0x18089c3e2: sub rcx, rax
    rcx = v6866;

    // 0x18089c3ef: add rbx, rcx
    rbx = t172;

    // 0x18089c3ff: mov r11, qword ptr [rbp - 0x80]
    r11 = v5123;

    // 0x18089c403: imul rbx, r11
    rbx = t173;

    // 0x18089c407: add rbx, rax
    rbx = v6905;

    // 0x18089c423: mov rcx, r10
    rcx = v6896;

    // 0x18089c426: or rcx, rax
    rcx = v6962;

    // 0x18089c429: mov rax, qword ptr [rbp - 0x30]
    rax = v2985;

    // 0x18089c42d: sub rax, rcx
    rax = v6978;

    // 0x18089c430: or rdx, r11
    rdx = v6903;

    // 0x18089c433: imul rdx, rax
    rdx = t174;

    // 0x18089c437: add rdx, rcx
    rdx = v6995;

    // 0x18089c447: sub rax, rdx
    rax = t175;

    // 0x18089c454: add rcx, rax
    rcx = t176;

    // 0x18089c472: mov r13, qword ptr [rbp - 0x90]
    r13 = v5062;

    // 0x18089c479: imul r10, r13
    r10 = v7044;

    // 0x18089c487: imul r13, rax
    r13 = v7052;

    // 0x18089c49e: imul rax, r11
    rax = t177;

    // 0x18089c4a2: mov r11, rax
    r11 = v7076;

    // 0x18089c4a9: or r12b, r8b
    r12 = t170;

    // 0x18089c4ac: and sil, r12b
    rsi = t178;

    // 0x18089c4af: movzx esi, sil
    rsi = t179;

    // 0x18089c4b3: mov r12, qword ptr [rbp - 0x58]
    r12 = v6286;

    // 0x18089c4b7: imul rcx, r12
    rcx = t180;

    // 0x18089c4bb: mov r14, qword ptr [rbp - 0x10]
    r14 = v5933;

    // 0x18089c4bf: or r14, r12
    r14 = t181;

    // 0x18089c4c2: mov rax, qword ptr [rbp - 0x68]
    rax = v4133;

    // 0x18089c4c6: add rax, r15
    rax = v7036;

    // 0x18089c4c9: imul rax, qword ptr [rbp - 0x28]
    rax = t182;

    // 0x18089c4d2: mov r8, qword ptr [rbp - 0x48]
    r8 = v3052;

    // 0x18089c4d6: add r8, r15
    r8 = v7036;

    // 0x18089c4d9: sub r8, rax
    r8 = t183;

    // 0x18089c4dc: imul r8, r12
    r8 = t184;

    // 0x18089c4e4: sub r13, r11
    r13 = t185;

    // 0x18089c4f1: add r11, r13
    r11 = t186;

    // 0x18089c4f4: imul r11, r12
    r11 = t187;

    // 0x18089c4f8: or r12, rsi
    r12 = t188;

    // 0x18089c4fb: mov rax, qword ptr [rbp - 0x60]
    rax = t189;

    // 0x18089c4ff: imul rax, r12
    rax = t190;

    // 0x18089c503: add r9, qword ptr [rbp - 0xa0]
    r9 = t191;

    // 0x18089c50a: sub r9, rax
    r9 = t192;

    // 0x18089c50d: mov rbx, qword ptr [rbp - 0x50]
    rbx = v6353;

    // 0x18089c511: imul r9, rbx
    r9 = v7227;

    // 0x18089c515: add rax, qword ptr [rbp - 0x18]
    rax = t193;

    // 0x18089c519: add rax, r9
    rax = t194;

    // 0x18089c51c: mov r8, qword ptr [rbp - 0x78]
    r8 = v2792;

    // 0x18089c524: add rcx, rdx
    rcx = t195;

    // 0x18089c527: sub rdi, rcx
    rdi = t196;

    // 0x18089c52a: imul rdi, rbx
    rdi = v7278;

    // 0x18089c52e: add rdi, rcx
    rdi = t197;

    // 0x18089c53f: mov rax, qword ptr [rbp - 0x40]
    rax = v4345;

    // 0x18089c546: mov rdi, qword ptr [rbp - 0x128]
    rdi = v2998;

    // 0x18089c54d: sub rdi, rcx
    rdi = t198;

    // 0x18089c55a: add rdx, rdi
    rdx = t199;

    // 0x18089c55d: imul rdx, r12
    rdx = t200;

    // 0x18089c571: sub rdi, rdx
    rdi = t201;

    // 0x18089c57e: add r9, rdi
    r9 = t202;

    // 0x18089c581: add rdx, rcx
    rdx = t203;

    // 0x18089c58e: add rcx, rdx
    rcx = t204;

    // 0x18089c591: imul r9, rbx
    r9 = v7371;

    // 0x18089c595: add rcx, r9
    rcx = t205;

    // 0x18089c59f: mov rax, qword ptr [rbp - 0x118]
    rax = v3296;

    // 0x18089c5a6: add rax, qword ptr [rbp - 0x88]
    rax = t206;

    // 0x18089c5ad: sub rax, qword ptr [rbp - 0xd8]
    rax = t207;

    // 0x18089c5b4: or r14, qword ptr [rbp - 0xb0]
    r14 = v7119;

    // 0x18089c5bb: or rsi, r14
    rsi = t208;

    // 0x18089c5be: mov rdi, r14
    rdi = v7438;

    // 0x18089c5c1: imul rsi, rax
    rsi = t209;

    // 0x18089c5c5: add rsi, qword ptr [rbp - 0x120]
    rsi = t210;

    // 0x18089c5d3: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3013;

    // 0x18089c5da: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3801;

    // 0x18089c5e1: sub rdx, rsi
    rdx = t211;

    // 0x18089c5e4: imul rdx, r12
    rdx = t212;

    // 0x18089c5e8: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3039;

    // 0x18089c5ef: mov eax, ecx
    rax = t213;

    // 0x18089c5f1: sub rax, rsi
    rax = t214;

    // 0x18089c5f4: sub rax, rdx
    rax = t215;

    // 0x18089c5f7: add rdx, rsi
    rdx = t216;

    // 0x18089c5fa: imul rax, rbx
    rax = v7506;

    // 0x18089c5fe: add rax, rdx
    rax = t217;

    // 0x18089c608: mov rax, qword ptr [rbp - 0x108]
    rax = v3593;

    // 0x18089c60f: mov r14, qword ptr [rbp - 0x18]
    r14 = v6845;

    // 0x18089c616: mov r9, qword ptr [rbp - 0x28]
    r9 = v6256;

    // 0x18089c61a: imul r14, r9
    r14 = t218;

    // 0x18089c61e: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3026;

    // 0x18089c625: sub rdx, rax
    rdx = t219;

    // 0x18089c628: add rax, r14
    rax = t220;

    // 0x18089c62b: sub rdx, r14
    rdx = t221;

    // 0x18089c62e: imul rdx, rdi
    rdx = t222;

    // 0x18089c632: add rdx, rax
    rdx = t223;

    // 0x18089c63c: mov rax, qword ptr [rbp - 0x100]
    rax = v3723;

    // 0x18089c646: imul rsi, r9
    rsi = t224;

    // 0x18089c64a: sub rcx, rax
    rcx = t225;

    // 0x18089c64d: add rax, rsi
    rax = t226;

    // 0x18089c650: sub rcx, rsi
    rcx = t227;

    // 0x18089c653: imul rcx, rdi
    rcx = t228;

    // 0x18089c657: add rcx, rax
    rcx = t229;

    // 0x18089c661: add r15, qword ptr [rbp - 0xe0]
    r15 = v7036;

    // 0x18089c668: mov rax, qword ptr [rbp - 0x68]
    rax = v7136;

    // 0x18089c66c: sub r15, rax
    r15 = t230;

    // 0x18089c66f: add rax, qword ptr [rbp - 0x110]
    rax = t231;

    // 0x18089c676: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7169;

    // 0x18089c67a: sub r15, rcx
    r15 = t232;

    // 0x18089c67d: add rax, rcx
    rax = t233;

    // 0x18089c680: imul r15, rbx
    r15 = v7701;

    // 0x18089c684: add rax, r15
    rax = t234;

    // 0x18089c68e: mov rax, qword ptr [rbp - 0x38]
    rax = v6909;

    // 0x18089c6c5: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2983;

    // 0x18089c6dd: sub r13, r11
    r13 = t235;

    // 0x18089c6ea: add rax, r13
    rax = t236;

    // 0x18089c6ed: imul rax, rbx
    rax = v7824;

    // 0x18089c6f4: add r10, qword ptr [rbp - 0x30]
    r10 = t237;

    // 0x18089c6f8: add r10, r11
    r10 = t238;

    // 0x18089c6fb: add r10, rax
    r10 = t239;

    // 0x18089c708: add rax, r10
    rax = t240;

    // 0x18089c70b: add rax, qword ptr [rbp - 0x20]
    rax = t241;

    // 0x18089c70f: mov r12, r8
    r12 = v7257;

    // 0x18089c719: pop rbp
    rbp = v2057;

    // 0x1803b9264: mov rsp, r12
    rsp = v7886;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6722;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7249;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7290;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7401;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7458;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7526;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7593;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7654;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7721;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1801ddadf: mov r15, r8
    r15 = v7920;

    // 0x1801ddae2: mov r14, rdx
    r14 = v7930;

    // 0x1801ddae5: mov rax, rcx
    rax = v7928;

    // 0x1801ddae8: mov bl, byte ptr [rsp + 0x128]
    rbx = t242;

    // 0x1801ddaef: mov rsi, qword ptr [rsp + 0x120]
    rsi = v4208;

    // 0x1801ddb01: imul r8, rdx
    r8 = t243;

    // 0x1801ddb05: mov rdi, r8
    rdi = v8108;

    // 0x1801ddb08: shr rdi, 0x20
    rdi = t244;

    // 0x1801ddb0c: mov rcx, r8
    rcx = v8108;

    // 0x1801ddb0f: shr rcx, 0x3c
    rcx = t245;

    // 0x1801ddb13: shr rdi, cl
    rdi = t246;

    // 0x1801ddb16: xor rdi, r8
    rdi = t247;

    // 0x1801ddb19: imul rdi, rdx
    rdi = t248;

    // 0x1801ddb1d: xor rdi, r15
    rdi = t249;

    // 0x1801ddb24: or rsi, rax
    rsi = v8100;

    // 0x1801ddb31: lea r13, [rsi + 0x23e0]
    r13 = t250;

    // 0x1801ddb42: imul rax, rdi
    rax = t251;

    // 0x1801ddb50: xor rcx, r15
    rcx = t252;

    // 0x1801ddb53: xor rcx, rax
    rcx = t253;

    // 0x1801ddb60: imul rax, rdi
    rax = t254;

    // 0x1801ddb6b: sub r8, rax
    r8 = t255;

    // 0x1801ddb6e: mov rdx, r13
    rdx = v8183;

    // 0x1801ddb71: call r8
    rsp = 0x7fff001feef8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t256;
    *(uint8_t*)0x7fff001fee4e = t257;
    *(uint8_t*)0x7fff001fee4d = t258;
    *(uint8_t*)0x7fff001fee4c = t259;
    *(uint8_t*)0x7fff001fee4b = t260;
    *(uint8_t*)0x7fff001fee4a = t261;
    *(uint8_t*)0x7fff001fee49 = t262;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t263;
    *(uint8_t*)0x7fff001fee7e = t264;
    *(uint8_t*)0x7fff001fee7d = t265;
    *(uint8_t*)0x7fff001fee7c = t266;
    *(uint8_t*)0x7fff001fee7b = t267;
    *(uint8_t*)0x7fff001fee7a = t268;
    *(uint8_t*)0x7fff001fee79 = t269;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t270;
    *(uint8_t*)0x7fff001fee26 = t271;
    *(uint8_t*)0x7fff001fee25 = t272;
    *(uint8_t*)0x7fff001fee24 = t273;
    *(uint8_t*)0x7fff001fee23 = t274;
    *(uint8_t*)0x7fff001fee22 = t275;
    *(uint8_t*)0x7fff001fee21 = t276;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t277;
    *(uint8_t*)0x7fff001feebe = t278;
    *(uint8_t*)0x7fff001feebd = t279;
    *(uint8_t*)0x7fff001feebc = t280;
    *(uint8_t*)0x7fff001feebb = t281;
    *(uint8_t*)0x7fff001feeba = t282;
    *(uint8_t*)0x7fff001feeb9 = t283;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t284;
    *(uint8_t*)0x7fff001feec6 = t285;
    *(uint8_t*)0x7fff001feec5 = t286;
    *(uint8_t*)0x7fff001feec4 = t287;
    *(uint8_t*)0x7fff001feec3 = t288;
    *(uint8_t*)0x7fff001feec2 = t289;
    *(uint8_t*)0x7fff001feec1 = t290;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t291;
    *(uint8_t*)0x7fff001feee6 = t292;
    *(uint8_t*)0x7fff001feee5 = t293;
    *(uint8_t*)0x7fff001feee4 = t294;
    *(uint8_t*)0x7fff001feee3 = t295;
    *(uint8_t*)0x7fff001feee2 = t296;
    *(uint8_t*)0x7fff001feee1 = t297;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t298;
    *(uint8_t*)0x7fff001feefe = t299;
    *(uint8_t*)0x7fff001feefd = t300;
    *(uint8_t*)0x7fff001feefc = t301;
    *(uint8_t*)0x7fff001feefb = t302;
    *(uint8_t*)0x7fff001feefa = t303;
    *(uint8_t*)0x7fff001feef9 = t304;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t305;
    *(uint8_t*)0x7fff001fef0e = t306;
    *(uint8_t*)0x7fff001fef0d = t307;
    *(uint8_t*)0x7fff001fef0c = t308;
    *(uint8_t*)0x7fff001fef0b = t309;
    *(uint8_t*)0x7fff001fef0a = t310;
    *(uint8_t*)0x7fff001fef09 = t311;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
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
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t312;
    *(uint8_t*)0x7fff001fef36 = t313;
    *(uint8_t*)0x7fff001fef35 = t314;
    *(uint8_t*)0x7fff001fef34 = t315;
    *(uint8_t*)0x7fff001fef33 = t316;
    *(uint8_t*)0x7fff001fef32 = t317;
    *(uint8_t*)0x7fff001fef31 = t318;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t319;
    *(uint8_t*)0x7fff001fef66 = t320;
    *(uint8_t*)0x7fff001fef65 = t321;
    *(uint8_t*)0x7fff001fef64 = t322;
    *(uint8_t*)0x7fff001fef63 = t323;
    *(uint8_t*)0x7fff001fef62 = t324;
    *(uint8_t*)0x7fff001fef61 = t325;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t326;
    *(uint8_t*)0x7fff001fef7e = t327;
    *(uint8_t*)0x7fff001fef7d = t328;
    *(uint8_t*)0x7fff001fef7c = t329;
    *(uint8_t*)0x7fff001fef7b = t330;
    *(uint8_t*)0x7fff001fef7a = t331;
    *(uint8_t*)0x7fff001fef79 = t332;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t333;
    *(uint8_t*)0x7fff001fefbe = t334;
    *(uint8_t*)0x7fff001fefbd = t335;
    *(uint8_t*)0x7fff001fefbc = t336;
    *(uint8_t*)0x7fff001fefbb = t337;
    *(uint8_t*)0x7fff001fefba = t338;
    *(uint8_t*)0x7fff001fefb9 = t339;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803988fa: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1816c369a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1816c36ab: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18089b6cc: push rbp
    *(uint8_t*)0x7fff001fee37 = t333;
    *(uint8_t*)0x7fff001fee36 = t334;
    *(uint8_t*)0x7fff001fee35 = t335;
    *(uint8_t*)0x7fff001fee34 = t336;
    *(uint8_t*)0x7fff001fee33 = t337;
    *(uint8_t*)0x7fff001fee32 = t338;
    *(uint8_t*)0x7fff001fee31 = t339;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18089b6de: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x18089b6e7: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t340;
    *(uint8_t*)0x7fff001fee1e = t341;
    *(uint8_t*)0x7fff001fee1d = t342;
    *(uint8_t*)0x7fff001fee1c = t343;
    *(uint8_t*)0x7fff001fee1b = t344;
    *(uint8_t*)0x7fff001fee1a = t345;
    *(uint8_t*)0x7fff001fee19 = t346;
    *(uint64_t*)0x7fff001fee18 = v2807;

    // 0x18089b70b: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x47086791bef1f38c;

    // 0x18089b711: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2848;

    // 0x18089b722: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x911bdad41783861e;

    // 0x18089b73a: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x911bdad41783861d;

    // 0x18089b741: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18089b776: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x18089b77e: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t347;
    *(uint8_t*)0x7fff001fedd6 = t348;
    *(uint8_t*)0x7fff001fedd5 = t349;
    *(uint8_t*)0x7fff001fedd4 = t350;
    *(uint8_t*)0x7fff001fedd3 = t351;
    *(uint8_t*)0x7fff001fedd2 = t352;
    *(uint8_t*)0x7fff001fedd1 = t353;
    *(uint64_t*)0x7fff001fedd0 = v2970;

    // 0x18089b78a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t354;
    *(uint8_t*)0x7fff001fee06 = t355;
    *(uint8_t*)0x7fff001fee05 = t356;
    *(uint8_t*)0x7fff001fee04 = t357;
    *(uint8_t*)0x7fff001fee03 = t358;
    *(uint8_t*)0x7fff001fee02 = t359;
    *(uint8_t*)0x7fff001fee01 = t360;
    *(uint64_t*)0x7fff001fee00 = v2985;

    // 0x18089b795: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t361;
    *(uint8_t*)0x7fff001fed0e = t362;
    *(uint8_t*)0x7fff001fed0d = t363;
    *(uint8_t*)0x7fff001fed0c = t364;
    *(uint8_t*)0x7fff001fed0b = t365;
    *(uint8_t*)0x7fff001fed0a = t366;
    *(uint8_t*)0x7fff001fed09 = t367;
    *(uint64_t*)0x7fff001fed08 = v2998;

    // 0x18089b7aa: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t368;
    *(uint8_t*)0x7fff001fecfe = t369;
    *(uint8_t*)0x7fff001fecfd = t370;
    *(uint8_t*)0x7fff001fecfc = t371;
    *(uint8_t*)0x7fff001fecfb = t372;
    *(uint8_t*)0x7fff001fecfa = t373;
    *(uint8_t*)0x7fff001fecf9 = t374;
    *(uint64_t*)0x7fff001fecf8 = v3013;

    // 0x18089b7b8: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t375;
    *(uint8_t*)0x7fff001fed96 = t376;
    *(uint8_t*)0x7fff001fed95 = t377;
    *(uint8_t*)0x7fff001fed94 = t378;
    *(uint8_t*)0x7fff001fed93 = t379;
    *(uint8_t*)0x7fff001fed92 = t380;
    *(uint8_t*)0x7fff001fed91 = t381;
    *(uint64_t*)0x7fff001fed90 = v3026;

    // 0x18089b7c6: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t382;
    *(uint8_t*)0x7fff001fed06 = t383;
    *(uint8_t*)0x7fff001fed05 = t384;
    *(uint8_t*)0x7fff001fed04 = t385;
    *(uint8_t*)0x7fff001fed03 = t386;
    *(uint8_t*)0x7fff001fed02 = t387;
    *(uint8_t*)0x7fff001fed01 = t388;
    *(uint64_t*)0x7fff001fed00 = v3039;

    // 0x18089b7d4: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v3052;

    // 0x18089b7e2: mov qword ptr [r8 + rsi], r9
    *(uint8_t*)0x7fff001fecf7 = t389;
    *(uint8_t*)0x7fff001fecf6 = t390;
    *(uint8_t*)0x7fff001fecf5 = t391;
    *(uint8_t*)0x7fff001fecf4 = t392;
    *(uint8_t*)0x7fff001fecf3 = t393;
    *(uint8_t*)0x7fff001fecf2 = t394;
    *(uint8_t*)0x7fff001fecf1 = t395;
    *(uint64_t*)0x7fff001fecf0 = v3011;

    // 0x18089b81d: mov qword ptr [r8 + rsi], rax
    *(uint8_t*)0x7fff001fecf7 = t382;
    *(uint8_t*)0x7fff001fecf6 = t383;
    *(uint8_t*)0x7fff001fecf5 = t384;
    *(uint8_t*)0x7fff001fecf4 = t385;
    *(uint8_t*)0x7fff001fecf3 = t386;
    *(uint8_t*)0x7fff001fecf2 = t387;
    *(uint8_t*)0x7fff001fecf1 = t388;
    *(uint64_t*)0x7fff001fecf0 = v3039;

    // 0x18089b855: mov qword ptr [r8 + rsi], r12
    *(uint8_t*)0x7fff001fecf7 = t340;
    *(uint8_t*)0x7fff001fecf6 = t341;
    *(uint8_t*)0x7fff001fecf5 = t342;
    *(uint8_t*)0x7fff001fecf4 = t343;
    *(uint8_t*)0x7fff001fecf3 = t344;
    *(uint8_t*)0x7fff001fecf2 = t345;
    *(uint8_t*)0x7fff001fecf1 = t346;
    *(uint64_t*)0x7fff001fecf0 = v2807;

    // 0x18089b88d: mov qword ptr [r8 + rsi], rcx
    *(uint8_t*)0x7fff001fecf7 = t375;
    *(uint8_t*)0x7fff001fecf6 = t376;
    *(uint8_t*)0x7fff001fecf5 = t377;
    *(uint8_t*)0x7fff001fecf4 = t378;
    *(uint8_t*)0x7fff001fecf3 = t379;
    *(uint8_t*)0x7fff001fecf2 = t380;
    *(uint8_t*)0x7fff001fecf1 = t381;
    *(uint64_t*)0x7fff001fecf0 = v3026;

    // 0x18089b8c5: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x8b;
    *(uint8_t*)0x7fff001fed1e = 0xe3;
    *(uint8_t*)0x7fff001fed1d = 0xab;
    *(uint8_t*)0x7fff001fed1c = 0x81;
    *(uint8_t*)0x7fff001fed1b = 0xad;
    *(uint8_t*)0x7fff001fed1a = 0xdb;
    *(uint8_t*)0x7fff001fed19 = 0x92;
    *(uint64_t*)0x7fff001fed18 = v3296;

    // 0x18089b8e4: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x74;
    *(uint8_t*)0x7fff001fed16 = 0x1c;
    *(uint8_t*)0x7fff001fed15 = 0xd4;
    *(uint8_t*)0x7fff001fed14 = 0x7d;
    *(uint8_t*)0x7fff001fed13 = 0x52;
    *(uint8_t*)0x7fff001fed12 = 0x44;
    *(uint8_t*)0x7fff001fed11 = 0x5d;
    *(uint64_t*)0x7fff001fed10 = v3331;

    // 0x18089b8eb: mov qword ptr [r9 + rcx], r8
    *(uint64_t*)0x7fff001fecf0 = v3277;

    // 0x18089b8ff: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x7f;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xb6;
    *(uint64_t*)0x7fff001fed38 = v2983;

    // 0x18089b92f: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xbc;
    *(uint8_t*)0x7fff001fed4e = 0x43;
    *(uint8_t*)0x7fff001fed4d = 0x27;
    *(uint8_t*)0x7fff001fed4c = 0xd5;
    *(uint8_t*)0x7fff001fed4b = 0xd6;
    *(uint8_t*)0x7fff001fed4a = 0x16;
    *(uint8_t*)0x7fff001fed49 = 0x90;
    *(uint64_t*)0x7fff001fed48 = v3413;

    // 0x18089b94a: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = t396;
    *(uint8_t*)0x7fff001fedae = t397;
    *(uint8_t*)0x7fff001fedad = t398;
    *(uint8_t*)0x7fff001fedac = t399;
    *(uint8_t*)0x7fff001fedab = t400;
    *(uint8_t*)0x7fff001fedaa = t401;
    *(uint8_t*)0x7fff001feda9 = t402;
    *(uint64_t*)0x7fff001feda8 = v3391;

    // 0x18089b973: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0xa6;
    *(uint8_t*)0x7fff001fed26 = 0xc5;
    *(uint8_t*)0x7fff001fed25 = 0xee;
    *(uint8_t*)0x7fff001fed24 = 0x7b;
    *(uint8_t*)0x7fff001fed23 = 0x8c;
    *(uint8_t*)0x7fff001fed22 = 0xea;
    *(uint8_t*)0x7fff001fed21 = 0x53;
    *(uint64_t*)0x7fff001fed20 = v3504;

    // 0x18089b97d: mov qword ptr [rsi + r8], r9
    *(uint8_t*)0x7fff001fecf7 = 0x74;
    *(uint8_t*)0x7fff001fecf6 = 0x1c;
    *(uint8_t*)0x7fff001fecf5 = 0xd4;
    *(uint8_t*)0x7fff001fecf4 = 0x7d;
    *(uint8_t*)0x7fff001fecf3 = 0x52;
    *(uint8_t*)0x7fff001fecf2 = 0x44;
    *(uint8_t*)0x7fff001fecf1 = 0x5d;
    *(uint64_t*)0x7fff001fecf0 = v3523;

    // 0x18089b9b9: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x74;
    *(uint8_t*)0x7fff001fed2e = 0x1c;
    *(uint8_t*)0x7fff001fed2d = 0xd4;
    *(uint8_t*)0x7fff001fed2c = 0x7d;
    *(uint8_t*)0x7fff001fed2b = 0x52;
    *(uint8_t*)0x7fff001fed2a = 0x44;
    *(uint8_t*)0x7fff001fed29 = 0x5d;
    *(uint64_t*)0x7fff001fed28 = v3593;

    // 0x18089b9f8: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3657;

    // 0x18089ba37: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x74;
    *(uint8_t*)0x7fff001fed36 = 0x1c;
    *(uint8_t*)0x7fff001fed35 = 0xd4;
    *(uint8_t*)0x7fff001fed34 = 0x7d;
    *(uint8_t*)0x7fff001fed33 = 0x52;
    *(uint8_t*)0x7fff001fed32 = 0x44;
    *(uint8_t*)0x7fff001fed31 = 0x5d;
    *(uint64_t*)0x7fff001fed30 = v3723;

    // 0x18089ba5a: cmp r8, 0xc
    *(bytes<0>*)<sym> = t403;

    // 0x18089ba5e: adc esi, 0
    *(bytes<0>*)<sym> = t404;

    // 0x18089ba72: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x52;
    *(uint8_t*)0x7fff001fed42 = 0x44;
    *(uint8_t*)0x7fff001fed41 = 0x5d;
    *(uint64_t*)0x7fff001fed40 = v3801;

    // 0x18089bada: cmp rbx, r14
    *(bytes<0>*)<sym> = 0x1715a7c97fe4648e;

    // 0x18089bb6b: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v2880;

    // 0x18089bb81: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4002;

    // 0x18089bb96: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4157;

    // 0x18089bba3: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v4133;

    // 0x18089bbbb: mov qword ptr [r8 + rsi], rcx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v4208;

    // 0x18089bc06: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v3919;

    // 0x18089bc35: mov byte ptr [rsi + rcx], al
    *(uint8_t*)0x7fff001ff028 = 0x1;

    // 0x18089bd60: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2d9aac85dafe7bc4;

    // 0x18089bddb: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t405;
    *(uint8_t*)0x7fff001fed76 = t406;
    *(uint8_t*)0x7fff001fed75 = t407;
    *(uint8_t*)0x7fff001fed74 = t408;
    *(uint8_t*)0x7fff001fed73 = t409;
    *(uint8_t*)0x7fff001fed72 = t410;
    *(uint8_t*)0x7fff001fed71 = t411;
    *(uint64_t*)0x7fff001fed70 = v4867;

    // 0x18089be46: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t412;
    *(uint8_t*)0x7fff001fed6e = t413;
    *(uint8_t*)0x7fff001fed6d = t414;
    *(uint8_t*)0x7fff001fed6c = t415;
    *(uint8_t*)0x7fff001fed6b = t416;
    *(uint8_t*)0x7fff001fed6a = t417;
    *(uint8_t*)0x7fff001fed69 = t418;
    *(uint64_t*)0x7fff001fed68 = v4987;

    // 0x18089be67: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t419;
    *(uint8_t*)0x7fff001fed7e = t420;
    *(uint8_t*)0x7fff001fed7d = t421;
    *(uint8_t*)0x7fff001fed7c = t422;
    *(uint8_t*)0x7fff001fed7b = t423;
    *(uint8_t*)0x7fff001fed7a = t424;
    *(uint8_t*)0x7fff001fed79 = t425;
    *(uint64_t*)0x7fff001fed78 = v5027;

    // 0x18089be71: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0xe9;
    *(uint8_t*)0x7fff001fedf6 = 0x12;
    *(uint8_t*)0x7fff001fedf5 = 0x73;
    *(uint8_t*)0x7fff001fedf4 = 0xb6;
    *(uint8_t*)0x7fff001fedf3 = 0x19;
    *(uint8_t*)0x7fff001fedf2 = 0x69;
    *(uint8_t*)0x7fff001fedf1 = 0x39;
    *(uint64_t*)0x7fff001fedf0 = v4345;

    // 0x18089be7b: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5062;

    // 0x18089beab: and ecx, r13d
    *(bytes<0>*)<sym> = t426;

    // 0x18089beb1: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t427;
    *(uint8_t*)0x7fff001fedb6 = t428;
    *(uint8_t*)0x7fff001fedb5 = t429;
    *(uint8_t*)0x7fff001fedb4 = t430;
    *(uint8_t*)0x7fff001fedb3 = t431;
    *(uint8_t*)0x7fff001fedb2 = t432;
    *(uint8_t*)0x7fff001fedb1 = t433;
    *(uint64_t*)0x7fff001fedb0 = v5123;

    // 0x18089bee4: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t434;
    *(uint8_t*)0x7fff001fed66 = t435;
    *(uint8_t*)0x7fff001fed65 = t436;
    *(uint8_t*)0x7fff001fed64 = t437;
    *(uint8_t*)0x7fff001fed63 = t438;
    *(uint8_t*)0x7fff001fed62 = t439;
    *(uint8_t*)0x7fff001fed61 = t440;
    *(uint64_t*)0x7fff001fed60 = v5194;

    // 0x18089bef2: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xf0;
    *(uint8_t*)0x7fff001fed9e = 0x53;
    *(uint8_t*)0x7fff001fed9d = 0x97;
    *(uint8_t*)0x7fff001fed9c = 0x11;
    *(uint8_t*)0x7fff001fed9b = 0x30;
    *(uint8_t*)0x7fff001fed9a = 0x71;
    *(uint8_t*)0x7fff001fed99 = 0x17;
    *(uint64_t*)0x7fff001fed98 = v5214;

    // 0x18089bfbe: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t441;
    *(uint8_t*)0x7fff001fee16 = t442;
    *(uint8_t*)0x7fff001fee15 = t443;
    *(uint8_t*)0x7fff001fee14 = t444;
    *(uint8_t*)0x7fff001fee13 = t445;
    *(uint8_t*)0x7fff001fee12 = t446;
    *(uint8_t*)0x7fff001fee11 = t447;
    *(uint64_t*)0x7fff001fee10 = v5448;

    // 0x18089bfe0: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v5492;

    // 0x18089c02e: cmp r10, rcx
    *(bytes<0>*)<sym> = t448;

    // 0x18089c035: movzx ecx, sil
    *(bytes<0>*)<sym> = t449;
    *(bytes<0>*)<sym> = t450;

    // 0x18089c039: and r13d, ecx
    *(bytes<0>*)<sym> = t451;

    // 0x18089c086: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t452;
    *(uint8_t*)0x7fff001fed8e = t453;
    *(uint8_t*)0x7fff001fed8d = t454;
    *(uint8_t*)0x7fff001fed8c = t455;
    *(uint8_t*)0x7fff001fed8b = t456;
    *(uint8_t*)0x7fff001fed8a = t457;
    *(uint8_t*)0x7fff001fed89 = t458;
    *(uint64_t*)0x7fff001fed88 = v5702;

    // 0x18089c155: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5933;

    // 0x18089c19e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x64f8ab99db58049e;

    // 0x18089c20e: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6047;

    // 0x18089c229: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t459;
    *(uint8_t*)0x7fff001fee16 = t460;
    *(uint8_t*)0x7fff001fee15 = t461;
    *(uint8_t*)0x7fff001fee14 = t462;
    *(uint8_t*)0x7fff001fee13 = t463;
    *(uint8_t*)0x7fff001fee12 = t464;
    *(uint8_t*)0x7fff001fee11 = t465;
    *(uint64_t*)0x7fff001fee10 = v6206;

    // 0x18089c259: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t466;
    *(uint8_t*)0x7fff001fee0e = t467;
    *(uint8_t*)0x7fff001fee0d = t468;
    *(uint8_t*)0x7fff001fee0c = t469;
    *(uint8_t*)0x7fff001fee0b = t470;
    *(uint8_t*)0x7fff001fee0a = t471;
    *(uint8_t*)0x7fff001fee09 = t472;
    *(uint64_t*)0x7fff001fee08 = v6256;

    // 0x18089c268: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = t473;
    *(uint8_t*)0x7fff001fedde = t474;
    *(uint8_t*)0x7fff001feddd = t475;
    *(uint8_t*)0x7fff001feddc = t476;
    *(uint8_t*)0x7fff001feddb = t477;
    *(uint8_t*)0x7fff001fedda = t478;
    *(uint8_t*)0x7fff001fedd9 = t479;
    *(uint64_t*)0x7fff001fedd8 = v6286;

    // 0x18089c280: or eax, r14d
    *(bytes<0>*)<sym> = t480;

    // 0x18089c283: lea edx, [r15 + r14]
    *(bytes<0>*)<sym> = t480;

    // 0x18089c292: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6353;

    // 0x18089c29b: mov edi, r14d
    *(bytes<0>*)<sym> = t480;

    // 0x18089c29e: and edi, eax
    *(bytes<0>*)<sym> = t481;

    // 0x18089c2a0: and ecx, eax
    *(bytes<0>*)<sym> = t482;

    // 0x18089c2b5: mov r15d, r11d
    *(bytes<0>*)<sym> = t483;

    // 0x18089c2b8: and r15d, eax
    *(bytes<0>*)<sym> = t484;

    // 0x18089c2bb: lea r9d, [r8 + r11]
    *(bytes<0>*)<sym> = t483;

    // 0x18089c2bf: or r11d, r8d
    *(bytes<0>*)<sym> = t483;

    // 0x18089c2c4: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18089c2cc: cmp edx, ecx
    *(bytes<0>*)<sym> = t485;

    // 0x18089c2d8: and ecx, eax
    *(bytes<0>*)<sym> = t486;

    // 0x18089c2dd: sub r9d, edi
    *(bytes<0>*)<sym> = t487;

    // 0x18089c2e0: and eax, r9d
    *(bytes<0>*)<sym> = t488;

    // 0x18089c2fb: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18089c304: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18089c315: cmp eax, ecx
    *(bytes<0>*)<sym> = t489;

    // 0x18089c31a: add r11d, edi
    *(bytes<0>*)<sym> = t490;

    // 0x18089c31d: neg r11d
    *(bytes<0>*)<sym> = t491;

    // 0x18089c320: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = t492;

    // 0x18089c349: movzx eax, r9b
    *(bytes<0>*)<sym> = t493;
    *(bytes<0>*)<sym> = t494;

    // 0x18089c38d: add qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t495;
    *(uint8_t*)0x7fff001fedd6 = t496;
    *(uint8_t*)0x7fff001fedd5 = t497;
    *(uint8_t*)0x7fff001fedd4 = t498;
    *(uint8_t*)0x7fff001fedd3 = t499;
    *(uint8_t*)0x7fff001fedd2 = t500;
    *(uint8_t*)0x7fff001fedd1 = t501;
    *(uint64_t*)0x7fff001fedd0 = t189;

    // 0x18089c3b7: mov qword ptr [r10], r11
    *(uint8_t*)0x7fff001fee47 = t502;
    *(uint8_t*)0x7fff001fee46 = t503;
    *(uint8_t*)0x7fff001fee45 = t504;
    *(uint8_t*)0x7fff001fee44 = t505;
    *(uint8_t*)0x7fff001fee43 = t506;
    *(uint8_t*)0x7fff001fee42 = t507;
    *(uint8_t*)0x7fff001fee41 = t508;
    *(uint64_t*)0x7fff001fee40 = v6817;

    // 0x18089c3ba: mov qword ptr [r10 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t509;
    *(uint8_t*)0x7fff001fee4e = t510;
    *(uint8_t*)0x7fff001fee4d = t511;
    *(uint8_t*)0x7fff001fee4c = t512;
    *(uint8_t*)0x7fff001fee4b = t513;
    *(uint8_t*)0x7fff001fee4a = t514;
    *(uint8_t*)0x7fff001fee49 = t515;
    *(uint64_t*)0x7fff001fee48 = v6722;

    // 0x18089c3cf: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0xd4;
    *(uint8_t*)0x7fff001fee1e = 0xed;
    *(uint8_t*)0x7fff001fee1d = 0xa5;
    *(uint8_t*)0x7fff001fee1c = 0x5a;
    *(uint8_t*)0x7fff001fee1b = 0xab;
    *(uint8_t*)0x7fff001fee1a = 0xbb;
    *(uint8_t*)0x7fff001fee19 = 0x75;
    *(uint64_t*)0x7fff001fee18 = v6845;

    // 0x18089c40a: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t516;
    *(uint8_t*)0x7fff001fedfe = t517;
    *(uint8_t*)0x7fff001fedfd = t518;
    *(uint8_t*)0x7fff001fedfc = t519;
    *(uint8_t*)0x7fff001fedfb = t520;
    *(uint8_t*)0x7fff001fedfa = t521;
    *(uint8_t*)0x7fff001fedf9 = t522;
    *(uint64_t*)0x7fff001fedf8 = v6909;

    // 0x18089c4a5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t523;
    *(uint8_t*)0x7fff001fee06 = t524;
    *(uint8_t*)0x7fff001fee05 = t525;
    *(uint8_t*)0x7fff001fee04 = t526;
    *(uint8_t*)0x7fff001fee03 = t527;
    *(uint8_t*)0x7fff001fee02 = t528;
    *(uint8_t*)0x7fff001fee01 = t529;
    *(uint64_t*)0x7fff001fee00 = v7076;

    // 0x18089c4af: movzx esi, sil
    *(bytes<0>*)<sym> = t530;
    *(bytes<0>*)<sym> = t531;

    // 0x18089c4ce: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t532;
    *(uint8_t*)0x7fff001fedce = t533;
    *(uint8_t*)0x7fff001fedcd = t534;
    *(uint8_t*)0x7fff001fedcc = t535;
    *(uint8_t*)0x7fff001fedcb = t536;
    *(uint8_t*)0x7fff001fedca = t537;
    *(uint8_t*)0x7fff001fedc9 = t538;
    *(uint64_t*)0x7fff001fedc8 = v7136;

    // 0x18089c4e0: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t539;
    *(uint8_t*)0x7fff001fedee = t540;
    *(uint8_t*)0x7fff001feded = t541;
    *(uint8_t*)0x7fff001fedec = t542;
    *(uint8_t*)0x7fff001fedeb = t543;
    *(uint8_t*)0x7fff001fedea = t544;
    *(uint8_t*)0x7fff001fede9 = t545;
    *(uint64_t*)0x7fff001fede8 = v7169;

    // 0x18089c520: mov qword ptr [r8 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t546;
    *(uint8_t*)0x7fff001fee7e = t547;
    *(uint8_t*)0x7fff001fee7d = t548;
    *(uint8_t*)0x7fff001fee7c = t549;
    *(uint8_t*)0x7fff001fee7b = t550;
    *(uint8_t*)0x7fff001fee7a = t551;
    *(uint8_t*)0x7fff001fee79 = t552;
    *(uint64_t*)0x7fff001fee78 = v7249;

    // 0x18089c531: mov qword ptr [r8 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t553;
    *(uint8_t*)0x7fff001feebe = t554;
    *(uint8_t*)0x7fff001feebd = t555;
    *(uint8_t*)0x7fff001feebc = t556;
    *(uint8_t*)0x7fff001feebb = t557;
    *(uint8_t*)0x7fff001feeba = t558;
    *(uint8_t*)0x7fff001feeb9 = t559;
    *(uint64_t*)0x7fff001feeb8 = v7290;

    // 0x18089c598: mov qword ptr [r8 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t560;
    *(uint8_t*)0x7fff001feec6 = t561;
    *(uint8_t*)0x7fff001feec5 = t562;
    *(uint8_t*)0x7fff001feec4 = t563;
    *(uint8_t*)0x7fff001feec3 = t564;
    *(uint8_t*)0x7fff001feec2 = t565;
    *(uint8_t*)0x7fff001feec1 = t566;
    *(uint64_t*)0x7fff001feec0 = v7401;

    // 0x18089c5cc: mov qword ptr [r8 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t567;
    *(uint8_t*)0x7fff001feefe = t568;
    *(uint8_t*)0x7fff001feefd = t569;
    *(uint8_t*)0x7fff001feefc = t570;
    *(uint8_t*)0x7fff001feefb = t571;
    *(uint8_t*)0x7fff001feefa = t572;
    *(uint8_t*)0x7fff001feef9 = t573;
    *(uint64_t*)0x7fff001feef8 = v7458;

    // 0x18089c5ef: mov eax, ecx
    *(bytes<0>*)<sym> = t574;

    // 0x18089c601: mov qword ptr [r8 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t575;
    *(uint8_t*)0x7fff001fef0e = t576;
    *(uint8_t*)0x7fff001fef0d = t577;
    *(uint8_t*)0x7fff001fef0c = t578;
    *(uint8_t*)0x7fff001fef0b = t579;
    *(uint8_t*)0x7fff001fef0a = t580;
    *(uint8_t*)0x7fff001fef09 = t581;
    *(uint64_t*)0x7fff001fef08 = v7526;

    // 0x18089c635: mov qword ptr [r8 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t582;
    *(uint8_t*)0x7fff001fef36 = t583;
    *(uint8_t*)0x7fff001fef35 = t584;
    *(uint8_t*)0x7fff001fef34 = t585;
    *(uint8_t*)0x7fff001fef33 = t586;
    *(uint8_t*)0x7fff001fef32 = t587;
    *(uint8_t*)0x7fff001fef31 = t588;
    *(uint64_t*)0x7fff001fef30 = v7593;

    // 0x18089c65a: mov qword ptr [r8 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t589;
    *(uint8_t*)0x7fff001fef66 = t590;
    *(uint8_t*)0x7fff001fef65 = t591;
    *(uint8_t*)0x7fff001fef64 = t592;
    *(uint8_t*)0x7fff001fef63 = t593;
    *(uint8_t*)0x7fff001fef62 = t594;
    *(uint8_t*)0x7fff001fef61 = t595;
    *(uint64_t*)0x7fff001fef60 = v7654;

    // 0x18089c687: mov qword ptr [r8 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t596;
    *(uint8_t*)0x7fff001fefb6 = t597;
    *(uint8_t*)0x7fff001fefb5 = t598;
    *(uint8_t*)0x7fff001fefb4 = t599;
    *(uint8_t*)0x7fff001fefb3 = t600;
    *(uint8_t*)0x7fff001fefb2 = t601;
    *(uint8_t*)0x7fff001fefb1 = t602;
    *(uint64_t*)0x7fff001fefb0 = v7721;

    // 0x18089c692: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t603;
    *(uint8_t*)0x7fff001fefde = t604;
    *(uint8_t*)0x7fff001fefdd = t605;
    *(uint8_t*)0x7fff001fefdc = t606;
    *(uint8_t*)0x7fff001fefdb = t607;
    *(uint8_t*)0x7fff001fefda = t608;
    *(uint8_t*)0x7fff001fefd9 = t609;
    *(uint64_t*)0x7fff001fefd8 = v7740;

    // 0x18089c6b4: mov qword ptr [r8 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7764;

    // 0x18089c6d6: mov qword ptr [r8 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7795;

    // 0x1803b9267: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x92;
    *(uint64_t*)0x7fff001fee38 = 0x1803b926c;

    // 0x1803b9274: call 0x1801ddacc
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x92;
    *(uint64_t*)0x7fff001feff8 = 0x1803b9279;

    // 0x1801ddacc: push r15
    *(uint8_t*)0x7fff001feff7 = t610;
    *(uint8_t*)0x7fff001feff6 = t611;
    *(uint8_t*)0x7fff001feff5 = t612;
    *(uint8_t*)0x7fff001feff4 = t613;
    *(uint8_t*)0x7fff001feff3 = t614;
    *(uint8_t*)0x7fff001feff2 = t615;
    *(uint8_t*)0x7fff001feff1 = t616;
    *(uint64_t*)0x7fff001feff0 = v7936;

    // 0x1801ddace: push r14
    *(uint8_t*)0x7fff001fefef = t617;
    *(uint8_t*)0x7fff001fefee = t618;
    *(uint8_t*)0x7fff001fefed = t619;
    *(uint8_t*)0x7fff001fefec = t620;
    *(uint8_t*)0x7fff001fefeb = t621;
    *(uint8_t*)0x7fff001fefea = t622;
    *(uint8_t*)0x7fff001fefe9 = t623;
    *(uint64_t*)0x7fff001fefe8 = v7940;

    // 0x1801ddad0: push r13
    *(uint8_t*)0x7fff001fefe7 = t624;
    *(uint8_t*)0x7fff001fefe6 = t625;
    *(uint8_t*)0x7fff001fefe5 = t626;
    *(uint8_t*)0x7fff001fefe4 = t627;
    *(uint8_t*)0x7fff001fefe3 = t628;
    *(uint8_t*)0x7fff001fefe2 = t629;
    *(uint8_t*)0x7fff001fefe1 = t630;
    *(uint64_t*)0x7fff001fefe0 = v7960;

    // 0x1801ddad2: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7950;

    // 0x1801ddad4: push rsi
    *(uint8_t*)0x7fff001fefd7 = t631;
    *(uint8_t*)0x7fff001fefd6 = t632;
    *(uint8_t*)0x7fff001fefd5 = t633;
    *(uint8_t*)0x7fff001fefd4 = t634;
    *(uint8_t*)0x7fff001fefd3 = t635;
    *(uint8_t*)0x7fff001fefd2 = t636;
    *(uint8_t*)0x7fff001fefd1 = t637;
    *(uint64_t*)0x7fff001fefd0 = v7956;

    // 0x1801ddad5: push rdi
    *(uint8_t*)0x7fff001fefcf = t638;
    *(uint8_t*)0x7fff001fefce = t639;
    *(uint8_t*)0x7fff001fefcd = t640;
    *(uint8_t*)0x7fff001fefcc = t641;
    *(uint8_t*)0x7fff001fefcb = t642;
    *(uint8_t*)0x7fff001fefca = t643;
    *(uint8_t*)0x7fff001fefc9 = t644;
    *(uint64_t*)0x7fff001fefc8 = v7914;

    // 0x1801ddad6: push rbp
    *(uint8_t*)0x7fff001fefc7 = t645;
    *(uint8_t*)0x7fff001fefc6 = t646;
    *(uint8_t*)0x7fff001fefc5 = t647;
    *(uint8_t*)0x7fff001fefc4 = t648;
    *(uint8_t*)0x7fff001fefc3 = t649;
    *(uint8_t*)0x7fff001fefc2 = t650;
    *(uint8_t*)0x7fff001fefc1 = t651;
    *(uint64_t*)0x7fff001fefc0 = v7970;

    // 0x1801ddad7: push rbx
    *(uint8_t*)0x7fff001fefbf = t652;
    *(uint8_t*)0x7fff001fefbe = t653;
    *(uint8_t*)0x7fff001fefbd = t654;
    *(uint8_t*)0x7fff001fefbc = t655;
    *(uint8_t*)0x7fff001fefbb = t656;
    *(uint8_t*)0x7fff001fefba = t657;
    *(uint8_t*)0x7fff001fefb9 = t658;
    *(uint64_t*)0x7fff001fefb8 = v7948;

    // 0x1801ddb27: mov dword ptr [rsp + 0x40], r9d
    *(uint8_t*)0x7fff001fef43 = t659;
    *(uint8_t*)0x7fff001fef42 = t660;
    *(uint8_t*)0x7fff001fef41 = t661;
    *(uint32_t*)0x7fff001fef40 = t662;

    // 0x1801ddb2c: mov dword ptr [rsp + 0x7c], r9d
    *(uint8_t*)0x7fff001fef7f = t659;
    *(uint8_t*)0x7fff001fef7e = t660;
    *(uint8_t*)0x7fff001fef7d = t661;
    *(uint8_t*)0x7fff001fef7c = t663;
    *(uint32_t*)0x7fff001fef7c = t662;

    // 0x1801ddb71: call r8
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x1;
    *(uint8_t*)0x7fff001feefb = 0x80;
    *(uint8_t*)0x7fff001feefa = 0x1d;
    *(uint8_t*)0x7fff001feef9 = 0xdb;
    *(uint64_t*)0x7fff001feef8 = 0x1801ddb74;

    // 0xa885160234276fcb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0xa885160234276fcd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0xa885160234276fcf: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0xa885160234276fd1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0xa885160234276fd3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0xa885160234276fd5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0xa885160234276fd7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0xa885160234276fd9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0xa885160234276fdb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0xa885160234276fdd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0xa885160234276fdf: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0xa885160234276fe1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0xa885160234276fe3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0xa885160234276fe5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0xa885160234276fe7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0xa885160234276fe9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0xa885160234276feb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0xa885160234276fed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0xa885160234276fef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0xa885160234276ff1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0xa885160234276ff3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0xa885160234276ff5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0xa885160234276ff7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0xa885160234276ff9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0xa885160234276ffb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0xa885160234276ffd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0xa885160234276fff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0xa885160234277001: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0xa885160234277003: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0xa885160234277005: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0xa885160234277007: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0xa885160234277009: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0xa88516023427700b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0xa88516023427700d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0xa88516023427700f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0xa885160234277011: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0xa885160234277013: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0xa885160234277015: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0xa885160234277017: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0xa885160234277019: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0xa88516023427701b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0xa88516023427701d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0xa88516023427701f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;
```
