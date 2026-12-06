# Devirtualized pseudocode — chain driver_14041b5fe

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041b5fe` |
| seed | `0x2ef640df00380837` |
| insns_emulated | `3889` |
| expected_insns | `1255` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x100c9b4097db6fca` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1163 |
| raw mem_writes | 6616 |
| stmts after lifting | 2719 |
| constant-only writes before fold | 1434 |
| constant-only writes after fold  | 1434 |
| byte-stores coalesced | 140 |
| stmts killed by DCE | 838 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.38 |

## Final register state (meta.final_regs)

```
   rax = 0x100c9b4097db5bb2
   rcx = 0x0
   rdx = 0x100c9b4097db5bb2
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x100c9b4097db6fcc
```

## CSE common sub-expressions

```
    t1 = (v5665 ^ v5661)
    t2 = (v5667 * v5661)
    t3 = (v5678 >> 0x3c)
    t4 = (v5687 >> 0x20)
    t5 = (v5689 >> (zext<64>(extract<7:0>(v5680)) & 0x3f))
    t6 = (v5696 ^ v5674)
    t7 = (v5707 * v5661)
    t8 = (v5720 ^ v5718)
    t9 = (v5724 * v5718)
   t10 = (v5735 >> 0x3c)
   t11 = (v5744 >> 0x20)
   t12 = (v5746 >> (zext<64>(extract<7:0>(v5737)) & 0x3f))
   t13 = (v5753 ^ v5731)
   t14 = (v5760 * v5718)
   t15 = (v5767 ^ v5714)
   t16 = (v5778 ^ v5771)
   t17 = (v5663 ^ v5787)
   t18 = (v5789 * v5787)
   t19 = (v5800 >> 0x3c)
   t20 = (v5809 >> 0x20)
   t21 = (v5811 >> (zext<64>(extract<7:0>(v5802)) & 0x3f))
   t22 = (v5818 ^ v5796)
   t23 = (v5825 * v5787)
   t24 = (v5832 ^ v5714)
   t25 = (v5845 ^ v5843)
   t26 = (v5849 * v5843)
   t27 = (v5860 >> 0x3c)
   t28 = (v5869 >> 0x20)
   t29 = (v5871 >> (zext<64>(extract<7:0>(v5862)) & 0x3f))
   t30 = (v5885 ^ v5836)
   t31 = (v5887 | v5780)
   t32 = (v5878 ^ v5856)
   t33 = (v5901 * v5843)
   t34 = (v5908 ^ v5714)
   t35 = (v5919 ^ v5912)
   t36 = (v5921 | v5894)
   t37 = concat(0x0, ((v5991 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v5997)
   t39 = (v6020 ^ v6018)
   t40 = (v6022 * v6018)
   t41 = (v6033 >> 0x3c)
   t42 = (v6042 >> 0x20)
   t43 = (v6044 >> (zext<64>(extract<7:0>(v6035)) & 0x3f))
   t44 = (v6051 ^ v6029)
   t45 = (v6058 * v6018)
   t46 = (v6065 ^ v5714)
   t47 = (v6095 - v6087)
   t48 = (v6105 + v6097)
   t49 = (v6107 * v6005)
   t50 = (v6123 ^ v6119)
   t51 = (v6125 * v6119)
   t52 = (v6136 >> 0x3c)
   t53 = (v6145 >> 0x20)
   t54 = (v6147 >> (zext<64>(extract<7:0>(v6138)) & 0x3f))
   t55 = (v6115 + v6087)
   t56 = (v6154 ^ v6132)
   t57 = (v6169 * v6119)
   t58 = (v6182 ^ v6180)
   t59 = (v6184 * v6180)
   t60 = (v6195 >> 0x3c)
   t61 = (v6204 >> 0x20)
   t62 = (v6206 >> (zext<64>(extract<7:0>(v6197)) & 0x3f))
   t63 = (v6213 ^ v6191)
   t64 = (v6220 * v6180)
   t65 = (v6242 - v6161)
   t66 = (v6176 ^ v6227)
   t67 = concat(0x0, ((v6302 == 1) ? 0x1 : 0x0))
   t68 = (v6321 ^ v6319)
   t69 = (v6325 * v6319)
   t70 = (v6336 >> 0x3c)
   t71 = (v6345 >> 0x20)
   t72 = (v6347 >> (zext<64>(extract<7:0>(v6338)) & 0x3f))
   t73 = (v6354 ^ v6332)
   t74 = (v6361 * v6319)
   t75 = (v6368 ^ v6227)
   t76 = concat(extract<63:8>(v5847), ((v6387 == 1) ? 0x1 : 0x0))
   t77 = (v6397 ^ v6395)
   t78 = (v6401 * v6395)
   t79 = (v6412 >> 0x3c)
   t80 = (v6421 >> 0x20)
   t81 = (v6423 >> (zext<64>(extract<7:0>(v6414)) & 0x3f))
   t82 = (v6430 ^ v6408)
   t83 = (v6437 * v6395)
   t84 = zext<?>(v6448)
   t85 = concat(extract<63:8>(v6449), (((v6302 == 1) ? 0x1 : 0x0) & ((v6387 == 1) ? 0x1 : 0x0)))
   t86 = concat(extract<63:8>(v6449), ((((v6302 == 1) ? 0x1 : 0x0) & ((v6387 == 1) ? 0x1 : 0x0)) & 0x1))
   t87 = (v6444 ^ v6227)
   t88 = concat(0x0, ((v6487 == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v6491)
   t90 = (v6503 ^ v6501)
   t91 = (v6505 * v6501)
   t92 = (v6516 >> 0x3c)
   t93 = (v6525 >> 0x20)
   t94 = (v6527 >> (zext<64>(extract<7:0>(v6518)) & 0x3f))
   t95 = (v6534 ^ v6512)
   t96 = (v6541 * v6501)
   t97 = (v6548 ^ v6227)
   t98 = (v6570 - v6161)
   t99 = (v6572 - v6276)
  t100 = (v6599 + v6580)
  t101 = zext<?>(v6871)
  t102 = zext<?>(v6874)
  t103 = (v6601 * v6875)
  t104 = (v6276 + v6893)
  t105 = (v6908 + v6910)
  t106 = (v6920 - v6912)
  t107 = (v7071 - v6910)
  t108 = (v7073 - v6276)
  t109 = (v7081 - v6893)
  t110 = (v7089 - v6943)
  t111 = (v7105 + v7097)
  t112 = (v6912 + v2805)
  t113 = (v7115 + v6943)
  t114 = (v7131 + v7123)
  t115 = zext<?>(v7183)
  t116 = zext<?>(v7186)
  t117 = zext<?>(v7194)
  t118 = zext<?>(v7214)
  t119 = zext<?>(v7217)
  t120 = zext<?>(v7228)
  t121 = zext<?>(v7239)
  t122 = (v7249 >> 0x1f)
  t123 = (v7258 >> 0x1e)
  t124 = zext<?>(v7267)
  t125 = zext<?>(v7275)
  t126 = zext<?>(v7278)
  t127 = concat(0x0, ((v7295 == 1) ? 0x1 : 0x0))
  t128 = zext<?>(v7303)
  t129 = zext<?>(v7314)
  t130 = concat(0x0, (((~(v7343) & ~(v7347)) == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v7351)
  t132 = zext<?>(v7373)
  t133 = zext<?>(v7389)
  t134 = (v7406 << 0x1f)
  t135 = (v7408 | v7247)
  t136 = (v7422 >> 0x3e)
  t137 = zext<?>(v7433)
  t138 = zext<?>(v7436)
  t139 = concat(0x6374a9, ((v7446 == 1) ? 0x1 : 0x0))
  t140 = concat(extract<63:8>(v7304), ((v7459 == 1) ? 0x1 : 0x0))
  t141 = concat(0x0, (((v7295 == 1) ? 0x1 : 0x0) & ((v7459 == 1) ? 0x1 : 0x0)))
  t142 = concat(0x0, ((((v7295 == 1) ? 0x1 : 0x0) & ((v7459 == 1) ? 0x1 : 0x0)) | ((v7446 == 1) ? 0x1 : 0x0)))
  t143 = concat(extract<63:8>(v7437), (((~(v7479) & ~(v7483)) == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v7504)
  t145 = zext<?>(v7513)
  t146 = concat(extract<63:8>(v7514), ((v7527 == 1) ? 0x1 : 0x0))
  t147 = concat(0x0, (((((v7295 == 1) ? 0x1 : 0x0) & ((v7459 == 1) ? 0x1 : 0x0)) | ((v7446 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7426)))
  t148 = concat(0x0, ((((~(v7343) & ~(v7347)) == 1) ? 0x1 : 0x0) & ((v7527 == 1) ? 0x1 : 0x0)))
  t149 = concat(0x0, (((((~(v7343) & ~(v7347)) == 1) ? 0x1 : 0x0) & ((v7527 == 1) ? 0x1 : 0x0)) | (((~(v7479) & ~(v7483)) == 1) ? 0x1 : 0x0)))
  t150 = concat(0x0, ((((((v7295 == 1) ? 0x1 : 0x0) & ((v7459 == 1) ? 0x1 : 0x0)) | ((v7446 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7426)) - ((((((~(v7343) & ~(v7347)) == 1) ? 0x1 : 0x0) & ((v7527 == 1) ? 0x1 : 0x0)) | (((~(v7479) & ~(v7483)) == 1) ? 0x1 : 0x0)) + zext<?>(v7553))))
  t151 = zext<?>(v7572)
  t152 = (v7573 << 0x3e)
  t153 = (v7415 & v7582)
  t154 = (v7584 | v7575)
  t155 = (v7591 >> 0x28)
  t156 = (v7647 - v7609)
  t157 = (v7657 * v7629)
  t158 = (v7665 - v7609)
  t159 = (v7609 + v7659)
  t160 = (v7667 - v7659)
  t161 = (v7649 - v7659)
  t162 = (v7675 + v7701)
  t163 = (v7691 - v7701)
  t164 = (v7756 | v5943)
  t165 = (v7765 | v7780)
  t166 = (v7791 | v7627)
  t167 = (v7807 | v7798)
  t168 = (v7748 * v7809)
  t169 = (v7847 * v7767)
  t170 = (v7857 - v7851)
  t171 = (v7849 - v7851)
  t172 = (v7865 + v7883)
  t173 = (v7875 - v7883)
  t174 = (v7895 * v7798)
  t175 = (v7903 + v7887)
  t176 = (v7930 * v7809)
  t177 = zext<?>(v7952)
  t178 = -(v7953)
  t179 = (v7782 | v7805)
  t180 = (v7967 * v7959)
  t181 = (v7978 - v7953)
  t182 = (v7980 - v7974)
  t183 = (v7996 + v7988)
  t184 = (v7953 + v7974)
  t185 = (v7959 - v7974)
  t186 = (v8006 + v8024)
  t187 = (v8014 - v8024)
  t188 = (v8084 * v7809)
  t189 = (v8119 * v7809)
  t190 = (v8154 * v7809)
  t191 = (v8178 * v7809)
  t192 = zext<?>(v8226)
  t193 = concat(extract<63:8>(v8227), (((v6487 == 1) ? 0x1 : 0x0) & ((v6387 == 1) ? 0x1 : 0x0)))
  t194 = concat(extract<63:8>(v8227), ((((v6487 == 1) ? 0x1 : 0x0) & ((v6387 == 1) ? 0x1 : 0x0)) & v2928))
  t195 = zext<?>(v8244)
  t196 = zext<?>(v8249)
  t197 = (v8275 | v8250)
  t198 = zext<?>(v8317)
  t199 = zext<?>(v8326)
  t200 = zext<?>(v8329)
  t201 = zext<?>(v8340)
  t202 = zext<?>(v8350)
  t203 = zext<?>(v8353)
  t204 = zext<?>(v8368)
  t205 = (v8354 << 0x1f)
  t206 = (v8376 | v8383)
  t207 = zext<?>(v8392)
  t208 = concat(0x0, (((~(v8409) & ~(v8413)) == 1) ? 0x1 : 0x0))
  t209 = zext<?>(v8417)
  t210 = zext<?>(v8420)
  t211 = zext<?>(v8429)
  t212 = concat(extract<63:8>(v8369), (((~(v8439) & ~(v8443)) == 1) ? 0x1 : 0x0))
  t213 = zext<?>(v8447)
  t214 = zext<?>(v8456)
  t215 = concat(extract<63:8>(v8457), ((v8470 == 1) ? 0x1 : 0x0))
  t216 = concat(0x0, ((((~(v8409) & ~(v8413)) == 1) ? 0x1 : 0x0) & ((v8470 == 1) ? 0x1 : 0x0)))
  t217 = concat(0x0, (((((~(v8409) & ~(v8413)) == 1) ? 0x1 : 0x0) & ((v8470 == 1) ? 0x1 : 0x0)) | (((~(v8439) & ~(v8443)) == 1) ? 0x1 : 0x0)))
  t218 = concat(0x0, ((((((~(v8409) & ~(v8413)) == 1) ? 0x1 : 0x0) & ((v8470 == 1) ? 0x1 : 0x0)) | (((~(v8439) & ~(v8443)) == 1) ? 0x1 : 0x0)) - zext<?>(v8490)))
  t219 = (v8385 & v8660)
  t220 = concat(0x0, -(((((((~(v8409) & ~(v8413)) == 1) ? 0x1 : 0x0) & ((v8470 == 1) ? 0x1 : 0x0)) | (((~(v8439) & ~(v8443)) == 1) ? 0x1 : 0x0)) - zext<?>(v8490))))
  t221 = zext<?>(v8678)
  t222 = (v8679 << 0x3e)
  t223 = (v8662 | v8681)
  t224 = (v8695 - v8688)
  t225 = (v8705 * v8697)
  t226 = (v8711 - v8688)
  t227 = (v8707 + v8688)
  t228 = (v8713 - v8707)
  t229 = (v8731 - v8707)
  t230 = (v8721 + v8741)
  t231 = (v8733 - v8741)
  t232 = (v8807 * v8815)
  t233 = (v8831 - v8821)
  t234 = (v8833 + v7053)
  t235 = (v8849 - v8821)
  t236 = (v8851 * v8859)
  t237 = (v8821 + v8861)
  t238 = (v8841 - v8861)
  t239 = (v8881 + v8873)
  t240 = (v8923 + v8829)
  t241 = (v8947 + v6069)
  t242 = (v8969 - v8965)
  t243 = (v8985 + v8977)
  t244 = (v8987 * v5998)
  t245 = (v8999 - v8916)
  t246 = (v9001 - v8965)
  t247 = (v9009 - v8995)
  t248 = (v9027 + v9025)
  t249 = (v9037 + v8995)
  t250 = (v9053 + v9045)
  t251 = (v9029 * v8859)
  t252 = (v9055 + v9063)
  t253 = (v9105 * v8815)
  t254 = (v9113 * v8815)
  t255 = (v9125 + v9121)
  t256 = (v9121 - v9135)
  t257 = (v9147 + v9139)
  t258 = (v9149 * v8859)
  t259 = (v9139 - v9157)
  t260 = (v9169 + v9161)
  t261 = (v9161 - v9179)
  t262 = (v9193 + v9191)
  t263 = (v9107 + v8933)
  t264 = (v9207 + v9135)
  t265 = (v9215 + v9157)
  t266 = (v9223 + v9179)
  t267 = (v9247 + v9239)
  t268 = (v9249 + v8504)
  t269 = extract<63:56>(v2048)
  t270 = extract<55:48>(v2048)
  t271 = extract<47:40>(v2048)
  t272 = extract<39:32>(v2048)
  t273 = extract<31:24>(v2048)
  t274 = extract<23:16>(v2048)
  t275 = extract<15:8>(v2048)
  t276 = extract<63:56>(v2050)
  t277 = extract<55:48>(v2050)
  t278 = extract<47:40>(v2050)
  t279 = extract<39:32>(v2050)
  t280 = extract<31:24>(v2050)
  t281 = extract<23:16>(v2050)
  t282 = extract<15:8>(v2050)
  t283 = extract<63:56>(v2054)
  t284 = extract<55:48>(v2054)
  t285 = extract<47:40>(v2054)
  t286 = extract<39:32>(v2054)
  t287 = extract<31:24>(v2054)
  t288 = extract<23:16>(v2054)
  t289 = extract<15:8>(v2054)
  t290 = extract<63:56>(v2058)
  t291 = extract<55:48>(v2058)
  t292 = extract<47:40>(v2058)
  t293 = extract<39:32>(v2058)
  t294 = extract<31:24>(v2058)
  t295 = extract<23:16>(v2058)
  t296 = extract<15:8>(v2058)
  t297 = extract<63:56>(v2056)
  t298 = extract<55:48>(v2056)
  t299 = extract<47:40>(v2056)
  t300 = extract<39:32>(v2056)
  t301 = extract<31:24>(v2056)
  t302 = extract<23:16>(v2056)
  t303 = extract<15:8>(v2056)
  t304 = extract<63:56>(v2051)
  t305 = extract<55:48>(v2051)
  t306 = extract<47:40>(v2051)
  t307 = extract<39:32>(v2051)
  t308 = extract<31:24>(v2051)
  t309 = extract<23:16>(v2051)
  t310 = extract<15:8>(v2051)
  t311 = extract<63:56>(v2053)
  t312 = extract<55:48>(v2053)
  t313 = extract<47:40>(v2053)
  t314 = extract<39:32>(v2053)
  t315 = extract<31:24>(v2053)
  t316 = extract<23:16>(v2053)
  t317 = extract<15:8>(v2053)
  t318 = extract<63:56>(v2055)
  t319 = extract<55:48>(v2055)
  t320 = extract<47:40>(v2055)
  t321 = extract<39:32>(v2055)
  t322 = extract<31:24>(v2055)
  t323 = extract<23:16>(v2055)
  t324 = extract<15:8>(v2055)
  t325 = extract<63:56>(v2057)
  t326 = extract<55:48>(v2057)
  t327 = extract<47:40>(v2057)
  t328 = extract<39:32>(v2057)
  t329 = extract<31:24>(v2057)
  t330 = extract<23:16>(v2057)
  t331 = extract<15:8>(v2057)
  t332 = extract<63:56>(v2403)
  t333 = extract<55:48>(v2403)
  t334 = extract<47:40>(v2403)
  t335 = extract<39:32>(v2403)
  t336 = extract<31:24>(v2403)
  t337 = extract<23:16>(v2403)
  t338 = extract<15:8>(v2403)
  t339 = extract<63:56>(v2059)
  t340 = extract<55:48>(v2059)
  t341 = extract<47:40>(v2059)
  t342 = extract<39:32>(v2059)
  t343 = extract<31:24>(v2059)
  t344 = extract<23:16>(v2059)
  t345 = extract<15:8>(v2059)
  t346 = extract<63:56>(v2049)
  t347 = extract<55:48>(v2049)
  t348 = extract<47:40>(v2049)
  t349 = extract<39:32>(v2049)
  t350 = extract<31:24>(v2049)
  t351 = extract<23:16>(v2049)
  t352 = extract<15:8>(v2049)
  t353 = extract<63:56>(v2886)
  t354 = extract<55:48>(v2886)
  t355 = extract<47:40>(v2886)
  t356 = extract<39:32>(v2886)
  t357 = extract<31:24>(v2886)
  t358 = extract<23:16>(v2886)
  t359 = extract<15:8>(v2886)
  t360 = extract<63:56>(v2991)
  t361 = extract<55:48>(v2991)
  t362 = extract<47:40>(v2991)
  t363 = extract<39:32>(v2991)
  t364 = extract<31:24>(v2991)
  t365 = extract<23:16>(v2991)
  t366 = extract<15:8>(v2991)
  t367 = extract<63:56>(v3004)
  t368 = extract<55:48>(v3004)
  t369 = extract<47:40>(v3004)
  t370 = extract<39:32>(v3004)
  t371 = extract<31:24>(v3004)
  t372 = extract<23:16>(v3004)
  t373 = extract<15:8>(v3004)
  t374 = extract<63:56>(v3021)
  t375 = extract<55:48>(v3021)
  t376 = extract<47:40>(v3021)
  t377 = extract<39:32>(v3021)
  t378 = extract<31:24>(v3021)
  t379 = extract<23:16>(v3021)
  t380 = extract<15:8>(v3021)
  t381 = extract<63:56>(v3034)
  t382 = extract<55:48>(v3034)
  t383 = extract<47:40>(v3034)
  t384 = extract<39:32>(v3034)
  t385 = extract<31:24>(v3034)
  t386 = extract<23:16>(v3034)
  t387 = extract<15:8>(v3034)
  t388 = extract<63:56>(v3047)
  t389 = extract<55:48>(v3047)
  t390 = extract<47:40>(v3047)
  t391 = extract<39:32>(v3047)
  t392 = extract<31:24>(v3047)
  t393 = extract<23:16>(v3047)
  t394 = extract<15:8>(v3047)
  t395 = extract<63:56>(v3060)
  t396 = extract<55:48>(v3060)
  t397 = extract<47:40>(v3060)
  t398 = extract<39:32>(v3060)
  t399 = extract<31:24>(v3060)
  t400 = extract<23:16>(v3060)
  t401 = extract<15:8>(v3060)
  t402 = extract<63:56>(v3099)
  t403 = extract<55:48>(v3099)
  t404 = extract<47:40>(v3099)
  t405 = extract<39:32>(v3099)
  t406 = extract<31:24>(v3099)
  t407 = extract<23:16>(v3099)
  t408 = extract<15:8>(v3099)
  t409 = (extract<31:0>(v5995) & 0x1)
  t410 = extract<63:56>(v5998)
  t411 = extract<55:48>(v5998)
  t412 = extract<47:40>(v5998)
  t413 = extract<39:32>(v5998)
  t414 = extract<31:24>(v5997)
  t415 = extract<23:16>(v5997)
  t416 = extract<15:8>(v5997)
  t417 = extract<63:56>(v6069)
  t418 = extract<55:48>(v6069)
  t419 = extract<47:40>(v6069)
  t420 = extract<39:32>(v6069)
  t421 = extract<31:24>(v6069)
  t422 = extract<23:16>(v6069)
  t423 = extract<15:8>(v6069)
  t424 = extract<63:56>(v6161)
  t425 = extract<55:48>(v6161)
  t426 = extract<47:40>(v6161)
  t427 = extract<39:32>(v6161)
  t428 = extract<31:24>(v6161)
  t429 = extract<23:16>(v6161)
  t430 = extract<15:8>(v6161)
  t431 = (v6280 - v6287)
  t432 = (v6372 - v6379)
  t433 = ((v6387 == 1) ? 0x1 : 0x0)
  t434 = extract<31:0>(v6306)
  t435 = (v6465 - v6472)
  t436 = extract<31:0>(v6489)
  t437 = ((v6487 == 1) ? 0x1 : 0x0)
  t438 = extract<63:56>(v6552)
  t439 = extract<55:48>(v6552)
  t440 = extract<47:40>(v6552)
  t441 = extract<39:32>(v6552)
  t442 = extract<31:24>(v6552)
  t443 = extract<23:16>(v6552)
  t444 = extract<15:8>(v6552)
  t445 = extract<63:56>(v6276)
  t446 = extract<55:48>(v6276)
  t447 = extract<47:40>(v6276)
  t448 = extract<39:32>(v6276)
  t449 = extract<31:24>(v6276)
  t450 = extract<23:16>(v6276)
  t451 = extract<15:8>(v6276)
  t452 = ((((v6302 == 1) ? 0x1 : 0x0) & ((v6387 == 1) ? 0x1 : 0x0)) & 0x1)
  t453 = zext<?>(v6870)
  t454 = (v6871 & v6491)
  t455 = extract<63:56>(v6875)
  t456 = extract<55:48>(v6875)
  t457 = extract<47:40>(v6875)
  t458 = extract<39:32>(v6875)
  t459 = extract<31:24>(v6874)
  t460 = extract<23:16>(v6874)
  t461 = extract<15:8>(v6874)
  t462 = extract<63:56>(v7145)
  t463 = extract<55:48>(v7145)
  t464 = extract<47:40>(v7145)
  t465 = extract<39:32>(v7145)
  t466 = extract<31:24>(v7145)
  t467 = extract<23:16>(v7145)
  t468 = extract<15:8>(v7145)
  t469 = extract<31:0>(v7181)
  t470 = (v7183 & 0x625974)
  t471 = (v7186 + v7186)
  t472 = extract<63:56>(v7195)
  t473 = extract<55:48>(v7195)
  t474 = extract<47:40>(v7195)
  t475 = extract<39:32>(v7195)
  t476 = extract<31:24>(v7194)
  t477 = extract<23:16>(v7194)
  t478 = extract<15:8>(v7194)
  t479 = (v7214 - v7194)
  t480 = (v7217 + 0x40625974)
  t481 = (v7228 & 0x7fffffff)
  t482 = (extract<31:0>(v7260) & 0x46e9527d)
  t483 = extract<31:0>((v7181 + v7226))
  t484 = (v7275 & 0x7fffffff)
  t485 = (v7278 - 0x40625974)
  t486 = (extract<31:0>(v7251) + extract<31:0>(v7301))
  t487 = (v7303 - v7267)
  t488 = extract<63:56>(v7247)
  t489 = extract<55:48>(v7247)
  t490 = extract<47:40>(v7247)
  t491 = extract<39:32>(v7247)
  t492 = extract<31:24>(v7239)
  t493 = extract<23:16>(v7239)
  t494 = extract<15:8>(v7239)
  t495 = (v7239 - v7278)
  t496 = (v7314 - extract<31:0>(v7349))
  t497 = extract<63:56>(v7352)
  t498 = extract<55:48>(v7352)
  t499 = extract<47:40>(v7352)
  t500 = extract<39:32>(v7352)
  t501 = extract<31:24>(v7351)
  t502 = extract<23:16>(v7351)
  t503 = extract<15:8>(v7351)
  t504 = extract<31:0>((v7352 + v7371))
  t505 = extract<63:56>(v7374)
  t506 = extract<55:48>(v7374)
  t507 = extract<47:40>(v7374)
  t508 = extract<39:32>(v7374)
  t509 = extract<31:24>((v7352 + v7371))
  t510 = extract<23:16>((v7352 + v7371))
  t511 = extract<15:8>((v7352 + v7371))
  t512 = (v7373 & 0x7fffffff)
  t513 = extract<31:24>(v7389)
  t514 = extract<23:16>(v7389)
  t515 = extract<15:8>(v7389)
  t516 = extract<31:0>((v7304 + v7371))
  t517 = (v7433 & 0x7fffffff)
  t518 = (v7436 - 0x6374a93e)
  t519 = (v7303 & 0x7fffffff)
  t520 = (v7389 - v7436)
  t521 = (v7267 + extract<31:0>(v7349))
  t522 = -(v7504)
  t523 = (v7513 & 0x7fffffff)
  t524 = ((((((v7295 == 1) ? 0x1 : 0x0) & ((v7459 == 1) ? 0x1 : 0x0)) | ((v7446 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7426)) - ((((((~(v7343) & ~(v7347)) == 1) ? 0x1 : 0x0) & ((v7527 == 1) ? 0x1 : 0x0)) | (((~(v7479) & ~(v7483)) == 1) ? 0x1 : 0x0)) + zext<?>(v7553)))
  t525 = zext<?>(v7571)
  t526 = extract<63:56>(v7629)
  t527 = extract<55:48>(v7629)
  t528 = extract<47:40>(v7629)
  t529 = extract<39:32>(v7629)
  t530 = extract<63:56>(v7725)
  t531 = extract<55:48>(v7725)
  t532 = extract<47:40>(v7725)
  t533 = extract<39:32>(v7725)
  t534 = extract<31:24>(v7725)
  t535 = extract<23:16>(v7725)
  t536 = extract<15:8>(v7725)
  t537 = extract<63:56>(v7758)
  t538 = extract<55:48>(v7758)
  t539 = extract<47:40>(v7758)
  t540 = extract<39:32>(v7758)
  t541 = extract<31:24>(v7758)
  t542 = extract<23:16>(v7758)
  t543 = extract<15:8>(v7758)
  t544 = extract<63:56>(v7820)
  t545 = extract<55:48>(v7820)
  t546 = extract<47:40>(v7820)
  t547 = extract<39:32>(v7820)
  t548 = extract<31:24>(v7820)
  t549 = extract<23:16>(v7820)
  t550 = extract<15:8>(v7820)
  t551 = extract<63:56>(v7907)
  t552 = extract<55:48>(v7907)
  t553 = extract<47:40>(v7907)
  t554 = extract<39:32>(v7907)
  t555 = extract<31:24>(v7907)
  t556 = extract<23:16>(v7907)
  t557 = extract<15:8>(v7907)
  t558 = (extract<31:0>(v7950) * 0x9eacabd3)
  t559 = extract<63:56>(v8061)
  t560 = extract<55:48>(v8061)
  t561 = extract<47:40>(v8061)
  t562 = extract<39:32>(v8061)
  t563 = extract<31:24>(v8061)
  t564 = extract<23:16>(v8061)
  t565 = extract<15:8>(v8061)
  t566 = extract<63:56>(v8096)
  t567 = extract<55:48>(v8096)
  t568 = extract<47:40>(v8096)
  t569 = extract<39:32>(v8096)
  t570 = extract<31:24>(v8096)
  t571 = extract<23:16>(v8096)
  t572 = extract<15:8>(v8096)
  t573 = extract<63:56>(v8131)
  t574 = extract<55:48>(v8131)
  t575 = extract<47:40>(v8131)
  t576 = extract<39:32>(v8131)
  t577 = extract<31:24>(v8131)
  t578 = extract<23:16>(v8131)
  t579 = extract<15:8>(v8131)
  t580 = ((((v6487 == 1) ? 0x1 : 0x0) & ((v6387 == 1) ? 0x1 : 0x0)) & v2928)
  t581 = zext<?>(v8243)
  t582 = (extract<31:0>(v8247) & v8244)
  t583 = -(v7194)
  t584 = extract<31:0>((v7926 + v8318))
  t585 = (v8326 + 0x40625973)
  t586 = (v7373 | 0x1fffffff)
  t587 = extract<31:0>((0x374a93d + v8348))
  t588 = (v8350 - v8340)
  t589 = (v8353 & 0x7fffffff)
  t590 = (v8329 & 0x7fffffff)
  t591 = (v7239 - v8392)
  t592 = extract<31:0>((v8348 + v8415))
  t593 = (v8417 + 0x374a93d)
  t594 = (v8420 & 0x7fffffff)
  t595 = (v8368 - v8429)
  t596 = (v8340 + extract<31:0>(v8415))
  t597 = -(v8447)
  t598 = (v8456 & 0x60000001)
  t599 = (v8429 - v7389)
  t600 = extract<63:56>(v8504)
  t601 = extract<55:48>(v8504)
  t602 = extract<47:40>(v8504)
  t603 = extract<39:32>(v8504)
  t604 = extract<31:24>(v8504)
  t605 = extract<23:16>(v8504)
  t606 = extract<15:8>(v8504)
  t607 = extract<63:56>(v8517)
  t608 = extract<55:48>(v8517)
  t609 = extract<47:40>(v8517)
  t610 = extract<39:32>(v8517)
  t611 = extract<31:24>(v8517)
  t612 = extract<23:16>(v8517)
  t613 = extract<15:8>(v8517)
  t614 = extract<63:56>(v8530)
  t615 = extract<55:48>(v8530)
  t616 = extract<47:40>(v8530)
  t617 = extract<39:32>(v8530)
  t618 = extract<31:24>(v8530)
  t619 = extract<23:16>(v8530)
  t620 = extract<15:8>(v8530)
  t621 = extract<63:56>(v8543)
  t622 = extract<55:48>(v8543)
  t623 = extract<47:40>(v8543)
  t624 = extract<39:32>(v8543)
  t625 = extract<31:24>(v8543)
  t626 = extract<23:16>(v8543)
  t627 = extract<15:8>(v8543)
  t628 = extract<63:56>(v7942)
  t629 = extract<55:48>(v7942)
  t630 = extract<47:40>(v7942)
  t631 = extract<39:32>(v7942)
  t632 = extract<31:24>(v7942)
  t633 = extract<23:16>(v7942)
  t634 = extract<15:8>(v7942)
  t635 = extract<63:56>(v8567)
  t636 = extract<55:48>(v8567)
  t637 = extract<47:40>(v8567)
  t638 = extract<39:32>(v8567)
  t639 = extract<31:24>(v8567)
  t640 = extract<23:16>(v8567)
  t641 = extract<15:8>(v8567)
  t642 = extract<63:56>(v8580)
  t643 = extract<55:48>(v8580)
  t644 = extract<47:40>(v8580)
  t645 = extract<39:32>(v8580)
  t646 = extract<31:24>(v8580)
  t647 = extract<23:16>(v8580)
  t648 = extract<15:8>(v8580)
  t649 = extract<63:56>(v8593)
  t650 = extract<55:48>(v8593)
  t651 = extract<47:40>(v8593)
  t652 = extract<39:32>(v8593)
  t653 = extract<31:24>(v8593)
  t654 = extract<23:16>(v8593)
  t655 = extract<15:8>(v8593)
  t656 = extract<63:56>(v8166)
  t657 = extract<55:48>(v8166)
  t658 = extract<47:40>(v8166)
  t659 = extract<39:32>(v8166)
  t660 = extract<31:24>(v8166)
  t661 = extract<23:16>(v8166)
  t662 = extract<15:8>(v8166)
  t663 = extract<63:56>(v8198)
  t664 = extract<55:48>(v8198)
  t665 = extract<47:40>(v8198)
  t666 = extract<39:32>(v8198)
  t667 = extract<31:24>(v8198)
  t668 = extract<23:16>(v8198)
  t669 = extract<15:8>(v8198)
  t670 = -(((((((~(v8409) & ~(v8413)) == 1) ? 0x1 : 0x0) & ((v8470 == 1) ? 0x1 : 0x0)) | (((~(v8439) & ~(v8443)) == 1) ? 0x1 : 0x0)) - zext<?>(v8490)))
  t671 = zext<?>(v8677)
  t672 = extract<63:56>(v8767)
  t673 = extract<55:48>(v8767)
  t674 = extract<47:40>(v8767)
  t675 = extract<39:32>(v8767)
  t676 = extract<31:24>(v8767)
  t677 = extract<23:16>(v8767)
  t678 = extract<15:8>(v8767)
  t679 = extract<63:56>(v8895)
  t680 = extract<55:48>(v8895)
  t681 = extract<47:40>(v8895)
  t682 = extract<39:32>(v8895)
  t683 = extract<31:24>(v8895)
  t684 = extract<23:16>(v8895)
  t685 = extract<15:8>(v8895)
  t686 = extract<63:56>(v9067)
  t687 = extract<55:48>(v9067)
  t688 = extract<47:40>(v9067)
  t689 = extract<39:32>(v9067)
  t690 = extract<31:24>(v9067)
  t691 = extract<23:16>(v9067)
  t692 = extract<15:8>(v9067)
  t693 = extract<7:0>(v9323)
  t694 = (0x2 * extract<7:0>(v9323))
  t695 = (0x3 * extract<7:0>(v9323))
  t696 = (0x4 * extract<7:0>(v9323))
  t697 = (0x5 * extract<7:0>(v9323))
  t698 = (0x6 * extract<7:0>(v9323))
  t699 = (0x7 * extract<7:0>(v9323))
  t700 = (0x8 * extract<7:0>(v9323))
  t701 = (0x9 * extract<7:0>(v9323))
  t702 = (0xa * extract<7:0>(v9323))
  t703 = (0xb * extract<7:0>(v9323))
  t704 = (0xc * extract<7:0>(v9323))
  t705 = (0xd * extract<7:0>(v9323))
  t706 = (0xe * extract<7:0>(v9323))
  t707 = (0xf * extract<7:0>(v9323))
  t708 = (0x10 * extract<7:0>(v9323))
  t709 = (0x11 * extract<7:0>(v9323))
  t710 = (0x12 * extract<7:0>(v9323))
  t711 = (0x13 * extract<7:0>(v9323))
  t712 = (0x14 * extract<7:0>(v9323))
  t713 = (0x15 * extract<7:0>(v9323))
  t714 = (0x16 * extract<7:0>(v9323))
  t715 = (0x17 * extract<7:0>(v9323))
  t716 = (0x18 * extract<7:0>(v9323))
  t717 = (0x19 * extract<7:0>(v9323))
  t718 = (0x1a * extract<7:0>(v9323))
  t719 = (0x1b * extract<7:0>(v9323))
  t720 = (0x1c * extract<7:0>(v9323))
  t721 = (0x1d * extract<7:0>(v9323))
  t722 = (0x1e * extract<7:0>(v9323))
  t723 = (0x1f * extract<7:0>(v9323))
  t724 = (0x20 * extract<7:0>(v9323))
  t725 = (0x21 * extract<7:0>(v9323))
  t726 = (0x22 * extract<7:0>(v9323))
  t727 = (0x23 * extract<7:0>(v9323))
  t728 = (0x24 * extract<7:0>(v9323))
  t729 = (0x25 * extract<7:0>(v9323))
  t730 = (0x26 * extract<7:0>(v9323))
  t731 = (0x27 * extract<7:0>(v9323))
  t732 = (0x28 * extract<7:0>(v9323))
  t733 = (0x29 * extract<7:0>(v9323))
  t734 = (0x2a * extract<7:0>(v9323))
  t735 = (0x2b * extract<7:0>(v9323))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401d0440: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14091ccda: mov rbp, rsp
    rbp = v2783;

    // 0x14091cce4: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14091ccef: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x14091ccf7: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v2744;

    // 0x14091cd13: mov rdx, rcx
    rdx = v2831;

    // 0x14091cd16: mov r13, rcx
    r13 = v2831;

    // 0x14091cd1c: mov rcx, rdx
    rcx = v2837;

    // 0x14091cd42: mov r9, rsi
    r9 = v2882;

    // 0x14091cd45: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x14091cd61: mov r11, rsi
    r11 = v2916;

    // 0x14091cd84: mov r10, r9
    r10 = v2884;

    // 0x14091cd8a: imul rdi, rsi
    rdi = v2857;

    // 0x14091cda0: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14091cdac: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14091cdbb: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x14091cdc3: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x14091cdcb: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x14091cdda: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14091cde6: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x14091cdf5: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14091ce22: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14091ce31: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x14091ce5b: mov rcx, rdx
    rcx = v2837;

    // 0x14091ce6e: imul rdi, rsi
    rdi = v3150;

    // 0x14091ce93: mov rcx, rdx
    rcx = v2837;

    // 0x14091cea6: imul rdi, rsi
    rdi = v3220;

    // 0x14091cecb: mov rcx, rdx
    rcx = v2837;

    // 0x14091cede: imul rdi, rsi
    rdi = v3273;

    // 0x14091cf03: mov rcx, rdx
    rcx = v2837;

    // 0x14091cf16: imul rdi, rsi
    rdi = v3343;

    // 0x14091cf3b: mov rcx, rdx
    rcx = v2837;

    // 0x14091cf4e: imul rdi, rsi
    rdi = v3396;

    // 0x14091cf73: mov rcx, rdx
    rcx = v2837;

    // 0x14091cf86: imul rdi, rsi
    rdi = v3466;

    // 0x14091cfbc: imul rax, rsi
    rax = v3517;

    // 0x14091cfd3: mov rcx, r8
    rcx = v2818;

    // 0x14091cfd6: mov rsi, r8
    rsi = v2818;

    // 0x14091cff7: imul rax, r10
    rax = v3587;

    // 0x14091d025: mov rcx, r13
    rcx = v2835;

    // 0x14091d043: imul r8, rdx
    r8 = v3702;

    // 0x14091d067: imul rcx, r11
    rcx = v3741;

    // 0x14091d091: imul rdx, r10
    rdx = v3780;

    // 0x14091d0d9: mov r10, r9
    r10 = v3019;

    // 0x14091d0dc: mov rdx, r9
    rdx = v3019;

    // 0x14091d0e2: mov rax, r9
    rax = v3019;

    // 0x14091d0f7: mov rsi, r13
    rsi = v3933;

    // 0x14091d105: mov r9, rcx
    r9 = v3946;

    // 0x14091d11a: add r9, rdi
    r9 = v3959;

    // 0x14091d11d: mov rdi, r9
    rdi = v3974;

    // 0x14091d120: add r9, rsi
    r9 = v3939;

    // 0x14091d12c: add rbx, rbx
    rbx = v3994;

    // 0x14091d135: add r11, r9
    r11 = v4009;

    // 0x14091d138: mov rsi, r11
    rsi = v4011;

    // 0x14091d13b: sub r11, rbx
    r11 = v4011;

    // 0x14091d161: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3874;

    // 0x14091d165: imul rbx, qword ptr [rbp - 0xb0]
    rbx = v4068;

    // 0x14091d1ca: mov rdx, r15
    rdx = v4038;

    // 0x14091d20f: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3606;

    // 0x14091d250: mov r9, qword ptr [rbp - 0x90]
    r9 = v4094;

    // 0x14091d268: mov rsi, r11
    rsi = v4423;

    // 0x14091d272: mov rcx, rsi
    rcx = v4436;

    // 0x14091d279: mov r14, rsi
    r14 = v4436;

    // 0x14091d2a1: mov rsi, r11
    rsi = v4423;

    // 0x14091d2ab: mov rcx, rsi
    rcx = v4497;

    // 0x14091d2b2: mov rax, rsi
    rax = v4497;

    // 0x14091d2d0: mov rsi, r11
    rsi = v4423;

    // 0x14091d2da: mov rcx, rsi
    rcx = v4555;

    // 0x14091d2e1: mov rdi, rsi
    rdi = v4555;

    // 0x14091d311: or rdx, rcx
    rdx = v4586;

    // 0x14091d328: mov rcx, r11
    rcx = v4645;

    // 0x14091d32f: mov rsi, r11
    rsi = v4645;

    // 0x14091d35a: imul rcx, r10
    rcx = v4467;

    // 0x14091d368: mov rax, rcx
    rax = v4717;

    // 0x14091d36b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3829;

    // 0x14091d372: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4070;

    // 0x14091d396: imul rcx, qword ptr [rbp - 0x30]
    rcx = v4760;

    // 0x14091d3b6: mov r13, qword ptr [rbp - 0xa8]
    r13 = v2820;

    // 0x14091d3c0: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3673;

    // 0x14091d3c4: mov rcx, rdi
    rcx = v4822;

    // 0x14091d3d7: mov r14, qword ptr [rbp - 0x28]
    r14 = v3647;

    // 0x14091d3db: imul rdx, r14
    rdx = v4836;

    // 0x14091d3df: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3017;

    // 0x14091d40b: mov rcx, rdi
    rcx = v4822;

    // 0x14091d41e: imul rdx, r14
    rdx = v4904;

    // 0x14091d44a: mov rcx, rdi
    rcx = v4822;

    // 0x14091d45d: imul rdx, r14
    rdx = v4968;

    // 0x14091d482: mov rax, rdi
    rax = v4822;

    // 0x14091d495: imul rcx, r14
    rcx = v5021;

    // 0x14091d4b0: mov rax, rdi
    rax = v4822;

    // 0x14091d4c3: imul rcx, r14
    rcx = v5081;

    // 0x14091d4de: mov rax, rdi
    rax = v4822;

    // 0x14091d4f1: imul rcx, r14
    rcx = v5141;

    // 0x14091d50c: mov rax, rdi
    rax = v4822;

    // 0x14091d51f: imul rcx, r14
    rcx = v5201;

    // 0x14091d53a: mov rdx, rdi
    rdx = v4822;

    // 0x14091d550: imul rax, r14
    rax = v5261;

    // 0x14091d568: mov rsi, r11
    rsi = v4998;

    // 0x14091d56b: xor rsi, rdx
    rsi = v5300;

    // 0x14091d572: mov rcx, rsi
    rcx = v5311;

    // 0x14091d579: mov rax, rsi
    rax = v5311;

    // 0x14091d58d: mov r8, r11
    r8 = v4998;

    // 0x14091d590: xor r8, rdi
    r8 = v5340;

    // 0x14091d597: mov rcx, r8
    rcx = v5351;

    // 0x14091d59e: mov r9, r8
    r9 = v5351;

    // 0x14091d5d0: mov rdi, r11
    rdi = v4998;

    // 0x14091d5d3: xor rdi, rsi
    rdi = v5419;

    // 0x14091d5da: mov rcx, rdi
    rcx = v5430;

    // 0x14091d5e1: mov r8, rdi
    r8 = v5430;

    // 0x14091d60c: mov r8, r11
    r8 = v4998;

    // 0x14091d616: xor r8, rsi
    r8 = v5486;

    // 0x14091d61d: mov rcx, r8
    rcx = v5508;

    // 0x14091d624: mov r9, r8
    r9 = v5508;

    // 0x14091d658: mov r8, r11
    r8 = v4998;

    // 0x14091d65b: xor r8, rdi
    r8 = v5580;

    // 0x14091d662: mov rcx, r8
    rcx = v5591;

    // 0x14091d669: mov r9, r8
    r9 = v5591;

    // 0x14091d694: mov r11, rax
    r11 = v5652;

    // 0x14091d6a1: mov r8, qword ptr [rbp - 0x48]
    r8 = v2886;

    // 0x14091d6a5: mov rdi, r8
    rdi = v5663;

    // 0x14091d6a8: xor rdi, rsi
    rdi = t1;

    // 0x14091d6ab: imul rdi, rsi
    rdi = t2;

    // 0x14091d6af: mov rcx, rdi
    rcx = v5674;

    // 0x14091d6b2: shr rcx, 0x3c
    rcx = t3;

    // 0x14091d6b6: mov rax, rdi
    rax = v5674;

    // 0x14091d6b9: shr rax, 0x20
    rax = t4;

    // 0x14091d6bd: shr rax, cl
    rax = t5;

    // 0x14091d6c4: xor rax, rdi
    rax = t6;

    // 0x14091d6c7: imul rax, rsi
    rax = t7;

    // 0x14091d6d5: mov rsi, r8
    rsi = v5663;

    // 0x14091d6d8: mov r9, r8
    r9 = v5663;

    // 0x14091d6db: xor rsi, rdx
    rsi = t8;

    // 0x14091d6de: imul rsi, rdx
    rsi = t9;

    // 0x14091d6e2: mov rcx, rsi
    rcx = v5731;

    // 0x14091d6e5: shr rcx, 0x3c
    rcx = t10;

    // 0x14091d6e9: mov rdi, rsi
    rdi = v5731;

    // 0x14091d6ec: shr rdi, 0x20
    rdi = t11;

    // 0x14091d6f0: shr rdi, cl
    rdi = t12;

    // 0x14091d6f3: xor rdi, rsi
    rdi = t13;

    // 0x14091d6f6: imul rdi, rdx
    rdi = t14;

    // 0x14091d6fa: xor rdi, rax
    rdi = t15;

    // 0x14091d707: xor rdx, rdi
    rdx = t16;

    // 0x14091d714: xor r8, rdi
    r8 = t17;

    // 0x14091d717: imul r8, rdi
    r8 = t18;

    // 0x14091d71b: mov rcx, r8
    rcx = v5796;

    // 0x14091d71e: shr rcx, 0x3c
    rcx = t19;

    // 0x14091d722: mov rsi, r8
    rsi = v5796;

    // 0x14091d725: shr rsi, 0x20
    rsi = t20;

    // 0x14091d729: shr rsi, cl
    rsi = t21;

    // 0x14091d72c: xor rsi, r8
    rsi = t22;

    // 0x14091d72f: imul rsi, rdi
    rsi = t23;

    // 0x14091d733: xor rsi, rax
    rsi = t24;

    // 0x14091d740: mov r8, r9
    r8 = v5722;

    // 0x14091d743: mov r15, r9
    r15 = v5722;

    // 0x14091d746: xor r8, rdi
    r8 = t25;

    // 0x14091d749: imul r8, rdi
    r8 = t26;

    // 0x14091d74d: mov rcx, r8
    rcx = v5856;

    // 0x14091d750: shr rcx, 0x3c
    rcx = t27;

    // 0x14091d754: mov r9, r8
    r9 = v5856;

    // 0x14091d757: shr r9, 0x20
    r9 = t28;

    // 0x14091d75b: shr r9, cl
    r9 = t29;

    // 0x14091d768: xor rcx, rsi
    rcx = t30;

    // 0x14091d76b: or rcx, rdx
    rcx = t31;

    // 0x14091d76e: xor r9, r8
    r9 = t32;

    // 0x14091d771: imul r9, rdi
    r9 = t33;

    // 0x14091d775: xor r9, rax
    r9 = t34;

    // 0x14091d782: xor rsi, r9
    rsi = t35;

    // 0x14091d7a9: sub rdx, r11
    rdx = v5961;

    // 0x14091d7ac: imul rdx, rdi
    rdx = v5974;

    // 0x14091d7b0: or rsi, rcx
    rsi = t36;

    // 0x14091d7b8: sete cl
    rcx = t37;

    // 0x14091d7bb: and ecx, r14d
    rcx = t38;

    // 0x14091d7be: mov r8, rcx
    r8 = v5998;

    // 0x14091d7cf: mov rdi, r15
    rdi = v5847;

    // 0x14091d7d2: xor rdi, rsi
    rdi = t39;

    // 0x14091d7d5: imul rdi, rsi
    rdi = t40;

    // 0x14091d7d9: mov rcx, rdi
    rcx = v6029;

    // 0x14091d7dc: shr rcx, 0x3c
    rcx = t41;

    // 0x14091d7e0: mov r9, rdi
    r9 = v6029;

    // 0x14091d7e3: shr r9, 0x20
    r9 = t42;

    // 0x14091d7e7: shr r9, cl
    r9 = t43;

    // 0x14091d7ea: xor r9, rdi
    r9 = t44;

    // 0x14091d7ed: imul r9, rsi
    r9 = t45;

    // 0x14091d7f1: xor r9, rax
    r9 = t46;

    // 0x14091d7fb: add rdx, r11
    rdx = v5982;

    // 0x14091d7fe: mov rcx, r9
    rcx = v6069;

    // 0x14091d801: sub rcx, rdx
    rcx = t47;

    // 0x14091d80e: add rax, rcx
    rax = t48;

    // 0x14091d811: imul rax, r8
    rax = t49;

    // 0x14091d81f: mov r9, qword ptr [rbp - 0x50]
    r9 = v3034;

    // 0x14091d823: mov r8, r9
    r8 = v6121;

    // 0x14091d826: xor r8, rsi
    r8 = t50;

    // 0x14091d829: imul r8, rsi
    r8 = t51;

    // 0x14091d82d: mov rcx, r8
    rcx = v6132;

    // 0x14091d830: shr rcx, 0x3c
    rcx = t52;

    // 0x14091d834: mov rdi, r8
    rdi = v6132;

    // 0x14091d837: shr rdi, 0x20
    rdi = t53;

    // 0x14091d83b: shr rdi, cl
    rdi = t54;

    // 0x14091d83e: add rax, rdx
    rax = t55;

    // 0x14091d841: xor rdi, r8
    rdi = t56;

    // 0x14091d844: imul rdi, rsi
    rdi = t57;

    // 0x14091d852: mov r8, r9
    r8 = v6121;

    // 0x14091d855: xor r8, rdx
    r8 = t58;

    // 0x14091d858: imul r8, rdx
    r8 = t59;

    // 0x14091d85c: mov rcx, r8
    rcx = v6191;

    // 0x14091d85f: shr rcx, 0x3c
    rcx = t60;

    // 0x14091d863: mov rsi, r8
    rsi = v6191;

    // 0x14091d866: shr rsi, 0x20
    rsi = t61;

    // 0x14091d86a: shr rsi, cl
    rsi = t62;

    // 0x14091d86d: xor rsi, r8
    rsi = t63;

    // 0x14091d870: imul rsi, rdx
    rsi = t64;

    // 0x14091d877: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2916;

    // 0x14091d88b: sub r10, rax
    r10 = t65;

    // 0x14091d899: imul r10, rcx
    r10 = v6244;

    // 0x14091d89d: xor rdi, rsi
    rdi = t66;

    // 0x14091d8b0: sete r8b
    r8 = t67;

    // 0x14091d8b4: mov r14, r8
    r14 = v6304;

    // 0x14091d8c8: mov r8, r9
    r8 = v6121;

    // 0x14091d8cb: mov rbx, r9
    rbx = v6121;

    // 0x14091d8ce: xor r8, rdi
    r8 = t68;

    // 0x14091d8d1: imul r8, rdi
    r8 = t69;

    // 0x14091d8d5: mov rcx, r8
    rcx = v6332;

    // 0x14091d8d8: shr rcx, 0x3c
    rcx = t70;

    // 0x14091d8dc: mov r9, r8
    r9 = v6332;

    // 0x14091d8df: shr r9, 0x20
    r9 = t71;

    // 0x14091d8e3: shr r9, cl
    r9 = t72;

    // 0x14091d8e6: xor r9, r8
    r9 = t73;

    // 0x14091d8e9: imul r9, rdi
    r9 = t74;

    // 0x14091d8ed: xor r9, rsi
    r9 = t75;

    // 0x14091d8fd: sete r15b
    r15 = t76;

    // 0x14091d90f: mov r8, rbx
    r8 = v6323;

    // 0x14091d912: mov r12, rbx
    r12 = v6323;

    // 0x14091d915: xor r8, rdi
    r8 = t77;

    // 0x14091d918: imul r8, rdi
    r8 = t78;

    // 0x14091d91c: mov rcx, r8
    rcx = v6408;

    // 0x14091d91f: shr rcx, 0x3c
    rcx = t79;

    // 0x14091d923: mov r9, r8
    r9 = v6408;

    // 0x14091d926: shr r9, 0x20
    r9 = t80;

    // 0x14091d92a: shr r9, cl
    r9 = t81;

    // 0x14091d92d: xor r9, r8
    r9 = t82;

    // 0x14091d930: imul r9, rdi
    r9 = t83;

    // 0x14091d934: mov ebx, r14d
    rbx = t84;

    // 0x14091d937: and bl, r15b
    rbx = t85;

    // 0x14091d93a: and bl, r11b
    rbx = t86;

    // 0x14091d93d: xor r9, rsi
    r9 = t87;

    // 0x14091d94f: sete dil
    rdi = t88;

    // 0x14091d953: mov r15d, edi
    r15 = t89;

    // 0x14091d966: mov r8, r12
    r8 = v6399;

    // 0x14091d969: xor r8, rdi
    r8 = t90;

    // 0x14091d96c: imul r8, rdi
    r8 = t91;

    // 0x14091d970: mov rcx, r8
    rcx = v6512;

    // 0x14091d973: shr rcx, 0x3c
    rcx = t92;

    // 0x14091d977: mov r9, r8
    r9 = v6512;

    // 0x14091d97a: shr r9, 0x20
    r9 = t93;

    // 0x14091d97e: shr r9, cl
    r9 = t94;

    // 0x14091d981: xor r9, r8
    r9 = t95;

    // 0x14091d984: imul r9, rdi
    r9 = t96;

    // 0x14091d988: xor r9, rsi
    r9 = t97;

    // 0x14091d992: mov rcx, r9
    rcx = v6552;

    // 0x14091d995: sub rcx, rax
    rcx = t98;

    // 0x14091d998: sub rcx, r10
    rcx = t99;

    // 0x14091d9a9: add rsi, rcx
    rsi = t100;

    // 0x14091d9b6: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3019;

    // 0x14091d9ba: mov r9, rdx
    r9 = v6611;

    // 0x14091d9bd: xor r9, rdi
    r9 = v6609;

    // 0x14091d9c4: mov rcx, r9
    rcx = v6622;

    // 0x14091d9cb: mov r8, r9
    r8 = v6622;

    // 0x14091d9df: mov r14, rdx
    r14 = v6611;

    // 0x14091d9e2: xor r14, r11
    r14 = v6651;

    // 0x14091d9e9: mov rcx, r14
    rcx = v6662;

    // 0x14091d9f0: mov r12, r14
    r12 = v6662;

    // 0x14091da22: mov r11, rdx
    r11 = v6611;

    // 0x14091da25: xor r11, r9
    r11 = v6729;

    // 0x14091da2c: mov rcx, r11
    rcx = v6740;

    // 0x14091da33: mov r14, r11
    r14 = v6740;

    // 0x14091da5e: mov r14, rdx
    r14 = v6611;

    // 0x14091da61: xor r14, r9
    r14 = v6796;

    // 0x14091da68: mov rcx, r14
    rcx = v6807;

    // 0x14091da6f: mov r12, r14
    r12 = v6807;

    // 0x14091da93: movzx edi, bl
    rdi = t101;

    // 0x14091da96: and edi, r15d
    rdi = t102;

    // 0x14091da9d: imul rsi, rdi
    rsi = t103;

    // 0x14091daa1: mov r12, qword ptr [rbp - 0x30]
    r12 = v2954;

    // 0x14091daab: lea rdi, [r10 + rsi]
    rdi = t104;

    // 0x14091daaf: mov rax, qword ptr [rbp - 0x60]
    rax = v6161;

    // 0x14091dab3: add rdi, rax
    rdi = t105;

    // 0x14091dac0: sub r9, rdi
    r9 = t106;

    // 0x14091daca: imul r9, rbx
    r9 = v6922;

    // 0x14091dade: mov r11, qword ptr [rbp - 0x70]
    r11 = v5041;

    // 0x14091daf7: mov r10, qword ptr [rbp - 0x68]
    r10 = v5101;

    // 0x14091db14: xor rdx, r11
    rdx = v6997;

    // 0x14091db1b: mov rcx, rdx
    rcx = v7006;

    // 0x14091db22: mov r10, rdx
    r10 = v7006;

    // 0x14091db3d: mov rcx, r10
    rcx = v7053;

    // 0x14091db40: sub rcx, rax
    rcx = t107;

    // 0x14091db43: sub rcx, qword ptr [rbp - 0x58]
    rcx = t108;

    // 0x14091db47: sub rcx, rsi
    rcx = t109;

    // 0x14091db4a: sub rcx, r9
    rcx = t110;

    // 0x14091db57: add rax, rcx
    rax = t111;

    // 0x14091db5a: add rdi, qword ptr [rbp - 0xe8]
    rdi = t112;

    // 0x14091db61: add rdi, r9
    rdi = t113;

    // 0x14091db6e: add rcx, rdi
    rcx = t114;

    // 0x14091db75: add rcx, rax
    rcx = v7133;

    // 0x14091db85: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3004;

    // 0x14091db8c: mov eax, ecx
    rax = t115;

    // 0x14091db8e: and eax, 0x625974
    rax = t116;

    // 0x14091db93: add eax, eax
    rax = t117;

    // 0x14091db99: mov edx, ecx
    rdx = t118;

    // 0x14091db9b: sub edx, eax
    rdx = t119;

    // 0x14091dba2: add edx, eax
    rdx = t120;

    // 0x14091dba9: and edx, edi
    rdx = t121;

    // 0x14091dbab: mov r10, rdx
    r10 = v7240;

    // 0x14091dbae: mov r12, rcx
    r12 = v7181;

    // 0x14091dbb1: shr r12, 0x1f
    r12 = t122;

    // 0x14091dbb5: mov rdx, rcx
    rdx = v7181;

    // 0x14091dbb8: shr rdx, 0x1e
    rdx = t123;

    // 0x14091dbbc: and edx, 0x46e9527d
    rdx = t124;

    // 0x14091dbc2: lea esi, [rcx + rax]
    rsi = t125;

    // 0x14091dbc5: and esi, edi
    rsi = t126;

    // 0x14091dbcc: setb r9b
    r9 = t127;

    // 0x14091dbd0: add r12d, r9d
    r12 = t128;

    // 0x14091dbd3: mov eax, r12d
    rax = t128;

    // 0x14091dbd6: sub eax, edx
    rax = t129;

    // 0x14091dbe5: seta r14b
    r14 = t130;

    // 0x14091dbe9: sub eax, r14d
    rax = t131;

    // 0x14091dbf5: lea r8d, [rax + rsi]
    r8 = t132;

    // 0x14091dc00: mov eax, r8d
    rax = t132;

    // 0x14091dc03: and eax, edi
    rax = t133;

    // 0x14091dc05: mov r11d, eax
    r11 = t133;

    // 0x14091dc0b: mov rax, r8
    rax = v7374;

    // 0x14091dc0e: shl rax, 0x1f
    rax = t134;

    // 0x14091dc12: or rax, r10
    rax = t135;

    // 0x14091dc15: mov r13, rcx
    r13 = v7181;

    // 0x14091dc18: mov r8, rcx
    r8 = v7181;

    // 0x14091dc1b: shr r13, 0x3e
    r13 = t136;

    // 0x14091dc1f: lea ecx, [r12 + rsi]
    rcx = t137;

    // 0x14091dc23: and ecx, edi
    rcx = t138;

    // 0x14091dc27: setb sil
    rsi = t139;

    // 0x14091dc32: sete r12b
    r12 = t140;

    // 0x14091dc36: and r9b, r12b
    r9 = t141;

    // 0x14091dc39: or r9b, sil
    r9 = t142;

    // 0x14091dc3f: seta cl
    rcx = t143;

    // 0x14091dc4c: mov r10, qword ptr [rbp - 0x78]
    r10 = v5161;

    // 0x14091dc58: add edx, r14d
    rdx = t144;

    // 0x14091dc5b: neg edx
    rdx = t145;

    // 0x14091dc63: sete dl
    rdx = t146;

    // 0x14091dc66: add r9b, r13b
    r9 = t147;

    // 0x14091dc69: and r14b, dl
    r14 = t148;

    // 0x14091dc6c: or r14b, cl
    r14 = t149;

    // 0x14091dc74: mov r11, r8
    r11 = v7424;

    // 0x14091dc77: sbb r9b, r14b
    r9 = t150;

    // 0x14091dc84: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5221;

    // 0x14091dc8c: movzx ecx, r9b
    rcx = t151;

    // 0x14091dc90: shl rcx, 0x3e
    rcx = t152;

    // 0x14091dc9e: and rax, rdx
    rax = t153;

    // 0x14091dca1: or rax, rcx
    rax = t154;

    // 0x14091dcaf: shr rax, cl
    rax = t155;

    // 0x14091dcbc: mov r13, qword ptr [rbp - 0x20]
    r13 = v6875;

    // 0x14091dcc0: or rcx, r13
    rcx = v7627;

    // 0x14091dcca: mov r8, qword ptr [rbp - 0x48]
    r8 = v2886;

    // 0x14091dcce: sub r8, rax
    r8 = t156;

    // 0x14091dcd1: mov rsi, r8
    rsi = v7649;

    // 0x14091dcd4: imul rsi, rcx
    rsi = t157;

    // 0x14091dcd8: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2991;

    // 0x14091dcdf: mov rbx, rdx
    rbx = v7663;

    // 0x14091dce2: sub rbx, rax
    rbx = t158;

    // 0x14091dce5: add rax, rsi
    rax = t159;

    // 0x14091dce8: sub rbx, rsi
    rbx = t160;

    // 0x14091dceb: sub r8, rsi
    r8 = t161;

    // 0x14091dcee: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6930;

    // 0x14091dcf2: imul rbx, rcx
    rbx = v7683;

    // 0x14091dcf6: add rax, rbx
    rax = t162;

    // 0x14091dcf9: sub r8, rbx
    r8 = t163;

    // 0x14091dd00: add r8, rax
    r8 = v7705;

    // 0x14091dd07: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2978;

    // 0x14091dd0e: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v6982;

    // 0x14091dd15: sub rsi, rbx
    rsi = v7744;

    // 0x14091dd18: mov rax, qword ptr [rbp - 0x38]
    rax = v5998;

    // 0x14091dd1c: or rax, qword ptr [rbp - 0x10]
    rax = t164;

    // 0x14091dd20: mov r14, rax
    r14 = v7758;

    // 0x14091dd23: mov r10, rax
    r10 = v7758;

    // 0x14091dd2a: mov r12, qword ptr [rbp - 0x28]
    r12 = v6263;

    // 0x14091dd2e: or r14, r12
    r14 = t165;

    // 0x14091dd31: mov rax, rcx
    rax = v7699;

    // 0x14091dd34: or rax, r15
    rax = v7789;

    // 0x14091dd37: or rax, r13
    rax = t166;

    // 0x14091dd3a: mov r8, r13
    r8 = v7627;

    // 0x14091dd3d: mov r13, r14
    r13 = v7782;

    // 0x14091dd40: or r13, rax
    r13 = t167;

    // 0x14091dd43: imul rsi, r13
    rsi = t168;

    // 0x14091dd47: add rsi, rbx
    rsi = v7816;

    // 0x14091dd51: sub rdx, rdi
    rdx = v7663;

    // 0x14091dd54: mov rsi, rdx
    rsi = v7839;

    // 0x14091dd57: mov rcx, rdx
    rcx = v7839;

    // 0x14091dd5a: imul rsi, r10
    rsi = t169;

    // 0x14091dd5e: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v3112;

    // 0x14091dd65: sub rbx, rdi
    rbx = v7855;

    // 0x14091dd68: lea rdx, [rsi + rdi]
    rdx = v7851;

    // 0x14091dd6c: sub rbx, rsi
    rbx = t170;

    // 0x14091dd6f: sub rcx, rsi
    rcx = t171;

    // 0x14091dd72: imul rbx, r12
    rbx = v7867;

    // 0x14091dd76: add rdx, rbx
    rdx = t172;

    // 0x14091dd79: sub rcx, rbx
    rcx = t173;

    // 0x14091dd7c: imul rcx, rax
    rcx = t174;

    // 0x14091dd80: add rcx, rdx
    rcx = t175;

    // 0x14091dd8a: mov r10, r11
    r10 = v7555;

    // 0x14091dd8d: mov rax, qword ptr [rbp - 0x100]
    rax = v6965;

    // 0x14091dd94: sub r11, rax
    r11 = v7555;

    // 0x14091dd97: imul r11, r13
    r11 = t176;

    // 0x14091dd9b: add r11, rax
    r11 = v7938;

    // 0x14091dd9e: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3034;

    // 0x14091dda2: imul edx, edi, 0x9eacabd3
    rdx = t177;

    // 0x14091dda8: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3019;

    // 0x14091ddac: sub rbx, rdx
    rbx = t178;

    // 0x14091ddaf: or r14, r8
    r14 = t179;

    // 0x14091ddb2: imul r14, rbx
    r14 = t180;

    // 0x14091ddb6: mov rax, qword ptr [rbp - 0x88]
    rax = v4717;

    // 0x14091ddbd: sub rax, rdx
    rax = t181;

    // 0x14091ddc0: sub rax, r14
    rax = t182;

    // 0x14091ddcd: add rsi, rax
    rsi = t183;

    // 0x14091ddd0: add rdx, r14
    rdx = t184;

    // 0x14091ddd3: sub rbx, r14
    rbx = t185;

    // 0x14091ddd6: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6930;

    // 0x14091ddda: imul rsi, rcx
    rsi = v7998;

    // 0x14091ddde: add rdx, rsi
    rdx = t186;

    // 0x14091dde1: sub rbx, rsi
    rbx = t187;

    // 0x14091dde4: mov r8, r15
    r8 = v7035;

    // 0x14091ddf2: add rbx, rdx
    rbx = v8028;

    // 0x14091ddf9: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3021;

    // 0x14091de00: mov rax, qword ptr [rbp - 0x78]
    rax = v7491;

    // 0x14091de04: sub rdx, rax
    rdx = v8080;

    // 0x14091de07: imul rdx, r13
    rdx = t188;

    // 0x14091de0b: add rdx, rax
    rdx = v8092;

    // 0x14091de15: mov rdx, rdi
    rdx = v7950;

    // 0x14091de18: mov rax, qword ptr [rbp - 0x140]
    rax = v4934;

    // 0x14091de1f: sub rdx, rax
    rdx = v8115;

    // 0x14091de22: imul rdx, r13
    rdx = t189;

    // 0x14091de26: add rdx, rax
    rdx = v8127;

    // 0x14091de2d: mov r12, qword ptr [rbp - 0x160]
    r12 = v3047;

    // 0x14091de34: mov rax, qword ptr [rbp - 0x90]
    rax = v4870;

    // 0x14091de3b: sub r12, rax
    r12 = v8150;

    // 0x14091de3e: imul r12, r13
    r12 = t190;

    // 0x14091de42: add r12, rax
    r12 = v8162;

    // 0x14091de45: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3060;

    // 0x14091de4c: mov rax, qword ptr [rbp - 0x128]
    rax = v4998;

    // 0x14091de53: sub rdx, rax
    rdx = v8174;

    // 0x14091de56: imul rdx, r13
    rdx = t191;

    // 0x14091de5a: add rdx, rax
    rdx = v8186;

    // 0x14091de5d: mov r13, rdx
    r13 = v8190;

    // 0x14091de6a: mov rbx, qword ptr [rbp - 0x170]
    rbx = v3086;

    // 0x14091de71: sub rbx, rdx
    rbx = v8204;

    // 0x14091de79: mov rax, qword ptr [rbp - 0x178]
    rax = v3073;

    // 0x14091de80: sbb rax, r14
    rax = v8216;

    // 0x14091de83: mov esi, dword ptr [rbp - 0xcc]
    rsi = t192;

    // 0x14091de89: and sil, byte ptr [rbp - 2]
    rsi = t193;

    // 0x14091de8d: and sil, byte ptr [rbp - 0xb0]
    rsi = t194;

    // 0x14091de94: movzx esi, sil
    rsi = t195;

    // 0x14091de98: mov rdi, qword ptr [rbp - 0x118]
    rdi = v6304;

    // 0x14091de9f: and edi, esi
    rdi = t196;

    // 0x14091dea4: mov r15, rcx
    r15 = v8022;

    // 0x14091deaf: or r9, r8
    r9 = v8268;

    // 0x14091deb2: or r9, rdi
    r9 = t197;

    // 0x14091debd: add r9, rdx
    r9 = v8202;

    // 0x14091dec3: mov r14, rax
    r14 = v8305;

    // 0x14091dec6: mov rax, qword ptr [rbp - 0x60]
    rax = v7195;

    // 0x14091deca: neg eax
    rax = t198;

    // 0x14091decc: lea esi, [r10 + rax]
    rsi = t199;

    // 0x14091ded0: add esi, 0x40625973
    rsi = t200;

    // 0x14091ded6: mov rax, qword ptr [rbp - 0x108]
    rax = v7374;

    // 0x14091dedd: or eax, 0x1fffffff
    rax = t201;

    // 0x14091dee2: mov r10, qword ptr [rbp - 0x58]
    r10 = v7352;

    // 0x14091dee6: lea edx, [r10 + 0x374a93d]
    rdx = t202;

    // 0x14091deed: sub edx, eax
    rdx = t203;

    // 0x14091deef: mov rdi, rax
    rdi = v8341;

    // 0x14091def2: mov ebx, edx
    rbx = t203;

    // 0x14091def9: and ebx, eax
    rbx = t204;

    // 0x14091defb: shl rdx, 0x1f
    rdx = t205;

    // 0x14091deff: mov rcx, qword ptr [rbp - 0x110]
    rcx = v7247;

    // 0x14091df06: or rdx, rcx
    rdx = t206;

    // 0x14091df09: and esi, eax
    rsi = t207;

    // 0x14091df10: seta r8b
    r8 = t208;

    // 0x14091df14: lea esi, [r10 + r8]
    rsi = t209;

    // 0x14091df18: add esi, 0x374a93d
    rsi = t210;

    // 0x14091df1e: and esi, eax
    rsi = t211;

    // 0x14091df22: seta bl
    rbx = t212;

    // 0x14091df25: add edi, r8d
    rdi = t213;

    // 0x14091df28: neg edi
    rdi = t214;

    // 0x14091df30: sete dil
    rdi = t215;

    // 0x14091df34: and r8b, dil
    r8 = t216;

    // 0x14091df37: or r8b, bl
    r8 = t217;

    // 0x14091df47: mov rax, qword ptr [rbp - 0x148]
    rax = v5281;

    // 0x14091df52: mov rax, qword ptr [rbp - 0x158]
    rax = v2673;

    // 0x14091df59: mov rbx, qword ptr [rbp - 0x70]
    rbx = v7145;

    // 0x14091df60: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7725;

    // 0x14091df68: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7820;

    // 0x14091df73: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7907;

    // 0x14091df85: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8061;

    // 0x14091df90: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v8096;

    // 0x14091df9e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8131;

    // 0x14091dfc5: mov r12, rax
    r12 = v8502;

    // 0x14091dfc8: sbb r8b, 0
    r8 = t218;

    // 0x14091dfd6: and rdx, rax
    rdx = t219;

    // 0x14091dfd9: neg r8b
    r8 = t220;

    // 0x14091dfdc: movzx eax, r8b
    rax = t221;

    // 0x14091dfe0: shl rax, 0x3e
    rax = t222;

    // 0x14091dfe4: or rdx, rax
    rdx = t223;

    // 0x14091dfe7: mov rdi, qword ptr [rbp - 0x180]
    rdi = v3099;

    // 0x14091dfee: sub rdi, rdx
    rdi = t224;

    // 0x14091dff1: mov r8, qword ptr [rbp - 0xa0]
    r8 = v7629;

    // 0x14091dff8: imul r8, rdi
    r8 = t225;

    // 0x14091dffc: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4358;

    // 0x14091e003: sub rcx, rdx
    rcx = t226;

    // 0x14091e006: lea rax, [r8 + rdx]
    rax = t227;

    // 0x14091e00a: sub rcx, r8
    rcx = t228;

    // 0x14091e00d: mov rdx, rdi
    rdx = v8697;

    // 0x14091e010: sub rdx, r8
    rdx = t229;

    // 0x14091e013: imul rcx, r15
    rcx = v8723;

    // 0x14091e017: add rax, rcx
    rax = t230;

    // 0x14091e01a: sub rdx, rcx
    rdx = t231;

    // 0x14091e01d: mov r10, qword ptr [rbp - 0xf0]
    r10 = v7035;

    // 0x14091e028: add rdx, rax
    rdx = v8745;

    // 0x14091e03d: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2820;

    // 0x14091e047: sub rax, rsi
    rax = v8790;

    // 0x14091e057: mov r14, qword ptr [rbp - 0x80]
    r14 = v7758;

    // 0x14091e05b: imul rcx, r14
    rcx = t232;

    // 0x14091e05f: add rcx, rsi
    rcx = v8817;

    // 0x14091e062: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2805;

    // 0x14091e069: mov rax, rsi
    rax = v8829;

    // 0x14091e06c: sub rax, rcx
    rax = t233;

    // 0x14091e06f: add rax, qword ptr [rbp - 0x30]
    rax = t234;

    // 0x14091e073: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3112;

    // 0x14091e07a: sub rdx, rcx
    rdx = t235;

    // 0x14091e07d: mov r11, qword ptr [rbp - 0x20]
    r11 = v6875;

    // 0x14091e081: imul rdx, r11
    rdx = t236;

    // 0x14091e085: add rcx, rdx
    rcx = t237;

    // 0x14091e088: sub rax, rdx
    rax = t238;

    // 0x14091e095: add rdx, rax
    rdx = t239;

    // 0x14091e09c: add rdx, rcx
    rdx = v8865;

    // 0x14091e0b4: mov r9, qword ptr [rbp - 0x120]
    r9 = v6552;

    // 0x14091e0bb: add r9, rsi
    r9 = t240;

    // 0x14091e0be: mov r8, qword ptr [rbp - 0xd8]
    r8 = v2818;

    // 0x14091e0e6: imul rsi, qword ptr [rbp - 0x10]
    rsi = v8957;

    // 0x14091e0eb: add rcx, qword ptr [rbp - 0x130]
    rcx = t241;

    // 0x14091e0f2: sub rcx, rsi
    rcx = t242;

    // 0x14091e0ff: add rdi, rcx
    rdi = t243;

    // 0x14091e102: imul rdi, qword ptr [rbp - 0x38]
    rdi = t244;

    // 0x14091e107: mov rcx, r9
    rcx = v8925;

    // 0x14091e10a: sub rcx, rax
    rcx = t245;

    // 0x14091e10d: sub rcx, rsi
    rcx = t246;

    // 0x14091e110: sub rcx, rdi
    rcx = t247;

    // 0x14091e113: mov r9, rcx
    r9 = v9017;

    // 0x14091e120: add rcx, r9
    rcx = t248;

    // 0x14091e126: add rsi, rdi
    rsi = t249;

    // 0x14091e133: add rax, rsi
    rax = t250;

    // 0x14091e136: imul rcx, r11
    rcx = t251;

    // 0x14091e13a: add rax, rcx
    rax = t252;

    // 0x14091e145: add rdx, qword ptr [rbp - 0x138]
    rdx = v8939;

    // 0x14091e15e: imul rax, r14
    rax = t253;

    // 0x14091e173: imul rdi, r14
    rdi = t254;

    // 0x14091e181: add rcx, rdi
    rcx = t255;

    // 0x14091e184: imul rcx, qword ptr [rbp - 0x28]
    rcx = v9127;

    // 0x14091e189: sub rdi, rcx
    rdi = t256;

    // 0x14091e196: add rdx, rdi
    rdx = t257;

    // 0x14091e199: imul rdx, r11
    rdx = t258;

    // 0x14091e19d: sub rdi, rdx
    rdi = t259;

    // 0x14091e1aa: add rsi, rdi
    rsi = t260;

    // 0x14091e1ad: imul rsi, r15
    rsi = v9171;

    // 0x14091e1b1: sub rdi, rsi
    rdi = t261;

    // 0x14091e1b4: mov r9, rdi
    r9 = v9183;

    // 0x14091e1c1: add rdi, r9
    rdi = t262;

    // 0x14091e1c8: add rax, r8
    rax = t263;

    // 0x14091e1cb: add rax, rcx
    rax = t264;

    // 0x14091e1ce: add rax, rdx
    rax = t265;

    // 0x14091e1d1: add rax, rsi
    rax = t266;

    // 0x14091e1d4: add rax, rdi
    rax = v9231;

    // 0x14091e1e1: add rcx, rax
    rcx = t267;

    // 0x14091e1e4: add rcx, rbx
    rcx = t268;

    // 0x14091e1ee: pop rbp
    rbp = v2057;

    // 0x14047445b: mov rsp, r12
    rsp = v8650;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8517;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8530;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8543;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7942;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8567;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8580;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8593;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8166;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8198;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8767;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14047446b: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t269;
    *(uint8_t*)0x7fff001fee4e = t270;
    *(uint8_t*)0x7fff001fee4d = t271;
    *(uint8_t*)0x7fff001fee4c = t272;
    *(uint8_t*)0x7fff001fee4b = t273;
    *(uint8_t*)0x7fff001fee4a = t274;
    *(uint8_t*)0x7fff001fee49 = t275;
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
    *(uint8_t*)0x7fff001fee77 = t276;
    *(uint8_t*)0x7fff001fee76 = t277;
    *(uint8_t*)0x7fff001fee75 = t278;
    *(uint8_t*)0x7fff001fee74 = t279;
    *(uint8_t*)0x7fff001fee73 = t280;
    *(uint8_t*)0x7fff001fee72 = t281;
    *(uint8_t*)0x7fff001fee71 = t282;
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
    *(uint8_t*)0x7fff001fee97 = t283;
    *(uint8_t*)0x7fff001fee96 = t284;
    *(uint8_t*)0x7fff001fee95 = t285;
    *(uint8_t*)0x7fff001fee94 = t286;
    *(uint8_t*)0x7fff001fee93 = t287;
    *(uint8_t*)0x7fff001fee92 = t288;
    *(uint8_t*)0x7fff001fee91 = t289;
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
    *(uint8_t*)0x7fff001feecf = t290;
    *(uint8_t*)0x7fff001feece = t291;
    *(uint8_t*)0x7fff001feecd = t292;
    *(uint8_t*)0x7fff001feecc = t293;
    *(uint8_t*)0x7fff001feecb = t294;
    *(uint8_t*)0x7fff001feeca = t295;
    *(uint8_t*)0x7fff001feec9 = t296;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t297;
    *(uint8_t*)0x7fff001fee26 = t298;
    *(uint8_t*)0x7fff001fee25 = t299;
    *(uint8_t*)0x7fff001fee24 = t300;
    *(uint8_t*)0x7fff001fee23 = t301;
    *(uint8_t*)0x7fff001fee22 = t302;
    *(uint8_t*)0x7fff001fee21 = t303;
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
    *(uint8_t*)0x7fff001fef2f = t304;
    *(uint8_t*)0x7fff001fef2e = t305;
    *(uint8_t*)0x7fff001fef2d = t306;
    *(uint8_t*)0x7fff001fef2c = t307;
    *(uint8_t*)0x7fff001fef2b = t308;
    *(uint8_t*)0x7fff001fef2a = t309;
    *(uint8_t*)0x7fff001fef29 = t310;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t311;
    *(uint8_t*)0x7fff001fef3e = t312;
    *(uint8_t*)0x7fff001fef3d = t313;
    *(uint8_t*)0x7fff001fef3c = t314;
    *(uint8_t*)0x7fff001fef3b = t315;
    *(uint8_t*)0x7fff001fef3a = t316;
    *(uint8_t*)0x7fff001fef39 = t317;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t318;
    *(uint8_t*)0x7fff001fef46 = t319;
    *(uint8_t*)0x7fff001fef45 = t320;
    *(uint8_t*)0x7fff001fef44 = t321;
    *(uint8_t*)0x7fff001fef43 = t322;
    *(uint8_t*)0x7fff001fef42 = t323;
    *(uint8_t*)0x7fff001fef41 = t324;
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
    *(uint8_t*)0x7fff001fef67 = t325;
    *(uint8_t*)0x7fff001fef66 = t326;
    *(uint8_t*)0x7fff001fef65 = t327;
    *(uint8_t*)0x7fff001fef64 = t328;
    *(uint8_t*)0x7fff001fef63 = t329;
    *(uint8_t*)0x7fff001fef62 = t330;
    *(uint8_t*)0x7fff001fef61 = t331;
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
    *(uint8_t*)0x7fff001fef97 = t332;
    *(uint8_t*)0x7fff001fef96 = t333;
    *(uint8_t*)0x7fff001fef95 = t334;
    *(uint8_t*)0x7fff001fef94 = t335;
    *(uint8_t*)0x7fff001fef93 = t336;
    *(uint8_t*)0x7fff001fef92 = t337;
    *(uint8_t*)0x7fff001fef91 = t338;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t339;
    *(uint8_t*)0x7fff001fef9e = t340;
    *(uint8_t*)0x7fff001fef9d = t341;
    *(uint8_t*)0x7fff001fef9c = t342;
    *(uint8_t*)0x7fff001fef9b = t343;
    *(uint8_t*)0x7fff001fef9a = t344;
    *(uint8_t*)0x7fff001fef99 = t345;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t346;
    *(uint8_t*)0x7fff001fefb6 = t347;
    *(uint8_t*)0x7fff001fefb5 = t348;
    *(uint8_t*)0x7fff001fefb4 = t349;
    *(uint8_t*)0x7fff001fefb3 = t350;
    *(uint8_t*)0x7fff001fefb2 = t351;
    *(uint8_t*)0x7fff001fefb1 = t352;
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

    // 0x14041b615: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401d0451: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401d045f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1401d0474: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14091ccd9: push rbp
    *(uint8_t*)0x7fff001fee37 = t325;
    *(uint8_t*)0x7fff001fee36 = t326;
    *(uint8_t*)0x7fff001fee35 = t327;
    *(uint8_t*)0x7fff001fee34 = t328;
    *(uint8_t*)0x7fff001fee33 = t329;
    *(uint8_t*)0x7fff001fee32 = t330;
    *(uint8_t*)0x7fff001fee31 = t331;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14091cce8: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x71;
    *(uint8_t*)0x7fff001fed4d = 0x47;
    *(uint8_t*)0x7fff001fed4c = 0xcb;
    *(uint8_t*)0x7fff001fed4b = 0xc2;
    *(uint8_t*)0x7fff001fed4a = 0xbf;
    *(uint8_t*)0x7fff001fed49 = 0xc2;
    *(uint64_t*)0x7fff001fed48 = v2805;

    // 0x14091cd3b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x212fd49844a3d978;

    // 0x14091cd4a: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t353;
    *(uint8_t*)0x7fff001fedee = t354;
    *(uint8_t*)0x7fff001feded = t355;
    *(uint8_t*)0x7fff001fedec = t356;
    *(uint8_t*)0x7fff001fedeb = t357;
    *(uint8_t*)0x7fff001fedea = t358;
    *(uint8_t*)0x7fff001fede9 = t359;
    *(uint64_t*)0x7fff001fede8 = v2886;

    // 0x14091cd5a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x8161248f4b3d3650;

    // 0x14091cd64: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2916;

    // 0x14091cd75: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x8161248f4b3d364f;

    // 0x14091cd99: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v2978;

    // 0x14091cda5: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t360;
    *(uint8_t*)0x7fff001fed7e = t361;
    *(uint8_t*)0x7fff001fed7d = t362;
    *(uint8_t*)0x7fff001fed7c = t363;
    *(uint8_t*)0x7fff001fed7b = t364;
    *(uint8_t*)0x7fff001fed7a = t365;
    *(uint8_t*)0x7fff001fed79 = t366;
    *(uint64_t*)0x7fff001fed78 = v2991;

    // 0x14091cdb4: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t367;
    *(uint8_t*)0x7fff001fece6 = t368;
    *(uint8_t*)0x7fff001fece5 = t369;
    *(uint8_t*)0x7fff001fece4 = t370;
    *(uint8_t*)0x7fff001fece3 = t371;
    *(uint8_t*)0x7fff001fece2 = t372;
    *(uint8_t*)0x7fff001fece1 = t373;
    *(uint64_t*)0x7fff001fece0 = v3004;

    // 0x14091cdd3: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t374;
    *(uint8_t*)0x7fff001fed6e = t375;
    *(uint8_t*)0x7fff001fed6d = t376;
    *(uint8_t*)0x7fff001fed6c = t377;
    *(uint8_t*)0x7fff001fed6b = t378;
    *(uint8_t*)0x7fff001fed6a = t379;
    *(uint8_t*)0x7fff001fed69 = t380;
    *(uint64_t*)0x7fff001fed68 = v3021;

    // 0x14091cde2: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t381;
    *(uint8_t*)0x7fff001fede6 = t382;
    *(uint8_t*)0x7fff001fede5 = t383;
    *(uint8_t*)0x7fff001fede4 = t384;
    *(uint8_t*)0x7fff001fede3 = t385;
    *(uint8_t*)0x7fff001fede2 = t386;
    *(uint8_t*)0x7fff001fede1 = t387;
    *(uint64_t*)0x7fff001fede0 = v3034;

    // 0x14091cdee: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t388;
    *(uint8_t*)0x7fff001fecd6 = t389;
    *(uint8_t*)0x7fff001fecd5 = t390;
    *(uint8_t*)0x7fff001fecd4 = t391;
    *(uint8_t*)0x7fff001fecd3 = t392;
    *(uint8_t*)0x7fff001fecd2 = t393;
    *(uint8_t*)0x7fff001fecd1 = t394;
    *(uint64_t*)0x7fff001fecd0 = v3047;

    // 0x14091cdfd: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t395;
    *(uint8_t*)0x7fff001fecce = t396;
    *(uint8_t*)0x7fff001feccd = t397;
    *(uint8_t*)0x7fff001feccc = t398;
    *(uint8_t*)0x7fff001feccb = t399;
    *(uint8_t*)0x7fff001fecca = t400;
    *(uint8_t*)0x7fff001fecc9 = t401;
    *(uint64_t*)0x7fff001fecc8 = v3060;

    // 0x14091ce0c: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3073;

    // 0x14091ce1b: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3086;

    // 0x14091ce2a: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t402;
    *(uint8_t*)0x7fff001fecb6 = t403;
    *(uint8_t*)0x7fff001fecb5 = t404;
    *(uint8_t*)0x7fff001fecb4 = t405;
    *(uint8_t*)0x7fff001fecb3 = t406;
    *(uint8_t*)0x7fff001fecb2 = t407;
    *(uint8_t*)0x7fff001fecb1 = t408;
    *(uint64_t*)0x7fff001fecb0 = v3099;

    // 0x14091ce39: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xf3;
    *(uint8_t*)0x7fff001fed56 = 0x4;
    *(uint8_t*)0x7fff001fed55 = 0x33;
    *(uint8_t*)0x7fff001fed54 = 0xd;
    *(uint8_t*)0x7fff001fed53 = 0xf6;
    *(uint8_t*)0x7fff001fed52 = 0x72;
    *(uint8_t*)0x7fff001fed51 = 0x3c;
    *(uint64_t*)0x7fff001fed50 = v3112;

    // 0x14091cfd9: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v2818;

    // 0x14091cff3: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v2954;

    // 0x14091cffb: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3606;

    // 0x14091d01b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x9e08d2c676f1e1ac;

    // 0x14091d021: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3647;

    // 0x14091d028: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3017;

    // 0x14091d02f: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3673;

    // 0x14091d0a2: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0xc6;
    *(uint8_t*)0x7fff001fed8e = 0x7b;
    *(uint8_t*)0x7fff001fed8d = 0x5f;
    *(uint8_t*)0x7fff001fed8c = 0xcf;
    *(uint8_t*)0x7fff001fed8b = 0xb6;
    *(uint8_t*)0x7fff001fed8a = 0x75;
    *(uint8_t*)0x7fff001fed89 = 0xa8;
    *(uint64_t*)0x7fff001fed88 = v2820;

    // 0x14091d0ac: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3829;

    // 0x14091d0d0: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3874;

    // 0x14091d0e5: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3019;

    // 0x14091d113: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v3959;

    // 0x14091d16d: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v4070;

    // 0x14091d189: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v4094;

    // 0x14091d192: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14091d19e: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v2673;

    // 0x14091d1d3: cmp qword ptr [rbp - 0x88], rdi
    *(bytes<0>*)<sym> = v3959;

    // 0x14091d1e7: movdqu xmmword ptr [rax + r14], xmm0
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint128_t*)0x7fff001feca0 = 0x0;

    // 0x14091d1ed: cmp r15, rdi
    *(bytes<0>*)<sym> = v4038;

    // 0x14091d20c: cmp rsi, r9
    *(bytes<0>*)<sym> = v4054;

    // 0x14091d233: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x10;
    *(uint8_t*)0x7fff001fed9e = 0xc;
    *(uint8_t*)0x7fff001fed9d = 0x9b;
    *(uint8_t*)0x7fff001fed9c = 0x40;
    *(uint8_t*)0x7fff001fed9b = 0x97;
    *(uint8_t*)0x7fff001fed9a = 0xdb;
    *(uint8_t*)0x7fff001fed99 = 0x5b;
    *(uint64_t*)0x7fff001fed98 = v4358;

    // 0x14091d34d: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14091d361: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x9a;
    *(uint8_t*)0x7fff001fedae = 0x90;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x81;
    *(uint8_t*)0x7fff001fedab = 0x8a;
    *(uint8_t*)0x7fff001fedaa = 0xf3;
    *(uint8_t*)0x7fff001feda9 = 0x7e;
    *(uint64_t*)0x7fff001feda8 = v4717;

    // 0x14091d3a8: mov qword ptr [rcx + r8], rax
    *(uint8_t*)0x7fff001ff00f = 0x10;
    *(uint8_t*)0x7fff001ff00e = 0xc;
    *(uint8_t*)0x7fff001ff00d = 0x9b;
    *(uint8_t*)0x7fff001ff00c = 0x40;
    *(uint8_t*)0x7fff001ff00b = 0x97;
    *(uint8_t*)0x7fff001ff00a = 0xdb;
    *(uint8_t*)0x7fff001ff009 = 0x5b;
    *(uint64_t*)0x7fff001ff008 = v4790;

    // 0x14091d3f7: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4870;

    // 0x14091d436: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4934;

    // 0x14091d49f: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v5041;

    // 0x14091d4cd: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x77;
    *(uint8_t*)0x7fff001fedce = 0x88;
    *(uint8_t*)0x7fff001fedcd = 0x9a;
    *(uint8_t*)0x7fff001fedcc = 0xd9;
    *(uint64_t*)0x7fff001fedc8 = v5101;

    // 0x14091d4fb: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v5161;

    // 0x14091d529: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v5221;

    // 0x14091d557: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0xa5;
    *(uint8_t*)0x7fff001fecee = 0xf9;
    *(uint8_t*)0x7fff001feced = 0x67;
    *(uint8_t*)0x7fff001fecec = 0xc5;
    *(uint8_t*)0x7fff001feceb = 0x3c;
    *(uint8_t*)0x7fff001fecea = 0x62;
    *(uint8_t*)0x7fff001fece9 = 0x61;
    *(uint64_t*)0x7fff001fece8 = v5281;

    // 0x14091d60f: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4998;

    // 0x14091d687: cmp r9, rax
    *(bytes<0>*)<sym> = 0xd1924bf3db4ea6f5;

    // 0x14091d78b: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x2;

    // 0x14091d794: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5943;

    // 0x14091d7a2: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5703;

    // 0x14091d7bb: and ecx, r14d
    *(bytes<0>*)<sym> = t409;

    // 0x14091d7c1: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t410;
    *(uint8_t*)0x7fff001fedfe = t411;
    *(uint8_t*)0x7fff001fedfd = t412;
    *(uint8_t*)0x7fff001fedfc = t413;
    *(uint8_t*)0x7fff001fedfb = t414;
    *(uint8_t*)0x7fff001fedfa = t415;
    *(uint8_t*)0x7fff001fedf9 = t416;
    *(uint64_t*)0x7fff001fedf8 = v5998;

    // 0x14091d7f4: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t417;
    *(uint8_t*)0x7fff001fed06 = t418;
    *(uint8_t*)0x7fff001fed05 = t419;
    *(uint8_t*)0x7fff001fed04 = t420;
    *(uint8_t*)0x7fff001fed03 = t421;
    *(uint8_t*)0x7fff001fed02 = t422;
    *(uint8_t*)0x7fff001fed01 = t423;
    *(uint64_t*)0x7fff001fed00 = v6069;

    // 0x14091d88e: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t424;
    *(uint8_t*)0x7fff001fedd6 = t425;
    *(uint8_t*)0x7fff001fedd5 = t426;
    *(uint8_t*)0x7fff001fedd4 = t427;
    *(uint8_t*)0x7fff001fedd3 = t428;
    *(uint8_t*)0x7fff001fedd2 = t429;
    *(uint8_t*)0x7fff001fedd1 = t430;
    *(uint64_t*)0x7fff001fedd0 = v6161;

    // 0x14091d895: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6263;

    // 0x14091d8ad: cmp rdi, rcx
    *(bytes<0>*)<sym> = t431;

    // 0x14091d8b7: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6304;

    // 0x14091d8fa: cmp r9, rcx
    *(bytes<0>*)<sym> = t432;

    // 0x14091d901: mov byte ptr [rbp - 2], r15b
    *(uint8_t*)0x7fff001fee2e = t433;
    *(uint8_t*)0x7fff001fee2e = t433;

    // 0x14091d934: mov ebx, r14d
    *(bytes<0>*)<sym> = t434;

    // 0x14091d94c: cmp r9, rcx
    *(bytes<0>*)<sym> = t435;

    // 0x14091d953: mov r15d, edi
    *(bytes<0>*)<sym> = t436;

    // 0x14091d956: mov dword ptr [rbp - 0xcc], edi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = t437;
    *(uint32_t*)0x7fff001fed64 = t436;

    // 0x14091d98b: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t438;
    *(uint8_t*)0x7fff001fed16 = t439;
    *(uint8_t*)0x7fff001fed15 = t440;
    *(uint8_t*)0x7fff001fed14 = t441;
    *(uint8_t*)0x7fff001fed13 = t442;
    *(uint8_t*)0x7fff001fed12 = t443;
    *(uint8_t*)0x7fff001fed11 = t444;
    *(uint64_t*)0x7fff001fed10 = v6552;

    // 0x14091d99b: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t445;
    *(uint8_t*)0x7fff001fedde = t446;
    *(uint8_t*)0x7fff001feddd = t447;
    *(uint8_t*)0x7fff001feddc = t448;
    *(uint8_t*)0x7fff001feddb = t449;
    *(uint8_t*)0x7fff001fedda = t450;
    *(uint8_t*)0x7fff001fedd9 = t451;
    *(uint64_t*)0x7fff001fedd8 = v6276;

    // 0x14091da93: movzx edi, bl
    *(bytes<0>*)<sym> = t452;
    *(bytes<0>*)<sym> = t453;

    // 0x14091da96: and edi, r15d
    *(bytes<0>*)<sym> = t454;

    // 0x14091da99: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t455;
    *(uint8_t*)0x7fff001fee16 = t456;
    *(uint8_t*)0x7fff001fee15 = t457;
    *(uint8_t*)0x7fff001fee14 = t458;
    *(uint8_t*)0x7fff001fee13 = t459;
    *(uint8_t*)0x7fff001fee12 = t460;
    *(uint8_t*)0x7fff001fee11 = t461;
    *(uint64_t*)0x7fff001fee10 = v6875;

    // 0x14091dac6: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6930;

    // 0x14091dae6: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6965;

    // 0x14091daff: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6982;

    // 0x14091db39: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x7d;
    *(uint8_t*)0x7fff001fee06 = 0xbb;
    *(uint8_t*)0x7fff001fee05 = 0xba;
    *(uint8_t*)0x7fff001fee04 = 0xf1;
    *(uint8_t*)0x7fff001fee03 = 0xfc;
    *(uint8_t*)0x7fff001fee02 = 0x33;
    *(uint8_t*)0x7fff001fee01 = 0x37;
    *(uint64_t*)0x7fff001fee00 = v7053;

    // 0x14091db78: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t462;
    *(uint8_t*)0x7fff001fedc6 = t463;
    *(uint8_t*)0x7fff001fedc5 = t464;
    *(uint8_t*)0x7fff001fedc4 = t465;
    *(uint8_t*)0x7fff001fedc3 = t466;
    *(uint8_t*)0x7fff001fedc2 = t467;
    *(uint8_t*)0x7fff001fedc1 = t468;
    *(uint64_t*)0x7fff001fedc0 = v7145;

    // 0x14091db8c: mov eax, ecx
    *(bytes<0>*)<sym> = t469;

    // 0x14091db8e: and eax, 0x625974
    *(bytes<0>*)<sym> = t470;

    // 0x14091db93: add eax, eax
    *(bytes<0>*)<sym> = t471;

    // 0x14091db95: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t472;
    *(uint8_t*)0x7fff001fedd6 = t473;
    *(uint8_t*)0x7fff001fedd5 = t474;
    *(uint8_t*)0x7fff001fedd4 = t475;
    *(uint8_t*)0x7fff001fedd3 = t476;
    *(uint8_t*)0x7fff001fedd2 = t477;
    *(uint8_t*)0x7fff001fedd1 = t478;
    *(uint64_t*)0x7fff001fedd0 = v7195;

    // 0x14091db99: mov edx, ecx
    *(bytes<0>*)<sym> = t469;

    // 0x14091db9b: sub edx, eax
    *(bytes<0>*)<sym> = t479;

    // 0x14091dba2: add edx, eax
    *(bytes<0>*)<sym> = t480;

    // 0x14091dba9: and edx, edi
    *(bytes<0>*)<sym> = t481;

    // 0x14091dbbc: and edx, 0x46e9527d
    *(bytes<0>*)<sym> = t482;

    // 0x14091dbc2: lea esi, [rcx + rax]
    *(bytes<0>*)<sym> = t483;

    // 0x14091dbc5: and esi, edi
    *(bytes<0>*)<sym> = t484;

    // 0x14091dbca: cmp esi, eax
    *(bytes<0>*)<sym> = t485;

    // 0x14091dbd0: add r12d, r9d
    *(bytes<0>*)<sym> = t486;

    // 0x14091dbd6: sub eax, edx
    *(bytes<0>*)<sym> = t487;

    // 0x14091dbdb: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = t488;
    *(uint8_t*)0x7fff001fed26 = t489;
    *(uint8_t*)0x7fff001fed25 = t490;
    *(uint8_t*)0x7fff001fed24 = t491;
    *(uint8_t*)0x7fff001fed23 = t492;
    *(uint8_t*)0x7fff001fed22 = t493;
    *(uint8_t*)0x7fff001fed21 = t494;
    *(uint64_t*)0x7fff001fed20 = v7247;

    // 0x14091dbe2: cmp r10d, esi
    *(bytes<0>*)<sym> = t495;

    // 0x14091dbe9: sub eax, r14d
    *(bytes<0>*)<sym> = t496;

    // 0x14091dbec: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t497;
    *(uint8_t*)0x7fff001fedde = t498;
    *(uint8_t*)0x7fff001feddd = t499;
    *(uint8_t*)0x7fff001feddc = t500;
    *(uint8_t*)0x7fff001feddb = t501;
    *(uint8_t*)0x7fff001fedda = t502;
    *(uint8_t*)0x7fff001fedd9 = t503;
    *(uint64_t*)0x7fff001fedd8 = v7352;

    // 0x14091dbf5: lea r8d, [rax + rsi]
    *(bytes<0>*)<sym> = t504;

    // 0x14091dbf9: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t505;
    *(uint8_t*)0x7fff001fed2e = t506;
    *(uint8_t*)0x7fff001fed2d = t507;
    *(uint8_t*)0x7fff001fed2c = t508;
    *(uint8_t*)0x7fff001fed2b = t509;
    *(uint8_t*)0x7fff001fed2a = t510;
    *(uint8_t*)0x7fff001fed29 = t511;
    *(uint64_t*)0x7fff001fed28 = v7374;

    // 0x14091dc03: and eax, edi
    *(bytes<0>*)<sym> = t512;

    // 0x14091dc08: mov dword ptr [rbp - 0x68], eax
    *(uint8_t*)0x7fff001fedcb = t513;
    *(uint8_t*)0x7fff001fedca = t514;
    *(uint8_t*)0x7fff001fedc9 = t515;
    *(uint32_t*)0x7fff001fedc8 = v7389;

    // 0x14091dc1f: lea ecx, [r12 + rsi]
    *(bytes<0>*)<sym> = t516;

    // 0x14091dc23: and ecx, edi
    *(bytes<0>*)<sym> = t517;

    // 0x14091dc25: cmp ecx, esi
    *(bytes<0>*)<sym> = t518;

    // 0x14091dc2b: test r12d, 0x7fffffff
    *(bytes<0>*)<sym> = t519;

    // 0x14091dc3c: cmp r11d, ecx
    *(bytes<0>*)<sym> = t520;

    // 0x14091dc54: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7491;

    // 0x14091dc58: add edx, r14d
    *(bytes<0>*)<sym> = t521;

    // 0x14091dc5b: neg edx
    *(bytes<0>*)<sym> = t522;

    // 0x14091dc5d: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t523;

    // 0x14091dc8c: movzx ecx, r9b
    *(bytes<0>*)<sym> = t524;
    *(bytes<0>*)<sym> = t525;

    // 0x14091dcc3: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t526;
    *(uint8_t*)0x7fff001fed96 = t527;
    *(uint8_t*)0x7fff001fed95 = t528;
    *(uint8_t*)0x7fff001fed94 = t529;
    *(uint8_t*)0x7fff001fed93 = t459;
    *(uint8_t*)0x7fff001fed92 = t460;
    *(uint8_t*)0x7fff001fed91 = t461;
    *(uint64_t*)0x7fff001fed90 = v7629;

    // 0x14091dd03: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t530;
    *(uint8_t*)0x7fff001fedee = t531;
    *(uint8_t*)0x7fff001feded = t532;
    *(uint8_t*)0x7fff001fedec = t533;
    *(uint8_t*)0x7fff001fedeb = t534;
    *(uint8_t*)0x7fff001fedea = t535;
    *(uint8_t*)0x7fff001fede9 = t536;
    *(uint64_t*)0x7fff001fede8 = v7725;

    // 0x14091dd26: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t537;
    *(uint8_t*)0x7fff001fedb6 = t538;
    *(uint8_t*)0x7fff001fedb5 = t539;
    *(uint8_t*)0x7fff001fedb4 = t540;
    *(uint8_t*)0x7fff001fedb3 = t541;
    *(uint8_t*)0x7fff001fedb2 = t542;
    *(uint8_t*)0x7fff001fedb1 = t543;
    *(uint64_t*)0x7fff001fedb0 = v7758;

    // 0x14091dd4a: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t544;
    *(uint8_t*)0x7fff001fed76 = t545;
    *(uint8_t*)0x7fff001fed75 = t546;
    *(uint8_t*)0x7fff001fed74 = t547;
    *(uint8_t*)0x7fff001fed73 = t548;
    *(uint8_t*)0x7fff001fed72 = t549;
    *(uint8_t*)0x7fff001fed71 = t550;
    *(uint64_t*)0x7fff001fed70 = v7820;

    // 0x14091dd83: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t551;
    *(uint8_t*)0x7fff001fed7e = t552;
    *(uint8_t*)0x7fff001fed7d = t553;
    *(uint8_t*)0x7fff001fed7c = t554;
    *(uint8_t*)0x7fff001fed7b = t555;
    *(uint8_t*)0x7fff001fed7a = t556;
    *(uint8_t*)0x7fff001fed79 = t557;
    *(uint64_t*)0x7fff001fed78 = v7907;

    // 0x14091dda2: imul edx, edi, 0x9eacabd3
    *(bytes<0>*)<sym> = t558;

    // 0x14091dde7: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7035;

    // 0x14091ddf5: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t559;
    *(uint8_t*)0x7fff001fedf6 = t560;
    *(uint8_t*)0x7fff001fedf5 = t561;
    *(uint8_t*)0x7fff001fedf4 = t562;
    *(uint8_t*)0x7fff001fedf3 = t563;
    *(uint8_t*)0x7fff001fedf2 = t564;
    *(uint8_t*)0x7fff001fedf1 = t565;
    *(uint64_t*)0x7fff001fedf0 = v8061;

    // 0x14091de0e: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t566;
    *(uint8_t*)0x7fff001fed6e = t567;
    *(uint8_t*)0x7fff001fed6d = t568;
    *(uint8_t*)0x7fff001fed6c = t569;
    *(uint8_t*)0x7fff001fed6b = t570;
    *(uint8_t*)0x7fff001fed6a = t571;
    *(uint8_t*)0x7fff001fed69 = t572;
    *(uint64_t*)0x7fff001fed68 = v8096;

    // 0x14091de29: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t573;
    *(uint8_t*)0x7fff001fede6 = t574;
    *(uint8_t*)0x7fff001fede5 = t575;
    *(uint8_t*)0x7fff001fede4 = t576;
    *(uint8_t*)0x7fff001fede3 = t577;
    *(uint8_t*)0x7fff001fede2 = t578;
    *(uint8_t*)0x7fff001fede1 = t579;
    *(uint64_t*)0x7fff001fede0 = v8131;

    // 0x14091de83: mov esi, dword ptr [rbp - 0xcc]
    *(bytes<0>*)<sym> = t436;

    // 0x14091de94: movzx esi, sil
    *(bytes<0>*)<sym> = t580;
    *(bytes<0>*)<sym> = t581;

    // 0x14091de9f: and edi, esi
    *(bytes<0>*)<sym> = t582;

    // 0x14091deca: neg eax
    *(bytes<0>*)<sym> = t583;

    // 0x14091decc: lea esi, [r10 + rax]
    *(bytes<0>*)<sym> = t584;

    // 0x14091ded0: add esi, 0x40625973
    *(bytes<0>*)<sym> = t585;

    // 0x14091dedd: or eax, 0x1fffffff
    *(bytes<0>*)<sym> = t586;

    // 0x14091dee6: lea edx, [r10 + 0x374a93d]
    *(bytes<0>*)<sym> = t587;

    // 0x14091deed: sub edx, eax
    *(bytes<0>*)<sym> = t588;

    // 0x14091def9: and ebx, eax
    *(bytes<0>*)<sym> = t589;

    // 0x14091df09: and esi, eax
    *(bytes<0>*)<sym> = t590;

    // 0x14091df0e: cmp ecx, esi
    *(bytes<0>*)<sym> = t591;

    // 0x14091df14: lea esi, [r10 + r8]
    *(bytes<0>*)<sym> = t592;

    // 0x14091df18: add esi, 0x374a93d
    *(bytes<0>*)<sym> = t593;

    // 0x14091df1e: and esi, eax
    *(bytes<0>*)<sym> = t594;

    // 0x14091df20: cmp ebx, esi
    *(bytes<0>*)<sym> = t595;

    // 0x14091df25: add edi, r8d
    *(bytes<0>*)<sym> = t596;

    // 0x14091df28: neg edi
    *(bytes<0>*)<sym> = t597;

    // 0x14091df2a: test edi, 0x60000001
    *(bytes<0>*)<sym> = t598;

    // 0x14091df3a: cmp esi, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t599;

    // 0x14091df5d: mov qword ptr [rax], rbx
    *(uint8_t*)0x7fff001fee47 = t600;
    *(uint8_t*)0x7fff001fee46 = t601;
    *(uint8_t*)0x7fff001fee45 = t602;
    *(uint8_t*)0x7fff001fee44 = t603;
    *(uint8_t*)0x7fff001fee43 = t604;
    *(uint8_t*)0x7fff001fee42 = t605;
    *(uint8_t*)0x7fff001fee41 = t606;
    *(uint64_t*)0x7fff001fee40 = v8504;

    // 0x14091df64: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t607;
    *(uint8_t*)0x7fff001fee4e = t608;
    *(uint8_t*)0x7fff001fee4d = t609;
    *(uint8_t*)0x7fff001fee4c = t610;
    *(uint8_t*)0x7fff001fee4b = t611;
    *(uint8_t*)0x7fff001fee4a = t612;
    *(uint8_t*)0x7fff001fee49 = t613;
    *(uint64_t*)0x7fff001fee48 = v8517;

    // 0x14091df6f: mov qword ptr [rax + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t614;
    *(uint8_t*)0x7fff001fee8e = t615;
    *(uint8_t*)0x7fff001fee8d = t616;
    *(uint8_t*)0x7fff001fee8c = t617;
    *(uint8_t*)0x7fff001fee8b = t618;
    *(uint8_t*)0x7fff001fee8a = t619;
    *(uint8_t*)0x7fff001fee89 = t620;
    *(uint64_t*)0x7fff001fee88 = v8530;

    // 0x14091df7a: mov qword ptr [rax + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t621;
    *(uint8_t*)0x7fff001fee96 = t622;
    *(uint8_t*)0x7fff001fee95 = t623;
    *(uint8_t*)0x7fff001fee94 = t624;
    *(uint8_t*)0x7fff001fee93 = t625;
    *(uint8_t*)0x7fff001fee92 = t626;
    *(uint8_t*)0x7fff001fee91 = t627;
    *(uint64_t*)0x7fff001fee90 = v8543;

    // 0x14091df7e: mov qword ptr [rax + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t628;
    *(uint8_t*)0x7fff001feece = t629;
    *(uint8_t*)0x7fff001feecd = t630;
    *(uint8_t*)0x7fff001feecc = t631;
    *(uint8_t*)0x7fff001feecb = t632;
    *(uint8_t*)0x7fff001feeca = t633;
    *(uint8_t*)0x7fff001feec9 = t634;
    *(uint64_t*)0x7fff001feec8 = v7942;

    // 0x14091df89: mov qword ptr [rax + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t635;
    *(uint8_t*)0x7fff001fef36 = t636;
    *(uint8_t*)0x7fff001fef35 = t637;
    *(uint8_t*)0x7fff001fef34 = t638;
    *(uint8_t*)0x7fff001fef33 = t639;
    *(uint8_t*)0x7fff001fef32 = t640;
    *(uint8_t*)0x7fff001fef31 = t641;
    *(uint64_t*)0x7fff001fef30 = v8567;

    // 0x14091df97: mov qword ptr [rax + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t642;
    *(uint8_t*)0x7fff001fef3e = t643;
    *(uint8_t*)0x7fff001fef3d = t644;
    *(uint8_t*)0x7fff001fef3c = t645;
    *(uint8_t*)0x7fff001fef3b = t646;
    *(uint8_t*)0x7fff001fef3a = t647;
    *(uint8_t*)0x7fff001fef39 = t648;
    *(uint64_t*)0x7fff001fef38 = v8580;

    // 0x14091dfa2: mov qword ptr [rax + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t649;
    *(uint8_t*)0x7fff001fef66 = t650;
    *(uint8_t*)0x7fff001fef65 = t651;
    *(uint8_t*)0x7fff001fef64 = t652;
    *(uint8_t*)0x7fff001fef63 = t653;
    *(uint8_t*)0x7fff001fef62 = t654;
    *(uint8_t*)0x7fff001fef61 = t655;
    *(uint64_t*)0x7fff001fef60 = v8593;

    // 0x14091dfa9: mov qword ptr [rax + 0x150], r12
    *(uint8_t*)0x7fff001fef97 = t656;
    *(uint8_t*)0x7fff001fef96 = t657;
    *(uint8_t*)0x7fff001fef95 = t658;
    *(uint8_t*)0x7fff001fef94 = t659;
    *(uint8_t*)0x7fff001fef93 = t660;
    *(uint8_t*)0x7fff001fef92 = t661;
    *(uint8_t*)0x7fff001fef91 = t662;
    *(uint64_t*)0x7fff001fef90 = v8166;

    // 0x14091dfb0: mov qword ptr [rax + 0x158], r13
    *(uint8_t*)0x7fff001fef9f = t663;
    *(uint8_t*)0x7fff001fef9e = t664;
    *(uint8_t*)0x7fff001fef9d = t665;
    *(uint8_t*)0x7fff001fef9c = t666;
    *(uint8_t*)0x7fff001fef9b = t667;
    *(uint8_t*)0x7fff001fef9a = t668;
    *(uint8_t*)0x7fff001fef99 = t669;
    *(uint64_t*)0x7fff001fef98 = v8198;

    // 0x14091dfb7: mov qword ptr [rax + 0x168], r14
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8313;

    // 0x14091dfbe: mov qword ptr [rax + 0x160], r9
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8297;

    // 0x14091dfdc: movzx eax, r8b
    *(bytes<0>*)<sym> = t670;
    *(bytes<0>*)<sym> = t671;

    // 0x14091e02b: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t672;
    *(uint8_t*)0x7fff001fefb6 = t673;
    *(uint8_t*)0x7fff001fefb5 = t674;
    *(uint8_t*)0x7fff001fefb4 = t675;
    *(uint8_t*)0x7fff001fefb3 = t676;
    *(uint8_t*)0x7fff001fefb2 = t677;
    *(uint8_t*)0x7fff001fefb1 = t678;
    *(uint64_t*)0x7fff001fefb0 = v8767;

    // 0x14091e09f: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t679;
    *(uint8_t*)0x7fff001fefde = t680;
    *(uint8_t*)0x7fff001fefdd = t681;
    *(uint8_t*)0x7fff001fefdc = t682;
    *(uint8_t*)0x7fff001fefdb = t683;
    *(uint8_t*)0x7fff001fefda = t684;
    *(uint8_t*)0x7fff001fefd9 = t685;
    *(uint64_t*)0x7fff001fefd8 = v8895;

    // 0x14091e13d: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t686;
    *(uint8_t*)0x7fff001fefe6 = t687;
    *(uint8_t*)0x7fff001fefe5 = t688;
    *(uint8_t*)0x7fff001fefe4 = t689;
    *(uint8_t*)0x7fff001fefe3 = t690;
    *(uint8_t*)0x7fff001fefe2 = t691;
    *(uint8_t*)0x7fff001fefe1 = t692;
    *(uint64_t*)0x7fff001fefe0 = v9067;

    // 0x14091e14c: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x3e;
    *(uint8_t*)0x7fff001fefe9 = 0x25;
    *(uint64_t*)0x7fff001fefe8 = v9086;

    // 0x14047445e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x44;
    *(uint64_t*)0x7fff001fee38 = 0x140474463;

    // 0x14047446b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x44;
    *(uint64_t*)0x7fff001feff8 = 0x14047446f;

    // 0x100c9b4097db5bb2: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t693;
    *(uint8_t*)0x100c9b4097db5bb2 = t693;

    // 0x100c9b4097db5bb4: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t694;
    *(uint8_t*)0x100c9b4097db5bb2 = t694;

    // 0x100c9b4097db5bb6: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t695;
    *(uint8_t*)0x100c9b4097db5bb2 = t695;

    // 0x100c9b4097db5bb8: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t696;
    *(uint8_t*)0x100c9b4097db5bb2 = t696;

    // 0x100c9b4097db5bba: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t697;
    *(uint8_t*)0x100c9b4097db5bb2 = t697;

    // 0x100c9b4097db5bbc: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t698;
    *(uint8_t*)0x100c9b4097db5bb2 = t698;

    // 0x100c9b4097db5bbe: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t699;
    *(uint8_t*)0x100c9b4097db5bb2 = t699;

    // 0x100c9b4097db5bc0: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t700;
    *(uint8_t*)0x100c9b4097db5bb2 = t700;

    // 0x100c9b4097db5bc2: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t701;
    *(uint8_t*)0x100c9b4097db5bb2 = t701;

    // 0x100c9b4097db5bc4: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t702;
    *(uint8_t*)0x100c9b4097db5bb2 = t702;

    // 0x100c9b4097db5bc6: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t703;
    *(uint8_t*)0x100c9b4097db5bb2 = t703;

    // 0x100c9b4097db5bc8: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t704;
    *(uint8_t*)0x100c9b4097db5bb2 = t704;

    // 0x100c9b4097db5bca: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t705;
    *(uint8_t*)0x100c9b4097db5bb2 = t705;

    // 0x100c9b4097db5bcc: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t706;
    *(uint8_t*)0x100c9b4097db5bb2 = t706;

    // 0x100c9b4097db5bce: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t707;
    *(uint8_t*)0x100c9b4097db5bb2 = t707;

    // 0x100c9b4097db5bd0: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t708;
    *(uint8_t*)0x100c9b4097db5bb2 = t708;

    // 0x100c9b4097db5bd2: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t709;
    *(uint8_t*)0x100c9b4097db5bb2 = t709;

    // 0x100c9b4097db5bd4: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t710;
    *(uint8_t*)0x100c9b4097db5bb2 = t710;

    // 0x100c9b4097db5bd6: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t711;
    *(uint8_t*)0x100c9b4097db5bb2 = t711;

    // 0x100c9b4097db5bd8: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t712;
    *(uint8_t*)0x100c9b4097db5bb2 = t712;

    // 0x100c9b4097db5bda: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t713;
    *(uint8_t*)0x100c9b4097db5bb2 = t713;

    // 0x100c9b4097db5bdc: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t714;
    *(uint8_t*)0x100c9b4097db5bb2 = t714;

    // 0x100c9b4097db5bde: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t715;
    *(uint8_t*)0x100c9b4097db5bb2 = t715;

    // 0x100c9b4097db5be0: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t716;
    *(uint8_t*)0x100c9b4097db5bb2 = t716;

    // 0x100c9b4097db5be2: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t717;
    *(uint8_t*)0x100c9b4097db5bb2 = t717;

    // 0x100c9b4097db5be4: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t718;
    *(uint8_t*)0x100c9b4097db5bb2 = t718;

    // 0x100c9b4097db5be6: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t719;
    *(uint8_t*)0x100c9b4097db5bb2 = t719;

    // 0x100c9b4097db5be8: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t720;
    *(uint8_t*)0x100c9b4097db5bb2 = t720;

    // 0x100c9b4097db5bea: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t721;
    *(uint8_t*)0x100c9b4097db5bb2 = t721;

    // 0x100c9b4097db5bec: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t722;
    *(uint8_t*)0x100c9b4097db5bb2 = t722;

    // 0x100c9b4097db5bee: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t723;
    *(uint8_t*)0x100c9b4097db5bb2 = t723;

    // 0x100c9b4097db5bf0: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t724;
    *(uint8_t*)0x100c9b4097db5bb2 = t724;

    // 0x100c9b4097db5bf2: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t725;
    *(uint8_t*)0x100c9b4097db5bb2 = t725;

    // 0x100c9b4097db5bf4: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t726;
    *(uint8_t*)0x100c9b4097db5bb2 = t726;

    // 0x100c9b4097db5bf6: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t727;
    *(uint8_t*)0x100c9b4097db5bb2 = t727;

    // 0x100c9b4097db5bf8: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t728;
    *(uint8_t*)0x100c9b4097db5bb2 = t728;

    // 0x100c9b4097db5bfa: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t729;
    *(uint8_t*)0x100c9b4097db5bb2 = t729;

    // 0x100c9b4097db5bfc: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t730;
    *(uint8_t*)0x100c9b4097db5bb2 = t730;

    // 0x100c9b4097db5bfe: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t731;
    *(uint8_t*)0x100c9b4097db5bb2 = t731;

    // 0x100c9b4097db5c00: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t732;
    *(uint8_t*)0x100c9b4097db5bb2 = t732;

    // 0x100c9b4097db5c02: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t733;
    *(uint8_t*)0x100c9b4097db5bb2 = t733;

    // 0x100c9b4097db5c04: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t734;
    *(uint8_t*)0x100c9b4097db5bb2 = t734;

    // 0x100c9b4097db5c06: add byte ptr [rax], al
    *(uint8_t*)0x100c9b4097db5bb2 = t735;
    *(uint8_t*)0x100c9b4097db5bb2 = t735;
```
