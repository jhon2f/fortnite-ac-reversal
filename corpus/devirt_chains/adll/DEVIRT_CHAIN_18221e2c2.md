# Devirtualized pseudocode — chain adll_18221e2c2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221e2c2` |
| seed | `0x6d1257b4835bcb86` |
| insns_emulated | `1066` |
| expected_insns | `975` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 946 |
| raw mem_writes | 1256 |
| stmts after lifting | 2202 |
| constant-only writes before fold | 1188 |
| constant-only writes after fold  | 1188 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 561 |
| CSE duplicate RHS avoided | 20 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x793eb7938e1ccb1f
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2852 - v2818)
    t2 = (v2866 + v2856)
    t3 = (v2866 + v2910)
    t4 = (v2925 - v2818)
    t5 = (v2944 - v2876)
    t6 = (v2824 + v2818)
    t7 = (v2960 + v2876)
    t8 = (v2968 + v2989)
    t9 = (v3361 + v3463)
   t10 = (v3465 - v3459)
   t11 = (v4038 + v4034)
   t12 = (v4063 - v4034)
   t13 = (v4078 + v4070)
   t14 = (v3463 ^ v4088)
   t15 = (v4092 * v4088)
   t16 = (v4103 >> 0x3c)
   t17 = (v4112 >> 0x20)
   t18 = (v4114 >> (zext<64>(extract<7:0>(v4105)) & 0x3f))
   t19 = (v4130 ^ v4128)
   t20 = (v4132 * v4128)
   t21 = (v4143 >> 0x3c)
   t22 = (v4152 >> 0x20)
   t23 = (v4154 >> (zext<64>(extract<7:0>(v4145)) & 0x3f))
   t24 = (v4121 ^ v4099)
   t25 = (v4168 * v4088)
   t26 = (v4161 ^ v4139)
   t27 = (v4179 * v4128)
   t28 = (v4192 ^ v4190)
   t29 = (v4194 * v4190)
   t30 = (v4205 >> 0x3c)
   t31 = (v4214 >> 0x20)
   t32 = (v4216 >> (zext<64>(extract<7:0>(v4207)) & 0x3f))
   t33 = (v4223 ^ v4201)
   t34 = (v4230 * v4190)
   t35 = (v4237 ^ v4175)
   t36 = (v4250 ^ v4248)
   t37 = (v4252 * v4248)
   t38 = (v4263 >> 0x3c)
   t39 = (v4272 >> 0x20)
   t40 = (v4274 >> (zext<64>(extract<7:0>(v4265)) & 0x3f))
   t41 = (v4288 ^ v4241)
   t42 = (v4281 ^ v4259)
   t43 = (v4297 * v4248)
   t44 = (v4304 ^ v4175)
   t45 = (v4315 ^ v4308)
   t46 = (v4040 - v4324)
   t47 = (v4186 ^ v4175)
   t48 = (v4393 + v4375)
   t49 = (v4317 | v4290)
   t50 = concat(0x0, ((v4415 == 1) ? 0x1 : 0x0))
   t51 = (v4090 ^ v4419)
   t52 = (v4421 * v4419)
   t53 = (v4432 >> 0x3c)
   t54 = (v4452 >> 0x20)
   t55 = (v4454 >> (zext<64>(extract<7:0>(v4434)) & 0x3f))
   t56 = (v4461 ^ v4428)
   t57 = (v4468 * v4419)
   t58 = (v4475 ^ v4175)
   t59 = concat(0x0, ((v4494 == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v4500)
   t61 = (v4395 * v4501)
   t62 = (v4736 - v4708)
   t63 = (v4746 + v4708)
   t64 = (v4924 - v4931)
   t65 = (v4947 + v4939)
   t66 = (v5169 - v4961)
   t67 = (v5360 - v4961)
   t68 = (v5367 - v5192)
   t69 = (v5423 + v5375)
   t70 = (v5593 + v4961)
   t71 = (v5603 - v5595)
   t72 = (v5801 - v4961)
   t73 = (v5803 - v5192)
   t74 = (v5819 - v5626)
   t75 = (v5835 + v5827)
   t76 = (v5595 + v2792)
   t77 = (v5845 + v5626)
   t78 = (v5861 + v5853)
   t79 = (v5909 - v5928)
   t80 = (v5938 + v5930)
   t81 = (v6000 - v5928)
   t82 = (v6002 - v5968)
   t83 = (v6018 + v6010)
   t84 = (v6050 + v5968)
   t85 = (v5928 + v6054)
   t86 = -(v6054)
   t87 = (v6098 + v6062)
   t88 = zext<?>(v6114)
   t89 = zext<?>(v6117)
   t90 = zext<?>(v6127)
   t91 = zext<?>(v6130)
   t92 = zext<?>(v6138)
   t93 = zext<?>(v6147)
   t94 = zext<?>(v6156)
   t95 = zext<?>(v6164)
   t96 = zext<?>(v6173)
   t97 = zext<?>(v6182)
   t98 = zext<?>(v6191)
   t99 = (v6199 >> 0x1d)
  t100 = zext<?>(v6208)
  t101 = zext<?>(v6211)
  t102 = (v6219 >> 0x1c)
  t103 = zext<?>(v6228)
  t104 = concat(0x0, (((~(v6245) & ~(v6249)) == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v6261)
  t106 = zext<?>(v6272)
  t107 = zext<?>(v6281)
  t108 = (v6282 << 0x1d)
  t109 = (v6192 | v6292)
  t110 = zext<?>(v6306)
  t111 = zext<?>(v6314)
  t112 = (v6322 >> 0x3a)
  t113 = concat(extract<63:8>(v6324), (extract<7:0>(v6324) + zext<?>(v6333)))
  t114 = concat(extract<63:8>(v6102), (((~(v6349) & ~(v6353)) == 1) ? 0x1 : 0x0))
  t115 = zext<?>(v6415)
  t116 = zext<?>(v6423)
  t117 = concat(0x7fff001fee, ((v6437 == 1) ? 0x1 : 0x0))
  t118 = concat(0x0, ((((~(v6245) & ~(v6249)) == 1) ? 0x1 : 0x0) & ((v6437 == 1) ? 0x1 : 0x0)))
  t119 = concat(0x0, (((((~(v6245) & ~(v6249)) == 1) ? 0x1 : 0x0) & ((v6437 == 1) ? 0x1 : 0x0)) | (((~(v6349) & ~(v6353)) == 1) ? 0x1 : 0x0)))
  t120 = concat(extract<63:8>(v6324), ((extract<7:0>(v6324) + zext<?>(v6333)) - (((((~(v6245) & ~(v6249)) == 1) ? 0x1 : 0x0) & ((v6437 == 1) ? 0x1 : 0x0)) | (((~(v6349) & ~(v6353)) == 1) ? 0x1 : 0x0))))
  t121 = (v6463 & v6299)
  t122 = zext<?>(v6473)
  t123 = (v6474 << 0x3a)
  t124 = (v6465 | v6476)
  t125 = (v6490 * v6492)
  t126 = (v6498 + v6494)
  t127 = (v6494 - v6510)
  t128 = (v6533 + v6525)
  t129 = (v6568 + v6560)
  t130 = (v6560 - v6578)
  t131 = (v6601 + v6593)
  t132 = (v6691 | v6662)
  t133 = (v6705 - v6483)
  t134 = (v6698 * v6707)
  t135 = (v6715 + v6483)
  t136 = (v6740 - v6483)
  t137 = (v6750 * v6492)
  t138 = (v6763 - v6483)
  t139 = (v6765 - v6752)
  t140 = (v6781 + v6752)
  t141 = (v6483 + v6785)
  t142 = (v6801 - v6785)
  t143 = (v6742 - v6785)
  t144 = (v6793 + v6819)
  t145 = (v6811 - v6819)
  t146 = (v6864 + v2910)
  t147 = (v6866 * v6492)
  t148 = (v6900 + v6885)
  t149 = (v6893 - v6902)
  t150 = (v6928 + v6920)
  t151 = (v6951 * v6492)
  t152 = (v6982 - v6974)
  t153 = (v6912 + v6984)
  t154 = (v6984 + v6940)
  t155 = (v6940 - v6902)
  t156 = (v7012 - v7022)
  t157 = (v7034 + v7026)
  t158 = (v7050 - v6885)
  t159 = (v7052 - v7022)
  t160 = (v7060 - v7046)
  t161 = (v6885 + v3365)
  t162 = (v7080 + v7022)
  t163 = (v7088 + v7046)
  t164 = (v7096 + v7076)
  t165 = (v7010 - v7123)
  t166 = (v7135 + v7127)
  t167 = -(v6992)
  t168 = (v6992 + v7123)
  t169 = (v7147 - v7123)
  t170 = (v7123 + v6970)
  t171 = (v7173 - v7165)
  t172 = (v7155 + v7183)
  t173 = (v7157 - v7183)
  t174 = (v7175 - v7183)
  t175 = (v7187 + v7213)
  t176 = (v7203 - v7213)
  t177 = (v7258 - v7260)
  t178 = (v7270 + v7262)
  t179 = (v7280 * v7282)
  t180 = (v7290 - v7284)
  t181 = (v7306 + v7298)
  t182 = (v7316 + v7284)
  t183 = (v7328 - v7320)
  t184 = (v7330 - v7260)
  t185 = (v7348 + v7346)
  t186 = (v7362 - v7320)
  t187 = (v7272 - v7320)
  t188 = (v7320 + v3669)
  t189 = (v7364 - v7358)
  t190 = (v7372 - v7358)
  t191 = (v7380 + v7358)
  t192 = (v7396 - v7412)
  t193 = (v7404 + v7412)
  t194 = (v7467 * v7282)
  t195 = (v7483 - v7475)
  t196 = (v7497 - v7475)
  t197 = (v7475 + v7493)
  t198 = (v7499 - v7493)
  t199 = (v7493 + v7469)
  t200 = (v7459 - v7523)
  t201 = (v7507 + v7539)
  t202 = (v7531 - v7539)
  t203 = (v6637 | v6662)
  t204 = (v7582 * v7606)
  t205 = (v7598 - v7608)
  t206 = (v7620 + v7612)
  t207 = (v7606 - v7608)
  t208 = (v7608 + v3988)
  t209 = (v7630 - v7646)
  t210 = (v7638 + v7646)
  t211 = (v7691 - v7689)
  t212 = (v7701 + v7693)
  t213 = (v7689 + v2792)
  t214 = (v7721 + v7719)
  t215 = (v7754 * v7473)
  t216 = (v7770 + v7762)
  t217 = (v7762 - v7780)
  t218 = (v7792 + v7784)
  t219 = (v7756 + v3105)
  t220 = (v7806 + v6510)
  t221 = (v7822 + v6578)
  t222 = (v7838 + v7780)
  t223 = (v7862 + v7854)
  t224 = (v7864 + v5875)
  t225 = (v8024 * v8022)
  t226 = (v8030 >> 0x20)
  t227 = (v8039 >> 0x3c)
  t228 = (v8032 >> (zext<64>(extract<7:0>(v8041)) & 0x3f))
  t229 = (v8048 ^ v8026)
  t230 = (v8055 * v8022)
  t231 = (v8062 ^ v7914)
  t232 = (v8073 * v8066)
  t233 = (v8079 ^ v8075)
  t234 = (v8066 * v8096)
  t235 = (v8102 ^ v8098)
  t236 = (v8121 * v8020)
  t237 = extract<127:64>((zext<?>(v8121) * zext<?>(v8020)))
  t238 = extract<63:0>(bvudiv(concat(v8124, v8123), zext<?>(v7924)))
  t239 = extract<63:0>(bvurem(concat(v8124, v8123), zext<?>(v7924)))
  t240 = extract<63:56>(v2056)
  t241 = extract<55:48>(v2056)
  t242 = extract<47:40>(v2056)
  t243 = extract<39:32>(v2056)
  t244 = extract<31:24>(v2056)
  t245 = extract<23:16>(v2056)
  t246 = extract<15:8>(v2056)
  t247 = extract<63:56>(v2055)
  t248 = extract<55:48>(v2055)
  t249 = extract<47:40>(v2055)
  t250 = extract<39:32>(v2055)
  t251 = extract<31:24>(v2055)
  t252 = extract<23:16>(v2055)
  t253 = extract<15:8>(v2055)
  t254 = extract<63:56>(v2049)
  t255 = extract<55:48>(v2049)
  t256 = extract<47:40>(v2049)
  t257 = extract<39:32>(v2049)
  t258 = extract<31:24>(v2049)
  t259 = extract<23:16>(v2049)
  t260 = extract<15:8>(v2049)
  t261 = extract<63:56>(v2053)
  t262 = extract<55:48>(v2053)
  t263 = extract<47:40>(v2053)
  t264 = extract<39:32>(v2053)
  t265 = extract<31:24>(v2053)
  t266 = extract<23:16>(v2053)
  t267 = extract<15:8>(v2053)
  t268 = extract<63:56>(v2054)
  t269 = extract<55:48>(v2054)
  t270 = extract<47:40>(v2054)
  t271 = extract<39:32>(v2054)
  t272 = extract<31:24>(v2054)
  t273 = extract<23:16>(v2054)
  t274 = extract<15:8>(v2054)
  t275 = extract<63:56>(v2050)
  t276 = extract<55:48>(v2050)
  t277 = extract<47:40>(v2050)
  t278 = extract<39:32>(v2050)
  t279 = extract<31:24>(v2050)
  t280 = extract<23:16>(v2050)
  t281 = extract<15:8>(v2050)
  t282 = extract<63:56>(v2059)
  t283 = extract<55:48>(v2059)
  t284 = extract<47:40>(v2059)
  t285 = extract<39:32>(v2059)
  t286 = extract<31:24>(v2059)
  t287 = extract<23:16>(v2059)
  t288 = extract<15:8>(v2059)
  t289 = extract<63:56>(v2058)
  t290 = extract<55:48>(v2058)
  t291 = extract<47:40>(v2058)
  t292 = extract<39:32>(v2058)
  t293 = extract<31:24>(v2058)
  t294 = extract<23:16>(v2058)
  t295 = extract<15:8>(v2058)
  t296 = extract<63:56>(v2057)
  t297 = extract<55:48>(v2057)
  t298 = extract<47:40>(v2057)
  t299 = extract<39:32>(v2057)
  t300 = extract<31:24>(v2057)
  t301 = extract<23:16>(v2057)
  t302 = extract<15:8>(v2057)
  t303 = extract<63:56>(v2048)
  t304 = extract<55:48>(v2048)
  t305 = extract<47:40>(v2048)
  t306 = extract<39:32>(v2048)
  t307 = extract<31:24>(v2048)
  t308 = extract<23:16>(v2048)
  t309 = extract<15:8>(v2048)
  t310 = extract<63:56>(v2051)
  t311 = extract<55:48>(v2051)
  t312 = extract<47:40>(v2051)
  t313 = extract<39:32>(v2051)
  t314 = extract<31:24>(v2051)
  t315 = extract<23:16>(v2051)
  t316 = extract<15:8>(v2051)
  t317 = extract<63:56>(v2805)
  t318 = extract<55:48>(v2805)
  t319 = extract<47:40>(v2805)
  t320 = extract<39:32>(v2805)
  t321 = extract<31:24>(v2805)
  t322 = extract<23:16>(v2805)
  t323 = extract<15:8>(v2805)
  t324 = extract<63:56>(v2910)
  t325 = extract<55:48>(v2910)
  t326 = extract<47:40>(v2910)
  t327 = extract<39:32>(v2910)
  t328 = extract<31:24>(v2910)
  t329 = extract<23:16>(v2910)
  t330 = extract<15:8>(v2910)
  t331 = extract<63:56>(v2818)
  t332 = extract<55:48>(v2818)
  t333 = extract<47:40>(v2818)
  t334 = extract<39:32>(v2818)
  t335 = extract<31:24>(v2818)
  t336 = extract<23:16>(v2818)
  t337 = extract<15:8>(v2818)
  t338 = extract<63:56>(v3001)
  t339 = extract<55:48>(v3001)
  t340 = extract<47:40>(v3001)
  t341 = extract<39:32>(v3001)
  t342 = extract<31:24>(v3001)
  t343 = extract<23:16>(v3001)
  t344 = extract<15:8>(v3001)
  t345 = extract<63:56>(v3014)
  t346 = extract<55:48>(v3014)
  t347 = extract<47:40>(v3014)
  t348 = extract<39:32>(v3014)
  t349 = extract<31:24>(v3014)
  t350 = extract<23:16>(v3014)
  t351 = extract<15:8>(v3014)
  t352 = extract<63:56>(v3027)
  t353 = extract<55:48>(v3027)
  t354 = extract<47:40>(v3027)
  t355 = extract<39:32>(v3027)
  t356 = extract<31:24>(v3027)
  t357 = extract<23:16>(v3027)
  t358 = extract<15:8>(v3027)
  t359 = extract<63:56>(v3040)
  t360 = extract<55:48>(v3040)
  t361 = extract<47:40>(v3040)
  t362 = extract<39:32>(v3040)
  t363 = extract<31:24>(v3040)
  t364 = extract<23:16>(v3040)
  t365 = extract<15:8>(v3040)
  t366 = extract<63:56>(v3066)
  t367 = extract<55:48>(v3066)
  t368 = extract<47:40>(v3066)
  t369 = extract<39:32>(v3066)
  t370 = extract<31:24>(v3066)
  t371 = extract<23:16>(v3066)
  t372 = extract<15:8>(v3066)
  t373 = extract<63:56>(v3079)
  t374 = extract<55:48>(v3079)
  t375 = extract<47:40>(v3079)
  t376 = extract<39:32>(v3079)
  t377 = extract<31:24>(v3079)
  t378 = extract<23:16>(v3079)
  t379 = extract<15:8>(v3079)
  t380 = extract<63:56>(v4042)
  t381 = extract<55:48>(v4042)
  t382 = extract<47:40>(v4042)
  t383 = extract<39:32>(v4042)
  t384 = extract<31:24>(v4042)
  t385 = extract<23:16>(v4042)
  t386 = extract<15:8>(v4042)
  t387 = extract<63:56>(v4345)
  t388 = extract<55:48>(v4345)
  t389 = extract<47:40>(v4345)
  t390 = extract<39:32>(v4345)
  t391 = extract<31:24>(v4345)
  t392 = extract<23:16>(v4345)
  t393 = extract<15:8>(v4345)
  t394 = extract<63:56>(v4360)
  t395 = extract<55:48>(v4360)
  t396 = extract<47:40>(v4360)
  t397 = extract<39:32>(v4360)
  t398 = extract<31:24>(v4360)
  t399 = extract<23:16>(v4360)
  t400 = extract<15:8>(v4360)
  t401 = extract<63:56>(v4375)
  t402 = extract<55:48>(v4375)
  t403 = extract<47:40>(v4375)
  t404 = extract<39:32>(v4375)
  t405 = extract<31:24>(v4375)
  t406 = extract<23:16>(v4375)
  t407 = extract<15:8>(v4375)
  t408 = (v4479 - v4486)
  t409 = (extract<31:0>(v4498) & extract<31:0>(v4417))
  t410 = extract<63:56>(v4501)
  t411 = extract<55:48>(v4501)
  t412 = extract<47:40>(v4501)
  t413 = extract<39:32>(v4501)
  t414 = extract<31:24>(v4500)
  t415 = extract<23:16>(v4500)
  t416 = extract<15:8>(v4500)
  t417 = extract<63:56>(v5875)
  t418 = extract<55:48>(v5875)
  t419 = extract<47:40>(v5875)
  t420 = extract<39:32>(v5875)
  t421 = extract<31:24>(v5875)
  t422 = extract<23:16>(v5875)
  t423 = extract<15:8>(v5875)
  t424 = extract<31:0>(v6112)
  t425 = (v6114 & 0x1fffffff)
  t426 = (v6127 & 0xefc56c9)
  t427 = (v6130 + v6130)
  t428 = (0xefc56c9 + extract<31:0>(v6112))
  t429 = (v6147 & 0x1fffffff)
  t430 = -(v6138)
  t431 = (v6164 + extract<31:0>(v6112))
  t432 = (v6173 + 0xefc56c9)
  t433 = (v6182 & 0x1fffffff)
  t434 = extract<31:0>(v6201)
  t435 = (v6208 & 0x1fffffff)
  t436 = (extract<31:0>(v6221) & 0x1b050a06)
  t437 = (v6191 - v6156)
  t438 = (v6156 - v6117)
  t439 = ((extract<31:0>(v6201) + 0xd828503) + zext<?>(v6255))
  t440 = (v6261 - v6228)
  t441 = (v6272 - extract<31:0>(v6251))
  t442 = (v6281 & 0x1fffffff)
  t443 = (v6261 & 0x1fffffff)
  t444 = (v6314 - v6211)
  t445 = (v6306 - v6314)
  t446 = extract<63:56>(v5883)
  t447 = extract<55:48>(v5883)
  t448 = extract<47:40>(v5883)
  t449 = extract<39:32>(v5883)
  t450 = extract<31:24>(v5883)
  t451 = extract<23:16>(v5883)
  t452 = extract<15:8>(v5883)
  t453 = extract<63:56>(v6102)
  t454 = extract<55:48>(v6102)
  t455 = extract<47:40>(v6102)
  t456 = extract<39:32>(v6102)
  t457 = extract<31:24>(v6102)
  t458 = extract<23:16>(v6102)
  t459 = extract<15:8>(v6102)
  t460 = (v6228 | extract<31:0>(v6251))
  t461 = -(v6415)
  t462 = (v6423 & 0x1fffffff)
  t463 = ((extract<7:0>(v6324) + zext<?>(v6333)) - (((((~(v6245) & ~(v6249)) == 1) ? 0x1 : 0x0) & ((v6437 == 1) ? 0x1 : 0x0)) | (((~(v6349) & ~(v6353)) == 1) ? 0x1 : 0x0)))
  t464 = zext<?>(v6472)
  t465 = extract<63:56>(v6510)
  t466 = extract<55:48>(v6510)
  t467 = extract<47:40>(v6510)
  t468 = extract<39:32>(v6510)
  t469 = extract<31:24>(v6510)
  t470 = extract<23:16>(v6510)
  t471 = extract<15:8>(v6510)
  t472 = extract<63:56>(v6578)
  t473 = extract<55:48>(v6578)
  t474 = extract<47:40>(v6578)
  t475 = extract<39:32>(v6578)
  t476 = extract<31:24>(v6578)
  t477 = extract<23:16>(v6578)
  t478 = extract<15:8>(v6578)
  t479 = extract<63:56>(v6662)
  t480 = extract<55:48>(v6662)
  t481 = extract<47:40>(v6662)
  t482 = extract<39:32>(v6662)
  t483 = extract<63:56>(v6719)
  t484 = extract<55:48>(v6719)
  t485 = extract<47:40>(v6719)
  t486 = extract<39:32>(v6719)
  t487 = extract<31:24>(v6719)
  t488 = extract<23:16>(v6719)
  t489 = extract<15:8>(v6719)
  t490 = extract<63:56>(v6843)
  t491 = extract<55:48>(v6843)
  t492 = extract<47:40>(v6843)
  t493 = extract<39:32>(v6843)
  t494 = extract<31:24>(v6843)
  t495 = extract<23:16>(v6843)
  t496 = extract<15:8>(v6843)
  t497 = extract<63:56>(v6866)
  t498 = extract<55:48>(v6866)
  t499 = extract<47:40>(v6866)
  t500 = extract<39:32>(v6866)
  t501 = extract<31:24>(v6866)
  t502 = extract<23:16>(v6866)
  t503 = extract<15:8>(v6866)
  t504 = extract<63:56>(v6951)
  t505 = extract<55:48>(v6951)
  t506 = extract<47:40>(v6951)
  t507 = extract<39:32>(v6951)
  t508 = extract<31:24>(v6951)
  t509 = extract<23:16>(v6951)
  t510 = extract<15:8>(v6951)
  t511 = extract<63:56>(v7104)
  t512 = extract<55:48>(v7104)
  t513 = extract<47:40>(v7104)
  t514 = extract<39:32>(v7104)
  t515 = extract<31:24>(v7104)
  t516 = extract<23:16>(v7104)
  t517 = extract<15:8>(v7104)
  t518 = extract<63:56>(v7239)
  t519 = extract<55:48>(v7239)
  t520 = extract<47:40>(v7239)
  t521 = extract<39:32>(v7239)
  t522 = extract<31:24>(v7239)
  t523 = extract<23:16>(v7239)
  t524 = extract<15:8>(v7239)
  t525 = extract<63:56>(v7436)
  t526 = extract<55:48>(v7436)
  t527 = extract<47:40>(v7436)
  t528 = extract<39:32>(v7436)
  t529 = extract<31:24>(v7436)
  t530 = extract<23:16>(v7436)
  t531 = extract<15:8>(v7436)
  t532 = extract<63:56>(v7563)
  t533 = extract<55:48>(v7563)
  t534 = extract<47:40>(v7563)
  t535 = extract<39:32>(v7563)
  t536 = extract<31:24>(v7563)
  t537 = extract<23:16>(v7563)
  t538 = extract<15:8>(v7563)
  t539 = extract<63:56>(v7670)
  t540 = extract<55:48>(v7670)
  t541 = extract<47:40>(v7670)
  t542 = extract<39:32>(v7670)
  t543 = extract<31:24>(v7670)
  t544 = extract<23:16>(v7670)
  t545 = extract<15:8>(v7670)
  t546 = extract<63:56>(v7735)
  t547 = extract<55:48>(v7735)
  t548 = extract<47:40>(v7735)
  t549 = extract<39:32>(v7735)
  t550 = extract<31:24>(v7735)
  t551 = extract<23:16>(v7735)
  t552 = extract<15:8>(v7735)
  t553 = extract<63:56>(v7950)
  t554 = extract<55:48>(v7950)
  t555 = extract<47:40>(v7950)
  t556 = extract<39:32>(v7950)
  t557 = extract<31:24>(v7950)
  t558 = extract<23:16>(v7950)
  t559 = extract<15:8>(v7950)
  t560 = extract<63:56>(v7940)
  t561 = extract<55:48>(v7940)
  t562 = extract<47:40>(v7940)
  t563 = extract<39:32>(v7940)
  t564 = extract<31:24>(v7940)
  t565 = extract<23:16>(v7940)
  t566 = extract<15:8>(v7940)
  t567 = extract<63:56>(v7906)
  t568 = extract<55:48>(v7906)
  t569 = extract<47:40>(v7906)
  t570 = extract<39:32>(v7906)
  t571 = extract<31:24>(v7906)
  t572 = extract<23:16>(v7906)
  t573 = extract<15:8>(v7906)
  t574 = (v7962 & v8081)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x182291ea8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x182255db9: mov rbp, rsp
    rbp = v2770;

    // 0x182255dc3: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x182255dce: mov rax, qword ptr [r12 + 8]
    rax = v2056;

    // 0x182255dd7: mov r10, qword ptr [r12 + 0x38]
    r10 = v2053;

    // 0x182255ddc: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x182255e07: mov rdx, rax
    rdx = v2850;

    // 0x182255e0a: mov rbx, rax
    rbx = v2850;

    // 0x182255e0d: sub rdx, r10
    rdx = t1;

    // 0x182255e1d: lea r8, [rax + rdx]
    r8 = t2;

    // 0x182255e21: imul r8, rcx
    r8 = v2874;

    // 0x182255e25: mov r14, rcx
    r14 = v2848;

    // 0x182255e3b: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x182255e4b: add rax, r9
    rax = t3;

    // 0x182255e52: sub rax, r10
    rax = t4;

    // 0x182255e55: sub rax, r8
    rax = t5;

    // 0x182255e58: add rdi, r10
    rdi = t6;

    // 0x182255e5b: add rdi, r8
    rdi = t7;

    // 0x182255e6a: imul rax, rsi
    rax = v2952;

    // 0x182255e6e: add rdi, rax
    rdi = t8;

    // 0x182255e71: mov rax, qword ptr [r12 + 0x30]
    rax = v2049;

    // 0x182255e7d: mov rax, qword ptr [r12 + 0x68]
    rax = v2050;

    // 0x182255e86: mov rax, qword ptr [r12 + 0xd8]
    rax = v2059;

    // 0x182255e95: mov rax, qword ptr [r12 + 0x130]
    rax = v2057;

    // 0x182255ea4: mov rcx, qword ptr [r12 + 0x148]
    rcx = v2484;

    // 0x182255eb0: mov rax, qword ptr [r12 + 0x160]
    rax = v2048;

    // 0x182255ebf: mov rax, qword ptr [r12 + 0x168]
    rax = v2051;

    // 0x182255ece: mov rax, qword ptr [r12 + 0x188]
    rax = v2598;

    // 0x182255eda: mov r13, qword ptr [r12 + 0x190]
    r13 = v2652;

    // 0x182255efa: mov r10, rax
    r10 = v3109;

    // 0x182255f14: mov rdi, rbx
    rdi = v2854;

    // 0x182255f2b: imul rbx, r14
    rbx = v3160;

    // 0x182255f2f: mov r14, rax
    r14 = v3109;

    // 0x182255f4a: add r9, r14
    r9 = v3214;

    // 0x182255f53: imul r9, rsi
    r9 = v3222;

    // 0x182255f71: sub r9, rax
    r9 = v3267;

    // 0x182255f81: imul r10, rsi
    r10 = v3296;

    // 0x182255f85: add r10, rax
    r10 = v3304;

    // 0x182255fbb: mov r11, rax
    r11 = v3353;

    // 0x182256009: imul r10, rsi
    r10 = v3412;

    // 0x18225601c: mov rcx, qword ptr [rbp - 8]
    rcx = v2848;

    // 0x182256020: imul r8, rcx
    r8 = v3455;

    // 0x182256024: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2805;

    // 0x182256028: lea r10, [r11 + rbx]
    r10 = t9;

    // 0x18225602c: sub r10, r8
    r10 = t10;

    // 0x18225602f: imul r10, rsi
    r10 = v3467;

    // 0x182256057: imul r9, rcx
    r9 = v3517;

    // 0x182256088: imul r10, rsi
    r10 = v3556;

    // 0x1822560c7: mov rdi, rax
    rdi = v3642;

    // 0x1822560ca: imul rdi, rsi
    rdi = v3661;

    // 0x18225611d: imul r9, rcx
    r9 = v3737;

    // 0x182256157: imul r10, rax
    r10 = v3806;

    // 0x182256181: imul r11, rsi
    r11 = v3845;

    // 0x182256195: mov r8, qword ptr [rbp - 0x18]
    r8 = v3092;

    // 0x1822561b0: imul r10, rcx
    r10 = v3902;

    // 0x1822561df: imul r11, rsi
    r11 = v3974;

    // 0x1822561fa: add r10, r11
    r10 = v3982;

    // 0x182256201: imul rdx, rcx
    rdx = v2856;

    // 0x182256205: mov rax, qword ptr [rbp - 0x10]
    rax = v2818;

    // 0x182256209: mov r13, rax
    r13 = v4038;

    // 0x18225620c: add rax, rdx
    rax = t11;

    // 0x182256220: sub r8, rdx
    r8 = t12;

    // 0x18225622d: add r10, r8
    r10 = t13;

    // 0x18225623a: mov rdi, rbx
    rdi = v3463;

    // 0x18225623d: xor rbx, r8
    rbx = t14;

    // 0x182256240: imul rbx, r8
    rbx = t15;

    // 0x182256244: mov rcx, rbx
    rcx = v4099;

    // 0x182256247: shr rcx, 0x3c
    rcx = t16;

    // 0x18225624b: mov r11, rbx
    r11 = v4099;

    // 0x18225624e: shr r11, 0x20
    r11 = t17;

    // 0x182256252: shr r11, cl
    r11 = t18;

    // 0x18225625f: mov r15, rdi
    r15 = v4090;

    // 0x182256262: xor r15, r14
    r15 = t19;

    // 0x182256265: imul r15, r14
    r15 = t20;

    // 0x182256269: mov rcx, r15
    rcx = v4139;

    // 0x18225626c: shr rcx, 0x3c
    rcx = t21;

    // 0x182256270: mov rax, r15
    rax = v4139;

    // 0x182256273: shr rax, 0x20
    rax = t22;

    // 0x182256277: shr rax, cl
    rax = t23;

    // 0x18225627a: xor r11, rbx
    r11 = t24;

    // 0x18225627d: imul r11, r8
    r11 = t25;

    // 0x182256281: xor rax, r15
    rax = t26;

    // 0x182256284: imul rax, r14
    rax = t27;

    // 0x182256292: mov r14, rdi
    r14 = v4090;

    // 0x182256295: xor r14, rbx
    r14 = t28;

    // 0x182256298: imul r14, rbx
    r14 = t29;

    // 0x18225629c: mov rcx, r14
    rcx = v4201;

    // 0x18225629f: shr rcx, 0x3c
    rcx = t30;

    // 0x1822562a3: mov r8, r14
    r8 = v4201;

    // 0x1822562a6: shr r8, 0x20
    r8 = t31;

    // 0x1822562aa: shr r8, cl
    r8 = t32;

    // 0x1822562ad: xor r8, r14
    r8 = t33;

    // 0x1822562b0: imul r8, rbx
    r8 = t34;

    // 0x1822562b4: xor r8, r11
    r8 = t35;

    // 0x1822562c1: mov r14, rdi
    r14 = v4090;

    // 0x1822562c4: xor r14, rbx
    r14 = t36;

    // 0x1822562c7: imul r14, rbx
    r14 = t37;

    // 0x1822562cb: mov rcx, r14
    rcx = v4259;

    // 0x1822562ce: shr rcx, 0x3c
    rcx = t38;

    // 0x1822562d2: mov r15, r14
    r15 = v4259;

    // 0x1822562d5: shr r15, 0x20
    r15 = t39;

    // 0x1822562d9: shr r15, cl
    r15 = t40;

    // 0x1822562e6: xor rcx, r8
    rcx = t41;

    // 0x1822562e9: xor r15, r14
    r15 = t42;

    // 0x1822562ec: imul r15, rbx
    r15 = t43;

    // 0x1822562f0: xor r15, r11
    r15 = t44;

    // 0x1822562fd: xor r14, r15
    r14 = t45;

    // 0x182256304: sub r13, rdx
    r13 = t46;

    // 0x18225630b: imul r13, rsi
    r13 = v4326;

    // 0x182256313: imul r10, rsi
    r10 = v4080;

    // 0x18225631b: xor rax, r11
    rax = t47;

    // 0x18225632f: add r8, rax
    r8 = t48;

    // 0x182256334: or r14, rcx
    r14 = t49;

    // 0x182256337: sete bl
    rbx = t50;

    // 0x182256344: xor rdi, r14
    rdi = t51;

    // 0x182256347: imul rdi, r14
    rdi = t52;

    // 0x18225634b: mov rcx, rdi
    rcx = v4428;

    // 0x18225634e: shr rcx, 0x3c
    rcx = t53;

    // 0x182256356: mov r12, rdi
    r12 = v4428;

    // 0x182256359: shr r12, 0x20
    r12 = t54;

    // 0x18225635d: shr r12, cl
    r12 = t55;

    // 0x182256360: xor r12, rdi
    r12 = t56;

    // 0x182256363: imul r12, r14
    r12 = t57;

    // 0x182256367: xor r12, r11
    r12 = t58;

    // 0x18225637c: sete al
    rax = t59;

    // 0x18225637f: and eax, ebx
    rax = t60;

    // 0x182256392: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3092;

    // 0x182256396: mov r11, rdx
    r11 = v4521;

    // 0x182256399: xor r11, r14
    r11 = v4519;

    // 0x1822563a0: mov rcx, r11
    rcx = v4532;

    // 0x1822563a7: mov rbx, r11
    rbx = v4532;

    // 0x1822563be: mov r12, rdx
    r12 = v4521;

    // 0x1822563c1: mov rsi, rdx
    rsi = v4521;

    // 0x1822563c4: xor r12, r15
    r12 = v4568;

    // 0x1822563cb: mov rcx, r12
    rcx = v4581;

    // 0x1822563d2: mov r11, r12
    r11 = v4581;

    // 0x1822563f4: mov r15, rdx
    r15 = v4521;

    // 0x1822563f7: xor r15, r14
    r15 = v4632;

    // 0x1822563fe: mov rcx, r15
    rcx = v4643;

    // 0x182256405: mov r12, r15
    r12 = v4643;

    // 0x182256433: imul r8, rax
    r8 = t61;

    // 0x182256437: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2820;

    // 0x18225643d: mov rdx, qword ptr [rbp - 8]
    rdx = v2848;

    // 0x182256451: sub rbx, r8
    rbx = t62;

    // 0x182256454: imul rbx, rax
    rbx = v4738;

    // 0x182256469: mov r12, rsi
    r12 = v4572;

    // 0x18225646c: xor r12, r15
    r12 = v4759;

    // 0x182256473: mov rcx, r12
    rcx = v4770;

    // 0x18225647a: mov r13, r12
    r13 = v4770;

    // 0x18225648e: mov rax, qword ptr [rbp - 0x30]
    rax = v4015;

    // 0x1822564cb: mov r9, rsi
    r9 = v4572;

    // 0x1822564ce: xor r9, rdx
    r9 = v4873;

    // 0x1822564d5: mov rcx, r9
    rcx = v4884;

    // 0x1822564dc: mov r10, r9
    r10 = v4884;

    // 0x1822564f0: add rbx, r8
    rbx = t63;

    // 0x1822564f3: sub r10, rbx
    r10 = t64;

    // 0x182256500: add r9, r10
    r9 = t65;

    // 0x182256507: add r9, rbx
    r9 = v4931;

    // 0x182256514: mov r13, rsi
    r13 = v4572;

    // 0x182256517: mov r11, rsi
    r11 = v4572;

    // 0x18225651a: xor r11, r10
    r11 = v4969;

    // 0x182256521: mov rcx, r11
    rcx = v4982;

    // 0x182256528: mov r8, r11
    r8 = v4982;

    // 0x18225653c: mov r14, rsi
    r14 = v4572;

    // 0x18225653f: xor r14, rbx
    r14 = v5011;

    // 0x182256546: mov rcx, r14
    rcx = v5022;

    // 0x18225654d: mov rdx, r14
    rdx = v5022;

    // 0x18225657f: mov r10, rsi
    r10 = v4572;

    // 0x182256582: xor r10, r8
    r10 = v5089;

    // 0x182256589: mov rcx, r10
    rcx = v5100;

    // 0x182256590: mov rbx, r10
    rbx = v5100;

    // 0x1822565b1: mov r15, rdi
    r15 = v4712;

    // 0x1822565b7: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3766;

    // 0x1822565c8: sub r10, r9
    r10 = t66;

    // 0x1822565d5: imul r10, rax
    r10 = v5171;

    // 0x1822565e9: mov r11, r13
    r11 = v4971;

    // 0x1822565ec: xor r11, r8
    r11 = v5205;

    // 0x1822565f3: mov rcx, r11
    rcx = v5216;

    // 0x1822565fa: mov r14, r11
    r14 = v5216;

    // 0x18225662d: mov r11, r13
    r11 = v4971;

    // 0x182256630: xor r11, r8
    r11 = v5289;

    // 0x182256637: mov rcx, r11
    rcx = v5300;

    // 0x18225663e: mov rdi, r11
    rdi = v5300;

    // 0x18225665b: sub rdi, r9
    rdi = t67;

    // 0x18225665e: sub rdi, r10
    rdi = t68;

    // 0x18225666b: mov rbx, r13
    rbx = v4971;

    // 0x18225666e: xor rbx, r11
    rbx = v5383;

    // 0x182256675: mov rcx, rbx
    rcx = v5394;

    // 0x18225667c: mov r8, rbx
    r8 = v5394;

    // 0x182256690: add rdx, rdi
    rdx = t69;

    // 0x1822566a4: mov rbx, r13
    rbx = v4971;

    // 0x1822566a7: xor rbx, r11
    rbx = v5444;

    // 0x1822566ae: mov rcx, rbx
    rcx = v5455;

    // 0x1822566b5: mov rdi, rbx
    rdi = v5455;

    // 0x1822566e0: mov r11, r13
    r11 = v4971;

    // 0x1822566e3: xor r11, r8
    r11 = v5511;

    // 0x1822566ea: mov rcx, r11
    rcx = v5522;

    // 0x1822566f1: mov r14, r11
    r14 = v5522;

    // 0x182256719: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2923;

    // 0x182256720: lea r8, [r10 + rdx]
    r8 = v5192;

    // 0x182256724: add r8, r9
    r8 = t70;

    // 0x182256731: sub r11, r8
    r11 = t71;

    // 0x18225673c: imul r11, rax
    r11 = v5605;

    // 0x182256751: mov r14, r13
    r14 = v4971;

    // 0x182256754: xor r14, rbx
    r14 = v5639;

    // 0x18225675b: mov rcx, r14
    rcx = v5650;

    // 0x182256762: mov r12, r14
    r12 = v5650;

    // 0x18225678b: mov r12, rax
    r12 = v5721;

    // 0x182256798: xor r13, rsi
    r13 = v5725;

    // 0x18225679f: mov rcx, r13
    rcx = v5734;

    // 0x1822567a6: mov rbx, r13
    rbx = v5734;

    // 0x1822567c5: mov rax, rbx
    rax = v5783;

    // 0x1822567c8: sub rax, r9
    rax = t72;

    // 0x1822567cb: sub rax, r10
    rax = t73;

    // 0x1822567ce: sub rax, rdx
    rax = v5811;

    // 0x1822567d1: sub rax, r11
    rax = t74;

    // 0x1822567de: add rcx, rax
    rcx = t75;

    // 0x1822567e1: add r8, qword ptr [rbp - 0x90]
    r8 = t76;

    // 0x1822567e8: add r8, r11
    r8 = t77;

    // 0x1822567f5: add rax, r8
    rax = t78;

    // 0x1822567fc: add rax, rcx
    rax = v5863;

    // 0x1822567ff: mov r15, rax
    r15 = v5875;

    // 0x182256813: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2820;

    // 0x18225681a: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3053;

    // 0x182256828: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2805;

    // 0x18225682c: sub rax, rsi
    rax = t79;

    // 0x182256839: add rcx, rax
    rcx = t80;

    // 0x18225683c: mov rax, qword ptr [rbp - 0x30]
    rax = v4855;

    // 0x182256840: or rax, qword ptr [rbp - 0x38]
    rax = v4718;

    // 0x182256848: imul rcx, rax
    rcx = v5940;

    // 0x182256863: mov rdx, rax
    rdx = v5981;

    // 0x182256866: sub rdx, rsi
    rdx = t81;

    // 0x182256869: sub rdx, rcx
    rdx = t82;

    // 0x182256876: add rax, rdx
    rax = t83;

    // 0x182256879: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5331;

    // 0x18225687d: mov r14, qword ptr [rbp - 0xb8]
    r14 = v5179;

    // 0x182256884: or rdx, r14
    rdx = v6030;

    // 0x18225688e: imul rax, rdx
    rax = v6020;

    // 0x182256892: add rax, rcx
    rax = t84;

    // 0x182256895: add rsi, rax
    rsi = t85;

    // 0x182256898: mov rcx, r12
    rcx = v5765;

    // 0x18225689b: or rcx, qword ptr [rbp - 8]
    rcx = v5613;

    // 0x1822568a3: neg rax
    rax = t86;

    // 0x1822568a6: imul rax, rcx
    rax = v6090;

    // 0x1822568aa: add rax, rsi
    rax = t87;

    // 0x1822568b2: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3027;

    // 0x1822568b9: mov ebx, r11d
    rbx = t88;

    // 0x1822568bc: and ebx, edx
    rbx = t89;

    // 0x1822568c4: mov ecx, r11d
    rcx = t90;

    // 0x1822568c7: and ecx, r10d
    rcx = t91;

    // 0x1822568ca: add ecx, ecx
    rcx = t92;

    // 0x1822568cc: add r10d, r11d
    r10 = t93;

    // 0x1822568cf: and r10d, edx
    r10 = t94;

    // 0x1822568d2: neg ecx
    rcx = t95;

    // 0x1822568d4: add ecx, r11d
    rcx = t96;

    // 0x1822568d7: add ecx, 0xefc56c9
    rcx = t97;

    // 0x1822568dd: and ecx, edx
    rcx = t98;

    // 0x1822568df: mov r8, r11
    r8 = v6112;

    // 0x1822568e2: shr r8, 0x1d
    r8 = t99;

    // 0x1822568e6: mov r9d, r8d
    r9 = t100;

    // 0x1822568e9: and r9d, edx
    r9 = t101;

    // 0x1822568ec: mov rdi, r11
    rdi = v6112;

    // 0x1822568ef: shr rdi, 0x1c
    rdi = t102;

    // 0x1822568f3: and edi, 0x1b050a06
    rdi = t103;

    // 0x1822568fe: seta sil
    rsi = t104;

    // 0x182256905: adc r8d, 0xd828503
    r8 = t105;

    // 0x18225690c: mov r10d, r8d
    r10 = t105;

    // 0x18225690f: sub r10d, edi
    r10 = t106;

    // 0x182256912: sub r10d, esi
    r10 = t107;

    // 0x182256915: mov ebx, r10d
    rbx = t107;

    // 0x182256918: shl r10, 0x1d
    r10 = t108;

    // 0x18225691c: or rcx, r10
    rcx = t109;

    // 0x18225691f: and ebx, edx
    rbx = t110;

    // 0x182256921: and r8d, edx
    r8 = t111;

    // 0x182256924: mov r10, r11
    r10 = v6112;

    // 0x182256927: shr r10, 0x3a
    r10 = t112;

    // 0x18225692e: adc r10b, 0
    r10 = t113;

    // 0x182256939: mov r8, qword ptr [rbp - 0x50]
    r8 = v4345;

    // 0x18225693d: mov rdx, qword ptr [r8 + rdx]
    rdx = v3434;

    // 0x182256945: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4042;

    // 0x182256949: mov r8, qword ptr [rbp - 0x48]
    r8 = v4360;

    // 0x182256955: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2673;

    // 0x182256960: seta al
    rax = t114;

    // 0x182256963: or edi, esi
    rdi = t115;

    // 0x182256965: neg edi
    rdi = t116;

    // 0x18225696d: sete dl
    rdx = t117;

    // 0x182256970: and sil, dl
    rsi = t118;

    // 0x182256973: or sil, al
    rsi = t119;

    // 0x182256976: sub r10b, sil
    r10 = t120;

    // 0x182256983: and rdx, rcx
    rdx = t121;

    // 0x182256986: movzx eax, r10b
    rax = t122;

    // 0x18225698a: shl rax, 0x3a
    rax = t123;

    // 0x18225698e: or rdx, rax
    rdx = t124;

    // 0x18225699b: mov r15, qword ptr [rbp - 0x88]
    r15 = v4501;

    // 0x1822569a2: imul rbx, r15
    rbx = t125;

    // 0x1822569b0: add rcx, rbx
    rcx = t126;

    // 0x1822569b3: mov rax, qword ptr [rbp - 0x38]
    rax = v4718;

    // 0x1822569b7: imul rcx, rax
    rcx = v6500;

    // 0x1822569bf: sub rbx, rcx
    rbx = t127;

    // 0x1822569cc: add rsi, rbx
    rsi = t128;

    // 0x1822569cf: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4855;

    // 0x1822569de: sub rbx, rsi
    rbx = v6525;

    // 0x1822569eb: add rdi, rbx
    rdi = t129;

    // 0x1822569ee: imul rdi, r14
    rdi = v6570;

    // 0x1822569f9: sub rbx, rdi
    rbx = t130;

    // 0x182256a06: add rdi, rbx
    rdi = t131;

    // 0x182256a09: mov r13, qword ptr [rbp - 0x28]
    r13 = v5331;

    // 0x182256a18: or r13, rcx
    r13 = v6543;

    // 0x182256a1b: mov r8, r14
    r8 = v6030;

    // 0x182256a21: mov r9, qword ptr [rbp - 8]
    r9 = v5613;

    // 0x182256a25: or rax, r9
    rax = v6508;

    // 0x182256a2b: mov rcx, r13
    rcx = v6628;

    // 0x182256a2e: or rcx, r15
    rcx = v6492;

    // 0x182256a3c: or rax, r12
    rax = v6653;

    // 0x182256a3f: or rax, rcx
    rax = t132;

    // 0x182256a42: mov rsi, qword ptr [rbp - 0x140]
    rsi = v2976;

    // 0x182256a49: sub rsi, rdx
    rsi = t133;

    // 0x182256a4c: imul rax, rsi
    rax = t134;

    // 0x182256a50: add rax, rdx
    rax = t135;

    // 0x182256a53: mov r14, qword ptr [rbp - 0x78]
    r14 = v2673;

    // 0x182256a5b: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3001;

    // 0x182256a62: sub rcx, rdx
    rcx = t136;

    // 0x182256a65: mov rax, rcx
    rax = v6742;

    // 0x182256a68: imul rax, r15
    rax = t137;

    // 0x182256a6c: or r13, r8
    r13 = v6637;

    // 0x182256a6f: mov rdi, r11
    rdi = v6112;

    // 0x182256a72: sub rdi, rdx
    rdi = t138;

    // 0x182256a75: sub rdi, rax
    rdi = t139;

    // 0x182256a78: imul rdi, r13
    rdi = v6773;

    // 0x182256a7c: add rdi, rax
    rdi = t140;

    // 0x182256a7f: add rdx, rdi
    rdx = t141;

    // 0x182256a82: mov rax, rsi
    rax = v6707;

    // 0x182256a85: sub rax, rdi
    rax = t142;

    // 0x182256a88: sub rcx, rdi
    rcx = t143;

    // 0x182256a8b: imul rax, r9
    rax = v6803;

    // 0x182256a8f: add rdx, rax
    rdx = t144;

    // 0x182256a92: sub rcx, rax
    rcx = t145;

    // 0x182256a99: add rcx, rdx
    rcx = v6823;

    // 0x182256aa0: mov r12, r14
    r12 = v6727;

    // 0x182256aa3: mov rax, qword ptr [rbp - 0x60]
    rax = v3361;

    // 0x182256aa7: add rax, qword ptr [rbp - 0x150]
    rax = t146;

    // 0x182256ab2: imul rax, r15
    rax = t147;

    // 0x182256ac0: mov r9, qword ptr [rbp - 0x40]
    r9 = v2820;

    // 0x182256ac7: mov r14, qword ptr [rbp - 0x128]
    r14 = v3331;

    // 0x182256ace: add r14, rax
    r14 = t148;

    // 0x182256ade: sub rsi, r14
    rsi = t149;

    // 0x182256aeb: add rdi, rsi
    rdi = t150;

    // 0x182256afb: mov r9, qword ptr [rbp - 0x68]
    r9 = v3014;

    // 0x182256aff: mov r10, qword ptr [rbp - 0x138]
    r10 = v3109;

    // 0x182256b06: sub r9, r10
    r9 = v6947;

    // 0x182256b0d: imul r9, r15
    r9 = t151;

    // 0x182256b11: add r10, r9
    r10 = v6970;

    // 0x182256b14: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3053;

    // 0x182256b18: sub rcx, r10
    rcx = t152;

    // 0x182256b1b: mov r15, r10
    r15 = v6974;

    // 0x182256b1e: add rdx, rcx
    rdx = t153;

    // 0x182256b21: add rcx, rsi
    rcx = t154;

    // 0x182256b24: mov r10, rcx
    r10 = v7002;

    // 0x182256b27: sub rsi, r14
    rsi = t155;

    // 0x182256b2a: mov r14, qword ptr [rbp - 0x18]
    r14 = v5950;

    // 0x182256b2e: imul rdi, r14
    rdi = v6930;

    // 0x182256b32: sub rsi, rdi
    rsi = t156;

    // 0x182256b3f: add rcx, rsi
    rcx = t157;

    // 0x182256b42: mov r11, qword ptr [rbp - 0xc0]
    r11 = v6032;

    // 0x182256b49: imul rcx, r11
    rcx = v7036;

    // 0x182256b4d: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6866;

    // 0x182256b51: sub rsi, rax
    rsi = t158;

    // 0x182256b54: sub rsi, rdi
    rsi = t159;

    // 0x182256b57: sub rsi, rcx
    rsi = t160;

    // 0x182256b5a: imul rsi, qword ptr [rbp - 0x20]
    rsi = v7068;

    // 0x182256b5f: add rax, qword ptr [rbp - 0x120]
    rax = t161;

    // 0x182256b66: add rax, rdi
    rax = t162;

    // 0x182256b69: add rax, rcx
    rax = t163;

    // 0x182256b6c: add rax, rsi
    rax = t164;

    // 0x182256b74: imul rdx, r14
    rdx = v6994;

    // 0x182256b78: sub r10, rdx
    r10 = t165;

    // 0x182256b85: add rax, r10
    rax = t166;

    // 0x182256b88: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6376;

    // 0x182256b8c: sub rcx, r15
    rcx = t167;

    // 0x182256b8f: lea rsi, [r15 + rdx]
    rsi = t168;

    // 0x182256b93: sub rcx, rdx
    rcx = t169;

    // 0x182256b96: add rdx, r9
    rdx = t170;

    // 0x182256b99: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6951;

    // 0x182256b9d: sub rdi, rdx
    rdi = t171;

    // 0x182256ba0: imul rax, r11
    rax = v7137;

    // 0x182256ba4: add rsi, rax
    rsi = t172;

    // 0x182256ba7: sub rcx, rax
    rcx = t173;

    // 0x182256baa: sub rdi, rax
    rdi = t174;

    // 0x182256bad: mov r15, qword ptr [rbp - 8]
    r15 = v5613;

    // 0x182256bb1: imul rcx, r15
    rcx = v7195;

    // 0x182256bb5: add rsi, rcx
    rsi = t175;

    // 0x182256bb8: sub rdi, rcx
    rdi = t176;

    // 0x182256bbb: mov r14, qword ptr [rbp - 0x98]
    r14 = v5765;

    // 0x182256bc6: add rdi, rsi
    rdi = v7217;

    // 0x182256bce: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3066;

    // 0x182256bd5: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3605;

    // 0x182256bdc: sub rcx, rsi
    rcx = t177;

    // 0x182256be9: add rax, rcx
    rax = t178;

    // 0x182256bec: mov rcx, rax
    rcx = v7272;

    // 0x182256bef: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4501;

    // 0x182256bf6: imul rcx, rdi
    rcx = t179;

    // 0x182256bfa: mov r9, qword ptr [rbp - 0xd8]
    r9 = v5909;

    // 0x182256c04: sub r9, rcx
    r9 = t180;

    // 0x182256c11: add rdx, r9
    rdx = t181;

    // 0x182256c14: imul rdx, qword ptr [rbp - 0x18]
    rdx = v7308;

    // 0x182256c19: add rdx, rcx
    rdx = t182;

    // 0x182256c1c: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5981;

    // 0x182256c23: sub rcx, rdx
    rcx = t183;

    // 0x182256c26: sub rcx, rsi
    rcx = t184;

    // 0x182256c29: mov rsi, rcx
    rsi = v7338;

    // 0x182256c36: add rcx, rsi
    rcx = t185;

    // 0x182256c39: imul rcx, r11
    rcx = v7350;

    // 0x182256c3d: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3642;

    // 0x182256c44: sub rsi, rdx
    rsi = t186;

    // 0x182256c47: sub rax, rdx
    rax = t187;

    // 0x182256c4a: add rdx, qword ptr [rbp - 0x110]
    rdx = t188;

    // 0x182256c51: sub rsi, rcx
    rsi = t189;

    // 0x182256c54: sub rax, rcx
    rax = t190;

    // 0x182256c57: add rdx, rcx
    rdx = t191;

    // 0x182256c5a: imul rsi, r15
    rsi = v7388;

    // 0x182256c5e: sub rax, rsi
    rax = t192;

    // 0x182256c61: add rdx, rsi
    rdx = t193;

    // 0x182256c68: add rdx, rax
    rdx = v7424;

    // 0x182256c73: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3079;

    // 0x182256c7a: mov r9, qword ptr [rbp - 0x10]
    r9 = v6376;

    // 0x182256c7e: sub rcx, r9
    rcx = v7455;

    // 0x182256c81: mov rax, rcx
    rax = v7459;

    // 0x182256c84: imul rax, rdi
    rax = t194;

    // 0x182256c88: mov rsi, rdi
    rsi = v7282;

    // 0x182256c8b: add r9, rax
    r9 = v7469;

    // 0x182256c8e: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3040;

    // 0x182256c95: sub rdx, r9
    rdx = t195;

    // 0x182256c98: imul rdx, r13
    rdx = v7485;

    // 0x182256c9c: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6359;

    // 0x182256ca0: sub rdi, r9
    rdi = t196;

    // 0x182256ca3: add r9, rdx
    r9 = t197;

    // 0x182256ca6: sub rdi, rdx
    rdi = t198;

    // 0x182256ca9: add rdx, rax
    rdx = t199;

    // 0x182256cac: sub rcx, rdx
    rcx = t200;

    // 0x182256caf: imul rdi, r15
    rdi = v7515;

    // 0x182256cb3: add r9, rdi
    r9 = t201;

    // 0x182256cb6: sub rcx, rdi
    rcx = t202;

    // 0x182256cbd: add rcx, r9
    rcx = v7543;

    // 0x182256cc8: or r8, qword ptr [rbp - 0x38]
    r8 = t203;

    // 0x182256ce1: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3902;

    // 0x182256ce8: imul r8, rdx
    r8 = t204;

    // 0x182256cec: sub rax, r8
    rax = t205;

    // 0x182256cf9: add rcx, rax
    rcx = t206;

    // 0x182256cfc: sub rdx, r8
    rdx = t207;

    // 0x182256cff: add r8, qword ptr [rbp - 0xf8]
    r8 = t208;

    // 0x182256d06: imul rcx, r15
    rcx = v7622;

    // 0x182256d0a: sub rdx, rcx
    rdx = t209;

    // 0x182256d0d: add r8, rcx
    r8 = t210;

    // 0x182256d14: add r8, rdx
    r8 = v7658;

    // 0x182256d1f: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4375;

    // 0x182256d26: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5783;

    // 0x182256d2a: sub rdx, rcx
    rdx = t211;

    // 0x182256d37: add rax, rdx
    rax = t212;

    // 0x182256d3a: add rcx, qword ptr [rbp - 0x90]
    rcx = t213;

    // 0x182256d41: mov rdx, rcx
    rdx = v7711;

    // 0x182256d4e: add rcx, rdx
    rcx = t214;

    // 0x182256d55: add rcx, rax
    rcx = v7723;

    // 0x182256d6a: imul rax, rsi
    rax = t215;

    // 0x182256d6e: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v6613;

    // 0x182256d75: sub rbx, rsi
    rbx = v6593;

    // 0x182256d82: add rcx, rbx
    rcx = t216;

    // 0x182256d85: imul rcx, r15
    rcx = v7772;

    // 0x182256d89: sub rbx, rcx
    rbx = t217;

    // 0x182256d96: add rdx, rbx
    rdx = t218;

    // 0x182256d9d: add rax, qword ptr [rbp - 0x130]
    rax = t219;

    // 0x182256da4: add rax, qword ptr [rbp - 0x48]
    rax = t220;

    // 0x182256da8: add rax, qword ptr [rbp - 0xb0]
    rax = v7814;

    // 0x182256daf: add rax, qword ptr [rbp - 0xa8]
    rax = t221;

    // 0x182256db6: add rax, rsi
    rax = v7830;

    // 0x182256db9: add rax, rcx
    rax = t222;

    // 0x182256dbc: add rax, rdx
    rax = v7846;

    // 0x182256dc9: add rcx, rax
    rcx = t223;

    // 0x182256dcc: add rcx, qword ptr [rbp - 0xd0]
    rcx = t224;

    // 0x182256dda: pop rbp
    rbp = v2057;

    // 0x18222283d: mov rsp, r12
    rsp = v6862;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6102;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = v6719;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6843;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v7104;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v7239;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v7436;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v7563;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7670;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7960;

    // 0x18005c632: mov rsi, rdx
    rsi = v7914;

    // 0x18005c635: imul rsi, r11
    rsi = t225;

    // 0x18005c639: mov rax, rsi
    rax = v8026;

    // 0x18005c63c: shr rax, 0x20
    rax = t226;

    // 0x18005c640: mov rcx, rsi
    rcx = v8026;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t227;

    // 0x18005c647: shr rax, cl
    rax = t228;

    // 0x18005c64a: xor rax, rsi
    rax = t229;

    // 0x18005c64d: imul rax, r11
    rax = t230;

    // 0x18005c651: xor rax, rdx
    rax = t231;

    // 0x18005c65e: imul rdx, rax
    rdx = t232;

    // 0x18005c66c: xor rcx, rdx
    rcx = t233;

    // 0x18005c67e: imul rax, rdx
    rax = t234;

    // 0x18005c68c: xor rsi, rax
    rsi = t235;

    // 0x18005c68f: mov r11, rcx
    r11 = v8081;

    // 0x18005c697: mov rax, r11
    rax = v8111;

    // 0x18005c69a: mul r10
    rax = t236;
    rdx = t237;

    // 0x18005c69d: div r8
    rax = t238;
    rdx = t239;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t240;
    *(uint8_t*)0x7fff001fee4e = t241;
    *(uint8_t*)0x7fff001fee4d = t242;
    *(uint8_t*)0x7fff001fee4c = t243;
    *(uint8_t*)0x7fff001fee4b = t244;
    *(uint8_t*)0x7fff001fee4a = t245;
    *(uint8_t*)0x7fff001fee49 = t246;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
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

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t247;
    *(uint8_t*)0x7fff001fee6e = t248;
    *(uint8_t*)0x7fff001fee6d = t249;
    *(uint8_t*)0x7fff001fee6c = t250;
    *(uint8_t*)0x7fff001fee6b = t251;
    *(uint8_t*)0x7fff001fee6a = t252;
    *(uint8_t*)0x7fff001fee69 = t253;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t254;
    *(uint8_t*)0x7fff001fee76 = t255;
    *(uint8_t*)0x7fff001fee75 = t256;
    *(uint8_t*)0x7fff001fee74 = t257;
    *(uint8_t*)0x7fff001fee73 = t258;
    *(uint8_t*)0x7fff001fee72 = t259;
    *(uint8_t*)0x7fff001fee71 = t260;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t261;
    *(uint8_t*)0x7fff001fee7e = t262;
    *(uint8_t*)0x7fff001fee7d = t263;
    *(uint8_t*)0x7fff001fee7c = t264;
    *(uint8_t*)0x7fff001fee7b = t265;
    *(uint8_t*)0x7fff001fee7a = t266;
    *(uint8_t*)0x7fff001fee79 = t267;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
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

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t268;
    *(uint8_t*)0x7fff001fee96 = t269;
    *(uint8_t*)0x7fff001fee95 = t270;
    *(uint8_t*)0x7fff001fee94 = t271;
    *(uint8_t*)0x7fff001fee93 = t272;
    *(uint8_t*)0x7fff001fee92 = t273;
    *(uint8_t*)0x7fff001fee91 = t274;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t275;
    *(uint8_t*)0x7fff001feeae = t276;
    *(uint8_t*)0x7fff001feead = t277;
    *(uint8_t*)0x7fff001feeac = t278;
    *(uint8_t*)0x7fff001feeab = t279;
    *(uint8_t*)0x7fff001feeaa = t280;
    *(uint8_t*)0x7fff001feea9 = t281;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t282;
    *(uint8_t*)0x7fff001fef1e = t283;
    *(uint8_t*)0x7fff001fef1d = t284;
    *(uint8_t*)0x7fff001fef1c = t285;
    *(uint8_t*)0x7fff001fef1b = t286;
    *(uint8_t*)0x7fff001fef1a = t287;
    *(uint8_t*)0x7fff001fef19 = t288;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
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

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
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

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t289;
    *(uint8_t*)0x7fff001fef5e = t290;
    *(uint8_t*)0x7fff001fef5d = t291;
    *(uint8_t*)0x7fff001fef5c = t292;
    *(uint8_t*)0x7fff001fef5b = t293;
    *(uint8_t*)0x7fff001fef5a = t294;
    *(uint8_t*)0x7fff001fef59 = t295;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t296;
    *(uint8_t*)0x7fff001fef76 = t297;
    *(uint8_t*)0x7fff001fef75 = t298;
    *(uint8_t*)0x7fff001fef74 = t299;
    *(uint8_t*)0x7fff001fef73 = t300;
    *(uint8_t*)0x7fff001fef72 = t301;
    *(uint8_t*)0x7fff001fef71 = t302;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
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

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t303;
    *(uint8_t*)0x7fff001fefa6 = t304;
    *(uint8_t*)0x7fff001fefa5 = t305;
    *(uint8_t*)0x7fff001fefa4 = t306;
    *(uint8_t*)0x7fff001fefa3 = t307;
    *(uint8_t*)0x7fff001fefa2 = t308;
    *(uint8_t*)0x7fff001fefa1 = t309;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t310;
    *(uint8_t*)0x7fff001fefae = t311;
    *(uint8_t*)0x7fff001fefad = t312;
    *(uint8_t*)0x7fff001fefac = t313;
    *(uint8_t*)0x7fff001fefab = t314;
    *(uint8_t*)0x7fff001fefaa = t315;
    *(uint8_t*)0x7fff001fefa9 = t316;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t240;
    *(uint8_t*)0x7fff001fee26 = t241;
    *(uint8_t*)0x7fff001fee25 = t242;
    *(uint8_t*)0x7fff001fee24 = t243;
    *(uint8_t*)0x7fff001fee23 = t244;
    *(uint8_t*)0x7fff001fee22 = t245;
    *(uint8_t*)0x7fff001fee21 = t246;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x18221e2d9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x182291eb9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x182291eca: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x182255db8: push rbp
    *(uint8_t*)0x7fff001fee37 = t296;
    *(uint8_t*)0x7fff001fee36 = t297;
    *(uint8_t*)0x7fff001fee35 = t298;
    *(uint8_t*)0x7fff001fee34 = t299;
    *(uint8_t*)0x7fff001fee33 = t300;
    *(uint8_t*)0x7fff001fee32 = t301;
    *(uint8_t*)0x7fff001fee31 = t302;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x182255dc7: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x8c;
    *(uint8_t*)0x7fff001feda6 = 0x48;
    *(uint8_t*)0x7fff001feda5 = 0xe7;
    *(uint8_t*)0x7fff001feda4 = 0xd2;
    *(uint8_t*)0x7fff001feda3 = 0xb7;
    *(uint8_t*)0x7fff001feda2 = 0x29;
    *(uint8_t*)0x7fff001feda1 = 0xb6;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x182255dd3: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t317;
    *(uint8_t*)0x7fff001fee16 = t318;
    *(uint8_t*)0x7fff001fee15 = t319;
    *(uint8_t*)0x7fff001fee14 = t320;
    *(uint8_t*)0x7fff001fee13 = t321;
    *(uint8_t*)0x7fff001fee12 = t322;
    *(uint8_t*)0x7fff001fee11 = t323;
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x182255dfd: cmp r15, rax
    *(bytes<0>*)<sym> = 0x8e0921f4fab3a22a;

    // 0x182255e28: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2848;

    // 0x182255e38: cmp r15, r9
    *(bytes<0>*)<sym> = 0x26c7a824755bd04e;

    // 0x182255e40: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = t324;
    *(uint8_t*)0x7fff001fece6 = t325;
    *(uint8_t*)0x7fff001fece5 = t326;
    *(uint8_t*)0x7fff001fece4 = t327;
    *(uint8_t*)0x7fff001fece3 = t328;
    *(uint8_t*)0x7fff001fece2 = t329;
    *(uint8_t*)0x7fff001fece1 = t330;
    *(uint64_t*)0x7fff001fece0 = v2910;

    // 0x182255e4e: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t331;
    *(uint8_t*)0x7fff001fee26 = t332;
    *(uint8_t*)0x7fff001fee25 = t333;
    *(uint8_t*)0x7fff001fee24 = t334;
    *(uint8_t*)0x7fff001fee23 = t335;
    *(uint8_t*)0x7fff001fee22 = t336;
    *(uint8_t*)0x7fff001fee21 = t337;
    *(uint64_t*)0x7fff001fee20 = v2818;

    // 0x182255e63: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x60;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x4;
    *(uint64_t*)0x7fff001fecf0 = v2976;

    // 0x182255e76: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t338;
    *(uint8_t*)0x7fff001fecee = t339;
    *(uint8_t*)0x7fff001feced = t340;
    *(uint8_t*)0x7fff001fecec = t341;
    *(uint8_t*)0x7fff001feceb = t342;
    *(uint8_t*)0x7fff001fecea = t343;
    *(uint8_t*)0x7fff001fece9 = t344;
    *(uint64_t*)0x7fff001fece8 = v3001;

    // 0x182255e82: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t345;
    *(uint8_t*)0x7fff001fedce = t346;
    *(uint8_t*)0x7fff001fedcd = t347;
    *(uint8_t*)0x7fff001fedcc = t348;
    *(uint8_t*)0x7fff001fedcb = t349;
    *(uint8_t*)0x7fff001fedca = t350;
    *(uint8_t*)0x7fff001fedc9 = t351;
    *(uint64_t*)0x7fff001fedc8 = v3014;

    // 0x182255e8e: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t352;
    *(uint8_t*)0x7fff001fed56 = t353;
    *(uint8_t*)0x7fff001fed55 = t354;
    *(uint8_t*)0x7fff001fed54 = t355;
    *(uint8_t*)0x7fff001fed53 = t356;
    *(uint8_t*)0x7fff001fed52 = t357;
    *(uint8_t*)0x7fff001fed51 = t358;
    *(uint64_t*)0x7fff001fed50 = v3027;

    // 0x182255e9d: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t359;
    *(uint8_t*)0x7fff001fecce = t360;
    *(uint8_t*)0x7fff001feccd = t361;
    *(uint8_t*)0x7fff001feccc = t362;
    *(uint8_t*)0x7fff001feccb = t363;
    *(uint8_t*)0x7fff001fecca = t364;
    *(uint8_t*)0x7fff001fecc9 = t365;
    *(uint64_t*)0x7fff001fecc8 = v3040;

    // 0x182255eac: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v3053;

    // 0x182255eb8: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t366;
    *(uint8_t*)0x7fff001fecde = t367;
    *(uint8_t*)0x7fff001fecdd = t368;
    *(uint8_t*)0x7fff001fecdc = t369;
    *(uint8_t*)0x7fff001fecdb = t370;
    *(uint8_t*)0x7fff001fecda = t371;
    *(uint8_t*)0x7fff001fecd9 = t372;
    *(uint64_t*)0x7fff001fecd8 = v3066;

    // 0x182255ec7: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t373;
    *(uint8_t*)0x7fff001fecd6 = t374;
    *(uint8_t*)0x7fff001fecd5 = t375;
    *(uint8_t*)0x7fff001fecd4 = t376;
    *(uint8_t*)0x7fff001fecd3 = t377;
    *(uint8_t*)0x7fff001fecd2 = t378;
    *(uint8_t*)0x7fff001fecd1 = t379;
    *(uint64_t*)0x7fff001fecd0 = v3079;

    // 0x182255ed6: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3092;

    // 0x182255f36: cmp r11, r10
    *(bytes<0>*)<sym> = v3124;

    // 0x182255f6a: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3109;

    // 0x182255f92: mov qword ptr [r9 + r8], r10
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x38;
    *(uint64_t*)0x18 = v3308;

    // 0x182255fa3: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x24;
    *(uint8_t*)0x7fff001fed0e = 0xc2;
    *(uint8_t*)0x7fff001fed0d = 0xc4;
    *(uint8_t*)0x7fff001fed0c = 0xdd;
    *(uint8_t*)0x7fff001fed0b = 0xc1;
    *(uint8_t*)0x7fff001fed0a = 0x5b;
    *(uint8_t*)0x7fff001fed09 = 0x46;
    *(uint64_t*)0x7fff001fed08 = v3331;

    // 0x182255fcb: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x65;
    *(uint8_t*)0x7fff001fed16 = 0x3c;
    *(uint8_t*)0x7fff001fed15 = 0x4a;
    *(uint8_t*)0x7fff001fed14 = 0x58;
    *(uint8_t*)0x7fff001fed13 = 0xf6;
    *(uint8_t*)0x7fff001fed12 = 0x7b;
    *(uint8_t*)0x7fff001fed11 = 0xf8;
    *(uint64_t*)0x7fff001fed10 = v3365;

    // 0x182256010: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v3361;

    // 0x182256036: mov qword ptr [r10 + r8], r9
    *(uint8_t*)0x7 = 0x82;
    *(uint8_t*)0x6 = 0xd5;
    *(uint8_t*)0x5 = 0xaa;
    *(uint8_t*)0x4 = 0xc6;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x48;
    *(uint8_t*)0x1 = 0x74;
    *(uint64_t*)0x0 = v3434;

    // 0x18225607e: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x7f;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xbd;
    *(uint64_t*)0x7fff001fed00 = v3105;

    // 0x18225609c: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x63;
    *(uint8_t*)0x7fff001fed2e = 0x8d;
    *(uint8_t*)0x7fff001fed2d = 0x2f;
    *(uint8_t*)0x7fff001fed2c = 0xf2;
    *(uint8_t*)0x7fff001fed2b = 0xe3;
    *(uint8_t*)0x7fff001fed2a = 0xe5;
    *(uint8_t*)0x7fff001fed29 = 0xf4;
    *(uint64_t*)0x7fff001fed28 = v3605;

    // 0x1822560c0: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x95;
    *(uint8_t*)0x7fff001fed1e = 0x3b;
    *(uint8_t*)0x7fff001fed1d = 0xe1;
    *(uint8_t*)0x7fff001fed1c = 0xb9;
    *(uint8_t*)0x7fff001fed1b = 0xe4;
    *(uint8_t*)0x7fff001fed1a = 0x3f;
    *(uint8_t*)0x7fff001fed19 = 0x9b;
    *(uint64_t*)0x7fff001fed18 = v3642;

    // 0x1822560db: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x6a;
    *(uint8_t*)0x7fff001fed26 = 0xc4;
    *(uint8_t*)0x7fff001fed25 = 0x1e;
    *(uint8_t*)0x7fff001fed24 = 0x46;
    *(uint8_t*)0x7fff001fed23 = 0xbe;
    *(uint8_t*)0x7fff001fed22 = 0x1e;
    *(uint8_t*)0x7fff001fed21 = 0x8b;
    *(uint64_t*)0x7fff001fed20 = v3669;

    // 0x1822560ef: mov qword ptr [r9 + r8], rdi
    *(uint8_t*)0x1821d3827 = 0x0;
    *(uint8_t*)0x1821d3826 = 0x0;
    *(uint8_t*)0x1821d3825 = 0x0;
    *(uint8_t*)0x1821d3824 = 0x0;
    *(uint8_t*)0x1821d3823 = 0xa2;
    *(uint8_t*)0x1821d3822 = 0x5e;
    *(uint8_t*)0x1821d3821 = 0x26;
    *(uint64_t*)0x1821d3820 = v3688;

    // 0x18225612d: cmp r15, r10
    *(bytes<0>*)<sym> = 0x54746704b8308d78;

    // 0x182256133: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3766;

    // 0x1822561a9: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x88;
    *(uint8_t*)0x7fff001fed36 = 0xc3;
    *(uint8_t*)0x7fff001fed35 = 0xf1;
    *(uint8_t*)0x7fff001fed34 = 0xc9;
    *(uint8_t*)0x7fff001fed33 = 0x3e;
    *(uint8_t*)0x7fff001fed32 = 0x1d;
    *(uint8_t*)0x7fff001fed31 = 0x97;
    *(uint64_t*)0x7fff001fed30 = v3902;

    // 0x1822561c1: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0xd8;
    *(uint8_t*)0x7fff001fedf6 = 0x91;
    *(uint8_t*)0x7fff001fedf5 = 0xba;
    *(uint8_t*)0x7fff001fedf4 = 0x62;
    *(uint8_t*)0x7fff001fedf3 = 0xdd;
    *(uint8_t*)0x7fff001fedf2 = 0x93;
    *(uint8_t*)0x7fff001fedf1 = 0x5c;
    *(uint64_t*)0x7fff001fedf0 = v2820;

    // 0x1822561c5: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xa9;
    *(uint8_t*)0x7fff001fed46 = 0x70;
    *(uint8_t*)0x7fff001fed45 = 0x67;
    *(uint8_t*)0x7fff001fed44 = 0xea;
    *(uint8_t*)0x7fff001fed43 = 0x32;
    *(uint8_t*)0x7fff001fed42 = 0x82;
    *(uint8_t*)0x7fff001fed41 = 0xa6;
    *(uint64_t*)0x7fff001fed40 = v3883;

    // 0x1822561f0: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x77;
    *(uint8_t*)0x7fff001fed3e = 0x3c;
    *(uint8_t*)0x7fff001fed3d = 0xe;
    *(uint8_t*)0x7fff001fed3c = 0x36;
    *(uint8_t*)0x7fff001fed3b = 0xc1;
    *(uint8_t*)0x7fff001fed3a = 0xe2;
    *(uint8_t*)0x7fff001fed39 = 0x68;
    *(uint64_t*)0x7fff001fed38 = v3988;

    // 0x1822561fd: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v4015;

    // 0x18225620f: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t380;
    *(uint8_t*)0x7fff001fee26 = t381;
    *(uint8_t*)0x7fff001fee25 = t382;
    *(uint8_t*)0x7fff001fee24 = t383;
    *(uint8_t*)0x7fff001fee23 = t384;
    *(uint8_t*)0x7fff001fee22 = t385;
    *(uint8_t*)0x7fff001fee21 = t386;
    *(uint64_t*)0x7fff001fee20 = v4042;

    // 0x182256307: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v2923;

    // 0x18225630f: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t387;
    *(uint8_t*)0x7fff001fede6 = t388;
    *(uint8_t*)0x7fff001fede5 = t389;
    *(uint8_t*)0x7fff001fede4 = t390;
    *(uint8_t*)0x7fff001fede3 = t391;
    *(uint8_t*)0x7fff001fede2 = t392;
    *(uint8_t*)0x7fff001fede1 = t393;
    *(uint64_t*)0x7fff001fede0 = v4345;

    // 0x182256317: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t394;
    *(uint8_t*)0x7fff001fedee = t395;
    *(uint8_t*)0x7fff001feded = t396;
    *(uint8_t*)0x7fff001fedec = t397;
    *(uint8_t*)0x7fff001fedeb = t398;
    *(uint8_t*)0x7fff001fedea = t399;
    *(uint8_t*)0x7fff001fede9 = t400;
    *(uint64_t*)0x7fff001fede8 = v4360;

    // 0x18225631e: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t401;
    *(uint8_t*)0x7fff001fed4e = t402;
    *(uint8_t*)0x7fff001fed4d = t403;
    *(uint8_t*)0x7fff001fed4c = t404;
    *(uint8_t*)0x7fff001fed4b = t405;
    *(uint8_t*)0x7fff001fed4a = t406;
    *(uint8_t*)0x7fff001fed49 = t407;
    *(uint64_t*)0x7fff001fed48 = v4375;

    // 0x182256352: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x182256374: cmp r12, rcx
    *(bytes<0>*)<sym> = t408;

    // 0x18225637f: and eax, ebx
    *(bytes<0>*)<sym> = t409;

    // 0x182256381: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t410;
    *(uint8_t*)0x7fff001fedae = t411;
    *(uint8_t*)0x7fff001fedad = t412;
    *(uint8_t*)0x7fff001fedac = t413;
    *(uint8_t*)0x7fff001fedab = t414;
    *(uint8_t*)0x7fff001fedaa = t415;
    *(uint8_t*)0x7fff001feda9 = t416;
    *(uint64_t*)0x7fff001feda8 = v4501;

    // 0x182256443: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4718;

    // 0x182256492: mov qword ptr [rcx + r9], rax
    *(uint8_t*)0x1821d382f = 0x0;
    *(uint8_t*)0x1821d382e = 0x0;
    *(uint8_t*)0x1821d382d = 0x0;
    *(uint8_t*)0x1821d382c = 0x0;
    *(uint8_t*)0x1821d382b = 0x7f;
    *(uint8_t*)0x1821d382a = 0xa1;
    *(uint8_t*)0x1821d3829 = 0x25;
    *(uint64_t*)0x1821d3828 = v4801;

    // 0x1822564ad: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfab86e3f5d06c07e;

    // 0x1822564bd: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4855;

    // 0x1822565ce: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5179;

    // 0x18225661d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x916c0116e239291a;

    // 0x18225664d: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5331;

    // 0x182256738: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5613;

    // 0x182256785: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xdfe4f25648f7b5e;

    // 0x1822567c1: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0xe8;
    *(uint8_t*)0x7fff001fedde = 0xa6;
    *(uint8_t*)0x7fff001feddd = 0xe5;
    *(uint8_t*)0x7fff001feddc = 0xde;
    *(uint8_t*)0x7fff001feddb = 0x75;
    *(uint8_t*)0x7fff001fedda = 0x42;
    *(uint8_t*)0x7fff001fedd9 = 0xbe;
    *(uint64_t*)0x7fff001fedd8 = v5783;

    // 0x182256802: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t417;
    *(uint8_t*)0x7fff001fed66 = t418;
    *(uint8_t*)0x7fff001fed65 = t419;
    *(uint8_t*)0x7fff001fed64 = t420;
    *(uint8_t*)0x7fff001fed63 = t421;
    *(uint8_t*)0x7fff001fed62 = t422;
    *(uint8_t*)0x7fff001fed61 = t423;
    *(uint64_t*)0x7fff001fed60 = v5875;

    // 0x182256821: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xca;
    *(uint8_t*)0x7fff001fed5e = 0x7a;
    *(uint8_t*)0x7fff001fed5d = 0x44;
    *(uint8_t*)0x7fff001fed5c = 0x7b;
    *(uint8_t*)0x7fff001fed5b = 0x4f;
    *(uint8_t*)0x7fff001fed5a = 0x85;
    *(uint8_t*)0x7fff001fed59 = 0xc1;
    *(uint64_t*)0x7fff001fed58 = v5909;

    // 0x182256844: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5950;

    // 0x18225685c: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x50;
    *(uint8_t*)0x7fff001fed6e = 0xb8;
    *(uint8_t*)0x7fff001fed6d = 0xd1;
    *(uint8_t*)0x7fff001fed6c = 0x51;
    *(uint8_t*)0x7fff001fed6b = 0x9e;
    *(uint8_t*)0x7fff001fed6a = 0xe8;
    *(uint8_t*)0x7fff001fed69 = 0x5d;
    *(uint64_t*)0x7fff001fed68 = v5981;

    // 0x182256887: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6032;

    // 0x18225689f: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6072;

    // 0x1822568b9: mov ebx, r11d
    *(bytes<0>*)<sym> = t424;

    // 0x1822568bc: and ebx, edx
    *(bytes<0>*)<sym> = t425;

    // 0x1822568c4: mov ecx, r11d
    *(bytes<0>*)<sym> = t424;

    // 0x1822568c7: and ecx, r10d
    *(bytes<0>*)<sym> = t426;

    // 0x1822568ca: add ecx, ecx
    *(bytes<0>*)<sym> = t427;

    // 0x1822568cc: add r10d, r11d
    *(bytes<0>*)<sym> = t428;

    // 0x1822568cf: and r10d, edx
    *(bytes<0>*)<sym> = t429;

    // 0x1822568d2: neg ecx
    *(bytes<0>*)<sym> = t430;

    // 0x1822568d4: add ecx, r11d
    *(bytes<0>*)<sym> = t431;

    // 0x1822568d7: add ecx, 0xefc56c9
    *(bytes<0>*)<sym> = t432;

    // 0x1822568dd: and ecx, edx
    *(bytes<0>*)<sym> = t433;

    // 0x1822568e6: mov r9d, r8d
    *(bytes<0>*)<sym> = t434;

    // 0x1822568e9: and r9d, edx
    *(bytes<0>*)<sym> = t435;

    // 0x1822568f3: and edi, 0x1b050a06
    *(bytes<0>*)<sym> = t436;

    // 0x1822568fb: cmp ecx, r10d
    *(bytes<0>*)<sym> = t437;

    // 0x182256902: cmp r10d, ebx
    *(bytes<0>*)<sym> = t438;

    // 0x182256905: adc r8d, 0xd828503
    *(bytes<0>*)<sym> = t439;

    // 0x18225690f: sub r10d, edi
    *(bytes<0>*)<sym> = t440;

    // 0x182256912: sub r10d, esi
    *(bytes<0>*)<sym> = t441;

    // 0x18225691f: and ebx, edx
    *(bytes<0>*)<sym> = t442;

    // 0x182256921: and r8d, edx
    *(bytes<0>*)<sym> = t443;

    // 0x18225692b: cmp r8d, r9d
    *(bytes<0>*)<sym> = t444;

    // 0x182256932: cmp ebx, r8d
    *(bytes<0>*)<sym> = t445;

    // 0x182256941: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x82;
    *(uint8_t*)0x7fff001fede6 = 0xd5;
    *(uint8_t*)0x7fff001fede5 = 0xaa;
    *(uint8_t*)0x7fff001fede4 = 0xc6;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x48;
    *(uint8_t*)0x7fff001fede1 = 0x74;
    *(uint64_t*)0x7fff001fede0 = v6359;

    // 0x182256951: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6376;

    // 0x182256959: mov qword ptr [rdx], r15
    *(uint8_t*)0x7fff001fee47 = t446;
    *(uint8_t*)0x7fff001fee46 = t447;
    *(uint8_t*)0x7fff001fee45 = t448;
    *(uint8_t*)0x7fff001fee44 = t449;
    *(uint8_t*)0x7fff001fee43 = t450;
    *(uint8_t*)0x7fff001fee42 = t451;
    *(uint8_t*)0x7fff001fee41 = t452;
    *(uint64_t*)0x7fff001fee40 = v5883;

    // 0x18225695c: mov qword ptr [rdx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t453;
    *(uint8_t*)0x7fff001fee4e = t454;
    *(uint8_t*)0x7fff001fee4d = t455;
    *(uint8_t*)0x7fff001fee4c = t456;
    *(uint8_t*)0x7fff001fee4b = t457;
    *(uint8_t*)0x7fff001fee4a = t458;
    *(uint8_t*)0x7fff001fee49 = t459;
    *(uint64_t*)0x7fff001fee48 = v6102;

    // 0x182256963: or edi, esi
    *(bytes<0>*)<sym> = t460;

    // 0x182256965: neg edi
    *(bytes<0>*)<sym> = t461;

    // 0x182256967: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = t462;

    // 0x182256986: movzx eax, r10b
    *(bytes<0>*)<sym> = t463;
    *(bytes<0>*)<sym> = t464;

    // 0x1822569bb: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t465;
    *(uint8_t*)0x7fff001fedee = t466;
    *(uint8_t*)0x7fff001feded = t467;
    *(uint8_t*)0x7fff001fedec = t468;
    *(uint8_t*)0x7fff001fedeb = t469;
    *(uint8_t*)0x7fff001fedea = t470;
    *(uint8_t*)0x7fff001fede9 = t471;
    *(uint64_t*)0x7fff001fede8 = v6510;

    // 0x1822569d7: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6545;

    // 0x1822569f2: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t472;
    *(uint8_t*)0x7fff001fed8e = t473;
    *(uint8_t*)0x7fff001fed8d = t474;
    *(uint8_t*)0x7fff001fed8c = t475;
    *(uint8_t*)0x7fff001fed8b = t476;
    *(uint8_t*)0x7fff001fed8a = t477;
    *(uint8_t*)0x7fff001fed89 = t478;
    *(uint64_t*)0x7fff001fed88 = v6578;

    // 0x182256a11: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6613;

    // 0x182256a31: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t479;
    *(uint8_t*)0x7fff001fedfe = t480;
    *(uint8_t*)0x7fff001fedfd = t481;
    *(uint8_t*)0x7fff001fedfc = t482;
    *(uint8_t*)0x7fff001fedfb = t414;
    *(uint8_t*)0x7fff001fedfa = t415;
    *(uint8_t*)0x7fff001fedf9 = t416;
    *(uint64_t*)0x7fff001fedf8 = v6662;

    // 0x182256a35: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5765;

    // 0x182256a57: mov qword ptr [r14 + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = t483;
    *(uint8_t*)0x7fff001fee56 = t484;
    *(uint8_t*)0x7fff001fee55 = t485;
    *(uint8_t*)0x7fff001fee54 = t486;
    *(uint8_t*)0x7fff001fee53 = t487;
    *(uint8_t*)0x7fff001fee52 = t488;
    *(uint8_t*)0x7fff001fee51 = t489;
    *(uint64_t*)0x7fff001fee50 = v6719;

    // 0x182256a9c: mov qword ptr [r14 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t490;
    *(uint8_t*)0x7fff001fee76 = t491;
    *(uint8_t*)0x7fff001fee75 = t492;
    *(uint8_t*)0x7fff001fee74 = t493;
    *(uint8_t*)0x7fff001fee73 = t494;
    *(uint8_t*)0x7fff001fee72 = t495;
    *(uint8_t*)0x7fff001fee71 = t496;
    *(uint64_t*)0x7fff001fee70 = v6843;

    // 0x182256aae: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t497;
    *(uint8_t*)0x7fff001fedd6 = t498;
    *(uint8_t*)0x7fff001fedd5 = t499;
    *(uint8_t*)0x7fff001fedd4 = t500;
    *(uint8_t*)0x7fff001fedd3 = t501;
    *(uint8_t*)0x7fff001fedd2 = t502;
    *(uint8_t*)0x7fff001fedd1 = t503;
    *(uint64_t*)0x7fff001fedd0 = v6866;

    // 0x182256b09: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t504;
    *(uint8_t*)0x7fff001fedce = t505;
    *(uint8_t*)0x7fff001fedcd = t506;
    *(uint8_t*)0x7fff001fedcc = t507;
    *(uint8_t*)0x7fff001fedcb = t508;
    *(uint8_t*)0x7fff001fedca = t509;
    *(uint8_t*)0x7fff001fedc9 = t510;
    *(uint64_t*)0x7fff001fedc8 = v6951;

    // 0x182256b6f: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t511;
    *(uint8_t*)0x7fff001fee96 = t512;
    *(uint8_t*)0x7fff001fee95 = t513;
    *(uint8_t*)0x7fff001fee94 = t514;
    *(uint8_t*)0x7fff001fee93 = t515;
    *(uint8_t*)0x7fff001fee92 = t516;
    *(uint8_t*)0x7fff001fee91 = t517;
    *(uint64_t*)0x7fff001fee90 = v7104;

    // 0x182256bc9: mov qword ptr [r12 + 0x68], rdi
    *(uint8_t*)0x7fff001feeaf = t518;
    *(uint8_t*)0x7fff001feeae = t519;
    *(uint8_t*)0x7fff001feead = t520;
    *(uint8_t*)0x7fff001feeac = t521;
    *(uint8_t*)0x7fff001feeab = t522;
    *(uint8_t*)0x7fff001feeaa = t523;
    *(uint8_t*)0x7fff001feea9 = t524;
    *(uint64_t*)0x7fff001feea8 = v7239;

    // 0x182256c6b: mov qword ptr [r12 + 0x160], rdx
    *(uint8_t*)0x7fff001fefa7 = t525;
    *(uint8_t*)0x7fff001fefa6 = t526;
    *(uint8_t*)0x7fff001fefa5 = t527;
    *(uint8_t*)0x7fff001fefa4 = t528;
    *(uint8_t*)0x7fff001fefa3 = t529;
    *(uint8_t*)0x7fff001fefa2 = t530;
    *(uint8_t*)0x7fff001fefa1 = t531;
    *(uint64_t*)0x7fff001fefa0 = v7436;

    // 0x182256cc0: mov qword ptr [r12 + 0x168], rcx
    *(uint8_t*)0x7fff001fefaf = t532;
    *(uint8_t*)0x7fff001fefae = t533;
    *(uint8_t*)0x7fff001fefad = t534;
    *(uint8_t*)0x7fff001fefac = t535;
    *(uint8_t*)0x7fff001fefab = t536;
    *(uint8_t*)0x7fff001fefaa = t537;
    *(uint8_t*)0x7fff001fefa9 = t538;
    *(uint64_t*)0x7fff001fefa8 = v7563;

    // 0x182256d17: mov qword ptr [r12 + 0x188], r8
    *(uint8_t*)0x7fff001fefcf = t539;
    *(uint8_t*)0x7fff001fefce = t540;
    *(uint8_t*)0x7fff001fefcd = t541;
    *(uint8_t*)0x7fff001fefcc = t542;
    *(uint8_t*)0x7fff001fefcb = t543;
    *(uint8_t*)0x7fff001fefca = t544;
    *(uint8_t*)0x7fff001fefc9 = t545;
    *(uint64_t*)0x7fff001fefc8 = v7670;

    // 0x182256d58: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t546;
    *(uint8_t*)0x7fff001fefde = t547;
    *(uint8_t*)0x7fff001fefdd = t548;
    *(uint8_t*)0x7fff001fefdc = t549;
    *(uint8_t*)0x7fff001fefdb = t550;
    *(uint8_t*)0x7fff001fefda = t551;
    *(uint8_t*)0x7fff001fefd9 = t552;
    *(uint64_t*)0x7fff001fefd8 = v7735;

    // 0x182222840: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x22;
    *(uint8_t*)0x7fff001fee39 = 0x28;
    *(uint64_t*)0x7fff001fee38 = 0x182222845;

    // 0x18222284d: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x22;
    *(uint8_t*)0x7fff001feff9 = 0x28;
    *(uint64_t*)0x7fff001feff8 = 0x182222852;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t553;
    *(uint8_t*)0x7fff001feff6 = t554;
    *(uint8_t*)0x7fff001feff5 = t555;
    *(uint8_t*)0x7fff001feff4 = t556;
    *(uint8_t*)0x7fff001feff3 = t557;
    *(uint8_t*)0x7fff001feff2 = t558;
    *(uint8_t*)0x7fff001feff1 = t559;
    *(uint64_t*)0x7fff001feff0 = v7950;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t560;
    *(uint8_t*)0x7fff001fefee = t561;
    *(uint8_t*)0x7fff001fefed = t562;
    *(uint8_t*)0x7fff001fefec = t563;
    *(uint8_t*)0x7fff001fefeb = t564;
    *(uint8_t*)0x7fff001fefea = t565;
    *(uint8_t*)0x7fff001fefe9 = t566;
    *(uint64_t*)0x7fff001fefe8 = v7940;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t567;
    *(uint8_t*)0x7fff001fefe6 = t568;
    *(uint8_t*)0x7fff001fefe5 = t569;
    *(uint8_t*)0x7fff001fefe4 = t570;
    *(uint8_t*)0x7fff001fefe3 = t571;
    *(uint8_t*)0x7fff001fefe2 = t572;
    *(uint8_t*)0x7fff001fefe1 = t573;
    *(uint64_t*)0x7fff001fefe0 = v7906;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7962;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t574;
```
