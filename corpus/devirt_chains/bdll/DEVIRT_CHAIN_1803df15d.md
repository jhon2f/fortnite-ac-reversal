# Devirtualized pseudocode — chain bdll_1803df15d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803df15d` |
| seed | `0x521d58038b48c788` |
| insns_emulated | `3811` |
| expected_insns | `1740` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x35a130e6374624ca` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1091 |
| raw mem_writes | 6520 |
| stmts after lifting | 2523 |
| constant-only writes before fold | 1169 |
| constant-only writes after fold  | 1169 |
| byte-stores coalesced | 130 |
| stmts killed by DCE | 571 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.56 |

## Final register state (meta.final_regs)

```
   rax = 0x1e03bf0c9614fd90
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x35a130e6374624cc
```

## CSE common sub-expressions

```
    t1 = (v3218 & v3205)
    t2 = (0x23d0 + v3145)
    t3 = (v3238 & v3205)
    t4 = (v3247 >> 0x26)
    t5 = zext<?>(v3275)
    t6 = (v3276 << 0x26)
    t7 = (v3284 | v3240)
    t8 = (v3298 - v3201)
    t9 = (v4246 + 0x2348)
   t10 = (v4248 & v4256)
   t11 = zext<?>(v4288)
   t12 = (v4372 ^ v4368)
   t13 = (v4374 * v4368)
   t14 = (v4385 >> 0x3c)
   t15 = (v4394 >> 0x20)
   t16 = (v4396 >> (zext<64>(extract<7:0>(v4387)) & 0x3f))
   t17 = (v4412 ^ v4410)
   t18 = (v4416 * v4410)
   t19 = (v4427 >> 0x3c)
   t20 = (v4436 >> 0x20)
   t21 = (v4438 >> (zext<64>(extract<7:0>(v4429)) & 0x3f))
   t22 = (v4403 ^ v4381)
   t23 = (v4452 * v4368)
   t24 = (v4445 ^ v4423)
   t25 = (v4463 * v4410)
   t26 = (v4470 ^ v4459)
   t27 = (v4481 ^ v4474)
   t28 = (v4492 ^ v4490)
   t29 = (v4496 * v4490)
   t30 = (v4507 >> 0x3c)
   t31 = (v4516 >> 0x20)
   t32 = (v4518 >> (zext<64>(extract<7:0>(v4509)) & 0x3f))
   t33 = (v4525 ^ v4503)
   t34 = (v4532 * v4490)
   t35 = (v4539 ^ v4459)
   t36 = (v4550 ^ v4543)
   t37 = (v4559 << 0x26)
   t38 = (v4561 | v4273)
   t39 = (v4552 | v4483)
   t40 = concat(0x0, ((v4616 == 1) ? 0x1 : 0x0))
   t41 = (v4622 ^ v4620)
   t42 = (v4624 * v4620)
   t43 = (v4635 >> 0x3c)
   t44 = (v4644 >> 0x20)
   t45 = (v4646 >> (zext<64>(extract<7:0>(v4637)) & 0x3f))
   t46 = (v4653 ^ v4631)
   t47 = (v4660 * v4620)
   t48 = (v4667 ^ v4459)
   t49 = concat(0x0, ((v4693 == 1) ? 0x1 : 0x0))
   t50 = (v4701 ^ v4699)
   t51 = (v4703 * v4699)
   t52 = (v4714 >> 0x3c)
   t53 = (v4723 >> 0x20)
   t54 = (v4725 >> (zext<64>(extract<7:0>(v4716)) & 0x3f))
   t55 = zext<?>(v4739)
   t56 = (v4732 ^ v4710)
   t57 = (v4760 * v4699)
   t58 = (v4767 ^ v4459)
   t59 = (v4801 + v4791)
   t60 = (v4824 * v3391)
   t61 = (v4830 >> 0x20)
   t62 = zext<?>(v4841)
   t63 = zext<?>(v4844)
   t64 = zext<?>(v4852)
   t65 = zext<?>(v4855)
   t66 = (v4803 * v4747)
   t67 = (v4867 >> 0x34)
   t68 = concat(extract<63:16>(v4869), (extract<15:0>(v4869) + zext<?>(v4878)))
   t69 = zext<?>(v4892)
   t70 = zext<?>(v4900)
   t71 = zext<?>(v4908)
   t72 = (v4916 >> 0x3f)
   t73 = zext<?>(v4925)
   t74 = concat(extract<63:8>(v4926), (extract<7:0>(v4918) ^ extract<7:0>(v4908)))
   t75 = concat(extract<63:8>(v4926), ((extract<7:0>(v4918) ^ extract<7:0>(v4908)) & extract<7:0>(v4918)))
   t76 = (v4944 ^ v4942)
   t77 = (v4946 * v4942)
   t78 = (v4957 >> 0x3c)
   t79 = (v4966 >> 0x20)
   t80 = (v4968 >> (zext<64>(extract<7:0>(v4959)) & 0x3f))
   t81 = concat(extract<63:8>(v4926), (((extract<7:0>(v4918) ^ extract<7:0>(v4908)) & extract<7:0>(v4918)) ^ extract<7:0>(v4908)))
   t82 = (v4975 ^ v4953)
   t83 = (v4989 * v4942)
   t84 = (v5002 ^ v5000)
   t85 = (v5004 * v5000)
   t86 = (v5015 >> 0x3c)
   t87 = (v5024 >> 0x20)
   t88 = (v5026 >> (zext<64>(extract<7:0>(v5017)) & 0x3f))
   t89 = (v5033 ^ v5011)
   t90 = (v5040 * v5000)
   t91 = (v4996 ^ v5047)
   t92 = (v5058 ^ v5051)
   t93 = (v5069 ^ v5067)
   t94 = (v5071 * v5067)
   t95 = (v5082 >> 0x3c)
   t96 = (v5091 >> 0x20)
   t97 = (v5093 >> (zext<64>(extract<7:0>(v5084)) & 0x3f))
   t98 = (v5100 ^ v5078)
   t99 = (v5107 * v5067)
  t100 = (v5114 ^ v5047)
  t101 = (v5127 ^ v5125)
  t102 = (v5129 * v5125)
  t103 = (v5140 >> 0x3c)
  t104 = (v5149 >> 0x20)
  t105 = (v5151 >> (zext<64>(extract<7:0>(v5142)) & 0x3f))
  t106 = (v5165 ^ v5118)
  t107 = (v5167 | v5060)
  t108 = (v5158 ^ v5136)
  t109 = (v5181 * v5125)
  t110 = (v5188 ^ v5047)
  t111 = (v5199 ^ v5192)
  t112 = (v5201 | v5174)
  t113 = concat(extract<63:8>(v4926), ~((((extract<7:0>(v4918) ^ extract<7:0>(v4908)) & extract<7:0>(v4918)) ^ extract<7:0>(v4908))))
  t114 = concat(extract<63:8>(v5208), ((v5213 == 0) ? 0x1 : 0x0))
  t115 = concat(extract<63:8>(v5208), (((v5213 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4918) ^ extract<7:0>(v4908)) & extract<7:0>(v4918)) ^ extract<7:0>(v4908)))))
  t116 = zext<?>(v5226)
  t117 = concat(extract<63:8>(v5227), (extract<7:0>(v4918) ^ (((v5213 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4918) ^ extract<7:0>(v4908)) & extract<7:0>(v4918)) ^ extract<7:0>(v4908))))))
  t118 = concat(extract<63:8>(v5227), ((extract<7:0>(v4918) ^ (((v5213 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4918) ^ extract<7:0>(v4908)) & extract<7:0>(v4918)) ^ extract<7:0>(v4908))))) & extract<7:0>(v4918)))
  t119 = (v5256 - v5254)
  t120 = (v5277 + v5258)
  t121 = concat(extract<63:8>(v5227), (((extract<7:0>(v4918) ^ (((v5213 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4918) ^ extract<7:0>(v4908)) & extract<7:0>(v4918)) ^ extract<7:0>(v4908))))) & extract<7:0>(v4918)) ^ (((v5213 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4918) ^ extract<7:0>(v4908)) & extract<7:0>(v4918)) ^ extract<7:0>(v4908))))))
  t122 = zext<?>(v5295)
  t123 = zext<?>(v5298)
  t124 = (v5279 * v5299)
  t125 = (v5325 ^ v5321)
  t126 = (v5327 * v5321)
  t127 = (v5338 >> 0x3c)
  t128 = (v5347 >> 0x20)
  t129 = (v5349 >> (zext<64>(extract<7:0>(v5340)) & 0x3f))
  t130 = (v5254 + v5317)
  t131 = (v5365 - v5363)
  t132 = (v5356 ^ v5334)
  t133 = (v5375 * v5321)
  t134 = (v5388 ^ v5386)
  t135 = (v5390 * v5386)
  t136 = (v5401 >> 0x3c)
  t137 = (v5410 >> 0x20)
  t138 = (v5412 >> (zext<64>(extract<7:0>(v5403)) & 0x3f))
  t139 = (v5419 ^ v5397)
  t140 = (v5426 * v5386)
  t141 = (v5382 ^ v5433)
  t142 = (v5446 ^ v5444)
  t143 = (v5448 * v5444)
  t144 = (v5459 >> 0x3c)
  t145 = (v5468 >> 0x20)
  t146 = (v5470 >> (zext<64>(extract<7:0>(v5461)) & 0x3f))
  t147 = (v5484 ^ v5437)
  t148 = (v5477 ^ v5455)
  t149 = (v5493 * v5444)
  t150 = (v5500 ^ v5433)
  t151 = (v5511 ^ v5504)
  t152 = (v5513 | v5486)
  t153 = (v5529 ^ v5527)
  t154 = (v5531 * v5527)
  t155 = (v5542 >> 0x3c)
  t156 = (v5551 >> 0x20)
  t157 = (v5553 >> (zext<64>(extract<7:0>(v5544)) & 0x3f))
  t158 = (v5560 ^ v5538)
  t159 = (v5567 * v5527)
  t160 = (v5574 ^ v5433)
  t161 = (v5585 ^ v5578)
  t162 = (v5587 | v5520)
  t163 = concat(0x0, ((v5634 == 1) ? 0x1 : 0x0))
  t164 = (v5323 ^ v5686)
  t165 = (v5688 * v5686)
  t166 = (v5699 >> 0x3c)
  t167 = (v5708 >> 0x20)
  t168 = (v5710 >> (zext<64>(extract<7:0>(v5701)) & 0x3f))
  t169 = (v5717 ^ v5695)
  t170 = (v5741 * v5686)
  t171 = (v5748 ^ v5433)
  t172 = (v5770 - v5772)
  t173 = (v5774 - v5317)
  t174 = (v5782 - v5618)
  t175 = (v5838 + v5790)
  t176 = (v5859 - v5772)
  t177 = zext<?>(v5876)
  t178 = (v5840 * v5877)
  t179 = (v5866 - v5317)
  t180 = (v5899 - v5618)
  t181 = (v5907 - v5895)
  t182 = (v5923 + v5915)
  t183 = (v4863 + v5937)
  t184 = (v5956 + v5317)
  t185 = (v5964 + v5618)
  t186 = (v5972 + v5895)
  t187 = (v5988 + v5980)
  t188 = (v5990 + v6018)
  t189 = (v6043 | v4826)
  t190 = (v6041 + v4826)
  t191 = (v6052 - v6045)
  t192 = zext<?>(v6066)
  t193 = (v6069 + v6067)
  t194 = zext<?>(v6081)
  t195 = (v6071 - v6082)
  t196 = (v6056 & v6099)
  t197 = (v6058 & v6099)
  t198 = (v6089 & v6099)
  t199 = (v6140 >> 0x28)
  t200 = zext<?>(v6151)
  t201 = concat(0x0, (((~(v6168) & ~(v6172)) == 1) ? 0x1 : 0x0))
  t202 = concat(0x0, (((~(v6185) & ~(v6189)) == 1) ? 0x1 : 0x0))
  t203 = (v6091 & v6099)
  t204 = zext<?>(v6208)
  t205 = zext<?>(v6217)
  t206 = zext<?>(v6234)
  t207 = zext<?>(v6243)
  t208 = (v6244 << 0x28)
  t209 = (v6252 | v6193)
  t210 = (v4832 + 0x1)
  t211 = (v6273 << 0x20)
  t212 = (v6282 & v6275)
  t213 = zext<?>(v6291)
  t214 = (v6275 | v6292)
  t215 = zext<?>(v6301)
  t216 = (v6294 & v6099)
  t217 = zext<?>(v6324)
  t218 = (v6325 << 0x28)
  t219 = (v6333 | v6309)
  t220 = (v6340 - v6259)
  t221 = (v6355 + v6259)
  t222 = (v6367 - v6359)
  t223 = (v6379 | v6381)
  t224 = (v6383 | v4740)
  t225 = (v6401 | v5299)
  t226 = (v6369 * v6408)
  t227 = (v6415 + v6359)
  t228 = (v6557 & v6559)
  t229 = (v6561 + v6561)
  t230 = (v6549 + v6559)
  t231 = (v6576 - v6568)
  t232 = (v6588 >> 0x25)
  t233 = zext<?>(v6621)
  t234 = (v6578 & v6631)
  t235 = (v6590 >> 0x26)
  t236 = zext<?>(v6671)
  t237 = (v6580 & v6631)
  t238 = zext<?>(v6695)
  t239 = (v6696 << 0x26)
  t240 = (v6704 | v6680)
  t241 = (v6718 - v6427)
  t242 = (v6730 + v6427)
  t243 = (v6752 * v6746)
  t244 = (v6746 * v6758)
  t245 = (v6764 * v6744)
  t246 = (v6744 * v6750)
  t247 = (v6770 + v3352)
  t248 = (v6766 + v6760)
  t249 = (v6774 + v6760)
  t250 = (v6754 + v4826)
  t251 = (v6782 * v6377)
  t252 = (v6798 + v6806)
  t253 = (v6790 - v6806)
  t254 = (v6826 + v6810)
  t255 = (v6838 * v3458)
  t256 = (v6844 & v6846)
  t257 = (v6855 >> 0x11)
  t258 = (v6864 & v6857)
  t259 = (v6873 & v6857)
  t260 = (v6857 & 0xffffffffffff8000)
  t261 = (v6882 + v6840)
  t262 = (v6889 + 0x10)
  t263 = (v6899 & v6846)
  t264 = (v6891 & v6846)
  t265 = (v6921 >> 0x28)
  t266 = concat(0x0, (((~(v6939) & ~(v6943)) == 1) ? 0x1 : 0x0))
  t267 = (v4826 >> 0x39)
  t268 = zext<?>(v6962)
  t269 = zext<?>(v7005)
  t270 = (v7006 << 0x28)
  t271 = (v7032 + v7025)
  t272 = (v7054 - v7050)
  t273 = (v6408 | v6728)
  t274 = (v7064 * v7056)
  t275 = (v7071 + v7075)
  t276 = (v7145 - v7137)
  t277 = (v7155 | v4740)
  t278 = (v7157 * v7147)
  t279 = (v7176 - v7164)
  t280 = (v7192 + v7184)
  t281 = (v7214 - v7164)
  t282 = (v7164 + v7210)
  t283 = (v7222 - v7210)
  t284 = (v7246 + v7238)
  t285 = (v7137 + v7230)
  t286 = (v7264 - v7230)
  t287 = (v7248 * v7274)
  t288 = (v7256 + v7276)
  t289 = (v7266 - v7276)
  t290 = (v7296 + v7280)
  t291 = (v7332 ^ v7340)
  t292 = (v7349 * v7342)
  t293 = (v7355 * v7342)
  t294 = (v7351 - v7361)
  t295 = (v7357 - v7361)
  t296 = (v7375 - v7371)
  t297 = (v7383 * v7274)
  t298 = (v7391 + v7371)
  t299 = (v7361 + v7395)
  t300 = -(v7395)
  t301 = (v7419 + v7403)
  t302 = (v6711 - v7340)
  t303 = (v7452 + v7442)
  t304 = (v7477 - v4192)
  t305 = (v7487 + v7479)
  t306 = concat(extract<63:8>(v7442), ((v5634 == 0) ? 0x1 : 0x0))
  t307 = zext<?>(v7527)
  t308 = concat(extract<63:8>(v7530), (v7526 & 0xac))
  t309 = zext<?>(v7540)
  t310 = (v7541 | v7456)
  t311 = (v7543 * v7489)
  t312 = (v7575 * v4568)
  t313 = (v7598 * v7590)
  t314 = -(v7614)
  t315 = (v7600 + v7628)
  t316 = (v7636 * v7274)
  t317 = (v7620 + v7644)
  t318 = (v7628 - v7644)
  t319 = (v7656 + v6549)
  t320 = (v7672 + v7648)
  t321 = (v7699 * v7695)
  t322 = (v7705 * v6383)
  t323 = (v7717 * v7697)
  t324 = (v6840 + v7713)
  t325 = (v7724 - v7713)
  t326 = (v7744 + v7728)
  t327 = zext<?>(v7836)
  t328 = zext<?>(v7844)
  t329 = (v7528 | v7456)
  t330 = (v7905 * v7898)
  t331 = (v7911 + v7907)
  t332 = (v7969 * v7977)
  t333 = (v7993 - v7995)
  t334 = (v7995 + v7983)
  t335 = (v8023 - v7979)
  t336 = (v8041 + v8039)
  t337 = (v8043 * v8051)
  t338 = (v7979 + v8053)
  t339 = (v7959 - v8057)
  t340 = (v8067 + v8059)
  t341 = (v8079 + v5752)
  t342 = (v8087 - v7979)
  t343 = (v8095 - v8053)
  t344 = (v8103 - v8113)
  t345 = (v8125 + v8117)
  t346 = (v8135 + v8057)
  t347 = (v8145 + v8113)
  t348 = (v8161 + v8153)
  t349 = (v8127 * v8171)
  t350 = (v8163 + v8173)
  t351 = (v8206 * v7977)
  t352 = (v8196 - v8214)
  t353 = (v8226 + v8218)
  t354 = (v8238 + v8214)
  t355 = (v8256 + v8254)
  t356 = (v8258 + v8266)
  t357 = (v8316 + v8005)
  t358 = (v8318 + v8326)
  t359 = (v8349 * v7977)
  t360 = (v8355 * v7977)
  t361 = (v8361 + v8357)
  t362 = (v8363 * v8051)
  t363 = (v8357 - v8371)
  t364 = (v8383 + v8375)
  t365 = (v8375 - v8393)
  t366 = (v8405 + v8397)
  t367 = (v8407 * v8171)
  t368 = (v8397 - v8415)
  t369 = (v8427 + v8419)
  t370 = (v8351 + v8143)
  t371 = (v8441 + v8371)
  t372 = (v8449 + v8393)
  t373 = (v8457 + v8415)
  t374 = (v8465 + v8437)
  t375 = (v8473 + v6022)
  t376 = (v8489 + v8481)
  t377 = (v8677 * v8675)
  t378 = (v8683 >> 0x20)
  t379 = (v8692 >> 0x3c)
  t380 = (v8685 >> (zext<64>(extract<7:0>(v8694)) & 0x3f))
  t381 = (v8701 ^ v8679)
  t382 = (v8710 * v8675)
  t383 = (v8717 ^ v8673)
  t384 = (v8728 * v8721)
  t385 = -(v8730)
  t386 = (v8746 * v8721)
  t387 = -(v8748)
  t388 = (v8764 * v8721)
  t389 = -(v8766)
  t390 = (v8782 * v8721)
  t391 = (v8788 ^ v8673)
  t392 = (v8790 ^ v8784)
  t393 = (v8804 * v8721)
  t394 = (v8810 - v8806)
  t395 = extract<63:56>(v2059)
  t396 = extract<55:48>(v2059)
  t397 = extract<47:40>(v2059)
  t398 = extract<39:32>(v2059)
  t399 = extract<31:24>(v2059)
  t400 = extract<23:16>(v2059)
  t401 = extract<15:8>(v2059)
  t402 = extract<63:56>(v2050)
  t403 = extract<55:48>(v2050)
  t404 = extract<47:40>(v2050)
  t405 = extract<39:32>(v2050)
  t406 = extract<31:24>(v2050)
  t407 = extract<23:16>(v2050)
  t408 = extract<15:8>(v2050)
  t409 = extract<63:56>(v2056)
  t410 = extract<55:48>(v2056)
  t411 = extract<47:40>(v2056)
  t412 = extract<39:32>(v2056)
  t413 = extract<31:24>(v2056)
  t414 = extract<23:16>(v2056)
  t415 = extract<15:8>(v2056)
  t416 = extract<63:56>(v2048)
  t417 = extract<55:48>(v2048)
  t418 = extract<47:40>(v2048)
  t419 = extract<39:32>(v2048)
  t420 = extract<31:24>(v2048)
  t421 = extract<23:16>(v2048)
  t422 = extract<15:8>(v2048)
  t423 = extract<63:56>(v2049)
  t424 = extract<55:48>(v2049)
  t425 = extract<47:40>(v2049)
  t426 = extract<39:32>(v2049)
  t427 = extract<31:24>(v2049)
  t428 = extract<23:16>(v2049)
  t429 = extract<15:8>(v2049)
  t430 = extract<63:56>(v2055)
  t431 = extract<55:48>(v2055)
  t432 = extract<47:40>(v2055)
  t433 = extract<39:32>(v2055)
  t434 = extract<31:24>(v2055)
  t435 = extract<23:16>(v2055)
  t436 = extract<15:8>(v2055)
  t437 = extract<63:56>(v2054)
  t438 = extract<55:48>(v2054)
  t439 = extract<47:40>(v2054)
  t440 = extract<39:32>(v2054)
  t441 = extract<31:24>(v2054)
  t442 = extract<23:16>(v2054)
  t443 = extract<15:8>(v2054)
  t444 = extract<63:56>(v2051)
  t445 = extract<55:48>(v2051)
  t446 = extract<47:40>(v2051)
  t447 = extract<39:32>(v2051)
  t448 = extract<31:24>(v2051)
  t449 = extract<23:16>(v2051)
  t450 = extract<15:8>(v2051)
  t451 = extract<63:56>(v2247)
  t452 = extract<55:48>(v2247)
  t453 = extract<47:40>(v2247)
  t454 = extract<39:32>(v2247)
  t455 = extract<31:24>(v2247)
  t456 = extract<23:16>(v2247)
  t457 = extract<15:8>(v2247)
  t458 = extract<63:56>(v2058)
  t459 = extract<55:48>(v2058)
  t460 = extract<47:40>(v2058)
  t461 = extract<39:32>(v2058)
  t462 = extract<31:24>(v2058)
  t463 = extract<23:16>(v2058)
  t464 = extract<15:8>(v2058)
  t465 = extract<63:56>(v2053)
  t466 = extract<55:48>(v2053)
  t467 = extract<47:40>(v2053)
  t468 = extract<39:32>(v2053)
  t469 = extract<31:24>(v2053)
  t470 = extract<23:16>(v2053)
  t471 = extract<15:8>(v2053)
  t472 = extract<63:56>(v2057)
  t473 = extract<55:48>(v2057)
  t474 = extract<47:40>(v2057)
  t475 = extract<39:32>(v2057)
  t476 = extract<31:24>(v2057)
  t477 = extract<23:16>(v2057)
  t478 = extract<15:8>(v2057)
  t479 = extract<63:56>(v3145)
  t480 = extract<55:48>(v3145)
  t481 = extract<47:40>(v3145)
  t482 = extract<39:32>(v3145)
  t483 = extract<31:24>(v3145)
  t484 = extract<23:16>(v3145)
  t485 = extract<15:8>(v3145)
  t486 = extract<63:56>(v3220)
  t487 = extract<55:48>(v3220)
  t488 = extract<47:40>(v3220)
  t489 = extract<39:32>(v3220)
  t490 = extract<31:24>(v3220)
  t491 = extract<23:16>(v3220)
  t492 = extract<15:8>(v3220)
  t493 = extract<63:56>(v3249)
  t494 = extract<55:48>(v3249)
  t495 = extract<47:40>(v3249)
  t496 = extract<39:32>(v3249)
  t497 = extract<31:24>(v3249)
  t498 = extract<23:16>(v3249)
  t499 = extract<15:8>(v3249)
  t500 = (v3240 - v3220)
  t501 = (extract<31:0>(v3249) + zext<?>(v3269))
  t502 = extract<63:56>(v3352)
  t503 = extract<55:48>(v3352)
  t504 = extract<47:40>(v3352)
  t505 = extract<39:32>(v3352)
  t506 = extract<31:24>(v3352)
  t507 = extract<23:16>(v3352)
  t508 = extract<15:8>(v3352)
  t509 = extract<63:56>(v3378)
  t510 = extract<55:48>(v3378)
  t511 = extract<47:40>(v3378)
  t512 = extract<39:32>(v3378)
  t513 = extract<31:24>(v3378)
  t514 = extract<23:16>(v3378)
  t515 = extract<15:8>(v3378)
  t516 = extract<63:56>(v3391)
  t517 = extract<55:48>(v3391)
  t518 = extract<47:40>(v3391)
  t519 = extract<39:32>(v3391)
  t520 = extract<31:24>(v3391)
  t521 = extract<23:16>(v3391)
  t522 = extract<15:8>(v3391)
  t523 = extract<63:56>(v3406)
  t524 = extract<55:48>(v3406)
  t525 = extract<47:40>(v3406)
  t526 = extract<39:32>(v3406)
  t527 = extract<31:24>(v3406)
  t528 = extract<23:16>(v3406)
  t529 = extract<15:8>(v3406)
  t530 = extract<63:56>(v3432)
  t531 = extract<55:48>(v3432)
  t532 = extract<47:40>(v3432)
  t533 = extract<39:32>(v3432)
  t534 = extract<31:24>(v3432)
  t535 = extract<23:16>(v3432)
  t536 = extract<15:8>(v3432)
  t537 = extract<63:56>(v3445)
  t538 = extract<55:48>(v3445)
  t539 = extract<47:40>(v3445)
  t540 = extract<39:32>(v3445)
  t541 = extract<31:24>(v3445)
  t542 = extract<23:16>(v3445)
  t543 = extract<15:8>(v3445)
  t544 = extract<63:56>(v3458)
  t545 = extract<55:48>(v3458)
  t546 = extract<47:40>(v3458)
  t547 = extract<39:32>(v3458)
  t548 = extract<31:24>(v3458)
  t549 = extract<23:16>(v3458)
  t550 = extract<15:8>(v3458)
  t551 = extract<63:56>(v3664)
  t552 = extract<55:48>(v3664)
  t553 = extract<47:40>(v3664)
  t554 = extract<39:32>(v3664)
  t555 = extract<31:24>(v3664)
  t556 = extract<23:16>(v3664)
  t557 = extract<15:8>(v3664)
  t558 = (v4258 - v3220)
  t559 = extract<63:56>(v4258)
  t560 = extract<55:48>(v4258)
  t561 = extract<47:40>(v4258)
  t562 = extract<39:32>(v4258)
  t563 = extract<31:24>(v4258)
  t564 = extract<23:16>(v4258)
  t565 = extract<15:8>(v4258)
  t566 = (extract<31:0>(v4286) + zext<?>(v4267))
  t567 = extract<63:56>(v4568)
  t568 = extract<55:48>(v4568)
  t569 = extract<47:40>(v4568)
  t570 = extract<39:32>(v4568)
  t571 = extract<31:24>(v4568)
  t572 = extract<23:16>(v4568)
  t573 = extract<15:8>(v4568)
  t574 = (v4671 - v4678)
  t575 = (extract<31:0>(v4697) & extract<31:0>(v4618))
  t576 = extract<63:56>(v4740)
  t577 = extract<55:48>(v4740)
  t578 = extract<47:40>(v4740)
  t579 = extract<39:32>(v4740)
  t580 = extract<31:24>(v4739)
  t581 = extract<23:16>(v4739)
  t582 = extract<15:8>(v4739)
  t583 = extract<63:56>(v4771)
  t584 = extract<55:48>(v4771)
  t585 = extract<47:40>(v4771)
  t586 = extract<39:32>(v4771)
  t587 = extract<31:24>(v4771)
  t588 = extract<23:16>(v4771)
  t589 = extract<15:8>(v4771)
  t590 = extract<31:0>(v4832)
  t591 = (v4841 & 0xfffff)
  t592 = extract<31:0>((0xffff9 + v4832))
  t593 = (v4852 & 0xfffff)
  t594 = (v4855 - v4844)
  t595 = (extract<31:0>(v4884) - 0x1)
  t596 = (v4892 >> 0xb)
  t597 = (v4900 & 0x1)
  t598 = extract<31:0>(v4918)
  t599 = extract<63:56>(v5254)
  t600 = extract<55:48>(v5254)
  t601 = extract<47:40>(v5254)
  t602 = extract<39:32>(v5254)
  t603 = extract<31:24>(v5254)
  t604 = extract<23:16>(v5254)
  t605 = extract<15:8>(v5254)
  t606 = (((extract<7:0>(v4918) ^ (((v5213 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4918) ^ extract<7:0>(v4908)) & extract<7:0>(v4918)) ^ extract<7:0>(v4908))))) & extract<7:0>(v4918)) ^ (((v5213 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4918) ^ extract<7:0>(v4908)) & extract<7:0>(v4918)) ^ extract<7:0>(v4908)))))
  t607 = zext<?>(v5294)
  t608 = (v5295 & 0x1)
  t609 = extract<63:56>(v5299)
  t610 = extract<55:48>(v5299)
  t611 = extract<47:40>(v5299)
  t612 = extract<39:32>(v5299)
  t613 = extract<31:24>(v5298)
  t614 = extract<23:16>(v5298)
  t615 = extract<15:8>(v5298)
  t616 = extract<63:56>(v5724)
  t617 = extract<55:48>(v5724)
  t618 = extract<47:40>(v5724)
  t619 = extract<39:32>(v5724)
  t620 = extract<31:24>(v5724)
  t621 = extract<23:16>(v5724)
  t622 = extract<15:8>(v5724)
  t623 = extract<63:56>(v5752)
  t624 = extract<55:48>(v5752)
  t625 = extract<47:40>(v5752)
  t626 = extract<39:32>(v5752)
  t627 = extract<31:24>(v5752)
  t628 = extract<23:16>(v5752)
  t629 = extract<15:8>(v5752)
  t630 = (extract<31:0>(v5680) & 0x1)
  t631 = extract<63:56>(v5877)
  t632 = extract<55:48>(v5877)
  t633 = extract<47:40>(v5877)
  t634 = extract<39:32>(v5877)
  t635 = extract<31:24>(v5876)
  t636 = extract<23:16>(v5876)
  t637 = extract<15:8>(v5876)
  t638 = extract<63:56>(v6022)
  t639 = extract<55:48>(v6022)
  t640 = extract<47:40>(v6022)
  t641 = extract<39:32>(v6022)
  t642 = extract<31:24>(v6022)
  t643 = extract<23:16>(v6022)
  t644 = extract<15:8>(v6022)
  t645 = extract<31:0>((0x1 + v4826))
  t646 = (v6066 & extract<31:0>(v6058))
  t647 = (0x60 | extract<31:0>(v6142))
  t648 = (v6103 - v6110)
  t649 = (v6117 - v6110)
  t650 = (v6124 - v6193)
  t651 = ((extract<31:0>(v6191) + v6151) + zext<?>(v6202))
  t652 = (0x60 + extract<31:0>(v6142))
  t653 = (v6124 - v6067)
  t654 = ((v6217 + extract<31:0>(v6174)) + zext<?>(v6228))
  t655 = (v6234 - v6208)
  t656 = extract<31:0>(v4826)
  t657 = (extract<31:0>(v6266) >> 0x8)
  t658 = (v6309 - v6284)
  t659 = (v6301 + zext<?>(v6318))
  t660 = extract<63:56>(v6383)
  t661 = extract<55:48>(v6383)
  t662 = extract<47:40>(v6383)
  t663 = extract<39:32>(v6383)
  t664 = extract<31:24>(v6383)
  t665 = extract<23:16>(v6383)
  t666 = extract<15:8>(v6383)
  t667 = (extract<31:0>(v6592) & 0xd408b2)
  t668 = (v6640 - v6633)
  t669 = ((0x6a0459 + extract<31:0>(v6647)) + zext<?>(v6665))
  t670 = (v6640 - v6680)
  t671 = (v6671 - (v6621 + zext<?>(v6689)))
  t672 = (v6848 - v6907)
  t673 = (v6875 - v6866)
  t674 = ((extract<31:0>(v6947) + extract<31:0>(v6923)) + zext<?>(v6956))
  t675 = extract<63:56>(v6973)
  t676 = extract<55:48>(v6973)
  t677 = extract<47:40>(v6973)
  t678 = extract<39:32>(v6973)
  t679 = extract<31:24>(v6973)
  t680 = extract<23:16>(v6973)
  t681 = extract<15:8>(v6973)
  t682 = extract<63:56>(v6734)
  t683 = extract<55:48>(v6734)
  t684 = extract<47:40>(v6734)
  t685 = extract<39:32>(v6734)
  t686 = extract<31:24>(v6734)
  t687 = extract<23:16>(v6734)
  t688 = extract<15:8>(v6734)
  t689 = (v6914 - v6907)
  t690 = ((v6962 + extract<31:0>(v6945)) + zext<?>(v6999))
  t691 = extract<63:56>(v6830)
  t692 = extract<55:48>(v6830)
  t693 = extract<47:40>(v6830)
  t694 = extract<39:32>(v6830)
  t695 = extract<31:24>(v6830)
  t696 = extract<23:16>(v6830)
  t697 = extract<15:8>(v6830)
  t698 = extract<63:56>(v7083)
  t699 = extract<55:48>(v7083)
  t700 = extract<47:40>(v7083)
  t701 = extract<39:32>(v7083)
  t702 = extract<31:24>(v7083)
  t703 = extract<23:16>(v7083)
  t704 = extract<15:8>(v7083)
  t705 = extract<63:56>(v7300)
  t706 = extract<55:48>(v7300)
  t707 = extract<47:40>(v7300)
  t708 = extract<39:32>(v7300)
  t709 = extract<31:24>(v7300)
  t710 = extract<23:16>(v7300)
  t711 = extract<15:8>(v7300)
  t712 = extract<63:56>(v7423)
  t713 = extract<55:48>(v7423)
  t714 = extract<47:40>(v7423)
  t715 = extract<39:32>(v7423)
  t716 = extract<31:24>(v7423)
  t717 = extract<23:16>(v7423)
  t718 = extract<15:8>(v7423)
  t719 = extract<63:56>(v7458)
  t720 = extract<55:48>(v7458)
  t721 = extract<47:40>(v7458)
  t722 = extract<39:32>(v7458)
  t723 = extract<31:24>(v7458)
  t724 = extract<23:16>(v7458)
  t725 = extract<15:8>(v7458)
  t726 = ((v5634 == 0) ? 0x1 : 0x0)
  t727 = zext<?>(v7526)
  t728 = (v7526 & 0xac)
  t729 = zext<?>(v7539)
  t730 = extract<63:56>(v7556)
  t731 = extract<55:48>(v7556)
  t732 = extract<47:40>(v7556)
  t733 = extract<39:32>(v7556)
  t734 = extract<31:24>(v7556)
  t735 = extract<23:16>(v7556)
  t736 = extract<15:8>(v7556)
  t737 = extract<63:56>(v7676)
  t738 = extract<55:48>(v7676)
  t739 = extract<47:40>(v7676)
  t740 = extract<39:32>(v7676)
  t741 = extract<31:24>(v7676)
  t742 = extract<23:16>(v7676)
  t743 = extract<15:8>(v7676)
  t744 = extract<63:56>(v7748)
  t745 = extract<55:48>(v7748)
  t746 = extract<47:40>(v7748)
  t747 = extract<39:32>(v7748)
  t748 = extract<31:24>(v7748)
  t749 = extract<23:16>(v7748)
  t750 = extract<15:8>(v7748)
  t751 = (0xac & v7527)
  t752 = (v7836 | 0x1)
  t753 = extract<63:56>(v8177)
  t754 = extract<55:48>(v8177)
  t755 = extract<47:40>(v8177)
  t756 = extract<39:32>(v8177)
  t757 = extract<31:24>(v8177)
  t758 = extract<23:16>(v8177)
  t759 = extract<15:8>(v8177)
  t760 = extract<63:56>(v8270)
  t761 = extract<55:48>(v8270)
  t762 = extract<47:40>(v8270)
  t763 = extract<39:32>(v8270)
  t764 = extract<31:24>(v8270)
  t765 = extract<23:16>(v8270)
  t766 = extract<15:8>(v8270)
  t767 = extract<63:56>(v8330)
  t768 = extract<55:48>(v8330)
  t769 = extract<47:40>(v8330)
  t770 = extract<39:32>(v8330)
  t771 = extract<31:24>(v8330)
  t772 = extract<23:16>(v8330)
  t773 = extract<15:8>(v8330)
  t774 = extract<63:56>(v8549)
  t775 = extract<55:48>(v8549)
  t776 = extract<47:40>(v8549)
  t777 = extract<39:32>(v8549)
  t778 = extract<31:24>(v8549)
  t779 = extract<23:16>(v8549)
  t780 = extract<15:8>(v8549)
  t781 = extract<63:56>(v8553)
  t782 = extract<55:48>(v8553)
  t783 = extract<47:40>(v8553)
  t784 = extract<39:32>(v8553)
  t785 = extract<31:24>(v8553)
  t786 = extract<23:16>(v8553)
  t787 = extract<15:8>(v8553)
  t788 = extract<63:56>(v8569)
  t789 = extract<55:48>(v8569)
  t790 = extract<47:40>(v8569)
  t791 = extract<39:32>(v8569)
  t792 = extract<31:24>(v8569)
  t793 = extract<23:16>(v8569)
  t794 = extract<15:8>(v8569)
  t795 = extract<63:56>(v8527)
  t796 = extract<55:48>(v8527)
  t797 = extract<47:40>(v8527)
  t798 = extract<39:32>(v8527)
  t799 = extract<31:24>(v8527)
  t800 = extract<23:16>(v8527)
  t801 = extract<15:8>(v8527)
  t802 = extract<63:56>(v8561)
  t803 = extract<55:48>(v8561)
  t804 = extract<47:40>(v8561)
  t805 = extract<39:32>(v8561)
  t806 = extract<31:24>(v8561)
  t807 = extract<23:16>(v8561)
  t808 = extract<15:8>(v8561)
  t809 = extract<7:0>(v8806)
  t810 = (0x2 * extract<7:0>(v8806))
  t811 = (0x3 * extract<7:0>(v8806))
  t812 = (0x4 * extract<7:0>(v8806))
  t813 = (0x5 * extract<7:0>(v8806))
  t814 = (0x6 * extract<7:0>(v8806))
  t815 = (0x7 * extract<7:0>(v8806))
  t816 = (0x8 * extract<7:0>(v8806))
  t817 = (0x9 * extract<7:0>(v8806))
  t818 = (0xa * extract<7:0>(v8806))
  t819 = (0xb * extract<7:0>(v8806))
  t820 = (0xc * extract<7:0>(v8806))
  t821 = (0xd * extract<7:0>(v8806))
  t822 = (0xe * extract<7:0>(v8806))
  t823 = (0xf * extract<7:0>(v8806))
  t824 = (0x10 * extract<7:0>(v8806))
  t825 = (0x11 * extract<7:0>(v8806))
  t826 = (0x12 * extract<7:0>(v8806))
  t827 = (0x13 * extract<7:0>(v8806))
  t828 = (0x14 * extract<7:0>(v8806))
  t829 = (0x15 * extract<7:0>(v8806))
  t830 = (0x16 * extract<7:0>(v8806))
  t831 = (0x17 * extract<7:0>(v8806))
  t832 = (0x18 * extract<7:0>(v8806))
  t833 = (0x19 * extract<7:0>(v8806))
  t834 = (0x1a * extract<7:0>(v8806))
  t835 = (0x1b * extract<7:0>(v8806))
  t836 = (0x1c * extract<7:0>(v8806))
  t837 = (0x1d * extract<7:0>(v8806))
  t838 = (0x1e * extract<7:0>(v8806))
  t839 = (0x1f * extract<7:0>(v8806))
  t840 = (0x20 * extract<7:0>(v8806))
  t841 = (0x21 * extract<7:0>(v8806))
  t842 = (0x22 * extract<7:0>(v8806))
  t843 = (0x23 * extract<7:0>(v8806))
  t844 = (0x24 * extract<7:0>(v8806))
  t845 = (0x25 * extract<7:0>(v8806))
  t846 = (0x26 * extract<7:0>(v8806))
  t847 = (0x27 * extract<7:0>(v8806))
  t848 = (0x28 * extract<7:0>(v8806))
  t849 = (0x29 * extract<7:0>(v8806))
  t850 = (0x2a * extract<7:0>(v8806))
  t851 = (0x2b * extract<7:0>(v8806))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180f3035c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18046d48d: mov rbp, rsp
    rbp = v2770;

    // 0x18046d497: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x18046d4c9: mov r14, rdx
    r14 = v2836;

    // 0x18046d4d0: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x18046d501: mov rsi, rax
    rsi = v2855;

    // 0x18046d504: mov r8, rax
    r8 = v2855;

    // 0x18046d507: xor rsi, rdx
    rsi = v2872;

    // 0x18046d50e: mov rcx, rsi
    rcx = v2885;

    // 0x18046d515: mov rax, rsi
    rax = v2885;

    // 0x18046d523: mov r9, rdi
    r9 = v2914;

    // 0x18046d537: mov rsi, r8
    rsi = v2876;

    // 0x18046d53a: xor rsi, rdx
    rsi = v2931;

    // 0x18046d541: mov rcx, rsi
    rcx = v2942;

    // 0x18046d548: mov rdi, rsi
    rdi = v2942;

    // 0x18046d573: mov rdi, r8
    rdi = v2876;

    // 0x18046d576: mov r10, r8
    r10 = v2876;

    // 0x18046d579: xor rdi, rdx
    rdi = v2998;

    // 0x18046d580: mov rcx, rdi
    rcx = v3011;

    // 0x18046d587: mov r8, rdi
    r8 = v3011;

    // 0x18046d5ae: or rcx, rsi
    rcx = v2991;

    // 0x18046d5be: mov rdi, r10
    rdi = v3002;

    // 0x18046d5c8: xor rdi, rsi
    rdi = v3094;

    // 0x18046d5cf: mov rcx, rdi
    rcx = v3116;

    // 0x18046d5d6: mov r8, rdi
    r8 = v3116;

    // 0x18046d5e0: mov r11, qword ptr [r12 + 0xb8]
    r11 = v2054;

    // 0x18046d606: lea rcx, [r9 + r15]
    rcx = v3175;

    // 0x18046d618: imul rcx, rax
    rcx = v3177;

    // 0x18046d62a: mov rdx, r11
    rdx = v3145;

    // 0x18046d62d: and rdx, rax
    rdx = t1;

    // 0x18046d634: lea r8, [r11 + 0x23d0]
    r8 = t2;

    // 0x18046d63b: and r8, rax
    r8 = t3;

    // 0x18046d63e: mov rdi, r11
    rdi = v3145;

    // 0x18046d641: shr rdi, 0x26
    rdi = t4;

    // 0x18046d64c: adc edi, 0
    rdi = t5;

    // 0x18046d64f: shl rdi, 0x26
    rdi = t6;

    // 0x18046d653: or rdi, r8
    rdi = t7;

    // 0x18046d656: add rdi, r9
    rdi = v3291;

    // 0x18046d659: mov r13, r9
    r13 = v2918;

    // 0x18046d663: sub rdi, rcx
    rdi = t8;

    // 0x18046d666: add rcx, r10
    rcx = v3201;

    // 0x18046d669: imul rdi, r14
    rdi = v3319;

    // 0x18046d66d: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x18046d678: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18046d684: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x18046d690: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18046d699: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18046d6a8: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x18046d6b0: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x18046d6ce: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x18046d6dd: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x18046d6ec: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x18046d728: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x18046d74b: mov r9, r15
    r9 = v3523;

    // 0x18046d75b: mov r11, rax
    r11 = v3512;

    // 0x18046d75e: xor r11, r10
    r11 = v3552;

    // 0x18046d765: mov rcx, r11
    rcx = v3563;

    // 0x18046d76c: mov rsi, r11
    rsi = v3563;

    // 0x18046d794: mov r10, rax
    r10 = v3512;

    // 0x18046d797: xor r10, r9
    r10 = v3613;

    // 0x18046d79e: mov rcx, r10
    rcx = v3624;

    // 0x18046d7a5: mov r11, r10
    r11 = v3624;

    // 0x18046d7b6: add rdx, r13
    rdx = v3510;

    // 0x18046d7e9: mov r10, rax
    r10 = v3512;

    // 0x18046d7ec: xor r10, r9
    r10 = v3716;

    // 0x18046d7f3: mov rcx, r10
    rcx = v3738;

    // 0x18046d7fa: mov r11, r10
    r11 = v3738;

    // 0x18046d837: xor rax, r13
    rax = v3822;

    // 0x18046d83e: mov rcx, rax
    rcx = v3831;

    // 0x18046d845: mov r11, rax
    r11 = v3831;

    // 0x18046d87d: mov rcx, r14
    rcx = v3404;

    // 0x18046d895: imul r8, rdx
    r8 = v3594;

    // 0x18046d89c: mov r10, qword ptr [rbp - 0x78]
    r10 = v2836;

    // 0x18046d8a0: imul rsi, r10
    rsi = v3954;

    // 0x18046d8b2: mov r14, qword ptr [rbp - 0x88]
    r14 = v2792;

    // 0x18046d8f1: mov r8, r15
    r8 = v3523;

    // 0x18046d918: imul r9, rdx
    r9 = v4069;

    // 0x18046d94c: imul r8, rdx
    r8 = v4137;

    // 0x18046d953: imul rax, r10
    rax = v4110;

    // 0x18046d983: imul rsi, r10
    rsi = v4167;

    // 0x18046d98b: mov rax, qword ptr [rbp - 0x10]
    rax = v3145;

    // 0x18046d98f: add rax, 0x2348
    rax = t9;

    // 0x18046d99f: and rax, rcx
    rax = t10;

    // 0x18046d9a6: mov r11, rax
    r11 = v4258;

    // 0x18046d9b0: mov r15, qword ptr [rbp - 0x38]
    r15 = v3249;

    // 0x18046d9b4: adc r15d, 0
    r15 = t11;

    // 0x18046d9c2: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3002;

    // 0x18046d9c9: xor rsi, rdx
    rsi = v4297;

    // 0x18046d9d0: mov rcx, rsi
    rcx = v4308;

    // 0x18046d9d7: mov rax, rsi
    rax = v4308;

    // 0x18046d9ec: mov r10, rax
    r10 = v4348;

    // 0x18046da00: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3352;

    // 0x18046da07: mov rsi, r9
    rsi = v4370;

    // 0x18046da0a: xor rsi, rdx
    rsi = t12;

    // 0x18046da0d: imul rsi, rdx
    rsi = t13;

    // 0x18046da11: mov rcx, rsi
    rcx = v4381;

    // 0x18046da14: shr rcx, 0x3c
    rcx = t14;

    // 0x18046da18: mov rax, rsi
    rax = v4381;

    // 0x18046da1b: shr rax, 0x20
    rax = t15;

    // 0x18046da1f: shr rax, cl
    rax = t16;

    // 0x18046da2c: mov r8, r9
    r8 = v4370;

    // 0x18046da2f: mov rbx, r9
    rbx = v4370;

    // 0x18046da32: xor r8, rdi
    r8 = t17;

    // 0x18046da35: imul r8, rdi
    r8 = t18;

    // 0x18046da39: mov rcx, r8
    rcx = v4423;

    // 0x18046da3c: shr rcx, 0x3c
    rcx = t19;

    // 0x18046da40: mov r9, r8
    r9 = v4423;

    // 0x18046da43: shr r9, 0x20
    r9 = t20;

    // 0x18046da47: shr r9, cl
    r9 = t21;

    // 0x18046da4a: xor rax, rsi
    rax = t22;

    // 0x18046da4d: imul rax, rdx
    rax = t23;

    // 0x18046da51: xor r9, r8
    r9 = t24;

    // 0x18046da54: imul r9, rdi
    r9 = t25;

    // 0x18046da58: xor r9, rax
    r9 = t26;

    // 0x18046da65: xor rsi, r9
    rsi = t27;

    // 0x18046da72: mov rdi, rbx
    rdi = v4414;

    // 0x18046da75: mov r14, rbx
    r14 = v4414;

    // 0x18046da78: xor rdi, rdx
    rdi = t28;

    // 0x18046da7b: imul rdi, rdx
    rdi = t29;

    // 0x18046da7f: mov rcx, rdi
    rcx = v4503;

    // 0x18046da82: shr rcx, 0x3c
    rcx = t30;

    // 0x18046da86: mov r8, rdi
    r8 = v4503;

    // 0x18046da89: shr r8, 0x20
    r8 = t31;

    // 0x18046da8d: shr r8, cl
    r8 = t32;

    // 0x18046da90: xor r8, rdi
    r8 = t33;

    // 0x18046da93: imul r8, rdx
    r8 = t34;

    // 0x18046da97: xor r8, rax
    r8 = t35;

    // 0x18046daa4: xor rcx, r8
    rcx = t36;

    // 0x18046daa7: mov rdx, r15
    rdx = v4289;

    // 0x18046daaa: shl rdx, 0x26
    rdx = t37;

    // 0x18046daae: or rdx, r11
    rdx = t38;

    // 0x18046dac2: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3183;

    // 0x18046daca: mov r9, rdx
    r9 = v4598;

    // 0x18046dacf: or rcx, rsi
    rcx = t39;

    // 0x18046dad2: sete dl
    rdx = t40;

    // 0x18046dadf: mov rdi, r14
    rdi = v4494;

    // 0x18046dae2: xor rdi, rsi
    rdi = t41;

    // 0x18046dae5: imul rdi, rsi
    rdi = t42;

    // 0x18046dae9: mov rcx, rdi
    rcx = v4631;

    // 0x18046daec: shr rcx, 0x3c
    rcx = t43;

    // 0x18046daf0: mov r8, rdi
    r8 = v4631;

    // 0x18046daf3: shr r8, 0x20
    r8 = t44;

    // 0x18046daf7: shr r8, cl
    r8 = t45;

    // 0x18046dafa: xor r8, rdi
    r8 = t46;

    // 0x18046dafd: imul r8, rsi
    r8 = t47;

    // 0x18046db01: xor r8, rax
    r8 = t48;

    // 0x18046db13: sete sil
    rsi = t49;

    // 0x18046db17: mov r8, rsi
    r8 = v4695;

    // 0x18046db24: mov rdi, r14
    rdi = v4494;

    // 0x18046db27: xor rdi, rsi
    rdi = t50;

    // 0x18046db2a: imul rdi, rsi
    rdi = t51;

    // 0x18046db2e: mov rcx, rdi
    rcx = v4710;

    // 0x18046db31: shr rcx, 0x3c
    rcx = t52;

    // 0x18046db35: mov r10, rdi
    r10 = v4710;

    // 0x18046db38: shr r10, 0x20
    r10 = t53;

    // 0x18046db3c: shr r10, cl
    r10 = t54;

    // 0x18046db3f: and r8d, edx
    r8 = t55;

    // 0x18046db42: mov r11, r8
    r11 = v4740;

    // 0x18046db49: xor r10, rdi
    r10 = t56;

    // 0x18046db4c: imul r10, rsi
    r10 = t57;

    // 0x18046db50: xor r10, rax
    r10 = t58;

    // 0x18046db5a: mov rax, r10
    rax = v4771;

    // 0x18046db5d: sub rax, r9
    rax = v4789;

    // 0x18046db60: mov r13, r9
    r13 = v4602;

    // 0x18046db6d: add r8, rax
    r8 = t59;

    // 0x18046db85: imul r12, qword ptr [rbp - 0xc8]
    r12 = t60;

    // 0x18046db8d: mov r15, r12
    r15 = v4826;

    // 0x18046db90: shr r15, 0x20
    r15 = t61;

    // 0x18046db99: mov ecx, r15d
    rcx = t62;

    // 0x18046db9c: and ecx, eax
    rcx = t63;

    // 0x18046db9e: lea edx, [r15 + 0xffff9]
    rdx = t64;

    // 0x18046dba5: and edx, eax
    rdx = t65;

    // 0x18046dba7: imul r8, r11
    r8 = t66;

    // 0x18046dbab: mov rax, r12
    rax = v4826;

    // 0x18046dbae: shr rax, 0x34
    rax = t67;

    // 0x18046dbb4: adc ax, 0
    rax = t68;

    // 0x18046dbb8: dec eax
    rax = t69;

    // 0x18046dbba: shr eax, 0xb
    rax = t70;

    // 0x18046dbbd: and eax, 1
    rax = t71;

    // 0x18046dbc0: mov rdx, r12
    rdx = v4826;

    // 0x18046dbc3: shr rdx, 0x3f
    rdx = t72;

    // 0x18046dbc7: mov esi, edx
    rsi = t73;

    // 0x18046dbc9: xor sil, al
    rsi = t74;

    // 0x18046dbcc: and sil, dl
    rsi = t75;

    // 0x18046dbd9: mov r9, r15
    r9 = v4832;

    // 0x18046dbdc: xor r9, rdi
    r9 = t76;

    // 0x18046dbdf: imul r9, rdi
    r9 = t77;

    // 0x18046dbe3: mov rcx, r9
    rcx = v4953;

    // 0x18046dbe6: shr rcx, 0x3c
    rcx = t78;

    // 0x18046dbea: mov r10, r9
    r10 = v4953;

    // 0x18046dbed: shr r10, 0x20
    r10 = t79;

    // 0x18046dbf1: shr r10, cl
    r10 = t80;

    // 0x18046dbf4: xor sil, al
    rsi = t81;

    // 0x18046dbf7: xor r10, r9
    r10 = t82;

    // 0x18046dbfa: imul r10, rdi
    r10 = t83;

    // 0x18046dc08: mov r9, r15
    r9 = v4832;

    // 0x18046dc0b: xor r9, rdi
    r9 = t84;

    // 0x18046dc0e: imul r9, rdi
    r9 = t85;

    // 0x18046dc12: mov rcx, r9
    rcx = v5011;

    // 0x18046dc15: shr rcx, 0x3c
    rcx = t86;

    // 0x18046dc19: mov rax, r9
    rax = v5011;

    // 0x18046dc1c: shr rax, 0x20
    rax = t87;

    // 0x18046dc20: shr rax, cl
    rax = t88;

    // 0x18046dc23: xor rax, r9
    rax = t89;

    // 0x18046dc26: imul rax, rdi
    rax = t90;

    // 0x18046dc2a: xor r10, rax
    r10 = t91;

    // 0x18046dc37: xor rdi, r10
    rdi = t92;

    // 0x18046dc44: mov r11, r15
    r11 = v4832;

    // 0x18046dc47: xor r11, r9
    r11 = t93;

    // 0x18046dc4a: imul r11, r9
    r11 = t94;

    // 0x18046dc4e: mov rcx, r11
    rcx = v5078;

    // 0x18046dc51: shr rcx, 0x3c
    rcx = t95;

    // 0x18046dc55: mov r10, r11
    r10 = v5078;

    // 0x18046dc58: shr r10, 0x20
    r10 = t96;

    // 0x18046dc5c: shr r10, cl
    r10 = t97;

    // 0x18046dc5f: xor r10, r11
    r10 = t98;

    // 0x18046dc62: imul r10, r9
    r10 = t99;

    // 0x18046dc66: xor r10, rax
    r10 = t100;

    // 0x18046dc73: mov r14, r15
    r14 = v4832;

    // 0x18046dc76: xor r14, r9
    r14 = t101;

    // 0x18046dc79: imul r14, r9
    r14 = t102;

    // 0x18046dc7d: mov rcx, r14
    rcx = v5136;

    // 0x18046dc80: shr rcx, 0x3c
    rcx = t103;

    // 0x18046dc84: mov r11, r14
    r11 = v5136;

    // 0x18046dc87: shr r11, 0x20
    r11 = t104;

    // 0x18046dc8b: shr r11, cl
    r11 = t105;

    // 0x18046dc98: xor rcx, r10
    rcx = t106;

    // 0x18046dc9b: or rcx, rdi
    rcx = t107;

    // 0x18046dc9e: xor r11, r14
    r11 = t108;

    // 0x18046dca1: imul r11, r9
    r11 = t109;

    // 0x18046dca5: xor r11, rax
    r11 = t110;

    // 0x18046dcb2: xor rax, r11
    rax = t111;

    // 0x18046dcb5: or rax, rcx
    rax = t112;

    // 0x18046dcb8: not sil
    rsi = t113;

    // 0x18046dcbb: setne al
    rax = t114;

    // 0x18046dcbe: and al, sil
    rax = t115;

    // 0x18046dcc1: mov ecx, edx
    rcx = t116;

    // 0x18046dcc3: xor cl, al
    rcx = t117;

    // 0x18046dcc5: and cl, dl
    rcx = t118;

    // 0x18046dcce: lea rsi, [r8 + r13]
    rsi = v4863;

    // 0x18046dcd2: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4348;

    // 0x18046dcd9: sub rdx, rsi
    rdx = t119;

    // 0x18046dcea: add rdi, rdx
    rdi = t120;

    // 0x18046dced: xor cl, al
    rcx = t121;

    // 0x18046dcef: movzx eax, cl
    rax = t122;

    // 0x18046dcf2: and eax, ebx
    rax = t123;

    // 0x18046dcf8: imul rdi, rax
    rdi = t124;

    // 0x18046dd06: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3145;

    // 0x18046dd0a: mov r9, rbx
    r9 = v5323;

    // 0x18046dd0d: xor r9, rdx
    r9 = t125;

    // 0x18046dd10: imul r9, rdx
    r9 = t126;

    // 0x18046dd14: mov rcx, r9
    rcx = v5334;

    // 0x18046dd17: shr rcx, 0x3c
    rcx = t127;

    // 0x18046dd1b: mov rax, r9
    rax = v5334;

    // 0x18046dd1e: shr rax, 0x20
    rax = t128;

    // 0x18046dd22: shr rax, cl
    rax = t129;

    // 0x18046dd25: lea rcx, [rsi + rdi]
    rcx = t130;

    // 0x18046dd33: sub rsi, rcx
    rsi = t131;

    // 0x18046dd36: xor rax, r9
    rax = t132;

    // 0x18046dd39: imul rax, rdx
    rax = t133;

    // 0x18046dd47: mov r11, rbx
    r11 = v5323;

    // 0x18046dd4a: xor r11, r9
    r11 = t134;

    // 0x18046dd4d: imul r11, r9
    r11 = t135;

    // 0x18046dd51: mov rcx, r11
    rcx = v5397;

    // 0x18046dd54: shr rcx, 0x3c
    rcx = t136;

    // 0x18046dd58: mov rdx, r11
    rdx = v5397;

    // 0x18046dd5b: shr rdx, 0x20
    rdx = t137;

    // 0x18046dd5f: shr rdx, cl
    rdx = t138;

    // 0x18046dd62: xor rdx, r11
    rdx = t139;

    // 0x18046dd65: imul rdx, r9
    rdx = t140;

    // 0x18046dd69: xor rax, rdx
    rax = t141;

    // 0x18046dd76: mov r11, rbx
    r11 = v5323;

    // 0x18046dd79: xor r11, r9
    r11 = t142;

    // 0x18046dd7c: imul r11, r9
    r11 = t143;

    // 0x18046dd80: mov rcx, r11
    rcx = v5455;

    // 0x18046dd83: shr rcx, 0x3c
    rcx = t144;

    // 0x18046dd87: mov r14, r11
    r14 = v5455;

    // 0x18046dd8a: shr r14, 0x20
    r14 = t145;

    // 0x18046dd8e: shr r14, cl
    r14 = t146;

    // 0x18046dd9b: xor rcx, rax
    rcx = t147;

    // 0x18046dd9e: xor r14, r11
    r14 = t148;

    // 0x18046dda1: imul r14, r9
    r14 = t149;

    // 0x18046dda5: xor r14, rdx
    r14 = t150;

    // 0x18046ddb2: xor rax, r14
    rax = t151;

    // 0x18046ddb5: or rax, rcx
    rax = t152;

    // 0x18046ddc2: mov r11, rbx
    r11 = v5323;

    // 0x18046ddc5: xor r11, r9
    r11 = t153;

    // 0x18046ddc8: imul r11, r9
    r11 = t154;

    // 0x18046ddcc: mov rcx, r11
    rcx = v5538;

    // 0x18046ddcf: shr rcx, 0x3c
    rcx = t155;

    // 0x18046ddd3: mov r14, r11
    r14 = v5538;

    // 0x18046ddd6: shr r14, 0x20
    r14 = t156;

    // 0x18046ddda: shr r14, cl
    r14 = t157;

    // 0x18046dddd: xor r14, r11
    r14 = t158;

    // 0x18046dde0: imul r14, r9
    r14 = t159;

    // 0x18046dde4: xor r14, rdx
    r14 = t160;

    // 0x18046ddf1: xor rcx, r14
    rcx = t161;

    // 0x18046ddf4: mov r10, qword ptr [rbp - 0x78]
    r10 = v2836;

    // 0x18046de0a: imul rsi, r9
    rsi = v5367;

    // 0x18046de11: or rcx, rax
    rcx = t162;

    // 0x18046de2e: mov rax, qword ptr [rbp - 0x58]
    rax = v3964;

    // 0x18046de36: mov rax, qword ptr [rbp - 0xd8]
    rax = v4212;

    // 0x18046de3d: mov r9, qword ptr [rbp - 0x48]
    r9 = v4175;

    // 0x18046de45: sete r11b
    r11 = t163;

    // 0x18046de57: xor rbx, rax
    rbx = t164;

    // 0x18046de5a: imul rbx, rax
    rbx = t165;

    // 0x18046de5e: mov rcx, rbx
    rcx = v5695;

    // 0x18046de61: shr rcx, 0x3c
    rcx = t166;

    // 0x18046de65: mov r9, rbx
    r9 = v5695;

    // 0x18046de68: shr r9, 0x20
    r9 = t167;

    // 0x18046de6c: shr r9, cl
    r9 = t168;

    // 0x18046de6f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4568;

    // 0x18046de73: mov r14, qword ptr [rbp - 0x50]
    r14 = v4231;

    // 0x18046de82: xor r9, rbx
    r9 = t169;

    // 0x18046de85: imul r9, rax
    r9 = t170;

    // 0x18046de89: xor r9, rdx
    r9 = t171;

    // 0x18046de90: mov rdx, r9
    rdx = v5752;

    // 0x18046de93: mov r13, qword ptr [rbp - 0x40]
    r13 = v5254;

    // 0x18046de97: sub rdx, r13
    rdx = t172;

    // 0x18046de9a: sub rdx, rdi
    rdx = t173;

    // 0x18046de9d: sub rdx, rsi
    rdx = t174;

    // 0x18046deaa: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3512;

    // 0x18046deae: xor rbx, r9
    rbx = v5798;

    // 0x18046deb5: mov rcx, rbx
    rcx = v5809;

    // 0x18046debc: mov r14, rbx
    r14 = v5809;

    // 0x18046ded0: add rax, rdx
    rax = t175;

    // 0x18046dede: sub r14, r13
    r14 = t176;

    // 0x18046dee1: mov r9, r10
    r9 = v5594;

    // 0x18046dee4: and r11d, r9d
    r11 = t177;

    // 0x18046deeb: imul rax, r11
    rax = t178;

    // 0x18046deef: sub r14, rdi
    r14 = t179;

    // 0x18046def2: sub r14, rsi
    r14 = t180;

    // 0x18046def5: sub r14, rax
    r14 = t181;

    // 0x18046df02: add rcx, r14
    rcx = t182;

    // 0x18046df05: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3339;

    // 0x18046df0c: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4799;

    // 0x18046df13: add rdx, r10
    rdx = v5933;

    // 0x18046df1a: add r8, rdx
    r8 = t183;

    // 0x18046df1d: add r8, rdi
    r8 = t184;

    // 0x18046df20: add r8, rsi
    r8 = t185;

    // 0x18046df23: add r8, rax
    r8 = t186;

    // 0x18046df30: add rax, r8
    rax = t187;

    // 0x18046df33: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3943;

    // 0x18046df3e: imul rcx, rdx
    rcx = v5925;

    // 0x18046df42: add rax, rcx
    rax = t188;

    // 0x18046df49: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3419;

    // 0x18046df50: mov rax, rcx
    rax = v6041;

    // 0x18046df53: or rax, r12
    rax = t189;

    // 0x18046df56: lea r9, [rcx + r12]
    r9 = t190;

    // 0x18046df5a: mov rdx, rcx
    rdx = v6041;

    // 0x18046df5d: mov rdi, r9
    rdi = v6052;

    // 0x18046df60: sub r9, rax
    r9 = t191;

    // 0x18046df63: lea esi, [r12 + 1]
    rsi = t192;

    // 0x18046df68: mov rcx, r9
    rcx = v6058;

    // 0x18046df6b: add rcx, rsi
    rcx = t193;

    // 0x18046df6e: mov eax, esi
    rax = t192;

    // 0x18046df70: and eax, r9d
    rax = t194;

    // 0x18046df73: mov r8, rcx
    r8 = v6071;

    // 0x18046df76: sub rcx, rax
    rcx = t195;

    // 0x18046df83: mov r10, rdx
    r10 = v6054;

    // 0x18046df89: and rdi, r11
    rdi = t196;

    // 0x18046df8c: and r9, r11
    r9 = t197;

    // 0x18046df8f: and r8, r11
    r8 = t198;

    // 0x18046df92: mov rax, rdx
    rax = v6054;

    // 0x18046df99: mov rbx, r12
    rbx = v4826;

    // 0x18046df9c: shr rbx, 0x28
    rbx = t199;

    // 0x18046dfa3: or r13d, ebx
    r13 = t200;

    // 0x18046dfab: seta dl
    rdx = t201;

    // 0x18046dfb4: seta r10b
    r10 = t202;

    // 0x18046dfb8: and rcx, r11
    rcx = t203;

    // 0x18046dfbe: adc r10d, r13d
    r10 = t204;

    // 0x18046dfc1: add eax, ebx
    rax = t205;

    // 0x18046dfc6: adc eax, edx
    rax = t206;

    // 0x18046dfc8: sub eax, r10d
    rax = t207;

    // 0x18046dfcb: shl rax, 0x28
    rax = t208;

    // 0x18046dfcf: or rax, rcx
    rax = t209;

    // 0x18046dfd2: inc r15
    r15 = t210;

    // 0x18046dfd5: mov rcx, r15
    rcx = v6266;

    // 0x18046dfd8: shl rcx, 0x20
    rcx = t211;

    // 0x18046dfe6: and rdx, rcx
    rdx = t212;

    // 0x18046dfe9: mov esi, r12d
    rsi = t213;

    // 0x18046dfec: or rcx, rsi
    rcx = t214;

    // 0x18046dfef: shr r15d, 8
    r15 = t215;

    // 0x18046dff3: and rcx, r11
    rcx = t216;

    // 0x18046dff9: adc r15d, 0
    r15 = t217;

    // 0x18046dffd: shl r15, 0x28
    r15 = t218;

    // 0x18046e001: or r15, rcx
    r15 = t219;

    // 0x18046e004: sub r15, rax
    r15 = t220;

    // 0x18046e007: imul r15, qword ptr [rbp - 0x70]
    r15 = v6347;

    // 0x18046e00c: add r15, rax
    r15 = t221;

    // 0x18046e00f: mov rax, qword ptr [rbp - 0x60]
    rax = v3378;

    // 0x18046e013: sub rax, r15
    rax = t222;

    // 0x18046e016: mov r11, qword ptr [rbp - 0x10]
    r11 = v5877;

    // 0x18046e01a: mov r10, r11
    r10 = v6377;

    // 0x18046e01d: mov r13, qword ptr [rbp - 0x68]
    r13 = v5605;

    // 0x18046e021: or r10, r13
    r10 = t223;

    // 0x18046e028: or r10, qword ptr [rbp - 0x18]
    r10 = t224;

    // 0x18046e02c: or r10, qword ptr [rbp - 0x20]
    r10 = t225;

    // 0x18046e030: imul rax, r10
    rax = t226;

    // 0x18046e034: add rax, r15
    rax = t227;

    // 0x18046e037: mov r15, rax
    r15 = v6419;

    // 0x18046e044: mov r9, qword ptr [rbp - 0x80]
    r9 = v3512;

    // 0x18046e048: mov rdi, r9
    rdi = v6431;

    // 0x18046e04b: xor rdi, rax
    rdi = v6429;

    // 0x18046e052: mov rcx, rdi
    rcx = v6442;

    // 0x18046e059: mov r8, rdi
    r8 = v6442;

    // 0x18046e06d: xor r9, rsi
    r9 = v6471;

    // 0x18046e074: mov rcx, r9
    rcx = v6480;

    // 0x18046e07b: mov rbx, r9
    rbx = v6480;

    // 0x18046e0b0: mov rsi, rax
    rsi = v6549;

    // 0x18046e0b3: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3432;

    // 0x18046e0ba: and rsi, r14
    rsi = t228;

    // 0x18046e0bd: add rsi, rsi
    rsi = t229;

    // 0x18046e0c0: lea rcx, [rax + r14]
    rcx = t230;

    // 0x18046e0c4: mov rdi, rcx
    rdi = v6576;

    // 0x18046e0c7: sub rcx, rsi
    rcx = t231;

    // 0x18046e0ca: mov rsi, r14
    rsi = v6559;

    // 0x18046e0cd: mov rbx, r14
    rbx = v6559;

    // 0x18046e0d0: shr rsi, 0x25
    rsi = t232;

    // 0x18046e0d4: mov rdx, rax
    rdx = v6549;

    // 0x18046e0db: mov r8, rax
    r8 = v6549;

    // 0x18046e0e2: and esi, r8d
    rsi = t233;

    // 0x18046e0e5: mov r9, rax
    r9 = v6549;

    // 0x18046e0f5: and rdi, rax
    rdi = t234;

    // 0x18046e0f8: shr rbx, 0x26
    rbx = t235;

    // 0x18046e0fc: mov r8, rdx
    r8 = v6599;

    // 0x18046e106: adc r8d, ebx
    r8 = t236;

    // 0x18046e109: and rcx, rax
    rcx = t237;

    // 0x18046e10f: sbb r8d, esi
    r8 = t238;

    // 0x18046e112: shl r8, 0x26
    r8 = t239;

    // 0x18046e116: or r8, rcx
    r8 = t240;

    // 0x18046e119: mov rdi, r8
    rdi = v6711;

    // 0x18046e11c: sub rdi, r15
    rdi = t241;

    // 0x18046e11f: mov r14, qword ptr [rbp - 0x30]
    r14 = v6000;

    // 0x18046e123: imul rdi, r14
    rdi = v6720;

    // 0x18046e127: add rdi, r15
    rdi = t242;

    // 0x18046e12a: mov rsi, r13
    rsi = v6381;

    // 0x18046e12d: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3391;

    // 0x18046e134: imul rsi, rdx
    rsi = v6744;

    // 0x18046e146: imul rcx, rsi
    rcx = t243;

    // 0x18046e154: imul rsi, rax
    rsi = t244;

    // 0x18046e162: imul rbx, rdx
    rbx = t245;

    // 0x18046e166: imul rdx, r15
    rdx = t246;

    // 0x18046e16a: add rdx, qword ptr [rbp - 0xa8]
    rdx = t247;

    // 0x18046e171: add rbx, rsi
    rbx = t248;

    // 0x18046e174: add rdx, rsi
    rdx = t249;

    // 0x18046e177: add rcx, r12
    rcx = t250;

    // 0x18046e17a: imul rbx, r11
    rbx = t251;

    // 0x18046e17e: add rcx, rbx
    rcx = t252;

    // 0x18046e181: sub rdx, rbx
    rdx = t253;

    // 0x18046e184: imul rdx, r14
    rdx = v6818;

    // 0x18046e188: add rdx, rcx
    rdx = t254;

    // 0x18046e195: imul rcx, qword ptr [rbp - 0xf8]
    rcx = t255;

    // 0x18046e19d: mov rsi, rcx
    rsi = v6840;

    // 0x18046e1aa: and rsi, rax
    rsi = t256;

    // 0x18046e1ad: mov rbx, r12
    rbx = v4826;

    // 0x18046e1b0: shr rbx, 0x11
    rbx = t257;

    // 0x18046e1be: and r15, rbx
    r15 = t258;

    // 0x18046e1cb: and r13, rbx
    r13 = t259;

    // 0x18046e1ce: and rbx, 0xffffffffffff8000
    rbx = t260;

    // 0x18046e1d5: lea r9, [rbx + rcx]
    r9 = t261;

    // 0x18046e1d9: add r9, 0x10
    r9 = t262;

    // 0x18046e1dd: add rbx, rcx
    rbx = t261;

    // 0x18046e1e0: and rbx, rax
    rbx = t263;

    // 0x18046e1e3: and r9, rax
    r9 = t264;

    // 0x18046e1e6: mov r11, rcx
    r11 = v6840;

    // 0x18046e1e9: shr r11, 0x28
    r11 = t265;

    // 0x18046e1f2: seta al
    rax = t266;

    // 0x18046e1f5: shr r12, 0x39
    r12 = t267;

    // 0x18046e1fc: adc r12d, r11d
    r12 = t268;

    // 0x18046e1ff: mov r13, qword ptr [rbp - 0x108]
    r13 = v2673;

    // 0x18046e206: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6022;

    // 0x18046e215: adc r12d, eax
    r12 = t269;

    // 0x18046e21f: shl r12, 0x28
    r12 = t270;

    // 0x18046e223: add r9, qword ptr [rbp - 0xd0]
    r9 = v6914;

    // 0x18046e22a: add r9, r12
    r9 = t271;

    // 0x18046e22d: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3183;

    // 0x18046e231: imul r9, rdi
    r9 = v7040;

    // 0x18046e235: mov rax, qword ptr [rbp - 0x128]
    rax = v3664;

    // 0x18046e23c: sub rax, r9
    rax = t272;

    // 0x18046e23f: or r10, r14
    r10 = t273;

    // 0x18046e242: imul r10, rax
    r10 = t274;

    // 0x18046e246: add r9, qword ptr [rbp - 0x90]
    r9 = v7050;

    // 0x18046e24d: add r10, r9
    r10 = t275;

    // 0x18046e261: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2792;

    // 0x18046e26b: mov r9, qword ptr [rbp - 0x80]
    r9 = v3512;

    // 0x18046e26f: sub rax, r9
    rax = v7106;

    // 0x18046e27f: imul rsi, rdi
    rsi = v7125;

    // 0x18046e283: add rsi, r9
    rsi = v7133;

    // 0x18046e286: mov r10, qword ptr [rbp - 0x138]
    r10 = v3406;

    // 0x18046e28d: sub r10, rsi
    r10 = t276;

    // 0x18046e290: mov rax, qword ptr [rbp - 0x20]
    rax = v5299;

    // 0x18046e294: or rax, qword ptr [rbp - 0x18]
    rax = t277;

    // 0x18046e298: imul rax, r10
    rax = t278;

    // 0x18046e2a6: mov rbx, qword ptr [rbp - 0x118]
    rbx = v3404;

    // 0x18046e2b4: sub rdi, rax
    rdi = t279;

    // 0x18046e2c1: add r9, rdi
    r9 = t280;

    // 0x18046e2d2: mov r15, qword ptr [rbp - 0x68]
    r15 = v5605;

    // 0x18046e2d6: imul r9, r15
    r9 = v7194;

    // 0x18046e2dd: sub rdi, rax
    rdi = t281;

    // 0x18046e2e0: add rax, r9
    rax = t282;

    // 0x18046e2e3: sub rdi, r9
    rdi = t283;

    // 0x18046e2f0: add r9, rdi
    r9 = t284;

    // 0x18046e2f3: add rsi, rax
    rsi = t285;

    // 0x18046e2f6: mov rdi, r10
    rdi = v7147;

    // 0x18046e2f9: sub rdi, rax
    rdi = t286;

    // 0x18046e2fc: mov r12, qword ptr [rbp - 0x10]
    r12 = v5877;

    // 0x18046e300: imul r9, r12
    r9 = t287;

    // 0x18046e304: add rsi, r9
    rsi = t288;

    // 0x18046e307: sub rdi, r9
    rdi = t289;

    // 0x18046e30a: imul rdi, r14
    rdi = v7288;

    // 0x18046e30e: add rdi, rsi
    rdi = t290;

    // 0x18046e322: mov r9, rdx
    r9 = v7104;

    // 0x18046e335: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3432;

    // 0x18046e33c: xor rsi, r11
    rsi = t291;

    // 0x18046e349: imul rax, rsi
    rax = t292;

    // 0x18046e357: imul rdi, rsi
    rdi = t293;

    // 0x18046e35b: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3419;

    // 0x18046e362: sub rax, rdx
    rax = t294;

    // 0x18046e365: imul rax, r15
    rax = v7363;

    // 0x18046e369: sub rdi, rdx
    rdi = t295;

    // 0x18046e36c: sub rdi, rax
    rdi = t296;

    // 0x18046e36f: imul rdi, r12
    rdi = t297;

    // 0x18046e373: add rdi, rax
    rdi = t298;

    // 0x18046e376: add rdx, rdi
    rdx = t299;

    // 0x18046e379: neg rdi
    rdi = t300;

    // 0x18046e37c: imul rdi, r14
    rdi = v7411;

    // 0x18046e380: add rdi, rdx
    rdi = t301;

    // 0x18046e38a: mov rdx, r11
    rdx = v7340;

    // 0x18046e38d: sub r8, r11
    r8 = t302;

    // 0x18046e390: imul r8, r14
    r8 = v7444;

    // 0x18046e394: mov r11, r14
    r11 = v6728;

    // 0x18046e397: add r8, rdx
    r8 = t303;

    // 0x18046e3a1: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3445;

    // 0x18046e3a8: sub rsi, qword ptr [rbp - 0x120]
    rsi = t304;

    // 0x18046e3b9: add rax, rsi
    rax = t305;

    // 0x18046e3bf: mov r14, r9
    r14 = v7321;

    // 0x18046e3c9: mov dl, byte ptr [rbp - 0x48]
    rdx = t306;

    // 0x18046e3cc: or dl, bl
    rdx = t306;

    // 0x18046e3d1: movzx esi, dl
    rsi = t307;

    // 0x18046e3d4: mov ebx, esi
    rbx = t307;

    // 0x18046e3d6: and bl, dil
    rbx = t308;

    // 0x18046e3d9: movzx r8d, bl
    r8 = t309;

    // 0x18046e3dd: or r8, r11
    r8 = t310;

    // 0x18046e3e0: imul r8, rax
    r8 = t311;

    // 0x18046e3e4: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v4212;

    // 0x18046e3eb: add r8, rbx
    r8 = v7550;

    // 0x18046e3ff: imul rax, qword ptr [rbp - 0x38]
    rax = t312;

    // 0x18046e415: add r8, qword ptr [rbp - 0x110]
    r8 = v4258;

    // 0x18046e426: imul r9, r8
    r9 = t313;

    // 0x18046e42a: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2918;

    // 0x18046e431: add rax, r8
    rax = v7577;

    // 0x18046e434: imul rax, r15
    rax = v7606;

    // 0x18046e438: mov r10, qword ptr [rbp - 0x90]
    r10 = v3002;

    // 0x18046e43f: add r10, rax
    r10 = v7614;

    // 0x18046e442: sub r8, rax
    r8 = t314;

    // 0x18046e445: add r9, r8
    r9 = t315;

    // 0x18046e448: imul r9, r12
    r9 = t316;

    // 0x18046e44c: add r10, r9
    r10 = t317;

    // 0x18046e44f: sub r8, r9
    r8 = t318;

    // 0x18046e452: add r8, qword ptr [rbp - 0x40]
    r8 = t319;

    // 0x18046e456: imul r8, r11
    r8 = v7664;

    // 0x18046e45a: add r8, r10
    r8 = t320;

    // 0x18046e46e: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3458;

    // 0x18046e475: mov rdx, r8
    rdx = v7697;

    // 0x18046e478: imul rdx, rax
    rdx = t321;

    // 0x18046e47c: add rdx, rbx
    rdx = v7701;

    // 0x18046e47f: imul rdx, qword ptr [rbp - 0x60]
    rdx = t322;

    // 0x18046e487: imul rax, r8
    rax = t323;

    // 0x18046e48b: add rcx, rdx
    rcx = t324;

    // 0x18046e48e: sub rax, rdx
    rax = t325;

    // 0x18046e491: imul rax, r11
    rax = v7736;

    // 0x18046e495: add rax, rcx
    rax = t326;

    // 0x18046e49f: mov r8, qword ptr [rbp - 0x150]
    r8 = v3484;

    // 0x18046e4b7: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3471;

    // 0x18046e4d1: mov r8, rdx
    r8 = v7799;

    // 0x18046e4f0: and edx, esi
    rdx = t327;

    // 0x18046e4f2: or edx, ecx
    rdx = t328;

    // 0x18046e4fc: add rax, qword ptr [rbp - 0xf0]
    rax = v4010;

    // 0x18046e518: or rsi, r11
    rsi = t329;

    // 0x18046e525: imul rax, rsi
    rax = t330;

    // 0x18046e533: add rcx, rax
    rcx = t331;

    // 0x18046e552: mov rbx, qword ptr [rbp - 0x168]
    rbx = v3365;

    // 0x18046e559: mov rax, rbx
    rax = v7945;

    // 0x18046e55f: mov rsi, rax
    rsi = v7949;

    // 0x18046e572: mov r15, qword ptr [rbp - 0x18]
    r15 = v4740;

    // 0x18046e576: imul rdx, r15
    rdx = t332;

    // 0x18046e57a: mov r8, qword ptr [rbp - 0x100]
    r8 = v3339;

    // 0x18046e58e: mov r14, qword ptr [rbp - 0x130]
    r14 = v4771;

    // 0x18046e595: sub rdi, r14
    rdi = t333;

    // 0x18046e598: add r14, r8
    r14 = t334;

    // 0x18046e59e: mov r9, qword ptr [rbp - 0xe0]
    r9 = v4348;

    // 0x18046e5a8: sub r9, rdx
    r9 = t335;

    // 0x18046e5ab: mov r10, r9
    r10 = v8031;

    // 0x18046e5b8: add r9, r10
    r9 = t336;

    // 0x18046e5bb: mov r12, qword ptr [rbp - 0x20]
    r12 = v5299;

    // 0x18046e5bf: imul r9, r12
    r9 = t337;

    // 0x18046e5c3: lea r10, [rdx + r9]
    r10 = t338;

    // 0x18046e5c7: sub rsi, r10
    rsi = t339;

    // 0x18046e5d4: add r11, rsi
    r11 = t340;

    // 0x18046e5d7: mov rsi, rbx
    rsi = v7945;

    // 0x18046e5dd: add r8, qword ptr [rbp - 0x58]
    r8 = t341;

    // 0x18046e5e1: sub r8, rdx
    r8 = t342;

    // 0x18046e5e4: sub r8, r9
    r8 = t343;

    // 0x18046e5e7: mov rbx, qword ptr [rbp - 0x68]
    rbx = v5605;

    // 0x18046e5eb: imul r11, rbx
    r11 = v8069;

    // 0x18046e5ef: sub r8, r11
    r8 = t344;

    // 0x18046e5fc: add rdx, r8
    rdx = t345;

    // 0x18046e602: mov r9, rsi
    r9 = v8077;

    // 0x18046e605: add rcx, r10
    rcx = t346;

    // 0x18046e608: add rcx, r11
    rcx = t347;

    // 0x18046e615: add rsi, rcx
    rsi = t348;

    // 0x18046e618: mov r10, qword ptr [rbp - 0x10]
    r10 = v5877;

    // 0x18046e61c: imul rdx, r10
    rdx = t349;

    // 0x18046e620: add rsi, rdx
    rsi = t350;

    // 0x18046e62a: sub rax, qword ptr [rbp - 0xb0]
    rax = v7985;

    // 0x18046e63e: imul rcx, r15
    rcx = t351;

    // 0x18046e642: sub rax, rcx
    rax = t352;

    // 0x18046e64f: add rdx, rax
    rdx = t353;

    // 0x18046e652: mov rax, qword ptr [rbp - 0x50]
    rax = v5937;

    // 0x18046e659: add rax, rcx
    rax = t354;

    // 0x18046e65c: mov rcx, rax
    rcx = v8246;

    // 0x18046e669: add rax, rcx
    rax = t355;

    // 0x18046e66c: imul rdx, rbx
    rdx = v8228;

    // 0x18046e670: add rax, rdx
    rax = t356;

    // 0x18046e684: imul rax, rbx
    rax = v8289;

    // 0x18046e6a6: add rax, r14
    rax = t357;

    // 0x18046e6a9: imul rdi, rbx
    rdi = v7997;

    // 0x18046e6ad: add rax, rdi
    rax = t358;

    // 0x18046e6c1: imul rax, r15
    rax = t359;

    // 0x18046e6cf: imul rdx, r15
    rdx = t360;

    // 0x18046e6dd: add rcx, rdx
    rcx = t361;

    // 0x18046e6e0: imul rcx, r12
    rcx = t362;

    // 0x18046e6e4: sub rdx, rcx
    rdx = t363;

    // 0x18046e6f1: add rsi, rdx
    rsi = t364;

    // 0x18046e6f4: imul rsi, rbx
    rsi = v8385;

    // 0x18046e6f8: sub rdx, rsi
    rdx = t365;

    // 0x18046e705: add rdi, rdx
    rdi = t366;

    // 0x18046e708: imul rdi, r10
    rdi = t367;

    // 0x18046e70c: sub rdx, rdi
    rdx = t368;

    // 0x18046e719: add r8, rdx
    r8 = t369;

    // 0x18046e71c: imul r8, qword ptr [rbp - 0x30]
    r8 = v8429;

    // 0x18046e721: add rax, r9
    rax = t370;

    // 0x18046e724: add rax, rcx
    rax = t371;

    // 0x18046e727: add rax, rsi
    rax = t372;

    // 0x18046e72a: add rax, rdi
    rax = t373;

    // 0x18046e72d: add rax, r8
    rax = t374;

    // 0x18046e730: add rax, qword ptr [rbp - 0x28]
    rax = t375;

    // 0x18046e73e: add rcx, rax
    rcx = t376;

    // 0x18046e741: mov r12, r13
    r12 = v6971;

    // 0x18046e74b: pop rbp
    rbp = v2057;

    // 0x1803ddf41: mov rsp, r12
    rsp = v8499;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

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
    rcx = v6734;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6830;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7083;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7300;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7423;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7458;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7556;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7676;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7748;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7921;

    // 0x180198963: mov rdi, rcx
    rdi = v8541;

    // 0x180198970: mov r8, rcx
    r8 = v8541;

    // 0x180198973: imul r8, rax
    r8 = t377;

    // 0x180198977: mov r14, r8
    r14 = v8679;

    // 0x18019897a: shr r14, 0x20
    r14 = t378;

    // 0x18019897e: mov rcx, r8
    rcx = v8679;

    // 0x180198981: shr rcx, 0x3c
    rcx = t379;

    // 0x180198985: shr r14, cl
    r14 = t380;

    // 0x180198988: mov rsi, rdx
    rsi = v8543;

    // 0x18019898b: xor r14, r8
    r14 = t381;

    // 0x18019898e: imul r14, rax
    r14 = t382;

    // 0x180198992: xor r14, rdi
    r14 = t383;

    // 0x18019899f: imul rax, r14
    rax = t384;

    // 0x1801989aa: neg rax
    rax = t385;

    // 0x1801989ad: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801989bb: imul rax, r14
    rax = t386;

    // 0x1801989c6: neg rax
    rax = t387;

    // 0x1801989c9: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1801989d7: imul rax, r14
    rax = t388;

    // 0x1801989e2: neg rax
    rax = t389;

    // 0x1801989e5: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1801989f3: imul rax, r14
    rax = t390;

    // 0x180198a01: xor r8, rdi
    r8 = t391;

    // 0x180198a04: xor r8, rax
    r8 = t392;

    // 0x180198a11: imul rax, r14
    rax = t393;

    // 0x180198a1c: sub r9, rax
    r9 = t394;

    // 0x180198a1f: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t395;
    *(uint8_t*)0x7fff001fee4e = t396;
    *(uint8_t*)0x7fff001fee4d = t397;
    *(uint8_t*)0x7fff001fee4c = t398;
    *(uint8_t*)0x7fff001fee4b = t399;
    *(uint8_t*)0x7fff001fee4a = t400;
    *(uint8_t*)0x7fff001fee49 = t401;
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
    *(uint8_t*)0x7fff001fee7f = t402;
    *(uint8_t*)0x7fff001fee7e = t403;
    *(uint8_t*)0x7fff001fee7d = t404;
    *(uint8_t*)0x7fff001fee7c = t405;
    *(uint8_t*)0x7fff001fee7b = t406;
    *(uint8_t*)0x7fff001fee7a = t407;
    *(uint8_t*)0x7fff001fee79 = t408;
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
    *(uint8_t*)0x7fff001fee27 = t409;
    *(uint8_t*)0x7fff001fee26 = t410;
    *(uint8_t*)0x7fff001fee25 = t411;
    *(uint8_t*)0x7fff001fee24 = t412;
    *(uint8_t*)0x7fff001fee23 = t413;
    *(uint8_t*)0x7fff001fee22 = t414;
    *(uint8_t*)0x7fff001fee21 = t415;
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
    *(uint8_t*)0x7fff001feebf = t416;
    *(uint8_t*)0x7fff001feebe = t417;
    *(uint8_t*)0x7fff001feebd = t418;
    *(uint8_t*)0x7fff001feebc = t419;
    *(uint8_t*)0x7fff001feebb = t420;
    *(uint8_t*)0x7fff001feeba = t421;
    *(uint8_t*)0x7fff001feeb9 = t422;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t423;
    *(uint8_t*)0x7fff001feec6 = t424;
    *(uint8_t*)0x7fff001feec5 = t425;
    *(uint8_t*)0x7fff001feec4 = t426;
    *(uint8_t*)0x7fff001feec3 = t427;
    *(uint8_t*)0x7fff001feec2 = t428;
    *(uint8_t*)0x7fff001feec1 = t429;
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
    *(uint8_t*)0x7fff001feee7 = t430;
    *(uint8_t*)0x7fff001feee6 = t431;
    *(uint8_t*)0x7fff001feee5 = t432;
    *(uint8_t*)0x7fff001feee4 = t433;
    *(uint8_t*)0x7fff001feee3 = t434;
    *(uint8_t*)0x7fff001feee2 = t435;
    *(uint8_t*)0x7fff001feee1 = t436;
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
    *(uint8_t*)0x7fff001feeff = t437;
    *(uint8_t*)0x7fff001feefe = t438;
    *(uint8_t*)0x7fff001feefd = t439;
    *(uint8_t*)0x7fff001feefc = t440;
    *(uint8_t*)0x7fff001feefb = t441;
    *(uint8_t*)0x7fff001feefa = t442;
    *(uint8_t*)0x7fff001feef9 = t443;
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
    *(uint8_t*)0x7fff001fef0f = t444;
    *(uint8_t*)0x7fff001fef0e = t445;
    *(uint8_t*)0x7fff001fef0d = t446;
    *(uint8_t*)0x7fff001fef0c = t447;
    *(uint8_t*)0x7fff001fef0b = t448;
    *(uint8_t*)0x7fff001fef0a = t449;
    *(uint8_t*)0x7fff001fef09 = t450;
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
    *(uint8_t*)0x7fff001fef37 = t451;
    *(uint8_t*)0x7fff001fef36 = t452;
    *(uint8_t*)0x7fff001fef35 = t453;
    *(uint8_t*)0x7fff001fef34 = t454;
    *(uint8_t*)0x7fff001fef33 = t455;
    *(uint8_t*)0x7fff001fef32 = t456;
    *(uint8_t*)0x7fff001fef31 = t457;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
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
    *(uint8_t*)0x7fff001fef67 = t458;
    *(uint8_t*)0x7fff001fef66 = t459;
    *(uint8_t*)0x7fff001fef65 = t460;
    *(uint8_t*)0x7fff001fef64 = t461;
    *(uint8_t*)0x7fff001fef63 = t462;
    *(uint8_t*)0x7fff001fef62 = t463;
    *(uint8_t*)0x7fff001fef61 = t464;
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
    *(uint8_t*)0x7fff001fef7f = t465;
    *(uint8_t*)0x7fff001fef7e = t466;
    *(uint8_t*)0x7fff001fef7d = t467;
    *(uint8_t*)0x7fff001fef7c = t468;
    *(uint8_t*)0x7fff001fef7b = t469;
    *(uint8_t*)0x7fff001fef7a = t470;
    *(uint8_t*)0x7fff001fef79 = t471;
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
    *(uint8_t*)0x7fff001fefbf = t472;
    *(uint8_t*)0x7fff001fefbe = t473;
    *(uint8_t*)0x7fff001fefbd = t474;
    *(uint8_t*)0x7fff001fefbc = t475;
    *(uint8_t*)0x7fff001fefbb = t476;
    *(uint8_t*)0x7fff001fefba = t477;
    *(uint8_t*)0x7fff001fefb9 = t478;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803df174: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180f3036d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180f3037e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18046d48c: push rbp
    *(uint8_t*)0x7fff001fee37 = t472;
    *(uint8_t*)0x7fff001fee36 = t473;
    *(uint8_t*)0x7fff001fee35 = t474;
    *(uint8_t*)0x7fff001fee34 = t475;
    *(uint8_t*)0x7fff001fee33 = t476;
    *(uint8_t*)0x7fff001fee32 = t477;
    *(uint8_t*)0x7fff001fee31 = t478;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18046d4a9: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x1567c87240bf2f5b;

    // 0x18046d4ac: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18046d4bc: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x1567c87240bf2f5c;

    // 0x18046d4bf: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0xeb;
    *(uint8_t*)0x7fff001fedae = 0xcc;
    *(uint8_t*)0x7fff001fedad = 0x4e;
    *(uint8_t*)0x7fff001fedac = 0x97;
    *(uint8_t*)0x7fff001fedab = 0x16;
    *(uint8_t*)0x7fff001fedaa = 0x3;
    *(uint8_t*)0x7fff001feda9 = 0xa;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x18046d4cc: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2836;

    // 0x18046d4e6: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v2851;

    // 0x18046d59b: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2927;

    // 0x18046d5c1: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3002;

    // 0x18046d5fc: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18046d614: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3183;

    // 0x18046d626: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t479;
    *(uint8_t*)0x7fff001fee26 = t480;
    *(uint8_t*)0x7fff001fee25 = t481;
    *(uint8_t*)0x7fff001fee24 = t482;
    *(uint8_t*)0x7fff001fee23 = t483;
    *(uint8_t*)0x7fff001fee22 = t484;
    *(uint8_t*)0x7fff001fee21 = t485;
    *(uint64_t*)0x7fff001fee20 = v3145;

    // 0x18046d630: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t486;
    *(uint8_t*)0x7fff001fee1e = t487;
    *(uint8_t*)0x7fff001fee1d = t488;
    *(uint8_t*)0x7fff001fee1c = t489;
    *(uint8_t*)0x7fff001fee1b = t490;
    *(uint8_t*)0x7fff001fee1a = t491;
    *(uint8_t*)0x7fff001fee19 = t492;
    *(uint64_t*)0x7fff001fee18 = v3220;

    // 0x18046d645: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t493;
    *(uint8_t*)0x7fff001fedfe = t494;
    *(uint8_t*)0x7fff001fedfd = t495;
    *(uint8_t*)0x7fff001fedfc = t496;
    *(uint8_t*)0x7fff001fedfb = t497;
    *(uint8_t*)0x7fff001fedfa = t498;
    *(uint8_t*)0x7fff001fedf9 = t499;
    *(uint64_t*)0x7fff001fedf8 = v3249;

    // 0x18046d649: cmp r8, rdx
    *(bytes<0>*)<sym> = t500;

    // 0x18046d64c: adc edi, 0
    *(bytes<0>*)<sym> = t501;

    // 0x18046d65c: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2918;

    // 0x18046d671: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x17;
    *(uint8_t*)0x7fff001fed36 = 0x3d;
    *(uint8_t*)0x7fff001fed35 = 0xf6;
    *(uint8_t*)0x7fff001fed34 = 0xd9;
    *(uint8_t*)0x7fff001fed33 = 0xb1;
    *(uint8_t*)0x7fff001fed32 = 0x4f;
    *(uint8_t*)0x7fff001fed31 = 0xcd;
    *(uint64_t*)0x7fff001fed30 = v3339;

    // 0x18046d67d: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t502;
    *(uint8_t*)0x7fff001fed8e = t503;
    *(uint8_t*)0x7fff001fed8d = t504;
    *(uint8_t*)0x7fff001fed8c = t505;
    *(uint8_t*)0x7fff001fed8b = t506;
    *(uint8_t*)0x7fff001fed8a = t507;
    *(uint8_t*)0x7fff001fed89 = t508;
    *(uint64_t*)0x7fff001fed88 = v3352;

    // 0x18046d689: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x7f;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xb6;
    *(uint64_t*)0x7fff001fecc8 = v3365;

    // 0x18046d695: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t509;
    *(uint8_t*)0x7fff001fedd6 = t510;
    *(uint8_t*)0x7fff001fedd5 = t511;
    *(uint8_t*)0x7fff001fedd4 = t512;
    *(uint8_t*)0x7fff001fedd3 = t513;
    *(uint8_t*)0x7fff001fedd2 = t514;
    *(uint8_t*)0x7fff001fedd1 = t515;
    *(uint64_t*)0x7fff001fedd0 = v3378;

    // 0x18046d6a1: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t516;
    *(uint8_t*)0x7fff001fed6e = t517;
    *(uint8_t*)0x7fff001fed6d = t518;
    *(uint8_t*)0x7fff001fed6c = t519;
    *(uint8_t*)0x7fff001fed6b = t520;
    *(uint8_t*)0x7fff001fed6a = t521;
    *(uint8_t*)0x7fff001fed69 = t522;
    *(uint64_t*)0x7fff001fed68 = v3391;

    // 0x18046d6b8: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t523;
    *(uint8_t*)0x7fff001fecfe = t524;
    *(uint8_t*)0x7fff001fecfd = t525;
    *(uint8_t*)0x7fff001fecfc = t526;
    *(uint8_t*)0x7fff001fecfb = t527;
    *(uint8_t*)0x7fff001fecfa = t528;
    *(uint8_t*)0x7fff001fecf9 = t529;
    *(uint64_t*)0x7fff001fecf8 = v3406;

    // 0x18046d6c7: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x60;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x4;
    *(uint64_t*)0x7fff001fed78 = v3419;

    // 0x18046d6d6: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t530;
    *(uint8_t*)0x7fff001fed76 = t531;
    *(uint8_t*)0x7fff001fed75 = t532;
    *(uint8_t*)0x7fff001fed74 = t533;
    *(uint8_t*)0x7fff001fed73 = t534;
    *(uint8_t*)0x7fff001fed72 = t535;
    *(uint8_t*)0x7fff001fed71 = t536;
    *(uint64_t*)0x7fff001fed70 = v3432;

    // 0x18046d6e5: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t537;
    *(uint8_t*)0x7fff001fecee = t538;
    *(uint8_t*)0x7fff001feced = t539;
    *(uint8_t*)0x7fff001fecec = t540;
    *(uint8_t*)0x7fff001feceb = t541;
    *(uint8_t*)0x7fff001fecea = t542;
    *(uint8_t*)0x7fff001fece9 = t543;
    *(uint64_t*)0x7fff001fece8 = v3445;

    // 0x18046d6f4: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t544;
    *(uint8_t*)0x7fff001fed3e = t545;
    *(uint8_t*)0x7fff001fed3d = t546;
    *(uint8_t*)0x7fff001fed3c = t547;
    *(uint8_t*)0x7fff001fed3b = t548;
    *(uint8_t*)0x7fff001fed3a = t549;
    *(uint8_t*)0x7fff001fed39 = t550;
    *(uint64_t*)0x7fff001fed38 = v3458;

    // 0x18046d703: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3471;

    // 0x18046d712: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3484;

    // 0x18046d721: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3497;

    // 0x18046d744: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xf0;
    *(uint64_t*)0x7fff001fed18 = v3404;

    // 0x18046d7b9: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t551;
    *(uint8_t*)0x7fff001fed0e = t552;
    *(uint8_t*)0x7fff001fed0d = t553;
    *(uint8_t*)0x7fff001fed0c = t554;
    *(uint8_t*)0x7fff001fed0b = t555;
    *(uint8_t*)0x7fff001fed0a = t556;
    *(uint8_t*)0x7fff001fed09 = t557;
    *(uint64_t*)0x7fff001fed08 = v3664;

    // 0x18046d7cf: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18046d7d5: mov dword ptr [rbp - 0x9c], ebx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint32_t*)0x7fff001fed94 = 0x1;

    // 0x18046d7e5: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3512;

    // 0x18046d80e: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3609;

    // 0x18046d81f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18046d826: mov dword ptr [rbp - 0x98], r9d
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = 0x1;
    *(uint32_t*)0x7fff001fed98 = 0x1;

    // 0x18046d86a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18046d870: mov dword ptr [rbp - 0x94], eax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint32_t*)0x7fff001fed9c = 0x1;

    // 0x18046d8a4: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3964;

    // 0x18046d8bc: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x3e;
    *(uint8_t*)0x7fff001fecf6 = 0x8a;
    *(uint8_t*)0x7fff001fecf5 = 0x39;
    *(uint8_t*)0x7fff001fecf4 = 0x19;
    *(uint8_t*)0x7fff001fecf3 = 0x8f;
    *(uint8_t*)0x7fff001fecf2 = 0x24;
    *(uint8_t*)0x7fff001fecf1 = 0xdd;
    *(uint64_t*)0x7fff001fecf0 = v3983;

    // 0x18046d8d2: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4010;

    // 0x18046d8dd: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4029;

    // 0x18046d914: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3943;

    // 0x18046d957: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xff;
    *(uint8_t*)0x7fff001fedee = 0xff;
    *(uint8_t*)0x7fff001feded = 0xff;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0xff;
    *(uint8_t*)0x7fff001fedea = 0xff;
    *(uint8_t*)0x7fff001fede9 = 0xff;
    *(uint64_t*)0x7fff001fede8 = v4175;

    // 0x18046d968: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x1d;
    *(uint8_t*)0x7fff001fed16 = 0xd0;
    *(uint8_t*)0x7fff001fed15 = 0xf9;
    *(uint8_t*)0x7fff001fed14 = 0xc;
    *(uint8_t*)0x7fff001fed13 = 0x98;
    *(uint8_t*)0x7fff001fed12 = 0x56;
    *(uint8_t*)0x7fff001fed11 = 0xab;
    *(uint64_t*)0x7fff001fed10 = v4192;

    // 0x18046d97c: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4212;

    // 0x18046d987: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v4231;

    // 0x18046d9a2: cmp rax, qword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t558;

    // 0x18046d9a9: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t559;
    *(uint8_t*)0x7fff001fed26 = t560;
    *(uint8_t*)0x7fff001fed25 = t561;
    *(uint8_t*)0x7fff001fed24 = t562;
    *(uint8_t*)0x7fff001fed23 = t563;
    *(uint8_t*)0x7fff001fed22 = t564;
    *(uint8_t*)0x7fff001fed21 = t565;
    *(uint64_t*)0x7fff001fed20 = v4258;

    // 0x18046d9b4: adc r15d, 0
    *(bytes<0>*)<sym> = t566;

    // 0x18046d9ef: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x6c;
    *(uint8_t*)0x7fff001fed56 = 0x8;
    *(uint8_t*)0x7fff001fed55 = 0x14;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0xce;
    *(uint8_t*)0x7fff001fed52 = 0xf0;
    *(uint8_t*)0x7fff001fed51 = 0x7e;
    *(uint64_t*)0x7fff001fed50 = v4348;

    // 0x18046dab1: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t567;
    *(uint8_t*)0x7fff001fedfe = t568;
    *(uint8_t*)0x7fff001fedfd = t569;
    *(uint8_t*)0x7fff001fedfc = t570;
    *(uint8_t*)0x7fff001fedfb = t571;
    *(uint8_t*)0x7fff001fedfa = t572;
    *(uint8_t*)0x7fff001fedf9 = t573;
    *(uint64_t*)0x7fff001fedf8 = v4568;

    // 0x18046db10: cmp r8, rcx
    *(bytes<0>*)<sym> = t574;

    // 0x18046db3f: and r8d, edx
    *(bytes<0>*)<sym> = t575;

    // 0x18046db45: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t576;
    *(uint8_t*)0x7fff001fee1e = t577;
    *(uint8_t*)0x7fff001fee1d = t578;
    *(uint8_t*)0x7fff001fee1c = t579;
    *(uint8_t*)0x7fff001fee1b = t580;
    *(uint8_t*)0x7fff001fee1a = t581;
    *(uint8_t*)0x7fff001fee19 = t582;
    *(uint64_t*)0x7fff001fee18 = v4740;

    // 0x18046db53: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t583;
    *(uint8_t*)0x7fff001fed06 = t584;
    *(uint8_t*)0x7fff001fed05 = t585;
    *(uint8_t*)0x7fff001fed04 = t586;
    *(uint8_t*)0x7fff001fed03 = t587;
    *(uint8_t*)0x7fff001fed02 = t588;
    *(uint8_t*)0x7fff001fed01 = t589;
    *(uint64_t*)0x7fff001fed00 = v4771;

    // 0x18046db7a: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x18046db99: mov ecx, r15d
    *(bytes<0>*)<sym> = t590;

    // 0x18046db9c: and ecx, eax
    *(bytes<0>*)<sym> = t591;

    // 0x18046db9e: lea edx, [r15 + 0xffff9]
    *(bytes<0>*)<sym> = t592;

    // 0x18046dba5: and edx, eax
    *(bytes<0>*)<sym> = t593;

    // 0x18046dbb2: cmp edx, ecx
    *(bytes<0>*)<sym> = t594;

    // 0x18046dbb8: dec eax
    *(bytes<0>*)<sym> = t595;

    // 0x18046dbba: shr eax, 0xb
    *(bytes<0>*)<sym> = t596;

    // 0x18046dbbd: and eax, 1
    *(bytes<0>*)<sym> = t597;

    // 0x18046dbc7: mov esi, edx
    *(bytes<0>*)<sym> = t598;

    // 0x18046dcc1: mov ecx, edx
    *(bytes<0>*)<sym> = t598;

    // 0x18046dcc7: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4799;

    // 0x18046dcdc: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t599;
    *(uint8_t*)0x7fff001fedf6 = t600;
    *(uint8_t*)0x7fff001fedf5 = t601;
    *(uint8_t*)0x7fff001fedf4 = t602;
    *(uint8_t*)0x7fff001fedf3 = t603;
    *(uint8_t*)0x7fff001fedf2 = t604;
    *(uint8_t*)0x7fff001fedf1 = t605;
    *(uint64_t*)0x7fff001fedf0 = v5254;

    // 0x18046dcef: movzx eax, cl
    *(bytes<0>*)<sym> = t606;
    *(bytes<0>*)<sym> = t607;

    // 0x18046dcf2: and eax, ebx
    *(bytes<0>*)<sym> = t608;

    // 0x18046dcf4: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t609;
    *(uint8_t*)0x7fff001fee16 = t610;
    *(uint8_t*)0x7fff001fee15 = t611;
    *(uint8_t*)0x7fff001fee14 = t612;
    *(uint8_t*)0x7fff001fee13 = t613;
    *(uint8_t*)0x7fff001fee12 = t614;
    *(uint8_t*)0x7fff001fee11 = t615;
    *(uint64_t*)0x7fff001fee10 = v5299;

    // 0x18046de06: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5605;

    // 0x18046de32: movups xmmword ptr [rax + rcx], xmm0
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint128_t*)0x7fff001feca0 = 0x0;

    // 0x18046de41: mov qword ptr [r9 + rcx], rax
    *(uint64_t*)0x7fff001feca0 = v5665;

    // 0x18046de7e: mov qword ptr [r14 + r13], rcx
    *(uint8_t*)0x7fff001feca7 = t616;
    *(uint8_t*)0x7fff001feca6 = t617;
    *(uint8_t*)0x7fff001feca5 = t618;
    *(uint8_t*)0x7fff001feca4 = t619;
    *(uint8_t*)0x7fff001feca3 = t620;
    *(uint8_t*)0x7fff001feca2 = t621;
    *(uint8_t*)0x7fff001feca1 = t622;
    *(uint64_t*)0x7fff001feca0 = v5724;

    // 0x18046de8c: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t623;
    *(uint8_t*)0x7fff001fedde = t624;
    *(uint8_t*)0x7fff001feddd = t625;
    *(uint8_t*)0x7fff001feddc = t626;
    *(uint8_t*)0x7fff001feddb = t627;
    *(uint8_t*)0x7fff001fedda = t628;
    *(uint8_t*)0x7fff001fedd9 = t629;
    *(uint64_t*)0x7fff001fedd8 = v5752;

    // 0x18046dee4: and r11d, r9d
    *(bytes<0>*)<sym> = t630;

    // 0x18046dee7: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t631;
    *(uint8_t*)0x7fff001fee26 = t632;
    *(uint8_t*)0x7fff001fee25 = t633;
    *(uint8_t*)0x7fff001fee24 = t634;
    *(uint8_t*)0x7fff001fee23 = t635;
    *(uint8_t*)0x7fff001fee22 = t636;
    *(uint8_t*)0x7fff001fee21 = t637;
    *(uint64_t*)0x7fff001fee20 = v5877;

    // 0x18046df16: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x17;
    *(uint8_t*)0x7fff001fede6 = 0x3d;
    *(uint8_t*)0x7fff001fede5 = 0xf6;
    *(uint8_t*)0x7fff001fede4 = 0xd9;
    *(uint8_t*)0x7fff001fede3 = 0xb1;
    *(uint8_t*)0x7fff001fede2 = 0x4f;
    *(uint8_t*)0x7fff001fede1 = 0xcd;
    *(uint64_t*)0x7fff001fede0 = v5937;

    // 0x18046df3a: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6000;

    // 0x18046df45: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t638;
    *(uint8_t*)0x7fff001fee0e = t639;
    *(uint8_t*)0x7fff001fee0d = t640;
    *(uint8_t*)0x7fff001fee0c = t641;
    *(uint8_t*)0x7fff001fee0b = t642;
    *(uint8_t*)0x7fff001fee0a = t643;
    *(uint8_t*)0x7fff001fee09 = t644;
    *(uint64_t*)0x7fff001fee08 = v6022;

    // 0x18046df63: lea esi, [r12 + 1]
    *(bytes<0>*)<sym> = t645;

    // 0x18046df70: and eax, r9d
    *(bytes<0>*)<sym> = t646;

    // 0x18046dfa3: or r13d, ebx
    *(bytes<0>*)<sym> = t647;

    // 0x18046dfa8: cmp r10, rdi
    *(bytes<0>*)<sym> = t648;

    // 0x18046dfb1: cmp r9, rdi
    *(bytes<0>*)<sym> = t649;

    // 0x18046dfbb: cmp r8, rcx
    *(bytes<0>*)<sym> = t650;

    // 0x18046dfbe: adc r10d, r13d
    *(bytes<0>*)<sym> = t651;

    // 0x18046dfc1: add eax, ebx
    *(bytes<0>*)<sym> = t652;

    // 0x18046dfc3: cmp r8, rsi
    *(bytes<0>*)<sym> = t653;

    // 0x18046dfc6: adc eax, edx
    *(bytes<0>*)<sym> = t654;

    // 0x18046dfc8: sub eax, r10d
    *(bytes<0>*)<sym> = t655;

    // 0x18046dfe9: mov esi, r12d
    *(bytes<0>*)<sym> = t656;

    // 0x18046dfef: shr r15d, 8
    *(bytes<0>*)<sym> = t657;

    // 0x18046dff6: cmp rcx, rdx
    *(bytes<0>*)<sym> = t658;

    // 0x18046dff9: adc r15d, 0
    *(bytes<0>*)<sym> = t659;

    // 0x18046e024: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t660;
    *(uint8_t*)0x7fff001fedd6 = t661;
    *(uint8_t*)0x7fff001fedd5 = t662;
    *(uint8_t*)0x7fff001fedd4 = t663;
    *(uint8_t*)0x7fff001fedd3 = t664;
    *(uint8_t*)0x7fff001fedd2 = t665;
    *(uint8_t*)0x7fff001fedd1 = t666;
    *(uint64_t*)0x7fff001fedd0 = v6383;

    // 0x18046e0d7: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x1a;
    *(uint8_t*)0x7fff001fedf6 = 0x81;
    *(uint8_t*)0x7fff001fedf5 = 0x16;
    *(uint8_t*)0x7fff001fedf4 = 0x46;
    *(uint8_t*)0x7fff001fedf3 = 0xea;
    *(uint8_t*)0x7fff001fedf2 = 0x53;
    *(uint8_t*)0x7fff001fedf1 = 0x39;
    *(uint64_t*)0x7fff001fedf0 = v6549;

    // 0x18046e0e2: and esi, r8d
    *(bytes<0>*)<sym> = t667;

    // 0x18046e103: cmp rdi, r9
    *(bytes<0>*)<sym> = t668;

    // 0x18046e106: adc r8d, ebx
    *(bytes<0>*)<sym> = t669;

    // 0x18046e10c: cmp rdi, rcx
    *(bytes<0>*)<sym> = t670;

    // 0x18046e10f: sbb r8d, esi
    *(bytes<0>*)<sym> = t671;

    // 0x18046e1ef: cmp rsi, rbx
    *(bytes<0>*)<sym> = t672;

    // 0x18046e1f9: cmp r13, r15
    *(bytes<0>*)<sym> = t673;

    // 0x18046e1fc: adc r12d, r11d
    *(bytes<0>*)<sym> = t674;

    // 0x18046e20a: mov qword ptr [r13], rsi
    *(uint8_t*)0x7fff001fee47 = t675;
    *(uint8_t*)0x7fff001fee46 = t676;
    *(uint8_t*)0x7fff001fee45 = t677;
    *(uint8_t*)0x7fff001fee44 = t678;
    *(uint8_t*)0x7fff001fee43 = t679;
    *(uint8_t*)0x7fff001fee42 = t680;
    *(uint8_t*)0x7fff001fee41 = t681;
    *(uint64_t*)0x7fff001fee40 = v6973;

    // 0x18046e20e: mov qword ptr [r13 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t682;
    *(uint8_t*)0x7fff001feebe = t683;
    *(uint8_t*)0x7fff001feebd = t684;
    *(uint8_t*)0x7fff001feebc = t685;
    *(uint8_t*)0x7fff001feebb = t686;
    *(uint8_t*)0x7fff001feeba = t687;
    *(uint8_t*)0x7fff001feeb9 = t688;
    *(uint64_t*)0x7fff001feeb8 = v6734;

    // 0x18046e212: cmp r9, rbx
    *(bytes<0>*)<sym> = t689;

    // 0x18046e215: adc r12d, eax
    *(bytes<0>*)<sym> = t690;

    // 0x18046e218: mov qword ptr [r13 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t691;
    *(uint8_t*)0x7fff001feec6 = t692;
    *(uint8_t*)0x7fff001feec5 = t693;
    *(uint8_t*)0x7fff001feec4 = t694;
    *(uint8_t*)0x7fff001feec3 = t695;
    *(uint8_t*)0x7fff001feec2 = t696;
    *(uint8_t*)0x7fff001feec1 = t697;
    *(uint64_t*)0x7fff001feec0 = v6830;

    // 0x18046e250: mov qword ptr [r13 + 0xa0], r10
    *(uint8_t*)0x7fff001feee7 = t698;
    *(uint8_t*)0x7fff001feee6 = t699;
    *(uint8_t*)0x7fff001feee5 = t700;
    *(uint8_t*)0x7fff001feee4 = t701;
    *(uint8_t*)0x7fff001feee3 = t702;
    *(uint8_t*)0x7fff001feee2 = t703;
    *(uint8_t*)0x7fff001feee1 = t704;
    *(uint64_t*)0x7fff001feee0 = v7083;

    // 0x18046e311: mov qword ptr [r13 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t705;
    *(uint8_t*)0x7fff001fef36 = t706;
    *(uint8_t*)0x7fff001fef35 = t707;
    *(uint8_t*)0x7fff001fef34 = t708;
    *(uint8_t*)0x7fff001fef33 = t709;
    *(uint8_t*)0x7fff001fef32 = t710;
    *(uint8_t*)0x7fff001fef31 = t711;
    *(uint64_t*)0x7fff001fef30 = v7300;

    // 0x18046e383: mov qword ptr [r13 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t712;
    *(uint8_t*)0x7fff001fef3e = t713;
    *(uint8_t*)0x7fff001fef3d = t714;
    *(uint8_t*)0x7fff001fef3c = t715;
    *(uint8_t*)0x7fff001fef3b = t716;
    *(uint8_t*)0x7fff001fef3a = t717;
    *(uint8_t*)0x7fff001fef39 = t718;
    *(uint64_t*)0x7fff001fef38 = v7423;

    // 0x18046e39a: mov qword ptr [r13 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t719;
    *(uint8_t*)0x7fff001fef66 = t720;
    *(uint8_t*)0x7fff001fef65 = t721;
    *(uint8_t*)0x7fff001fef64 = t722;
    *(uint8_t*)0x7fff001fef63 = t723;
    *(uint8_t*)0x7fff001fef62 = t724;
    *(uint8_t*)0x7fff001fef61 = t725;
    *(uint64_t*)0x7fff001fef60 = v7458;

    // 0x18046e3d1: movzx esi, dl
    *(bytes<0>*)<sym> = t726;
    *(bytes<0>*)<sym> = t727;

    // 0x18046e3d9: movzx r8d, bl
    *(bytes<0>*)<sym> = t728;
    *(bytes<0>*)<sym> = t729;

    // 0x18046e3ee: mov qword ptr [r13 + 0x138], r8
    *(uint8_t*)0x7fff001fef7f = t730;
    *(uint8_t*)0x7fff001fef7e = t731;
    *(uint8_t*)0x7fff001fef7d = t732;
    *(uint8_t*)0x7fff001fef7c = t733;
    *(uint8_t*)0x7fff001fef7b = t734;
    *(uint8_t*)0x7fff001fef7a = t735;
    *(uint8_t*)0x7fff001fef79 = t736;
    *(uint64_t*)0x7fff001fef78 = v7556;

    // 0x18046e45d: mov qword ptr [r13 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t737;
    *(uint8_t*)0x7fff001fefb6 = t738;
    *(uint8_t*)0x7fff001fefb5 = t739;
    *(uint8_t*)0x7fff001fefb4 = t740;
    *(uint8_t*)0x7fff001fefb3 = t741;
    *(uint8_t*)0x7fff001fefb2 = t742;
    *(uint8_t*)0x7fff001fefb1 = t743;
    *(uint64_t*)0x7fff001fefb0 = v7676;

    // 0x18046e498: mov qword ptr [r13 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t744;
    *(uint8_t*)0x7fff001fefbe = t745;
    *(uint8_t*)0x7fff001fefbd = t746;
    *(uint8_t*)0x7fff001fefbc = t747;
    *(uint8_t*)0x7fff001fefbb = t748;
    *(uint8_t*)0x7fff001fefba = t749;
    *(uint8_t*)0x7fff001fefb9 = t750;
    *(uint64_t*)0x7fff001fefb8 = v7748;

    // 0x18046e4f0: and edx, esi
    *(bytes<0>*)<sym> = t751;

    // 0x18046e4f2: or edx, ecx
    *(bytes<0>*)<sym> = t752;

    // 0x18046e50a: mov qword ptr [r13 + 0x188], r8
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v7868;

    // 0x18046e511: mov qword ptr [r13 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7860;

    // 0x18046e53e: mov qword ptr [r13 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v7921;

    // 0x18046e623: mov qword ptr [r13 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t753;
    *(uint8_t*)0x7fff001fefde = t754;
    *(uint8_t*)0x7fff001fefdd = t755;
    *(uint8_t*)0x7fff001fefdc = t756;
    *(uint8_t*)0x7fff001fefdb = t757;
    *(uint8_t*)0x7fff001fefda = t758;
    *(uint8_t*)0x7fff001fefd9 = t759;
    *(uint64_t*)0x7fff001fefd8 = v8177;

    // 0x18046e673: mov qword ptr [r13 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t760;
    *(uint8_t*)0x7fff001fefe6 = t761;
    *(uint8_t*)0x7fff001fefe5 = t762;
    *(uint8_t*)0x7fff001fefe4 = t763;
    *(uint8_t*)0x7fff001fefe3 = t764;
    *(uint8_t*)0x7fff001fefe2 = t765;
    *(uint8_t*)0x7fff001fefe1 = t766;
    *(uint64_t*)0x7fff001fefe0 = v8270;

    // 0x18046e695: mov qword ptr [r13 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8297;

    // 0x18046e6b0: mov qword ptr [r13 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t767;
    *(uint8_t*)0x7fff001feff6 = t768;
    *(uint8_t*)0x7fff001feff5 = t769;
    *(uint8_t*)0x7fff001feff4 = t770;
    *(uint8_t*)0x7fff001feff3 = t771;
    *(uint8_t*)0x7fff001feff2 = t772;
    *(uint8_t*)0x7fff001feff1 = t773;
    *(uint64_t*)0x7fff001feff0 = v8330;

    // 0x1803ddf44: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xdf;
    *(uint64_t*)0x7fff001fee38 = 0x1803ddf49;

    // 0x1803ddf51: call 0x180198958
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xdf;
    *(uint64_t*)0x7fff001feff8 = 0x1803ddf56;

    // 0x180198958: push r15
    *(uint8_t*)0x7fff001feff7 = t774;
    *(uint8_t*)0x7fff001feff6 = t775;
    *(uint8_t*)0x7fff001feff5 = t776;
    *(uint8_t*)0x7fff001feff4 = t777;
    *(uint8_t*)0x7fff001feff3 = t778;
    *(uint8_t*)0x7fff001feff2 = t779;
    *(uint8_t*)0x7fff001feff1 = t780;
    *(uint64_t*)0x7fff001feff0 = v8549;

    // 0x18019895a: push r14
    *(uint8_t*)0x7fff001fefef = t781;
    *(uint8_t*)0x7fff001fefee = t782;
    *(uint8_t*)0x7fff001fefed = t783;
    *(uint8_t*)0x7fff001fefec = t784;
    *(uint8_t*)0x7fff001fefeb = t785;
    *(uint8_t*)0x7fff001fefea = t786;
    *(uint8_t*)0x7fff001fefe9 = t787;
    *(uint64_t*)0x7fff001fefe8 = v8553;

    // 0x18019895c: push rsi
    *(uint8_t*)0x7fff001fefe7 = t788;
    *(uint8_t*)0x7fff001fefe6 = t789;
    *(uint8_t*)0x7fff001fefe5 = t790;
    *(uint8_t*)0x7fff001fefe4 = t791;
    *(uint8_t*)0x7fff001fefe3 = t792;
    *(uint8_t*)0x7fff001fefe2 = t793;
    *(uint8_t*)0x7fff001fefe1 = t794;
    *(uint64_t*)0x7fff001fefe0 = v8569;

    // 0x18019895d: push rdi
    *(uint8_t*)0x7fff001fefdf = t795;
    *(uint8_t*)0x7fff001fefde = t796;
    *(uint8_t*)0x7fff001fefdd = t797;
    *(uint8_t*)0x7fff001fefdc = t798;
    *(uint8_t*)0x7fff001fefdb = t799;
    *(uint8_t*)0x7fff001fefda = t800;
    *(uint8_t*)0x7fff001fefd9 = t801;
    *(uint64_t*)0x7fff001fefd8 = v8527;

    // 0x18019895e: push rbx
    *(uint8_t*)0x7fff001fefd7 = t802;
    *(uint8_t*)0x7fff001fefd6 = t803;
    *(uint8_t*)0x7fff001fefd5 = t804;
    *(uint8_t*)0x7fff001fefd4 = t805;
    *(uint8_t*)0x7fff001fefd3 = t806;
    *(uint8_t*)0x7fff001fefd2 = t807;
    *(uint8_t*)0x7fff001fefd1 = t808;
    *(uint64_t*)0x7fff001fefd0 = v8561;

    // 0x180198a1f: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x8a;
    *(uint64_t*)0x7fff001fefa8 = 0x180198a22;

    // 0x35a130e637461096: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t809;
    *(uint8_t*)0x1e03bf0c9614fd90 = t809;

    // 0x35a130e637461098: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t810;
    *(uint8_t*)0x1e03bf0c9614fd90 = t810;

    // 0x35a130e63746109a: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t811;
    *(uint8_t*)0x1e03bf0c9614fd90 = t811;

    // 0x35a130e63746109c: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t812;
    *(uint8_t*)0x1e03bf0c9614fd90 = t812;

    // 0x35a130e63746109e: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t813;
    *(uint8_t*)0x1e03bf0c9614fd90 = t813;

    // 0x35a130e6374610a0: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t814;
    *(uint8_t*)0x1e03bf0c9614fd90 = t814;

    // 0x35a130e6374610a2: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t815;
    *(uint8_t*)0x1e03bf0c9614fd90 = t815;

    // 0x35a130e6374610a4: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t816;
    *(uint8_t*)0x1e03bf0c9614fd90 = t816;

    // 0x35a130e6374610a6: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t817;
    *(uint8_t*)0x1e03bf0c9614fd90 = t817;

    // 0x35a130e6374610a8: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t818;
    *(uint8_t*)0x1e03bf0c9614fd90 = t818;

    // 0x35a130e6374610aa: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t819;
    *(uint8_t*)0x1e03bf0c9614fd90 = t819;

    // 0x35a130e6374610ac: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t820;
    *(uint8_t*)0x1e03bf0c9614fd90 = t820;

    // 0x35a130e6374610ae: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t821;
    *(uint8_t*)0x1e03bf0c9614fd90 = t821;

    // 0x35a130e6374610b0: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t822;
    *(uint8_t*)0x1e03bf0c9614fd90 = t822;

    // 0x35a130e6374610b2: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t823;
    *(uint8_t*)0x1e03bf0c9614fd90 = t823;

    // 0x35a130e6374610b4: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t824;
    *(uint8_t*)0x1e03bf0c9614fd90 = t824;

    // 0x35a130e6374610b6: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t825;
    *(uint8_t*)0x1e03bf0c9614fd90 = t825;

    // 0x35a130e6374610b8: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t826;
    *(uint8_t*)0x1e03bf0c9614fd90 = t826;

    // 0x35a130e6374610ba: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t827;
    *(uint8_t*)0x1e03bf0c9614fd90 = t827;

    // 0x35a130e6374610bc: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t828;
    *(uint8_t*)0x1e03bf0c9614fd90 = t828;

    // 0x35a130e6374610be: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t829;
    *(uint8_t*)0x1e03bf0c9614fd90 = t829;

    // 0x35a130e6374610c0: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t830;
    *(uint8_t*)0x1e03bf0c9614fd90 = t830;

    // 0x35a130e6374610c2: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t831;
    *(uint8_t*)0x1e03bf0c9614fd90 = t831;

    // 0x35a130e6374610c4: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t832;
    *(uint8_t*)0x1e03bf0c9614fd90 = t832;

    // 0x35a130e6374610c6: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t833;
    *(uint8_t*)0x1e03bf0c9614fd90 = t833;

    // 0x35a130e6374610c8: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t834;
    *(uint8_t*)0x1e03bf0c9614fd90 = t834;

    // 0x35a130e6374610ca: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t835;
    *(uint8_t*)0x1e03bf0c9614fd90 = t835;

    // 0x35a130e6374610cc: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t836;
    *(uint8_t*)0x1e03bf0c9614fd90 = t836;

    // 0x35a130e6374610ce: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t837;
    *(uint8_t*)0x1e03bf0c9614fd90 = t837;

    // 0x35a130e6374610d0: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t838;
    *(uint8_t*)0x1e03bf0c9614fd90 = t838;

    // 0x35a130e6374610d2: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t839;
    *(uint8_t*)0x1e03bf0c9614fd90 = t839;

    // 0x35a130e6374610d4: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t840;
    *(uint8_t*)0x1e03bf0c9614fd90 = t840;

    // 0x35a130e6374610d6: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t841;
    *(uint8_t*)0x1e03bf0c9614fd90 = t841;

    // 0x35a130e6374610d8: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t842;
    *(uint8_t*)0x1e03bf0c9614fd90 = t842;

    // 0x35a130e6374610da: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t843;
    *(uint8_t*)0x1e03bf0c9614fd90 = t843;

    // 0x35a130e6374610dc: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t844;
    *(uint8_t*)0x1e03bf0c9614fd90 = t844;

    // 0x35a130e6374610de: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t845;
    *(uint8_t*)0x1e03bf0c9614fd90 = t845;

    // 0x35a130e6374610e0: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t846;
    *(uint8_t*)0x1e03bf0c9614fd90 = t846;

    // 0x35a130e6374610e2: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t847;
    *(uint8_t*)0x1e03bf0c9614fd90 = t847;

    // 0x35a130e6374610e4: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t848;
    *(uint8_t*)0x1e03bf0c9614fd90 = t848;

    // 0x35a130e6374610e6: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t849;
    *(uint8_t*)0x1e03bf0c9614fd90 = t849;

    // 0x35a130e6374610e8: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t850;
    *(uint8_t*)0x1e03bf0c9614fd90 = t850;

    // 0x35a130e6374610ea: add byte ptr [rax], al
    *(uint8_t*)0x1e03bf0c9614fd90 = t851;
    *(uint8_t*)0x1e03bf0c9614fd90 = t851;
```
