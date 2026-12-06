# Devirtualized pseudocode — chain driver_14047bb01

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047bb01` |
| seed | `0x1d3061dece26f45b` |
| insns_emulated | `1414` |
| expected_insns | `1283` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1280 |
| raw mem_writes | 1434 |
| stmts after lifting | 2714 |
| constant-only writes before fold | 1365 |
| constant-only writes after fold  | 1365 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 761 |
| CSE duplicate RHS avoided | 34 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2818)
    t2 = (v2848 * v2826)
    t3 = (v2945 - v2850)
    t4 = (v2961 + v2850)
    t5 = (v3196 * v2854)
    t6 = (v3206 - v3200)
    t7 = (v3224 + v3200)
    t8 = (v3441 * v3204)
    t9 = (v3459 + v3467)
   t10 = (v3492 - v3479)
   t11 = (v3508 + v3500)
   t12 = (v3128 - v3520)
   t13 = (v3535 + v3527)
   t14 = (v3479 + v3578)
   t15 = (v3622 * v3204)
   t16 = (v3628 - v3624)
   t17 = (v3648 + v3624)
   t18 = (v3726 * v3204)
   t19 = (v3793 + v3801)
   t20 = (v3834 - v3828)
   t21 = (v3850 + v3842)
   t22 = (v3860 + v3828)
   t23 = (v3903 - v3905)
   t24 = (v3943 * v3905)
   t25 = (v3949 & v3945)
   t26 = (v3958 & v3960)
   t27 = (v3976 >> 0x22)
   t28 = zext<?>(v3993)
   t29 = (v3994 << 0x22)
   t30 = (v4002 | v3962)
   t31 = (v4016 - v4009)
   t32 = (v4053 * v3805)
   t33 = (v4088 + v4096)
   t34 = (v4114 - v4108)
   t35 = (v4130 + v4122)
   t36 = (v4142 + v4108)
   t37 = (v4278 & v4286)
   t38 = zext<?>(v4346)
   t39 = (v4347 << 0x22)
   t40 = (v4364 | v4288)
   t41 = (v4355 - v4371)
   t42 = (v4399 - v4371)
   t43 = (v4407 - v4386)
   t44 = (v4423 + v4415)
   t45 = (v4433 * v3130)
   t46 = zext<?>(v4441)
   t47 = zext<?>(v4449)
   t48 = zext<?>(v4456)
   t49 = zext<?>(v4465)
   t50 = zext<?>(v4500)
   t51 = zext<?>(v4508)
   t52 = zext<?>(v4534)
   t53 = zext<?>(v4550)
   t54 = zext<?>(v4558)
   t55 = zext<?>(v4569)
   t56 = concat(0x0, (((~(v4586) & ~(v4590)) == 1) ? 0x1 : 0x0))
   t57 = concat(0x0, (((~(v4603) & ~(v4607)) == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v4611)
   t59 = zext<?>(v4622)
   t60 = zext<?>(v4630)
   t61 = zext<?>(v4639)
   t62 = zext<?>(v4648)
   t63 = zext<?>(v4656)
   t64 = zext<?>(v4664)
   t65 = zext<?>(v4679)
   t66 = zext<?>(v4682)
   t67 = zext<?>(v4690)
   t68 = concat(0x78, (((~(v4700) & ~(v4704)) == 1) ? 0x1 : 0x0))
   t69 = zext<?>(v4708)
   t70 = concat(extract<63:8>(v4709), ((v4722 == 1) ? 0x1 : 0x0))
   t71 = concat(0x0, ((((~(v4586) & ~(v4590)) == 1) ? 0x1 : 0x0) & ((v4722 == 1) ? 0x1 : 0x0)))
   t72 = concat(0x0, (((((~(v4586) & ~(v4590)) == 1) ? 0x1 : 0x0) & ((v4722 == 1) ? 0x1 : 0x0)) | (((~(v4700) & ~(v4704)) == 1) ? 0x1 : 0x0)))
   t73 = concat(extract<63:8>(v4709), (((~(v4742) & ~(v4746)) == 1) ? 0x1 : 0x0))
   t74 = zext<?>(v4750)
   t75 = zext<?>(v4759)
   t76 = concat(extract<63:8>(v4623), ((v4773 == 1) ? 0x1 : 0x0))
   t77 = concat(0x0, ((((~(v4603) & ~(v4607)) == 1) ? 0x1 : 0x0) & ((v4773 == 1) ? 0x1 : 0x0)))
   t78 = concat(0x0, (((((~(v4603) & ~(v4607)) == 1) ? 0x1 : 0x0) & ((v4773 == 1) ? 0x1 : 0x0)) | (((~(v4742) & ~(v4746)) == 1) ? 0x1 : 0x0)))
   t79 = concat(0x0, ((((((~(v4603) & ~(v4607)) == 1) ? 0x1 : 0x0) & ((v4773 == 1) ? 0x1 : 0x0)) | (((~(v4742) & ~(v4746)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4690)))
   t80 = concat(extract<63:8>(v4683), (extract<7:0>(v4682) + 0x1))
   t81 = concat(extract<63:8>(v4683), ((extract<7:0>(v4682) + 0x1) + (((((~(v4586) & ~(v4590)) == 1) ? 0x1 : 0x0) & ((v4722 == 1) ? 0x1 : 0x0)) | (((~(v4700) & ~(v4704)) == 1) ? 0x1 : 0x0))))
   t82 = concat(extract<63:8>(v4683), (((extract<7:0>(v4682) + 0x1) + (((((~(v4586) & ~(v4590)) == 1) ? 0x1 : 0x0) & ((v4722 == 1) ? 0x1 : 0x0)) | (((~(v4700) & ~(v4704)) == 1) ? 0x1 : 0x0))) - ((((((~(v4603) & ~(v4607)) == 1) ? 0x1 : 0x0) & ((v4773 == 1) ? 0x1 : 0x0)) | (((~(v4742) & ~(v4746)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4690))))
   t83 = zext<?>(v4824)
   t84 = zext<?>(v4827)
   t85 = zext<?>(v4835)
   t86 = zext<?>(v4843)
   t87 = zext<?>(v4862)
   t88 = zext<?>(v4871)
   t89 = (v4934 * v3011)
   t90 = (v4942 ^ v4940)
   t91 = (v4946 * v4940)
   t92 = (v4957 >> 0x3c)
   t93 = zext<?>(v4994)
   t94 = (v4987 >> (zext<64>(extract<7:0>(v4959)) & 0x3f))
   t95 = (v5016 ^ v5014)
   t96 = (v5020 * v5014)
   t97 = (v5031 >> 0x3c)
   t98 = zext<?>(v5051)
   t99 = (v5044 >> (zext<64>(extract<7:0>(v5033)) & 0x3f))
  t100 = (v4997 ^ v4953)
  t101 = (v5061 * v4940)
  t102 = (v5054 ^ v5027)
  t103 = (v5072 * v5014)
  t104 = (v5079 ^ v5068)
  t105 = (v5090 ^ v5083)
  t106 = concat(0x0, ((v5104 == 0) ? 0x1 : 0x0))
  t107 = (v5121 ^ v5119)
  t108 = (v5123 * v5119)
  t109 = (v5134 >> 0x3c)
  t110 = zext<?>(v5154)
  t111 = (v5147 >> (zext<64>(extract<7:0>(v5136)) & 0x3f))
  t112 = (v4386 + v4371)
  t113 = (v5157 ^ v5130)
  t114 = (v5175 * v5119)
  t115 = (v5182 ^ v5068)
  t116 = (v5193 ^ v5186)
  t117 = concat(0x0, ((v5207 == 0) ? 0x1 : 0x0))
  t118 = (v5202 | v5099)
  t119 = concat(0x0, ((v5234 == 1) ? 0x1 : 0x0))
  t120 = (v5240 ^ v5238)
  t121 = (v5255 * v5238)
  t122 = (v5266 >> 0x3c)
  t123 = zext<?>(v5286)
  t124 = (v5279 >> (zext<64>(extract<7:0>(v5268)) & 0x3f))
  t125 = (v5289 ^ v5262)
  t126 = (v5296 * v5238)
  t127 = (v5303 ^ v5068)
  t128 = concat(0x0, ((v5329 == 0) ? 0x1 : 0x0))
  t129 = concat(0x0, ((v5329 == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v5348)
  t131 = (v5006 * v5349)
  t132 = (v5379 - v5356)
  t133 = (v5356 + v5377)
  t134 = (v5426 - v5373)
  t135 = (v5496 * v3204)
  t136 = (v5508 + v5504)
  t137 = (v5467 * v5360)
  t138 = (v5516 - v5524)
  t139 = (v5536 + v5528)
  t140 = (v5563 + v5524)
  t141 = (v5555 - v5524)
  t142 = (v5565 + v5583)
  t143 = (v5573 - v5583)
  t144 = (v5614 + v5606)
  t145 = (v5635 - v5637)
  t146 = (v5639 + v5626)
  t147 = (v5655 + v5647)
  t148 = (v5665 + v5637)
  t149 = -(v5669)
  t150 = (v5712 ^ v5710)
  t151 = (v5714 * v5710)
  t152 = (v5725 >> 0x3c)
  t153 = zext<?>(v5745)
  t154 = (v5738 >> (zext<64>(extract<7:0>(v5727)) & 0x3f))
  t155 = (v5748 ^ v5721)
  t156 = (v5755 * v5710)
  t157 = (v5766 ^ v5068)
  t158 = (v5917 + v5821)
  t159 = zext<?>(v6146)
  t160 = (v5919 * v6154)
  t161 = (v6413 - v6387)
  t162 = (v6423 + v6387)
  t163 = (v6627 - v6619)
  t164 = (v6637 + v6629)
  t165 = concat(extract<63:8>(v6659), (extract<7:0>(v2818) & 0x1))
  t166 = zext<?>(v6669)
  t167 = (v6683 - v6651)
  t168 = (v6685 * v6670)
  t169 = (v6756 - v6651)
  t170 = (v6758 - v6697)
  t171 = (v6651 + v6840)
  t172 = (v6842 + v6697)
  t173 = (v7184 - v6651)
  t174 = (v7186 - v6697)
  t175 = (v7210 + v7202)
  t176 = (v7247 - v7254)
  t177 = (v7264 + v7256)
  t178 = (v7266 * v7312)
  t179 = (v7304 - v7314)
  t180 = (v3143 + v3907)
  t181 = (v7330 - v7314)
  t182 = (v7314 + v7326)
  t183 = (v7332 - v7326)
  t184 = (v7358 - v7340)
  t185 = (v7340 + v7254)
  t186 = (v7385 * v7378)
  t187 = (v7356 - v7387)
  t188 = (v7360 - v7387)
  t189 = (v7368 + v7387)
  t190 = (v7448 + v7440)
  t191 = (v7490 - v7483)
  t192 = (v7500 + v7492)
  t193 = (v7530 * v7502)
  t194 = (v7560 - v7537)
  t195 = (v7576 + v7568)
  t196 = (v7502 - v7537)
  t197 = (v7537 + v7483)
  t198 = (v7622 + v7614)
  t199 = (v7702 ^ v7698)
  t200 = (v7704 * v7698)
  t201 = (v7715 >> 0x3c)
  t202 = zext<?>(v7737)
  t203 = (v7730 >> (zext<64>(extract<7:0>(v7717)) & 0x3f))
  t204 = (v7772 ^ v7770)
  t205 = (v7774 * v7770)
  t206 = (v7785 >> 0x3c)
  t207 = zext<?>(v7807)
  t208 = (v7800 >> (zext<64>(extract<7:0>(v7787)) & 0x3f))
  t209 = zext<?>(v7817)
  t210 = zext<?>(v7825)
  t211 = zext<?>(v7830)
  t212 = zext<?>(v7838)
  t213 = zext<?>(v7843)
  t214 = zext<?>(v7853)
  t215 = zext<?>(v7863)
  t216 = zext<?>(v7871)
  t217 = zext<?>(v7880)
  t218 = zext<?>(v7885)
  t219 = zext<?>(v7894)
  t220 = concat(extract<63:8>(v7861), (extract<7:0>(v7843) ^ 0x69))
  t221 = concat(extract<63:8>(v7861), ((extract<7:0>(v7843) ^ 0x69) + 0x29))
  t222 = zext<?>(v7919)
  t223 = zext<?>(v7924)
  t224 = zext<?>(v7934)
  t225 = zext<?>(v7945)
  t226 = zext<?>(v7955)
  t227 = zext<?>(v7963)
  t228 = (v7971 * v7964)
  t229 = zext<?>(v7981)
  t230 = zext<?>(v7989)
  t231 = (v7973 - v3089)
  t232 = (v8002 * v7312)
  t233 = zext<?>(v8025)
  t234 = (v8058 >> 0x16)
  t235 = zext<?>(v8067)
  t236 = zext<?>(v8070)
  t237 = concat(0x0, (((~(v8087) & ~(v8091)) == 1) ? 0x1 : 0x0))
  t238 = concat(0x0, (((~(v8104) & ~(v8108)) == 1) ? 0x1 : 0x0))
  t239 = zext<?>(v8112)
  t240 = zext<?>(v8123)
  t241 = zext<?>(v8131)
  t242 = zext<?>(v8140)
  t243 = zext<?>(v8149)
  t244 = (v8141 << 0x16)
  t245 = (v7979 >> 0x2c)
  t246 = zext<?>(v8187)
  t247 = concat(0x0, (((~(v8204) & ~(v8208)) == 1) ? 0x1 : 0x0))
  t248 = zext<?>(v8212)
  t249 = concat(0x0, ((v8233 == 1) ? 0x1 : 0x0))
  t250 = zext<?>(v8237)
  t251 = zext<?>(v8245)
  t252 = concat(0x0, (((~(v8262) & ~(v8266)) == 1) ? 0x1 : 0x0))
  t253 = zext<?>(v8324)
  t254 = zext<?>(v8333)
  t255 = concat(0x0, ((v8354 == 1) ? 0x1 : 0x0))
  t256 = zext<?>(v8358)
  t257 = zext<?>(v8366)
  t258 = zext<?>(v8374)
  t259 = zext<?>(v8383)
  t260 = zext<?>(v8392)
  t261 = zext<?>(v8401)
  t262 = (v8410 & v8164)
  t263 = (v8402 << 0x2c)
  t264 = (v8010 + v8426)
  t265 = (v8412 - v8428)
  t266 = (v8430 + v8419)
  t267 = (v8446 - v8426)
  t268 = (v8428 + v8458)
  t269 = (v8448 - v8010)
  t270 = (v8010 + v8458)
  t271 = (v8470 - v8458)
  t272 = -(v8478)
  t273 = (v8488 * v8496)
  t274 = (v8462 + v8498)
  t275 = (v8480 - v8498)
  t276 = (v8555 | v8456)
  t277 = (v8564 | v8557)
  t278 = (v8573 | v5106)
  t279 = (v8575 | v8566)
  t280 = (v8626 * v8545)
  t281 = (v8639 - v8635)
  t282 = (v8649 + v8641)
  t283 = (v8659 + v8635)
  t284 = (v8715 * v8708)
  t285 = (v8721 + v8717)
  t286 = (v8723 * v3115)
  t287 = zext<?>(v8765)
  t288 = zext<?>(v8770)
  t289 = zext<?>(v8773)
  t290 = zext<?>(v8801)
  t291 = zext<?>(v8820)
  t292 = zext<?>(v8828)
  t293 = (v8836 * v8829)
  t294 = (v8842 * v8829)
  t295 = (v8848 + v8844)
  t296 = (v8850 * v8858)
  t297 = (v7552 + v8844)
  t298 = (v8844 - v8860)
  t299 = (v8872 + v3130)
  t300 = (v8864 - v8898)
  t301 = (v8902 - v8860)
  t302 = (v8860 + v8838)
  t303 = (v8890 - v8898)
  t304 = (v8918 + v8898)
  t305 = (v8942 * v8926)
  t306 = (v8910 - v8944)
  t307 = (v8926 - v8944)
  t308 = (v8934 + v8944)
  t309 = (v9019 + v5814)
  t310 = (v9021 * v8858)
  t311 = (v9035 - v9029)
  t312 = (v9045 + v9037)
  t313 = (v9067 - v9059)
  t314 = (v9069 * v8553)
  t315 = (v9081 - v9059)
  t316 = (v9083 - v9077)
  t317 = (v9101 + v9099)
  t318 = (v9059 + v2998)
  t319 = (v9111 + v9077)
  t320 = (v9127 + v9119)
  t321 = (v9160 * v9033)
  t322 = (v9166 * v9033)
  t323 = (v9172 + v9168)
  t324 = (v9168 - v9182)
  t325 = (v9194 + v9186)
  t326 = (v9216 + v9208)
  t327 = (v9218 * v8553)
  t328 = (v9208 - v9226)
  t329 = (v9238 + v9230)
  t330 = (v9260 + v9252)
  t331 = (v9162 + v3076)
  t332 = (v9274 + v9182)
  t333 = (v9290 + v9226)
  t334 = (v9322 + v9314)
  t335 = (v9324 + v7224)
  t336 = (v9508 * v9506)
  t337 = (v9514 >> 0x20)
  t338 = (v9523 >> 0x3c)
  t339 = (v9516 >> (zext<64>(extract<7:0>(v9525)) & 0x3f))
  t340 = (v9532 ^ v9510)
  t341 = (v9541 * v9506)
  t342 = (v9548 ^ v9502)
  t343 = (v9504 << 0x30)
  t344 = (v9559 | v9398)
  t345 = (v9573 * v9552)
  t346 = -(v9575)
  t347 = (v9591 * v9552)
  t348 = (v9597 ^ v9502)
  t349 = (v9599 ^ v9593)
  t350 = (v9613 * v9552)
  t351 = (v9619 - v9615)
  t352 = (v9685 * v9683)
  t353 = (v9691 >> 0x20)
  t354 = (v9700 >> 0x3c)
  t355 = (v9693 >> (zext<64>(extract<7:0>(v9702)) & 0x3f))
  t356 = (v9709 ^ v9687)
  t357 = (v9716 * v9683)
  t358 = (v9723 ^ v9681)
  t359 = (v9734 * v9727)
  t360 = (v9740 ^ v9736)
  t361 = (v9749 * v9727)
  t362 = (v9755 ^ v9751)
  t363 = (v9764 * v9727)
  t364 = (v9770 ^ v9766)
  t365 = (v9789 * v9679)
  t366 = extract<127:64>((zext<?>(v9789) * zext<?>(v9679)))
  t367 = extract<63:0>(bvudiv(concat(v9792, v9791), 0x0))
  t368 = extract<63:0>(bvurem(concat(v9792, v9791), 0x0))
  t369 = extract<63:56>(v2048)
  t370 = extract<55:48>(v2048)
  t371 = extract<47:40>(v2048)
  t372 = extract<39:32>(v2048)
  t373 = extract<31:24>(v2048)
  t374 = extract<23:16>(v2048)
  t375 = extract<15:8>(v2048)
  t376 = extract<63:56>(v2050)
  t377 = extract<55:48>(v2050)
  t378 = extract<47:40>(v2050)
  t379 = extract<39:32>(v2050)
  t380 = extract<31:24>(v2050)
  t381 = extract<23:16>(v2050)
  t382 = extract<15:8>(v2050)
  t383 = extract<63:56>(v2054)
  t384 = extract<55:48>(v2054)
  t385 = extract<47:40>(v2054)
  t386 = extract<39:32>(v2054)
  t387 = extract<31:24>(v2054)
  t388 = extract<23:16>(v2054)
  t389 = extract<15:8>(v2054)
  t390 = extract<63:56>(v2058)
  t391 = extract<55:48>(v2058)
  t392 = extract<47:40>(v2058)
  t393 = extract<39:32>(v2058)
  t394 = extract<31:24>(v2058)
  t395 = extract<23:16>(v2058)
  t396 = extract<15:8>(v2058)
  t397 = extract<63:56>(v2056)
  t398 = extract<55:48>(v2056)
  t399 = extract<47:40>(v2056)
  t400 = extract<39:32>(v2056)
  t401 = extract<31:24>(v2056)
  t402 = extract<23:16>(v2056)
  t403 = extract<15:8>(v2056)
  t404 = extract<63:56>(v2051)
  t405 = extract<55:48>(v2051)
  t406 = extract<47:40>(v2051)
  t407 = extract<39:32>(v2051)
  t408 = extract<31:24>(v2051)
  t409 = extract<23:16>(v2051)
  t410 = extract<15:8>(v2051)
  t411 = extract<63:56>(v2053)
  t412 = extract<55:48>(v2053)
  t413 = extract<47:40>(v2053)
  t414 = extract<39:32>(v2053)
  t415 = extract<31:24>(v2053)
  t416 = extract<23:16>(v2053)
  t417 = extract<15:8>(v2053)
  t418 = extract<63:56>(v2055)
  t419 = extract<55:48>(v2055)
  t420 = extract<47:40>(v2055)
  t421 = extract<39:32>(v2055)
  t422 = extract<31:24>(v2055)
  t423 = extract<23:16>(v2055)
  t424 = extract<15:8>(v2055)
  t425 = extract<63:56>(v2057)
  t426 = extract<55:48>(v2057)
  t427 = extract<47:40>(v2057)
  t428 = extract<39:32>(v2057)
  t429 = extract<31:24>(v2057)
  t430 = extract<23:16>(v2057)
  t431 = extract<15:8>(v2057)
  t432 = extract<63:56>(v2403)
  t433 = extract<55:48>(v2403)
  t434 = extract<47:40>(v2403)
  t435 = extract<39:32>(v2403)
  t436 = extract<31:24>(v2403)
  t437 = extract<23:16>(v2403)
  t438 = extract<15:8>(v2403)
  t439 = extract<63:56>(v2059)
  t440 = extract<55:48>(v2059)
  t441 = extract<47:40>(v2059)
  t442 = extract<39:32>(v2059)
  t443 = extract<31:24>(v2059)
  t444 = extract<23:16>(v2059)
  t445 = extract<15:8>(v2059)
  t446 = extract<63:56>(v2049)
  t447 = extract<55:48>(v2049)
  t448 = extract<47:40>(v2049)
  t449 = extract<39:32>(v2049)
  t450 = extract<31:24>(v2049)
  t451 = extract<23:16>(v2049)
  t452 = extract<15:8>(v2049)
  t453 = extract<63:56>(v2794)
  t454 = extract<55:48>(v2794)
  t455 = extract<47:40>(v2794)
  t456 = extract<39:32>(v2794)
  t457 = extract<31:24>(v2794)
  t458 = extract<23:16>(v2794)
  t459 = extract<15:8>(v2794)
  t460 = (extract<31:0>(v2794) >> 0x1f)
  t461 = extract<63:56>(v3011)
  t462 = extract<55:48>(v3011)
  t463 = extract<47:40>(v3011)
  t464 = extract<39:32>(v3011)
  t465 = extract<31:24>(v3011)
  t466 = extract<23:16>(v3011)
  t467 = extract<15:8>(v3011)
  t468 = extract<63:56>(v3024)
  t469 = extract<55:48>(v3024)
  t470 = extract<47:40>(v3024)
  t471 = extract<39:32>(v3024)
  t472 = extract<31:24>(v3024)
  t473 = extract<23:16>(v3024)
  t474 = extract<15:8>(v3024)
  t475 = extract<63:56>(v3050)
  t476 = extract<55:48>(v3050)
  t477 = extract<47:40>(v3050)
  t478 = extract<39:32>(v3050)
  t479 = extract<31:24>(v3050)
  t480 = extract<23:16>(v3050)
  t481 = extract<15:8>(v3050)
  t482 = extract<63:56>(v3063)
  t483 = extract<55:48>(v3063)
  t484 = extract<47:40>(v3063)
  t485 = extract<39:32>(v3063)
  t486 = extract<31:24>(v3063)
  t487 = extract<23:16>(v3063)
  t488 = extract<15:8>(v3063)
  t489 = extract<63:56>(v3089)
  t490 = extract<55:48>(v3089)
  t491 = extract<47:40>(v3089)
  t492 = extract<39:32>(v3089)
  t493 = extract<31:24>(v3089)
  t494 = extract<23:16>(v3089)
  t495 = extract<15:8>(v3089)
  t496 = extract<63:56>(v3115)
  t497 = extract<55:48>(v3115)
  t498 = extract<47:40>(v3115)
  t499 = extract<39:32>(v3115)
  t500 = extract<31:24>(v3115)
  t501 = extract<23:16>(v3115)
  t502 = extract<15:8>(v3115)
  t503 = extract<63:56>(v3130)
  t504 = extract<55:48>(v3130)
  t505 = extract<47:40>(v3130)
  t506 = extract<39:32>(v3130)
  t507 = extract<31:24>(v3130)
  t508 = extract<23:16>(v3130)
  t509 = extract<15:8>(v3130)
  t510 = extract<63:56>(v3143)
  t511 = extract<55:48>(v3143)
  t512 = extract<47:40>(v3143)
  t513 = extract<39:32>(v3143)
  t514 = extract<31:24>(v3143)
  t515 = extract<23:16>(v3143)
  t516 = extract<15:8>(v3143)
  t517 = extract<63:56>(v3204)
  t518 = extract<55:48>(v3204)
  t519 = extract<47:40>(v3204)
  t520 = extract<39:32>(v3204)
  t521 = extract<31:24>(v2818)
  t522 = extract<23:16>(v2818)
  t523 = extract<15:8>(v2818)
  t524 = extract<63:56>(v3907)
  t525 = extract<55:48>(v3907)
  t526 = extract<47:40>(v3907)
  t527 = extract<39:32>(v3907)
  t528 = extract<31:24>(v3907)
  t529 = extract<23:16>(v3907)
  t530 = extract<15:8>(v3907)
  t531 = extract<63:56>((v3143 + v3907))
  t532 = extract<55:48>((v3143 + v3907))
  t533 = extract<47:40>((v3143 + v3907))
  t534 = extract<39:32>((v3143 + v3907))
  t535 = extract<31:24>((v3143 + v3907))
  t536 = extract<23:16>((v3143 + v3907))
  t537 = extract<15:8>((v3143 + v3907))
  t538 = (v3962 - v3951)
  t539 = (extract<31:0>(v3978) + zext<?>(v3987))
  t540 = (v4288 - v3951)
  t541 = (extract<31:0>(v3978) + zext<?>(v4340))
  t542 = (0x7c038428 & extract<31:0>(v4435))
  t543 = extract<31:0>((v4032 + v4435))
  t544 = (v4449 - v4441)
  t545 = (v4456 - v4441)
  t546 = (v4449 & 0x7fff)
  t547 = (v4465 & 0x7fff)
  t548 = extract<31:0>(v4452)
  t549 = extract<63:56>(v4452)
  t550 = extract<55:48>(v4452)
  t551 = extract<47:40>(v4452)
  t552 = extract<39:32>(v4452)
  t553 = extract<31:24>(v4452)
  t554 = extract<23:16>(v4452)
  t555 = extract<15:8>(v4452)
  t556 = (v4534 >> 0xf)
  t557 = (0xf807 + v4550)
  t558 = (v4441 >> 0xe)
  t559 = (0x428 - extract<15:0>(v4500))
  t560 = (extract<15:0>(v4508) - extract<15:0>(v4500))
  t561 = (v4558 + extract<31:0>(v4592))
  t562 = (v4611 & 0x7fff)
  t563 = (v4611 - v4569)
  t564 = (v4630 - extract<31:0>(v4609))
  t565 = (0x7fff & v4639)
  t566 = (v4639 << 0xf)
  t567 = (v4656 | v4508)
  t568 = extract<31:0>(v4537)
  t569 = (v4679 >> 0x1e)
  t570 = (v4441 >> 0x1d)
  t571 = (0x7807 - extract<15:0>(v4622))
  t572 = (v4550 + extract<31:0>(v4592))
  t573 = (v4708 & 0x7fff)
  t574 = (extract<15:0>(v4648) - extract<15:0>(v4622))
  t575 = (v4569 + extract<31:0>(v4609))
  t576 = -(v4750)
  t577 = (v4759 & 0x7fff)
  t578 = (((extract<7:0>(v4682) + 0x1) + (((((~(v4586) & ~(v4590)) == 1) ? 0x1 : 0x0) & ((v4722 == 1) ? 0x1 : 0x0)) | (((~(v4700) & ~(v4704)) == 1) ? 0x1 : 0x0))) - ((((((~(v4603) & ~(v4607)) == 1) ? 0x1 : 0x0) & ((v4773 == 1) ? 0x1 : 0x0)) | (((~(v4742) & ~(v4746)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v4690)))
  t579 = zext<?>(v4823)
  t580 = (v4824 << 0x1e)
  t581 = (v4664 & 0x3fffffff)
  t582 = (v4835 | v4827)
  t583 = (0x2d9e86d7 - v4843)
  t584 = (v4862 + 0x5e56d554)
  t585 = extract<31:0>(v4959)
  t586 = extract<31:0>(v5033)
  t587 = extract<31:0>(v5136)
  t588 = extract<31:24>(v4843)
  t589 = extract<23:16>(v4843)
  t590 = extract<15:8>(v4843)
  t591 = extract<63:56>(v5018)
  t592 = extract<55:48>(v5018)
  t593 = extract<47:40>(v5018)
  t594 = extract<39:32>(v5018)
  t595 = extract<31:24>(v5018)
  t596 = extract<23:16>(v5018)
  t597 = extract<15:8>(v5018)
  t598 = extract<31:0>(v5268)
  t599 = (v5307 - v5314)
  t600 = (extract<31:0>(v5346) & extract<31:0>(v5236))
  t601 = extract<63:56>(v5349)
  t602 = extract<55:48>(v5349)
  t603 = extract<47:40>(v5349)
  t604 = extract<39:32>(v5349)
  t605 = extract<31:24>(v5348)
  t606 = extract<23:16>(v5348)
  t607 = extract<15:8>(v5348)
  t608 = extract<63:56>(v5587)
  t609 = extract<55:48>(v5587)
  t610 = extract<47:40>(v5587)
  t611 = extract<39:32>(v5587)
  t612 = extract<31:24>(v5587)
  t613 = extract<23:16>(v5587)
  t614 = extract<15:8>(v5587)
  t615 = extract<63:56>(v5691)
  t616 = extract<55:48>(v5691)
  t617 = extract<47:40>(v5691)
  t618 = extract<39:32>(v5691)
  t619 = extract<31:24>(v5691)
  t620 = extract<23:16>(v5691)
  t621 = extract<15:8>(v5691)
  t622 = extract<31:0>(v5727)
  t623 = extract<63:56>(v5814)
  t624 = extract<55:48>(v5814)
  t625 = extract<47:40>(v5814)
  t626 = extract<39:32>(v5814)
  t627 = extract<31:24>(v5814)
  t628 = extract<23:16>(v5814)
  t629 = extract<15:8>(v5814)
  t630 = (0x1 & v5348)
  t631 = extract<63:56>(v6147)
  t632 = extract<55:48>(v6147)
  t633 = extract<47:40>(v6147)
  t634 = extract<39:32>(v6147)
  t635 = extract<31:24>(v6146)
  t636 = extract<23:16>(v6146)
  t637 = extract<15:8>(v6146)
  t638 = (extract<7:0>(v2818) & 0x1)
  t639 = zext<?>(v6668)
  t640 = extract<63:56>(v6670)
  t641 = extract<55:48>(v6670)
  t642 = extract<47:40>(v6670)
  t643 = extract<39:32>(v6670)
  t644 = extract<31:24>(v6669)
  t645 = extract<23:16>(v6669)
  t646 = extract<15:8>(v6669)
  t647 = extract<63:56>(v6697)
  t648 = extract<55:48>(v6697)
  t649 = extract<47:40>(v6697)
  t650 = extract<39:32>(v6697)
  t651 = extract<31:24>(v6697)
  t652 = extract<23:16>(v6697)
  t653 = extract<15:8>(v6697)
  t654 = extract<63:56>(v6960)
  t655 = extract<55:48>(v6960)
  t656 = extract<47:40>(v6960)
  t657 = extract<39:32>(v6960)
  t658 = extract<31:24>(v6960)
  t659 = extract<23:16>(v6960)
  t660 = extract<15:8>(v6960)
  t661 = extract<63:56>(v7224)
  t662 = extract<55:48>(v7224)
  t663 = extract<47:40>(v7224)
  t664 = extract<39:32>(v7224)
  t665 = extract<31:24>(v7224)
  t666 = extract<23:16>(v7224)
  t667 = extract<15:8>(v7224)
  t668 = extract<63:56>(v7378)
  t669 = extract<55:48>(v7378)
  t670 = extract<47:40>(v7378)
  t671 = extract<39:32>(v7378)
  t672 = extract<63:56>(v7462)
  t673 = extract<55:48>(v7462)
  t674 = extract<47:40>(v7462)
  t675 = extract<39:32>(v7462)
  t676 = extract<31:24>(v7462)
  t677 = extract<23:16>(v7462)
  t678 = extract<15:8>(v7462)
  t679 = extract<63:56>(v7647)
  t680 = extract<55:48>(v7647)
  t681 = extract<47:40>(v7647)
  t682 = extract<39:32>(v7647)
  t683 = extract<31:24>(v7647)
  t684 = extract<23:16>(v7647)
  t685 = extract<15:8>(v7647)
  t686 = extract<31:0>(v7717)
  t687 = extract<31:0>(v7787)
  t688 = (extract<31:0>(v7711) ^ extract<31:0>(v7740))
  t689 = (0x5d48aeab * v7817)
  t690 = (extract<31:0>(v7796) ^ extract<31:0>(v7810))
  t691 = (0x72453b3b * v7830)
  t692 = (v7838 ^ v7825)
  t693 = (v7843 ^ 0xfd2eabbb)
  t694 = (v7843 ^ 0xb133fbcd)
  t695 = (v7863 + 0x5d9f6cef)
  t696 = (v7871 * extract<31:0>(v4452))
  t697 = (v7853 + v7880)
  t698 = (v7885 + 0x57c47f31)
  t699 = ((extract<7:0>(v7843) ^ 0x69) + 0x29)
  t700 = zext<?>(v7918)
  t701 = (v7919 & 0x1f)
  t702 = (0x30feec0 - v7924)
  t703 = (v7894 << (zext<?>(v7918) & 0x1f))
  t704 = (v7894 >> (zext<32>(extract<7:0>(v7934)) & 0x1f))
  t705 = (v7955 | v7945)
  t706 = extract<31:0>(v7979)
  t707 = (v7989 & 0x3fffff)
  t708 = extract<31:0>(v8060)
  t709 = -(v8025)
  t710 = (v8067 + extract<31:0>(v8093))
  t711 = (v8112 & 0x3fffff)
  t712 = (v8112 - v8070)
  t713 = (v8131 - extract<31:0>(v8110))
  t714 = (0x3fffff & v8140)
  t715 = extract<31:0>(v8171)
  t716 = -(v8123)
  t717 = (extract<31:0>(v8060) + extract<31:0>(v8093))
  t718 = (v8212 & 0x3fffff)
  t719 = (extract<31:0>(v8235) & extract<31:0>(v8093))
  t720 = (v8237 | extract<31:0>(v8210))
  t721 = (v8149 - v8123)
  t722 = extract<63:56>(v8270)
  t723 = extract<55:48>(v8270)
  t724 = extract<47:40>(v8270)
  t725 = extract<39:32>(v8270)
  t726 = extract<31:24>(v8270)
  t727 = extract<23:16>(v8270)
  t728 = extract<15:8>(v8270)
  t729 = extract<63:56>(v8283)
  t730 = extract<55:48>(v8283)
  t731 = extract<47:40>(v8283)
  t732 = extract<39:32>(v8283)
  t733 = extract<31:24>(v8283)
  t734 = extract<23:16>(v8283)
  t735 = extract<15:8>(v8283)
  t736 = extract<63:56>(v8296)
  t737 = extract<55:48>(v8296)
  t738 = extract<47:40>(v8296)
  t739 = extract<39:32>(v8296)
  t740 = extract<31:24>(v8296)
  t741 = extract<23:16>(v8296)
  t742 = extract<15:8>(v8296)
  t743 = (v8070 + extract<31:0>(v8110))
  t744 = -(v8324)
  t745 = (v8333 & 0x3fffff)
  t746 = (extract<31:0>(v8356) & extract<31:0>(v8110))
  t747 = (v8358 | extract<31:0>(v8322))
  t748 = (v8366 + v8187)
  t749 = (v8383 + v8245)
  t750 = (v8392 - v8374)
  t751 = extract<63:56>(v8524)
  t752 = extract<55:48>(v8524)
  t753 = extract<47:40>(v8524)
  t754 = extract<39:32>(v8524)
  t755 = extract<31:24>(v8524)
  t756 = extract<23:16>(v8524)
  t757 = extract<15:8>(v8524)
  t758 = extract<63:56>(v8675)
  t759 = extract<55:48>(v8675)
  t760 = extract<47:40>(v8675)
  t761 = extract<39:32>(v8675)
  t762 = extract<31:24>(v8675)
  t763 = extract<23:16>(v8675)
  t764 = extract<15:8>(v8675)
  t765 = (0x40d65c0d * extract<31:0>(v8763))
  t766 = extract<31:0>((v8739 + v8766))
  t767 = (v8770 + 0x7ffa8c77)
  t768 = (v8773 << 0x3)
  t769 = extract<63:56>(v8731)
  t770 = extract<55:48>(v8731)
  t771 = extract<47:40>(v8731)
  t772 = extract<39:32>(v8731)
  t773 = extract<31:24>(v8731)
  t774 = extract<23:16>(v8731)
  t775 = extract<15:8>(v8731)
  t776 = (v8773 >> 0x1d)
  t777 = (v8820 | v8801)
  t778 = extract<63:56>(v9000)
  t779 = extract<55:48>(v9000)
  t780 = extract<47:40>(v9000)
  t781 = extract<39:32>(v9000)
  t782 = extract<31:24>(v9000)
  t783 = extract<23:16>(v9000)
  t784 = extract<15:8>(v9000)
  t785 = extract<63:56>(v9141)
  t786 = extract<55:48>(v9141)
  t787 = extract<47:40>(v9141)
  t788 = extract<39:32>(v9141)
  t789 = extract<31:24>(v9141)
  t790 = extract<23:16>(v9141)
  t791 = extract<15:8>(v9141)
  t792 = extract<63:56>(v9380)
  t793 = extract<55:48>(v9380)
  t794 = extract<47:40>(v9380)
  t795 = extract<39:32>(v9380)
  t796 = extract<31:24>(v9380)
  t797 = extract<23:16>(v9380)
  t798 = extract<15:8>(v9380)
  t799 = extract<63:56>(v9388)
  t800 = extract<55:48>(v9388)
  t801 = extract<47:40>(v9388)
  t802 = extract<39:32>(v9388)
  t803 = extract<31:24>(v9388)
  t804 = extract<23:16>(v9388)
  t805 = extract<15:8>(v9388)
  t806 = extract<63:56>(v9420)
  t807 = extract<55:48>(v9420)
  t808 = extract<47:40>(v9420)
  t809 = extract<39:32>(v9420)
  t810 = extract<31:24>(v9420)
  t811 = extract<23:16>(v9420)
  t812 = extract<15:8>(v9420)
  t813 = extract<63:56>(v9418)
  t814 = extract<55:48>(v9418)
  t815 = extract<47:40>(v9418)
  t816 = extract<39:32>(v9418)
  t817 = extract<31:24>(v9418)
  t818 = extract<23:16>(v9418)
  t819 = extract<15:8>(v9418)
  t820 = extract<63:56>(v9502)
  t821 = extract<55:48>(v9502)
  t822 = extract<47:40>(v9502)
  t823 = extract<39:32>(v9502)
  t824 = extract<31:24>(v9502)
  t825 = extract<23:16>(v9502)
  t826 = extract<15:8>(v9502)
  t827 = extract<63:56>(v9539)
  t828 = extract<55:48>(v9539)
  t829 = extract<47:40>(v9539)
  t830 = extract<39:32>(v9539)
  t831 = extract<31:24>(v9539)
  t832 = extract<23:16>(v9539)
  t833 = extract<15:8>(v9539)
  t834 = extract<63:56>(v9552)
  t835 = extract<55:48>(v9552)
  t836 = extract<47:40>(v9552)
  t837 = extract<39:32>(v9552)
  t838 = extract<31:24>(v9552)
  t839 = extract<23:16>(v9552)
  t840 = extract<15:8>(v9552)
  t841 = (v9757 & v9742)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1410ea2a6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14289030b: mov rbp, rsp
    rbp = v2770;

    // 0x142890315: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14289031d: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x142890329: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x14289033e: shr eax, 0x1f
    rax = t1;

    // 0x142890341: mov rcx, rax
    rcx = v2819;

    // 0x14289035f: imul rax, rcx
    rax = t2;

    // 0x142890363: mov r13, rcx
    r13 = v2826;

    // 0x1428903b6: sub rsi, rax
    rsi = t3;

    // 0x1428903bc: add rdx, rax
    rdx = t4;

    // 0x1428903bf: or r15, r11
    r15 = v2873;

    // 0x1428903c6: add rdx, rsi
    rdx = v2969;

    // 0x1428903d2: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1428903dd: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1428903e6: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x1428903fb: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x142890407: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x142890413: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x142890422: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x142890431: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x142890440: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x14289044f: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x142890457: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x142890466: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x14289049e: mov rax, rbx
    rax = v2830;

    // 0x1428904a1: imul r8, r13
    r8 = t5;

    // 0x1428904a5: mov rbx, r13
    rbx = v2854;

    // 0x1428904ab: sub rdi, r8
    rdi = t6;

    // 0x1428904ae: mov r13, r9
    r13 = v2792;

    // 0x1428904b4: add rdx, r8
    rdx = t7;

    // 0x1428904bb: add rdx, rdi
    rdx = v3232;

    // 0x1428904cc: mov rdx, r9
    rdx = v2792;

    // 0x1428904fe: mov r10, r9
    r10 = v3275;

    // 0x142890557: mov rdi, rax
    rdi = v3198;

    // 0x14289057e: imul r9, rbx
    r9 = t8;

    // 0x142890582: add rdi, r9
    rdi = t9;

    // 0x142890585: imul rdi, qword ptr [rbp - 0x18]
    rdi = v3471;

    // 0x14289059a: sub r8, rdi
    r8 = t10;

    // 0x1428905a7: add r9, r8
    r9 = t11;

    // 0x1428905b7: sub rsi, r8
    rsi = t12;

    // 0x1428905c4: add r10, rsi
    r10 = t13;

    // 0x1428905dc: add rsi, r10
    rsi = v3566;

    // 0x1428905e6: add rdi, r8
    rdi = t14;

    // 0x14289060f: imul r8, rbx
    r8 = t15;

    // 0x142890616: sub rdi, r8
    rdi = t16;

    // 0x142890620: add rsi, r8
    rsi = t17;

    // 0x142890623: add rsi, rdi
    rsi = v3656;

    // 0x142890648: mov r11, qword ptr [rbp - 0x98]
    r11 = v3076;

    // 0x142890652: mov rax, r8
    rax = v3706;

    // 0x142890679: mov r12, r11
    r12 = v3704;

    // 0x142890696: imul rdi, rbx
    rdi = t18;

    // 0x14289069a: mov r15, rbx
    r15 = v3204;

    // 0x1428906a1: add r9, rdi
    r9 = t19;

    // 0x1428906a4: mov r10, qword ptr [rbp - 0x18]
    r10 = v2892;

    // 0x1428906a8: imul r9, r10
    r9 = v3818;

    // 0x1428906ac: mov rsi, rcx
    rsi = v2937;

    // 0x1428906b2: sub rsi, r9
    rsi = t20;

    // 0x1428906bf: add rdi, rsi
    rdi = t21;

    // 0x1428906c5: add rax, r9
    rax = t22;

    // 0x1428906cd: add rax, rdi
    rax = v3868;

    // 0x1428906ef: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3011;

    // 0x1428906f3: sub rax, rsi
    rax = t23;

    // 0x14289070b: imul rax, rsi
    rax = t24;

    // 0x142890719: and rdi, rax
    rdi = t25;

    // 0x14289071c: lea rsi, [r9 + rax]
    rsi = v3945;

    // 0x14289072a: and rsi, r11
    rsi = t26;

    // 0x142890731: mov r11, rax
    r11 = v3945;

    // 0x142890734: shr r11, 0x22
    r11 = t27;

    // 0x14289073b: adc r9d, r11d
    r9 = t28;

    // 0x14289073e: shl r9, 0x22
    r9 = t29;

    // 0x142890742: or r9, rsi
    r9 = t30;

    // 0x14289074c: sub rsi, r9
    rsi = t31;

    // 0x14289074f: imul rsi, r10
    rsi = v4018;

    // 0x142890753: mov r13, r10
    r13 = v3826;

    // 0x142890797: imul rbx, r15
    rbx = t32;

    // 0x14289079b: add r8, rbx
    r8 = t33;

    // 0x14289079e: imul r8, r13
    r8 = v4100;

    // 0x1428907a2: mov rbx, r13
    rbx = v4030;

    // 0x1428907a8: sub rcx, r8
    rcx = t34;

    // 0x1428907b5: add r9, rcx
    r9 = t35;

    // 0x1428907b8: mov r15, qword ptr [rbp - 0x10]
    r15 = v3222;

    // 0x1428907bf: add rsi, r8
    rsi = t36;

    // 0x1428907c2: mov r13, qword ptr [rbp - 8]
    r13 = v2873;

    // 0x1428907ca: add rsi, r9
    rsi = v4150;

    // 0x14289083d: add rax, r8
    rax = v3945;

    // 0x14289084a: and rax, rcx
    rax = t37;

    // 0x142890851: mov rsi, r13
    rsi = v4158;

    // 0x142890857: mov r12, r14
    r12 = v2807;

    // 0x142890871: adc r8d, r11d
    r8 = t38;

    // 0x142890874: mov r14, r9
    r14 = v4231;

    // 0x14289087b: shl r8, 0x22
    r8 = t39;

    // 0x14289087f: or r8, rax
    r8 = t40;

    // 0x142890882: sub r14, r8
    r14 = t41;

    // 0x142890885: imul r14, rbx
    r14 = v4378;

    // 0x142890899: sub rax, r8
    rax = t42;

    // 0x14289089c: sub rax, r14
    rax = t43;

    // 0x1428908a9: add rcx, rax
    rcx = t44;

    // 0x1428908b6: imul rax, qword ptr [rbp - 0xc8]
    rax = t45;

    // 0x1428908c1: and edi, eax
    rdi = t46;

    // 0x1428908c3: lea r13d, [r10 + rax]
    r13 = t47;

    // 0x1428908c7: mov r11, rax
    r11 = v4435;

    // 0x1428908ca: mov edx, r13d
    rdx = t47;

    // 0x1428908cd: sub r13d, edi
    r13 = t48;

    // 0x1428908d0: sub r13d, edi
    r13 = t49;

    // 0x1428908e7: and edx, r15d
    rdx = t50;

    // 0x1428908ea: and r13d, r15d
    r13 = t51;

    // 0x1428908f8: mov eax, r11d
    rax = t52;

    // 0x1428908fb: mov rbx, r11
    rbx = v4452;

    // 0x142890905: shr eax, 0xf
    rax = t53;

    // 0x142890908: add ecx, eax
    rcx = t54;

    // 0x14289090a: mov r12d, edi
    r12 = t46;

    // 0x14289090d: shr r12d, 0xe
    r12 = t55;

    // 0x142890918: seta r11b
    r11 = t56;

    // 0x142890923: seta r9b
    r9 = t57;

    // 0x142890927: add ecx, r11d
    rcx = t58;

    // 0x14289092a: mov edx, ecx
    rdx = t58;

    // 0x14289092c: and edx, r15d
    rdx = t59;

    // 0x14289092f: sub ecx, r12d
    rcx = t60;

    // 0x142890932: sub ecx, r9d
    rcx = t61;

    // 0x142890935: and r15d, ecx
    r15 = t62;

    // 0x142890938: shl ecx, 0xf
    rcx = t63;

    // 0x14289093b: or ecx, r13d
    rcx = t64;

    // 0x142890942: mov r13d, ebx
    r13 = t65;

    // 0x142890945: shr r13d, 0x1e
    r13 = t66;

    // 0x142890949: shr edi, 0x1d
    rdi = t67;

    // 0x14289094f: seta sil
    rsi = t68;

    // 0x142890953: add eax, r11d
    rax = t69;

    // 0x14289095b: sete al
    rax = t70;

    // 0x14289095e: and r11b, al
    r11 = t71;

    // 0x142890961: or r11b, sil
    r11 = t72;

    // 0x142890968: seta al
    rax = t73;

    // 0x14289096b: add r12d, r9d
    r12 = t74;

    // 0x14289096e: neg r12d
    r12 = t75;

    // 0x142890978: sete dl
    rdx = t76;

    // 0x14289097b: and r9b, dl
    r9 = t77;

    // 0x14289097e: or r9b, al
    r9 = t78;

    // 0x142890981: add r9b, dil
    r9 = t79;

    // 0x142890984: add r13b, r10b
    r13 = t80;

    // 0x142890987: add r13b, r11b
    r13 = t81;

    // 0x14289098a: sub r13b, r9b
    r13 = t82;

    // 0x14289098d: movzx eax, r13b
    rax = t83;

    // 0x142890991: shl eax, 0x1e
    rax = t84;

    // 0x142890994: and ecx, 0x3fffffff
    rcx = t85;

    // 0x14289099a: or ecx, eax
    rcx = t86;

    // 0x14289099c: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2807;

    // 0x1428909a7: sub eax, ecx
    rax = t87;

    // 0x1428909a9: add eax, 0x5e56d554
    rax = t88;

    // 0x1428909b2: add eax, ecx
    rax = t86;

    // 0x1428909c1: mov r10, rdx
    r10 = v4851;

    // 0x1428909c4: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3222;

    // 0x1428909e3: imul rcx, qword ptr [rbp - 0x28]
    rcx = t89;

    // 0x1428909f2: mov r9, rcx
    r9 = v4936;

    // 0x1428909f5: mov rdx, rcx
    rdx = v4936;

    // 0x1428909f8: xor r9, rbx
    r9 = t90;

    // 0x1428909fb: imul r9, rbx
    r9 = t91;

    // 0x1428909ff: mov rdi, r9
    rdi = v4953;

    // 0x142890a02: shr rdi, 0x3c
    rdi = t92;

    // 0x142890a17: mov r11, r9
    r11 = v4953;

    // 0x142890a1d: shr r11, cl
    r11 = v4983;

    // 0x142890a20: mov ecx, edi
    rcx = t93;

    // 0x142890a22: shr r11, cl
    r11 = t94;

    // 0x142890a3c: mov rdi, rdx
    rdi = v4944;

    // 0x142890a3f: mov r15, rdx
    r15 = v4944;

    // 0x142890a42: xor rdi, rsi
    rdi = t95;

    // 0x142890a45: imul rdi, rsi
    rdi = t96;

    // 0x142890a49: mov rdx, rdi
    rdx = v5027;

    // 0x142890a4c: shr rdx, 0x3c
    rdx = t97;

    // 0x142890a50: mov r10, rdi
    r10 = v5027;

    // 0x142890a56: shr r10, cl
    r10 = v5040;

    // 0x142890a59: mov ecx, edx
    rcx = t98;

    // 0x142890a5b: shr r10, cl
    r10 = t99;

    // 0x142890a5e: xor r11, r9
    r11 = t100;

    // 0x142890a61: imul r11, rbx
    r11 = t101;

    // 0x142890a65: xor r10, rdi
    r10 = t102;

    // 0x142890a68: imul r10, rsi
    r10 = t103;

    // 0x142890a6c: xor r10, r11
    r10 = t104;

    // 0x142890a7b: xor rdx, r10
    rdx = t105;

    // 0x142890a7e: setne cl
    rcx = t106;

    // 0x142890a92: mov r9, r15
    r9 = v5018;

    // 0x142890a95: xor r9, rsi
    r9 = t107;

    // 0x142890a98: imul r9, rsi
    r9 = t108;

    // 0x142890a9c: mov rdi, r9
    rdi = v5130;

    // 0x142890a9f: shr rdi, 0x3c
    rdi = t109;

    // 0x142890aa3: mov r10, r9
    r10 = v5130;

    // 0x142890aa9: shr r10, cl
    r10 = v5143;

    // 0x142890aac: mov ecx, edi
    rcx = t110;

    // 0x142890aae: shr r10, cl
    r10 = t111;

    // 0x142890ab1: lea rcx, [r14 + r8]
    rcx = t112;

    // 0x142890ab5: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4474;

    // 0x142890abc: xor r10, r9
    r10 = t113;

    // 0x142890abf: imul r10, rsi
    r10 = t114;

    // 0x142890ac3: xor r10, r11
    r10 = t115;

    // 0x142890ad2: xor rcx, r10
    rcx = t116;

    // 0x142890ad5: setne al
    rax = t117;

    // 0x142890ade: or rcx, rdx
    rcx = t118;

    // 0x142890ae1: sete al
    rax = t119;

    // 0x142890aee: mov rsi, r15
    rsi = v5018;

    // 0x142890af1: mov r9, r15
    r9 = v5018;

    // 0x142890afb: xor rsi, rdx
    rsi = t120;

    // 0x142890afe: imul rsi, rdx
    rsi = t121;

    // 0x142890b02: mov rdi, rsi
    rdi = v5262;

    // 0x142890b05: shr rdi, 0x3c
    rdi = t122;

    // 0x142890b09: mov r8, rsi
    r8 = v5262;

    // 0x142890b0f: shr r8, cl
    r8 = v5275;

    // 0x142890b12: mov ecx, edi
    rcx = t123;

    // 0x142890b14: shr r8, cl
    r8 = t124;

    // 0x142890b17: xor r8, rsi
    r8 = t125;

    // 0x142890b1a: imul r8, rdx
    r8 = t126;

    // 0x142890b1e: xor r8, r11
    r8 = t127;

    // 0x142890b30: setne sil
    rsi = t128;

    // 0x142890b40: sete cl
    rcx = t129;

    // 0x142890b43: and ecx, eax
    rcx = t130;

    // 0x142890b45: imul r12, rcx
    r12 = t131;

    // 0x142890b49: mov r15, rcx
    r15 = v5349;

    // 0x142890b57: mov rax, rsi
    rax = v5373;

    // 0x142890b64: sub rax, r12
    rax = t132;

    // 0x142890b67: add r12, r8
    r12 = t133;

    // 0x142890b6a: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2892;

    // 0x142890b6e: imul rax, rdx
    rax = v5387;

    // 0x142890b88: mov rax, qword ptr [rbp - 0x40]
    rax = v2794;

    // 0x142890b8c: sub rax, rsi
    rax = t134;

    // 0x142890b8f: mov rdi, qword ptr [rbp - 8]
    rdi = v2873;

    // 0x142890b97: mov r14, qword ptr [rax + rsi]
    r14 = v5411;

    // 0x142890ba5: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2807;

    // 0x142890bac: mov r12, qword ptr [rbp - 0x10]
    r12 = v4907;

    // 0x142890bcd: mov r10, qword ptr [rbp - 0x68]
    r10 = v3198;

    // 0x142890be1: imul rsi, qword ptr [rbp - 0x20]
    rsi = t135;

    // 0x142890be9: add rcx, rsi
    rcx = t136;

    // 0x142890bec: imul rax, r15
    rax = t137;

    // 0x142890bf0: sub rcx, rax
    rcx = t138;

    // 0x142890bfd: add rsi, rcx
    rsi = t139;

    // 0x142890c10: mov r10, r8
    r10 = v5377;

    // 0x142890c13: add r10, rax
    r10 = t140;

    // 0x142890c16: sub rcx, rax
    rcx = t141;

    // 0x142890c19: mov r8, rdx
    r8 = v5403;

    // 0x142890c1c: imul rsi, rdx
    rsi = v5538;

    // 0x142890c20: add r10, rsi
    r10 = t142;

    // 0x142890c27: sub rcx, rsi
    rcx = t143;

    // 0x142890c34: add rdx, rcx
    rdx = t144;

    // 0x142890c44: mov r12, rbx
    r12 = v5446;

    // 0x142890c47: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3076;

    // 0x142890c4e: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3063;

    // 0x142890c52: sub rcx, rsi
    rcx = t145;

    // 0x142890c55: add rcx, rax
    rcx = t146;

    // 0x142890c62: add rax, rcx
    rax = t147;

    // 0x142890c65: imul rax, r8
    rax = v5657;

    // 0x142890c69: add rax, rsi
    rax = t148;

    // 0x142890c6c: sub r14, rax
    r14 = t149;

    // 0x142890c73: mov r15, rdi
    r15 = v5436;

    // 0x142890c76: add r14, rax
    r14 = v5669;

    // 0x142890c8a: mov rsi, r9
    rsi = v5242;

    // 0x142890c8d: xor rsi, rax
    rsi = t150;

    // 0x142890c90: imul rsi, rax
    rsi = t151;

    // 0x142890c94: mov rdi, rsi
    rdi = v5721;

    // 0x142890c97: shr rdi, 0x3c
    rdi = t152;

    // 0x142890c9b: mov r8, rsi
    r8 = v5721;

    // 0x142890ca1: shr r8, cl
    r8 = v5734;

    // 0x142890ca4: mov ecx, edi
    rcx = t153;

    // 0x142890ca6: shr r8, cl
    r8 = t154;

    // 0x142890ca9: xor r8, rsi
    r8 = t155;

    // 0x142890cac: imul r8, rax
    r8 = t156;

    // 0x142890cb0: mov r10, r8
    r10 = v5762;

    // 0x142890cbd: mov rax, qword ptr [rbp - 0xb8]
    rax = v4174;

    // 0x142890cc4: mov r9, rax
    r9 = v5770;

    // 0x142890cc7: xor r9, rsi
    r9 = v5768;

    // 0x142890cce: mov rdi, r9
    rdi = v5781;

    // 0x142890cd5: mov r8, r9
    r8 = v5781;

    // 0x142890cdb: shr r8, cl
    r8 = v5794;

    // 0x142890ce3: xor r10, r11
    r10 = t157;

    // 0x142890ce6: mov rbx, r10
    rbx = v5814;

    // 0x142890cf7: mov r11, rax
    r11 = v5770;

    // 0x142890cfa: mov r14, rax
    r14 = v5770;

    // 0x142890cfd: xor r11, r10
    r11 = v5834;

    // 0x142890d04: mov rdi, r11
    rdi = v5847;

    // 0x142890d0b: mov rax, r11
    rax = v5847;

    // 0x142890d11: shr rax, cl
    rax = v5860;

    // 0x142890d3c: add r10, rbx
    r10 = t158;

    // 0x142890d65: mov r9, r14
    r9 = v5838;

    // 0x142890d68: xor r9, r8
    r9 = v5963;

    // 0x142890d6f: mov rdi, r9
    rdi = v5974;

    // 0x142890d76: mov r11, r9
    r11 = v5974;

    // 0x142890d83: shr r11, cl
    r11 = v5987;

    // 0x142890dac: mov r11, r14
    r11 = v5838;

    // 0x142890daf: xor r11, r9
    r11 = v6041;

    // 0x142890db6: mov rdi, r11
    rdi = v6052;

    // 0x142890dbd: mov rbx, r11
    rbx = v6052;

    // 0x142890dc3: shr rbx, cl
    rbx = v6065;

    // 0x142890df4: and eax, dword ptr [rbp - 0x60]
    rax = t159;

    // 0x142890df7: mov r11, rax
    r11 = v6147;

    // 0x142890e08: mov r9, qword ptr [rbp - 0x90]
    r9 = v3102;

    // 0x142890e0f: mov rsi, r9
    rsi = v6169;

    // 0x142890e12: xor rsi, rax
    rsi = v6167;

    // 0x142890e19: mov rdi, rsi
    rdi = v6180;

    // 0x142890e20: mov r14, r12
    r14 = v5633;

    // 0x142890e2c: mov rdx, rsi
    rdx = v6180;

    // 0x142890e4a: mov r8, r9
    r8 = v6169;

    // 0x142890e4d: mov r12, r9
    r12 = v6169;

    // 0x142890e50: xor r8, rsi
    r8 = v6243;

    // 0x142890e57: mov rdi, r8
    rdi = v6256;

    // 0x142890e5e: mov rax, r8
    rax = v6256;

    // 0x142890e8c: mov rsi, r9
    rsi = v6169;

    // 0x142890e8f: xor rsi, rdx
    rsi = v6316;

    // 0x142890e96: mov rdi, rsi
    rdi = v6327;

    // 0x142890e9d: mov r9, rsi
    r9 = v6327;

    // 0x142890ec1: imul r10, r11
    r10 = t160;

    // 0x142890ec8: mov r14, qword ptr [rbp - 0x18]
    r14 = v2892;

    // 0x142890edd: sub rsi, r10
    rsi = t161;

    // 0x142890ee0: imul rsi, rdx
    rsi = v6415;

    // 0x142890ef4: mov r9, r12
    r9 = v6247;

    // 0x142890ef7: xor r9, r8
    r9 = v6436;

    // 0x142890efe: mov rdi, r9
    rdi = v6447;

    // 0x142890f05: mov r11, r9
    r11 = v6447;

    // 0x142890f32: mov r11, rdi
    r11 = v6522;

    // 0x142890f3f: mov r9, r12
    r9 = v6247;

    // 0x142890f42: xor r9, r8
    r9 = v6526;

    // 0x142890f49: mov rdi, r9
    rdi = v6537;

    // 0x142890f50: mov r15, r9
    r15 = v6537;

    // 0x142890f75: add rsi, r10
    rsi = t162;

    // 0x142890f78: mov rax, r15
    rax = v6601;

    // 0x142890f7b: sub rax, rsi
    rax = t163;

    // 0x142890f88: add rdx, rax
    rdx = t164;

    // 0x142890f8f: add rdx, rsi
    rdx = v6619;

    // 0x142890f92: mov rax, qword ptr [rbp - 0x20]
    rax = v3204;

    // 0x142890f96: and al, r14b
    rax = t165;

    // 0x142890f99: movzx eax, al
    rax = t166;

    // 0x142890faa: sub rcx, rdx
    rcx = t167;

    // 0x142890fad: imul rcx, rax
    rcx = t168;

    // 0x142890fb1: mov rax, rcx
    rax = v6693;

    // 0x142890fbe: mov r8, r12
    r8 = v6247;

    // 0x142890fc1: xor r8, rsi
    r8 = v6699;

    // 0x142890fc8: mov rdi, r8
    rdi = v6710;

    // 0x142890fcf: mov rbx, r8
    rbx = v6710;

    // 0x142890ff2: sub r10, rdx
    r10 = t169;

    // 0x142890ff5: sub r10, rax
    r10 = t170;

    // 0x142891009: mov r8, r12
    r8 = v6247;

    // 0x14289100c: xor r8, rsi
    r8 = v6785;

    // 0x142891013: mov rdi, r8
    rdi = v6796;

    // 0x14289101a: mov r9, r8
    r9 = v6796;

    // 0x14289102f: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2998;

    // 0x142891036: lea r13, [rdx + rcx]
    r13 = t171;

    // 0x14289103a: add r13, rax
    r13 = t172;

    // 0x14289103d: mov rsi, qword ptr [rbp - 8]
    rsi = v2873;

    // 0x142891051: add r13, r10
    r13 = v6844;

    // 0x142891075: mov r11, r12
    r11 = v6247;

    // 0x142891078: xor r11, r9
    r11 = v6914;

    // 0x14289107f: mov rdi, r11
    rdi = v6925;

    // 0x142891086: mov r14, r11
    r14 = v6925;

    // 0x142891094: mov rax, qword ptr [rbp - 0x50]
    rax = v5587;

    // 0x142891098: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5691;

    // 0x14289109f: mov rdi, qword ptr [rbp - 0x100]
    rdi = v5902;

    // 0x1428910d5: mov r14, r12
    r14 = v6247;

    // 0x1428910d8: mov rax, r12
    rax = v6247;

    // 0x1428910db: xor r14, r11
    r14 = v7019;

    // 0x1428910e2: mov rdi, r14
    rdi = v7032;

    // 0x1428910e9: mov r12, r14
    r12 = v7032;

    // 0x14289111c: mov r11, rcx
    r11 = v7104;

    // 0x142891129: xor rax, r8
    rax = v7113;

    // 0x142891130: mov rdi, rax
    rdi = v7122;

    // 0x142891137: mov r14, rax
    r14 = v7122;

    // 0x142891153: mov rcx, r14
    rcx = v7166;

    // 0x142891156: sub rcx, rdx
    rcx = t173;

    // 0x142891159: sub rcx, qword ptr [rbp - 0xf8]
    rcx = t174;

    // 0x142891160: sub rcx, r10
    rcx = v7194;

    // 0x14289116d: add rax, rcx
    rax = t175;

    // 0x142891174: add rax, r13
    rax = v6880;

    // 0x142891185: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2807;

    // 0x14289118c: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3011;

    // 0x142891190: sub rcx, rdi
    rcx = t176;

    // 0x14289119d: add rax, rcx
    rax = t177;

    // 0x1428911a2: mov r8, rdx
    r8 = v7245;

    // 0x1428911ab: mov r14, qword ptr [rbp - 0x128]
    r14 = v3890;

    // 0x1428911b2: mov rdx, r14
    rdx = v7293;

    // 0x1428911b8: add rdx, qword ptr [rbp - 0x130]
    rdx = v3907;

    // 0x1428911bf: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6147;

    // 0x1428911c3: imul rax, rbx
    rax = t178;

    // 0x1428911c7: sub rdx, rax
    rdx = t179;

    // 0x1428911ca: imul rdx, qword ptr [rbp - 0x10]
    rdx = v7318;

    // 0x1428911cf: mov rcx, qword ptr [rbp - 0x48]
    rcx = t180;

    // 0x1428911d3: sub rcx, rax
    rcx = t181;

    // 0x1428911d6: add rax, rdx
    rax = t182;

    // 0x1428911d9: sub rcx, rdx
    rcx = t183;

    // 0x1428911dc: mov rdx, rcx
    rdx = v7348;

    // 0x1428911e9: sub rsi, rax
    rsi = t184;

    // 0x1428911ec: add rax, rdi
    rax = t185;

    // 0x1428911ef: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6572;

    // 0x1428911f3: or rdi, qword ptr [rbp - 0x18]
    rdi = v6670;

    // 0x1428911f7: mov rcx, rsi
    rcx = v7360;

    // 0x1428911fa: imul rcx, rdi
    rcx = t186;

    // 0x142891202: sub rdx, rcx
    rdx = t187;

    // 0x142891205: sub rsi, rcx
    rsi = t188;

    // 0x142891208: add rax, rcx
    rax = t189;

    // 0x14289120b: mov r9, qword ptr [rbp - 0x20]
    r9 = v6863;

    // 0x142891213: sub rsi, rdx
    rsi = v7410;

    // 0x142891216: add rax, rdx
    rax = v7418;

    // 0x142891223: add rcx, rax
    rcx = t190;

    // 0x14289122a: add rcx, rsi
    rcx = v7450;

    // 0x14289123e: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3024;

    // 0x142891242: sub rdx, rcx
    rdx = t191;

    // 0x14289124f: add rax, rdx
    rax = t192;

    // 0x14289125d: or rsi, qword ptr [rbp - 0x80]
    rsi = v2922;

    // 0x142891261: or rsi, rdi
    rsi = v7378;

    // 0x142891264: imul rsi, rax
    rsi = t193;

    // 0x142891285: sub rdx, rsi
    rdx = t194;

    // 0x142891292: add rdi, rdx
    rdi = t195;

    // 0x142891295: sub rax, rsi
    rax = t196;

    // 0x142891298: add rsi, rcx
    rsi = t197;

    // 0x14289129f: sub rax, rdi
    rax = v7586;

    // 0x1428912a2: add rsi, rdi
    rsi = v7594;

    // 0x1428912af: add rdx, rsi
    rdx = t198;

    // 0x1428912ba: add rdx, rax
    rdx = v7624;

    // 0x1428912c1: mov r15, r12
    r15 = v7552;

    // 0x1428912c4: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3037;

    // 0x1428912ce: or r11, r9
    r11 = v7426;

    // 0x1428912d1: mov r10, r11
    r10 = v7678;

    // 0x1428912e2: mov r9, qword ptr [rbp - 0x110]
    r9 = v5018;

    // 0x1428912e9: mov rdi, r9
    rdi = v7700;

    // 0x1428912ec: xor rdi, rax
    rdi = t199;

    // 0x1428912ef: imul rdi, rax
    rdi = t200;

    // 0x1428912f3: mov rsi, rdi
    rsi = v7711;

    // 0x1428912f6: shr rsi, 0x3c
    rsi = t201;

    // 0x1428912fa: mov r8, rdi
    r8 = v7711;

    // 0x142891307: shr r8, cl
    r8 = v7724;

    // 0x14289130a: mov ecx, esi
    rcx = t202;

    // 0x14289130c: shr r8, cl
    r8 = t203;

    // 0x142891313: add r15, rdx
    r15 = v7668;

    // 0x142891327: mov rcx, r9
    rcx = v7700;

    // 0x14289132a: xor rcx, rdx
    rcx = t204;

    // 0x14289132d: imul rcx, rdx
    rcx = t205;

    // 0x142891331: mov rsi, rcx
    rsi = v7781;

    // 0x142891334: shr rsi, 0x3c
    rsi = t206;

    // 0x142891338: mov r9, rcx
    r9 = v7781;

    // 0x14289133b: mov r10, rcx
    r10 = v7781;

    // 0x142891341: shr r9, cl
    r9 = v7794;

    // 0x142891344: mov ecx, esi
    rcx = t207;

    // 0x142891346: shr r9, cl
    r9 = t208;

    // 0x142891349: xor edi, r8d
    rdi = t209;

    // 0x14289134c: imul eax, edi
    rax = t210;

    // 0x14289134f: xor r10d, r9d
    r10 = t211;

    // 0x142891352: imul edx, r10d
    rdx = t212;

    // 0x142891356: xor edx, eax
    rdx = t213;

    // 0x142891358: mov eax, edx
    rax = t213;

    // 0x14289135a: xor eax, 0xfd2eabbb
    rax = t214;

    // 0x14289135f: mov ecx, edx
    rcx = t213;

    // 0x142891361: xor edx, 0xb133fbcd
    rdx = t215;

    // 0x142891367: add edx, 0x5d9f6cef
    rdx = t216;

    // 0x14289136d: imul edx, dword ptr [rbp - 0xc0]
    rdx = t217;

    // 0x142891374: add eax, edx
    rax = t218;

    // 0x142891376: add eax, 0x57c47f31
    rax = t219;

    // 0x14289137b: xor cl, 0x69
    rcx = t220;

    // 0x14289137e: add cl, 0x29
    rcx = t221;

    // 0x142891381: movzx ecx, cl
    rcx = t222;

    // 0x142891384: mov edx, ecx
    rdx = t222;

    // 0x142891386: and edx, 0x1f
    rdx = t223;

    // 0x14289138c: sub esi, edx
    rsi = t224;

    // 0x14289138e: mov edx, eax
    rdx = t219;

    // 0x142891390: shl edx, cl
    rdx = t225;

    // 0x142891392: mov ecx, esi
    rcx = t224;

    // 0x142891394: shr eax, cl
    rax = t226;

    // 0x142891396: or eax, edx
    rax = t227;

    // 0x1428913a2: imul r10, rax
    r10 = t228;

    // 0x1428913a9: mov r11, qword ptr [rbp - 0x150]
    r11 = v3050;

    // 0x1428913b0: or eax, r11d
    rax = t229;

    // 0x1428913b3: lea r9d, [r14 + r11]
    r9 = t230;

    // 0x1428913b7: mov edx, r9d
    rdx = t230;

    // 0x1428913bd: sub r10, qword ptr [rbp - 0xd0]
    r10 = t231;

    // 0x1428913c4: imul r10, rbx
    r10 = t232;

    // 0x1428913d4: and edx, r13d
    rdx = t233;

    // 0x1428913da: mov r15, r14
    r15 = v7293;

    // 0x1428913e7: mov rax, r11
    rax = v7979;

    // 0x1428913ea: shr rax, 0x16
    rax = t234;

    // 0x1428913ee: lea ebx, [r15 + rax]
    rbx = t235;

    // 0x1428913f2: or r15d, eax
    r15 = t236;

    // 0x1428913f9: seta sil
    rsi = t237;

    // 0x142891402: seta dil
    rdi = t238;

    // 0x142891406: add ebx, esi
    rbx = t239;

    // 0x142891408: mov edx, ebx
    rdx = t239;

    // 0x14289140a: and edx, r13d
    rdx = t240;

    // 0x14289140d: sub ebx, r15d
    rbx = t241;

    // 0x142891410: sub ebx, edi
    rbx = t242;

    // 0x142891412: and r13d, ebx
    r13 = t243;

    // 0x142891415: shl rbx, 0x16
    rbx = t244;

    // 0x142891419: or r9, rbx
    r9 = v8157;

    // 0x14289141c: shr r11, 0x2c
    r11 = t245;

    // 0x142891427: or ebx, r11d
    rbx = t246;

    // 0x14289142f: seta cl
    rcx = t247;

    // 0x142891432: add eax, esi
    rax = t248;

    // 0x14289143c: sete r8b
    r8 = t249;

    // 0x142891440: and r8d, esi
    r8 = t250;

    // 0x142891443: or r8d, ecx
    r8 = t251;

    // 0x14289144b: mov r13, qword ptr [rbp - 0x148]
    r13 = v2673;

    // 0x142891452: mov rdx, qword ptr [rbp - 8]
    rdx = v7224;

    // 0x14289145a: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7462;

    // 0x142891462: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7647;

    // 0x14289146a: mov rdx, qword ptr [rbp - 0x88]
    rdx = v7751;

    // 0x142891475: seta al
    rax = t252;

    // 0x142891478: add r15d, edi
    r15 = t253;

    // 0x14289147b: neg r15d
    r15 = t254;

    // 0x142891487: sete cl
    rcx = t255;

    // 0x14289148a: and ecx, edi
    rcx = t256;

    // 0x14289148c: or ecx, eax
    rcx = t257;

    // 0x14289148e: add ecx, ebx
    rcx = t258;

    // 0x142891490: add r14d, r11d
    r14 = t259;

    // 0x142891493: add r14d, r8d
    r14 = t260;

    // 0x142891496: sub r14d, ecx
    r14 = t261;

    // 0x1428914a3: and rcx, r9
    rcx = t262;

    // 0x1428914a6: shl r14, 0x2c
    r14 = t263;

    // 0x1428914aa: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3089;

    // 0x1428914b1: lea rax, [r10 + rsi]
    rax = t264;

    // 0x1428914b5: sub rcx, rax
    rcx = t265;

    // 0x1428914b8: add rcx, r14
    rcx = t266;

    // 0x1428914bb: mov rdx, r12
    rdx = v7552;

    // 0x1428914be: sub rdx, rsi
    rdx = t267;

    // 0x1428914c1: mov r9, qword ptr [rbp - 0x10]
    r9 = v6395;

    // 0x1428914c5: imul rcx, r9
    rcx = v8438;

    // 0x1428914c9: add rax, rcx
    rax = t268;

    // 0x1428914cc: sub rdx, r10
    rdx = t269;

    // 0x1428914cf: lea rsi, [r10 + rcx]
    rsi = t270;

    // 0x1428914d3: sub rdx, rcx
    rdx = t271;

    // 0x1428914d6: neg rsi
    rsi = t272;

    // 0x1428914d9: mov rbx, qword ptr [rbp - 0x28]
    rbx = v7378;

    // 0x1428914dd: imul rsi, rbx
    rsi = t273;

    // 0x1428914e1: add rax, rsi
    rax = t274;

    // 0x1428914e4: sub rdx, rsi
    rdx = t275;

    // 0x1428914e7: mov r8, qword ptr [rbp - 0x80]
    r8 = v7678;

    // 0x1428914ef: add rdx, rax
    rdx = v8502;

    // 0x142891503: add rax, qword ptr [rbp - 0x90]
    rax = v8543;

    // 0x14289150a: mov r11, qword ptr [rbp - 0x18]
    r11 = v6670;

    // 0x14289150e: mov rcx, r11
    rcx = v8553;

    // 0x142891511: or rcx, r9
    rcx = t276;

    // 0x142891514: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5209;

    // 0x142891518: or rdx, rcx
    rdx = t277;

    // 0x14289151b: mov rsi, qword ptr [rbp - 0x138]
    rsi = v5331;

    // 0x142891522: or rsi, qword ptr [rbp - 0x140]
    rsi = t278;

    // 0x142891529: or rsi, rdx
    rsi = t279;

    // 0x142891539: mov rdx, qword ptr [rbp - 0x120]
    rdx = v5950;

    // 0x142891542: mov rcx, rsi
    rcx = v8582;

    // 0x142891545: mov r10, qword ptr [rbp - 0x40]
    r10 = v6572;

    // 0x142891549: or rcx, r10
    rcx = v8615;

    // 0x14289154c: or rcx, rdx
    rcx = v8619;

    // 0x14289154f: mov rdi, rdx
    rdi = v8608;

    // 0x142891552: imul rcx, rax
    rcx = t280;

    // 0x142891556: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3369;

    // 0x14289155d: sub rdx, rcx
    rdx = t281;

    // 0x14289156a: add rax, rdx
    rax = t282;

    // 0x142891577: add rdx, rcx
    rdx = t283;

    // 0x14289157a: mov rcx, r8
    rcx = v8518;

    // 0x142891581: add rdx, rax
    rdx = v8661;

    // 0x14289158b: or rcx, r10
    rcx = v8617;

    // 0x14289158e: or rcx, rsi
    rcx = v8582;

    // 0x142891591: or rcx, rdi
    rcx = v8701;

    // 0x14289159e: imul rax, rcx
    rax = t284;

    // 0x1428915ac: add rdx, rax
    rdx = t285;

    // 0x1428915af: imul rdx, qword ptr [rbp - 0x160]
    rdx = t286;

    // 0x1428915b7: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2807;

    // 0x1428915d0: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4452;

    // 0x1428915d7: imul ecx, r8d
    rcx = t287;

    // 0x1428915db: lea esi, [rax + rcx]
    rsi = t288;

    // 0x1428915de: add esi, 0x7ffa8c77
    rsi = t289;

    // 0x1428915ec: mov rcx, rdi
    rcx = v8789;

    // 0x1428915ef: mov eax, esi
    rax = t289;

    // 0x1428915f1: shl eax, cl
    rax = t290;

    // 0x1428915fa: shr esi, 0x1d
    rsi = t291;

    // 0x1428915fd: or esi, eax
    rsi = t292;

    // 0x142891609: imul rcx, rsi
    rcx = t293;

    // 0x142891617: imul rax, rsi
    rax = t294;

    // 0x14289161b: mov rsi, r8
    rsi = v8763;

    // 0x14289161e: add rsi, rax
    rsi = t295;

    // 0x142891621: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6147;

    // 0x142891625: imul rsi, rdi
    rsi = t296;

    // 0x142891629: add r12, rax
    r12 = t297;

    // 0x14289162c: sub rax, rsi
    rax = t298;

    // 0x14289162f: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4174;

    // 0x142891636: add rdx, rax
    rdx = v8872;

    // 0x142891639: add rax, qword ptr [rbp - 0xc8]
    rax = t299;

    // 0x142891640: imul rdx, r9
    rdx = v8882;

    // 0x142891644: sub r12, rdx
    r12 = t300;

    // 0x142891647: sub r12, rsi
    r12 = t301;

    // 0x14289164a: add rsi, rcx
    rsi = t302;

    // 0x14289164d: sub rax, rdx
    rax = t303;

    // 0x142891650: add rsi, rdx
    rsi = t304;

    // 0x142891653: mov rcx, rbx
    rcx = v8496;

    // 0x142891656: imul rcx, rax
    rcx = t305;

    // 0x14289165a: sub r12, rcx
    r12 = t306;

    // 0x14289165d: sub rax, rcx
    rax = t307;

    // 0x142891660: add rsi, rcx
    rsi = t308;

    // 0x142891663: mov r14, qword ptr [rbp - 0x20]
    r14 = v6863;

    // 0x14289166b: sub rax, r12
    rax = v8956;

    // 0x14289166e: add rsi, r12
    rsi = v8964;

    // 0x142891671: mov rbx, qword ptr [rbp - 0x50]
    rbx = v7111;

    // 0x142891679: add rsi, rax
    rsi = v8986;

    // 0x14289168d: add rax, qword ptr [rbp - 0x68]
    rax = t309;

    // 0x142891691: imul rax, rdi
    rax = t310;

    // 0x142891695: mov rsi, rdi
    rsi = v8858;

    // 0x142891698: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6601;

    // 0x14289169c: sub rdx, rax
    rdx = t311;

    // 0x1428916a9: add rcx, rdx
    rcx = t312;

    // 0x1428916b0: add rcx, rax
    rcx = v9029;

    // 0x1428916bd: sub rax, rcx
    rax = t313;

    // 0x1428916c0: imul rax, r11
    rax = t314;

    // 0x1428916c4: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7166;

    // 0x1428916c8: sub rdx, rcx
    rdx = t315;

    // 0x1428916cb: sub rdx, rax
    rdx = t316;

    // 0x1428916ce: mov rdi, rdx
    rdi = v9091;

    // 0x1428916db: add rdx, rdi
    rdx = t317;

    // 0x1428916de: add rcx, qword ptr [rbp - 0xd8]
    rcx = t318;

    // 0x1428916e5: add rcx, rax
    rcx = t319;

    // 0x1428916f2: add rax, rcx
    rax = t320;

    // 0x1428916f9: add rax, rdx
    rax = v9129;

    // 0x14289170d: imul rax, rsi
    rax = t321;

    // 0x14289171b: imul rdx, rsi
    rdx = t322;

    // 0x142891729: add rcx, rdx
    rcx = t323;

    // 0x14289172c: imul rcx, r9
    rcx = v9174;

    // 0x142891730: sub rdx, rcx
    rdx = t324;

    // 0x14289173d: add rsi, rdx
    rsi = t325;

    // 0x142891744: sub rdx, rsi
    rdx = v9186;

    // 0x142891751: add rdi, rdx
    rdi = t326;

    // 0x142891754: imul rdi, r11
    rdi = t327;

    // 0x142891758: sub rdx, rdi
    rdx = t328;

    // 0x142891765: add r8, rdx
    r8 = t329;

    // 0x14289176c: sub rdx, r8
    rdx = v9230;

    // 0x142891779: add r9, rdx
    r9 = t330;

    // 0x142891780: add rax, qword ptr [rbp - 0x98]
    rax = t331;

    // 0x142891787: add rax, rcx
    rax = t332;

    // 0x14289178a: add rax, rsi
    rax = v9282;

    // 0x14289178d: add rax, rdi
    rax = t333;

    // 0x142891790: add rax, r8
    rax = v9298;

    // 0x142891793: add rax, r9
    rax = v9306;

    // 0x1428917a0: add rcx, rax
    rcx = t334;

    // 0x1428917a3: add rcx, qword ptr [rbp - 8]
    rcx = t335;

    // 0x1428917a7: mov r12, r13
    r12 = v8268;

    // 0x1428917b1: pop rbp
    rbp = v2057;

    // 0x14049f09b: mov rsp, r12
    rsp = v9340;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8283;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8296;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8309;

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
    r9 = v8524;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8675;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8731;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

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
    rdx = v9000;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9374;

    // 0x14014ff7b: mov rax, rcx
    rax = v9368;

    // 0x14014ff88: mov r10, rsi
    r10 = v9502;

    // 0x14014ff8b: imul r10, r8
    r10 = t336;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9510;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t337;

    // 0x14014ff96: mov rcx, r10
    rcx = v9510;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t338;

    // 0x14014ff9d: shr rbx, cl
    rbx = t339;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9424;

    // 0x14014ffa3: xor rbx, r10
    rbx = t340;

    // 0x14014ffa6: imul rbx, r8
    rbx = t341;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t342;

    // 0x14014ffad: shl rax, 0x30
    rax = t343;

    // 0x14014ffb1: or rax, r9
    rax = t344;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t345;

    // 0x14014ffc9: neg rcx
    rcx = t346;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t347;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t348;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t349;

    // 0x14014fff8: imul rdx, rbx
    rdx = t350;

    // 0x140150003: sub r9, rdx
    r9 = t351;

    // 0x140150006: mov rdx, rax
    rdx = v9566;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef90;

    // 0x140097d91: mov r9, rdx
    r9 = v9629;

    // 0x140097d94: mov rax, rcx
    rax = v9606;

    // 0x140097da1: mov r10, rcx
    r10 = v9606;

    // 0x140097da4: imul r10, rdx
    r10 = t352;

    // 0x140097da8: mov rsi, r10
    rsi = v9687;

    // 0x140097dab: shr rsi, 0x20
    rsi = t353;

    // 0x140097daf: mov rcx, r10
    rcx = v9687;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t354;

    // 0x140097db6: shr rsi, cl
    rsi = t355;

    // 0x140097db9: xor rsi, r10
    rsi = t356;

    // 0x140097dbc: imul rsi, rdx
    rsi = t357;

    // 0x140097dc0: xor rsi, rax
    rsi = t358;

    // 0x140097dcd: imul rax, rsi
    rax = t359;

    // 0x140097ddb: xor rcx, rax
    rcx = t360;

    // 0x140097de8: imul rax, rsi
    rax = t361;

    // 0x140097df6: xor r11, rax
    r11 = t362;

    // 0x140097e03: imul rax, rsi
    rax = t363;

    // 0x140097e11: xor rsi, rax
    rsi = t364;

    // 0x140097e14: mov r10, rcx
    r10 = v9742;

    // 0x140097e1c: mov rax, r10
    rax = v9779;

    // 0x140097e1f: mul r9
    rax = t365;
    rdx = t366;

    // 0x140097e22: div r8
    rax = t367;
    rdx = t368;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t369;
    *(uint8_t*)0x7fff001fee4e = t370;
    *(uint8_t*)0x7fff001fee4d = t371;
    *(uint8_t*)0x7fff001fee4c = t372;
    *(uint8_t*)0x7fff001fee4b = t373;
    *(uint8_t*)0x7fff001fee4a = t374;
    *(uint8_t*)0x7fff001fee49 = t375;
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
    *(uint8_t*)0x7fff001fee77 = t376;
    *(uint8_t*)0x7fff001fee76 = t377;
    *(uint8_t*)0x7fff001fee75 = t378;
    *(uint8_t*)0x7fff001fee74 = t379;
    *(uint8_t*)0x7fff001fee73 = t380;
    *(uint8_t*)0x7fff001fee72 = t381;
    *(uint8_t*)0x7fff001fee71 = t382;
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
    *(uint8_t*)0x7fff001fee97 = t383;
    *(uint8_t*)0x7fff001fee96 = t384;
    *(uint8_t*)0x7fff001fee95 = t385;
    *(uint8_t*)0x7fff001fee94 = t386;
    *(uint8_t*)0x7fff001fee93 = t387;
    *(uint8_t*)0x7fff001fee92 = t388;
    *(uint8_t*)0x7fff001fee91 = t389;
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
    *(uint8_t*)0x7fff001feecf = t390;
    *(uint8_t*)0x7fff001feece = t391;
    *(uint8_t*)0x7fff001feecd = t392;
    *(uint8_t*)0x7fff001feecc = t393;
    *(uint8_t*)0x7fff001feecb = t394;
    *(uint8_t*)0x7fff001feeca = t395;
    *(uint8_t*)0x7fff001feec9 = t396;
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
    *(uint8_t*)0x7fff001fee27 = t397;
    *(uint8_t*)0x7fff001fee26 = t398;
    *(uint8_t*)0x7fff001fee25 = t399;
    *(uint8_t*)0x7fff001fee24 = t400;
    *(uint8_t*)0x7fff001fee23 = t401;
    *(uint8_t*)0x7fff001fee22 = t402;
    *(uint8_t*)0x7fff001fee21 = t403;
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
    *(uint8_t*)0x7fff001fef2f = t404;
    *(uint8_t*)0x7fff001fef2e = t405;
    *(uint8_t*)0x7fff001fef2d = t406;
    *(uint8_t*)0x7fff001fef2c = t407;
    *(uint8_t*)0x7fff001fef2b = t408;
    *(uint8_t*)0x7fff001fef2a = t409;
    *(uint8_t*)0x7fff001fef29 = t410;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t411;
    *(uint8_t*)0x7fff001fef3e = t412;
    *(uint8_t*)0x7fff001fef3d = t413;
    *(uint8_t*)0x7fff001fef3c = t414;
    *(uint8_t*)0x7fff001fef3b = t415;
    *(uint8_t*)0x7fff001fef3a = t416;
    *(uint8_t*)0x7fff001fef39 = t417;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t418;
    *(uint8_t*)0x7fff001fef46 = t419;
    *(uint8_t*)0x7fff001fef45 = t420;
    *(uint8_t*)0x7fff001fef44 = t421;
    *(uint8_t*)0x7fff001fef43 = t422;
    *(uint8_t*)0x7fff001fef42 = t423;
    *(uint8_t*)0x7fff001fef41 = t424;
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
    *(uint8_t*)0x7fff001fef67 = t425;
    *(uint8_t*)0x7fff001fef66 = t426;
    *(uint8_t*)0x7fff001fef65 = t427;
    *(uint8_t*)0x7fff001fef64 = t428;
    *(uint8_t*)0x7fff001fef63 = t429;
    *(uint8_t*)0x7fff001fef62 = t430;
    *(uint8_t*)0x7fff001fef61 = t431;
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
    *(uint8_t*)0x7fff001fef97 = t432;
    *(uint8_t*)0x7fff001fef96 = t433;
    *(uint8_t*)0x7fff001fef95 = t434;
    *(uint8_t*)0x7fff001fef94 = t435;
    *(uint8_t*)0x7fff001fef93 = t436;
    *(uint8_t*)0x7fff001fef92 = t437;
    *(uint8_t*)0x7fff001fef91 = t438;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t439;
    *(uint8_t*)0x7fff001fef9e = t440;
    *(uint8_t*)0x7fff001fef9d = t441;
    *(uint8_t*)0x7fff001fef9c = t442;
    *(uint8_t*)0x7fff001fef9b = t443;
    *(uint8_t*)0x7fff001fef9a = t444;
    *(uint8_t*)0x7fff001fef99 = t445;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t446;
    *(uint8_t*)0x7fff001fefb6 = t447;
    *(uint8_t*)0x7fff001fefb5 = t448;
    *(uint8_t*)0x7fff001fefb4 = t449;
    *(uint8_t*)0x7fff001fefb3 = t450;
    *(uint8_t*)0x7fff001fefb2 = t451;
    *(uint8_t*)0x7fff001fefb1 = t452;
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

    // 0x14047bb18: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1410ea2b7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1410ea2c8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14289030a: push rbp
    *(uint8_t*)0x7fff001fee37 = t425;
    *(uint8_t*)0x7fff001fee36 = t426;
    *(uint8_t*)0x7fff001fee35 = t427;
    *(uint8_t*)0x7fff001fee34 = t428;
    *(uint8_t*)0x7fff001fee33 = t429;
    *(uint8_t*)0x7fff001fee32 = t430;
    *(uint8_t*)0x7fff001fee31 = t431;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142890325: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t453;
    *(uint8_t*)0x7fff001fedf6 = t454;
    *(uint8_t*)0x7fff001fedf5 = t455;
    *(uint8_t*)0x7fff001fedf4 = t456;
    *(uint8_t*)0x7fff001fedf3 = t457;
    *(uint8_t*)0x7fff001fedf2 = t458;
    *(uint8_t*)0x7fff001fedf1 = t459;
    *(uint64_t*)0x7fff001fedf0 = v2794;

    // 0x14289033e: shr eax, 0x1f
    *(bytes<0>*)<sym> = t460;

    // 0x142890373: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe1c73f274a838e76;

    // 0x142890386: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x10db367c85aa9c92;

    // 0x14289038d: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2892;

    // 0x14289039e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x10db367c85aa9c91;

    // 0x1428903a5: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v2922;

    // 0x1428903d6: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0xc9;
    *(uint8_t*)0x7fff001fed5e = 0xb8;
    *(uint8_t*)0x7fff001fed5d = 0x39;
    *(uint8_t*)0x7fff001fed5c = 0xee;
    *(uint8_t*)0x7fff001fed5b = 0xed;
    *(uint8_t*)0x7fff001fed5a = 0x87;
    *(uint8_t*)0x7fff001fed59 = 0x6e;
    *(uint64_t*)0x7fff001fed58 = v2998;

    // 0x1428903e2: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t461;
    *(uint8_t*)0x7fff001fee0e = t462;
    *(uint8_t*)0x7fff001fee0d = t463;
    *(uint8_t*)0x7fff001fee0c = t464;
    *(uint8_t*)0x7fff001fee0b = t465;
    *(uint8_t*)0x7fff001fee0a = t466;
    *(uint8_t*)0x7fff001fee09 = t467;
    *(uint64_t*)0x7fff001fee08 = v3011;

    // 0x1428903eb: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t468;
    *(uint8_t*)0x7fff001fedbe = t469;
    *(uint8_t*)0x7fff001fedbd = t470;
    *(uint8_t*)0x7fff001fedbc = t471;
    *(uint8_t*)0x7fff001fedbb = t472;
    *(uint8_t*)0x7fff001fedba = t473;
    *(uint8_t*)0x7fff001fedb9 = t474;
    *(uint64_t*)0x7fff001fedb8 = v3024;

    // 0x1428903f4: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v3037;

    // 0x142890400: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t475;
    *(uint8_t*)0x7fff001fece6 = t476;
    *(uint8_t*)0x7fff001fece5 = t477;
    *(uint8_t*)0x7fff001fece4 = t478;
    *(uint8_t*)0x7fff001fece3 = t479;
    *(uint8_t*)0x7fff001fece2 = t480;
    *(uint8_t*)0x7fff001fece1 = t481;
    *(uint64_t*)0x7fff001fece0 = v3050;

    // 0x14289040f: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t482;
    *(uint8_t*)0x7fff001fedfe = t483;
    *(uint8_t*)0x7fff001fedfd = t484;
    *(uint8_t*)0x7fff001fedfc = t485;
    *(uint8_t*)0x7fff001fedfb = t486;
    *(uint8_t*)0x7fff001fedfa = t487;
    *(uint8_t*)0x7fff001fedf9 = t488;
    *(uint64_t*)0x7fff001fedf8 = v3063;

    // 0x14289041b: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v3076;

    // 0x14289042a: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t489;
    *(uint8_t*)0x7fff001fed66 = t490;
    *(uint8_t*)0x7fff001fed65 = t491;
    *(uint8_t*)0x7fff001fed64 = t492;
    *(uint8_t*)0x7fff001fed63 = t493;
    *(uint8_t*)0x7fff001fed62 = t494;
    *(uint8_t*)0x7fff001fed61 = t495;
    *(uint64_t*)0x7fff001fed60 = v3089;

    // 0x142890439: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3102;

    // 0x142890448: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t496;
    *(uint8_t*)0x7fff001fecd6 = t497;
    *(uint8_t*)0x7fff001fecd5 = t498;
    *(uint8_t*)0x7fff001fecd4 = t499;
    *(uint8_t*)0x7fff001fecd3 = t500;
    *(uint8_t*)0x7fff001fecd2 = t501;
    *(uint8_t*)0x7fff001fecd1 = t502;
    *(uint64_t*)0x7fff001fecd0 = v3115;

    // 0x14289045f: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t503;
    *(uint8_t*)0x7fff001fed6e = t504;
    *(uint8_t*)0x7fff001fed6d = t505;
    *(uint8_t*)0x7fff001fed6c = t506;
    *(uint8_t*)0x7fff001fed6b = t507;
    *(uint8_t*)0x7fff001fed6a = t508;
    *(uint8_t*)0x7fff001fed69 = t509;
    *(uint64_t*)0x7fff001fed68 = v3130;

    // 0x14289046e: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t510;
    *(uint8_t*)0x7fff001fedee = t511;
    *(uint8_t*)0x7fff001feded = t512;
    *(uint8_t*)0x7fff001fedec = t513;
    *(uint8_t*)0x7fff001fedeb = t514;
    *(uint8_t*)0x7fff001fedea = t515;
    *(uint8_t*)0x7fff001fede9 = t516;
    *(uint64_t*)0x7fff001fede8 = v3143;

    // 0x14289047c: movups xmmword ptr [rdi + rdx], xmm0
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint8_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint128_t*)0x7fff001ff070 = 0x0;

    // 0x1428904c8: movups xmmword ptr [rdi + rdx], xmm0
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint8_t*)0x7fff001ff068 = 0x0;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint128_t*)0x7fff001ff060 = 0x0;

    // 0x1428904fa: mov qword ptr [r8 + r9], r10
    *(uint8_t*)0x7fff001fed87 = t482;
    *(uint8_t*)0x7fff001fed86 = t483;
    *(uint8_t*)0x7fff001fed85 = t484;
    *(uint8_t*)0x7fff001fed84 = t485;
    *(uint8_t*)0x7fff001fed83 = t486;
    *(uint8_t*)0x7fff001fed82 = t487;
    *(uint8_t*)0x7fff001fed81 = t488;
    *(uint64_t*)0x7fff001fed80 = v3063;

    // 0x142890532: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = 0xe4;
    *(uint8_t*)0x7fff001fecde = 0xb;
    *(uint8_t*)0x7fff001fecdd = 0x4f;
    *(uint8_t*)0x7fff001fecdc = 0x7d;
    *(uint8_t*)0x7fff001fecdb = 0x56;
    *(uint8_t*)0x7fff001fecda = 0xb8;
    *(uint8_t*)0x7fff001fecd9 = 0x20;
    *(uint64_t*)0x7fff001fecd8 = v3369;

    // 0x142890546: mov qword ptr [r8 + r10], rdi
    *(uint64_t*)0x7fff001fed80 = v3390;

    // 0x14289055a: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3198;

    // 0x1428905d4: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v2873;

    // 0x1428905ed: mov qword ptr [r9 + rdi], rsi
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint64_t*)0x7fff001ff0f0 = v3570;

    // 0x142890630: movups xmmword ptr [rax + rsi], xmm0
    *(uint8_t*)0x7fff001ff17f = 0x0;
    *(uint8_t*)0x7fff001ff17e = 0x0;
    *(uint8_t*)0x7fff001ff17d = 0x0;
    *(uint8_t*)0x7fff001ff17c = 0x0;
    *(uint8_t*)0x7fff001ff17b = 0x0;
    *(uint8_t*)0x7fff001ff17a = 0x0;
    *(uint8_t*)0x7fff001ff179 = 0x0;
    *(uint8_t*)0x7fff001ff178 = 0x0;
    *(uint8_t*)0x7fff001ff177 = 0x0;
    *(uint8_t*)0x7fff001ff176 = 0x0;
    *(uint8_t*)0x7fff001ff175 = 0x0;
    *(uint8_t*)0x7fff001ff174 = 0x0;
    *(uint8_t*)0x7fff001ff173 = 0x0;
    *(uint8_t*)0x7fff001ff172 = 0x0;
    *(uint8_t*)0x7fff001ff171 = 0x0;
    *(uint128_t*)0x7fff001ff170 = 0x0;

    // 0x142890672: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v2673;

    // 0x14289067c: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v3222;

    // 0x14289069d: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t517;
    *(uint8_t*)0x7fff001fee16 = t518;
    *(uint8_t*)0x7fff001fee15 = t519;
    *(uint8_t*)0x7fff001fee14 = t520;
    *(uint8_t*)0x7fff001fee13 = t521;
    *(uint8_t*)0x7fff001fee12 = t522;
    *(uint8_t*)0x7fff001fee11 = t523;
    *(uint64_t*)0x7fff001fee10 = v3204;

    // 0x1428906de: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3890;

    // 0x1428906f6: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t524;
    *(uint8_t*)0x7fff001fed06 = t525;
    *(uint8_t*)0x7fff001fed05 = t526;
    *(uint8_t*)0x7fff001fed04 = t527;
    *(uint8_t*)0x7fff001fed03 = t528;
    *(uint8_t*)0x7fff001fed02 = t529;
    *(uint8_t*)0x7fff001fed01 = t530;
    *(uint64_t*)0x7fff001fed00 = v3907;

    // 0x1428906fd: add qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t531;
    *(uint8_t*)0x7fff001fedee = t532;
    *(uint8_t*)0x7fff001feded = t533;
    *(uint8_t*)0x7fff001fedec = t534;
    *(uint8_t*)0x7fff001fedeb = t535;
    *(uint8_t*)0x7fff001fedea = t536;
    *(uint8_t*)0x7fff001fede9 = t537;
    *(uint64_t*)0x7fff001fede8 = t180;

    // 0x142890738: cmp rsi, rdi
    *(bytes<0>*)<sym> = t538;

    // 0x14289073b: adc r9d, r11d
    *(bytes<0>*)<sym> = t539;

    // 0x14289080b: mov dword ptr [rbp - 0x58], ecx
    *(uint32_t*)0x7fff001fedd8 = 0x7c235558;

    // 0x142890836: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4174;

    // 0x14289085a: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x72;
    *(uint8_t*)0x7fff001fee06 = 0x7f;
    *(uint8_t*)0x7fff001fee05 = 0xaf;
    *(uint8_t*)0x7fff001fee04 = 0x5c;
    *(uint8_t*)0x7fff001fee03 = 0xb4;
    *(uint8_t*)0x7fff001fee02 = 0x28;
    *(uint8_t*)0x7fff001fee01 = 0x2f;
    *(uint64_t*)0x7fff001fee00 = v2807;

    // 0x14289086e: cmp rax, rdi
    *(bytes<0>*)<sym> = t540;

    // 0x142890871: adc r8d, r11d
    *(bytes<0>*)<sym> = t541;

    // 0x1428908c1: and edi, eax
    *(bytes<0>*)<sym> = t542;

    // 0x1428908c3: lea r13d, [r10 + rax]
    *(bytes<0>*)<sym> = t543;

    // 0x1428908cd: sub r13d, edi
    *(bytes<0>*)<sym> = t544;

    // 0x1428908d0: sub r13d, edi
    *(bytes<0>*)<sym> = t545;

    // 0x1428908d7: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4474;

    // 0x1428908e7: and edx, r15d
    *(bytes<0>*)<sym> = t546;

    // 0x1428908ea: and r13d, r15d
    *(bytes<0>*)<sym> = t547;

    // 0x1428908f8: mov eax, r11d
    *(bytes<0>*)<sym> = t548;

    // 0x1428908fe: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t549;
    *(uint8_t*)0x7fff001fed76 = t550;
    *(uint8_t*)0x7fff001fed75 = t551;
    *(uint8_t*)0x7fff001fed74 = t552;
    *(uint8_t*)0x7fff001fed73 = t553;
    *(uint8_t*)0x7fff001fed72 = t554;
    *(uint8_t*)0x7fff001fed71 = t555;
    *(uint64_t*)0x7fff001fed70 = v4452;

    // 0x142890905: shr eax, 0xf
    *(bytes<0>*)<sym> = t556;

    // 0x142890908: add ecx, eax
    *(bytes<0>*)<sym> = t557;

    // 0x14289090d: shr r12d, 0xe
    *(bytes<0>*)<sym> = t558;

    // 0x142890914: cmp r9w, dx
    *(bytes<0>*)<sym> = t559;

    // 0x14289091f: cmp r13w, dx
    *(bytes<0>*)<sym> = t560;

    // 0x142890927: add ecx, r11d
    *(bytes<0>*)<sym> = t561;

    // 0x14289092c: and edx, r15d
    *(bytes<0>*)<sym> = t562;

    // 0x14289092f: sub ecx, r12d
    *(bytes<0>*)<sym> = t563;

    // 0x142890932: sub ecx, r9d
    *(bytes<0>*)<sym> = t564;

    // 0x142890935: and r15d, ecx
    *(bytes<0>*)<sym> = t565;

    // 0x142890938: shl ecx, 0xf
    *(bytes<0>*)<sym> = t566;

    // 0x14289093b: or ecx, r13d
    *(bytes<0>*)<sym> = t567;

    // 0x142890942: mov r13d, ebx
    *(bytes<0>*)<sym> = t568;

    // 0x142890945: shr r13d, 0x1e
    *(bytes<0>*)<sym> = t569;

    // 0x142890949: shr edi, 0x1d
    *(bytes<0>*)<sym> = t570;

    // 0x14289094c: cmp si, dx
    *(bytes<0>*)<sym> = t571;

    // 0x142890953: add eax, r11d
    *(bytes<0>*)<sym> = t572;

    // 0x142890956: test eax, 0x7fff
    *(bytes<0>*)<sym> = t573;

    // 0x142890964: cmp r15w, dx
    *(bytes<0>*)<sym> = t574;

    // 0x14289096b: add r12d, r9d
    *(bytes<0>*)<sym> = t575;

    // 0x14289096e: neg r12d
    *(bytes<0>*)<sym> = t576;

    // 0x142890971: test r12d, 0x7fff
    *(bytes<0>*)<sym> = t577;

    // 0x14289098d: movzx eax, r13b
    *(bytes<0>*)<sym> = t578;
    *(bytes<0>*)<sym> = t579;

    // 0x142890991: shl eax, 0x1e
    *(bytes<0>*)<sym> = t580;

    // 0x142890994: and ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t581;

    // 0x14289099a: or ecx, eax
    *(bytes<0>*)<sym> = t582;

    // 0x1428909a7: sub eax, ecx
    *(bytes<0>*)<sym> = t583;

    // 0x1428909a9: add eax, 0x5e56d554
    *(bytes<0>*)<sym> = t584;

    // 0x1428909d2: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4907;

    // 0x142890a20: mov ecx, edi
    *(bytes<0>*)<sym> = t585;

    // 0x142890a59: mov ecx, edx
    *(bytes<0>*)<sym> = t586;

    // 0x142890a81: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5106;

    // 0x142890aac: mov ecx, edi
    *(bytes<0>*)<sym> = t587;

    // 0x142890ab9: mov dword ptr [rdi + rcx], eax
    *(uint8_t*)0x7fff001fed83 = t588;
    *(uint8_t*)0x7fff001fed82 = t589;
    *(uint8_t*)0x7fff001fed81 = t590;
    *(uint32_t*)0x7fff001fed80 = v4843;

    // 0x142890ad8: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5209;

    // 0x142890af4: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = t591;
    *(uint8_t*)0x7fff001fed26 = t592;
    *(uint8_t*)0x7fff001fed25 = t593;
    *(uint8_t*)0x7fff001fed24 = t594;
    *(uint8_t*)0x7fff001fed23 = t595;
    *(uint8_t*)0x7fff001fed22 = t596;
    *(uint8_t*)0x7fff001fed21 = t597;
    *(uint64_t*)0x7fff001fed20 = v5018;

    // 0x142890b12: mov ecx, edi
    *(bytes<0>*)<sym> = t598;

    // 0x142890b2d: cmp r8, rcx
    *(bytes<0>*)<sym> = t599;

    // 0x142890b34: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5331;

    // 0x142890b43: and ecx, eax
    *(bytes<0>*)<sym> = t600;

    // 0x142890b4c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t601;
    *(uint8_t*)0x7fff001fedd6 = t602;
    *(uint8_t*)0x7fff001fedd5 = t603;
    *(uint8_t*)0x7fff001fedd4 = t604;
    *(uint8_t*)0x7fff001fedd3 = t605;
    *(uint8_t*)0x7fff001fedd2 = t606;
    *(uint8_t*)0x7fff001fedd1 = t607;
    *(uint64_t*)0x7fff001fedd0 = v5349;

    // 0x142890b84: mov qword ptr [rax + r12], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5411;

    // 0x142890c23: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t608;
    *(uint8_t*)0x7fff001fede6 = t609;
    *(uint8_t*)0x7fff001fede5 = t610;
    *(uint8_t*)0x7fff001fede4 = t611;
    *(uint8_t*)0x7fff001fede3 = t612;
    *(uint8_t*)0x7fff001fede2 = t613;
    *(uint8_t*)0x7fff001fede1 = t614;
    *(uint64_t*)0x7fff001fede0 = v5587;

    // 0x142890c79: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = t615;
    *(uint8_t*)0x7fff001fed2e = t616;
    *(uint8_t*)0x7fff001fed2d = t617;
    *(uint8_t*)0x7fff001fed2c = t618;
    *(uint8_t*)0x7fff001fed2b = t619;
    *(uint8_t*)0x7fff001fed2a = t620;
    *(uint8_t*)0x7fff001fed29 = t621;
    *(uint64_t*)0x7fff001fed28 = v5691;

    // 0x142890ca4: mov ecx, edi
    *(bytes<0>*)<sym> = t622;

    // 0x142890ce9: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t623;
    *(uint8_t*)0x7fff001fedce = t624;
    *(uint8_t*)0x7fff001fedcd = t625;
    *(uint8_t*)0x7fff001fedcc = t626;
    *(uint8_t*)0x7fff001fedcb = t627;
    *(uint8_t*)0x7fff001fedca = t628;
    *(uint8_t*)0x7fff001fedc9 = t629;
    *(uint64_t*)0x7fff001fedc8 = v5814;

    // 0x142890d2b: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5902;

    // 0x142890d54: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5950;

    // 0x142890d7c: mov dword ptr [rbp - 0x9c], r13d
    *(uint8_t*)0x7fff001fed97 = 0x3;
    *(uint8_t*)0x7fff001fed96 = 0xf;
    *(uint8_t*)0x7fff001fed95 = 0xee;
    *(uint8_t*)0x7fff001fed94 = 0xc0;
    *(uint32_t*)0x7fff001fed94 = 0x30feec0;

    // 0x142890de5: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xbe;
    *(uint8_t*)0x7fff001fed1e = 0xfd;
    *(uint8_t*)0x7fff001fed1d = 0xff;
    *(uint8_t*)0x7fff001fed1c = 0x5d;
    *(uint8_t*)0x7fff001fed1b = 0xbb;
    *(uint8_t*)0x7fff001fed1a = 0xb7;
    *(uint8_t*)0x7fff001fed19 = 0xfd;
    *(uint64_t*)0x7fff001fed18 = v6112;

    // 0x142890df4: and eax, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t630;

    // 0x142890dfa: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t631;
    *(uint8_t*)0x7fff001fedfe = t632;
    *(uint8_t*)0x7fff001fedfd = t633;
    *(uint8_t*)0x7fff001fedfc = t634;
    *(uint8_t*)0x7fff001fedfb = t635;
    *(uint8_t*)0x7fff001fedfa = t636;
    *(uint8_t*)0x7fff001fedf9 = t637;
    *(uint64_t*)0x7fff001fedf8 = v6147;

    // 0x142890ecf: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6395;

    // 0x142890f2b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc1d7b3e5f3cece9a;

    // 0x142890f63: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6572;

    // 0x142890f71: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x2b;
    *(uint8_t*)0x7fff001fedd6 = 0x66;
    *(uint8_t*)0x7fff001fedd5 = 0x79;
    *(uint8_t*)0x7fff001fedd4 = 0xd8;
    *(uint8_t*)0x7fff001fedd3 = 0x3f;
    *(uint8_t*)0x7fff001fedd2 = 0x64;
    *(uint8_t*)0x7fff001fedd1 = 0x7c;
    *(uint64_t*)0x7fff001fedd0 = v6601;

    // 0x142890f99: movzx eax, al
    *(bytes<0>*)<sym> = t638;
    *(bytes<0>*)<sym> = t639;

    // 0x142890f9c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t640;
    *(uint8_t*)0x7fff001fee1e = t641;
    *(uint8_t*)0x7fff001fee1d = t642;
    *(uint8_t*)0x7fff001fee1c = t643;
    *(uint8_t*)0x7fff001fee1b = t644;
    *(uint8_t*)0x7fff001fee1a = t645;
    *(uint8_t*)0x7fff001fee19 = t646;
    *(uint64_t*)0x7fff001fee18 = v6670;

    // 0x142890fe1: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t647;
    *(uint8_t*)0x7fff001fed3e = t648;
    *(uint8_t*)0x7fff001fed3d = t649;
    *(uint8_t*)0x7fff001fed3c = t650;
    *(uint8_t*)0x7fff001fed3b = t651;
    *(uint8_t*)0x7fff001fed3a = t652;
    *(uint8_t*)0x7fff001fed39 = t653;
    *(uint64_t*)0x7fff001fed38 = v6697;

    // 0x142891049: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6863;

    // 0x142891064: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xff55e8f3c1de9ba1;

    // 0x1428910a6: mov qword ptr [rdi + rax], rcx
    *(uint8_t*)0x7fff001ff00f = t654;
    *(uint8_t*)0x7fff001ff00e = t655;
    *(uint8_t*)0x7fff001ff00d = t656;
    *(uint8_t*)0x7fff001ff00c = t657;
    *(uint8_t*)0x7fff001ff00b = t658;
    *(uint8_t*)0x7fff001ff00a = t659;
    *(uint8_t*)0x7fff001ff009 = t660;
    *(uint64_t*)0x7fff001ff008 = v6960;

    // 0x1428910c4: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe6e934e53d520ec1;

    // 0x14289110b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc21ef566db601010;

    // 0x14289114f: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x82;
    *(uint8_t*)0x7fff001fedde = 0x21;
    *(uint8_t*)0x7fff001feddd = 0xb;
    *(uint8_t*)0x7fff001feddc = 0x37;
    *(uint8_t*)0x7fff001feddb = 0xdb;
    *(uint8_t*)0x7fff001fedda = 0xf3;
    *(uint8_t*)0x7fff001fedd9 = 0x90;
    *(uint64_t*)0x7fff001fedd8 = v7166;

    // 0x142891177: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t661;
    *(uint8_t*)0x7fff001fee2e = t662;
    *(uint8_t*)0x7fff001fee2d = t663;
    *(uint8_t*)0x7fff001fee2c = t664;
    *(uint8_t*)0x7fff001fee2b = t665;
    *(uint8_t*)0x7fff001fee2a = t666;
    *(uint8_t*)0x7fff001fee29 = t667;
    *(uint64_t*)0x7fff001fee28 = v7224;

    // 0x1428911fe: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t668;
    *(uint8_t*)0x7fff001fee0e = t669;
    *(uint8_t*)0x7fff001fee0d = t670;
    *(uint8_t*)0x7fff001fee0c = t671;
    *(uint8_t*)0x7fff001fee0b = t644;
    *(uint8_t*)0x7fff001fee0a = t645;
    *(uint8_t*)0x7fff001fee09 = t646;
    *(uint64_t*)0x7fff001fee08 = v7378;

    // 0x14289122d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t672;
    *(uint8_t*)0x7fff001fedee = t673;
    *(uint8_t*)0x7fff001feded = t674;
    *(uint8_t*)0x7fff001fedec = t675;
    *(uint8_t*)0x7fff001fedeb = t676;
    *(uint8_t*)0x7fff001fedea = t677;
    *(uint8_t*)0x7fff001fede9 = t678;
    *(uint64_t*)0x7fff001fede8 = v7462;

    // 0x1428912b2: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7111;

    // 0x1428912bd: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t679;
    *(uint8_t*)0x7fff001fedbe = t680;
    *(uint8_t*)0x7fff001fedbd = t681;
    *(uint8_t*)0x7fff001fedbc = t682;
    *(uint8_t*)0x7fff001fedbb = t683;
    *(uint8_t*)0x7fff001fedba = t684;
    *(uint8_t*)0x7fff001fedb9 = t685;
    *(uint64_t*)0x7fff001fedb8 = v7647;

    // 0x1428912d4: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7678;

    // 0x14289130a: mov ecx, esi
    *(bytes<0>*)<sym> = t686;

    // 0x142891316: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x60;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x4;
    *(uint64_t*)0x7fff001feda8 = v7751;

    // 0x142891344: mov ecx, esi
    *(bytes<0>*)<sym> = t687;

    // 0x142891349: xor edi, r8d
    *(bytes<0>*)<sym> = t688;

    // 0x14289134c: imul eax, edi
    *(bytes<0>*)<sym> = t689;

    // 0x14289134f: xor r10d, r9d
    *(bytes<0>*)<sym> = t690;

    // 0x142891352: imul edx, r10d
    *(bytes<0>*)<sym> = t691;

    // 0x142891356: xor edx, eax
    *(bytes<0>*)<sym> = t692;

    // 0x14289135a: xor eax, 0xfd2eabbb
    *(bytes<0>*)<sym> = t693;

    // 0x142891361: xor edx, 0xb133fbcd
    *(bytes<0>*)<sym> = t694;

    // 0x142891367: add edx, 0x5d9f6cef
    *(bytes<0>*)<sym> = t695;

    // 0x14289136d: imul edx, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t696;

    // 0x142891374: add eax, edx
    *(bytes<0>*)<sym> = t697;

    // 0x142891376: add eax, 0x57c47f31
    *(bytes<0>*)<sym> = t698;

    // 0x142891381: movzx ecx, cl
    *(bytes<0>*)<sym> = t699;
    *(bytes<0>*)<sym> = t700;

    // 0x142891386: and edx, 0x1f
    *(bytes<0>*)<sym> = t701;

    // 0x14289138c: sub esi, edx
    *(bytes<0>*)<sym> = t702;

    // 0x142891390: shl edx, cl
    *(bytes<0>*)<sym> = t703;

    // 0x142891394: shr eax, cl
    *(bytes<0>*)<sym> = t704;

    // 0x142891396: or eax, edx
    *(bytes<0>*)<sym> = t705;

    // 0x1428913b0: or eax, r11d
    *(bytes<0>*)<sym> = t706;

    // 0x1428913b3: lea r9d, [r14 + r11]
    *(bytes<0>*)<sym> = t706;

    // 0x1428913d4: and edx, r13d
    *(bytes<0>*)<sym> = t707;

    // 0x1428913ee: lea ebx, [r15 + rax]
    *(bytes<0>*)<sym> = t708;

    // 0x1428913f2: or r15d, eax
    *(bytes<0>*)<sym> = t708;

    // 0x1428913f7: cmp edi, edx
    *(bytes<0>*)<sym> = t709;

    // 0x1428913ff: cmp r9d, edx
    *(bytes<0>*)<sym> = t709;

    // 0x142891406: add ebx, esi
    *(bytes<0>*)<sym> = t710;

    // 0x14289140a: and edx, r13d
    *(bytes<0>*)<sym> = t711;

    // 0x14289140d: sub ebx, r15d
    *(bytes<0>*)<sym> = t712;

    // 0x142891410: sub ebx, edi
    *(bytes<0>*)<sym> = t713;

    // 0x142891412: and r13d, ebx
    *(bytes<0>*)<sym> = t714;

    // 0x142891427: or ebx, r11d
    *(bytes<0>*)<sym> = t715;

    // 0x14289142c: cmp r8d, edx
    *(bytes<0>*)<sym> = t716;

    // 0x142891432: add eax, esi
    *(bytes<0>*)<sym> = t717;

    // 0x142891437: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t718;

    // 0x142891440: and r8d, esi
    *(bytes<0>*)<sym> = t719;

    // 0x142891443: or r8d, ecx
    *(bytes<0>*)<sym> = t720;

    // 0x142891448: cmp r13d, edx
    *(bytes<0>*)<sym> = t721;

    // 0x142891456: mov qword ptr [r13], rdx
    *(uint8_t*)0x7fff001fee47 = t722;
    *(uint8_t*)0x7fff001fee46 = t723;
    *(uint8_t*)0x7fff001fee45 = t724;
    *(uint8_t*)0x7fff001fee44 = t725;
    *(uint8_t*)0x7fff001fee43 = t726;
    *(uint8_t*)0x7fff001fee42 = t727;
    *(uint8_t*)0x7fff001fee41 = t728;
    *(uint64_t*)0x7fff001fee40 = v8270;

    // 0x14289145e: mov qword ptr [r13 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t729;
    *(uint8_t*)0x7fff001fee4e = t730;
    *(uint8_t*)0x7fff001fee4d = t731;
    *(uint8_t*)0x7fff001fee4c = t732;
    *(uint8_t*)0x7fff001fee4b = t733;
    *(uint8_t*)0x7fff001fee4a = t734;
    *(uint8_t*)0x7fff001fee49 = t735;
    *(uint64_t*)0x7fff001fee48 = v8283;

    // 0x142891466: mov qword ptr [r13 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t736;
    *(uint8_t*)0x7fff001fee76 = t737;
    *(uint8_t*)0x7fff001fee75 = t738;
    *(uint8_t*)0x7fff001fee74 = t739;
    *(uint8_t*)0x7fff001fee73 = t740;
    *(uint8_t*)0x7fff001fee72 = t741;
    *(uint8_t*)0x7fff001fee71 = t742;
    *(uint64_t*)0x7fff001fee70 = v8296;

    // 0x142891471: mov qword ptr [r13 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8309;

    // 0x142891478: add r15d, edi
    *(bytes<0>*)<sym> = t743;

    // 0x14289147b: neg r15d
    *(bytes<0>*)<sym> = t744;

    // 0x142891480: test r15d, 0x3fffff
    *(bytes<0>*)<sym> = t745;

    // 0x14289148a: and ecx, edi
    *(bytes<0>*)<sym> = t746;

    // 0x14289148c: or ecx, eax
    *(bytes<0>*)<sym> = t747;

    // 0x14289148e: add ecx, ebx
    *(bytes<0>*)<sym> = t748;

    // 0x142891490: add r14d, r11d
    *(bytes<0>*)<sym> = t715;

    // 0x142891493: add r14d, r8d
    *(bytes<0>*)<sym> = t749;

    // 0x142891496: sub r14d, ecx
    *(bytes<0>*)<sym> = t750;

    // 0x1428914f2: mov qword ptr [r13 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t751;
    *(uint8_t*)0x7fff001fef2e = t752;
    *(uint8_t*)0x7fff001fef2d = t753;
    *(uint8_t*)0x7fff001fef2c = t754;
    *(uint8_t*)0x7fff001fef2b = t755;
    *(uint8_t*)0x7fff001fef2a = t756;
    *(uint8_t*)0x7fff001fef29 = t757;
    *(uint64_t*)0x7fff001fef28 = v8524;

    // 0x14289152e: cmp qword ptr [rbp - 0x118], 0
    *(bytes<0>*)<sym> = v6112;

    // 0x142891584: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t758;
    *(uint8_t*)0x7fff001fef36 = t759;
    *(uint8_t*)0x7fff001fef35 = t760;
    *(uint8_t*)0x7fff001fef34 = t761;
    *(uint8_t*)0x7fff001fef33 = t762;
    *(uint8_t*)0x7fff001fef32 = t763;
    *(uint8_t*)0x7fff001fef31 = t764;
    *(uint64_t*)0x7fff001fef30 = v8675;

    // 0x1428915d7: imul ecx, r8d
    *(bytes<0>*)<sym> = t765;

    // 0x1428915db: lea esi, [rax + rcx]
    *(bytes<0>*)<sym> = t766;

    // 0x1428915de: add esi, 0x7ffa8c77
    *(bytes<0>*)<sym> = t767;

    // 0x1428915f1: shl eax, cl
    *(bytes<0>*)<sym> = t768;

    // 0x1428915f3: mov qword ptr [r13 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t769;
    *(uint8_t*)0x7fff001fef3e = t770;
    *(uint8_t*)0x7fff001fef3d = t771;
    *(uint8_t*)0x7fff001fef3c = t772;
    *(uint8_t*)0x7fff001fef3b = t773;
    *(uint8_t*)0x7fff001fef3a = t774;
    *(uint8_t*)0x7fff001fef39 = t775;
    *(uint64_t*)0x7fff001fef38 = v8731;

    // 0x1428915fa: shr esi, 0x1d
    *(bytes<0>*)<sym> = t776;

    // 0x1428915fd: or esi, eax
    *(bytes<0>*)<sym> = t777;

    // 0x14289167c: mov qword ptr [r13 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t778;
    *(uint8_t*)0x7fff001fefb6 = t779;
    *(uint8_t*)0x7fff001fefb5 = t780;
    *(uint8_t*)0x7fff001fefb4 = t781;
    *(uint8_t*)0x7fff001fefb3 = t782;
    *(uint8_t*)0x7fff001fefb2 = t783;
    *(uint8_t*)0x7fff001fefb1 = t784;
    *(uint64_t*)0x7fff001fefb0 = v9000;

    // 0x1428916fc: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t785;
    *(uint8_t*)0x7fff001fefde = t786;
    *(uint8_t*)0x7fff001fefdd = t787;
    *(uint8_t*)0x7fff001fefdc = t788;
    *(uint8_t*)0x7fff001fefdb = t789;
    *(uint8_t*)0x7fff001fefda = t790;
    *(uint8_t*)0x7fff001fefd9 = t791;
    *(uint64_t*)0x7fff001fefd8 = v9141;

    // 0x14049f09e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xf0;
    *(uint64_t*)0x7fff001fee38 = 0x14049f0a3;

    // 0x14049f0ab: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xf0;
    *(uint64_t*)0x7fff001feff8 = 0x14049f0af;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t792;
    *(uint8_t*)0x7fff001feff6 = t793;
    *(uint8_t*)0x7fff001feff5 = t794;
    *(uint8_t*)0x7fff001feff4 = t795;
    *(uint8_t*)0x7fff001feff3 = t796;
    *(uint8_t*)0x7fff001feff2 = t797;
    *(uint8_t*)0x7fff001feff1 = t798;
    *(uint64_t*)0x7fff001feff0 = v9380;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t799;
    *(uint8_t*)0x7fff001fefee = t800;
    *(uint8_t*)0x7fff001fefed = t801;
    *(uint8_t*)0x7fff001fefec = t802;
    *(uint8_t*)0x7fff001fefeb = t803;
    *(uint8_t*)0x7fff001fefea = t804;
    *(uint8_t*)0x7fff001fefe9 = t805;
    *(uint64_t*)0x7fff001fefe8 = v9388;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t806;
    *(uint8_t*)0x7fff001fefe6 = t807;
    *(uint8_t*)0x7fff001fefe5 = t808;
    *(uint8_t*)0x7fff001fefe4 = t809;
    *(uint8_t*)0x7fff001fefe3 = t810;
    *(uint8_t*)0x7fff001fefe2 = t811;
    *(uint8_t*)0x7fff001fefe1 = t812;
    *(uint64_t*)0x7fff001fefe0 = v9420;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t813;
    *(uint8_t*)0x7fff001fefde = t814;
    *(uint8_t*)0x7fff001fefdd = t815;
    *(uint8_t*)0x7fff001fefdc = t816;
    *(uint8_t*)0x7fff001fefdb = t817;
    *(uint8_t*)0x7fff001fefda = t818;
    *(uint8_t*)0x7fff001fefd9 = t819;
    *(uint64_t*)0x7fff001fefd8 = v9418;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fefa7 = t820;
    *(uint8_t*)0x7fff001fefa6 = t821;
    *(uint8_t*)0x7fff001fefa5 = t822;
    *(uint8_t*)0x7fff001fefa4 = t823;
    *(uint8_t*)0x7fff001fefa3 = t824;
    *(uint8_t*)0x7fff001fefa2 = t825;
    *(uint8_t*)0x7fff001fefa1 = t826;
    *(uint64_t*)0x7fff001fefa0 = v9502;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef9f = t827;
    *(uint8_t*)0x7fff001fef9e = t828;
    *(uint8_t*)0x7fff001fef9d = t829;
    *(uint8_t*)0x7fff001fef9c = t830;
    *(uint8_t*)0x7fff001fef9b = t831;
    *(uint8_t*)0x7fff001fef9a = t832;
    *(uint8_t*)0x7fff001fef99 = t833;
    *(uint64_t*)0x7fff001fef98 = v9539;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef97 = t834;
    *(uint8_t*)0x7fff001fef96 = t835;
    *(uint8_t*)0x7fff001fef95 = t836;
    *(uint8_t*)0x7fff001fef94 = t837;
    *(uint8_t*)0x7fff001fef93 = t838;
    *(uint8_t*)0x7fff001fef92 = t839;
    *(uint8_t*)0x7fff001fef91 = t840;
    *(uint64_t*)0x7fff001fef90 = v9552;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t841;
```
