# Devirtualized pseudocode — chain driver_1404021c2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404021c2` |
| seed | `0x4465a7c9150a4906` |
| insns_emulated | `3708` |
| expected_insns | `1075` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1416` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1015 |
| raw mem_writes | 6276 |
| stmts after lifting | 2233 |
| constant-only writes before fold | 1159 |
| constant-only writes after fold  | 1159 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 630 |
| CSE duplicate RHS avoided | 71 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1418
```

## CSE common sub-expressions

```
    t1 = (v2835 - v2831)
    t2 = (v3052 + v3452)
    t3 = (v4375 & v4371)
    t4 = (v4373 >> 0x1a)
    t5 = (v4404 & v4371)
    t6 = zext<?>(v4528)
    t7 = zext<?>(v4558)
    t8 = zext<?>(v4561)
    t9 = zext<?>(v4569)
   t10 = zext<?>(v4577)
   t11 = (v4585 >> 0x1e)
   t12 = zext<?>(v4594)
   t13 = zext<?>(v4599)
   t14 = zext<?>(v4631)
   t15 = (v4674 >> 0x34)
   t16 = (v4818 >> 0x1d)
   t17 = (v4852 << 0x1e)
   t18 = (v4578 | v4862)
   t19 = (v4876 >> 0x3b)
   t20 = zext<?>(v4903)
   t21 = zext<?>(v4919)
   t22 = (v4927 >> 0x3c)
   t23 = concat(extract<63:8>(v4816), 0x0)
   t24 = concat(0x0, extract<7:0>(v4929))
   t25 = (v5049 & v4869)
   t26 = zext<?>(v5059)
   t27 = (v5060 << 0x3c)
   t28 = (v5051 | v5062)
   t29 = (v5087 - v5069)
   t30 = (v5120 ^ v5116)
   t31 = (v5122 * v5116)
   t32 = (v5133 >> 0x3c)
   t33 = (v5142 >> 0x20)
   t34 = (v5144 >> (zext<64>(extract<7:0>(v5135)) & 0x3f))
   t35 = (v5158 + v5095)
   t36 = (v5151 ^ v5129)
   t37 = (v5168 * v5116)
   t38 = (v5181 ^ v5179)
   t39 = (v5183 * v5179)
   t40 = (v5194 >> 0x3c)
   t41 = (v5203 >> 0x20)
   t42 = (v5205 >> (zext<64>(extract<7:0>(v5196)) & 0x3f))
   t43 = (v5221 ^ v5219)
   t44 = (v5223 * v5219)
   t45 = (v5234 >> 0x3c)
   t46 = (v5243 >> 0x20)
   t47 = (v5245 >> (zext<64>(extract<7:0>(v5236)) & 0x3f))
   t48 = (v5212 ^ v5190)
   t49 = (v5259 * v5179)
   t50 = (v5252 ^ v5230)
   t51 = (v5270 * v5219)
   t52 = (v5277 ^ v5175)
   t53 = (v5288 ^ v5281)
   t54 = (v5299 ^ v5297)
   t55 = (v5301 * v5297)
   t56 = (v5312 >> 0x3c)
   t57 = (v5321 >> 0x20)
   t58 = (v5323 >> (zext<64>(extract<7:0>(v5314)) & 0x3f))
   t59 = (v5330 ^ v5308)
   t60 = (v5337 * v5297)
   t61 = (v5344 ^ v5175)
   t62 = (v5355 ^ v5348)
   t63 = (v5266 ^ v5175)
   t64 = (v5407 + v5389)
   t65 = (v5357 | v5290)
   t66 = concat(0x0, ((v5429 == 1) ? 0x1 : 0x0))
   t67 = (v5435 ^ v5433)
   t68 = (v5437 * v5433)
   t69 = (v5448 >> 0x3c)
   t70 = (v5457 >> 0x20)
   t71 = (v5459 >> (zext<64>(extract<7:0>(v5450)) & 0x3f))
   t72 = (v5466 ^ v5444)
   t73 = (v5473 * v5433)
   t74 = (v5480 ^ v5175)
   t75 = concat(0x0, ((v5499 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v5505)
   t77 = (v5409 * v5513)
   t78 = (v5732 - v5715)
   t79 = (v5907 - v5914)
   t80 = (v5930 + v5922)
   t81 = (v6014 - v5955)
   t82 = (v6029 + v6021)
   t83 = (v6061 ^ v6059)
   t84 = (v6063 * v6059)
   t85 = (v6074 >> 0x3c)
   t86 = (v6083 >> 0x20)
   t87 = (v6085 >> (zext<64>(extract<7:0>(v6076)) & 0x3f))
   t88 = (v6092 ^ v6070)
   t89 = (v6108 ^ v6106)
   t90 = (v6110 * v6106)
   t91 = (v6121 >> 0x3c)
   t92 = (v6130 >> 0x20)
   t93 = (v6132 >> (zext<64>(extract<7:0>(v6123)) & 0x3f))
   t94 = (v6099 * v6059)
   t95 = (v6139 ^ v6117)
   t96 = (v6150 * v6106)
   t97 = (v6157 ^ v6146)
   t98 = (v6170 ^ v6168)
   t99 = (v6172 * v6168)
  t100 = (v6183 >> 0x3c)
  t101 = (v6192 >> 0x20)
  t102 = (v6194 >> (zext<64>(extract<7:0>(v6185)) & 0x3f))
  t103 = (v6208 ^ v6161)
  t104 = (v6201 ^ v6179)
  t105 = (v6217 * v6168)
  t106 = (v6224 ^ v6146)
  t107 = (v6235 ^ v6228)
  t108 = (v6237 | v6210)
  t109 = (v6253 ^ v6251)
  t110 = (v6255 * v6251)
  t111 = (v6266 >> 0x3c)
  t112 = (v6275 >> 0x20)
  t113 = (v6277 >> (zext<64>(extract<7:0>(v6268)) & 0x3f))
  t114 = (v6284 ^ v6262)
  t115 = (v6291 * v6251)
  t116 = (v6298 ^ v6146)
  t117 = (v6309 ^ v6302)
  t118 = -(v6346)
  t119 = (v6348 + v6356)
  t120 = (v6358 + 0x46467)
  t121 = (v6311 | v6244)
  t122 = concat(0x0, ((v6390 == 1) ? 0x1 : 0x0))
  t123 = (v6396 ^ v6394)
  t124 = (v6398 * v6394)
  t125 = (v6409 >> 0x3c)
  t126 = (v6418 >> 0x20)
  t127 = (v6420 >> (zext<64>(extract<7:0>(v6411)) & 0x3f))
  t128 = (v6427 ^ v6405)
  t129 = (v6441 * v6394)
  t130 = (v6448 ^ v6146)
  t131 = (v6470 - v5955)
  t132 = (v6496 + v6488)
  t133 = (v5955 + v2792)
  t134 = (v6530 + v6522)
  t135 = (v6563 - v6565)
  t136 = (v6586 * v6567)
  t137 = zext<?>(v6612)
  t138 = zext<?>(v6615)
  t139 = zext<?>(v6625)
  t140 = zext<?>(v6628)
  t141 = zext<?>(v6636)
  t142 = zext<?>(v6645)
  t143 = zext<?>(v6654)
  t144 = zext<?>(v6662)
  t145 = zext<?>(v6671)
  t146 = zext<?>(v6680)
  t147 = zext<?>(v6689)
  t148 = (v6697 >> 0x19)
  t149 = zext<?>(v6706)
  t150 = zext<?>(v6709)
  t151 = (v6717 >> 0x18)
  t152 = zext<?>(v6726)
  t153 = concat(0x0, (((~(v6743) & ~(v6747)) == 1) ? 0x1 : 0x0))
  t154 = zext<?>(v6759)
  t155 = zext<?>(v6770)
  t156 = zext<?>(v6779)
  t157 = (v6780 << 0x19)
  t158 = (v6690 | v6790)
  t159 = zext<?>(v6804)
  t160 = zext<?>(v6812)
  t161 = (v6820 >> 0x32)
  t162 = (v6610 >> 0x31)
  t163 = zext<?>(v6836)
  t164 = concat(0x0, (((~(v6853) & ~(v6857)) == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v6861)
  t166 = zext<?>(v6869)
  t167 = concat(0x0, ((v6890 == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v6894)
  t169 = zext<?>(v6902)
  t170 = zext<?>(v6910)
  t171 = concat(extract<63:16>(v6822), (extract<15:0>(v6822) + zext<?>(v6920)))
  t172 = zext<?>(v6951)
  t173 = (v6960 & v6797)
  t174 = zext<?>(v6969)
  t175 = (v6970 << 0x32)
  t176 = (v6962 - v6565)
  t177 = (v6985 + v6978)
  t178 = (v6604 + v6565)
  t179 = (v6993 - v6604)
  t180 = (v7011 - v6604)
  t181 = (v7158 * v7151)
  t182 = (v7151 * v3471)
  t183 = (v7225 + v7231)
  t184 = -(v7300)
  t185 = (v7310 * v7312)
  t186 = (v7300 + v7314)
  t187 = -(v7318)
  t188 = (v7302 - v7346)
  t189 = (v7509 + v7507)
  t190 = (v7513 * v7511)
  t191 = (v7527 - v7515)
  t192 = (v7511 - v7551)
  t193 = (v7640 * v7507)
  t194 = (v7642 + v7529)
  t195 = (v7646 - v7515)
  t196 = (v7231 + v7551)
  t197 = -(v7809)
  t198 = (v7825 * v7809)
  t199 = (v7872 * v7870)
  t200 = -(v7874)
  t201 = (v7870 - v7874)
  t202 = (v7955 - v7957)
  t203 = (v7981 - v7973)
  t204 = (v7995 - v7973)
  t205 = (v8015 + v8013)
  t206 = (v7973 + v2792)
  t207 = (v8041 + v8033)
  t208 = (v8074 * v8078)
  t209 = (v8084 + v8080)
  t210 = (v8106 + v8098)
  t211 = (v8128 + v8120)
  t212 = (v8076 * v8142)
  t213 = (v8142 + v8148)
  t214 = (v8178 + v8176)
  t215 = (v8144 + v3009)
  t216 = (v8240 + v8232)
  t217 = (v8242 + v6544)
  t218 = extract<63:56>(v2048)
  t219 = extract<55:48>(v2048)
  t220 = extract<47:40>(v2048)
  t221 = extract<39:32>(v2048)
  t222 = extract<31:24>(v2048)
  t223 = extract<23:16>(v2048)
  t224 = extract<15:8>(v2048)
  t225 = extract<63:56>(v2050)
  t226 = extract<55:48>(v2050)
  t227 = extract<47:40>(v2050)
  t228 = extract<39:32>(v2050)
  t229 = extract<31:24>(v2050)
  t230 = extract<23:16>(v2050)
  t231 = extract<15:8>(v2050)
  t232 = extract<63:56>(v2054)
  t233 = extract<55:48>(v2054)
  t234 = extract<47:40>(v2054)
  t235 = extract<39:32>(v2054)
  t236 = extract<31:24>(v2054)
  t237 = extract<23:16>(v2054)
  t238 = extract<15:8>(v2054)
  t239 = extract<63:56>(v2058)
  t240 = extract<55:48>(v2058)
  t241 = extract<47:40>(v2058)
  t242 = extract<39:32>(v2058)
  t243 = extract<31:24>(v2058)
  t244 = extract<23:16>(v2058)
  t245 = extract<15:8>(v2058)
  t246 = extract<63:56>(v2056)
  t247 = extract<55:48>(v2056)
  t248 = extract<47:40>(v2056)
  t249 = extract<39:32>(v2056)
  t250 = extract<31:24>(v2056)
  t251 = extract<23:16>(v2056)
  t252 = extract<15:8>(v2056)
  t253 = extract<63:56>(v2051)
  t254 = extract<55:48>(v2051)
  t255 = extract<47:40>(v2051)
  t256 = extract<39:32>(v2051)
  t257 = extract<31:24>(v2051)
  t258 = extract<23:16>(v2051)
  t259 = extract<15:8>(v2051)
  t260 = extract<63:56>(v2053)
  t261 = extract<55:48>(v2053)
  t262 = extract<47:40>(v2053)
  t263 = extract<39:32>(v2053)
  t264 = extract<31:24>(v2053)
  t265 = extract<23:16>(v2053)
  t266 = extract<15:8>(v2053)
  t267 = extract<63:56>(v2055)
  t268 = extract<55:48>(v2055)
  t269 = extract<47:40>(v2055)
  t270 = extract<39:32>(v2055)
  t271 = extract<31:24>(v2055)
  t272 = extract<23:16>(v2055)
  t273 = extract<15:8>(v2055)
  t274 = extract<63:56>(v2057)
  t275 = extract<55:48>(v2057)
  t276 = extract<47:40>(v2057)
  t277 = extract<39:32>(v2057)
  t278 = extract<31:24>(v2057)
  t279 = extract<23:16>(v2057)
  t280 = extract<15:8>(v2057)
  t281 = extract<63:56>(v2403)
  t282 = extract<55:48>(v2403)
  t283 = extract<47:40>(v2403)
  t284 = extract<39:32>(v2403)
  t285 = extract<31:24>(v2403)
  t286 = extract<23:16>(v2403)
  t287 = extract<15:8>(v2403)
  t288 = extract<63:56>(v2059)
  t289 = extract<55:48>(v2059)
  t290 = extract<47:40>(v2059)
  t291 = extract<39:32>(v2059)
  t292 = extract<31:24>(v2059)
  t293 = extract<23:16>(v2059)
  t294 = extract<15:8>(v2059)
  t295 = extract<63:56>(v2049)
  t296 = extract<55:48>(v2049)
  t297 = extract<47:40>(v2049)
  t298 = extract<39:32>(v2049)
  t299 = extract<31:24>(v2049)
  t300 = extract<23:16>(v2049)
  t301 = extract<15:8>(v2049)
  t302 = extract<63:56>(v2805)
  t303 = extract<55:48>(v2805)
  t304 = extract<47:40>(v2805)
  t305 = extract<39:32>(v2805)
  t306 = extract<31:24>(v2805)
  t307 = extract<23:16>(v2805)
  t308 = extract<15:8>(v2805)
  t309 = extract<63:56>(v2831)
  t310 = extract<55:48>(v2831)
  t311 = extract<47:40>(v2831)
  t312 = extract<39:32>(v2831)
  t313 = extract<31:24>(v2831)
  t314 = extract<23:16>(v2831)
  t315 = extract<15:8>(v2831)
  t316 = extract<63:56>(v2983)
  t317 = extract<55:48>(v2983)
  t318 = extract<47:40>(v2983)
  t319 = extract<39:32>(v2983)
  t320 = extract<31:24>(v2983)
  t321 = extract<23:16>(v2983)
  t322 = extract<15:8>(v2983)
  t323 = extract<63:56>(v2996)
  t324 = extract<55:48>(v2996)
  t325 = extract<47:40>(v2996)
  t326 = extract<39:32>(v2996)
  t327 = extract<31:24>(v2996)
  t328 = extract<23:16>(v2996)
  t329 = extract<15:8>(v2996)
  t330 = extract<63:56>(v3024)
  t331 = extract<55:48>(v3024)
  t332 = extract<47:40>(v3024)
  t333 = extract<39:32>(v3024)
  t334 = extract<31:24>(v3024)
  t335 = extract<23:16>(v3024)
  t336 = extract<15:8>(v3024)
  t337 = extract<63:56>(v3037)
  t338 = extract<55:48>(v3037)
  t339 = extract<47:40>(v3037)
  t340 = extract<39:32>(v3037)
  t341 = extract<31:24>(v3037)
  t342 = extract<23:16>(v3037)
  t343 = extract<15:8>(v3037)
  t344 = extract<63:56>(v3403)
  t345 = extract<55:48>(v3403)
  t346 = extract<47:40>(v3403)
  t347 = extract<39:32>(v3403)
  t348 = extract<31:24>(v3403)
  t349 = extract<23:16>(v3403)
  t350 = extract<15:8>(v3403)
  t351 = extract<63:56>(v3471)
  t352 = extract<55:48>(v3471)
  t353 = extract<47:40>(v3471)
  t354 = extract<39:32>(v3471)
  t355 = extract<31:24>(v3471)
  t356 = extract<23:16>(v3471)
  t357 = extract<15:8>(v3471)
  t358 = extract<63:56>(v3490)
  t359 = extract<55:48>(v3490)
  t360 = extract<47:40>(v3490)
  t361 = extract<39:32>(v3490)
  t362 = extract<31:24>(v3490)
  t363 = extract<23:16>(v3490)
  t364 = extract<15:8>(v3490)
  t365 = extract<31:0>(v4526)
  t366 = (v4558 & 0x3fffffff)
  t367 = (v4528 & 0x3fffffff)
  t368 = extract<31:0>(v4587)
  t369 = (v4594 & 0x3fffffff)
  t370 = extract<31:24>(v4599)
  t371 = extract<23:16>(v4599)
  t372 = extract<15:8>(v4599)
  t373 = (v4631 & 0x3fffffff)
  t374 = extract<7:0>(v4929)
  t375 = zext<?>(v5058)
  t376 = extract<63:56>(v5069)
  t377 = extract<55:48>(v5069)
  t378 = extract<47:40>(v5069)
  t379 = extract<39:32>(v5069)
  t380 = extract<31:24>(v5069)
  t381 = extract<23:16>(v5069)
  t382 = extract<15:8>(v5069)
  t383 = extract<63:56>(v5370)
  t384 = extract<55:48>(v5370)
  t385 = extract<47:40>(v5370)
  t386 = extract<39:32>(v5370)
  t387 = extract<31:24>(v5370)
  t388 = extract<23:16>(v5370)
  t389 = extract<15:8>(v5370)
  t390 = extract<63:56>(v5389)
  t391 = extract<55:48>(v5389)
  t392 = extract<47:40>(v5389)
  t393 = extract<39:32>(v5389)
  t394 = extract<31:24>(v5389)
  t395 = extract<23:16>(v5389)
  t396 = extract<15:8>(v5389)
  t397 = (v5484 - v5491)
  t398 = (extract<31:0>(v5503) & extract<31:0>(v5431))
  t399 = extract<63:56>(v5506)
  t400 = extract<55:48>(v5506)
  t401 = extract<47:40>(v5506)
  t402 = extract<39:32>(v5506)
  t403 = extract<31:24>(v5505)
  t404 = extract<23:16>(v5505)
  t405 = extract<15:8>(v5505)
  t406 = extract<63:56>(v6452)
  t407 = extract<55:48>(v6452)
  t408 = extract<47:40>(v6452)
  t409 = extract<39:32>(v6452)
  t410 = extract<31:24>(v6452)
  t411 = extract<23:16>(v6452)
  t412 = extract<15:8>(v6452)
  t413 = extract<63:56>(v6544)
  t414 = extract<55:48>(v6544)
  t415 = extract<47:40>(v6544)
  t416 = extract<39:32>(v6544)
  t417 = extract<31:24>(v6544)
  t418 = extract<23:16>(v6544)
  t419 = extract<15:8>(v6544)
  t420 = extract<63:56>(v6586)
  t421 = extract<55:48>(v6586)
  t422 = extract<47:40>(v6586)
  t423 = extract<39:32>(v6586)
  t424 = extract<31:0>(v6610)
  t425 = (v6612 & 0x1ffffff)
  t426 = (v6625 & 0x5efc82)
  t427 = (v6628 + v6628)
  t428 = (0x5efc82 + extract<31:0>(v6610))
  t429 = (v6645 & 0x1ffffff)
  t430 = -(v6636)
  t431 = (extract<31:0>(v5118) + v6662)
  t432 = (v6671 + 0x5efc82)
  t433 = (v6680 & 0x1ffffff)
  t434 = extract<31:0>(v6699)
  t435 = (v6706 & 0x1ffffff)
  t436 = (extract<31:0>(v6719) & 0x1c3b304)
  t437 = (v6689 - v6654)
  t438 = (v6654 - v6615)
  t439 = ((extract<31:0>(v6699) + 0xe1d982) + zext<?>(v6753))
  t440 = (v6759 - v6726)
  t441 = (v6770 - extract<31:0>(v6749))
  t442 = (v6779 & 0x1ffffff)
  t443 = (v6759 & 0x1ffffff)
  t444 = (extract<31:0>(v6829) & 0x38cc)
  t445 = (v6804 - v6812)
  t446 = (v6726 | extract<31:0>(v6749))
  t447 = -(v6861)
  t448 = (v6869 & 0x1ffffff)
  t449 = (extract<31:0>(v6892) & extract<31:0>(v6749))
  t450 = (v6894 | extract<31:0>(v6859))
  t451 = (v6902 | v6836)
  t452 = (v6812 - v6709)
  t453 = extract<63:56>(v6938)
  t454 = extract<55:48>(v6938)
  t455 = extract<47:40>(v6938)
  t456 = extract<39:32>(v6938)
  t457 = extract<31:24>(v6938)
  t458 = extract<23:16>(v6938)
  t459 = extract<15:8>(v6938)
  t460 = (extract<31:0>(v6926) - v6910)
  t461 = (v6951 + 0x1c66)
  t462 = extract<63:56>(v7081)
  t463 = extract<55:48>(v7081)
  t464 = extract<47:40>(v7081)
  t465 = extract<39:32>(v7081)
  t466 = extract<31:24>(v7081)
  t467 = extract<23:16>(v7081)
  t468 = extract<15:8>(v7081)
  t469 = extract<63:56>(v7071)
  t470 = extract<55:48>(v7071)
  t471 = extract<47:40>(v7071)
  t472 = extract<39:32>(v7071)
  t473 = extract<31:24>(v7071)
  t474 = extract<23:16>(v7071)
  t475 = extract<15:8>(v7071)
  t476 = extract<63:56>(v7164)
  t477 = extract<55:48>(v7164)
  t478 = extract<47:40>(v7164)
  t479 = extract<39:32>(v7164)
  t480 = extract<31:24>(v7164)
  t481 = extract<23:16>(v7164)
  t482 = extract<15:8>(v7164)
  t483 = extract<63:56>(v7239)
  t484 = extract<55:48>(v7239)
  t485 = extract<47:40>(v7239)
  t486 = extract<39:32>(v7239)
  t487 = extract<31:24>(v7239)
  t488 = extract<23:16>(v7239)
  t489 = extract<15:8>(v7239)
  t490 = extract<63:56>(v7488)
  t491 = extract<55:48>(v7488)
  t492 = extract<47:40>(v7488)
  t493 = extract<39:32>(v7488)
  t494 = extract<31:24>(v7488)
  t495 = extract<23:16>(v7488)
  t496 = extract<15:8>(v7488)
  t497 = extract<63:56>(v7784)
  t498 = extract<55:48>(v7784)
  t499 = extract<47:40>(v7784)
  t500 = extract<39:32>(v7784)
  t501 = extract<31:24>(v7784)
  t502 = extract<23:16>(v7784)
  t503 = extract<15:8>(v7784)
  t504 = extract<63:56>(v7851)
  t505 = extract<55:48>(v7851)
  t506 = extract<47:40>(v7851)
  t507 = extract<39:32>(v7851)
  t508 = extract<31:24>(v7851)
  t509 = extract<23:16>(v7851)
  t510 = extract<15:8>(v7851)
  t511 = extract<63:56>(v7936)
  t512 = extract<55:48>(v7936)
  t513 = extract<47:40>(v7936)
  t514 = extract<39:32>(v7936)
  t515 = extract<31:24>(v7936)
  t516 = extract<23:16>(v7936)
  t517 = extract<15:8>(v7936)
  t518 = extract<63:56>(v8055)
  t519 = extract<55:48>(v8055)
  t520 = extract<47:40>(v8055)
  t521 = extract<39:32>(v8055)
  t522 = extract<31:24>(v8055)
  t523 = extract<23:16>(v8055)
  t524 = extract<15:8>(v8055)
  t525 = extract<7:0>(v8318)
  t526 = (0x2 * extract<7:0>(v8318))
  t527 = (0x3 * extract<7:0>(v8318))
  t528 = (0x4 * extract<7:0>(v8318))
  t529 = (0x5 * extract<7:0>(v8318))
  t530 = (0x6 * extract<7:0>(v8318))
  t531 = (0x7 * extract<7:0>(v8318))
  t532 = (0x8 * extract<7:0>(v8318))
  t533 = (0x9 * extract<7:0>(v8318))
  t534 = (0xa * extract<7:0>(v8318))
  t535 = (0xb * extract<7:0>(v8318))
  t536 = (0xc * extract<7:0>(v8318))
  t537 = (0xd * extract<7:0>(v8318))
  t538 = (0xe * extract<7:0>(v8318))
  t539 = (0xf * extract<7:0>(v8318))
  t540 = (0x10 * extract<7:0>(v8318))
  t541 = (0x11 * extract<7:0>(v8318))
  t542 = (0x12 * extract<7:0>(v8318))
  t543 = (0x13 * extract<7:0>(v8318))
  t544 = (0x14 * extract<7:0>(v8318))
  t545 = (0x15 * extract<7:0>(v8318))
  t546 = (0x16 * extract<7:0>(v8318))
  t547 = (0x17 * extract<7:0>(v8318))
  t548 = (0x18 * extract<7:0>(v8318))
  t549 = (0x19 * extract<7:0>(v8318))
  t550 = (0x1a * extract<7:0>(v8318))
  t551 = (0x1b * extract<7:0>(v8318))
  t552 = (0x1c * extract<7:0>(v8318))
  t553 = (0x1d * extract<7:0>(v8318))
  t554 = (0x1e * extract<7:0>(v8318))
  t555 = (0x1f * extract<7:0>(v8318))
  t556 = (0x20 * extract<7:0>(v8318))
  t557 = (0x21 * extract<7:0>(v8318))
  t558 = (0x22 * extract<7:0>(v8318))
  t559 = (0x23 * extract<7:0>(v8318))
  t560 = (0x24 * extract<7:0>(v8318))
  t561 = (0x25 * extract<7:0>(v8318))
  t562 = (0x26 * extract<7:0>(v8318))
  t563 = (0x27 * extract<7:0>(v8318))
  t564 = (0x28 * extract<7:0>(v8318))
  t565 = (0x29 * extract<7:0>(v8318))
  t566 = (0x2a * extract<7:0>(v8318))
  t567 = (0x2b * extract<7:0>(v8318))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141af70d8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14189de84: mov rbp, rsp
    rbp = v2770;

    // 0x14189de8e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14189de99: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14189dea2: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x14189deae: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x14189deb6: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x14189dec5: sub rdx, rdi
    rdx = t1;

    // 0x14189df11: imul rcx, rdx
    rcx = v2837;

    // 0x14189df29: mov rsi, r8
    rsi = v2818;

    // 0x14189df3e: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14189df4a: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14189df59: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14189df65: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x14189df6d: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x14189df79: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x14189df85: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14189df8a: mov r13, qword ptr [r12 + 0xe8]
    r13 = v2051;

    // 0x14189df92: mov r15, qword ptr [r12 + 0x170]
    r15 = v2049;

    // 0x14189dfa7: mov r8, rcx
    r8 = v3056;

    // 0x14189dfaa: mov r10, rcx
    r10 = v3056;

    // 0x14189dfad: xor r8, rdi
    r8 = v3058;

    // 0x14189dfb4: mov rcx, r8
    rcx = v3071;

    // 0x14189dfbb: mov rdx, r8
    rdx = v3071;

    // 0x14189dfe7: mov rdi, r10
    rdi = v3062;

    // 0x14189dfea: mov r14, r10
    r14 = v3062;

    // 0x14189dfed: xor rdi, rsi
    rdi = v3132;

    // 0x14189dff4: mov rcx, rdi
    rcx = v3145;

    // 0x14189dffb: mov r8, rdi
    r8 = v3145;

    // 0x14189e02d: xor r10, r8
    r10 = v3201;

    // 0x14189e034: mov rcx, r10
    rcx = v3221;

    // 0x14189e03b: mov rdi, r10
    rdi = v3221;

    // 0x14189e059: mov r10, r14
    r10 = v3136;

    // 0x14189e05c: xor r10, r8
    r10 = v3268;

    // 0x14189e063: mov rcx, r10
    rcx = v3279;

    // 0x14189e06a: mov r14, r10
    r14 = v3279;

    // 0x14189e081: or rcx, rsi
    rcx = v3194;

    // 0x14189e0c7: add rax, rsi
    rax = v3050;

    // 0x14189e0fd: add r13, rdi
    r13 = t2;

    // 0x14189e107: add r15, rsi
    r15 = v3054;

    // 0x14189e122: or rdx, rcx
    rdx = v3317;

    // 0x14189e134: mov r8, rcx
    r8 = v3538;

    // 0x14189e137: mov r13, rcx
    r13 = v3538;

    // 0x14189e13a: xor r8, rdi
    r8 = v3540;

    // 0x14189e141: mov rcx, r8
    rcx = v3553;

    // 0x14189e148: mov rsi, r8
    rsi = v3553;

    // 0x14189e15c: mov r14, r13
    r14 = v3544;

    // 0x14189e15f: xor r14, r10
    r14 = v3582;

    // 0x14189e166: mov rcx, r14
    rcx = v3593;

    // 0x14189e16d: mov r15, r14
    r15 = v3593;

    // 0x14189e1ac: mov r8, r13
    r8 = v3544;

    // 0x14189e1af: xor r8, rdi
    r8 = v3667;

    // 0x14189e1b6: mov rcx, r8
    rcx = v3689;

    // 0x14189e1bd: mov r10, r8
    r10 = v3689;

    // 0x14189e1f0: mov r8, r13
    r8 = v3544;

    // 0x14189e1f3: xor r8, rdi
    r8 = v3752;

    // 0x14189e1fa: mov rcx, r8
    rcx = v3763;

    // 0x14189e201: mov r10, r8
    r10 = v3763;

    // 0x14189e272: mov rsi, rax
    rsi = v3937;

    // 0x14189e275: mov r8, rax
    r8 = v3937;

    // 0x14189e278: xor rsi, rdx
    rsi = v3939;

    // 0x14189e27f: mov rcx, rsi
    rcx = v3952;

    // 0x14189e286: mov rax, rsi
    rax = v3952;

    // 0x14189e2a1: mov rsi, r8
    rsi = v3943;

    // 0x14189e2a4: xor rsi, rdx
    rsi = v3992;

    // 0x14189e2ab: mov rcx, rsi
    rcx = v4003;

    // 0x14189e2b2: mov rdi, rsi
    rdi = v4003;

    // 0x14189e2b9: shr rdi, cl
    rdi = v4018;

    // 0x14189e2c6: mov r9, rax
    r9 = v3988;

    // 0x14189e2e0: mov rax, r8
    rax = v3943;

    // 0x14189e2e7: mov rdi, r8
    rdi = v3943;

    // 0x14189e2ea: xor rdi, rdx
    rdi = v4061;

    // 0x14189e2f1: mov rcx, rdi
    rcx = v4085;

    // 0x14189e2f8: mov r8, rdi
    r8 = v4085;

    // 0x14189e32f: mov rdi, rax
    rdi = v4063;

    // 0x14189e332: xor rdi, rsi
    rdi = v4168;

    // 0x14189e339: mov rcx, rdi
    rcx = v4179;

    // 0x14189e340: mov r8, rdi
    r8 = v4179;

    // 0x14189e36f: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3102;

    // 0x14189e381: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2818;

    // 0x14189e38b: mov rax, qword ptr [rbp - 0x30]
    rax = v3511;

    // 0x14189e392: add r11, rsi
    r11 = v4286;

    // 0x14189e3aa: sub rcx, r11
    rcx = v4312;

    // 0x14189e3ad: add rax, r11
    rax = v4320;

    // 0x14189e3b5: add rax, rcx
    rax = v4340;

    // 0x14189e3c1: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3024;

    // 0x14189e3c5: mov r15, rsi
    r15 = v4373;

    // 0x14189e3c8: and r15, rax
    r15 = t3;

    // 0x14189e3cf: mov r8, rbx
    r8 = v3022;

    // 0x14189e3d5: shr rsi, 0x1a
    rsi = t4;

    // 0x14189e3d9: and rsi, rax
    rsi = t5;

    // 0x14189e3dc: mov rdx, rbx
    rdx = v3022;

    // 0x14189e3ea: mov rax, r15
    rax = v4377;

    // 0x14189e3f5: mov r13, rsi
    r13 = v4411;

    // 0x14189e3fc: mov rcx, r13
    rcx = v4464;

    // 0x14189e403: mov r14, r15
    r14 = v4377;

    // 0x14189e40a: mov r9, r14
    r9 = v4479;

    // 0x14189e411: add r9, rax
    r9 = v4447;

    // 0x14189e414: mov r10, r9
    r10 = v4492;

    // 0x14189e417: add r9, rcx
    r9 = v4470;

    // 0x14189e42a: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3037;

    // 0x14189e42e: lea edi, [r9 + rbx]
    rdi = t6;

    // 0x14189e438: mov eax, edi
    rax = t6;

    // 0x14189e43a: sub edi, r9d
    rdi = t6;

    // 0x14189e443: mov r9d, ebx
    r9 = t7;

    // 0x14189e446: and r9d, r11d
    r9 = t8;

    // 0x14189e449: and eax, r11d
    rax = t9;

    // 0x14189e44c: and edi, r11d
    rdi = t10;

    // 0x14189e44f: mov r11, rbx
    r11 = v4526;

    // 0x14189e452: shr r11, 0x1e
    r11 = t11;

    // 0x14189e456: mov ebx, r11d
    rbx = t12;

    // 0x14189e45f: and ebx, r12d
    rbx = t13;

    // 0x14189e46d: add r11d, ebx
    r11 = t14;

    // 0x14189e47c: mov rax, qword ptr [rbp - 0x70]
    rax = v3022;

    // 0x14189e488: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3024;

    // 0x14189e48c: shr rdx, 0x34
    rdx = t15;

    // 0x14189e494: mov r15, rdx
    r15 = v4683;

    // 0x14189e497: mov rdx, rcx
    rdx = v4519;

    // 0x14189e4d6: mov r14, qword ptr [rbp - 0x78]
    r14 = v3037;

    // 0x14189e4da: mov rax, r14
    rax = v4816;

    // 0x14189e4dd: shr rax, 0x1d
    rax = t16;

    // 0x14189e4e6: mov eax, r11d
    rax = t14;

    // 0x14189e4e9: sub eax, ecx
    rax = t14;

    // 0x14189e4eb: add eax, edx
    rax = t14;

    // 0x14189e4ed: mov esi, eax
    rsi = t14;

    // 0x14189e4ef: shl rax, 0x1e
    rax = t17;

    // 0x14189e4f3: or rdi, rax
    rdi = t18;

    // 0x14189e4f6: mov r10, r14
    r10 = v4816;

    // 0x14189e4f9: shr r10, 0x3b
    r10 = t19;

    // 0x14189e50d: and esi, r8d
    rsi = t20;

    // 0x14189e510: add r11d, edx
    r11 = t14;

    // 0x14189e513: and r11d, r8d
    r11 = t21;

    // 0x14189e516: mov r8, r14
    r8 = v4816;

    // 0x14189e519: shr r8, 0x3c
    r8 = t22;

    // 0x14189e524: seta r14b
    r14 = t23;

    // 0x14189e550: add al, r8b
    rax = t24;

    // 0x14189e553: add al, bl
    rax = t24;

    // 0x14189e555: sub al, r9b
    rax = t24;

    // 0x14189e562: and rcx, rdi
    rcx = t25;

    // 0x14189e565: movzx eax, al
    rax = t26;

    // 0x14189e568: shl rax, 0x3c
    rax = t27;

    // 0x14189e56c: or rcx, rax
    rcx = t28;

    // 0x14189e579: mov r9, qword ptr [rbp - 0xa0]
    r9 = v2833;

    // 0x14189e587: sub rax, rcx
    rax = t29;

    // 0x14189e58a: mov r12, rcx
    r12 = v5069;

    // 0x14189e59e: mov r14, qword ptr [rbp - 0xb0]
    r14 = v2996;

    // 0x14189e5a5: mov rdi, r14
    rdi = v5118;

    // 0x14189e5a8: xor rdi, rdx
    rdi = t30;

    // 0x14189e5ab: imul rdi, rdx
    rdi = t31;

    // 0x14189e5af: mov rcx, rdi
    rcx = v5129;

    // 0x14189e5b2: shr rcx, 0x3c
    rcx = t32;

    // 0x14189e5b6: mov rsi, rdi
    rsi = v5129;

    // 0x14189e5b9: shr rsi, 0x20
    rsi = t33;

    // 0x14189e5bd: shr rsi, cl
    rsi = t34;

    // 0x14189e5ca: add r15, rax
    r15 = t35;

    // 0x14189e5cd: xor rsi, rdi
    rsi = t36;

    // 0x14189e5d0: imul rsi, rdx
    rsi = t37;

    // 0x14189e5de: mov rdx, r14
    rdx = v5118;

    // 0x14189e5e1: xor rdx, rax
    rdx = t38;

    // 0x14189e5e4: imul rdx, rax
    rdx = t39;

    // 0x14189e5e8: mov rcx, rdx
    rcx = v5190;

    // 0x14189e5eb: shr rcx, 0x3c
    rcx = t40;

    // 0x14189e5ef: mov r11, rdx
    r11 = v5190;

    // 0x14189e5f2: shr r11, 0x20
    r11 = t41;

    // 0x14189e5f6: shr r11, cl
    r11 = t42;

    // 0x14189e603: mov r8, r14
    r8 = v5118;

    // 0x14189e606: xor r8, rdi
    r8 = t43;

    // 0x14189e609: imul r8, rdi
    r8 = t44;

    // 0x14189e60d: mov rcx, r8
    rcx = v5230;

    // 0x14189e610: shr rcx, 0x3c
    rcx = t45;

    // 0x14189e614: mov r10, r8
    r10 = v5230;

    // 0x14189e617: shr r10, 0x20
    r10 = t46;

    // 0x14189e61b: shr r10, cl
    r10 = t47;

    // 0x14189e61e: xor r11, rdx
    r11 = t48;

    // 0x14189e621: imul r11, rax
    r11 = t49;

    // 0x14189e625: xor r10, r8
    r10 = t50;

    // 0x14189e628: imul r10, rdi
    r10 = t51;

    // 0x14189e62c: xor r10, rsi
    r10 = t52;

    // 0x14189e639: xor rdx, r10
    rdx = t53;

    // 0x14189e646: mov rdi, r14
    rdi = v5118;

    // 0x14189e649: xor rdi, rax
    rdi = t54;

    // 0x14189e64c: imul rdi, rax
    rdi = t55;

    // 0x14189e650: mov rcx, rdi
    rcx = v5308;

    // 0x14189e653: shr rcx, 0x3c
    rcx = t56;

    // 0x14189e657: mov r8, rdi
    r8 = v5308;

    // 0x14189e65a: shr r8, 0x20
    r8 = t57;

    // 0x14189e65e: shr r8, cl
    r8 = t58;

    // 0x14189e661: xor r8, rdi
    r8 = t59;

    // 0x14189e664: imul r8, rax
    r8 = t60;

    // 0x14189e668: xor r8, rsi
    r8 = t61;

    // 0x14189e675: xor rcx, r8
    rcx = t62;

    // 0x14189e678: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2903;

    // 0x14189e680: add r15, r12
    r15 = v5103;

    // 0x14189e68a: xor r11, rsi
    r11 = t63;

    // 0x14189e69b: add rax, r11
    rax = t64;

    // 0x14189e6a0: or rcx, rdx
    rcx = t65;

    // 0x14189e6a3: sete dil
    rdi = t66;

    // 0x14189e6b1: mov r8, r14
    r8 = v5118;

    // 0x14189e6b4: xor r8, rdx
    r8 = t67;

    // 0x14189e6b7: imul r8, rdx
    r8 = t68;

    // 0x14189e6bb: mov rcx, r8
    rcx = v5444;

    // 0x14189e6be: shr rcx, 0x3c
    rcx = t69;

    // 0x14189e6c2: mov r10, r8
    r10 = v5444;

    // 0x14189e6c5: shr r10, 0x20
    r10 = t70;

    // 0x14189e6c9: shr r10, cl
    r10 = t71;

    // 0x14189e6cc: xor r10, r8
    r10 = t72;

    // 0x14189e6cf: imul r10, rdx
    r10 = t73;

    // 0x14189e6d3: xor r10, rsi
    r10 = t74;

    // 0x14189e6e8: sete cl
    rcx = t75;

    // 0x14189e6eb: and ecx, edi
    rcx = t76;

    // 0x14189e6ed: mov r15, rcx
    r15 = v5506;

    // 0x14189e6fe: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3022;

    // 0x14189e702: mov r8, rsi
    r8 = v5528;

    // 0x14189e705: xor r8, rdi
    r8 = v5526;

    // 0x14189e70c: mov rcx, r8
    rcx = v5539;

    // 0x14189e713: mov rdx, r8
    rdx = v5539;

    // 0x14189e727: mov r11, rsi
    r11 = v5528;

    // 0x14189e72a: mov r13, rsi
    r13 = v5528;

    // 0x14189e72d: xor r11, r10
    r11 = v5568;

    // 0x14189e734: mov rcx, r11
    rcx = v5581;

    // 0x14189e73b: mov rsi, r11
    rsi = v5581;

    // 0x14189e76d: mov r8, r13
    r8 = v5572;

    // 0x14189e770: xor r8, rdx
    r8 = v5648;

    // 0x14189e777: mov rcx, r8
    rcx = v5659;

    // 0x14189e77e: mov r10, r8
    r10 = v5659;

    // 0x14189e79f: imul rax, r15
    rax = t77;

    // 0x14189e7a6: mov r15, r9
    r15 = v5078;

    // 0x14189e7a9: mov r9, rbx
    r9 = v5364;

    // 0x14189e7b9: sub rdx, rax
    rdx = t78;

    // 0x14189e7d4: mov r8, r13
    r8 = v5572;

    // 0x14189e7d7: xor r8, rdi
    r8 = v5766;

    // 0x14189e7de: mov rcx, r8
    rcx = v5777;

    // 0x14189e7e5: mov r10, r8
    r10 = v5777;

    // 0x14189e825: mov r8, r13
    r8 = v5572;

    // 0x14189e828: xor r8, rdi
    r8 = v5856;

    // 0x14189e82f: mov rcx, r8
    rcx = v5867;

    // 0x14189e836: mov r10, r8
    r10 = v5867;

    // 0x14189e84a: add rdx, rax
    rdx = v5715;

    // 0x14189e84d: sub r10, rdx
    r10 = t79;

    // 0x14189e85a: add rax, r10
    rax = t80;

    // 0x14189e868: add rax, rdx
    rax = v5914;

    // 0x14189e875: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3943;

    // 0x14189e879: xor rdi, rdx
    rdi = v5963;

    // 0x14189e880: mov rcx, rdi
    rcx = v5974;

    // 0x14189e887: mov rsi, rdi
    rsi = v5974;

    // 0x14189e89c: sub rsi, rax
    rsi = t81;

    // 0x14189e8a9: add r13, rsi
    r13 = t82;

    // 0x14189e8ac: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4240;

    // 0x14189e8c1: mov rdi, r14
    rdi = v5118;

    // 0x14189e8c4: xor rdi, rsi
    rdi = t83;

    // 0x14189e8c7: imul rdi, rsi
    rdi = t84;

    // 0x14189e8cb: mov rcx, rdi
    rcx = v6070;

    // 0x14189e8ce: shr rcx, 0x3c
    rcx = t85;

    // 0x14189e8d2: mov rdx, rdi
    rdx = v6070;

    // 0x14189e8d5: shr rdx, 0x20
    rdx = t86;

    // 0x14189e8d9: shr rdx, cl
    rdx = t87;

    // 0x14189e8dc: xor rdx, rdi
    rdx = t88;

    // 0x14189e8e9: mov r10, r14
    r10 = v5118;

    // 0x14189e8ec: xor r10, r8
    r10 = t89;

    // 0x14189e8ef: imul r10, r8
    r10 = t90;

    // 0x14189e8f3: mov rcx, r10
    rcx = v6117;

    // 0x14189e8f6: shr rcx, 0x3c
    rcx = t91;

    // 0x14189e8fa: mov rdi, r10
    rdi = v6117;

    // 0x14189e8fd: shr rdi, 0x20
    rdi = t92;

    // 0x14189e901: shr rdi, cl
    rdi = t93;

    // 0x14189e904: imul rdx, rsi
    rdx = t94;

    // 0x14189e908: xor rdi, r10
    rdi = t95;

    // 0x14189e90b: imul rdi, r8
    rdi = t96;

    // 0x14189e90f: xor rdi, rdx
    rdi = t97;

    // 0x14189e91c: mov r8, r14
    r8 = v5118;

    // 0x14189e91f: xor r8, rsi
    r8 = t98;

    // 0x14189e922: imul r8, rsi
    r8 = t99;

    // 0x14189e926: mov rcx, r8
    rcx = v6179;

    // 0x14189e929: shr rcx, 0x3c
    rcx = t100;

    // 0x14189e92d: mov r10, r8
    r10 = v6179;

    // 0x14189e930: shr r10, 0x20
    r10 = t101;

    // 0x14189e934: shr r10, cl
    r10 = t102;

    // 0x14189e941: xor rcx, rdi
    rcx = t103;

    // 0x14189e944: xor r10, r8
    r10 = t104;

    // 0x14189e947: imul r10, rsi
    r10 = t105;

    // 0x14189e94b: xor r10, rdx
    r10 = t106;

    // 0x14189e958: xor rdi, r10
    rdi = t107;

    // 0x14189e95b: or rdi, rcx
    rdi = t108;

    // 0x14189e968: mov r8, r14
    r8 = v5118;

    // 0x14189e96b: xor r8, rsi
    r8 = t109;

    // 0x14189e96e: imul r8, rsi
    r8 = t110;

    // 0x14189e972: mov rcx, r8
    rcx = v6262;

    // 0x14189e975: shr rcx, 0x3c
    rcx = t111;

    // 0x14189e979: mov r10, r8
    r10 = v6262;

    // 0x14189e97c: shr r10, 0x20
    r10 = t112;

    // 0x14189e980: shr r10, cl
    r10 = t113;

    // 0x14189e983: xor r10, r8
    r10 = t114;

    // 0x14189e986: imul r10, rsi
    r10 = t115;

    // 0x14189e98a: xor r10, rdx
    r10 = t116;

    // 0x14189e997: xor rcx, r10
    rcx = t117;

    // 0x14189e99e: mov r9, qword ptr [rbp - 0x28]
    r9 = v2873;

    // 0x14189e9a2: mov rsi, r15
    rsi = v5721;

    // 0x14189e9b0: lea rsi, [rax + r13]
    rsi = v5955;

    // 0x14189e9b4: neg rsi
    rsi = t118;

    // 0x14189e9c1: add rsi, r8
    rsi = t119;

    // 0x14189e9c4: add rsi, 0x46467
    rsi = t120;

    // 0x14189e9d2: or rcx, rdi
    rcx = t121;

    // 0x14189e9d5: sete r15b
    r15 = t122;

    // 0x14189e9e3: mov r8, r14
    r8 = v5118;

    // 0x14189e9e6: xor r8, rdi
    r8 = t123;

    // 0x14189e9e9: imul r8, rdi
    r8 = t124;

    // 0x14189e9ed: mov rcx, r8
    rcx = v6405;

    // 0x14189e9f0: shr rcx, 0x3c
    rcx = t125;

    // 0x14189e9f4: mov r10, r8
    r10 = v6405;

    // 0x14189e9f7: shr r10, 0x20
    r10 = t126;

    // 0x14189e9fb: shr r10, cl
    r10 = t127;

    // 0x14189ea01: xor r10, r8
    r10 = t128;

    // 0x14189ea04: imul r10, rdi
    r10 = t129;

    // 0x14189ea08: xor r10, rdx
    r10 = t130;

    // 0x14189ea0f: mov rcx, r10
    rcx = v6452;

    // 0x14189ea12: sub rcx, rax
    rcx = t131;

    // 0x14189ea15: sub rcx, r13
    rcx = v6472;

    // 0x14189ea18: sub rcx, rsi
    rcx = v6480;

    // 0x14189ea25: add rdx, rcx
    rdx = t132;

    // 0x14189ea28: add rax, qword ptr [rbp - 0x88]
    rax = t133;

    // 0x14189ea2f: add rax, r13
    rax = v6506;

    // 0x14189ea32: add rax, rsi
    rax = v6514;

    // 0x14189ea3f: add rcx, rax
    rcx = t134;

    // 0x14189ea46: add rcx, rdx
    rcx = v6532;

    // 0x14189ea4d: mov r13, qword ptr [rbp - 0x68]
    r13 = v2805;

    // 0x14189ea51: mov r9, qword ptr [rbp - 0xb8]
    r9 = v2983;

    // 0x14189ea58: sub r13, r9
    r13 = t135;

    // 0x14189ea5b: mov rbx, r11
    rbx = v5725;

    // 0x14189ea5e: or rbx, qword ptr [rbp - 0x20]
    rbx = v5506;

    // 0x14189ea62: mov r11, rbx
    r11 = v6577;

    // 0x14189ea65: or r11, r12
    r11 = v6584;

    // 0x14189ea6c: imul r11, r13
    r11 = t136;

    // 0x14189ea75: mov r8, r14
    r8 = v5118;

    // 0x14189ea78: mov edx, r8d
    rdx = t137;

    // 0x14189ea7b: and edx, esi
    rdx = t138;

    // 0x14189ea82: mov ecx, r8d
    rcx = t139;

    // 0x14189ea85: and ecx, eax
    rcx = t140;

    // 0x14189ea87: add ecx, ecx
    rcx = t141;

    // 0x14189ea89: add eax, r8d
    rax = t142;

    // 0x14189ea8c: and eax, esi
    rax = t143;

    // 0x14189ea8e: neg ecx
    rcx = t144;

    // 0x14189ea90: add r14d, ecx
    r14 = t145;

    // 0x14189ea93: add r14d, 0x5efc82
    r14 = t146;

    // 0x14189ea9a: and r14d, esi
    r14 = t147;

    // 0x14189ea9d: mov r12, r8
    r12 = v6610;

    // 0x14189eaa0: shr r12, 0x19
    r12 = t148;

    // 0x14189eaa4: mov edi, r12d
    rdi = t149;

    // 0x14189eaa7: and edi, esi
    rdi = t150;

    // 0x14189eaa9: mov r10, r8
    r10 = v6610;

    // 0x14189eaac: shr r10, 0x18
    r10 = t151;

    // 0x14189eab0: and r10d, 0x1c3b304
    r10 = t152;

    // 0x14189eabc: seta cl
    rcx = t153;

    // 0x14189eac1: adc r12d, 0xe1d982
    r12 = t154;

    // 0x14189eac8: mov eax, r12d
    rax = t154;

    // 0x14189eacb: sub eax, r10d
    rax = t155;

    // 0x14189eace: sub eax, ecx
    rax = t156;

    // 0x14189ead0: mov edx, eax
    rdx = t156;

    // 0x14189ead2: shl rax, 0x19
    rax = t157;

    // 0x14189ead6: or r14, rax
    r14 = t158;

    // 0x14189ead9: and edx, esi
    rdx = t159;

    // 0x14189eadb: and r12d, esi
    r12 = t160;

    // 0x14189eade: mov rsi, r8
    rsi = v6610;

    // 0x14189eae1: shr rsi, 0x32
    rsi = t161;

    // 0x14189eae5: shr r8, 0x31
    r8 = t162;

    // 0x14189eae9: and r8d, 0x38cc
    r8 = t163;

    // 0x14189eaf5: seta al
    rax = t164;

    // 0x14189eaf8: or r10d, ecx
    r10 = t165;

    // 0x14189eafb: neg r10d
    r10 = t166;

    // 0x14189eb07: sete dl
    rdx = t167;

    // 0x14189eb0a: and edx, ecx
    rdx = t168;

    // 0x14189eb0c: or edx, eax
    rdx = t169;

    // 0x14189eb0e: or edx, r8d
    rdx = t170;

    // 0x14189eb14: adc si, 0
    rsi = t171;

    // 0x14189eb22: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4352;

    // 0x14189eb26: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5370;

    // 0x14189eb31: sub esi, edx
    rsi = t172;

    // 0x14189eb3d: and rax, r14
    rax = t173;

    // 0x14189eb40: add esi, 0x1c66
    rsi = t174;

    // 0x14189eb46: shl rsi, 0x32
    rsi = t175;

    // 0x14189eb4a: sub rax, r9
    rax = t176;

    // 0x14189eb4d: add rax, rsi
    rax = t177;

    // 0x14189eb50: lea rdx, [r11 + r9]
    rdx = t178;

    // 0x14189eb54: sub rax, r11
    rax = t179;

    // 0x14189eb57: mov rcx, r13
    rcx = v6567;

    // 0x14189eb5a: sub rcx, r11
    rcx = t180;

    // 0x14189eb5d: mov r10, qword ptr [rbp - 0x38]
    r10 = v6041;

    // 0x14189eb65: add rdx, rax
    rdx = v7001;

    // 0x14189eb68: sub rcx, rax
    rcx = v7013;

    // 0x14189eb6b: mov r12, r15
    r12 = v6434;

    // 0x14189eb6e: mov rdi, r15
    rdi = v6434;

    // 0x14189eb71: mov rax, qword ptr [rbp - 0x18]
    rax = v6333;

    // 0x14189eb75: or rdi, rax
    rdi = v7047;

    // 0x14189eb80: add rcx, rdx
    rcx = v7027;

    // 0x14189eb83: mov r13, qword ptr [rbp - 0x58]
    r13 = v2673;

    // 0x14189eb87: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6544;

    // 0x14189eb93: or rbx, rax
    rbx = v6577;

    // 0x14189eb96: mov rdx, r15
    rdx = v6434;

    // 0x14189eb99: mov r9, qword ptr [rbp - 0x90]
    r9 = v5849;

    // 0x14189eba0: or rdx, r9
    rdx = v7114;

    // 0x14189eba3: or rdx, rbx
    rdx = v7105;

    // 0x14189ebb8: or rdx, r10
    rdx = v7123;

    // 0x14189ebbb: mov rax, qword ptr [rbp - 0xc0]
    rax = v3403;

    // 0x14189ebc2: imul rax, rdx
    rax = t181;

    // 0x14189ebc6: add rax, rcx
    rax = v7160;

    // 0x14189ebd7: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2970;

    // 0x14189ebea: add rax, rcx
    rax = v7185;

    // 0x14189ebf1: imul rdx, qword ptr [rbp - 0xc8]
    rdx = t182;

    // 0x14189ec0a: add rdx, rcx
    rdx = t183;

    // 0x14189ec1d: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3022;

    // 0x14189ec21: mov rdx, rsi
    rdx = v7274;

    // 0x14189ec2f: or r15, rdx
    r15 = v7278;

    // 0x14189ec40: mov rax, qword ptr [rbp - 0xa8]
    rax = v5069;

    // 0x14189ec47: sub rsi, rax
    rsi = t184;

    // 0x14189ec4a: mov rdi, rsi
    rdi = v7302;

    // 0x14189ec4d: mov r14, qword ptr [rbp - 0x20]
    r14 = v5506;

    // 0x14189ec51: imul rdi, r14
    rdi = t185;

    // 0x14189ec55: add rax, rdi
    rax = t186;

    // 0x14189ec66: sub r8, rax
    r8 = t187;

    // 0x14189ec69: mov r11, qword ptr [rbp - 0x10]
    r11 = v5725;

    // 0x14189ec71: add rdi, r8
    rdi = v7314;

    // 0x14189ec74: sub rsi, rdi
    rsi = t188;

    // 0x14189ec77: mov rdi, rsi
    rdi = v7354;

    // 0x14189ec7a: mov rbx, r9
    rbx = v7114;

    // 0x14189ec81: sub r15, rax
    r15 = t187;

    // 0x14189ec84: sub r15, r8
    r15 = v7370;

    // 0x14189ec87: sub r15, rdi
    r15 = v7378;

    // 0x14189ec8e: sub rsi, rdi
    rsi = v7354;

    // 0x14189ec91: sub rsi, r15
    rsi = v7398;

    // 0x14189ec94: sub rdx, rax
    rdx = t187;

    // 0x14189ec97: lea r9, [rax + r8]
    r9 = v7318;

    // 0x14189ec9b: sub rdx, r8
    rdx = v7414;

    // 0x14189ec9e: add r9, rdi
    r9 = v7422;

    // 0x14189eca1: sub rdx, rdi
    rdx = v7424;

    // 0x14189eca9: sub rdx, rsi
    rdx = v7440;

    // 0x14189ecac: sub rdx, r15
    rdx = v7452;

    // 0x14189ecaf: add r15, r9
    r15 = v7432;

    // 0x14189ecb2: add r15, rsi
    r15 = v7468;

    // 0x14189ecb9: add r15, rdx
    r15 = v7476;

    // 0x14189ecc3: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v2831;

    // 0x14189ecca: mov rax, qword ptr [rbp - 0xd8]
    rax = v3452;

    // 0x14189ecd1: lea r9, [rax + rsi]
    r9 = t189;

    // 0x14189ecd5: mov r10, r14
    r10 = v7312;

    // 0x14189ecd8: imul r10, r9
    r10 = t190;

    // 0x14189ece6: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3062;

    // 0x14189ecf1: mov r15, rax
    r15 = v7509;

    // 0x14189ecf4: mov r14, rax
    r14 = v7509;

    // 0x14189ecf7: sub r15, r10
    r15 = t191;

    // 0x14189ecfa: add r12, r15
    r12 = v7531;

    // 0x14189ed01: lea r11, [r10 + r12]
    r11 = v7515;

    // 0x14189ed05: sub r9, r11
    r9 = t192;

    // 0x14189ed08: mov rdx, r9
    rdx = v7553;

    // 0x14189ed3c: mov r8, rdi
    r8 = v7631;

    // 0x14189ed49: imul rdi, rsi
    rdi = t193;

    // 0x14189ed4d: add rdi, r14
    rdi = t194;

    // 0x14189ed50: sub rdi, r10
    rdi = t195;

    // 0x14189ed53: sub r15, r12
    r15 = v7531;

    // 0x14189ed56: sub rdi, r12
    rdi = v7654;

    // 0x14189ed59: add rcx, r11
    rcx = t196;

    // 0x14189ed5c: sub r15, rdx
    r15 = v7662;

    // 0x14189ed5f: sub r9, rdx
    r9 = v7553;

    // 0x14189ed62: sub rdi, rdx
    rdi = v7670;

    // 0x14189ed65: add rcx, rdx
    rcx = v7678;

    // 0x14189ed68: add r15, r8
    r15 = v7686;

    // 0x14189ed6b: mov r11, qword ptr [rbp - 0x38]
    r11 = v6041;

    // 0x14189ed73: sub r9, r15
    r9 = v7694;

    // 0x14189ed76: sub rdi, r15
    rdi = v7702;

    // 0x14189ed79: add rcx, r15
    rcx = v7710;

    // 0x14189ed7c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6333;

    // 0x14189ed84: sub rdi, r9
    rdi = v7740;

    // 0x14189ed87: add rcx, r9
    rcx = v7748;

    // 0x14189ed8a: mov r10, qword ptr [rbp - 0x40]
    r10 = v6434;

    // 0x14189ed92: add rcx, rdi
    rcx = v7770;

    // 0x14189edae: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3037;

    // 0x14189edb2: sub rax, rcx
    rax = t197;

    // 0x14189edb9: mov r9, rdx
    r9 = v7756;

    // 0x14189edc6: imul rdx, rcx
    rdx = t198;

    // 0x14189edca: sub rdx, rax
    rdx = v7827;

    // 0x14189edd1: add rdx, rax
    rdx = v7819;

    // 0x14189edd4: add rdx, rcx
    rdx = v7809;

    // 0x14189edde: mov rax, qword ptr [rbp - 0x100]
    rax = v3490;

    // 0x14189ede5: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6586;

    // 0x14189ede9: imul rdx, rax
    rdx = t199;

    // 0x14189eded: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3384;

    // 0x14189edf4: sub rcx, rdx
    rcx = t200;

    // 0x14189edf7: add rcx, r8
    rcx = v7880;

    // 0x14189edfe: sub rax, rdx
    rax = t201;

    // 0x14189ee01: sub rax, rcx
    rax = v7900;

    // 0x14189ee09: add rdx, qword ptr [rbp - 0x60]
    rdx = v7874;

    // 0x14189ee0d: add rdx, rcx
    rdx = v7920;

    // 0x14189ee10: add rdx, rax
    rdx = v7928;

    // 0x14189ee24: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5389;

    // 0x14189ee28: sub rax, rcx
    rax = t202;

    // 0x14189ee2b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5725;

    // 0x14189ee33: add rax, rcx
    rax = v7957;

    // 0x14189ee40: sub rcx, rax
    rcx = t203;

    // 0x14189ee47: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6452;

    // 0x14189ee4b: sub rdx, rax
    rdx = t204;

    // 0x14189ee4e: sub rdx, rcx
    rdx = v7997;

    // 0x14189ee51: mov rdi, rdx
    rdi = v8005;

    // 0x14189ee5e: add rdx, rdi
    rdx = t205;

    // 0x14189ee61: add rax, qword ptr [rbp - 0x88]
    rax = t206;

    // 0x14189ee68: add rax, rcx
    rax = v8025;

    // 0x14189ee75: add rcx, rax
    rcx = t207;

    // 0x14189ee7c: add rcx, rdx
    rcx = v8043;

    // 0x14189ee86: mov r8, qword ptr [rbp - 0x20]
    r8 = v5506;

    // 0x14189ee8a: mov rax, r8
    rax = v8074;

    // 0x14189ee97: imul r8, rcx
    r8 = t208;

    // 0x14189eea5: add rcx, r8
    rcx = t209;

    // 0x14189eeac: sub r8, rcx
    r8 = v8080;

    // 0x14189eeb9: add rdx, r8
    rdx = t210;

    // 0x14189eec0: sub r8, rdx
    r8 = v8098;

    // 0x14189eecd: add rsi, r8
    rsi = t211;

    // 0x14189eede: imul rax, rdi
    rax = t212;

    // 0x14189eee2: sub r8, rsi
    r8 = v8120;

    // 0x14189eee5: add rdi, r8
    rdi = t213;

    // 0x14189eeec: sub r8, rdi
    r8 = v8148;

    // 0x14189eeef: mov r9, r8
    r9 = v8168;

    // 0x14189eefc: add r8, r9
    r8 = t214;

    // 0x14189ef03: add rax, qword ptr [rbp - 0x80]
    rax = t215;

    // 0x14189ef07: add rax, rcx
    rax = v8192;

    // 0x14189ef0a: add rax, rdx
    rax = v8200;

    // 0x14189ef0d: add rax, rsi
    rax = v8208;

    // 0x14189ef10: add rax, rdi
    rax = v8216;

    // 0x14189ef13: add rax, r8
    rax = v8224;

    // 0x14189ef20: add rcx, rax
    rcx = t216;

    // 0x14189ef23: add rcx, qword ptr [rbp - 0x28]
    rcx = t217;

    // 0x14189ef27: mov r12, r13
    r12 = v7079;

    // 0x14189ef31: pop rbp
    rbp = v2057;

    // 0x1403a2c08: mov rsp, r12
    rsp = v8258;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7071;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7164;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7206;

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
    r9 = v7239;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7488;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7784;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7851;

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
    rdx = v7936;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a2c18: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t218;
    *(uint8_t*)0x7fff001fee4e = t219;
    *(uint8_t*)0x7fff001fee4d = t220;
    *(uint8_t*)0x7fff001fee4c = t221;
    *(uint8_t*)0x7fff001fee4b = t222;
    *(uint8_t*)0x7fff001fee4a = t223;
    *(uint8_t*)0x7fff001fee49 = t224;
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
    *(uint8_t*)0x7fff001fee77 = t225;
    *(uint8_t*)0x7fff001fee76 = t226;
    *(uint8_t*)0x7fff001fee75 = t227;
    *(uint8_t*)0x7fff001fee74 = t228;
    *(uint8_t*)0x7fff001fee73 = t229;
    *(uint8_t*)0x7fff001fee72 = t230;
    *(uint8_t*)0x7fff001fee71 = t231;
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
    *(uint8_t*)0x7fff001fee97 = t232;
    *(uint8_t*)0x7fff001fee96 = t233;
    *(uint8_t*)0x7fff001fee95 = t234;
    *(uint8_t*)0x7fff001fee94 = t235;
    *(uint8_t*)0x7fff001fee93 = t236;
    *(uint8_t*)0x7fff001fee92 = t237;
    *(uint8_t*)0x7fff001fee91 = t238;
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
    *(uint8_t*)0x7fff001feecf = t239;
    *(uint8_t*)0x7fff001feece = t240;
    *(uint8_t*)0x7fff001feecd = t241;
    *(uint8_t*)0x7fff001feecc = t242;
    *(uint8_t*)0x7fff001feecb = t243;
    *(uint8_t*)0x7fff001feeca = t244;
    *(uint8_t*)0x7fff001feec9 = t245;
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
    *(uint8_t*)0x7fff001fee27 = t246;
    *(uint8_t*)0x7fff001fee26 = t247;
    *(uint8_t*)0x7fff001fee25 = t248;
    *(uint8_t*)0x7fff001fee24 = t249;
    *(uint8_t*)0x7fff001fee23 = t250;
    *(uint8_t*)0x7fff001fee22 = t251;
    *(uint8_t*)0x7fff001fee21 = t252;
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
    *(uint8_t*)0x7fff001fef2f = t253;
    *(uint8_t*)0x7fff001fef2e = t254;
    *(uint8_t*)0x7fff001fef2d = t255;
    *(uint8_t*)0x7fff001fef2c = t256;
    *(uint8_t*)0x7fff001fef2b = t257;
    *(uint8_t*)0x7fff001fef2a = t258;
    *(uint8_t*)0x7fff001fef29 = t259;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t260;
    *(uint8_t*)0x7fff001fef3e = t261;
    *(uint8_t*)0x7fff001fef3d = t262;
    *(uint8_t*)0x7fff001fef3c = t263;
    *(uint8_t*)0x7fff001fef3b = t264;
    *(uint8_t*)0x7fff001fef3a = t265;
    *(uint8_t*)0x7fff001fef39 = t266;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t267;
    *(uint8_t*)0x7fff001fef46 = t268;
    *(uint8_t*)0x7fff001fef45 = t269;
    *(uint8_t*)0x7fff001fef44 = t270;
    *(uint8_t*)0x7fff001fef43 = t271;
    *(uint8_t*)0x7fff001fef42 = t272;
    *(uint8_t*)0x7fff001fef41 = t273;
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
    *(uint8_t*)0x7fff001fef67 = t274;
    *(uint8_t*)0x7fff001fef66 = t275;
    *(uint8_t*)0x7fff001fef65 = t276;
    *(uint8_t*)0x7fff001fef64 = t277;
    *(uint8_t*)0x7fff001fef63 = t278;
    *(uint8_t*)0x7fff001fef62 = t279;
    *(uint8_t*)0x7fff001fef61 = t280;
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
    *(uint8_t*)0x7fff001fef97 = t281;
    *(uint8_t*)0x7fff001fef96 = t282;
    *(uint8_t*)0x7fff001fef95 = t283;
    *(uint8_t*)0x7fff001fef94 = t284;
    *(uint8_t*)0x7fff001fef93 = t285;
    *(uint8_t*)0x7fff001fef92 = t286;
    *(uint8_t*)0x7fff001fef91 = t287;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t288;
    *(uint8_t*)0x7fff001fef9e = t289;
    *(uint8_t*)0x7fff001fef9d = t290;
    *(uint8_t*)0x7fff001fef9c = t291;
    *(uint8_t*)0x7fff001fef9b = t292;
    *(uint8_t*)0x7fff001fef9a = t293;
    *(uint8_t*)0x7fff001fef99 = t294;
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
    *(uint8_t*)0x7fff001fefb7 = t295;
    *(uint8_t*)0x7fff001fefb6 = t296;
    *(uint8_t*)0x7fff001fefb5 = t297;
    *(uint8_t*)0x7fff001fefb4 = t298;
    *(uint8_t*)0x7fff001fefb3 = t299;
    *(uint8_t*)0x7fff001fefb2 = t300;
    *(uint8_t*)0x7fff001fefb1 = t301;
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

    // 0x1404021d9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141af70e9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141af70fa: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14189de83: push rbp
    *(uint8_t*)0x7fff001fee37 = t274;
    *(uint8_t*)0x7fff001fee36 = t275;
    *(uint8_t*)0x7fff001fee35 = t276;
    *(uint8_t*)0x7fff001fee34 = t277;
    *(uint8_t*)0x7fff001fee33 = t278;
    *(uint8_t*)0x7fff001fee32 = t279;
    *(uint8_t*)0x7fff001fee31 = t280;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14189de92: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x1b;
    *(uint8_t*)0x7fff001fedae = 0xae;
    *(uint8_t*)0x7fff001fedad = 0x7d;
    *(uint8_t*)0x7fff001fedac = 0x7d;
    *(uint8_t*)0x7fff001fedab = 0x95;
    *(uint8_t*)0x7fff001fedaa = 0x92;
    *(uint8_t*)0x7fff001feda9 = 0x1e;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x14189de9e: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t302;
    *(uint8_t*)0x7fff001fedce = t303;
    *(uint8_t*)0x7fff001fedcd = t304;
    *(uint8_t*)0x7fff001fedcc = t305;
    *(uint8_t*)0x7fff001fedcb = t306;
    *(uint8_t*)0x7fff001fedca = t307;
    *(uint8_t*)0x7fff001fedc9 = t308;
    *(uint64_t*)0x7fff001fedc8 = v2805;

    // 0x14189deaa: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2818;

    // 0x14189dec8: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t309;
    *(uint8_t*)0x7fff001fed3e = t310;
    *(uint8_t*)0x7fff001fed3d = t311;
    *(uint8_t*)0x7fff001fed3c = t312;
    *(uint8_t*)0x7fff001fed3b = t313;
    *(uint8_t*)0x7fff001fed3a = t314;
    *(uint8_t*)0x7fff001fed39 = t315;
    *(uint64_t*)0x7fff001fed38 = v2831;

    // 0x14189dedb: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9526ac27e1ee8c84;

    // 0x14189dee1: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2873;

    // 0x14189def1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe5e5fb1e9f7c052a;

    // 0x14189def8: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2903;

    // 0x14189df06: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe5e5fb1e9f7c0529;

    // 0x14189df37: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x60;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v2970;

    // 0x14189df43: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t316;
    *(uint8_t*)0x7fff001fed7e = t317;
    *(uint8_t*)0x7fff001fed7d = t318;
    *(uint8_t*)0x7fff001fed7c = t319;
    *(uint8_t*)0x7fff001fed7b = t320;
    *(uint8_t*)0x7fff001fed7a = t321;
    *(uint8_t*)0x7fff001fed79 = t322;
    *(uint64_t*)0x7fff001fed78 = v2983;

    // 0x14189df52: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t323;
    *(uint8_t*)0x7fff001fed86 = t324;
    *(uint8_t*)0x7fff001fed85 = t325;
    *(uint8_t*)0x7fff001fed84 = t326;
    *(uint8_t*)0x7fff001fed83 = t327;
    *(uint8_t*)0x7fff001fed82 = t328;
    *(uint8_t*)0x7fff001fed81 = t329;
    *(uint64_t*)0x7fff001fed80 = v2996;

    // 0x14189df61: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v3009;

    // 0x14189df75: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t330;
    *(uint8_t*)0x7fff001fee16 = t331;
    *(uint8_t*)0x7fff001fee15 = t332;
    *(uint8_t*)0x7fff001fee14 = t333;
    *(uint8_t*)0x7fff001fee13 = t334;
    *(uint8_t*)0x7fff001fee12 = t335;
    *(uint8_t*)0x7fff001fee11 = t336;
    *(uint64_t*)0x7fff001fee10 = v3024;

    // 0x14189df81: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t337;
    *(uint8_t*)0x7fff001fedbe = t338;
    *(uint8_t*)0x7fff001fedbd = t339;
    *(uint8_t*)0x7fff001fedbc = t340;
    *(uint8_t*)0x7fff001fedbb = t341;
    *(uint8_t*)0x7fff001fedba = t342;
    *(uint8_t*)0x7fff001fedb9 = t343;
    *(uint64_t*)0x7fff001fedb8 = v3037;

    // 0x14189dfd2: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3102;

    // 0x14189e026: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3062;

    // 0x14189e0a5: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x26;
    *(uint8_t*)0x7fff001fed96 = 0xb3;
    *(uint8_t*)0x7fff001fed95 = 0x8;
    *(uint8_t*)0x7fff001fed94 = 0x31;
    *(uint8_t*)0x7fff001fed93 = 0x7d;
    *(uint8_t*)0x7fff001fed92 = 0xb9;
    *(uint8_t*)0x7fff001fed91 = 0x1a;
    *(uint64_t*)0x7fff001fed90 = v2833;

    // 0x14189e0af: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3364;

    // 0x14189e0c0: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3384;

    // 0x14189e0ca: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t344;
    *(uint8_t*)0x7fff001fed76 = t345;
    *(uint8_t*)0x7fff001fed75 = t346;
    *(uint8_t*)0x7fff001fed74 = t347;
    *(uint8_t*)0x7fff001fed73 = t348;
    *(uint8_t*)0x7fff001fed72 = t349;
    *(uint8_t*)0x7fff001fed71 = t350;
    *(uint64_t*)0x7fff001fed70 = v3403;

    // 0x14189e0e2: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x70;
    *(uint8_t*)0x7fff001fed66 = 0x19;
    *(uint8_t*)0x7fff001fed65 = 0xca;
    *(uint8_t*)0x7fff001fed64 = 0x18;
    *(uint8_t*)0x7fff001fed63 = 0xb2;
    *(uint8_t*)0x7fff001fed62 = 0xf7;
    *(uint8_t*)0x7fff001fed61 = 0x99;
    *(uint64_t*)0x7fff001fed60 = v3431;

    // 0x14189e0f6: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0xff;
    *(uint8_t*)0x7fff001fed5e = 0xff;
    *(uint8_t*)0x7fff001fed5d = 0x80;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0xff;
    *(uint8_t*)0x7fff001fed5a = 0xe0;
    *(uint8_t*)0x7fff001fed59 = 0xf;
    *(uint64_t*)0x7fff001fed58 = v3452;

    // 0x14189e100: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = t351;
    *(uint8_t*)0x7fff001fed6e = t352;
    *(uint8_t*)0x7fff001fed6d = t353;
    *(uint8_t*)0x7fff001fed6c = t354;
    *(uint8_t*)0x7fff001fed6b = t355;
    *(uint8_t*)0x7fff001fed6a = t356;
    *(uint8_t*)0x7fff001fed69 = t357;
    *(uint64_t*)0x7fff001fed68 = v3471;

    // 0x14189e10a: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = t358;
    *(uint8_t*)0x7fff001fed36 = t359;
    *(uint8_t*)0x7fff001fed35 = t360;
    *(uint8_t*)0x7fff001fed34 = t361;
    *(uint8_t*)0x7fff001fed33 = t362;
    *(uint8_t*)0x7fff001fed32 = t363;
    *(uint8_t*)0x7fff001fed31 = t364;
    *(uint64_t*)0x7fff001fed30 = v3490;

    // 0x14189e11e: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3511;

    // 0x14189e192: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x817ca01e7b5c2690;

    // 0x14189e198: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14189e1a5: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3544;

    // 0x14189e1db: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd04fbcf39472a6e5;

    // 0x14189e1e2: mov byte ptr [rbp - 3], r9b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x14189e224: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xca1b8a9e5ee8a937;

    // 0x14189e22a: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14189e239: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14189e243: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14189e255: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14189e2e3: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v3943;

    // 0x14189e30c: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v4050;

    // 0x14189e35e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7c98086e50306af6;

    // 0x14189e36b: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4240;

    // 0x14189e3b8: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4352;

    // 0x14189e3cb: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3022;

    // 0x14189e3e6: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x14189e3f1: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4447;

    // 0x14189e42e: lea edi, [r9 + rbx]
    *(bytes<0>*)<sym> = t365;

    // 0x14189e443: mov r9d, ebx
    *(bytes<0>*)<sym> = t365;

    // 0x14189e446: and r9d, r11d
    *(bytes<0>*)<sym> = t366;

    // 0x14189e449: and eax, r11d
    *(bytes<0>*)<sym> = t367;

    // 0x14189e44c: and edi, r11d
    *(bytes<0>*)<sym> = t367;

    // 0x14189e456: mov ebx, r11d
    *(bytes<0>*)<sym> = t368;

    // 0x14189e45f: and ebx, r12d
    *(bytes<0>*)<sym> = t369;

    // 0x14189e462: mov dword ptr [rbp - 0x10], ebx
    *(uint8_t*)0x7fff001fee23 = t370;
    *(uint8_t*)0x7fff001fee22 = t371;
    *(uint8_t*)0x7fff001fee21 = t372;
    *(uint32_t*)0x7fff001fee20 = v4599;

    // 0x14189e467: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14189e46d: add r11d, ebx
    *(bytes<0>*)<sym> = t368;

    // 0x14189e473: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14189e4a9: cmp qword ptr [rbp - 0x50], r10
    *(bytes<0>*)<sym> = v4447;

    // 0x14189e4bc: cmp rcx, r10
    *(bytes<0>*)<sym> = v4519;

    // 0x14189e50d: and esi, r8d
    *(bytes<0>*)<sym> = t373;

    // 0x14189e513: and r11d, r8d
    *(bytes<0>*)<sym> = t373;

    // 0x14189e520: cmp dword ptr [rbp - 0x10], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14189e52a: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14189e538: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14189e53e: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14189e565: movzx eax, al
    *(bytes<0>*)<sym> = t374;
    *(bytes<0>*)<sym> = t375;

    // 0x14189e58d: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t376;
    *(uint8_t*)0x7fff001fed8e = t377;
    *(uint8_t*)0x7fff001fed8d = t378;
    *(uint8_t*)0x7fff001fed8c = t379;
    *(uint8_t*)0x7fff001fed8b = t380;
    *(uint8_t*)0x7fff001fed8a = t381;
    *(uint8_t*)0x7fff001fed89 = t382;
    *(uint64_t*)0x7fff001fed88 = v5069;

    // 0x14189e683: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t383;
    *(uint8_t*)0x7fff001fed9e = t384;
    *(uint8_t*)0x7fff001fed9d = t385;
    *(uint8_t*)0x7fff001fed9c = t386;
    *(uint8_t*)0x7fff001fed9b = t387;
    *(uint8_t*)0x7fff001fed9a = t388;
    *(uint8_t*)0x7fff001fed99 = t389;
    *(uint64_t*)0x7fff001fed98 = v5370;

    // 0x14189e68d: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t390;
    *(uint8_t*)0x7fff001fede6 = t391;
    *(uint8_t*)0x7fff001fede5 = t392;
    *(uint8_t*)0x7fff001fede4 = t393;
    *(uint8_t*)0x7fff001fede3 = t394;
    *(uint8_t*)0x7fff001fede2 = t395;
    *(uint8_t*)0x7fff001fede1 = t396;
    *(uint64_t*)0x7fff001fede0 = v5389;

    // 0x14189e6e0: cmp r10, rcx
    *(bytes<0>*)<sym> = t397;

    // 0x14189e6eb: and ecx, edi
    *(bytes<0>*)<sym> = t398;

    // 0x14189e6f0: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t399;
    *(uint8_t*)0x7fff001fee16 = t400;
    *(uint8_t*)0x7fff001fee15 = t401;
    *(uint8_t*)0x7fff001fee14 = t402;
    *(uint8_t*)0x7fff001fee13 = t403;
    *(uint8_t*)0x7fff001fee12 = t404;
    *(uint8_t*)0x7fff001fee11 = t405;
    *(uint64_t*)0x7fff001fee10 = v5506;

    // 0x14189e7c0: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5725;

    // 0x14189e808: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x5556c88a9c1cd9c8;

    // 0x14189e861: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5849;

    // 0x14189e8b3: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6041;

    // 0x14189e9ac: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6333;

    // 0x14189ea0b: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t406;
    *(uint8_t*)0x7fff001fedee = t407;
    *(uint8_t*)0x7fff001feded = t408;
    *(uint8_t*)0x7fff001fedec = t409;
    *(uint8_t*)0x7fff001fedeb = t410;
    *(uint8_t*)0x7fff001fedea = t411;
    *(uint8_t*)0x7fff001fede9 = t412;
    *(uint64_t*)0x7fff001fede8 = v6452;

    // 0x14189ea49: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t413;
    *(uint8_t*)0x7fff001fee0e = t414;
    *(uint8_t*)0x7fff001fee0d = t415;
    *(uint8_t*)0x7fff001fee0c = t416;
    *(uint8_t*)0x7fff001fee0b = t417;
    *(uint8_t*)0x7fff001fee0a = t418;
    *(uint8_t*)0x7fff001fee09 = t419;
    *(uint64_t*)0x7fff001fee08 = v6544;

    // 0x14189ea68: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t420;
    *(uint8_t*)0x7fff001fedce = t421;
    *(uint8_t*)0x7fff001fedcd = t422;
    *(uint8_t*)0x7fff001fedcc = t423;
    *(uint8_t*)0x7fff001fedcb = t403;
    *(uint8_t*)0x7fff001fedca = t404;
    *(uint8_t*)0x7fff001fedc9 = t405;
    *(uint64_t*)0x7fff001fedc8 = v6586;

    // 0x14189ea78: mov edx, r8d
    *(bytes<0>*)<sym> = t424;

    // 0x14189ea7b: and edx, esi
    *(bytes<0>*)<sym> = t425;

    // 0x14189ea82: mov ecx, r8d
    *(bytes<0>*)<sym> = t424;

    // 0x14189ea85: and ecx, eax
    *(bytes<0>*)<sym> = t426;

    // 0x14189ea87: add ecx, ecx
    *(bytes<0>*)<sym> = t427;

    // 0x14189ea89: add eax, r8d
    *(bytes<0>*)<sym> = t428;

    // 0x14189ea8c: and eax, esi
    *(bytes<0>*)<sym> = t429;

    // 0x14189ea8e: neg ecx
    *(bytes<0>*)<sym> = t430;

    // 0x14189ea90: add r14d, ecx
    *(bytes<0>*)<sym> = t431;

    // 0x14189ea93: add r14d, 0x5efc82
    *(bytes<0>*)<sym> = t432;

    // 0x14189ea9a: and r14d, esi
    *(bytes<0>*)<sym> = t433;

    // 0x14189eaa4: mov edi, r12d
    *(bytes<0>*)<sym> = t434;

    // 0x14189eaa7: and edi, esi
    *(bytes<0>*)<sym> = t435;

    // 0x14189eab0: and r10d, 0x1c3b304
    *(bytes<0>*)<sym> = t436;

    // 0x14189eab9: cmp r14d, eax
    *(bytes<0>*)<sym> = t437;

    // 0x14189eabf: cmp eax, edx
    *(bytes<0>*)<sym> = t438;

    // 0x14189eac1: adc r12d, 0xe1d982
    *(bytes<0>*)<sym> = t439;

    // 0x14189eacb: sub eax, r10d
    *(bytes<0>*)<sym> = t440;

    // 0x14189eace: sub eax, ecx
    *(bytes<0>*)<sym> = t441;

    // 0x14189ead9: and edx, esi
    *(bytes<0>*)<sym> = t442;

    // 0x14189eadb: and r12d, esi
    *(bytes<0>*)<sym> = t443;

    // 0x14189eae9: and r8d, 0x38cc
    *(bytes<0>*)<sym> = t444;

    // 0x14189eaf2: cmp edx, r12d
    *(bytes<0>*)<sym> = t445;

    // 0x14189eaf8: or r10d, ecx
    *(bytes<0>*)<sym> = t446;

    // 0x14189eafb: neg r10d
    *(bytes<0>*)<sym> = t447;

    // 0x14189eb00: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = t448;

    // 0x14189eb0a: and edx, ecx
    *(bytes<0>*)<sym> = t449;

    // 0x14189eb0c: or edx, eax
    *(bytes<0>*)<sym> = t450;

    // 0x14189eb0e: or edx, r8d
    *(bytes<0>*)<sym> = t451;

    // 0x14189eb11: cmp r12d, edi
    *(bytes<0>*)<sym> = t452;

    // 0x14189eb2d: mov qword ptr [rax + rcx], rdi
    *(uint8_t*)0x7fff001ff00f = t453;
    *(uint8_t*)0x7fff001ff00e = t454;
    *(uint8_t*)0x7fff001ff00d = t455;
    *(uint8_t*)0x7fff001ff00c = t456;
    *(uint8_t*)0x7fff001ff00b = t457;
    *(uint8_t*)0x7fff001ff00a = t458;
    *(uint8_t*)0x7fff001ff009 = t459;
    *(uint64_t*)0x7fff001ff008 = v6938;

    // 0x14189eb31: sub esi, edx
    *(bytes<0>*)<sym> = t460;

    // 0x14189eb40: add esi, 0x1c66
    *(bytes<0>*)<sym> = t461;

    // 0x14189eb78: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7049;

    // 0x14189eb8b: mov qword ptr [r13], rdx
    *(uint8_t*)0x7fff001fee47 = t462;
    *(uint8_t*)0x7fff001fee46 = t463;
    *(uint8_t*)0x7fff001fee45 = t464;
    *(uint8_t*)0x7fff001fee44 = t465;
    *(uint8_t*)0x7fff001fee43 = t466;
    *(uint8_t*)0x7fff001fee42 = t467;
    *(uint8_t*)0x7fff001fee41 = t468;
    *(uint64_t*)0x7fff001fee40 = v7081;

    // 0x14189eb8f: mov qword ptr [r13 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t469;
    *(uint8_t*)0x7fff001fee4e = t470;
    *(uint8_t*)0x7fff001fee4d = t471;
    *(uint8_t*)0x7fff001fee4c = t472;
    *(uint8_t*)0x7fff001fee4b = t473;
    *(uint8_t*)0x7fff001fee4a = t474;
    *(uint8_t*)0x7fff001fee49 = t475;
    *(uint64_t*)0x7fff001fee48 = v7071;

    // 0x14189ebb4: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7132;

    // 0x14189ebc9: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t476;
    *(uint8_t*)0x7fff001fee76 = t477;
    *(uint8_t*)0x7fff001fee75 = t478;
    *(uint8_t*)0x7fff001fee74 = t479;
    *(uint8_t*)0x7fff001fee73 = t480;
    *(uint8_t*)0x7fff001fee72 = t481;
    *(uint8_t*)0x7fff001fee71 = t482;
    *(uint64_t*)0x7fff001fee70 = v7164;

    // 0x14189ebe6: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6434;

    // 0x14189ebed: mov qword ptr [r13 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7206;

    // 0x14189ec0d: mov qword ptr [r13 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t483;
    *(uint8_t*)0x7fff001fef2e = t484;
    *(uint8_t*)0x7fff001fef2d = t485;
    *(uint8_t*)0x7fff001fef2c = t486;
    *(uint8_t*)0x7fff001fef2b = t487;
    *(uint8_t*)0x7fff001fef2a = t488;
    *(uint8_t*)0x7fff001fef29 = t489;
    *(uint64_t*)0x7fff001fef28 = v7239;

    // 0x14189ecbc: mov qword ptr [r13 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = t490;
    *(uint8_t*)0x7fff001fef36 = t491;
    *(uint8_t*)0x7fff001fef35 = t492;
    *(uint8_t*)0x7fff001fef34 = t493;
    *(uint8_t*)0x7fff001fef33 = t494;
    *(uint8_t*)0x7fff001fef32 = t495;
    *(uint8_t*)0x7fff001fef31 = t496;
    *(uint64_t*)0x7fff001fef30 = v7488;

    // 0x14189ed30: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14189ed95: mov qword ptr [r13 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t497;
    *(uint8_t*)0x7fff001fef46 = t498;
    *(uint8_t*)0x7fff001fef45 = t499;
    *(uint8_t*)0x7fff001fef44 = t500;
    *(uint8_t*)0x7fff001fef43 = t501;
    *(uint8_t*)0x7fff001fef42 = t502;
    *(uint8_t*)0x7fff001fef41 = t503;
    *(uint64_t*)0x7fff001fef40 = v7784;

    // 0x14189edd7: mov qword ptr [r13 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t504;
    *(uint8_t*)0x7fff001fef66 = t505;
    *(uint8_t*)0x7fff001fef65 = t506;
    *(uint8_t*)0x7fff001fef64 = t507;
    *(uint8_t*)0x7fff001fef63 = t508;
    *(uint8_t*)0x7fff001fef62 = t509;
    *(uint8_t*)0x7fff001fef61 = t510;
    *(uint64_t*)0x7fff001fef60 = v7851;

    // 0x14189ee13: mov qword ptr [r13 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t511;
    *(uint8_t*)0x7fff001fefb6 = t512;
    *(uint8_t*)0x7fff001fefb5 = t513;
    *(uint8_t*)0x7fff001fefb4 = t514;
    *(uint8_t*)0x7fff001fefb3 = t515;
    *(uint8_t*)0x7fff001fefb2 = t516;
    *(uint8_t*)0x7fff001fefb1 = t517;
    *(uint64_t*)0x7fff001fefb0 = v7936;

    // 0x14189ee7f: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t518;
    *(uint8_t*)0x7fff001fefde = t519;
    *(uint8_t*)0x7fff001fefdd = t520;
    *(uint8_t*)0x7fff001fefdc = t521;
    *(uint8_t*)0x7fff001fefdb = t522;
    *(uint8_t*)0x7fff001fefda = t523;
    *(uint8_t*)0x7fff001fefd9 = t524;
    *(uint64_t*)0x7fff001fefd8 = v8055;

    // 0x1403a2c0b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x2c;
    *(uint64_t*)0x7fff001fee38 = 0x1403a2c10;

    // 0x1403a2c18: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x2c;
    *(uint64_t*)0x7fff001feff8 = 0x1403a2c1c;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;
```
