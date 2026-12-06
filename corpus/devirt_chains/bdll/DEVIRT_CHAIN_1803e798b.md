# Devirtualized pseudocode — chain bdll_1803e798b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e798b` |
| seed | `0x16b96a1f076fea2f` |
| insns_emulated | `1084` |
| expected_insns | `992` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 957 |
| raw mem_writes | 1233 |
| stmts after lifting | 2190 |
| constant-only writes before fold | 1293 |
| constant-only writes after fold  | 1293 |
| byte-stores coalesced | 122 |
| stmts killed by DCE | 692 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v3384 - v3945)
    t2 = (v3945 + v3960)
    t3 = (v4017 - v3960)
    t4 = (v4326 - v4328)
    t5 = (v4734 - v4725)
    t6 = (v4725 + v4744)
    t7 = (v4750 - v4744)
    t8 = (v4832 + v4732)
    t9 = (v4839 - v4823)
   t10 = (v4855 + v4847)
   t11 = (v4823 + v4865)
   t12 = (v4869 - v4865)
   t13 = (v5873 ^ v5869)
   t14 = (v5875 * v5869)
   t15 = (v5886 >> 0x3c)
   t16 = (v5895 >> 0x20)
   t17 = (v5897 >> (zext<64>(extract<7:0>(v5888)) & 0x3f))
   t18 = (v5904 ^ v5882)
   t19 = (v5935 * v5869)
   t20 = (v5948 ^ v5946)
   t21 = (v5950 * v5946)
   t22 = (v5961 >> 0x3c)
   t23 = (v5970 >> 0x20)
   t24 = (v5972 >> (zext<64>(extract<7:0>(v5963)) & 0x3f))
   t25 = (v5979 ^ v5957)
   t26 = (v5986 * v5946)
   t27 = (v5942 ^ v5993)
   t28 = (v6004 ^ v5997)
   t29 = (v6015 ^ v6013)
   t30 = (v6017 * v6013)
   t31 = (v6028 >> 0x3c)
   t32 = (v6037 >> 0x20)
   t33 = (v6039 >> (zext<64>(extract<7:0>(v6030)) & 0x3f))
   t34 = (v6046 ^ v6024)
   t35 = (v6053 * v6013)
   t36 = (v6060 ^ v5993)
   t37 = (v6073 ^ v6071)
   t38 = (v6075 * v6071)
   t39 = (v6086 >> 0x3c)
   t40 = (v6095 >> 0x20)
   t41 = (v6097 >> (zext<64>(extract<7:0>(v6088)) & 0x3f))
   t42 = (v6111 ^ v6064)
   t43 = (v6113 | v6006)
   t44 = (v6104 ^ v6082)
   t45 = (v6127 * v6071)
   t46 = (v6134 ^ v5993)
   t47 = (v6145 ^ v6138)
   t48 = (v6147 | v6120)
   t49 = concat(0x0, ((v6187 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v6210)
   t51 = (v5871 ^ v6220)
   t52 = (v6222 * v6220)
   t53 = (v6233 >> 0x3c)
   t54 = (v6242 >> 0x20)
   t55 = (v6244 >> (zext<64>(extract<7:0>(v6235)) & 0x3f))
   t56 = (v6251 ^ v6229)
   t57 = (v6258 * v6220)
   t58 = (v6265 ^ v5993)
   t59 = (v6269 - v5607)
   t60 = (v6276 - v5642)
   t61 = (v6292 - v6178)
   t62 = (v6308 + v6300)
   t63 = (v6310 * v6218)
   t64 = (v6352 + v6360)
   t65 = (v6416 - v6418)
   t66 = (v6364 | v6165)
   t67 = (v6441 | v6428)
   t68 = (v6494 * v6448)
   t69 = (v6448 | v6459)
   t70 = (v6420 * v6513)
   t71 = (v6520 + v6418)
   t72 = (v6554 - v6556)
   t73 = (v6556 + v6566)
   t74 = (v6580 - v6572)
   t75 = (v6566 + v6592)
   t76 = (v6604 - v6572)
   t77 = (v6606 - v6592)
   t78 = (v6592 + v6572)
   t79 = -(v6596)
   t80 = (v6644 * v6428)
   t81 = (v6652 + v6660)
   t82 = (v6714 - v6716)
   t83 = (v6743 - v6716)
   t84 = (v6745 - v6739)
   t85 = (v6761 + v6739)
   t86 = (v6716 + v6765)
   t87 = (v6718 - v6765)
   t88 = -(v6765)
   t89 = (v6809 * v6428)
   t90 = (v6817 + v6801)
   t91 = (v6840 * v6842)
   t92 = (v6850 * v6848)
   t93 = (v6856 * v6842)
   t94 = (v6867 + v6852)
   t95 = (v6900 + v6852)
   t96 = (v6908 - v6877)
   t97 = (v6877 + v6918)
   t98 = (v6844 + v6922)
   t99 = (v6863 - v6922)
  t100 = (v6852 - v6877)
  t101 = (v6948 - v6918)
  t102 = (v6976 * v6428)
  t103 = (v6984 + v6968)
  t104 = (v7007 - v6890)
  t105 = (v7017 + v7009)
  t106 = (v7074 * v7019)
  t107 = (v7081 + v6900)
  t108 = (v7104 - v7106)
  t109 = (v7108 * v6513)
  t110 = (v7116 + v7106)
  t111 = (v7141 * v6513)
  t112 = (v7145 + v2809)
  t113 = (v7106 - v7168)
  t114 = (v7168 + v7180)
  t115 = (v7192 - v7184)
  t116 = (v7180 + v7204)
  t117 = -(v7208)
  t118 = (v7031 - v7184)
  t119 = (v7230 - v7204)
  t120 = (v7256 + v7248)
  t121 = (v7204 + v7238)
  t122 = (v7258 * v6428)
  t123 = (v7274 + v7282)
  t124 = (v7305 - v7307)
  t125 = (v7307 + v7317)
  t126 = (v7321 - v7317)
  t127 = (v7309 - v7317)
  t128 = (v7329 + v7353)
  t129 = (v7345 - v7353)
  t130 = (v7365 * v7373)
  t131 = (v7380 + v7357)
  t132 = (v7407 * v6513)
  t133 = (v7415 + v7405)
  t134 = (v7438 - v7440)
  t135 = (v7442 * v6513)
  t136 = (v7450 + v7440)
  t137 = (v7473 - v7475)
  t138 = (v7477 * v6513)
  t139 = (v7485 + v7475)
  t140 = (v6502 + v7514)
  t141 = (v7541 - v7543)
  t142 = (v7545 * v6513)
  t143 = (v7553 + v7543)
  t144 = (v7747 * v6218)
  t145 = (v7791 + v7755)
  t146 = (v7807 + v7799)
  t147 = (v7809 + v6377)
  t148 = (v7971 * v7969)
  t149 = (v7977 >> 0x20)
  t150 = (v7986 >> 0x3c)
  t151 = (v7979 >> (zext<64>(extract<7:0>(v7988)) & 0x3f))
  t152 = (v7995 ^ v7973)
  t153 = (v8002 * v7969)
  t154 = (v8009 ^ v7967)
  t155 = (v8020 * v8013)
  t156 = (v8026 ^ v8022)
  t157 = (v8013 * v8043)
  t158 = (v8049 ^ v8045)
  t159 = (v8068 * v7965)
  t160 = extract<127:64>((zext<?>(v8068) * zext<?>(v7965)))
  t161 = extract<63:0>(bvudiv(concat(v8071, v8070), zext<?>(v7857)))
  t162 = extract<63:0>(bvurem(concat(v8071, v8070), zext<?>(v7857)))
  t163 = extract<63:56>(v2059)
  t164 = extract<55:48>(v2059)
  t165 = extract<47:40>(v2059)
  t166 = extract<39:32>(v2059)
  t167 = extract<31:24>(v2059)
  t168 = extract<23:16>(v2059)
  t169 = extract<15:8>(v2059)
  t170 = extract<63:56>(v2050)
  t171 = extract<55:48>(v2050)
  t172 = extract<47:40>(v2050)
  t173 = extract<39:32>(v2050)
  t174 = extract<31:24>(v2050)
  t175 = extract<23:16>(v2050)
  t176 = extract<15:8>(v2050)
  t177 = extract<63:56>(v2056)
  t178 = extract<55:48>(v2056)
  t179 = extract<47:40>(v2056)
  t180 = extract<39:32>(v2056)
  t181 = extract<31:24>(v2056)
  t182 = extract<23:16>(v2056)
  t183 = extract<15:8>(v2056)
  t184 = extract<63:56>(v2048)
  t185 = extract<55:48>(v2048)
  t186 = extract<47:40>(v2048)
  t187 = extract<39:32>(v2048)
  t188 = extract<31:24>(v2048)
  t189 = extract<23:16>(v2048)
  t190 = extract<15:8>(v2048)
  t191 = extract<63:56>(v2049)
  t192 = extract<55:48>(v2049)
  t193 = extract<47:40>(v2049)
  t194 = extract<39:32>(v2049)
  t195 = extract<31:24>(v2049)
  t196 = extract<23:16>(v2049)
  t197 = extract<15:8>(v2049)
  t198 = extract<63:56>(v2055)
  t199 = extract<55:48>(v2055)
  t200 = extract<47:40>(v2055)
  t201 = extract<39:32>(v2055)
  t202 = extract<31:24>(v2055)
  t203 = extract<23:16>(v2055)
  t204 = extract<15:8>(v2055)
  t205 = extract<63:56>(v2054)
  t206 = extract<55:48>(v2054)
  t207 = extract<47:40>(v2054)
  t208 = extract<39:32>(v2054)
  t209 = extract<31:24>(v2054)
  t210 = extract<23:16>(v2054)
  t211 = extract<15:8>(v2054)
  t212 = extract<63:56>(v2051)
  t213 = extract<55:48>(v2051)
  t214 = extract<47:40>(v2051)
  t215 = extract<39:32>(v2051)
  t216 = extract<31:24>(v2051)
  t217 = extract<23:16>(v2051)
  t218 = extract<15:8>(v2051)
  t219 = extract<63:56>(v2247)
  t220 = extract<55:48>(v2247)
  t221 = extract<47:40>(v2247)
  t222 = extract<39:32>(v2247)
  t223 = extract<31:24>(v2247)
  t224 = extract<23:16>(v2247)
  t225 = extract<15:8>(v2247)
  t226 = extract<63:56>(v2058)
  t227 = extract<55:48>(v2058)
  t228 = extract<47:40>(v2058)
  t229 = extract<39:32>(v2058)
  t230 = extract<31:24>(v2058)
  t231 = extract<23:16>(v2058)
  t232 = extract<15:8>(v2058)
  t233 = extract<63:56>(v2053)
  t234 = extract<55:48>(v2053)
  t235 = extract<47:40>(v2053)
  t236 = extract<39:32>(v2053)
  t237 = extract<31:24>(v2053)
  t238 = extract<23:16>(v2053)
  t239 = extract<15:8>(v2053)
  t240 = extract<63:56>(v2057)
  t241 = extract<55:48>(v2057)
  t242 = extract<47:40>(v2057)
  t243 = extract<39:32>(v2057)
  t244 = extract<31:24>(v2057)
  t245 = extract<23:16>(v2057)
  t246 = extract<15:8>(v2057)
  t247 = extract<63:56>(v3280)
  t248 = extract<55:48>(v3280)
  t249 = extract<47:40>(v3280)
  t250 = extract<39:32>(v3280)
  t251 = extract<31:24>(v3280)
  t252 = extract<23:16>(v3280)
  t253 = extract<15:8>(v3280)
  t254 = extract<63:56>(v3293)
  t255 = extract<55:48>(v3293)
  t256 = extract<47:40>(v3293)
  t257 = extract<39:32>(v3293)
  t258 = extract<31:24>(v3293)
  t259 = extract<23:16>(v3293)
  t260 = extract<15:8>(v3293)
  t261 = extract<63:56>(v3319)
  t262 = extract<55:48>(v3319)
  t263 = extract<47:40>(v3319)
  t264 = extract<39:32>(v3319)
  t265 = extract<31:24>(v3319)
  t266 = extract<23:16>(v3319)
  t267 = extract<15:8>(v3319)
  t268 = extract<63:56>(v3332)
  t269 = extract<55:48>(v3332)
  t270 = extract<47:40>(v3332)
  t271 = extract<39:32>(v3332)
  t272 = extract<31:24>(v3332)
  t273 = extract<23:16>(v3332)
  t274 = extract<15:8>(v3332)
  t275 = extract<63:56>(v3345)
  t276 = extract<55:48>(v3345)
  t277 = extract<47:40>(v3345)
  t278 = extract<39:32>(v3345)
  t279 = extract<31:24>(v3345)
  t280 = extract<23:16>(v3345)
  t281 = extract<15:8>(v3345)
  t282 = extract<63:56>(v3358)
  t283 = extract<55:48>(v3358)
  t284 = extract<47:40>(v3358)
  t285 = extract<39:32>(v3358)
  t286 = extract<31:24>(v3358)
  t287 = extract<23:16>(v3358)
  t288 = extract<15:8>(v3358)
  t289 = extract<63:56>(v3371)
  t290 = extract<55:48>(v3371)
  t291 = extract<47:40>(v3371)
  t292 = extract<39:32>(v3371)
  t293 = extract<31:24>(v3371)
  t294 = extract<23:16>(v3371)
  t295 = extract<15:8>(v3371)
  t296 = extract<63:56>(v3384)
  t297 = extract<55:48>(v3384)
  t298 = extract<47:40>(v3384)
  t299 = extract<39:32>(v3384)
  t300 = extract<31:24>(v3384)
  t301 = extract<23:16>(v3384)
  t302 = extract<15:8>(v3384)
  t303 = extract<63:56>(v3410)
  t304 = extract<55:48>(v3410)
  t305 = extract<47:40>(v3410)
  t306 = extract<39:32>(v3410)
  t307 = extract<31:24>(v3410)
  t308 = extract<23:16>(v3410)
  t309 = extract<15:8>(v3410)
  t310 = extract<63:56>(v3423)
  t311 = extract<55:48>(v3423)
  t312 = extract<47:40>(v3423)
  t313 = extract<39:32>(v3423)
  t314 = extract<31:24>(v3423)
  t315 = extract<23:16>(v3423)
  t316 = extract<15:8>(v3423)
  t317 = extract<63:56>(v3449)
  t318 = extract<55:48>(v3449)
  t319 = extract<47:40>(v3449)
  t320 = extract<39:32>(v3449)
  t321 = extract<31:24>(v3449)
  t322 = extract<23:16>(v3449)
  t323 = extract<15:8>(v3449)
  t324 = (extract<31:0>(v6208) & 0x1)
  t325 = extract<63:56>(v6218)
  t326 = extract<55:48>(v6218)
  t327 = extract<47:40>(v6218)
  t328 = extract<39:32>(v6218)
  t329 = extract<31:24>(v6210)
  t330 = extract<23:16>(v6210)
  t331 = extract<15:8>(v6210)
  t332 = extract<63:56>(v6377)
  t333 = extract<55:48>(v6377)
  t334 = extract<47:40>(v6377)
  t335 = extract<39:32>(v6377)
  t336 = extract<31:24>(v6377)
  t337 = extract<23:16>(v6377)
  t338 = extract<15:8>(v6377)
  t339 = extract<63:56>(v6524)
  t340 = extract<55:48>(v6524)
  t341 = extract<47:40>(v6524)
  t342 = extract<39:32>(v6524)
  t343 = extract<31:24>(v6524)
  t344 = extract<23:16>(v6524)
  t345 = extract<15:8>(v6524)
  t346 = extract<63:56>(v6664)
  t347 = extract<55:48>(v6664)
  t348 = extract<47:40>(v6664)
  t349 = extract<39:32>(v6664)
  t350 = extract<31:24>(v6664)
  t351 = extract<23:16>(v6664)
  t352 = extract<15:8>(v6664)
  t353 = extract<63:56>(v6821)
  t354 = extract<55:48>(v6821)
  t355 = extract<47:40>(v6821)
  t356 = extract<39:32>(v6821)
  t357 = extract<31:24>(v6821)
  t358 = extract<23:16>(v6821)
  t359 = extract<15:8>(v6821)
  t360 = extract<63:56>(v6988)
  t361 = extract<55:48>(v6988)
  t362 = extract<47:40>(v6988)
  t363 = extract<39:32>(v6988)
  t364 = extract<31:24>(v6988)
  t365 = extract<23:16>(v6988)
  t366 = extract<15:8>(v6988)
  t367 = extract<63:56>(v7085)
  t368 = extract<55:48>(v7085)
  t369 = extract<47:40>(v7085)
  t370 = extract<39:32>(v7085)
  t371 = extract<31:24>(v7085)
  t372 = extract<23:16>(v7085)
  t373 = extract<15:8>(v7085)
  t374 = extract<63:56>(v7120)
  t375 = extract<55:48>(v7120)
  t376 = extract<47:40>(v7120)
  t377 = extract<39:32>(v7120)
  t378 = extract<31:24>(v7120)
  t379 = extract<23:16>(v7120)
  t380 = extract<15:8>(v7120)
  t381 = extract<63:56>(v7149)
  t382 = extract<55:48>(v7149)
  t383 = extract<47:40>(v7149)
  t384 = extract<39:32>(v7149)
  t385 = extract<31:24>(v7149)
  t386 = extract<23:16>(v7149)
  t387 = extract<15:8>(v7149)
  t388 = extract<63:56>(v7286)
  t389 = extract<55:48>(v7286)
  t390 = extract<47:40>(v7286)
  t391 = extract<39:32>(v7286)
  t392 = extract<31:24>(v7286)
  t393 = extract<23:16>(v7286)
  t394 = extract<15:8>(v7286)
  t395 = extract<63:56>(v7384)
  t396 = extract<55:48>(v7384)
  t397 = extract<47:40>(v7384)
  t398 = extract<39:32>(v7384)
  t399 = extract<31:24>(v7384)
  t400 = extract<23:16>(v7384)
  t401 = extract<15:8>(v7384)
  t402 = extract<63:56>(v7419)
  t403 = extract<55:48>(v7419)
  t404 = extract<47:40>(v7419)
  t405 = extract<39:32>(v7419)
  t406 = extract<31:24>(v7419)
  t407 = extract<23:16>(v7419)
  t408 = extract<15:8>(v7419)
  t409 = extract<63:56>(v7454)
  t410 = extract<55:48>(v7454)
  t411 = extract<47:40>(v7454)
  t412 = extract<39:32>(v7454)
  t413 = extract<31:24>(v7454)
  t414 = extract<23:16>(v7454)
  t415 = extract<15:8>(v7454)
  t416 = extract<63:56>(v7489)
  t417 = extract<55:48>(v7489)
  t418 = extract<47:40>(v7489)
  t419 = extract<39:32>(v7489)
  t420 = extract<31:24>(v7489)
  t421 = extract<23:16>(v7489)
  t422 = extract<15:8>(v7489)
  t423 = extract<63:56>(v7522)
  t424 = extract<55:48>(v7522)
  t425 = extract<47:40>(v7522)
  t426 = extract<39:32>(v7522)
  t427 = extract<31:24>(v7522)
  t428 = extract<23:16>(v7522)
  t429 = extract<15:8>(v7522)
  t430 = extract<63:56>(v7557)
  t431 = extract<55:48>(v7557)
  t432 = extract<47:40>(v7557)
  t433 = extract<39:32>(v7557)
  t434 = extract<31:24>(v7557)
  t435 = extract<23:16>(v7557)
  t436 = extract<15:8>(v7557)
  t437 = extract<63:56>(v7893)
  t438 = extract<55:48>(v7893)
  t439 = extract<47:40>(v7893)
  t440 = extract<39:32>(v7893)
  t441 = extract<31:24>(v7893)
  t442 = extract<23:16>(v7893)
  t443 = extract<15:8>(v7893)
  t444 = extract<63:56>(v7851)
  t445 = extract<55:48>(v7851)
  t446 = extract<47:40>(v7851)
  t447 = extract<39:32>(v7851)
  t448 = extract<31:24>(v7851)
  t449 = extract<23:16>(v7851)
  t450 = extract<15:8>(v7851)
  t451 = extract<63:56>(v7885)
  t452 = extract<55:48>(v7885)
  t453 = extract<47:40>(v7885)
  t454 = extract<39:32>(v7885)
  t455 = extract<31:24>(v7885)
  t456 = extract<23:16>(v7885)
  t457 = extract<15:8>(v7885)
  t458 = (v7879 & v8028)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800f0f8b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1815224db: mov rbp, rsp
    rbp = v2770;

    // 0x1815224e5: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x1815224f4: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x181522518: mov rdi, rsi
    rdi = v2809;

    // 0x181522568: mov rdx, qword ptr [r12 + 0x10]
    rdx = v2109;

    // 0x181522584: mov r10, rdx
    r10 = v2938;

    // 0x18152258e: mov rcx, r10
    rcx = v2960;

    // 0x181522595: mov r9, r10
    r9 = v2960;

    // 0x1815225bd: mov r8, rdx
    r8 = v2938;

    // 0x1815225c7: mov rcx, r8
    rcx = v3021;

    // 0x1815225ce: mov rbx, r8
    rbx = v3021;

    // 0x1815225f9: mov rbx, rdx
    rbx = v2938;

    // 0x181522603: mov rcx, rbx
    rcx = v3089;

    // 0x18152260a: mov rax, rbx
    rax = v3089;

    // 0x181522611: shr rax, cl
    rax = v3104;

    // 0x181522628: mov rbx, rdx
    rbx = v2938;

    // 0x181522632: mov rcx, rbx
    rcx = v3147;

    // 0x181522639: mov r14, rbx
    r14 = v3147;

    // 0x181522671: imul rax, r13
    rax = v3214;

    // 0x181522690: mov rcx, rdx
    rcx = v3251;

    // 0x181522697: mov r8, rdx
    r8 = v3251;

    // 0x1815226a1: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1815226ad: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1815226b9: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1815226c5: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1815226d1: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1815226e0: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x1815226ec: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1815226f8: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x181522707: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2247;

    // 0x181522725: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x181522734: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x181522743: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x18152274f: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x181522762: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x181522794: add rcx, rax
    rcx = v3473;

    // 0x1815227a3: mov r11, qword ptr [rbp - 0x70]
    r11 = v2809;

    // 0x1815227ce: mov rcx, r14
    rcx = v3606;

    // 0x1815227d4: imul rcx, r13
    rcx = v3610;

    // 0x1815227d8: mov rax, qword ptr [rcx + rax]
    rax = v2991;

    // 0x1815227fe: mov rcx, r14
    rcx = v3606;

    // 0x181522804: imul rcx, r13
    rcx = v3680;

    // 0x181522808: mov rax, qword ptr [rcx + rax]
    rax = v2991;

    // 0x18152281d: mov rdx, qword ptr [rbp - 8]
    rdx = v2828;

    // 0x181522830: mov rax, r14
    rax = v3606;

    // 0x181522836: imul rax, r13
    rax = v3750;

    // 0x18152283a: mov rax, qword ptr [rax + rcx]
    rax = v2991;

    // 0x18152285e: mov rax, r14
    rax = v3606;

    // 0x181522864: imul rax, r13
    rax = v3818;

    // 0x181522868: mov rax, qword ptr [rax + rcx]
    rax = v2991;

    // 0x18152288c: mov rax, r14
    rax = v3606;

    // 0x181522892: imul rax, r13
    rax = v3886;

    // 0x181522896: mov rax, qword ptr [rax + rcx]
    rax = v2991;

    // 0x1815228ba: sub r15, rcx
    r15 = t1;

    // 0x1815228bd: imul r15, r13
    r15 = v3952;

    // 0x1815228cd: mov r12, qword ptr [rbp - 0x48]
    r12 = v2805;

    // 0x1815228f1: mov rdi, r14
    rdi = v3606;

    // 0x1815228f7: add rcx, r15
    rcx = t2;

    // 0x1815228fa: sub rdi, r15
    rdi = t3;

    // 0x1815228fd: imul rdi, rax
    rdi = v4033;

    // 0x181522901: mov rcx, qword ptr [rdi + rcx]
    rcx = v2991;

    // 0x181522910: mov rdi, rcx
    rdi = v4045;

    // 0x181522913: mov r9, rcx
    r9 = v4045;

    // 0x181522925: mov rdx, rdi
    rdx = v4084;

    // 0x18152292f: mov rdx, r9
    rdx = v4058;

    // 0x181522932: mov r10, r9
    r10 = v4058;

    // 0x18152296a: mov r8, r10
    r8 = v4110;

    // 0x181522988: btr rdx, 0x3f
    rdx = v4184;

    // 0x18152298d: or rdx, rcx
    rdx = v4233;

    // 0x1815229a7: mov r9, qword ptr [rbp - 0x88]
    r9 = v3306;

    // 0x1815229b9: mov rcx, r14
    rcx = v3606;

    // 0x1815229c3: imul rcx, r8
    rcx = v4282;

    // 0x1815229e5: mov rcx, r14
    rcx = v3606;

    // 0x1815229e8: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3345;

    // 0x1815229ec: sub rcx, rdi
    rcx = t4;

    // 0x1815229ef: imul rcx, r8
    rcx = v4330;

    // 0x181522a07: mov rdi, r14
    rdi = v3606;

    // 0x181522a1a: imul rdx, r8
    rdx = v4382;

    // 0x181522a3b: mov rbx, rdi
    rbx = v4413;

    // 0x181522a45: mov rcx, r9
    rcx = v4253;

    // 0x181522a68: imul r8, r13
    r8 = v4463;

    // 0x181522a8c: imul r9, rax
    r9 = v4502;

    // 0x181522ae9: mov r9, qword ptr [rbp - 0x20]
    r9 = v3436;

    // 0x181522b0e: imul r8, r15
    r8 = v4591;

    // 0x181522b16: imul r10, rax
    r10 = v4620;

    // 0x181522b35: mov rbx, qword ptr [rbp - 8]
    rbx = v2828;

    // 0x181522b48: mov r9, qword ptr [rbp - 0x78]
    r9 = v3449;

    // 0x181522b4c: mov rdx, r9
    rdx = v4732;

    // 0x181522b4f: sub rdx, rdi
    rdx = t5;

    // 0x181522b52: imul rdx, r13
    rdx = v4736;

    // 0x181522b56: mov r8, r14
    r8 = v3606;

    // 0x181522b5c: add rdi, rdx
    rdi = t6;

    // 0x181522b5f: sub r8, rdx
    r8 = t7;

    // 0x181522b62: imul r8, rax
    r8 = v4766;

    // 0x181522b66: mov rdx, qword ptr [r8 + rdi]
    rdx = v4421;

    // 0x181522b95: add rdx, r9
    rdx = t8;

    // 0x181522b98: sub rdx, rsi
    rdx = t9;

    // 0x181522ba5: add rdi, rdx
    rdi = t10;

    // 0x181522ba8: imul rdi, r13
    rdi = v4857;

    // 0x181522baf: add rsi, rdi
    rsi = t11;

    // 0x181522bb2: sub r14, rdi
    r14 = t12;

    // 0x181522bb5: imul r14, rax
    r14 = v4885;

    // 0x181522bb9: mov rsi, qword ptr [r14 + rsi]
    rsi = v4421;

    // 0x181522bd7: mov r8, rsi
    r8 = v4897;

    // 0x181522bda: mov r9, rsi
    r9 = v4897;

    // 0x181522be4: mov rcx, r8
    rcx = v4929;

    // 0x181522beb: mov rsi, r8
    rsi = v4929;

    // 0x181522c02: mov r11, rcx
    r11 = v4960;

    // 0x181522c16: mov r8, r9
    r8 = v4920;

    // 0x181522c20: mov rcx, r8
    rcx = v4992;

    // 0x181522c27: mov rdx, r8
    rdx = v4992;

    // 0x181522c45: mov r8, r9
    r8 = v4920;

    // 0x181522c48: mov r10, r9
    r10 = v4920;

    // 0x181522c52: mov rcx, r8
    rcx = v5052;

    // 0x181522c59: mov r9, r8
    r9 = v5052;

    // 0x181522c87: imul r11, r15
    r11 = v4968;

    // 0x181522ca3: mov r14, qword ptr [rbp - 0x10]
    r14 = v3525;

    // 0x181522ca7: sub r11, r14
    r11 = v5152;

    // 0x181522cb1: imul r11, rdi
    r11 = v5164;

    // 0x181522cc5: mov rdi, r10
    rdi = v5043;

    // 0x181522ccc: mov r9, r10
    r9 = v5043;

    // 0x181522cd6: mov rcx, r9
    rcx = v5209;

    // 0x181522cdd: mov r10, r9
    r10 = v5209;

    // 0x181522d06: mov r10, rdx
    r10 = v5280;

    // 0x181522d13: mov r9, rdi
    r9 = v5187;

    // 0x181522d1d: mov rcx, r9
    rcx = v5295;

    // 0x181522d24: mov rdx, r9
    rdx = v5295;

    // 0x181522d35: mov rbx, r10
    rbx = v5326;

    // 0x181522d46: add r14, r11
    r14 = v5172;

    // 0x181522d4c: mov r9, r14
    r9 = v5364;

    // 0x181522d59: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3436;

    // 0x181522d5d: mov r10, rdi
    r10 = v5384;

    // 0x181522d60: xor r10, rsi
    r10 = v5382;

    // 0x181522d67: mov rcx, r10
    rcx = v5395;

    // 0x181522d6e: mov r8, r10
    r8 = v5395;

    // 0x181522d96: mov r10, rdi
    r10 = v5384;

    // 0x181522d99: xor r10, rdx
    r10 = v5445;

    // 0x181522da0: mov rcx, r10
    rcx = v5456;

    // 0x181522da7: mov rsi, r10
    rsi = v5456;

    // 0x181522dd2: mov r10, rdi
    r10 = v5384;

    // 0x181522dd5: mov r15, rdi
    r15 = v5384;

    // 0x181522dd8: xor r10, r8
    r10 = v5512;

    // 0x181522ddf: mov rcx, r10
    rcx = v5525;

    // 0x181522de6: mov r14, r10
    r14 = v5525;

    // 0x181522e15: mov r14, r9
    r14 = v5380;

    // 0x181522e18: add r14, r13
    r14 = v5605;

    // 0x181522e30: imul r8, rdi
    r8 = v5617;

    // 0x181522e34: mov r9, r8
    r9 = v5638;

    // 0x181522e49: mov r8, r15
    r8 = v5516;

    // 0x181522e4c: mov r10, r15
    r10 = v5516;

    // 0x181522e4f: xor r10, rax
    r10 = v5660;

    // 0x181522e56: mov rcx, r10
    rcx = v5673;

    // 0x181522e5d: mov r15, r10
    r15 = v5673;

    // 0x181522e83: mov rdi, rcx
    rdi = v5737;

    // 0x181522e90: mov r10, r8
    r10 = v5662;

    // 0x181522e93: xor r10, rax
    r10 = v5741;

    // 0x181522e9a: mov rcx, r10
    rcx = v5752;

    // 0x181522ea1: mov r15, r10
    r15 = v5752;

    // 0x181522ec1: mov rsi, r14
    rsi = v5607;

    // 0x181522eec: mov r8, qword ptr [rbp - 0x50]
    r8 = v3358;

    // 0x181522ef0: mov r15, r8
    r15 = v5871;

    // 0x181522ef3: xor r15, rax
    r15 = t13;

    // 0x181522ef6: imul r15, rax
    r15 = t14;

    // 0x181522efa: mov rcx, r15
    rcx = v5882;

    // 0x181522efd: shr rcx, 0x3c
    rcx = t15;

    // 0x181522f01: mov r13, r15
    r13 = v5882;

    // 0x181522f04: shr r13, 0x20
    r13 = t16;

    // 0x181522f08: shr r13, cl
    r13 = t17;

    // 0x181522f0f: lea r14, [r9 + rbx]
    r14 = v5642;

    // 0x181522f23: xor r13, r15
    r13 = t18;

    // 0x181522f26: imul r13, rax
    r13 = t19;

    // 0x181522f34: mov rax, r8
    rax = v5871;

    // 0x181522f37: xor rax, r15
    rax = t20;

    // 0x181522f3a: imul rax, r15
    rax = t21;

    // 0x181522f3e: mov rcx, rax
    rcx = v5957;

    // 0x181522f41: shr rcx, 0x3c
    rcx = t22;

    // 0x181522f45: mov rdx, rax
    rdx = v5957;

    // 0x181522f48: shr rdx, 0x20
    rdx = t23;

    // 0x181522f4c: shr rdx, cl
    rdx = t24;

    // 0x181522f4f: xor rdx, rax
    rdx = t25;

    // 0x181522f52: imul rdx, r15
    rdx = t26;

    // 0x181522f56: xor r13, rdx
    r13 = t27;

    // 0x181522f63: xor r15, r13
    r15 = t28;

    // 0x181522f70: mov rax, r8
    rax = v5871;

    // 0x181522f73: xor rax, rsi
    rax = t29;

    // 0x181522f76: imul rax, rsi
    rax = t30;

    // 0x181522f7a: mov rcx, rax
    rcx = v6024;

    // 0x181522f7d: shr rcx, 0x3c
    rcx = t31;

    // 0x181522f81: mov r13, rax
    r13 = v6024;

    // 0x181522f84: shr r13, 0x20
    r13 = t32;

    // 0x181522f88: shr r13, cl
    r13 = t33;

    // 0x181522f8b: xor r13, rax
    r13 = t34;

    // 0x181522f8e: imul r13, rsi
    r13 = t35;

    // 0x181522f92: xor r13, rdx
    r13 = t36;

    // 0x181522f9f: mov rax, r8
    rax = v5871;

    // 0x181522fa2: xor rax, r9
    rax = t37;

    // 0x181522fa5: imul rax, r9
    rax = t38;

    // 0x181522fa9: mov rcx, rax
    rcx = v6082;

    // 0x181522fac: shr rcx, 0x3c
    rcx = t39;

    // 0x181522fb0: mov rsi, rax
    rsi = v6082;

    // 0x181522fb3: shr rsi, 0x20
    rsi = t40;

    // 0x181522fb7: shr rsi, cl
    rsi = t41;

    // 0x181522fc4: xor rcx, r13
    rcx = t42;

    // 0x181522fc7: or rcx, r15
    rcx = t43;

    // 0x181522fca: xor rsi, rax
    rsi = t44;

    // 0x181522fcd: imul rsi, r9
    rsi = t45;

    // 0x181522fd1: xor rsi, rdx
    rsi = t46;

    // 0x181522fde: xor rax, rsi
    rax = t47;

    // 0x181522fe1: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4541;

    // 0x181522ff2: imul r10, rsi
    r10 = v5927;

    // 0x181522ff6: or rax, rcx
    rax = t48;

    // 0x181523000: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5117;

    // 0x181523010: sete al
    rax = t49;

    // 0x181523013: and eax, edi
    rax = t50;

    // 0x181523015: mov r12, rax
    r12 = v6211;

    // 0x181523022: xor r8, rax
    r8 = t51;

    // 0x181523025: imul r8, rax
    r8 = t52;

    // 0x181523029: mov rcx, r8
    rcx = v6229;

    // 0x18152302c: shr rcx, 0x3c
    rcx = t53;

    // 0x181523030: mov rdi, r8
    rdi = v6229;

    // 0x181523033: shr rdi, 0x20
    rdi = t54;

    // 0x181523037: shr rdi, cl
    rdi = t55;

    // 0x18152303a: xor rdi, r8
    rdi = t56;

    // 0x18152303d: imul rdi, rax
    rdi = t57;

    // 0x181523041: xor rdi, rdx
    rdi = t58;

    // 0x181523044: sub rdi, qword ptr [rbp - 0x10]
    rdi = t59;

    // 0x181523048: sub rdi, qword ptr [rbp - 0xc0]
    rdi = t60;

    // 0x18152304f: sub rdi, rbx
    rdi = v6284;

    // 0x181523052: sub rdi, r10
    rdi = t61;

    // 0x18152305f: add rax, rdi
    rax = t62;

    // 0x181523069: add r11, qword ptr [rbp - 0x28]
    r11 = v6318;

    // 0x181523080: imul rax, r12
    rax = t63;

    // 0x181523084: mov r8, r12
    r8 = v6218;

    // 0x18152308b: add r15, rax
    r15 = t64;

    // 0x18152309c: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2673;

    // 0x1815230a3: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3436;

    // 0x1815230a7: mov rax, rsi
    rax = v6400;

    // 0x1815230ae: add rax, qword ptr [rbp - 0x40]
    rax = v4630;

    // 0x1815230b2: mov r9, qword ptr [rbp - 0x90]
    r9 = v3280;

    // 0x1815230b9: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3762;

    // 0x1815230c0: sub r9, r10
    r9 = t65;

    // 0x1815230c3: or r8, qword ptr [rbp - 0x58]
    r8 = t66;

    // 0x1815230c7: mov r11, qword ptr [rbp - 8]
    r11 = v5625;

    // 0x1815230cb: mov rdi, r11
    rdi = v6435;

    // 0x1815230ce: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v5783;

    // 0x1815230d5: or rdi, rbx
    rdi = v6437;

    // 0x1815230d8: or rdi, r8
    rdi = t67;

    // 0x1815230db: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5326;

    // 0x1815230df: mov r14, rdx
    r14 = v6455;

    // 0x1815230e2: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5134;

    // 0x1815230e6: or r14, rcx
    r14 = v6459;

    // 0x1815230e9: imul rax, r14
    rax = v6408;

    // 0x1815230fb: imul r13, rdi
    r13 = t68;

    // 0x1815230ff: or rdi, rcx
    rdi = t69;

    // 0x181523102: or rdi, rdx
    rdi = v6506;

    // 0x181523105: imul r9, rdi
    r9 = t70;

    // 0x181523109: add r9, r10
    r9 = t71;

    // 0x181523115: mov r9, qword ptr [rbp - 0x18]
    r9 = v5043;

    // 0x181523119: mov rax, qword ptr [rbp - 0x108]
    rax = v3293;

    // 0x181523120: sub r9, rax
    r9 = t72;

    // 0x181523123: imul r9, r14
    r9 = v6558;

    // 0x181523127: mov r15, r14
    r15 = v6461;

    // 0x18152312a: add rax, r9
    rax = t73;

    // 0x18152312d: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3410;

    // 0x181523134: sub r10, rax
    r10 = t74;

    // 0x181523137: mov rsi, r11
    rsi = v6435;

    // 0x18152313a: imul r10, r11
    r10 = v6582;

    // 0x18152313e: add r9, r10
    r9 = t75;

    // 0x181523141: mov r11, qword ptr [rbp - 0x50]
    r11 = v3358;

    // 0x181523145: sub r11, rax
    r11 = t76;

    // 0x181523148: sub r11, r10
    r11 = t77;

    // 0x18152314b: add r10, rax
    r10 = t78;

    // 0x18152314e: neg r9
    r9 = t79;

    // 0x181523155: mov r14, rbx
    r14 = v6439;

    // 0x181523158: sub r11, r9
    r11 = v6614;

    // 0x18152315b: add r10, r9
    r10 = v6622;

    // 0x18152315e: imul r11, r8
    r11 = t80;

    // 0x181523162: add r10, r11
    r10 = t81;

    // 0x181523174: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2805;

    // 0x181523185: mov rax, qword ptr [rbp - 0xb0]
    rax = v2792;

    // 0x181523192: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3423;

    // 0x181523199: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3319;

    // 0x1815231a0: sub r10, rcx
    r10 = t82;

    // 0x1815231a3: mov r11, r15
    r11 = v6570;

    // 0x1815231aa: imul r11, r10
    r11 = v6718;

    // 0x1815231ae: mov rbx, r9
    rbx = v6706;

    // 0x1815231b1: sub rbx, rcx
    rbx = t83;

    // 0x1815231b4: sub rbx, r11
    rbx = t84;

    // 0x1815231b7: imul rbx, rsi
    rbx = v6753;

    // 0x1815231bb: add rbx, r11
    rbx = t85;

    // 0x1815231be: add rcx, rbx
    rcx = t86;

    // 0x1815231c1: sub r10, rbx
    r10 = t87;

    // 0x1815231c4: neg rbx
    rbx = t88;

    // 0x1815231cb: add rcx, rbx
    rcx = v6773;

    // 0x1815231ce: sub r10, rbx
    r10 = v6781;

    // 0x1815231d1: imul r10, r8
    r10 = t89;

    // 0x1815231d5: add r10, rcx
    r10 = t90;

    // 0x1815231e7: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3332;

    // 0x1815231ee: imul r10, rcx
    r10 = t91;

    // 0x1815231fc: mov rbx, rcx
    rbx = v6842;

    // 0x1815231ff: imul rbx, r11
    rbx = t92;

    // 0x181523206: imul r11, rcx
    r11 = t93;

    // 0x18152320a: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4413;

    // 0x181523211: add rsi, rbx
    rsi = t94;

    // 0x181523214: imul rsi, r15
    rsi = v6869;

    // 0x181523235: lea rax, [r15 + rbx]
    rax = t95;

    // 0x181523239: sub rax, rsi
    rax = t96;

    // 0x18152323c: imul rax, qword ptr [rbp - 8]
    rax = v6910;

    // 0x181523241: lea rdx, [rsi + rax]
    rdx = t97;

    // 0x181523245: add r10, rdx
    r10 = t98;

    // 0x181523248: sub r11, rdx
    r11 = t99;

    // 0x18152324b: sub rbx, rsi
    rbx = t100;

    // 0x18152324e: add rbx, qword ptr [rbp - 0x38]
    rbx = v6940;

    // 0x181523252: sub rbx, rax
    rbx = t101;

    // 0x181523259: add r10, r11
    r10 = v6924;

    // 0x18152325c: sub rbx, r11
    rbx = v6956;

    // 0x18152325f: imul rbx, r8
    rbx = t102;

    // 0x181523263: add rbx, r10
    rbx = t103;

    // 0x18152326e: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3345;

    // 0x181523272: sub rdx, rcx
    rdx = t104;

    // 0x18152327f: add rax, rdx
    rax = t105;

    // 0x18152328c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2805;

    // 0x1815232a8: or rcx, qword ptr [rbp - 0xf8]
    rcx = v3983;

    // 0x1815232af: or rcx, r14
    rcx = v6642;

    // 0x1815232b2: mov rdx, r14
    rdx = v6642;

    // 0x1815232b5: or rcx, r8
    rcx = v6428;

    // 0x1815232b8: imul rcx, rax
    rcx = t106;

    // 0x1815232bc: add rcx, r15
    rcx = t107;

    // 0x1815232c7: mov rax, qword ptr [rbp - 0x50]
    rax = v3358;

    // 0x1815232cb: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4778;

    // 0x1815232d2: sub rax, rsi
    rax = t108;

    // 0x1815232d5: imul rax, rdi
    rax = t109;

    // 0x1815232d9: add rax, rsi
    rax = t110;

    // 0x1815232f6: imul rax, rdi
    rax = t111;

    // 0x1815232fa: add rax, qword ptr [rbp - 0x70]
    rax = t112;

    // 0x181523306: mov rax, qword ptr [rbp - 0x140]
    rax = v3371;

    // 0x18152330d: sub rsi, rax
    rsi = t113;

    // 0x181523310: mov r14, qword ptr [rbp - 0x28]
    r14 = v6570;

    // 0x181523314: imul rsi, r14
    rsi = v7170;

    // 0x181523318: add rax, rsi
    rax = t114;

    // 0x18152331b: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3280;

    // 0x181523322: sub rcx, rax
    rcx = t115;

    // 0x181523325: mov r11, qword ptr [rbp - 8]
    r11 = v5625;

    // 0x181523329: imul rcx, r11
    rcx = v7194;

    // 0x18152332d: add rsi, rcx
    rsi = t116;

    // 0x181523330: neg rsi
    rsi = t117;

    // 0x181523333: mov r15, rdx
    r15 = v7072;

    // 0x18152333a: sub rbx, rax
    rbx = t118;

    // 0x18152333d: mov rdx, rax
    rdx = v7184;

    // 0x181523340: sub rbx, rcx
    rbx = t119;

    // 0x181523343: sub rbx, rsi
    rbx = v7240;

    // 0x181523350: add rax, rbx
    rax = t120;

    // 0x181523353: add rcx, rdx
    rcx = t121;

    // 0x181523356: add rcx, rsi
    rcx = v7266;

    // 0x181523359: imul rax, r8
    rax = t122;

    // 0x18152335d: add rcx, rax
    rcx = t123;

    // 0x181523368: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3384;

    // 0x18152336f: mov rax, qword ptr [rbp - 0x130]
    rax = v3622;

    // 0x181523376: sub rcx, rax
    rcx = t124;

    // 0x181523379: imul r14, rcx
    r14 = v7309;

    // 0x181523380: add rax, r14
    rax = t125;

    // 0x181523383: sub r9, r14
    r9 = t126;

    // 0x181523386: sub rcx, r14
    rcx = t127;

    // 0x181523389: imul r9, r11
    r9 = v7337;

    // 0x18152338d: add rax, r9
    rax = t128;

    // 0x181523390: sub rcx, r9
    rcx = t129;

    // 0x181523393: or r8, r15
    r8 = v6428;

    // 0x181523396: imul rcx, r8
    rcx = t130;

    // 0x18152339a: add rcx, rax
    rcx = t131;

    // 0x1815233a5: mov rax, qword ptr [rbp - 0x148]
    rax = v3397;

    // 0x1815233ac: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3898;

    // 0x1815233b6: imul rax, rdi
    rax = t132;

    // 0x1815233ba: add rax, rcx
    rax = t133;

    // 0x1815233c5: mov rax, qword ptr [rbp - 0xa0]
    rax = v3410;

    // 0x1815233cc: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3830;

    // 0x1815233d3: sub rax, rcx
    rax = t134;

    // 0x1815233d6: imul rax, rdi
    rax = t135;

    // 0x1815233da: add rax, rcx
    rax = t136;

    // 0x1815233e5: mov rax, qword ptr [rbp - 0xa8]
    rax = v3423;

    // 0x1815233ec: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4058;

    // 0x1815233f3: sub rax, rcx
    rax = t137;

    // 0x1815233f6: imul rax, rdi
    rax = t138;

    // 0x1815233fa: add rax, rcx
    rax = t139;

    // 0x181523414: add rax, qword ptr [rbp - 0x40]
    rax = v6468;

    // 0x181523418: add r13, rax
    r13 = t140;

    // 0x181523423: mov rax, qword ptr [rbp - 0x78]
    rax = v3449;

    // 0x181523427: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3692;

    // 0x18152342e: sub rax, rcx
    rax = t141;

    // 0x181523431: imul rax, rdi
    rax = t142;

    // 0x181523435: add rax, rcx
    rax = t143;

    // 0x181523440: mov rax, qword ptr [rbp - 0x18]
    rax = v5043;

    // 0x18152346b: mov r9, qword ptr [rbp - 0x88]
    r9 = v3306;

    // 0x18152348e: mov r8, qword ptr [rbp - 0x68]
    r8 = v5134;

    // 0x181523492: imul rax, r8
    rax = v7641;

    // 0x1815234a0: imul r8, rcx
    r8 = v7649;

    // 0x1815234b6: sub r8, rdx
    r8 = v7651;

    // 0x1815234c6: imul rsi, r11
    rsi = v7679;

    // 0x1815234de: sub r8, rcx
    r8 = v7691;

    // 0x1815234ee: imul rdi, qword ptr [rbp - 0x58]
    rdi = v7723;

    // 0x1815234f6: mov r10, r8
    r10 = v7735;

    // 0x181523506: imul r8, qword ptr [rbp - 0x30]
    r8 = t144;

    // 0x18152350e: add rax, rdx
    rax = v7759;

    // 0x181523514: add rax, rcx
    rax = v7775;

    // 0x18152351a: add rax, r8
    rax = t145;

    // 0x181523527: add rcx, rax
    rcx = t146;

    // 0x18152352a: add rcx, qword ptr [rbp - 0x10]
    rcx = t147;

    // 0x181523535: pop rbp
    rbp = v2057;

    // 0x1803cf48b: mov rsp, r12
    rsp = v6398;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6524;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6664;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6821;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6988;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7085;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7120;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7286;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7384;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7419;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7454;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7489;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7522;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7557;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7867;

    // 0x18014a178: mov rax, rcx
    rax = v7865;

    // 0x18014a185: mov rsi, rcx
    rsi = v7865;

    // 0x18014a188: imul rsi, r11
    rsi = t148;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7973;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t149;

    // 0x18014a193: mov rcx, rsi
    rcx = v7973;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t150;

    // 0x18014a19a: shr rdx, cl
    rdx = t151;

    // 0x18014a19d: xor rdx, rsi
    rdx = t152;

    // 0x18014a1a0: imul rdx, r11
    rdx = t153;

    // 0x18014a1a4: xor rdx, rax
    rdx = t154;

    // 0x18014a1b1: imul rax, rdx
    rax = t155;

    // 0x18014a1bf: xor rcx, rax
    rcx = t156;

    // 0x18014a1d1: imul rdx, rax
    rdx = t157;

    // 0x18014a1df: xor rsi, rdx
    rsi = t158;

    // 0x18014a1e2: mov r11, rcx
    r11 = v8028;

    // 0x18014a1ea: mov rax, r11
    rax = v8058;

    // 0x18014a1ed: mul r10
    rax = t159;
    rdx = t160;

    // 0x18014a1f0: div r8
    rax = t161;
    rdx = t162;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t163;
    *(uint8_t*)0x7fff001fee4e = t164;
    *(uint8_t*)0x7fff001fee4d = t165;
    *(uint8_t*)0x7fff001fee4c = t166;
    *(uint8_t*)0x7fff001fee4b = t167;
    *(uint8_t*)0x7fff001fee4a = t168;
    *(uint8_t*)0x7fff001fee49 = t169;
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
    *(uint8_t*)0x7fff001fee7f = t170;
    *(uint8_t*)0x7fff001fee7e = t171;
    *(uint8_t*)0x7fff001fee7d = t172;
    *(uint8_t*)0x7fff001fee7c = t173;
    *(uint8_t*)0x7fff001fee7b = t174;
    *(uint8_t*)0x7fff001fee7a = t175;
    *(uint8_t*)0x7fff001fee79 = t176;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t177;
    *(uint8_t*)0x7fff001fee26 = t178;
    *(uint8_t*)0x7fff001fee25 = t179;
    *(uint8_t*)0x7fff001fee24 = t180;
    *(uint8_t*)0x7fff001fee23 = t181;
    *(uint8_t*)0x7fff001fee22 = t182;
    *(uint8_t*)0x7fff001fee21 = t183;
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
    *(uint8_t*)0x7fff001feebf = t184;
    *(uint8_t*)0x7fff001feebe = t185;
    *(uint8_t*)0x7fff001feebd = t186;
    *(uint8_t*)0x7fff001feebc = t187;
    *(uint8_t*)0x7fff001feebb = t188;
    *(uint8_t*)0x7fff001feeba = t189;
    *(uint8_t*)0x7fff001feeb9 = t190;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t191;
    *(uint8_t*)0x7fff001feec6 = t192;
    *(uint8_t*)0x7fff001feec5 = t193;
    *(uint8_t*)0x7fff001feec4 = t194;
    *(uint8_t*)0x7fff001feec3 = t195;
    *(uint8_t*)0x7fff001feec2 = t196;
    *(uint8_t*)0x7fff001feec1 = t197;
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
    *(uint8_t*)0x7fff001feee7 = t198;
    *(uint8_t*)0x7fff001feee6 = t199;
    *(uint8_t*)0x7fff001feee5 = t200;
    *(uint8_t*)0x7fff001feee4 = t201;
    *(uint8_t*)0x7fff001feee3 = t202;
    *(uint8_t*)0x7fff001feee2 = t203;
    *(uint8_t*)0x7fff001feee1 = t204;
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
    *(uint8_t*)0x7fff001feeff = t205;
    *(uint8_t*)0x7fff001feefe = t206;
    *(uint8_t*)0x7fff001feefd = t207;
    *(uint8_t*)0x7fff001feefc = t208;
    *(uint8_t*)0x7fff001feefb = t209;
    *(uint8_t*)0x7fff001feefa = t210;
    *(uint8_t*)0x7fff001feef9 = t211;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t212;
    *(uint8_t*)0x7fff001fef0e = t213;
    *(uint8_t*)0x7fff001fef0d = t214;
    *(uint8_t*)0x7fff001fef0c = t215;
    *(uint8_t*)0x7fff001fef0b = t216;
    *(uint8_t*)0x7fff001fef0a = t217;
    *(uint8_t*)0x7fff001fef09 = t218;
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
    *(uint8_t*)0x7fff001fef37 = t219;
    *(uint8_t*)0x7fff001fef36 = t220;
    *(uint8_t*)0x7fff001fef35 = t221;
    *(uint8_t*)0x7fff001fef34 = t222;
    *(uint8_t*)0x7fff001fef33 = t223;
    *(uint8_t*)0x7fff001fef32 = t224;
    *(uint8_t*)0x7fff001fef31 = t225;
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
    *(uint8_t*)0x7fff001fef67 = t226;
    *(uint8_t*)0x7fff001fef66 = t227;
    *(uint8_t*)0x7fff001fef65 = t228;
    *(uint8_t*)0x7fff001fef64 = t229;
    *(uint8_t*)0x7fff001fef63 = t230;
    *(uint8_t*)0x7fff001fef62 = t231;
    *(uint8_t*)0x7fff001fef61 = t232;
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
    *(uint8_t*)0x7fff001fef7f = t233;
    *(uint8_t*)0x7fff001fef7e = t234;
    *(uint8_t*)0x7fff001fef7d = t235;
    *(uint8_t*)0x7fff001fef7c = t236;
    *(uint8_t*)0x7fff001fef7b = t237;
    *(uint8_t*)0x7fff001fef7a = t238;
    *(uint8_t*)0x7fff001fef79 = t239;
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t240;
    *(uint8_t*)0x7fff001fefbe = t241;
    *(uint8_t*)0x7fff001fefbd = t242;
    *(uint8_t*)0x7fff001fefbc = t243;
    *(uint8_t*)0x7fff001fefbb = t244;
    *(uint8_t*)0x7fff001fefba = t245;
    *(uint8_t*)0x7fff001fefb9 = t246;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803e79a2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800f0f9c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800f0fad: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1815224da: push rbp
    *(uint8_t*)0x7fff001fee37 = t240;
    *(uint8_t*)0x7fff001fee36 = t241;
    *(uint8_t*)0x7fff001fee35 = t242;
    *(uint8_t*)0x7fff001fee34 = t243;
    *(uint8_t*)0x7fff001fee33 = t244;
    *(uint8_t*)0x7fff001fee32 = t245;
    *(uint8_t*)0x7fff001fee31 = t246;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1815224ed: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x18152250a: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x8a;
    *(uint8_t*)0x7fff001fedc6 = 0x24;
    *(uint8_t*)0x7fff001fedc5 = 0xc4;
    *(uint8_t*)0x7fff001fedc4 = 0x95;
    *(uint8_t*)0x7fff001fedc3 = 0xf3;
    *(uint8_t*)0x7fff001fedc2 = 0xbd;
    *(uint8_t*)0x7fff001fedc1 = 0x30;
    *(uint64_t*)0x7fff001fedc0 = v2809;

    // 0x18152251e: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2828;

    // 0x181522530: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x578;

    // 0x181522549: cmp r8, rax
    *(bytes<0>*)<sym> = 0xc7965f81ecaec8fd;

    // 0x18152255d: cmp r8, rax
    *(bytes<0>*)<sym> = 0xc7965f81ecaec8fe;

    // 0x181522560: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0xf1;
    *(uint8_t*)0x7fff001fedee = 0x88;
    *(uint8_t*)0x7fff001feded = 0x9c;
    *(uint8_t*)0x7fff001fedec = 0xaa;
    *(uint8_t*)0x7fff001fedeb = 0xc7;
    *(uint8_t*)0x7fff001fedea = 0x5f;
    *(uint8_t*)0x7fff001fede9 = 0xe9;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x1815226a6: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t247;
    *(uint8_t*)0x7fff001feda6 = t248;
    *(uint8_t*)0x7fff001feda5 = t249;
    *(uint8_t*)0x7fff001feda4 = t250;
    *(uint8_t*)0x7fff001feda3 = t251;
    *(uint8_t*)0x7fff001feda2 = t252;
    *(uint8_t*)0x7fff001feda1 = t253;
    *(uint64_t*)0x7fff001feda0 = v3280;

    // 0x1815226b2: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t254;
    *(uint8_t*)0x7fff001fed2e = t255;
    *(uint8_t*)0x7fff001fed2d = t256;
    *(uint8_t*)0x7fff001fed2c = t257;
    *(uint8_t*)0x7fff001fed2b = t258;
    *(uint8_t*)0x7fff001fed2a = t259;
    *(uint8_t*)0x7fff001fed29 = t260;
    *(uint64_t*)0x7fff001fed28 = v3293;

    // 0x1815226be: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x7f;
    *(uint8_t*)0x7fff001fedaa = 0xff;
    *(uint8_t*)0x7fff001feda9 = 0xb6;
    *(uint64_t*)0x7fff001feda8 = v3306;

    // 0x1815226ca: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t261;
    *(uint8_t*)0x7fff001fed1e = t262;
    *(uint8_t*)0x7fff001fed1d = t263;
    *(uint8_t*)0x7fff001fed1c = t264;
    *(uint8_t*)0x7fff001fed1b = t265;
    *(uint8_t*)0x7fff001fed1a = t266;
    *(uint8_t*)0x7fff001fed19 = t267;
    *(uint64_t*)0x7fff001fed18 = v3319;

    // 0x1815226d9: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t268;
    *(uint8_t*)0x7fff001fed0e = t269;
    *(uint8_t*)0x7fff001fed0d = t270;
    *(uint8_t*)0x7fff001fed0c = t271;
    *(uint8_t*)0x7fff001fed0b = t272;
    *(uint8_t*)0x7fff001fed0a = t273;
    *(uint8_t*)0x7fff001fed09 = t274;
    *(uint64_t*)0x7fff001fed08 = v3332;

    // 0x1815226e8: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t275;
    *(uint8_t*)0x7fff001fedb6 = t276;
    *(uint8_t*)0x7fff001fedb5 = t277;
    *(uint8_t*)0x7fff001fedb4 = t278;
    *(uint8_t*)0x7fff001fedb3 = t279;
    *(uint8_t*)0x7fff001fedb2 = t280;
    *(uint8_t*)0x7fff001fedb1 = t281;
    *(uint64_t*)0x7fff001fedb0 = v3345;

    // 0x1815226f4: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t282;
    *(uint8_t*)0x7fff001fede6 = t283;
    *(uint8_t*)0x7fff001fede5 = t284;
    *(uint8_t*)0x7fff001fede4 = t285;
    *(uint8_t*)0x7fff001fede3 = t286;
    *(uint8_t*)0x7fff001fede2 = t287;
    *(uint8_t*)0x7fff001fede1 = t288;
    *(uint64_t*)0x7fff001fede0 = v3358;

    // 0x181522700: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t289;
    *(uint8_t*)0x7fff001fecf6 = t290;
    *(uint8_t*)0x7fff001fecf5 = t291;
    *(uint8_t*)0x7fff001fecf4 = t292;
    *(uint8_t*)0x7fff001fecf3 = t293;
    *(uint8_t*)0x7fff001fecf2 = t294;
    *(uint8_t*)0x7fff001fecf1 = t295;
    *(uint64_t*)0x7fff001fecf0 = v3371;

    // 0x18152270f: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = t296;
    *(uint8_t*)0x7fff001fed36 = t297;
    *(uint8_t*)0x7fff001fed35 = t298;
    *(uint8_t*)0x7fff001fed34 = t299;
    *(uint8_t*)0x7fff001fed33 = t300;
    *(uint8_t*)0x7fff001fed32 = t301;
    *(uint8_t*)0x7fff001fed31 = t302;
    *(uint64_t*)0x7fff001fed30 = v3384;

    // 0x18152271e: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x60;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x4;
    *(uint64_t*)0x7fff001fece8 = v3397;

    // 0x18152272d: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t303;
    *(uint8_t*)0x7fff001fed96 = t304;
    *(uint8_t*)0x7fff001fed95 = t305;
    *(uint8_t*)0x7fff001fed94 = t306;
    *(uint8_t*)0x7fff001fed93 = t307;
    *(uint8_t*)0x7fff001fed92 = t308;
    *(uint8_t*)0x7fff001fed91 = t309;
    *(uint64_t*)0x7fff001fed90 = v3410;

    // 0x18152273c: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t310;
    *(uint8_t*)0x7fff001fed8e = t311;
    *(uint8_t*)0x7fff001fed8d = t312;
    *(uint8_t*)0x7fff001fed8c = t313;
    *(uint8_t*)0x7fff001fed8b = t314;
    *(uint8_t*)0x7fff001fed8a = t315;
    *(uint8_t*)0x7fff001fed89 = t316;
    *(uint64_t*)0x7fff001fed88 = v3423;

    // 0x18152274b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3436;

    // 0x181522757: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t317;
    *(uint8_t*)0x7fff001fedbe = t318;
    *(uint8_t*)0x7fff001fedbd = t319;
    *(uint8_t*)0x7fff001fedbc = t320;
    *(uint8_t*)0x7fff001fedbb = t321;
    *(uint8_t*)0x7fff001fedba = t322;
    *(uint8_t*)0x7fff001fedb9 = t323;
    *(uint64_t*)0x7fff001fedb8 = v3449;

    // 0x18152275b: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x181522766: mov qword ptr [rax + rdi], r11
    *(uint64_t*)0x7fff001fed78 = v2991;

    // 0x18152277e: cmp r8, rax
    *(bytes<0>*)<sym> = 0xeb4f1cba67c2d9fa;

    // 0x181522790: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3525;

    // 0x181522797: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x8d;
    *(uint8_t*)0x7fff001fed9e = 0xac;
    *(uint8_t*)0x7fff001fed9d = 0x4e;
    *(uint8_t*)0x7fff001fed9c = 0xbd;
    *(uint8_t*)0x7fff001fed9b = 0xf6;
    *(uint8_t*)0x7fff001fed9a = 0x35;
    *(uint8_t*)0x7fff001fed99 = 0xdf;
    *(uint64_t*)0x7fff001fed98 = v3540;

    // 0x1815227b8: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x5f3bd3000;

    // 0x1815227dc: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x5a;
    *(uint8_t*)0x7fff001fed06 = 0x88;
    *(uint8_t*)0x7fff001fed05 = 0x38;
    *(uint8_t*)0x7fff001fed04 = 0x1a;
    *(uint8_t*)0x7fff001fed03 = 0xe;
    *(uint8_t*)0x7fff001fed02 = 0xdc;
    *(uint8_t*)0x7fff001fed01 = 0x75;
    *(uint64_t*)0x7fff001fed00 = v3622;

    // 0x1815227ef: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x5f3bd3000;

    // 0x18152280c: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x5a;
    *(uint8_t*)0x7fff001fecfe = 0x88;
    *(uint8_t*)0x7fff001fecfd = 0x38;
    *(uint8_t*)0x7fff001fecfc = 0x1a;
    *(uint8_t*)0x7fff001fecfb = 0xe;
    *(uint8_t*)0x7fff001fecfa = 0xdc;
    *(uint8_t*)0x7fff001fecf9 = 0x75;
    *(uint64_t*)0x7fff001fecf8 = v3692;

    // 0x181522821: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x5a8;

    // 0x18152283e: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x5a;
    *(uint8_t*)0x7fff001fed56 = 0x88;
    *(uint8_t*)0x7fff001fed55 = 0x38;
    *(uint8_t*)0x7fff001fed54 = 0x1a;
    *(uint8_t*)0x7fff001fed53 = 0xe;
    *(uint8_t*)0x7fff001fed52 = 0xdc;
    *(uint8_t*)0x7fff001fed51 = 0x75;
    *(uint64_t*)0x7fff001fed50 = v3762;

    // 0x18152284f: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x5b0;

    // 0x18152286c: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x5a;
    *(uint8_t*)0x7fff001fed16 = 0x88;
    *(uint8_t*)0x7fff001fed15 = 0x38;
    *(uint8_t*)0x7fff001fed14 = 0x1a;
    *(uint8_t*)0x7fff001fed13 = 0xe;
    *(uint8_t*)0x7fff001fed12 = 0xdc;
    *(uint8_t*)0x7fff001fed11 = 0x75;
    *(uint64_t*)0x7fff001fed10 = v3830;

    // 0x18152287d: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x5b8;

    // 0x18152289a: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x5a;
    *(uint8_t*)0x7fff001fed26 = 0x88;
    *(uint8_t*)0x7fff001fed25 = 0x38;
    *(uint8_t*)0x7fff001fed24 = 0x1a;
    *(uint8_t*)0x7fff001fed23 = 0xe;
    *(uint8_t*)0x7fff001fed22 = 0xdc;
    *(uint8_t*)0x7fff001fed21 = 0x75;
    *(uint64_t*)0x7fff001fed20 = v3898;

    // 0x1815228ab: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x5c0;

    // 0x1815228d1: cmp r12, rax
    *(bytes<0>*)<sym> = 0x8b643369f359c1f7;

    // 0x1815228d8: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3983;

    // 0x1815228eb: cmp r12, rdi
    *(bytes<0>*)<sym> = 0x8b643369f359c1f8;

    // 0x18152291c: cmp r8d, 0x18
    *(bytes<0>*)<sym> = 0x1c750e;

    // 0x181522935: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x5a;
    *(uint8_t*)0x7fff001fed46 = 0x88;
    *(uint8_t*)0x7fff001fed45 = 0x38;
    *(uint8_t*)0x7fff001fed44 = 0x1a;
    *(uint8_t*)0x7fff001fed43 = 0xe;
    *(uint8_t*)0x7fff001fed42 = 0xdc;
    *(uint8_t*)0x7fff001fed41 = 0x75;
    *(uint64_t*)0x7fff001fed40 = v4058;

    // 0x181522943: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0xd076;

    // 0x181522971: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x16f27e;

    // 0x1815229c7: mov qword ptr [rcx + rdx], rdi
    *(uint64_t*)0x7fff001fed78 = v4263;

    // 0x1815229f3: mov qword ptr [rcx + rdi], rdx
    *(uint64_t*)0x7fff001fed78 = v4318;

    // 0x181522a3e: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x8e;
    *(uint8_t*)0x7fff001fed5e = 0x8f;
    *(uint8_t*)0x7fff001fed5d = 0xf2;
    *(uint8_t*)0x7fff001fed5c = 0x2a;
    *(uint8_t*)0x7fff001fed5b = 0x7e;
    *(uint8_t*)0x7fff001fed5a = 0xe3;
    *(uint8_t*)0x7fff001fed59 = 0xd;
    *(uint64_t*)0x7fff001fed58 = v4413;

    // 0x181522aa4: cmp r12, r10
    *(bytes<0>*)<sym> = 0x6232ff847410a5c;

    // 0x181522ab5: mov qword ptr [r10 + rdx], rbx
    *(uint8_t*)0x7fff001fed7f = 0x8e;
    *(uint8_t*)0x7fff001fed7e = 0x8f;
    *(uint8_t*)0x7fff001fed7d = 0xf2;
    *(uint8_t*)0x7fff001fed7c = 0x2a;
    *(uint8_t*)0x7fff001fed7b = 0x7e;
    *(uint8_t*)0x7fff001fed7a = 0xe3;
    *(uint8_t*)0x7fff001fed79 = 0xd;
    *(uint64_t*)0x7fff001fed78 = v4421;

    // 0x181522b0a: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v4630;

    // 0x181522b12: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v4541;

    // 0x181522b1d: mov qword ptr [r8 + rdi], r10
    *(uint8_t*)0x18031fd3f = 0x0;
    *(uint8_t*)0x18031fd3e = 0x0;
    *(uint8_t*)0x18031fd3d = 0x0;
    *(uint8_t*)0x18031fd3c = 0x0;
    *(uint8_t*)0x18031fd3b = 0x0;
    *(uint8_t*)0x18031fd3a = 0x0;
    *(uint8_t*)0x18031fd39 = 0x0;
    *(uint64_t*)0x18031fd38 = v4668;

    // 0x181522b39: cmp rdx, rbx
    *(bytes<0>*)<sym> = 0x5c8;

    // 0x181522b6a: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x8e;
    *(uint8_t*)0x7fff001fed66 = 0x8f;
    *(uint8_t*)0x7fff001fed65 = 0xf2;
    *(uint8_t*)0x7fff001fed64 = 0x2a;
    *(uint8_t*)0x7fff001fed63 = 0x7e;
    *(uint8_t*)0x7fff001fed62 = 0xe3;
    *(uint8_t*)0x7fff001fed61 = 0xd;
    *(uint64_t*)0x7fff001fed60 = v4778;

    // 0x181522b7b: cmp rdx, rbx
    *(bytes<0>*)<sym> = 0x5d0;

    // 0x181522c8b: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v5117;

    // 0x181522c95: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5134;

    // 0x181522cc8: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x8e;
    *(uint8_t*)0x7fff001fee1e = 0x8f;
    *(uint8_t*)0x7fff001fee1d = 0xf2;
    *(uint8_t*)0x7fff001fee1c = 0x2a;
    *(uint8_t*)0x7fff001fee1b = 0x7e;
    *(uint8_t*)0x7fff001fee1a = 0xe3;
    *(uint8_t*)0x7fff001fee19 = 0xd;
    *(uint64_t*)0x7fff001fee18 = v5043;

    // 0x181522d00: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa85fd13bf69d9f8e;

    // 0x181522d38: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5326;

    // 0x181522e0b: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v5581;

    // 0x181522e2c: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5625;

    // 0x181522e7d: cmp r15, rax
    *(bytes<0>*)<sym> = 0x61bb128861831c85;

    // 0x181522eb0: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5783;

    // 0x181522ec4: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v5607;

    // 0x181522ecb: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x5d;
    *(uint8_t*)0x7fff001fed76 = 0x54;
    *(uint8_t*)0x7fff001fed75 = 0xc9;
    *(uint8_t*)0x7fff001fed74 = 0x71;
    *(uint8_t*)0x7fff001fed73 = 0x4d;
    *(uint8_t*)0x7fff001fed72 = 0x45;
    *(uint8_t*)0x7fff001fed71 = 0x42;
    *(uint64_t*)0x7fff001fed70 = v5642;

    // 0x181522fee: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6165;

    // 0x181523007: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6193;

    // 0x181523013: and eax, edi
    *(bytes<0>*)<sym> = t324;

    // 0x181523087: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = t325;
    *(uint8_t*)0x7fff001fee06 = t326;
    *(uint8_t*)0x7fff001fee05 = t327;
    *(uint8_t*)0x7fff001fee04 = t328;
    *(uint8_t*)0x7fff001fee03 = t329;
    *(uint8_t*)0x7fff001fee02 = t330;
    *(uint8_t*)0x7fff001fee01 = t331;
    *(uint64_t*)0x7fff001fee00 = v6218;

    // 0x18152308e: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t332;
    *(uint8_t*)0x7fff001fee26 = t333;
    *(uint8_t*)0x7fff001fee25 = t334;
    *(uint8_t*)0x7fff001fee24 = t335;
    *(uint8_t*)0x7fff001fee23 = t336;
    *(uint8_t*)0x7fff001fee22 = t337;
    *(uint8_t*)0x7fff001fee21 = t338;
    *(uint64_t*)0x7fff001fee20 = v6377;

    // 0x1815230ed: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x4d;
    *(uint8_t*)0x7fff001fedf6 = 0x70;
    *(uint8_t*)0x7fff001fedf5 = 0x11;
    *(uint8_t*)0x7fff001fedf4 = 0xda;
    *(uint8_t*)0x7fff001fedf3 = 0xc3;
    *(uint8_t*)0x7fff001fedf2 = 0xb4;
    *(uint8_t*)0x7fff001fedf1 = 0x52;
    *(uint64_t*)0x7fff001fedf0 = v6468;

    // 0x18152310c: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t332;
    *(uint8_t*)0x7fff001fee46 = t333;
    *(uint8_t*)0x7fff001fee45 = t334;
    *(uint8_t*)0x7fff001fee44 = t335;
    *(uint8_t*)0x7fff001fee43 = t336;
    *(uint8_t*)0x7fff001fee42 = t337;
    *(uint8_t*)0x7fff001fee41 = t338;
    *(uint64_t*)0x7fff001fee40 = v6377;

    // 0x181523110: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t339;
    *(uint8_t*)0x7fff001fee4e = t340;
    *(uint8_t*)0x7fff001fee4d = t341;
    *(uint8_t*)0x7fff001fee4c = t342;
    *(uint8_t*)0x7fff001fee4b = t343;
    *(uint8_t*)0x7fff001fee4a = t344;
    *(uint8_t*)0x7fff001fee49 = t345;
    *(uint64_t*)0x7fff001fee48 = v6524;

    // 0x181523165: mov qword ptr [r12 + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t346;
    *(uint8_t*)0x7fff001fee7e = t347;
    *(uint8_t*)0x7fff001fee7d = t348;
    *(uint8_t*)0x7fff001fee7c = t349;
    *(uint8_t*)0x7fff001fee7b = t350;
    *(uint8_t*)0x7fff001fee7a = t351;
    *(uint8_t*)0x7fff001fee79 = t352;
    *(uint64_t*)0x7fff001fee78 = v6664;

    // 0x1815231a6: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6570;

    // 0x1815231d8: mov qword ptr [r12 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t353;
    *(uint8_t*)0x7fff001feebe = t354;
    *(uint8_t*)0x7fff001feebd = t355;
    *(uint8_t*)0x7fff001feebc = t356;
    *(uint8_t*)0x7fff001feebb = t357;
    *(uint8_t*)0x7fff001feeba = t358;
    *(uint8_t*)0x7fff001feeb9 = t359;
    *(uint64_t*)0x7fff001feeb8 = v6821;

    // 0x181523266: mov qword ptr [r12 + 0x80], rbx
    *(uint8_t*)0x7fff001feec7 = t360;
    *(uint8_t*)0x7fff001feec6 = t361;
    *(uint8_t*)0x7fff001feec5 = t362;
    *(uint8_t*)0x7fff001feec4 = t363;
    *(uint8_t*)0x7fff001feec3 = t364;
    *(uint8_t*)0x7fff001feec2 = t365;
    *(uint8_t*)0x7fff001feec1 = t366;
    *(uint64_t*)0x7fff001feec0 = v6988;

    // 0x1815232bf: mov qword ptr [r12 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t367;
    *(uint8_t*)0x7fff001feee6 = t368;
    *(uint8_t*)0x7fff001feee5 = t369;
    *(uint8_t*)0x7fff001feee4 = t370;
    *(uint8_t*)0x7fff001feee3 = t371;
    *(uint8_t*)0x7fff001feee2 = t372;
    *(uint8_t*)0x7fff001feee1 = t373;
    *(uint64_t*)0x7fff001feee0 = v7085;

    // 0x1815232dc: mov qword ptr [r12 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t374;
    *(uint8_t*)0x7fff001feefe = t375;
    *(uint8_t*)0x7fff001feefd = t376;
    *(uint8_t*)0x7fff001feefc = t377;
    *(uint8_t*)0x7fff001feefb = t378;
    *(uint8_t*)0x7fff001feefa = t379;
    *(uint8_t*)0x7fff001feef9 = t380;
    *(uint64_t*)0x7fff001feef8 = v7120;

    // 0x1815232fe: mov qword ptr [r12 + 0xc0], rax
    *(uint8_t*)0x7fff001fef07 = t381;
    *(uint8_t*)0x7fff001fef06 = t382;
    *(uint8_t*)0x7fff001fef05 = t383;
    *(uint8_t*)0x7fff001fef04 = t384;
    *(uint8_t*)0x7fff001fef03 = t385;
    *(uint8_t*)0x7fff001fef02 = t386;
    *(uint8_t*)0x7fff001fef01 = t387;
    *(uint64_t*)0x7fff001fef00 = v7149;

    // 0x181523360: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t388;
    *(uint8_t*)0x7fff001fef0e = t389;
    *(uint8_t*)0x7fff001fef0d = t390;
    *(uint8_t*)0x7fff001fef0c = t391;
    *(uint8_t*)0x7fff001fef0b = t392;
    *(uint8_t*)0x7fff001fef0a = t393;
    *(uint8_t*)0x7fff001fef09 = t394;
    *(uint64_t*)0x7fff001fef08 = v7286;

    // 0x18152339d: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t395;
    *(uint8_t*)0x7fff001fef36 = t396;
    *(uint8_t*)0x7fff001fef35 = t397;
    *(uint8_t*)0x7fff001fef34 = t398;
    *(uint8_t*)0x7fff001fef33 = t399;
    *(uint8_t*)0x7fff001fef32 = t400;
    *(uint8_t*)0x7fff001fef31 = t401;
    *(uint64_t*)0x7fff001fef30 = v7384;

    // 0x1815233bd: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t402;
    *(uint8_t*)0x7fff001fef3e = t403;
    *(uint8_t*)0x7fff001fef3d = t404;
    *(uint8_t*)0x7fff001fef3c = t405;
    *(uint8_t*)0x7fff001fef3b = t406;
    *(uint8_t*)0x7fff001fef3a = t407;
    *(uint8_t*)0x7fff001fef39 = t408;
    *(uint64_t*)0x7fff001fef38 = v7419;

    // 0x1815233dd: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t409;
    *(uint8_t*)0x7fff001fef66 = t410;
    *(uint8_t*)0x7fff001fef65 = t411;
    *(uint8_t*)0x7fff001fef64 = t412;
    *(uint8_t*)0x7fff001fef63 = t413;
    *(uint8_t*)0x7fff001fef62 = t414;
    *(uint8_t*)0x7fff001fef61 = t415;
    *(uint64_t*)0x7fff001fef60 = v7454;

    // 0x1815233fd: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t416;
    *(uint8_t*)0x7fff001fef7e = t417;
    *(uint8_t*)0x7fff001fef7d = t418;
    *(uint8_t*)0x7fff001fef7c = t419;
    *(uint8_t*)0x7fff001fef7b = t420;
    *(uint8_t*)0x7fff001fef7a = t421;
    *(uint8_t*)0x7fff001fef79 = t422;
    *(uint64_t*)0x7fff001fef78 = v7489;

    // 0x18152341b: mov qword ptr [r12 + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = t423;
    *(uint8_t*)0x7fff001fefb6 = t424;
    *(uint8_t*)0x7fff001fefb5 = t425;
    *(uint8_t*)0x7fff001fefb4 = t426;
    *(uint8_t*)0x7fff001fefb3 = t427;
    *(uint8_t*)0x7fff001fefb2 = t428;
    *(uint8_t*)0x7fff001fefb1 = t429;
    *(uint64_t*)0x7fff001fefb0 = v7522;

    // 0x181523438: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t430;
    *(uint8_t*)0x7fff001fefbe = t431;
    *(uint8_t*)0x7fff001fefbd = t432;
    *(uint8_t*)0x7fff001fefbc = t433;
    *(uint8_t*)0x7fff001fefbb = t434;
    *(uint8_t*)0x7fff001fefba = t435;
    *(uint8_t*)0x7fff001fefb9 = t436;
    *(uint64_t*)0x7fff001fefb8 = v7557;

    // 0x181523444: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x8e;
    *(uint8_t*)0x7fff001fefde = 0x8f;
    *(uint8_t*)0x7fff001fefdd = 0xf2;
    *(uint8_t*)0x7fff001fefdc = 0x2a;
    *(uint8_t*)0x7fff001fefdb = 0x7e;
    *(uint8_t*)0x7fff001fefda = 0xe3;
    *(uint8_t*)0x7fff001fefd9 = 0xd;
    *(uint64_t*)0x7fff001fefd8 = v7576;

    // 0x181523459: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7591;

    // 0x18152347c: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7622;

    // 0x1803cf48e: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xf4;
    *(uint64_t*)0x7fff001fee38 = 0x1803cf493;

    // 0x1803cf49b: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xf4;
    *(uint64_t*)0x7fff001feff8 = 0x1803cf4a0;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t437;
    *(uint8_t*)0x7fff001feff6 = t438;
    *(uint8_t*)0x7fff001feff5 = t439;
    *(uint8_t*)0x7fff001feff4 = t440;
    *(uint8_t*)0x7fff001feff3 = t441;
    *(uint8_t*)0x7fff001feff2 = t442;
    *(uint8_t*)0x7fff001feff1 = t443;
    *(uint64_t*)0x7fff001feff0 = v7893;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t444;
    *(uint8_t*)0x7fff001fefee = t445;
    *(uint8_t*)0x7fff001fefed = t446;
    *(uint8_t*)0x7fff001fefec = t447;
    *(uint8_t*)0x7fff001fefeb = t448;
    *(uint8_t*)0x7fff001fefea = t449;
    *(uint8_t*)0x7fff001fefe9 = t450;
    *(uint64_t*)0x7fff001fefe8 = v7851;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t451;
    *(uint8_t*)0x7fff001fefe6 = t452;
    *(uint8_t*)0x7fff001fefe5 = t453;
    *(uint8_t*)0x7fff001fefe4 = t454;
    *(uint8_t*)0x7fff001fefe3 = t455;
    *(uint8_t*)0x7fff001fefe2 = t456;
    *(uint8_t*)0x7fff001fefe1 = t457;
    *(uint64_t*)0x7fff001fefe0 = v7885;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7879;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t458;
```
