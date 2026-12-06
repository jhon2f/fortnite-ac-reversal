# Devirtualized pseudocode — chain adll_18221b318

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221b318` |
| seed | `0x3d4622131c32a539` |
| insns_emulated | `1309` |
| expected_insns | `1218` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1161 |
| raw mem_writes | 1411 |
| stmts after lifting | 2572 |
| constant-only writes before fold | 1225 |
| constant-only writes after fold  | 1225 |
| byte-stores coalesced | 133 |
| stmts killed by DCE | 637 |
| CSE duplicate RHS avoided | 23 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0xdf4500bd3607915f
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2792 - v2820)
    t2 = (v3067 + v3048)
    t3 = (v3717 - v2820)
    t4 = (v4007 - v3999)
    t5 = (v4009 - v3840)
    t6 = (v4036 + v4028)
    t7 = (v4274 - v2820)
    t8 = (v2820 - v4272)
    t9 = (v4321 - v4314)
   t10 = (v4339 + v4331)
   t11 = (v4314 + v4329)
   t12 = (v4431 ^ v4427)
   t13 = (v4433 * v4427)
   t14 = (v4444 >> 0x3c)
   t15 = (v4453 >> 0x20)
   t16 = (v4455 >> (zext<64>(extract<7:0>(v4446)) & 0x3f))
   t17 = (v4462 ^ v4440)
   t18 = (v4480 ^ v4478)
   t19 = (v4484 * v4478)
   t20 = (v4495 >> 0x3c)
   t21 = (v4504 >> 0x20)
   t22 = (v4506 >> (zext<64>(extract<7:0>(v4497)) & 0x3f))
   t23 = (v4476 * v4427)
   t24 = (v4513 ^ v4491)
   t25 = (v4524 * v4478)
   t26 = (v4537 ^ v4535)
   t27 = (v4539 * v4535)
   t28 = (v4550 >> 0x3c)
   t29 = (v4559 >> 0x20)
   t30 = (v4561 >> (zext<64>(extract<7:0>(v4552)) & 0x3f))
   t31 = (v4568 ^ v4546)
   t32 = (v4575 * v4535)
   t33 = (v4582 ^ v4531)
   t34 = (v4593 ^ v4586)
   t35 = (v4604 ^ v4602)
   t36 = (v4606 * v4602)
   t37 = (v4617 >> 0x3c)
   t38 = (v4626 >> 0x20)
   t39 = (v4628 >> (zext<64>(extract<7:0>(v4619)) & 0x3f))
   t40 = (v4635 ^ v4613)
   t41 = (v4642 * v4602)
   t42 = (v4649 ^ v4531)
   t43 = (v4660 ^ v4653)
   t44 = (v4669 ^ v4531)
   t45 = (v4689 + v4671)
   t46 = (v4662 | v4595)
   t47 = concat(0x0, ((v4711 == 1) ? 0x1 : 0x0))
   t48 = (v4717 ^ v4715)
   t49 = (v4719 * v4715)
   t50 = (v4730 >> 0x3c)
   t51 = (v4739 >> 0x20)
   t52 = (v4741 >> (zext<64>(extract<7:0>(v4732)) & 0x3f))
   t53 = (v4748 ^ v4726)
   t54 = (v4755 * v4715)
   t55 = (v4762 ^ v4531)
   t56 = concat(0x0, ((v4781 == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v4787)
   t58 = (v4691 * v4788)
   t59 = (v5095 - v5067)
   t60 = (v5105 + v5067)
   t61 = (v5215 - v5207)
   t62 = (v5225 + v5217)
   t63 = (v5243 ^ v5239)
   t64 = (v5245 * v5239)
   t65 = (v5256 >> 0x3c)
   t66 = (v5265 >> 0x20)
   t67 = (v5267 >> (zext<64>(extract<7:0>(v5258)) & 0x3f))
   t68 = (v5274 ^ v5252)
   t69 = (v5289 * v5239)
   t70 = (v5302 ^ v5300)
   t71 = (v5304 * v5300)
   t72 = (v5315 >> 0x3c)
   t73 = (v5324 >> 0x20)
   t74 = (v5326 >> (zext<64>(extract<7:0>(v5317)) & 0x3f))
   t75 = (v5333 ^ v5311)
   t76 = (v5340 * v5300)
   t77 = (v5362 - v5281)
   t78 = (v5296 ^ v5347)
   t79 = (v5396 ^ v5389)
   t80 = concat(0x0, ((v5410 == 0) ? 0x1 : 0x0))
   t81 = (v5427 ^ v5425)
   t82 = (v5429 * v5425)
   t83 = (v5440 >> 0x3c)
   t84 = (v5449 >> 0x20)
   t85 = (v5451 >> (zext<64>(extract<7:0>(v5442)) & 0x3f))
   t86 = (v5458 ^ v5436)
   t87 = (v5465 * v5425)
   t88 = (v5472 ^ v5347)
   t89 = (v5483 ^ v5476)
   t90 = concat(0x0, ((v5497 == 0) ? 0x1 : 0x0))
   t91 = (v5492 | v5405)
   t92 = concat(extract<63:8>(v5207), ((v5517 == 1) ? 0x1 : 0x0))
   t93 = concat(extract<63:8>(v5207), 0x0)
   t94 = (v5530 ^ v5528)
   t95 = (v5532 * v5528)
   t96 = (v5543 >> 0x3c)
   t97 = (v5552 >> 0x20)
   t98 = (v5554 >> (zext<64>(extract<7:0>(v5545)) & 0x3f))
   t99 = (v5561 ^ v5539)
  t100 = (v5568 * v5528)
  t101 = (v5575 ^ v5347)
  t102 = concat(0x0, ((v5608 == 0) ? 0x1 : 0x0))
  t103 = concat(0x0, ((v5608 == 1) ? 0x1 : 0x0))
  t104 = (v5241 ^ v5627)
  t105 = (v5629 * v5627)
  t106 = (v5640 >> 0x3c)
  t107 = (v5649 >> 0x20)
  t108 = (v5653 >> (zext<64>(extract<7:0>(v5642)) & 0x3f))
  t109 = (v5660 ^ v5651)
  t110 = (v5689 * v5627)
  t111 = (v5696 ^ v5347)
  t112 = (v5718 - v5281)
  t113 = (v5738 ^ v5736)
  t114 = (v5740 * v5736)
  t115 = (v5751 >> 0x3c)
  t116 = (v5760 >> 0x20)
  t117 = (v5762 >> (zext<64>(extract<7:0>(v5753)) & 0x3f))
  t118 = (v5776 + v5728)
  t119 = (v5769 ^ v5747)
  t120 = (v5786 * v5736)
  t121 = (v5799 ^ v5797)
  t122 = (v5801 * v5797)
  t123 = (v5812 >> 0x3c)
  t124 = (v5821 >> 0x20)
  t125 = (v5823 >> (zext<64>(extract<7:0>(v5814)) & 0x3f))
  t126 = (v5830 ^ v5808)
  t127 = (v5837 * v5797)
  t128 = (v5793 ^ v5844)
  t129 = (v5855 ^ v5848)
  t130 = (v5866 ^ v5864)
  t131 = (v5868 * v5864)
  t132 = (v5879 >> 0x3c)
  t133 = (v5888 >> 0x20)
  t134 = (v5890 >> (zext<64>(extract<7:0>(v5881)) & 0x3f))
  t135 = (v5897 ^ v5875)
  t136 = (v5904 * v5864)
  t137 = (v5911 ^ v5844)
  t138 = (v5922 ^ v5915)
  t139 = (v5956 - v5948)
  t140 = (v5924 | v5857)
  t141 = concat(extract<63:8>(v5857), ((v5988 == 1) ? 0x1 : 0x0))
  t142 = (v5994 ^ v5992)
  t143 = (v5996 * v5992)
  t144 = (v6007 >> 0x3c)
  t145 = (v6016 >> 0x20)
  t146 = (v6018 >> (zext<64>(extract<7:0>(v6009)) & 0x3f))
  t147 = concat(extract<63:8>(v5857), 0x0)
  t148 = (v6025 ^ v6003)
  t149 = (v6039 * v5992)
  t150 = (v6046 ^ v5844)
  t151 = concat(0x0, ((v6072 == 1) ? 0x1 : 0x0))
  t152 = (v6105 ^ v6103)
  t153 = (v6107 * v6103)
  t154 = (v6118 >> 0x3c)
  t155 = (v6127 >> 0x20)
  t156 = (v6129 >> (zext<64>(extract<7:0>(v6120)) & 0x3f))
  t157 = (v6136 ^ v6114)
  t158 = (v6165 * v6103)
  t159 = (v6172 ^ v5844)
  t160 = (v6176 - v5281)
  t161 = (v6215 + v6207)
  t162 = (v5948 + v3088)
  t163 = (v6241 + v6233)
  t164 = (v6356 * v6358)
  t165 = (v6364 * v6358)
  t166 = (v6348 + v6358)
  t167 = (v6370 + v6372)
  t168 = (v6374 * v4788)
  t169 = (v6382 - v6376)
  t170 = (v6390 + v6372)
  t171 = (v6366 + v6406)
  t172 = (v6406 + v6360)
  t173 = (v6422 - v6376)
  t174 = (v6414 - v6376)
  t175 = (v6376 + v6402)
  t176 = (v6370 - v6446)
  t177 = (v6448 + v6372)
  t178 = (v6430 - v6402)
  t179 = (v6438 - v6402)
  t180 = (v6390 + v6480)
  t181 = (v6488 - v6402)
  t182 = (v6480 + v6448)
  t183 = (v6514 + v6446)
  t184 = (v6644 + v6636)
  t185 = (v6700 + v6681)
  t186 = (v6754 | v6716)
  t187 = (v6702 * v6768)
  t188 = (v6781 + v6783)
  t189 = (v6785 * v6768)
  t190 = (v6745 * v6815)
  t191 = (v6821 - v6817)
  t192 = (v6823 + v6831)
  t193 = (v6815 - v6817)
  t194 = (v6847 - v6843)
  t195 = (v6779 + v6320)
  t196 = (v6793 + v6807)
  t197 = zext<?>(v6909)
  t198 = zext<?>(v6912)
  t199 = zext<?>(v6927)
  t200 = zext<?>(v6937)
  t201 = (v6945 >> 0x1a)
  t202 = zext<?>(v6954)
  t203 = zext<?>(v6957)
  t204 = zext<?>(v6980)
  t205 = zext<?>(v6983)
  t206 = zext<?>(v7003)
  t207 = zext<?>(v7011)
  t208 = (v7012 + v6783)
  t209 = (v7019 - v6817)
  t210 = (v7035 - v6843)
  t211 = (v6817 + v6807)
  t212 = (v7071 + v6843)
  t213 = (v7199 | v5499)
  t214 = (v7206 | v5412)
  t215 = (v7213 | v5610)
  t216 = (v7236 * v7234)
  t217 = (v7242 + v7238)
  t218 = (v7244 * v2805)
  t219 = (v7269 + v7267)
  t220 = (v7273 * v7271)
  t221 = (v7292 - v7275)
  t222 = (v7308 + v7300)
  t223 = zext<?>(v7320)
  t224 = zext<?>(v7334)
  t225 = zext<?>(v7342)
  t226 = zext<?>(v7345)
  t227 = zext<?>(v7354)
  t228 = zext<?>(v7359)
  t229 = zext<?>(v7370)
  t230 = zext<?>(v7378)
  t231 = zext<?>(v7388)
  t232 = (v7412 + v7397)
  t233 = (v7271 - v7414)
  t234 = zext<?>(v7460)
  t235 = zext<?>(v7468)
  t236 = zext<?>(v7476)
  t237 = zext<?>(v7484)
  t238 = (v7318 >> 0x1a)
  t239 = zext<?>(v7499)
  t240 = zext<?>(v7502)
  t241 = concat(0x0, (((~(v7530) & ~(v7534)) == 1) ? 0x1 : 0x0))
  t242 = zext<?>(v7538)
  t243 = zext<?>(v7549)
  t244 = zext<?>(v7564)
  t245 = concat(0x0, (((~(v7582) & ~(v7586)) == 1) ? 0x1 : 0x0))
  t246 = zext<?>(v7592)
  t247 = concat(0x0, (((~(v7609) & ~(v7613)) == 1) ? 0x1 : 0x0))
  t248 = zext<?>(v7617)
  t249 = zext<?>(v7633)
  t250 = zext<?>(v7636)
  t251 = zext<?>(v7647)
  t252 = zext<?>(v7655)
  t253 = zext<?>(v7668)
  t254 = zext<?>(v7676)
  t255 = concat(0x0, (((~(v7695) & ~(v7699)) == 1) ? 0x1 : 0x0))
  t256 = zext<?>(v7710)
  t257 = zext<?>(v7719)
  t258 = zext<?>(v7728)
  t259 = (v7720 << 0x1a)
  t260 = (v7485 | v7743)
  t261 = (v7757 >> 0x34)
  t262 = (v7766 >> 0x34)
  t263 = zext<?>(v7786)
  t264 = zext<?>(v7789)
  t265 = concat(0x0, (((~(v7815) & ~(v7819)) == 1) ? 0x1 : 0x0))
  t266 = zext<?>(v7823)
  t267 = concat(0x0, ((v7844 == 1) ? 0x1 : 0x0))
  t268 = zext<?>(v7848)
  t269 = zext<?>(v7856)
  t270 = concat(0x0, ((v7877 == 1) ? 0x1 : 0x0))
  t271 = zext<?>(v7881)
  t272 = concat(0x0, (((~(v7898) & ~(v7902)) == 1) ? 0x1 : 0x0))
  t273 = zext<?>(v7906)
  t274 = concat(0x0, (((~(v7923) & ~(v7927)) == 1) ? 0x1 : 0x0))
  t275 = zext<?>(v7933)
  t276 = zext<?>(v7942)
  t277 = concat(0x0, ((v7965 == 1) ? 0x1 : 0x0))
  t278 = zext<?>(v7969)
  t279 = zext<?>(v7977)
  t280 = concat(0x0, (((~(v7994) & ~(v7998)) == 1) ? 0x1 : 0x0))
  t281 = concat(0x0, ((v8094 == 1) ? 0x1 : 0x0))
  t282 = zext<?>(v8098)
  t283 = zext<?>(v8106)
  t284 = zext<?>(v8114)
  t285 = zext<?>(v8123)
  t286 = zext<?>(v8132)
  t287 = zext<?>(v8141)
  t288 = zext<?>(v8150)
  t289 = zext<?>(v8159)
  t290 = (v8168 & v7750)
  t291 = (v8160 << 0x34)
  t292 = (v8170 + v8177)
  t293 = (v8192 * v3179)
  t294 = (v8198 - v8200)
  t295 = (v8202 - v8210)
  t296 = (v8184 + v8222)
  t297 = (v8194 + v8222)
  t298 = (v8248 - v8200)
  t299 = (v8256 - v8210)
  t300 = (v8318 + v8316)
  t301 = (v8328 + v7414)
  t302 = (v8435 - v8433)
  t303 = (v8445 * v8447)
  t304 = (v8453 * v8447)
  t305 = (v8447 * v8437)
  t306 = (v8463 - v8433)
  t307 = (v8459 + v8433)
  t308 = (v8465 - v8459)
  t309 = (v8437 - v8459)
  t310 = (v8473 + v8495)
  t311 = (v8483 - v8495)
  t312 = (v8475 - v8495)
  t313 = (v8525 - v4671)
  t314 = (v8535 + v8527)
  t315 = (v8545 + v8455)
  t316 = (v8455 - v8555)
  t317 = (v8584 + v8576)
  t318 = (v8874 + v8878)
  t319 = (v8876 + v8878)
  t320 = (v8449 + v8890)
  t321 = (v8890 - v8888)
  t322 = (v8918 + v8908)
  t323 = (v8934 - v8876)
  t324 = (v8958 + v8956)
  t325 = (v8986 + v8978)
  t326 = (v9050 + v9042)
  t327 = (v9072 + v9064)
  t328 = (v9094 + v9086)
  t329 = (v9116 + v9108)
  t330 = (v8900 + v8555)
  t331 = (v9178 + v9170)
  t332 = (v9180 + v6255)
  t333 = (v9342 * v9340)
  t334 = (v9348 >> 0x20)
  t335 = (v9357 >> 0x3c)
  t336 = (v9350 >> (zext<64>(extract<7:0>(v9359)) & 0x3f))
  t337 = (v9366 ^ v9344)
  t338 = (v9373 * v9340)
  t339 = (v9380 ^ v9232)
  t340 = (v9391 * v9384)
  t341 = (v9397 ^ v9393)
  t342 = (v9384 * v9414)
  t343 = (v9420 ^ v9416)
  t344 = (v9439 * v9338)
  t345 = extract<127:64>((zext<?>(v9439) * zext<?>(v9338)))
  t346 = extract<63:0>(bvudiv(concat(v9442, v9441), zext<?>(v9242)))
  t347 = extract<63:0>(bvurem(concat(v9442, v9441), zext<?>(v9242)))
  t348 = extract<63:56>(v2056)
  t349 = extract<55:48>(v2056)
  t350 = extract<47:40>(v2056)
  t351 = extract<39:32>(v2056)
  t352 = extract<31:24>(v2056)
  t353 = extract<23:16>(v2056)
  t354 = extract<15:8>(v2056)
  t355 = extract<63:56>(v2055)
  t356 = extract<55:48>(v2055)
  t357 = extract<47:40>(v2055)
  t358 = extract<39:32>(v2055)
  t359 = extract<31:24>(v2055)
  t360 = extract<23:16>(v2055)
  t361 = extract<15:8>(v2055)
  t362 = extract<63:56>(v2049)
  t363 = extract<55:48>(v2049)
  t364 = extract<47:40>(v2049)
  t365 = extract<39:32>(v2049)
  t366 = extract<31:24>(v2049)
  t367 = extract<23:16>(v2049)
  t368 = extract<15:8>(v2049)
  t369 = extract<63:56>(v2053)
  t370 = extract<55:48>(v2053)
  t371 = extract<47:40>(v2053)
  t372 = extract<39:32>(v2053)
  t373 = extract<31:24>(v2053)
  t374 = extract<23:16>(v2053)
  t375 = extract<15:8>(v2053)
  t376 = extract<63:56>(v2054)
  t377 = extract<55:48>(v2054)
  t378 = extract<47:40>(v2054)
  t379 = extract<39:32>(v2054)
  t380 = extract<31:24>(v2054)
  t381 = extract<23:16>(v2054)
  t382 = extract<15:8>(v2054)
  t383 = extract<63:56>(v2050)
  t384 = extract<55:48>(v2050)
  t385 = extract<47:40>(v2050)
  t386 = extract<39:32>(v2050)
  t387 = extract<31:24>(v2050)
  t388 = extract<23:16>(v2050)
  t389 = extract<15:8>(v2050)
  t390 = extract<63:56>(v2059)
  t391 = extract<55:48>(v2059)
  t392 = extract<47:40>(v2059)
  t393 = extract<39:32>(v2059)
  t394 = extract<31:24>(v2059)
  t395 = extract<23:16>(v2059)
  t396 = extract<15:8>(v2059)
  t397 = extract<63:56>(v2058)
  t398 = extract<55:48>(v2058)
  t399 = extract<47:40>(v2058)
  t400 = extract<39:32>(v2058)
  t401 = extract<31:24>(v2058)
  t402 = extract<23:16>(v2058)
  t403 = extract<15:8>(v2058)
  t404 = extract<63:56>(v2057)
  t405 = extract<55:48>(v2057)
  t406 = extract<47:40>(v2057)
  t407 = extract<39:32>(v2057)
  t408 = extract<31:24>(v2057)
  t409 = extract<23:16>(v2057)
  t410 = extract<15:8>(v2057)
  t411 = extract<63:56>(v2048)
  t412 = extract<55:48>(v2048)
  t413 = extract<47:40>(v2048)
  t414 = extract<39:32>(v2048)
  t415 = extract<31:24>(v2048)
  t416 = extract<23:16>(v2048)
  t417 = extract<15:8>(v2048)
  t418 = extract<63:56>(v2051)
  t419 = extract<55:48>(v2051)
  t420 = extract<47:40>(v2051)
  t421 = extract<39:32>(v2051)
  t422 = extract<31:24>(v2051)
  t423 = extract<23:16>(v2051)
  t424 = extract<15:8>(v2051)
  t425 = extract<63:56>(v2792)
  t426 = extract<55:48>(v2792)
  t427 = extract<47:40>(v2792)
  t428 = extract<39:32>(v2792)
  t429 = extract<31:24>(v2792)
  t430 = extract<23:16>(v2792)
  t431 = extract<15:8>(v2792)
  t432 = extract<63:56>(v3069)
  t433 = extract<55:48>(v3069)
  t434 = extract<47:40>(v3069)
  t435 = extract<39:32>(v3069)
  t436 = extract<31:24>(v3069)
  t437 = extract<23:16>(v3069)
  t438 = extract<15:8>(v3069)
  t439 = extract<63:56>(v3101)
  t440 = extract<55:48>(v3101)
  t441 = extract<47:40>(v3101)
  t442 = extract<39:32>(v3101)
  t443 = extract<31:24>(v3101)
  t444 = extract<23:16>(v3101)
  t445 = extract<15:8>(v3101)
  t446 = extract<63:56>(v3127)
  t447 = extract<55:48>(v3127)
  t448 = extract<47:40>(v3127)
  t449 = extract<39:32>(v3127)
  t450 = extract<31:24>(v3127)
  t451 = extract<23:16>(v3127)
  t452 = extract<15:8>(v3127)
  t453 = extract<63:56>(v3140)
  t454 = extract<55:48>(v3140)
  t455 = extract<47:40>(v3140)
  t456 = extract<39:32>(v3140)
  t457 = extract<31:24>(v3140)
  t458 = extract<23:16>(v3140)
  t459 = extract<15:8>(v3140)
  t460 = extract<63:56>(v3153)
  t461 = extract<55:48>(v3153)
  t462 = extract<47:40>(v3153)
  t463 = extract<39:32>(v3153)
  t464 = extract<31:24>(v3153)
  t465 = extract<23:16>(v3153)
  t466 = extract<15:8>(v3153)
  t467 = extract<63:56>(v3166)
  t468 = extract<55:48>(v3166)
  t469 = extract<47:40>(v3166)
  t470 = extract<39:32>(v3166)
  t471 = extract<31:24>(v3166)
  t472 = extract<23:16>(v3166)
  t473 = extract<15:8>(v3166)
  t474 = extract<63:56>(v3179)
  t475 = extract<55:48>(v3179)
  t476 = extract<47:40>(v3179)
  t477 = extract<39:32>(v3179)
  t478 = extract<31:24>(v3179)
  t479 = extract<23:16>(v3179)
  t480 = extract<15:8>(v3179)
  t481 = extract<63:56>(v3192)
  t482 = extract<55:48>(v3192)
  t483 = extract<47:40>(v3192)
  t484 = extract<39:32>(v3192)
  t485 = extract<31:24>(v3192)
  t486 = extract<23:16>(v3192)
  t487 = extract<15:8>(v3192)
  t488 = extract<63:56>(v4408)
  t489 = extract<55:48>(v4408)
  t490 = extract<47:40>(v4408)
  t491 = extract<39:32>(v4408)
  t492 = extract<31:24>(v4408)
  t493 = extract<23:16>(v4408)
  t494 = extract<15:8>(v4408)
  t495 = extract<63:56>(v4671)
  t496 = extract<55:48>(v4671)
  t497 = extract<47:40>(v4671)
  t498 = extract<39:32>(v4671)
  t499 = extract<31:24>(v4671)
  t500 = extract<23:16>(v4671)
  t501 = extract<15:8>(v4671)
  t502 = (v4766 - v4773)
  t503 = (extract<31:0>(v4785) & extract<31:0>(v4713))
  t504 = extract<63:56>(v4788)
  t505 = extract<55:48>(v4788)
  t506 = extract<47:40>(v4788)
  t507 = extract<39:32>(v4788)
  t508 = extract<31:24>(v4787)
  t509 = extract<23:16>(v4787)
  t510 = extract<15:8>(v4787)
  t511 = (v5579 - v5586)
  t512 = extract<63:56>(v5700)
  t513 = extract<55:48>(v5700)
  t514 = extract<47:40>(v5700)
  t515 = extract<39:32>(v5700)
  t516 = extract<31:24>(v5700)
  t517 = extract<23:16>(v5700)
  t518 = extract<15:8>(v5700)
  t519 = (v6050 - v6057)
  t520 = extract<63:56>(v6255)
  t521 = extract<55:48>(v6255)
  t522 = extract<47:40>(v6255)
  t523 = extract<39:32>(v6255)
  t524 = extract<31:24>(v6255)
  t525 = extract<23:16>(v6255)
  t526 = extract<15:8>(v6255)
  t527 = extract<63:56>(v6660)
  t528 = extract<55:48>(v6660)
  t529 = extract<47:40>(v6660)
  t530 = extract<39:32>(v6660)
  t531 = extract<31:24>(v6660)
  t532 = extract<23:16>(v6660)
  t533 = extract<15:8>(v6660)
  t534 = extract<63:56>(v6863)
  t535 = extract<55:48>(v6863)
  t536 = extract<47:40>(v6863)
  t537 = extract<39:32>(v6863)
  t538 = extract<31:24>(v6863)
  t539 = extract<23:16>(v6863)
  t540 = extract<15:8>(v6863)
  t541 = extract<63:56>(v6882)
  t542 = extract<55:48>(v6882)
  t543 = extract<47:40>(v6882)
  t544 = extract<39:32>(v6882)
  t545 = extract<31:24>(v6882)
  t546 = extract<23:16>(v6882)
  t547 = extract<15:8>(v6882)
  t548 = extract<31:0>(v6360)
  t549 = (v6909 & 0x3ffffff)
  t550 = extract<31:24>(v6912)
  t551 = extract<23:16>(v6912)
  t552 = extract<15:8>(v6912)
  t553 = extract<7:0>(v6912)
  t554 = extract<31:0>((0x1 + v6360))
  t555 = extract<31:24>((0x1 + v6360))
  t556 = extract<23:16>((0x1 + v6360))
  t557 = extract<15:8>((0x1 + v6360))
  t558 = extract<7:0>((0x1 + v6360))
  t559 = (v6927 & 0x3ffffff)
  t560 = extract<31:0>(v6947)
  t561 = (v6954 & 0x3ffffff)
  t562 = extract<31:24>(v6957)
  t563 = extract<23:16>(v6957)
  t564 = extract<15:8>(v6957)
  t565 = (v6937 - v6912)
  t566 = (v6980 + zext<?>(v6974))
  t567 = extract<63:56>(v6984)
  t568 = extract<55:48>(v6984)
  t569 = extract<47:40>(v6984)
  t570 = extract<39:32>(v6984)
  t571 = extract<31:24>(v6983)
  t572 = extract<23:16>(v6983)
  t573 = extract<15:8>(v6983)
  t574 = (v6983 << 0x1a)
  t575 = (v7003 | v6937)
  t576 = extract<63:56>(v7252)
  t577 = extract<55:48>(v7252)
  t578 = extract<47:40>(v7252)
  t579 = extract<39:32>(v7252)
  t580 = extract<31:24>(v7252)
  t581 = extract<23:16>(v7252)
  t582 = extract<15:8>(v7252)
  t583 = extract<63:56>(v7275)
  t584 = extract<55:48>(v7275)
  t585 = extract<47:40>(v7275)
  t586 = extract<39:32>(v7275)
  t587 = extract<31:24>(v7275)
  t588 = extract<23:16>(v7275)
  t589 = extract<15:8>(v7275)
  t590 = extract<31:0>(v7318)
  t591 = extract<63:56>(v6360)
  t592 = extract<55:48>(v6360)
  t593 = extract<47:40>(v6360)
  t594 = extract<39:32>(v6360)
  t595 = extract<31:24>(v6360)
  t596 = extract<23:16>(v6360)
  t597 = extract<15:8>(v6360)
  t598 = (v7320 | extract<31:0>(v6360))
  t599 = extract<31:0>((v7318 + (v6360 * 0x2)))
  t600 = (v7342 - v7334)
  t601 = extract<31:0>((v7318 + v6360))
  t602 = (v7354 - v7334)
  t603 = (v7359 & v6927)
  t604 = (v7345 + 0x1)
  t605 = (v7378 - v7370)
  t606 = extract<63:56>(v7397)
  t607 = extract<55:48>(v7397)
  t608 = extract<47:40>(v7397)
  t609 = extract<39:32>(v7397)
  t610 = extract<31:24>(v7397)
  t611 = extract<23:16>(v7397)
  t612 = extract<15:8>(v7397)
  t613 = extract<63:56>(v7414)
  t614 = extract<55:48>(v7414)
  t615 = extract<47:40>(v7414)
  t616 = extract<39:32>(v7414)
  t617 = extract<31:24>(v7414)
  t618 = extract<23:16>(v7414)
  t619 = extract<15:8>(v7414)
  t620 = (v7354 & 0x3ffffff)
  t621 = (v7359 & 0x3ffffff)
  t622 = (v7378 & 0x3ffffff)
  t623 = (v7388 & 0x3ffffff)
  t624 = extract<31:0>((v7492 + v6947))
  t625 = (extract<31:0>(v6947) | extract<31:0>(v7492))
  t626 = extract<63:56>(v7503)
  t627 = extract<55:48>(v7503)
  t628 = extract<47:40>(v7503)
  t629 = extract<39:32>(v7503)
  t630 = extract<31:24>(v7502)
  t631 = extract<23:16>(v7502)
  t632 = extract<15:8>(v7502)
  t633 = (v6912 - v7460)
  t634 = (v7499 + extract<31:0>(v7536))
  t635 = (v7538 & 0x3ffffff)
  t636 = extract<31:24>(v7549)
  t637 = extract<23:16>(v7549)
  t638 = extract<15:8>(v7549)
  t639 = extract<7:0>(v7549)
  t640 = (v7538 - v7502)
  t641 = (v7468 - v7476)
  t642 = (v6983 & 0x3f)
  t643 = (v7468 - v7460)
  t644 = extract<31:0>((v7588 + v7593))
  t645 = extract<63:56>(v7618)
  t646 = extract<55:48>(v7618)
  t647 = extract<47:40>(v7618)
  t648 = extract<39:32>(v7618)
  t649 = extract<31:24>((v7588 + v7593))
  t650 = extract<23:16>((v7588 + v7593))
  t651 = extract<15:8>((v7588 + v7593))
  t652 = extract<31:0>((v7618 + v7565))
  t653 = (v7564 - extract<31:0>(v7615))
  t654 = (v7636 & v7592)
  t655 = (v7633 - extract<31:0>(v7615))
  t656 = (v7655 & 0x3ffffff)
  t657 = (v7636 & 0x3ffffff)
  t658 = (v7484 - v7476)
  t659 = extract<31:0>(v7701)
  t660 = (v7647 + extract<31:0>(v7701))
  t661 = (v7655 - v7710)
  t662 = (0x3ffffff & v7719)
  t663 = extract<31:24>(v7728)
  t664 = extract<23:16>(v7728)
  t665 = extract<15:8>(v7728)
  t666 = extract<63:56>(v7768)
  t667 = extract<55:48>(v7768)
  t668 = extract<47:40>(v7768)
  t669 = extract<39:32>(v7768)
  t670 = extract<31:24>(v7768)
  t671 = extract<23:16>(v7768)
  t672 = extract<15:8>(v7768)
  t673 = extract<31:0>(v7759)
  t674 = (v7786 | extract<31:0>(v7768))
  t675 = extract<31:24>(v7789)
  t676 = extract<23:16>(v7789)
  t677 = extract<15:8>(v7789)
  t678 = (v6957 - v7549)
  t679 = (extract<31:0>(v7492) + extract<31:0>(v7536))
  t680 = (v7823 & 0x3ffffff)
  t681 = (extract<31:0>(v7846) & extract<31:0>(v7536))
  t682 = (v7848 | extract<31:0>(v7821))
  t683 = (extract<31:0>(v7879) & extract<31:0>(v7588))
  t684 = (v7676 - v7668)
  t685 = (extract<31:0>(v7904) | v7881)
  t686 = (v7676 - v7549)
  t687 = (v7502 + extract<31:0>(v7615))
  t688 = -(v7933)
  t689 = (v7942 & 0x3ffffff)
  t690 = (extract<31:0>(v7967) & extract<31:0>(v7615))
  t691 = (v7969 | extract<31:0>(v7929))
  t692 = (v7728 - v7668)
  t693 = extract<63:56>(v8002)
  t694 = extract<55:48>(v8002)
  t695 = extract<47:40>(v8002)
  t696 = extract<39:32>(v8002)
  t697 = extract<31:24>(v8002)
  t698 = extract<23:16>(v8002)
  t699 = extract<15:8>(v8002)
  t700 = extract<63:56>(v8015)
  t701 = extract<55:48>(v8015)
  t702 = extract<47:40>(v8015)
  t703 = extract<39:32>(v8015)
  t704 = extract<31:24>(v8015)
  t705 = extract<23:16>(v8015)
  t706 = extract<15:8>(v8015)
  t707 = extract<63:56>(v8028)
  t708 = extract<55:48>(v8028)
  t709 = extract<47:40>(v8028)
  t710 = extract<39:32>(v8028)
  t711 = extract<31:24>(v8028)
  t712 = extract<23:16>(v8028)
  t713 = extract<15:8>(v8028)
  t714 = extract<63:56>(v8041)
  t715 = extract<55:48>(v8041)
  t716 = extract<47:40>(v8041)
  t717 = extract<39:32>(v8041)
  t718 = extract<31:24>(v8041)
  t719 = extract<23:16>(v8041)
  t720 = extract<15:8>(v8041)
  t721 = extract<63:56>(v7189)
  t722 = extract<55:48>(v7189)
  t723 = extract<47:40>(v7189)
  t724 = extract<39:32>(v7189)
  t725 = extract<31:24>(v7189)
  t726 = extract<23:16>(v7189)
  t727 = extract<15:8>(v7189)
  t728 = extract<63:56>(v8065)
  t729 = extract<55:48>(v8065)
  t730 = extract<47:40>(v8065)
  t731 = extract<39:32>(v8065)
  t732 = extract<31:24>(v8065)
  t733 = extract<23:16>(v8065)
  t734 = extract<15:8>(v8065)
  t735 = (extract<31:0>(v8096) & extract<31:0>(v7701))
  t736 = (v8098 | extract<31:0>(v8080))
  t737 = (v7977 + v7789)
  t738 = (v8114 + v8106)
  t739 = (extract<31:0>(v7759) + extract<31:0>(v7768))
  t740 = (v8132 + v7856)
  t741 = (v8141 + v7906)
  t742 = (v8150 - v8123)
  t743 = extract<63:56>(v8414)
  t744 = extract<55:48>(v8414)
  t745 = extract<47:40>(v8414)
  t746 = extract<39:32>(v8414)
  t747 = extract<31:24>(v8414)
  t748 = extract<23:16>(v8414)
  t749 = extract<15:8>(v8414)
  t750 = extract<63:56>(v8555)
  t751 = extract<55:48>(v8555)
  t752 = extract<47:40>(v8555)
  t753 = extract<39:32>(v8555)
  t754 = extract<31:24>(v8555)
  t755 = extract<23:16>(v8555)
  t756 = extract<15:8>(v8555)
  t757 = extract<63:56>(v8670)
  t758 = extract<55:48>(v8670)
  t759 = extract<47:40>(v8670)
  t760 = extract<39:32>(v8670)
  t761 = extract<31:24>(v8670)
  t762 = extract<23:16>(v8670)
  t763 = extract<15:8>(v8670)
  t764 = extract<63:56>(v9002)
  t765 = extract<55:48>(v9002)
  t766 = extract<47:40>(v9002)
  t767 = extract<39:32>(v9002)
  t768 = extract<31:24>(v9002)
  t769 = extract<23:16>(v9002)
  t770 = extract<15:8>(v9002)
  t771 = extract<63:56>(v9268)
  t772 = extract<55:48>(v9268)
  t773 = extract<47:40>(v9268)
  t774 = extract<39:32>(v9268)
  t775 = extract<31:24>(v9268)
  t776 = extract<23:16>(v9268)
  t777 = extract<15:8>(v9268)
  t778 = extract<63:56>(v9258)
  t779 = extract<55:48>(v9258)
  t780 = extract<47:40>(v9258)
  t781 = extract<39:32>(v9258)
  t782 = extract<31:24>(v9258)
  t783 = extract<23:16>(v9258)
  t784 = extract<15:8>(v9258)
  t785 = extract<63:56>(v9224)
  t786 = extract<55:48>(v9224)
  t787 = extract<47:40>(v9224)
  t788 = extract<39:32>(v9224)
  t789 = extract<31:24>(v9224)
  t790 = extract<23:16>(v9224)
  t791 = extract<15:8>(v9224)
  t792 = (v9280 & v9399)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1822c839a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18229d257: mov rbp, rsp
    rbp = v2770;

    // 0x18229d261: mov r14, qword ptr [r12 + 0x50]
    r14 = v2054;

    // 0x18229d26d: mov rdx, qword ptr [r12 + 0x148]
    rdx = v2484;

    // 0x18229d279: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x18229d288: sub r14, r8
    r14 = t1;

    // 0x18229d2c2: mov rsi, rcx
    rsi = v2878;

    // 0x18229d309: imul r14, rax
    r14 = v2822;

    // 0x18229d328: mov rcx, rdx
    rcx = v2986;

    // 0x18229d346: mov rcx, qword ptr [r12 + 0x68]
    rcx = v2050;

    // 0x18229d34b: add rcx, rax
    rcx = t2;

    // 0x18229d355: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18229d360: mov rax, qword ptr [r12 + 8]
    rax = v2056;

    // 0x18229d372: mov rax, qword ptr [r12 + 0x30]
    rax = v2049;

    // 0x18229d37e: mov rax, qword ptr [r12 + 0x38]
    rax = v2053;

    // 0x18229d387: mov rax, qword ptr [r12 + 0xd8]
    rax = v2059;

    // 0x18229d393: mov rax, qword ptr [r12 + 0x130]
    rax = v2057;

    // 0x18229d3a2: mov rax, qword ptr [r12 + 0x160]
    rax = v2048;

    // 0x18229d3b1: mov rax, qword ptr [r12 + 0x168]
    rax = v2051;

    // 0x18229d3c0: mov rax, qword ptr [r12 + 0x188]
    rax = v2598;

    // 0x18229d3cf: mov rbx, qword ptr [r12 + 0x190]
    rbx = v2652;

    // 0x18229d3f7: mov r15, rdx
    r15 = v3220;

    // 0x18229d412: or r14, r15
    r14 = v3248;

    // 0x18229d418: mov r15, rdx
    r15 = v3220;

    // 0x18229d440: or r12, r15
    r12 = v3348;

    // 0x18229d443: mov rax, rdx
    rax = v3220;

    // 0x18229d459: btr r12, 0x3f
    r12 = v3369;

    // 0x18229d45e: or r12, rax
    r12 = v3412;

    // 0x18229d464: mov r13, r8
    r13 = v2820;

    // 0x18229d478: mov rax, rdx
    rax = v3220;

    // 0x18229d48c: mov rcx, rax
    rcx = v3477;

    // 0x18229d493: or rsi, rcx
    rsi = v3444;

    // 0x18229d4bd: or r15, rax
    r15 = v3534;

    // 0x18229d4c3: lea rax, [r12 + r13]
    rax = v3414;

    // 0x18229d4c7: sub r15, r13
    r15 = v3557;

    // 0x18229d508: add rdx, rsi
    rdx = v3621;

    // 0x18229d50f: mov r9, r11
    r9 = v2847;

    // 0x18229d554: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3101;

    // 0x18229d558: mov rax, rsi
    rax = v3715;

    // 0x18229d55b: sub rax, r8
    rax = t3;

    // 0x18229d55e: mov r15, qword ptr [rbp - 8]
    r15 = v2969;

    // 0x18229d562: imul rax, r15
    rax = v3719;

    // 0x18229d56a: add rdx, rcx
    rdx = v3696;

    // 0x18229d57e: mov rax, r8
    rax = v2820;

    // 0x18229d5a8: sub rax, rcx
    rax = v3806;

    // 0x18229d5bb: mov r11, rbx
    r11 = v3218;

    // 0x18229d5be: add r14, rcx
    r14 = v3832;

    // 0x18229d5c5: add r14, rdx
    r14 = v3842;

    // 0x18229d604: mov r12, r9
    r12 = v3645;

    // 0x18229d614: add rax, rcx
    rax = v3928;

    // 0x18229d64f: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2878;

    // 0x18229d653: imul r14, rbx
    r14 = v3985;

    // 0x18229d65a: mov rax, rsi
    rax = v3715;

    // 0x18229d65d: sub rax, r14
    rax = t4;

    // 0x18229d667: sub rax, r11
    rax = t5;

    // 0x18229d674: add rcx, rax
    rcx = t6;

    // 0x18229d677: mov r9, qword ptr [rbp - 0x10]
    r9 = v2910;

    // 0x18229d68f: sub rax, rcx
    rax = v4061;

    // 0x18229d6a2: add r14, rcx
    r14 = v4087;

    // 0x18229d6a9: add r14, rdx
    r14 = v4095;

    // 0x18229d6b9: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3205;

    // 0x18229d6c0: sub rax, rsi
    rax = v4117;

    // 0x18229d6d0: imul rcx, rbx
    rcx = v4136;

    // 0x18229d6f9: sub rdx, rsi
    rdx = v4175;

    // 0x18229d6ff: add rcx, rsi
    rcx = v4144;

    // 0x18229d706: add rcx, rax
    rcx = v4198;

    // 0x18229d709: sub rdx, rax
    rdx = v4190;

    // 0x18229d721: add rax, rcx
    rax = v4210;

    // 0x18229d732: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3140;

    // 0x18229d736: mov rax, rcx
    rax = v4272;

    // 0x18229d739: sub rax, r8
    rax = t7;

    // 0x18229d73c: imul rax, r15
    rax = v4276;

    // 0x18229d740: mov rax, qword ptr [rax + r8]
    rax = v3737;

    // 0x18229d75f: sub r8, rcx
    r8 = t8;

    // 0x18229d762: mov r9, rcx
    r9 = v4272;

    // 0x18229d765: sub r8, rsi
    r8 = t9;

    // 0x18229d772: add rax, r8
    rax = t10;

    // 0x18229d789: sub rcx, rax
    rcx = v4362;

    // 0x18229d799: add rsi, r9
    rsi = t11;

    // 0x18229d79c: add rsi, rax
    rsi = v4388;

    // 0x18229d7a3: add rsi, rdx
    rsi = v4396;

    // 0x18229d7b4: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3166;

    // 0x18229d7bb: mov rdx, rdi
    rdx = v4429;

    // 0x18229d7be: xor rdx, rax
    rdx = t12;

    // 0x18229d7c1: imul rdx, rax
    rdx = t13;

    // 0x18229d7c5: mov rcx, rdx
    rcx = v4440;

    // 0x18229d7c8: shr rcx, 0x3c
    rcx = t14;

    // 0x18229d7cc: mov rsi, rdx
    rsi = v4440;

    // 0x18229d7cf: shr rsi, 0x20
    rsi = t15;

    // 0x18229d7d3: shr rsi, cl
    rsi = t16;

    // 0x18229d7d6: xor rsi, rdx
    rsi = t17;

    // 0x18229d7d9: mov r10, rsi
    r10 = v4469;

    // 0x18229d7e6: mov rsi, rdi
    rsi = v4429;

    // 0x18229d7e9: mov r13, rdi
    r13 = v4429;

    // 0x18229d7ec: xor rsi, rdx
    rsi = t18;

    // 0x18229d7ef: imul rsi, rdx
    rsi = t19;

    // 0x18229d7f3: mov rcx, rsi
    rcx = v4491;

    // 0x18229d7f6: shr rcx, 0x3c
    rcx = t20;

    // 0x18229d7fa: mov r11, rsi
    r11 = v4491;

    // 0x18229d7fd: shr r11, 0x20
    r11 = t21;

    // 0x18229d801: shr r11, cl
    r11 = t22;

    // 0x18229d804: imul r10, rax
    r10 = t23;

    // 0x18229d808: xor r11, rsi
    r11 = t24;

    // 0x18229d80b: imul r11, rdx
    r11 = t25;

    // 0x18229d819: mov rdx, rdi
    rdx = v4429;

    // 0x18229d81c: xor rdx, rax
    rdx = t26;

    // 0x18229d81f: imul rdx, rax
    rdx = t27;

    // 0x18229d823: mov rcx, rdx
    rcx = v4546;

    // 0x18229d826: shr rcx, 0x3c
    rcx = t28;

    // 0x18229d82a: mov rsi, rdx
    rsi = v4546;

    // 0x18229d82d: shr rsi, 0x20
    rsi = t29;

    // 0x18229d831: shr rsi, cl
    rsi = t30;

    // 0x18229d834: xor rsi, rdx
    rsi = t31;

    // 0x18229d837: imul rsi, rax
    rsi = t32;

    // 0x18229d83b: xor rsi, r11
    rsi = t33;

    // 0x18229d848: xor r14, rsi
    r14 = t34;

    // 0x18229d855: mov rdx, rdi
    rdx = v4429;

    // 0x18229d858: xor rdx, rax
    rdx = t35;

    // 0x18229d85b: imul rdx, rax
    rdx = t36;

    // 0x18229d85f: mov rcx, rdx
    rcx = v4613;

    // 0x18229d862: shr rcx, 0x3c
    rcx = t37;

    // 0x18229d866: mov rsi, rdx
    rsi = v4613;

    // 0x18229d869: shr rsi, 0x20
    rsi = t38;

    // 0x18229d86d: shr rsi, cl
    rsi = t39;

    // 0x18229d870: xor rsi, rdx
    rsi = t40;

    // 0x18229d873: imul rsi, rax
    rsi = t41;

    // 0x18229d877: xor rsi, r11
    rsi = t42;

    // 0x18229d884: xor rcx, rsi
    rcx = t43;

    // 0x18229d887: mov rax, r10
    rax = v4520;

    // 0x18229d88a: xor rax, r11
    rax = t44;

    // 0x18229d89e: add r10, rax
    r10 = t45;

    // 0x18229d8a3: or rcx, r14
    rcx = t46;

    // 0x18229d8a6: sete al
    rax = t47;

    // 0x18229d8b3: mov rsi, rdi
    rsi = v4429;

    // 0x18229d8b6: xor rsi, rdx
    rsi = t48;

    // 0x18229d8b9: imul rsi, rdx
    rsi = t49;

    // 0x18229d8bd: mov rcx, rsi
    rcx = v4726;

    // 0x18229d8c0: shr rcx, 0x3c
    rcx = t50;

    // 0x18229d8c4: mov rdi, rsi
    rdi = v4726;

    // 0x18229d8c7: shr rdi, 0x20
    rdi = t51;

    // 0x18229d8cb: shr rdi, cl
    rdi = t52;

    // 0x18229d8ce: xor rdi, rsi
    rdi = t53;

    // 0x18229d8d1: imul rdi, rdx
    rdi = t54;

    // 0x18229d8d5: xor rdi, r11
    rdi = t55;

    // 0x18229d8eb: sete r9b
    r9 = t56;

    // 0x18229d8ef: and r9d, eax
    r9 = t57;

    // 0x18229d900: mov r8, qword ptr [rbp - 0x40]
    r8 = v3114;

    // 0x18229d904: mov rdx, r8
    rdx = v4808;

    // 0x18229d90e: mov rcx, rdx
    rcx = v4819;

    // 0x18229d915: mov r14, rdx
    r14 = v4819;

    // 0x18229d92c: mov rsi, r8
    rsi = v4808;

    // 0x18229d936: mov rcx, rsi
    rcx = v4866;

    // 0x18229d93d: mov r11, rsi
    r11 = v4866;

    // 0x18229d95f: mov rdx, r8
    rdx = v4808;

    // 0x18229d969: mov rcx, rdx
    rcx = v4928;

    // 0x18229d970: mov rsi, rdx
    rsi = v4928;

    // 0x18229d9ab: mov rdx, r8
    rdx = v4808;

    // 0x18229d9b5: mov rcx, rdx
    rcx = v5011;

    // 0x18229d9bc: mov rsi, rdx
    rsi = v5011;

    // 0x18229d9dd: imul r10, r9
    r10 = t58;

    // 0x18229d9e1: mov r12, qword ptr [rbp - 0xf0]
    r12 = v2818;

    // 0x18229d9eb: mov rdx, rbx
    rdx = v3993;

    // 0x18229da01: sub r14, r10
    r14 = t59;

    // 0x18229da04: imul r14, rcx
    r14 = v5097;

    // 0x18229da15: mov rdi, rax
    rdi = v5120;

    // 0x18229da2d: mov rcx, r8
    rcx = v5149;

    // 0x18229da34: mov rsi, r8
    rsi = v5149;

    // 0x18229da3b: shr rsi, cl
    rsi = v5164;

    // 0x18229da4f: add r14, r10
    r14 = t60;

    // 0x18229da52: mov rcx, rsi
    rcx = v5189;

    // 0x18229da55: sub rcx, r14
    rcx = t61;

    // 0x18229da62: add r8, rcx
    r8 = t62;

    // 0x18229da73: mov rax, qword ptr [rbp - 0x28]
    rax = v3153;

    // 0x18229da77: mov rsi, rax
    rsi = v5241;

    // 0x18229da7a: xor rsi, rdx
    rsi = t63;

    // 0x18229da7d: imul rsi, rdx
    rsi = t64;

    // 0x18229da81: mov rcx, rsi
    rcx = v5252;

    // 0x18229da84: shr rcx, 0x3c
    rcx = t65;

    // 0x18229da88: mov r15, rsi
    r15 = v5252;

    // 0x18229da8b: shr r15, 0x20
    r15 = t66;

    // 0x18229da8f: shr r15, cl
    r15 = t67;

    // 0x18229da92: add r8, r14
    r8 = v5207;

    // 0x18229da95: xor r15, rsi
    r15 = t68;

    // 0x18229da98: imul r15, rdx
    r15 = t69;

    // 0x18229daa6: mov rsi, rax
    rsi = v5241;

    // 0x18229daa9: xor rsi, rdx
    rsi = t70;

    // 0x18229daac: imul rsi, rdx
    rsi = t71;

    // 0x18229dab0: mov rcx, rsi
    rcx = v5311;

    // 0x18229dab3: shr rcx, 0x3c
    rcx = t72;

    // 0x18229dab7: mov r11, rsi
    r11 = v5311;

    // 0x18229daba: shr r11, 0x20
    r11 = t73;

    // 0x18229dabe: shr r11, cl
    r11 = t74;

    // 0x18229dac1: xor r11, rsi
    r11 = t75;

    // 0x18229dac4: imul r11, rdx
    r11 = t76;

    // 0x18229dacb: mov r9, qword ptr [rbp - 0x10]
    r9 = v2910;

    // 0x18229dadc: sub r10, r8
    r10 = t77;

    // 0x18229daed: xor r15, r11
    r15 = t78;

    // 0x18229dafc: xor rbx, r15
    rbx = t79;

    // 0x18229daff: setne cl
    rcx = t80;

    // 0x18229db10: mov rsi, rax
    rsi = v5241;

    // 0x18229db13: xor rsi, rdx
    rsi = t81;

    // 0x18229db16: imul rsi, rdx
    rsi = t82;

    // 0x18229db1a: mov rcx, rsi
    rcx = v5436;

    // 0x18229db1d: shr rcx, 0x3c
    rcx = t83;

    // 0x18229db21: mov rdi, rsi
    rdi = v5436;

    // 0x18229db24: shr rdi, 0x20
    rdi = t84;

    // 0x18229db28: shr rdi, cl
    rdi = t85;

    // 0x18229db2b: xor rdi, rsi
    rdi = t86;

    // 0x18229db2e: imul rdi, rdx
    rdi = t87;

    // 0x18229db32: xor rdi, r11
    rdi = t88;

    // 0x18229db41: xor rcx, rdi
    rcx = t89;

    // 0x18229db44: setne dl
    rdx = t90;

    // 0x18229db4b: or rcx, rbx
    rcx = t91;

    // 0x18229db4e: sete r14b
    r14 = t92;

    // 0x18229db52: and r14b, r9b
    r14 = t93;

    // 0x18229db5f: mov rsi, rax
    rsi = v5241;

    // 0x18229db62: xor rsi, rdx
    rsi = t94;

    // 0x18229db65: imul rsi, rdx
    rsi = t95;

    // 0x18229db69: mov rcx, rsi
    rcx = v5539;

    // 0x18229db6c: shr rcx, 0x3c
    rcx = t96;

    // 0x18229db70: mov rdi, rsi
    rdi = v5539;

    // 0x18229db73: shr rdi, 0x20
    rdi = t97;

    // 0x18229db77: shr rdi, cl
    rdi = t98;

    // 0x18229db7a: xor rdi, rsi
    rdi = t99;

    // 0x18229db7d: imul rdi, rdx
    rdi = t100;

    // 0x18229db81: xor rdi, r11
    rdi = t101;

    // 0x18229db95: setne sil
    rsi = t102;

    // 0x18229db9d: sete dl
    rdx = t103;

    // 0x18229dba0: mov r9, rdx
    r9 = v5623;

    // 0x18229dbad: xor rax, rdx
    rax = t104;

    // 0x18229dbb0: imul rax, rdx
    rax = t105;

    // 0x18229dbb4: mov rcx, rax
    rcx = v5636;

    // 0x18229dbb7: shr rcx, 0x3c
    rcx = t106;

    // 0x18229dbbb: mov rsi, rax
    rsi = v5636;

    // 0x18229dbbe: mov rdi, rax
    rdi = v5636;

    // 0x18229dbc1: shr rsi, 0x20
    rsi = t107;

    // 0x18229dbc5: shr rsi, cl
    rsi = t108;

    // 0x18229dbcf: mov rax, r9
    rax = v5669;

    // 0x18229dbd6: xor rsi, rdi
    rsi = t109;

    // 0x18229dbd9: imul rsi, rdx
    rsi = t110;

    // 0x18229dbdd: xor rsi, r11
    rsi = t111;

    // 0x18229dbe7: mov r11, rsi
    r11 = v5700;

    // 0x18229dbea: sub r11, r8
    r11 = t112;

    // 0x18229dbed: sub r11, r10
    r11 = v5720;

    // 0x18229dbfa: mov rsi, r13
    rsi = v4482;

    // 0x18229dbfd: xor rsi, rdx
    rsi = t113;

    // 0x18229dc00: imul rsi, rdx
    rsi = t114;

    // 0x18229dc04: mov rcx, rsi
    rcx = v5747;

    // 0x18229dc07: shr rcx, 0x3c
    rcx = t115;

    // 0x18229dc0b: mov rbx, rsi
    rbx = v5747;

    // 0x18229dc0e: shr rbx, 0x20
    rbx = t116;

    // 0x18229dc12: shr rbx, cl
    rbx = t117;

    // 0x18229dc1f: add rdi, r11
    rdi = t118;

    // 0x18229dc22: xor rbx, rsi
    rbx = t119;

    // 0x18229dc25: imul rbx, rdx
    rbx = t120;

    // 0x18229dc33: mov rsi, r13
    rsi = v4482;

    // 0x18229dc36: xor rsi, rdx
    rsi = t121;

    // 0x18229dc39: imul rsi, rdx
    rsi = t122;

    // 0x18229dc3d: mov rcx, rsi
    rcx = v5808;

    // 0x18229dc40: shr rcx, 0x3c
    rcx = t123;

    // 0x18229dc44: mov r11, rsi
    r11 = v5808;

    // 0x18229dc47: shr r11, 0x20
    r11 = t124;

    // 0x18229dc4b: shr r11, cl
    r11 = t125;

    // 0x18229dc4e: xor r11, rsi
    r11 = t126;

    // 0x18229dc51: imul r11, rdx
    r11 = t127;

    // 0x18229dc55: xor rbx, r11
    rbx = t128;

    // 0x18229dc62: xor r15, rbx
    r15 = t129;

    // 0x18229dc6f: mov rsi, r13
    rsi = v4482;

    // 0x18229dc72: xor rsi, rdx
    rsi = t130;

    // 0x18229dc75: imul rsi, rdx
    rsi = t131;

    // 0x18229dc79: mov rcx, rsi
    rcx = v5875;

    // 0x18229dc7c: shr rcx, 0x3c
    rcx = t132;

    // 0x18229dc80: mov r9, rsi
    r9 = v5875;

    // 0x18229dc83: shr r9, 0x20
    r9 = t133;

    // 0x18229dc87: shr r9, cl
    r9 = t134;

    // 0x18229dc8a: xor r9, rsi
    r9 = t135;

    // 0x18229dc8d: imul r9, rdx
    r9 = t136;

    // 0x18229dc91: xor r9, r11
    r9 = t137;

    // 0x18229dc9e: xor rcx, r9
    rcx = t138;

    // 0x18229dca8: mov rax, qword ptr [rbp - 0x50]
    rax = v3924;

    // 0x18229dcb2: add rbx, r8
    rbx = v5281;

    // 0x18229dcbf: sub r14, rbx
    r14 = t139;

    // 0x18229dccd: or rcx, r15
    rcx = t140;

    // 0x18229dcd0: sete r15b
    r15 = t141;

    // 0x18229dcde: mov rsi, r13
    rsi = v4482;

    // 0x18229dce1: xor rsi, rdx
    rsi = t142;

    // 0x18229dce4: imul rsi, rdx
    rsi = t143;

    // 0x18229dce8: mov rcx, rsi
    rcx = v6003;

    // 0x18229dceb: shr rcx, 0x3c
    rcx = t144;

    // 0x18229dcef: mov r9, rsi
    r9 = v6003;

    // 0x18229dcf2: shr r9, 0x20
    r9 = t145;

    // 0x18229dcf6: shr r9, cl
    r9 = t146;

    // 0x18229dcf9: and r15b, al
    r15 = t147;

    // 0x18229dcfc: xor r9, rsi
    r9 = t148;

    // 0x18229dcff: imul r9, rdx
    r9 = t149;

    // 0x18229dd03: xor r9, r11
    r9 = t150;

    // 0x18229dd15: sete dl
    rdx = t151;

    // 0x18229dd18: mov rax, rdx
    rax = v6074;

    // 0x18229dd25: mov rdx, qword ptr [rbp - 8]
    rdx = v4408;

    // 0x18229dd29: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3027;

    // 0x18229dd2d: add rsi, qword ptr [rcx + rdx]
    rsi = v6082;

    // 0x18229dd3f: mov rsi, r13
    rsi = v4482;

    // 0x18229dd42: xor rsi, rdx
    rsi = t152;

    // 0x18229dd45: imul rsi, rdx
    rsi = t153;

    // 0x18229dd49: mov rcx, rsi
    rcx = v6114;

    // 0x18229dd4c: shr rcx, 0x3c
    rcx = t154;

    // 0x18229dd50: mov r9, rsi
    r9 = v6114;

    // 0x18229dd53: shr r9, 0x20
    r9 = t155;

    // 0x18229dd57: shr r9, cl
    r9 = t156;

    // 0x18229dd5e: mov r15, rax
    r15 = v6076;

    // 0x18229dd68: xor r9, rsi
    r9 = t157;

    // 0x18229dd6b: imul r9, rdx
    r9 = t158;

    // 0x18229dd6f: xor r9, r11
    r9 = t159;

    // 0x18229dd72: sub r9, r8
    r9 = t160;

    // 0x18229dd75: sub r9, r10
    r9 = v6183;

    // 0x18229dd78: sub r9, rdi
    r9 = v6191;

    // 0x18229dd7b: sub r9, r14
    r9 = v6199;

    // 0x18229dd88: add rax, r9
    rax = t161;

    // 0x18229dd8b: add rbx, qword ptr [rbp - 0x120]
    rbx = t162;

    // 0x18229dd92: add rbx, r14
    rbx = v6225;

    // 0x18229dd9f: add rcx, rbx
    rcx = t163;

    // 0x18229dda6: add rcx, rax
    rcx = v6243;

    // 0x18229ddba: mov r8, r12
    r8 = v5071;

    // 0x18229ddc0: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2986;

    // 0x18229ddc4: mov rcx, rdi
    rcx = v6285;

    // 0x18229ddd8: mov r12, qword ptr [rbp - 0x60]
    r12 = v2805;

    // 0x18229de03: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3127;

    // 0x18229de0a: imul r13, rcx
    r13 = t164;

    // 0x18229de18: imul rdx, rcx
    rdx = t165;

    // 0x18229de1c: lea r9, [rdi + rcx]
    r9 = t166;

    // 0x18229de2a: lea rsi, [r9 + rcx]
    rsi = t167;

    // 0x18229de2e: imul rsi, qword ptr [rbp - 0x30]
    rsi = t168;

    // 0x18229de33: mov r8, qword ptr [rbp - 0x40]
    r8 = v3114;

    // 0x18229de3a: sub r8, rsi
    r8 = t169;

    // 0x18229de3d: lea rbx, [r8 + rcx]
    rbx = t170;

    // 0x18229de41: mov r15, qword ptr [rbp - 0xb8]
    r15 = v5077;

    // 0x18229de48: imul rbx, r15
    rbx = v6398;

    // 0x18229de4f: add rdx, rdi
    rdx = t171;

    // 0x18229de52: add rdi, r13
    rdi = t172;

    // 0x18229de55: sub rdi, rsi
    rdi = t173;

    // 0x18229de58: sub rdx, rsi
    rdx = t174;

    // 0x18229de5b: lea r11, [rsi + rbx]
    r11 = t175;

    // 0x18229de5f: sub r9, r11
    r9 = t176;

    // 0x18229de62: lea r10, [r9 + rcx]
    r10 = t177;

    // 0x18229de66: mov r14, qword ptr [rbp - 0x58]
    r14 = v5120;

    // 0x18229de6e: sub rdi, rbx
    rdi = t178;

    // 0x18229de71: sub rdx, rbx
    rdx = t179;

    // 0x18229de74: sub rcx, r10
    rcx = v6372;

    // 0x18229de77: add r8, rcx
    r8 = t180;

    // 0x18229de7a: sub r8, rbx
    r8 = t181;

    // 0x18229de7d: add rcx, r9
    rcx = t182;

    // 0x18229de80: mov rsi, r12
    rsi = v6310;

    // 0x18229de86: add rax, r11
    rax = t183;

    // 0x18229de89: sub rdi, r10
    rdi = v6464;

    // 0x18229de8c: sub rdx, r10
    rdx = v6472;

    // 0x18229de8f: add rax, r10
    rax = v6522;

    // 0x18229de92: mov r9, qword ptr [rbp - 0xd8]
    r9 = v5372;

    // 0x18229de9d: sub rdx, rdi
    rdx = v6538;

    // 0x18229dea0: sub r8, rdi
    r8 = v6496;

    // 0x18229dea3: sub rcx, rdi
    rcx = v6504;

    // 0x18229dea6: add rax, rdi
    rax = v6546;

    // 0x18229dea9: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5669;

    // 0x18229deb1: sub r8, rdx
    r8 = v6568;

    // 0x18229deb4: sub rcx, rdx
    rcx = v6576;

    // 0x18229deb7: add rax, rdx
    rax = v6584;

    // 0x18229deba: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5966;

    // 0x18229dec2: sub rcx, r8
    rcx = v6606;

    // 0x18229dec5: add rax, r8
    rax = v6614;

    // 0x18229ded2: add r8, rax
    r8 = t184;

    // 0x18229ded5: mov r12, qword ptr [rbp - 8]
    r12 = v6147;

    // 0x18229dedd: add r8, rcx
    r8 = v6646;

    // 0x18229def9: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3101;

    // 0x18229defd: add rcx, rax
    rcx = t185;

    // 0x18229df00: mov r10, r14
    r10 = v6458;

    // 0x18229df03: mov r8, r14
    r8 = v6458;

    // 0x18229df06: mov rbx, r15
    rbx = v6400;

    // 0x18229df09: or r8, r15
    r8 = v6400;

    // 0x18229df13: mov rax, rdx
    rax = v6622;

    // 0x18229df16: or rax, r9
    rax = v6554;

    // 0x18229df19: mov r15, r9
    r15 = v6554;

    // 0x18229df1c: mov r11, qword ptr [rbp - 0x30]
    r11 = v4788;

    // 0x18229df20: or rax, r11
    rax = v6745;

    // 0x18229df23: or rax, rdi
    rax = v6747;

    // 0x18229df26: or rax, r8
    rax = t186;

    // 0x18229df29: or rax, r12
    rax = v6761;

    // 0x18229df2c: imul rcx, rax
    rcx = t187;

    // 0x18229df30: mov r12, rcx
    r12 = v6775;

    // 0x18229df33: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2792;

    // 0x18229df3a: mov r8, qword ptr [rbp - 0x98]
    r8 = v3048;

    // 0x18229df41: add rcx, r8
    rcx = t188;

    // 0x18229df44: imul rcx, rax
    rcx = t189;

    // 0x18229df5c: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3069;

    // 0x18229df63: imul r11, r9
    r11 = t190;

    // 0x18229df67: mov r14, qword ptr [rbp - 0x20]
    r14 = v6084;

    // 0x18229df6b: sub r14, r11
    r14 = t191;

    // 0x18229df78: add r14, rax
    r14 = t192;

    // 0x18229df7b: mov rdx, r14
    rdx = v6833;

    // 0x18229df7e: imul rdx, rbx
    rdx = v6841;

    // 0x18229df82: sub r9, r11
    r9 = t193;

    // 0x18229df85: sub r9, rdx
    r9 = t194;

    // 0x18229df88: add r12, qword ptr [rbp - 0xe0]
    r12 = t195;

    // 0x18229df93: add rcx, rdi
    rcx = t196;

    // 0x18229df9d: mov rsi, r9
    rsi = v6855;

    // 0x18229dfa9: mov eax, r13d
    rax = t197;

    // 0x18229dfac: and eax, ecx
    rax = t198;

    // 0x18229dfb1: lea ebx, [r13 + 1]
    rbx = t199;

    // 0x18229dfbb: and ebx, ecx
    rbx = t200;

    // 0x18229dfbd: mov r12, r13
    r12 = v6360;

    // 0x18229dfc0: shr r12, 0x1a
    r12 = t201;

    // 0x18229dfc4: mov r10d, r12d
    r10 = t202;

    // 0x18229dfc7: and r10d, ecx
    r10 = t203;

    // 0x18229dfd3: mov r10d, r12d
    r10 = t204;

    // 0x18229dfd6: adc r10d, 0
    r10 = t205;

    // 0x18229dfde: shl r10d, 0x1a
    r10 = t206;

    // 0x18229dfe2: or r10d, ebx
    r10 = t207;

    // 0x18229dfe5: add r10, r8
    r10 = t208;

    // 0x18229dfe8: sub r10, r11
    r10 = t209;

    // 0x18229dfeb: sub r10, rsi
    r10 = v7027;

    // 0x18229dfee: sub r10, rdx
    r10 = t210;

    // 0x18229dff5: sub r9, rsi
    r9 = v6855;

    // 0x18229dff8: sub r9, r10
    r9 = v7055;

    // 0x18229dffb: add r11, rdi
    r11 = t211;

    // 0x18229dffe: mov r8, r14
    r8 = v6833;

    // 0x18229e001: sub r8, rsi
    r8 = v7079;

    // 0x18229e007: add r11, rdx
    r11 = t212;

    // 0x18229e00a: add r11, rsi
    r11 = v7097;

    // 0x18229e00d: mov rcx, r9
    rcx = v7063;

    // 0x18229e015: sub r8, rcx
    r8 = v7089;

    // 0x18229e018: sub r8, r10
    r8 = v7119;

    // 0x18229e01b: add r11, r10
    r11 = v7105;

    // 0x18229e01e: mov rdx, r9
    rdx = v7063;

    // 0x18229e021: sub rdx, rcx
    rdx = v7143;

    // 0x18229e024: add r11, rcx
    r11 = v7135;

    // 0x18229e027: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5966;

    // 0x18229e02f: sub rdx, r8
    rdx = v7145;

    // 0x18229e032: add r11, r8
    r11 = v7153;

    // 0x18229e035: mov rdi, qword ptr [rbp - 8]
    rdi = v6147;

    // 0x18229e03d: add r11, rdx
    r11 = v7175;

    // 0x18229e040: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2940;

    // 0x18229e047: or rcx, rsi
    rcx = v7197;

    // 0x18229e04a: or rcx, qword ptr [rbp - 0x78]
    rcx = t213;

    // 0x18229e04e: or rcx, qword ptr [rbp - 0x80]
    rcx = t214;

    // 0x18229e052: or rcx, qword ptr [rbp - 0x70]
    rcx = t215;

    // 0x18229e056: or rcx, rdi
    rcx = v7220;

    // 0x18229e059: mov rdx, rcx
    rdx = v7227;

    // 0x18229e066: imul rcx, rdx
    rcx = t216;

    // 0x18229e074: add rdx, rcx
    rdx = t217;

    // 0x18229e077: imul rdx, qword ptr [rbp - 0x60]
    rdx = t218;

    // 0x18229e083: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3179;

    // 0x18229e08a: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6681;

    // 0x18229e08e: lea r15, [rdx + rcx]
    r15 = t219;

    // 0x18229e092: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4788;

    // 0x18229e096: imul rdx, r15
    rdx = t220;

    // 0x18229e09e: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3864;

    // 0x18229e0a9: sub rcx, rdx
    rcx = t221;

    // 0x18229e0b6: add rbx, rcx
    rbx = t222;

    // 0x18229e0b9: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3192;

    // 0x18229e0c0: mov ecx, esi
    rcx = t223;

    // 0x18229e0c6: or ecx, r13d
    rcx = t224;

    // 0x18229e0c9: lea edi, [rsi + r13*2]
    rdi = t225;

    // 0x18229e0cd: sub edi, ecx
    rdi = t226;

    // 0x18229e0cf: lea edx, [rsi + r13]
    rdx = t227;

    // 0x18229e0d3: mov r10d, edx
    r10 = t227;

    // 0x18229e0d6: sub edx, ecx
    rdx = t228;

    // 0x18229e0d8: mov r14d, edx
    r14 = t228;

    // 0x18229e0db: and edx, dword ptr [rbp - 0xcc]
    rdx = t229;

    // 0x18229e0e1: inc edi
    rdi = t230;

    // 0x18229e0e3: mov r9d, edi
    r9 = t230;

    // 0x18229e0e6: sub edi, edx
    rdi = t231;

    // 0x18229e0e8: imul rbx, qword ptr [rbp - 0xb8]
    rbx = v7310;

    // 0x18229e0f7: mov rax, qword ptr [rbp - 0x20]
    rax = v7275;

    // 0x18229e0fb: add rax, rbx
    rax = t232;

    // 0x18229e102: sub r15, rax
    r15 = t233;

    // 0x18229e105: mov rax, r15
    rax = v7433;

    // 0x18229e119: and r10d, eax
    r10 = t234;

    // 0x18229e11c: and r14d, eax
    r14 = t235;

    // 0x18229e11f: and r9d, eax
    r9 = t236;

    // 0x18229e122: and edi, eax
    rdi = t237;

    // 0x18229e124: shr rsi, 0x1a
    rsi = t238;

    // 0x18229e128: lea ecx, [rsi + r12]
    rcx = t239;

    // 0x18229e12c: or r12d, esi
    r12 = t240;

    // 0x18229e13d: seta r8b
    r8 = t241;

    // 0x18229e141: add ecx, r8d
    rcx = t242;

    // 0x18229e144: mov edx, ecx
    rdx = t242;

    // 0x18229e146: and edx, eax
    rdx = t243;

    // 0x18229e14b: sub ecx, r12d
    rcx = t244;

    // 0x18229e154: seta r13b
    r13 = t245;

    // 0x18229e158: mov rax, qword ptr [rbp - 0x68]
    rax = v6984;

    // 0x18229e15c: and eax, 0x3f
    rax = t246;

    // 0x18229e164: seta bl
    rbx = t247;

    // 0x18229e167: lea edx, [r13 + rax]
    rdx = t248;

    // 0x18229e170: mov r14, rax
    r14 = v7593;

    // 0x18229e173: lea eax, [rdx + rcx]
    rax = t249;

    // 0x18229e176: sub ecx, ebx
    rcx = t250;

    // 0x18229e178: mov r10d, ecx
    r10 = t250;

    // 0x18229e17b: and ecx, r14d
    rcx = t251;

    // 0x18229e17e: sub eax, ebx
    rax = t252;

    // 0x18229e180: mov r12d, eax
    r12 = t252;

    // 0x18229e188: and r12d, edx
    r12 = t253;

    // 0x18229e18b: and r10d, edx
    r10 = t254;

    // 0x18229e199: seta dl
    rdx = t255;

    // 0x18229e19f: add ecx, edx
    rcx = t256;

    // 0x18229e1a1: sub eax, ecx
    rax = t257;

    // 0x18229e1a3: and r14d, eax
    r14 = t258;

    // 0x18229e1aa: shl rax, 0x1a
    rax = t259;

    // 0x18229e1ae: or rdi, rax
    rdi = t260;

    // 0x18229e1b1: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3192;

    // 0x18229e1b8: shr r9, 0x34
    r9 = t261;

    // 0x18229e1bc: mov rax, qword ptr [rbp - 0x48]
    rax = v6360;

    // 0x18229e1c0: shr rax, 0x34
    rax = t262;

    // 0x18229e1c8: mov edx, r9d
    rdx = t263;

    // 0x18229e1cb: or edx, eax
    rdx = t264;

    // 0x18229e1d2: mov r14d, dword ptr [rbp - 0x14]
    r14 = t243;

    // 0x18229e1dd: seta al
    rax = t265;

    // 0x18229e1e0: add esi, r8d
    rsi = t266;

    // 0x18229e1eb: sete dl
    rdx = t267;

    // 0x18229e1ee: and edx, r8d
    rdx = t268;

    // 0x18229e1f1: or edx, eax
    rdx = t269;

    // 0x18229e1f9: sete sil
    rsi = t270;

    // 0x18229e1fd: and esi, r13d
    rsi = t271;

    // 0x18229e205: seta al
    rax = t272;

    // 0x18229e208: or eax, esi
    rax = t273;

    // 0x18229e20f: seta sil
    rsi = t274;

    // 0x18229e213: mov r8, qword ptr [rbp - 0x90]
    r8 = v7503;

    // 0x18229e21a: add r8d, ebx
    r8 = t275;

    // 0x18229e21d: neg r8d
    r8 = t276;

    // 0x18229e220: mov r10, r8
    r10 = v7943;

    // 0x18229e22d: sete r8b
    r8 = t277;

    // 0x18229e231: and r8d, ebx
    r8 = t278;

    // 0x18229e234: or r8d, esi
    r8 = t279;

    // 0x18229e23d: mov r12, qword ptr [rbp - 0x108]
    r12 = v2673;

    // 0x18229e244: mov r10, qword ptr [rbp - 0xf8]
    r10 = v6255;

    // 0x18229e24f: mov r10, qword ptr [rbp - 0x38]
    r10 = v6863;

    // 0x18229e258: mov r10, qword ptr [rbp - 0x128]
    r10 = v6660;

    // 0x18229e264: mov r10, qword ptr [rbp - 0xc0]
    r10 = v6882;

    // 0x18229e275: mov r10, qword ptr [rbp - 0xa0]
    r10 = v7252;

    // 0x18229e284: mov r10, r12
    r10 = v8000;

    // 0x18229e287: seta sil
    rsi = t280;

    // 0x18229e28f: sete bl
    rbx = t281;

    // 0x18229e292: and ebx, dword ptr [rbp - 0x80]
    rbx = t282;

    // 0x18229e295: or ebx, esi
    rbx = t283;

    // 0x18229e297: add r8d, dword ptr [rbp - 0x78]
    r8 = t284;

    // 0x18229e29b: add r8d, ebx
    r8 = t285;

    // 0x18229e29e: add r9d, dword ptr [rbp - 0x48]
    r9 = t286;

    // 0x18229e2a2: add r9d, edx
    r9 = t287;

    // 0x18229e2a5: add r9d, eax
    r9 = t288;

    // 0x18229e2a8: sub r9d, r8d
    r9 = t289;

    // 0x18229e2b5: and rax, rdi
    rax = t290;

    // 0x18229e2b8: shl r9, 0x34
    r9 = t291;

    // 0x18229e2bc: add rax, r9
    rax = t292;

    // 0x18229e2c9: imul rcx, qword ptr [rbp - 0x118]
    rcx = t293;

    // 0x18229e2d1: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6681;

    // 0x18229e2d5: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7275;

    // 0x18229e2d9: sub rdx, rsi
    rdx = t294;

    // 0x18229e2dc: mov r8, qword ptr [rbp - 0xb0]
    r8 = v7397;

    // 0x18229e2e3: sub rdx, r8
    rdx = t295;

    // 0x18229e2e6: mov rdi, qword ptr [rbp - 0x98]
    rdi = v7443;

    // 0x18229e2ed: sub rdx, rdi
    rdx = v8212;

    // 0x18229e2f0: add rax, rdx
    rax = t296;

    // 0x18229e2f3: add rcx, rdx
    rcx = t297;

    // 0x18229e2f6: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6289;

    // 0x18229e301: sub rdx, rsi
    rdx = t298;

    // 0x18229e304: sub rdx, r8
    rdx = t299;

    // 0x18229e307: mov r13, qword ptr [rbp - 0xd8]
    r13 = v5372;

    // 0x18229e312: sub rcx, rax
    rcx = v8238;

    // 0x18229e315: mov r12, qword ptr [rbp - 0x10]
    r12 = v5669;

    // 0x18229e31d: sub rdx, rdi
    rdx = v8264;

    // 0x18229e320: sub rdx, rax
    rdx = v8292;

    // 0x18229e323: sub rdx, rcx
    rdx = v8300;

    // 0x18229e326: mov rsi, rdx
    rsi = v8308;

    // 0x18229e333: add rdx, rsi
    rdx = t300;

    // 0x18229e336: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v6320;

    // 0x18229e33d: add rsi, qword ptr [rbp - 0x60]
    rsi = t301;

    // 0x18229e341: sub r15, rdi
    r15 = v7433;

    // 0x18229e344: add rsi, rdi
    rsi = v8330;

    // 0x18229e347: sub r15, rax
    r15 = v8338;

    // 0x18229e34a: add rsi, rax
    rsi = v8346;

    // 0x18229e34d: sub r15, rcx
    r15 = v8354;

    // 0x18229e350: add rsi, rcx
    rsi = v8362;

    // 0x18229e353: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5966;

    // 0x18229e35b: sub r15, rdx
    r15 = v8370;

    // 0x18229e35e: add rsi, rdx
    rsi = v8378;

    // 0x18229e361: mov r11, qword ptr [rbp - 8]
    r11 = v6147;

    // 0x18229e369: add rsi, r15
    rsi = v8400;

    // 0x18229e373: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3166;

    // 0x18229e37a: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3192;

    // 0x18229e381: sub r14, rdi
    r14 = t302;

    // 0x18229e38e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4788;

    // 0x18229e392: imul rax, rdx
    rax = t303;

    // 0x18229e3a0: imul rcx, rdx
    rcx = t304;

    // 0x18229e3a4: imul rdx, r14
    rdx = t305;

    // 0x18229e3a8: mov rsi, qword ptr [rbp - 0x148]
    rsi = v4288;

    // 0x18229e3af: sub rsi, rdi
    rsi = t306;

    // 0x18229e3b2: lea r8, [rdx + rdi]
    r8 = t307;

    // 0x18229e3b6: sub rsi, rdx
    rsi = t308;

    // 0x18229e3b9: sub r14, rdx
    r14 = t309;

    // 0x18229e3bc: mov rdx, rsi
    rdx = v8475;

    // 0x18229e3bf: mov r9, qword ptr [rbp - 0xb8]
    r9 = v5077;

    // 0x18229e3c6: imul rdx, r9
    rdx = v8491;

    // 0x18229e3ca: add r8, rdx
    r8 = t310;

    // 0x18229e3cd: sub r14, rdx
    r14 = t311;

    // 0x18229e3d0: sub rsi, rdx
    rsi = t312;

    // 0x18229e3d3: mov r10, rsi
    r10 = v8515;

    // 0x18229e3d6: mov rdx, qword ptr [rbp - 0x138]
    rdx = v5189;

    // 0x18229e3dd: sub rdx, qword ptr [rbp - 0x100]
    rdx = t313;

    // 0x18229e3ee: add rdi, rdx
    rdi = t314;

    // 0x18229e3fb: add rdx, rcx
    rdx = t315;

    // 0x18229e3fe: imul rdx, r9
    rdx = v8547;

    // 0x18229e406: mov r9, qword ptr [rbp - 0x58]
    r9 = v5120;

    // 0x18229e40e: sub rcx, rdx
    rcx = t316;

    // 0x18229e41b: add r15, rcx
    r15 = t317;

    // 0x18229e422: or r9, r13
    r9 = v8272;

    // 0x18229e425: or r9, r12
    r9 = v8286;

    // 0x18229e428: mov rdx, r14
    rdx = v8507;

    // 0x18229e42f: add r8, r9
    r8 = v8499;

    // 0x18229e432: sub r10, r9
    r10 = v8523;

    // 0x18229e435: sub rdx, r9
    rdx = v8612;

    // 0x18229e438: mov r9, rdx
    r9 = v8634;

    // 0x18229e43b: mov rdx, rbx
    rdx = v8386;

    // 0x18229e442: add r8, r10
    r8 = v8618;

    // 0x18229e445: sub r9, r10
    r9 = v8642;

    // 0x18229e44c: add r9, r8
    r9 = v8650;

    // 0x18229e44f: mov rsi, qword ptr [rbp - 0x108]
    rsi = v2673;

    // 0x18229e45d: mov r11, qword ptr [rbp - 0x110]
    r11 = v3205;

    // 0x18229e464: mov r8, qword ptr [rbp - 0x160]
    r8 = v3696;

    // 0x18229e46b: sub r8, r11
    r8 = v8693;

    // 0x18229e46e: imul r8, qword ptr [rbp - 0x88]
    r8 = v8695;

    // 0x18229e476: mov rbx, qword ptr [rbp - 0x150]
    rbx = v4150;

    // 0x18229e484: add rbx, r8
    rbx = v8703;

    // 0x18229e498: lea r9, [rbx + r11]
    r9 = v8721;

    // 0x18229e49f: mov r10, rbx
    r10 = v8745;

    // 0x18229e4a2: sub r10, r11
    r10 = v8753;

    // 0x18229e4af: mov r14, qword ptr [rbp - 0xf0]
    r14 = v2818;

    // 0x18229e4c0: sub r10, r8
    r10 = v8774;

    // 0x18229e4d0: add r9, r8
    r9 = v8743;

    // 0x18229e4d3: sub rbx, r8
    rbx = v8745;

    // 0x18229e4da: add r9, r11
    r9 = v8804;

    // 0x18229e4dd: sub rbx, r11
    rbx = v8812;

    // 0x18229e4e0: mov rdx, qword ptr [rbp - 8]
    rdx = v6147;

    // 0x18229e4e8: add rbx, r9
    rbx = v8824;

    // 0x18229e4ff: mov r14, qword ptr [rbp - 0x100]
    r14 = v4671;

    // 0x18229e506: lea r9, [r14 + rdi]
    r9 = v8874;

    // 0x18229e50a: mov rbx, qword ptr [rbp - 0x120]
    rbx = v3088;

    // 0x18229e511: add r14, rbx
    r14 = t318;

    // 0x18229e514: lea r10, [r9 + rbx]
    r10 = t319;

    // 0x18229e518: mov r11, qword ptr [rbp - 0x158]
    r11 = v3840;

    // 0x18229e522: add rax, r11
    rax = t320;

    // 0x18229e525: sub r11, r10
    r11 = t321;

    // 0x18229e535: add r10, r11
    r10 = t322;

    // 0x18229e538: mov r8, qword ptr [rbp - 0x130]
    r8 = v5700;

    // 0x18229e53f: sub r8, r9
    r8 = t323;

    // 0x18229e546: sub r8, r10
    r8 = v8936;

    // 0x18229e549: mov r9, r8
    r9 = v8948;

    // 0x18229e556: add r8, r9
    r8 = t324;

    // 0x18229e559: mov r9, r14
    r9 = v8880;

    // 0x18229e55c: add r9, rdi
    r9 = v8968;

    // 0x18229e55f: add r9, r10
    r9 = v8970;

    // 0x18229e56c: add rdi, r9
    rdi = t325;

    // 0x18229e56f: mov r9, qword ptr [rbp - 0x10]
    r9 = v5669;

    // 0x18229e577: add rdi, r8
    rdi = v8988;

    // 0x18229e595: sub rcx, r15
    rcx = v8576;

    // 0x18229e5a2: add rdi, rcx
    rdi = t326;

    // 0x18229e5a9: sub rcx, rdi
    rcx = v9042;

    // 0x18229e5b6: add r8, rcx
    r8 = t327;

    // 0x18229e5bd: sub rcx, r8
    rcx = v9064;

    // 0x18229e5ca: add r9, rcx
    r9 = t328;

    // 0x18229e5d2: sub rcx, r9
    rcx = v9086;

    // 0x18229e5df: add r10, rcx
    r10 = t329;

    // 0x18229e5e6: add rax, qword ptr [rbp - 0x38]
    rax = t330;

    // 0x18229e5ea: add rax, r15
    rax = v9130;

    // 0x18229e5ed: add rax, rdi
    rax = v9138;

    // 0x18229e5f0: add rax, r8
    rax = v9146;

    // 0x18229e5f3: add rax, r9
    rax = v9154;

    // 0x18229e5f6: add rax, r10
    rax = v9162;

    // 0x18229e603: add rcx, rax
    rcx = t331;

    // 0x18229e606: add rcx, qword ptr [rbp - 0xf8]
    rcx = t332;

    // 0x18229e60d: mov r12, rsi
    r12 = v8678;

    // 0x18229e617: pop rbp
    rbp = v2057;

    // 0x18221b76e: mov rsp, r12
    rsp = v9196;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v8015;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v8028;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v8041;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v7189;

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
    rcx = v8414;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v8670;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v8846;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v9278;

    // 0x18005c632: mov rsi, rdx
    rsi = v9232;

    // 0x18005c635: imul rsi, r11
    rsi = t333;

    // 0x18005c639: mov rax, rsi
    rax = v9344;

    // 0x18005c63c: shr rax, 0x20
    rax = t334;

    // 0x18005c640: mov rcx, rsi
    rcx = v9344;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t335;

    // 0x18005c647: shr rax, cl
    rax = t336;

    // 0x18005c64a: xor rax, rsi
    rax = t337;

    // 0x18005c64d: imul rax, r11
    rax = t338;

    // 0x18005c651: xor rax, rdx
    rax = t339;

    // 0x18005c65e: imul rdx, rax
    rdx = t340;

    // 0x18005c66c: xor rcx, rdx
    rcx = t341;

    // 0x18005c67e: imul rax, rdx
    rax = t342;

    // 0x18005c68c: xor rsi, rax
    rsi = t343;

    // 0x18005c68f: mov r11, rcx
    r11 = v9399;

    // 0x18005c697: mov rax, r11
    rax = v9429;

    // 0x18005c69a: mul r10
    rax = t344;
    rdx = t345;

    // 0x18005c69d: div r8
    rax = t346;
    rdx = t347;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t348;
    *(uint8_t*)0x7fff001fee4e = t349;
    *(uint8_t*)0x7fff001fee4d = t350;
    *(uint8_t*)0x7fff001fee4c = t351;
    *(uint8_t*)0x7fff001fee4b = t352;
    *(uint8_t*)0x7fff001fee4a = t353;
    *(uint8_t*)0x7fff001fee49 = t354;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fee6f = t355;
    *(uint8_t*)0x7fff001fee6e = t356;
    *(uint8_t*)0x7fff001fee6d = t357;
    *(uint8_t*)0x7fff001fee6c = t358;
    *(uint8_t*)0x7fff001fee6b = t359;
    *(uint8_t*)0x7fff001fee6a = t360;
    *(uint8_t*)0x7fff001fee69 = t361;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t362;
    *(uint8_t*)0x7fff001fee76 = t363;
    *(uint8_t*)0x7fff001fee75 = t364;
    *(uint8_t*)0x7fff001fee74 = t365;
    *(uint8_t*)0x7fff001fee73 = t366;
    *(uint8_t*)0x7fff001fee72 = t367;
    *(uint8_t*)0x7fff001fee71 = t368;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t369;
    *(uint8_t*)0x7fff001fee7e = t370;
    *(uint8_t*)0x7fff001fee7d = t371;
    *(uint8_t*)0x7fff001fee7c = t372;
    *(uint8_t*)0x7fff001fee7b = t373;
    *(uint8_t*)0x7fff001fee7a = t374;
    *(uint8_t*)0x7fff001fee79 = t375;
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
    *(uint8_t*)0x7fff001fee97 = t376;
    *(uint8_t*)0x7fff001fee96 = t377;
    *(uint8_t*)0x7fff001fee95 = t378;
    *(uint8_t*)0x7fff001fee94 = t379;
    *(uint8_t*)0x7fff001fee93 = t380;
    *(uint8_t*)0x7fff001fee92 = t381;
    *(uint8_t*)0x7fff001fee91 = t382;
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
    *(uint8_t*)0x7fff001feeaf = t383;
    *(uint8_t*)0x7fff001feeae = t384;
    *(uint8_t*)0x7fff001feead = t385;
    *(uint8_t*)0x7fff001feeac = t386;
    *(uint8_t*)0x7fff001feeab = t387;
    *(uint8_t*)0x7fff001feeaa = t388;
    *(uint8_t*)0x7fff001feea9 = t389;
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
    *(uint8_t*)0x7fff001fef1f = t390;
    *(uint8_t*)0x7fff001fef1e = t391;
    *(uint8_t*)0x7fff001fef1d = t392;
    *(uint8_t*)0x7fff001fef1c = t393;
    *(uint8_t*)0x7fff001fef1b = t394;
    *(uint8_t*)0x7fff001fef1a = t395;
    *(uint8_t*)0x7fff001fef19 = t396;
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
    *(uint8_t*)0x7fff001fef5f = t397;
    *(uint8_t*)0x7fff001fef5e = t398;
    *(uint8_t*)0x7fff001fef5d = t399;
    *(uint8_t*)0x7fff001fef5c = t400;
    *(uint8_t*)0x7fff001fef5b = t401;
    *(uint8_t*)0x7fff001fef5a = t402;
    *(uint8_t*)0x7fff001fef59 = t403;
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
    *(uint8_t*)0x7fff001fef77 = t404;
    *(uint8_t*)0x7fff001fef76 = t405;
    *(uint8_t*)0x7fff001fef75 = t406;
    *(uint8_t*)0x7fff001fef74 = t407;
    *(uint8_t*)0x7fff001fef73 = t408;
    *(uint8_t*)0x7fff001fef72 = t409;
    *(uint8_t*)0x7fff001fef71 = t410;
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
    *(uint8_t*)0x7fff001fefa7 = t411;
    *(uint8_t*)0x7fff001fefa6 = t412;
    *(uint8_t*)0x7fff001fefa5 = t413;
    *(uint8_t*)0x7fff001fefa4 = t414;
    *(uint8_t*)0x7fff001fefa3 = t415;
    *(uint8_t*)0x7fff001fefa2 = t416;
    *(uint8_t*)0x7fff001fefa1 = t417;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t418;
    *(uint8_t*)0x7fff001fefae = t419;
    *(uint8_t*)0x7fff001fefad = t420;
    *(uint8_t*)0x7fff001fefac = t421;
    *(uint8_t*)0x7fff001fefab = t422;
    *(uint8_t*)0x7fff001fefaa = t423;
    *(uint8_t*)0x7fff001fefa9 = t424;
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
    *(uint8_t*)0x7fff001fee27 = t348;
    *(uint8_t*)0x7fff001fee26 = t349;
    *(uint8_t*)0x7fff001fee25 = t350;
    *(uint8_t*)0x7fff001fee24 = t351;
    *(uint8_t*)0x7fff001fee23 = t352;
    *(uint8_t*)0x7fff001fee22 = t353;
    *(uint8_t*)0x7fff001fee21 = t354;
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

    // 0x18221b32f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1822c83ab: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1822c83bc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18229d256: push rbp
    *(uint8_t*)0x7fff001fee37 = t404;
    *(uint8_t*)0x7fff001fee36 = t405;
    *(uint8_t*)0x7fff001fee35 = t406;
    *(uint8_t*)0x7fff001fee34 = t407;
    *(uint8_t*)0x7fff001fee33 = t408;
    *(uint8_t*)0x7fff001fee32 = t409;
    *(uint8_t*)0x7fff001fee31 = t410;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18229d266: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t425;
    *(uint8_t*)0x7fff001fed76 = t426;
    *(uint8_t*)0x7fff001fed75 = t427;
    *(uint8_t*)0x7fff001fed74 = t428;
    *(uint8_t*)0x7fff001fed73 = t429;
    *(uint8_t*)0x7fff001fed72 = t430;
    *(uint8_t*)0x7fff001fed71 = t431;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x18229d275: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x18229d298: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xa1bd525328bdfb72;

    // 0x18229d2a9: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x45ce89e8d74901d;

    // 0x18229d2bc: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x45ce89e8d74901e;

    // 0x18229d2c5: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v2878;

    // 0x18229d2d6: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xe9817cd114b35ab8;

    // 0x18229d2dd: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2910;

    // 0x18229d2ed: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xe9817cd114b35ab7;

    // 0x18229d2f3: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v2940;

    // 0x18229d305: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2969;

    // 0x18229d310: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2986;

    // 0x18229d321: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x8b;
    *(uint8_t*)0x7fff001fed8e = 0xc9;
    *(uint8_t*)0x7fff001fed8d = 0xf3;
    *(uint8_t*)0x7fff001fed8c = 0x11;
    *(uint64_t*)0x7fff001fed88 = v3007;

    // 0x18229d32e: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3027;

    // 0x18229d33f: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3048;

    // 0x18229d34e: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t432;
    *(uint8_t*)0x7fff001fed96 = t433;
    *(uint8_t*)0x7fff001fed95 = t434;
    *(uint8_t*)0x7fff001fed94 = t435;
    *(uint8_t*)0x7fff001fed93 = t436;
    *(uint8_t*)0x7fff001fed92 = t437;
    *(uint8_t*)0x7fff001fed91 = t438;
    *(uint64_t*)0x7fff001fed90 = v3069;

    // 0x18229d359: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0xe3;
    *(uint8_t*)0x7fff001fed16 = 0x7;
    *(uint8_t*)0x7fff001fed15 = 0x32;
    *(uint8_t*)0x7fff001fed14 = 0x7b;
    *(uint8_t*)0x7fff001fed13 = 0x41;
    *(uint8_t*)0x7fff001fed12 = 0xa4;
    *(uint8_t*)0x7fff001fed11 = 0xcb;
    *(uint64_t*)0x7fff001fed10 = v3088;

    // 0x18229d365: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t439;
    *(uint8_t*)0x7fff001fedfe = t440;
    *(uint8_t*)0x7fff001fedfd = t441;
    *(uint8_t*)0x7fff001fedfc = t442;
    *(uint8_t*)0x7fff001fedfb = t443;
    *(uint8_t*)0x7fff001fedfa = t444;
    *(uint8_t*)0x7fff001fedf9 = t445;
    *(uint64_t*)0x7fff001fedf8 = v3101;

    // 0x18229d36e: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3114;

    // 0x18229d377: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t446;
    *(uint8_t*)0x7fff001fedae = t447;
    *(uint8_t*)0x7fff001fedad = t448;
    *(uint8_t*)0x7fff001fedac = t449;
    *(uint8_t*)0x7fff001fedab = t450;
    *(uint8_t*)0x7fff001fedaa = t451;
    *(uint8_t*)0x7fff001feda9 = t452;
    *(uint64_t*)0x7fff001feda8 = v3127;

    // 0x18229d383: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t453;
    *(uint8_t*)0x7fff001fee06 = t454;
    *(uint8_t*)0x7fff001fee05 = t455;
    *(uint8_t*)0x7fff001fee04 = t456;
    *(uint8_t*)0x7fff001fee03 = t457;
    *(uint8_t*)0x7fff001fee02 = t458;
    *(uint8_t*)0x7fff001fee01 = t459;
    *(uint64_t*)0x7fff001fee00 = v3140;

    // 0x18229d38f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t460;
    *(uint8_t*)0x7fff001fee0e = t461;
    *(uint8_t*)0x7fff001fee0d = t462;
    *(uint8_t*)0x7fff001fee0c = t463;
    *(uint8_t*)0x7fff001fee0b = t464;
    *(uint8_t*)0x7fff001fee0a = t465;
    *(uint8_t*)0x7fff001fee09 = t466;
    *(uint64_t*)0x7fff001fee08 = v3153;

    // 0x18229d39b: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t467;
    *(uint8_t*)0x7fff001fed4e = t468;
    *(uint8_t*)0x7fff001fed4d = t469;
    *(uint8_t*)0x7fff001fed4c = t470;
    *(uint8_t*)0x7fff001fed4b = t471;
    *(uint8_t*)0x7fff001fed4a = t472;
    *(uint8_t*)0x7fff001fed49 = t473;
    *(uint64_t*)0x7fff001fed48 = v3166;

    // 0x18229d3aa: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t474;
    *(uint8_t*)0x7fff001fed1e = t475;
    *(uint8_t*)0x7fff001fed1d = t476;
    *(uint8_t*)0x7fff001fed1c = t477;
    *(uint8_t*)0x7fff001fed1b = t478;
    *(uint8_t*)0x7fff001fed1a = t479;
    *(uint8_t*)0x7fff001fed19 = t480;
    *(uint64_t*)0x7fff001fed18 = v3179;

    // 0x18229d3b9: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t481;
    *(uint8_t*)0x7fff001fed6e = t482;
    *(uint8_t*)0x7fff001fed6d = t483;
    *(uint8_t*)0x7fff001fed6c = t484;
    *(uint8_t*)0x7fff001fed6b = t485;
    *(uint8_t*)0x7fff001fed6a = t486;
    *(uint8_t*)0x7fff001fed69 = t487;
    *(uint64_t*)0x7fff001fed68 = v3192;

    // 0x18229d3c8: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3205;

    // 0x18229d3e1: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x18229d404: cmp r14d, r12d
    *(bytes<0>*)<sym> = 0x18;

    // 0x18229d425: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18229d44a: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18229d482: cmp esi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18229d49a: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18229d512: mov qword ptr [r15 + rax], rdx
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x35;
    *(uint64_t*)0x18 = v3633;

    // 0x18229d54d: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x16;
    *(uint8_t*)0x7fff001fecd6 = 0x57;
    *(uint8_t*)0x7fff001fecd5 = 0x80;
    *(uint8_t*)0x7fff001fecd4 = 0xf7;
    *(uint8_t*)0x7fff001fecd3 = 0xa8;
    *(uint8_t*)0x7fff001fecd2 = 0x65;
    *(uint8_t*)0x7fff001fecd1 = 0x59;
    *(uint64_t*)0x7fff001fecd0 = v3696;

    // 0x18229d56d: mov qword ptr [rax + r8], rdx
    *(uint8_t*)0x7 = 0x16;
    *(uint8_t*)0x6 = 0x57;
    *(uint8_t*)0x5 = 0x80;
    *(uint8_t*)0x4 = 0xf7;
    *(uint8_t*)0x3 = 0xa8;
    *(uint8_t*)0x2 = 0x65;
    *(uint8_t*)0x1 = 0x59;
    *(uint64_t*)0x0 = v3737;

    // 0x18229d5d5: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3864;

    // 0x18229d5e9: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x62;
    *(uint8_t*)0x7fff001fecf6 = 0x8e;
    *(uint8_t*)0x7fff001fecf5 = 0x4a;
    *(uint8_t*)0x7fff001fecf4 = 0xe1;
    *(uint8_t*)0x7fff001fecf3 = 0xaf;
    *(uint8_t*)0x7fff001fecf2 = 0xbd;
    *(uint8_t*)0x7fff001fecf1 = 0xc0;
    *(uint64_t*)0x7fff001fecf0 = v3884;

    // 0x18229d621: mov qword ptr [rcx + r14], rax
    *(uint8_t*)0x1821d3547 = 0x0;
    *(uint8_t*)0x1821d3546 = 0x0;
    *(uint8_t*)0x1821d3545 = 0x0;
    *(uint8_t*)0x1821d3544 = 0x0;
    *(uint8_t*)0x1821d3543 = 0x78;
    *(uint8_t*)0x1821d3542 = 0x35;
    *(uint8_t*)0x1821d3541 = 0x9b;
    *(uint64_t*)0x1821d3540 = v3936;

    // 0x18229d660: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x7f;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xbd;
    *(uint64_t*)0x7fff001fecd8 = v3840;

    // 0x18229d6e2: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4150;

    // 0x18229d71d: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v3924;

    // 0x18229d72e: mov qword ptr [rcx + r14], rax
    *(uint8_t*)0x1821d354f = 0x0;
    *(uint8_t*)0x1821d354e = 0x0;
    *(uint8_t*)0x1821d354d = 0x0;
    *(uint8_t*)0x1821d354c = 0x0;
    *(uint8_t*)0x1821d354b = 0x5d;
    *(uint8_t*)0x1821d354a = 0x7c;
    *(uint8_t*)0x1821d3549 = 0x86;
    *(uint64_t*)0x1821d3548 = v4251;

    // 0x18229d744: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x16;
    *(uint8_t*)0x7fff001fecee = 0x57;
    *(uint8_t*)0x7fff001feced = 0x80;
    *(uint8_t*)0x7fff001fecec = 0xf7;
    *(uint8_t*)0x7fff001feceb = 0xa8;
    *(uint8_t*)0x7fff001fecea = 0x65;
    *(uint8_t*)0x7fff001fece9 = 0x59;
    *(uint64_t*)0x7fff001fece8 = v4288;

    // 0x18229d755: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x63;
    *(uint8_t*)0x7fff001fed46 = 0x20;
    *(uint8_t*)0x7fff001fed45 = 0xf3;
    *(uint8_t*)0x7fff001fed44 = 0xfa;
    *(uint8_t*)0x7fff001fed43 = 0x4c;
    *(uint8_t*)0x7fff001fed42 = 0x4c;
    *(uint8_t*)0x7fff001fed41 = 0x3a;
    *(uint64_t*)0x7fff001fed40 = v2818;

    // 0x18229d7a6: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t488;
    *(uint8_t*)0x7fff001fee2e = t489;
    *(uint8_t*)0x7fff001fee2d = t490;
    *(uint8_t*)0x7fff001fee2c = t491;
    *(uint8_t*)0x7fff001fee2b = t492;
    *(uint8_t*)0x7fff001fee2a = t493;
    *(uint8_t*)0x7fff001fee29 = t494;
    *(uint64_t*)0x7fff001fee28 = v4408;

    // 0x18229d88d: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t495;
    *(uint8_t*)0x7fff001fed36 = t496;
    *(uint8_t*)0x7fff001fed35 = t497;
    *(uint8_t*)0x7fff001fed34 = t498;
    *(uint8_t*)0x7fff001fed33 = t499;
    *(uint8_t*)0x7fff001fed32 = t500;
    *(uint8_t*)0x7fff001fed31 = t501;
    *(uint64_t*)0x7fff001fed30 = v4671;

    // 0x18229d8e2: cmp rdi, rcx
    *(bytes<0>*)<sym> = t502;

    // 0x18229d8ef: and r9d, eax
    *(bytes<0>*)<sym> = t503;

    // 0x18229d8f2: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t504;
    *(uint8_t*)0x7fff001fee06 = t505;
    *(uint8_t*)0x7fff001fee05 = t506;
    *(uint8_t*)0x7fff001fee04 = t507;
    *(uint8_t*)0x7fff001fee03 = t508;
    *(uint8_t*)0x7fff001fee02 = t509;
    *(uint8_t*)0x7fff001fee01 = t510;
    *(uint64_t*)0x7fff001fee00 = v4788;

    // 0x18229d9f0: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5077;

    // 0x18229da18: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5120;

    // 0x18229da48: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x8d;
    *(uint8_t*)0x7fff001fecfe = 0x50;
    *(uint8_t*)0x7fff001fecfd = 0xd1;
    *(uint8_t*)0x7fff001fecfc = 0x30;
    *(uint8_t*)0x7fff001fecfb = 0x7;
    *(uint8_t*)0x7fff001fecfa = 0x40;
    *(uint8_t*)0x7fff001fecf9 = 0x4;
    *(uint64_t*)0x7fff001fecf8 = v5189;

    // 0x18229dae2: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5372;

    // 0x18229db02: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5412;

    // 0x18229db47: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5499;

    // 0x18229db92: cmp rdi, rcx
    *(bytes<0>*)<sym> = t511;

    // 0x18229db99: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5610;

    // 0x18229dbd2: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5669;

    // 0x18229dbe0: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t512;
    *(uint8_t*)0x7fff001fed06 = t513;
    *(uint8_t*)0x7fff001fed05 = t514;
    *(uint8_t*)0x7fff001fed04 = t515;
    *(uint8_t*)0x7fff001fed03 = t516;
    *(uint8_t*)0x7fff001fed02 = t517;
    *(uint8_t*)0x7fff001fed01 = t518;
    *(uint64_t*)0x7fff001fed00 = v5700;

    // 0x18229dcc5: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5966;

    // 0x18229dd12: cmp r9, rcx
    *(bytes<0>*)<sym> = t519;

    // 0x18229dd31: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v6084;

    // 0x18229dd64: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6147;

    // 0x18229dda9: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t520;
    *(uint8_t*)0x7fff001fed3e = t521;
    *(uint8_t*)0x7fff001fed3d = t522;
    *(uint8_t*)0x7fff001fed3c = t523;
    *(uint8_t*)0x7fff001fed3b = t524;
    *(uint8_t*)0x7fff001fed3a = t525;
    *(uint8_t*)0x7fff001fed39 = t526;
    *(uint64_t*)0x7fff001fed38 = v6255;

    // 0x18229ddca: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0xb7;
    *(uint8_t*)0x7fff001fede6 = 0xf9;
    *(uint8_t*)0x7fff001fede5 = 0xc8;
    *(uint8_t*)0x7fff001fede4 = 0x36;
    *(uint8_t*)0x7fff001fede3 = 0xfc;
    *(uint8_t*)0x7fff001fede2 = 0xd8;
    *(uint8_t*)0x7fff001fede1 = 0x38;
    *(uint64_t*)0x7fff001fede0 = v6289;

    // 0x18229dde2: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xd6;
    *(uint8_t*)0x7fff001fed56 = 0x39;
    *(uint8_t*)0x7fff001fed55 = 0xc6;
    *(uint8_t*)0x7fff001fed54 = 0x43;
    *(uint8_t*)0x7fff001fed53 = 0xc3;
    *(uint8_t*)0x7fff001fed52 = 0x15;
    *(uint8_t*)0x7fff001fed51 = 0x9c;
    *(uint64_t*)0x7fff001fed50 = v6320;

    // 0x18229dee0: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t527;
    *(uint8_t*)0x7fff001fed0e = t528;
    *(uint8_t*)0x7fff001fed0d = t529;
    *(uint8_t*)0x7fff001fed0c = t530;
    *(uint8_t*)0x7fff001fed0b = t531;
    *(uint8_t*)0x7fff001fed0a = t532;
    *(uint8_t*)0x7fff001fed09 = t533;
    *(uint64_t*)0x7fff001fed08 = v6660;

    // 0x18229def5: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x29;
    *(uint8_t*)0x7fff001fedf6 = 0xc6;
    *(uint8_t*)0x7fff001fedf5 = 0x39;
    *(uint8_t*)0x7fff001fedf4 = 0xbc;
    *(uint8_t*)0x7fff001fedf3 = 0x3c;
    *(uint8_t*)0x7fff001fedf2 = 0xea;
    *(uint8_t*)0x7fff001fedf1 = 0x63;
    *(uint64_t*)0x7fff001fedf0 = v6681;

    // 0x18229df0c: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6716;

    // 0x18229df8f: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = t534;
    *(uint8_t*)0x7fff001fedfe = t535;
    *(uint8_t*)0x7fff001fedfd = t536;
    *(uint8_t*)0x7fff001fedfc = t537;
    *(uint8_t*)0x7fff001fedfb = t538;
    *(uint8_t*)0x7fff001fedfa = t539;
    *(uint8_t*)0x7fff001fedf9 = t540;
    *(uint64_t*)0x7fff001fedf8 = v6863;

    // 0x18229df96: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t541;
    *(uint8_t*)0x7fff001fed76 = t542;
    *(uint8_t*)0x7fff001fed75 = t543;
    *(uint8_t*)0x7fff001fed74 = t544;
    *(uint8_t*)0x7fff001fed73 = t545;
    *(uint8_t*)0x7fff001fed72 = t546;
    *(uint8_t*)0x7fff001fed71 = t547;
    *(uint64_t*)0x7fff001fed70 = v6882;

    // 0x18229dfa9: mov eax, r13d
    *(bytes<0>*)<sym> = t548;

    // 0x18229dfac: and eax, ecx
    *(bytes<0>*)<sym> = t549;

    // 0x18229dfae: mov dword ptr [rbp - 0x14], eax
    *(uint8_t*)0x7fff001fee1f = t550;
    *(uint8_t*)0x7fff001fee1e = t551;
    *(uint8_t*)0x7fff001fee1d = t552;
    *(uint8_t*)0x7fff001fee1c = t553;
    *(uint32_t*)0x7fff001fee1c = v6912;

    // 0x18229dfb1: lea ebx, [r13 + 1]
    *(bytes<0>*)<sym> = t554;

    // 0x18229dfb5: mov dword ptr [rbp - 0xcc], ebx
    *(uint8_t*)0x7fff001fed67 = t555;
    *(uint8_t*)0x7fff001fed66 = t556;
    *(uint8_t*)0x7fff001fed65 = t557;
    *(uint8_t*)0x7fff001fed64 = t558;
    *(uint32_t*)0x7fff001fed64 = v6927;

    // 0x18229dfbb: and ebx, ecx
    *(bytes<0>*)<sym> = t559;

    // 0x18229dfc4: mov r10d, r12d
    *(bytes<0>*)<sym> = t560;

    // 0x18229dfc7: and r10d, ecx
    *(bytes<0>*)<sym> = t561;

    // 0x18229dfca: mov dword ptr [rbp - 0xa8], r10d
    *(uint8_t*)0x7fff001fed8b = t562;
    *(uint8_t*)0x7fff001fed8a = t563;
    *(uint8_t*)0x7fff001fed89 = t564;
    *(uint32_t*)0x7fff001fed88 = v6957;

    // 0x18229dfd1: cmp ebx, eax
    *(bytes<0>*)<sym> = t565;

    // 0x18229dfd3: mov r10d, r12d
    *(bytes<0>*)<sym> = t560;

    // 0x18229dfd6: adc r10d, 0
    *(bytes<0>*)<sym> = t566;

    // 0x18229dfda: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t567;
    *(uint8_t*)0x7fff001fedce = t568;
    *(uint8_t*)0x7fff001fedcd = t569;
    *(uint8_t*)0x7fff001fedcc = t570;
    *(uint8_t*)0x7fff001fedcb = t571;
    *(uint8_t*)0x7fff001fedca = t572;
    *(uint8_t*)0x7fff001fedc9 = t573;
    *(uint64_t*)0x7fff001fedc8 = v6984;

    // 0x18229dfde: shl r10d, 0x1a
    *(bytes<0>*)<sym> = t574;

    // 0x18229dfe2: or r10d, ebx
    *(bytes<0>*)<sym> = t575;

    // 0x18229e07c: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t576;
    *(uint8_t*)0x7fff001fed96 = t577;
    *(uint8_t*)0x7fff001fed95 = t578;
    *(uint8_t*)0x7fff001fed94 = t579;
    *(uint8_t*)0x7fff001fed93 = t580;
    *(uint8_t*)0x7fff001fed92 = t581;
    *(uint8_t*)0x7fff001fed91 = t582;
    *(uint64_t*)0x7fff001fed90 = v7252;

    // 0x18229e09a: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t583;
    *(uint8_t*)0x7fff001fee16 = t584;
    *(uint8_t*)0x7fff001fee15 = t585;
    *(uint8_t*)0x7fff001fee14 = t586;
    *(uint8_t*)0x7fff001fee13 = t587;
    *(uint8_t*)0x7fff001fee12 = t588;
    *(uint8_t*)0x7fff001fee11 = t589;
    *(uint64_t*)0x7fff001fee10 = v7275;

    // 0x18229e0c0: mov ecx, esi
    *(bytes<0>*)<sym> = t590;

    // 0x18229e0c2: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t591;
    *(uint8_t*)0x7fff001fedee = t592;
    *(uint8_t*)0x7fff001feded = t593;
    *(uint8_t*)0x7fff001fedec = t594;
    *(uint8_t*)0x7fff001fedeb = t595;
    *(uint8_t*)0x7fff001fedea = t596;
    *(uint8_t*)0x7fff001fede9 = t597;
    *(uint64_t*)0x7fff001fede8 = v6360;

    // 0x18229e0c6: or ecx, r13d
    *(bytes<0>*)<sym> = t598;

    // 0x18229e0c9: lea edi, [rsi + r13*2]
    *(bytes<0>*)<sym> = t599;

    // 0x18229e0cd: sub edi, ecx
    *(bytes<0>*)<sym> = t600;

    // 0x18229e0cf: lea edx, [rsi + r13]
    *(bytes<0>*)<sym> = t601;

    // 0x18229e0d6: sub edx, ecx
    *(bytes<0>*)<sym> = t602;

    // 0x18229e0db: and edx, dword ptr [rbp - 0xcc]
    *(bytes<0>*)<sym> = t603;

    // 0x18229e0e1: inc edi
    *(bytes<0>*)<sym> = t604;

    // 0x18229e0e6: sub edi, edx
    *(bytes<0>*)<sym> = t605;

    // 0x18229e0f0: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t606;
    *(uint8_t*)0x7fff001fed86 = t607;
    *(uint8_t*)0x7fff001fed85 = t608;
    *(uint8_t*)0x7fff001fed84 = t609;
    *(uint8_t*)0x7fff001fed83 = t610;
    *(uint8_t*)0x7fff001fed82 = t611;
    *(uint8_t*)0x7fff001fed81 = t612;
    *(uint64_t*)0x7fff001fed80 = v7397;

    // 0x18229e0fe: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t613;
    *(uint8_t*)0x7fff001fedd6 = t614;
    *(uint8_t*)0x7fff001fedd5 = t615;
    *(uint8_t*)0x7fff001fedd4 = t616;
    *(uint8_t*)0x7fff001fedd3 = t617;
    *(uint8_t*)0x7fff001fedd2 = t618;
    *(uint8_t*)0x7fff001fedd1 = t619;
    *(uint64_t*)0x7fff001fedd0 = v7414;

    // 0x18229e10d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7443;

    // 0x18229e119: and r10d, eax
    *(bytes<0>*)<sym> = t620;

    // 0x18229e11c: and r14d, eax
    *(bytes<0>*)<sym> = t621;

    // 0x18229e11f: and r9d, eax
    *(bytes<0>*)<sym> = t622;

    // 0x18229e122: and edi, eax
    *(bytes<0>*)<sym> = t623;

    // 0x18229e128: lea ecx, [rsi + r12]
    *(bytes<0>*)<sym> = t624;

    // 0x18229e12c: or r12d, esi
    *(bytes<0>*)<sym> = t625;

    // 0x18229e12f: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = t626;
    *(uint8_t*)0x7fff001feda6 = t627;
    *(uint8_t*)0x7fff001feda5 = t628;
    *(uint8_t*)0x7fff001feda4 = t629;
    *(uint8_t*)0x7fff001feda3 = t630;
    *(uint8_t*)0x7fff001feda2 = t631;
    *(uint8_t*)0x7fff001feda1 = t632;
    *(uint64_t*)0x7fff001feda0 = v7503;

    // 0x18229e139: cmp dword ptr [rbp - 0x14], r10d
    *(bytes<0>*)<sym> = t633;

    // 0x18229e141: add ecx, r8d
    *(bytes<0>*)<sym> = t634;

    // 0x18229e146: and edx, eax
    *(bytes<0>*)<sym> = t635;

    // 0x18229e148: mov dword ptr [rbp - 0x14], edx
    *(uint8_t*)0x7fff001fee1f = t636;
    *(uint8_t*)0x7fff001fee1e = t637;
    *(uint8_t*)0x7fff001fee1d = t638;
    *(uint8_t*)0x7fff001fee1c = t639;
    *(uint32_t*)0x7fff001fee1c = v7549;

    // 0x18229e14b: sub ecx, r12d
    *(bytes<0>*)<sym> = t640;

    // 0x18229e151: cmp r14d, r9d
    *(bytes<0>*)<sym> = t641;

    // 0x18229e15c: and eax, 0x3f
    *(bytes<0>*)<sym> = t642;

    // 0x18229e161: cmp r14d, r10d
    *(bytes<0>*)<sym> = t643;

    // 0x18229e167: lea edx, [r13 + rax]
    *(bytes<0>*)<sym> = t644;

    // 0x18229e16c: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t645;
    *(uint8_t*)0x7fff001fedce = t646;
    *(uint8_t*)0x7fff001fedcd = t647;
    *(uint8_t*)0x7fff001fedcc = t648;
    *(uint8_t*)0x7fff001fedcb = t649;
    *(uint8_t*)0x7fff001fedca = t650;
    *(uint8_t*)0x7fff001fedc9 = t651;
    *(uint64_t*)0x7fff001fedc8 = v7618;

    // 0x18229e173: lea eax, [rdx + rcx]
    *(bytes<0>*)<sym> = t652;

    // 0x18229e176: sub ecx, ebx
    *(bytes<0>*)<sym> = t653;

    // 0x18229e17b: and ecx, r14d
    *(bytes<0>*)<sym> = t654;

    // 0x18229e17e: sub eax, ebx
    *(bytes<0>*)<sym> = t655;

    // 0x18229e188: and r12d, edx
    *(bytes<0>*)<sym> = t656;

    // 0x18229e18b: and r10d, edx
    *(bytes<0>*)<sym> = t657;

    // 0x18229e196: cmp edi, r9d
    *(bytes<0>*)<sym> = t658;

    // 0x18229e19c: mov dword ptr [rbp - 0x80], edx
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = t659;

    // 0x18229e19f: add ecx, edx
    *(bytes<0>*)<sym> = t660;

    // 0x18229e1a1: sub eax, ecx
    *(bytes<0>*)<sym> = t661;

    // 0x18229e1a3: and r14d, eax
    *(bytes<0>*)<sym> = t662;

    // 0x18229e1a6: mov dword ptr [rbp - 0x70], r14d
    *(uint8_t*)0x7fff001fedc3 = t663;
    *(uint8_t*)0x7fff001fedc2 = t664;
    *(uint8_t*)0x7fff001fedc1 = t665;
    *(uint32_t*)0x7fff001fedc0 = v7728;

    // 0x18229e1c4: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t666;
    *(uint8_t*)0x7fff001fedee = t667;
    *(uint8_t*)0x7fff001feded = t668;
    *(uint8_t*)0x7fff001fedec = t669;
    *(uint8_t*)0x7fff001fedeb = t670;
    *(uint8_t*)0x7fff001fedea = t671;
    *(uint8_t*)0x7fff001fede9 = t672;
    *(uint64_t*)0x7fff001fede8 = v7768;

    // 0x18229e1c8: mov edx, r9d
    *(bytes<0>*)<sym> = t673;

    // 0x18229e1cb: or edx, eax
    *(bytes<0>*)<sym> = t674;

    // 0x18229e1cd: mov dword ptr [rbp - 0x78], edx
    *(uint8_t*)0x7fff001fedbb = t675;
    *(uint8_t*)0x7fff001fedba = t676;
    *(uint8_t*)0x7fff001fedb9 = t677;
    *(uint32_t*)0x7fff001fedb8 = v7789;

    // 0x18229e1d6: cmp dword ptr [rbp - 0xa8], r14d
    *(bytes<0>*)<sym> = t678;

    // 0x18229e1e0: add esi, r8d
    *(bytes<0>*)<sym> = t679;

    // 0x18229e1e5: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = t680;

    // 0x18229e1ee: and edx, r8d
    *(bytes<0>*)<sym> = t681;

    // 0x18229e1f1: or edx, eax
    *(bytes<0>*)<sym> = t682;

    // 0x18229e1f5: cmp dword ptr [rbp - 0x68], 0
    *(bytes<0>*)<sym> = t644;

    // 0x18229e1fd: and esi, r13d
    *(bytes<0>*)<sym> = t683;

    // 0x18229e202: cmp r10d, r12d
    *(bytes<0>*)<sym> = t684;

    // 0x18229e208: or eax, esi
    *(bytes<0>*)<sym> = t685;

    // 0x18229e20c: cmp r10d, r14d
    *(bytes<0>*)<sym> = t686;

    // 0x18229e21a: add r8d, ebx
    *(bytes<0>*)<sym> = t687;

    // 0x18229e21d: neg r8d
    *(bytes<0>*)<sym> = t688;

    // 0x18229e226: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = t689;

    // 0x18229e231: and r8d, ebx
    *(bytes<0>*)<sym> = t690;

    // 0x18229e234: or r8d, esi
    *(bytes<0>*)<sym> = t691;

    // 0x18229e239: cmp dword ptr [rbp - 0x70], r12d
    *(bytes<0>*)<sym> = t692;

    // 0x18229e24b: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t693;
    *(uint8_t*)0x7fff001fee46 = t694;
    *(uint8_t*)0x7fff001fee45 = t695;
    *(uint8_t*)0x7fff001fee44 = t696;
    *(uint8_t*)0x7fff001fee43 = t697;
    *(uint8_t*)0x7fff001fee42 = t698;
    *(uint8_t*)0x7fff001fee41 = t699;
    *(uint64_t*)0x7fff001fee40 = v8002;

    // 0x18229e253: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t700;
    *(uint8_t*)0x7fff001fee4e = t701;
    *(uint8_t*)0x7fff001fee4d = t702;
    *(uint8_t*)0x7fff001fee4c = t703;
    *(uint8_t*)0x7fff001fee4b = t704;
    *(uint8_t*)0x7fff001fee4a = t705;
    *(uint8_t*)0x7fff001fee49 = t706;
    *(uint64_t*)0x7fff001fee48 = v8015;

    // 0x18229e25f: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t707;
    *(uint8_t*)0x7fff001fee76 = t708;
    *(uint8_t*)0x7fff001fee75 = t709;
    *(uint8_t*)0x7fff001fee74 = t710;
    *(uint8_t*)0x7fff001fee73 = t711;
    *(uint8_t*)0x7fff001fee72 = t712;
    *(uint8_t*)0x7fff001fee71 = t713;
    *(uint64_t*)0x7fff001fee70 = v8028;

    // 0x18229e26b: mov qword ptr [r12 + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t714;
    *(uint8_t*)0x7fff001fee96 = t715;
    *(uint8_t*)0x7fff001fee95 = t716;
    *(uint8_t*)0x7fff001fee94 = t717;
    *(uint8_t*)0x7fff001fee93 = t718;
    *(uint8_t*)0x7fff001fee92 = t719;
    *(uint8_t*)0x7fff001fee91 = t720;
    *(uint64_t*)0x7fff001fee90 = v8041;

    // 0x18229e270: mov qword ptr [r12 + 0x68], r11
    *(uint8_t*)0x7fff001feeaf = t721;
    *(uint8_t*)0x7fff001feeae = t722;
    *(uint8_t*)0x7fff001feead = t723;
    *(uint8_t*)0x7fff001feeac = t724;
    *(uint8_t*)0x7fff001feeab = t725;
    *(uint8_t*)0x7fff001feeaa = t726;
    *(uint8_t*)0x7fff001feea9 = t727;
    *(uint64_t*)0x7fff001feea8 = v7189;

    // 0x18229e27c: mov qword ptr [r12 + 0x148], r10
    *(uint8_t*)0x7fff001fef8f = t728;
    *(uint8_t*)0x7fff001fef8e = t729;
    *(uint8_t*)0x7fff001fef8d = t730;
    *(uint8_t*)0x7fff001fef8c = t731;
    *(uint8_t*)0x7fff001fef8b = t732;
    *(uint8_t*)0x7fff001fef8a = t733;
    *(uint8_t*)0x7fff001fef89 = t734;
    *(uint64_t*)0x7fff001fef88 = v8065;

    // 0x18229e28d: test ecx, ecx
    *(bytes<0>*)<sym> = v7710;

    // 0x18229e292: and ebx, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t735;

    // 0x18229e295: or ebx, esi
    *(bytes<0>*)<sym> = t736;

    // 0x18229e297: add r8d, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t737;

    // 0x18229e29b: add r8d, ebx
    *(bytes<0>*)<sym> = t738;

    // 0x18229e29e: add r9d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t739;

    // 0x18229e2a2: add r9d, edx
    *(bytes<0>*)<sym> = t740;

    // 0x18229e2a5: add r9d, eax
    *(bytes<0>*)<sym> = t741;

    // 0x18229e2a8: sub r9d, r8d
    *(bytes<0>*)<sym> = t742;

    // 0x18229e36c: mov qword ptr [r10 + 0x160], rsi
    *(uint8_t*)0x7fff001fefa7 = t743;
    *(uint8_t*)0x7fff001fefa6 = t744;
    *(uint8_t*)0x7fff001fefa5 = t745;
    *(uint8_t*)0x7fff001fefa4 = t746;
    *(uint8_t*)0x7fff001fefa3 = t747;
    *(uint8_t*)0x7fff001fefa2 = t748;
    *(uint8_t*)0x7fff001fefa1 = t749;
    *(uint64_t*)0x7fff001fefa0 = v8414;

    // 0x18229e402: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t750;
    *(uint8_t*)0x7fff001fedfe = t751;
    *(uint8_t*)0x7fff001fedfd = t752;
    *(uint8_t*)0x7fff001fedfc = t753;
    *(uint8_t*)0x7fff001fedfb = t754;
    *(uint8_t*)0x7fff001fedfa = t755;
    *(uint8_t*)0x7fff001fedf9 = t756;
    *(uint64_t*)0x7fff001fedf8 = v8555;

    // 0x18229e456: mov qword ptr [rsi + 0x168], r9
    *(uint8_t*)0x7fff001fefaf = t757;
    *(uint8_t*)0x7fff001fefae = t758;
    *(uint8_t*)0x7fff001fefad = t759;
    *(uint8_t*)0x7fff001fefac = t760;
    *(uint8_t*)0x7fff001fefab = t761;
    *(uint8_t*)0x7fff001fefaa = t762;
    *(uint8_t*)0x7fff001fefa9 = t763;
    *(uint64_t*)0x7fff001fefa8 = v8670;

    // 0x18229e4eb: mov qword ptr [rsi + 0x188], rbx
    *(uint8_t*)0x7fff001fefcf = 0x16;
    *(uint8_t*)0x7fff001fefce = 0x57;
    *(uint8_t*)0x7fff001fefcd = 0x80;
    *(uint8_t*)0x7fff001fefcc = 0xf7;
    *(uint8_t*)0x7fff001fefcb = 0xa8;
    *(uint8_t*)0x7fff001fefca = 0x65;
    *(uint8_t*)0x7fff001fefc9 = 0x59;
    *(uint64_t*)0x7fff001fefc8 = v8846;

    // 0x18229e57a: mov qword ptr [rsi + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t764;
    *(uint8_t*)0x7fff001fefde = t765;
    *(uint8_t*)0x7fff001fefdd = t766;
    *(uint8_t*)0x7fff001fefdc = t767;
    *(uint8_t*)0x7fff001fefdb = t768;
    *(uint8_t*)0x7fff001fefda = t769;
    *(uint8_t*)0x7fff001fefd9 = t770;
    *(uint64_t*)0x7fff001fefd8 = v9002;

    // 0x18229e58e: mov qword ptr [rsi + 0x1a0], rdi
    *(uint64_t*)0x7fff001fefe0 = v9023;

    // 0x18221b771: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x21;
    *(uint8_t*)0x7fff001fee39 = 0xb7;
    *(uint64_t*)0x7fff001fee38 = 0x18221b776;

    // 0x18221b77e: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x21;
    *(uint8_t*)0x7fff001feff9 = 0xb7;
    *(uint64_t*)0x7fff001feff8 = 0x18221b783;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t771;
    *(uint8_t*)0x7fff001feff6 = t772;
    *(uint8_t*)0x7fff001feff5 = t773;
    *(uint8_t*)0x7fff001feff4 = t774;
    *(uint8_t*)0x7fff001feff3 = t775;
    *(uint8_t*)0x7fff001feff2 = t776;
    *(uint8_t*)0x7fff001feff1 = t777;
    *(uint64_t*)0x7fff001feff0 = v9268;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t778;
    *(uint8_t*)0x7fff001fefee = t779;
    *(uint8_t*)0x7fff001fefed = t780;
    *(uint8_t*)0x7fff001fefec = t781;
    *(uint8_t*)0x7fff001fefeb = t782;
    *(uint8_t*)0x7fff001fefea = t783;
    *(uint8_t*)0x7fff001fefe9 = t784;
    *(uint64_t*)0x7fff001fefe8 = v9258;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t785;
    *(uint8_t*)0x7fff001fefe6 = t786;
    *(uint8_t*)0x7fff001fefe5 = t787;
    *(uint8_t*)0x7fff001fefe4 = t788;
    *(uint8_t*)0x7fff001fefe3 = t789;
    *(uint8_t*)0x7fff001fefe2 = t790;
    *(uint8_t*)0x7fff001fefe1 = t791;
    *(uint64_t*)0x7fff001fefe0 = v9224;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v9280;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t792;
```
