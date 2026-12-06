# Devirtualized pseudocode — chain driver_1404983d7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404983d7` |
| seed | `0xe122dbdd50baf1b9` |
| insns_emulated | `4000` |
| expected_insns | `1245` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x923ace792ecdcd01` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1139 |
| raw mem_writes | 6925 |
| stmts after lifting | 2762 |
| constant-only writes before fold | 1672 |
| constant-only writes after fold  | 1672 |
| byte-stores coalesced | 158 |
| stmts killed by DCE | 899 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.08 |

## Final register state (meta.final_regs)

```
   rax = 0x923ace792ecdb7f7
   rcx = 0x600000000400
   rdx = 0x1
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x923ace792ecdcd03
```

## CSE common sub-expressions

```
    t1 = (v3477 - v3289)
    t2 = (v3479 - v3470)
    t3 = (v3506 + v3498)
    t4 = (v4306 - v4299)
    t5 = (v5152 ^ v5148)
    t6 = (v5154 * v5148)
    t7 = (v5165 >> 0x3c)
    t8 = (v5174 >> 0x20)
    t9 = (v5176 >> (zext<64>(extract<7:0>(v5167)) & 0x3f))
   t10 = (v5183 ^ v5161)
   t11 = (v5199 ^ v5197)
   t12 = (v5201 * v5197)
   t13 = (v5212 >> 0x3c)
   t14 = (v5221 >> 0x20)
   t15 = (v5223 >> (zext<64>(extract<7:0>(v5214)) & 0x3f))
   t16 = (v5190 * v5148)
   t17 = (v5230 ^ v5208)
   t18 = (v5241 * v5197)
   t19 = (v5237 ^ v5248)
   t20 = (v5261 ^ v5259)
   t21 = (v5265 * v5259)
   t22 = (v5276 >> 0x3c)
   t23 = (v5285 >> 0x20)
   t24 = (v5287 >> (zext<64>(extract<7:0>(v5278)) & 0x3f))
   t25 = (v5301 + v5252)
   t26 = (v5294 ^ v5272)
   t27 = (v5311 * v5259)
   t28 = (v5318 ^ v5248)
   t29 = (v5329 ^ v5322)
   t30 = (v5340 ^ v5338)
   t31 = (v5342 * v5338)
   t32 = (v5353 >> 0x3c)
   t33 = (v5362 >> 0x20)
   t34 = (v5364 >> (zext<64>(extract<7:0>(v5355)) & 0x3f))
   t35 = (v5371 ^ v5349)
   t36 = (v5378 * v5338)
   t37 = (v5385 ^ v5248)
   t38 = (v5396 ^ v5389)
   t39 = (v5398 | v5331)
   t40 = concat(0x0, ((v5586 == 1) ? 0x1 : 0x0))
   t41 = (v5263 ^ v5590)
   t42 = (v5592 * v5590)
   t43 = (v5603 >> 0x3c)
   t44 = (v5612 >> 0x20)
   t45 = (v5614 >> (zext<64>(extract<7:0>(v5605)) & 0x3f))
   t46 = (v5621 ^ v5599)
   t47 = (v5628 * v5590)
   t48 = (v5635 ^ v5248)
   t49 = concat(0x0, ((v5661 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v5751)
   t51 = (v5303 * v5752)
   t52 = (v6019 - v5991)
   t53 = (v6145 - v6137)
   t54 = (v6155 + v6147)
   t55 = -(v6377)
   t56 = (v6387 - v6209)
   t57 = (v6637 + v6627)
   t58 = (v6673 + v6665)
   t59 = (v6687 ^ v6683)
   t60 = (v6689 * v6683)
   t61 = (v6700 >> 0x3c)
   t62 = (v6709 >> 0x20)
   t63 = (v6711 >> (zext<64>(extract<7:0>(v6702)) & 0x3f))
   t64 = (v6727 ^ v6725)
   t65 = (v6729 * v6725)
   t66 = (v6740 >> 0x3c)
   t67 = (v6749 >> 0x20)
   t68 = (v6751 >> (zext<64>(extract<7:0>(v6742)) & 0x3f))
   t69 = (v6718 ^ v6696)
   t70 = (v6765 * v6683)
   t71 = (v6758 ^ v6736)
   t72 = (v6776 * v6725)
   t73 = (v6772 ^ v6783)
   t74 = (v6840 ^ v6836)
   t75 = (v6842 * v6836)
   t76 = (v6853 >> 0x3c)
   t77 = (v6862 >> 0x20)
   t78 = (v6864 >> (zext<64>(extract<7:0>(v6855)) & 0x3f))
   t79 = (v6871 ^ v6849)
   t80 = (v6878 * v6836)
   t81 = (v6885 ^ v6783)
   t82 = concat(extract<63:8>(v6685), ((v6904 == 1) ? 0x1 : 0x0))
   t83 = (v6999 ^ v6997)
   t84 = (v7001 * v6997)
   t85 = (v7012 >> 0x3c)
   t86 = (v7021 >> 0x20)
   t87 = (v7023 >> (zext<64>(extract<7:0>(v7014)) & 0x3f))
   t88 = (v7030 ^ v7008)
   t89 = (v7061 * v6997)
   t90 = (v7068 ^ v6783)
   t91 = concat(0x7fff001fed, ((v7087 == 1) ? 0x1 : 0x0))
   t92 = (v7097 ^ v7095)
   t93 = (v7099 * v7095)
   t94 = (v7110 >> 0x3c)
   t95 = (v7119 >> 0x20)
   t96 = (v7121 >> (zext<64>(extract<7:0>(v7112)) & 0x3f))
   t97 = (v7128 ^ v7106)
   t98 = (v7158 * v7095)
   t99 = (v7165 ^ v6783)
  t100 = (v7187 - v6209)
  t101 = (v7221 + v7213)
  t102 = (v6209 + v2792)
  t103 = concat(extract<63:8>(v6685), (((v6904 == 1) ? 0x1 : 0x0) & ((v6830 == 1) ? 0x1 : 0x0)))
  t104 = concat(extract<63:8>(v6685), ((((v6904 == 1) ? 0x1 : 0x0) & ((v6830 == 1) ? 0x1 : 0x0)) & ((v7087 == 1) ? 0x1 : 0x0)))
  t105 = zext<?>(v7278)
  t106 = (v7255 + v7294)
  t107 = (v7325 - v7323)
  t108 = (v7408 * v7327)
  t109 = (v7427 - v7423)
  t110 = (v7327 - v7423)
  t111 = (v7423 + v7323)
  t112 = (v7495 & v7497)
  t113 = (v7499 + v7499)
  t114 = (v7514 + v7497)
  t115 = (v7516 - v7506)
  t116 = (v7534 - v7536)
  t117 = (v7546 * v7538)
  t118 = (v7554 & v7552)
  t119 = (v7524 & v7552)
  t120 = (v7570 >> 0x25)
  t121 = (v7497 >> 0x24)
  t122 = zext<?>(v7586)
  t123 = zext<?>(v7602)
  t124 = (v7526 & v7552)
  t125 = zext<?>(v7626)
  t126 = zext<?>(v7652)
  t127 = (v7653 << 0x25)
  t128 = (v7661 | v7611)
  t129 = (v7675 - v7536)
  t130 = (v7677 - v7548)
  t131 = (v7538 - v7548)
  t132 = (v7548 + v7536)
  t133 = concat(extract<63:8>(v7752), 0x1)
  t134 = (v7906 - v7139)
  t135 = (v7916 + v7139)
  t136 = (v7939 - v7941)
  t137 = (v7951 + v7941)
  t138 = (v8008 - v8001)
  t139 = (v8010 + v8018)
  t140 = (v8030 * v8020)
  t141 = (v8001 + v8032)
  t142 = (v8092 - v8142)
  t143 = (v8134 + v8150)
  t144 = (v8020 - v8032)
  t145 = (v8196 + v8188)
  t146 = (v8241 * v8028)
  t147 = (v8239 + v8249)
  t148 = (v8253 - v8249)
  t149 = (v8302 - v8304)
  t150 = (v8314 + v8304)
  t151 = (v8337 - v4366)
  t152 = (v8347 + v8339)
  t153 = (v8382 + v4386)
  t154 = (v8407 - v8405)
  t155 = (v8432 * v8405)
  t156 = (v8479 - v8477)
  t157 = (v7668 - v8477)
  t158 = (v8562 - v8560)
  t159 = (v8580 - v8560)
  t160 = (v8603 + v8595)
  t161 = concat(0xd5422bd9b185e1, ((v6904 == 1) ? 0x1 : 0x0))
  t162 = concat(0xd5422bd9b185e1, (((v6904 == 1) ? 0x1 : 0x0) & ((v7087 == 1) ? 0x1 : 0x0)))
  t163 = concat(0xd5422bd9b185e1, ((((v6904 == 1) ? 0x1 : 0x0) & ((v7087 == 1) ? 0x1 : 0x0)) & ((v6830 == 1) ? 0x1 : 0x0)))
  t164 = zext<?>(v8710)
  t165 = (v8795 - v8786)
  t166 = (v8797 + v8805)
  t167 = (v8815 * v8807)
  t168 = (v8786 + v8817)
  t169 = (v8833 - v8821)
  t170 = (v8835 + v8805)
  t171 = (v8855 - v8829)
  t172 = (v8879 + v8871)
  t173 = (v8970 + v8962)
  t174 = (v9106 * v9108)
  t175 = (v9114 * v9108)
  t176 = (v9120 + v9116)
  t177 = (v9122 + 0x4a632)
  t178 = (v9150 + v9142)
  t179 = (v9172 + v9164)
  t180 = (v9194 + v9186)
  t181 = (v9110 + v9067)
  t182 = (v9248 + v9240)
  t183 = (v9250 + v7304)
  t184 = extract<63:56>(v2048)
  t185 = extract<55:48>(v2048)
  t186 = extract<47:40>(v2048)
  t187 = extract<39:32>(v2048)
  t188 = extract<31:24>(v2048)
  t189 = extract<23:16>(v2048)
  t190 = extract<15:8>(v2048)
  t191 = extract<63:56>(v2050)
  t192 = extract<55:48>(v2050)
  t193 = extract<47:40>(v2050)
  t194 = extract<39:32>(v2050)
  t195 = extract<31:24>(v2050)
  t196 = extract<23:16>(v2050)
  t197 = extract<15:8>(v2050)
  t198 = extract<63:56>(v2054)
  t199 = extract<55:48>(v2054)
  t200 = extract<47:40>(v2054)
  t201 = extract<39:32>(v2054)
  t202 = extract<31:24>(v2054)
  t203 = extract<23:16>(v2054)
  t204 = extract<15:8>(v2054)
  t205 = extract<63:56>(v2058)
  t206 = extract<55:48>(v2058)
  t207 = extract<47:40>(v2058)
  t208 = extract<39:32>(v2058)
  t209 = extract<31:24>(v2058)
  t210 = extract<23:16>(v2058)
  t211 = extract<15:8>(v2058)
  t212 = extract<63:56>(v2056)
  t213 = extract<55:48>(v2056)
  t214 = extract<47:40>(v2056)
  t215 = extract<39:32>(v2056)
  t216 = extract<31:24>(v2056)
  t217 = extract<23:16>(v2056)
  t218 = extract<15:8>(v2056)
  t219 = extract<63:56>(v2051)
  t220 = extract<55:48>(v2051)
  t221 = extract<47:40>(v2051)
  t222 = extract<39:32>(v2051)
  t223 = extract<31:24>(v2051)
  t224 = extract<23:16>(v2051)
  t225 = extract<15:8>(v2051)
  t226 = extract<63:56>(v2053)
  t227 = extract<55:48>(v2053)
  t228 = extract<47:40>(v2053)
  t229 = extract<39:32>(v2053)
  t230 = extract<31:24>(v2053)
  t231 = extract<23:16>(v2053)
  t232 = extract<15:8>(v2053)
  t233 = extract<63:56>(v2055)
  t234 = extract<55:48>(v2055)
  t235 = extract<47:40>(v2055)
  t236 = extract<39:32>(v2055)
  t237 = extract<31:24>(v2055)
  t238 = extract<23:16>(v2055)
  t239 = extract<15:8>(v2055)
  t240 = extract<63:56>(v2057)
  t241 = extract<55:48>(v2057)
  t242 = extract<47:40>(v2057)
  t243 = extract<39:32>(v2057)
  t244 = extract<31:24>(v2057)
  t245 = extract<23:16>(v2057)
  t246 = extract<15:8>(v2057)
  t247 = extract<63:56>(v2403)
  t248 = extract<55:48>(v2403)
  t249 = extract<47:40>(v2403)
  t250 = extract<39:32>(v2403)
  t251 = extract<31:24>(v2403)
  t252 = extract<23:16>(v2403)
  t253 = extract<15:8>(v2403)
  t254 = extract<63:56>(v2059)
  t255 = extract<55:48>(v2059)
  t256 = extract<47:40>(v2059)
  t257 = extract<39:32>(v2059)
  t258 = extract<31:24>(v2059)
  t259 = extract<23:16>(v2059)
  t260 = extract<15:8>(v2059)
  t261 = extract<63:56>(v2049)
  t262 = extract<55:48>(v2049)
  t263 = extract<47:40>(v2049)
  t264 = extract<39:32>(v2049)
  t265 = extract<31:24>(v2049)
  t266 = extract<23:16>(v2049)
  t267 = extract<15:8>(v2049)
  t268 = extract<63:56>(v2967)
  t269 = extract<55:48>(v2967)
  t270 = extract<47:40>(v2967)
  t271 = extract<39:32>(v2967)
  t272 = extract<31:24>(v2967)
  t273 = extract<23:16>(v2967)
  t274 = extract<15:8>(v2967)
  t275 = extract<63:56>(v3002)
  t276 = extract<55:48>(v3002)
  t277 = extract<47:40>(v3002)
  t278 = extract<39:32>(v3002)
  t279 = extract<31:24>(v3002)
  t280 = extract<23:16>(v3002)
  t281 = extract<15:8>(v3002)
  t282 = extract<63:56>(v3028)
  t283 = extract<55:48>(v3028)
  t284 = extract<47:40>(v3028)
  t285 = extract<39:32>(v3028)
  t286 = extract<31:24>(v3028)
  t287 = extract<23:16>(v3028)
  t288 = extract<15:8>(v3028)
  t289 = extract<63:56>(v3041)
  t290 = extract<55:48>(v3041)
  t291 = extract<47:40>(v3041)
  t292 = extract<39:32>(v3041)
  t293 = extract<31:24>(v3041)
  t294 = extract<23:16>(v3041)
  t295 = extract<15:8>(v3041)
  t296 = extract<63:56>(v3067)
  t297 = extract<55:48>(v3067)
  t298 = extract<47:40>(v3067)
  t299 = extract<39:32>(v3067)
  t300 = extract<31:24>(v3067)
  t301 = extract<23:16>(v3067)
  t302 = extract<15:8>(v3067)
  t303 = extract<63:56>(v3082)
  t304 = extract<55:48>(v3082)
  t305 = extract<47:40>(v3082)
  t306 = extract<39:32>(v3082)
  t307 = extract<31:24>(v3082)
  t308 = extract<23:16>(v3082)
  t309 = extract<15:8>(v3082)
  t310 = extract<63:56>(v3095)
  t311 = extract<55:48>(v3095)
  t312 = extract<47:40>(v3095)
  t313 = extract<39:32>(v3095)
  t314 = extract<31:24>(v3095)
  t315 = extract<23:16>(v3095)
  t316 = extract<15:8>(v3095)
  t317 = extract<63:56>(v3108)
  t318 = extract<55:48>(v3108)
  t319 = extract<47:40>(v3108)
  t320 = extract<39:32>(v3108)
  t321 = extract<31:24>(v3108)
  t322 = extract<23:16>(v3108)
  t323 = extract<15:8>(v3108)
  t324 = extract<63:56>(v3121)
  t325 = extract<55:48>(v3121)
  t326 = extract<47:40>(v3121)
  t327 = extract<39:32>(v3121)
  t328 = extract<31:24>(v3121)
  t329 = extract<23:16>(v3121)
  t330 = extract<15:8>(v3121)
  t331 = extract<63:56>(v3134)
  t332 = extract<55:48>(v3134)
  t333 = extract<47:40>(v3134)
  t334 = extract<39:32>(v3134)
  t335 = extract<31:24>(v3134)
  t336 = extract<23:16>(v3134)
  t337 = extract<15:8>(v3134)
  t338 = extract<63:56>(v3173)
  t339 = extract<55:48>(v3173)
  t340 = extract<47:40>(v3173)
  t341 = extract<39:32>(v3173)
  t342 = extract<31:24>(v3173)
  t343 = extract<23:16>(v3173)
  t344 = extract<15:8>(v3173)
  t345 = (v5639 - v5646)
  t346 = (extract<31:0>(v5692) & extract<31:0>(v5588))
  t347 = extract<63:56>(v5752)
  t348 = extract<55:48>(v5752)
  t349 = extract<47:40>(v5752)
  t350 = extract<39:32>(v5752)
  t351 = extract<31:24>(v5751)
  t352 = extract<23:16>(v5751)
  t353 = extract<15:8>(v5751)
  t354 = (v6815 - v6822)
  t355 = (v6889 - v6896)
  t356 = (v7072 - v7079)
  t357 = extract<63:56>(v7169)
  t358 = extract<55:48>(v7169)
  t359 = extract<47:40>(v7169)
  t360 = extract<39:32>(v7169)
  t361 = extract<31:24>(v7169)
  t362 = extract<23:16>(v7169)
  t363 = extract<15:8>(v7169)
  t364 = ((((v6904 == 1) ? 0x1 : 0x0) & ((v6830 == 1) ? 0x1 : 0x0)) & ((v7087 == 1) ? 0x1 : 0x0))
  t365 = zext<?>(v7277)
  t366 = extract<63:56>(v7304)
  t367 = extract<55:48>(v7304)
  t368 = extract<47:40>(v7304)
  t369 = extract<39:32>(v7304)
  t370 = extract<31:24>(v7304)
  t371 = extract<23:16>(v7304)
  t372 = extract<15:8>(v7304)
  t373 = extract<63:56>(v7378)
  t374 = extract<55:48>(v7378)
  t375 = extract<47:40>(v7378)
  t376 = extract<39:32>(v7378)
  t377 = (extract<31:0>(v7579) & 0x629558d)
  t378 = (v7563 - v7556)
  t379 = (extract<31:0>(v7572) + zext<?>(v7596))
  t380 = (v7563 - v7611)
  t381 = (v7602 - (v7586 + zext<?>(v7620)))
  t382 = (v7626 + 0x314aac6)
  t383 = extract<63:56>(v7810)
  t384 = extract<55:48>(v7810)
  t385 = extract<47:40>(v7810)
  t386 = extract<39:32>(v7810)
  t387 = extract<31:24>(v7810)
  t388 = extract<23:16>(v7810)
  t389 = extract<15:8>(v7810)
  t390 = extract<63:56>(v7487)
  t391 = extract<55:48>(v7487)
  t392 = extract<47:40>(v7487)
  t393 = extract<39:32>(v7487)
  t394 = extract<31:24>(v7487)
  t395 = extract<23:16>(v7487)
  t396 = extract<15:8>(v7487)
  t397 = extract<63:56>(v7752)
  t398 = extract<55:48>(v7752)
  t399 = extract<47:40>(v7752)
  t400 = extract<39:32>(v7752)
  t401 = extract<31:24>(v7752)
  t402 = extract<23:16>(v7752)
  t403 = extract<15:8>(v7752)
  t404 = extract<63:56>(v7920)
  t405 = extract<55:48>(v7920)
  t406 = extract<47:40>(v7920)
  t407 = extract<39:32>(v7920)
  t408 = extract<31:24>(v7920)
  t409 = extract<23:16>(v7920)
  t410 = extract<15:8>(v7920)
  t411 = extract<63:56>(v7955)
  t412 = extract<55:48>(v7955)
  t413 = extract<47:40>(v7955)
  t414 = extract<39:32>(v7955)
  t415 = extract<31:24>(v7955)
  t416 = extract<23:16>(v7955)
  t417 = extract<15:8>(v7955)
  t418 = extract<63:56>(v8212)
  t419 = extract<55:48>(v8212)
  t420 = extract<47:40>(v8212)
  t421 = extract<39:32>(v8212)
  t422 = extract<31:24>(v8212)
  t423 = extract<23:16>(v8212)
  t424 = extract<15:8>(v8212)
  t425 = extract<63:56>(v8283)
  t426 = extract<55:48>(v8283)
  t427 = extract<47:40>(v8283)
  t428 = extract<39:32>(v8283)
  t429 = extract<31:24>(v8283)
  t430 = extract<23:16>(v8283)
  t431 = extract<15:8>(v8283)
  t432 = extract<63:56>(v8318)
  t433 = extract<55:48>(v8318)
  t434 = extract<47:40>(v8318)
  t435 = extract<39:32>(v8318)
  t436 = extract<31:24>(v8318)
  t437 = extract<23:16>(v8318)
  t438 = extract<15:8>(v8318)
  t439 = extract<63:56>(v8386)
  t440 = extract<55:48>(v8386)
  t441 = extract<47:40>(v8386)
  t442 = extract<39:32>(v8386)
  t443 = extract<31:24>(v8386)
  t444 = extract<23:16>(v8386)
  t445 = extract<15:8>(v8386)
  t446 = extract<63:56>(v8458)
  t447 = extract<55:48>(v8458)
  t448 = extract<47:40>(v8458)
  t449 = extract<39:32>(v8458)
  t450 = extract<31:24>(v8458)
  t451 = extract<23:16>(v8458)
  t452 = extract<15:8>(v8458)
  t453 = extract<63:56>(v8541)
  t454 = extract<55:48>(v8541)
  t455 = extract<47:40>(v8541)
  t456 = extract<39:32>(v8541)
  t457 = extract<31:24>(v8541)
  t458 = extract<23:16>(v8541)
  t459 = extract<15:8>(v8541)
  t460 = ((((v6904 == 1) ? 0x1 : 0x0) & ((v7087 == 1) ? 0x1 : 0x0)) & ((v6830 == 1) ? 0x1 : 0x0))
  t461 = zext<?>(v8709)
  t462 = extract<63:56>(v8645)
  t463 = extract<55:48>(v8645)
  t464 = extract<47:40>(v8645)
  t465 = extract<39:32>(v8645)
  t466 = extract<31:24>(v8645)
  t467 = extract<23:16>(v8645)
  t468 = extract<15:8>(v8645)
  t469 = extract<63:56>(v8893)
  t470 = extract<55:48>(v8893)
  t471 = extract<47:40>(v8893)
  t472 = extract<39:32>(v8893)
  t473 = extract<31:24>(v8893)
  t474 = extract<23:16>(v8893)
  t475 = extract<15:8>(v8893)
  t476 = extract<7:0>(v9326)
  t477 = (0x2 * extract<7:0>(v9326))
  t478 = (0x3 * extract<7:0>(v9326))
  t479 = (0x4 * extract<7:0>(v9326))
  t480 = (0x5 * extract<7:0>(v9326))
  t481 = (0x6 * extract<7:0>(v9326))
  t482 = (0x7 * extract<7:0>(v9326))
  t483 = (0x8 * extract<7:0>(v9326))
  t484 = (0x9 * extract<7:0>(v9326))
  t485 = (0xa * extract<7:0>(v9326))
  t486 = (0xb * extract<7:0>(v9326))
  t487 = (0xc * extract<7:0>(v9326))
  t488 = (0xd * extract<7:0>(v9326))
  t489 = (0xe * extract<7:0>(v9326))
  t490 = (0xf * extract<7:0>(v9326))
  t491 = (0x10 * extract<7:0>(v9326))
  t492 = (0x11 * extract<7:0>(v9326))
  t493 = (0x12 * extract<7:0>(v9326))
  t494 = (0x13 * extract<7:0>(v9326))
  t495 = (0x14 * extract<7:0>(v9326))
  t496 = (0x15 * extract<7:0>(v9326))
  t497 = (0x16 * extract<7:0>(v9326))
  t498 = (0x17 * extract<7:0>(v9326))
  t499 = (0x18 * extract<7:0>(v9326))
  t500 = (0x19 * extract<7:0>(v9326))
  t501 = (0x1a * extract<7:0>(v9326))
  t502 = (0x1b * extract<7:0>(v9326))
  t503 = (0x1c * extract<7:0>(v9326))
  t504 = (0x1d * extract<7:0>(v9326))
  t505 = (0x1e * extract<7:0>(v9326))
  t506 = (0x1f * extract<7:0>(v9326))
  t507 = (0x20 * extract<7:0>(v9326))
  t508 = (0x21 * extract<7:0>(v9326))
  t509 = (0x22 * extract<7:0>(v9326))
  t510 = (0x23 * extract<7:0>(v9326))
  t511 = (0x24 * extract<7:0>(v9326))
  t512 = (0x25 * extract<7:0>(v9326))
  t513 = (0x26 * extract<7:0>(v9326))
  t514 = (0x27 * extract<7:0>(v9326))
  t515 = (0x28 * extract<7:0>(v9326))
  t516 = (0x29 * extract<7:0>(v9326))
  t517 = (0x2a * extract<7:0>(v9326))
  t518 = (0x2b * extract<7:0>(v9326))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140083350: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1422ef472: mov rbp, rsp
    rbp = v2770;

    // 0x1422ef47c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1422ef487: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1422ef4c3: mov r10, rdx
    r10 = v2852;

    // 0x1422ef4dc: mov rbx, rdx
    rbx = v2884;

    // 0x1422ef4f1: mov rsi, rdx
    rsi = v2905;

    // 0x1422ef4f4: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1422ef510: mov rdx, rcx
    rdx = v2920;

    // 0x1422ef513: mov r11, rcx
    r11 = v2920;

    // 0x1422ef519: mov rcx, rdx
    rcx = v2926;

    // 0x1422ef51c: mov r14, rdx
    r14 = v2926;

    // 0x1422ef533: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1422ef543: mov r9, rsi
    r9 = v2907;

    // 0x1422ef549: add rax, rdx
    rax = v2986;

    // 0x1422ef54c: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1422ef561: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1422ef56d: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x1422ef57c: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1422ef58b: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1422ef59a: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1422ef5a2: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x1422ef5b1: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x1422ef5c0: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1422ef5cf: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1422ef5de: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1422ef60b: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1422ef635: mov rax, r14
    rax = v2936;

    // 0x1422ef653: add rdx, rcx
    rdx = v3243;

    // 0x1422ef674: mov r14, rdi
    r14 = v2909;

    // 0x1422ef706: mov rcx, r8
    rcx = v3041;

    // 0x1422ef709: sub rcx, r14
    rcx = t1;

    // 0x1422ef713: sub rcx, rax
    rcx = t2;

    // 0x1422ef720: add r8, rcx
    r8 = t3;

    // 0x1422ef727: add r8, rax
    r8 = v3470;

    // 0x1422ef75f: mov rdx, rdi
    rdx = v3555;

    // 0x1422ef76c: sub rdx, rcx
    rdx = v3589;

    // 0x1422ef77f: add r8, rcx
    r8 = v3619;

    // 0x1422ef786: add r8, rax
    r8 = v3627;

    // 0x1422ef792: mov rdi, rsi
    rdi = v3080;

    // 0x1422ef7ad: mov rax, r8
    rax = v3694;

    // 0x1422ef7bb: mov r10, r15
    r10 = v3707;

    // 0x1422ef7cd: add r10, rcx
    r10 = v3720;

    // 0x1422ef7d7: mov r12, r10
    r12 = v3735;

    // 0x1422ef7da: add r10, rax
    r10 = v3700;

    // 0x1422ef81a: mov rcx, r10
    rcx = v3756;

    // 0x1422ef87f: mov rax, qword ptr [rbp - 0xa8]
    rax = v3080;

    // 0x1422ef8a8: mov rax, r11
    rax = v3773;

    // 0x1422ef8c3: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3251;

    // 0x1422ef8c7: mov r8, qword ptr [rbp - 0x28]
    r8 = v3291;

    // 0x1422ef92e: mov rax, qword ptr [rbp - 0xb0]
    rax = v3082;

    // 0x1422ef935: sub rax, rsi
    rax = t4;

    // 0x1422ef947: mov r14, qword ptr [rbp - 0x30]
    r14 = v2805;

    // 0x1422ef94e: lea rdx, [rax + rsi]
    rdx = v4299;

    // 0x1422ef952: mov rdi, rsi
    rdi = v4299;

    // 0x1422ef997: sub r13, rax
    r13 = v4405;

    // 0x1422ef99a: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2852;

    // 0x1422ef9a2: add rdx, rsi
    rdx = v4331;

    // 0x1422ef9a5: sub r13, rsi
    r13 = v4413;

    // 0x1422ef9a8: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2886;

    // 0x1422ef9b0: add r13, rdx
    r13 = v4427;

    // 0x1422ef9c0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2926;

    // 0x1422ef9c4: mov rax, rdx
    rax = v4466;

    // 0x1422ef9e0: imul rcx, rax
    rcx = v4480;

    // 0x1422ef9e4: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3289;

    // 0x1422efa02: mov rcx, rdx
    rcx = v4466;

    // 0x1422efa15: imul rsi, rax
    rsi = v4553;

    // 0x1422efa33: mov rcx, rdx
    rcx = v4466;

    // 0x1422efa46: imul rsi, rax
    rsi = v4613;

    // 0x1422efa64: mov rcx, rdx
    rcx = v4466;

    // 0x1422efa77: imul rsi, rax
    rsi = v4673;

    // 0x1422efa95: mov rcx, rdx
    rcx = v4466;

    // 0x1422efaa8: imul rsi, rax
    rsi = v4733;

    // 0x1422efad3: imul rcx, rax
    rcx = v4791;

    // 0x1422efafb: mov r9, rcx
    r9 = v4841;

    // 0x1422efb18: mov r11, rcx
    r11 = v4862;

    // 0x1422efb1b: mov rcx, rdi
    rcx = v4503;

    // 0x1422efb56: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3054;

    // 0x1422efb5d: mov rdi, r8
    rdi = v4924;

    // 0x1422efb66: sub rsi, rdx
    rsi = v4936;

    // 0x1422efbaf: sub rcx, rax
    rcx = v5009;

    // 0x1422efbd9: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3337;

    // 0x1422efbe0: mov rax, r9
    rax = v5071;

    // 0x1422efbed: mov r11, rsi
    r11 = v5100;

    // 0x1422efc1e: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3028;

    // 0x1422efc25: mov rsi, r10
    rsi = v5150;

    // 0x1422efc28: xor rsi, rdi
    rsi = t5;

    // 0x1422efc2b: imul rsi, rdi
    rsi = t6;

    // 0x1422efc2f: mov rcx, rsi
    rcx = v5161;

    // 0x1422efc32: shr rcx, 0x3c
    rcx = t7;

    // 0x1422efc36: mov r8, rsi
    r8 = v5161;

    // 0x1422efc39: shr r8, 0x20
    r8 = t8;

    // 0x1422efc3d: shr r8, cl
    r8 = t9;

    // 0x1422efc40: xor r8, rsi
    r8 = t10;

    // 0x1422efc4d: mov rbx, r10
    rbx = v5150;

    // 0x1422efc50: xor rbx, r9
    rbx = t11;

    // 0x1422efc53: imul rbx, r9
    rbx = t12;

    // 0x1422efc57: mov rcx, rbx
    rcx = v5208;

    // 0x1422efc5a: shr rcx, 0x3c
    rcx = t13;

    // 0x1422efc5e: mov rsi, rbx
    rsi = v5208;

    // 0x1422efc61: shr rsi, 0x20
    rsi = t14;

    // 0x1422efc65: shr rsi, cl
    rsi = t15;

    // 0x1422efc68: imul r8, rdi
    r8 = t16;

    // 0x1422efc6c: xor rsi, rbx
    rsi = t17;

    // 0x1422efc6f: imul rsi, r9
    rsi = t18;

    // 0x1422efc73: xor r8, rsi
    r8 = t19;

    // 0x1422efc80: mov rbx, r10
    rbx = v5150;

    // 0x1422efc83: mov rdi, r10
    rdi = v5150;

    // 0x1422efc86: xor rbx, r9
    rbx = t20;

    // 0x1422efc89: imul rbx, r9
    rbx = t21;

    // 0x1422efc8d: mov rcx, rbx
    rcx = v5272;

    // 0x1422efc90: shr rcx, 0x3c
    rcx = t22;

    // 0x1422efc94: mov r15, rbx
    r15 = v5272;

    // 0x1422efc97: shr r15, 0x20
    r15 = t23;

    // 0x1422efc9b: shr r15, cl
    r15 = t24;

    // 0x1422efca8: add r14, r8
    r14 = t25;

    // 0x1422efcab: xor r15, rbx
    r15 = t26;

    // 0x1422efcae: imul r15, r9
    r15 = t27;

    // 0x1422efcb2: xor r15, rsi
    r15 = t28;

    // 0x1422efcbf: xor r8, r15
    r8 = t29;

    // 0x1422efccc: mov rbx, r10
    rbx = v5150;

    // 0x1422efccf: xor rbx, r9
    rbx = t30;

    // 0x1422efcd2: imul rbx, r9
    rbx = t31;

    // 0x1422efcd6: mov rcx, rbx
    rcx = v5349;

    // 0x1422efcd9: shr rcx, 0x3c
    rcx = t32;

    // 0x1422efcdd: mov r15, rbx
    r15 = v5349;

    // 0x1422efce0: shr r15, 0x20
    r15 = t33;

    // 0x1422efce4: shr r15, cl
    r15 = t34;

    // 0x1422efce7: xor r15, rbx
    r15 = t35;

    // 0x1422efcea: imul r15, r9
    r15 = t36;

    // 0x1422efcee: xor r15, rsi
    r15 = t37;

    // 0x1422efcfb: xor rcx, r15
    rcx = t38;

    // 0x1422efcfe: mov r10, qword ptr [rbp - 0x68]
    r10 = v2886;

    // 0x1422efd0d: mov r9, qword ptr [rbp - 0x30]
    r9 = v2805;

    // 0x1422efd24: mov rax, qword ptr [rbp - 0x10]
    rax = v5081;

    // 0x1422efd4a: add rdx, r9
    rdx = v5489;

    // 0x1422efd51: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4954;

    // 0x1422efd79: or rcx, r8
    rcx = t39;

    // 0x1422efd7c: sete bl
    rbx = t40;

    // 0x1422efd89: xor rdi, r8
    rdi = t41;

    // 0x1422efd8c: imul rdi, r8
    rdi = t42;

    // 0x1422efd90: mov rcx, rdi
    rcx = v5599;

    // 0x1422efd93: shr rcx, 0x3c
    rcx = t43;

    // 0x1422efd97: mov r15, rdi
    r15 = v5599;

    // 0x1422efd9a: shr r15, 0x20
    r15 = t44;

    // 0x1422efd9e: shr r15, cl
    r15 = t45;

    // 0x1422efda1: xor r15, rdi
    r15 = t46;

    // 0x1422efda4: imul r15, r8
    r15 = t47;

    // 0x1422efda8: xor r15, rsi
    r15 = t48;

    // 0x1422efdcd: mov rax, qword ptr [rbp - 0x48]
    rax = v3375;

    // 0x1422efdd6: sete sil
    rsi = t49;

    // 0x1422efdda: mov r15, rsi
    r15 = v5690;

    // 0x1422efde7: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3080;

    // 0x1422efdee: mov r9, r10
    r9 = v5696;

    // 0x1422efdf1: xor r9, rsi
    r9 = v5694;

    // 0x1422efdf8: mov rcx, r9
    rcx = v5707;

    // 0x1422efdff: mov r8, r9
    r8 = v5707;

    // 0x1422efe13: mov rax, qword ptr [rbp - 0x58]
    rax = v3639;

    // 0x1422efe1b: and r15d, ebx
    r15 = t50;

    // 0x1422efe33: mov r11, r10
    r11 = v5696;

    // 0x1422efe36: mov rax, r10
    rax = v5696;

    // 0x1422efe39: xor r11, r9
    r11 = v5781;

    // 0x1422efe40: mov rcx, r11
    rcx = v5794;

    // 0x1422efe47: mov rsi, r11
    rsi = v5794;

    // 0x1422efe65: mov r11, r10
    r11 = v5696;

    // 0x1422efe68: xor r11, r9
    r11 = v5841;

    // 0x1422efe6f: mov rcx, r11
    rcx = v5852;

    // 0x1422efe76: mov rbx, r11
    rbx = v5852;

    // 0x1422efeb1: mov r11, r10
    r11 = v5696;

    // 0x1422efeb4: xor r11, rsi
    r11 = v5924;

    // 0x1422efebb: mov rcx, r11
    rcx = v5935;

    // 0x1422efec2: mov rbx, r11
    rbx = v5935;

    // 0x1422efee3: imul r14, r15
    r14 = t51;

    // 0x1422efee7: mov r12, qword ptr [rbp - 0x30]
    r12 = v2805;

    // 0x1422efeee: mov r10, qword ptr [rbp - 0x40]
    r10 = v2984;

    // 0x1422eff03: sub rsi, r14
    rsi = t52;

    // 0x1422eff17: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4513;

    // 0x1422eff2a: mov r10, rcx
    r10 = v6050;

    // 0x1422eff3b: xor rax, rdx
    rax = v6070;

    // 0x1422eff42: mov rcx, rax
    rcx = v6079;

    // 0x1422eff49: mov r11, rax
    r11 = v6079;

    // 0x1422eff64: add rsi, r14
    rsi = v5991;

    // 0x1422eff67: mov rcx, r11
    rcx = v6119;

    // 0x1422eff6a: sub rcx, rsi
    rcx = t53;

    // 0x1422eff77: add r15, rcx
    r15 = t54;

    // 0x1422eff84: mov r8, r9
    r8 = v6044;

    // 0x1422eff8e: mov rcx, r8
    rcx = v6176;

    // 0x1422eff95: mov rdx, r8
    rdx = v6176;

    // 0x1422effa3: add r15, rsi
    r15 = v6137;

    // 0x1422effb7: mov r8, r9
    r8 = v6044;

    // 0x1422effc1: mov rcx, r8
    rcx = v6239;

    // 0x1422effc8: mov rsi, r8
    rsi = v6239;

    // 0x1422effe6: mov r8, r9
    r8 = v6044;

    // 0x1422effe9: mov rax, r9
    rax = v6044;

    // 0x1422efff3: mov rcx, r8
    rcx = v6299;

    // 0x1422efffa: mov r9, r8
    r9 = v6299;

    // 0x1422f0028: mov r10, qword ptr [rbp - 0x38]
    r10 = v2852;

    // 0x1422f0032: mov r14, r12
    r14 = v5995;

    // 0x1422f0035: mov r11, r15
    r11 = v6209;

    // 0x1422f0038: neg r11
    r11 = t55;

    // 0x1422f0045: sub rbx, r15
    rbx = t56;

    // 0x1422f006c: mov r8, rax
    r8 = v6290;

    // 0x1422f006f: mov r12, rax
    r12 = v6290;

    // 0x1422f0080: mov rcx, r8
    rcx = v6458;

    // 0x1422f0087: mov r9, r8
    r9 = v6458;

    // 0x1422f00ce: mov rdi, r12
    rdi = v6438;

    // 0x1422f00d8: mov rcx, rdi
    rcx = v6567;

    // 0x1422f00df: mov r8, rdi
    r8 = v6567;

    // 0x1422f00fa: mov rcx, r11
    rcx = v6379;

    // 0x1422f00fd: sub rcx, rbx
    rcx = v6625;

    // 0x1422f010d: add rsi, rcx
    rsi = t57;

    // 0x1422f0114: sub r11, rbx
    r11 = v6379;

    // 0x1422f0117: sub r11, rsi
    r11 = v6657;

    // 0x1422f0124: add r10, r11
    r10 = t58;

    // 0x1422f0131: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3028;

    // 0x1422f0138: mov r8, r9
    r8 = v6685;

    // 0x1422f013b: xor r8, rdi
    r8 = t59;

    // 0x1422f013e: imul r8, rdi
    r8 = t60;

    // 0x1422f0142: mov rcx, r8
    rcx = v6696;

    // 0x1422f0145: shr rcx, 0x3c
    rcx = t61;

    // 0x1422f0149: mov rdx, r8
    rdx = v6696;

    // 0x1422f014c: shr rdx, 0x20
    rdx = t62;

    // 0x1422f0150: shr rdx, cl
    rdx = t63;

    // 0x1422f015d: mov r13, r9
    r13 = v6685;

    // 0x1422f0160: xor r13, r12
    r13 = t64;

    // 0x1422f0163: imul r13, r12
    r13 = t65;

    // 0x1422f0167: mov rcx, r13
    rcx = v6736;

    // 0x1422f016a: shr rcx, 0x3c
    rcx = t66;

    // 0x1422f016e: mov r11, r13
    r11 = v6736;

    // 0x1422f0171: shr r11, 0x20
    r11 = t67;

    // 0x1422f0175: shr r11, cl
    r11 = t68;

    // 0x1422f0178: xor rdx, r8
    rdx = t69;

    // 0x1422f017b: imul rdx, rdi
    rdx = t70;

    // 0x1422f017f: xor r11, r13
    r11 = t71;

    // 0x1422f0182: imul r11, r12
    r11 = t72;

    // 0x1422f0186: mov r13, qword ptr [rbp - 0x68]
    r13 = v2886;

    // 0x1422f019e: xor rdx, r11
    rdx = t73;

    // 0x1422f01bc: mov r14, r9
    r14 = v6685;

    // 0x1422f01bf: mov rdi, r9
    rdi = v6685;

    // 0x1422f01c2: xor rdi, rdx
    rdi = t74;

    // 0x1422f01c5: imul rdi, rdx
    rdi = t75;

    // 0x1422f01c9: mov rcx, rdi
    rcx = v6849;

    // 0x1422f01cc: shr rcx, 0x3c
    rcx = t76;

    // 0x1422f01d0: mov r8, rdi
    r8 = v6849;

    // 0x1422f01d3: shr r8, 0x20
    r8 = t77;

    // 0x1422f01d7: shr r8, cl
    r8 = t78;

    // 0x1422f01da: xor r8, rdi
    r8 = t79;

    // 0x1422f01dd: imul r8, rdx
    r8 = t80;

    // 0x1422f01e1: xor r8, r11
    r8 = t81;

    // 0x1422f01fb: mov rax, qword ptr [rbp - 0x98]
    rax = v4573;

    // 0x1422f0217: mov rax, qword ptr [rbp - 0x90]
    rax = v4633;

    // 0x1422f0233: mov rax, qword ptr [rbp - 0x88]
    rax = v4693;

    // 0x1422f024f: mov rax, qword ptr [rbp - 0x80]
    rax = v4753;

    // 0x1422f0268: mov rax, qword ptr [rbp - 0x78]
    rax = v4811;

    // 0x1422f0274: sete r9b
    r9 = t82;

    // 0x1422f0289: mov rdi, r14
    rdi = v6838;

    // 0x1422f028c: xor rdi, rdx
    rdi = t83;

    // 0x1422f028f: imul rdi, rdx
    rdi = t84;

    // 0x1422f0293: mov rcx, rdi
    rcx = v7008;

    // 0x1422f0296: shr rcx, 0x3c
    rcx = t85;

    // 0x1422f029a: mov r8, rdi
    r8 = v7008;

    // 0x1422f029d: shr r8, 0x20
    r8 = t86;

    // 0x1422f02a1: shr r8, cl
    r8 = t87;

    // 0x1422f02ab: mov rax, qword ptr [rbp - 0x130]
    rax = v5407;

    // 0x1422f02bc: mov rax, qword ptr [rbp - 0x10]
    rax = v5450;

    // 0x1422f02ca: xor r8, rdi
    r8 = t88;

    // 0x1422f02cd: imul r8, rdx
    r8 = t89;

    // 0x1422f02d1: xor r8, r11
    r8 = t90;

    // 0x1422f02e1: sete r12b
    r12 = t91;

    // 0x1422f02f3: mov r8, r14
    r8 = v6838;

    // 0x1422f02f6: xor r8, rdx
    r8 = t92;

    // 0x1422f02f9: imul r8, rdx
    r8 = t93;

    // 0x1422f02fd: mov rcx, r8
    rcx = v7106;

    // 0x1422f0300: shr rcx, 0x3c
    rcx = t94;

    // 0x1422f0304: mov rdi, r8
    rdi = v7106;

    // 0x1422f0307: shr rdi, 0x20
    rdi = t95;

    // 0x1422f030b: shr rdi, cl
    rdi = t96;

    // 0x1422f030e: mov rax, qword ptr [rbp - 0x18]
    rax = v5512;

    // 0x1422f0312: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5491;

    // 0x1422f031a: mov rax, qword ptr [rbp - 0x28]
    rax = v5489;

    // 0x1422f031e: mov rcx, qword ptr [rbp - 0x138]
    rcx = v5544;

    // 0x1422f0330: xor rdi, r8
    rdi = t97;

    // 0x1422f0333: imul rdi, rdx
    rdi = t98;

    // 0x1422f0337: xor rdi, r11
    rdi = t99;

    // 0x1422f033e: mov rax, rdi
    rax = v7169;

    // 0x1422f0341: sub rax, r15
    rax = t100;

    // 0x1422f0344: sub rax, rbx
    rax = v7189;

    // 0x1422f0347: sub rax, r10
    rax = v7197;

    // 0x1422f034a: sub rax, rsi
    rax = v7205;

    // 0x1422f0357: add rcx, rax
    rcx = t101;

    // 0x1422f035a: add r15, qword ptr [rbp - 0xf0]
    r15 = t102;

    // 0x1422f0361: add r15, rbx
    r15 = v7231;

    // 0x1422f0364: add r15, rsi
    r15 = v7239;

    // 0x1422f0367: add r15, r10
    r15 = v7247;

    // 0x1422f036a: and r9b, byte ptr [rbp - 0x38]
    r9 = t103;

    // 0x1422f036e: and r9b, r12b
    r9 = t104;

    // 0x1422f0371: movzx eax, r9b
    rax = t105;

    // 0x1422f037c: mov rdi, rax
    rdi = v7281;

    // 0x1422f0389: add r15, rax
    r15 = t106;

    // 0x1422f038c: add r15, rcx
    r15 = v7296;

    // 0x1422f0393: mov r8, qword ptr [rbp - 0x60]
    r8 = v3015;

    // 0x1422f0397: mov rbx, qword ptr [rbp - 0x188]
    rbx = v2967;

    // 0x1422f039e: sub rbx, r8
    rbx = t107;

    // 0x1422f03a1: mov rax, qword ptr [rbp - 0x48]
    rax = v6001;

    // 0x1422f03a5: or rax, qword ptr [rbp - 0x40]
    rax = v6050;

    // 0x1422f03ad: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5752;

    // 0x1422f03b1: or rcx, qword ptr [rbp - 0x50]
    rcx = v7355;

    // 0x1422f03b5: or rcx, rax
    rcx = v7357;

    // 0x1422f03b8: or rcx, qword ptr [rbp - 0x20]
    rcx = v7364;

    // 0x1422f03bc: mov rdx, rcx
    rdx = v7371;

    // 0x1422f03bf: mov rax, qword ptr [rbp - 0x30]
    rax = v2805;

    // 0x1422f03cb: mov rax, r14
    rax = v7139;

    // 0x1422f03d1: mov rcx, rdx
    rcx = v7378;

    // 0x1422f03d4: mov rsi, rdx
    rsi = v7378;

    // 0x1422f03db: imul rcx, rbx
    rcx = t108;

    // 0x1422f03e2: sub rax, rcx
    rax = t109;

    // 0x1422f03e5: sub rbx, rcx
    rbx = t110;

    // 0x1422f03e8: add rcx, r8
    rcx = t111;

    // 0x1422f03eb: mov r12, qword ptr [rbp - 0xc0]
    r12 = v6798;

    // 0x1422f03f6: add rcx, rax
    rcx = v7451;

    // 0x1422f03f9: sub rbx, rax
    rbx = v7443;

    // 0x1422f0400: mov r15, rdi
    r15 = v7292;

    // 0x1422f0403: add rbx, rcx
    rbx = v7465;

    // 0x1422f0410: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3067;

    // 0x1422f0417: and rax, r11
    rax = t112;

    // 0x1422f041a: add rax, rax
    rax = t113;

    // 0x1422f0427: add rdx, r11
    rdx = t114;

    // 0x1422f042a: mov rcx, rdx
    rcx = v7516;

    // 0x1422f042d: sub rdx, rax
    rdx = t115;

    // 0x1422f0430: mov r9, qword ptr [rbp - 0x198]
    r9 = v3002;

    // 0x1422f0437: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3082;

    // 0x1422f043e: sub r9, r13
    r9 = t116;

    // 0x1422f0441: mov rax, rsi
    rax = v7410;

    // 0x1422f0444: imul rax, r9
    rax = t117;

    // 0x1422f0452: mov r10, r11
    r10 = v7497;

    // 0x1422f0455: and r10, r8
    r10 = t118;

    // 0x1422f0458: and rcx, r8
    rcx = t119;

    // 0x1422f045b: mov rsi, r11
    rsi = v7497;

    // 0x1422f045e: shr rsi, 0x25
    rsi = t120;

    // 0x1422f0462: shr r11, 0x24
    r11 = t121;

    // 0x1422f0466: and r11d, 0x629558d
    r11 = t122;

    // 0x1422f0470: adc esi, 0
    rsi = t123;

    // 0x1422f0473: and rdx, r8
    rdx = t124;

    // 0x1422f0479: sbb esi, r11d
    rsi = t125;

    // 0x1422f047c: mov rcx, qword ptr [rbp - 0x158]
    rcx = v5129;

    // 0x1422f0483: mov r10, qword ptr [rbp - 0x148]
    r10 = v5559;

    // 0x1422f0495: add esi, 0x314aac6
    rsi = t126;

    // 0x1422f049b: shl rsi, 0x25
    rsi = t127;

    // 0x1422f049f: or rsi, rdx
    rsi = t128;

    // 0x1422f04a2: mov rdx, rsi
    rdx = v7668;

    // 0x1422f04a5: sub rdx, r13
    rdx = t129;

    // 0x1422f04a8: sub rdx, rax
    rdx = t130;

    // 0x1422f04ab: sub r9, rax
    r9 = t131;

    // 0x1422f04ae: add rax, r13
    rax = t132;

    // 0x1422f04b5: add rax, rdx
    rax = v7701;

    // 0x1422f04b8: sub r9, rdx
    r9 = v7693;

    // 0x1422f04c3: add r9, rax
    r9 = v7713;

    // 0x1422f04c6: mov rdx, r9
    rdx = v7744;

    // 0x1422f04c9: mov rdi, qword ptr [rbp - 0x108]
    rdi = v6961;

    // 0x1422f04d0: mov r8, qword ptr [rbp - 0x60]
    r8 = v3015;

    // 0x1422f04d7: mov rax, r15
    rax = v7485;

    // 0x1422f04da: or rax, r12
    rax = v7459;

    // 0x1422f04dd: mov r11, rax
    r11 = v7768;

    // 0x1422f04e0: mov r12, qword ptr [rbp - 0x30]
    r12 = v2805;

    // 0x1422f04f3: mov r9, qword ptr [rbp - 0x118]
    r9 = v6514;

    // 0x1422f0501: mov r15, qword ptr [rbp - 0x180]
    r15 = v2673;

    // 0x1422f0508: mov r10, qword ptr [rbp - 0x18]
    r10 = v7304;

    // 0x1422f0517: setne dl
    rdx = t133;

    // 0x1422f051a: or dl, cl
    rdx = t133;

    // 0x1422f051c: and dl, al
    rdx = t133;

    // 0x1422f0526: or r10, r11
    r10 = v7861;

    // 0x1422f0529: mov rax, r8
    rax = v7758;

    // 0x1422f052c: imul rax, r10
    rax = v7881;

    // 0x1422f0537: mov rax, qword ptr [rbp - 0xa0]
    rax = v3028;

    // 0x1422f053e: sub rax, r14
    rax = t134;

    // 0x1422f0541: imul rax, r10
    rax = v7908;

    // 0x1422f0545: add rax, r14
    rax = t135;

    // 0x1422f054c: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3041;

    // 0x1422f0553: mov rcx, qword ptr [rbp - 0x110]
    rcx = v6944;

    // 0x1422f055a: sub rax, rcx
    rax = t136;

    // 0x1422f055d: imul rax, r10
    rax = v7943;

    // 0x1422f0561: add rax, rcx
    rax = t137;

    // 0x1422f056b: mov rax, qword ptr [rbp - 0x190]
    rax = v3555;

    // 0x1422f0576: add rax, qword ptr [rbp - 0xc8]
    rax = v3289;

    // 0x1422f0591: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3067;

    // 0x1422f0598: sub rdx, rbx
    rdx = t138;

    // 0x1422f05a5: add rdx, rax
    rdx = t139;

    // 0x1422f05a8: mov r11, qword ptr [rbp - 0x10]
    r11 = v7378;

    // 0x1422f05ac: mov r12, r11
    r12 = v8028;

    // 0x1422f05af: imul r12, rdx
    r12 = t140;

    // 0x1422f05b3: mov rdi, r14
    rdi = v7139;

    // 0x1422f0601: add rbx, r12
    rbx = t141;

    // 0x1422f0604: sub r14, rbx
    r14 = t142;

    // 0x1422f0607: add rax, r14
    rax = t143;

    // 0x1422f060a: sub rdx, r12
    rdx = t144;

    // 0x1422f060d: mov r12, qword ptr [rbp - 0xc0]
    r12 = v6798;

    // 0x1422f0618: sub rdx, rax
    rdx = v8166;

    // 0x1422f061b: add rax, rbx
    rax = v8142;

    // 0x1422f0628: add rcx, rax
    rcx = t145;

    // 0x1422f062b: mov r14, qword ptr [rbp - 0x70]
    r14 = v7485;

    // 0x1422f0633: add rcx, rdx
    rcx = v8198;

    // 0x1422f0647: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3080;

    // 0x1422f0652: mov rdx, qword ptr [rbp - 0x168]
    rdx = v4299;

    // 0x1422f065c: imul rcx, r11
    rcx = t146;

    // 0x1422f0663: add rdx, rcx
    rdx = t147;

    // 0x1422f0666: sub rax, rcx
    rax = t148;

    // 0x1422f0669: mov r8, qword ptr [rbp - 0x60]
    r8 = v7775;

    // 0x1422f0671: add rax, rdx
    rax = v8261;

    // 0x1422f067b: mov rax, qword ptr [rbp - 0xb0]
    rax = v3082;

    // 0x1422f0682: mov rcx, qword ptr [rbp - 0x78]
    rcx = v6978;

    // 0x1422f0686: sub rax, rcx
    rax = t149;

    // 0x1422f0689: imul rax, r10
    rax = v8306;

    // 0x1422f068d: add rax, rcx
    rax = t150;

    // 0x1422f0697: mov rax, qword ptr [rbp - 0x1a8]
    rax = v3095;

    // 0x1422f069e: sub rax, qword ptr [rbp - 0x170]
    rax = t151;

    // 0x1422f06af: add rcx, rax
    rcx = t152;

    // 0x1422f06bd: mov rdx, rax
    rdx = v8366;

    // 0x1422f06c0: or rdx, r14
    rdx = v8373;

    // 0x1422f06c3: imul rdx, rcx
    rdx = v8349;

    // 0x1422f06c7: add rdx, qword ptr [rbp - 0x178]
    rdx = t153;

    // 0x1422f06d5: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v3108;

    // 0x1422f06dc: mov rdi, qword ptr [rbp - 0x128]
    rdi = v6910;

    // 0x1422f06e3: sub rdi, rdx
    rdi = t154;

    // 0x1422f06e6: mov r11, qword ptr [rbp - 0x50]
    r11 = v6397;

    // 0x1422f06ea: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6538;

    // 0x1422f06ee: or r11, rbx
    r11 = v8419;

    // 0x1422f06ff: imul rcx, rdx
    rcx = t155;

    // 0x1422f0703: add rdx, rdi
    rdx = v8405;

    // 0x1422f0706: sub rcx, rdi
    rcx = v8434;

    // 0x1422f070d: add rcx, rdx
    rcx = v8438;

    // 0x1422f0717: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v3121;

    // 0x1422f071e: mov rdx, qword ptr [rbp - 0x140]
    rdx = v6290;

    // 0x1422f0725: sub rdx, rcx
    rdx = t156;

    // 0x1422f072c: sub rsi, rcx
    rsi = t157;

    // 0x1422f072f: sub rsi, rdx
    rsi = v8493;

    // 0x1422f0736: add rsi, rdx
    rsi = v8489;

    // 0x1422f0739: add rcx, rsi
    rcx = v8477;

    // 0x1422f0743: add rsi, rcx
    rsi = v8521;

    // 0x1422f074d: mov rsi, qword ptr [rbp - 0x1c8]
    rsi = v3134;

    // 0x1422f0754: mov rdi, qword ptr [rbp - 0x90]
    rdi = v6927;

    // 0x1422f075b: sub rdi, rsi
    rdi = t158;

    // 0x1422f076c: mov r9, qword ptr [rbp - 0x30]
    r9 = v2805;

    // 0x1422f0773: sub rdx, rsi
    rdx = t159;

    // 0x1422f0776: sub rdx, rdi
    rdx = v8587;

    // 0x1422f0783: add rcx, rdx
    rcx = t160;

    // 0x1422f078a: add rcx, rdi
    rcx = v8572;

    // 0x1422f078d: add rsi, rcx
    rsi = v8560;

    // 0x1422f0797: add rcx, rsi
    rcx = v8625;

    // 0x1422f079a: mov r8, qword ptr [rbp - 0x1d0]
    r8 = v3160;

    // 0x1422f07b2: mov rdi, qword ptr [rbp - 0x1d8]
    rdi = v3147;

    // 0x1422f07cc: mov dl, byte ptr [rbp - 0x88]
    rdx = t161;

    // 0x1422f07d2: and dl, byte ptr [rbp - 0x80]
    rdx = t162;

    // 0x1422f07d5: and dl, byte ptr [rbp - 0x38]
    rdx = t163;

    // 0x1422f07d8: movzx edx, dl
    rdx = t164;

    // 0x1422f07de: or rdx, rax
    rdx = v8366;

    // 0x1422f07e1: imul rdi, rdx
    rdi = v8685;

    // 0x1422f07e5: imul rdx, rsi
    rdx = v8677;

    // 0x1422f0819: mov rdi, r9
    rdi = v8578;

    // 0x1422f081c: mov rsi, qword ptr [rbp - 0x1e0]
    rsi = v3173;

    // 0x1422f0823: sub rsi, rax
    rsi = t165;

    // 0x1422f0830: add rsi, rcx
    rsi = t166;

    // 0x1422f0833: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7378;

    // 0x1422f0837: imul rdx, rsi
    rdx = t167;

    // 0x1422f083b: add rax, rdx
    rax = t168;

    // 0x1422f083e: mov r9, rdx
    r9 = v8817;

    // 0x1422f0841: mov r8, qword ptr [rbp - 0x98]
    r8 = v7145;

    // 0x1422f0848: mov rdx, r8
    rdx = v8831;

    // 0x1422f084b: sub rdx, rax
    rdx = t169;

    // 0x1422f084e: add rdx, rcx
    rdx = t170;

    // 0x1422f0855: sub rsi, rdx
    rsi = v8807;

    // 0x1422f0858: sub rsi, r9
    rsi = t171;

    // 0x1422f085b: add rdx, rax
    rdx = v8821;

    // 0x1422f0868: add rax, rdx
    rax = t172;

    // 0x1422f086f: add rax, rsi
    rax = v8881;

    // 0x1422f088f: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2792;

    // 0x1422f0896: lea rcx, [rsi + rax]
    rcx = v8926;

    // 0x1422f08aa: mov r8, qword ptr [rbp - 0x28]
    r8 = v7169;

    // 0x1422f08ae: sub r8, rax
    r8 = v8948;

    // 0x1422f08b5: sub r8, rdx
    r8 = v8950;

    // 0x1422f08c2: add rax, r8
    rax = t173;

    // 0x1422f08c5: add rdx, rcx
    rdx = v8928;

    // 0x1422f08d9: add rcx, rax
    rcx = v8990;

    // 0x1422f0919: mov rdx, rsi
    rdx = v8926;

    // 0x1422f091c: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3054;

    // 0x1422f0933: add rcx, rax
    rcx = v9079;

    // 0x1422f0947: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5752;

    // 0x1422f094b: imul rax, rdx
    rax = t174;

    // 0x1422f0959: imul rcx, rdx
    rcx = t175;

    // 0x1422f0967: add rdx, rcx
    rdx = t176;

    // 0x1422f096a: add rdx, 0x4a632
    rdx = t177;

    // 0x1422f0976: sub rcx, rdx
    rcx = v9116;

    // 0x1422f0983: add rsi, rcx
    rsi = t178;

    // 0x1422f098a: sub rcx, rsi
    rcx = v9142;

    // 0x1422f0997: add rdi, rcx
    rdi = t179;

    // 0x1422f099e: sub rcx, rdi
    rcx = v9164;

    // 0x1422f09ab: add r8, rcx
    r8 = t180;

    // 0x1422f09b2: add rax, r9
    rax = t181;

    // 0x1422f09b5: add rax, rdx
    rax = v9208;

    // 0x1422f09b8: add rax, rsi
    rax = v9216;

    // 0x1422f09bb: add rax, rdi
    rax = v9224;

    // 0x1422f09be: add rax, r8
    rax = v9232;

    // 0x1422f09cb: add rcx, rax
    rcx = t182;

    // 0x1422f09ce: add rcx, qword ptr [rbp - 0x18]
    rcx = t183;

    // 0x1422f09d2: mov r12, r15
    r12 = v7808;

    // 0x1422f09dc: pop rbp
    rbp = v2057;

    // 0x1404160f4: mov rsp, r12
    rsp = v9266;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7487;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7752;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7887;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7920;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7955;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8212;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8283;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8318;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8386;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8458;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8541;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8645;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8893;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140416104: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t184;
    *(uint8_t*)0x7fff001fee4e = t185;
    *(uint8_t*)0x7fff001fee4d = t186;
    *(uint8_t*)0x7fff001fee4c = t187;
    *(uint8_t*)0x7fff001fee4b = t188;
    *(uint8_t*)0x7fff001fee4a = t189;
    *(uint8_t*)0x7fff001fee49 = t190;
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
    *(uint8_t*)0x7fff001fee77 = t191;
    *(uint8_t*)0x7fff001fee76 = t192;
    *(uint8_t*)0x7fff001fee75 = t193;
    *(uint8_t*)0x7fff001fee74 = t194;
    *(uint8_t*)0x7fff001fee73 = t195;
    *(uint8_t*)0x7fff001fee72 = t196;
    *(uint8_t*)0x7fff001fee71 = t197;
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
    *(uint8_t*)0x7fff001fee97 = t198;
    *(uint8_t*)0x7fff001fee96 = t199;
    *(uint8_t*)0x7fff001fee95 = t200;
    *(uint8_t*)0x7fff001fee94 = t201;
    *(uint8_t*)0x7fff001fee93 = t202;
    *(uint8_t*)0x7fff001fee92 = t203;
    *(uint8_t*)0x7fff001fee91 = t204;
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
    *(uint8_t*)0x7fff001feecf = t205;
    *(uint8_t*)0x7fff001feece = t206;
    *(uint8_t*)0x7fff001feecd = t207;
    *(uint8_t*)0x7fff001feecc = t208;
    *(uint8_t*)0x7fff001feecb = t209;
    *(uint8_t*)0x7fff001feeca = t210;
    *(uint8_t*)0x7fff001feec9 = t211;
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
    *(uint8_t*)0x7fff001fee27 = t212;
    *(uint8_t*)0x7fff001fee26 = t213;
    *(uint8_t*)0x7fff001fee25 = t214;
    *(uint8_t*)0x7fff001fee24 = t215;
    *(uint8_t*)0x7fff001fee23 = t216;
    *(uint8_t*)0x7fff001fee22 = t217;
    *(uint8_t*)0x7fff001fee21 = t218;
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
    *(uint8_t*)0x7fff001fef2f = t219;
    *(uint8_t*)0x7fff001fef2e = t220;
    *(uint8_t*)0x7fff001fef2d = t221;
    *(uint8_t*)0x7fff001fef2c = t222;
    *(uint8_t*)0x7fff001fef2b = t223;
    *(uint8_t*)0x7fff001fef2a = t224;
    *(uint8_t*)0x7fff001fef29 = t225;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t226;
    *(uint8_t*)0x7fff001fef3e = t227;
    *(uint8_t*)0x7fff001fef3d = t228;
    *(uint8_t*)0x7fff001fef3c = t229;
    *(uint8_t*)0x7fff001fef3b = t230;
    *(uint8_t*)0x7fff001fef3a = t231;
    *(uint8_t*)0x7fff001fef39 = t232;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t233;
    *(uint8_t*)0x7fff001fef46 = t234;
    *(uint8_t*)0x7fff001fef45 = t235;
    *(uint8_t*)0x7fff001fef44 = t236;
    *(uint8_t*)0x7fff001fef43 = t237;
    *(uint8_t*)0x7fff001fef42 = t238;
    *(uint8_t*)0x7fff001fef41 = t239;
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
    *(uint8_t*)0x7fff001fef67 = t240;
    *(uint8_t*)0x7fff001fef66 = t241;
    *(uint8_t*)0x7fff001fef65 = t242;
    *(uint8_t*)0x7fff001fef64 = t243;
    *(uint8_t*)0x7fff001fef63 = t244;
    *(uint8_t*)0x7fff001fef62 = t245;
    *(uint8_t*)0x7fff001fef61 = t246;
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
    *(uint8_t*)0x7fff001fef97 = t247;
    *(uint8_t*)0x7fff001fef96 = t248;
    *(uint8_t*)0x7fff001fef95 = t249;
    *(uint8_t*)0x7fff001fef94 = t250;
    *(uint8_t*)0x7fff001fef93 = t251;
    *(uint8_t*)0x7fff001fef92 = t252;
    *(uint8_t*)0x7fff001fef91 = t253;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t254;
    *(uint8_t*)0x7fff001fef9e = t255;
    *(uint8_t*)0x7fff001fef9d = t256;
    *(uint8_t*)0x7fff001fef9c = t257;
    *(uint8_t*)0x7fff001fef9b = t258;
    *(uint8_t*)0x7fff001fef9a = t259;
    *(uint8_t*)0x7fff001fef99 = t260;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t261;
    *(uint8_t*)0x7fff001fefb6 = t262;
    *(uint8_t*)0x7fff001fefb5 = t263;
    *(uint8_t*)0x7fff001fefb4 = t264;
    *(uint8_t*)0x7fff001fefb3 = t265;
    *(uint8_t*)0x7fff001fefb2 = t266;
    *(uint8_t*)0x7fff001fefb1 = t267;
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

    // 0x1404983ee: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140083361: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140083372: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1422ef471: push rbp
    *(uint8_t*)0x7fff001fee37 = t240;
    *(uint8_t*)0x7fff001fee36 = t241;
    *(uint8_t*)0x7fff001fee35 = t242;
    *(uint8_t*)0x7fff001fee34 = t243;
    *(uint8_t*)0x7fff001fee33 = t244;
    *(uint8_t*)0x7fff001fee32 = t245;
    *(uint8_t*)0x7fff001fee31 = t246;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1422ef480: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x93;
    *(uint8_t*)0x7fff001fed46 = 0x51;
    *(uint8_t*)0x7fff001fed45 = 0xd5;
    *(uint8_t*)0x7fff001fed44 = 0xb6;
    *(uint8_t*)0x7fff001fed43 = 0xd3;
    *(uint8_t*)0x7fff001fed42 = 0x59;
    *(uint8_t*)0x7fff001fed41 = 0xd5;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x1422ef499: cmp r15, rax
    *(bytes<0>*)<sym> = 0x41c55d9c111c19f9;

    // 0x1422ef49c: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1422ef4aa: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa2d56853ec28ce01;

    // 0x1422ef4ad: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1422ef4bd: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa2d56853ec28ce02;

    // 0x1422ef4c6: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v2852;

    // 0x1422ef4d6: cmp r15, rax
    *(bytes<0>*)<sym> = 0x41c55d9c111c19fa;

    // 0x1422ef4eb: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd9fd13db695afb6e;

    // 0x1422ef51f: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2926;

    // 0x1422ef538: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t268;
    *(uint8_t*)0x7fff001fecae = t269;
    *(uint8_t*)0x7fff001fecad = t270;
    *(uint8_t*)0x7fff001fecac = t271;
    *(uint8_t*)0x7fff001fecab = t272;
    *(uint8_t*)0x7fff001fecaa = t273;
    *(uint8_t*)0x7fff001feca9 = t274;
    *(uint64_t*)0x7fff001feca8 = v2967;

    // 0x1422ef551: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t275;
    *(uint8_t*)0x7fff001fec9e = t276;
    *(uint8_t*)0x7fff001fec9d = t277;
    *(uint8_t*)0x7fff001fec9c = t278;
    *(uint8_t*)0x7fff001fec9b = t279;
    *(uint8_t*)0x7fff001fec9a = t280;
    *(uint8_t*)0x7fff001fec99 = t281;
    *(uint64_t*)0x7fff001fec98 = v3002;

    // 0x1422ef55d: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3015;

    // 0x1422ef566: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t282;
    *(uint8_t*)0x7fff001fed96 = t283;
    *(uint8_t*)0x7fff001fed95 = t284;
    *(uint8_t*)0x7fff001fed94 = t285;
    *(uint8_t*)0x7fff001fed93 = t286;
    *(uint8_t*)0x7fff001fed92 = t287;
    *(uint8_t*)0x7fff001fed91 = t288;
    *(uint64_t*)0x7fff001fed90 = v3028;

    // 0x1422ef575: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = t289;
    *(uint8_t*)0x7fff001fec96 = t290;
    *(uint8_t*)0x7fff001fec95 = t291;
    *(uint8_t*)0x7fff001fec94 = t292;
    *(uint8_t*)0x7fff001fec93 = t293;
    *(uint8_t*)0x7fff001fec92 = t294;
    *(uint8_t*)0x7fff001fec91 = t295;
    *(uint64_t*)0x7fff001fec90 = v3041;

    // 0x1422ef584: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v3054;

    // 0x1422ef593: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t296;
    *(uint8_t*)0x7fff001fed5e = t297;
    *(uint8_t*)0x7fff001fed5d = t298;
    *(uint8_t*)0x7fff001fed5c = t299;
    *(uint8_t*)0x7fff001fed5b = t300;
    *(uint8_t*)0x7fff001fed5a = t301;
    *(uint8_t*)0x7fff001fed59 = t302;
    *(uint64_t*)0x7fff001fed58 = v3067;

    // 0x1422ef5aa: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t303;
    *(uint8_t*)0x7fff001fed86 = t304;
    *(uint8_t*)0x7fff001fed85 = t305;
    *(uint8_t*)0x7fff001fed84 = t306;
    *(uint8_t*)0x7fff001fed83 = t307;
    *(uint8_t*)0x7fff001fed82 = t308;
    *(uint8_t*)0x7fff001fed81 = t309;
    *(uint64_t*)0x7fff001fed80 = v3082;

    // 0x1422ef5b9: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = t310;
    *(uint8_t*)0x7fff001fec8e = t311;
    *(uint8_t*)0x7fff001fec8d = t312;
    *(uint8_t*)0x7fff001fec8c = t313;
    *(uint8_t*)0x7fff001fec8b = t314;
    *(uint8_t*)0x7fff001fec8a = t315;
    *(uint8_t*)0x7fff001fec89 = t316;
    *(uint64_t*)0x7fff001fec88 = v3095;

    // 0x1422ef5c8: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t317;
    *(uint8_t*)0x7fff001fec86 = t318;
    *(uint8_t*)0x7fff001fec85 = t319;
    *(uint8_t*)0x7fff001fec84 = t320;
    *(uint8_t*)0x7fff001fec83 = t321;
    *(uint8_t*)0x7fff001fec82 = t322;
    *(uint8_t*)0x7fff001fec81 = t323;
    *(uint64_t*)0x7fff001fec80 = v3108;

    // 0x1422ef5d7: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = t324;
    *(uint8_t*)0x7fff001fec76 = t325;
    *(uint8_t*)0x7fff001fec75 = t326;
    *(uint8_t*)0x7fff001fec74 = t327;
    *(uint8_t*)0x7fff001fec73 = t328;
    *(uint8_t*)0x7fff001fec72 = t329;
    *(uint8_t*)0x7fff001fec71 = t330;
    *(uint64_t*)0x7fff001fec70 = v3121;

    // 0x1422ef5e6: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = t331;
    *(uint8_t*)0x7fff001fec6e = t332;
    *(uint8_t*)0x7fff001fec6d = t333;
    *(uint8_t*)0x7fff001fec6c = t334;
    *(uint8_t*)0x7fff001fec6b = t335;
    *(uint8_t*)0x7fff001fec6a = t336;
    *(uint8_t*)0x7fff001fec69 = t337;
    *(uint64_t*)0x7fff001fec68 = v3134;

    // 0x1422ef5f5: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v3147;

    // 0x1422ef604: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v3160;

    // 0x1422ef613: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = t338;
    *(uint8_t*)0x7fff001fec56 = t339;
    *(uint8_t*)0x7fff001fec55 = t340;
    *(uint8_t*)0x7fff001fec54 = t341;
    *(uint8_t*)0x7fff001fec53 = t342;
    *(uint8_t*)0x7fff001fec52 = t343;
    *(uint8_t*)0x7fff001fec51 = t344;
    *(uint64_t*)0x7fff001fec50 = v3173;

    // 0x1422ef624: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff02f = t310;
    *(uint8_t*)0x7fff001ff02e = t311;
    *(uint8_t*)0x7fff001ff02d = t312;
    *(uint8_t*)0x7fff001ff02c = t313;
    *(uint8_t*)0x7fff001ff02b = t314;
    *(uint8_t*)0x7fff001ff02a = t315;
    *(uint8_t*)0x7fff001ff029 = t316;
    *(uint64_t*)0x7fff001ff028 = v3095;

    // 0x1422ef64c: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v2984;

    // 0x1422ef656: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3251;

    // 0x1422ef67a: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3291;

    // 0x1422ef6ad: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3337;

    // 0x1422ef6b4: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2886;

    // 0x1422ef6bc: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3375;

    // 0x1422ef6cd: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0xb7;
    *(uint8_t*)0x7fff001fec7e = 0x3d;
    *(uint8_t*)0x7fff001fec7d = 0xf3;
    *(uint8_t*)0x7fff001fec7c = 0x2c;
    *(uint8_t*)0x7fff001fec7b = 0x7f;
    *(uint8_t*)0x7fff001fec7a = 0xd7;
    *(uint8_t*)0x7fff001fec79 = 0xa2;
    *(uint64_t*)0x7fff001fec78 = v3392;

    // 0x1422ef6e3: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x64;
    *(uint8_t*)0x7fff001fed4e = 0xd6;
    *(uint8_t*)0x7fff001fed4d = 0x99;
    *(uint8_t*)0x7fff001fed4c = 0xbc;
    *(uint8_t*)0x7fff001fed4b = 0xac;
    *(uint8_t*)0x7fff001fed4a = 0xf5;
    *(uint8_t*)0x7fff001fed49 = 0x7f;
    *(uint64_t*)0x7fff001fed48 = v3419;

    // 0x1422ef6ee: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3438;

    // 0x1422ef6ff: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x15;
    *(uint8_t*)0x7fff001fee06 = 0x9b;
    *(uint8_t*)0x7fff001fee05 = 0x19;
    *(uint8_t*)0x7fff001fee04 = 0x28;
    *(uint8_t*)0x7fff001fee03 = 0xa9;
    *(uint8_t*)0x7fff001fee02 = 0x20;
    *(uint8_t*)0x7fff001fee01 = 0xaa;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x1422ef70c: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v3289;

    // 0x1422ef74b: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0xfc;
    *(uint8_t*)0x7fff001feca6 = 0x6c;
    *(uint8_t*)0x7fff001feca5 = 0x69;
    *(uint8_t*)0x7fff001feca4 = 0xf0;
    *(uint8_t*)0x7fff001feca3 = 0xea;
    *(uint8_t*)0x7fff001feca2 = 0x1f;
    *(uint8_t*)0x7fff001feca1 = 0x20;
    *(uint64_t*)0x7fff001feca0 = v3555;

    // 0x1422ef789: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v3639;

    // 0x1422ef795: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3080;

    // 0x1422ef7c9: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3720;

    // 0x1422ef7d0: mov qword ptr [rbp - 0x180], r12
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0xee;
    *(uint64_t*)0x7fff001fecb0 = v2673;

    // 0x1422ef82e: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422ef837: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422ef85e: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422ef870: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422ef8b1: cmp qword ptr [rbp - 0x20], r12
    *(bytes<0>*)<sym> = v3720;

    // 0x1422ef8cb: mov qword ptr [rdx + rdi], r8
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf0;
    *(uint64_t*)0x7fff001ff020 = v4115;

    // 0x1422ef8cf: cmp r11, r12
    *(bytes<0>*)<sym> = v3773;

    // 0x1422ef8ed: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422ef8fc: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422ef955: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x92;
    *(uint8_t*)0x7fff001fecce = 0x3a;
    *(uint8_t*)0x7fff001feccd = 0xce;
    *(uint8_t*)0x7fff001feccc = 0x79;
    *(uint8_t*)0x7fff001feccb = 0x2e;
    *(uint8_t*)0x7fff001fecca = 0xcd;
    *(uint8_t*)0x7fff001fecc9 = 0xb7;
    *(uint64_t*)0x7fff001fecc8 = v4299;

    // 0x1422ef979: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0xb7;
    *(uint8_t*)0x7fff001fecc6 = 0x6;
    *(uint8_t*)0x7fff001fecc5 = 0xc;
    *(uint8_t*)0x7fff001fecc4 = 0x63;
    *(uint8_t*)0x7fff001fecc3 = 0x32;
    *(uint8_t*)0x7fff001fecc2 = 0xdf;
    *(uint8_t*)0x7fff001fecc1 = 0xe4;
    *(uint64_t*)0x7fff001fecc0 = v4366;

    // 0x1422ef98d: mov qword ptr [rbp - 0x178], r13
    *(uint8_t*)0x7fff001fecbf = 0x64;
    *(uint8_t*)0x7fff001fecbe = 0xa9;
    *(uint8_t*)0x7fff001fecbd = 0x66;
    *(uint8_t*)0x7fff001fecbc = 0x42;
    *(uint8_t*)0x7fff001fecbb = 0x92;
    *(uint8_t*)0x7fff001fecba = 0xf5;
    *(uint8_t*)0x7fff001fecb9 = 0x80;
    *(uint64_t*)0x7fff001fecb8 = v4386;

    // 0x1422ef9f1: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v4513;

    // 0x1422efa1f: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v4573;

    // 0x1422efa50: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v4633;

    // 0x1422efa81: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0xa0;
    *(uint8_t*)0x7fff001fedae = 0x9;
    *(uint8_t*)0x7fff001fedad = 0x38;
    *(uint8_t*)0x7fff001fedac = 0xe2;
    *(uint8_t*)0x7fff001fedab = 0xf;
    *(uint8_t*)0x7fff001fedaa = 0xfd;
    *(uint8_t*)0x7fff001feda9 = 0x6d;
    *(uint64_t*)0x7fff001feda8 = v4693;

    // 0x1422efab2: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0xca;
    *(uint8_t*)0x7fff001fedb6 = 0x2d;
    *(uint8_t*)0x7fff001fedb5 = 0x98;
    *(uint8_t*)0x7fff001fedb4 = 0xba;
    *(uint8_t*)0x7fff001fedb3 = 0xe2;
    *(uint8_t*)0x7fff001fedb2 = 0x9b;
    *(uint8_t*)0x7fff001fedb1 = 0xab;
    *(uint64_t*)0x7fff001fedb0 = v4753;

    // 0x1422efadd: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v4811;

    // 0x1422efb76: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4954;

    // 0x1422efbab: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5017;

    // 0x1422efbe6: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v5081;

    // 0x1422efc0d: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x5d;
    *(uint8_t*)0x7fff001fecde = 0x25;
    *(uint8_t*)0x7fff001fecdd = 0x55;
    *(uint8_t*)0x7fff001fecdc = 0xc2;
    *(uint8_t*)0x7fff001fecdb = 0xac;
    *(uint8_t*)0x7fff001fecda = 0xe2;
    *(uint8_t*)0x7fff001fecd9 = 0x7f;
    *(uint64_t*)0x7fff001fecd8 = v5129;

    // 0x1422efd06: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5407;

    // 0x1422efd1e: mov dword ptr [rbp - 0xb8], eax
    *(uint8_t*)0x7fff001fed7b = 0x9b;
    *(uint8_t*)0x7fff001fed7a = 0x14;
    *(uint8_t*)0x7fff001fed79 = 0x80;
    *(uint8_t*)0x7fff001fed78 = 0x4;
    *(uint32_t*)0x7fff001fed78 = 0x9b148004;

    // 0x1422efd2c: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5450;

    // 0x1422efd3d: mov dword ptr [rbp - 0xb4], eax
    *(uint8_t*)0x7fff001fed7f = 0x62;
    *(uint8_t*)0x7fff001fed7e = 0xf3;
    *(uint8_t*)0x7fff001fed7d = 0x80;
    *(uint8_t*)0x7fff001fed7c = 0x2c;
    *(uint32_t*)0x7fff001fed7c = 0x62f3802c;

    // 0x1422efd4d: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v5491;

    // 0x1422efd59: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5512;

    // 0x1422efd5d: add qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v5489;

    // 0x1422efd65: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5544;

    // 0x1422efd70: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5559;

    // 0x1422efdb7: cmp r15, rcx
    *(bytes<0>*)<sym> = t345;

    // 0x1422efdd1: movups xmmword ptr [rax + r9], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = 0x0;
    *(uint128_t*)0x7fff001fed30 = 0x64d699bcacf57fa4;

    // 0x1422efe17: mov qword ptr [rcx + rax], r13
    *(uint8_t*)0x7fff001ff00f = 0x92;
    *(uint8_t*)0x7fff001ff00e = 0x3a;
    *(uint8_t*)0x7fff001ff00d = 0xce;
    *(uint8_t*)0x7fff001ff00c = 0x79;
    *(uint8_t*)0x7fff001ff00b = 0x2e;
    *(uint8_t*)0x7fff001ff00a = 0xcd;
    *(uint8_t*)0x7fff001ff009 = 0xb7;
    *(uint64_t*)0x7fff001ff008 = v4449;

    // 0x1422efe1b: and r15d, ebx
    *(bytes<0>*)<sym> = t346;

    // 0x1422efe1e: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t347;
    *(uint8_t*)0x7fff001fedde = t348;
    *(uint8_t*)0x7fff001feddd = t349;
    *(uint8_t*)0x7fff001feddc = t350;
    *(uint8_t*)0x7fff001feddb = t351;
    *(uint8_t*)0x7fff001fedda = t352;
    *(uint8_t*)0x7fff001fedd9 = t353;
    *(uint64_t*)0x7fff001fedd8 = v5752;

    // 0x1422efef5: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v6001;

    // 0x1422eff2d: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6050;

    // 0x1422eff5d: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = 0xbb;
    *(uint8_t*)0x7fff001fecd6 = 0x72;
    *(uint8_t*)0x7fff001fecd5 = 0x8;
    *(uint8_t*)0x7fff001fecd4 = 0x98;
    *(uint8_t*)0x7fff001fecd3 = 0x17;
    *(uint8_t*)0x7fff001fecd2 = 0x51;
    *(uint8_t*)0x7fff001fecd1 = 0xfa;
    *(uint64_t*)0x7fff001fecd0 = v6119;

    // 0x1422f004c: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6397;

    // 0x1422f0057: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0xff;
    *(uint8_t*)0x7fff001fed16 = 0xdb;
    *(uint8_t*)0x7fff001fed15 = 0xaf;
    *(uint8_t*)0x7fff001fed14 = 0x6b;
    *(uint8_t*)0x7fff001fed13 = 0xfb;
    *(uint8_t*)0x7fff001fed12 = 0x6f;
    *(uint8_t*)0x7fff001fed11 = 0xff;
    *(uint64_t*)0x7fff001fed10 = v6414;

    // 0x1422f0072: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x64;
    *(uint8_t*)0x7fff001fecf6 = 0xd6;
    *(uint8_t*)0x7fff001fecf5 = 0x99;
    *(uint8_t*)0x7fff001fecf4 = 0xbc;
    *(uint8_t*)0x7fff001fecf3 = 0xac;
    *(uint8_t*)0x7fff001fecf2 = 0xf5;
    *(uint8_t*)0x7fff001fecf1 = 0x7f;
    *(uint64_t*)0x7fff001fecf0 = v6290;

    // 0x1422f00ab: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x1f;
    *(uint8_t*)0x7fff001fed1e = 0xbb;
    *(uint8_t*)0x7fff001fed1d = 0x39;
    *(uint8_t*)0x7fff001fed1c = 0xe4;
    *(uint8_t*)0x7fff001fed1b = 0xed;
    *(uint8_t*)0x7fff001fed1a = 0x79;
    *(uint8_t*)0x7fff001fed19 = 0xd4;
    *(uint64_t*)0x7fff001fed18 = v6514;

    // 0x1422f00c0: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6538;

    // 0x1422f00f3: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x5d;
    *(uint8_t*)0x7fff001fece6 = 0x75;
    *(uint8_t*)0x7fff001fece5 = 0xac;
    *(uint8_t*)0x7fff001fece4 = 0x8e;
    *(uint8_t*)0x7fff001fece3 = 0x2f;
    *(uint8_t*)0x7fff001fece2 = 0xef;
    *(uint8_t*)0x7fff001fece1 = 0xf1;
    *(uint64_t*)0x7fff001fece0 = v6607;

    // 0x1422f0193: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6798;

    // 0x1422f01ab: cmp rdx, rcx
    *(bytes<0>*)<sym> = t354;

    // 0x1422f01ee: cmp r8, rcx
    *(bytes<0>*)<sym> = t355;

    // 0x1422f0206: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x64;
    *(uint8_t*)0x7fff001fed0e = 0xd6;
    *(uint8_t*)0x7fff001fed0d = 0x99;
    *(uint8_t*)0x7fff001fed0c = 0xbc;
    *(uint8_t*)0x7fff001fed0b = 0xac;
    *(uint8_t*)0x7fff001fed0a = 0xf5;
    *(uint8_t*)0x7fff001fed09 = 0x7f;
    *(uint64_t*)0x7fff001fed08 = v6910;

    // 0x1422f0222: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x64;
    *(uint8_t*)0x7fff001feda6 = 0xd6;
    *(uint8_t*)0x7fff001feda5 = 0x99;
    *(uint8_t*)0x7fff001feda4 = 0xbc;
    *(uint8_t*)0x7fff001feda3 = 0xac;
    *(uint8_t*)0x7fff001feda2 = 0xf5;
    *(uint8_t*)0x7fff001feda1 = 0x7f;
    *(uint64_t*)0x7fff001feda0 = v6927;

    // 0x1422f023e: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x64;
    *(uint8_t*)0x7fff001fed26 = 0xd6;
    *(uint8_t*)0x7fff001fed25 = 0x99;
    *(uint8_t*)0x7fff001fed24 = 0xbc;
    *(uint8_t*)0x7fff001fed23 = 0xac;
    *(uint8_t*)0x7fff001fed22 = 0xf5;
    *(uint8_t*)0x7fff001fed21 = 0x7f;
    *(uint64_t*)0x7fff001fed20 = v6944;

    // 0x1422f0257: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x64;
    *(uint8_t*)0x7fff001fed2e = 0xd6;
    *(uint8_t*)0x7fff001fed2d = 0x99;
    *(uint8_t*)0x7fff001fed2c = 0xbc;
    *(uint8_t*)0x7fff001fed2b = 0xac;
    *(uint8_t*)0x7fff001fed2a = 0xf5;
    *(uint8_t*)0x7fff001fed29 = 0x7f;
    *(uint64_t*)0x7fff001fed28 = v6961;

    // 0x1422f0270: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x64;
    *(uint8_t*)0x7fff001fedbe = 0xd6;
    *(uint8_t*)0x7fff001fedbd = 0x99;
    *(uint8_t*)0x7fff001fedbc = 0xbc;
    *(uint8_t*)0x7fff001fedbb = 0xac;
    *(uint8_t*)0x7fff001fedba = 0xf5;
    *(uint8_t*)0x7fff001fedb9 = 0x7f;
    *(uint64_t*)0x7fff001fedb8 = v6978;

    // 0x1422f02c6: mov dword ptr [rax + r12], ecx
    *(uint32_t*)0x7fff001fed30 = 0x62f3802c;

    // 0x1422f02de: cmp r8, rcx
    *(bytes<0>*)<sym> = t356;

    // 0x1422f0329: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x64;
    *(uint8_t*)0x7fff001fed9e = 0xd6;
    *(uint8_t*)0x7fff001fed9d = 0x99;
    *(uint8_t*)0x7fff001fed9c = 0xbc;
    *(uint8_t*)0x7fff001fed9b = 0x62;
    *(uint8_t*)0x7fff001fed9a = 0xf3;
    *(uint8_t*)0x7fff001fed99 = 0x80;
    *(uint64_t*)0x7fff001fed98 = v7145;

    // 0x1422f033a: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t357;
    *(uint8_t*)0x7fff001fee0e = t358;
    *(uint8_t*)0x7fff001fee0d = t359;
    *(uint8_t*)0x7fff001fee0c = t360;
    *(uint8_t*)0x7fff001fee0b = t361;
    *(uint8_t*)0x7fff001fee0a = t362;
    *(uint8_t*)0x7fff001fee09 = t363;
    *(uint64_t*)0x7fff001fee08 = v7169;

    // 0x1422f0371: movzx eax, r9b
    *(bytes<0>*)<sym> = t364;
    *(bytes<0>*)<sym> = t365;

    // 0x1422f038f: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t366;
    *(uint8_t*)0x7fff001fee1e = t367;
    *(uint8_t*)0x7fff001fee1d = t368;
    *(uint8_t*)0x7fff001fee1c = t369;
    *(uint8_t*)0x7fff001fee1b = t370;
    *(uint8_t*)0x7fff001fee1a = t371;
    *(uint8_t*)0x7fff001fee19 = t372;
    *(uint64_t*)0x7fff001fee18 = v7304;

    // 0x1422f03a9: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7337;

    // 0x1422f03d7: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t373;
    *(uint8_t*)0x7fff001fee26 = t374;
    *(uint8_t*)0x7fff001fee25 = t375;
    *(uint8_t*)0x7fff001fee24 = t376;
    *(uint8_t*)0x7fff001fee23 = t351;
    *(uint8_t*)0x7fff001fee22 = t352;
    *(uint8_t*)0x7fff001fee21 = t353;
    *(uint64_t*)0x7fff001fee20 = v7378;

    // 0x1422f0466: and r11d, 0x629558d
    *(bytes<0>*)<sym> = t377;

    // 0x1422f046d: cmp rcx, r10
    *(bytes<0>*)<sym> = t378;

    // 0x1422f0470: adc esi, 0
    *(bytes<0>*)<sym> = t379;

    // 0x1422f0476: cmp rcx, rdx
    *(bytes<0>*)<sym> = t380;

    // 0x1422f0479: sbb esi, r11d
    *(bytes<0>*)<sym> = t381;

    // 0x1422f0491: mov qword ptr [r10 + rdi], rcx
    *(uint8_t*)0x7fff001fed37 = 0x5d;
    *(uint8_t*)0x7fff001fed36 = 0x25;
    *(uint8_t*)0x7fff001fed35 = 0x55;
    *(uint8_t*)0x7fff001fed34 = 0xc2;
    *(uint8_t*)0x7fff001fed33 = 0xac;
    *(uint8_t*)0x7fff001fed32 = 0xe2;
    *(uint8_t*)0x7fff001fed31 = 0x7f;
    *(uint64_t*)0x7fff001fed30 = v7635;

    // 0x1422f0495: add esi, 0x314aac6
    *(bytes<0>*)<sym> = t382;

    // 0x1422f04bb: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7485;

    // 0x1422f050c: mov qword ptr [r15], r10
    *(uint8_t*)0x7fff001fee47 = t383;
    *(uint8_t*)0x7fff001fee46 = t384;
    *(uint8_t*)0x7fff001fee45 = t385;
    *(uint8_t*)0x7fff001fee44 = t386;
    *(uint8_t*)0x7fff001fee43 = t387;
    *(uint8_t*)0x7fff001fee42 = t388;
    *(uint8_t*)0x7fff001fee41 = t389;
    *(uint64_t*)0x7fff001fee40 = v7810;

    // 0x1422f050f: mov qword ptr [r15 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t390;
    *(uint8_t*)0x7fff001fee4e = t391;
    *(uint8_t*)0x7fff001fee4d = t392;
    *(uint8_t*)0x7fff001fee4c = t393;
    *(uint8_t*)0x7fff001fee4b = t394;
    *(uint8_t*)0x7fff001fee4a = t395;
    *(uint8_t*)0x7fff001fee49 = t396;
    *(uint64_t*)0x7fff001fee48 = v7487;

    // 0x1422f0513: mov qword ptr [r15 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t397;
    *(uint8_t*)0x7fff001fee76 = t398;
    *(uint8_t*)0x7fff001fee75 = t399;
    *(uint8_t*)0x7fff001fee74 = t400;
    *(uint8_t*)0x7fff001fee73 = t401;
    *(uint8_t*)0x7fff001fee72 = t402;
    *(uint8_t*)0x7fff001fee71 = t403;
    *(uint64_t*)0x7fff001fee70 = v7752;

    // 0x1422f0522: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7775;

    // 0x1422f0533: mov qword ptr [r15 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7887;

    // 0x1422f0548: mov qword ptr [r15 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t404;
    *(uint8_t*)0x7fff001fee96 = t405;
    *(uint8_t*)0x7fff001fee95 = t406;
    *(uint8_t*)0x7fff001fee94 = t407;
    *(uint8_t*)0x7fff001fee93 = t408;
    *(uint8_t*)0x7fff001fee92 = t409;
    *(uint8_t*)0x7fff001fee91 = t410;
    *(uint64_t*)0x7fff001fee90 = v7920;

    // 0x1422f0564: mov qword ptr [r15 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t411;
    *(uint8_t*)0x7fff001feece = t412;
    *(uint8_t*)0x7fff001feecd = t413;
    *(uint8_t*)0x7fff001feecc = t414;
    *(uint8_t*)0x7fff001feecb = t415;
    *(uint8_t*)0x7fff001feeca = t416;
    *(uint8_t*)0x7fff001feec9 = t417;
    *(uint64_t*)0x7fff001feec8 = v7955;

    // 0x1422f057d: mov qword ptr [r15 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7980;

    // 0x1422f05d8: cmp rcx, r9
    *(bytes<0>*)<sym> = 0xfffffffc62f3802c;

    // 0x1422f05e3: cmp rcx, r14
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1422f0636: mov qword ptr [r15 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t418;
    *(uint8_t*)0x7fff001fef2e = t419;
    *(uint8_t*)0x7fff001fef2d = t420;
    *(uint8_t*)0x7fff001fef2c = t421;
    *(uint8_t*)0x7fff001fef2b = t422;
    *(uint8_t*)0x7fff001fef2a = t423;
    *(uint8_t*)0x7fff001fef29 = t424;
    *(uint64_t*)0x7fff001fef28 = v8212;

    // 0x1422f0674: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t425;
    *(uint8_t*)0x7fff001fef36 = t426;
    *(uint8_t*)0x7fff001fef35 = t427;
    *(uint8_t*)0x7fff001fef34 = t428;
    *(uint8_t*)0x7fff001fef33 = t429;
    *(uint8_t*)0x7fff001fef32 = t430;
    *(uint8_t*)0x7fff001fef31 = t431;
    *(uint64_t*)0x7fff001fef30 = v8283;

    // 0x1422f0690: mov qword ptr [r15 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t432;
    *(uint8_t*)0x7fff001fef3e = t433;
    *(uint8_t*)0x7fff001fef3d = t434;
    *(uint8_t*)0x7fff001fef3c = t435;
    *(uint8_t*)0x7fff001fef3b = t436;
    *(uint8_t*)0x7fff001fef3a = t437;
    *(uint8_t*)0x7fff001fef39 = t438;
    *(uint64_t*)0x7fff001fef38 = v8318;

    // 0x1422f06ce: mov qword ptr [r15 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t439;
    *(uint8_t*)0x7fff001fef46 = t440;
    *(uint8_t*)0x7fff001fef45 = t441;
    *(uint8_t*)0x7fff001fef44 = t442;
    *(uint8_t*)0x7fff001fef43 = t443;
    *(uint8_t*)0x7fff001fef42 = t444;
    *(uint8_t*)0x7fff001fef41 = t445;
    *(uint64_t*)0x7fff001fef40 = v8386;

    // 0x1422f0710: mov qword ptr [r15 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t446;
    *(uint8_t*)0x7fff001fef66 = t447;
    *(uint8_t*)0x7fff001fef65 = t448;
    *(uint8_t*)0x7fff001fef64 = t449;
    *(uint8_t*)0x7fff001fef63 = t450;
    *(uint8_t*)0x7fff001fef62 = t451;
    *(uint8_t*)0x7fff001fef61 = t452;
    *(uint64_t*)0x7fff001fef60 = v8458;

    // 0x1422f0746: mov qword ptr [r15 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t453;
    *(uint8_t*)0x7fff001fef96 = t454;
    *(uint8_t*)0x7fff001fef95 = t455;
    *(uint8_t*)0x7fff001fef94 = t456;
    *(uint8_t*)0x7fff001fef93 = t457;
    *(uint8_t*)0x7fff001fef92 = t458;
    *(uint8_t*)0x7fff001fef91 = t459;
    *(uint64_t*)0x7fff001fef90 = v8541;

    // 0x1422f07d8: movzx edx, dl
    *(bytes<0>*)<sym> = t460;
    *(bytes<0>*)<sym> = t461;

    // 0x1422f07f7: mov qword ptr [r15 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t462;
    *(uint8_t*)0x7fff001fef9e = t463;
    *(uint8_t*)0x7fff001fef9d = t464;
    *(uint8_t*)0x7fff001fef9c = t465;
    *(uint8_t*)0x7fff001fef9b = t466;
    *(uint8_t*)0x7fff001fef9a = t467;
    *(uint8_t*)0x7fff001fef99 = t468;
    *(uint64_t*)0x7fff001fef98 = v8645;

    // 0x1422f07fe: mov qword ptr [r15 + 0x168], rdi
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8743;

    // 0x1422f0805: mov qword ptr [r15 + 0x160], rdx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8735;

    // 0x1422f0872: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t469;
    *(uint8_t*)0x7fff001fefb6 = t470;
    *(uint8_t*)0x7fff001fefb5 = t471;
    *(uint8_t*)0x7fff001fefb4 = t472;
    *(uint8_t*)0x7fff001fefb3 = t473;
    *(uint8_t*)0x7fff001fefb2 = t474;
    *(uint8_t*)0x7fff001fefb1 = t475;
    *(uint64_t*)0x7fff001fefb0 = v8893;

    // 0x1422f08dc: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xd3;
    *(uint8_t*)0x7fff001fefde = 0xba;
    *(uint8_t*)0x7fff001fefdd = 0x9;
    *(uint8_t*)0x7fff001fefdc = 0x3f;
    *(uint8_t*)0x7fff001fefdb = 0x93;
    *(uint8_t*)0x7fff001fefda = 0x5b;
    *(uint8_t*)0x7fff001fefd9 = 0x8e;
    *(uint64_t*)0x7fff001fefd8 = v9002;

    // 0x1422f08fd: mov qword ptr [r15 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xc6;
    *(uint8_t*)0x7fff001fefe6 = 0x1e;
    *(uint8_t*)0x7fff001fefe5 = 0xf0;
    *(uint8_t*)0x7fff001fefe4 = 0x15;
    *(uint8_t*)0x7fff001fefe3 = 0xa;
    *(uint8_t*)0x7fff001fefe2 = 0x54;
    *(uint8_t*)0x7fff001fefe1 = 0xdd;
    *(uint64_t*)0x7fff001fefe0 = v9032;

    // 0x1422f0936: mov qword ptr [r15 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x40;
    *(uint8_t*)0x7fff001fefe9 = 0xb7;
    *(uint64_t*)0x7fff001fefe8 = v9087;

    // 0x1404160f7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x60;
    *(uint64_t*)0x7fff001fee38 = 0x1404160fc;

    // 0x140416104: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x61;
    *(uint64_t*)0x7fff001feff8 = 0x140416108;

    // 0x923ace792ecdb7f7: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t476;
    *(uint8_t*)0x923ace792ecdb7f7 = t476;

    // 0x923ace792ecdb7f9: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t477;
    *(uint8_t*)0x923ace792ecdb7f7 = t477;

    // 0x923ace792ecdb7fb: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t478;
    *(uint8_t*)0x923ace792ecdb7f7 = t478;

    // 0x923ace792ecdb7fd: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t479;
    *(uint8_t*)0x923ace792ecdb7f7 = t479;

    // 0x923ace792ecdb7ff: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t480;
    *(uint8_t*)0x923ace792ecdb7f7 = t480;

    // 0x923ace792ecdb801: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t481;
    *(uint8_t*)0x923ace792ecdb7f7 = t481;

    // 0x923ace792ecdb803: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t482;
    *(uint8_t*)0x923ace792ecdb7f7 = t482;

    // 0x923ace792ecdb805: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t483;
    *(uint8_t*)0x923ace792ecdb7f7 = t483;

    // 0x923ace792ecdb807: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t484;
    *(uint8_t*)0x923ace792ecdb7f7 = t484;

    // 0x923ace792ecdb809: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t485;
    *(uint8_t*)0x923ace792ecdb7f7 = t485;

    // 0x923ace792ecdb80b: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t486;
    *(uint8_t*)0x923ace792ecdb7f7 = t486;

    // 0x923ace792ecdb80d: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t487;
    *(uint8_t*)0x923ace792ecdb7f7 = t487;

    // 0x923ace792ecdb80f: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t488;
    *(uint8_t*)0x923ace792ecdb7f7 = t488;

    // 0x923ace792ecdb811: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t489;
    *(uint8_t*)0x923ace792ecdb7f7 = t489;

    // 0x923ace792ecdb813: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t490;
    *(uint8_t*)0x923ace792ecdb7f7 = t490;

    // 0x923ace792ecdb815: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t491;
    *(uint8_t*)0x923ace792ecdb7f7 = t491;

    // 0x923ace792ecdb817: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t492;
    *(uint8_t*)0x923ace792ecdb7f7 = t492;

    // 0x923ace792ecdb819: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t493;
    *(uint8_t*)0x923ace792ecdb7f7 = t493;

    // 0x923ace792ecdb81b: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t494;
    *(uint8_t*)0x923ace792ecdb7f7 = t494;

    // 0x923ace792ecdb81d: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t495;
    *(uint8_t*)0x923ace792ecdb7f7 = t495;

    // 0x923ace792ecdb81f: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t496;
    *(uint8_t*)0x923ace792ecdb7f7 = t496;

    // 0x923ace792ecdb821: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t497;
    *(uint8_t*)0x923ace792ecdb7f7 = t497;

    // 0x923ace792ecdb823: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t498;
    *(uint8_t*)0x923ace792ecdb7f7 = t498;

    // 0x923ace792ecdb825: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t499;
    *(uint8_t*)0x923ace792ecdb7f7 = t499;

    // 0x923ace792ecdb827: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t500;
    *(uint8_t*)0x923ace792ecdb7f7 = t500;

    // 0x923ace792ecdb829: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t501;
    *(uint8_t*)0x923ace792ecdb7f7 = t501;

    // 0x923ace792ecdb82b: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t502;
    *(uint8_t*)0x923ace792ecdb7f7 = t502;

    // 0x923ace792ecdb82d: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t503;
    *(uint8_t*)0x923ace792ecdb7f7 = t503;

    // 0x923ace792ecdb82f: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t504;
    *(uint8_t*)0x923ace792ecdb7f7 = t504;

    // 0x923ace792ecdb831: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t505;
    *(uint8_t*)0x923ace792ecdb7f7 = t505;

    // 0x923ace792ecdb833: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t506;
    *(uint8_t*)0x923ace792ecdb7f7 = t506;

    // 0x923ace792ecdb835: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t507;
    *(uint8_t*)0x923ace792ecdb7f7 = t507;

    // 0x923ace792ecdb837: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t508;
    *(uint8_t*)0x923ace792ecdb7f7 = t508;

    // 0x923ace792ecdb839: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t509;
    *(uint8_t*)0x923ace792ecdb7f7 = t509;

    // 0x923ace792ecdb83b: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t510;
    *(uint8_t*)0x923ace792ecdb7f7 = t510;

    // 0x923ace792ecdb83d: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t511;
    *(uint8_t*)0x923ace792ecdb7f7 = t511;

    // 0x923ace792ecdb83f: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t512;
    *(uint8_t*)0x923ace792ecdb7f7 = t512;

    // 0x923ace792ecdb841: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t513;
    *(uint8_t*)0x923ace792ecdb7f7 = t513;

    // 0x923ace792ecdb843: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t514;
    *(uint8_t*)0x923ace792ecdb7f7 = t514;

    // 0x923ace792ecdb845: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t515;
    *(uint8_t*)0x923ace792ecdb7f7 = t515;

    // 0x923ace792ecdb847: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t516;
    *(uint8_t*)0x923ace792ecdb7f7 = t516;

    // 0x923ace792ecdb849: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t517;
    *(uint8_t*)0x923ace792ecdb7f7 = t517;

    // 0x923ace792ecdb84b: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t518;
    *(uint8_t*)0x923ace792ecdb7f7 = t518;
```
