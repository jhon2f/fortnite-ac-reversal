# Devirtualized pseudocode — chain driver_14039a95b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039a95b` |
| seed | `0xbb4dc750bf04c9ba` |
| insns_emulated | `3833` |
| expected_insns | `1456` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x94bcfbc1001c8497` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1366 |
| raw mem_writes | 6090 |
| stmts after lifting | 2906 |
| constant-only writes before fold | 1605 |
| constant-only writes after fold  | 1605 |
| byte-stores coalesced | 139 |
| stmts killed by DCE | 988 |
| CSE duplicate RHS avoided | 79 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.59 |

## Final register state (meta.final_regs)

```
   rax = 0x94bcfbc1001c7281
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x94bcfbc1001c8499
```

## CSE common sub-expressions

```
    t1 = (v6365 ^ v6361)
    t2 = (v6367 * v6361)
    t3 = (v6378 >> 0x3c)
    t4 = (v6387 >> 0x20)
    t5 = (v6389 >> (zext<64>(extract<7:0>(v6380)) & 0x3f))
    t6 = (v6396 ^ v6374)
    t7 = (v6412 ^ v6410)
    t8 = (v6414 * v6410)
    t9 = (v6425 >> 0x3c)
   t10 = (v6434 >> 0x20)
   t11 = (v6436 >> (zext<64>(extract<7:0>(v6427)) & 0x3f))
   t12 = (v6403 * v6361)
   t13 = (v6443 ^ v6421)
   t14 = (v6454 * v6410)
   t15 = (v6461 ^ v6450)
   t16 = (v6474 ^ v6472)
   t17 = (v6476 * v6472)
   t18 = (v6487 >> 0x3c)
   t19 = (v6496 >> 0x20)
   t20 = (v6498 >> (zext<64>(extract<7:0>(v6489)) & 0x3f))
   t21 = (v6512 ^ v6465)
   t22 = (v6505 ^ v6483)
   t23 = (v6521 * v6472)
   t24 = (v6528 ^ v6450)
   t25 = (v6539 ^ v6532)
   t26 = (v6541 | v6514)
   t27 = concat(0x0, ((v6597 == 1) ? 0x1 : 0x0))
   t28 = (v6603 ^ v6601)
   t29 = (v6605 * v6601)
   t30 = (v6616 >> 0x3c)
   t31 = (v6625 >> 0x20)
   t32 = (v6627 >> (zext<64>(extract<7:0>(v6618)) & 0x3f))
   t33 = concat(0x0, (((v6597 == 1) ? 0x1 : 0x0) & 0x1))
   t34 = (v6634 ^ v6612)
   t35 = (v6648 * v6601)
   t36 = (v6655 ^ v6450)
   t37 = concat(0x0, ((v6681 == 1) ? 0x1 : 0x0))
   t38 = (v6689 ^ v6687)
   t39 = (v6691 * v6687)
   t40 = (v6702 >> 0x3c)
   t41 = (v6711 >> 0x20)
   t42 = (v6713 >> (zext<64>(extract<7:0>(v6704)) & 0x3f))
   t43 = zext<?>(v6728)
   t44 = zext<?>(v6731)
   t45 = (v6720 ^ v6698)
   t46 = (v6750 * v6687)
   t47 = (v6757 ^ v6450)
   t48 = (v6787 - v6779)
   t49 = (v6797 + v6789)
   t50 = (v6799 * v6732)
   t51 = (v6807 + v6779)
   t52 = (v6825 ^ v6821)
   t53 = (v6827 * v6821)
   t54 = (v6838 >> 0x3c)
   t55 = (v6847 >> 0x20)
   t56 = (v6849 >> (zext<64>(extract<7:0>(v6840)) & 0x3f))
   t57 = (v6865 ^ v6863)
   t58 = (v6869 * v6863)
   t59 = (v6880 >> 0x3c)
   t60 = (v6889 >> 0x20)
   t61 = (v6891 >> (zext<64>(extract<7:0>(v6882)) & 0x3f))
   t62 = (v6856 ^ v6834)
   t63 = (v6905 * v6821)
   t64 = (v6898 ^ v6876)
   t65 = (v6916 * v6863)
   t66 = (v6923 ^ v6912)
   t67 = (v6934 ^ v6927)
   t68 = (v6958 ^ v6956)
   t69 = (v6960 * v6956)
   t70 = (v6971 >> 0x3c)
   t71 = (v6980 >> 0x20)
   t72 = (v6982 >> (zext<64>(extract<7:0>(v6973)) & 0x3f))
   t73 = (v6989 ^ v6967)
   t74 = (v6996 * v6956)
   t75 = (v7003 ^ v6912)
   t76 = (v7014 ^ v7007)
   t77 = (v7038 ^ v7036)
   t78 = (v7042 * v7036)
   t79 = (v7053 >> 0x3c)
   t80 = (v7062 >> 0x20)
   t81 = (v7064 >> (zext<64>(extract<7:0>(v7055)) & 0x3f))
   t82 = (v7071 ^ v7049)
   t83 = (v7078 * v7036)
   t84 = (v7085 ^ v6912)
   t85 = (v7096 ^ v7089)
   t86 = (v7142 - v6819)
   t87 = (v7173 | v6943)
   t88 = (v7175 | v7105)
   t89 = concat(0x0, ((v7187 == 1) ? 0x1 : 0x0))
   t90 = (v7215 ^ v7213)
   t91 = (v7217 * v7213)
   t92 = (v7228 >> 0x3c)
   t93 = (v7237 >> 0x20)
   t94 = (v7239 >> (zext<64>(extract<7:0>(v7230)) & 0x3f))
   t95 = (v7246 ^ v7224)
   t96 = (v7253 * v7213)
   t97 = (v7260 ^ v6912)
   t98 = (v7264 - v6819)
   t99 = (v7315 ^ v7311)
  t100 = (v7317 * v7311)
  t101 = (v7328 >> 0x3c)
  t102 = (v7337 >> 0x20)
  t103 = (v7339 >> (zext<64>(extract<7:0>(v7330)) & 0x3f))
  t104 = (v7353 + v7290)
  t105 = (v7346 ^ v7324)
  t106 = (v7363 * v7311)
  t107 = (v7376 ^ v7374)
  t108 = (v7378 * v7374)
  t109 = (v7389 >> 0x3c)
  t110 = (v7398 >> 0x20)
  t111 = (v7400 >> (zext<64>(extract<7:0>(v7391)) & 0x3f))
  t112 = (v7407 ^ v7385)
  t113 = (v7414 * v7374)
  t114 = (v7370 ^ v7421)
  t115 = (v7434 ^ v7432)
  t116 = (v7436 * v7432)
  t117 = (v7447 >> 0x3c)
  t118 = (v7456 >> 0x20)
  t119 = (v7458 >> (zext<64>(extract<7:0>(v7449)) & 0x3f))
  t120 = (v7472 ^ v7425)
  t121 = (v7465 ^ v7443)
  t122 = (v7481 * v7432)
  t123 = (v7488 ^ v7421)
  t124 = (v7499 ^ v7492)
  t125 = (v7501 | v7474)
  t126 = (v7517 ^ v7515)
  t127 = (v7519 * v7515)
  t128 = (v7530 >> 0x3c)
  t129 = (v7539 >> 0x20)
  t130 = (v7541 >> (zext<64>(extract<7:0>(v7532)) & 0x3f))
  t131 = (v7548 ^ v7526)
  t132 = (v7555 * v7515)
  t133 = (v7562 ^ v7421)
  t134 = (v7573 ^ v7566)
  t135 = (v7607 - v7599)
  t136 = (v7575 | v7508)
  t137 = concat(0x0, ((v7646 == 1) ? 0x1 : 0x0))
  t138 = (v7313 ^ v7679)
  t139 = (v7681 * v7679)
  t140 = (v7692 >> 0x3c)
  t141 = (v7701 >> 0x20)
  t142 = (v7703 >> (zext<64>(extract<7:0>(v7694)) & 0x3f))
  t143 = (v7710 ^ v7688)
  t144 = (v7747 * v7679)
  t145 = (v7754 ^ v7421)
  t146 = (v7776 - v6819)
  t147 = (v7810 + v7802)
  t148 = (v7599 + v2984)
  t149 = (v7836 + v7828)
  t150 = (v7932 * v7934)
  t151 = (v7936 - v7924)
  t152 = (v7940 * v7948)
  t153 = (v7958 - v7924)
  t154 = (v7954 - v7924)
  t155 = -(v7924)
  t156 = (v7990 * v7934)
  t157 = (v7992 - v7924)
  t158 = (v7924 + v7950)
  t159 = (v7962 - v7950)
  t160 = (v7970 - v7950)
  t161 = (v7982 - v7950)
  t162 = (v7996 - v7950)
  t163 = (v8165 * v8167)
  t164 = (v8173 * v7948)
  t165 = zext<?>(v8197)
  t166 = zext<?>(v8200)
  t167 = zext<?>(v8208)
  t168 = zext<?>(v8211)
  t169 = zext<?>(v8219)
  t170 = zext<?>(v8228)
  t171 = zext<?>(v8231)
  t172 = zext<?>(v8239)
  t173 = zext<?>(v8248)
  t174 = zext<?>(v8257)
  t175 = zext<?>(v8266)
  t176 = (v8274 >> 0x1d)
  t177 = zext<?>(v8283)
  t178 = zext<?>(v8286)
  t179 = (v8294 >> 0x1c)
  t180 = zext<?>(v8305)
  t181 = concat(0x0, (((~(v8322) & ~(v8326)) == 1) ? 0x1 : 0x0))
  t182 = zext<?>(v8338)
  t183 = zext<?>(v8349)
  t184 = zext<?>(v8358)
  t185 = (v8359 << 0x1d)
  t186 = (v8267 | v8369)
  t187 = zext<?>(v8383)
  t188 = zext<?>(v8391)
  t189 = (v8399 >> 0x3a)
  t190 = (v8408 >> 0x39)
  t191 = concat(extract<63:8>(v8412), (extract<7:0>(v8412) & 0x14))
  t192 = zext<?>(v8426)
  t193 = concat(extract<63:8>(v8427), ((v8433 == 1) ? 0x1 : 0x0))
  t194 = concat(0x0, ((((~(v8322) & ~(v8326)) == 1) ? 0x1 : 0x0) & ((v8433 == 1) ? 0x1 : 0x0)))
  t195 = concat(extract<63:8>(v8427), (((~(v8446) & ~(v8450)) == 1) ? 0x1 : 0x0))
  t196 = concat(extract<63:8>(v8427), ((((~(v8446) & ~(v8450)) == 1) ? 0x1 : 0x0) | ((((~(v8322) & ~(v8326)) == 1) ? 0x1 : 0x0) & ((v8433 == 1) ? 0x1 : 0x0))))
  t197 = concat(extract<63:8>(v8427), (((((~(v8446) & ~(v8450)) == 1) ? 0x1 : 0x0) | ((((~(v8322) & ~(v8326)) == 1) ? 0x1 : 0x0) & ((v8433 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v8412) & 0x14)))
  t198 = concat(extract<63:8>(v8401), (extract<7:0>(v8401) + zext<?>(v8470)))
  t199 = (v8507 & v8376)
  t200 = concat(extract<63:8>(v8401), ((extract<7:0>(v8401) + zext<?>(v8470)) - (((((~(v8446) & ~(v8450)) == 1) ? 0x1 : 0x0) | ((((~(v8322) & ~(v8326)) == 1) ? 0x1 : 0x0) & ((v8433 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v8412) & 0x14))))
  t201 = concat(extract<63:8>(v8401), (((extract<7:0>(v8401) + zext<?>(v8470)) - (((((~(v8446) & ~(v8450)) == 1) ? 0x1 : 0x0) | ((((~(v8322) & ~(v8326)) == 1) ? 0x1 : 0x0) & ((v8433 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v8412) & 0x14))) + 0xa))
  t202 = zext<?>(v8533)
  t203 = (v8534 << 0x3a)
  t204 = (v8509 | v8536)
  t205 = (v8550 * v8543)
  t206 = (v8552 - v8185)
  t207 = (v8543 - v8185)
  t208 = (v8167 - v8185)
  t209 = (v8659 - v8663)
  t210 = (v8673 + v8665)
  t211 = (v8692 - v8663)
  t212 = (v8696 + v8685)
  t213 = (v8724 + v8716)
  t214 = (v8774 | v6936)
  t215 = (v8785 - v8410)
  t216 = (v8776 | v7016)
  t217 = concat(extract<63:8>(v8716), ((v8820 == 0) ? 0x1 : 0x0))
  t218 = concat(extract<63:8>(v8716), (((v8820 == 0) ? 0x1 : 0x0) | 0x1))
  t219 = concat(extract<63:8>(v8716), ((((v8820 == 0) ? 0x1 : 0x0) | 0x1) & 0xd9))
  t220 = zext<?>(v8915)
  t221 = (v8787 * v8918)
  t222 = (v8936 + v8783)
  t223 = concat(extract<63:8>(v9205), 0x0)
  t224 = (v9404 * v9406)
  t225 = (v9412 * v9420)
  t226 = (v9472 * v9406)
  t227 = (v9456 - v9422)
  t228 = (v9464 - v9422)
  t229 = (v9478 - v9422)
  t230 = (v9486 - v9422)
  t231 = (v9706 * v9420)
  t232 = (v9768 * v9420)
  t233 = (v9758 - v9776)
  t234 = (v9788 + v9780)
  t235 = (v9810 + v9802)
  t236 = (v9698 - v9714)
  t237 = (v9839 + v9831)
  t238 = (v9861 + v9853)
  t239 = (v9881 + v9714)
  t240 = (v9929 + v9927)
  t241 = (v9964 | v9983)
  t242 = (v9985 * v9975)
  t243 = (v10017 - v10015)
  t244 = (v10019 * v8918)
  t245 = (v10027 + v10015)
  t246 = (v10072 * v10074)
  t247 = (v10080 * v9983)
  t248 = (v10092 - v10088)
  t249 = (v10100 - v10088)
  t250 = (v10138 + v10130)
  t251 = (v10211 - v10213)
  t252 = (v10227 - v10213)
  t253 = (v10247 + v10245)
  t254 = (v10213 + v2984)
  t255 = (v10273 + v10265)
  t256 = (v10320 + v10312)
  t257 = (v10342 + v10334)
  t258 = (v10364 + v9776)
  t259 = (v10412 + v10404)
  t260 = (v10414 + v7889)
  t261 = extract<63:56>(v2048)
  t262 = extract<55:48>(v2048)
  t263 = extract<47:40>(v2048)
  t264 = extract<39:32>(v2048)
  t265 = extract<31:24>(v2048)
  t266 = extract<23:16>(v2048)
  t267 = extract<15:8>(v2048)
  t268 = extract<63:56>(v2050)
  t269 = extract<55:48>(v2050)
  t270 = extract<47:40>(v2050)
  t271 = extract<39:32>(v2050)
  t272 = extract<31:24>(v2050)
  t273 = extract<23:16>(v2050)
  t274 = extract<15:8>(v2050)
  t275 = extract<63:56>(v2054)
  t276 = extract<55:48>(v2054)
  t277 = extract<47:40>(v2054)
  t278 = extract<39:32>(v2054)
  t279 = extract<31:24>(v2054)
  t280 = extract<23:16>(v2054)
  t281 = extract<15:8>(v2054)
  t282 = extract<63:56>(v2058)
  t283 = extract<55:48>(v2058)
  t284 = extract<47:40>(v2058)
  t285 = extract<39:32>(v2058)
  t286 = extract<31:24>(v2058)
  t287 = extract<23:16>(v2058)
  t288 = extract<15:8>(v2058)
  t289 = extract<63:56>(v2056)
  t290 = extract<55:48>(v2056)
  t291 = extract<47:40>(v2056)
  t292 = extract<39:32>(v2056)
  t293 = extract<31:24>(v2056)
  t294 = extract<23:16>(v2056)
  t295 = extract<15:8>(v2056)
  t296 = extract<63:56>(v2051)
  t297 = extract<55:48>(v2051)
  t298 = extract<47:40>(v2051)
  t299 = extract<39:32>(v2051)
  t300 = extract<31:24>(v2051)
  t301 = extract<23:16>(v2051)
  t302 = extract<15:8>(v2051)
  t303 = extract<63:56>(v2053)
  t304 = extract<55:48>(v2053)
  t305 = extract<47:40>(v2053)
  t306 = extract<39:32>(v2053)
  t307 = extract<31:24>(v2053)
  t308 = extract<23:16>(v2053)
  t309 = extract<15:8>(v2053)
  t310 = extract<63:56>(v2055)
  t311 = extract<55:48>(v2055)
  t312 = extract<47:40>(v2055)
  t313 = extract<39:32>(v2055)
  t314 = extract<31:24>(v2055)
  t315 = extract<23:16>(v2055)
  t316 = extract<15:8>(v2055)
  t317 = extract<63:56>(v2057)
  t318 = extract<55:48>(v2057)
  t319 = extract<47:40>(v2057)
  t320 = extract<39:32>(v2057)
  t321 = extract<31:24>(v2057)
  t322 = extract<23:16>(v2057)
  t323 = extract<15:8>(v2057)
  t324 = extract<63:56>(v2403)
  t325 = extract<55:48>(v2403)
  t326 = extract<47:40>(v2403)
  t327 = extract<39:32>(v2403)
  t328 = extract<31:24>(v2403)
  t329 = extract<23:16>(v2403)
  t330 = extract<15:8>(v2403)
  t331 = extract<63:56>(v2059)
  t332 = extract<55:48>(v2059)
  t333 = extract<47:40>(v2059)
  t334 = extract<39:32>(v2059)
  t335 = extract<31:24>(v2059)
  t336 = extract<23:16>(v2059)
  t337 = extract<15:8>(v2059)
  t338 = extract<63:56>(v2049)
  t339 = extract<55:48>(v2049)
  t340 = extract<47:40>(v2049)
  t341 = extract<39:32>(v2049)
  t342 = extract<31:24>(v2049)
  t343 = extract<23:16>(v2049)
  t344 = extract<15:8>(v2049)
  t345 = extract<63:56>(v3017)
  t346 = extract<55:48>(v3017)
  t347 = extract<47:40>(v3017)
  t348 = extract<39:32>(v3017)
  t349 = extract<31:24>(v3017)
  t350 = extract<23:16>(v3017)
  t351 = extract<15:8>(v3017)
  t352 = extract<63:56>(v3034)
  t353 = extract<55:48>(v3034)
  t354 = extract<47:40>(v3034)
  t355 = extract<39:32>(v3034)
  t356 = extract<31:24>(v3034)
  t357 = extract<23:16>(v3034)
  t358 = extract<15:8>(v3034)
  t359 = extract<63:56>(v3060)
  t360 = extract<55:48>(v3060)
  t361 = extract<47:40>(v3060)
  t362 = extract<39:32>(v3060)
  t363 = extract<31:24>(v3060)
  t364 = extract<23:16>(v3060)
  t365 = extract<15:8>(v3060)
  t366 = extract<63:56>(v3073)
  t367 = extract<55:48>(v3073)
  t368 = extract<47:40>(v3073)
  t369 = extract<39:32>(v3073)
  t370 = extract<31:24>(v3073)
  t371 = extract<23:16>(v3073)
  t372 = extract<15:8>(v3073)
  t373 = extract<63:56>(v3099)
  t374 = extract<55:48>(v3099)
  t375 = extract<47:40>(v3099)
  t376 = extract<39:32>(v3099)
  t377 = extract<31:24>(v3099)
  t378 = extract<23:16>(v3099)
  t379 = extract<15:8>(v3099)
  t380 = extract<63:56>(v3125)
  t381 = extract<55:48>(v3125)
  t382 = extract<47:40>(v3125)
  t383 = extract<39:32>(v3125)
  t384 = extract<31:24>(v3125)
  t385 = extract<23:16>(v3125)
  t386 = extract<15:8>(v3125)
  t387 = extract<63:56>(v3140)
  t388 = extract<55:48>(v3140)
  t389 = extract<47:40>(v3140)
  t390 = extract<39:32>(v3140)
  t391 = extract<31:24>(v3140)
  t392 = extract<23:16>(v3140)
  t393 = extract<15:8>(v3140)
  t394 = extract<63:56>(v3153)
  t395 = extract<55:48>(v3153)
  t396 = extract<47:40>(v3153)
  t397 = extract<39:32>(v3153)
  t398 = extract<31:24>(v3153)
  t399 = extract<23:16>(v3153)
  t400 = extract<15:8>(v3153)
  t401 = extract<63:56>(v3166)
  t402 = extract<55:48>(v3166)
  t403 = extract<47:40>(v3166)
  t404 = extract<39:32>(v3166)
  t405 = extract<31:24>(v3166)
  t406 = extract<23:16>(v3166)
  t407 = extract<15:8>(v3166)
  t408 = extract<63:56>(v3179)
  t409 = extract<55:48>(v3179)
  t410 = extract<47:40>(v3179)
  t411 = extract<39:32>(v3179)
  t412 = extract<31:24>(v3179)
  t413 = extract<23:16>(v3179)
  t414 = extract<15:8>(v3179)
  t415 = extract<63:56>(v3138)
  t416 = extract<55:48>(v3138)
  t417 = extract<47:40>(v3138)
  t418 = extract<39:32>(v3138)
  t419 = extract<31:24>(v3138)
  t420 = extract<23:16>(v3138)
  t421 = extract<15:8>(v3138)
  t422 = extract<63:56>(v3630)
  t423 = extract<55:48>(v3630)
  t424 = extract<47:40>(v3630)
  t425 = extract<39:32>(v3630)
  t426 = extract<31:24>(v3630)
  t427 = extract<23:16>(v3630)
  t428 = extract<15:8>(v3630)
  t429 = extract<63:56>(v3694)
  t430 = extract<55:48>(v3694)
  t431 = extract<47:40>(v3694)
  t432 = extract<39:32>(v3694)
  t433 = extract<31:24>(v3694)
  t434 = extract<23:16>(v3694)
  t435 = extract<15:8>(v3694)
  t436 = (v6659 - v6666)
  t437 = (((v6597 == 1) ? 0x1 : 0x0) & 0x1)
  t438 = zext<?>(v6727)
  t439 = (extract<31:0>(v6685) & v6728)
  t440 = extract<63:56>(v6732)
  t441 = extract<55:48>(v6732)
  t442 = extract<47:40>(v6732)
  t443 = extract<39:32>(v6732)
  t444 = extract<31:24>(v6731)
  t445 = extract<23:16>(v6731)
  t446 = extract<15:8>(v6731)
  t447 = extract<63:56>(v6761)
  t448 = extract<55:48>(v6761)
  t449 = extract<47:40>(v6761)
  t450 = extract<39:32>(v6761)
  t451 = extract<31:24>(v6761)
  t452 = extract<23:16>(v6761)
  t453 = extract<15:8>(v6761)
  t454 = extract<63:56>(v6936)
  t455 = extract<55:48>(v6936)
  t456 = extract<47:40>(v6936)
  t457 = extract<39:32>(v6936)
  t458 = extract<31:24>(v6936)
  t459 = extract<23:16>(v6936)
  t460 = extract<15:8>(v6936)
  t461 = extract<63:56>(v7016)
  t462 = extract<55:48>(v7016)
  t463 = extract<47:40>(v7016)
  t464 = extract<39:32>(v7016)
  t465 = extract<31:24>(v7016)
  t466 = extract<23:16>(v7016)
  t467 = extract<15:8>(v7016)
  t468 = extract<63:56>(v7098)
  t469 = extract<55:48>(v7098)
  t470 = extract<47:40>(v7098)
  t471 = extract<39:32>(v7098)
  t472 = extract<31:24>(v7098)
  t473 = extract<23:16>(v7098)
  t474 = extract<15:8>(v7098)
  t475 = extract<63:56>(v6819)
  t476 = extract<55:48>(v6819)
  t477 = extract<47:40>(v6819)
  t478 = extract<39:32>(v6819)
  t479 = extract<31:24>(v6819)
  t480 = extract<23:16>(v6819)
  t481 = extract<15:8>(v6819)
  t482 = extract<63:56>(v7758)
  t483 = extract<55:48>(v7758)
  t484 = extract<47:40>(v7758)
  t485 = extract<39:32>(v7758)
  t486 = extract<31:24>(v7758)
  t487 = extract<23:16>(v7758)
  t488 = extract<15:8>(v7758)
  t489 = extract<63:56>(v7889)
  t490 = extract<55:48>(v7889)
  t491 = extract<47:40>(v7889)
  t492 = extract<39:32>(v7889)
  t493 = extract<31:24>(v7889)
  t494 = extract<23:16>(v7889)
  t495 = extract<15:8>(v7889)
  t496 = extract<63:56>(v8126)
  t497 = extract<55:48>(v8126)
  t498 = extract<47:40>(v8126)
  t499 = extract<39:32>(v8126)
  t500 = extract<31:24>(v8126)
  t501 = extract<23:16>(v8126)
  t502 = extract<15:8>(v8126)
  t503 = extract<31:0>(v8195)
  t504 = (v8197 & 0x1fffffff)
  t505 = (v8208 & 0x2844475)
  t506 = (v8211 + v8211)
  t507 = extract<31:0>((0x12844475 + v8195))
  t508 = (v8228 & 0x1fffffff)
  t509 = -(v8219)
  t510 = (v8239 + extract<31:0>(v8195))
  t511 = (v8248 + 0x12844475)
  t512 = (v8257 & 0x1fffffff)
  t513 = extract<31:0>(v8276)
  t514 = (v8283 & 0x1fffffff)
  t515 = (extract<31:0>(v8298) & 0x49002f9)
  t516 = (v8266 - v8231)
  t517 = (v8231 - v8200)
  t518 = ((extract<31:0>(v8276) + 0x248017c) + zext<?>(v8332))
  t519 = (v8338 - v8305)
  t520 = (v8349 - extract<31:0>(v8328))
  t521 = (v8358 & 0x1fffffff)
  t522 = (v8338 & 0x1fffffff)
  t523 = (v8305 + extract<31:0>(v8328))
  t524 = (v8383 - v8391)
  t525 = (v8391 - v8286)
  t526 = (((extract<7:0>(v8401) + zext<?>(v8470)) - (((((~(v8446) & ~(v8450)) == 1) ? 0x1 : 0x0) | ((((~(v8322) & ~(v8326)) == 1) ? 0x1 : 0x0) & ((v8433 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v8412) & 0x14))) + 0xa)
  t527 = zext<?>(v8532)
  t528 = ((((v8820 == 0) ? 0x1 : 0x0) | 0x1) & 0xd9)
  t529 = zext<?>(v8914)
  t530 = extract<63:56>(v8918)
  t531 = extract<55:48>(v8918)
  t532 = extract<47:40>(v8918)
  t533 = extract<39:32>(v8918)
  t534 = extract<31:24>(v8915)
  t535 = extract<23:16>(v8915)
  t536 = extract<15:8>(v8915)
  t537 = extract<63:56>(v9192)
  t538 = extract<55:48>(v9192)
  t539 = extract<47:40>(v9192)
  t540 = extract<39:32>(v9192)
  t541 = extract<31:24>(v9192)
  t542 = extract<23:16>(v9192)
  t543 = extract<15:8>(v9192)
  t544 = extract<63:56>(v9205)
  t545 = extract<55:48>(v9205)
  t546 = extract<47:40>(v9205)
  t547 = extract<39:32>(v9205)
  t548 = extract<31:24>(v9205)
  t549 = extract<23:16>(v9205)
  t550 = extract<15:8>(v9205)
  t551 = extract<63:56>(v8647)
  t552 = extract<55:48>(v8647)
  t553 = extract<47:40>(v8647)
  t554 = extract<39:32>(v8647)
  t555 = extract<31:24>(v8647)
  t556 = extract<23:16>(v8647)
  t557 = extract<15:8>(v8647)
  t558 = extract<63:56>(v8766)
  t559 = extract<55:48>(v8766)
  t560 = extract<47:40>(v8766)
  t561 = extract<39:32>(v8766)
  t562 = extract<31:24>(v8766)
  t563 = extract<23:16>(v8766)
  t564 = extract<15:8>(v8766)
  t565 = extract<63:56>(v8940)
  t566 = extract<55:48>(v8940)
  t567 = extract<47:40>(v8940)
  t568 = extract<39:32>(v8940)
  t569 = extract<31:24>(v8940)
  t570 = extract<23:16>(v8940)
  t571 = extract<15:8>(v8940)
  t572 = extract<63:56>(v9628)
  t573 = extract<55:48>(v9628)
  t574 = extract<47:40>(v9628)
  t575 = extract<39:32>(v9628)
  t576 = extract<31:24>(v9628)
  t577 = extract<23:16>(v9628)
  t578 = extract<15:8>(v9628)
  t579 = extract<63:56>(v9943)
  t580 = extract<55:48>(v9943)
  t581 = extract<47:40>(v9943)
  t582 = extract<39:32>(v9943)
  t583 = extract<31:24>(v9943)
  t584 = extract<23:16>(v9943)
  t585 = extract<15:8>(v9943)
  t586 = extract<63:56>(v9996)
  t587 = extract<55:48>(v9996)
  t588 = extract<47:40>(v9996)
  t589 = extract<39:32>(v9996)
  t590 = extract<31:24>(v9996)
  t591 = extract<23:16>(v9996)
  t592 = extract<15:8>(v9996)
  t593 = extract<63:56>(v10031)
  t594 = extract<55:48>(v10031)
  t595 = extract<47:40>(v10031)
  t596 = extract<39:32>(v10031)
  t597 = extract<31:24>(v10031)
  t598 = extract<23:16>(v10031)
  t599 = extract<15:8>(v10031)
  t600 = extract<63:56>(v10190)
  t601 = extract<55:48>(v10190)
  t602 = extract<47:40>(v10190)
  t603 = extract<39:32>(v10190)
  t604 = extract<31:24>(v10190)
  t605 = extract<23:16>(v10190)
  t606 = extract<15:8>(v10190)
  t607 = extract<63:56>(v10287)
  t608 = extract<55:48>(v10287)
  t609 = extract<47:40>(v10287)
  t610 = extract<39:32>(v10287)
  t611 = extract<31:24>(v10287)
  t612 = extract<23:16>(v10287)
  t613 = extract<15:8>(v10287)
  t614 = extract<7:0>(v10490)
  t615 = (0x2 * extract<7:0>(v10490))
  t616 = (0x3 * extract<7:0>(v10490))
  t617 = (0x4 * extract<7:0>(v10490))
  t618 = (0x5 * extract<7:0>(v10490))
  t619 = (0x6 * extract<7:0>(v10490))
  t620 = (0x7 * extract<7:0>(v10490))
  t621 = (0x8 * extract<7:0>(v10490))
  t622 = (0x9 * extract<7:0>(v10490))
  t623 = (0xa * extract<7:0>(v10490))
  t624 = (0xb * extract<7:0>(v10490))
  t625 = (0xc * extract<7:0>(v10490))
  t626 = (0xd * extract<7:0>(v10490))
  t627 = (0xe * extract<7:0>(v10490))
  t628 = (0xf * extract<7:0>(v10490))
  t629 = (0x10 * extract<7:0>(v10490))
  t630 = (0x11 * extract<7:0>(v10490))
  t631 = (0x12 * extract<7:0>(v10490))
  t632 = (0x13 * extract<7:0>(v10490))
  t633 = (0x14 * extract<7:0>(v10490))
  t634 = (0x15 * extract<7:0>(v10490))
  t635 = (0x16 * extract<7:0>(v10490))
  t636 = (0x17 * extract<7:0>(v10490))
  t637 = (0x18 * extract<7:0>(v10490))
  t638 = (0x19 * extract<7:0>(v10490))
  t639 = (0x1a * extract<7:0>(v10490))
  t640 = (0x1b * extract<7:0>(v10490))
  t641 = (0x1c * extract<7:0>(v10490))
  t642 = (0x1d * extract<7:0>(v10490))
  t643 = (0x1e * extract<7:0>(v10490))
  t644 = (0x1f * extract<7:0>(v10490))
  t645 = (0x20 * extract<7:0>(v10490))
  t646 = (0x21 * extract<7:0>(v10490))
  t647 = (0x22 * extract<7:0>(v10490))
  t648 = (0x23 * extract<7:0>(v10490))
  t649 = (0x24 * extract<7:0>(v10490))
  t650 = (0x25 * extract<7:0>(v10490))
  t651 = (0x26 * extract<7:0>(v10490))
  t652 = (0x27 * extract<7:0>(v10490))
  t653 = (0x28 * extract<7:0>(v10490))
  t654 = (0x29 * extract<7:0>(v10490))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b21a38: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1404e3f05: mov rbp, rsp
    rbp = v2770;

    // 0x1404e3f0f: mov r11, r12
    r11 = v2673;

    // 0x1404e3f16: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x1404e3f8a: mov rdx, rcx
    rdx = v2928;

    // 0x1404e3f91: mov rax, qword ptr [r11 + 0xa8]
    rax = v2315;

    // 0x1404e3faf: mov rdi, r13
    rdi = v2956;

    // 0x1404e3fc2: mov rdi, qword ptr [r11]
    rdi = v2710;

    // 0x1404e3fcc: imul r8, rdx
    r8 = v2976;

    // 0x1404e3fd6: mov rdx, qword ptr [r11 + 8]
    rdx = v2048;

    // 0x1404e3ff1: mov rdx, qword ptr [r11 + 0x30]
    rdx = v2050;

    // 0x1404e4004: mov rdx, qword ptr [r11 + 0x50]
    rdx = v2054;

    // 0x1404e400f: mov r8, qword ptr [r11 + 0x88]
    r8 = v2058;

    // 0x1404e401d: mov rsi, qword ptr [r11 + 0xc0]
    rsi = v2390;

    // 0x1404e402b: mov rdi, qword ptr [r11 + 0xe8]
    rdi = v2051;

    // 0x1404e4039: mov rdi, qword ptr [r11 + 0xf0]
    rdi = v2406;

    // 0x1404e4044: mov rsi, qword ptr [r11 + 0xf8]
    rsi = v2053;

    // 0x1404e4052: mov r10, qword ptr [r11 + 0x100]
    r10 = v2055;

    // 0x1404e4059: mov rdi, qword ptr [r11 + 0x120]
    rdi = v2057;

    // 0x1404e4064: mov rdi, qword ptr [r11 + 0x150]
    rdi = v2403;

    // 0x1404e406f: mov r15, qword ptr [r11 + 0x158]
    r15 = v2059;

    // 0x1404e407d: mov rdi, qword ptr [r11 + 0x170]
    rdi = v2049;

    // 0x1404e40a6: mov rcx, r13
    rcx = v2956;

    // 0x1404e40b9: or r9, r14
    r9 = v2868;

    // 0x1404e40bc: imul rbx, r9
    rbx = v3217;

    // 0x1404e40c0: mov rcx, r9
    rcx = v3225;

    // 0x1404e40e4: mov r11, r13
    r11 = v2956;

    // 0x1404e40f7: imul rbx, r9
    rbx = v3288;

    // 0x1404e411c: mov r11, r13
    r11 = v2956;

    // 0x1404e412f: imul rbx, r9
    rbx = v3350;

    // 0x1404e4154: mov r11, r13
    r11 = v2956;

    // 0x1404e4167: imul rbx, r9
    rbx = v3412;

    // 0x1404e417b: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3047;

    // 0x1404e4190: mov r10, r13
    r10 = v2956;

    // 0x1404e41a3: imul r11, rcx
    r11 = v3476;

    // 0x1404e41c8: mov r10, r13
    r10 = v2956;

    // 0x1404e41db: imul r11, rcx
    r11 = v3538;

    // 0x1404e4200: mov r10, r13
    r10 = v2956;

    // 0x1404e4213: imul r11, rcx
    r11 = v3600;

    // 0x1404e4227: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3140;

    // 0x1404e423c: mov r10, r13
    r10 = v2956;

    // 0x1404e424f: imul r11, rcx
    r11 = v3664;

    // 0x1404e4263: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3153;

    // 0x1404e4278: mov r9, r13
    r9 = v2956;

    // 0x1404e428b: imul r10, rcx
    r10 = v3728;

    // 0x1404e42b1: mov r9, r13
    r9 = v2956;

    // 0x1404e42c4: imul r10, rcx
    r10 = v3798;

    // 0x1404e42ee: mov r9, r13
    r9 = v2956;

    // 0x1404e432b: imul r10, rcx
    r10 = v3879;

    // 0x1404e4340: mov r9, r13
    r9 = v2956;

    // 0x1404e4360: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3086;

    // 0x1404e4367: mov r10, r15
    r10 = v3977;

    // 0x1404e4377: mov r9, r8
    r9 = v3960;

    // 0x1404e437a: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2928;

    // 0x1404e437e: imul r9, rsi
    r9 = v4008;

    // 0x1404e439e: mov rax, qword ptr [rbp - 0x18]
    rax = v2838;

    // 0x1404e43a6: sub r8, r14
    r8 = v4042;

    // 0x1404e43a9: add rbx, r14
    rbx = v4058;

    // 0x1404e43ac: mov r10, qword ptr [rbp - 0x38]
    r10 = v2898;

    // 0x1404e43b4: add rbx, r8
    rbx = v4080;

    // 0x1404e43b7: sub r11, rdi
    r11 = v3897;

    // 0x1404e43be: add r11, rdi
    r11 = v3194;

    // 0x1404e43d8: mov rdi, rcx
    rdi = v4133;

    // 0x1404e43eb: mov rdi, rsi
    rdi = v4010;

    // 0x1404e43ee: imul r8, rsi
    r8 = v4153;

    // 0x1404e4419: imul r8, rsi
    r8 = v4213;

    // 0x1404e4430: mov rsi, r13
    rsi = v2956;

    // 0x1404e4443: mov rcx, rax
    rcx = v4066;

    // 0x1404e4453: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2943;

    // 0x1404e445d: add r9, r8
    r9 = v4289;

    // 0x1404e448e: imul rax, rdi
    rax = v4344;

    // 0x1404e4495: mov rsi, r13
    rsi = v2956;

    // 0x1404e44ac: mov rdi, rcx
    rdi = v4270;

    // 0x1404e44bf: sub rsi, r8
    rsi = v4399;

    // 0x1404e44d2: add rax, r8
    rax = v4425;

    // 0x1404e44d9: add rax, r9
    rax = v4433;

    // 0x1404e44ed: mov rsi, r13
    rsi = v2956;

    // 0x1404e4504: mov rax, rdx
    rax = v4287;

    // 0x1404e450a: add r9, r8
    r9 = v4499;

    // 0x1404e4521: mov rdx, r13
    rdx = v2956;

    // 0x1404e4534: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3236;

    // 0x1404e4538: imul rsi, rcx
    rsi = v4547;

    // 0x1404e453f: mov r8, rax
    r8 = v4497;

    // 0x1404e4594: mov rdx, r13
    rdx = v2956;

    // 0x1404e45a7: imul rsi, rcx
    rsi = v4691;

    // 0x1404e45d5: imul rax, rcx
    rax = v4749;

    // 0x1404e45ea: mov rsi, r8
    rsi = v4569;

    // 0x1404e4621: mov r13, qword ptr [rbp - 0x10]
    r13 = v2928;

    // 0x1404e4625: imul rdx, r13
    rdx = v4831;

    // 0x1404e465d: sub rax, rcx
    rax = v4893;

    // 0x1404e4670: add rdx, rcx
    rdx = v4919;

    // 0x1404e4673: mov r9, rdx
    r9 = v4927;

    // 0x1404e467a: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3112;

    // 0x1404e467e: mov rcx, rdi
    rcx = v4941;

    // 0x1404e468f: mov rax, rcx
    rax = v4945;

    // 0x1404e4695: mov rsi, rax
    rsi = v4956;

    // 0x1404e4698: add r9, r8
    r9 = v4935;

    // 0x1404e46d8: add rax, rsi
    rax = v4961;

    // 0x1404e46e7: lea rcx, [rax + rsi]
    rcx = v5046;

    // 0x1404e46ee: add rsi, rsi
    rsi = v5050;

    // 0x1404e46f1: mov r10, rcx
    r10 = v5048;

    // 0x1404e46f4: sub rcx, rsi
    rcx = v5048;

    // 0x1404e46f7: mov rsi, rax
    rsi = v5030;

    // 0x1404e470d: mov r8, rax
    r8 = v5030;

    // 0x1404e4748: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4175;

    // 0x1404e474c: mov rax, qword ptr [rax + rdi]
    rax = v4114;

    // 0x1404e4761: mov rax, qword ptr [rax + r14]
    rax = v4114;

    // 0x1404e477f: mov rcx, r15
    rcx = v5012;

    // 0x1404e479e: imul r15, r13
    r15 = v5294;

    // 0x1404e47c2: mov rdi, rcx
    rdi = v5327;

    // 0x1404e47ca: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3112;

    // 0x1404e47ce: mov rsi, rcx
    rsi = v5339;

    // 0x1404e47e2: mov rax, r13
    rax = v5364;

    // 0x1404e47f0: mov r11, rdx
    r11 = v5377;

    // 0x1404e47fe: add r11, r12
    r11 = v5390;

    // 0x1404e4801: mov r8, r11
    r8 = v5394;

    // 0x1404e4804: add r11, rax
    r11 = v5370;

    // 0x1404e486e: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3112;

    // 0x1404e4881: mov rdx, rax
    rdx = v5436;

    // 0x1404e48a2: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4297;

    // 0x1404e48ec: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2805;

    // 0x1404e494f: mov rax, qword ptr [rbp - 0x60]
    rax = v5412;

    // 0x1404e4953: sub r9, rax
    r9 = v5921;

    // 0x1404e4956: add r15, rax
    r15 = v5929;

    // 0x1404e496e: add rax, r9
    rax = v5957;

    // 0x1404e4982: mov r9, qword ptr [rbp - 0xd0]
    r9 = v5209;

    // 0x1404e4989: mov rsi, r9
    rsi = v5998;

    // 0x1404e498c: xor rsi, rax
    rsi = v5996;

    // 0x1404e4993: mov rcx, rsi
    rcx = v6009;

    // 0x1404e499a: mov rdx, rsi
    rdx = v6009;

    // 0x1404e49b1: mov r8, r9
    r8 = v5998;

    // 0x1404e49b4: xor r8, rdi
    r8 = v6045;

    // 0x1404e49bb: mov rcx, r8
    rcx = v6056;

    // 0x1404e49c2: mov rsi, r8
    rsi = v6056;

    // 0x1404e49e4: mov r8, r9
    r8 = v5998;

    // 0x1404e49e7: mov r10, r9
    r10 = v5998;

    // 0x1404e49ea: xor r8, rdi
    r8 = v6107;

    // 0x1404e49f1: mov rcx, r8
    rcx = v6120;

    // 0x1404e49f8: mov r9, r8
    r9 = v6120;

    // 0x1404e4a30: mov r8, r10
    r8 = v6111;

    // 0x1404e4a33: xor r8, rsi
    r8 = v6186;

    // 0x1404e4a3a: mov rcx, r8
    rcx = v6197;

    // 0x1404e4a41: mov r9, r8
    r9 = v6197;

    // 0x1404e4a75: mov r8, r10
    r8 = v6111;

    // 0x1404e4a78: xor r8, rdi
    r8 = v6269;

    // 0x1404e4a7f: mov rcx, r8
    rcx = v6280;

    // 0x1404e4a86: mov r9, r8
    r9 = v6280;

    // 0x1404e4a8d: shr r9, cl
    r9 = v6295;

    // 0x1404e4ab1: mov r11, rcx
    r11 = v6341;

    // 0x1404e4ac2: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3166;

    // 0x1404e4ac9: mov rdi, r10
    rdi = v6363;

    // 0x1404e4acc: xor rdi, rsi
    rdi = t1;

    // 0x1404e4acf: imul rdi, rsi
    rdi = t2;

    // 0x1404e4ad3: mov rcx, rdi
    rcx = v6374;

    // 0x1404e4ad6: shr rcx, 0x3c
    rcx = t3;

    // 0x1404e4ada: mov rdx, rdi
    rdx = v6374;

    // 0x1404e4add: shr rdx, 0x20
    rdx = t4;

    // 0x1404e4ae1: shr rdx, cl
    rdx = t5;

    // 0x1404e4ae4: xor rdx, rdi
    rdx = t6;

    // 0x1404e4af1: mov r9, r10
    r9 = v6363;

    // 0x1404e4af4: xor r9, r8
    r9 = t7;

    // 0x1404e4af7: imul r9, r8
    r9 = t8;

    // 0x1404e4afb: mov rcx, r9
    rcx = v6421;

    // 0x1404e4afe: shr rcx, 0x3c
    rcx = t9;

    // 0x1404e4b02: mov rdi, r9
    rdi = v6421;

    // 0x1404e4b05: shr rdi, 0x20
    rdi = t10;

    // 0x1404e4b09: shr rdi, cl
    rdi = t11;

    // 0x1404e4b0c: imul rdx, rsi
    rdx = t12;

    // 0x1404e4b10: xor rdi, r9
    rdi = t13;

    // 0x1404e4b13: imul rdi, r8
    rdi = t14;

    // 0x1404e4b17: xor rdi, rdx
    rdi = t15;

    // 0x1404e4b24: mov r8, r10
    r8 = v6363;

    // 0x1404e4b27: xor r8, rsi
    r8 = t16;

    // 0x1404e4b2a: imul r8, rsi
    r8 = t17;

    // 0x1404e4b2e: mov rcx, r8
    rcx = v6483;

    // 0x1404e4b31: shr rcx, 0x3c
    rcx = t18;

    // 0x1404e4b35: mov r9, r8
    r9 = v6483;

    // 0x1404e4b38: shr r9, 0x20
    r9 = t19;

    // 0x1404e4b3c: shr r9, cl
    r9 = t20;

    // 0x1404e4b49: xor rcx, rdi
    rcx = t21;

    // 0x1404e4b4c: xor r9, r8
    r9 = t22;

    // 0x1404e4b4f: imul r9, rsi
    r9 = t23;

    // 0x1404e4b53: xor r9, rdx
    r9 = t24;

    // 0x1404e4b60: xor rdi, r9
    rdi = t25;

    // 0x1404e4b67: mov r11, qword ptr [rbp - 0x10]
    r11 = v2928;

    // 0x1404e4b6e: mov r15, r12
    r15 = v5768;

    // 0x1404e4b7e: sub rsi, rax
    rsi = v6565;

    // 0x1404e4b89: imul rsi, r8
    rsi = v6567;

    // 0x1404e4b8d: or rdi, rcx
    rdi = t26;

    // 0x1404e4b90: sete bl
    rbx = t27;

    // 0x1404e4b9d: mov r8, r10
    r8 = v6363;

    // 0x1404e4ba0: xor r8, rdi
    r8 = t28;

    // 0x1404e4ba3: imul r8, rdi
    r8 = t29;

    // 0x1404e4ba7: mov rcx, r8
    rcx = v6612;

    // 0x1404e4baa: shr rcx, 0x3c
    rcx = t30;

    // 0x1404e4bae: mov r9, r8
    r9 = v6612;

    // 0x1404e4bb1: shr r9, 0x20
    r9 = t31;

    // 0x1404e4bb5: shr r9, cl
    r9 = t32;

    // 0x1404e4bb8: and bl, r11b
    rbx = t33;

    // 0x1404e4bbb: xor r9, r8
    r9 = t34;

    // 0x1404e4bbe: imul r9, rdi
    r9 = t35;

    // 0x1404e4bc2: xor r9, rdx
    r9 = t36;

    // 0x1404e4bd4: sete dil
    rdi = t37;

    // 0x1404e4bd8: mov r11, rdi
    r11 = v6683;

    // 0x1404e4be5: mov r8, r10
    r8 = v6363;

    // 0x1404e4be8: xor r8, rdi
    r8 = t38;

    // 0x1404e4beb: imul r8, rdi
    r8 = t39;

    // 0x1404e4bef: mov rcx, r8
    rcx = v6698;

    // 0x1404e4bf2: shr rcx, 0x3c
    rcx = t40;

    // 0x1404e4bf6: mov r9, r8
    r9 = v6698;

    // 0x1404e4bf9: shr r9, 0x20
    r9 = t41;

    // 0x1404e4bfd: shr r9, cl
    r9 = t42;

    // 0x1404e4c00: movzx ecx, bl
    rcx = t43;

    // 0x1404e4c03: and r11d, ecx
    r11 = t44;

    // 0x1404e4c0a: xor r9, r8
    r9 = t45;

    // 0x1404e4c0d: imul r9, rdi
    r9 = t46;

    // 0x1404e4c11: xor r9, rdx
    r9 = t47;

    // 0x1404e4c1b: add rsi, rax
    rsi = v6588;

    // 0x1404e4c1e: mov rax, r9
    rax = v6761;

    // 0x1404e4c21: sub rax, rsi
    rax = t48;

    // 0x1404e4c2e: add rcx, rax
    rcx = t49;

    // 0x1404e4c31: imul rcx, r11
    rcx = t50;

    // 0x1404e4c35: add rcx, rsi
    rcx = t51;

    // 0x1404e4c38: mov rbx, rcx
    rbx = v6811;

    // 0x1404e4c45: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3017;

    // 0x1404e4c4c: mov rsi, r10
    rsi = v6823;

    // 0x1404e4c4f: xor rsi, rdx
    rsi = t52;

    // 0x1404e4c52: imul rsi, rdx
    rsi = t53;

    // 0x1404e4c56: mov rcx, rsi
    rcx = v6834;

    // 0x1404e4c59: shr rcx, 0x3c
    rcx = t54;

    // 0x1404e4c5d: mov rax, rsi
    rax = v6834;

    // 0x1404e4c60: shr rax, 0x20
    rax = t55;

    // 0x1404e4c64: shr rax, cl
    rax = t56;

    // 0x1404e4c71: mov r9, r10
    r9 = v6823;

    // 0x1404e4c74: mov r11, r10
    r11 = v6823;

    // 0x1404e4c77: xor r9, rdi
    r9 = t57;

    // 0x1404e4c7a: imul r9, rdi
    r9 = t58;

    // 0x1404e4c7e: mov rcx, r9
    rcx = v6876;

    // 0x1404e4c81: shr rcx, 0x3c
    rcx = t59;

    // 0x1404e4c85: mov r10, r9
    r10 = v6876;

    // 0x1404e4c88: shr r10, 0x20
    r10 = t60;

    // 0x1404e4c8c: shr r10, cl
    r10 = t61;

    // 0x1404e4c8f: xor rax, rsi
    rax = t62;

    // 0x1404e4c92: imul rax, rdx
    rax = t63;

    // 0x1404e4c96: xor r10, r9
    r10 = t64;

    // 0x1404e4c99: imul r10, rdi
    r10 = t65;

    // 0x1404e4c9d: xor r10, rax
    r10 = t66;

    // 0x1404e4caa: xor rcx, r10
    rcx = t67;

    // 0x1404e4cad: mov r8, rcx
    r8 = v6936;

    // 0x1404e4cc1: mov rsi, r11
    rsi = v6867;

    // 0x1404e4cc4: xor rsi, rdx
    rsi = t68;

    // 0x1404e4cc7: imul rsi, rdx
    rsi = t69;

    // 0x1404e4ccb: mov rcx, rsi
    rcx = v6967;

    // 0x1404e4cce: shr rcx, 0x3c
    rcx = t70;

    // 0x1404e4cd2: mov rdi, rsi
    rdi = v6967;

    // 0x1404e4cd5: shr rdi, 0x20
    rdi = t71;

    // 0x1404e4cd9: shr rdi, cl
    rdi = t72;

    // 0x1404e4cdc: xor rdi, rsi
    rdi = t73;

    // 0x1404e4cdf: imul rdi, rdx
    rdi = t74;

    // 0x1404e4ce3: xor rdi, rax
    rdi = t75;

    // 0x1404e4cf0: xor rcx, rdi
    rcx = t76;

    // 0x1404e4cf3: mov r9, rcx
    r9 = v7016;

    // 0x1404e4d07: mov rsi, r11
    rsi = v6867;

    // 0x1404e4d0a: mov r10, r11
    r10 = v6867;

    // 0x1404e4d0d: xor rsi, rdx
    rsi = t77;

    // 0x1404e4d10: imul rsi, rdx
    rsi = t78;

    // 0x1404e4d14: mov rcx, rsi
    rcx = v7049;

    // 0x1404e4d17: shr rcx, 0x3c
    rcx = t79;

    // 0x1404e4d1b: mov rdi, rsi
    rdi = v7049;

    // 0x1404e4d1e: shr rdi, 0x20
    rdi = t80;

    // 0x1404e4d22: shr rdi, cl
    rdi = t81;

    // 0x1404e4d25: xor rdi, rsi
    rdi = t82;

    // 0x1404e4d28: imul rdi, rdx
    rdi = t83;

    // 0x1404e4d2c: xor rdi, rax
    rdi = t84;

    // 0x1404e4d39: xor rcx, rdi
    rcx = t85;

    // 0x1404e4d3c: mov rdi, rcx
    rdi = v7098;

    // 0x1404e4d52: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2838;

    // 0x1404e4d63: mov rdx, rbx
    rdx = v6819;

    // 0x1404e4d66: sub r11, rbx
    r11 = t86;

    // 0x1404e4d74: mov r14, r11
    r14 = v7167;

    // 0x1404e4d77: mov rcx, r9
    rcx = v7023;

    // 0x1404e4d7a: or rcx, r8
    rcx = t87;

    // 0x1404e4d7d: or rcx, rdi
    rcx = t88;

    // 0x1404e4d85: sete cl
    rcx = t89;

    // 0x1404e4d8a: mov r11, rcx
    r11 = v7193;

    // 0x1404e4d9b: mov r9, r10
    r9 = v7040;

    // 0x1404e4d9e: xor r9, rdi
    r9 = t90;

    // 0x1404e4da1: imul r9, rdi
    r9 = t91;

    // 0x1404e4da5: mov rcx, r9
    rcx = v7224;

    // 0x1404e4da8: shr rcx, 0x3c
    rcx = t92;

    // 0x1404e4dac: mov rsi, r9
    rsi = v7224;

    // 0x1404e4daf: shr rsi, 0x20
    rsi = t93;

    // 0x1404e4db3: shr rsi, cl
    rsi = t94;

    // 0x1404e4db6: xor rsi, r9
    rsi = t95;

    // 0x1404e4db9: imul rsi, rdi
    rsi = t96;

    // 0x1404e4dbd: xor rsi, rax
    rsi = t97;

    // 0x1404e4dc0: sub rsi, rbx
    rsi = t98;

    // 0x1404e4dca: sub rsi, r14
    rsi = v7271;

    // 0x1404e4dcd: mov rax, r14
    rax = v7171;

    // 0x1404e4de1: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3073;

    // 0x1404e4de8: mov r10, r14
    r10 = v7313;

    // 0x1404e4deb: xor r10, r9
    r10 = t99;

    // 0x1404e4dee: imul r10, r9
    r10 = t100;

    // 0x1404e4df2: mov rcx, r10
    rcx = v7324;

    // 0x1404e4df5: shr rcx, 0x3c
    rcx = t101;

    // 0x1404e4df9: mov rdi, r10
    rdi = v7324;

    // 0x1404e4dfc: shr rdi, 0x20
    rdi = t102;

    // 0x1404e4e00: shr rdi, cl
    rdi = t103;

    // 0x1404e4e0d: add r8, rsi
    r8 = t104;

    // 0x1404e4e10: xor rdi, r10
    rdi = t105;

    // 0x1404e4e13: imul rdi, r9
    rdi = t106;

    // 0x1404e4e21: mov r9, r14
    r9 = v7313;

    // 0x1404e4e24: xor r9, rsi
    r9 = t107;

    // 0x1404e4e27: imul r9, rsi
    r9 = t108;

    // 0x1404e4e2b: mov rcx, r9
    rcx = v7385;

    // 0x1404e4e2e: shr rcx, 0x3c
    rcx = t109;

    // 0x1404e4e32: mov r13, r9
    r13 = v7385;

    // 0x1404e4e35: shr r13, 0x20
    r13 = t110;

    // 0x1404e4e39: shr r13, cl
    r13 = t111;

    // 0x1404e4e3c: xor r13, r9
    r13 = t112;

    // 0x1404e4e3f: imul r13, rsi
    r13 = t113;

    // 0x1404e4e43: xor rdi, r13
    rdi = t114;

    // 0x1404e4e50: mov r9, r14
    r9 = v7313;

    // 0x1404e4e53: xor r9, rsi
    r9 = t115;

    // 0x1404e4e56: imul r9, rsi
    r9 = t116;

    // 0x1404e4e5a: mov rcx, r9
    rcx = v7443;

    // 0x1404e4e5d: shr rcx, 0x3c
    rcx = t117;

    // 0x1404e4e61: mov r10, r9
    r10 = v7443;

    // 0x1404e4e64: shr r10, 0x20
    r10 = t118;

    // 0x1404e4e68: shr r10, cl
    r10 = t119;

    // 0x1404e4e75: xor rcx, rdi
    rcx = t120;

    // 0x1404e4e78: xor r10, r9
    r10 = t121;

    // 0x1404e4e7b: imul r10, rsi
    r10 = t122;

    // 0x1404e4e7f: xor r10, r13
    r10 = t123;

    // 0x1404e4e8c: xor r9, r10
    r9 = t124;

    // 0x1404e4e8f: or r9, rcx
    r9 = t125;

    // 0x1404e4e9c: mov rdi, r14
    rdi = v7313;

    // 0x1404e4e9f: xor rdi, rsi
    rdi = t126;

    // 0x1404e4ea2: imul rdi, rsi
    rdi = t127;

    // 0x1404e4ea6: mov rcx, rdi
    rcx = v7526;

    // 0x1404e4ea9: shr rcx, 0x3c
    rcx = t128;

    // 0x1404e4ead: mov r10, rdi
    r10 = v7526;

    // 0x1404e4eb0: shr r10, 0x20
    r10 = t129;

    // 0x1404e4eb4: shr r10, cl
    r10 = t130;

    // 0x1404e4eb7: xor r10, rdi
    r10 = t131;

    // 0x1404e4eba: imul r10, rsi
    r10 = t132;

    // 0x1404e4ebe: xor r10, r13
    r10 = t133;

    // 0x1404e4ecb: xor rcx, r10
    rcx = t134;

    // 0x1404e4ed2: mov r12, qword ptr [rbp - 0x38]
    r12 = v2898;

    // 0x1404e4ee0: add rsi, rdx
    rsi = v7144;

    // 0x1404e4eed: sub rdi, rsi
    rdi = t135;

    // 0x1404e4efd: or rcx, r9
    rcx = t136;

    // 0x1404e4f0a: mov r9, qword ptr [rbp - 0x58]
    r9 = v4445;

    // 0x1404e4f20: mov r9, qword ptr [rbp - 0x90]
    r9 = v4507;

    // 0x1404e4f3e: sete dl
    rdx = t137;

    // 0x1404e4f4b: xor r14, r10
    r14 = t138;

    // 0x1404e4f4e: imul r14, r10
    r14 = t139;

    // 0x1404e4f52: mov rcx, r14
    rcx = v7688;

    // 0x1404e4f55: shr rcx, 0x3c
    rcx = t140;

    // 0x1404e4f59: mov rax, r14
    rax = v7688;

    // 0x1404e4f5c: shr rax, 0x20
    rax = t141;

    // 0x1404e4f60: shr rax, cl
    rax = t142;

    // 0x1404e4f6d: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4571;

    // 0x1404e4f78: xor rax, r14
    rax = t143;

    // 0x1404e4f7b: imul rax, r10
    rax = t144;

    // 0x1404e4f7f: xor rax, r13
    rax = t145;

    // 0x1404e4f89: mov rcx, rax
    rcx = v7758;

    // 0x1404e4f8c: sub rcx, qword ptr [rbp - 0xf0]
    rcx = t146;

    // 0x1404e4f93: sub rcx, qword ptr [rbp - 0xf8]
    rcx = v7778;

    // 0x1404e4f9a: sub rcx, r8
    rcx = v7786;

    // 0x1404e4f9d: sub rcx, rdi
    rcx = v7794;

    // 0x1404e4faa: add rax, rcx
    rax = t147;

    // 0x1404e4fad: add rsi, qword ptr [rbp - 0xe8]
    rsi = t148;

    // 0x1404e4fb4: add rsi, rdi
    rsi = v7820;

    // 0x1404e4fc1: add rcx, rsi
    rcx = t149;

    // 0x1404e4fc4: mov rdi, rcx
    rdi = v7838;

    // 0x1404e4fd0: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5186;

    // 0x1404e4fdf: add rdi, rax
    rdi = v7846;

    // 0x1404e4fe6: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3140;

    // 0x1404e4fea: sub rcx, rsi
    rcx = v7908;

    // 0x1404e4fed: mov r11, qword ptr [rbp - 0x28]
    r11 = v6575;

    // 0x1404e4ff1: imul rcx, r11
    rcx = v7910;

    // 0x1404e4ff5: add rcx, rsi
    rcx = v7920;

    // 0x1404e5002: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3017;

    // 0x1404e5009: imul rsi, r10
    rsi = t150;

    // 0x1404e500d: sub rsi, rcx
    rsi = t151;

    // 0x1404e5010: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6732;

    // 0x1404e5014: imul rsi, rbx
    rsi = t152;

    // 0x1404e502a: sub rdi, rcx
    rdi = t153;

    // 0x1404e502d: sub rax, rcx
    rax = t154;

    // 0x1404e5030: mov r15, qword ptr [rbp - 0x58]
    r15 = v7652;

    // 0x1404e5034: mov r8, r15
    r8 = v7978;

    // 0x1404e5037: sub r8, rcx
    r8 = t155;

    // 0x1404e5044: imul r14, r10
    r14 = t156;

    // 0x1404e5048: sub r14, rcx
    r14 = t157;

    // 0x1404e504b: lea r10, [rcx + rsi]
    r10 = t158;

    // 0x1404e504f: sub rdi, rsi
    rdi = t159;

    // 0x1404e5052: sub rax, rsi
    rax = t160;

    // 0x1404e5055: sub r8, rsi
    r8 = t161;

    // 0x1404e5058: sub r14, rsi
    r14 = t162;

    // 0x1404e5060: add r10, rdi
    r10 = v8004;

    // 0x1404e5063: sub rax, rdi
    rax = v8014;

    // 0x1404e5066: sub r8, rdi
    r8 = v8022;

    // 0x1404e5069: sub r14, rdi
    r14 = v8030;

    // 0x1404e5071: add r10, rax
    r10 = v8042;

    // 0x1404e5074: sub r8, rax
    r8 = v8058;

    // 0x1404e5077: sub r14, rax
    r14 = v8066;

    // 0x1404e507f: add r10, r8
    r10 = v8078;

    // 0x1404e5082: sub r14, r8
    r14 = v8094;

    // 0x1404e5089: add r14, r10
    r14 = v8106;

    // 0x1404e5093: sub r9, r15
    r9 = v7669;

    // 0x1404e509a: add r9, r15
    r9 = v7978;

    // 0x1404e50a7: mov r13, qword ptr [rbp - 0xd8]
    r13 = v3034;

    // 0x1404e50ae: imul rax, r13
    rax = t163;

    // 0x1404e50b2: sub rax, r9
    rax = v8169;

    // 0x1404e50b5: imul rax, rbx
    rax = t164;

    // 0x1404e50b9: add rax, r9
    rax = v8181;

    // 0x1404e50c1: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3099;

    // 0x1404e50c8: mov r15d, r10d
    r15 = t165;

    // 0x1404e50cb: and r15d, edi
    r15 = t166;

    // 0x1404e50ce: mov esi, r10d
    rsi = t167;

    // 0x1404e50d1: and esi, 0x2844475
    rsi = t168;

    // 0x1404e50d7: add esi, esi
    rsi = t169;

    // 0x1404e50d9: lea r12d, [r10 + 0x12844475]
    r12 = t170;

    // 0x1404e50e0: and r12d, edi
    r12 = t171;

    // 0x1404e50e3: neg esi
    rsi = t172;

    // 0x1404e50e5: add esi, r10d
    rsi = t173;

    // 0x1404e50e8: add esi, 0x12844475
    rsi = t174;

    // 0x1404e50ee: and esi, edi
    rsi = t175;

    // 0x1404e50f0: mov r8, r10
    r8 = v8195;

    // 0x1404e50f3: shr r8, 0x1d
    r8 = t176;

    // 0x1404e50f7: mov r9d, r8d
    r9 = t177;

    // 0x1404e50fa: and r9d, edi
    r9 = t178;

    // 0x1404e50fd: mov r11, r10
    r11 = v8195;

    // 0x1404e5100: mov rcx, r10
    rcx = v8195;

    // 0x1404e5103: shr r11, 0x1c
    r11 = t179;

    // 0x1404e5107: and r11d, 0x49002f9
    r11 = t180;

    // 0x1404e5114: seta r10b
    r10 = t181;

    // 0x1404e511b: adc r8d, 0x248017c
    r8 = t182;

    // 0x1404e5122: mov r15d, r8d
    r15 = t182;

    // 0x1404e5125: sub r15d, r11d
    r15 = t183;

    // 0x1404e5128: sub r15d, r10d
    r15 = t184;

    // 0x1404e512b: mov r12d, r15d
    r12 = t184;

    // 0x1404e512e: shl r15, 0x1d
    r15 = t185;

    // 0x1404e5132: or rsi, r15
    rsi = t186;

    // 0x1404e5135: and r12d, edi
    r12 = t187;

    // 0x1404e5138: and r8d, edi
    r8 = t188;

    // 0x1404e513b: mov r15, rcx
    r15 = v8296;

    // 0x1404e513e: shr r15, 0x3a
    r15 = t189;

    // 0x1404e5142: mov rdi, rcx
    rdi = v8296;

    // 0x1404e5145: mov rbx, rcx
    rbx = v8296;

    // 0x1404e5148: shr rdi, 0x39
    rdi = t190;

    // 0x1404e514c: and dil, 0x14
    rdi = t191;

    // 0x1404e5150: add r11d, r10d
    r11 = t192;

    // 0x1404e5153: sete r11b
    r11 = t193;

    // 0x1404e5157: and r10b, r11b
    r10 = t194;

    // 0x1404e515d: seta r11b
    r11 = t195;

    // 0x1404e5161: or r11b, r10b
    r11 = t196;

    // 0x1404e5164: or r11b, dil
    r11 = t197;

    // 0x1404e516a: adc r15b, 0
    r15 = t198;

    // 0x1404e5178: mov r8, qword ptr [rbp - 0x98]
    r8 = v4711;

    // 0x1404e518e: and rdi, rsi
    rdi = t199;

    // 0x1404e5191: sub r15b, r11b
    r15 = t200;

    // 0x1404e5194: add r15b, 0xa
    r15 = t201;

    // 0x1404e5198: movzx esi, r15b
    rsi = t202;

    // 0x1404e519c: shl rsi, 0x3a
    rsi = t203;

    // 0x1404e51a0: or rdi, rsi
    rdi = t204;

    // 0x1404e51ad: imul rsi, rdi
    rsi = t205;

    // 0x1404e51b1: sub rsi, rax
    rsi = t206;

    // 0x1404e51b4: mov r10, qword ptr [rbp - 0x10]
    r10 = v7154;

    // 0x1404e51bc: sub rdi, rax
    rdi = t207;

    // 0x1404e51bf: sub r13, rax
    r13 = t208;

    // 0x1404e51c2: add rax, rsi
    rax = v8185;

    // 0x1404e51c5: sub rdi, rsi
    rdi = v8570;

    // 0x1404e51c8: sub r13, rsi
    r13 = v8578;

    // 0x1404e51cb: mov r15, qword ptr [rbp - 0x20]
    r15 = v7193;

    // 0x1404e51d3: add rax, rdi
    rax = v8586;

    // 0x1404e51d6: sub r13, rdi
    r13 = v8602;

    // 0x1404e51d9: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7740;

    // 0x1404e51dd: or rcx, qword ptr [rbp - 0x18]
    rcx = v7617;

    // 0x1404e51e5: mov r11, rcx
    r11 = v8634;

    // 0x1404e51e8: add r13, rax
    r13 = v8616;

    // 0x1404e51f5: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2943;

    // 0x1404e5200: mov r8, qword ptr [rbp - 0x148]
    r8 = v3060;

    // 0x1404e5207: sub rax, r8
    rax = t209;

    // 0x1404e5214: add rsi, rax
    rsi = t210;

    // 0x1404e5228: mov rdi, rcx
    rdi = v8657;

    // 0x1404e522b: mov r9, rcx
    r9 = v8657;

    // 0x1404e522e: sub rdi, r8
    rdi = t211;

    // 0x1404e5231: add rdi, rax
    rdi = t212;

    // 0x1404e5238: sub rdi, rsi
    rdi = v8704;

    // 0x1404e5245: add rcx, rdi
    rcx = t213;

    // 0x1404e524c: add rcx, rsi
    rcx = v8712;

    // 0x1404e524f: add r8, rcx
    r8 = v8663;

    // 0x1404e5259: add rcx, r8
    rcx = v8746;

    // 0x1404e525c: mov rdx, qword ptr [rbp - 0x100]
    rdx = v7098;

    // 0x1404e5263: or rdx, qword ptr [rbp - 0x108]
    rdx = t214;

    // 0x1404e526a: mov r10, rbx
    r10 = v8410;

    // 0x1404e526d: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3073;

    // 0x1404e5274: sub r14, rbx
    r14 = t215;

    // 0x1404e5282: mov rax, qword ptr [rbp - 0x150]
    rax = v2868;

    // 0x1404e528c: or rdx, qword ptr [rbp - 0x110]
    rdx = t216;

    // 0x1404e5293: setne dil
    rdi = t217;

    // 0x1404e5297: or dil, al
    rdi = t218;

    // 0x1404e529a: and dil, r8b
    rdi = t219;

    // 0x1404e52c6: or rsi, rax
    rsi = v8806;

    // 0x1404e52c9: or rsi, r15
    rsi = v8860;

    // 0x1404e52d3: or rsi, r11
    rsi = v8867;

    // 0x1404e52d6: imul rsi, r9
    rsi = v8852;

    // 0x1404e52ea: movzx eax, dil
    rax = t220;

    // 0x1404e52ee: or rax, r11
    rax = v8916;

    // 0x1404e52f5: imul r14, rax
    r14 = t221;

    // 0x1404e52f9: add r14, r10
    r14 = t222;

    // 0x1404e5301: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5186;

    // 0x1404e530b: mov r9, rdx
    r9 = v8950;

    // 0x1404e5328: mov rax, qword ptr [rbp - 0x48]
    rax = v4784;

    // 0x1404e532c: mov r8, qword ptr [rbp - 0x138]
    r8 = v4757;

    // 0x1404e5346: mov rax, qword ptr [rbp - 0x130]
    rax = v4963;

    // 0x1404e534d: mov r11, qword ptr [rbp - 0x120]
    r11 = v5977;

    // 0x1404e5373: or r8, r15
    r8 = v9067;

    // 0x1404e53ac: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2673;

    // 0x1404e53b0: mov rax, qword ptr [rbp - 0x38]
    rax = v7889;

    // 0x1404e53b7: mov rax, qword ptr [rbp - 0x88]
    rax = v8126;

    // 0x1404e53d8: seta al
    rax = t223;

    // 0x1404e5400: or rax, r9
    rax = v9314;

    // 0x1404e540d: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2805;

    // 0x1404e5417: sub rcx, rax
    rcx = v9332;

    // 0x1404e5427: mov r14, qword ptr [rbp - 0x28]
    r14 = v6575;

    // 0x1404e542f: add rdi, rax
    rdi = v9321;

    // 0x1404e5443: mov rax, rdx
    rax = v9330;

    // 0x1404e545f: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3099;

    // 0x1404e5466: imul rax, rsi
    rax = t224;

    // 0x1404e546a: sub rax, rdi
    rax = v9408;

    // 0x1404e546d: mov r9, qword ptr [rbp - 0x30]
    r9 = v6732;

    // 0x1404e5471: imul rax, r9
    rax = t225;

    // 0x1404e547b: mov r8, qword ptr [rbp - 0x48]
    r8 = v4784;

    // 0x1404e5490: sub rcx, rdi
    rcx = v9452;

    // 0x1404e5493: sub r8, rdi
    r8 = v9443;

    // 0x1404e54a0: imul rdx, rsi
    rdx = t226;

    // 0x1404e54a4: sub rsi, rdi
    rsi = v9406;

    // 0x1404e54a7: sub rdx, rdi
    rdx = v9474;

    // 0x1404e54aa: add rdi, rax
    rdi = v9422;

    // 0x1404e54ad: sub rcx, rax
    rcx = t227;

    // 0x1404e54b0: sub r8, rax
    r8 = t228;

    // 0x1404e54b3: sub rsi, rax
    rsi = t229;

    // 0x1404e54b6: sub rdx, rax
    rdx = t230;

    // 0x1404e54b9: mov r12, qword ptr [rbp - 0x10]
    r12 = v7154;

    // 0x1404e54c1: add rdi, rcx
    rdi = v9494;

    // 0x1404e54c4: sub r8, rcx
    r8 = v9510;

    // 0x1404e54c7: sub rsi, rcx
    rsi = v9518;

    // 0x1404e54ca: sub rdx, rcx
    rdx = v9526;

    // 0x1404e54cd: mov r10, qword ptr [rbp - 0x20]
    r10 = v7193;

    // 0x1404e54d5: add rdi, r8
    rdi = v9540;

    // 0x1404e54d8: sub rsi, r8
    rsi = v9556;

    // 0x1404e54db: sub rdx, r8
    rdx = v9564;

    // 0x1404e54e3: add rdi, rsi
    rdi = v9578;

    // 0x1404e54e6: sub rdx, rsi
    rdx = v9594;

    // 0x1404e54e9: mov r11, qword ptr [rbp - 0x50]
    r11 = v7740;

    // 0x1404e54f1: add rdx, rdi
    rdx = v9606;

    // 0x1404e54f4: mov rax, qword ptr [rbp - 0x78]
    rax = v2673;

    // 0x1404e5509: mov rax, qword ptr [rbp - 0x80]
    rax = v3112;

    // 0x1404e552c: mov rax, qword ptr [rbp - 0x40]
    rax = v5245;

    // 0x1404e5533: imul rax, r14
    rax = v9675;

    // 0x1404e553e: add rdi, rdx
    rdi = v9698;

    // 0x1404e5541: imul rdi, r9
    rdi = t231;

    // 0x1404e5545: mov rsi, r14
    rsi = v9357;

    // 0x1404e5548: or rsi, r12
    rsi = v9718;

    // 0x1404e554b: mov rax, r12
    rax = v9534;

    // 0x1404e554e: or rsi, r10
    rsi = v9720;

    // 0x1404e5551: mov r8, r10
    r8 = v9572;

    // 0x1404e556d: add r12, rcx
    r12 = v9744;

    // 0x1404e5570: imul r12, r14
    r12 = v9746;

    // 0x1404e5584: imul r14, r9
    r14 = t232;

    // 0x1404e5588: sub rcx, r14
    rcx = t233;

    // 0x1404e5595: add r10, rcx
    r10 = t234;

    // 0x1404e559c: sub rcx, r10
    rcx = v9780;

    // 0x1404e55a9: add r9, rcx
    r9 = t235;

    // 0x1404e55b0: or r8, rax
    r8 = v9727;

    // 0x1404e55b3: sub rdx, rdi
    rdx = t236;

    // 0x1404e55b6: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v3034;

    // 0x1404e55bd: add rbx, rdx
    rbx = t237;

    // 0x1404e55c4: sub rdx, rbx
    rdx = v9831;

    // 0x1404e55c7: mov rax, qword ptr [rbp - 0x140]
    rax = v5903;

    // 0x1404e55ce: add rax, rdx
    rax = t238;

    // 0x1404e55d1: add r15, rdx
    r15 = v9853;

    // 0x1404e55d4: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9683;

    // 0x1404e55dc: add rdx, rdi
    rdx = t239;

    // 0x1404e55df: add rdx, rbx
    rdx = v9889;

    // 0x1404e55e2: mov rbx, qword ptr [rbp - 0x18]
    rbx = v7617;

    // 0x1404e55ea: sub r15, rax
    r15 = v9871;

    // 0x1404e55ed: add rdx, rax
    rdx = v9897;

    // 0x1404e55f0: mov rdi, rdx
    rdi = v9919;

    // 0x1404e55fd: add rdx, rdi
    rdx = t240;

    // 0x1404e5604: add rdx, r15
    rdx = v9931;

    // 0x1404e5607: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2673;

    // 0x1404e5612: or rsi, qword ptr [rbp - 0x98]
    rsi = v9729;

    // 0x1404e5619: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3125;

    // 0x1404e5620: mov r15, qword ptr [rbp - 0x58]
    r15 = v7652;

    // 0x1404e5624: sub rdx, r15
    rdx = v9971;

    // 0x1404e5627: mov rax, qword ptr [rbp - 0x30]
    rax = v6732;

    // 0x1404e562b: or rsi, rax
    rsi = t241;

    // 0x1404e562e: imul rsi, rdx
    rsi = t242;

    // 0x1404e5632: add rsi, r15
    rsi = v9992;

    // 0x1404e563c: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3017;

    // 0x1404e5643: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3166;

    // 0x1404e564a: sub rsi, rdx
    rsi = t243;

    // 0x1404e564d: imul rsi, qword ptr [rbp - 0x70]
    rsi = t244;

    // 0x1404e5652: add rsi, rdx
    rsi = t245;

    // 0x1404e565c: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5209;

    // 0x1404e5663: sub r15, rdx
    r15 = v9973;

    // 0x1404e566b: add r15, rdx
    r15 = v10050;

    // 0x1404e5678: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3179;

    // 0x1404e567f: imul rdx, rdi
    rdx = t246;

    // 0x1404e5683: sub rdx, r15
    rdx = v10076;

    // 0x1404e5686: imul rdx, rax
    rdx = t247;

    // 0x1404e568a: sub rdi, r15
    rdi = v10074;

    // 0x1404e568d: sub r13, r15
    r13 = v9395;

    // 0x1404e5690: lea rsi, [r15 + rdx]
    rsi = v10088;

    // 0x1404e5694: sub rdi, rdx
    rdi = t248;

    // 0x1404e5697: sub r13, rdx
    r13 = t249;

    // 0x1404e569e: sub r13, r8
    r13 = v10118;

    // 0x1404e56ab: add rdx, r13
    rdx = t250;

    // 0x1404e56ae: add rsi, r8
    rsi = v10108;

    // 0x1404e56b1: sub rdi, r8
    rdi = v10110;

    // 0x1404e56b8: add rsi, rdx
    rsi = v10148;

    // 0x1404e56bb: sub rdi, rdx
    rdi = v10156;

    // 0x1404e56be: mov r8, r11
    r8 = v9622;

    // 0x1404e56c5: add rdi, rsi
    rdi = v10168;

    // 0x1404e56c8: mov r11, qword ptr [rbp - 0x78]
    r11 = v2673;

    // 0x1404e56dd: mov rsi, qword ptr [rbp - 0x128]
    rsi = v6761;

    // 0x1404e56e4: sub rax, rsi
    rax = t251;

    // 0x1404e56ec: mov rdx, qword ptr [rbp - 0x90]
    rdx = v7758;

    // 0x1404e56f3: sub rdx, rsi
    rdx = t252;

    // 0x1404e56f6: sub rdx, rax
    rdx = v10229;

    // 0x1404e56f9: mov rdi, rdx
    rdi = v10237;

    // 0x1404e5706: add rdx, rdi
    rdx = t253;

    // 0x1404e5709: add rsi, qword ptr [rbp - 0xe8]
    rsi = t254;

    // 0x1404e5710: add rsi, rax
    rsi = v10257;

    // 0x1404e571d: add rax, rsi
    rax = t255;

    // 0x1404e5724: add rax, rdx
    rax = v10275;

    // 0x1404e573d: sub rcx, r9
    rcx = v9802;

    // 0x1404e574a: add rdx, rcx
    rdx = t256;

    // 0x1404e5751: sub rcx, rdx
    rcx = v10312;

    // 0x1404e575e: add rsi, rcx
    rsi = t257;

    // 0x1404e5765: add rax, qword ptr [rbp - 0xb0]
    rax = v3086;

    // 0x1404e576f: add rax, r14
    rax = t258;

    // 0x1404e5772: add rax, r10
    rax = v10372;

    // 0x1404e5775: add rax, r9
    rax = v10380;

    // 0x1404e5778: add rax, rdx
    rax = v10388;

    // 0x1404e577b: add rax, rsi
    rax = v10396;

    // 0x1404e5788: add rcx, rax
    rcx = t259;

    // 0x1404e578b: add rcx, qword ptr [rbp - 0x38]
    rcx = t260;

    // 0x1404e578f: mov r12, r11
    r12 = v10198;

    // 0x1404e5799: pop rbp
    rbp = v2057;

    // 0x1404271b5: mov rsp, r12
    rsp = v10430;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9205;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8647;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8766;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8940;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9628;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9943;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9996;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rdi = v10031;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10190;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404271c5: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t261;
    *(uint8_t*)0x7fff001fee4e = t262;
    *(uint8_t*)0x7fff001fee4d = t263;
    *(uint8_t*)0x7fff001fee4c = t264;
    *(uint8_t*)0x7fff001fee4b = t265;
    *(uint8_t*)0x7fff001fee4a = t266;
    *(uint8_t*)0x7fff001fee49 = t267;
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
    *(uint8_t*)0x7fff001fee77 = t268;
    *(uint8_t*)0x7fff001fee76 = t269;
    *(uint8_t*)0x7fff001fee75 = t270;
    *(uint8_t*)0x7fff001fee74 = t271;
    *(uint8_t*)0x7fff001fee73 = t272;
    *(uint8_t*)0x7fff001fee72 = t273;
    *(uint8_t*)0x7fff001fee71 = t274;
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
    *(uint8_t*)0x7fff001fee97 = t275;
    *(uint8_t*)0x7fff001fee96 = t276;
    *(uint8_t*)0x7fff001fee95 = t277;
    *(uint8_t*)0x7fff001fee94 = t278;
    *(uint8_t*)0x7fff001fee93 = t279;
    *(uint8_t*)0x7fff001fee92 = t280;
    *(uint8_t*)0x7fff001fee91 = t281;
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
    *(uint8_t*)0x7fff001feecf = t282;
    *(uint8_t*)0x7fff001feece = t283;
    *(uint8_t*)0x7fff001feecd = t284;
    *(uint8_t*)0x7fff001feecc = t285;
    *(uint8_t*)0x7fff001feecb = t286;
    *(uint8_t*)0x7fff001feeca = t287;
    *(uint8_t*)0x7fff001feec9 = t288;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t289;
    *(uint8_t*)0x7fff001fee26 = t290;
    *(uint8_t*)0x7fff001fee25 = t291;
    *(uint8_t*)0x7fff001fee24 = t292;
    *(uint8_t*)0x7fff001fee23 = t293;
    *(uint8_t*)0x7fff001fee22 = t294;
    *(uint8_t*)0x7fff001fee21 = t295;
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
    *(uint8_t*)0x7fff001fef2f = t296;
    *(uint8_t*)0x7fff001fef2e = t297;
    *(uint8_t*)0x7fff001fef2d = t298;
    *(uint8_t*)0x7fff001fef2c = t299;
    *(uint8_t*)0x7fff001fef2b = t300;
    *(uint8_t*)0x7fff001fef2a = t301;
    *(uint8_t*)0x7fff001fef29 = t302;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t303;
    *(uint8_t*)0x7fff001fef3e = t304;
    *(uint8_t*)0x7fff001fef3d = t305;
    *(uint8_t*)0x7fff001fef3c = t306;
    *(uint8_t*)0x7fff001fef3b = t307;
    *(uint8_t*)0x7fff001fef3a = t308;
    *(uint8_t*)0x7fff001fef39 = t309;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t310;
    *(uint8_t*)0x7fff001fef46 = t311;
    *(uint8_t*)0x7fff001fef45 = t312;
    *(uint8_t*)0x7fff001fef44 = t313;
    *(uint8_t*)0x7fff001fef43 = t314;
    *(uint8_t*)0x7fff001fef42 = t315;
    *(uint8_t*)0x7fff001fef41 = t316;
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
    *(uint8_t*)0x7fff001fef67 = t317;
    *(uint8_t*)0x7fff001fef66 = t318;
    *(uint8_t*)0x7fff001fef65 = t319;
    *(uint8_t*)0x7fff001fef64 = t320;
    *(uint8_t*)0x7fff001fef63 = t321;
    *(uint8_t*)0x7fff001fef62 = t322;
    *(uint8_t*)0x7fff001fef61 = t323;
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
    *(uint8_t*)0x7fff001fef97 = t324;
    *(uint8_t*)0x7fff001fef96 = t325;
    *(uint8_t*)0x7fff001fef95 = t326;
    *(uint8_t*)0x7fff001fef94 = t327;
    *(uint8_t*)0x7fff001fef93 = t328;
    *(uint8_t*)0x7fff001fef92 = t329;
    *(uint8_t*)0x7fff001fef91 = t330;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t331;
    *(uint8_t*)0x7fff001fef9e = t332;
    *(uint8_t*)0x7fff001fef9d = t333;
    *(uint8_t*)0x7fff001fef9c = t334;
    *(uint8_t*)0x7fff001fef9b = t335;
    *(uint8_t*)0x7fff001fef9a = t336;
    *(uint8_t*)0x7fff001fef99 = t337;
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
    *(uint8_t*)0x7fff001fefb7 = t338;
    *(uint8_t*)0x7fff001fefb6 = t339;
    *(uint8_t*)0x7fff001fefb5 = t340;
    *(uint8_t*)0x7fff001fefb4 = t341;
    *(uint8_t*)0x7fff001fefb3 = t342;
    *(uint8_t*)0x7fff001fefb2 = t343;
    *(uint8_t*)0x7fff001fefb1 = t344;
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

    // 0x14039a972: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b21a49: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b21a5a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1404e3f04: push rbp
    *(uint8_t*)0x7fff001fee37 = t317;
    *(uint8_t*)0x7fff001fee36 = t318;
    *(uint8_t*)0x7fff001fee35 = t319;
    *(uint8_t*)0x7fff001fee34 = t320;
    *(uint8_t*)0x7fff001fee33 = t321;
    *(uint8_t*)0x7fff001fee32 = t322;
    *(uint8_t*)0x7fff001fee31 = t323;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1404e3f12: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x1404e3f28: cmp r12, rax
    *(bytes<0>*)<sym> = 0x32b1a4298fa77d6f;

    // 0x1404e3f3b: cmp r12, rax
    *(bytes<0>*)<sym> = 0xef78b931edd56590;

    // 0x1404e3f41: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2838;

    // 0x1404e3f52: cmp r12, rax
    *(bytes<0>*)<sym> = 0xef78b931edd5658f;

    // 0x1404e3f59: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v2868;

    // 0x1404e3f6d: cmp r12, rax
    *(bytes<0>*)<sym> = 0xb0271aef7a6ba1ce;

    // 0x1404e3f74: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v2898;

    // 0x1404e3f84: cmp r12, rax
    *(bytes<0>*)<sym> = 0x32b1a4298fa77d70;

    // 0x1404e3f8d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2928;

    // 0x1404e3fc5: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x48;
    *(uint8_t*)0x7fff001fed4e = 0xe1;
    *(uint8_t*)0x7fff001fed4d = 0x48;
    *(uint8_t*)0x7fff001fed4c = 0x3e;
    *(uint8_t*)0x7fff001fed4b = 0x36;
    *(uint8_t*)0x7fff001fed4a = 0xb2;
    *(uint8_t*)0x7fff001fed49 = 0xf1;
    *(uint64_t*)0x7fff001fed48 = v2984;

    // 0x1404e3fda: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t345;
    *(uint8_t*)0x7fff001fed8e = t346;
    *(uint8_t*)0x7fff001fed8d = t347;
    *(uint8_t*)0x7fff001fed8c = t348;
    *(uint8_t*)0x7fff001fed8b = t349;
    *(uint8_t*)0x7fff001fed8a = t350;
    *(uint8_t*)0x7fff001fed89 = t351;
    *(uint64_t*)0x7fff001fed88 = v3017;

    // 0x1404e3ff5: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t352;
    *(uint8_t*)0x7fff001fed5e = t353;
    *(uint8_t*)0x7fff001fed5d = t354;
    *(uint8_t*)0x7fff001fed5c = t355;
    *(uint8_t*)0x7fff001fed5b = t356;
    *(uint8_t*)0x7fff001fed5a = t357;
    *(uint8_t*)0x7fff001fed59 = t358;
    *(uint64_t*)0x7fff001fed58 = v3034;

    // 0x1404e4000: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3047;

    // 0x1404e4008: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t359;
    *(uint8_t*)0x7fff001fecee = t360;
    *(uint8_t*)0x7fff001feced = t361;
    *(uint8_t*)0x7fff001fecec = t362;
    *(uint8_t*)0x7fff001feceb = t363;
    *(uint8_t*)0x7fff001fecea = t364;
    *(uint8_t*)0x7fff001fece9 = t365;
    *(uint64_t*)0x7fff001fece8 = v3060;

    // 0x1404e4016: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t366;
    *(uint8_t*)0x7fff001fed76 = t367;
    *(uint8_t*)0x7fff001fed75 = t368;
    *(uint8_t*)0x7fff001fed74 = t369;
    *(uint8_t*)0x7fff001fed73 = t370;
    *(uint8_t*)0x7fff001fed72 = t371;
    *(uint8_t*)0x7fff001fed71 = t372;
    *(uint64_t*)0x7fff001fed70 = v3073;

    // 0x1404e4024: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3086;

    // 0x1404e4032: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t373;
    *(uint8_t*)0x7fff001fed56 = t374;
    *(uint8_t*)0x7fff001fed55 = t375;
    *(uint8_t*)0x7fff001fed54 = t376;
    *(uint8_t*)0x7fff001fed53 = t377;
    *(uint8_t*)0x7fff001fed52 = t378;
    *(uint8_t*)0x7fff001fed51 = t379;
    *(uint64_t*)0x7fff001fed50 = v3099;

    // 0x1404e4040: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3112;

    // 0x1404e404b: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t380;
    *(uint8_t*)0x7fff001fecde = t381;
    *(uint8_t*)0x7fff001fecdd = t382;
    *(uint8_t*)0x7fff001fecdc = t383;
    *(uint8_t*)0x7fff001fecdb = t384;
    *(uint8_t*)0x7fff001fecda = t385;
    *(uint8_t*)0x7fff001fecd9 = t386;
    *(uint64_t*)0x7fff001fecd8 = v3125;

    // 0x1404e4060: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t387;
    *(uint8_t*)0x7fff001fedc6 = t388;
    *(uint8_t*)0x7fff001fedc5 = t389;
    *(uint8_t*)0x7fff001fedc4 = t390;
    *(uint8_t*)0x7fff001fedc3 = t391;
    *(uint8_t*)0x7fff001fedc2 = t392;
    *(uint8_t*)0x7fff001fedc1 = t393;
    *(uint64_t*)0x7fff001fedc0 = v3140;

    // 0x1404e406b: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t394;
    *(uint8_t*)0x7fff001fee06 = t395;
    *(uint8_t*)0x7fff001fee05 = t396;
    *(uint8_t*)0x7fff001fee04 = t397;
    *(uint8_t*)0x7fff001fee03 = t398;
    *(uint8_t*)0x7fff001fee02 = t399;
    *(uint8_t*)0x7fff001fee01 = t400;
    *(uint64_t*)0x7fff001fee00 = v3153;

    // 0x1404e4076: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = t401;
    *(uint8_t*)0x7fff001fed7e = t402;
    *(uint8_t*)0x7fff001fed7d = t403;
    *(uint8_t*)0x7fff001fed7c = t404;
    *(uint8_t*)0x7fff001fed7b = t405;
    *(uint8_t*)0x7fff001fed7a = t406;
    *(uint8_t*)0x7fff001fed79 = t407;
    *(uint64_t*)0x7fff001fed78 = v3166;

    // 0x1404e4084: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t408;
    *(uint8_t*)0x7fff001fecd6 = t409;
    *(uint8_t*)0x7fff001fecd5 = t410;
    *(uint8_t*)0x7fff001fecd4 = t411;
    *(uint8_t*)0x7fff001fecd3 = t412;
    *(uint8_t*)0x7fff001fecd2 = t413;
    *(uint8_t*)0x7fff001fecd1 = t414;
    *(uint64_t*)0x7fff001fecd0 = v3179;

    // 0x1404e40d3: mov qword ptr [rbx + r11], r10
    *(uint8_t*)0x7fff001fecc7 = t415;
    *(uint8_t*)0x7fff001fecc6 = t416;
    *(uint8_t*)0x7fff001fecc5 = t417;
    *(uint8_t*)0x7fff001fecc4 = t418;
    *(uint8_t*)0x7fff001fecc3 = t419;
    *(uint8_t*)0x7fff001fecc2 = t420;
    *(uint8_t*)0x7fff001fecc1 = t421;
    *(uint64_t*)0x7fff001fecc0 = v3138;

    // 0x1404e410b: mov qword ptr [r11 + r10], rdx
    *(uint8_t*)0x7fff001fecc7 = t359;
    *(uint8_t*)0x7fff001fecc6 = t360;
    *(uint8_t*)0x7fff001fecc5 = t361;
    *(uint8_t*)0x7fff001fecc4 = t362;
    *(uint8_t*)0x7fff001fecc3 = t363;
    *(uint8_t*)0x7fff001fecc2 = t364;
    *(uint8_t*)0x7fff001fecc1 = t365;
    *(uint64_t*)0x7fff001fecc0 = v3060;

    // 0x1404e4143: mov qword ptr [r11 + r10], rsi
    *(uint8_t*)0x7fff001fecc7 = t380;
    *(uint8_t*)0x7fff001fecc6 = t381;
    *(uint8_t*)0x7fff001fecc5 = t382;
    *(uint8_t*)0x7fff001fecc4 = t383;
    *(uint8_t*)0x7fff001fecc3 = t384;
    *(uint8_t*)0x7fff001fecc2 = t385;
    *(uint8_t*)0x7fff001fecc1 = t386;
    *(uint64_t*)0x7fff001fecc0 = v3125;

    // 0x1404e417f: mov qword ptr [r11 + r10], rdx
    *(uint64_t*)0x7fff001fecc0 = v3442;

    // 0x1404e41b7: mov qword ptr [r10 + r9], r8
    *(uint8_t*)0x7fff001fecc7 = t366;
    *(uint8_t*)0x7fff001fecc6 = t367;
    *(uint8_t*)0x7fff001fecc5 = t368;
    *(uint8_t*)0x7fff001fecc4 = t369;
    *(uint8_t*)0x7fff001fecc3 = t370;
    *(uint8_t*)0x7fff001fecc2 = t371;
    *(uint8_t*)0x7fff001fecc1 = t372;
    *(uint64_t*)0x7fff001fecc0 = v3073;

    // 0x1404e41ef: mov qword ptr [r10 + r9], r15
    *(uint8_t*)0x7fff001fecc7 = t401;
    *(uint8_t*)0x7fff001fecc6 = t402;
    *(uint8_t*)0x7fff001fecc5 = t403;
    *(uint8_t*)0x7fff001fecc4 = t404;
    *(uint8_t*)0x7fff001fecc3 = t405;
    *(uint8_t*)0x7fff001fecc2 = t406;
    *(uint8_t*)0x7fff001fecc1 = t407;
    *(uint64_t*)0x7fff001fecc0 = v3166;

    // 0x1404e422b: mov qword ptr [r10 + r9], rdx
    *(uint8_t*)0x7fff001fecc7 = t422;
    *(uint8_t*)0x7fff001fecc6 = t423;
    *(uint8_t*)0x7fff001fecc5 = t424;
    *(uint8_t*)0x7fff001fecc4 = t425;
    *(uint8_t*)0x7fff001fecc3 = t426;
    *(uint8_t*)0x7fff001fecc2 = t427;
    *(uint8_t*)0x7fff001fecc1 = t428;
    *(uint64_t*)0x7fff001fecc0 = v3630;

    // 0x1404e4267: mov qword ptr [r10 + r9], rdx
    *(uint8_t*)0x7fff001fecc7 = t429;
    *(uint8_t*)0x7fff001fecc6 = t430;
    *(uint8_t*)0x7fff001fecc5 = t431;
    *(uint8_t*)0x7fff001fecc4 = t432;
    *(uint8_t*)0x7fff001fecc3 = t433;
    *(uint8_t*)0x7fff001fecc2 = t434;
    *(uint8_t*)0x7fff001fecc1 = t435;
    *(uint64_t*)0x7fff001fecc0 = v3694;

    // 0x1404e42c8: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3236;

    // 0x1404e432f: mov qword ptr [r10 + r11], r9
    *(uint64_t*)0x7fff001fecc0 = v3916;

    // 0x1404e436a: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v2943;

    // 0x1404e43f8: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v4175;

    // 0x1404e4460: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v4297;

    // 0x1404e44dc: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4445;

    // 0x1404e450d: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v4507;

    // 0x1404e4545: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v4571;

    // 0x1404e4556: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1404e4575: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v4632;

    // 0x1404e4580: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xff;
    *(uint8_t*)0x7fff001fed1e = 0xff;
    *(uint8_t*)0x7fff001fed1d = 0xff;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0xff;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xff;
    *(uint64_t*)0x7fff001fed18 = v4651;

    // 0x1404e45b1: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4711;

    // 0x1404e45d9: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x95;
    *(uint8_t*)0x7fff001fecfe = 0x3d;
    *(uint8_t*)0x7fff001fecfd = 0x95;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x66;
    *(uint8_t*)0x7fff001fecfa = 0x33;
    *(uint8_t*)0x7fff001fecf9 = 0x43;
    *(uint64_t*)0x7fff001fecf8 = v4757;

    // 0x1404e45f3: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x6a;
    *(uint8_t*)0x7fff001fedee = 0xc2;
    *(uint8_t*)0x7fff001feded = 0xe9;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x99;
    *(uint8_t*)0x7fff001fedea = 0xec;
    *(uint8_t*)0x7fff001fede9 = 0xa9;
    *(uint64_t*)0x7fff001fede8 = v4784;

    // 0x1404e469b: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0xa2;
    *(uint8_t*)0x7fff001fed06 = 0x48;
    *(uint8_t*)0x7fff001fed05 = 0xfe;
    *(uint8_t*)0x7fff001fed04 = 0xcf;
    *(uint8_t*)0x7fff001fed03 = 0x16;
    *(uint8_t*)0x7fff001fed02 = 0xfa;
    *(uint8_t*)0x7fff001fed01 = 0xa7;
    *(uint64_t*)0x7fff001fed00 = v4963;

    // 0x1404e46d1: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x79;
    *(uint8_t*)0x7fff001fed96 = 0x42;
    *(uint8_t*)0x7fff001fed95 = 0x7c;
    *(uint8_t*)0x7fff001fed94 = 0xd4;
    *(uint8_t*)0x7fff001fed93 = 0xbb;
    *(uint8_t*)0x7fff001fed92 = 0x28;
    *(uint8_t*)0x7fff001fed91 = 0xc3;
    *(uint64_t*)0x7fff001fed90 = v2805;

    // 0x1404e4724: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e4735: mov qword ptr [r9 + rbx], r11
    *(uint64_t*)0x7fff001fecc0 = v4114;

    // 0x1404e473b: cmp r10, r8
    *(bytes<0>*)<sym> = v5109;

    // 0x1404e4750: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v5186;

    // 0x1404e4765: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5209;

    // 0x1404e477b: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5245;

    // 0x1404e4789: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5265;

    // 0x1404e480c: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v5412;

    // 0x1404e484f: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e488b: cmp r12, r8
    *(bytes<0>*)<sym> = v5390;

    // 0x1404e4892: cmp rax, r8
    *(bytes<0>*)<sym> = v5436;

    // 0x1404e48aa: mov dword ptr [rcx + rsi], r8d
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint8_t*)0x7fff001ff0c8 = 0x0;
    *(uint32_t*)0x7fff001ff0c8 = 0x0;

    // 0x1404e48cb: cmp edi, r11d
    *(bytes<0>*)<sym> = 0xf73a131;

    // 0x1404e490b: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e4916: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e4924: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x398a20e;

    // 0x1404e4941: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0xd2;
    *(uint8_t*)0x7fff001fecf6 = 0x39;
    *(uint8_t*)0x7fff001fecf5 = 0x8a;
    *(uint8_t*)0x7fff001fecf4 = 0x20;
    *(uint8_t*)0x7fff001fecf3 = 0xef;
    *(uint8_t*)0x7fff001fecf2 = 0x73;
    *(uint8_t*)0x7fff001fecf1 = 0xa1;
    *(uint64_t*)0x7fff001fecf0 = v5903;

    // 0x1404e4971: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x94;
    *(uint8_t*)0x7fff001fed16 = 0xbc;
    *(uint8_t*)0x7fff001fed15 = 0xfb;
    *(uint8_t*)0x7fff001fed14 = 0xc1;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1c;
    *(uint8_t*)0x7fff001fed11 = 0x72;
    *(uint64_t*)0x7fff001fed10 = v5977;

    // 0x1404e4aa4: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xeaaf0197f6a4410c;

    // 0x1404e4ab4: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6341;

    // 0x1404e4b85: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6575;

    // 0x1404e4bd1: cmp r9, rcx
    *(bytes<0>*)<sym> = t436;

    // 0x1404e4c00: movzx ecx, bl
    *(bytes<0>*)<sym> = t437;
    *(bytes<0>*)<sym> = t438;

    // 0x1404e4c03: and r11d, ecx
    *(bytes<0>*)<sym> = t439;

    // 0x1404e4c06: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t440;
    *(uint8_t*)0x7fff001fee06 = t441;
    *(uint8_t*)0x7fff001fee05 = t442;
    *(uint8_t*)0x7fff001fee04 = t443;
    *(uint8_t*)0x7fff001fee03 = t444;
    *(uint8_t*)0x7fff001fee02 = t445;
    *(uint8_t*)0x7fff001fee01 = t446;
    *(uint64_t*)0x7fff001fee00 = v6732;

    // 0x1404e4c14: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = t447;
    *(uint8_t*)0x7fff001fed0e = t448;
    *(uint8_t*)0x7fff001fed0d = t449;
    *(uint8_t*)0x7fff001fed0c = t450;
    *(uint8_t*)0x7fff001fed0b = t451;
    *(uint8_t*)0x7fff001fed0a = t452;
    *(uint8_t*)0x7fff001fed09 = t453;
    *(uint64_t*)0x7fff001fed08 = v6761;

    // 0x1404e4cb0: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t454;
    *(uint8_t*)0x7fff001fed2e = t455;
    *(uint8_t*)0x7fff001fed2d = t456;
    *(uint8_t*)0x7fff001fed2c = t457;
    *(uint8_t*)0x7fff001fed2b = t458;
    *(uint8_t*)0x7fff001fed2a = t459;
    *(uint8_t*)0x7fff001fed29 = t460;
    *(uint64_t*)0x7fff001fed28 = v6936;

    // 0x1404e4cf6: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t461;
    *(uint8_t*)0x7fff001fed26 = t462;
    *(uint8_t*)0x7fff001fed25 = t463;
    *(uint8_t*)0x7fff001fed24 = t464;
    *(uint8_t*)0x7fff001fed23 = t465;
    *(uint8_t*)0x7fff001fed22 = t466;
    *(uint8_t*)0x7fff001fed21 = t467;
    *(uint64_t*)0x7fff001fed20 = v7016;

    // 0x1404e4d3f: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t468;
    *(uint8_t*)0x7fff001fed36 = t469;
    *(uint8_t*)0x7fff001fed35 = t470;
    *(uint8_t*)0x7fff001fed34 = t471;
    *(uint8_t*)0x7fff001fed33 = t472;
    *(uint8_t*)0x7fff001fed32 = t473;
    *(uint8_t*)0x7fff001fed31 = t474;
    *(uint64_t*)0x7fff001fed30 = v7098;

    // 0x1404e4d4c: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xd8;

    // 0x1404e4d6c: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7154;

    // 0x1404e4d8d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7193;

    // 0x1404e4dc3: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t475;
    *(uint8_t*)0x7fff001fed46 = t476;
    *(uint8_t*)0x7fff001fed45 = t477;
    *(uint8_t*)0x7fff001fed44 = t478;
    *(uint8_t*)0x7fff001fed43 = t479;
    *(uint8_t*)0x7fff001fed42 = t480;
    *(uint8_t*)0x7fff001fed41 = t481;
    *(uint64_t*)0x7fff001fed40 = v6819;

    // 0x1404e4dd0: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7171;

    // 0x1404e4ef3: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7617;

    // 0x1404e4f12: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7652;

    // 0x1404e4f82: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t482;
    *(uint8_t*)0x7fff001feda6 = t483;
    *(uint8_t*)0x7fff001feda5 = t484;
    *(uint8_t*)0x7fff001feda4 = t485;
    *(uint8_t*)0x7fff001feda3 = t486;
    *(uint8_t*)0x7fff001feda2 = t487;
    *(uint8_t*)0x7fff001feda1 = t488;
    *(uint64_t*)0x7fff001feda0 = v7758;

    // 0x1404e4fdb: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7740;

    // 0x1404e4fe2: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t489;
    *(uint8_t*)0x7fff001fedfe = t490;
    *(uint8_t*)0x7fff001fedfd = t491;
    *(uint8_t*)0x7fff001fedfc = t492;
    *(uint8_t*)0x7fff001fedfb = t493;
    *(uint8_t*)0x7fff001fedfa = t494;
    *(uint8_t*)0x7fff001fedf9 = t495;
    *(uint64_t*)0x7fff001fedf8 = v7889;

    // 0x1404e508c: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t496;
    *(uint8_t*)0x7fff001fedae = t497;
    *(uint8_t*)0x7fff001fedad = t498;
    *(uint8_t*)0x7fff001fedac = t499;
    *(uint8_t*)0x7fff001fedab = t500;
    *(uint8_t*)0x7fff001fedaa = t501;
    *(uint8_t*)0x7fff001feda9 = t502;
    *(uint64_t*)0x7fff001feda8 = v8126;

    // 0x1404e50c8: mov r15d, r10d
    *(bytes<0>*)<sym> = t503;

    // 0x1404e50cb: and r15d, edi
    *(bytes<0>*)<sym> = t504;

    // 0x1404e50ce: mov esi, r10d
    *(bytes<0>*)<sym> = t503;

    // 0x1404e50d1: and esi, 0x2844475
    *(bytes<0>*)<sym> = t505;

    // 0x1404e50d7: add esi, esi
    *(bytes<0>*)<sym> = t506;

    // 0x1404e50d9: lea r12d, [r10 + 0x12844475]
    *(bytes<0>*)<sym> = t507;

    // 0x1404e50e0: and r12d, edi
    *(bytes<0>*)<sym> = t508;

    // 0x1404e50e3: neg esi
    *(bytes<0>*)<sym> = t509;

    // 0x1404e50e5: add esi, r10d
    *(bytes<0>*)<sym> = t510;

    // 0x1404e50e8: add esi, 0x12844475
    *(bytes<0>*)<sym> = t511;

    // 0x1404e50ee: and esi, edi
    *(bytes<0>*)<sym> = t512;

    // 0x1404e50f7: mov r9d, r8d
    *(bytes<0>*)<sym> = t513;

    // 0x1404e50fa: and r9d, edi
    *(bytes<0>*)<sym> = t514;

    // 0x1404e5107: and r11d, 0x49002f9
    *(bytes<0>*)<sym> = t515;

    // 0x1404e5111: cmp esi, r12d
    *(bytes<0>*)<sym> = t516;

    // 0x1404e5118: cmp r12d, r15d
    *(bytes<0>*)<sym> = t517;

    // 0x1404e511b: adc r8d, 0x248017c
    *(bytes<0>*)<sym> = t518;

    // 0x1404e5125: sub r15d, r11d
    *(bytes<0>*)<sym> = t519;

    // 0x1404e5128: sub r15d, r10d
    *(bytes<0>*)<sym> = t520;

    // 0x1404e5135: and r12d, edi
    *(bytes<0>*)<sym> = t521;

    // 0x1404e5138: and r8d, edi
    *(bytes<0>*)<sym> = t522;

    // 0x1404e5150: add r11d, r10d
    *(bytes<0>*)<sym> = t523;

    // 0x1404e515a: cmp r12d, r8d
    *(bytes<0>*)<sym> = t524;

    // 0x1404e5167: cmp r8d, r9d
    *(bytes<0>*)<sym> = t525;

    // 0x1404e5198: movzx esi, r15b
    *(bytes<0>*)<sym> = t526;
    *(bytes<0>*)<sym> = t527;

    // 0x1404e52cc: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8645;

    // 0x1404e52ea: movzx eax, dil
    *(bytes<0>*)<sym> = t528;
    *(bytes<0>*)<sym> = t529;

    // 0x1404e52f1: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t530;
    *(uint8_t*)0x7fff001fedc6 = t531;
    *(uint8_t*)0x7fff001fedc5 = t532;
    *(uint8_t*)0x7fff001fedc4 = t533;
    *(uint8_t*)0x7fff001fedc3 = t534;
    *(uint8_t*)0x7fff001fedc2 = t535;
    *(uint8_t*)0x7fff001fedc1 = t536;
    *(uint64_t*)0x7fff001fedc0 = v8918;

    // 0x1404e531c: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e5325: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0xffc00001;

    // 0x1404e5333: movups xmmword ptr [r8 + rax], xmm0
    *(uint8_t*)0x7fff001feccf = 0xff;
    *(uint8_t*)0x7fff001fecce = 0xff;
    *(uint8_t*)0x7fff001feccd = 0xff;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0xff;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xff;
    *(uint8_t*)0x7fff001fecc8 = 0xff;
    *(uint8_t*)0x7fff001fecc7 = 0xa;
    *(uint8_t*)0x7fff001fecc6 = 0x89;
    *(uint8_t*)0x7fff001fecc5 = 0x95;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x91;
    *(uint8_t*)0x7fff001fecc2 = 0xed;
    *(uint8_t*)0x7fff001fecc1 = 0x27;
    *(uint128_t*)0x7fff001fecc0 = 0xffffffffffffffff0a8995ff91ed27ea;

    // 0x1404e5354: mov qword ptr [r8 + rax], r11
    *(uint8_t*)0x7fff001ff00f = 0x94;
    *(uint8_t*)0x7fff001ff00e = 0xbc;
    *(uint8_t*)0x7fff001ff00d = 0xfb;
    *(uint8_t*)0x7fff001ff00c = 0xc1;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x72;
    *(uint64_t*)0x7fff001ff008 = v9040;

    // 0x1404e5386: test r12d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e539f: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e53a9: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0xffc00001;

    // 0x1404e53b4: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001fee47 = t537;
    *(uint8_t*)0x7fff001fee46 = t538;
    *(uint8_t*)0x7fff001fee45 = t539;
    *(uint8_t*)0x7fff001fee44 = t540;
    *(uint8_t*)0x7fff001fee43 = t541;
    *(uint8_t*)0x7fff001fee42 = t542;
    *(uint8_t*)0x7fff001fee41 = t543;
    *(uint64_t*)0x7fff001fee40 = v9192;

    // 0x1404e53be: mov qword ptr [rsi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t544;
    *(uint8_t*)0x7fff001fee4e = t545;
    *(uint8_t*)0x7fff001fee4d = t546;
    *(uint8_t*)0x7fff001fee4c = t547;
    *(uint8_t*)0x7fff001fee4b = t548;
    *(uint8_t*)0x7fff001fee4a = t549;
    *(uint8_t*)0x7fff001fee49 = t550;
    *(uint64_t*)0x7fff001fee48 = v9205;

    // 0x1404e53c2: mov qword ptr [rsi + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t551;
    *(uint8_t*)0x7fff001fee76 = t552;
    *(uint8_t*)0x7fff001fee75 = t553;
    *(uint8_t*)0x7fff001fee74 = t554;
    *(uint8_t*)0x7fff001fee73 = t555;
    *(uint8_t*)0x7fff001fee72 = t556;
    *(uint8_t*)0x7fff001fee71 = t557;
    *(uint64_t*)0x7fff001fee70 = v8647;

    // 0x1404e53c6: mov qword ptr [rsi + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t558;
    *(uint8_t*)0x7fff001fee96 = t559;
    *(uint8_t*)0x7fff001fee95 = t560;
    *(uint8_t*)0x7fff001fee94 = t561;
    *(uint8_t*)0x7fff001fee93 = t562;
    *(uint8_t*)0x7fff001fee92 = t563;
    *(uint8_t*)0x7fff001fee91 = t564;
    *(uint64_t*)0x7fff001fee90 = v8766;

    // 0x1404e53ca: mov qword ptr [rsi + 0x88], r14
    *(uint8_t*)0x7fff001feecf = t565;
    *(uint8_t*)0x7fff001feece = t566;
    *(uint8_t*)0x7fff001feecd = t567;
    *(uint8_t*)0x7fff001feecc = t568;
    *(uint8_t*)0x7fff001feecb = t569;
    *(uint8_t*)0x7fff001feeca = t570;
    *(uint8_t*)0x7fff001feec9 = t571;
    *(uint64_t*)0x7fff001feec8 = v8940;

    // 0x1404e53d1: mov qword ptr [rsi + 0xa8], rbx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8906;

    // 0x1404e543f: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x11;
    *(uint8_t*)0x7fff001fedce = 0x54;
    *(uint8_t*)0x7fff001fedcd = 0x87;
    *(uint8_t*)0x7fff001fedcc = 0x5;
    *(uint8_t*)0x7fff001fedcb = 0x75;
    *(uint8_t*)0x7fff001fedca = 0x37;
    *(uint8_t*)0x7fff001fedc9 = 0xba;
    *(uint64_t*)0x7fff001fedc8 = v9373;

    // 0x1404e54f8: mov qword ptr [rax + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t572;
    *(uint8_t*)0x7fff001fef2e = t573;
    *(uint8_t*)0x7fff001fef2d = t574;
    *(uint8_t*)0x7fff001fef2c = t575;
    *(uint8_t*)0x7fff001fef2b = t576;
    *(uint8_t*)0x7fff001fef2a = t577;
    *(uint8_t*)0x7fff001fef29 = t578;
    *(uint64_t*)0x7fff001fef28 = v9628;

    // 0x1404e5537: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xb1;
    *(uint8_t*)0x7fff001fedf6 = 0xd4;
    *(uint8_t*)0x7fff001fedf5 = 0x1d;
    *(uint8_t*)0x7fff001fedf4 = 0x29;
    *(uint8_t*)0x7fff001fedf3 = 0xfe;
    *(uint8_t*)0x7fff001fedf2 = 0x38;
    *(uint8_t*)0x7fff001fedf1 = 0xc9;
    *(uint64_t*)0x7fff001fedf0 = v9683;

    // 0x1404e560b: mov qword ptr [rdi + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t579;
    *(uint8_t*)0x7fff001fef36 = t580;
    *(uint8_t*)0x7fff001fef35 = t581;
    *(uint8_t*)0x7fff001fef34 = t582;
    *(uint8_t*)0x7fff001fef33 = t583;
    *(uint8_t*)0x7fff001fef32 = t584;
    *(uint8_t*)0x7fff001fef31 = t585;
    *(uint64_t*)0x7fff001fef30 = v9943;

    // 0x1404e5635: mov qword ptr [rdi + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t586;
    *(uint8_t*)0x7fff001fef3e = t587;
    *(uint8_t*)0x7fff001fef3d = t588;
    *(uint8_t*)0x7fff001fef3c = t589;
    *(uint8_t*)0x7fff001fef3b = t590;
    *(uint8_t*)0x7fff001fef3a = t591;
    *(uint8_t*)0x7fff001fef39 = t592;
    *(uint64_t*)0x7fff001fef38 = v9996;

    // 0x1404e5655: mov qword ptr [rdi + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t593;
    *(uint8_t*)0x7fff001fef9e = t594;
    *(uint8_t*)0x7fff001fef9d = t595;
    *(uint8_t*)0x7fff001fef9c = t596;
    *(uint8_t*)0x7fff001fef9b = t597;
    *(uint8_t*)0x7fff001fef9a = t598;
    *(uint8_t*)0x7fff001fef99 = t599;
    *(uint64_t*)0x7fff001fef98 = v10031;

    // 0x1404e56cc: mov qword ptr [r11 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t600;
    *(uint8_t*)0x7fff001fefb6 = t601;
    *(uint8_t*)0x7fff001fefb5 = t602;
    *(uint8_t*)0x7fff001fefb4 = t603;
    *(uint8_t*)0x7fff001fefb3 = t604;
    *(uint8_t*)0x7fff001fefb2 = t605;
    *(uint8_t*)0x7fff001fefb1 = t606;
    *(uint64_t*)0x7fff001fefb0 = v10190;

    // 0x1404e5727: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t607;
    *(uint8_t*)0x7fff001fefde = t608;
    *(uint8_t*)0x7fff001fefdd = t609;
    *(uint8_t*)0x7fff001fefdc = t610;
    *(uint8_t*)0x7fff001fefdb = t611;
    *(uint8_t*)0x7fff001fefda = t612;
    *(uint8_t*)0x7fff001fefd9 = t613;
    *(uint64_t*)0x7fff001fefd8 = v10287;

    // 0x1404271b8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x71;
    *(uint64_t*)0x7fff001fee38 = 0x1404271bd;

    // 0x1404271c5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x71;
    *(uint64_t*)0x7fff001feff8 = 0x1404271c9;

    // 0x94bcfbc1001c7281: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t614;
    *(uint8_t*)0x94bcfbc1001c7281 = t614;

    // 0x94bcfbc1001c7283: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t615;
    *(uint8_t*)0x94bcfbc1001c7281 = t615;

    // 0x94bcfbc1001c7285: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t616;
    *(uint8_t*)0x94bcfbc1001c7281 = t616;

    // 0x94bcfbc1001c7287: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t617;
    *(uint8_t*)0x94bcfbc1001c7281 = t617;

    // 0x94bcfbc1001c7289: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t618;
    *(uint8_t*)0x94bcfbc1001c7281 = t618;

    // 0x94bcfbc1001c728b: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t619;
    *(uint8_t*)0x94bcfbc1001c7281 = t619;

    // 0x94bcfbc1001c728d: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t620;
    *(uint8_t*)0x94bcfbc1001c7281 = t620;

    // 0x94bcfbc1001c728f: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t621;
    *(uint8_t*)0x94bcfbc1001c7281 = t621;

    // 0x94bcfbc1001c7291: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t622;
    *(uint8_t*)0x94bcfbc1001c7281 = t622;

    // 0x94bcfbc1001c7293: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t623;
    *(uint8_t*)0x94bcfbc1001c7281 = t623;

    // 0x94bcfbc1001c7295: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t624;
    *(uint8_t*)0x94bcfbc1001c7281 = t624;

    // 0x94bcfbc1001c7297: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t625;
    *(uint8_t*)0x94bcfbc1001c7281 = t625;

    // 0x94bcfbc1001c7299: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t626;
    *(uint8_t*)0x94bcfbc1001c7281 = t626;

    // 0x94bcfbc1001c729b: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t627;
    *(uint8_t*)0x94bcfbc1001c7281 = t627;

    // 0x94bcfbc1001c729d: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t628;
    *(uint8_t*)0x94bcfbc1001c7281 = t628;

    // 0x94bcfbc1001c729f: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t629;
    *(uint8_t*)0x94bcfbc1001c7281 = t629;

    // 0x94bcfbc1001c72a1: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t630;
    *(uint8_t*)0x94bcfbc1001c7281 = t630;

    // 0x94bcfbc1001c72a3: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t631;
    *(uint8_t*)0x94bcfbc1001c7281 = t631;

    // 0x94bcfbc1001c72a5: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t632;
    *(uint8_t*)0x94bcfbc1001c7281 = t632;

    // 0x94bcfbc1001c72a7: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t633;
    *(uint8_t*)0x94bcfbc1001c7281 = t633;

    // 0x94bcfbc1001c72a9: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t634;
    *(uint8_t*)0x94bcfbc1001c7281 = t634;

    // 0x94bcfbc1001c72ab: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t635;
    *(uint8_t*)0x94bcfbc1001c7281 = t635;

    // 0x94bcfbc1001c72ad: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t636;
    *(uint8_t*)0x94bcfbc1001c7281 = t636;

    // 0x94bcfbc1001c72af: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t637;
    *(uint8_t*)0x94bcfbc1001c7281 = t637;

    // 0x94bcfbc1001c72b1: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t638;
    *(uint8_t*)0x94bcfbc1001c7281 = t638;

    // 0x94bcfbc1001c72b3: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t639;
    *(uint8_t*)0x94bcfbc1001c7281 = t639;

    // 0x94bcfbc1001c72b5: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t640;
    *(uint8_t*)0x94bcfbc1001c7281 = t640;

    // 0x94bcfbc1001c72b7: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t641;
    *(uint8_t*)0x94bcfbc1001c7281 = t641;

    // 0x94bcfbc1001c72b9: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t642;
    *(uint8_t*)0x94bcfbc1001c7281 = t642;

    // 0x94bcfbc1001c72bb: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t643;
    *(uint8_t*)0x94bcfbc1001c7281 = t643;

    // 0x94bcfbc1001c72bd: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t644;
    *(uint8_t*)0x94bcfbc1001c7281 = t644;

    // 0x94bcfbc1001c72bf: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t645;
    *(uint8_t*)0x94bcfbc1001c7281 = t645;

    // 0x94bcfbc1001c72c1: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t646;
    *(uint8_t*)0x94bcfbc1001c7281 = t646;

    // 0x94bcfbc1001c72c3: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t647;
    *(uint8_t*)0x94bcfbc1001c7281 = t647;

    // 0x94bcfbc1001c72c5: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t648;
    *(uint8_t*)0x94bcfbc1001c7281 = t648;

    // 0x94bcfbc1001c72c7: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t649;
    *(uint8_t*)0x94bcfbc1001c7281 = t649;

    // 0x94bcfbc1001c72c9: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t650;
    *(uint8_t*)0x94bcfbc1001c7281 = t650;

    // 0x94bcfbc1001c72cb: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t651;
    *(uint8_t*)0x94bcfbc1001c7281 = t651;

    // 0x94bcfbc1001c72cd: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t652;
    *(uint8_t*)0x94bcfbc1001c7281 = t652;

    // 0x94bcfbc1001c72cf: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t653;
    *(uint8_t*)0x94bcfbc1001c7281 = t653;

    // 0x94bcfbc1001c72d1: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t654;
    *(uint8_t*)0x94bcfbc1001c7281 = t654;
```
