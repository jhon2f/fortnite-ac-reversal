# Devirtualized pseudocode — chain bdll_1803c610f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c610f` |
| seed | `0xac6419517b324a0` |
| insns_emulated | `3975` |
| expected_insns | `1248` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe53b21db991dba9e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1212 |
| raw mem_writes | 6618 |
| stmts after lifting | 2696 |
| constant-only writes before fold | 1520 |
| constant-only writes after fold  | 1520 |
| byte-stores coalesced | 147 |
| stmts killed by DCE | 958 |
| CSE duplicate RHS avoided | 72 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.94 |

## Final register state (meta.final_regs)

```
   rax = 0xe53b21db991da63c
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0xef869b44e999b13e
   rsp = 0x7fff001fef18
   rip = 0xe53b21db991dbaa0
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x0)
    t2 = zext<?>(v2940)
    t3 = concat(extract<63:8>(v2941), 0x1)
    t4 = (v5864 ^ v5860)
    t5 = (v5866 * v5860)
    t6 = (v5877 >> 0x3c)
    t7 = (v5886 >> 0x20)
    t8 = (v5888 >> (zext<64>(extract<7:0>(v5879)) & 0x3f))
    t9 = (v5904 ^ v5902)
   t10 = (v5906 * v5902)
   t11 = (v5917 >> 0x3c)
   t12 = (v5926 >> 0x20)
   t13 = (v5928 >> (zext<64>(extract<7:0>(v5919)) & 0x3f))
   t14 = (v5895 ^ v5873)
   t15 = (v5942 * v5860)
   t16 = (v5935 ^ v5913)
   t17 = (v5953 * v5902)
   t18 = (v5949 ^ v5960)
   t19 = (v5971 + v5964)
   t20 = (v5983 ^ v5981)
   t21 = (v5985 * v5981)
   t22 = (v5996 >> 0x3c)
   t23 = (v6005 >> 0x20)
   t24 = (v6007 >> (zext<64>(extract<7:0>(v5998)) & 0x3f))
   t25 = (v6014 ^ v5992)
   t26 = (v6021 * v5981)
   t27 = (v6028 ^ v5960)
   t28 = (v6039 ^ v6032)
   t29 = (v6050 ^ v6048)
   t30 = (v6052 * v6048)
   t31 = (v6063 >> 0x3c)
   t32 = (v6072 >> 0x20)
   t33 = (v6074 >> (zext<64>(extract<7:0>(v6065)) & 0x3f))
   t34 = (v6081 ^ v6059)
   t35 = (v6088 * v6048)
   t36 = (v6095 ^ v5960)
   t37 = (v6106 ^ v6099)
   t38 = (v6108 | v6041)
   t39 = concat(0x0, ((v6127 == 1) ? 0x1 : 0x0))
   t40 = (v6133 ^ v6131)
   t41 = (v6135 * v6131)
   t42 = (v6146 >> 0x3c)
   t43 = (v6155 >> 0x20)
   t44 = (v6157 >> (zext<64>(extract<7:0>(v6148)) & 0x3f))
   t45 = (v6164 ^ v6142)
   t46 = (v6171 * v6131)
   t47 = (v6178 ^ v5960)
   t48 = concat(0x0, ((v6197 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v6203)
   t50 = (v6204 * v5973)
   t51 = (v6221 ^ v6217)
   t52 = (v6223 * v6217)
   t53 = (v6234 >> 0x3c)
   t54 = (v6243 >> 0x20)
   t55 = (v6245 >> (zext<64>(extract<7:0>(v6236)) & 0x3f))
   t56 = (v6252 ^ v6230)
   t57 = (v6268 ^ v6266)
   t58 = (v6270 * v6266)
   t59 = (v6281 >> 0x3c)
   t60 = (v6290 >> 0x20)
   t61 = (v6292 >> (zext<64>(extract<7:0>(v6283)) & 0x3f))
   t62 = (v6259 * v6217)
   t63 = (v6299 ^ v6277)
   t64 = (v6310 * v6266)
   t65 = (v6306 ^ v6317)
   t66 = (v6330 ^ v6328)
   t67 = (v6334 * v6328)
   t68 = (v6345 >> 0x3c)
   t69 = (v6354 >> 0x20)
   t70 = (v6356 >> (zext<64>(extract<7:0>(v6347)) & 0x3f))
   t71 = (v6370 ^ v6321)
   t72 = (v6363 ^ v6341)
   t73 = (v6392 * v6328)
   t74 = (v6399 ^ v6317)
   t75 = (v6410 ^ v6403)
   t76 = (v6434 ^ v6432)
   t77 = (v6436 * v6432)
   t78 = (v6447 >> 0x3c)
   t79 = (v6456 >> 0x20)
   t80 = (v6458 >> (zext<64>(extract<7:0>(v6449)) & 0x3f))
   t81 = (v6465 ^ v6443)
   t82 = (v6472 * v6432)
   t83 = (v6479 ^ v6317)
   t84 = (v6490 ^ v6483)
   t85 = (v6549 - v6215)
   t86 = (v6562 + 0x38008)
   t87 = (v6582 | v6379)
   t88 = (v6584 | v6499)
   t89 = concat(0x0, ((v6596 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v6602)
   t91 = (v6625 ^ v6623)
   t92 = (v6627 * v6623)
   t93 = (v6638 >> 0x3c)
   t94 = (v6647 >> 0x20)
   t95 = (v6649 >> (zext<64>(extract<7:0>(v6640)) & 0x3f))
   t96 = (v6656 ^ v6634)
   t97 = (v6663 * v6623)
   t98 = (v6670 ^ v6317)
   t99 = (v6215 + v6578)
  t100 = (v6700 - v6692)
  t101 = (v6710 + v6702)
  t102 = (v6712 * v6610)
  t103 = (v6692 + v6931)
  t104 = -(v6976)
  t105 = (v6986 - v6957)
  t106 = (v7207 - v7009)
  t107 = (v7219 + v7209)
  t108 = (v6978 - v7009)
  t109 = (v7297 + v7247)
  t110 = (v7639 - v6957)
  t111 = (v7646 - v7009)
  t112 = (v7654 - v7476)
  t113 = (v7678 + v7670)
  t114 = (v7688 + v7690)
  t115 = (v6578 + v7692)
  t116 = (v7711 + v6931)
  t117 = (v7719 + v7009)
  t118 = (v7735 + v7476)
  t119 = (v7751 + v7743)
  t120 = (v7784 + v2993)
  t121 = (v7891 + v7887)
  t122 = -(v7912)
  t123 = (v7924 | v6531)
  t124 = (v7944 * v7926)
  t125 = (v7954 - v7912)
  t126 = (v7958 - v7948)
  t127 = (v7974 + v7966)
  t128 = (v7948 + v7912)
  t129 = (v7948 + v7995)
  t130 = (v7995 + v7984)
  t131 = (v8026 - v8010)
  t132 = (v8010 + v8036)
  t133 = (v8018 + v8036)
  t134 = -(v8042)
  t135 = (v8089 & v8091)
  t136 = (v8093 + v8093)
  t137 = (v8108 + v8091)
  t138 = (v8110 - v8100)
  t139 = (v8130 & v8128)
  t140 = (v8118 & v8128)
  t141 = (v8146 >> 0x22)
  t142 = (v8155 >> 0x21)
  t143 = zext<?>(v8164)
  t144 = zext<?>(v8180)
  t145 = (v8120 & v8128)
  t146 = zext<?>(v8204)
  t147 = zext<?>(v8213)
  t148 = (v8214 << 0x22)
  t149 = (v8189 - v8091)
  t150 = (v8229 + v8222)
  t151 = (v8237 * v7926)
  t152 = (v8264 + v8091)
  t153 = (v8270 - v8268)
  t154 = (v8264 + v8280)
  t155 = (v8280 + v8268)
  t156 = (v8300 ^ v8302)
  t157 = (v8304 - v8091)
  t158 = (v8319 - v8284)
  t159 = (v8284 + v8329)
  t160 = (v8292 + v8329)
  t161 = -(v8333)
  t162 = (v8443 + v3073)
  t163 = (v8455 + v8437)
  t164 = (v8467 | v6372)
  t165 = (v8302 - v8091)
  t166 = (v8469 | v6412)
  t167 = concat(extract<63:8>(v8459), ((v8500 == 0) ? 0x1 : 0x0))
  t168 = concat(extract<63:8>(v8459), (((v8500 == 0) ? 0x1 : 0x0) & 0x7a))
  t169 = zext<?>(v8602)
  t170 = (v8603 | v8605)
  t171 = (v8607 * v8476)
  t172 = (v8091 + v8614)
  t173 = (v8311 - v8614)
  t174 = (v8476 - v8614)
  t175 = (v8618 + v8646)
  t176 = (v8642 - v8646)
  t177 = (v8714 * v7926)
  t178 = (v8728 - v8732)
  t179 = (v8742 + v8734)
  t180 = (v8752 - v8722)
  t181 = (v8764 - v8760)
  t182 = (v8732 + v8760)
  t183 = (v8760 + v8722)
  t184 = (v8784 + v8780)
  t185 = (v8792 + v8780)
  t186 = -(v8808)
  t187 = (v8883 * v8891)
  t188 = (v8899 - v8893)
  t189 = (v8915 + v8907)
  t190 = (v8925 - v8927)
  t191 = (v8933 + v8941)
  t192 = (v8893 + v8874)
  t193 = (v8961 + v8927)
  t194 = (v8977 + v8969)
  t195 = (v9006 - v6215)
  t196 = (v9008 - v9016)
  t197 = (v9028 + v9026)
  t198 = (v9038 + v9016)
  t199 = (v9048 + v9040)
  t200 = (v9030 * v8891)
  t201 = (v9050 + v9058)
  t202 = (v9097 * v8891)
  t203 = (v9091 - v9105)
  t204 = (v9117 + v9109)
  t205 = (v9109 - v9127)
  t206 = (v9141 + v9139)
  t207 = (v9155 + v9105)
  t208 = (v9163 + v9127)
  t209 = (v9171 + v9151)
  t210 = (v9187 + v9179)
  t211 = (v9189 + v7765)
  t212 = (v9421 * v9419)
  t213 = (v9427 >> 0x20)
  t214 = (v9436 >> 0x3c)
  t215 = (v9429 >> (zext<64>(extract<7:0>(v9438)) & 0x3f))
  t216 = (v9445 ^ v9423)
  t217 = (v9456 * v9419)
  t218 = (v9463 ^ v9413)
  t219 = (v9500 * v9467)
  t220 = -(v9502)
  t221 = (v9518 * v9467)
  t222 = -(v9520)
  t223 = (v9417 * v9467)
  t224 = -(v9553)
  t225 = (v9565 * v9467)
  t226 = (v9571 ^ v9413)
  t227 = (v9573 ^ v9567)
  t228 = (v9452 * v9467)
  t229 = (v9591 - v9587)
  t230 = extract<63:56>(v2059)
  t231 = extract<55:48>(v2059)
  t232 = extract<47:40>(v2059)
  t233 = extract<39:32>(v2059)
  t234 = extract<31:24>(v2059)
  t235 = extract<23:16>(v2059)
  t236 = extract<15:8>(v2059)
  t237 = extract<63:56>(v2050)
  t238 = extract<55:48>(v2050)
  t239 = extract<47:40>(v2050)
  t240 = extract<39:32>(v2050)
  t241 = extract<31:24>(v2050)
  t242 = extract<23:16>(v2050)
  t243 = extract<15:8>(v2050)
  t244 = extract<63:56>(v2056)
  t245 = extract<55:48>(v2056)
  t246 = extract<47:40>(v2056)
  t247 = extract<39:32>(v2056)
  t248 = extract<31:24>(v2056)
  t249 = extract<23:16>(v2056)
  t250 = extract<15:8>(v2056)
  t251 = extract<63:56>(v2048)
  t252 = extract<55:48>(v2048)
  t253 = extract<47:40>(v2048)
  t254 = extract<39:32>(v2048)
  t255 = extract<31:24>(v2048)
  t256 = extract<23:16>(v2048)
  t257 = extract<15:8>(v2048)
  t258 = extract<63:56>(v2049)
  t259 = extract<55:48>(v2049)
  t260 = extract<47:40>(v2049)
  t261 = extract<39:32>(v2049)
  t262 = extract<31:24>(v2049)
  t263 = extract<23:16>(v2049)
  t264 = extract<15:8>(v2049)
  t265 = extract<63:56>(v2055)
  t266 = extract<55:48>(v2055)
  t267 = extract<47:40>(v2055)
  t268 = extract<39:32>(v2055)
  t269 = extract<31:24>(v2055)
  t270 = extract<23:16>(v2055)
  t271 = extract<15:8>(v2055)
  t272 = extract<63:56>(v2054)
  t273 = extract<55:48>(v2054)
  t274 = extract<47:40>(v2054)
  t275 = extract<39:32>(v2054)
  t276 = extract<31:24>(v2054)
  t277 = extract<23:16>(v2054)
  t278 = extract<15:8>(v2054)
  t279 = extract<63:56>(v2051)
  t280 = extract<55:48>(v2051)
  t281 = extract<47:40>(v2051)
  t282 = extract<39:32>(v2051)
  t283 = extract<31:24>(v2051)
  t284 = extract<23:16>(v2051)
  t285 = extract<15:8>(v2051)
  t286 = extract<63:56>(v2247)
  t287 = extract<55:48>(v2247)
  t288 = extract<47:40>(v2247)
  t289 = extract<39:32>(v2247)
  t290 = extract<31:24>(v2247)
  t291 = extract<23:16>(v2247)
  t292 = extract<15:8>(v2247)
  t293 = extract<63:56>(v2058)
  t294 = extract<55:48>(v2058)
  t295 = extract<47:40>(v2058)
  t296 = extract<39:32>(v2058)
  t297 = extract<31:24>(v2058)
  t298 = extract<23:16>(v2058)
  t299 = extract<15:8>(v2058)
  t300 = extract<63:56>(v2053)
  t301 = extract<55:48>(v2053)
  t302 = extract<47:40>(v2053)
  t303 = extract<39:32>(v2053)
  t304 = extract<31:24>(v2053)
  t305 = extract<23:16>(v2053)
  t306 = extract<15:8>(v2053)
  t307 = extract<63:56>(v2057)
  t308 = extract<55:48>(v2057)
  t309 = extract<47:40>(v2057)
  t310 = extract<39:32>(v2057)
  t311 = extract<31:24>(v2057)
  t312 = extract<23:16>(v2057)
  t313 = extract<15:8>(v2057)
  t314 = extract<31:0>(v2904)
  t315 = extract<63:56>(v2993)
  t316 = extract<55:48>(v2993)
  t317 = extract<47:40>(v2993)
  t318 = extract<39:32>(v2993)
  t319 = extract<31:24>(v2993)
  t320 = extract<23:16>(v2993)
  t321 = extract<15:8>(v2993)
  t322 = extract<63:56>(v3019)
  t323 = extract<55:48>(v3019)
  t324 = extract<47:40>(v3019)
  t325 = extract<39:32>(v3019)
  t326 = extract<31:24>(v3019)
  t327 = extract<23:16>(v3019)
  t328 = extract<15:8>(v3019)
  t329 = extract<63:56>(v3032)
  t330 = extract<55:48>(v3032)
  t331 = extract<47:40>(v3032)
  t332 = extract<39:32>(v3032)
  t333 = extract<31:24>(v3032)
  t334 = extract<23:16>(v3032)
  t335 = extract<15:8>(v3032)
  t336 = extract<63:56>(v3058)
  t337 = extract<55:48>(v3058)
  t338 = extract<47:40>(v3058)
  t339 = extract<39:32>(v3058)
  t340 = extract<31:24>(v3058)
  t341 = extract<23:16>(v3058)
  t342 = extract<15:8>(v3058)
  t343 = extract<63:56>(v3073)
  t344 = extract<55:48>(v3073)
  t345 = extract<47:40>(v3073)
  t346 = extract<39:32>(v3073)
  t347 = extract<31:24>(v3073)
  t348 = extract<23:16>(v3073)
  t349 = extract<15:8>(v3073)
  t350 = extract<63:56>(v3088)
  t351 = extract<55:48>(v3088)
  t352 = extract<47:40>(v3088)
  t353 = extract<39:32>(v3088)
  t354 = extract<31:24>(v3088)
  t355 = extract<23:16>(v3088)
  t356 = extract<15:8>(v3088)
  t357 = extract<63:56>(v3071)
  t358 = extract<55:48>(v3071)
  t359 = extract<47:40>(v3071)
  t360 = extract<39:32>(v3071)
  t361 = extract<31:24>(v3071)
  t362 = extract<23:16>(v3071)
  t363 = extract<15:8>(v3071)
  t364 = extract<63:56>(v2805)
  t365 = extract<55:48>(v2805)
  t366 = extract<47:40>(v2805)
  t367 = extract<39:32>(v2805)
  t368 = extract<31:24>(v2805)
  t369 = extract<23:16>(v2805)
  t370 = extract<15:8>(v2805)
  t371 = extract<63:56>(v3114)
  t372 = extract<55:48>(v3114)
  t373 = extract<47:40>(v3114)
  t374 = extract<39:32>(v3114)
  t375 = extract<31:24>(v3114)
  t376 = extract<23:16>(v3114)
  t377 = extract<15:8>(v3114)
  t378 = extract<63:56>(v3086)
  t379 = extract<55:48>(v3086)
  t380 = extract<47:40>(v3086)
  t381 = extract<39:32>(v3086)
  t382 = extract<31:24>(v3086)
  t383 = extract<23:16>(v3086)
  t384 = extract<15:8>(v3086)
  t385 = extract<63:56>(v3657)
  t386 = extract<55:48>(v3657)
  t387 = extract<47:40>(v3657)
  t388 = extract<39:32>(v3657)
  t389 = extract<31:24>(v3657)
  t390 = extract<23:16>(v3657)
  t391 = extract<15:8>(v3657)
  t392 = extract<63:56>(v3672)
  t393 = extract<55:48>(v3672)
  t394 = extract<47:40>(v3672)
  t395 = extract<39:32>(v3672)
  t396 = extract<31:24>(v3672)
  t397 = extract<23:16>(v3672)
  t398 = extract<15:8>(v3672)
  t399 = (v6182 - v6189)
  t400 = (extract<31:0>(v6201) & extract<31:0>(v6129))
  t401 = extract<63:56>(v6372)
  t402 = extract<55:48>(v6372)
  t403 = extract<47:40>(v6372)
  t404 = extract<39:32>(v6372)
  t405 = extract<31:24>(v6372)
  t406 = extract<23:16>(v6372)
  t407 = extract<15:8>(v6372)
  t408 = extract<63:56>(v6412)
  t409 = extract<55:48>(v6412)
  t410 = extract<47:40>(v6412)
  t411 = extract<39:32>(v6412)
  t412 = extract<31:24>(v6412)
  t413 = extract<23:16>(v6412)
  t414 = extract<15:8>(v6412)
  t415 = extract<63:56>(v6492)
  t416 = extract<55:48>(v6492)
  t417 = extract<47:40>(v6492)
  t418 = extract<39:32>(v6492)
  t419 = extract<31:24>(v6492)
  t420 = extract<23:16>(v6492)
  t421 = extract<15:8>(v6492)
  t422 = extract<63:56>(v6215)
  t423 = extract<55:48>(v6215)
  t424 = extract<47:40>(v6215)
  t425 = extract<39:32>(v6215)
  t426 = extract<31:24>(v6215)
  t427 = extract<23:16>(v6215)
  t428 = extract<15:8>(v6215)
  t429 = (extract<31:0>(v6600) & 0x1)
  t430 = extract<63:56>(v6603)
  t431 = extract<55:48>(v6603)
  t432 = extract<47:40>(v6603)
  t433 = extract<39:32>(v6603)
  t434 = extract<31:24>(v6602)
  t435 = extract<23:16>(v6602)
  t436 = extract<15:8>(v6602)
  t437 = extract<63:56>(v6674)
  t438 = extract<55:48>(v6674)
  t439 = extract<47:40>(v6674)
  t440 = extract<39:32>(v6674)
  t441 = extract<31:24>(v6674)
  t442 = extract<23:16>(v6674)
  t443 = extract<15:8>(v6674)
  t444 = extract<63:56>(v6931)
  t445 = extract<55:48>(v6931)
  t446 = extract<47:40>(v6931)
  t447 = extract<39:32>(v6931)
  t448 = extract<31:24>(v6931)
  t449 = extract<23:16>(v6931)
  t450 = extract<15:8>(v6931)
  t451 = extract<63:56>(v6957)
  t452 = extract<55:48>(v6957)
  t453 = extract<47:40>(v6957)
  t454 = extract<39:32>(v6957)
  t455 = extract<31:24>(v6957)
  t456 = extract<23:16>(v6957)
  t457 = extract<15:8>(v6957)
  t458 = extract<63:56>(v7692)
  t459 = extract<55:48>(v7692)
  t460 = extract<47:40>(v7692)
  t461 = extract<39:32>(v7692)
  t462 = extract<31:24>(v7692)
  t463 = extract<23:16>(v7692)
  t464 = extract<15:8>(v7692)
  t465 = extract<63:56>(v7765)
  t466 = extract<55:48>(v7765)
  t467 = extract<47:40>(v7765)
  t468 = extract<39:32>(v7765)
  t469 = extract<31:24>(v7765)
  t470 = extract<23:16>(v7765)
  t471 = extract<15:8>(v7765)
  t472 = extract<63:56>(v7893)
  t473 = extract<55:48>(v7893)
  t474 = extract<47:40>(v7893)
  t475 = extract<39:32>(v7893)
  t476 = extract<31:24>(v7893)
  t477 = extract<23:16>(v7893)
  t478 = extract<15:8>(v7893)
  t479 = extract<63:56>(v7926)
  t480 = extract<55:48>(v7926)
  t481 = extract<47:40>(v7926)
  t482 = extract<39:32>(v7926)
  t483 = extract<31:24>(v7926)
  t484 = extract<23:16>(v7926)
  t485 = extract<15:8>(v7926)
  t486 = (extract<31:0>(v8157) & 0x314feb67)
  t487 = (v8139 - v8132)
  t488 = (extract<31:0>(v8148) + zext<?>(v8174))
  t489 = (v8139 - v8189)
  t490 = (v8180 - (v8164 + zext<?>(v8198)))
  t491 = (v8204 + 0x38a7f5b3)
  t492 = extract<63:56>(v8504)
  t493 = extract<55:48>(v8504)
  t494 = extract<47:40>(v8504)
  t495 = extract<39:32>(v8504)
  t496 = extract<31:24>(v8504)
  t497 = extract<23:16>(v8504)
  t498 = extract<15:8>(v8504)
  t499 = extract<63:56>(v8517)
  t500 = extract<55:48>(v8517)
  t501 = extract<47:40>(v8517)
  t502 = extract<39:32>(v8517)
  t503 = extract<31:24>(v8517)
  t504 = extract<23:16>(v8517)
  t505 = extract<15:8>(v8517)
  t506 = extract<63:56>(v8081)
  t507 = extract<55:48>(v8081)
  t508 = extract<47:40>(v8081)
  t509 = extract<39:32>(v8081)
  t510 = extract<31:24>(v8081)
  t511 = extract<23:16>(v8081)
  t512 = extract<15:8>(v8081)
  t513 = extract<63:56>(v8361)
  t514 = extract<55:48>(v8361)
  t515 = extract<47:40>(v8361)
  t516 = extract<39:32>(v8361)
  t517 = extract<31:24>(v8361)
  t518 = extract<23:16>(v8361)
  t519 = extract<15:8>(v8361)
  t520 = extract<63:56>(v8429)
  t521 = extract<55:48>(v8429)
  t522 = extract<47:40>(v8429)
  t523 = extract<39:32>(v8429)
  t524 = extract<31:24>(v8429)
  t525 = extract<23:16>(v8429)
  t526 = extract<15:8>(v8429)
  t527 = extract<63:56>(v8459)
  t528 = extract<55:48>(v8459)
  t529 = extract<47:40>(v8459)
  t530 = extract<39:32>(v8459)
  t531 = extract<31:24>(v8459)
  t532 = extract<23:16>(v8459)
  t533 = extract<15:8>(v8459)
  t534 = (((v8500 == 0) ? 0x1 : 0x0) & 0x7a)
  t535 = zext<?>(v8601)
  t536 = extract<63:56>(v8672)
  t537 = extract<55:48>(v8672)
  t538 = extract<47:40>(v8672)
  t539 = extract<39:32>(v8672)
  t540 = extract<31:24>(v8672)
  t541 = extract<23:16>(v8672)
  t542 = extract<15:8>(v8672)
  t543 = extract<63:56>(v8828)
  t544 = extract<55:48>(v8828)
  t545 = extract<47:40>(v8828)
  t546 = extract<39:32>(v8828)
  t547 = extract<31:24>(v8828)
  t548 = extract<23:16>(v8828)
  t549 = extract<15:8>(v8828)
  t550 = extract<63:56>(v8987)
  t551 = extract<55:48>(v8987)
  t552 = extract<47:40>(v8987)
  t553 = extract<39:32>(v8987)
  t554 = extract<31:24>(v8987)
  t555 = extract<23:16>(v8987)
  t556 = extract<15:8>(v8987)
  t557 = extract<63:56>(v9062)
  t558 = extract<55:48>(v9062)
  t559 = extract<47:40>(v9062)
  t560 = extract<39:32>(v9062)
  t561 = extract<31:24>(v9062)
  t562 = extract<23:16>(v9062)
  t563 = extract<15:8>(v9062)
  t564 = extract<63:56>(v9253)
  t565 = extract<55:48>(v9253)
  t566 = extract<47:40>(v9253)
  t567 = extract<39:32>(v9253)
  t568 = extract<31:24>(v9253)
  t569 = extract<23:16>(v9253)
  t570 = extract<15:8>(v9253)
  t571 = extract<63:56>(v9257)
  t572 = extract<55:48>(v9257)
  t573 = extract<47:40>(v9257)
  t574 = extract<39:32>(v9257)
  t575 = extract<31:24>(v9257)
  t576 = extract<23:16>(v9257)
  t577 = extract<15:8>(v9257)
  t578 = extract<63:56>(v9277)
  t579 = extract<55:48>(v9277)
  t580 = extract<47:40>(v9277)
  t581 = extract<39:32>(v9277)
  t582 = extract<31:24>(v9277)
  t583 = extract<23:16>(v9277)
  t584 = extract<15:8>(v9277)
  t585 = extract<63:56>(v9273)
  t586 = extract<55:48>(v9273)
  t587 = extract<47:40>(v9273)
  t588 = extract<39:32>(v9273)
  t589 = extract<31:24>(v9273)
  t590 = extract<23:16>(v9273)
  t591 = extract<15:8>(v9273)
  t592 = extract<63:56>(v9231)
  t593 = extract<55:48>(v9231)
  t594 = extract<47:40>(v9231)
  t595 = extract<39:32>(v9231)
  t596 = extract<31:24>(v9231)
  t597 = extract<23:16>(v9231)
  t598 = extract<15:8>(v9231)
  t599 = extract<63:56>(v9287)
  t600 = extract<55:48>(v9287)
  t601 = extract<47:40>(v9287)
  t602 = extract<39:32>(v9287)
  t603 = extract<31:24>(v9287)
  t604 = extract<23:16>(v9287)
  t605 = extract<15:8>(v9287)
  t606 = extract<63:56>(v9265)
  t607 = extract<55:48>(v9265)
  t608 = extract<47:40>(v9265)
  t609 = extract<39:32>(v9265)
  t610 = extract<31:24>(v9265)
  t611 = extract<23:16>(v9265)
  t612 = extract<15:8>(v9265)
  t613 = extract<63:56>(v9415)
  t614 = extract<55:48>(v9415)
  t615 = extract<47:40>(v9415)
  t616 = extract<39:32>(v9415)
  t617 = extract<31:24>(v9415)
  t618 = extract<23:16>(v9415)
  t619 = extract<15:8>(v9415)
  t620 = extract<63:56>(v9536)
  t621 = extract<55:48>(v9536)
  t622 = extract<47:40>(v9536)
  t623 = extract<39:32>(v9536)
  t624 = extract<31:24>(v9536)
  t625 = extract<23:16>(v9536)
  t626 = extract<15:8>(v9536)
  t627 = extract<63:56>(v9587)
  t628 = extract<55:48>(v9587)
  t629 = extract<47:40>(v9587)
  t630 = extract<39:32>(v9587)
  t631 = extract<31:24>(v9587)
  t632 = extract<23:16>(v9587)
  t633 = extract<15:8>(v9587)
  t634 = extract<7:0>(v9604)
  t635 = (0x2 * extract<7:0>(v9604))
  t636 = (0x3 * extract<7:0>(v9604))
  t637 = (0x4 * extract<7:0>(v9604))
  t638 = (0x5 * extract<7:0>(v9604))
  t639 = (0x6 * extract<7:0>(v9604))
  t640 = (0x7 * extract<7:0>(v9604))
  t641 = (0x8 * extract<7:0>(v9604))
  t642 = (0x9 * extract<7:0>(v9604))
  t643 = (0xa * extract<7:0>(v9604))
  t644 = (0xb * extract<7:0>(v9604))
  t645 = (0xc * extract<7:0>(v9604))
  t646 = (0xd * extract<7:0>(v9604))
  t647 = (0xe * extract<7:0>(v9604))
  t648 = (0xf * extract<7:0>(v9604))
  t649 = (0x10 * extract<7:0>(v9604))
  t650 = (0x11 * extract<7:0>(v9604))
  t651 = (0x12 * extract<7:0>(v9604))
  t652 = (0x13 * extract<7:0>(v9604))
  t653 = (0x14 * extract<7:0>(v9604))
  t654 = (0x15 * extract<7:0>(v9604))
  t655 = (0x16 * extract<7:0>(v9604))
  t656 = (0x17 * extract<7:0>(v9604))
  t657 = (0x18 * extract<7:0>(v9604))
  t658 = (0x19 * extract<7:0>(v9604))
  t659 = (0x1a * extract<7:0>(v9604))
  t660 = (0x1b * extract<7:0>(v9604))
  t661 = (0x1c * extract<7:0>(v9604))
  t662 = (0x1d * extract<7:0>(v9604))
  t663 = (0x1e * extract<7:0>(v9604))
  t664 = (0x1f * extract<7:0>(v9604))
  t665 = (0x20 * extract<7:0>(v9604))
  t666 = (0x21 * extract<7:0>(v9604))
  t667 = (0x22 * extract<7:0>(v9604))
  t668 = (0x23 * extract<7:0>(v9604))
  t669 = (0x24 * extract<7:0>(v9604))
  t670 = (0x25 * extract<7:0>(v9604))
  t671 = (0x26 * extract<7:0>(v9604))
  t672 = (0x27 * extract<7:0>(v9604))
  t673 = (0x28 * extract<7:0>(v9604))
  t674 = (0x29 * extract<7:0>(v9604))
  t675 = (0x2a * extract<7:0>(v9604))
  t676 = (0x2b * extract<7:0>(v9604))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180defa57: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180f34d24: mov rbp, rsp
    rbp = v2770;

    // 0x180f34d2e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180f34d39: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x180f34d3e: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x180f34d46: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180f34da6: setb bl
    rbx = t1;

    // 0x180f34db3: mov rax, rdx
    rax = v2912;

    // 0x180f34dc6: mov eax, ebx
    rax = t2;

    // 0x180f34dc8: or al, dil
    rax = t3;

    // 0x180f34dce: imul rcx, rax
    rcx = v2932;

    // 0x180f34de2: add rcx, qword ptr [r12 + 0x190]
    rcx = v2972;

    // 0x180f34df1: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180f34dfa: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180f34e06: mov r13, qword ptr [r12 + 0x78]
    r13 = v2048;

    // 0x180f34e12: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180f34e30: mov r11, qword ptr [r12 + 0xa0]
    r11 = v2055;

    // 0x180f34e3f: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180f34e47: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v2051;

    // 0x180f34e56: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2247;

    // 0x180f34e5e: mov rbx, qword ptr [r12 + 0x120]
    rbx = v2058;

    // 0x180f34e6d: mov r8, qword ptr [r12 + 0x170]
    r8 = v2411;

    // 0x180f34e7c: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x180f34e9f: mov r10, rdx
    r10 = v2912;

    // 0x180f34eb2: imul r11, rax
    r11 = v3150;

    // 0x180f34ed7: mov r9, rdx
    r9 = v2912;

    // 0x180f34eea: imul r10, rax
    r10 = v3212;

    // 0x180f34f0f: mov r9, rdx
    r9 = v2912;

    // 0x180f34f22: imul r10, rax
    r10 = v3274;

    // 0x180f34f47: mov rsi, rdx
    rsi = v2912;

    // 0x180f34f5a: imul r9, rax
    r9 = v3336;

    // 0x180f34f7f: mov rsi, rdx
    rsi = v2912;

    // 0x180f34f92: imul r8, rax
    r8 = v3398;

    // 0x180f34fb7: mov rsi, rdx
    rsi = v2912;

    // 0x180f34fca: imul rdi, rax
    rdi = v3460;

    // 0x180f34fde: mov rcx, qword ptr [rsi + rcx]
    rcx = v3086;

    // 0x180f34fef: mov rsi, rdx
    rsi = v2912;

    // 0x180f35002: imul rdi, rax
    rdi = v3513;

    // 0x180f3502b: mov rcx, rdx
    rcx = v2912;

    // 0x180f3505b: imul r9, rax
    r9 = v3586;

    // 0x180f3505f: imul r8, rax
    r8 = v3613;

    // 0x180f3507a: mov rax, qword ptr [rbp - 0x90]
    rax = v3073;

    // 0x180f3508f: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2993;

    // 0x180f350ae: mov rdx, r14
    rdx = v2807;

    // 0x180f350bb: mov r14, rbx
    r14 = v3717;

    // 0x180f350c5: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2881;

    // 0x180f350c9: imul r14, rsi
    r14 = v3729;

    // 0x180f350ec: mov r12, rcx
    r12 = v3763;

    // 0x180f350ff: mov rcx, r12
    rcx = v3805;

    // 0x180f35105: mov r13, qword ptr [rbp - 0x30]
    r13 = v2851;

    // 0x180f35109: imul rcx, r13
    rcx = v3815;

    // 0x180f35162: imul rax, r13
    rax = v3895;

    // 0x180f35174: imul rcx, r8
    rcx = v3935;

    // 0x180f3517c: mov rax, qword ptr [rbp - 0xa8]
    rax = v3006;

    // 0x180f351a7: imul rcx, rsi
    rcx = v3989;

    // 0x180f351ae: imul r12, r13
    r12 = v4001;

    // 0x180f351d2: imul rcx, r13
    rcx = v4040;

    // 0x180f351e4: imul r12, r8
    r12 = v4070;

    // 0x180f35219: imul rdx, r8
    rdx = v4130;

    // 0x180f35239: mov r13, qword ptr [rbp - 0x18]
    r13 = v2912;

    // 0x180f3523d: mov rax, r13
    rax = v4175;

    // 0x180f35259: imul rcx, rax
    rcx = v4189;

    // 0x180f3525d: mov rsi, rax
    rsi = v4206;

    // 0x180f35260: mov r8, qword ptr [rbp - 0x40]
    r8 = v2807;

    // 0x180f3527b: mov rax, r13
    rax = v4175;

    // 0x180f35292: imul rcx, rsi
    rcx = v4264;

    // 0x180f352aa: mov rax, qword ptr [rbp - 0x98]
    rax = v3101;

    // 0x180f352cf: mov rax, r13
    rax = v4175;

    // 0x180f352e3: imul r8, rsi
    r8 = v4363;

    // 0x180f353f0: imul rcx, qword ptr [rbp - 0x20]
    rcx = v4751;

    // 0x180f355bb: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4295;

    // 0x180f3567f: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2809;

    // 0x180f35686: mov rax, qword ptr [rbp - 0x18]
    rax = v2912;

    // 0x180f3569a: imul rcx, qword ptr [rbp - 0x20]
    rcx = v5821;

    // 0x180f356b4: mov rax, qword ptr [rbp - 0x90]
    rax = v3073;

    // 0x180f356bb: mov r9, rax
    r9 = v5862;

    // 0x180f356be: xor r9, rsi
    r9 = t4;

    // 0x180f356c1: imul r9, rsi
    r9 = t5;

    // 0x180f356c5: mov rcx, r9
    rcx = v5873;

    // 0x180f356c8: shr rcx, 0x3c
    rcx = t6;

    // 0x180f356cc: mov rdi, r9
    rdi = v5873;

    // 0x180f356cf: shr rdi, 0x20
    rdi = t7;

    // 0x180f356d3: shr rdi, cl
    rdi = t8;

    // 0x180f356e0: mov r11, rax
    r11 = v5862;

    // 0x180f356e3: xor r11, r10
    r11 = t9;

    // 0x180f356e6: imul r11, r10
    r11 = t10;

    // 0x180f356ea: mov rcx, r11
    rcx = v5913;

    // 0x180f356ed: shr rcx, 0x3c
    rcx = t11;

    // 0x180f356f1: mov rdx, r11
    rdx = v5913;

    // 0x180f356f4: shr rdx, 0x20
    rdx = t12;

    // 0x180f356f8: shr rdx, cl
    rdx = t13;

    // 0x180f356fb: xor rdi, r9
    rdi = t14;

    // 0x180f356fe: imul rdi, rsi
    rdi = t15;

    // 0x180f35702: xor rdx, r11
    rdx = t16;

    // 0x180f35705: imul rdx, r10
    rdx = t17;

    // 0x180f35709: xor rdi, rdx
    rdi = t18;

    // 0x180f35716: add rsi, rdi
    rsi = t19;

    // 0x180f35723: mov r9, rax
    r9 = v5862;

    // 0x180f35726: xor r9, rdi
    r9 = t20;

    // 0x180f35729: imul r9, rdi
    r9 = t21;

    // 0x180f3572d: mov rcx, r9
    rcx = v5992;

    // 0x180f35730: shr rcx, 0x3c
    rcx = t22;

    // 0x180f35734: mov r10, r9
    r10 = v5992;

    // 0x180f35737: shr r10, 0x20
    r10 = t23;

    // 0x180f3573b: shr r10, cl
    r10 = t24;

    // 0x180f3573e: xor r10, r9
    r10 = t25;

    // 0x180f35741: imul r10, rdi
    r10 = t26;

    // 0x180f35745: xor r10, rdx
    r10 = t27;

    // 0x180f35752: xor r9, r10
    r9 = t28;

    // 0x180f3575f: mov r10, rax
    r10 = v5862;

    // 0x180f35762: xor r10, rdi
    r10 = t29;

    // 0x180f35765: imul r10, rdi
    r10 = t30;

    // 0x180f35769: mov rcx, r10
    rcx = v6059;

    // 0x180f3576c: shr rcx, 0x3c
    rcx = t31;

    // 0x180f35770: mov r11, r10
    r11 = v6059;

    // 0x180f35773: shr r11, 0x20
    r11 = t32;

    // 0x180f35777: shr r11, cl
    r11 = t33;

    // 0x180f3577a: xor r11, r10
    r11 = t34;

    // 0x180f3577d: imul r11, rdi
    r11 = t35;

    // 0x180f35781: xor r11, rdx
    r11 = t36;

    // 0x180f3578e: xor rcx, r11
    rcx = t37;

    // 0x180f35793: or rcx, r9
    rcx = t38;

    // 0x180f35796: sete dil
    rdi = t39;

    // 0x180f357a4: mov r10, rax
    r10 = v5862;

    // 0x180f357a7: xor r10, r9
    r10 = t40;

    // 0x180f357aa: imul r10, r9
    r10 = t41;

    // 0x180f357ae: mov rcx, r10
    rcx = v6142;

    // 0x180f357b1: shr rcx, 0x3c
    rcx = t42;

    // 0x180f357b5: mov r11, r10
    r11 = v6142;

    // 0x180f357b8: shr r11, 0x20
    r11 = t43;

    // 0x180f357bc: shr r11, cl
    r11 = t44;

    // 0x180f357bf: xor r11, r10
    r11 = t45;

    // 0x180f357c2: imul r11, r9
    r11 = t46;

    // 0x180f357c6: xor r11, rdx
    r11 = t47;

    // 0x180f357db: sete al
    rax = t48;

    // 0x180f357de: and eax, edi
    rax = t49;

    // 0x180f357e0: imul rax, rsi
    rax = t50;

    // 0x180f357e4: mov r8, rax
    r8 = v6211;

    // 0x180f357f1: mov rax, qword ptr [rbp - 0x10]
    rax = v2993;

    // 0x180f357f5: mov rdx, rax
    rdx = v6219;

    // 0x180f357f8: xor rdx, rdi
    rdx = t51;

    // 0x180f357fb: imul rdx, rdi
    rdx = t52;

    // 0x180f357ff: mov rcx, rdx
    rcx = v6230;

    // 0x180f35802: shr rcx, 0x3c
    rcx = t53;

    // 0x180f35806: mov rsi, rdx
    rsi = v6230;

    // 0x180f35809: shr rsi, 0x20
    rsi = t54;

    // 0x180f3580d: shr rsi, cl
    rsi = t55;

    // 0x180f35810: xor rsi, rdx
    rsi = t56;

    // 0x180f3581d: mov r10, rax
    r10 = v6219;

    // 0x180f35820: xor r10, r9
    r10 = t57;

    // 0x180f35823: imul r10, r9
    r10 = t58;

    // 0x180f35827: mov rcx, r10
    rcx = v6277;

    // 0x180f3582a: shr rcx, 0x3c
    rcx = t59;

    // 0x180f3582e: mov rdx, r10
    rdx = v6277;

    // 0x180f35831: shr rdx, 0x20
    rdx = t60;

    // 0x180f35835: shr rdx, cl
    rdx = t61;

    // 0x180f35838: imul rsi, rdi
    rsi = t62;

    // 0x180f3583c: xor rdx, r10
    rdx = t63;

    // 0x180f3583f: imul rdx, r9
    rdx = t64;

    // 0x180f35843: xor rsi, rdx
    rsi = t65;

    // 0x180f35850: mov r9, rax
    r9 = v6219;

    // 0x180f35853: mov r14, rax
    r14 = v6219;

    // 0x180f35856: xor r9, rdi
    r9 = t66;

    // 0x180f35859: imul r9, rdi
    r9 = t67;

    // 0x180f3585d: mov rcx, r9
    rcx = v6341;

    // 0x180f35860: shr rcx, 0x3c
    rcx = t68;

    // 0x180f35864: mov r10, r9
    r10 = v6341;

    // 0x180f35867: shr r10, 0x20
    r10 = t69;

    // 0x180f3586b: shr r10, cl
    r10 = t70;

    // 0x180f35878: xor rax, rsi
    rax = t71;

    // 0x180f3587b: mov r11, rax
    r11 = v6372;

    // 0x180f35885: xor r10, r9
    r10 = t72;

    // 0x180f35888: imul r10, rdi
    r10 = t73;

    // 0x180f3588c: xor r10, rdx
    r10 = t74;

    // 0x180f35899: xor rax, r10
    rax = t75;

    // 0x180f3589c: mov r10, rax
    r10 = v6412;

    // 0x180f358b0: mov rdi, r14
    rdi = v6332;

    // 0x180f358b3: xor rdi, rsi
    rdi = t76;

    // 0x180f358b6: imul rdi, rsi
    rdi = t77;

    // 0x180f358ba: mov rcx, rdi
    rcx = v6443;

    // 0x180f358bd: shr rcx, 0x3c
    rcx = t78;

    // 0x180f358c1: mov r9, rdi
    r9 = v6443;

    // 0x180f358c4: shr r9, 0x20
    r9 = t79;

    // 0x180f358c8: shr r9, cl
    r9 = t80;

    // 0x180f358cb: xor r9, rdi
    r9 = t81;

    // 0x180f358ce: imul r9, rsi
    r9 = t82;

    // 0x180f358d2: xor r9, rdx
    r9 = t83;

    // 0x180f358df: xor rax, r9
    rax = t84;

    // 0x180f358e2: mov rsi, rax
    rsi = v6492;

    // 0x180f358ec: mov rax, rbx
    rax = v5800;

    // 0x180f358f9: mov rax, qword ptr [rbp - 0x28]
    rax = v2881;

    // 0x180f35911: sub r15, r8
    r15 = t85;

    // 0x180f35914: add r15, 0x38008
    r15 = t86;

    // 0x180f3591b: imul r15, rcx
    r15 = v6570;

    // 0x180f3591f: mov rcx, r10
    rcx = v6419;

    // 0x180f35922: or rcx, r11
    rcx = t87;

    // 0x180f35925: or rcx, rsi
    rcx = t88;

    // 0x180f3592d: sete cl
    rcx = t89;

    // 0x180f35930: and ecx, eax
    rcx = t90;

    // 0x180f35932: mov r11, rcx
    r11 = v6603;

    // 0x180f35943: mov rdi, r14
    rdi = v6332;

    // 0x180f35946: xor rdi, rsi
    rdi = t91;

    // 0x180f35949: imul rdi, rsi
    rdi = t92;

    // 0x180f3594d: mov rcx, rdi
    rcx = v6634;

    // 0x180f35950: shr rcx, 0x3c
    rcx = t93;

    // 0x180f35954: mov rax, rdi
    rax = v6634;

    // 0x180f35957: shr rax, 0x20
    rax = t94;

    // 0x180f3595b: shr rax, cl
    rax = t95;

    // 0x180f3595e: xor rax, rdi
    rax = t96;

    // 0x180f35961: imul rax, rsi
    rax = t97;

    // 0x180f35965: xor rax, rdx
    rax = t98;

    // 0x180f3596f: add r8, r15
    r8 = t99;

    // 0x180f35972: mov rcx, rax
    rcx = v6674;

    // 0x180f35975: sub rcx, r8
    rcx = t100;

    // 0x180f35982: add rax, rcx
    rax = t101;

    // 0x180f3598f: mov rdi, r13
    rdi = v5126;

    // 0x180f35999: mov rcx, rdi
    rcx = v6731;

    // 0x180f359a0: mov rdx, rdi
    rdx = v6731;

    // 0x180f359b7: mov r10, r13
    r10 = v5126;

    // 0x180f359c1: mov rcx, r10
    rcx = v6778;

    // 0x180f359c8: mov rdi, r10
    rdi = v6778;

    // 0x180f359ea: mov r9, r13
    r9 = v5126;

    // 0x180f359f4: mov rcx, r9
    rcx = v6840;

    // 0x180f359fb: mov r10, r9
    r10 = v6840;

    // 0x180f35a12: mov r14, rcx
    r14 = v6871;

    // 0x180f35a33: mov r9, rcx
    r9 = v6911;

    // 0x180f35a3d: imul rax, r11
    rax = t102;

    // 0x180f35a48: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2851;

    // 0x180f35a50: add r8, rax
    r8 = t103;

    // 0x180f35a5a: mov r10, r8
    r10 = v6957;

    // 0x180f35a5d: neg r10
    r10 = t104;

    // 0x180f35a6a: sub r12, r8
    r12 = t105;

    // 0x180f35a74: imul r12, rax
    r12 = v6988;

    // 0x180f35a78: mov rcx, r14
    rcx = v6878;

    // 0x180f35a8c: mov rax, r13
    rax = v5126;

    // 0x180f35a96: mov rcx, rax
    rcx = v7035;

    // 0x180f35a9d: mov r9, rax
    r9 = v7035;

    // 0x180f35acd: mov rdi, rax
    rdi = v7116;

    // 0x180f35ae1: mov rcx, r13
    rcx = v7129;

    // 0x180f35ae8: mov r9, r13
    r9 = v7129;

    // 0x180f35b0d: mov rcx, r10
    rcx = v6978;

    // 0x180f35b10: sub rcx, r12
    rcx = t106;

    // 0x180f35b20: add r8, rcx
    r8 = t107;

    // 0x180f35b27: sub r10, r12
    r10 = t108;

    // 0x180f35b2a: sub r10, r8
    r10 = v7239;

    // 0x180f35b37: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3101;

    // 0x180f35b3e: mov r14, rsi
    r14 = v7257;

    // 0x180f35b41: xor r14, r13
    r14 = v7255;

    // 0x180f35b48: mov rcx, r14
    rcx = v7268;

    // 0x180f35b4f: mov rdx, r14
    rdx = v7268;

    // 0x180f35b63: add r11, r10
    r11 = t109;

    // 0x180f35b77: mov r13, rsi
    r13 = v7257;

    // 0x180f35b7a: xor r13, r14
    r13 = v7318;

    // 0x180f35b81: mov rcx, r13
    rcx = v7329;

    // 0x180f35b88: mov r10, r13
    r10 = v7329;

    // 0x180f35ba6: mov rax, rsi
    rax = v7257;

    // 0x180f35ba9: xor rax, r14
    rax = v7376;

    // 0x180f35bb0: mov rcx, rax
    rcx = v7387;

    // 0x180f35bb7: mov r13, rax
    r13 = v7387;

    // 0x180f35be7: mov r9, qword ptr [rbp - 0x80]
    r9 = v3854;

    // 0x180f35bf8: imul r11, rdx
    r11 = v7299;

    // 0x180f35c0c: mov r13, rsi
    r13 = v7257;

    // 0x180f35c0f: xor r13, rdx
    r13 = v7489;

    // 0x180f35c16: mov rcx, r13
    rcx = v7500;

    // 0x180f35c1d: mov r14, r13
    r14 = v7500;

    // 0x180f35c31: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4295;

    // 0x180f35c6f: xor rsi, rax
    rsi = v7590;

    // 0x180f35c76: mov rcx, rsi
    rcx = v7599;

    // 0x180f35c7d: mov r14, rsi
    r14 = v7599;

    // 0x180f35c91: sub r14, qword ptr [rbp - 0xc0]
    r14 = t110;

    // 0x180f35c98: sub r14, r12
    r14 = t111;

    // 0x180f35c9b: sub r14, r11
    r14 = t112;

    // 0x180f35c9e: sub r14, r8
    r14 = v7662;

    // 0x180f35cab: add rax, r14
    rax = t113;

    // 0x180f35cae: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2792;

    // 0x180f35cb5: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6215;

    // 0x180f35cb9: add rcx, rdx
    rcx = t114;

    // 0x180f35cc0: add r15, rcx
    r15 = t115;

    // 0x180f35cc3: add r15, qword ptr [rbp - 0xd0]
    r15 = t116;

    // 0x180f35cca: add r15, r12
    r15 = t117;

    // 0x180f35ccd: add r15, r8
    r15 = v7727;

    // 0x180f35cd0: add r15, r11
    r15 = t118;

    // 0x180f35cdd: add rcx, r15
    rcx = t119;

    // 0x180f35ce4: add rcx, rax
    rcx = v7753;

    // 0x180f35cf5: add rax, qword ptr [rbp - 0x10]
    rax = t120;

    // 0x180f35cf9: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v7098;

    // 0x180f35d07: mov rcx, r13
    rcx = v7583;

    // 0x180f35d0a: mov r8, qword ptr [rbp - 0xa0]
    r8 = v7463;

    // 0x180f35d11: or rcx, r8
    rcx = v7805;

    // 0x180f35d14: mov rdi, rcx
    rdi = v7807;

    // 0x180f35d34: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5841;

    // 0x180f35d4a: or r15, rdi
    r15 = v7814;

    // 0x180f35d4d: imul rax, r15
    rax = v7786;

    // 0x180f35d5b: add rcx, rax
    rcx = t121;

    // 0x180f35d62: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3019;

    // 0x180f35d69: mov rdi, qword ptr [rbp - 0x110]
    rdi = v4153;

    // 0x180f35d70: sub rdi, rdx
    rdi = t122;

    // 0x180f35d73: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6603;

    // 0x180f35d77: or rcx, qword ptr [rbp - 0x20]
    rcx = t123;

    // 0x180f35d7f: mov rax, rdi
    rax = v7916;

    // 0x180f35d82: mov rsi, rdi
    rsi = v7916;

    // 0x180f35d85: imul rax, rcx
    rax = t124;

    // 0x180f35d98: sub rcx, rdx
    rcx = t125;

    // 0x180f35d9b: sub rcx, rax
    rcx = t126;

    // 0x180f35da8: add rdi, rcx
    rdi = t127;

    // 0x180f35dab: lea rcx, [rax + rdx]
    rcx = t128;

    // 0x180f35daf: mov r12, qword ptr [rbp - 0x30]
    r12 = v7160;

    // 0x180f35db3: or r12, qword ptr [rbp - 0x28]
    r12 = v6996;

    // 0x180f35db7: imul rdi, r12
    rdi = v7976;

    // 0x180f35dc2: add rax, rdi
    rax = t129;

    // 0x180f35dc5: add rdi, rcx
    rdi = t130;

    // 0x180f35dc8: mov rcx, rsi
    rcx = v7946;

    // 0x180f35dcb: sub rcx, rax
    rcx = t131;

    // 0x180f35dce: imul rcx, r8
    rcx = v8028;

    // 0x180f35dd2: mov rsi, r8
    rsi = v7805;

    // 0x180f35dd5: add rax, rcx
    rax = t132;

    // 0x180f35dd8: add rdi, rcx
    rdi = t133;

    // 0x180f35ddb: neg rax
    rax = t134;

    // 0x180f35de9: add rdi, rax
    rdi = v8050;

    // 0x180f35df6: mov r10, qword ptr [rbp - 0x128]
    r10 = v3032;

    // 0x180f35dfd: and rcx, r10
    rcx = t135;

    // 0x180f35e00: add rcx, rcx
    rcx = t136;

    // 0x180f35e0d: add rax, r10
    rax = t137;

    // 0x180f35e10: mov r8, rax
    r8 = v8110;

    // 0x180f35e13: sub rax, rcx
    rax = t138;

    // 0x180f35e20: mov r11, r10
    r11 = v8091;

    // 0x180f35e23: and r11, rcx
    r11 = t139;

    // 0x180f35e26: and r8, rcx
    r8 = t140;

    // 0x180f35e29: mov rbx, r10
    rbx = v8091;

    // 0x180f35e2c: shr rbx, 0x22
    rbx = t141;

    // 0x180f35e30: mov r14, r10
    r14 = v8091;

    // 0x180f35e33: shr r14, 0x21
    r14 = t142;

    // 0x180f35e37: and r14d, 0x314feb67
    r14 = t143;

    // 0x180f35e41: adc ebx, 0
    rbx = t144;

    // 0x180f35e44: and rax, rcx
    rax = t145;

    // 0x180f35e4a: sbb ebx, r14d
    rbx = t146;

    // 0x180f35e4d: add ebx, 0x38a7f5b3
    rbx = t147;

    // 0x180f35e53: shl rbx, 0x22
    rbx = t148;

    // 0x180f35e57: sub rax, r10
    rax = t149;

    // 0x180f35e5a: add rax, rbx
    rax = t150;

    // 0x180f35e78: imul rax, qword ptr [rbp - 0x10]
    rax = t151;

    // 0x180f35e7d: lea r8, [rax + r10]
    r8 = t152;

    // 0x180f35e8b: sub rcx, r8
    rcx = t153;

    // 0x180f35e8e: imul rcx, r12
    rcx = v8272;

    // 0x180f35e92: add rax, rcx
    rax = t154;

    // 0x180f35e95: add rcx, r8
    rcx = t155;

    // 0x180f35e98: mov rbx, r11
    rbx = v8256;

    // 0x180f35e9b: mov r9, qword ptr [rbp - 0x130]
    r9 = v3088;

    // 0x180f35ea2: xor rbx, r9
    rbx = t156;

    // 0x180f35ea5: sub rbx, r10
    rbx = t157;

    // 0x180f35ea8: mov r8, rbx
    r8 = v8311;

    // 0x180f35eab: sub r8, rax
    r8 = t158;

    // 0x180f35eae: imul r8, rsi
    r8 = v8321;

    // 0x180f35eb2: add rax, r8
    rax = t159;

    // 0x180f35eb5: add rcx, r8
    rcx = t160;

    // 0x180f35eb8: neg rax
    rax = t161;

    // 0x180f35ebf: add rcx, rax
    rcx = v8341;

    // 0x180f35ec2: mov rax, qword ptr [rbp - 0x138]
    rax = v3045;

    // 0x180f35ec9: mov r14, qword ptr [rbp - 0x118]
    r14 = v3867;

    // 0x180f35eed: imul r8, r15
    r8 = v8383;

    // 0x180f35efe: imul r8, r15
    r8 = v8413;

    // 0x180f35f0f: imul r14, qword ptr [rbp - 0x140]
    r14 = v3058;

    // 0x180f35f21: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7849;

    // 0x180f35f37: add rax, qword ptr [rbp - 0x90]
    rax = t162;

    // 0x180f35f3e: imul rax, r15
    rax = v8447;

    // 0x180f35f42: add rax, r8
    rax = t163;

    // 0x180f35f45: mov r12, qword ptr [rbp - 0xf0]
    r12 = v6492;

    // 0x180f35f4c: or r12, qword ptr [rbp - 0xf8]
    r12 = t164;

    // 0x180f35f53: sub r9, r10
    r9 = t165;

    // 0x180f35f60: or r12, qword ptr [rbp - 0x100]
    r12 = t166;

    // 0x180f35f67: mov r12, qword ptr [rbp - 0x120]
    r12 = v2673;

    // 0x180f35f6e: mov r13, qword ptr [rbp - 0x38]
    r13 = v7765;

    // 0x180f35f76: mov r13, qword ptr [rbp - 0x58]
    r13 = v7893;

    // 0x180f35fa4: setne al
    rax = t167;

    // 0x180f35fa7: or al, r8b
    rax = t167;

    // 0x180f35faa: and al, dl
    rax = t168;

    // 0x180f35fac: movzx eax, al
    rax = t169;

    // 0x180f35faf: mov r14, qword ptr [rbp - 0x88]
    r14 = v7988;

    // 0x180f35fb6: or rax, r14
    rax = t170;

    // 0x180f35fb9: imul rax, r9
    rax = t171;

    // 0x180f35fbd: add r10, rax
    r10 = t172;

    // 0x180f35fc0: sub rbx, rax
    rbx = t173;

    // 0x180f35fc3: sub r9, rax
    r9 = t174;

    // 0x180f35fc6: mov rax, r9
    rax = v8634;

    // 0x180f35fc9: mov r9, qword ptr [rbp - 0xa0]
    r9 = v7463;

    // 0x180f35fd0: imul rbx, r9
    rbx = v8626;

    // 0x180f35fd4: add r10, rbx
    r10 = t175;

    // 0x180f35fd7: sub rax, rbx
    rax = t176;

    // 0x180f35fda: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v7583;

    // 0x180f35fe5: add rax, r10
    rax = v8650;

    // 0x180f35ffa: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2809;

    // 0x180f36001: mov r8, qword ptr [rbp - 0x98]
    r8 = v3101;

    // 0x180f36008: sub rcx, r8
    rcx = v8695;

    // 0x180f36018: imul rax, qword ptr [rbp - 0x10]
    rax = t177;

    // 0x180f3602c: lea rcx, [rax + r8]
    rcx = v8722;

    // 0x180f36030: sub rsi, rcx
    rsi = t178;

    // 0x180f3603d: add rdx, rsi
    rdx = t179;

    // 0x180f36040: sub r11, r8
    r11 = v8256;

    // 0x180f36043: imul rdx, r14
    rdx = v8744;

    // 0x180f36047: sub r11, rax
    r11 = t180;

    // 0x180f3604a: sub r11, rdx
    r11 = t181;

    // 0x180f3604d: imul r11, r9
    r11 = v8772;

    // 0x180f36051: add rcx, rdx
    rcx = t182;

    // 0x180f36054: add rdx, rax
    rdx = t183;

    // 0x180f36057: add rcx, r11
    rcx = t184;

    // 0x180f3605a: add rdx, r11
    rdx = t185;

    // 0x180f3605d: neg rdx
    rdx = t186;

    // 0x180f36064: add rdx, rcx
    rdx = v8800;

    // 0x180f3606f: imul r15, qword ptr [rbp - 0x148]
    r15 = v2974;

    // 0x180f360a6: mov r8, qword ptr [rbp - 0x48]
    r8 = v6603;

    // 0x180f360aa: imul rax, r8
    rax = t187;

    // 0x180f360ae: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2792;

    // 0x180f360b8: sub rsi, rax
    rsi = t188;

    // 0x180f360c5: add rdx, rsi
    rdx = t189;

    // 0x180f360c8: mov rdi, rsi
    rdi = v8907;

    // 0x180f360cb: imul rdx, qword ptr [rbp - 0x28]
    rdx = v8917;

    // 0x180f360e1: sub rdi, rdx
    rdi = t190;

    // 0x180f360e4: add rsi, rdi
    rsi = t191;

    // 0x180f360ec: add rax, rcx
    rax = t192;

    // 0x180f360ef: add rax, rdx
    rax = t193;

    // 0x180f360fc: add rcx, rax
    rcx = t194;

    // 0x180f360ff: add rcx, rsi
    rcx = v8979;

    // 0x180f3610a: mov rax, qword ptr [rbp - 0x108]
    rax = v6674;

    // 0x180f36111: sub rax, qword ptr [rbp - 0x18]
    rax = t195;

    // 0x180f36115: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3006;

    // 0x180f3611c: sub rax, rdi
    rax = t196;

    // 0x180f3611f: mov rcx, rax
    rcx = v9018;

    // 0x180f3612c: add rax, rcx
    rax = t197;

    // 0x180f3612f: mov rdx, qword ptr [rbp - 0x80]
    rdx = v7692;

    // 0x180f36133: add rdx, rdi
    rdx = t198;

    // 0x180f36140: add rcx, rdx
    rcx = t199;

    // 0x180f36143: imul rax, r8
    rax = t200;

    // 0x180f36147: add rcx, rax
    rcx = t201;

    // 0x180f3615c: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6531;

    // 0x180f36160: imul rax, rsi
    rax = v9081;

    // 0x180f3616e: imul rsi, rcx
    rsi = v9089;

    // 0x180f3617f: imul rcx, r8
    rcx = t202;

    // 0x180f36183: sub rsi, rcx
    rsi = t203;

    // 0x180f36190: add rdx, rsi
    rdx = t204;

    // 0x180f36193: imul rdx, r14
    rdx = v9119;

    // 0x180f36197: sub rsi, rdx
    rsi = t205;

    // 0x180f3619a: mov r8, rsi
    r8 = v9131;

    // 0x180f361a7: add rsi, r8
    rsi = t206;

    // 0x180f361aa: imul rsi, qword ptr [rbp - 0x70]
    rsi = v9143;

    // 0x180f361b2: add rax, rcx
    rax = t207;

    // 0x180f361b5: add rax, rdx
    rax = t208;

    // 0x180f361b8: add rax, rsi
    rax = t209;

    // 0x180f361c5: add rcx, rax
    rcx = t210;

    // 0x180f361c8: add rcx, qword ptr [rbp - 0x38]
    rcx = t211;

    // 0x180f361d3: pop rbp
    rbp = v2057;

    // 0x1803e4ce7: mov rsp, r12
    rsp = v8502;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8517;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8081;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8361;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v8405;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8429;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8459;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8672;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8828;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8853;

    // 0x1801a2687: mov rbx, rdx
    rbx = v9247;

    // 0x1801a268a: mov rax, rcx
    rax = v9245;

    // 0x1801a26a1: mov r8, rbx
    r8 = v9413;

    // 0x1801a26a4: imul r8, rdx
    r8 = t212;

    // 0x1801a26a8: mov r13, r8
    r13 = v9423;

    // 0x1801a26ab: shr r13, 0x20
    r13 = t213;

    // 0x1801a26af: mov rcx, r8
    rcx = v9423;

    // 0x1801a26b2: shr rcx, 0x3c
    rcx = t214;

    // 0x1801a26b6: shr r13, cl
    r13 = t215;

    // 0x1801a26c3: movabs r15, 0xea7f9dba1b587db
    r15 = 0xea7f9dba1b587db;

    // 0x1801a26cd: xor r13, r8
    r13 = t216;

    // 0x1801a26d0: imul r13, rdx
    r13 = t217;

    // 0x1801a26d4: xor r13, rbx
    r13 = t218;

    // 0x1801a26e6: lea r14, [rsp + 0x90]
    r14 = 0x7fff001fefb0;

    // 0x1801a26fb: imul rax, r13
    rax = t219;

    // 0x1801a2706: neg rax
    rax = t220;

    // 0x1801a2709: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801a2717: imul rax, r13
    rax = t221;

    // 0x1801a2722: neg rax
    rax = t222;

    // 0x1801a2725: mov r12, qword ptr [rdx + rax]
    r12 = 0x0;

    // 0x1801a2729: imul r9, r13
    r9 = t223;

    // 0x1801a2739: mov rdx, r9
    rdx = v9536;

    // 0x1801a273c: neg rdx
    rdx = t224;

    // 0x1801a273f: mov rdx, qword ptr [rax + rdx]
    rdx = 0x0;

    // 0x1801a274d: imul rax, r13
    rax = t225;

    // 0x1801a275b: xor rsi, rbx
    rsi = t226;

    // 0x1801a275e: xor rsi, rax
    rsi = t227;

    // 0x1801a2761: imul r10, r13
    r10 = t228;

    // 0x1801a2774: sub rax, r10
    rax = t229;

    // 0x1801a2777: mov r8, rsi
    r8 = v9580;

    // 0x1801a277a: call rax
    rsp = 0x7fff001fef18;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t230;
    *(uint8_t*)0x7fff001fee4e = t231;
    *(uint8_t*)0x7fff001fee4d = t232;
    *(uint8_t*)0x7fff001fee4c = t233;
    *(uint8_t*)0x7fff001fee4b = t234;
    *(uint8_t*)0x7fff001fee4a = t235;
    *(uint8_t*)0x7fff001fee49 = t236;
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
    *(uint8_t*)0x7fff001fee7f = t237;
    *(uint8_t*)0x7fff001fee7e = t238;
    *(uint8_t*)0x7fff001fee7d = t239;
    *(uint8_t*)0x7fff001fee7c = t240;
    *(uint8_t*)0x7fff001fee7b = t241;
    *(uint8_t*)0x7fff001fee7a = t242;
    *(uint8_t*)0x7fff001fee79 = t243;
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
    *(uint8_t*)0x7fff001fee27 = t244;
    *(uint8_t*)0x7fff001fee26 = t245;
    *(uint8_t*)0x7fff001fee25 = t246;
    *(uint8_t*)0x7fff001fee24 = t247;
    *(uint8_t*)0x7fff001fee23 = t248;
    *(uint8_t*)0x7fff001fee22 = t249;
    *(uint8_t*)0x7fff001fee21 = t250;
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
    *(uint8_t*)0x7fff001feebf = t251;
    *(uint8_t*)0x7fff001feebe = t252;
    *(uint8_t*)0x7fff001feebd = t253;
    *(uint8_t*)0x7fff001feebc = t254;
    *(uint8_t*)0x7fff001feebb = t255;
    *(uint8_t*)0x7fff001feeba = t256;
    *(uint8_t*)0x7fff001feeb9 = t257;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t258;
    *(uint8_t*)0x7fff001feec6 = t259;
    *(uint8_t*)0x7fff001feec5 = t260;
    *(uint8_t*)0x7fff001feec4 = t261;
    *(uint8_t*)0x7fff001feec3 = t262;
    *(uint8_t*)0x7fff001feec2 = t263;
    *(uint8_t*)0x7fff001feec1 = t264;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t265;
    *(uint8_t*)0x7fff001feee6 = t266;
    *(uint8_t*)0x7fff001feee5 = t267;
    *(uint8_t*)0x7fff001feee4 = t268;
    *(uint8_t*)0x7fff001feee3 = t269;
    *(uint8_t*)0x7fff001feee2 = t270;
    *(uint8_t*)0x7fff001feee1 = t271;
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
    *(uint8_t*)0x7fff001feeff = t272;
    *(uint8_t*)0x7fff001feefe = t273;
    *(uint8_t*)0x7fff001feefd = t274;
    *(uint8_t*)0x7fff001feefc = t275;
    *(uint8_t*)0x7fff001feefb = t276;
    *(uint8_t*)0x7fff001feefa = t277;
    *(uint8_t*)0x7fff001feef9 = t278;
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
    *(uint8_t*)0x7fff001fef0f = t279;
    *(uint8_t*)0x7fff001fef0e = t280;
    *(uint8_t*)0x7fff001fef0d = t281;
    *(uint8_t*)0x7fff001fef0c = t282;
    *(uint8_t*)0x7fff001fef0b = t283;
    *(uint8_t*)0x7fff001fef0a = t284;
    *(uint8_t*)0x7fff001fef09 = t285;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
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
    *(uint8_t*)0x7fff001fef37 = t286;
    *(uint8_t*)0x7fff001fef36 = t287;
    *(uint8_t*)0x7fff001fef35 = t288;
    *(uint8_t*)0x7fff001fef34 = t289;
    *(uint8_t*)0x7fff001fef33 = t290;
    *(uint8_t*)0x7fff001fef32 = t291;
    *(uint8_t*)0x7fff001fef31 = t292;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t293;
    *(uint8_t*)0x7fff001fef66 = t294;
    *(uint8_t*)0x7fff001fef65 = t295;
    *(uint8_t*)0x7fff001fef64 = t296;
    *(uint8_t*)0x7fff001fef63 = t297;
    *(uint8_t*)0x7fff001fef62 = t298;
    *(uint8_t*)0x7fff001fef61 = t299;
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
    *(uint8_t*)0x7fff001fef7f = t300;
    *(uint8_t*)0x7fff001fef7e = t301;
    *(uint8_t*)0x7fff001fef7d = t302;
    *(uint8_t*)0x7fff001fef7c = t303;
    *(uint8_t*)0x7fff001fef7b = t304;
    *(uint8_t*)0x7fff001fef7a = t305;
    *(uint8_t*)0x7fff001fef79 = t306;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t307;
    *(uint8_t*)0x7fff001fefbe = t308;
    *(uint8_t*)0x7fff001fefbd = t309;
    *(uint8_t*)0x7fff001fefbc = t310;
    *(uint8_t*)0x7fff001fefbb = t311;
    *(uint8_t*)0x7fff001fefba = t312;
    *(uint8_t*)0x7fff001fefb9 = t313;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c6126: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180defa68: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180defa79: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180f34d23: push rbp
    *(uint8_t*)0x7fff001fee37 = t307;
    *(uint8_t*)0x7fff001fee36 = t308;
    *(uint8_t*)0x7fff001fee35 = t309;
    *(uint8_t*)0x7fff001fee34 = t310;
    *(uint8_t*)0x7fff001fee33 = t311;
    *(uint8_t*)0x7fff001fee32 = t312;
    *(uint8_t*)0x7fff001fee31 = t313;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180f34d32: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x8f;
    *(uint8_t*)0x7fff001fed86 = 0x77;
    *(uint8_t*)0x7fff001fed85 = 0xc6;
    *(uint8_t*)0x7fff001fed84 = 0x2e;
    *(uint8_t*)0x7fff001fed83 = 0xf3;
    *(uint8_t*)0x7fff001fed82 = 0xe7;
    *(uint8_t*)0x7fff001fed81 = 0x73;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x180f34d65: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4f448bee84cecd31;

    // 0x180f34d78: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4f448bee84cecd32;

    // 0x180f34d7f: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2851;

    // 0x180f34d8f: cmp r15, rax
    *(bytes<0>*)<sym> = 0x91a5900828d5958c;

    // 0x180f34d95: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2881;

    // 0x180f34da3: cmp r15, rax
    *(bytes<0>*)<sym> = 0x91a5900828d5958b;

    // 0x180f34da9: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180f34dc6: mov eax, ebx
    *(bytes<0>*)<sym> = t314;

    // 0x180f34dea: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x23;
    *(uint8_t*)0x7fff001fecee = 0x5c;
    *(uint8_t*)0x7fff001feced = 0x5e;
    *(uint8_t*)0x7fff001fecec = 0x4b;
    *(uint8_t*)0x7fff001feceb = 0xd6;
    *(uint8_t*)0x7fff001fecea = 0xa;
    *(uint8_t*)0x7fff001fece9 = 0x72;
    *(uint64_t*)0x7fff001fece8 = v2974;

    // 0x180f34df6: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t315;
    *(uint8_t*)0x7fff001fee26 = t316;
    *(uint8_t*)0x7fff001fee25 = t317;
    *(uint8_t*)0x7fff001fee24 = t318;
    *(uint8_t*)0x7fff001fee23 = t319;
    *(uint8_t*)0x7fff001fee22 = t320;
    *(uint8_t*)0x7fff001fee21 = t321;
    *(uint64_t*)0x7fff001fee20 = v2993;

    // 0x180f34dff: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x7f;
    *(uint8_t*)0x7fff001fed8a = 0xff;
    *(uint8_t*)0x7fff001fed89 = 0xb6;
    *(uint64_t*)0x7fff001fed88 = v3006;

    // 0x180f34e0b: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = t322;
    *(uint8_t*)0x7fff001fedae = t323;
    *(uint8_t*)0x7fff001fedad = t324;
    *(uint8_t*)0x7fff001fedac = t325;
    *(uint8_t*)0x7fff001fedab = t326;
    *(uint8_t*)0x7fff001fedaa = t327;
    *(uint8_t*)0x7fff001feda9 = t328;
    *(uint64_t*)0x7fff001feda8 = v3019;

    // 0x180f34e1a: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t329;
    *(uint8_t*)0x7fff001fed0e = t330;
    *(uint8_t*)0x7fff001fed0d = t331;
    *(uint8_t*)0x7fff001fed0c = t332;
    *(uint8_t*)0x7fff001fed0b = t333;
    *(uint8_t*)0x7fff001fed0a = t334;
    *(uint8_t*)0x7fff001fed09 = t335;
    *(uint64_t*)0x7fff001fed08 = v3032;

    // 0x180f34e29: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3045;

    // 0x180f34e38: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = t336;
    *(uint8_t*)0x7fff001fecf6 = t337;
    *(uint8_t*)0x7fff001fecf5 = t338;
    *(uint8_t*)0x7fff001fecf4 = t339;
    *(uint8_t*)0x7fff001fecf3 = t340;
    *(uint8_t*)0x7fff001fecf2 = t341;
    *(uint8_t*)0x7fff001fecf1 = t342;
    *(uint64_t*)0x7fff001fecf0 = v3058;

    // 0x180f34e4f: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t343;
    *(uint8_t*)0x7fff001feda6 = t344;
    *(uint8_t*)0x7fff001feda5 = t345;
    *(uint8_t*)0x7fff001feda4 = t346;
    *(uint8_t*)0x7fff001feda3 = t347;
    *(uint8_t*)0x7fff001feda2 = t348;
    *(uint8_t*)0x7fff001feda1 = t349;
    *(uint64_t*)0x7fff001feda0 = v3073;

    // 0x180f34e66: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = t350;
    *(uint8_t*)0x7fff001fed06 = t351;
    *(uint8_t*)0x7fff001fed05 = t352;
    *(uint8_t*)0x7fff001fed04 = t353;
    *(uint8_t*)0x7fff001fed03 = t354;
    *(uint8_t*)0x7fff001fed02 = t355;
    *(uint8_t*)0x7fff001fed01 = t356;
    *(uint64_t*)0x7fff001fed00 = v3088;

    // 0x180f34e75: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3101;

    // 0x180f34e8e: mov qword ptr [r10 + r9], r11
    *(uint8_t*)0x7fff001fedcf = t336;
    *(uint8_t*)0x7fff001fedce = t337;
    *(uint8_t*)0x7fff001fedcd = t338;
    *(uint8_t*)0x7fff001fedcc = t339;
    *(uint8_t*)0x7fff001fedcb = t340;
    *(uint8_t*)0x7fff001fedca = t341;
    *(uint8_t*)0x7fff001fedc9 = t342;
    *(uint64_t*)0x7fff001fedc8 = v3058;

    // 0x180f34ec6: mov qword ptr [r10 + r9], rcx
    *(uint8_t*)0x7fff001fedcf = t357;
    *(uint8_t*)0x7fff001fedce = t358;
    *(uint8_t*)0x7fff001fedcd = t359;
    *(uint8_t*)0x7fff001fedcc = t360;
    *(uint8_t*)0x7fff001fedcb = t361;
    *(uint8_t*)0x7fff001fedca = t362;
    *(uint8_t*)0x7fff001fedc9 = t363;
    *(uint64_t*)0x7fff001fedc8 = v3071;

    // 0x180f34efe: mov qword ptr [r9 + rcx], rbx
    *(uint8_t*)0x7fff001fedcf = t350;
    *(uint8_t*)0x7fff001fedce = t351;
    *(uint8_t*)0x7fff001fedcd = t352;
    *(uint8_t*)0x7fff001fedcc = t353;
    *(uint8_t*)0x7fff001fedcb = t354;
    *(uint8_t*)0x7fff001fedca = t355;
    *(uint8_t*)0x7fff001fedc9 = t356;
    *(uint64_t*)0x7fff001fedc8 = v3088;

    // 0x180f34f36: mov qword ptr [r9 + rcx], rsi
    *(uint8_t*)0x7fff001fedcf = t364;
    *(uint8_t*)0x7fff001fedce = t365;
    *(uint8_t*)0x7fff001fedcd = t366;
    *(uint8_t*)0x7fff001fedcc = t367;
    *(uint8_t*)0x7fff001fedcb = t368;
    *(uint8_t*)0x7fff001fedca = t369;
    *(uint8_t*)0x7fff001fedc9 = t370;
    *(uint64_t*)0x7fff001fedc8 = v2805;

    // 0x180f34f6e: mov qword ptr [rsi + rcx], r8
    *(uint8_t*)0x7fff001fedcf = t371;
    *(uint8_t*)0x7fff001fedce = t372;
    *(uint8_t*)0x7fff001fedcd = t373;
    *(uint8_t*)0x7fff001fedcc = t374;
    *(uint8_t*)0x7fff001fedcb = t375;
    *(uint8_t*)0x7fff001fedca = t376;
    *(uint8_t*)0x7fff001fedc9 = t377;
    *(uint64_t*)0x7fff001fedc8 = v3114;

    // 0x180f34fa6: mov qword ptr [rsi + rcx], rdi
    *(uint8_t*)0x7fff001fedcf = t378;
    *(uint8_t*)0x7fff001fedce = t379;
    *(uint8_t*)0x7fff001fedcd = t380;
    *(uint8_t*)0x7fff001fedcc = t381;
    *(uint8_t*)0x7fff001fedcb = t382;
    *(uint8_t*)0x7fff001fedca = t383;
    *(uint8_t*)0x7fff001fedc9 = t384;
    *(uint64_t*)0x7fff001fedc8 = v3086;

    // 0x180f35016: mov qword ptr [rsi + rcx], r13
    *(uint8_t*)0x7fff001fedcf = t322;
    *(uint8_t*)0x7fff001fedce = t323;
    *(uint8_t*)0x7fff001fedcd = t324;
    *(uint8_t*)0x7fff001fedcc = t325;
    *(uint8_t*)0x7fff001fedcb = t326;
    *(uint8_t*)0x7fff001fedca = t327;
    *(uint8_t*)0x7fff001fedc9 = t328;
    *(uint64_t*)0x7fff001fedc8 = v3019;

    // 0x180f35027: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2912;

    // 0x180f35081: mov qword ptr [rsi + r10], rax
    *(uint8_t*)0x7fff001fedcf = t385;
    *(uint8_t*)0x7fff001fedce = t386;
    *(uint8_t*)0x7fff001fedcd = t387;
    *(uint8_t*)0x7fff001fedcc = t388;
    *(uint8_t*)0x7fff001fedcb = t389;
    *(uint8_t*)0x7fff001fedca = t390;
    *(uint8_t*)0x7fff001fedc9 = t391;
    *(uint64_t*)0x7fff001fedc8 = v3657;

    // 0x180f35093: mov qword ptr [rax + rcx], rsi
    *(uint8_t*)0x7fff001fedcf = t392;
    *(uint8_t*)0x7fff001fedce = t393;
    *(uint8_t*)0x7fff001fedcd = t394;
    *(uint8_t*)0x7fff001fedcc = t395;
    *(uint8_t*)0x7fff001fedcb = t396;
    *(uint8_t*)0x7fff001fedca = t397;
    *(uint8_t*)0x7fff001fedc9 = t398;
    *(uint64_t*)0x7fff001fedc8 = v3672;

    // 0x180f350b1: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v2807;

    // 0x180f350da: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3745;

    // 0x180f350e1: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0xc9;
    *(uint8_t*)0x7fff001fede6 = 0x36;
    *(uint8_t*)0x7fff001fede5 = 0x7c;
    *(uint8_t*)0x7fff001fede4 = 0x18;
    *(uint8_t*)0x7fff001fede3 = 0xbb;
    *(uint8_t*)0x7fff001fede2 = 0xb3;
    *(uint8_t*)0x7fff001fede1 = 0x67;
    *(uint64_t*)0x7fff001fede0 = v3763;

    // 0x180f350e5: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x180f3511d: cmp r15, r14
    *(bytes<0>*)<sym> = 0xff671e74dc352b4;

    // 0x180f3513e: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x4b;
    *(uint8_t*)0x7fff001fed1e = 0x56;
    *(uint8_t*)0x7fff001fed1d = 0x83;
    *(uint8_t*)0x7fff001fed1c = 0x91;
    *(uint8_t*)0x7fff001fed1b = 0x72;
    *(uint8_t*)0x7fff001fed1a = 0xcd;
    *(uint8_t*)0x7fff001fed19 = 0xcb;
    *(uint64_t*)0x7fff001fed18 = v3867;

    // 0x180f35178: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fedc8 = v3917;

    // 0x180f351e8: mov qword ptr [r12 + rax], rcx
    *(uint8_t*)0x7fff001fedcf = 0xdf;
    *(uint8_t*)0x7fff001fedce = 0xee;
    *(uint8_t*)0x7fff001fedcd = 0x4b;
    *(uint8_t*)0x7fff001fedcc = 0x86;
    *(uint64_t*)0x7fff001fedc8 = v4052;

    // 0x180f3521d: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v3854;

    // 0x180f35225: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4153;

    // 0x180f35274: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0xf1;
    *(uint8_t*)0x7fff001fedd6 = 0x7b;
    *(uint8_t*)0x7fff001fedd5 = 0x98;
    *(uint8_t*)0x7fff001fedd4 = 0x10;
    *(uint8_t*)0x7fff001fedd3 = 0x86;
    *(uint8_t*)0x7fff001fedd2 = 0xd1;
    *(uint8_t*)0x7fff001fedd1 = 0xc9;
    *(uint64_t*)0x7fff001fedd0 = v2809;

    // 0x180f3528e: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4212;

    // 0x180f3529c: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4295;

    // 0x180f35337: cmp ebx, edi
    *(bytes<0>*)<sym> = 0xfffff898;

    // 0x180f35340: cmp dx, bx
    *(bytes<0>*)<sym> = 0xfee0;

    // 0x180f35378: test ecx, 0x1fff
    *(bytes<0>*)<sym> = 0xf28;

    // 0x180f35384: cmp edi, ebx
    *(bytes<0>*)<sym> = 0xffffef28;

    // 0x180f3538c: cmp ax, di
    *(bytes<0>*)<sym> = 0x5f3;

    // 0x180f35398: test r15d, 0x1fff
    *(bytes<0>*)<sym> = 0x5f3;

    // 0x180f35446: cmp ebx, esi
    *(bytes<0>*)<sym> = 0xffffef6c;

    // 0x180f3544e: cmp dx, bx
    *(bytes<0>*)<sym> = 0x5b0;

    // 0x180f35488: test eax, 0x1fff
    *(bytes<0>*)<sym> = 0x1222;

    // 0x180f35492: cmp esi, r9d
    *(bytes<0>*)<sym> = 0xfffff222;

    // 0x180f354a0: test r15d, 0x1fff
    *(bytes<0>*)<sym> = 0x1bfd;

    // 0x180f354ad: cmp bx, si
    *(bytes<0>*)<sym> = 0xfbfd;

    // 0x180f3551b: cmp ebx, esi
    *(bytes<0>*)<sym> = 0xfffff256;

    // 0x180f35522: cmp di, bx
    *(bytes<0>*)<sym> = 0x1bd4;

    // 0x180f3555f: test edx, 0x1fff
    *(bytes<0>*)<sym> = 0x923;

    // 0x180f3556a: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x923;

    // 0x180f35572: cmp r15w, bx
    *(bytes<0>*)<sym> = 0xffbb;

    // 0x180f3557f: test r11d, 0x1fff
    *(bytes<0>*)<sym> = 0x1fbb;

    // 0x180f355f7: cmp ebx, edi
    *(bytes<0>*)<sym> = 0xfffffc68;

    // 0x180f355fe: cmp r9w, bx
    *(bytes<0>*)<sym> = 0xf30;

    // 0x180f35632: test r11d, 0x1fff
    *(bytes<0>*)<sym> = 0x1d11;

    // 0x180f35640: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x1d11;

    // 0x180f35653: cmp r14w, r10w
    *(bytes<0>*)<sym> = 0xffff;

    // 0x180f35672: mov dword ptr [rbp - 0x70], eax
    *(uint32_t*)0x7fff001fedc0 = 0xcff6d682;

    // 0x180f356a6: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v5841;

    // 0x180f357d3: cmp r11, rcx
    *(bytes<0>*)<sym> = t399;

    // 0x180f357de: and eax, edi
    *(bytes<0>*)<sym> = t400;

    // 0x180f3587e: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t401;
    *(uint8_t*)0x7fff001fed3e = t402;
    *(uint8_t*)0x7fff001fed3d = t403;
    *(uint8_t*)0x7fff001fed3c = t404;
    *(uint8_t*)0x7fff001fed3b = t405;
    *(uint8_t*)0x7fff001fed3a = t406;
    *(uint8_t*)0x7fff001fed39 = t407;
    *(uint64_t*)0x7fff001fed38 = v6372;

    // 0x180f3589f: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t408;
    *(uint8_t*)0x7fff001fed36 = t409;
    *(uint8_t*)0x7fff001fed35 = t410;
    *(uint8_t*)0x7fff001fed34 = t411;
    *(uint8_t*)0x7fff001fed33 = t412;
    *(uint8_t*)0x7fff001fed32 = t413;
    *(uint8_t*)0x7fff001fed31 = t414;
    *(uint64_t*)0x7fff001fed30 = v6412;

    // 0x180f358e5: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t415;
    *(uint8_t*)0x7fff001fed46 = t416;
    *(uint8_t*)0x7fff001fed45 = t417;
    *(uint8_t*)0x7fff001fed44 = t418;
    *(uint8_t*)0x7fff001fed43 = t419;
    *(uint8_t*)0x7fff001fed42 = t420;
    *(uint8_t*)0x7fff001fed41 = t421;
    *(uint64_t*)0x7fff001fed40 = v6492;

    // 0x180f358ff: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6531;

    // 0x180f3590d: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t422;
    *(uint8_t*)0x7fff001fee1e = t423;
    *(uint8_t*)0x7fff001fee1d = t424;
    *(uint8_t*)0x7fff001fee1c = t425;
    *(uint8_t*)0x7fff001fee1b = t426;
    *(uint8_t*)0x7fff001fee1a = t427;
    *(uint8_t*)0x7fff001fee19 = t428;
    *(uint64_t*)0x7fff001fee18 = v6215;

    // 0x180f35930: and ecx, eax
    *(bytes<0>*)<sym> = t429;

    // 0x180f35935: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t430;
    *(uint8_t*)0x7fff001fedee = t431;
    *(uint8_t*)0x7fff001feded = t432;
    *(uint8_t*)0x7fff001fedec = t433;
    *(uint8_t*)0x7fff001fedeb = t434;
    *(uint8_t*)0x7fff001fedea = t435;
    *(uint8_t*)0x7fff001fede9 = t436;
    *(uint64_t*)0x7fff001fede8 = v6603;

    // 0x180f35968: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t437;
    *(uint8_t*)0x7fff001fed2e = t438;
    *(uint8_t*)0x7fff001fed2d = t439;
    *(uint8_t*)0x7fff001fed2c = t440;
    *(uint8_t*)0x7fff001fed2b = t441;
    *(uint8_t*)0x7fff001fed2a = t442;
    *(uint8_t*)0x7fff001fed29 = t443;
    *(uint64_t*)0x7fff001fed28 = v6674;

    // 0x180f35a15: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xa7;
    *(uint8_t*)0x7fff001fed56 = 0xd6;
    *(uint8_t*)0x7fff001fed55 = 0x51;
    *(uint8_t*)0x7fff001fed54 = 0x8d;
    *(uint8_t*)0x7fff001fed53 = 0xd7;
    *(uint8_t*)0x7fff001fed52 = 0x9f;
    *(uint8_t*)0x7fff001fed51 = 0xc7;
    *(uint64_t*)0x7fff001fed50 = v6871;

    // 0x180f35a36: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xca;
    *(uint8_t*)0x7fff001fed5e = 0xb9;
    *(uint8_t*)0x7fff001fed5d = 0x63;
    *(uint8_t*)0x7fff001fed5c = 0x20;
    *(uint8_t*)0x7fff001fed5b = 0x15;
    *(uint8_t*)0x7fff001fed5a = 0xae;
    *(uint8_t*)0x7fff001fed59 = 0x56;
    *(uint64_t*)0x7fff001fed58 = v6911;

    // 0x180f35a41: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t444;
    *(uint8_t*)0x7fff001fed66 = t445;
    *(uint8_t*)0x7fff001fed65 = t446;
    *(uint8_t*)0x7fff001fed64 = t447;
    *(uint8_t*)0x7fff001fed63 = t448;
    *(uint8_t*)0x7fff001fed62 = t449;
    *(uint8_t*)0x7fff001fed61 = t450;
    *(uint64_t*)0x7fff001fed60 = v6931;

    // 0x180f35a53: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t451;
    *(uint8_t*)0x7fff001fed76 = t452;
    *(uint8_t*)0x7fff001fed75 = t453;
    *(uint8_t*)0x7fff001fed74 = t454;
    *(uint8_t*)0x7fff001fed73 = t455;
    *(uint8_t*)0x7fff001fed72 = t456;
    *(uint8_t*)0x7fff001fed71 = t457;
    *(uint64_t*)0x7fff001fed70 = v6957;

    // 0x180f35a70: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6996;

    // 0x180f35ac3: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0xef;
    *(uint8_t*)0x7fff001fed6e = 0x87;
    *(uint8_t*)0x7fff001fed6d = 0xb4;
    *(uint8_t*)0x7fff001fed6c = 0x73;
    *(uint8_t*)0x7fff001fed6b = 0xb5;
    *(uint8_t*)0x7fff001fed6a = 0xd9;
    *(uint8_t*)0x7fff001fed69 = 0x6;
    *(uint64_t*)0x7fff001fed68 = v7098;

    // 0x180f35af8: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7160;

    // 0x180f35b06: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0xbc;
    *(uint8_t*)0x7fff001fed4e = 0x6e;
    *(uint8_t*)0x7fff001fed4d = 0xdf;
    *(uint8_t*)0x7fff001fed4c = 0x7;
    *(uint8_t*)0x7fff001fed4b = 0xf3;
    *(uint8_t*)0x7fff001fed4a = 0xf6;
    *(uint8_t*)0x7fff001fed49 = 0x9c;
    *(uint64_t*)0x7fff001fed48 = v7189;

    // 0x180f35bf1: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7463;

    // 0x180f35c38: mov dword ptr [rcx + rbx], edi
    *(uint8_t*)0x7fff001fedcb = 0xcf;
    *(uint8_t*)0x7fff001fedca = 0xf6;
    *(uint8_t*)0x7fff001fedc9 = 0xd6;
    *(uint32_t*)0x7fff001fedc8 = 0xcff6d682;

    // 0x180f35c52: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4b008b67264cf78e;

    // 0x180f35cbc: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t458;
    *(uint8_t*)0x7fff001fedb6 = t459;
    *(uint8_t*)0x7fff001fedb5 = t460;
    *(uint8_t*)0x7fff001fedb4 = t461;
    *(uint8_t*)0x7fff001fedb3 = t462;
    *(uint8_t*)0x7fff001fedb2 = t463;
    *(uint8_t*)0x7fff001fedb1 = t464;
    *(uint64_t*)0x7fff001fedb0 = v7692;

    // 0x180f35ce7: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t465;
    *(uint8_t*)0x7fff001fedfe = t466;
    *(uint8_t*)0x7fff001fedfd = t467;
    *(uint8_t*)0x7fff001fedfc = t468;
    *(uint8_t*)0x7fff001fedfb = t469;
    *(uint8_t*)0x7fff001fedfa = t470;
    *(uint8_t*)0x7fff001fedf9 = t471;
    *(uint64_t*)0x7fff001fedf8 = v7765;

    // 0x180f35d17: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7807;

    // 0x180f35d3b: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0xcf;
    *(uint8_t*)0x7fff001fedba = 0xf6;
    *(uint8_t*)0x7fff001fedb9 = 0xd6;
    *(uint64_t*)0x7fff001fedb8 = v7849;

    // 0x180f35d5e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t472;
    *(uint8_t*)0x7fff001fedde = t473;
    *(uint8_t*)0x7fff001feddd = t474;
    *(uint8_t*)0x7fff001feddc = t475;
    *(uint8_t*)0x7fff001feddb = t476;
    *(uint8_t*)0x7fff001fedda = t477;
    *(uint8_t*)0x7fff001fedd9 = t478;
    *(uint64_t*)0x7fff001fedd8 = v7893;

    // 0x180f35d7b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t479;
    *(uint8_t*)0x7fff001fee26 = t480;
    *(uint8_t*)0x7fff001fee25 = t481;
    *(uint8_t*)0x7fff001fee24 = t482;
    *(uint8_t*)0x7fff001fee23 = t483;
    *(uint8_t*)0x7fff001fee22 = t484;
    *(uint8_t*)0x7fff001fee21 = t485;
    *(uint64_t*)0x7fff001fee20 = v7926;

    // 0x180f35dbb: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7988;

    // 0x180f35de2: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7583;

    // 0x180f35e37: and r14d, 0x314feb67
    *(bytes<0>*)<sym> = t486;

    // 0x180f35e3e: cmp r8, r11
    *(bytes<0>*)<sym> = t487;

    // 0x180f35e41: adc ebx, 0
    *(bytes<0>*)<sym> = t488;

    // 0x180f35e47: cmp r8, rax
    *(bytes<0>*)<sym> = t489;

    // 0x180f35e4a: sbb ebx, r14d
    *(bytes<0>*)<sym> = t490;

    // 0x180f35e4d: add ebx, 0x38a7f5b3
    *(bytes<0>*)<sym> = t491;

    // 0x180f35f72: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t492;
    *(uint8_t*)0x7fff001fee46 = t493;
    *(uint8_t*)0x7fff001fee45 = t494;
    *(uint8_t*)0x7fff001fee44 = t495;
    *(uint8_t*)0x7fff001fee43 = t496;
    *(uint8_t*)0x7fff001fee42 = t497;
    *(uint8_t*)0x7fff001fee41 = t498;
    *(uint64_t*)0x7fff001fee40 = v8504;

    // 0x180f35f7a: mov qword ptr [r12 + 0x38], r13
    *(uint8_t*)0x7fff001fee7f = t499;
    *(uint8_t*)0x7fff001fee7e = t500;
    *(uint8_t*)0x7fff001fee7d = t501;
    *(uint8_t*)0x7fff001fee7c = t502;
    *(uint8_t*)0x7fff001fee7b = t503;
    *(uint8_t*)0x7fff001fee7a = t504;
    *(uint8_t*)0x7fff001fee79 = t505;
    *(uint64_t*)0x7fff001fee78 = v8517;

    // 0x180f35f7f: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t506;
    *(uint8_t*)0x7fff001feebe = t507;
    *(uint8_t*)0x7fff001feebd = t508;
    *(uint8_t*)0x7fff001feebc = t509;
    *(uint8_t*)0x7fff001feebb = t510;
    *(uint8_t*)0x7fff001feeba = t511;
    *(uint8_t*)0x7fff001feeb9 = t512;
    *(uint64_t*)0x7fff001feeb8 = v8081;

    // 0x180f35f84: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t513;
    *(uint8_t*)0x7fff001feec6 = t514;
    *(uint8_t*)0x7fff001feec5 = t515;
    *(uint8_t*)0x7fff001feec4 = t516;
    *(uint8_t*)0x7fff001feec3 = t517;
    *(uint8_t*)0x7fff001feec2 = t518;
    *(uint8_t*)0x7fff001feec1 = t519;
    *(uint64_t*)0x7fff001feec0 = v8361;

    // 0x180f35f8c: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v8405;

    // 0x180f35f94: mov qword ptr [r12 + 0xa0], r14
    *(uint8_t*)0x7fff001feee7 = t520;
    *(uint8_t*)0x7fff001feee6 = t521;
    *(uint8_t*)0x7fff001feee5 = t522;
    *(uint8_t*)0x7fff001feee4 = t523;
    *(uint8_t*)0x7fff001feee3 = t524;
    *(uint8_t*)0x7fff001feee2 = t525;
    *(uint8_t*)0x7fff001feee1 = t526;
    *(uint64_t*)0x7fff001feee0 = v8429;

    // 0x180f35f9c: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t527;
    *(uint8_t*)0x7fff001fef0e = t528;
    *(uint8_t*)0x7fff001fef0d = t529;
    *(uint8_t*)0x7fff001fef0c = t530;
    *(uint8_t*)0x7fff001fef0b = t531;
    *(uint8_t*)0x7fff001fef0a = t532;
    *(uint8_t*)0x7fff001fef09 = t533;
    *(uint64_t*)0x7fff001fef08 = v8459;

    // 0x180f35fac: movzx eax, al
    *(bytes<0>*)<sym> = t534;
    *(bytes<0>*)<sym> = t535;

    // 0x180f35fe8: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t536;
    *(uint8_t*)0x7fff001fef66 = t537;
    *(uint8_t*)0x7fff001fef65 = t538;
    *(uint8_t*)0x7fff001fef64 = t539;
    *(uint8_t*)0x7fff001fef63 = t540;
    *(uint8_t*)0x7fff001fef62 = t541;
    *(uint8_t*)0x7fff001fef61 = t542;
    *(uint64_t*)0x7fff001fef60 = v8672;

    // 0x180f36067: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t543;
    *(uint8_t*)0x7fff001fefb6 = t544;
    *(uint8_t*)0x7fff001fefb5 = t545;
    *(uint8_t*)0x7fff001fefb4 = t546;
    *(uint8_t*)0x7fff001fefb3 = t547;
    *(uint8_t*)0x7fff001fefb2 = t548;
    *(uint8_t*)0x7fff001fefb1 = t549;
    *(uint64_t*)0x7fff001fefb0 = v8828;

    // 0x180f36084: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v8853;

    // 0x180f36102: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t550;
    *(uint8_t*)0x7fff001fefde = t551;
    *(uint8_t*)0x7fff001fefdd = t552;
    *(uint8_t*)0x7fff001fefdc = t553;
    *(uint8_t*)0x7fff001fefdb = t554;
    *(uint8_t*)0x7fff001fefda = t555;
    *(uint8_t*)0x7fff001fefd9 = t556;
    *(uint64_t*)0x7fff001fefd8 = v8987;

    // 0x180f3614a: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t557;
    *(uint8_t*)0x7fff001fefe6 = t558;
    *(uint8_t*)0x7fff001fefe5 = t559;
    *(uint8_t*)0x7fff001fefe4 = t560;
    *(uint8_t*)0x7fff001fefe3 = t561;
    *(uint8_t*)0x7fff001fefe2 = t562;
    *(uint8_t*)0x7fff001fefe1 = t563;
    *(uint64_t*)0x7fff001fefe0 = v9062;

    // 0x1803e4cea: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x4c;
    *(uint64_t*)0x7fff001fee38 = 0x1803e4cef;

    // 0x1803e4cf7: call 0x1801a2674
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x4c;
    *(uint64_t*)0x7fff001feff8 = 0x1803e4cfc;

    // 0x1801a2674: push r15
    *(uint8_t*)0x7fff001feff7 = t564;
    *(uint8_t*)0x7fff001feff6 = t565;
    *(uint8_t*)0x7fff001feff5 = t566;
    *(uint8_t*)0x7fff001feff4 = t567;
    *(uint8_t*)0x7fff001feff3 = t568;
    *(uint8_t*)0x7fff001feff2 = t569;
    *(uint8_t*)0x7fff001feff1 = t570;
    *(uint64_t*)0x7fff001feff0 = v9253;

    // 0x1801a2676: push r14
    *(uint8_t*)0x7fff001fefef = t571;
    *(uint8_t*)0x7fff001fefee = t572;
    *(uint8_t*)0x7fff001fefed = t573;
    *(uint8_t*)0x7fff001fefec = t574;
    *(uint8_t*)0x7fff001fefeb = t575;
    *(uint8_t*)0x7fff001fefea = t576;
    *(uint8_t*)0x7fff001fefe9 = t577;
    *(uint64_t*)0x7fff001fefe8 = v9257;

    // 0x1801a2678: push r13
    *(uint8_t*)0x7fff001fefe7 = t578;
    *(uint8_t*)0x7fff001fefe6 = t579;
    *(uint8_t*)0x7fff001fefe5 = t580;
    *(uint8_t*)0x7fff001fefe4 = t581;
    *(uint8_t*)0x7fff001fefe3 = t582;
    *(uint8_t*)0x7fff001fefe2 = t583;
    *(uint8_t*)0x7fff001fefe1 = t584;
    *(uint64_t*)0x7fff001fefe0 = v9277;

    // 0x1801a267a: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9267;

    // 0x1801a267c: push rsi
    *(uint8_t*)0x7fff001fefd7 = t585;
    *(uint8_t*)0x7fff001fefd6 = t586;
    *(uint8_t*)0x7fff001fefd5 = t587;
    *(uint8_t*)0x7fff001fefd4 = t588;
    *(uint8_t*)0x7fff001fefd3 = t589;
    *(uint8_t*)0x7fff001fefd2 = t590;
    *(uint8_t*)0x7fff001fefd1 = t591;
    *(uint64_t*)0x7fff001fefd0 = v9273;

    // 0x1801a267d: push rdi
    *(uint8_t*)0x7fff001fefcf = t592;
    *(uint8_t*)0x7fff001fefce = t593;
    *(uint8_t*)0x7fff001fefcd = t594;
    *(uint8_t*)0x7fff001fefcc = t595;
    *(uint8_t*)0x7fff001fefcb = t596;
    *(uint8_t*)0x7fff001fefca = t597;
    *(uint8_t*)0x7fff001fefc9 = t598;
    *(uint64_t*)0x7fff001fefc8 = v9231;

    // 0x1801a267e: push rbp
    *(uint8_t*)0x7fff001fefc7 = t599;
    *(uint8_t*)0x7fff001fefc6 = t600;
    *(uint8_t*)0x7fff001fefc5 = t601;
    *(uint8_t*)0x7fff001fefc4 = t602;
    *(uint8_t*)0x7fff001fefc3 = t603;
    *(uint8_t*)0x7fff001fefc2 = t604;
    *(uint8_t*)0x7fff001fefc1 = t605;
    *(uint64_t*)0x7fff001fefc0 = v9287;

    // 0x1801a267f: push rbx
    *(uint8_t*)0x7fff001fefbf = t606;
    *(uint8_t*)0x7fff001fefbe = t607;
    *(uint8_t*)0x7fff001fefbd = t608;
    *(uint8_t*)0x7fff001fefbc = t609;
    *(uint8_t*)0x7fff001fefbb = t610;
    *(uint8_t*)0x7fff001fefba = t611;
    *(uint8_t*)0x7fff001fefb9 = t612;
    *(uint64_t*)0x7fff001fefb8 = v9265;

    // 0x1801a26df: mov qword ptr [rcx], 0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x0;

    // 0x1801a26ee: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fefb7 = t613;
    *(uint8_t*)0x7fff001fefb6 = t614;
    *(uint8_t*)0x7fff001fefb5 = t615;
    *(uint8_t*)0x7fff001fefb4 = t616;
    *(uint8_t*)0x7fff001fefb3 = t617;
    *(uint8_t*)0x7fff001fefb2 = t618;
    *(uint8_t*)0x7fff001fefb1 = t619;
    *(uint64_t*)0x7fff001fefb0 = v9415;

    // 0x1801a2734: mov qword ptr [rsp + 0x38], r9
    *(uint8_t*)0x7fff001fef5f = t620;
    *(uint8_t*)0x7fff001fef5e = t621;
    *(uint8_t*)0x7fff001fef5d = t622;
    *(uint8_t*)0x7fff001fef5c = t623;
    *(uint8_t*)0x7fff001fef5b = t624;
    *(uint8_t*)0x7fff001fef5a = t625;
    *(uint8_t*)0x7fff001fef59 = t626;
    *(uint64_t*)0x7fff001fef58 = v9536;

    // 0x1801a276c: mov qword ptr [rsp + 0x80], r10
    *(uint8_t*)0x7fff001fefa7 = t627;
    *(uint8_t*)0x7fff001fefa6 = t628;
    *(uint8_t*)0x7fff001fefa5 = t629;
    *(uint8_t*)0x7fff001fefa4 = t630;
    *(uint8_t*)0x7fff001fefa3 = t631;
    *(uint8_t*)0x7fff001fefa2 = t632;
    *(uint8_t*)0x7fff001fefa1 = t633;
    *(uint64_t*)0x7fff001fefa0 = v9587;

    // 0x1801a277a: call rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x80;
    *(uint8_t*)0x7fff001fef1a = 0x1a;
    *(uint8_t*)0x7fff001fef19 = 0x27;
    *(uint64_t*)0x7fff001fef18 = 0x1801a277c;

    // 0xe53b21db991da63c: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t634;
    *(uint8_t*)0xe53b21db991da63c = t634;

    // 0xe53b21db991da63e: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t635;
    *(uint8_t*)0xe53b21db991da63c = t635;

    // 0xe53b21db991da640: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t636;
    *(uint8_t*)0xe53b21db991da63c = t636;

    // 0xe53b21db991da642: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t637;
    *(uint8_t*)0xe53b21db991da63c = t637;

    // 0xe53b21db991da644: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t638;
    *(uint8_t*)0xe53b21db991da63c = t638;

    // 0xe53b21db991da646: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t639;
    *(uint8_t*)0xe53b21db991da63c = t639;

    // 0xe53b21db991da648: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t640;
    *(uint8_t*)0xe53b21db991da63c = t640;

    // 0xe53b21db991da64a: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t641;
    *(uint8_t*)0xe53b21db991da63c = t641;

    // 0xe53b21db991da64c: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t642;
    *(uint8_t*)0xe53b21db991da63c = t642;

    // 0xe53b21db991da64e: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t643;
    *(uint8_t*)0xe53b21db991da63c = t643;

    // 0xe53b21db991da650: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t644;
    *(uint8_t*)0xe53b21db991da63c = t644;

    // 0xe53b21db991da652: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t645;
    *(uint8_t*)0xe53b21db991da63c = t645;

    // 0xe53b21db991da654: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t646;
    *(uint8_t*)0xe53b21db991da63c = t646;

    // 0xe53b21db991da656: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t647;
    *(uint8_t*)0xe53b21db991da63c = t647;

    // 0xe53b21db991da658: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t648;
    *(uint8_t*)0xe53b21db991da63c = t648;

    // 0xe53b21db991da65a: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t649;
    *(uint8_t*)0xe53b21db991da63c = t649;

    // 0xe53b21db991da65c: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t650;
    *(uint8_t*)0xe53b21db991da63c = t650;

    // 0xe53b21db991da65e: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t651;
    *(uint8_t*)0xe53b21db991da63c = t651;

    // 0xe53b21db991da660: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t652;
    *(uint8_t*)0xe53b21db991da63c = t652;

    // 0xe53b21db991da662: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t653;
    *(uint8_t*)0xe53b21db991da63c = t653;

    // 0xe53b21db991da664: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t654;
    *(uint8_t*)0xe53b21db991da63c = t654;

    // 0xe53b21db991da666: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t655;
    *(uint8_t*)0xe53b21db991da63c = t655;

    // 0xe53b21db991da668: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t656;
    *(uint8_t*)0xe53b21db991da63c = t656;

    // 0xe53b21db991da66a: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t657;
    *(uint8_t*)0xe53b21db991da63c = t657;

    // 0xe53b21db991da66c: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t658;
    *(uint8_t*)0xe53b21db991da63c = t658;

    // 0xe53b21db991da66e: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t659;
    *(uint8_t*)0xe53b21db991da63c = t659;

    // 0xe53b21db991da670: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t660;
    *(uint8_t*)0xe53b21db991da63c = t660;

    // 0xe53b21db991da672: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t661;
    *(uint8_t*)0xe53b21db991da63c = t661;

    // 0xe53b21db991da674: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t662;
    *(uint8_t*)0xe53b21db991da63c = t662;

    // 0xe53b21db991da676: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t663;
    *(uint8_t*)0xe53b21db991da63c = t663;

    // 0xe53b21db991da678: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t664;
    *(uint8_t*)0xe53b21db991da63c = t664;

    // 0xe53b21db991da67a: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t665;
    *(uint8_t*)0xe53b21db991da63c = t665;

    // 0xe53b21db991da67c: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t666;
    *(uint8_t*)0xe53b21db991da63c = t666;

    // 0xe53b21db991da67e: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t667;
    *(uint8_t*)0xe53b21db991da63c = t667;

    // 0xe53b21db991da680: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t668;
    *(uint8_t*)0xe53b21db991da63c = t668;

    // 0xe53b21db991da682: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t669;
    *(uint8_t*)0xe53b21db991da63c = t669;

    // 0xe53b21db991da684: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t670;
    *(uint8_t*)0xe53b21db991da63c = t670;

    // 0xe53b21db991da686: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t671;
    *(uint8_t*)0xe53b21db991da63c = t671;

    // 0xe53b21db991da688: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t672;
    *(uint8_t*)0xe53b21db991da63c = t672;

    // 0xe53b21db991da68a: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t673;
    *(uint8_t*)0xe53b21db991da63c = t673;

    // 0xe53b21db991da68c: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t674;
    *(uint8_t*)0xe53b21db991da63c = t674;

    // 0xe53b21db991da68e: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t675;
    *(uint8_t*)0xe53b21db991da63c = t675;

    // 0xe53b21db991da690: add byte ptr [rax], al
    *(uint8_t*)0xe53b21db991da63c = t676;
    *(uint8_t*)0xe53b21db991da63c = t676;
```
