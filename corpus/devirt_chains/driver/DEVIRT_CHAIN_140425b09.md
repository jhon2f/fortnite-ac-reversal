# Devirtualized pseudocode — chain driver_140425b09

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140425b09` |
| seed | `0x3375619f4efa5fe4` |
| insns_emulated | `4000` |
| expected_insns | `1485` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x132a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1386 |
| raw mem_writes | 6353 |
| stmts after lifting | 2912 |
| constant-only writes before fold | 1397 |
| constant-only writes after fold  | 1397 |
| byte-stores coalesced | 134 |
| stmts killed by DCE | 794 |
| CSE duplicate RHS avoided | 74 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.41 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7fff001ff090
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x132c
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2059), 0x1)
    t2 = zext<?>(v3419)
    t3 = concat(extract<63:8>(v3420), 0x1)
    t4 = (v3278 + v3352)
    t5 = zext<?>(v4182)
    t6 = zext<?>(v4231)
    t7 = zext<?>(v4239)
    t8 = zext<?>(v4247)
    t9 = zext<?>(v4266)
   t10 = concat(extract<63:16>(v4267), extract<15:0>(v4266))
   t11 = zext<?>(v4313)
   t12 = zext<?>(v4322)
   t13 = zext<?>(v4330)
   t14 = (v4737 * v3174)
   t15 = zext<?>(v4873)
   t16 = zext<?>(v4878)
   t17 = zext<?>(v4886)
   t18 = zext<?>(v4889)
   t19 = (v4897 >> 0x17)
   t20 = zext<?>(v4919)
   t21 = zext<?>(v4922)
   t22 = zext<?>(v4938)
   t23 = (v4939 << 0x17)
   t24 = (v4890 | v4949)
   t25 = zext<?>(v4963)
   t26 = (v4971 >> 0x2e)
   t27 = zext<?>(v4988)
   t28 = (v4989 << 0x2e)
   t29 = (v4956 & v5004)
   t30 = (v5006 - v5013)
   t31 = (v5015 + v4997)
   t32 = zext<?>(v5076)
   t33 = zext<?>(v5105)
   t34 = zext<?>(v5110)
   t35 = zext<?>(v5118)
   t36 = zext<?>(v5121)
   t37 = (v5129 >> 0x17)
   t38 = zext<?>(v5151)
   t39 = zext<?>(v5154)
   t40 = zext<?>(v5170)
   t41 = (v5171 << 0x17)
   t42 = (v5122 | v5181)
   t43 = zext<?>(v5195)
   t44 = (v5203 >> 0x2e)
   t45 = zext<?>(v5220)
   t46 = (v5221 << 0x2e)
   t47 = (v5188 & v5004)
   t48 = (v5236 - v5243)
   t49 = (v5245 + v5229)
   t50 = concat(extract<63:8>(v5261), (v4813 >> 0x3))
   t51 = zext<?>(v5270)
   t52 = concat(extract<63:8>(v5261), ((v4813 >> 0x3) + 0x4))
   t53 = zext<?>(v5281)
   t54 = concat(extract<63:8>(v5261), (((v4813 >> 0x3) + 0x4) << 0x3))
   t55 = concat(extract<63:8>(v5291), (v4813 & 0x7))
   t56 = concat(extract<63:8>(v5291), ((v4813 & 0x7) | (((v4813 >> 0x3) + 0x4) << 0x3)))
   t57 = concat(extract<63:8>(v5271), ((v4813 >> 0x3) & 0x7))
   t58 = concat(extract<63:8>(v5282), (((v4813 >> 0x3) + 0x4) & 0x7))
   t59 = concat(extract<63:8>(v5337), (v4813 >> 0x6))
   t60 = concat(extract<63:8>(v5337), ((v4813 >> 0x6) - zext<?>(v5346)))
   t61 = concat(extract<63:8>(v5337), (((v4813 >> 0x6) - zext<?>(v5346)) + zext<?>(v5358)))
   t62 = concat(extract<63:8>(v5337), ((((v4813 >> 0x6) - zext<?>(v5346)) + zext<?>(v5358)) << 0x6))
   t63 = concat(extract<63:8>(v5291), (((v4813 & 0x7) | (((v4813 >> 0x3) + 0x4) << 0x3)) & 0x3f))
   t64 = concat(extract<63:8>(v5291), ((((v4813 & 0x7) | (((v4813 >> 0x3) + 0x4) << 0x3)) & 0x3f) | ((((v4813 >> 0x6) - zext<?>(v5346)) + zext<?>(v5358)) << 0x6)))
   t65 = concat(v4806, v4807, v4808, v4809, v4810, v4811, v4812, v5398)
   t66 = (v5541 - v5074)
   t67 = (v5533 - v5553)
   t68 = (v5565 + v5557)
   t69 = (v5074 + v5553)
   t70 = (v4607 - v5553)
   t71 = (v6354 ^ v6350)
   t72 = (v6356 * v6350)
   t73 = (v6367 >> 0x3c)
   t74 = (v6376 >> 0x20)
   t75 = (v6378 >> (zext<64>(extract<7:0>(v6369)) & 0x3f))
   t76 = (v6394 ^ v6392)
   t77 = (v6396 * v6392)
   t78 = (v6407 >> 0x3c)
   t79 = (v6416 >> 0x20)
   t80 = (v6418 >> (zext<64>(extract<7:0>(v6409)) & 0x3f))
   t81 = (v6385 ^ v6363)
   t82 = (v6432 * v6350)
   t83 = (v6425 ^ v6403)
   t84 = (v6443 * v6392)
   t85 = (v6450 ^ v6439)
   t86 = (v6461 ^ v6454)
   t87 = (v6472 ^ v6470)
   t88 = (v6474 * v6470)
   t89 = (v6485 >> 0x3c)
   t90 = (v6494 >> 0x20)
   t91 = (v6496 >> (zext<64>(extract<7:0>(v6487)) & 0x3f))
   t92 = (v6503 ^ v6481)
   t93 = (v6510 * v6470)
   t94 = (v6517 ^ v6439)
   t95 = (v6528 ^ v6521)
   t96 = (v6539 ^ v6537)
   t97 = (v6541 * v6537)
   t98 = (v6552 >> 0x3c)
   t99 = (v6561 >> 0x20)
  t100 = (v6563 >> (zext<64>(extract<7:0>(v6554)) & 0x3f))
  t101 = (v6530 | v6463)
  t102 = (v6570 ^ v6548)
  t103 = (v6584 * v6537)
  t104 = (v6591 ^ v6439)
  t105 = (v6602 ^ v6595)
  t106 = (v6604 | v6577)
  t107 = concat(0x0, ((v6661 == 1) ? 0x1 : 0x0))
  t108 = (v6673 ^ v6671)
  t109 = (v6675 * v6671)
  t110 = (v6686 >> 0x3c)
  t111 = (v6695 >> 0x20)
  t112 = (v6697 >> (zext<64>(extract<7:0>(v6688)) & 0x3f))
  t113 = zext<?>(v6711)
  t114 = (v6704 ^ v6682)
  t115 = (v6730 * v6671)
  t116 = (v6737 ^ v6439)
  t117 = (v6741 - v6748)
  t118 = (v6764 + v6756)
  t119 = (v6776 ^ v6774)
  t120 = (v6778 * v6774)
  t121 = (v6789 >> 0x3c)
  t122 = (v6798 >> 0x20)
  t123 = (v6800 >> (zext<64>(extract<7:0>(v6791)) & 0x3f))
  t124 = (v6766 * v6712)
  t125 = (v6814 + v6748)
  t126 = (v6807 ^ v6785)
  t127 = (v6826 * v6774)
  t128 = (v6839 ^ v6837)
  t129 = (v6841 * v6837)
  t130 = (v6852 >> 0x3c)
  t131 = (v6861 >> 0x20)
  t132 = (v6863 >> (zext<64>(extract<7:0>(v6854)) & 0x3f))
  t133 = (v6870 ^ v6848)
  t134 = (v6877 * v6837)
  t135 = (v6833 ^ v6884)
  t136 = (v6897 ^ v6895)
  t137 = (v6899 * v6895)
  t138 = (v6910 >> 0x3c)
  t139 = (v6919 >> 0x20)
  t140 = (v6921 >> (zext<64>(extract<7:0>(v6912)) & 0x3f))
  t141 = (v6935 ^ v6888)
  t142 = (v6928 ^ v6906)
  t143 = (v6944 * v6895)
  t144 = (v6951 ^ v6884)
  t145 = (v6962 ^ v6955)
  t146 = (v6964 | v6937)
  t147 = (v6980 ^ v6978)
  t148 = (v6984 * v6978)
  t149 = (v6995 >> 0x3c)
  t150 = (v7004 >> 0x20)
  t151 = (v7006 >> (zext<64>(extract<7:0>(v6997)) & 0x3f))
  t152 = (v7013 ^ v6991)
  t153 = (v7020 * v6978)
  t154 = (v7027 ^ v6884)
  t155 = (v7038 ^ v7031)
  t156 = (v7073 - v6818)
  t157 = (v7040 | v6971)
  t158 = concat(0x0, ((v7112 == 1) ? 0x1 : 0x0))
  t159 = (v7124 ^ v7122)
  t160 = (v7126 * v7122)
  t161 = (v7137 >> 0x3c)
  t162 = (v7146 >> 0x20)
  t163 = (v7148 >> (zext<64>(extract<7:0>(v7139)) & 0x3f))
  t164 = (v7155 ^ v7133)
  t165 = (v7182 * v7122)
  t166 = (v7189 ^ v6884)
  t167 = (v7211 - v6818)
  t168 = (v7229 + v7221)
  t169 = (v7319 - v6818)
  t170 = (v7364 - v7332)
  t171 = (v7399 + v7391)
  t172 = (v7332 + v3049)
  t173 = (v7417 + v7429)
  t174 = (v7462 & v7458)
  t175 = (v7496 >> 0x15)
  t176 = (v7500 & v7458)
  t177 = (v7659 >> 0x2a)
  t178 = zext<?>(v7668)
  t179 = zext<?>(v7686)
  t180 = zext<?>(v7693)
  t181 = (v7745 >> 0x2a)
  t182 = zext<?>(v7768)
  t183 = (v7743 >> 0x29)
  t184 = (v7601 & v7700)
  t185 = zext<?>(v7949)
  t186 = (v7960 & v7958)
  t187 = zext<?>(v7977)
  t188 = (v7978 << 0x2a)
  t189 = zext<?>(v8018)
  t190 = (v7993 | v7962)
  t191 = (v8033 | v6617)
  t192 = zext<?>(v8042)
  t193 = zext<?>(v8069)
  t194 = zext<?>(v8077)
  t195 = zext<?>(v8123)
  t196 = zext<?>(v8141)
  t197 = zext<?>(v8149)
  t198 = (v8154 * v8150)
  t199 = -(v8162)
  t200 = (v8183 - v8160)
  t201 = (v8133 + v8214)
  t202 = (v8156 + v8214)
  t203 = (v8255 >> 0x3c)
  t204 = (v8257 + v8214)
  t205 = (v8222 * v8035)
  t206 = (v8230 - v8272)
  t207 = (v8264 - v8272)
  t208 = (v8320 - v8287)
  t209 = (v8287 + v8193)
  t210 = (v8421 + v3344)
  t211 = (v8442 * v8035)
  t212 = (v8474 - v8450)
  t213 = zext<?>(v8498)
  t214 = zext<?>(v8501)
  t215 = zext<?>(v8509)
  t216 = zext<?>(v8520)
  t217 = zext<?>(v8525)
  t218 = zext<?>(v8533)
  t219 = zext<?>(v8542)
  t220 = zext<?>(v8551)
  t221 = zext<?>(v8560)
  t222 = (v8570 >> 0x17)
  t223 = (v8579 >> 0x16)
  t224 = zext<?>(v8588)
  t225 = concat(0x0, ((v8605 == 1) ? 0x1 : 0x0))
  t226 = concat(0x0, (((~(v8622) & ~(v8626)) == 1) ? 0x1 : 0x0))
  t227 = zext<?>(v8630)
  t228 = zext<?>(v8641)
  t229 = zext<?>(v8646)
  t230 = zext<?>(v8654)
  t231 = zext<?>(v8663)
  t232 = zext<?>(v8674)
  t233 = (v8664 << 0x17)
  t234 = (v8682 | v8561)
  t235 = (v8696 >> 0x2e)
  t236 = (v8496 >> 0x2d)
  t237 = zext<?>(v8712)
  t238 = concat(0x0, ((v8732 == 1) ? 0x1 : 0x0))
  t239 = zext<?>(v8736)
  t240 = concat(0x0, ((v8755 == 1) ? 0x1 : 0x0))
  t241 = zext<?>(v8763)
  t242 = zext<?>(v8771)
  t243 = zext<?>(v8780)
  t244 = concat(0x0, ((v8801 == 1) ? 0x1 : 0x0))
  t245 = zext<?>(v8805)
  t246 = concat(0x0, (((~(v8822) & ~(v8826)) == 1) ? 0x1 : 0x0))
  t247 = zext<?>(v8856)
  t248 = zext<?>(v8864)
  t249 = zext<?>(v8873)
  t250 = zext<?>(v8882)
  t251 = zext<?>(v8891)
  t252 = (v8892 << 0x2e)
  t253 = (v8689 & v8907)
  t254 = (v8909 | v8900)
  t255 = (v8945 + v8916)
  t256 = (v8953 - v8450)
  t257 = (v8969 + v8450)
  t258 = concat(extract<63:8>(v8713), 0x1)
  t259 = concat(extract<63:8>(v9007), ((v7112 == 0) ? 0x1 : 0x0))
  t260 = concat(extract<63:8>(v9007), (((v7112 == 0) ? 0x1 : 0x0) | 0x1))
  t261 = concat(extract<63:8>(v9007), ((((v7112 == 0) ? 0x1 : 0x0) | 0x1) & 0xe5))
  t262 = (v9055 - v9057)
  t263 = zext<?>(v9068)
  t264 = (v9059 * v9075)
  t265 = (v9101 - v9057)
  t266 = (v9108 - v9093)
  t267 = (v9124 + v9116)
  t268 = (v9093 + v9057)
  t269 = (v9174 * v9176)
  t270 = (v9182 - v9178)
  t271 = (v9176 - v9178)
  t272 = (v9178 + v8933)
  t273 = (v9184 + v9208)
  t274 = (v9274 * v9282)
  t275 = concat(0x0, ((v6661 == 0) ? 0x1 : 0x0))
  t276 = concat(0x0, (((v6661 == 0) ? 0x1 : 0x0) & 0xe4))
  t277 = (v9377 + v9344)
  t278 = zext<?>(v9388)
  t279 = (v9391 * v9379)
  t280 = (v9402 >> 0x2e)
  t281 = zext<?>(v9413)
  t282 = zext<?>(v9416)
  t283 = zext<?>(v9424)
  t284 = zext<?>(v9433)
  t285 = zext<?>(v9442)
  t286 = (v9404 & v9451)
  t287 = (v9344 - v9398)
  t288 = (v9460 + v9453)
  t289 = (v9443 << 0x2e)
  t290 = (v9468 + v9476)
  t291 = (v9491 + v9398)
  t292 = (v9507 + v9499)
  t293 = -(v9544)
  t294 = (v9554 * v9167)
  t295 = (v9562 - v9558)
  t296 = zext<?>(v9572)
  t297 = (v9573 + v9564)
  t298 = (v9544 + v9591)
  t299 = (v9556 - v9591)
  t300 = (v9617 + v9609)
  t301 = (v9627 & 0xffffffffffffff00)
  t302 = (v9629 + v9564)
  t303 = zext<?>(v9645)
  t304 = (v9636 + v9646)
  t305 = (v9709 - v9711)
  t306 = (v9713 * v9721)
  t307 = (v8916 - v9711)
  t308 = (v9711 + v9723)
  t309 = (v9727 - v9723)
  t310 = (v9778 - v9785)
  t311 = (v9795 + v9787)
  t312 = (v9817 & v9819)
  t313 = (v9821 + v9821)
  t314 = (v9836 + v9819)
  t315 = (v9838 - v9828)
  t316 = (v9856 & v9858)
  t317 = (v9846 & v9858)
  t318 = (v9874 >> 0x2a)
  t319 = (v9819 >> 0x29)
  t320 = zext<?>(v9890)
  t321 = zext<?>(v9906)
  t322 = (v9848 & v9858)
  t323 = zext<?>(v9930)
  t324 = zext<?>(v9950)
  t325 = (v9951 << 0x2a)
  t326 = (v9959 | v9915)
  t327 = (v9973 - v9966)
  t328 = (v9167 * v9975)
  t329 = -(v9966)
  t330 = (v9989 - v9983)
  t331 = (v9975 - v9983)
  t332 = (v9983 + v9966)
  t333 = (v10066 * v9282)
  t334 = (v10101 * v9721)
  t335 = (v10124 - v10109)
  t336 = (v10148 + v10140)
  t337 = (v10181 - v9966)
  t338 = (v10209 - v10201)
  t339 = (v10211 * v10219)
  t340 = (v10201 + v10221)
  t341 = (v10241 - v10233)
  t342 = -(v10263)
  t343 = (v10377 + v7193)
  t344 = (v10444 * v10219)
  t345 = -(v10452)
  t346 = (v10464 + v10456)
  t347 = (v10486 + v10478)
  t348 = (v10488 + 0x4a83c)
  t349 = (v10516 + v10508)
  t350 = (v10530 + v10452)
  t351 = (v10570 + v10562)
  t352 = (v10572 + v7439)
  t353 = extract<63:56>(v2048)
  t354 = extract<55:48>(v2048)
  t355 = extract<47:40>(v2048)
  t356 = extract<39:32>(v2048)
  t357 = extract<31:24>(v2048)
  t358 = extract<23:16>(v2048)
  t359 = extract<15:8>(v2048)
  t360 = extract<63:56>(v2050)
  t361 = extract<55:48>(v2050)
  t362 = extract<47:40>(v2050)
  t363 = extract<39:32>(v2050)
  t364 = extract<31:24>(v2050)
  t365 = extract<23:16>(v2050)
  t366 = extract<15:8>(v2050)
  t367 = extract<63:56>(v2054)
  t368 = extract<55:48>(v2054)
  t369 = extract<47:40>(v2054)
  t370 = extract<39:32>(v2054)
  t371 = extract<31:24>(v2054)
  t372 = extract<23:16>(v2054)
  t373 = extract<15:8>(v2054)
  t374 = extract<63:56>(v2058)
  t375 = extract<55:48>(v2058)
  t376 = extract<47:40>(v2058)
  t377 = extract<39:32>(v2058)
  t378 = extract<31:24>(v2058)
  t379 = extract<23:16>(v2058)
  t380 = extract<15:8>(v2058)
  t381 = extract<63:56>(v2056)
  t382 = extract<55:48>(v2056)
  t383 = extract<47:40>(v2056)
  t384 = extract<39:32>(v2056)
  t385 = extract<31:24>(v2056)
  t386 = extract<23:16>(v2056)
  t387 = extract<15:8>(v2056)
  t388 = extract<63:56>(v2051)
  t389 = extract<55:48>(v2051)
  t390 = extract<47:40>(v2051)
  t391 = extract<39:32>(v2051)
  t392 = extract<31:24>(v2051)
  t393 = extract<23:16>(v2051)
  t394 = extract<15:8>(v2051)
  t395 = extract<63:56>(v2053)
  t396 = extract<55:48>(v2053)
  t397 = extract<47:40>(v2053)
  t398 = extract<39:32>(v2053)
  t399 = extract<31:24>(v2053)
  t400 = extract<23:16>(v2053)
  t401 = extract<15:8>(v2053)
  t402 = extract<63:56>(v2055)
  t403 = extract<55:48>(v2055)
  t404 = extract<47:40>(v2055)
  t405 = extract<39:32>(v2055)
  t406 = extract<31:24>(v2055)
  t407 = extract<23:16>(v2055)
  t408 = extract<15:8>(v2055)
  t409 = extract<63:56>(v2057)
  t410 = extract<55:48>(v2057)
  t411 = extract<47:40>(v2057)
  t412 = extract<39:32>(v2057)
  t413 = extract<31:24>(v2057)
  t414 = extract<23:16>(v2057)
  t415 = extract<15:8>(v2057)
  t416 = extract<63:56>(v2403)
  t417 = extract<55:48>(v2403)
  t418 = extract<47:40>(v2403)
  t419 = extract<39:32>(v2403)
  t420 = extract<31:24>(v2403)
  t421 = extract<23:16>(v2403)
  t422 = extract<15:8>(v2403)
  t423 = extract<63:56>(v2059)
  t424 = extract<55:48>(v2059)
  t425 = extract<47:40>(v2059)
  t426 = extract<39:32>(v2059)
  t427 = extract<31:24>(v2059)
  t428 = extract<23:16>(v2059)
  t429 = extract<15:8>(v2059)
  t430 = extract<63:56>(v2049)
  t431 = extract<55:48>(v2049)
  t432 = extract<47:40>(v2049)
  t433 = extract<39:32>(v2049)
  t434 = extract<31:24>(v2049)
  t435 = extract<23:16>(v2049)
  t436 = extract<15:8>(v2049)
  t437 = extract<63:56>(v3109)
  t438 = extract<55:48>(v3109)
  t439 = extract<47:40>(v3109)
  t440 = extract<39:32>(v3109)
  t441 = extract<31:24>(v3109)
  t442 = extract<23:16>(v3109)
  t443 = extract<15:8>(v3109)
  t444 = extract<63:56>(v3135)
  t445 = extract<55:48>(v3135)
  t446 = extract<47:40>(v3135)
  t447 = extract<39:32>(v3135)
  t448 = extract<31:24>(v3135)
  t449 = extract<23:16>(v3135)
  t450 = extract<15:8>(v3135)
  t451 = extract<63:56>(v3148)
  t452 = extract<55:48>(v3148)
  t453 = extract<47:40>(v3148)
  t454 = extract<39:32>(v3148)
  t455 = extract<31:24>(v3148)
  t456 = extract<23:16>(v3148)
  t457 = extract<15:8>(v3148)
  t458 = extract<63:56>(v3174)
  t459 = extract<55:48>(v3174)
  t460 = extract<47:40>(v3174)
  t461 = extract<39:32>(v3174)
  t462 = extract<31:24>(v3174)
  t463 = extract<23:16>(v3174)
  t464 = extract<15:8>(v3174)
  t465 = extract<63:56>(v3200)
  t466 = extract<55:48>(v3200)
  t467 = extract<47:40>(v3200)
  t468 = extract<39:32>(v3200)
  t469 = extract<31:24>(v3200)
  t470 = extract<23:16>(v3200)
  t471 = extract<15:8>(v3200)
  t472 = extract<63:56>(v3213)
  t473 = extract<55:48>(v3213)
  t474 = extract<47:40>(v3213)
  t475 = extract<39:32>(v3213)
  t476 = extract<31:24>(v3213)
  t477 = extract<23:16>(v3213)
  t478 = extract<15:8>(v3213)
  t479 = extract<63:56>(v3226)
  t480 = extract<55:48>(v3226)
  t481 = extract<47:40>(v3226)
  t482 = extract<39:32>(v3226)
  t483 = extract<31:24>(v3226)
  t484 = extract<23:16>(v3226)
  t485 = extract<15:8>(v3226)
  t486 = extract<63:56>(v3239)
  t487 = extract<55:48>(v3239)
  t488 = extract<47:40>(v3239)
  t489 = extract<39:32>(v3239)
  t490 = extract<31:24>(v3239)
  t491 = extract<23:16>(v3239)
  t492 = extract<15:8>(v3239)
  t493 = extract<63:56>(v3252)
  t494 = extract<55:48>(v3252)
  t495 = extract<47:40>(v3252)
  t496 = extract<39:32>(v3252)
  t497 = extract<31:24>(v3252)
  t498 = extract<23:16>(v3252)
  t499 = extract<15:8>(v3252)
  t500 = extract<63:56>(v3265)
  t501 = extract<55:48>(v3265)
  t502 = extract<47:40>(v3265)
  t503 = extract<39:32>(v3265)
  t504 = extract<31:24>(v3265)
  t505 = extract<23:16>(v3265)
  t506 = extract<15:8>(v3265)
  t507 = extract<31:0>(v2908)
  t508 = extract<63:56>(v3625)
  t509 = extract<55:48>(v3625)
  t510 = extract<47:40>(v3625)
  t511 = extract<39:32>(v3625)
  t512 = extract<31:24>(v3625)
  t513 = extract<23:16>(v3625)
  t514 = extract<15:8>(v3625)
  t515 = (extract<31:0>(v3109) * 0x4c686ba3)
  t516 = extract<63:56>(v4183)
  t517 = extract<55:48>(v4183)
  t518 = extract<47:40>(v4183)
  t519 = extract<39:32>(v4183)
  t520 = extract<31:24>(v4182)
  t521 = extract<23:16>(v4182)
  t522 = extract<15:8>(v4182)
  t523 = (v4182 & 0x3ffff)
  t524 = (v4182 >> 0x12)
  t525 = extract<31:0>(v4305)
  t526 = (v4313 << 0x12)
  t527 = (v4322 | v4247)
  t528 = extract<31:24>(v4330)
  t529 = extract<23:16>(v4330)
  t530 = extract<15:8>(v4330)
  t531 = extract<63:56>(v4739)
  t532 = extract<55:48>(v4739)
  t533 = extract<47:40>(v4739)
  t534 = extract<39:32>(v4739)
  t535 = extract<31:24>(v4739)
  t536 = extract<23:16>(v4739)
  t537 = extract<15:8>(v4739)
  t538 = extract<63:56>(v4803)
  t539 = extract<55:48>(v4803)
  t540 = extract<47:40>(v4803)
  t541 = extract<39:32>(v4803)
  t542 = extract<31:24>(v4803)
  t543 = extract<23:16>(v4803)
  t544 = extract<15:8>(v4803)
  t545 = extract<31:0>(v4871)
  t546 = (v4873 & 0x7fffff)
  t547 = extract<31:0>((0x10 + v4871))
  t548 = (v4886 & 0x7fffff)
  t549 = extract<63:56>(v4871)
  t550 = extract<55:48>(v4871)
  t551 = extract<47:40>(v4871)
  t552 = extract<39:32>(v4871)
  t553 = extract<31:24>(v4871)
  t554 = extract<23:16>(v4871)
  t555 = extract<15:8>(v4871)
  t556 = extract<31:0>(v4912)
  t557 = (v4919 & 0x7fffff)
  t558 = (v4889 - v4878)
  t559 = (extract<31:0>(v4912) + zext<?>(v4932))
  t560 = (v4938 & 0x7fffff)
  t561 = (v4963 - v4922)
  t562 = (extract<31:0>(v4973) + zext<?>(v4982))
  t563 = zext<?>(v4813)
  t564 = extract<31:0>(v5103)
  t565 = (v5105 & 0x7fffff)
  t566 = extract<31:0>((0x10 + v5103))
  t567 = (v5118 & 0x7fffff)
  t568 = extract<63:56>(v5103)
  t569 = extract<55:48>(v5103)
  t570 = extract<47:40>(v5103)
  t571 = extract<39:32>(v5103)
  t572 = extract<31:24>(v5103)
  t573 = extract<23:16>(v5103)
  t574 = extract<15:8>(v5103)
  t575 = extract<31:0>(v5144)
  t576 = (v5151 & 0x7fffff)
  t577 = (v5121 - v5110)
  t578 = (extract<31:0>(v5144) + zext<?>(v5164))
  t579 = (v5170 & 0x7fffff)
  t580 = (v5195 - v5154)
  t581 = (extract<31:0>(v5205) + zext<?>(v5214))
  t582 = extract<31:0>(v5263)
  t583 = extract<31:0>(v5273)
  t584 = ((((v4813 >> 0x3) + 0x4) & 0x7) - ((v4813 >> 0x3) & 0x7))
  t585 = ((((v4813 & 0x7) | (((v4813 >> 0x3) + 0x4) << 0x3)) & 0x3f) | ((((v4813 >> 0x6) - zext<?>(v5346)) + zext<?>(v5358)) << 0x6))
  t586 = ((v6661 == 0) ? 0x1 : 0x0)
  t587 = (extract<31:0>(v6665) & 0x1)
  t588 = extract<63:56>(v6712)
  t589 = extract<55:48>(v6712)
  t590 = extract<47:40>(v6712)
  t591 = extract<39:32>(v6712)
  t592 = extract<31:24>(v6711)
  t593 = extract<23:16>(v6711)
  t594 = extract<15:8>(v6711)
  t595 = ((v7112 == 0) ? 0x1 : 0x0)
  t596 = extract<63:56>(v7193)
  t597 = extract<55:48>(v7193)
  t598 = extract<47:40>(v7193)
  t599 = extract<39:32>(v7193)
  t600 = extract<31:24>(v7193)
  t601 = extract<23:16>(v7193)
  t602 = extract<15:8>(v7193)
  t603 = extract<63:56>(v7439)
  t604 = extract<55:48>(v7439)
  t605 = extract<47:40>(v7439)
  t606 = extract<39:32>(v7439)
  t607 = extract<31:24>(v7439)
  t608 = extract<23:16>(v7439)
  t609 = extract<15:8>(v7439)
  t610 = extract<63:56>(v7601)
  t611 = extract<55:48>(v7601)
  t612 = extract<47:40>(v7601)
  t613 = extract<39:32>(v7601)
  t614 = extract<31:24>(v7601)
  t615 = extract<23:16>(v7601)
  t616 = extract<15:8>(v7601)
  t617 = extract<63:56>(v7640)
  t618 = extract<55:48>(v7640)
  t619 = extract<47:40>(v7640)
  t620 = extract<39:32>(v7640)
  t621 = extract<31:24>(v7640)
  t622 = extract<23:16>(v7640)
  t623 = extract<15:8>(v7640)
  t624 = (0x1fffff & extract<31:0>(v7661))
  t625 = extract<31:0>(v7507)
  t626 = extract<31:0>(v7661)
  t627 = extract<63:56>((v7601 & v7700))
  t628 = extract<55:48>((v7601 & v7700))
  t629 = extract<47:40>((v7601 & v7700))
  t630 = extract<39:32>((v7601 & v7700))
  t631 = extract<31:24>((v7601 & v7700))
  t632 = extract<23:16>((v7601 & v7700))
  t633 = extract<15:8>((v7601 & v7700))
  t634 = (v7693 >> 0x15)
  t635 = (extract<31:0>(v7747) + zext<?>(v7943))
  t636 = (v7939 - v7962)
  t637 = (v7949 - zext<?>(v7971))
  t638 = (v4182 << 0x1)
  t639 = (v8018 ^ v4182)
  t640 = (v8042 >> 0x1d)
  t641 = (v8069 ^ v8042)
  t642 = (v8077 << 0x11)
  t643 = (v8123 ^ v8077)
  t644 = extract<63:56>(v8164)
  t645 = extract<55:48>(v8164)
  t646 = extract<47:40>(v8164)
  t647 = extract<39:32>(v8164)
  t648 = extract<31:24>(v8164)
  t649 = extract<23:16>(v8164)
  t650 = extract<15:8>(v8164)
  t651 = extract<63:56>(v8160)
  t652 = extract<55:48>(v8160)
  t653 = extract<47:40>(v8160)
  t654 = extract<39:32>(v8160)
  t655 = extract<31:24>(v8160)
  t656 = extract<23:16>(v8160)
  t657 = extract<15:8>(v8160)
  t658 = extract<63:56>(v8035)
  t659 = extract<55:48>(v8035)
  t660 = extract<47:40>(v8035)
  t661 = extract<39:32>(v8035)
  t662 = extract<31:24>(v8035)
  t663 = extract<23:16>(v8035)
  t664 = extract<15:8>(v8035)
  t665 = extract<63:56>(v8423)
  t666 = extract<55:48>(v8423)
  t667 = extract<47:40>(v8423)
  t668 = extract<39:32>(v8423)
  t669 = extract<31:24>(v8423)
  t670 = extract<23:16>(v8423)
  t671 = extract<15:8>(v8423)
  t672 = extract<31:0>(v8496)
  t673 = (v8498 & 0x351349)
  t674 = (v8501 + v8501)
  t675 = extract<31:0>((v8496 + v8518))
  t676 = (v8520 & 0x7fffff)
  t677 = -(v8509)
  t678 = (v8533 + extract<31:0>(v8496))
  t679 = (v8542 + 0x751349)
  t680 = (v8551 & 0x7fffff)
  t681 = (extract<31:0>(v8581) & 0x4b8a83)
  t682 = (v8525 - 0x751349)
  t683 = (v8560 - v8525)
  t684 = (extract<31:0>(v8572) + extract<31:0>(v8611))
  t685 = extract<31:0>((v8631 + v8639))
  t686 = (v8641 & 0x7fffff)
  t687 = (v8641 - v8588)
  t688 = (v8654 - extract<31:0>(v8628))
  t689 = (v8663 & 0x7fffff)
  t690 = (extract<31:0>(v8705) & 0x18a81)
  t691 = (v8630 & 0x7fffff)
  t692 = (extract<31:0>(v8734) & extract<31:0>(v8611))
  t693 = (v8646 - 0x65c541)
  t694 = (extract<31:0>(v8761) | v8736)
  t695 = (v8588 + extract<31:0>(v8628))
  t696 = -(v8771)
  t697 = (v8780 & 0x7fffff)
  t698 = (extract<31:0>(v8803) & extract<31:0>(v8628))
  t699 = (v8674 - v8646)
  t700 = extract<63:56>(v8830)
  t701 = extract<55:48>(v8830)
  t702 = extract<47:40>(v8830)
  t703 = extract<39:32>(v8830)
  t704 = extract<31:24>(v8830)
  t705 = extract<23:16>(v8830)
  t706 = extract<15:8>(v8830)
  t707 = extract<63:56>(v8405)
  t708 = extract<55:48>(v8405)
  t709 = extract<47:40>(v8405)
  t710 = extract<39:32>(v8405)
  t711 = extract<31:24>(v8405)
  t712 = extract<23:16>(v8405)
  t713 = extract<15:8>(v8405)
  t714 = (extract<31:0>(v8854) | v8805)
  t715 = (v8856 + v8712)
  t716 = (v8763 + extract<31:0>(v8698))
  t717 = (v8873 - v8864)
  t718 = (v8882 + 0x2c540)
  t719 = extract<63:56>(v9007)
  t720 = extract<55:48>(v9007)
  t721 = extract<47:40>(v9007)
  t722 = extract<39:32>(v9007)
  t723 = extract<31:24>(v9007)
  t724 = extract<23:16>(v9007)
  t725 = extract<15:8>(v9007)
  t726 = ((((v7112 == 0) ? 0x1 : 0x0) | 0x1) & 0xe5)
  t727 = zext<?>(v9067)
  t728 = extract<63:56>(v9075)
  t729 = extract<55:48>(v9075)
  t730 = extract<47:40>(v9075)
  t731 = extract<39:32>(v9075)
  t732 = extract<31:24>(v9068)
  t733 = extract<23:16>(v9068)
  t734 = extract<15:8>(v9068)
  t735 = extract<63:56>(v9146)
  t736 = extract<55:48>(v9146)
  t737 = extract<47:40>(v9146)
  t738 = extract<39:32>(v9146)
  t739 = extract<31:24>(v9146)
  t740 = extract<23:16>(v9146)
  t741 = extract<15:8>(v9146)
  t742 = extract<63:56>(v9251)
  t743 = extract<55:48>(v9251)
  t744 = extract<47:40>(v9251)
  t745 = extract<39:32>(v9251)
  t746 = extract<31:24>(v9251)
  t747 = extract<23:16>(v9251)
  t748 = extract<15:8>(v9251)
  t749 = extract<63:56>(v9282)
  t750 = extract<55:48>(v9282)
  t751 = extract<47:40>(v9282)
  t752 = extract<39:32>(v9282)
  t753 = extract<63:56>(v9304)
  t754 = extract<55:48>(v9304)
  t755 = extract<47:40>(v9304)
  t756 = extract<39:32>(v9304)
  t757 = extract<31:24>(v9304)
  t758 = extract<23:16>(v9304)
  t759 = extract<15:8>(v9304)
  t760 = (((v6661 == 0) ? 0x1 : 0x0) & 0xe4)
  t761 = zext<?>(v9387)
  t762 = extract<31:0>(v9406)
  t763 = (v9413 | 0x3)
  t764 = -(v9416)
  t765 = (extract<31:0>(v9406) + v9424)
  t766 = (v9433 + 0x3)
  t767 = extract<63:56>(v9523)
  t768 = extract<55:48>(v9523)
  t769 = extract<47:40>(v9523)
  t770 = extract<39:32>(v9523)
  t771 = extract<31:24>(v9523)
  t772 = extract<23:16>(v9523)
  t773 = extract<15:8>(v9523)
  t774 = (extract<31:0>(v3252) * 0xfda149c1)
  t775 = zext<?>(v9644)
  t776 = extract<63:56>(v9690)
  t777 = extract<55:48>(v9690)
  t778 = extract<47:40>(v9690)
  t779 = extract<39:32>(v9690)
  t780 = extract<31:24>(v9690)
  t781 = extract<23:16>(v9690)
  t782 = extract<15:8>(v9690)
  t783 = extract<63:56>(v9755)
  t784 = extract<55:48>(v9755)
  t785 = extract<47:40>(v9755)
  t786 = extract<39:32>(v9755)
  t787 = extract<31:24>(v9755)
  t788 = extract<23:16>(v9755)
  t789 = extract<15:8>(v9755)
  t790 = (extract<31:0>(v9883) & 0x2a8491)
  t791 = (v9867 - v9860)
  t792 = (extract<31:0>(v9876) + zext<?>(v9900))
  t793 = (v9867 - v9915)
  t794 = (v9906 - (v9890 + zext<?>(v9924)))
  t795 = extract<63:56>(v9809)
  t796 = extract<55:48>(v9809)
  t797 = extract<47:40>(v9809)
  t798 = extract<39:32>(v9809)
  t799 = extract<31:24>(v9809)
  t800 = extract<23:16>(v9809)
  t801 = extract<15:8>(v9809)
  t802 = (v9930 + 0x154248)
  t803 = extract<63:56>(v10041)
  t804 = extract<55:48>(v10041)
  t805 = extract<47:40>(v10041)
  t806 = extract<39:32>(v10041)
  t807 = extract<31:24>(v10041)
  t808 = extract<23:16>(v10041)
  t809 = extract<15:8>(v10041)
  t810 = extract<63:56>(v10078)
  t811 = extract<55:48>(v10078)
  t812 = extract<47:40>(v10078)
  t813 = extract<39:32>(v10078)
  t814 = extract<31:24>(v10078)
  t815 = extract<23:16>(v10078)
  t816 = extract<15:8>(v10078)
  t817 = extract<63:56>(v10162)
  t818 = extract<55:48>(v10162)
  t819 = extract<47:40>(v10162)
  t820 = extract<39:32>(v10162)
  t821 = extract<31:24>(v10162)
  t822 = extract<23:16>(v10162)
  t823 = extract<15:8>(v10162)
  t824 = extract<63:56>(v10317)
  t825 = extract<55:48>(v10317)
  t826 = extract<47:40>(v10317)
  t827 = extract<39:32>(v10317)
  t828 = extract<31:24>(v10317)
  t829 = extract<23:16>(v10317)
  t830 = extract<15:8>(v10317)
  t831 = extract<7:0>(v10646)
  t832 = (0x2 * extract<7:0>(v10646))
  t833 = (0x3 * extract<7:0>(v10646))
  t834 = (0x4 * extract<7:0>(v10646))
  t835 = (0x5 * extract<7:0>(v10646))
  t836 = (0x6 * extract<7:0>(v10646))
  t837 = (0x7 * extract<7:0>(v10646))
  t838 = (0x8 * extract<7:0>(v10646))
  t839 = (0x9 * extract<7:0>(v10646))
  t840 = (0xa * extract<7:0>(v10646))
  t841 = (0xb * extract<7:0>(v10646))
  t842 = (0xc * extract<7:0>(v10646))
  t843 = (0xd * extract<7:0>(v10646))
  t844 = (0xe * extract<7:0>(v10646))
  t845 = (0xf * extract<7:0>(v10646))
  t846 = (0x10 * extract<7:0>(v10646))
  t847 = (0x11 * extract<7:0>(v10646))
  t848 = (0x12 * extract<7:0>(v10646))
  t849 = (0x13 * extract<7:0>(v10646))
  t850 = (0x14 * extract<7:0>(v10646))
  t851 = (0x15 * extract<7:0>(v10646))
  t852 = (0x16 * extract<7:0>(v10646))
  t853 = (0x17 * extract<7:0>(v10646))
  t854 = (0x18 * extract<7:0>(v10646))
  t855 = (0x19 * extract<7:0>(v10646))
  t856 = (0x1a * extract<7:0>(v10646))
  t857 = (0x1b * extract<7:0>(v10646))
  t858 = (0x1c * extract<7:0>(v10646))
  t859 = (0x1d * extract<7:0>(v10646))
  t860 = (0x1e * extract<7:0>(v10646))
  t861 = (0x1f * extract<7:0>(v10646))
  t862 = (0x20 * extract<7:0>(v10646))
  t863 = (0x21 * extract<7:0>(v10646))
  t864 = (0x22 * extract<7:0>(v10646))
  t865 = (0x23 * extract<7:0>(v10646))
  t866 = (0x24 * extract<7:0>(v10646))
  t867 = (0x25 * extract<7:0>(v10646))
  t868 = (0x26 * extract<7:0>(v10646))
  t869 = (0x27 * extract<7:0>(v10646))
  t870 = (0x28 * extract<7:0>(v10646))
  t871 = (0x29 * extract<7:0>(v10646))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141906fbc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e99656: mov rbp, rsp
    rbp = v2770;

    // 0x140e99660: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x140e99668: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x140e99693: mov rdx, rcx
    rdx = v2827;

    // 0x140e996a1: mov rcx, r11
    rcx = v2792;

    // 0x140e996b7: mov r10, rcx
    r10 = v2846;

    // 0x140e996cb: imul rcx, rdx
    rcx = v2886;

    // 0x140e996dc: setb dil
    rdi = t1;

    // 0x140e996f6: mov rsi, rdx
    rsi = v2931;

    // 0x140e9971d: mov r8, rsi
    r8 = v2933;

    // 0x140e99720: add rax, rcx
    rax = v2894;

    // 0x140e9976c: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x140e9977b: mov r13, r8
    r13 = v2974;

    // 0x140e99782: add rcx, rsi
    rcx = v3062;

    // 0x140e99797: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x140e997ac: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x140e997b5: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x140e997c4: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x140e997d3: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x140e997e2: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x140e997ee: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x140e997fd: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x140e9980c: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x140e9981b: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x140e9982a: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x140e99836: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x140e99845: mov r9, qword ptr [r12 + 0x30]
    r9 = v2050;

    // 0x140e9984e: mov rsi, r11
    rsi = v2792;

    // 0x140e99851: mov rax, r11
    rax = v2792;

    // 0x140e99882: mov r8, rcx
    r8 = v3344;

    // 0x140e998a0: mov rdx, r10
    rdx = v3374;

    // 0x140e998a6: mov rcx, rdx
    rcx = v3378;

    // 0x140e998a9: mov r11, rdx
    r11 = v3378;

    // 0x140e998c0: mov ecx, edi
    rcx = t2;

    // 0x140e998c2: or cl, bl
    rcx = t3;

    // 0x140e998c7: imul rdx, rcx
    rdx = v3411;

    // 0x140e998ce: mov rdi, rsi
    rdi = v3291;

    // 0x140e998fa: mov rdx, r11
    rdx = v3388;

    // 0x140e9990d: imul rsi, rcx
    rsi = v3500;

    // 0x140e99939: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2846;

    // 0x140e99961: sub rax, rcx
    rax = v3585;

    // 0x140e99971: add rcx, r10
    rcx = v3374;

    // 0x140e9997c: add r9, r8
    r9 = t4;

    // 0x140e999a9: mov r11, rax
    r11 = v3623;

    // 0x140e999ac: mov r13, rax
    r13 = v3623;

    // 0x140e999ba: mov rdx, rcx
    rdx = v3646;

    // 0x140e999ea: or r8, r9
    r8 = v3752;

    // 0x140e999f4: mov r9, rcx
    r9 = v3646;

    // 0x140e99a2e: mov r13, r10
    r13 = v3374;

    // 0x140e99a34: add r8, r12
    r8 = v3870;

    // 0x140e99a44: mov r10, qword ptr [rbp - 0x10]
    r10 = v2846;

    // 0x140e99a71: sub rax, r11
    rax = v3939;

    // 0x140e99a85: mov r10, r13
    r10 = v3868;

    // 0x140e99a8c: add r11, r13
    r11 = v3868;

    // 0x140e99a93: mov r13, rbx
    r13 = v3001;

    // 0x140e99aa5: mov r14, r11
    r14 = v3987;

    // 0x140e99aa8: mov r12, r11
    r12 = v3987;

    // 0x140e99acb: or rax, rdx
    rax = v4057;

    // 0x140e99ace: mov rdx, r12
    rdx = v4002;

    // 0x140e99b09: add rax, rcx
    rax = v4166;

    // 0x140e99b0c: imul r11d, dword ptr [rbp - 0x30], 0x4c686ba3
    r11 = t5;

    // 0x140e99b1a: lea ecx, [r8 + r11]
    rcx = t5;

    // 0x140e99b1e: mov esi, ecx
    rsi = t5;

    // 0x140e99b20: sub ecx, edx
    rcx = t5;

    // 0x140e99b22: sub ecx, edx
    rcx = t5;

    // 0x140e99b29: mov r9d, r11d
    r9 = t5;

    // 0x140e99b33: and r9d, edi
    r9 = t6;

    // 0x140e99b36: and esi, edi
    rsi = t7;

    // 0x140e99b38: and ecx, edi
    rcx = t8;

    // 0x140e99b42: shr r11d, 0x12
    r11 = t9;

    // 0x140e99b52: adc r11w, r8w
    r11 = t10;

    // 0x140e99b56: sub r11d, edx
    r11 = t11;

    // 0x140e99b59: shl r11d, 0x12
    r11 = t12;

    // 0x140e99b5d: or r11d, ecx
    r11 = t13;

    // 0x140e99b67: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3291;

    // 0x140e99b7e: mov r15, rdx
    r15 = v4342;

    // 0x140e99bab: mov rdi, rcx
    rdi = v4392;

    // 0x140e99bae: mov rdx, rcx
    rdx = v4392;

    // 0x140e99bb1: xor rdi, r9
    rdi = v4396;

    // 0x140e99bb8: mov rcx, rdi
    rcx = v4409;

    // 0x140e99bbf: mov rsi, rdi
    rsi = v4409;

    // 0x140e99bd6: mov r14, rdx
    r14 = v4400;

    // 0x140e99bd9: xor r14, rdi
    r14 = v4445;

    // 0x140e99be0: mov rcx, r14
    rcx = v4456;

    // 0x140e99be7: mov rbx, r14
    rbx = v4456;

    // 0x140e99c09: mov r9, rdx
    r9 = v4400;

    // 0x140e99c10: xor r9, rdi
    r9 = v4507;

    // 0x140e99c17: mov rcx, r9
    rcx = v4529;

    // 0x140e99c1e: mov r14, r9
    r14 = v4529;

    // 0x140e99c50: mov rsi, r12
    rsi = v4338;

    // 0x140e99c6a: mov r14, rdx
    r14 = v4400;

    // 0x140e99c6d: xor r14, rdi
    r14 = v4631;

    // 0x140e99c74: mov rcx, r14
    rcx = v4642;

    // 0x140e99c7b: mov r12, r14
    r12 = v4642;

    // 0x140e99caf: mov rdi, rax
    rdi = v4710;

    // 0x140e99cb2: add r8, rsi
    r8 = v4607;

    // 0x140e99cb5: mov rax, r8
    rax = v4723;

    // 0x140e99cc6: imul rcx, qword ptr [rbp - 0xc0]
    rcx = t14;

    // 0x140e99cdc: mov r14, qword ptr [rbp - 0x48]
    r14 = v2794;

    // 0x140e99cf7: mov r15, rdi
    r15 = v4721;

    // 0x140e99cfa: add rax, rsi
    rax = v4607;

    // 0x140e99cfd: mov rcx, rax
    rcx = v4789;

    // 0x140e99d04: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3239;

    // 0x140e99d1c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2846;

    // 0x140e99d30: mov r12, qword ptr [rbp - 0x18]
    r12 = v2974;

    // 0x140e99d38: sub r8, rdi
    r8 = v4723;

    // 0x140e99d3b: add rdi, r10
    rdi = v3969;

    // 0x140e99d42: mov r9, qword ptr [r8 + rdi]
    r9 = v4803;

    // 0x140e99d46: mov edi, r9d
    rdi = t15;

    // 0x140e99d4f: and edi, r11d
    rdi = t16;

    // 0x140e99d52: lea ecx, [r9 + 0x10]
    rcx = t17;

    // 0x140e99d56: and ecx, r11d
    rcx = t18;

    // 0x140e99d59: mov r8, r9
    r8 = v4871;

    // 0x140e99d5c: mov rbx, r9
    rbx = v4871;

    // 0x140e99d66: shr r8, 0x17
    r8 = t19;

    // 0x140e99d6a: mov r9d, r8d
    r9 = t20;

    // 0x140e99d6d: and r9d, r11d
    r9 = t21;

    // 0x140e99d72: adc r8d, 0
    r8 = t22;

    // 0x140e99d76: mov edi, r8d
    rdi = t22;

    // 0x140e99d79: shl r8, 0x17
    r8 = t23;

    // 0x140e99d7d: or rcx, r8
    rcx = t24;

    // 0x140e99d80: and edi, r11d
    rdi = t25;

    // 0x140e99d83: mov r8, rbx
    r8 = v4899;

    // 0x140e99d86: shr r8, 0x2e
    r8 = t26;

    // 0x140e99d8d: adc r8d, 0
    r8 = t27;

    // 0x140e99d91: shl r8, 0x2e
    r8 = t28;

    // 0x140e99d9f: and rcx, r11
    rcx = t29;

    // 0x140e99da9: sub rcx, rdi
    rcx = t30;

    // 0x140e99dac: add rcx, r8
    rcx = t31;

    // 0x140e99dd0: add rcx, rsi
    rcx = v4607;

    // 0x140e99dd7: mov rdx, r10
    rdx = v3969;

    // 0x140e99dda: movzx ecx, byte ptr [rcx + r10]
    rcx = t32;

    // 0x140e99de3: sub rax, r8
    rax = v4789;

    // 0x140e99de6: add r8, r10
    r8 = v3969;

    // 0x140e99ded: mov r9, qword ptr [rax + r8]
    r9 = v4803;

    // 0x140e99df1: mov edi, r9d
    rdi = t33;

    // 0x140e99df9: and edi, ebx
    rdi = t34;

    // 0x140e99dfb: lea eax, [r9 + 0x10]
    rax = t35;

    // 0x140e99dff: and eax, ebx
    rax = t36;

    // 0x140e99e01: mov r8, r9
    r8 = v5103;

    // 0x140e99e04: mov r14, r9
    r14 = v5103;

    // 0x140e99e0e: shr r8, 0x17
    r8 = t37;

    // 0x140e99e12: mov r9d, r8d
    r9 = t38;

    // 0x140e99e15: and r9d, ebx
    r9 = t39;

    // 0x140e99e1a: adc r8d, 0
    r8 = t40;

    // 0x140e99e1e: mov edi, r8d
    rdi = t40;

    // 0x140e99e21: shl r8, 0x17
    r8 = t41;

    // 0x140e99e25: or rax, r8
    rax = t42;

    // 0x140e99e28: and edi, ebx
    rdi = t43;

    // 0x140e99e2a: mov r8, r14
    r8 = v5131;

    // 0x140e99e2d: shr r8, 0x2e
    r8 = t44;

    // 0x140e99e34: adc r8d, 0
    r8 = t45;

    // 0x140e99e38: shl r8, 0x2e
    r8 = t46;

    // 0x140e99e3c: and rax, r11
    rax = t47;

    // 0x140e99e46: sub rax, r14
    rax = t48;

    // 0x140e99e49: add rax, r8
    rax = t49;

    // 0x140e99e4c: mov edi, ecx
    rdi = t32;

    // 0x140e99e4e: shr dil, 3
    rdi = t50;

    // 0x140e99e52: mov r8d, edi
    r8 = t51;

    // 0x140e99e55: add dil, 4
    rdi = t52;

    // 0x140e99e59: mov r9d, edi
    r9 = t53;

    // 0x140e99e5c: shl dil, 3
    rdi = t54;

    // 0x140e99e60: mov r11d, ecx
    r11 = t32;

    // 0x140e99e63: and r11b, 7
    r11 = t55;

    // 0x140e99e67: or r11b, dil
    r11 = t56;

    // 0x140e99e6e: add rax, rsi
    rax = v4607;

    // 0x140e99e75: and r8b, 7
    r8 = t57;

    // 0x140e99e79: and r9b, 7
    r9 = t58;

    // 0x140e99e7d: mov edi, ecx
    rdi = t32;

    // 0x140e99e7f: shr dil, 6
    rdi = t59;

    // 0x140e99e87: sbb dil, 0
    rdi = t60;

    // 0x140e99e8e: adc dil, 0
    rdi = t61;

    // 0x140e99e92: shl dil, 6
    rdi = t62;

    // 0x140e99e96: and r11b, 0x3f
    r11 = t63;

    // 0x140e99e9a: or r11b, dil
    r11 = t64;

    // 0x140e99eaf: mov r10, qword ptr [rbp - 0x48]
    r10 = v2794;

    // 0x140e99eb6: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2846;

    // 0x140e99eca: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3161;

    // 0x140e99ed1: mov rax, r9
    rax = v5432;

    // 0x140e99ef4: mov r11, r12
    r11 = v4845;

    // 0x140e99efb: mov rdi, rsi
    rdi = v4607;

    // 0x140e99efe: sub rdi, rcx
    rdi = v5477;

    // 0x140e99f05: add r8, rdi
    r8 = v5479;

    // 0x140e99f08: add rcx, rdx
    rcx = v5074;

    // 0x140e99f0f: mov rcx, qword ptr [r8 + rcx]
    rcx = t65;

    // 0x140e99f2a: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3148;

    // 0x140e99f31: sub rdi, rdx
    rdi = t66;

    // 0x140e99f34: mov r12, qword ptr [rbp - 0x38]
    r12 = v2827;

    // 0x140e99f38: imul rdi, r12
    rdi = v5543;

    // 0x140e99f3c: sub rcx, rdi
    rcx = t67;

    // 0x140e99f49: add r8, rcx
    r8 = t68;

    // 0x140e99f4c: add rdx, rdi
    rdx = t69;

    // 0x140e99f4f: sub rsi, rdi
    rsi = t70;

    // 0x140e99f73: mov rdi, r15
    rdi = v4787;

    // 0x140e99f7a: add rax, rsi
    rax = v5583;

    // 0x140e99f81: mov rbx, r11
    rbx = v5471;

    // 0x140e99f84: add rdx, r8
    rdx = v5575;

    // 0x140e99f87: sub rax, r8
    rax = v5635;

    // 0x140e99fb3: mov r15, r10
    r15 = v5403;

    // 0x140e99ff1: mov r10, qword ptr [rbp - 0x40]
    r10 = v3378;

    // 0x140e99ffb: imul rax, r12
    rax = v5712;

    // 0x140e9a003: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3291;

    // 0x140e9a00d: add rcx, rsi
    rcx = v5793;

    // 0x140e9a019: mov rax, r10
    rax = v5809;

    // 0x140e9a020: sub rcx, rax
    rcx = v5801;

    // 0x140e9a023: add r11, rax
    r11 = v5825;

    // 0x140e9a02a: add r11, rcx
    r11 = v5847;

    // 0x140e9a045: mov rsi, r8
    rsi = v5669;

    // 0x140e9a068: imul rdi, r12
    rdi = v5901;

    // 0x140e9a090: add rcx, rax
    rcx = v5966;

    // 0x140e9a0a4: mov r14, qword ptr [rbp - 0x78]
    r14 = v3187;

    // 0x140e9a0a8: mov rsi, r14
    rsi = v5991;

    // 0x140e9a0ab: xor rsi, rax
    rsi = v5989;

    // 0x140e9a0b2: mov rcx, rsi
    rcx = v6002;

    // 0x140e9a0b9: mov r10, rsi
    r10 = v6002;

    // 0x140e9a0cd: mov r8, r14
    r8 = v5991;

    // 0x140e9a0d0: xor r8, rdi
    r8 = v6031;

    // 0x140e9a0d7: mov rcx, r8
    rcx = v6042;

    // 0x140e9a0de: mov r9, r8
    r9 = v6042;

    // 0x140e9a110: mov rdi, r14
    rdi = v5991;

    // 0x140e9a113: xor rdi, rax
    rdi = v6110;

    // 0x140e9a11a: mov rcx, rdi
    rcx = v6121;

    // 0x140e9a121: mov r8, rdi
    r8 = v6121;

    // 0x140e9a14c: mov r8, r14
    r8 = v5991;

    // 0x140e9a14f: xor r8, rax
    r8 = v6177;

    // 0x140e9a156: mov rcx, r8
    rcx = v6188;

    // 0x140e9a15d: mov r9, r8
    r9 = v6188;

    // 0x140e9a190: mov r8, r14
    r8 = v5991;

    // 0x140e9a193: xor r8, rdi
    r8 = v6260;

    // 0x140e9a19a: mov rcx, r8
    rcx = v6271;

    // 0x140e9a1a1: mov r9, r8
    r9 = v6271;

    // 0x140e9a1da: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3135;

    // 0x140e9a1de: mov r8, rdx
    r8 = v6352;

    // 0x140e9a1e1: xor r8, rax
    r8 = t71;

    // 0x140e9a1e4: imul r8, rax
    r8 = t72;

    // 0x140e9a1e8: mov rcx, r8
    rcx = v6363;

    // 0x140e9a1eb: shr rcx, 0x3c
    rcx = t73;

    // 0x140e9a1ef: mov r10, r8
    r10 = v6363;

    // 0x140e9a1f2: shr r10, 0x20
    r10 = t74;

    // 0x140e9a1f6: shr r10, cl
    r10 = t75;

    // 0x140e9a203: mov r9, rdx
    r9 = v6352;

    // 0x140e9a206: xor r9, rdi
    r9 = t76;

    // 0x140e9a209: imul r9, rdi
    r9 = t77;

    // 0x140e9a20d: mov rcx, r9
    rcx = v6403;

    // 0x140e9a210: shr rcx, 0x3c
    rcx = t78;

    // 0x140e9a214: mov r11, r9
    r11 = v6403;

    // 0x140e9a217: shr r11, 0x20
    r11 = t79;

    // 0x140e9a21b: shr r11, cl
    r11 = t80;

    // 0x140e9a21e: xor r10, r8
    r10 = t81;

    // 0x140e9a221: imul r10, rax
    r10 = t82;

    // 0x140e9a225: xor r11, r9
    r11 = t83;

    // 0x140e9a228: imul r11, rdi
    r11 = t84;

    // 0x140e9a22c: xor r11, r10
    r11 = t85;

    // 0x140e9a239: xor rax, r11
    rax = t86;

    // 0x140e9a246: mov r8, rdx
    r8 = v6352;

    // 0x140e9a249: xor r8, rdi
    r8 = t87;

    // 0x140e9a24c: imul r8, rdi
    r8 = t88;

    // 0x140e9a250: mov rcx, r8
    rcx = v6481;

    // 0x140e9a253: shr rcx, 0x3c
    rcx = t89;

    // 0x140e9a257: mov r9, r8
    r9 = v6481;

    // 0x140e9a25a: shr r9, 0x20
    r9 = t90;

    // 0x140e9a25e: shr r9, cl
    r9 = t91;

    // 0x140e9a261: xor r9, r8
    r9 = t92;

    // 0x140e9a264: imul r9, rdi
    r9 = t93;

    // 0x140e9a268: xor r9, r10
    r9 = t94;

    // 0x140e9a275: xor r8, r9
    r8 = t95;

    // 0x140e9a282: mov r9, rdx
    r9 = v6352;

    // 0x140e9a285: xor r9, rdi
    r9 = t96;

    // 0x140e9a288: imul r9, rdi
    r9 = t97;

    // 0x140e9a28c: mov rcx, r9
    rcx = v6548;

    // 0x140e9a28f: shr rcx, 0x3c
    rcx = t98;

    // 0x140e9a293: mov r11, r9
    r11 = v6548;

    // 0x140e9a296: shr r11, 0x20
    r11 = t99;

    // 0x140e9a29a: shr r11, cl
    r11 = t100;

    // 0x140e9a29d: or r8, rax
    r8 = t101;

    // 0x140e9a2a0: xor r11, r9
    r11 = t102;

    // 0x140e9a2a3: imul r11, rdi
    r11 = t103;

    // 0x140e9a2a7: xor r11, r10
    r11 = t104;

    // 0x140e9a2b4: xor rcx, r11
    rcx = t105;

    // 0x140e9a2d2: sub rax, rsi
    rax = v6635;

    // 0x140e9a2d5: imul rax, rdi
    rax = v6637;

    // 0x140e9a2db: or rcx, r8
    rcx = t106;

    // 0x140e9a2de: sete dil
    rdi = t107;

    // 0x140e9a2e2: mov r11, rdi
    r11 = v6663;

    // 0x140e9a2f3: mov r8, rdx
    r8 = v6352;

    // 0x140e9a2f6: xor r8, rdi
    r8 = t108;

    // 0x140e9a2f9: imul r8, rdi
    r8 = t109;

    // 0x140e9a2fd: mov rcx, r8
    rcx = v6682;

    // 0x140e9a300: shr rcx, 0x3c
    rcx = t110;

    // 0x140e9a304: mov r9, r8
    r9 = v6682;

    // 0x140e9a307: shr r9, 0x20
    r9 = t111;

    // 0x140e9a30b: shr r9, cl
    r9 = t112;

    // 0x140e9a30e: and r11d, r12d
    r11 = t113;

    // 0x140e9a315: xor r9, r8
    r9 = t114;

    // 0x140e9a318: imul r9, rdi
    r9 = t115;

    // 0x140e9a31c: xor r9, r10
    r9 = t116;

    // 0x140e9a31f: add rax, rsi
    rax = v6645;

    // 0x140e9a322: sub r9, rax
    r9 = t117;

    // 0x140e9a32f: add rsi, r9
    rsi = t118;

    // 0x140e9a33c: mov r9, rdx
    r9 = v6352;

    // 0x140e9a33f: xor r9, rdi
    r9 = t119;

    // 0x140e9a342: imul r9, rdi
    r9 = t120;

    // 0x140e9a346: mov rcx, r9
    rcx = v6785;

    // 0x140e9a349: shr rcx, 0x3c
    rcx = t121;

    // 0x140e9a34d: mov r8, r9
    r8 = v6785;

    // 0x140e9a350: shr r8, 0x20
    r8 = t122;

    // 0x140e9a354: shr r8, cl
    r8 = t123;

    // 0x140e9a357: imul rsi, r11
    rsi = t124;

    // 0x140e9a35b: add rsi, rax
    rsi = t125;

    // 0x140e9a35e: xor r8, r9
    r8 = t126;

    // 0x140e9a361: imul r8, rdi
    r8 = t127;

    // 0x140e9a36f: mov rdi, rdx
    rdi = v6352;

    // 0x140e9a372: xor rdi, rax
    rdi = t128;

    // 0x140e9a375: imul rdi, rax
    rdi = t129;

    // 0x140e9a379: mov rcx, rdi
    rcx = v6848;

    // 0x140e9a37c: shr rcx, 0x3c
    rcx = t130;

    // 0x140e9a380: mov r11, rdi
    r11 = v6848;

    // 0x140e9a383: shr r11, 0x20
    r11 = t131;

    // 0x140e9a387: shr r11, cl
    r11 = t132;

    // 0x140e9a38a: xor r11, rdi
    r11 = t133;

    // 0x140e9a38d: imul r11, rax
    r11 = t134;

    // 0x140e9a391: xor r8, r11
    r8 = t135;

    // 0x140e9a39e: mov rdi, rdx
    rdi = v6352;

    // 0x140e9a3a1: xor rdi, rax
    rdi = t136;

    // 0x140e9a3a4: imul rdi, rax
    rdi = t137;

    // 0x140e9a3a8: mov rcx, rdi
    rcx = v6906;

    // 0x140e9a3ab: shr rcx, 0x3c
    rcx = t138;

    // 0x140e9a3af: mov r9, rdi
    r9 = v6906;

    // 0x140e9a3b2: shr r9, 0x20
    r9 = t139;

    // 0x140e9a3b6: shr r9, cl
    r9 = t140;

    // 0x140e9a3c3: xor rcx, r8
    rcx = t141;

    // 0x140e9a3c6: xor r9, rdi
    r9 = t142;

    // 0x140e9a3c9: imul r9, rax
    r9 = t143;

    // 0x140e9a3cd: xor r9, r11
    r9 = t144;

    // 0x140e9a3da: xor rax, r9
    rax = t145;

    // 0x140e9a3dd: or rax, rcx
    rax = t146;

    // 0x140e9a3ea: mov r8, rdx
    r8 = v6352;

    // 0x140e9a3ed: mov r10, rdx
    r10 = v6352;

    // 0x140e9a3f0: xor r8, rdi
    r8 = t147;

    // 0x140e9a3f3: imul r8, rdi
    r8 = t148;

    // 0x140e9a3f7: mov rcx, r8
    rcx = v6991;

    // 0x140e9a3fa: shr rcx, 0x3c
    rcx = t149;

    // 0x140e9a3fe: mov r9, r8
    r9 = v6991;

    // 0x140e9a401: shr r9, 0x20
    r9 = t150;

    // 0x140e9a405: shr r9, cl
    r9 = t151;

    // 0x140e9a408: xor r9, r8
    r9 = t152;

    // 0x140e9a40b: imul r9, rdi
    r9 = t153;

    // 0x140e9a40f: xor r9, r11
    r9 = t154;

    // 0x140e9a41c: xor rcx, r9
    rcx = t155;

    // 0x140e9a428: mov r8, qword ptr [rbp - 0x18]
    r8 = v2974;

    // 0x140e9a432: mov r12, r15
    r12 = v5700;

    // 0x140e9a43f: sub rbx, rsi
    rbx = t156;

    // 0x140e9a450: or rcx, rax
    rcx = t157;

    // 0x140e9a453: sete dil
    rdi = t158;

    // 0x140e9a457: mov r9, rdi
    r9 = v7114;

    // 0x140e9a468: mov rdi, r10
    rdi = v6982;

    // 0x140e9a46b: xor rdi, rax
    rdi = t159;

    // 0x140e9a46e: imul rdi, rax
    rdi = t160;

    // 0x140e9a472: mov rcx, rdi
    rcx = v7133;

    // 0x140e9a475: shr rcx, 0x3c
    rcx = t161;

    // 0x140e9a479: mov r10, rdi
    r10 = v7133;

    // 0x140e9a47c: shr r10, 0x20
    r10 = t162;

    // 0x140e9a480: shr r10, cl
    r10 = t163;

    // 0x140e9a486: mov r15, r9
    r15 = v7162;

    // 0x140e9a48d: xor r10, rdi
    r10 = t164;

    // 0x140e9a490: imul r10, rax
    r10 = t165;

    // 0x140e9a494: xor r10, r11
    r10 = t166;

    // 0x140e9a49e: mov rcx, r10
    rcx = v7193;

    // 0x140e9a4a1: sub rcx, rsi
    rcx = t167;

    // 0x140e9a4a4: sub rcx, rbx
    rcx = v7213;

    // 0x140e9a4b1: add rax, rcx
    rax = t168;

    // 0x140e9a4ba: mov r10, qword ptr [rbp - 0x50]
    r10 = v4787;

    // 0x140e9a4cf: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4400;

    // 0x140e9a4d3: xor rdx, rdi
    rdx = v7268;

    // 0x140e9a4da: mov rcx, rdx
    rcx = v7279;

    // 0x140e9a4e1: mov r9, rdx
    r9 = v7279;

    // 0x140e9a4fe: add rdx, rsi
    rdx = v6818;

    // 0x140e9a501: sub r9, rsi
    r9 = t169;

    // 0x140e9a504: sub r9, rbx
    r9 = v7340;

    // 0x140e9a507: sub r9, rax
    r9 = v7348;

    // 0x140e9a514: sub rax, rdx
    rax = t170;

    // 0x140e9a523: sub r9, rax
    r9 = v7356;

    // 0x140e9a530: add rcx, r9
    rcx = t171;

    // 0x140e9a533: add rdx, qword ptr [rbp - 0xd0]
    rdx = t172;

    // 0x140e9a53a: add rdx, rax
    rdx = v7409;

    // 0x140e9a54b: add rdx, rax
    rdx = t173;

    // 0x140e9a54e: add rdx, rcx
    rdx = v7431;

    // 0x140e9a55a: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3213;

    // 0x140e9a561: mov r12, rsi
    r12 = v7460;

    // 0x140e9a564: and r12, rdx
    r12 = t174;

    // 0x140e9a567: mov r13, r14
    r13 = v5991;

    // 0x140e9a56d: mov r8, r14
    r8 = v5991;

    // 0x140e9a577: mov rcx, rsi
    rcx = v7460;

    // 0x140e9a57a: mov r10, rsi
    r10 = v7460;

    // 0x140e9a57d: shr rcx, 0x15
    rcx = t175;

    // 0x140e9a581: and rcx, rdx
    rcx = t176;

    // 0x140e9a584: mov rsi, r14
    rsi = v5991;

    // 0x140e9a59a: mov r15, r12
    r15 = v7464;

    // 0x140e9a5a5: mov rax, r15
    rax = v7544;

    // 0x140e9a5ac: mov r9, rcx
    r9 = v7507;

    // 0x140e9a5b3: mov r11, r9
    r11 = v7559;

    // 0x140e9a5ba: add r11, r12
    r11 = v7540;

    // 0x140e9a5c4: add r11, rax
    r11 = v7550;

    // 0x140e9a5c7: mov rax, qword ptr [rbp - 0x80]
    rax = v3252;

    // 0x140e9a5cb: lea rdi, [r11 + rax]
    rdi = v7599;

    // 0x140e9a5d6: add r11, r11
    r11 = v7614;

    // 0x140e9a5dd: sub rdi, r11
    rdi = v7601;

    // 0x140e9a5e7: mov rax, r10
    rax = v7498;

    // 0x140e9a5ea: shr rax, 0x2a
    rax = t177;

    // 0x140e9a5ee: and r14d, eax
    r14 = t178;

    // 0x140e9a5fb: mov r10d, ecx
    r10 = t179;

    // 0x140e9a602: mov edx, eax
    rdx = t180;

    // 0x140e9a612: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v7572;

    // 0x140e9a624: mov r8, qword ptr [rbp - 0x80]
    r8 = v3252;

    // 0x140e9a628: mov r13, r8
    r13 = v7743;

    // 0x140e9a62b: shr r13, 0x2a
    r13 = t181;

    // 0x140e9a637: shr edx, 0x15
    rdx = t182;

    // 0x140e9a67d: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5859;

    // 0x140e9a684: mov rsi, qword ptr [rbp - 0x100]
    rsi = v5970;

    // 0x140e9a691: shr r8, 0x29
    r8 = t183;

    // 0x140e9a695: mov rcx, r9
    rcx = v7871;

    // 0x140e9a6a2: mov rdx, qword ptr [rbp - 0x20]
    rdx = t184;

    // 0x140e9a6a9: adc edi, r13d
    rdi = t185;

    // 0x140e9a6b6: mov r9, qword ptr [rbp - 0xf0]
    r9 = v7640;

    // 0x140e9a6bd: and r9, rax
    r9 = t186;

    // 0x140e9a6c3: sbb edi, ecx
    rdi = t187;

    // 0x140e9a6c5: shl rdi, 0x2a
    rdi = t188;

    // 0x140e9a6c9: mov r8, rdi
    r8 = v7986;

    // 0x140e9a6cc: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2794;

    // 0x140e9a6d8: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4183;

    // 0x140e9a6df: mov eax, edx
    rax = t5;

    // 0x140e9a6e1: shl eax, cl
    rax = t189;

    // 0x140e9a6e3: or r8, r9
    r8 = t190;

    // 0x140e9a6e6: mov r10, qword ptr [rbp - 0x10]
    r10 = v6712;

    // 0x140e9a6ea: or r10, qword ptr [rbp - 0xf8]
    r10 = t191;

    // 0x140e9a6f1: xor eax, edx
    rax = t192;

    // 0x140e9a6fb: mov edx, eax
    rdx = t192;

    // 0x140e9a6fd: shr edx, cl
    rdx = t193;

    // 0x140e9a6ff: xor edx, eax
    rdx = t194;

    // 0x140e9a714: mov r11, rsi
    r11 = v7995;

    // 0x140e9a71d: mov esi, edx
    rsi = t194;

    // 0x140e9a71f: shl esi, cl
    rsi = t195;

    // 0x140e9a72e: xor esi, edx
    rsi = t196;

    // 0x140e9a730: rol esi, 0x1d
    rsi = t197;

    // 0x140e9a73d: imul rax, rsi
    rax = t198;

    // 0x140e9a741: mov rcx, r8
    rcx = v8026;

    // 0x140e9a744: mov rdx, r8
    rdx = v8026;

    // 0x140e9a747: neg rdx
    rdx = t199;

    // 0x140e9a74e: mov r8, qword ptr [rbp - 0x30]
    r8 = v3109;

    // 0x140e9a752: sub r8, rcx
    r8 = t200;

    // 0x140e9a755: mov r14, rcx
    r14 = v8160;

    // 0x140e9a75c: mov rsi, r8
    rsi = v8185;

    // 0x140e9a75f: mov r9, qword ptr [rbp - 0x40]
    r9 = v6332;

    // 0x140e9a767: sub rdx, rsi
    rdx = v8164;

    // 0x140e9a76a: add rdi, rdx
    rdi = t201;

    // 0x140e9a76d: add rax, rdx
    rax = t202;

    // 0x140e9a779: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v5511;

    // 0x140e9a780: shr rbx, cl
    rbx = t203;

    // 0x140e9a783: add rbx, rdx
    rbx = t204;

    // 0x140e9a786: imul rdi, r10
    rdi = t205;

    // 0x140e9a78e: add rsi, rdi
    rsi = v8272;

    // 0x140e9a791: sub rax, rdi
    rax = t206;

    // 0x140e9a794: sub rbx, rdi
    rbx = t207;

    // 0x140e9a797: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7083;

    // 0x140e9a79b: or rdx, qword ptr [rbp - 0x68]
    rdx = v7162;

    // 0x140e9a79f: mov rcx, r8
    rcx = v8185;

    // 0x140e9a7a2: sub rcx, rsi
    rcx = t208;

    // 0x140e9a7a5: add rsi, r14
    rsi = t209;

    // 0x140e9a7ac: mov r8, rdx
    r8 = v8313;

    // 0x140e9a7b3: add rsi, rcx
    rsi = v8330;

    // 0x140e9a7b6: sub rax, rcx
    rax = v8295;

    // 0x140e9a7b9: sub rbx, rcx
    rbx = v8303;

    // 0x140e9a7bc: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7374;

    // 0x140e9a7c4: add rsi, rax
    rsi = v8355;

    // 0x140e9a7c7: sub rbx, rax
    rbx = v8371;

    // 0x140e9a7cf: add rbx, rsi
    rbx = v8385;

    // 0x140e9a7d2: mov rdx, r9
    rdx = v8208;

    // 0x140e9a7d5: mov rax, qword ptr [rbp - 0x130]
    rax = v3625;

    // 0x140e9a7e0: mov r15, qword ptr [rbp - 0x28]
    r15 = v3135;

    // 0x140e9a7e4: add r15, qword ptr [rbp - 0xb8]
    r15 = t210;

    // 0x140e9a7ef: sub r15, rdx
    r15 = v8423;

    // 0x140e9a7f2: imul r15, r10
    r15 = t211;

    // 0x140e9a7f6: mov rsi, r8
    rsi = v8342;

    // 0x140e9a7f9: or rsi, rdi
    rsi = v8379;

    // 0x140e9a800: sub rax, rdx
    rax = v8415;

    // 0x140e9a803: sub rax, r15
    rax = t212;

    // 0x140e9a80a: mov r13, rax
    r13 = v8490;

    // 0x140e9a80d: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3148;

    // 0x140e9a814: mov eax, ecx
    rax = t213;

    // 0x140e9a816: and eax, 0x351349
    rax = t214;

    // 0x140e9a81b: add eax, eax
    rax = t215;

    // 0x140e9a823: lea r8d, [rcx + r10]
    r8 = t216;

    // 0x140e9a82c: and r8d, esi
    r8 = t217;

    // 0x140e9a82f: neg eax
    rax = t218;

    // 0x140e9a831: add eax, ecx
    rax = t219;

    // 0x140e9a833: add eax, 0x751349
    rax = t220;

    // 0x140e9a838: and eax, esi
    rax = t221;

    // 0x140e9a840: mov r9, rcx
    r9 = v8496;

    // 0x140e9a843: shr r9, 0x17
    r9 = t222;

    // 0x140e9a847: mov rsi, rcx
    rsi = v8496;

    // 0x140e9a84a: shr rsi, 0x16
    rsi = t223;

    // 0x140e9a84e: and esi, 0x4b8a83
    rsi = t224;

    // 0x140e9a85a: setb r14b
    r14 = t225;

    // 0x140e9a863: seta dil
    rdi = t226;

    // 0x140e9a867: add r9d, r14d
    r9 = t227;

    // 0x140e9a870: lea r10d, [r9 + r8]
    r10 = t228;

    // 0x140e9a874: mov r8d, r10d
    r8 = t228;

    // 0x140e9a877: and r8d, r11d
    r8 = t229;

    // 0x140e9a87a: sub r10d, esi
    r10 = t230;

    // 0x140e9a87d: sub r10d, edi
    r10 = t231;

    // 0x140e9a880: mov r12d, r10d
    r12 = t231;

    // 0x140e9a883: and r12d, r11d
    r12 = t232;

    // 0x140e9a886: shl r10, 0x17
    r10 = t233;

    // 0x140e9a88a: or r10, rax
    r10 = t234;

    // 0x140e9a88d: mov r11, rcx
    r11 = v8496;

    // 0x140e9a890: shr r11, 0x2e
    r11 = t235;

    // 0x140e9a894: shr rcx, 0x2d
    rcx = t236;

    // 0x140e9a898: and ecx, 0x18a81
    rcx = t237;

    // 0x140e9a8a7: sete al
    rax = t238;

    // 0x140e9a8aa: and eax, r14d
    rax = t239;

    // 0x140e9a8b9: setb r9b
    r9 = t240;

    // 0x140e9a8bd: or r9d, eax
    r9 = t241;

    // 0x140e9a8c0: add esi, edi
    rsi = t242;

    // 0x140e9a8c2: neg esi
    rsi = t243;

    // 0x140e9a8cc: sete al
    rax = t244;

    // 0x140e9a8cf: and eax, edi
    rax = t245;

    // 0x140e9a8d6: mov r12, qword ptr [rbp - 0x138]
    r12 = v2673;

    // 0x140e9a8dd: mov rdi, qword ptr [rbp - 0x70]
    rdi = v7439;

    // 0x140e9a8ea: seta sil
    rsi = t246;

    // 0x140e9a8ee: or esi, eax
    rsi = t247;

    // 0x140e9a8f0: add esi, ecx
    rsi = t248;

    // 0x140e9a8f2: add r9d, r11d
    r9 = t249;

    // 0x140e9a8f5: sub r9d, esi
    r9 = t250;

    // 0x140e9a8f8: add r9d, 0x2c540
    r9 = t251;

    // 0x140e9a8ff: shl r9, 0x2e
    r9 = t252;

    // 0x140e9a90d: and r10, rax
    r10 = t253;

    // 0x140e9a910: or r10, r9
    r10 = t254;

    // 0x140e9a928: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3344;

    // 0x140e9a92f: mov rax, r9
    rax = v8941;

    // 0x140e9a932: sub rax, rdx
    rax = v8943;

    // 0x140e9a935: add rax, r10
    rax = t255;

    // 0x140e9a938: sub rax, r15
    rax = t256;

    // 0x140e9a93b: add rdx, rdi
    rdx = v8933;

    // 0x140e9a93e: add rdx, r15
    rdx = t257;

    // 0x140e9a941: sub rax, r13
    rax = v8961;

    // 0x140e9a944: add rdx, r13
    rdx = v8977;

    // 0x140e9a947: mov r15, qword ptr [rbp - 0x50]
    r15 = v7250;

    // 0x140e9a94f: add rdx, rax
    rdx = v8993;

    // 0x140e9a95e: mov cl, byte ptr [rbp - 5]
    rcx = t258;

    // 0x140e9a963: mov dl, byte ptr [rbp - 1]
    rdx = t259;

    // 0x140e9a966: or dl, cl
    rdx = t260;

    // 0x140e9a968: and dl, al
    rdx = t261;

    // 0x140e9a96a: mov r8, qword ptr [rbp - 0x90]
    r8 = v3122;

    // 0x140e9a971: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v4871;

    // 0x140e9a978: sub r8, rbx
    r8 = t262;

    // 0x140e9a97b: movzx r11d, dl
    r11 = t263;

    // 0x140e9a97f: mov rax, r11
    rax = v9069;

    // 0x140e9a982: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7374;

    // 0x140e9a986: or rax, rcx
    rax = v9071;

    // 0x140e9a990: imul r8, rax
    r8 = t264;

    // 0x140e9a99e: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2794;

    // 0x140e9a9a5: sub rax, rbx
    rax = t265;

    // 0x140e9a9a8: sub rax, r8
    rax = t266;

    // 0x140e9a9b5: add rdx, rax
    rdx = t267;

    // 0x140e9a9b8: add r8, rbx
    r8 = t268;

    // 0x140e9a9bf: add rdx, r8
    rdx = v9134;

    // 0x140e9a9c7: mov rbx, qword ptr [rbp - 0x10]
    rbx = v8035;

    // 0x140e9a9cb: or rbx, qword ptr [rbp - 0x40]
    rbx = v9165;

    // 0x140e9a9cf: mov rax, rbx
    rax = v9167;

    // 0x140e9a9d2: mov r8, qword ptr [rbp - 0x28]
    r8 = v8423;

    // 0x140e9a9d6: imul rax, r8
    rax = t269;

    // 0x140e9a9da: mov rdx, r9
    rdx = v8941;

    // 0x140e9a9dd: sub rdx, rax
    rdx = t270;

    // 0x140e9a9e0: sub r8, rax
    r8 = t271;

    // 0x140e9a9e3: add rax, rdi
    rax = t272;

    // 0x140e9a9e6: mov r9, qword ptr [rbp - 0xa0]
    r9 = v5511;

    // 0x140e9a9ed: add rdx, r9
    rdx = t273;

    // 0x140e9a9f0: mov r14, qword ptr [rbp - 0x38]
    r14 = v8313;

    // 0x140e9a9f8: sub r8, rdx
    r8 = v9192;

    // 0x140e9a9fb: add rax, rdx
    rax = v9200;

    // 0x140e9a9fe: or r15, rcx
    r15 = v9073;

    // 0x140e9aa05: add rax, r8
    rax = v9232;

    // 0x140e9aa0d: mov rax, qword ptr [rbp - 0x88]
    rax = v3148;

    // 0x140e9aa14: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3987;

    // 0x140e9aa1b: sub rax, rdx
    rax = v9270;

    // 0x140e9aa1e: or r11, r15
    r11 = v9069;

    // 0x140e9aa25: imul rax, r11
    rax = t274;

    // 0x140e9aa29: add rax, rdx
    rax = v9300;

    // 0x140e9aa41: mov rax, qword ptr [rbp - 0x150]
    rax = v3295;

    // 0x140e9aa5e: mov cl, byte ptr [rbp - 3]
    rcx = t275;

    // 0x140e9aa61: or cl, al
    rcx = t275;

    // 0x140e9aa63: and cl, r13b
    rcx = t276;

    // 0x140e9aa66: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3174;

    // 0x140e9aa6d: add rdx, r8
    rdx = t277;

    // 0x140e9aa70: movzx eax, cl
    rax = t278;

    // 0x140e9aa73: or rax, qword ptr [rbp - 0x30]
    rax = v9389;

    // 0x140e9aa77: imul rax, rdx
    rax = t279;

    // 0x140e9aa7b: mov rdx, r9
    rdx = v9208;

    // 0x140e9aa7e: mov rcx, r9
    rcx = v9208;

    // 0x140e9aa81: shr rdx, 0x2e
    rdx = t280;

    // 0x140e9aa85: mov r9d, edx
    r9 = t281;

    // 0x140e9aa88: or r9d, 3
    r9 = t282;

    // 0x140e9aa8c: neg r9d
    r9 = t283;

    // 0x140e9aa8f: add edx, r9d
    rdx = t284;

    // 0x140e9aa92: add edx, 3
    rdx = t285;

    // 0x140e9aa9f: and rcx, r9
    rcx = t286;

    // 0x140e9aaa2: sub r8, rax
    r8 = t287;

    // 0x140e9aaa5: add r8, rcx
    r8 = t288;

    // 0x140e9aaa8: shl rdx, 0x2e
    rdx = t289;

    // 0x140e9aaac: add r8, rdx
    r8 = t290;

    // 0x140e9aab3: add rdi, rax
    rdi = t291;

    // 0x140e9aac0: add rax, rdi
    rax = t292;

    // 0x140e9aac3: mov r11, qword ptr [rbp - 0x50]
    r11 = v7250;

    // 0x140e9aacb: add rax, r8
    rax = v9509;

    // 0x140e9aad6: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3187;

    // 0x140e9aada: mov r8, qword ptr [rbp - 0x60]
    r8 = v8160;

    // 0x140e9aade: sub rdx, r8
    rdx = t293;

    // 0x140e9aae1: mov rax, rdx
    rax = v9546;

    // 0x140e9aae4: mov rdi, rdx
    rdi = v9546;

    // 0x140e9aae7: imul rax, rbx
    rax = t294;

    // 0x140e9aaeb: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8164;

    // 0x140e9aaef: sub rsi, rax
    rsi = t295;

    // 0x140e9aaf2: imul edx, dword ptr [rbp - 0x80], 0xfda149c1
    rdx = t296;

    // 0x140e9aaf9: add rdx, rsi
    rdx = t297;

    // 0x140e9aafc: mov rcx, r14
    rcx = v9218;

    // 0x140e9ab03: add rax, rdx
    rax = v9558;

    // 0x140e9ab06: add r8, rax
    r8 = t298;

    // 0x140e9ab09: mov r9, r8
    r9 = v9599;

    // 0x140e9ab0c: sub rdi, rax
    rdi = t299;

    // 0x140e9ab19: add rax, rdi
    rax = t300;

    // 0x140e9ab1c: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4871;

    // 0x140e9ab23: and r8, 0xffffffffffffff00
    r8 = t301;

    // 0x140e9ab2a: add r8, rsi
    r8 = t302;

    // 0x140e9ab2d: movzx edi, byte ptr [rbp - 4]
    rdi = t303;

    // 0x140e9ab31: add r8, rdi
    r8 = t304;

    // 0x140e9ab34: sub r8, rdx
    r8 = v9648;

    // 0x140e9ab3c: add r9, rax
    r9 = v9607;

    // 0x140e9ab3f: sub r8, rax
    r8 = v9656;

    // 0x140e9ab42: mov r14, r11
    r14 = v9517;

    // 0x140e9ab49: add r8, r9
    r8 = v9668;

    // 0x140e9ab54: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3200;

    // 0x140e9ab5b: mov rax, qword ptr [rbp - 0x128]
    rax = v5103;

    // 0x140e9ab62: sub rdx, rax
    rdx = t305;

    // 0x140e9ab65: mov r13, qword ptr [rbp - 0x90]
    r13 = v9075;

    // 0x140e9ab6c: imul rdx, r13
    rdx = t306;

    // 0x140e9ab70: sub r10, rax
    r10 = t307;

    // 0x140e9ab73: add rax, rdx
    rax = t308;

    // 0x140e9ab76: sub r10, rdx
    r10 = t309;

    // 0x140e9ab7d: add r10, rax
    r10 = v9735;

    // 0x140e9ab92: mov r11, qword ptr [rbp - 0x48]
    r11 = v2794;

    // 0x140e9ab99: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3213;

    // 0x140e9aba0: sub rax, rsi
    rax = t310;

    // 0x140e9abad: add rdx, rax
    rdx = t311;

    // 0x140e9abb4: add rdx, rsi
    rdx = v9785;

    // 0x140e9abc1: mov r10, qword ptr [rbp - 0x88]
    r10 = v3148;

    // 0x140e9abc8: and rax, r10
    rax = t312;

    // 0x140e9abcb: add rax, rax
    rax = t313;

    // 0x140e9abd8: add rdi, r10
    rdi = t314;

    // 0x140e9abdb: mov r8, rdi
    r8 = v9838;

    // 0x140e9abde: sub rdi, rax
    rdi = t315;

    // 0x140e9abe1: mov r9, r10
    r9 = v9819;

    // 0x140e9abee: and r9, rsi
    r9 = t316;

    // 0x140e9abf1: and r8, rsi
    r8 = t317;

    // 0x140e9abf4: mov rax, r10
    rax = v9819;

    // 0x140e9abf7: shr rax, 0x2a
    rax = t318;

    // 0x140e9abfb: shr r10, 0x29
    r10 = t319;

    // 0x140e9abff: and r10d, 0x2a8491
    r10 = t320;

    // 0x140e9ac09: adc eax, 0
    rax = t321;

    // 0x140e9ac0c: and rdi, rsi
    rdi = t322;

    // 0x140e9ac12: sbb eax, r10d
    rax = t323;

    // 0x140e9ac1d: add eax, 0x154248
    rax = t324;

    // 0x140e9ac22: shl rax, 0x2a
    rax = t325;

    // 0x140e9ac26: or rax, rdi
    rax = t326;

    // 0x140e9ac29: mov rdi, qword ptr [rbp - 0x178]
    rdi = v3226;

    // 0x140e9ac30: sub rdi, rax
    rdi = t327;

    // 0x140e9ac33: imul rbx, rdi
    rbx = t328;

    // 0x140e9ac37: mov r8, qword ptr [rbp - 0x168]
    r8 = v3530;

    // 0x140e9ac3e: sub r8, rax
    r8 = t329;

    // 0x140e9ac41: sub r8, rbx
    r8 = t330;

    // 0x140e9ac44: sub rdi, rbx
    rdi = t331;

    // 0x140e9ac47: lea rdx, [rbx + rax]
    rdx = t332;

    // 0x140e9ac4b: mov r10, rcx
    r10 = v9585;

    // 0x140e9ac52: add rdx, r8
    rdx = v10013;

    // 0x140e9ac55: sub rdi, r8
    rdi = v10005;

    // 0x140e9ac5c: add rdi, rdx
    rdi = v10021;

    // 0x140e9ac67: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3239;

    // 0x140e9ac6e: mov rdx, rdi
    rdx = v10060;

    // 0x140e9ac71: mov r8, qword ptr [rbp - 0x170]
    r8 = v3466;

    // 0x140e9ac78: sub rdx, r8
    rdx = v10062;

    // 0x140e9ac7b: imul rdx, qword ptr [rbp - 0x28]
    rdx = t333;

    // 0x140e9ac80: add rdx, r8
    rdx = v10074;

    // 0x140e9ac8b: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3252;

    // 0x140e9ac8f: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3623;

    // 0x140e9ac96: sub rsi, rdx
    rsi = v10097;

    // 0x140e9ac99: imul rsi, r13
    rsi = t334;

    // 0x140e9aca7: mov r9, r11
    r9 = v9776;

    // 0x140e9acad: sub rcx, rdx
    rcx = v10117;

    // 0x140e9acb0: add rdx, rsi
    rdx = v10109;

    // 0x140e9acb3: sub rcx, rsi
    rcx = t335;

    // 0x140e9acc0: add rsi, rcx
    rsi = t336;

    // 0x140e9acc7: add rsi, rdx
    rsi = v10132;

    // 0x140e9acd2: mov rdx, qword ptr [rbp - 0x180]
    rdx = v3265;

    // 0x140e9acd9: sub rdx, rax
    rdx = t337;

    // 0x140e9acdc: mov rcx, rdx
    rcx = v10183;

    // 0x140e9acdf: mov rsi, rdx
    rsi = v10183;

    // 0x140e9ace2: mov r11, qword ptr [rbp - 0x40]
    r11 = v6332;

    // 0x140e9acea: add rax, rcx
    rax = v9966;

    // 0x140e9aced: mov rdx, rdi
    rdx = v10060;

    // 0x140e9acf0: sub rdx, rax
    rdx = t338;

    // 0x140e9acf3: mov rbx, qword ptr [rbp - 0x10]
    rbx = v8035;

    // 0x140e9acf7: imul rdx, rbx
    rdx = t339;

    // 0x140e9acfb: add rax, rdx
    rax = t340;

    // 0x140e9acfe: add rdx, rcx
    rdx = v10221;

    // 0x140e9ad01: mov rcx, rsi
    rcx = v10193;

    // 0x140e9ad04: sub rcx, rdx
    rcx = t341;

    // 0x140e9ad0c: add rcx, rax
    rcx = v10225;

    // 0x140e9ad0f: mov rsi, rcx
    rsi = v10255;

    // 0x140e9ad12: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3049;

    // 0x140e9ad19: mov rax, rdx
    rax = v10265;

    // 0x140e9ad1c: mov rdi, qword ptr [rbp - 0x120]
    rdi = v5669;

    // 0x140e9ad23: sub rax, rdi
    rax = v10267;

    // 0x140e9ad33: mov r8, qword ptr [rbp - 0x18]
    r8 = v7374;

    // 0x140e9ad3b: add rcx, rdi
    rcx = v10269;

    // 0x140e9ad3e: mov rax, rdi
    rax = v10269;

    // 0x140e9ad41: sub rax, rsi
    rax = t342;

    // 0x140e9ad48: add rax, rsi
    rax = v10263;

    // 0x140e9ad87: add rax, qword ptr [rbp - 0x110]
    rax = t343;

    // 0x140e9ad93: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3161;

    // 0x140e9adaa: add rcx, rax
    rcx = v10403;

    // 0x140e9addb: add rdx, rcx
    rdx = v10442;

    // 0x140e9adde: imul rdx, rbx
    rdx = t344;

    // 0x140e9ade2: sub rcx, rdx
    rcx = t345;

    // 0x140e9adef: add rsi, rcx
    rsi = t346;

    // 0x140e9adf6: sub rcx, rsi
    rcx = v10456;

    // 0x140e9ae03: add rdi, rcx
    rdi = t347;

    // 0x140e9ae06: add rdi, 0x4a83c
    rdi = t348;

    // 0x140e9ae11: sub rcx, rdi
    rcx = v10478;

    // 0x140e9ae1e: add r8, rcx
    r8 = t349;

    // 0x140e9ae25: add rax, r9
    rax = v10391;

    // 0x140e9ae28: add rax, rdx
    rax = t350;

    // 0x140e9ae2b: add rax, rsi
    rax = v10538;

    // 0x140e9ae2e: add rax, rdi
    rax = v10546;

    // 0x140e9ae31: add rax, r8
    rax = v10554;

    // 0x140e9ae3e: add rcx, rax
    rcx = t351;

    // 0x140e9ae41: add rcx, qword ptr [rbp - 0x70]
    rcx = t352;

    // 0x140e9ae4c: pop rbp
    rbp = v2057;

    // 0x1403e0f4c: mov rsp, r12
    rsp = v8828;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8405;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9007;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9146;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9251;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9304;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9523;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9690;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9755;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9809;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10041;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10078;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10162;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10317;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e0f5c: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t353;
    *(uint8_t*)0x7fff001fee4e = t354;
    *(uint8_t*)0x7fff001fee4d = t355;
    *(uint8_t*)0x7fff001fee4c = t356;
    *(uint8_t*)0x7fff001fee4b = t357;
    *(uint8_t*)0x7fff001fee4a = t358;
    *(uint8_t*)0x7fff001fee49 = t359;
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
    *(uint8_t*)0x7fff001fee77 = t360;
    *(uint8_t*)0x7fff001fee76 = t361;
    *(uint8_t*)0x7fff001fee75 = t362;
    *(uint8_t*)0x7fff001fee74 = t363;
    *(uint8_t*)0x7fff001fee73 = t364;
    *(uint8_t*)0x7fff001fee72 = t365;
    *(uint8_t*)0x7fff001fee71 = t366;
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
    *(uint8_t*)0x7fff001fee97 = t367;
    *(uint8_t*)0x7fff001fee96 = t368;
    *(uint8_t*)0x7fff001fee95 = t369;
    *(uint8_t*)0x7fff001fee94 = t370;
    *(uint8_t*)0x7fff001fee93 = t371;
    *(uint8_t*)0x7fff001fee92 = t372;
    *(uint8_t*)0x7fff001fee91 = t373;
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
    *(uint8_t*)0x7fff001feecf = t374;
    *(uint8_t*)0x7fff001feece = t375;
    *(uint8_t*)0x7fff001feecd = t376;
    *(uint8_t*)0x7fff001feecc = t377;
    *(uint8_t*)0x7fff001feecb = t378;
    *(uint8_t*)0x7fff001feeca = t379;
    *(uint8_t*)0x7fff001feec9 = t380;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t381;
    *(uint8_t*)0x7fff001fee26 = t382;
    *(uint8_t*)0x7fff001fee25 = t383;
    *(uint8_t*)0x7fff001fee24 = t384;
    *(uint8_t*)0x7fff001fee23 = t385;
    *(uint8_t*)0x7fff001fee22 = t386;
    *(uint8_t*)0x7fff001fee21 = t387;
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
    *(uint8_t*)0x7fff001fef2f = t388;
    *(uint8_t*)0x7fff001fef2e = t389;
    *(uint8_t*)0x7fff001fef2d = t390;
    *(uint8_t*)0x7fff001fef2c = t391;
    *(uint8_t*)0x7fff001fef2b = t392;
    *(uint8_t*)0x7fff001fef2a = t393;
    *(uint8_t*)0x7fff001fef29 = t394;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t395;
    *(uint8_t*)0x7fff001fef3e = t396;
    *(uint8_t*)0x7fff001fef3d = t397;
    *(uint8_t*)0x7fff001fef3c = t398;
    *(uint8_t*)0x7fff001fef3b = t399;
    *(uint8_t*)0x7fff001fef3a = t400;
    *(uint8_t*)0x7fff001fef39 = t401;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t402;
    *(uint8_t*)0x7fff001fef46 = t403;
    *(uint8_t*)0x7fff001fef45 = t404;
    *(uint8_t*)0x7fff001fef44 = t405;
    *(uint8_t*)0x7fff001fef43 = t406;
    *(uint8_t*)0x7fff001fef42 = t407;
    *(uint8_t*)0x7fff001fef41 = t408;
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
    *(uint8_t*)0x7fff001fef67 = t409;
    *(uint8_t*)0x7fff001fef66 = t410;
    *(uint8_t*)0x7fff001fef65 = t411;
    *(uint8_t*)0x7fff001fef64 = t412;
    *(uint8_t*)0x7fff001fef63 = t413;
    *(uint8_t*)0x7fff001fef62 = t414;
    *(uint8_t*)0x7fff001fef61 = t415;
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
    *(uint8_t*)0x7fff001fef97 = t416;
    *(uint8_t*)0x7fff001fef96 = t417;
    *(uint8_t*)0x7fff001fef95 = t418;
    *(uint8_t*)0x7fff001fef94 = t419;
    *(uint8_t*)0x7fff001fef93 = t420;
    *(uint8_t*)0x7fff001fef92 = t421;
    *(uint8_t*)0x7fff001fef91 = t422;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t423;
    *(uint8_t*)0x7fff001fef9e = t424;
    *(uint8_t*)0x7fff001fef9d = t425;
    *(uint8_t*)0x7fff001fef9c = t426;
    *(uint8_t*)0x7fff001fef9b = t427;
    *(uint8_t*)0x7fff001fef9a = t428;
    *(uint8_t*)0x7fff001fef99 = t429;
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
    *(uint8_t*)0x7fff001fefb7 = t430;
    *(uint8_t*)0x7fff001fefb6 = t431;
    *(uint8_t*)0x7fff001fefb5 = t432;
    *(uint8_t*)0x7fff001fefb4 = t433;
    *(uint8_t*)0x7fff001fefb3 = t434;
    *(uint8_t*)0x7fff001fefb2 = t435;
    *(uint8_t*)0x7fff001fefb1 = t436;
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

    // 0x140425b20: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141906fcd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141906fde: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140e99655: push rbp
    *(uint8_t*)0x7fff001fee37 = t409;
    *(uint8_t*)0x7fff001fee36 = t410;
    *(uint8_t*)0x7fff001fee35 = t411;
    *(uint8_t*)0x7fff001fee34 = t412;
    *(uint8_t*)0x7fff001fee33 = t413;
    *(uint8_t*)0x7fff001fee32 = t414;
    *(uint8_t*)0x7fff001fee31 = t415;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e9967a: cmp r15, rax
    *(bytes<0>*)<sym> = 0xcc06714fb9fcc9;

    // 0x140e9967d: setb byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x140e9968d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xcc06714fb9fcca;

    // 0x140e99696: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2827;

    // 0x140e996ba: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2846;

    // 0x140e996d9: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd6e56e5c0bae0015;

    // 0x140e996e0: mov byte ptr [rbp - 5], dil
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x140e996f0: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd6e56e5c0bae0016;

    // 0x140e9972f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x83a97b9e2e20fc72;

    // 0x140e99770: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x2b;
    *(uint8_t*)0x7fff001fed66 = 0x15;
    *(uint8_t*)0x7fff001fed65 = 0xde;
    *(uint8_t*)0x7fff001fed64 = 0x2d;
    *(uint8_t*)0x7fff001fed63 = 0x17;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x97;
    *(uint64_t*)0x7fff001fed60 = v3049;

    // 0x140e9977e: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2974;

    // 0x140e9979c: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t437;
    *(uint8_t*)0x7fff001fee06 = t438;
    *(uint8_t*)0x7fff001fee05 = t439;
    *(uint8_t*)0x7fff001fee04 = t440;
    *(uint8_t*)0x7fff001fee03 = t441;
    *(uint8_t*)0x7fff001fee02 = t442;
    *(uint8_t*)0x7fff001fee01 = t443;
    *(uint64_t*)0x7fff001fee00 = v3109;

    // 0x140e997a5: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v3122;

    // 0x140e997b1: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t444;
    *(uint8_t*)0x7fff001fee0e = t445;
    *(uint8_t*)0x7fff001fee0d = t446;
    *(uint8_t*)0x7fff001fee0c = t447;
    *(uint8_t*)0x7fff001fee0b = t448;
    *(uint8_t*)0x7fff001fee0a = t449;
    *(uint8_t*)0x7fff001fee09 = t450;
    *(uint64_t*)0x7fff001fee08 = v3135;

    // 0x140e997bd: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t451;
    *(uint8_t*)0x7fff001fedae = t452;
    *(uint8_t*)0x7fff001fedad = t453;
    *(uint8_t*)0x7fff001fedac = t454;
    *(uint8_t*)0x7fff001fedab = t455;
    *(uint8_t*)0x7fff001fedaa = t456;
    *(uint8_t*)0x7fff001feda9 = t457;
    *(uint64_t*)0x7fff001feda8 = v3148;

    // 0x140e997cc: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3161;

    // 0x140e997db: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t458;
    *(uint8_t*)0x7fff001fed76 = t459;
    *(uint8_t*)0x7fff001fed75 = t460;
    *(uint8_t*)0x7fff001fed74 = t461;
    *(uint8_t*)0x7fff001fed73 = t462;
    *(uint8_t*)0x7fff001fed72 = t463;
    *(uint8_t*)0x7fff001fed71 = t464;
    *(uint64_t*)0x7fff001fed70 = v3174;

    // 0x140e997ea: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3187;

    // 0x140e997f6: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t465;
    *(uint8_t*)0x7fff001fecd6 = t466;
    *(uint8_t*)0x7fff001fecd5 = t467;
    *(uint8_t*)0x7fff001fecd4 = t468;
    *(uint8_t*)0x7fff001fecd3 = t469;
    *(uint8_t*)0x7fff001fecd2 = t470;
    *(uint8_t*)0x7fff001fecd1 = t471;
    *(uint64_t*)0x7fff001fecd0 = v3200;

    // 0x140e99805: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t472;
    *(uint8_t*)0x7fff001fed9e = t473;
    *(uint8_t*)0x7fff001fed9d = t474;
    *(uint8_t*)0x7fff001fed9c = t475;
    *(uint8_t*)0x7fff001fed9b = t476;
    *(uint8_t*)0x7fff001fed9a = t477;
    *(uint8_t*)0x7fff001fed99 = t478;
    *(uint64_t*)0x7fff001fed98 = v3213;

    // 0x140e99814: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t479;
    *(uint8_t*)0x7fff001fecbe = t480;
    *(uint8_t*)0x7fff001fecbd = t481;
    *(uint8_t*)0x7fff001fecbc = t482;
    *(uint8_t*)0x7fff001fecbb = t483;
    *(uint8_t*)0x7fff001fecba = t484;
    *(uint8_t*)0x7fff001fecb9 = t485;
    *(uint64_t*)0x7fff001fecb8 = v3226;

    // 0x140e99823: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t486;
    *(uint8_t*)0x7fff001fed6e = t487;
    *(uint8_t*)0x7fff001fed6d = t488;
    *(uint8_t*)0x7fff001fed6c = t489;
    *(uint8_t*)0x7fff001fed6b = t490;
    *(uint8_t*)0x7fff001fed6a = t491;
    *(uint8_t*)0x7fff001fed69 = t492;
    *(uint64_t*)0x7fff001fed68 = v3239;

    // 0x140e99832: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t493;
    *(uint8_t*)0x7fff001fedb6 = t494;
    *(uint8_t*)0x7fff001fedb5 = t495;
    *(uint8_t*)0x7fff001fedb4 = t496;
    *(uint8_t*)0x7fff001fedb3 = t497;
    *(uint8_t*)0x7fff001fedb2 = t498;
    *(uint8_t*)0x7fff001fedb1 = t499;
    *(uint64_t*)0x7fff001fedb0 = v3252;

    // 0x140e9983e: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t500;
    *(uint8_t*)0x7fff001fecb6 = t501;
    *(uint8_t*)0x7fff001fecb5 = t502;
    *(uint8_t*)0x7fff001fecb4 = t503;
    *(uint8_t*)0x7fff001fecb3 = t504;
    *(uint8_t*)0x7fff001fecb2 = t505;
    *(uint8_t*)0x7fff001fecb1 = t506;
    *(uint64_t*)0x7fff001fecb0 = v3265;

    // 0x140e9984a: mov qword ptr [rax + rdx], rcx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v3079;

    // 0x140e99857: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0xff;
    *(uint8_t*)0x7fff001fece6 = 0xff;
    *(uint8_t*)0x7fff001fece5 = 0x80;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0xff;
    *(uint8_t*)0x7fff001fece2 = 0xe0;
    *(uint8_t*)0x7fff001fece1 = 0x10;
    *(uint64_t*)0x7fff001fece0 = v3295;

    // 0x140e9986b: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x3;
    *(uint8_t*)0x7fff001fecee = 0x90;
    *(uint8_t*)0x7fff001feced = 0x95;
    *(uint8_t*)0x7fff001fecec = 0xb2;
    *(uint8_t*)0x7fff001feceb = 0x54;
    *(uint8_t*)0x7fff001fecea = 0x3d;
    *(uint8_t*)0x7fff001fece9 = 0x8c;
    *(uint64_t*)0x7fff001fece8 = v3316;

    // 0x140e99885: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0xd8;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0xd2;
    *(uint8_t*)0x7fff001fed7b = 0x29;
    *(uint8_t*)0x7fff001fed7a = 0x51;
    *(uint8_t*)0x7fff001fed79 = 0x2d;
    *(uint64_t*)0x7fff001fed78 = v3344;

    // 0x140e998ac: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3378;

    // 0x140e998c0: mov ecx, edi
    *(bytes<0>*)<sym> = t507;

    // 0x140e998d1: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v3291;

    // 0x140e998e6: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3466;

    // 0x140e99925: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3530;

    // 0x140e9997f: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t508;
    *(uint8_t*)0x7fff001fed06 = t509;
    *(uint8_t*)0x7fff001fed05 = t510;
    *(uint8_t*)0x7fff001fed04 = t511;
    *(uint8_t*)0x7fff001fed03 = t512;
    *(uint8_t*)0x7fff001fed02 = t513;
    *(uint8_t*)0x7fff001fed01 = t514;
    *(uint64_t*)0x7fff001fed00 = v3625;

    // 0x140e999af: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3623;

    // 0x140e999ce: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e999dc: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v2673;

    // 0x140e99a00: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e99a09: test r11d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e99a6a: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x27;
    *(uint8_t*)0x7fff001fedee = 0x78;
    *(uint8_t*)0x7fff001feded = 0x2f;
    *(uint8_t*)0x7fff001fedec = 0xa2;
    *(uint8_t*)0x7fff001fedeb = 0x9c;
    *(uint8_t*)0x7fff001fedea = 0x99;
    *(uint8_t*)0x7fff001fede9 = 0x1;
    *(uint64_t*)0x7fff001fede8 = v2794;

    // 0x140e99aab: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3987;

    // 0x140e99ab9: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e99adc: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e99ae4: test r14d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e99b0c: imul r11d, dword ptr [rbp - 0x30], 0x4c686ba3
    *(bytes<0>*)<sym> = t515;

    // 0x140e99b2c: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = t516;
    *(uint8_t*)0x7fff001fed1e = t517;
    *(uint8_t*)0x7fff001fed1d = t518;
    *(uint8_t*)0x7fff001fed1c = t519;
    *(uint8_t*)0x7fff001fed1b = t520;
    *(uint8_t*)0x7fff001fed1a = t521;
    *(uint8_t*)0x7fff001fed19 = t522;
    *(uint64_t*)0x7fff001fed18 = v4183;

    // 0x140e99b33: and r9d, edi
    *(bytes<0>*)<sym> = t523;

    // 0x140e99b36: and esi, edi
    *(bytes<0>*)<sym> = t523;

    // 0x140e99b38: and ecx, edi
    *(bytes<0>*)<sym> = t523;

    // 0x140e99b42: shr r11d, 0x12
    *(bytes<0>*)<sym> = t524;

    // 0x140e99b49: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e99b4f: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e99b56: sub r11d, edx
    *(bytes<0>*)<sym> = t525;

    // 0x140e99b59: shl r11d, 0x12
    *(bytes<0>*)<sym> = t526;

    // 0x140e99b5d: or r11d, ecx
    *(bytes<0>*)<sym> = t527;

    // 0x140e99b81: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4342;

    // 0x140e99c0c: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4400;

    // 0x140e99c3f: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v4496;

    // 0x140e99c85: mov dword ptr [rax + r10], r11d
    *(uint8_t*)0x7fff001fed53 = t528;
    *(uint8_t*)0x7fff001fed52 = t529;
    *(uint8_t*)0x7fff001fed51 = t530;
    *(uint32_t*)0x7fff001fed50 = v4330;

    // 0x140e99c9d: cmp r12, rax
    *(bytes<0>*)<sym> = 0x150e17bdcf231105;

    // 0x140e99cce: mov qword ptr [rax + r10], rcx
    *(uint8_t*)0x7fff001fed57 = t531;
    *(uint8_t*)0x7fff001fed56 = t532;
    *(uint8_t*)0x7fff001fed55 = t533;
    *(uint8_t*)0x7fff001fed54 = t534;
    *(uint8_t*)0x7fff001fed53 = t535;
    *(uint8_t*)0x7fff001fed52 = t536;
    *(uint8_t*)0x7fff001fed51 = t537;
    *(uint64_t*)0x7fff001fed50 = v4739;

    // 0x140e99d0b: mov qword ptr [rcx + r10], rdi
    *(uint8_t*)0x7fff001fed57 = t538;
    *(uint8_t*)0x7fff001fed56 = t539;
    *(uint8_t*)0x7fff001fed55 = t540;
    *(uint8_t*)0x7fff001fed54 = t541;
    *(uint8_t*)0x7fff001fed53 = t542;
    *(uint8_t*)0x7fff001fed52 = t543;
    *(uint8_t*)0x7fff001fed51 = t544;
    *(uint64_t*)0x7fff001fed50 = v4803;

    // 0x140e99d46: mov edi, r9d
    *(bytes<0>*)<sym> = t545;

    // 0x140e99d4f: and edi, r11d
    *(bytes<0>*)<sym> = t546;

    // 0x140e99d52: lea ecx, [r9 + 0x10]
    *(bytes<0>*)<sym> = t547;

    // 0x140e99d56: and ecx, r11d
    *(bytes<0>*)<sym> = t548;

    // 0x140e99d5f: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t549;
    *(uint8_t*)0x7fff001fed8e = t550;
    *(uint8_t*)0x7fff001fed8d = t551;
    *(uint8_t*)0x7fff001fed8c = t552;
    *(uint8_t*)0x7fff001fed8b = t553;
    *(uint8_t*)0x7fff001fed8a = t554;
    *(uint8_t*)0x7fff001fed89 = t555;
    *(uint64_t*)0x7fff001fed88 = v4871;

    // 0x140e99d6a: mov r9d, r8d
    *(bytes<0>*)<sym> = t556;

    // 0x140e99d6d: and r9d, r11d
    *(bytes<0>*)<sym> = t557;

    // 0x140e99d70: cmp ecx, edi
    *(bytes<0>*)<sym> = t558;

    // 0x140e99d72: adc r8d, 0
    *(bytes<0>*)<sym> = t559;

    // 0x140e99d80: and edi, r11d
    *(bytes<0>*)<sym> = t560;

    // 0x140e99d8a: cmp edi, r9d
    *(bytes<0>*)<sym> = t561;

    // 0x140e99d8d: adc r8d, 0
    *(bytes<0>*)<sym> = t562;

    // 0x140e99dda: movzx ecx, byte ptr [rcx + r10]
    *(bytes<0>*)<sym> = t563;

    // 0x140e99df1: mov edi, r9d
    *(bytes<0>*)<sym> = t564;

    // 0x140e99df9: and edi, ebx
    *(bytes<0>*)<sym> = t565;

    // 0x140e99dfb: lea eax, [r9 + 0x10]
    *(bytes<0>*)<sym> = t566;

    // 0x140e99dff: and eax, ebx
    *(bytes<0>*)<sym> = t567;

    // 0x140e99e07: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = t568;
    *(uint8_t*)0x7fff001fed0e = t569;
    *(uint8_t*)0x7fff001fed0d = t570;
    *(uint8_t*)0x7fff001fed0c = t571;
    *(uint8_t*)0x7fff001fed0b = t572;
    *(uint8_t*)0x7fff001fed0a = t573;
    *(uint8_t*)0x7fff001fed09 = t574;
    *(uint64_t*)0x7fff001fed08 = v5103;

    // 0x140e99e12: mov r9d, r8d
    *(bytes<0>*)<sym> = t575;

    // 0x140e99e15: and r9d, ebx
    *(bytes<0>*)<sym> = t576;

    // 0x140e99e18: cmp eax, edi
    *(bytes<0>*)<sym> = t577;

    // 0x140e99e1a: adc r8d, 0
    *(bytes<0>*)<sym> = t578;

    // 0x140e99e28: and edi, ebx
    *(bytes<0>*)<sym> = t579;

    // 0x140e99e31: cmp edi, r9d
    *(bytes<0>*)<sym> = t580;

    // 0x140e99e34: adc r8d, 0
    *(bytes<0>*)<sym> = t581;

    // 0x140e99e52: mov r8d, edi
    *(bytes<0>*)<sym> = t582;

    // 0x140e99e59: mov r9d, edi
    *(bytes<0>*)<sym> = t583;

    // 0x140e99e8b: cmp r9b, r8b
    *(bytes<0>*)<sym> = t584;

    // 0x140e99e9d: mov byte ptr [rbp - 4], r11b
    *(uint8_t*)0x7fff001fee2c = t585;
    *(uint8_t*)0x7fff001fee2c = t585;

    // 0x140e99f13: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = v4806;
    *(uint8_t*)0x7fff001fed96 = v4807;
    *(uint8_t*)0x7fff001fed95 = v4808;
    *(uint8_t*)0x7fff001fed94 = v4809;
    *(uint8_t*)0x7fff001fed93 = v4810;
    *(uint8_t*)0x7fff001fed92 = v4811;
    *(uint8_t*)0x7fff001fed91 = v4812;
    *(uint64_t*)0x7fff001fed90 = v5511;

    // 0x140e99f76: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v4787;

    // 0x140e99f92: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5669;

    // 0x140e9a02d: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x43;
    *(uint8_t*)0x7fff001fed2e = 0xcd;
    *(uint8_t*)0x7fff001fed2d = 0x74;
    *(uint8_t*)0x7fff001fed2c = 0x6e;
    *(uint8_t*)0x7fff001fed2b = 0x9e;
    *(uint8_t*)0x7fff001fed2a = 0xd2;
    *(uint8_t*)0x7fff001fed29 = 0x90;
    *(uint64_t*)0x7fff001fed28 = v5859;

    // 0x140e9a093: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5970;

    // 0x140e9a1bf: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd3b35f90793f65f6;

    // 0x140e9a1cc: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6332;

    // 0x140e9a2c1: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6617;

    // 0x140e9a2e5: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t586;
    *(uint8_t*)0x7fff001fee2d = t586;

    // 0x140e9a30e: and r11d, r12d
    *(bytes<0>*)<sym> = t587;

    // 0x140e9a311: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t588;
    *(uint8_t*)0x7fff001fee26 = t589;
    *(uint8_t*)0x7fff001fee25 = t590;
    *(uint8_t*)0x7fff001fee24 = t591;
    *(uint8_t*)0x7fff001fee23 = t592;
    *(uint8_t*)0x7fff001fee22 = t593;
    *(uint8_t*)0x7fff001fee21 = t594;
    *(uint64_t*)0x7fff001fee20 = v6712;

    // 0x140e9a425: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0xe4;

    // 0x140e9a446: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v7083;

    // 0x140e9a45a: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t595;
    *(uint8_t*)0x7fff001fee2f = t595;

    // 0x140e9a489: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7162;

    // 0x140e9a497: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = t596;
    *(uint8_t*)0x7fff001fed26 = t597;
    *(uint8_t*)0x7fff001fed25 = t598;
    *(uint8_t*)0x7fff001fed24 = t599;
    *(uint8_t*)0x7fff001fed23 = t600;
    *(uint8_t*)0x7fff001fed22 = t601;
    *(uint8_t*)0x7fff001fed21 = t602;
    *(uint64_t*)0x7fff001fed20 = v7193;

    // 0x140e9a4c1: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7250;

    // 0x140e9a51b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7374;

    // 0x140e9a551: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t603;
    *(uint8_t*)0x7fff001fedc6 = t604;
    *(uint8_t*)0x7fff001fedc5 = t605;
    *(uint8_t*)0x7fff001fedc4 = t606;
    *(uint8_t*)0x7fff001fedc3 = t607;
    *(uint8_t*)0x7fff001fedc2 = t608;
    *(uint8_t*)0x7fff001fedc1 = t609;
    *(uint64_t*)0x7fff001fedc0 = v7439;

    // 0x140e9a5bd: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7572;

    // 0x140e9a5cf: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v7591;

    // 0x140e9a5d9: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t610;
    *(uint8_t*)0x7fff001fee16 = t611;
    *(uint8_t*)0x7fff001fee15 = t612;
    *(uint8_t*)0x7fff001fee14 = t613;
    *(uint8_t*)0x7fff001fee13 = t614;
    *(uint8_t*)0x7fff001fee12 = t615;
    *(uint8_t*)0x7fff001fee11 = t616;
    *(uint64_t*)0x7fff001fee10 = v7601;

    // 0x140e9a5e0: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t617;
    *(uint8_t*)0x7fff001fed46 = t618;
    *(uint8_t*)0x7fff001fed45 = t619;
    *(uint8_t*)0x7fff001fed44 = t620;
    *(uint8_t*)0x7fff001fed43 = t621;
    *(uint8_t*)0x7fff001fed42 = t622;
    *(uint8_t*)0x7fff001fed41 = t623;
    *(uint64_t*)0x7fff001fed40 = v7640;

    // 0x140e9a5ee: and r14d, eax
    *(bytes<0>*)<sym> = t624;

    // 0x140e9a5fb: mov r10d, ecx
    *(bytes<0>*)<sym> = t625;

    // 0x140e9a602: mov edx, eax
    *(bytes<0>*)<sym> = t626;

    // 0x140e9a61c: and qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t627;
    *(uint8_t*)0x7fff001fee16 = t628;
    *(uint8_t*)0x7fff001fee15 = t629;
    *(uint8_t*)0x7fff001fee14 = t630;
    *(uint8_t*)0x7fff001fee13 = t631;
    *(uint8_t*)0x7fff001fee12 = t632;
    *(uint8_t*)0x7fff001fee11 = t633;
    *(uint64_t*)0x7fff001fee10 = t184;

    // 0x140e9a637: shr edx, 0x15
    *(bytes<0>*)<sym> = t634;

    // 0x140e9a64c: cmp r12, rcx
    *(bytes<0>*)<sym> = v7540;

    // 0x140e9a66d: cmp r9, rcx
    *(bytes<0>*)<sym> = v7871;

    // 0x140e9a68b: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v7893;

    // 0x140e9a6a6: cmp rdx, r9
    *(bytes<0>*)<sym> = v7939;

    // 0x140e9a6a9: adc edi, r13d
    *(bytes<0>*)<sym> = t635;

    // 0x140e9a6c0: cmp rdx, r9
    *(bytes<0>*)<sym> = t636;

    // 0x140e9a6c3: sbb edi, ecx
    *(bytes<0>*)<sym> = t637;

    // 0x140e9a6e1: shl eax, cl
    *(bytes<0>*)<sym> = t638;

    // 0x140e9a6f1: xor eax, edx
    *(bytes<0>*)<sym> = t639;

    // 0x140e9a6fd: shr edx, cl
    *(bytes<0>*)<sym> = t640;

    // 0x140e9a6ff: xor edx, eax
    *(bytes<0>*)<sym> = t641;

    // 0x140e9a71f: shl esi, cl
    *(bytes<0>*)<sym> = t642;

    // 0x140e9a72e: xor esi, edx
    *(bytes<0>*)<sym> = t643;

    // 0x140e9a74a: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t644;
    *(uint8_t*)0x7fff001fee16 = t645;
    *(uint8_t*)0x7fff001fee15 = t646;
    *(uint8_t*)0x7fff001fee14 = t647;
    *(uint8_t*)0x7fff001fee13 = t648;
    *(uint8_t*)0x7fff001fee12 = t649;
    *(uint8_t*)0x7fff001fee11 = t650;
    *(uint64_t*)0x7fff001fee10 = v8164;

    // 0x140e9a758: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t651;
    *(uint8_t*)0x7fff001fedd6 = t652;
    *(uint8_t*)0x7fff001fedd5 = t653;
    *(uint8_t*)0x7fff001fedd4 = t654;
    *(uint8_t*)0x7fff001fedd3 = t655;
    *(uint8_t*)0x7fff001fedd2 = t656;
    *(uint8_t*)0x7fff001fedd1 = t657;
    *(uint64_t*)0x7fff001fedd0 = v8160;

    // 0x140e9a78a: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t658;
    *(uint8_t*)0x7fff001fee26 = t659;
    *(uint8_t*)0x7fff001fee25 = t660;
    *(uint8_t*)0x7fff001fee24 = t661;
    *(uint8_t*)0x7fff001fee23 = t662;
    *(uint8_t*)0x7fff001fee22 = t663;
    *(uint8_t*)0x7fff001fee21 = t664;
    *(uint64_t*)0x7fff001fee20 = v8035;

    // 0x140e9a7af: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8313;

    // 0x140e9a7eb: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t665;
    *(uint8_t*)0x7fff001fee0e = t666;
    *(uint8_t*)0x7fff001fee0d = t667;
    *(uint8_t*)0x7fff001fee0c = t668;
    *(uint8_t*)0x7fff001fee0b = t669;
    *(uint8_t*)0x7fff001fee0a = t670;
    *(uint8_t*)0x7fff001fee09 = t671;
    *(uint64_t*)0x7fff001fee08 = v8423;

    // 0x140e9a7fc: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8456;

    // 0x140e9a814: mov eax, ecx
    *(bytes<0>*)<sym> = t672;

    // 0x140e9a816: and eax, 0x351349
    *(bytes<0>*)<sym> = t673;

    // 0x140e9a81b: add eax, eax
    *(bytes<0>*)<sym> = t674;

    // 0x140e9a823: lea r8d, [rcx + r10]
    *(bytes<0>*)<sym> = t675;

    // 0x140e9a82c: and r8d, esi
    *(bytes<0>*)<sym> = t676;

    // 0x140e9a82f: neg eax
    *(bytes<0>*)<sym> = t677;

    // 0x140e9a831: add eax, ecx
    *(bytes<0>*)<sym> = t678;

    // 0x140e9a833: add eax, 0x751349
    *(bytes<0>*)<sym> = t679;

    // 0x140e9a838: and eax, esi
    *(bytes<0>*)<sym> = t680;

    // 0x140e9a84e: and esi, 0x4b8a83
    *(bytes<0>*)<sym> = t681;

    // 0x140e9a857: cmp r8d, r10d
    *(bytes<0>*)<sym> = t682;

    // 0x140e9a860: cmp eax, r8d
    *(bytes<0>*)<sym> = t683;

    // 0x140e9a867: add r9d, r14d
    *(bytes<0>*)<sym> = t684;

    // 0x140e9a870: lea r10d, [r9 + r8]
    *(bytes<0>*)<sym> = t685;

    // 0x140e9a877: and r8d, r11d
    *(bytes<0>*)<sym> = t686;

    // 0x140e9a87a: sub r10d, esi
    *(bytes<0>*)<sym> = t687;

    // 0x140e9a87d: sub r10d, edi
    *(bytes<0>*)<sym> = t688;

    // 0x140e9a883: and r12d, r11d
    *(bytes<0>*)<sym> = t689;

    // 0x140e9a898: and ecx, 0x18a81
    *(bytes<0>*)<sym> = t690;

    // 0x140e9a8a0: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = t691;

    // 0x140e9a8aa: and eax, r14d
    *(bytes<0>*)<sym> = t692;

    // 0x140e9a8b6: cmp r8d, r14d
    *(bytes<0>*)<sym> = t693;

    // 0x140e9a8bd: or r9d, eax
    *(bytes<0>*)<sym> = t694;

    // 0x140e9a8c0: add esi, edi
    *(bytes<0>*)<sym> = t695;

    // 0x140e9a8c2: neg esi
    *(bytes<0>*)<sym> = t696;

    // 0x140e9a8c6: test esi, 0x7fffff
    *(bytes<0>*)<sym> = t697;

    // 0x140e9a8cf: and eax, edi
    *(bytes<0>*)<sym> = t698;

    // 0x140e9a8d3: cmp r12d, r8d
    *(bytes<0>*)<sym> = t699;

    // 0x140e9a8e1: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t700;
    *(uint8_t*)0x7fff001fee46 = t701;
    *(uint8_t*)0x7fff001fee45 = t702;
    *(uint8_t*)0x7fff001fee44 = t703;
    *(uint8_t*)0x7fff001fee43 = t704;
    *(uint8_t*)0x7fff001fee42 = t705;
    *(uint8_t*)0x7fff001fee41 = t706;
    *(uint64_t*)0x7fff001fee40 = v8830;

    // 0x140e9a8e5: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t707;
    *(uint8_t*)0x7fff001fee4e = t708;
    *(uint8_t*)0x7fff001fee4d = t709;
    *(uint8_t*)0x7fff001fee4c = t710;
    *(uint8_t*)0x7fff001fee4b = t711;
    *(uint8_t*)0x7fff001fee4a = t712;
    *(uint8_t*)0x7fff001fee49 = t713;
    *(uint64_t*)0x7fff001fee48 = v8405;

    // 0x140e9a8ee: or esi, eax
    *(bytes<0>*)<sym> = t714;

    // 0x140e9a8f0: add esi, ecx
    *(bytes<0>*)<sym> = t715;

    // 0x140e9a8f2: add r9d, r11d
    *(bytes<0>*)<sym> = t716;

    // 0x140e9a8f5: sub r9d, esi
    *(bytes<0>*)<sym> = t717;

    // 0x140e9a8f8: add r9d, 0x2c540
    *(bytes<0>*)<sym> = t718;

    // 0x140e9a952: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t719;
    *(uint8_t*)0x7fff001fee76 = t720;
    *(uint8_t*)0x7fff001fee75 = t721;
    *(uint8_t*)0x7fff001fee74 = t722;
    *(uint8_t*)0x7fff001fee73 = t723;
    *(uint8_t*)0x7fff001fee72 = t724;
    *(uint8_t*)0x7fff001fee71 = t725;
    *(uint64_t*)0x7fff001fee70 = v9007;

    // 0x140e9a97b: movzx r11d, dl
    *(bytes<0>*)<sym> = t726;
    *(bytes<0>*)<sym> = t727;

    // 0x140e9a989: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t728;
    *(uint8_t*)0x7fff001feda6 = t729;
    *(uint8_t*)0x7fff001feda5 = t730;
    *(uint8_t*)0x7fff001feda4 = t731;
    *(uint8_t*)0x7fff001feda3 = t732;
    *(uint8_t*)0x7fff001feda2 = t733;
    *(uint8_t*)0x7fff001feda1 = t734;
    *(uint64_t*)0x7fff001feda0 = v9075;

    // 0x140e9a9c2: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t735;
    *(uint8_t*)0x7fff001fee8e = t736;
    *(uint8_t*)0x7fff001fee8d = t737;
    *(uint8_t*)0x7fff001fee8c = t738;
    *(uint8_t*)0x7fff001fee8b = t739;
    *(uint8_t*)0x7fff001fee8a = t740;
    *(uint8_t*)0x7fff001fee89 = t741;
    *(uint64_t*)0x7fff001fee88 = v9146;

    // 0x140e9aa08: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t742;
    *(uint8_t*)0x7fff001fee96 = t743;
    *(uint8_t*)0x7fff001fee95 = t744;
    *(uint8_t*)0x7fff001fee94 = t745;
    *(uint8_t*)0x7fff001fee93 = t746;
    *(uint8_t*)0x7fff001fee92 = t747;
    *(uint8_t*)0x7fff001fee91 = t748;
    *(uint64_t*)0x7fff001fee90 = v9251;

    // 0x140e9aa21: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t749;
    *(uint8_t*)0x7fff001fee0e = t750;
    *(uint8_t*)0x7fff001fee0d = t751;
    *(uint8_t*)0x7fff001fee0c = t752;
    *(uint8_t*)0x7fff001fee0b = t732;
    *(uint8_t*)0x7fff001fee0a = t733;
    *(uint8_t*)0x7fff001fee09 = t734;
    *(uint64_t*)0x7fff001fee08 = v9282;

    // 0x140e9aa2c: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t753;
    *(uint8_t*)0x7fff001feece = t754;
    *(uint8_t*)0x7fff001feecd = t755;
    *(uint8_t*)0x7fff001feecc = t756;
    *(uint8_t*)0x7fff001feecb = t757;
    *(uint8_t*)0x7fff001feeca = t758;
    *(uint8_t*)0x7fff001feec9 = t759;
    *(uint64_t*)0x7fff001feec8 = v9304;

    // 0x140e9aa70: movzx eax, cl
    *(bytes<0>*)<sym> = t760;
    *(bytes<0>*)<sym> = t761;

    // 0x140e9aa85: mov r9d, edx
    *(bytes<0>*)<sym> = t762;

    // 0x140e9aa88: or r9d, 3
    *(bytes<0>*)<sym> = t763;

    // 0x140e9aa8c: neg r9d
    *(bytes<0>*)<sym> = t764;

    // 0x140e9aa8f: add edx, r9d
    *(bytes<0>*)<sym> = t765;

    // 0x140e9aa92: add edx, 3
    *(bytes<0>*)<sym> = t766;

    // 0x140e9aace: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t767;
    *(uint8_t*)0x7fff001fef2e = t768;
    *(uint8_t*)0x7fff001fef2d = t769;
    *(uint8_t*)0x7fff001fef2c = t770;
    *(uint8_t*)0x7fff001fef2b = t771;
    *(uint8_t*)0x7fff001fef2a = t772;
    *(uint8_t*)0x7fff001fef29 = t773;
    *(uint64_t*)0x7fff001fef28 = v9523;

    // 0x140e9aaf2: imul edx, dword ptr [rbp - 0x80], 0xfda149c1
    *(bytes<0>*)<sym> = t774;

    // 0x140e9ab2d: movzx edi, byte ptr [rbp - 4]
    *(bytes<0>*)<sym> = t585;
    *(bytes<0>*)<sym> = t775;

    // 0x140e9ab4c: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t776;
    *(uint8_t*)0x7fff001fef36 = t777;
    *(uint8_t*)0x7fff001fef35 = t778;
    *(uint8_t*)0x7fff001fef34 = t779;
    *(uint8_t*)0x7fff001fef33 = t780;
    *(uint8_t*)0x7fff001fef32 = t781;
    *(uint8_t*)0x7fff001fef31 = t782;
    *(uint64_t*)0x7fff001fef30 = v9690;

    // 0x140e9ab80: mov qword ptr [r12 + 0xf8], r10
    *(uint8_t*)0x7fff001fef3f = t783;
    *(uint8_t*)0x7fff001fef3e = t784;
    *(uint8_t*)0x7fff001fef3d = t785;
    *(uint8_t*)0x7fff001fef3c = t786;
    *(uint8_t*)0x7fff001fef3b = t787;
    *(uint8_t*)0x7fff001fef3a = t788;
    *(uint8_t*)0x7fff001fef39 = t789;
    *(uint64_t*)0x7fff001fef38 = v9755;

    // 0x140e9abff: and r10d, 0x2a8491
    *(bytes<0>*)<sym> = t790;

    // 0x140e9ac06: cmp r8, r9
    *(bytes<0>*)<sym> = t791;

    // 0x140e9ac09: adc eax, 0
    *(bytes<0>*)<sym> = t792;

    // 0x140e9ac0f: cmp r8, rdi
    *(bytes<0>*)<sym> = t793;

    // 0x140e9ac12: sbb eax, r10d
    *(bytes<0>*)<sym> = t794;

    // 0x140e9ac15: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t795;
    *(uint8_t*)0x7fff001fef46 = t796;
    *(uint8_t*)0x7fff001fef45 = t797;
    *(uint8_t*)0x7fff001fef44 = t798;
    *(uint8_t*)0x7fff001fef43 = t799;
    *(uint8_t*)0x7fff001fef42 = t800;
    *(uint8_t*)0x7fff001fef41 = t801;
    *(uint64_t*)0x7fff001fef40 = v9809;

    // 0x140e9ac1d: add eax, 0x154248
    *(bytes<0>*)<sym> = t802;

    // 0x140e9ac5f: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t803;
    *(uint8_t*)0x7fff001fef66 = t804;
    *(uint8_t*)0x7fff001fef65 = t805;
    *(uint8_t*)0x7fff001fef64 = t806;
    *(uint8_t*)0x7fff001fef63 = t807;
    *(uint8_t*)0x7fff001fef62 = t808;
    *(uint8_t*)0x7fff001fef61 = t809;
    *(uint64_t*)0x7fff001fef60 = v10041;

    // 0x140e9ac83: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t810;
    *(uint8_t*)0x7fff001fef96 = t811;
    *(uint8_t*)0x7fff001fef95 = t812;
    *(uint8_t*)0x7fff001fef94 = t813;
    *(uint8_t*)0x7fff001fef93 = t814;
    *(uint8_t*)0x7fff001fef92 = t815;
    *(uint8_t*)0x7fff001fef91 = t816;
    *(uint64_t*)0x7fff001fef90 = v10078;

    // 0x140e9acca: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t817;
    *(uint8_t*)0x7fff001fef9e = t818;
    *(uint8_t*)0x7fff001fef9d = t819;
    *(uint8_t*)0x7fff001fef9c = t820;
    *(uint8_t*)0x7fff001fef9b = t821;
    *(uint8_t*)0x7fff001fef9a = t822;
    *(uint8_t*)0x7fff001fef99 = t823;
    *(uint64_t*)0x7fff001fef98 = v10162;

    // 0x140e9ad4b: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t824;
    *(uint8_t*)0x7fff001fefb6 = t825;
    *(uint8_t*)0x7fff001fefb5 = t826;
    *(uint8_t*)0x7fff001fefb4 = t827;
    *(uint8_t*)0x7fff001fefb3 = t828;
    *(uint8_t*)0x7fff001fefb2 = t829;
    *(uint8_t*)0x7fff001fefb1 = t830;
    *(uint64_t*)0x7fff001fefb0 = v10317;

    // 0x140e9ad53: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v10295;

    // 0x140e9ad75: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xb2;
    *(uint8_t*)0x7fff001fefe6 = 0xec;
    *(uint8_t*)0x7fff001fefe5 = 0x50;
    *(uint8_t*)0x7fff001fefe4 = 0x93;
    *(uint8_t*)0x7fff001fefe3 = 0xda;
    *(uint8_t*)0x7fff001fefe2 = 0x79;
    *(uint8_t*)0x7fff001fefe1 = 0xe2;
    *(uint64_t*)0x7fff001fefe0 = v10358;

    // 0x140e9adad: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x40;
    *(uint8_t*)0x7fff001fefe9 = 0x1;
    *(uint64_t*)0x7fff001fefe8 = v10411;

    // 0x1403e0f4f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xf;
    *(uint64_t*)0x7fff001fee38 = 0x1403e0f54;

    // 0x1403e0f5c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xf;
    *(uint64_t*)0x7fff001feff8 = 0x1403e0f60;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t844;
    *(uint8_t*)0x0 = t844;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t845;
    *(uint8_t*)0x0 = t845;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t846;
    *(uint8_t*)0x0 = t846;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t847;
    *(uint8_t*)0x0 = t847;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t848;
    *(uint8_t*)0x0 = t848;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t849;
    *(uint8_t*)0x0 = t849;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t850;
    *(uint8_t*)0x0 = t850;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t851;
    *(uint8_t*)0x0 = t851;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t856;
    *(uint8_t*)0x0 = t856;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t857;
    *(uint8_t*)0x0 = t857;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t860;
    *(uint8_t*)0x0 = t860;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t861;
    *(uint8_t*)0x0 = t861;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t862;
    *(uint8_t*)0x0 = t862;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t863;
    *(uint8_t*)0x0 = t863;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t864;
    *(uint8_t*)0x0 = t864;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t865;
    *(uint8_t*)0x0 = t865;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t866;
    *(uint8_t*)0x0 = t866;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t867;
    *(uint8_t*)0x0 = t867;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t868;
    *(uint8_t*)0x0 = t868;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t869;
    *(uint8_t*)0x0 = t869;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t870;
    *(uint8_t*)0x0 = t870;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;
```
