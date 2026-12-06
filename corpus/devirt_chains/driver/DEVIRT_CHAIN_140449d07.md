# Devirtualized pseudocode — chain driver_140449d07

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140449d07` |
| seed | `0x5a52ab69b227cbce` |
| insns_emulated | `3828` |
| expected_insns | `1162` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x94bcfbc1001c86d9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1090 |
| raw mem_writes | 6404 |
| stmts after lifting | 2370 |
| constant-only writes before fold | 1443 |
| constant-only writes after fold  | 1443 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 836 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0x94bcfbc1001c7281
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x94bcfbc1001c86db
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = zext<?>(v5729)
    t3 = zext<?>(v5732)
    t4 = (v5740 >> 0x1b)
    t5 = concat(0x0, ((v5760 == 1) ? 0x1 : 0x0))
    t6 = zext<?>(v5768)
    t7 = (v5777 << 0x1b)
    t8 = (v5733 | v5779)
    t9 = (v5742 >> 0x36)
   t10 = concat(0x0, ((v5812 == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v5816)
   t12 = zext<?>(v5824)
   t13 = (v5833 & v5786)
   t14 = (v5825 << 0x36)
   t15 = (v5835 | v5842)
   t16 = concat(extract<63:8>(v5849), 0x1)
   t17 = (v5878 - v5856)
   t18 = (v5892 ^ v5888)
   t19 = (v5894 * v5888)
   t20 = (v5905 >> 0x3c)
   t21 = (v5914 >> 0x20)
   t22 = (v5916 >> (zext<64>(extract<7:0>(v5907)) & 0x3f))
   t23 = (v5923 ^ v5901)
   t24 = (v5947 * v5888)
   t25 = (v5960 ^ v5958)
   t26 = (v5964 * v5958)
   t27 = (v5975 >> 0x3c)
   t28 = (v5984 >> 0x20)
   t29 = (v5986 >> (zext<64>(extract<7:0>(v5977)) & 0x3f))
   t30 = (v5993 ^ v5971)
   t31 = (v6000 * v5958)
   t32 = (v6007 ^ v5954)
   t33 = (v6018 + v6011)
   t34 = (v6030 ^ v6028)
   t35 = (v6032 * v6028)
   t36 = (v6043 >> 0x3c)
   t37 = (v6052 >> 0x20)
   t38 = (v6054 >> (zext<64>(extract<7:0>(v6045)) & 0x3f))
   t39 = (v6061 ^ v6039)
   t40 = (v6068 * v6028)
   t41 = (v6075 ^ v5954)
   t42 = (v6088 ^ v6086)
   t43 = (v6090 * v6086)
   t44 = (v6101 >> 0x3c)
   t45 = (v6110 >> 0x20)
   t46 = (v6112 >> (zext<64>(extract<7:0>(v6103)) & 0x3f))
   t47 = (v6126 ^ v6079)
   t48 = (v6119 ^ v6097)
   t49 = (v6135 * v6086)
   t50 = (v6142 ^ v5954)
   t51 = (v6153 ^ v6146)
   t52 = (v6155 | v6128)
   t53 = concat(0x0, ((v6192 == 1) ? 0x1 : 0x0))
   t54 = (v6198 ^ v6196)
   t55 = (v6200 * v6196)
   t56 = (v6211 >> 0x3c)
   t57 = (v6220 >> 0x20)
   t58 = (v6222 >> (zext<64>(extract<7:0>(v6213)) & 0x3f))
   t59 = (v6229 ^ v6207)
   t60 = (v6236 * v6196)
   t61 = (v6243 ^ v5954)
   t62 = concat(0x0, ((v6262 == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v6268)
   t64 = (v6020 * v6276)
   t65 = (v6504 - v6476)
   t66 = (v6713 - v6705)
   t67 = (v6723 + v6715)
   t68 = -(v6862)
   t69 = (v6872 - v6779)
   t70 = (v7206 + v7196)
   t71 = (v7242 + v7234)
   t72 = (v7256 ^ v7252)
   t73 = (v7258 * v7252)
   t74 = (v7269 >> 0x3c)
   t75 = (v7278 >> 0x20)
   t76 = (v7280 >> (zext<64>(extract<7:0>(v7271)) & 0x3f))
   t77 = (v7287 ^ v7265)
   t78 = (v7303 ^ v7301)
   t79 = (v7305 * v7301)
   t80 = (v7316 >> 0x3c)
   t81 = (v7325 >> 0x20)
   t82 = (v7327 >> (zext<64>(extract<7:0>(v7318)) & 0x3f))
   t83 = (v7294 * v7252)
   t84 = (v7334 ^ v7312)
   t85 = (v7345 * v7301)
   t86 = (v7352 ^ v7341)
   t87 = (v7365 ^ v7363)
   t88 = (v7367 * v7363)
   t89 = (v7378 >> 0x3c)
   t90 = (v7387 >> 0x20)
   t91 = (v7389 >> (zext<64>(extract<7:0>(v7380)) & 0x3f))
   t92 = (v7403 ^ v7356)
   t93 = (v7396 ^ v7374)
   t94 = (v7412 * v7363)
   t95 = (v7419 ^ v7341)
   t96 = (v7430 ^ v7423)
   t97 = (v7432 | v7405)
   t98 = (v7448 ^ v7446)
   t99 = (v7450 * v7446)
  t100 = (v7461 >> 0x3c)
  t101 = (v7470 >> 0x20)
  t102 = (v7472 >> (zext<64>(extract<7:0>(v7463)) & 0x3f))
  t103 = (v7479 ^ v7457)
  t104 = (v7486 * v7446)
  t105 = (v7493 ^ v7341)
  t106 = (v7504 ^ v7497)
  t107 = (v7506 | v7439)
  t108 = concat(0x0, ((v7553 == 1) ? 0x1 : 0x0))
  t109 = (v7566 ^ v7564)
  t110 = (v7568 * v7564)
  t111 = (v7579 >> 0x3c)
  t112 = (v7588 >> 0x20)
  t113 = (v7590 >> (zext<64>(extract<7:0>(v7581)) & 0x3f))
  t114 = (v7597 ^ v7575)
  t115 = (v7604 * v7564)
  t116 = (v7611 ^ v7341)
  t117 = (v7622 - v6779)
  t118 = (v7656 + v7648)
  t119 = (v6779 + v2792)
  t120 = (v7698 + v7690)
  t121 = (v7731 * v7733)
  t122 = (v7749 * v7751)
  t123 = (v7735 - v7757)
  t124 = (v7741 - v7812)
  t125 = (v7917 + v7909)
  t126 = (v7929 * v7751)
  t127 = (v7935 + v7931)
  t128 = (v7970 + v7962)
  t129 = (v7992 + v7984)
  t130 = (v8016 + v8008)
  t131 = (v8040 + v8032)
  t132 = (v8103 - v8105)
  t133 = (v8115 - v8105)
  t134 = (v8248 - v8241)
  t135 = (v8258 + v8250)
  t136 = (v8260 * v8294)
  t137 = (v8270 + v8303)
  t138 = (v8335 - v8328)
  t139 = (v8345 + v8337)
  t140 = (v8347 * v8294)
  t141 = (v8400 * v8280)
  t142 = (v8390 + v8402)
  t143 = (v8414 - v8402)
  t144 = (v8392 - v8402)
  t145 = (v8432 + v8416)
  t146 = (v8416 + v5676)
  t147 = (v8523 * v8525)
  t148 = (v8280 * v8533)
  t149 = (v8527 - v8545)
  t150 = (v8533 - v8565)
  t151 = (v8587 - v8545)
  t152 = (v8628 + v8620)
  t153 = (v8706 * v6269)
  t154 = (v8708 + v2994)
  t155 = (v8760 + v8752)
  t156 = (v8762 + v7712)
  t157 = extract<63:56>(v2048)
  t158 = extract<55:48>(v2048)
  t159 = extract<47:40>(v2048)
  t160 = extract<39:32>(v2048)
  t161 = extract<31:24>(v2048)
  t162 = extract<23:16>(v2048)
  t163 = extract<15:8>(v2048)
  t164 = extract<63:56>(v2050)
  t165 = extract<55:48>(v2050)
  t166 = extract<47:40>(v2050)
  t167 = extract<39:32>(v2050)
  t168 = extract<31:24>(v2050)
  t169 = extract<23:16>(v2050)
  t170 = extract<15:8>(v2050)
  t171 = extract<63:56>(v2054)
  t172 = extract<55:48>(v2054)
  t173 = extract<47:40>(v2054)
  t174 = extract<39:32>(v2054)
  t175 = extract<31:24>(v2054)
  t176 = extract<23:16>(v2054)
  t177 = extract<15:8>(v2054)
  t178 = extract<63:56>(v2058)
  t179 = extract<55:48>(v2058)
  t180 = extract<47:40>(v2058)
  t181 = extract<39:32>(v2058)
  t182 = extract<31:24>(v2058)
  t183 = extract<23:16>(v2058)
  t184 = extract<15:8>(v2058)
  t185 = extract<63:56>(v2056)
  t186 = extract<55:48>(v2056)
  t187 = extract<47:40>(v2056)
  t188 = extract<39:32>(v2056)
  t189 = extract<31:24>(v2056)
  t190 = extract<23:16>(v2056)
  t191 = extract<15:8>(v2056)
  t192 = extract<63:56>(v2051)
  t193 = extract<55:48>(v2051)
  t194 = extract<47:40>(v2051)
  t195 = extract<39:32>(v2051)
  t196 = extract<31:24>(v2051)
  t197 = extract<23:16>(v2051)
  t198 = extract<15:8>(v2051)
  t199 = extract<63:56>(v2053)
  t200 = extract<55:48>(v2053)
  t201 = extract<47:40>(v2053)
  t202 = extract<39:32>(v2053)
  t203 = extract<31:24>(v2053)
  t204 = extract<23:16>(v2053)
  t205 = extract<15:8>(v2053)
  t206 = extract<63:56>(v2055)
  t207 = extract<55:48>(v2055)
  t208 = extract<47:40>(v2055)
  t209 = extract<39:32>(v2055)
  t210 = extract<31:24>(v2055)
  t211 = extract<23:16>(v2055)
  t212 = extract<15:8>(v2055)
  t213 = extract<63:56>(v2057)
  t214 = extract<55:48>(v2057)
  t215 = extract<47:40>(v2057)
  t216 = extract<39:32>(v2057)
  t217 = extract<31:24>(v2057)
  t218 = extract<23:16>(v2057)
  t219 = extract<15:8>(v2057)
  t220 = extract<63:56>(v2403)
  t221 = extract<55:48>(v2403)
  t222 = extract<47:40>(v2403)
  t223 = extract<39:32>(v2403)
  t224 = extract<31:24>(v2403)
  t225 = extract<23:16>(v2403)
  t226 = extract<15:8>(v2403)
  t227 = extract<63:56>(v2059)
  t228 = extract<55:48>(v2059)
  t229 = extract<47:40>(v2059)
  t230 = extract<39:32>(v2059)
  t231 = extract<31:24>(v2059)
  t232 = extract<23:16>(v2059)
  t233 = extract<15:8>(v2059)
  t234 = extract<63:56>(v2049)
  t235 = extract<55:48>(v2049)
  t236 = extract<47:40>(v2049)
  t237 = extract<39:32>(v2049)
  t238 = extract<31:24>(v2049)
  t239 = extract<23:16>(v2049)
  t240 = extract<15:8>(v2049)
  t241 = extract<63:56>(v2805)
  t242 = extract<55:48>(v2805)
  t243 = extract<47:40>(v2805)
  t244 = extract<39:32>(v2805)
  t245 = extract<31:24>(v2805)
  t246 = extract<23:16>(v2805)
  t247 = extract<15:8>(v2805)
  t248 = extract<63:56>(v2937)
  t249 = extract<55:48>(v2937)
  t250 = extract<47:40>(v2937)
  t251 = extract<39:32>(v2937)
  t252 = extract<31:24>(v2937)
  t253 = extract<23:16>(v2937)
  t254 = extract<15:8>(v2937)
  t255 = extract<63:56>(v2981)
  t256 = extract<55:48>(v2981)
  t257 = extract<47:40>(v2981)
  t258 = extract<39:32>(v2981)
  t259 = extract<31:24>(v2981)
  t260 = extract<23:16>(v2981)
  t261 = extract<15:8>(v2981)
  t262 = extract<63:56>(v3007)
  t263 = extract<55:48>(v3007)
  t264 = extract<47:40>(v3007)
  t265 = extract<39:32>(v3007)
  t266 = extract<31:24>(v3007)
  t267 = extract<23:16>(v3007)
  t268 = extract<15:8>(v3007)
  t269 = extract<63:56>(v3033)
  t270 = extract<55:48>(v3033)
  t271 = extract<47:40>(v3033)
  t272 = extract<39:32>(v3033)
  t273 = extract<31:24>(v3033)
  t274 = extract<23:16>(v3033)
  t275 = extract<15:8>(v3033)
  t276 = extract<63:56>(v3048)
  t277 = extract<55:48>(v3048)
  t278 = extract<47:40>(v3048)
  t279 = extract<39:32>(v3048)
  t280 = extract<31:24>(v3048)
  t281 = extract<23:16>(v3048)
  t282 = extract<15:8>(v3048)
  t283 = extract<63:56>(v3061)
  t284 = extract<55:48>(v3061)
  t285 = extract<47:40>(v3061)
  t286 = extract<39:32>(v3061)
  t287 = extract<31:24>(v3061)
  t288 = extract<23:16>(v3061)
  t289 = extract<15:8>(v3061)
  t290 = extract<31:0>(v3007)
  t291 = extract<31:0>((0x53 + v5727))
  t292 = (v5729 & 0x7ffffff)
  t293 = (v5732 - 0x53)
  t294 = (extract<31:0>(v5744) + extract<31:0>(v5766))
  t295 = (v5768 & 0x7ffffff)
  t296 = (extract<31:0>(v5814) & extract<31:0>(v5766))
  t297 = (v5816 + extract<31:0>(v5793))
  t298 = extract<63:56>(v5849)
  t299 = extract<55:48>(v5849)
  t300 = extract<47:40>(v5849)
  t301 = extract<39:32>(v5849)
  t302 = extract<31:24>(v5849)
  t303 = extract<23:16>(v5849)
  t304 = extract<15:8>(v5849)
  t305 = extract<63:56>(v5932)
  t306 = extract<55:48>(v5932)
  t307 = extract<47:40>(v5932)
  t308 = extract<39:32>(v5932)
  t309 = extract<31:24>(v5932)
  t310 = extract<23:16>(v5932)
  t311 = extract<15:8>(v5932)
  t312 = (v6247 - v6254)
  t313 = (extract<31:0>(v6266) & extract<31:0>(v6194))
  t314 = extract<63:56>(v6269)
  t315 = extract<55:48>(v6269)
  t316 = extract<47:40>(v6269)
  t317 = extract<39:32>(v6269)
  t318 = extract<31:24>(v6268)
  t319 = extract<23:16>(v6268)
  t320 = extract<15:8>(v6268)
  t321 = extract<63:56>(v7712)
  t322 = extract<55:48>(v7712)
  t323 = extract<47:40>(v7712)
  t324 = extract<39:32>(v7712)
  t325 = extract<31:24>(v7712)
  t326 = extract<23:16>(v7712)
  t327 = extract<15:8>(v7712)
  t328 = extract<63:56>(v7757)
  t329 = extract<55:48>(v7757)
  t330 = extract<47:40>(v7757)
  t331 = extract<39:32>(v7757)
  t332 = extract<31:24>(v7757)
  t333 = extract<23:16>(v7757)
  t334 = extract<15:8>(v7757)
  t335 = extract<63:56>(v8213)
  t336 = extract<55:48>(v8213)
  t337 = extract<47:40>(v8213)
  t338 = extract<39:32>(v8213)
  t339 = extract<31:24>(v8213)
  t340 = extract<23:16>(v8213)
  t341 = extract<15:8>(v8213)
  t342 = extract<63:56>(v8203)
  t343 = extract<55:48>(v8203)
  t344 = extract<47:40>(v8203)
  t345 = extract<39:32>(v8203)
  t346 = extract<31:24>(v8203)
  t347 = extract<23:16>(v8203)
  t348 = extract<15:8>(v8203)
  t349 = extract<63:56>(v8307)
  t350 = extract<55:48>(v8307)
  t351 = extract<47:40>(v8307)
  t352 = extract<39:32>(v8307)
  t353 = extract<31:24>(v8307)
  t354 = extract<23:16>(v8307)
  t355 = extract<15:8>(v8307)
  t356 = extract<63:56>(v8369)
  t357 = extract<55:48>(v8369)
  t358 = extract<47:40>(v8369)
  t359 = extract<39:32>(v8369)
  t360 = extract<31:24>(v8369)
  t361 = extract<23:16>(v8369)
  t362 = extract<15:8>(v8369)
  t363 = extract<63:56>(v8504)
  t364 = extract<55:48>(v8504)
  t365 = extract<47:40>(v8504)
  t366 = extract<39:32>(v8504)
  t367 = extract<31:24>(v8504)
  t368 = extract<23:16>(v8504)
  t369 = extract<15:8>(v8504)
  t370 = extract<63:56>(v8642)
  t371 = extract<55:48>(v8642)
  t372 = extract<47:40>(v8642)
  t373 = extract<39:32>(v8642)
  t374 = extract<31:24>(v8642)
  t375 = extract<23:16>(v8642)
  t376 = extract<15:8>(v8642)
  t377 = extract<7:0>(v8836)
  t378 = (0x2 * extract<7:0>(v8836))
  t379 = (0x3 * extract<7:0>(v8836))
  t380 = (0x4 * extract<7:0>(v8836))
  t381 = (0x5 * extract<7:0>(v8836))
  t382 = (0x6 * extract<7:0>(v8836))
  t383 = (0x7 * extract<7:0>(v8836))
  t384 = (0x8 * extract<7:0>(v8836))
  t385 = (0x9 * extract<7:0>(v8836))
  t386 = (0xa * extract<7:0>(v8836))
  t387 = (0xb * extract<7:0>(v8836))
  t388 = (0xc * extract<7:0>(v8836))
  t389 = (0xd * extract<7:0>(v8836))
  t390 = (0xe * extract<7:0>(v8836))
  t391 = (0xf * extract<7:0>(v8836))
  t392 = (0x10 * extract<7:0>(v8836))
  t393 = (0x11 * extract<7:0>(v8836))
  t394 = (0x12 * extract<7:0>(v8836))
  t395 = (0x13 * extract<7:0>(v8836))
  t396 = (0x14 * extract<7:0>(v8836))
  t397 = (0x15 * extract<7:0>(v8836))
  t398 = (0x16 * extract<7:0>(v8836))
  t399 = (0x17 * extract<7:0>(v8836))
  t400 = (0x18 * extract<7:0>(v8836))
  t401 = (0x19 * extract<7:0>(v8836))
  t402 = (0x1a * extract<7:0>(v8836))
  t403 = (0x1b * extract<7:0>(v8836))
  t404 = (0x1c * extract<7:0>(v8836))
  t405 = (0x1d * extract<7:0>(v8836))
  t406 = (0x1e * extract<7:0>(v8836))
  t407 = (0x1f * extract<7:0>(v8836))
  t408 = (0x20 * extract<7:0>(v8836))
  t409 = (0x21 * extract<7:0>(v8836))
  t410 = (0x22 * extract<7:0>(v8836))
  t411 = (0x23 * extract<7:0>(v8836))
  t412 = (0x24 * extract<7:0>(v8836))
  t413 = (0x25 * extract<7:0>(v8836))
  t414 = (0x26 * extract<7:0>(v8836))
  t415 = (0x27 * extract<7:0>(v8836))
  t416 = (0x28 * extract<7:0>(v8836))
  t417 = (0x29 * extract<7:0>(v8836))
  t418 = (0x2a * extract<7:0>(v8836))
  t419 = (0x2b * extract<7:0>(v8836))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400a78c9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1424d2e7f: mov rbp, rsp
    rbp = v2770;

    // 0x1424d2e89: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1424d2e94: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1424d2e9d: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x1424d2ea5: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1424d2ef4: setb bl
    rbx = t1;

    // 0x1424d2efe: mov rdx, rsi
    rdx = v2903;

    // 0x1424d2f01: mov r15, rsi
    r15 = v2903;

    // 0x1424d2f07: mov rsi, rdx
    rsi = v2909;

    // 0x1424d2f1a: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x1424d2f26: or bl, al
    rbx = t1;

    // 0x1424d2f2b: imul rdi, rax
    rdi = v2929;

    // 0x1424d2f2f: mov rsi, rax
    rsi = v2957;

    // 0x1424d2f38: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1424d2f44: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x1424d2f53: mov r11, qword ptr [r12 + 0xe8]
    r11 = v2051;

    // 0x1424d2f62: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1424d2f71: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x1424d2f88: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1424d2f94: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x1424d2fbe: mov rdi, rdx
    rdi = v2909;

    // 0x1424d2fd1: imul r8, rsi
    r8 = v3108;

    // 0x1424d2ff6: mov rdi, rdx
    rdi = v2909;

    // 0x1424d3009: imul r8, rsi
    r8 = v3166;

    // 0x1424d300d: mov r13, rsi
    r13 = v2963;

    // 0x1424d3041: mov rdi, rdx
    rdi = v2909;

    // 0x1424d306e: mov rsi, r9
    rsi = v2820;

    // 0x1424d3088: imul r8, r13
    r8 = v3241;

    // 0x1424d3090: mov rbx, r11
    rbx = v3259;

    // 0x1424d30a4: mov rcx, rdx
    rcx = v2909;

    // 0x1424d30b7: mov rax, r13
    rax = v3178;

    // 0x1424d30be: imul rdi, r13
    rdi = v3348;

    // 0x1424d30e5: mov r11, r8
    r11 = v3408;

    // 0x1424d30f9: mov r8, rdx
    r8 = v2909;

    // 0x1424d310c: imul r10, r13
    r10 = v3450;

    // 0x1424d3110: mov r13, r14
    r13 = v2818;

    // 0x1424d3139: mov rdi, qword ptr [r8 + rdi]
    rdi = v3314;

    // 0x1424d313d: mov r8, r15
    r8 = v2907;

    // 0x1424d3143: imul r8, rax
    r8 = v3521;

    // 0x1424d317d: mov rax, r14
    rax = v3575;

    // 0x1424d3184: mov r10, qword ptr [r11 + r10]
    r10 = v3314;

    // 0x1424d318c: mov r11, rdx
    r11 = v2909;

    // 0x1424d319f: mov r14, r11
    r14 = v3615;

    // 0x1424d31a9: add rdi, r14
    rdi = v3629;

    // 0x1424d31b2: sub r11, r14
    r11 = v3615;

    // 0x1424d31b5: mov rax, qword ptr [rbp - 0x38]
    rax = v2878;

    // 0x1424d31bd: sub r11, r10
    r11 = v3661;

    // 0x1424d31c0: add r10, rdi
    r10 = v3637;

    // 0x1424d31c3: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2848;

    // 0x1424d31cb: add r10, r11
    r10 = v3683;

    // 0x1424d3247: mov r14, rax
    r14 = v3669;

    // 0x1424d3273: mov r11, rdx
    r11 = v2909;

    // 0x1424d3286: mov r11, r10
    r11 = v3928;

    // 0x1424d3289: mov r13, qword ptr [rbp - 0x30]
    r13 = v3575;

    // 0x1424d3294: sub r9, r11
    r9 = v3944;

    // 0x1424d32a4: sub r10, r11
    r10 = v3928;

    // 0x1424d32a7: mov rax, qword ptr [rbp - 8]
    rax = v2818;

    // 0x1424d32ae: add r8, r11
    r8 = v3980;

    // 0x1424d32b5: mov r12, r14
    r12 = v3882;

    // 0x1424d32b8: sub r10, rbx
    r10 = v3970;

    // 0x1424d32bb: add r8, rbx
    r8 = v3988;

    // 0x1424d32be: mov r15, rdi
    r15 = v3691;

    // 0x1424d32c5: add r8, r10
    r8 = v4010;

    // 0x1424d32dd: mov r8, r9
    r8 = v4034;

    // 0x1424d3301: or r8, r9
    r8 = v4066;

    // 0x1424d330b: mov r9, rdi
    r9 = v4103;

    // 0x1424d3311: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3178;

    // 0x1424d3315: imul r9, rbx
    r9 = v4107;

    // 0x1424d332a: mov r11, rdx
    r11 = v2909;

    // 0x1424d333d: mov r11, r10
    r11 = v4144;

    // 0x1424d3347: sub rcx, r11
    rcx = v4158;

    // 0x1424d3357: sub r10, r11
    r10 = v4144;

    // 0x1424d335d: add r9, r11
    r9 = v4192;

    // 0x1424d3364: sub r10, r14
    r10 = v4184;

    // 0x1424d3367: add r9, r14
    r9 = v4200;

    // 0x1424d336e: add r9, r10
    r9 = v4220;

    // 0x1424d3386: mov r9, rcx
    r9 = v4242;

    // 0x1424d33aa: or r9, rcx
    r9 = v4274;

    // 0x1424d33ad: mov r11, r9
    r11 = v4304;

    // 0x1424d33ec: imul rdi, rbx
    rdi = v4403;

    // 0x1424d3417: mov r11, rdi
    r11 = v4481;

    // 0x1424d3427: mov rcx, rdx
    rcx = v2909;

    // 0x1424d343a: imul rdi, rbx
    rdi = v4512;

    // 0x1424d343e: mov r9, qword ptr [rbp - 8]
    r9 = v2818;

    // 0x1424d3459: mov rax, rsi
    rax = v3269;

    // 0x1424d3477: add rsi, rcx
    rsi = v4568;

    // 0x1424d34ab: sub rcx, rdx
    rcx = v4645;

    // 0x1424d34be: add rsi, rdx
    rsi = v4671;

    // 0x1424d34c1: mov r9, rsi
    r9 = v4679;

    // 0x1424d34c8: mov r10, qword ptr [rbp - 0x88]
    r10 = v3020;

    // 0x1424d34cf: mov rdi, r10
    rdi = v4693;

    // 0x1424d34e0: mov rax, rdi
    rax = v4697;

    // 0x1424d34e6: mov rsi, rax
    rsi = v4708;

    // 0x1424d34e9: add r9, r8
    r9 = v4687;

    // 0x1424d34fb: mov rdx, r10
    rdx = v4693;

    // 0x1424d34fe: mov rax, r14
    rax = v4272;

    // 0x1424d3506: mov r9, r10
    r9 = v4693;

    // 0x1424d3529: add rax, rsi
    rax = v4713;

    // 0x1424d3538: mov r8, rax
    r8 = v4809;

    // 0x1424d353e: add r8, r8
    r8 = v4829;

    // 0x1424d3541: lea rcx, [rax + rsi]
    rcx = v4825;

    // 0x1424d3545: mov rdi, rcx
    rdi = v4844;

    // 0x1424d3548: sub rcx, r8
    rcx = v4844;

    // 0x1424d354e: mov r8, rax
    r8 = v4809;

    // 0x1424d3593: mov rcx, r8
    rcx = v4972;

    // 0x1424d359b: mov r8, r10
    r8 = v4693;

    // 0x1424d359e: mov r15, r10
    r15 = v4693;

    // 0x1424d35b2: mov rax, rcx
    rax = v4979;

    // 0x1424d35bc: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3259;

    // 0x1424d35c7: sub rax, rdx
    rax = v5021;

    // 0x1424d35ce: add rdx, rcx
    rdx = v4979;

    // 0x1424d35dc: mov r13, r11
    r13 = v5092;

    // 0x1424d35f1: add r13, rax
    r13 = v5105;

    // 0x1424d3606: add rdx, r13
    rdx = v5120;

    // 0x1424d3644: mov rcx, rdi
    rcx = v5167;

    // 0x1424d36ae: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5128;

    // 0x1424d36b9: mov r15, qword ptr [rbp - 0x88]
    r15 = v3020;

    // 0x1424d36c0: mov rax, r15
    rax = v5416;

    // 0x1424d36d8: mov rsi, rdi
    rsi = v5167;

    // 0x1424d370a: mov r8, qword ptr [rbp - 0x48]
    r8 = v4385;

    // 0x1424d370e: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4791;

    // 0x1424d3720: mov r9, qword ptr [rbp - 0x68]
    r9 = v4304;

    // 0x1424d3724: mov r10, qword ptr [rbp - 0x50]
    r10 = v4411;

    // 0x1424d376c: mov rcx, qword ptr [rbp - 8]
    rcx = v5054;

    // 0x1424d3778: add rcx, qword ptr [rbp - 0x10]
    rcx = v5073;

    // 0x1424d3780: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3048;

    // 0x1424d3784: lea ecx, [rdx + 0x53]
    rcx = t2;

    // 0x1424d3787: and ecx, 0x7ffffff
    rcx = t3;

    // 0x1424d378d: mov rax, rdx
    rax = v5727;

    // 0x1424d3790: mov rdi, rdx
    rdi = v5727;

    // 0x1424d3793: shr rax, 0x1b
    rax = t4;

    // 0x1424d379c: setb dl
    rdx = t5;

    // 0x1424d379f: add eax, edx
    rax = t6;

    // 0x1424d37a1: mov rsi, rax
    rsi = v5769;

    // 0x1424d37a4: shl rsi, 0x1b
    rsi = t7;

    // 0x1424d37a8: or rcx, rsi
    rcx = t8;

    // 0x1424d37ab: shr rdi, 0x36
    rdi = t9;

    // 0x1424d37b6: sete sil
    rsi = t10;

    // 0x1424d37ba: and esi, edx
    rsi = t11;

    // 0x1424d37bc: add esi, edi
    rsi = t12;

    // 0x1424d37c8: and rax, rcx
    rax = t13;

    // 0x1424d37cb: shl rsi, 0x36
    rsi = t14;

    // 0x1424d37cf: or rax, rsi
    rax = t15;

    // 0x1424d37d2: mov rcx, rax
    rcx = v5849;

    // 0x1424d37d9: mov al, byte ptr [rbp - 0x58]
    rax = t16;

    // 0x1424d37dc: or al, byte ptr [rbp - 0x38]
    rax = t16;

    // 0x1424d37e6: sub r9, rcx
    r9 = t17;

    // 0x1424d37f3: mov r8, qword ptr [rbp - 0x40]
    r8 = v2981;

    // 0x1424d37f7: mov rdi, r8
    rdi = v5890;

    // 0x1424d37fa: xor rdi, rdx
    rdi = t18;

    // 0x1424d37fd: imul rdi, rdx
    rdi = t19;

    // 0x1424d3801: mov rcx, rdi
    rcx = v5901;

    // 0x1424d3804: shr rcx, 0x3c
    rcx = t20;

    // 0x1424d3808: mov rsi, rdi
    rsi = v5901;

    // 0x1424d380b: shr rsi, 0x20
    rsi = t21;

    // 0x1424d380f: shr rsi, cl
    rsi = t22;

    // 0x1424d3815: imul r9, rcx
    r9 = v5880;

    // 0x1424d381d: xor rsi, rdi
    rsi = t23;

    // 0x1424d3820: imul rsi, rdx
    rsi = t24;

    // 0x1424d382e: mov rdi, r8
    rdi = v5890;

    // 0x1424d3831: mov rax, r8
    rax = v5890;

    // 0x1424d3834: xor rdi, rdx
    rdi = t25;

    // 0x1424d3837: imul rdi, rdx
    rdi = t26;

    // 0x1424d383b: mov rcx, rdi
    rcx = v5971;

    // 0x1424d383e: shr rcx, 0x3c
    rcx = t27;

    // 0x1424d3842: mov r8, rdi
    r8 = v5971;

    // 0x1424d3845: shr r8, 0x20
    r8 = t28;

    // 0x1424d3849: shr r8, cl
    r8 = t29;

    // 0x1424d384c: xor r8, rdi
    r8 = t30;

    // 0x1424d384f: imul r8, rdx
    r8 = t31;

    // 0x1424d3853: xor r8, rsi
    r8 = t32;

    // 0x1424d3860: add rdx, r8
    rdx = t33;

    // 0x1424d386d: mov r9, rax
    r9 = v5962;

    // 0x1424d3870: xor r9, r8
    r9 = t34;

    // 0x1424d3873: imul r9, r8
    r9 = t35;

    // 0x1424d3877: mov rcx, r9
    rcx = v6039;

    // 0x1424d387a: shr rcx, 0x3c
    rcx = t36;

    // 0x1424d387e: mov rdi, r9
    rdi = v6039;

    // 0x1424d3881: shr rdi, 0x20
    rdi = t37;

    // 0x1424d3885: shr rdi, cl
    rdi = t38;

    // 0x1424d3888: xor rdi, r9
    rdi = t39;

    // 0x1424d388b: imul rdi, r8
    rdi = t40;

    // 0x1424d388f: xor rdi, rsi
    rdi = t41;

    // 0x1424d389c: mov r9, rax
    r9 = v5962;

    // 0x1424d389f: xor r9, r8
    r9 = t42;

    // 0x1424d38a2: imul r9, r8
    r9 = t43;

    // 0x1424d38a6: mov rcx, r9
    rcx = v6097;

    // 0x1424d38a9: shr rcx, 0x3c
    rcx = t44;

    // 0x1424d38ad: mov r10, r9
    r10 = v6097;

    // 0x1424d38b0: shr r10, 0x20
    r10 = t45;

    // 0x1424d38b4: shr r10, cl
    r10 = t46;

    // 0x1424d38c1: xor rcx, rdi
    rcx = t47;

    // 0x1424d38c4: xor r10, r9
    r10 = t48;

    // 0x1424d38c7: imul r10, r8
    r10 = t49;

    // 0x1424d38cb: xor r10, rsi
    r10 = t50;

    // 0x1424d38d8: xor r8, r10
    r8 = t51;

    // 0x1424d38db: mov r14, qword ptr [rbp - 0x80]
    r14 = v3269;

    // 0x1424d38ec: or r8, rcx
    r8 = t52;

    // 0x1424d38ef: sete dil
    rdi = t53;

    // 0x1424d38fd: mov r9, rax
    r9 = v5962;

    // 0x1424d3900: xor r9, r8
    r9 = t54;

    // 0x1424d3903: imul r9, r8
    r9 = t55;

    // 0x1424d3907: mov rcx, r9
    rcx = v6207;

    // 0x1424d390a: shr rcx, 0x3c
    rcx = t56;

    // 0x1424d390e: mov r10, r9
    r10 = v6207;

    // 0x1424d3911: shr r10, 0x20
    r10 = t57;

    // 0x1424d3915: shr r10, cl
    r10 = t58;

    // 0x1424d3918: xor r10, r9
    r10 = t59;

    // 0x1424d391b: imul r10, r8
    r10 = t60;

    // 0x1424d391f: xor r10, rsi
    r10 = t61;

    // 0x1424d3934: sete cl
    rcx = t62;

    // 0x1424d3937: and ecx, edi
    rcx = t63;

    // 0x1424d3939: mov rbx, rcx
    rbx = v6269;

    // 0x1424d394a: mov r8, r15
    r8 = v5416;

    // 0x1424d394d: xor r8, rdi
    r8 = v6289;

    // 0x1424d3954: mov rcx, r8
    rcx = v6300;

    // 0x1424d395b: mov rsi, r8
    rsi = v6300;

    // 0x1424d396f: mov r10, r15
    r10 = v5416;

    // 0x1424d3972: mov rax, r15
    rax = v5416;

    // 0x1424d3975: xor r10, r9
    r10 = v6329;

    // 0x1424d397c: mov rcx, r10
    rcx = v6342;

    // 0x1424d3983: mov r11, r10
    r11 = v6342;

    // 0x1424d39b5: mov r9, r15
    r9 = v5416;

    // 0x1424d39b8: xor r9, rdi
    r9 = v6409;

    // 0x1424d39bf: mov rcx, r9
    rcx = v6420;

    // 0x1424d39c6: mov r10, r9
    r10 = v6420;

    // 0x1424d39e7: imul rdx, rbx
    rdx = t64;

    // 0x1424d39ee: mov r15, r14
    r15 = v6162;

    // 0x1424d39f1: mov r14, qword ptr [rbp - 0x30]
    r14 = v3575;

    // 0x1424d3a06: sub rdi, rdx
    rdi = t65;

    // 0x1424d3a1e: mov r10, rax
    r10 = v6333;

    // 0x1424d3a21: xor r10, r9
    r10 = v6527;

    // 0x1424d3a28: mov rcx, r10
    rcx = v6538;

    // 0x1424d3a2f: mov r11, r10
    r11 = v6538;

    // 0x1424d3a43: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3408;

    // 0x1424d3a47: mov r12, qword ptr [rbp - 0xc0]
    r12 = v4534;

    // 0x1424d3a59: mov r9, r14
    r9 = v6484;

    // 0x1424d3a80: mov r10, r8
    r10 = v6627;

    // 0x1424d3a91: mov r9, rax
    r9 = v6333;

    // 0x1424d3a94: xor r9, r8
    r9 = v6647;

    // 0x1424d3a9b: mov rcx, r9
    rcx = v6658;

    // 0x1424d3aa2: mov rbx, r9
    rbx = v6658;

    // 0x1424d3ab6: add rdi, rdx
    rdi = v6476;

    // 0x1424d3ab9: mov rcx, rbx
    rcx = v6698;

    // 0x1424d3abc: sub rcx, rdi
    rcx = t66;

    // 0x1424d3ac9: add r12, rcx
    r12 = t67;

    // 0x1424d3ad6: mov r9, qword ptr [rbp - 0x60]
    r9 = v3590;

    // 0x1424d3ada: mov r8, r9
    r8 = v6735;

    // 0x1424d3ae4: mov rcx, r8
    rcx = v6746;

    // 0x1424d3aeb: mov rdx, r8
    rdx = v6746;

    // 0x1424d3af2: shr rdx, cl
    rdx = v6761;

    // 0x1424d3af9: add r12, rdi
    r12 = v6705;

    // 0x1424d3b0d: mov rdi, r9
    rdi = v6735;

    // 0x1424d3b10: mov r8, r9
    r8 = v6735;

    // 0x1424d3b1a: mov rcx, rdi
    rcx = v6811;

    // 0x1424d3b21: mov r9, rdi
    r9 = v6811;

    // 0x1424d3b35: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2878;

    // 0x1424d3b3c: mov r11, r12
    r11 = v6779;

    // 0x1424d3b3f: neg r11
    r11 = t68;

    // 0x1424d3b4c: sub r10, r12
    r10 = t69;

    // 0x1424d3b7c: mov r9, r8
    r9 = v6802;

    // 0x1424d3b86: mov rcx, r9
    rcx = v6943;

    // 0x1424d3b8d: mov r14, r9
    r14 = v6943;

    // 0x1424d3bbe: mov r14, r8
    r14 = v6802;

    // 0x1424d3bc8: mov rcx, r14
    rcx = v7020;

    // 0x1424d3bcf: mov r15, r14
    r15 = v7020;

    // 0x1424d3be3: mov rax, qword ptr [rbp - 0xc8]
    rax = v4715;

    // 0x1424d3bea: mov r13, qword ptr [rbp - 8]
    r13 = v5708;

    // 0x1424d3bf2: mov rax, qword ptr [rbp - 0x50]
    rax = v5849;

    // 0x1424d3bf6: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5932;

    // 0x1424d3c31: mov rcx, r8
    rcx = v7122;

    // 0x1424d3c38: mov r14, r8
    r14 = v7122;

    // 0x1424d3c56: mov rax, r11
    rax = v6864;

    // 0x1424d3c59: sub rax, r10
    rax = v7194;

    // 0x1424d3c69: add rdx, rax
    rdx = t70;

    // 0x1424d3c70: sub r11, r10
    r11 = v6864;

    // 0x1424d3c73: sub r11, rdx
    r11 = v7226;

    // 0x1424d3c80: add rsi, r11
    rsi = t71;

    // 0x1424d3c8d: mov r8, qword ptr [rbp - 0x40]
    r8 = v2981;

    // 0x1424d3c91: mov rdi, r8
    rdi = v7254;

    // 0x1424d3c94: xor rdi, rax
    rdi = t72;

    // 0x1424d3c97: imul rdi, rax
    rdi = t73;

    // 0x1424d3c9b: mov rcx, rdi
    rcx = v7265;

    // 0x1424d3c9e: shr rcx, 0x3c
    rcx = t74;

    // 0x1424d3ca2: mov r11, rdi
    r11 = v7265;

    // 0x1424d3ca5: shr r11, 0x20
    r11 = t75;

    // 0x1424d3ca9: shr r11, cl
    r11 = t76;

    // 0x1424d3cac: xor r11, rdi
    r11 = t77;

    // 0x1424d3cb9: mov r15, r8
    r15 = v7254;

    // 0x1424d3cbc: xor r15, r9
    r15 = t78;

    // 0x1424d3cbf: imul r15, r9
    r15 = t79;

    // 0x1424d3cc3: mov rcx, r15
    rcx = v7312;

    // 0x1424d3cc6: shr rcx, 0x3c
    rcx = t80;

    // 0x1424d3cca: mov rdi, r15
    rdi = v7312;

    // 0x1424d3ccd: shr rdi, 0x20
    rdi = t81;

    // 0x1424d3cd1: shr rdi, cl
    rdi = t82;

    // 0x1424d3cd4: imul r11, rax
    r11 = t83;

    // 0x1424d3cd8: xor rdi, r15
    rdi = t84;

    // 0x1424d3cdb: imul rdi, r9
    rdi = t85;

    // 0x1424d3cdf: xor rdi, r11
    rdi = t86;

    // 0x1424d3cec: mov r9, r8
    r9 = v7254;

    // 0x1424d3cef: xor r9, rax
    r9 = t87;

    // 0x1424d3cf2: imul r9, rax
    r9 = t88;

    // 0x1424d3cf6: mov rcx, r9
    rcx = v7374;

    // 0x1424d3cf9: shr rcx, 0x3c
    rcx = t89;

    // 0x1424d3cfd: mov r15, r9
    r15 = v7374;

    // 0x1424d3d00: shr r15, 0x20
    r15 = t90;

    // 0x1424d3d04: shr r15, cl
    r15 = t91;

    // 0x1424d3d11: xor rcx, rdi
    rcx = t92;

    // 0x1424d3d14: xor r15, r9
    r15 = t93;

    // 0x1424d3d17: imul r15, rax
    r15 = t94;

    // 0x1424d3d1b: xor r15, r11
    r15 = t95;

    // 0x1424d3d28: xor rax, r15
    rax = t96;

    // 0x1424d3d2b: or rax, rcx
    rax = t97;

    // 0x1424d3d38: mov r9, r8
    r9 = v7254;

    // 0x1424d3d3b: xor r9, rdi
    r9 = t98;

    // 0x1424d3d3e: imul r9, rdi
    r9 = t99;

    // 0x1424d3d42: mov rcx, r9
    rcx = v7457;

    // 0x1424d3d45: shr rcx, 0x3c
    rcx = t100;

    // 0x1424d3d49: mov r15, r9
    r15 = v7457;

    // 0x1424d3d4c: shr r15, 0x20
    r15 = t101;

    // 0x1424d3d50: shr r15, cl
    r15 = t102;

    // 0x1424d3d53: xor r15, r9
    r15 = t103;

    // 0x1424d3d56: imul r15, rdi
    r15 = t104;

    // 0x1424d3d5a: xor r15, r11
    r15 = t105;

    // 0x1424d3d67: xor rcx, r15
    rcx = t106;

    // 0x1424d3d6a: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3269;

    // 0x1424d3d6e: mov r9, qword ptr [rbp - 0x18]
    r9 = v2848;

    // 0x1424d3d84: or rcx, rax
    rcx = t107;

    // 0x1424d3d87: sete r13b
    r13 = t108;

    // 0x1424d3d98: mov r9, r8
    r9 = v7254;

    // 0x1424d3d9b: xor r9, rdi
    r9 = t109;

    // 0x1424d3d9e: imul r9, rdi
    r9 = t110;

    // 0x1424d3da2: mov rcx, r9
    rcx = v7575;

    // 0x1424d3da5: shr rcx, 0x3c
    rcx = t111;

    // 0x1424d3da9: mov rax, r9
    rax = v7575;

    // 0x1424d3dac: shr rax, 0x20
    rax = t112;

    // 0x1424d3db0: shr rax, cl
    rax = t113;

    // 0x1424d3db3: xor rax, r9
    rax = t114;

    // 0x1424d3db6: imul rax, rdi
    rax = t115;

    // 0x1424d3dba: xor rax, r11
    rax = t116;

    // 0x1424d3dbd: mov rcx, rax
    rcx = v7615;

    // 0x1424d3dc0: sub rcx, r12
    rcx = t117;

    // 0x1424d3dc3: sub rcx, r10
    rcx = v7624;

    // 0x1424d3dc6: sub rcx, rsi
    rcx = v7632;

    // 0x1424d3dc9: sub rcx, rdx
    rcx = v7640;

    // 0x1424d3dd6: add rdi, rcx
    rdi = t118;

    // 0x1424d3dd9: add r12, qword ptr [rbp - 0x98]
    r12 = t119;

    // 0x1424d3de0: add r12, r10
    r12 = v7666;

    // 0x1424d3de3: add r12, rdx
    r12 = v7674;

    // 0x1424d3de6: add r12, rsi
    r12 = v7682;

    // 0x1424d3df3: add rcx, r12
    rcx = t120;

    // 0x1424d3dfa: add rcx, rdi
    rcx = v7700;

    // 0x1424d3e0b: mov r12, qword ptr [rbp - 0x78]
    r12 = v2805;

    // 0x1424d3e0f: imul rsi, r12
    rsi = t121;

    // 0x1424d3e13: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4034;

    // 0x1424d3e1a: sub r12, rdx
    r12 = v7733;

    // 0x1424d3e1d: mov rcx, r12
    rcx = v7741;

    // 0x1424d3e20: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6269;

    // 0x1424d3e24: imul rcx, rdi
    rcx = t122;

    // 0x1424d3e28: add rdx, rcx
    rdx = v7753;

    // 0x1424d3e32: mov r8, qword ptr [rbp - 0x20]
    r8 = v6486;

    // 0x1424d3e36: mov r9, qword ptr [rbp - 0x28]
    r9 = v6627;

    // 0x1424d3e3a: or r8, r9
    r8 = v7778;

    // 0x1424d3e3d: sub rsi, rdx
    rsi = t123;

    // 0x1424d3e48: mov r10, r8
    r10 = v7780;

    // 0x1424d3e4b: add rcx, rsi
    rcx = v7753;

    // 0x1424d3e4e: sub r12, rcx
    r12 = t124;

    // 0x1424d3e6c: sub r8, rcx
    r8 = v7842;

    // 0x1424d3e6f: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6882;

    // 0x1424d3e77: add r8, rcx
    r8 = v7838;

    // 0x1424d3e7a: sub r14, r8
    r14 = v7187;

    // 0x1424d3e8a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7158;

    // 0x1424d3e96: sub rax, r8
    rax = v7615;

    // 0x1424d3e99: sub rax, r9
    rax = v7901;

    // 0x1424d3ea6: add r9, rax
    r9 = t125;

    // 0x1424d3ea9: mov rbx, r9
    rbx = v7919;

    // 0x1424d3eb6: imul r15, rdi
    r15 = t126;

    // 0x1424d3ec4: add rax, r15
    rax = t127;

    // 0x1424d3ecf: mov r11, r10
    r11 = v7810;

    // 0x1424d3ed2: sub r15, rax
    r15 = v7931;

    // 0x1424d3edf: add r10, r15
    r10 = t128;

    // 0x1424d3ee6: sub r15, r10
    r15 = v7962;

    // 0x1424d3ef3: add r14, r15
    r14 = t129;

    // 0x1424d3efa: mov rdi, rcx
    rdi = v7884;

    // 0x1424d3efd: sub r15, r14
    r15 = v7984;

    // 0x1424d3f0a: add r9, r15
    r9 = t130;

    // 0x1424d3f0d: mov rcx, qword ptr [rbp - 8]
    rcx = v7524;

    // 0x1424d3f15: sub r15, r9
    r15 = v8008;

    // 0x1424d3f22: add rax, r15
    rax = t131;

    // 0x1424d3f25: mov r15, rcx
    r15 = v8026;

    // 0x1424d3f28: or r15, rsi
    r15 = v7852;

    // 0x1424d3f2b: or r15, r13
    r15 = v7557;

    // 0x1424d3f3e: or r13, rcx
    r13 = v8026;

    // 0x1424d3f41: mov rax, qword ptr [rbp - 0xe8]
    rax = v3280;

    // 0x1424d3f48: mov rdx, qword ptr [rbp - 0x90]
    rdx = v7757;

    // 0x1424d3f4f: sub rax, rdx
    rax = t132;

    // 0x1424d3f52: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3033;

    // 0x1424d3f59: sub rcx, rdx
    rcx = t133;

    // 0x1424d3f5c: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7795;

    // 0x1424d3f60: add rdx, rbx
    rdx = v8105;

    // 0x1424d3f63: sub rax, rbx
    rax = v8107;

    // 0x1424d3f66: sub rcx, rbx
    rcx = v8117;

    // 0x1424d3f6d: add rdx, rax
    rdx = v8127;

    // 0x1424d3f70: sub r12, rax
    r12 = v7820;

    // 0x1424d3f73: sub rcx, rax
    rcx = v8143;

    // 0x1424d3f7a: add rdx, r12
    rdx = v8155;

    // 0x1424d3f7d: sub rcx, r12
    rcx = v8171;

    // 0x1424d3f84: add rcx, rdx
    rcx = v8183;

    // 0x1424d3f87: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2673;

    // 0x1424d3f8e: mov rax, qword ptr [rbp - 0x18]
    rax = v7712;

    // 0x1424d3fa5: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3269;

    // 0x1424d3fac: mov rcx, qword ptr [rbp - 0x108]
    rcx = v2937;

    // 0x1424d3fb3: sub rcx, rax
    rcx = t134;

    // 0x1424d3fc0: add rdx, rcx
    rdx = t135;

    // 0x1424d3fd0: mov rax, r11
    rax = v7960;

    // 0x1424d3fd3: or rax, qword ptr [rbp - 0x10]
    rax = v6269;

    // 0x1424d3fd7: or r15, rax
    r15 = v8280;

    // 0x1424d3fda: or r15, rdi
    r15 = v8287;

    // 0x1424d3fdd: mov r11, rdi
    r11 = v8006;

    // 0x1424d3fe0: imul rdx, r15
    rdx = t136;

    // 0x1424d3fe4: add rsi, rdx
    rsi = t137;

    // 0x1424d3ff9: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3007;

    // 0x1424d4000: sub rcx, rsi
    rcx = t138;

    // 0x1424d400d: add rdx, rcx
    rdx = t139;

    // 0x1424d4010: imul rdx, r15
    rdx = t140;

    // 0x1424d4021: add r15, rdx
    r15 = v8355;

    // 0x1424d402c: mov r15, qword ptr [rbp - 0x88]
    r15 = v3020;

    // 0x1424d4033: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4979;

    // 0x1424d403d: mov rsi, r15
    rsi = v8392;

    // 0x1424d4040: imul rsi, rax
    rsi = t141;

    // 0x1424d4044: add rdx, rsi
    rdx = t142;

    // 0x1424d4047: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5021;

    // 0x1424d404b: sub rcx, rsi
    rcx = t143;

    // 0x1424d404e: sub r15, rsi
    r15 = t144;

    // 0x1424d405b: add rsi, rcx
    rsi = t145;

    // 0x1424d405e: add rcx, qword ptr [rbp - 0x68]
    rcx = t146;

    // 0x1424d4062: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6882;

    // 0x1424d406a: add rdx, rsi
    rdx = v8406;

    // 0x1424d406d: sub r15, rsi
    r15 = v8424;

    // 0x1424d4070: sub rcx, rsi
    rcx = v8442;

    // 0x1424d4077: add rdx, r15
    rdx = v8456;

    // 0x1424d407a: sub rcx, r15
    rcx = v8472;

    // 0x1424d4081: add rcx, rdx
    rcx = v8484;

    // 0x1424d4096: mov r15, qword ptr [rbp - 0x110]
    r15 = v3061;

    // 0x1424d409d: imul rsi, r15
    rsi = t147;

    // 0x1424d40a1: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4242;

    // 0x1424d40a8: sub r15, rcx
    r15 = v8525;

    // 0x1424d40ab: imul rax, r15
    rax = t148;

    // 0x1424d40af: add rcx, rax
    rcx = v8541;

    // 0x1424d40b2: sub rsi, rcx
    rsi = t149;

    // 0x1424d40b9: add rax, rsi
    rax = v8541;

    // 0x1424d40bc: sub r15, rax
    r15 = t150;

    // 0x1424d40d0: sub rax, rcx
    rax = t151;

    // 0x1424d40d3: lea rbx, [rcx + rsi]
    rbx = v8545;

    // 0x1424d40d7: sub rax, rsi
    rax = v8594;

    // 0x1424d40da: add rbx, r15
    rbx = v8602;

    // 0x1424d40dd: sub rax, r15
    rax = v8604;

    // 0x1424d40ea: add rsi, rax
    rsi = t152;

    // 0x1424d40f1: add rsi, rbx
    rsi = v8612;

    // 0x1424d40fc: add r8, qword ptr [rbp - 0x98]
    r8 = v2792;

    // 0x1424d4103: add r8, qword ptr [rbp - 0x40]
    r8 = v8661;

    // 0x1424d4114: add rax, qword ptr [rbp - 0x60]
    rax = v8679;

    // 0x1424d412a: imul rax, qword ptr [rbp - 0x10]
    rax = t153;

    // 0x1424d412f: add rax, qword ptr [rbp - 0xf8]
    rax = t154;

    // 0x1424d4136: add rax, qword ptr [rbp - 0x28]
    rax = v8712;

    // 0x1424d413a: add rax, r10
    rax = v8720;

    // 0x1424d413d: add rax, r14
    rax = v8728;

    // 0x1424d4140: add rax, r9
    rax = v8736;

    // 0x1424d4143: add rax, qword ptr [rbp - 0x78]
    rax = v8744;

    // 0x1424d4151: add rcx, rax
    rcx = t155;

    // 0x1424d4154: add rcx, qword ptr [rbp - 0x18]
    rcx = t156;

    // 0x1424d415f: pop rbp
    rbp = v2057;

    // 0x140406811: mov rsp, r12
    rsp = v8211;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8203;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8307;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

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
    r9 = v8369;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8504;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8642;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140406821: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t157;
    *(uint8_t*)0x7fff001fee4e = t158;
    *(uint8_t*)0x7fff001fee4d = t159;
    *(uint8_t*)0x7fff001fee4c = t160;
    *(uint8_t*)0x7fff001fee4b = t161;
    *(uint8_t*)0x7fff001fee4a = t162;
    *(uint8_t*)0x7fff001fee49 = t163;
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
    *(uint8_t*)0x7fff001fee77 = t164;
    *(uint8_t*)0x7fff001fee76 = t165;
    *(uint8_t*)0x7fff001fee75 = t166;
    *(uint8_t*)0x7fff001fee74 = t167;
    *(uint8_t*)0x7fff001fee73 = t168;
    *(uint8_t*)0x7fff001fee72 = t169;
    *(uint8_t*)0x7fff001fee71 = t170;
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
    *(uint8_t*)0x7fff001fee97 = t171;
    *(uint8_t*)0x7fff001fee96 = t172;
    *(uint8_t*)0x7fff001fee95 = t173;
    *(uint8_t*)0x7fff001fee94 = t174;
    *(uint8_t*)0x7fff001fee93 = t175;
    *(uint8_t*)0x7fff001fee92 = t176;
    *(uint8_t*)0x7fff001fee91 = t177;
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
    *(uint8_t*)0x7fff001feecf = t178;
    *(uint8_t*)0x7fff001feece = t179;
    *(uint8_t*)0x7fff001feecd = t180;
    *(uint8_t*)0x7fff001feecc = t181;
    *(uint8_t*)0x7fff001feecb = t182;
    *(uint8_t*)0x7fff001feeca = t183;
    *(uint8_t*)0x7fff001feec9 = t184;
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
    *(uint8_t*)0x7fff001fee27 = t185;
    *(uint8_t*)0x7fff001fee26 = t186;
    *(uint8_t*)0x7fff001fee25 = t187;
    *(uint8_t*)0x7fff001fee24 = t188;
    *(uint8_t*)0x7fff001fee23 = t189;
    *(uint8_t*)0x7fff001fee22 = t190;
    *(uint8_t*)0x7fff001fee21 = t191;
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
    *(uint8_t*)0x7fff001fef2f = t192;
    *(uint8_t*)0x7fff001fef2e = t193;
    *(uint8_t*)0x7fff001fef2d = t194;
    *(uint8_t*)0x7fff001fef2c = t195;
    *(uint8_t*)0x7fff001fef2b = t196;
    *(uint8_t*)0x7fff001fef2a = t197;
    *(uint8_t*)0x7fff001fef29 = t198;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t199;
    *(uint8_t*)0x7fff001fef3e = t200;
    *(uint8_t*)0x7fff001fef3d = t201;
    *(uint8_t*)0x7fff001fef3c = t202;
    *(uint8_t*)0x7fff001fef3b = t203;
    *(uint8_t*)0x7fff001fef3a = t204;
    *(uint8_t*)0x7fff001fef39 = t205;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t206;
    *(uint8_t*)0x7fff001fef46 = t207;
    *(uint8_t*)0x7fff001fef45 = t208;
    *(uint8_t*)0x7fff001fef44 = t209;
    *(uint8_t*)0x7fff001fef43 = t210;
    *(uint8_t*)0x7fff001fef42 = t211;
    *(uint8_t*)0x7fff001fef41 = t212;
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
    *(uint8_t*)0x7fff001fef67 = t213;
    *(uint8_t*)0x7fff001fef66 = t214;
    *(uint8_t*)0x7fff001fef65 = t215;
    *(uint8_t*)0x7fff001fef64 = t216;
    *(uint8_t*)0x7fff001fef63 = t217;
    *(uint8_t*)0x7fff001fef62 = t218;
    *(uint8_t*)0x7fff001fef61 = t219;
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
    *(uint8_t*)0x7fff001fef97 = t220;
    *(uint8_t*)0x7fff001fef96 = t221;
    *(uint8_t*)0x7fff001fef95 = t222;
    *(uint8_t*)0x7fff001fef94 = t223;
    *(uint8_t*)0x7fff001fef93 = t224;
    *(uint8_t*)0x7fff001fef92 = t225;
    *(uint8_t*)0x7fff001fef91 = t226;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t227;
    *(uint8_t*)0x7fff001fef9e = t228;
    *(uint8_t*)0x7fff001fef9d = t229;
    *(uint8_t*)0x7fff001fef9c = t230;
    *(uint8_t*)0x7fff001fef9b = t231;
    *(uint8_t*)0x7fff001fef9a = t232;
    *(uint8_t*)0x7fff001fef99 = t233;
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
    *(uint8_t*)0x7fff001fefb7 = t234;
    *(uint8_t*)0x7fff001fefb6 = t235;
    *(uint8_t*)0x7fff001fefb5 = t236;
    *(uint8_t*)0x7fff001fefb4 = t237;
    *(uint8_t*)0x7fff001fefb3 = t238;
    *(uint8_t*)0x7fff001fefb2 = t239;
    *(uint8_t*)0x7fff001fefb1 = t240;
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

    // 0x140449d1e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400a78da: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400a78eb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1424d2e7e: push rbp
    *(uint8_t*)0x7fff001fee37 = t213;
    *(uint8_t*)0x7fff001fee36 = t214;
    *(uint8_t*)0x7fff001fee35 = t215;
    *(uint8_t*)0x7fff001fee34 = t216;
    *(uint8_t*)0x7fff001fee33 = t217;
    *(uint8_t*)0x7fff001fee32 = t218;
    *(uint8_t*)0x7fff001fee31 = t219;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1424d2e8d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xc0;
    *(uint8_t*)0x7fff001fed9e = 0x4;
    *(uint8_t*)0x7fff001fed9d = 0xaf;
    *(uint8_t*)0x7fff001fed9c = 0x1f;
    *(uint8_t*)0x7fff001fed9b = 0xde;
    *(uint8_t*)0x7fff001fed9a = 0x7e;
    *(uint8_t*)0x7fff001fed99 = 0x19;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x1424d2e99: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t241;
    *(uint8_t*)0x7fff001fedbe = t242;
    *(uint8_t*)0x7fff001fedbd = t243;
    *(uint8_t*)0x7fff001fedbc = t244;
    *(uint8_t*)0x7fff001fedbb = t245;
    *(uint8_t*)0x7fff001fedba = t246;
    *(uint8_t*)0x7fff001fedb9 = t247;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x1424d2ec6: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x22cd94ed4d77d84c;

    // 0x1424d2ecc: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2848;

    // 0x1424d2edc: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x81387717dc0dfb1e;

    // 0x1424d2ee3: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2878;

    // 0x1424d2ef1: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x81387717dc0dfb1d;

    // 0x1424d2f1f: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t248;
    *(uint8_t*)0x7fff001fed2e = t249;
    *(uint8_t*)0x7fff001fed2d = t250;
    *(uint8_t*)0x7fff001fed2c = t251;
    *(uint8_t*)0x7fff001fed2b = t252;
    *(uint8_t*)0x7fff001fed2a = t253;
    *(uint8_t*)0x7fff001fed29 = t254;
    *(uint64_t*)0x7fff001fed28 = v2937;

    // 0x1424d2f40: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t255;
    *(uint8_t*)0x7fff001fedf6 = t256;
    *(uint8_t*)0x7fff001fedf5 = t257;
    *(uint8_t*)0x7fff001fedf4 = t258;
    *(uint8_t*)0x7fff001fedf3 = t259;
    *(uint8_t*)0x7fff001fedf2 = t260;
    *(uint8_t*)0x7fff001fedf1 = t261;
    *(uint64_t*)0x7fff001fedf0 = v2981;

    // 0x1424d2f4c: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v2994;

    // 0x1424d2f5b: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t262;
    *(uint8_t*)0x7fff001fed36 = t263;
    *(uint8_t*)0x7fff001fed35 = t264;
    *(uint8_t*)0x7fff001fed34 = t265;
    *(uint8_t*)0x7fff001fed33 = t266;
    *(uint8_t*)0x7fff001fed32 = t267;
    *(uint8_t*)0x7fff001fed31 = t268;
    *(uint64_t*)0x7fff001fed30 = v3007;

    // 0x1424d2f6a: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3020;

    // 0x1424d2f79: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t269;
    *(uint8_t*)0x7fff001fed46 = t270;
    *(uint8_t*)0x7fff001fed45 = t271;
    *(uint8_t*)0x7fff001fed44 = t272;
    *(uint8_t*)0x7fff001fed43 = t273;
    *(uint8_t*)0x7fff001fed42 = t274;
    *(uint8_t*)0x7fff001fed41 = t275;
    *(uint64_t*)0x7fff001fed40 = v3033;

    // 0x1424d2f90: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t276;
    *(uint8_t*)0x7fff001fee16 = t277;
    *(uint8_t*)0x7fff001fee15 = t278;
    *(uint8_t*)0x7fff001fee14 = t279;
    *(uint8_t*)0x7fff001fee13 = t280;
    *(uint8_t*)0x7fff001fee12 = t281;
    *(uint8_t*)0x7fff001fee11 = t282;
    *(uint64_t*)0x7fff001fee10 = v3048;

    // 0x1424d2f9c: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t283;
    *(uint8_t*)0x7fff001fed26 = t284;
    *(uint8_t*)0x7fff001fed25 = t285;
    *(uint8_t*)0x7fff001fed24 = t286;
    *(uint8_t*)0x7fff001fed23 = t287;
    *(uint8_t*)0x7fff001fed22 = t288;
    *(uint8_t*)0x7fff001fed21 = t289;
    *(uint64_t*)0x7fff001fed20 = v3061;

    // 0x1424d2fad: mov qword ptr [r8 + rcx], rdi
    *(uint64_t*)0x7fff001fed90 = v3046;

    // 0x1424d2fe5: mov dword ptr [rdi + rcx], r11d
    *(uint8_t*)0x7fff001fed93 = t266;
    *(uint8_t*)0x7fff001fed92 = t267;
    *(uint8_t*)0x7fff001fed91 = t268;
    *(uint32_t*)0x7fff001fed90 = t290;

    // 0x1424d302f: mov word ptr [r8 + rcx], di
    *(uint16_t*)0x7fff001fed90 = 0x38fe;

    // 0x1424d3081: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xc;
    *(uint8_t*)0x7fff001fed4e = 0x3f;
    *(uint8_t*)0x7fff001fed4d = 0xff;
    *(uint8_t*)0x7fff001fed4c = 0xd5;
    *(uint8_t*)0x7fff001fed4b = 0xd8;
    *(uint8_t*)0x7fff001fed4a = 0x27;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3280;

    // 0x1424d308c: mov qword ptr [r8 + r11], rax
    *(uint64_t*)0x7fff001fed90 = v3280;

    // 0x1424d3093: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3259;

    // 0x1424d30ba: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v3178;

    // 0x1424d30e8: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3408;

    // 0x1424d3113: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v2818;

    // 0x1424d3127: mov qword ptr [r8 + rdi], r11
    *(uint64_t*)0x7fff001fed90 = v3416;

    // 0x1424d3135: mov qword ptr [r11 + r10], rbx
    *(uint64_t*)0x7fff001fed90 = v3314;

    // 0x1424d3162: cmp rsi, rbx
    *(bytes<0>*)<sym> = 0x9cb8c35709075e49;

    // 0x1424d3176: cmp rsi, rbx
    *(bytes<0>*)<sym> = 0x9cb8c35709075e4a;

    // 0x1424d3180: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v3575;

    // 0x1424d3188: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v3590;

    // 0x1424d3201: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x1424d3220: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0xfffea5dc;

    // 0x1424d322a: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0xadb2;

    // 0x1424d3262: mov dword ptr [r8 + r10], ebx
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint8_t*)0x7fff001ff078 = 0x0;
    *(uint32_t*)0x7fff001ff078 = 0x0;

    // 0x1424d32d6: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v4034;

    // 0x1424d32f5: cmp r9, 4
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d337f: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4242;

    // 0x1424d339e: cmp rcx, 4
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d33b0: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v4304;

    // 0x1424d33e5: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1;
    *(uint8_t*)0x7fff001fede9 = 0xa1;
    *(uint64_t*)0x7fff001fede8 = v4385;

    // 0x1424d33f0: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v4411;

    // 0x1424d3405: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x1864;

    // 0x1424d340d: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x10c36;

    // 0x1424d3448: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0xb5;
    *(uint8_t*)0x7fff001fed76 = 0x22;
    *(uint8_t*)0x7fff001fed75 = 0x74;
    *(uint8_t*)0x7fff001fed74 = 0x2f;
    *(uint8_t*)0x7fff001fed73 = 0x93;
    *(uint8_t*)0x7fff001fed72 = 0x34;
    *(uint8_t*)0x7fff001fed71 = 0xe8;
    *(uint64_t*)0x7fff001fed70 = v4534;

    // 0x1424d345c: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x1b;
    *(uint8_t*)0x7fff001fedb6 = 0xdd;
    *(uint8_t*)0x7fff001fedb5 = 0x10;
    *(uint8_t*)0x7fff001fedb4 = 0xa4;
    *(uint8_t*)0x7fff001fedb3 = 0x22;
    *(uint8_t*)0x7fff001fedb2 = 0xab;
    *(uint8_t*)0x7fff001fedb1 = 0x1a;
    *(uint64_t*)0x7fff001fedb0 = v3269;

    // 0x1424d34ec: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x34;
    *(uint8_t*)0x7fff001fed6e = 0x15;
    *(uint8_t*)0x7fff001fed6d = 0x59;
    *(uint8_t*)0x7fff001fed6c = 0xe6;
    *(uint8_t*)0x7fff001fed6b = 0xed;
    *(uint8_t*)0x7fff001fed6a = 0xe;
    *(uint8_t*)0x7fff001fed69 = 0x4c;
    *(uint64_t*)0x7fff001fed68 = v4715;

    // 0x1424d3522: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0xdb;
    *(uint8_t*)0x7fff001fed7a = 0x78;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4791;

    // 0x1424d3573: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d357b: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d35ab: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x94;
    *(uint8_t*)0x7fff001fed66 = 0xbc;
    *(uint8_t*)0x7fff001fed65 = 0xfb;
    *(uint8_t*)0x7fff001fed64 = 0xc1;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1c;
    *(uint8_t*)0x7fff001fed61 = 0x72;
    *(uint64_t*)0x7fff001fed60 = v4979;

    // 0x1424d35b8: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x6b;
    *(uint8_t*)0x7fff001fedc6 = 0x43;
    *(uint8_t*)0x7fff001fedc5 = 0x4;
    *(uint8_t*)0x7fff001fedc4 = 0x3e;
    *(uint8_t*)0x7fff001fedc3 = 0xff;
    *(uint8_t*)0x7fff001fedc2 = 0xe3;
    *(uint8_t*)0x7fff001fedc1 = 0x8d;
    *(uint64_t*)0x7fff001fedc0 = v5021;

    // 0x1424d35ca: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5054;

    // 0x1424d35d1: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5073;

    // 0x1424d35ea: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5105;

    // 0x1424d35fb: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5128;

    // 0x1424d3657: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d3661: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d3689: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d3691: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d36e1: cmp qword ptr [rbp - 0xb0], r13
    *(bytes<0>*)<sym> = v5105;

    // 0x1424d36eb: cmp rdi, r13
    *(bytes<0>*)<sym> = v5167;

    // 0x1424d3707: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d3728: mov dword ptr [r10 + r9], r8d
    *(uint32_t*)0x7fff001fed90 = 0x8103a184;

    // 0x1424d3734: test edx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d3768: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xd2;
    *(uint8_t*)0x7fff001fedce = 0x39;
    *(uint8_t*)0x7fff001fedcd = 0x8a;
    *(uint8_t*)0x7fff001fedcc = 0x20;
    *(uint8_t*)0x7fff001fedcb = 0xef;
    *(uint8_t*)0x7fff001fedca = 0x73;
    *(uint8_t*)0x7fff001fedc9 = 0xa1;
    *(uint64_t*)0x7fff001fedc8 = v5676;

    // 0x1424d377c: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5708;

    // 0x1424d3784: lea ecx, [rdx + 0x53]
    *(bytes<0>*)<sym> = t291;

    // 0x1424d3787: and ecx, 0x7ffffff
    *(bytes<0>*)<sym> = t292;

    // 0x1424d3799: cmp ecx, 0x53
    *(bytes<0>*)<sym> = t293;

    // 0x1424d379f: add eax, edx
    *(bytes<0>*)<sym> = t294;

    // 0x1424d37b1: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = t295;

    // 0x1424d37ba: and esi, edx
    *(bytes<0>*)<sym> = t296;

    // 0x1424d37bc: add esi, edi
    *(bytes<0>*)<sym> = t297;

    // 0x1424d37d5: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t298;
    *(uint8_t*)0x7fff001fede6 = t299;
    *(uint8_t*)0x7fff001fede5 = t300;
    *(uint8_t*)0x7fff001fede4 = t301;
    *(uint8_t*)0x7fff001fede3 = t302;
    *(uint8_t*)0x7fff001fede2 = t303;
    *(uint8_t*)0x7fff001fede1 = t304;
    *(uint64_t*)0x7fff001fede0 = v5849;

    // 0x1424d3819: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t305;
    *(uint8_t*)0x7fff001fedde = t306;
    *(uint8_t*)0x7fff001feddd = t307;
    *(uint8_t*)0x7fff001feddc = t308;
    *(uint8_t*)0x7fff001feddb = t309;
    *(uint8_t*)0x7fff001fedda = t310;
    *(uint8_t*)0x7fff001fedd9 = t311;
    *(uint64_t*)0x7fff001fedd8 = v5932;

    // 0x1424d392c: cmp r10, rcx
    *(bytes<0>*)<sym> = t312;

    // 0x1424d3937: and ecx, edi
    *(bytes<0>*)<sym> = t313;

    // 0x1424d393c: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t314;
    *(uint8_t*)0x7fff001fee26 = t315;
    *(uint8_t*)0x7fff001fee25 = t316;
    *(uint8_t*)0x7fff001fee24 = t317;
    *(uint8_t*)0x7fff001fee23 = t318;
    *(uint8_t*)0x7fff001fee22 = t319;
    *(uint8_t*)0x7fff001fee21 = t320;
    *(uint64_t*)0x7fff001fee20 = v6269;

    // 0x1424d39f8: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v6486;

    // 0x1424d3a4e: mov qword ptr [rcx + r12], rbx
    *(uint8_t*)0x7fff001fed97 = 0x8c;
    *(uint8_t*)0x7fff001fed96 = 0xc0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x13;
    *(uint8_t*)0x7fff001fed93 = 0xa0;
    *(uint8_t*)0x7fff001fed92 = 0xc4;
    *(uint8_t*)0x7fff001fed91 = 0xbe;
    *(uint64_t*)0x7fff001fed90 = v6569;

    // 0x1424d3a6c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3707cb256bde8c43;

    // 0x1424d3a83: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v6627;

    // 0x1424d3b52: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6882;

    // 0x1424d3b69: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4f5600b17851690c;

    // 0x1424d3bad: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8b7062274c98b5cd;

    // 0x1424d3bee: mov qword ptr [rcx + rax], r13
    *(uint8_t*)0x7fff001ff00f = 0x94;
    *(uint8_t*)0x7fff001ff00e = 0xbc;
    *(uint8_t*)0x7fff001ff00d = 0xfb;
    *(uint8_t*)0x7fff001ff00c = 0xc1;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x72;
    *(uint64_t*)0x7fff001ff008 = v7053;

    // 0x1424d3c19: cmp r15, rax
    *(bytes<0>*)<sym> = 0x97e3d5b432203f65;

    // 0x1424d3c48: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7158;

    // 0x1424d3d79: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7524;

    // 0x1424d3dfd: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t321;
    *(uint8_t*)0x7fff001fee1e = t322;
    *(uint8_t*)0x7fff001fee1d = t323;
    *(uint8_t*)0x7fff001fee1c = t324;
    *(uint8_t*)0x7fff001fee1b = t325;
    *(uint8_t*)0x7fff001fee1a = t326;
    *(uint8_t*)0x7fff001fee19 = t327;
    *(uint64_t*)0x7fff001fee18 = v7712;

    // 0x1424d3e2b: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t328;
    *(uint8_t*)0x7fff001feda6 = t329;
    *(uint8_t*)0x7fff001feda5 = t330;
    *(uint8_t*)0x7fff001feda4 = t331;
    *(uint8_t*)0x7fff001feda3 = t332;
    *(uint8_t*)0x7fff001feda2 = t333;
    *(uint8_t*)0x7fff001feda1 = t334;
    *(uint64_t*)0x7fff001feda0 = v7757;

    // 0x1424d3e44: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7795;

    // 0x1424d3e92: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7886;

    // 0x1424d3ecb: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7945;

    // 0x1424d3f32: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8066;

    // 0x1424d3f3a: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8081;

    // 0x1424d3f92: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t335;
    *(uint8_t*)0x7fff001fee46 = t336;
    *(uint8_t*)0x7fff001fee45 = t337;
    *(uint8_t*)0x7fff001fee44 = t338;
    *(uint8_t*)0x7fff001fee43 = t339;
    *(uint8_t*)0x7fff001fee42 = t340;
    *(uint8_t*)0x7fff001fee41 = t341;
    *(uint64_t*)0x7fff001fee40 = v8213;

    // 0x1424d3f96: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t342;
    *(uint8_t*)0x7fff001fee4e = t343;
    *(uint8_t*)0x7fff001fee4d = t344;
    *(uint8_t*)0x7fff001fee4c = t345;
    *(uint8_t*)0x7fff001fee4b = t346;
    *(uint8_t*)0x7fff001fee4a = t347;
    *(uint8_t*)0x7fff001fee49 = t348;
    *(uint64_t*)0x7fff001fee48 = v8203;

    // 0x1424d3fe7: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t349;
    *(uint8_t*)0x7fff001fee76 = t350;
    *(uint8_t*)0x7fff001fee75 = t351;
    *(uint8_t*)0x7fff001fee74 = t352;
    *(uint8_t*)0x7fff001fee73 = t353;
    *(uint8_t*)0x7fff001fee72 = t354;
    *(uint8_t*)0x7fff001fee71 = t355;
    *(uint64_t*)0x7fff001fee70 = v8307;

    // 0x1424d4024: mov qword ptr [r12 + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t356;
    *(uint8_t*)0x7fff001fef2e = t357;
    *(uint8_t*)0x7fff001fef2d = t358;
    *(uint8_t*)0x7fff001fef2c = t359;
    *(uint8_t*)0x7fff001fef2b = t360;
    *(uint8_t*)0x7fff001fef2a = t361;
    *(uint8_t*)0x7fff001fef29 = t362;
    *(uint64_t*)0x7fff001fef28 = v8369;

    // 0x1424d4084: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t363;
    *(uint8_t*)0x7fff001fef36 = t364;
    *(uint8_t*)0x7fff001fef35 = t365;
    *(uint8_t*)0x7fff001fef34 = t366;
    *(uint8_t*)0x7fff001fef33 = t367;
    *(uint8_t*)0x7fff001fef32 = t368;
    *(uint8_t*)0x7fff001fef31 = t369;
    *(uint64_t*)0x7fff001fef30 = v8504;

    // 0x1424d40f4: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t370;
    *(uint8_t*)0x7fff001fefb6 = t371;
    *(uint8_t*)0x7fff001fefb5 = t372;
    *(uint8_t*)0x7fff001fefb4 = t373;
    *(uint8_t*)0x7fff001fefb3 = t374;
    *(uint8_t*)0x7fff001fefb2 = t375;
    *(uint8_t*)0x7fff001fefb1 = t376;
    *(uint64_t*)0x7fff001fefb0 = v8642;

    // 0x1424d4118: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x49;
    *(uint8_t*)0x7fff001fefde = 0x74;
    *(uint8_t*)0x7fff001fefdd = 0x18;
    *(uint8_t*)0x7fff001fefdc = 0xa2;
    *(uint8_t*)0x7fff001fefdb = 0x31;
    *(uint8_t*)0x7fff001fefda = 0xe0;
    *(uint8_t*)0x7fff001fefd9 = 0x9c;
    *(uint64_t*)0x7fff001fefd8 = v8687;

    // 0x140406814: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x68;
    *(uint64_t*)0x7fff001fee38 = 0x140406819;

    // 0x140406821: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x68;
    *(uint64_t*)0x7fff001feff8 = 0x140406825;

    // 0x94bcfbc1001c7281: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t377;
    *(uint8_t*)0x94bcfbc1001c7281 = t377;

    // 0x94bcfbc1001c7283: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t378;
    *(uint8_t*)0x94bcfbc1001c7281 = t378;

    // 0x94bcfbc1001c7285: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t379;
    *(uint8_t*)0x94bcfbc1001c7281 = t379;

    // 0x94bcfbc1001c7287: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t380;
    *(uint8_t*)0x94bcfbc1001c7281 = t380;

    // 0x94bcfbc1001c7289: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t381;
    *(uint8_t*)0x94bcfbc1001c7281 = t381;

    // 0x94bcfbc1001c728b: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t382;
    *(uint8_t*)0x94bcfbc1001c7281 = t382;

    // 0x94bcfbc1001c728d: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t383;
    *(uint8_t*)0x94bcfbc1001c7281 = t383;

    // 0x94bcfbc1001c728f: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t384;
    *(uint8_t*)0x94bcfbc1001c7281 = t384;

    // 0x94bcfbc1001c7291: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t385;
    *(uint8_t*)0x94bcfbc1001c7281 = t385;

    // 0x94bcfbc1001c7293: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t386;
    *(uint8_t*)0x94bcfbc1001c7281 = t386;

    // 0x94bcfbc1001c7295: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t387;
    *(uint8_t*)0x94bcfbc1001c7281 = t387;

    // 0x94bcfbc1001c7297: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t388;
    *(uint8_t*)0x94bcfbc1001c7281 = t388;

    // 0x94bcfbc1001c7299: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t389;
    *(uint8_t*)0x94bcfbc1001c7281 = t389;

    // 0x94bcfbc1001c729b: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t390;
    *(uint8_t*)0x94bcfbc1001c7281 = t390;

    // 0x94bcfbc1001c729d: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t391;
    *(uint8_t*)0x94bcfbc1001c7281 = t391;

    // 0x94bcfbc1001c729f: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t392;
    *(uint8_t*)0x94bcfbc1001c7281 = t392;

    // 0x94bcfbc1001c72a1: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t393;
    *(uint8_t*)0x94bcfbc1001c7281 = t393;

    // 0x94bcfbc1001c72a3: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t394;
    *(uint8_t*)0x94bcfbc1001c7281 = t394;

    // 0x94bcfbc1001c72a5: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t395;
    *(uint8_t*)0x94bcfbc1001c7281 = t395;

    // 0x94bcfbc1001c72a7: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t396;
    *(uint8_t*)0x94bcfbc1001c7281 = t396;

    // 0x94bcfbc1001c72a9: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t397;
    *(uint8_t*)0x94bcfbc1001c7281 = t397;

    // 0x94bcfbc1001c72ab: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t398;
    *(uint8_t*)0x94bcfbc1001c7281 = t398;

    // 0x94bcfbc1001c72ad: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t399;
    *(uint8_t*)0x94bcfbc1001c7281 = t399;

    // 0x94bcfbc1001c72af: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t400;
    *(uint8_t*)0x94bcfbc1001c7281 = t400;

    // 0x94bcfbc1001c72b1: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t401;
    *(uint8_t*)0x94bcfbc1001c7281 = t401;

    // 0x94bcfbc1001c72b3: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t402;
    *(uint8_t*)0x94bcfbc1001c7281 = t402;

    // 0x94bcfbc1001c72b5: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t403;
    *(uint8_t*)0x94bcfbc1001c7281 = t403;

    // 0x94bcfbc1001c72b7: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t404;
    *(uint8_t*)0x94bcfbc1001c7281 = t404;

    // 0x94bcfbc1001c72b9: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t405;
    *(uint8_t*)0x94bcfbc1001c7281 = t405;

    // 0x94bcfbc1001c72bb: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t406;
    *(uint8_t*)0x94bcfbc1001c7281 = t406;

    // 0x94bcfbc1001c72bd: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t407;
    *(uint8_t*)0x94bcfbc1001c7281 = t407;

    // 0x94bcfbc1001c72bf: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t408;
    *(uint8_t*)0x94bcfbc1001c7281 = t408;

    // 0x94bcfbc1001c72c1: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t409;
    *(uint8_t*)0x94bcfbc1001c7281 = t409;

    // 0x94bcfbc1001c72c3: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t410;
    *(uint8_t*)0x94bcfbc1001c7281 = t410;

    // 0x94bcfbc1001c72c5: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t411;
    *(uint8_t*)0x94bcfbc1001c7281 = t411;

    // 0x94bcfbc1001c72c7: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t412;
    *(uint8_t*)0x94bcfbc1001c7281 = t412;

    // 0x94bcfbc1001c72c9: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t413;
    *(uint8_t*)0x94bcfbc1001c7281 = t413;

    // 0x94bcfbc1001c72cb: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t414;
    *(uint8_t*)0x94bcfbc1001c7281 = t414;

    // 0x94bcfbc1001c72cd: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t415;
    *(uint8_t*)0x94bcfbc1001c7281 = t415;

    // 0x94bcfbc1001c72cf: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t416;
    *(uint8_t*)0x94bcfbc1001c7281 = t416;

    // 0x94bcfbc1001c72d1: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t417;
    *(uint8_t*)0x94bcfbc1001c7281 = t417;

    // 0x94bcfbc1001c72d3: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t418;
    *(uint8_t*)0x94bcfbc1001c7281 = t418;

    // 0x94bcfbc1001c72d5: add byte ptr [rax], al
    *(uint8_t*)0x94bcfbc1001c7281 = t419;
    *(uint8_t*)0x94bcfbc1001c7281 = t419;
```
