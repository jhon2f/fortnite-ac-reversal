# Devirtualized pseudocode — chain bdll_180407a7c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180407a7c` |
| seed | `0x46ab17defb12a153` |
| insns_emulated | `4000` |
| expected_insns | `1491` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x131e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1392 |
| raw mem_writes | 6399 |
| stmts after lifting | 7791 |
| constant-only writes before fold | 6491 |
| constant-only writes after fold  | 6491 |
| byte-stores coalesced | 145 |
| stmts killed by DCE | 5886 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1320
```

## CSE common sub-expressions

```
    t1 = (v2908 - v2792)
    t2 = (v2910 - v2798)
    t3 = (v2926 + v2918)
    t4 = (v2798 + v2792)
    t5 = (v2940 + v2936)
    t6 = (v2948 - v2906)
    t7 = (v3458 + v3451)
    t8 = (v3474 + v3466)
    t9 = (v5254 - v3156)
   t10 = (v5264 + v5256)
   t11 = (v5334 + v3176)
   t12 = concat(extract<63:8>(v5338), 0x1)
   t13 = concat(extract<63:8>(v5266), 0x1)
   t14 = zext<?>(v5384)
   t15 = (v5389 - v5387)
   t16 = (v5425 - v5387)
   t17 = (v5432 - v5419)
   t18 = (v5448 + v5440)
   t19 = (v5419 + v5387)
   t20 = (v5669 - v5676)
   t21 = (v5686 + v5678)
   t22 = (v5700 - v5676)
   t23 = zext<?>(v5886)
   t24 = zext<?>(v5894)
   t25 = zext<?>(v5903)
   t26 = zext<?>(v5910)
   t27 = (v5919 >> 0x14)
   t28 = zext<?>(v5937)
   t29 = zext<?>(v5949)
   t30 = zext<?>(v5952)
   t31 = zext<?>(v5960)
   t32 = zext<?>(v5968)
   t33 = (v5906 >> 0x15)
   t34 = zext<?>(v5994)
   t35 = zext<?>(v5997)
   t36 = concat(0x0, (((~(v6007) & ~(v6011)) == 1) ? 0x1 : 0x0))
   t37 = concat(0x0, (((~(v6026) & ~(v6030)) == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v6034)
   t39 = zext<?>(v6043)
   t40 = zext<?>(v6048)
   t41 = zext<?>(v6057)
   t42 = (v6058 << 0x15)
   t43 = (v5969 | v6068)
   t44 = (v6084 >> 0x29)
   t45 = zext<?>(v6102)
   t46 = zext<?>(v6121)
   t47 = zext<?>(v6129)
   t48 = (v6082 >> 0x2a)
   t49 = zext<?>(v6164)
   t50 = zext<?>(v6173)
   t51 = concat(0x0, (((~(v6190) & ~(v6194)) == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v6205)
   t53 = concat(0x0, ((v6226 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v6230)
   t55 = zext<?>(v6233)
   t56 = zext<?>(v6241)
   t57 = concat(0x0, (((~(v6258) & ~(v6262)) == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v6273)
   t59 = zext<?>(v6282)
   t60 = concat(0x0, ((v6303 == 1) ? 0x1 : 0x0))
   t61 = (v6307 & v6075)
   t62 = zext<?>(v6316)
   t63 = zext<?>(v6319)
   t64 = zext<?>(v6327)
   t65 = zext<?>(v6335)
   t66 = zext<?>(v6346)
   t67 = zext<?>(v6354)
   t68 = zext<?>(v6363)
   t69 = zext<?>(v6372)
   t70 = (v6364 << 0x2a)
   t71 = (v6309 | v6380)
   t72 = (v6396 >> 0x3f)
   t73 = zext<?>(v6414)
   t74 = (v6394 >> 0x3e)
   t75 = zext<?>(v6436)
   t76 = zext<?>(v6444)
   t77 = concat(extract<63:8>(v6415), (((~(v6456) & ~(v6460)) == 1) ? 0x1 : 0x0))
   t78 = concat(0x0, (((v6226 == 1) ? 0x1 : 0x0) & v6202))
   t79 = concat(0x0, ((((~(v6190) & ~(v6194)) == 1) ? 0x1 : 0x0) | (((v6226 == 1) ? 0x1 : 0x0) & v6202)))
   t80 = zext<?>(v6478)
   t81 = concat(extract<63:8>(v6445), ((v6492 == 1) ? 0x1 : 0x0))
   t82 = concat(extract<63:8>(v6445), (((v6492 == 1) ? 0x1 : 0x0) & ((((~(v6190) & ~(v6194)) == 1) ? 0x1 : 0x0) | (((v6226 == 1) ? 0x1 : 0x0) & v6202))))
   t83 = concat(extract<63:8>(v6445), ((((v6492 == 1) ? 0x1 : 0x0) & ((((~(v6190) & ~(v6194)) == 1) ? 0x1 : 0x0) | (((v6226 == 1) ? 0x1 : 0x0) & v6202))) | (((~(v6456) & ~(v6460)) == 1) ? 0x1 : 0x0)))
   t84 = concat(extract<63:8>(v6445), (((((v6492 == 1) ? 0x1 : 0x0) & ((((~(v6190) & ~(v6194)) == 1) ? 0x1 : 0x0) | (((v6226 == 1) ? 0x1 : 0x0) & v6202))) | (((~(v6456) & ~(v6460)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v6444)))
   t85 = concat(0x0, (((~(v6519) & ~(v6523)) == 1) ? 0x1 : 0x0))
   t86 = concat(0x0, (((v6303 == 1) ? 0x1 : 0x0) & v6270))
   t87 = concat(0x0, ((((~(v6258) & ~(v6262)) == 1) ? 0x1 : 0x0) | (((v6303 == 1) ? 0x1 : 0x0) & v6270)))
   t88 = zext<?>(v6547)
   t89 = zext<?>(v6556)
   t90 = concat(0x0, ((v6570 == 1) ? 0x1 : 0x0))
   t91 = concat(0x0, (((v6570 == 1) ? 0x1 : 0x0) & ((((~(v6258) & ~(v6262)) == 1) ? 0x1 : 0x0) | (((v6303 == 1) ? 0x1 : 0x0) & v6270))))
   t92 = concat(0x0, ((((v6570 == 1) ? 0x1 : 0x0) & ((((~(v6258) & ~(v6262)) == 1) ? 0x1 : 0x0) | (((v6303 == 1) ? 0x1 : 0x0) & v6270))) | (((~(v6519) & ~(v6523)) == 1) ? 0x1 : 0x0)))
   t93 = concat(0x0, (((((v6570 == 1) ? 0x1 : 0x0) & ((((~(v6258) & ~(v6262)) == 1) ? 0x1 : 0x0) | (((v6303 == 1) ? 0x1 : 0x0) & v6270))) | (((~(v6519) & ~(v6523)) == 1) ? 0x1 : 0x0)) ^ (((((v6492 == 1) ? 0x1 : 0x0) & ((((~(v6190) & ~(v6194)) == 1) ? 0x1 : 0x0) | (((v6226 == 1) ? 0x1 : 0x0) & v6202))) | (((~(v6456) & ~(v6460)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v6444))))
   t94 = zext<?>(v6596)
   t95 = (v6597 << 0x3f)
   t96 = ((extract<0:0>((v6387 >> 0x3f)) == 0) ? v6387 : (v6387 & (v6387 - 0x8000000000000000)))
   t97 = (v6607 | v6599)
   t98 = (v6635 - v6609)
   t99 = (v6627 - v6609)
  t100 = (v6651 - v6647)
  t101 = (v6667 + v6659)
  t102 = (v6609 + v6647)
  t103 = (v6637 - v6647)
  t104 = concat(extract<63:8>(v6753), 0x1)
  t105 = concat(extract<63:8>(v6753), 0x0)
  t106 = (v6948 & 0xffffffffffffff00)
  t107 = (v6957 | v6950)
  t108 = (v6966 * v6959)
  t109 = (v6972 * v6959)
  t110 = (v6974 + v6946)
  t111 = (v6993 + v6968)
  t112 = (v7414 - v7377)
  t113 = (v7485 - v7377)
  t114 = (v7530 ^ v7528)
  t115 = (v7534 * v7528)
  t116 = (v7545 >> 0x3c)
  t117 = (v7554 >> 0x20)
  t118 = (v7556 >> (zext<64>(extract<7:0>(v7547)) & 0x3f))
  t119 = (v7563 ^ v7541)
  t120 = (v7581 ^ v7579)
  t121 = (v7583 * v7579)
  t122 = (v7594 >> 0x3c)
  t123 = (v7603 >> 0x20)
  t124 = (v7605 >> (zext<64>(extract<7:0>(v7596)) & 0x3f))
  t125 = (v7577 * v7528)
  t126 = (v7612 ^ v7590)
  t127 = (v7623 * v7579)
  t128 = (v7630 ^ v7619)
  t129 = (v7656 ^ v7643)
  t130 = (v7658 * v7643)
  t131 = (v7669 >> 0x3c)
  t132 = (v7678 >> 0x20)
  t133 = (v7680 >> (zext<64>(extract<7:0>(v7671)) & 0x3f))
  t134 = (v7694 ^ v7634)
  t135 = (v7687 ^ v7665)
  t136 = (v7714 * v7643)
  t137 = (v7721 ^ v7619)
  t138 = (v7743 ^ v7725)
  t139 = (v7696 | v7745)
  t140 = concat(extract<63:8>(v7745), ((v7788 == 1) ? 0x1 : 0x0))
  t141 = (v7794 ^ v7792)
  t142 = (v7796 * v7792)
  t143 = (v7807 >> 0x3c)
  t144 = (v7816 >> 0x20)
  t145 = (v7818 >> (zext<64>(extract<7:0>(v7809)) & 0x3f))
  t146 = (v7825 ^ v7803)
  t147 = (v7832 * v7792)
  t148 = concat(extract<63:8>(v7745), 0x0)
  t149 = (v7839 ^ v7641)
  t150 = (v7857 ^ v7850)
  t151 = concat(0x0, ((v7871 == 1) ? 0x1 : 0x0))
  t152 = (v7892 ^ v7890)
  t153 = (v7894 * v7890)
  t154 = (v7905 >> 0x3c)
  t155 = (v7914 >> 0x20)
  t156 = (v7916 >> (zext<64>(extract<7:0>(v7907)) & 0x3f))
  t157 = (v7923 ^ v7901)
  t158 = (v7952 * v7890)
  t159 = (v7965 ^ v7963)
  t160 = (v7967 * v7963)
  t161 = (v7978 >> 0x3c)
  t162 = (v7987 >> 0x20)
  t163 = (v7989 >> (zext<64>(extract<7:0>(v7980)) & 0x3f))
  t164 = (v7996 ^ v7974)
  t165 = (v8003 * v7963)
  t166 = (v7959 ^ v8010)
  t167 = (v8023 ^ v8014)
  t168 = (v8034 ^ v8032)
  t169 = (v8047 * v8032)
  t170 = (v8058 >> 0x3c)
  t171 = (v8067 >> 0x20)
  t172 = (v8069 >> (zext<64>(extract<7:0>(v8060)) & 0x3f))
  t173 = (v8076 ^ v8054)
  t174 = (v8083 * v8032)
  t175 = (v8090 ^ v8021)
  t176 = (v7888 ^ v8114)
  t177 = (v8116 * v8114)
  t178 = (v8127 >> 0x3c)
  t179 = (v8136 >> 0x20)
  t180 = (v8138 >> (zext<64>(extract<7:0>(v8129)) & 0x3f))
  t181 = (v8152 ^ v8107)
  t182 = (v8154 | v8025)
  t183 = (v8145 ^ v8123)
  t184 = (v8168 * v8114)
  t185 = (v8175 ^ v8094)
  t186 = (v8186 ^ v8179)
  t187 = (v8188 | v8161)
  t188 = concat(0x0, ((v8231 == 1) ? 0x1 : 0x0))
  t189 = (v8637 - v8484)
  t190 = (v8639 + v8658)
  t191 = (v8660 - v8630)
  t192 = (v8639 + v8863)
  t193 = (v8865 - v8630)
  t194 = (v8630 + v8484)
  t195 = (v9176 ^ v9174)
  t196 = (v9178 * v9174)
  t197 = (v9189 >> 0x3c)
  t198 = (v9198 >> 0x20)
  t199 = (v9200 >> (zext<64>(extract<7:0>(v9191)) & 0x3f))
  t200 = (v9207 ^ v9185)
  t201 = (v9214 * v9174)
  t202 = (v9221 ^ v7619)
  t203 = (v9225 - v9166)
  t204 = (v9266 ^ v9264)
  t205 = (v9268 * v9264)
  t206 = (v9279 >> 0x3c)
  t207 = (v9288 >> 0x20)
  t208 = (v9290 >> (zext<64>(extract<7:0>(v9281)) & 0x3f))
  t209 = (v9304 + v9256)
  t210 = (v9297 ^ v9275)
  t211 = (v9314 * v9264)
  t212 = (v9321 ^ v8021)
  t213 = (v9349 - v9166)
  t214 = (v9407 + v9399)
  t215 = (v9527 - v9529)
  t216 = (v9531 - v9520)
  t217 = (v9547 + v9539)
  t218 = (v9520 + v9529)
  t219 = (v9631 + v9623)
  t220 = (v9633 + v9619)
  t221 = (v9688 - v9680)
  t222 = (v9690 + v9698)
  t223 = (v9730 - v9724)
  t224 = (v9738 + v9698)
  t225 = (v9700 - v9724)
  t226 = (v9724 + v9680)
  t227 = (v9805 + v9797)
  t228 = (v9823 | v7745)
  t229 = (v9838 - v9840)
  t230 = (v9825 | v7696)
  t231 = concat(extract<63:8>(v9815), ((v9864 == 0) ? 0x1 : 0x0))
  t232 = concat(extract<63:8>(v9815), (((v9864 == 0) ? 0x1 : 0x0) | 0x1))
  t233 = concat(extract<63:8>(v9815), ((((v9864 == 0) ? 0x1 : 0x0) | 0x1) & 0x51))
  t234 = zext<?>(v10005)
  t235 = (v10008 * v9842)
  t236 = (v10015 + v9840)
  t237 = (v10105 & 0xffffffffffffff00)
  t238 = (v10114 | v10107)
  t239 = (v10123 * v10116)
  t240 = (v10129 * v10116)
  t241 = (v10135 + v10131)
  t242 = (v10168 | v10107)
  t243 = (v10177 * v10170)
  t244 = (v10179 + v10131)
  t245 = (v10125 + v10149)
  t246 = (v10183 - v10149)
  t247 = (v10246 + v9325)
  t248 = extract<63:56>(v2059)
  t249 = extract<55:48>(v2059)
  t250 = extract<47:40>(v2059)
  t251 = extract<39:32>(v2059)
  t252 = extract<31:24>(v2059)
  t253 = extract<23:16>(v2059)
  t254 = extract<15:8>(v2059)
  t255 = extract<63:56>(v2050)
  t256 = extract<55:48>(v2050)
  t257 = extract<47:40>(v2050)
  t258 = extract<39:32>(v2050)
  t259 = extract<31:24>(v2050)
  t260 = extract<23:16>(v2050)
  t261 = extract<15:8>(v2050)
  t262 = extract<63:56>(v2056)
  t263 = extract<55:48>(v2056)
  t264 = extract<47:40>(v2056)
  t265 = extract<39:32>(v2056)
  t266 = extract<31:24>(v2056)
  t267 = extract<23:16>(v2056)
  t268 = extract<15:8>(v2056)
  t269 = extract<63:56>(v2048)
  t270 = extract<55:48>(v2048)
  t271 = extract<47:40>(v2048)
  t272 = extract<39:32>(v2048)
  t273 = extract<31:24>(v2048)
  t274 = extract<23:16>(v2048)
  t275 = extract<15:8>(v2048)
  t276 = extract<63:56>(v2049)
  t277 = extract<55:48>(v2049)
  t278 = extract<47:40>(v2049)
  t279 = extract<39:32>(v2049)
  t280 = extract<31:24>(v2049)
  t281 = extract<23:16>(v2049)
  t282 = extract<15:8>(v2049)
  t283 = extract<63:56>(v2055)
  t284 = extract<55:48>(v2055)
  t285 = extract<47:40>(v2055)
  t286 = extract<39:32>(v2055)
  t287 = extract<31:24>(v2055)
  t288 = extract<23:16>(v2055)
  t289 = extract<15:8>(v2055)
  t290 = extract<63:56>(v2054)
  t291 = extract<55:48>(v2054)
  t292 = extract<47:40>(v2054)
  t293 = extract<39:32>(v2054)
  t294 = extract<31:24>(v2054)
  t295 = extract<23:16>(v2054)
  t296 = extract<15:8>(v2054)
  t297 = extract<63:56>(v2051)
  t298 = extract<55:48>(v2051)
  t299 = extract<47:40>(v2051)
  t300 = extract<39:32>(v2051)
  t301 = extract<31:24>(v2051)
  t302 = extract<23:16>(v2051)
  t303 = extract<15:8>(v2051)
  t304 = extract<63:56>(v2247)
  t305 = extract<55:48>(v2247)
  t306 = extract<47:40>(v2247)
  t307 = extract<39:32>(v2247)
  t308 = extract<31:24>(v2247)
  t309 = extract<23:16>(v2247)
  t310 = extract<15:8>(v2247)
  t311 = extract<63:56>(v2058)
  t312 = extract<55:48>(v2058)
  t313 = extract<47:40>(v2058)
  t314 = extract<39:32>(v2058)
  t315 = extract<31:24>(v2058)
  t316 = extract<23:16>(v2058)
  t317 = extract<15:8>(v2058)
  t318 = extract<63:56>(v2053)
  t319 = extract<55:48>(v2053)
  t320 = extract<47:40>(v2053)
  t321 = extract<39:32>(v2053)
  t322 = extract<31:24>(v2053)
  t323 = extract<23:16>(v2053)
  t324 = extract<15:8>(v2053)
  t325 = extract<63:56>(v2057)
  t326 = extract<55:48>(v2057)
  t327 = extract<47:40>(v2057)
  t328 = extract<39:32>(v2057)
  t329 = extract<31:24>(v2057)
  t330 = extract<23:16>(v2057)
  t331 = extract<15:8>(v2057)
  t332 = extract<63:56>(v2792)
  t333 = extract<55:48>(v2792)
  t334 = extract<47:40>(v2792)
  t335 = extract<39:32>(v2792)
  t336 = extract<31:24>(v2792)
  t337 = extract<23:16>(v2792)
  t338 = extract<15:8>(v2792)
  t339 = extract<63:56>(v3345)
  t340 = extract<55:48>(v3345)
  t341 = extract<47:40>(v3345)
  t342 = extract<39:32>(v3345)
  t343 = extract<31:24>(v3345)
  t344 = extract<23:16>(v3345)
  t345 = extract<15:8>(v3345)
  t346 = extract<63:56>(v3358)
  t347 = extract<55:48>(v3358)
  t348 = extract<47:40>(v3358)
  t349 = extract<39:32>(v3358)
  t350 = extract<31:24>(v3358)
  t351 = extract<23:16>(v3358)
  t352 = extract<15:8>(v3358)
  t353 = extract<63:56>(v3371)
  t354 = extract<55:48>(v3371)
  t355 = extract<47:40>(v3371)
  t356 = extract<39:32>(v3371)
  t357 = extract<31:24>(v3371)
  t358 = extract<23:16>(v3371)
  t359 = extract<15:8>(v3371)
  t360 = extract<63:56>(v3384)
  t361 = extract<55:48>(v3384)
  t362 = extract<47:40>(v3384)
  t363 = extract<39:32>(v3384)
  t364 = extract<31:24>(v3384)
  t365 = extract<23:16>(v3384)
  t366 = extract<15:8>(v3384)
  t367 = extract<63:56>(v3399)
  t368 = extract<55:48>(v3399)
  t369 = extract<47:40>(v3399)
  t370 = extract<39:32>(v3399)
  t371 = extract<31:24>(v3399)
  t372 = extract<23:16>(v3399)
  t373 = extract<15:8>(v3399)
  t374 = extract<63:56>(v3412)
  t375 = extract<55:48>(v3412)
  t376 = extract<47:40>(v3412)
  t377 = extract<39:32>(v3412)
  t378 = extract<31:24>(v3412)
  t379 = extract<23:16>(v3412)
  t380 = extract<15:8>(v3412)
  t381 = extract<63:56>(v5338)
  t382 = extract<55:48>(v5338)
  t383 = extract<47:40>(v5338)
  t384 = extract<39:32>(v5338)
  t385 = extract<31:24>(v5338)
  t386 = extract<23:16>(v5338)
  t387 = extract<15:8>(v5338)
  t388 = extract<31:0>(v5377)
  t389 = extract<63:56>(v5537)
  t390 = extract<55:48>(v5537)
  t391 = extract<47:40>(v5537)
  t392 = extract<39:32>(v5537)
  t393 = extract<31:24>(v5537)
  t394 = extract<23:16>(v5537)
  t395 = extract<15:8>(v5537)
  t396 = extract<63:56>(v5844)
  t397 = extract<55:48>(v5844)
  t398 = extract<47:40>(v5844)
  t399 = extract<39:32>(v5844)
  t400 = extract<31:24>(v5844)
  t401 = extract<23:16>(v5844)
  t402 = extract<15:8>(v5844)
  t403 = (0xbac5f579 & extract<31:0>(v5884))
  t404 = (v5886 + v5886)
  t405 = extract<31:0>((v5874 + v5884))
  t406 = (v5903 - v5894)
  t407 = (extract<31:0>(v5921) & 0x191eabac)
  t408 = extract<31:0>(v5947)
  t409 = (v5949 & 0x1fffff)
  t410 = (v5903 & 0x1fffff)
  t411 = (v5910 & 0x1fffff)
  t412 = extract<31:0>((v5987 + v5978))
  t413 = (extract<31:0>(v5978) & 0x1fffff)
  t414 = (v5952 - v5960)
  t415 = (v5968 - v5960)
  t416 = (v5994 + extract<31:0>(v6015))
  t417 = extract<31:0>(v6015)
  t418 = (v6034 - v5937)
  t419 = (v6048 - extract<31:0>(v6032))
  t420 = (extract<31:0>(v6086) & 0x3810c8)
  t421 = extract<63:56>(v6103)
  t422 = extract<55:48>(v6103)
  t423 = extract<47:40>(v6103)
  t424 = extract<39:32>(v6103)
  t425 = extract<31:24>(v6102)
  t426 = extract<23:16>(v6102)
  t427 = extract<15:8>(v6102)
  t428 = (v6034 & 0x1fffff)
  t429 = (v6057 & 0x1fffff)
  t430 = (0x1c0864 + extract<31:0>(v6137))
  t431 = (extract<31:0>(v6137) & 0x1fffff)
  t432 = (v5997 - v6121)
  t433 = (0xc8f55d6 + v6043)
  t434 = (v6205 & 0x1fffff)
  t435 = extract<31:0>(v6228)
  t436 = (v6230 & v6043)
  t437 = (v6233 | extract<31:0>(v6196))
  t438 = (v6129 - v6121)
  t439 = extract<31:0>(v6032)
  t440 = (v5937 + extract<31:0>(v6032))
  t441 = -(v6273)
  t442 = (v6282 & 0x1fffff)
  t443 = extract<31:0>(v6305)
  t444 = (v6316 & extract<31:0>(v6032))
  t445 = (v6319 | extract<31:0>(v6264))
  t446 = (v6164 + v6241)
  t447 = (v6335 & 0x1fffff)
  t448 = (v6335 - v6102)
  t449 = (v6354 - v6327)
  t450 = (0x1fffff & v6363)
  t451 = extract<31:0>(v6398)
  t452 = (extract<31:0>(v6422) & 0x1)
  t453 = (v6436 ^ v6414)
  t454 = (v6173 - v6346)
  t455 = (v6241 + 0x1c0864)
  t456 = (v6478 & 0x1fffff)
  t457 = (v6372 - v6346)
  t458 = (v6327 + v6102)
  t459 = -(v6547)
  t460 = (v6556 & 0x1fffff)
  t461 = (((((v6570 == 1) ? 0x1 : 0x0) & ((((~(v6258) & ~(v6262)) == 1) ? 0x1 : 0x0) | (((v6303 == 1) ? 0x1 : 0x0) & v6270))) | (((~(v6519) & ~(v6523)) == 1) ? 0x1 : 0x0)) ^ (((((v6492 == 1) ? 0x1 : 0x0) & ((((~(v6190) & ~(v6194)) == 1) ? 0x1 : 0x0) | (((v6226 == 1) ? 0x1 : 0x0) & v6202))) | (((~(v6456) & ~(v6460)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v6444)))
  t462 = zext<?>(v6595)
  t463 = extract<63:56>(v6811)
  t464 = extract<55:48>(v6811)
  t465 = extract<47:40>(v6811)
  t466 = extract<39:32>(v6811)
  t467 = extract<31:24>(v6811)
  t468 = extract<23:16>(v6811)
  t469 = extract<15:8>(v6811)
  t470 = extract<63:56>(v6824)
  t471 = extract<55:48>(v6824)
  t472 = extract<47:40>(v6824)
  t473 = extract<39:32>(v6824)
  t474 = extract<31:24>(v6824)
  t475 = extract<23:16>(v6824)
  t476 = extract<15:8>(v6824)
  t477 = extract<63:56>(v6837)
  t478 = extract<55:48>(v6837)
  t479 = extract<47:40>(v6837)
  t480 = extract<39:32>(v6837)
  t481 = extract<31:24>(v6837)
  t482 = extract<23:16>(v6837)
  t483 = extract<15:8>(v6837)
  t484 = extract<63:56>(v6753)
  t485 = extract<55:48>(v6753)
  t486 = extract<47:40>(v6753)
  t487 = extract<39:32>(v6753)
  t488 = extract<31:24>(v6753)
  t489 = extract<23:16>(v6753)
  t490 = extract<15:8>(v6753)
  t491 = extract<63:56>(v6997)
  t492 = extract<55:48>(v6997)
  t493 = extract<47:40>(v6997)
  t494 = extract<39:32>(v6997)
  t495 = extract<31:24>(v6997)
  t496 = extract<23:16>(v6997)
  t497 = extract<15:8>(v6997)
  t498 = extract<63:56>(v7350)
  t499 = extract<55:48>(v7350)
  t500 = extract<47:40>(v7350)
  t501 = extract<39:32>(v7350)
  t502 = extract<31:24>(v7350)
  t503 = extract<23:16>(v7350)
  t504 = extract<15:8>(v7350)
  t505 = extract<63:56>(v7377)
  t506 = extract<55:48>(v7377)
  t507 = extract<47:40>(v7377)
  t508 = extract<39:32>(v7377)
  t509 = extract<31:24>(v7377)
  t510 = extract<23:16>(v7377)
  t511 = extract<15:8>(v7377)
  t512 = extract<63:56>(v7532)
  t513 = extract<55:48>(v7532)
  t514 = extract<47:40>(v7532)
  t515 = extract<39:32>(v7532)
  t516 = extract<31:24>(v7532)
  t517 = extract<23:16>(v7532)
  t518 = extract<15:8>(v7532)
  t519 = extract<63:56>(v7696)
  t520 = extract<55:48>(v7696)
  t521 = extract<47:40>(v7696)
  t522 = extract<39:32>(v7696)
  t523 = extract<31:24>(v7696)
  t524 = extract<23:16>(v7696)
  t525 = extract<15:8>(v7696)
  t526 = extract<63:56>(v7619)
  t527 = extract<55:48>(v7619)
  t528 = extract<47:40>(v7619)
  t529 = extract<39:32>(v7619)
  t530 = extract<31:24>(v7619)
  t531 = extract<23:16>(v7619)
  t532 = extract<15:8>(v7619)
  t533 = extract<63:56>(v7745)
  t534 = extract<55:48>(v7745)
  t535 = extract<47:40>(v7745)
  t536 = extract<39:32>(v7745)
  t537 = extract<31:24>(v7745)
  t538 = extract<23:16>(v7745)
  t539 = extract<15:8>(v7745)
  t540 = extract<63:56>(v7866)
  t541 = extract<55:48>(v7866)
  t542 = extract<47:40>(v7866)
  t543 = extract<39:32>(v7866)
  t544 = extract<31:24>(v7866)
  t545 = extract<23:16>(v7866)
  t546 = extract<15:8>(v7866)
  t547 = extract<63:56>(v7888)
  t548 = extract<55:48>(v7888)
  t549 = extract<47:40>(v7888)
  t550 = extract<39:32>(v7888)
  t551 = extract<31:24>(v7888)
  t552 = extract<23:16>(v7888)
  t553 = extract<15:8>(v7888)
  t554 = extract<63:56>(v8021)
  t555 = extract<55:48>(v8021)
  t556 = extract<47:40>(v8021)
  t557 = extract<39:32>(v8021)
  t558 = extract<31:24>(v8021)
  t559 = extract<23:16>(v8021)
  t560 = extract<15:8>(v8021)
  t561 = extract<63:56>(v8419)
  t562 = extract<55:48>(v8419)
  t563 = extract<47:40>(v8419)
  t564 = extract<39:32>(v8419)
  t565 = extract<31:24>(v8419)
  t566 = extract<23:16>(v8419)
  t567 = extract<15:8>(v8419)
  t568 = extract<63:56>(v8445)
  t569 = extract<55:48>(v8445)
  t570 = extract<47:40>(v8445)
  t571 = extract<39:32>(v8445)
  t572 = extract<31:24>(v8445)
  t573 = extract<23:16>(v8445)
  t574 = extract<15:8>(v8445)
  t575 = extract<63:56>(v8471)
  t576 = extract<55:48>(v8471)
  t577 = extract<47:40>(v8471)
  t578 = extract<39:32>(v8471)
  t579 = extract<31:24>(v8471)
  t580 = extract<23:16>(v8471)
  t581 = extract<15:8>(v8471)
  t582 = extract<63:56>(v8486)
  t583 = extract<55:48>(v8486)
  t584 = extract<47:40>(v8486)
  t585 = extract<39:32>(v8486)
  t586 = extract<31:24>(v8486)
  t587 = extract<23:16>(v8486)
  t588 = extract<15:8>(v8486)
  t589 = extract<63:56>(v8484)
  t590 = extract<55:48>(v8484)
  t591 = extract<47:40>(v8484)
  t592 = extract<39:32>(v8484)
  t593 = extract<31:24>(v8484)
  t594 = extract<23:16>(v8484)
  t595 = extract<15:8>(v8484)
  t596 = extract<63:56>(v9325)
  t597 = extract<55:48>(v9325)
  t598 = extract<47:40>(v9325)
  t599 = extract<39:32>(v9325)
  t600 = extract<31:24>(v9325)
  t601 = extract<23:16>(v9325)
  t602 = extract<15:8>(v9325)
  t603 = extract<63:56>(v9641)
  t604 = extract<55:48>(v9641)
  t605 = extract<47:40>(v9641)
  t606 = extract<39:32>(v9641)
  t607 = extract<31:24>(v9641)
  t608 = extract<23:16>(v9641)
  t609 = extract<15:8>(v9641)
  t610 = extract<63:56>(v9815)
  t611 = extract<55:48>(v9815)
  t612 = extract<47:40>(v9815)
  t613 = extract<39:32>(v9815)
  t614 = extract<31:24>(v9815)
  t615 = extract<23:16>(v9815)
  t616 = extract<15:8>(v9815)
  t617 = ((((v9864 == 0) ? 0x1 : 0x0) | 0x1) & 0x51)
  t618 = zext<?>(v10004)
  t619 = extract<63:56>(v10019)
  t620 = extract<55:48>(v10019)
  t621 = extract<47:40>(v10019)
  t622 = extract<39:32>(v10019)
  t623 = extract<31:24>(v10019)
  t624 = extract<23:16>(v10019)
  t625 = extract<15:8>(v10019)
  t626 = extract<63:56>(v10211)
  t627 = extract<55:48>(v10211)
  t628 = extract<47:40>(v10211)
  t629 = extract<39:32>(v10211)
  t630 = extract<31:24>(v10211)
  t631 = extract<23:16>(v10211)
  t632 = extract<15:8>(v10211)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181247992: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180e13899: mov rbp, rsp
    rbp = v2770;

    // 0x180e138a3: mov r9, qword ptr [r12 + 0x120]
    r9 = v2058;

    // 0x180e138ab: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x180e138e7: mov r8, qword ptr [r12 + 0x170]
    r8 = v2411;

    // 0x180e13925: mov rcx, r15
    rcx = v2906;

    // 0x180e13928: sub rcx, r9
    rcx = t1;

    // 0x180e1392b: sub rcx, rdi
    rcx = t2;

    // 0x180e13938: add rsi, rcx
    rsi = t3;

    // 0x180e1393b: imul rsi, rax
    rsi = v2928;

    // 0x180e1393f: add rdi, r9
    rdi = t4;

    // 0x180e13942: mov rdx, r9
    rdx = v2792;

    // 0x180e13953: mov r10, r8
    r10 = v2849;

    // 0x180e13956: xor r10, r9
    r10 = v2961;

    // 0x180e1395d: mov rcx, r10
    rcx = v2972;

    // 0x180e13964: mov rax, r10
    rax = v2972;

    // 0x180e1396e: add rdi, rsi
    rdi = t5;

    // 0x180e13982: mov r9, r8
    r9 = v2849;

    // 0x180e13985: xor r9, rsi
    r9 = v3020;

    // 0x180e1398c: mov rcx, r9
    rcx = v3031;

    // 0x180e13993: mov r10, r9
    r10 = v3031;

    // 0x180e139be: mov r10, r8
    r10 = v2849;

    // 0x180e139c1: xor r10, rsi
    r10 = v3087;

    // 0x180e139c8: mov rcx, r10
    rcx = v3098;

    // 0x180e139cf: mov r11, r10
    r11 = v3098;

    // 0x180e13a0e: mov r13, rsi
    r13 = v3176;

    // 0x180e13a28: mov r10, r8
    r10 = v2849;

    // 0x180e13a2b: xor r10, r9
    r10 = v3213;

    // 0x180e13a32: mov rcx, r10
    rcx = v3224;

    // 0x180e13a39: mov r11, r10
    r11 = v3224;

    // 0x180e13a71: mov rcx, r9
    rcx = v3285;

    // 0x180e13a74: mov r14, r9
    r14 = v3285;

    // 0x180e13a82: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180e13a8e: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180e13a99: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180e13aa2: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180e13aab: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180e13ab4: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180e13ac3: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x180e13acb: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180e13ad7: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180e13b05: sub rdx, r15
    rdx = t6;

    // 0x180e13b08: add rdx, rcx
    rdx = t7;

    // 0x180e13b15: add rcx, rdx
    rcx = t8;

    // 0x180e13b4a: mov rdi, r10
    rdi = v3397;

    // 0x180e13b5d: mov r10, rsi
    r10 = v3560;

    // 0x180e13b67: add rdi, r9
    rdi = v3550;

    // 0x180e13b6a: mov r13, qword ptr [rbp - 0x18]
    r13 = v2868;

    // 0x180e13b72: sub rdi, rcx
    rdi = v3584;

    // 0x180e13b82: add rcx, r15
    rcx = v2906;

    // 0x180e13b85: mov r11, qword ptr [rbp - 0x10]
    r11 = v2836;

    // 0x180e13b8d: mov rdx, qword ptr [rsi + rcx]
    rdx = v3184;

    // 0x180e13b95: mov rcx, rdx
    rcx = v3630;

    // 0x180e13ba9: add rsi, rcx
    rsi = v3645;

    // 0x180e13bb0: add r15, rcx
    r15 = v2906;

    // 0x180e13bba: sub rsi, rcx
    rsi = v3667;

    // 0x180e13bbd: mov r15, rsi
    r15 = v3698;

    // 0x180e13bca: mov rdi, r8
    rdi = v2849;

    // 0x180e13bcd: xor rdi, rsi
    rdi = v3708;

    // 0x180e13bd4: mov rcx, rdi
    rcx = v3719;

    // 0x180e13bdb: mov r9, rdi
    r9 = v3719;

    // 0x180e13bef: mov rdi, r9
    rdi = v3759;

    // 0x180e13c06: mov rsi, rcx
    rsi = v3779;

    // 0x180e13c09: mov rdx, rcx
    rdx = v3779;

    // 0x180e13c0c: xor rsi, rax
    rsi = v3781;

    // 0x180e13c13: mov rcx, rsi
    rcx = v3794;

    // 0x180e13c1a: mov r9, rsi
    r9 = v3794;

    // 0x180e13c31: mov rbx, rdx
    rbx = v3785;

    // 0x180e13c34: xor rbx, r10
    rbx = v3830;

    // 0x180e13c3b: mov rcx, rbx
    rcx = v3841;

    // 0x180e13c42: mov rsi, rbx
    rsi = v3841;

    // 0x180e13c98: mov rbx, rdx
    rbx = v3785;

    // 0x180e13c9b: xor rbx, r9
    rbx = v3934;

    // 0x180e13ca2: mov rcx, rbx
    rcx = v3956;

    // 0x180e13ca9: mov r14, rbx
    r14 = v3956;

    // 0x180e13ce0: mov r10, rdx
    r10 = v3785;

    // 0x180e13ce3: xor r10, r9
    r10 = v4032;

    // 0x180e13cea: mov rcx, r10
    rcx = v4043;

    // 0x180e13cf1: mov r14, r10
    r14 = v4043;

    // 0x180e13d26: mov r10, rdx
    r10 = v3785;

    // 0x180e13d29: xor r10, r9
    r10 = v4113;

    // 0x180e13d30: mov rcx, r10
    rcx = v4124;

    // 0x180e13d37: mov r14, r10
    r14 = v4124;

    // 0x180e13d51: sub r14, rax
    r14 = v4182;

    // 0x180e13d6b: mov rbx, r8
    rbx = v2849;

    // 0x180e13d6e: xor rbx, rsi
    rbx = v4207;

    // 0x180e13d75: mov rcx, rbx
    rcx = v4218;

    // 0x180e13d7c: mov r10, rbx
    r10 = v4218;

    // 0x180e13d83: shr r10, cl
    r10 = v4233;

    // 0x180e13d8a: add r9, rax
    r9 = v3910;

    // 0x180e13d9e: mov rbx, r8
    rbx = v2849;

    // 0x180e13da1: xor rbx, rax
    rbx = v4270;

    // 0x180e13da8: mov rcx, rbx
    rcx = v4281;

    // 0x180e13daf: mov rsi, rbx
    rsi = v4281;

    // 0x180e13dcd: mov rbx, r8
    rbx = v2849;

    // 0x180e13dd0: mov r15, r8
    r15 = v2849;

    // 0x180e13dd3: xor rbx, rax
    rbx = v4328;

    // 0x180e13dda: mov rcx, rbx
    rcx = v4341;

    // 0x180e13de1: mov r14, rbx
    r14 = v4341;

    // 0x180e13e12: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2794;

    // 0x180e13e23: sub r11, r9
    r11 = v4417;

    // 0x180e13e4b: mov r10, r8
    r10 = v2849;

    // 0x180e13e4e: xor r10, rdx
    r10 = v4471;

    // 0x180e13e55: mov rcx, r10
    rcx = v4482;

    // 0x180e13e5c: mov r14, r10
    r14 = v4482;

    // 0x180e13e9f: mov r10, r8
    r10 = v2849;

    // 0x180e13ea2: xor r10, rdx
    r10 = v4573;

    // 0x180e13ea9: mov rcx, r10
    rcx = v4584;

    // 0x180e13eb0: mov rax, r10
    rax = v4584;

    // 0x180e13ecb: mov rcx, rax
    rcx = v4624;

    // 0x180e13ece: sub rcx, r9
    rcx = v4642;

    // 0x180e13ed1: sub rcx, r11
    rcx = v4644;

    // 0x180e13eeb: mov r13, r15
    r13 = v4332;

    // 0x180e13eee: mov rbx, r15
    rbx = v4332;

    // 0x180e13ef1: xor rbx, r10
    rbx = v4670;

    // 0x180e13ef8: mov rcx, rbx
    rcx = v4683;

    // 0x180e13eff: mov rsi, rbx
    rsi = v4683;

    // 0x180e13f13: xor r15, r14
    r15 = v4712;

    // 0x180e13f1a: mov rcx, r15
    rcx = v4721;

    // 0x180e13f28: mov r12, r15
    r12 = v4721;

    // 0x180e13f2f: shr r12, cl
    r12 = v4747;

    // 0x180e13f5a: mov rbx, r13
    rbx = v4672;

    // 0x180e13f5d: xor rbx, r10
    rbx = v4799;

    // 0x180e13f64: mov rcx, rbx
    rcx = v4810;

    // 0x180e13f6b: mov r14, rbx
    r14 = v4810;

    // 0x180e13f91: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2836;

    // 0x180e13fad: sub rbx, r12
    rbx = v4885;

    // 0x180e13fbe: mov rdi, rdx
    rdi = v4870;

    // 0x180e13fc7: add r12, rbx
    r12 = v4908;

    // 0x180e13fd7: lea r14, [rdx + r12]
    r14 = v4939;

    // 0x180e14008: mov rax, r13
    rax = v4672;

    // 0x180e1400b: xor rax, rdx
    rax = v4984;

    // 0x180e14012: mov rcx, rax
    rcx = v5006;

    // 0x180e14019: mov r12, rax
    r12 = v5006;

    // 0x180e1404a: xor r13, rax
    r13 = v5072;

    // 0x180e14051: mov rcx, r13
    rcx = v5081;

    // 0x180e14058: mov r12, r13
    r12 = v5081;

    // 0x180e14072: sub r12, r9
    r12 = v5130;

    // 0x180e14075: sub r12, r11
    r12 = v5137;

    // 0x180e14078: sub r12, r8
    r12 = v5145;

    // 0x180e1407b: sub r12, rbx
    r12 = v5153;

    // 0x180e1407e: sub r12, r14
    r12 = v5161;

    // 0x180e1408e: add r9, qword ptr [rbp - 0x90]
    r9 = v3332;

    // 0x180e14095: add r9, r10
    r9 = v5187;

    // 0x180e14098: add r9, rbx
    r9 = v5195;

    // 0x180e1409b: add r9, r14
    r9 = v5203;

    // 0x180e140ab: mov r8, rdi
    r8 = v5112;

    // 0x180e140b2: add rcx, rax
    rcx = v5221;

    // 0x180e140bc: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3345;

    // 0x180e140c0: sub rcx, qword ptr [rbp - 0x40]
    rcx = t9;

    // 0x180e140ce: add rax, rcx
    rax = t10;

    // 0x180e140d1: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2794;

    // 0x180e140dc: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4951;

    // 0x180e140e4: mov r10, qword ptr [rbp - 0x68]
    r10 = v4895;

    // 0x180e140f1: or rdx, r8
    rdx = v5309;

    // 0x180e140f4: mov rbx, r8
    rbx = v5229;

    // 0x180e140f7: mov r11, qword ptr [rbp - 0x18]
    r11 = v4555;

    // 0x180e140fb: or rdx, r11
    rdx = v5316;

    // 0x180e140fe: imul rdx, rax
    rdx = v5266;

    // 0x180e14102: add rdx, qword ptr [rbp - 0x28]
    rdx = t11;

    // 0x180e1410a: mov dl, byte ptr [rbp - 2]
    rdx = t12;

    // 0x180e1410d: or dl, byte ptr [rbp - 3]
    rdx = t12;

    // 0x180e14110: mov r8, qword ptr [rbp - 0x70]
    r8 = v4427;

    // 0x180e14114: mov al, byte ptr [rbp - 4]
    rax = t13;

    // 0x180e14117: or al, r8b
    rax = t13;

    // 0x180e1411a: or dl, al
    rdx = t12;

    // 0x180e1411c: mov eax, edx
    rax = t14;

    // 0x180e1411e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2792;

    // 0x180e14122: mov r9, qword ptr [rbp - 0x38]
    r9 = v3358;

    // 0x180e14126: sub r9, rdx
    r9 = t15;

    // 0x180e1412c: or rax, r11
    rax = v5399;

    // 0x180e14133: imul rax, r9
    rax = v5391;

    // 0x180e14144: sub rcx, rdx
    rcx = t16;

    // 0x180e14147: sub rcx, rax
    rcx = t17;

    // 0x180e14154: add rsi, rcx
    rsi = t18;

    // 0x180e14157: lea rcx, [rax + rdx]
    rcx = t19;

    // 0x180e1415b: mov rdx, r9
    rdx = v5391;

    // 0x180e14161: mov rax, rsi
    rax = v5450;

    // 0x180e14168: add rcx, rax
    rcx = v5458;

    // 0x180e1416b: sub rdx, rax
    rdx = v5462;

    // 0x180e1416e: sub rsi, rax
    rsi = v5450;

    // 0x180e14175: mov r14, rdi
    r14 = v5287;

    // 0x180e14178: add rcx, rdx
    rcx = v5476;

    // 0x180e1417b: sub rsi, rdx
    rsi = v5492;

    // 0x180e14189: add rsi, rcx
    rsi = v5506;

    // 0x180e1419a: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3785;

    // 0x180e141a1: mov rax, r9
    rax = v5558;

    // 0x180e141a4: xor rax, rdx
    rax = v5556;

    // 0x180e141ab: mov rcx, rax
    rcx = v5569;

    // 0x180e141b2: mov rsi, rax
    rsi = v5569;

    // 0x180e141c9: mov rax, r9
    rax = v5558;

    // 0x180e141cc: xor rax, rdi
    rax = v5605;

    // 0x180e141d3: mov rcx, rax
    rcx = v5616;

    // 0x180e141d6: mov r9, rax
    r9 = v5616;

    // 0x180e141ff: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3371;

    // 0x180e14203: sub rdx, rdi
    rdx = t20;

    // 0x180e14210: add rcx, rdx
    rcx = t21;

    // 0x180e14218: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3630;

    // 0x180e1421c: sub rsi, rdi
    rsi = t22;

    // 0x180e1421f: sub rsi, rcx
    rsi = v5702;

    // 0x180e14222: mov rdx, rsi
    rdx = v5710;

    // 0x180e14225: mov r9, rsi
    r9 = v5710;

    // 0x180e1422c: add rcx, rdx
    rcx = v5722;

    // 0x180e1422f: sub r9, rdx
    r9 = v5720;

    // 0x180e14232: mov rsi, rdi
    rsi = v5676;

    // 0x180e14235: add rsi, rcx
    rsi = v5742;

    // 0x180e1423b: mov rdx, rcx
    rdx = v5752;

    // 0x180e14242: add rsi, rdx
    rsi = v5744;

    // 0x180e14245: sub r9, rdx
    r9 = v5734;

    // 0x180e14248: sub rcx, rdx
    rcx = v5752;

    // 0x180e1424b: mov rdx, r9
    rdx = v5774;

    // 0x180e14252: add rsi, rdx
    rsi = v5766;

    // 0x180e14255: sub rcx, rdx
    rcx = v5782;

    // 0x180e14258: sub r9, rdx
    r9 = v5774;

    // 0x180e1425f: add rsi, rcx
    rsi = v5796;

    // 0x180e14262: sub r9, rcx
    r9 = v5812;

    // 0x180e14269: add r9, rsi
    r9 = v5824;

    // 0x180e1428d: mov rax, qword ptr [rbp - 0x78]
    rax = v3399;

    // 0x180e14291: and ecx, eax
    rcx = t23;

    // 0x180e14293: add ecx, ecx
    rcx = t24;

    // 0x180e14295: lea r10d, [r11 + rax]
    r10 = t25;

    // 0x180e14299: mov rsi, rax
    rsi = v5884;

    // 0x180e1429c: mov eax, r10d
    rax = t25;

    // 0x180e1429f: sub r10d, ecx
    r10 = t26;

    // 0x180e142a2: mov rcx, rsi
    rcx = v5906;

    // 0x180e142a5: shr rcx, 0x14
    rcx = t27;

    // 0x180e142a9: mov rdx, r11
    rdx = v5874;

    // 0x180e142b0: and ecx, edx
    rcx = t28;

    // 0x180e142b8: mov rdx, rsi
    rdx = v5906;

    // 0x180e142bb: mov edi, edx
    rdi = t29;

    // 0x180e142bd: and edi, r13d
    rdi = t30;

    // 0x180e142c0: and eax, r13d
    rax = t31;

    // 0x180e142c3: and r10d, r13d
    r10 = t32;

    // 0x180e142c6: mov r14, rsi
    r14 = v5906;

    // 0x180e142c9: shr rsi, 0x15
    rsi = t33;

    // 0x180e142cd: mov rdx, r11
    rdx = v5874;

    // 0x180e142d4: lea r8d, [rdx + rsi]
    r8 = t34;

    // 0x180e142d8: and esi, r13d
    rsi = t35;

    // 0x180e142e2: seta dil
    rdi = t36;

    // 0x180e142ec: seta r9b
    r9 = t37;

    // 0x180e142f0: add r8d, edi
    r8 = t38;

    // 0x180e142f3: mov r12d, edi
    r12 = t39;

    // 0x180e142f6: mov ebx, r8d
    rbx = t38;

    // 0x180e142f9: sub r8d, ecx
    r8 = t40;

    // 0x180e142fc: sub r8d, r9d
    r8 = t41;

    // 0x180e142ff: mov r15d, r8d
    r15 = t41;

    // 0x180e14302: shl r8, 0x15
    r8 = t42;

    // 0x180e14306: or r10, r8
    r10 = t43;

    // 0x180e14309: mov r8, r14
    r8 = v5976;

    // 0x180e1430c: mov rdi, r14
    rdi = v5976;

    // 0x180e1430f: shr rdi, 0x29
    rdi = t44;

    // 0x180e14313: mov rax, r11
    rax = v5874;

    // 0x180e1431a: and edi, eax
    rdi = t45;

    // 0x180e14320: and ebx, r13d
    rbx = t46;

    // 0x180e14323: and r15d, r13d
    r15 = t47;

    // 0x180e14326: shr r8, 0x2a
    r8 = t48;

    // 0x180e1432a: mov rax, r11
    rax = v5874;

    // 0x180e14335: add eax, r8d
    rax = t49;

    // 0x180e14338: and r8d, r13d
    r8 = t50;

    // 0x180e14340: seta r14b
    r14 = t51;

    // 0x180e14348: add edx, r12d
    rdx = t52;

    // 0x180e14353: sete dil
    rdi = t53;

    // 0x180e14357: mov esi, edi
    rsi = t54;

    // 0x180e14359: and esi, r12d
    rsi = t55;

    // 0x180e1435c: or esi, r14d
    rsi = t56;

    // 0x180e14365: seta r12b
    r12 = t57;

    // 0x180e1436d: add ecx, r9d
    rcx = t58;

    // 0x180e14370: neg ecx
    rcx = t59;

    // 0x180e1437a: sete bl
    rbx = t60;

    // 0x180e14387: and rcx, r10
    rcx = t61;

    // 0x180e1438a: mov r10d, ebx
    r10 = t62;

    // 0x180e1438d: and r10d, r9d
    r10 = t63;

    // 0x180e14390: or r10d, r12d
    r10 = t64;

    // 0x180e14393: add eax, esi
    rax = t65;

    // 0x180e14395: mov r15d, eax
    r15 = t65;

    // 0x180e14398: and r15d, r13d
    r15 = t66;

    // 0x180e1439b: sub eax, dword ptr [rbp - 0x10]
    rax = t67;

    // 0x180e1439e: sub eax, r10d
    rax = t68;

    // 0x180e143a1: and r13d, eax
    r13 = t69;

    // 0x180e143a4: shl rax, 0x2a
    rax = t70;

    // 0x180e143a8: or rcx, rax
    rcx = t71;

    // 0x180e143ab: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3399;

    // 0x180e143af: mov rax, rdx
    rax = v6394;

    // 0x180e143b2: shr rax, 0x3f
    rax = t72;

    // 0x180e143b6: mov r9, r11
    r9 = v5874;

    // 0x180e143bd: xor eax, r9d
    rax = t73;

    // 0x180e143c0: shr rdx, 0x3e
    rdx = t74;

    // 0x180e143c8: and edx, r11d
    rdx = t75;

    // 0x180e143cb: xor edx, eax
    rdx = t76;

    // 0x180e143cd: mov r9, rdx
    r9 = v6445;

    // 0x180e143d3: seta al
    rax = t77;

    // 0x180e143d6: and dil, byte ptr [rbp - 0x30]
    rdi = t78;

    // 0x180e143da: or r14b, dil
    r14 = t79;

    // 0x180e143dd: add esi, dword ptr [rbp - 0x48]
    rsi = t80;

    // 0x180e143e6: sete dl
    rdx = t81;

    // 0x180e143e9: and dl, r14b
    rdx = t82;

    // 0x180e143ec: or dl, al
    rdx = t83;

    // 0x180e143ee: xor dl, r9b
    rdx = t84;

    // 0x180e143f4: seta dil
    rdi = t85;

    // 0x180e143f8: mov rax, qword ptr [rbp - 0xe0]
    rax = v3679;

    // 0x180e143ff: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3885;

    // 0x180e14406: mov rax, qword ptr [rsi + rax]
    rax = v3184;

    // 0x180e1440a: and bl, byte ptr [rbp - 0x20]
    rbx = t86;

    // 0x180e1440d: or r12b, bl
    r12 = t87;

    // 0x180e14410: add r10d, dword ptr [rbp - 0x10]
    r10 = t88;

    // 0x180e14414: neg r10d
    r10 = t89;

    // 0x180e1441e: sete sil
    rsi = t90;

    // 0x180e14422: and sil, r12b
    rsi = t91;

    // 0x180e14425: or sil, dil
    rsi = t92;

    // 0x180e14428: xor sil, dl
    rsi = t93;

    // 0x180e1442b: movzx edx, sil
    rdx = t94;

    // 0x180e1442f: shl rdx, 0x3f
    rdx = t95;

    // 0x180e14433: btr rcx, 0x3f
    rcx = t96;

    // 0x180e14438: or rcx, rdx
    rcx = t97;

    // 0x180e14445: mov r8, qword ptr [rbp - 0x50]
    r8 = v2794;

    // 0x180e14453: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3384;

    // 0x180e1445a: sub rdi, rcx
    rdi = t98;

    // 0x180e1445d: mov r9, qword ptr [rbp - 0x28]
    r9 = v5401;

    // 0x180e14461: imul r9, rdi
    r9 = v6637;

    // 0x180e14465: sub rsi, rcx
    rsi = t99;

    // 0x180e14468: sub rsi, r9
    rsi = t100;

    // 0x180e14475: add rdx, rsi
    rdx = t101;

    // 0x180e14478: add rcx, r9
    rcx = t102;

    // 0x180e1447b: sub rdi, r9
    rdi = t103;

    // 0x180e1447e: mov rsi, rdx
    rsi = v6669;

    // 0x180e14481: mov r9, qword ptr [rbp - 0x68]
    r9 = v4895;

    // 0x180e14489: add rcx, rsi
    rcx = v6677;

    // 0x180e1448c: sub rdi, rsi
    rdi = v6685;

    // 0x180e1448f: sub rdx, rsi
    rdx = v6669;

    // 0x180e14492: mov r14, qword ptr [rbp - 0x60]
    r14 = v4951;

    // 0x180e1449a: add rcx, rdi
    rcx = v6701;

    // 0x180e1449d: sub rdx, rdi
    rdx = v6717;

    // 0x180e144a0: mov r11, qword ptr [rbp - 0x98]
    r11 = v5323;

    // 0x180e144ab: add rdx, rcx
    rdx = v6731;

    // 0x180e144ae: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3560;

    // 0x180e144bb: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4672;

    // 0x180e144c2: sub rax, rsi
    rax = v6531;

    // 0x180e144c5: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4531;

    // 0x180e144d3: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2673;

    // 0x180e144da: mov r10, qword ptr [rbp - 0xa8]
    r10 = v5235;

    // 0x180e144e5: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5338;

    // 0x180e144ee: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5537;

    // 0x180e144f7: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5844;

    // 0x180e14508: setne dl
    rdx = t104;

    // 0x180e1450b: or dl, byte ptr [rbp - 1]
    rdx = t104;

    // 0x180e14511: mov r15, qword ptr [rbp - 0x70]
    r15 = v4427;

    // 0x180e14515: and dl, r15b
    rdx = t105;

    // 0x180e14518: or dl, r9b
    rdx = t105;

    // 0x180e14527: add rdx, rsi
    rdx = v6777;

    // 0x180e14532: mov rax, r8
    rax = v6618;

    // 0x180e14539: mov rdx, rax
    rdx = v6936;

    // 0x180e1453c: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3412;

    // 0x180e14543: mov rax, rdi
    rax = v6946;

    // 0x180e14546: and rax, 0xffffffffffffff00
    rax = t106;

    // 0x180e1454f: or rdx, rax
    rdx = t107;

    // 0x180e1455c: imul rax, rdx
    rax = t108;

    // 0x180e1456a: imul rsi, rdx
    rsi = t109;

    // 0x180e1456e: add rsi, rdi
    rsi = t110;

    // 0x180e14571: or rcx, r11
    rcx = v6870;

    // 0x180e14574: imul rcx, rsi
    rcx = v6978;

    // 0x180e14578: add rcx, rax
    rcx = t111;

    // 0x180e1458d: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3332;

    // 0x180e145af: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3285;

    // 0x180e145c7: sub rsi, rax
    rsi = v7018;

    // 0x180e145cd: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4555;

    // 0x180e145d5: sub rsi, rcx
    rsi = v7062;

    // 0x180e145e5: add rcx, rax
    rcx = v7048;

    // 0x180e145f2: add rax, rcx
    rax = v7110;

    // 0x180e145f9: add rax, rdi
    rax = v7112;

    // 0x180e14624: add rax, r8
    rax = v7160;

    // 0x180e1462c: sub r8, rax
    r8 = v7156;

    // 0x180e14639: add rcx, r8
    rcx = v7182;

    // 0x180e14640: sub r8, rcx
    r8 = v7174;

    // 0x180e1464d: add rdx, r8
    rdx = v7204;

    // 0x180e14654: sub r8, rdx
    r8 = v7196;

    // 0x180e14661: lea rdi, [r8 + rsi]
    rdi = v7226;

    // 0x180e14669: sub r8, rdi
    r8 = v7218;

    // 0x180e14676: add r9, r8
    r9 = v7242;

    // 0x180e1467d: sub r8, r9
    r8 = v7234;

    // 0x180e14680: add r8, rsi
    r8 = v7226;

    // 0x180e14687: add rax, qword ptr [rbp - 0x110]
    rax = v3313;

    // 0x180e1468e: add rax, rcx
    rax = v7276;

    // 0x180e14691: add rax, rdx
    rax = v7284;

    // 0x180e14694: add rax, rdi
    rax = v7292;

    // 0x180e14697: add rax, r9
    rax = v7300;

    // 0x180e1469a: add rax, r8
    rax = v7308;

    // 0x180e146b4: pop rbp
    rbp = v2057;

    // 0x18070a9ef: mov rbp, rsp
    rbp = v7355;

    // 0x18070a9f9: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x18070aa01: mov rax, qword ptr [r12 + 0x170]
    rax = v6908;

    // 0x18070aa10: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v7054;

    // 0x18070aa25: sub rax, rsi
    rax = t112;

    // 0x18070aa30: mov rdi, rax
    rdi = v7435;

    // 0x18070aa63: sub rdx, rsi
    rdx = t113;

    // 0x18070aa66: sub rdx, rdi
    rdx = v7487;

    // 0x18070aa7d: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x18070aa93: mov rsi, rcx
    rsi = v7524;

    // 0x18070aa96: mov r11, rcx
    r11 = v7524;

    // 0x18070aa99: xor rsi, rax
    rsi = t114;

    // 0x18070aa9c: imul rsi, rax
    rsi = t115;

    // 0x18070aaa0: mov rcx, rsi
    rcx = v7541;

    // 0x18070aaa3: shr rcx, 0x3c
    rcx = t116;

    // 0x18070aaa7: mov rdi, rsi
    rdi = v7541;

    // 0x18070aaaa: shr rdi, 0x20
    rdi = t117;

    // 0x18070aaae: shr rdi, cl
    rdi = t118;

    // 0x18070aab1: xor rdi, rsi
    rdi = t119;

    // 0x18070aab4: mov r9, rdi
    r9 = v7570;

    // 0x18070aac1: mov r8, r11
    r8 = v7532;

    // 0x18070aac4: xor r8, rdi
    r8 = t120;

    // 0x18070aac7: imul r8, rdi
    r8 = t121;

    // 0x18070aacb: mov rcx, r8
    rcx = v7590;

    // 0x18070aace: shr rcx, 0x3c
    rcx = t122;

    // 0x18070aad2: mov rsi, r8
    rsi = v7590;

    // 0x18070aad5: shr rsi, 0x20
    rsi = t123;

    // 0x18070aad9: shr rsi, cl
    rsi = t124;

    // 0x18070aadc: imul r9, rax
    r9 = t125;

    // 0x18070aae0: xor rsi, r8
    rsi = t126;

    // 0x18070aae3: imul rsi, rdi
    rsi = t127;

    // 0x18070aae7: xor rsi, r9
    rsi = t128;

    // 0x18070aaea: mov r15, r9
    r15 = v7619;

    // 0x18070aafb: mov rdi, r11
    rdi = v7532;

    // 0x18070aafe: xor rdi, rax
    rdi = t129;

    // 0x18070ab01: imul rdi, rax
    rdi = t130;

    // 0x18070ab05: mov rcx, rdi
    rcx = v7665;

    // 0x18070ab08: shr rcx, 0x3c
    rcx = t131;

    // 0x18070ab0c: mov r8, rdi
    r8 = v7665;

    // 0x18070ab0f: shr r8, 0x20
    r8 = t132;

    // 0x18070ab13: shr r8, cl
    r8 = t133;

    // 0x18070ab20: xor rcx, rsi
    rcx = t134;

    // 0x18070ab2a: xor r8, rdi
    r8 = t135;

    // 0x18070ab2d: imul r8, rax
    r8 = t136;

    // 0x18070ab31: xor r8, r9
    r8 = t137;

    // 0x18070ab42: xor rsi, r8
    rsi = t138;

    // 0x18070ab59: or rcx, rsi
    rcx = t139;

    // 0x18070ab5c: sete sil
    rsi = t140;

    // 0x18070ab6a: mov r8, r11
    r8 = v7532;

    // 0x18070ab6d: xor r8, rdi
    r8 = t141;

    // 0x18070ab70: imul r8, rdi
    r8 = t142;

    // 0x18070ab74: mov rcx, r8
    rcx = v7803;

    // 0x18070ab77: shr rcx, 0x3c
    rcx = t143;

    // 0x18070ab7b: mov r9, r8
    r9 = v7803;

    // 0x18070ab7e: shr r9, 0x20
    r9 = t144;

    // 0x18070ab82: shr r9, cl
    r9 = t145;

    // 0x18070ab85: xor r9, r8
    r9 = t146;

    // 0x18070ab88: imul r9, rdi
    r9 = t147;

    // 0x18070ab8c: and sil, r10b
    rsi = t148;

    // 0x18070ab8f: xor r9, r15
    r9 = t149;

    // 0x18070ab9e: xor rdi, r9
    rdi = t150;

    // 0x18070aba8: sete cl
    rcx = t151;

    // 0x18070abab: mov r11, rcx
    r11 = v7884;

    // 0x18070abae: mov rax, qword ptr [r12 + 8]
    rax = v6811;

    // 0x18070abbd: mov r9, rax
    r9 = v7888;

    // 0x18070abc0: xor r9, r8
    r9 = t152;

    // 0x18070abc3: imul r9, r8
    r9 = t153;

    // 0x18070abc7: mov rcx, r9
    rcx = v7901;

    // 0x18070abca: shr rcx, 0x3c
    rcx = t154;

    // 0x18070abce: mov rdi, r9
    rdi = v7901;

    // 0x18070abd1: shr rdi, 0x20
    rdi = t155;

    // 0x18070abd5: shr rdi, cl
    rdi = t156;

    // 0x18070abdf: mov r15, r11
    r15 = v7932;

    // 0x18070abe6: xor rdi, r9
    rdi = t157;

    // 0x18070abe9: imul rdi, r8
    rdi = t158;

    // 0x18070abf7: mov r8, rax
    r8 = v7888;

    // 0x18070abfa: xor r8, rsi
    r8 = t159;

    // 0x18070abfd: imul r8, rsi
    r8 = t160;

    // 0x18070ac01: mov rcx, r8
    rcx = v7974;

    // 0x18070ac04: shr rcx, 0x3c
    rcx = t161;

    // 0x18070ac08: mov r9, r8
    r9 = v7974;

    // 0x18070ac0b: shr r9, 0x20
    r9 = t162;

    // 0x18070ac0f: shr r9, cl
    r9 = t163;

    // 0x18070ac12: xor r9, r8
    r9 = t164;

    // 0x18070ac15: imul r9, rsi
    r9 = t165;

    // 0x18070ac19: xor rdi, r9
    rdi = t166;

    // 0x18070ac1c: mov r11, r9
    r11 = v8010;

    // 0x18070ac29: xor rsi, rdi
    rsi = t167;

    // 0x18070ac36: mov r9, rax
    r9 = v7888;

    // 0x18070ac3d: xor r9, r8
    r9 = t168;

    // 0x18070ac40: imul r9, r8
    r9 = t169;

    // 0x18070ac44: mov rcx, r9
    rcx = v8054;

    // 0x18070ac47: shr rcx, 0x3c
    rcx = t170;

    // 0x18070ac4b: mov rdi, r9
    rdi = v8054;

    // 0x18070ac4e: shr rdi, 0x20
    rdi = t171;

    // 0x18070ac52: shr rdi, cl
    rdi = t172;

    // 0x18070ac55: xor rdi, r9
    rdi = t173;

    // 0x18070ac58: imul rdi, r8
    rdi = t174;

    // 0x18070ac5c: mov r10, r11
    r10 = v8021;

    // 0x18070ac66: xor rdi, r11
    rdi = t175;

    // 0x18070ac73: xor rax, r8
    rax = t176;

    // 0x18070ac76: imul rax, r8
    rax = t177;

    // 0x18070ac7a: mov rcx, rax
    rcx = v8123;

    // 0x18070ac7d: shr rcx, 0x3c
    rcx = t178;

    // 0x18070ac81: mov r11, rax
    r11 = v8123;

    // 0x18070ac84: shr r11, 0x20
    r11 = t179;

    // 0x18070ac88: shr r11, cl
    r11 = t180;

    // 0x18070ac95: xor rcx, rdi
    rcx = t181;

    // 0x18070ac98: or rcx, rsi
    rcx = t182;

    // 0x18070ac9b: xor r11, rax
    r11 = t183;

    // 0x18070ac9e: imul r11, r8
    r11 = t184;

    // 0x18070aca2: xor r11, r10
    r11 = t185;

    // 0x18070acaf: xor rsi, r11
    rsi = t186;

    // 0x18070acb2: mov r9, rbx
    r9 = v7392;

    // 0x18070acc6: or rsi, rcx
    rsi = t187;

    // 0x18070acce: sete al
    rax = t188;

    // 0x18070acdb: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7396;

    // 0x18070ace9: mov r8, rax
    r8 = v8237;

    // 0x18070acec: or r8, rsi
    r8 = v8266;

    // 0x18070ad06: or rax, rsi
    rax = v8321;

    // 0x18070ad09: or rax, r15
    rax = v8323;

    // 0x18070ad0c: or rax, r8
    rax = v8330;

    // 0x18070ad20: or rax, rcx
    rax = v8337;

    // 0x18070ad2d: imul rcx, rax
    rcx = v8375;

    // 0x18070ad3e: imul rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x18070ad4e: mov rax, qword ptr [r12]
    rax = v6798;

    // 0x18070ad56: mov rax, qword ptr [r12 + 0x38]
    rax = v6824;

    // 0x18070ad62: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18070ad6b: mov rax, qword ptr [r12 + 0x78]
    rax = v6837;

    // 0x18070ad77: mov rax, r12
    rax = v6796;

    // 0x18070ad81: mov rcx, qword ptr [r12 + 0x80]
    rcx = v6753;

    // 0x18070ad90: mov r12, qword ptr [r12 + 0x120]
    r12 = v2058;

    // 0x18070ad98: mov rcx, qword ptr [rax + 0x178]
    rcx = v6997;

    // 0x18070ada6: mov rax, qword ptr [rax + 0x198]
    rax = v7124;

    // 0x18070adb4: mov rax, qword ptr [rbp - 0x38]
    rax = v7377;

    // 0x18070adb8: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7435;

    // 0x18070adbc: add rax, rcx
    rax = v8512;

    // 0x18070adcd: mov rsi, r11
    rsi = v8524;

    // 0x18070add0: xor rsi, rax
    rsi = v8526;

    // 0x18070add7: mov rcx, rsi
    rcx = v8537;

    // 0x18070adde: mov r8, rsi
    r8 = v8537;

    // 0x18070adf2: mov rbx, r11
    rbx = v8524;

    // 0x18070adf5: xor rbx, rdi
    rbx = v8566;

    // 0x18070adfc: mov rcx, rbx
    rcx = v8577;

    // 0x18070ae03: mov rdx, rbx
    rdx = v8577;

    // 0x18070ae32: sub rax, r12
    rax = t189;

    // 0x18070ae3d: lea r14, [rax + rcx]
    r14 = t190;

    // 0x18070ae41: sub r14, rsi
    r14 = t191;

    // 0x18070ae68: mov r9, r11
    r9 = v8524;

    // 0x18070ae6b: xor r9, r8
    r9 = v8698;

    // 0x18070ae72: mov rcx, r9
    rcx = v8709;

    // 0x18070ae79: mov rdi, r9
    rdi = v8709;

    // 0x18070aeab: mov r13, r11
    r13 = v8524;

    // 0x18070aeae: xor r13, r9
    r13 = v8774;

    // 0x18070aeb5: mov rcx, r13
    rcx = v8785;

    // 0x18070aebc: mov r10, r13
    r10 = v8785;

    // 0x18070aef6: add rax, r9
    rax = t192;

    // 0x18070aef9: sub rax, rsi
    rax = t193;

    // 0x18070aefc: sub rax, rdi
    rax = v8873;

    // 0x18070aeff: add rsi, r12
    rsi = t194;

    // 0x18070af02: add rsi, rdi
    rsi = v8889;

    // 0x18070af05: mov rbx, qword ptr [rbp - 0x98]
    rbx = v7483;

    // 0x18070af10: add rsi, rax
    rsi = v8897;

    // 0x18070af21: sub rsi, r11
    rsi = v8921;

    // 0x18070af26: or rcx, r8
    rcx = v8765;

    // 0x18070af37: add rsi, r11
    rsi = v8524;

    // 0x18070af3e: sub rax, rsi
    rax = v8977;

    // 0x18070af41: mov r10, qword ptr [rbp - 0x18]
    r10 = v7396;

    // 0x18070af49: mov rdi, r9
    rdi = v8863;

    // 0x18070af4c: sub rdi, rsi
    rdi = v8993;

    // 0x18070af4f: sub rdi, rax
    rdi = v8995;

    // 0x18070af52: mov rcx, rax
    rcx = v8989;

    // 0x18070af59: mov r8, rdi
    r8 = v9013;

    // 0x18070af5c: mov rax, qword ptr [rbp - 0x38]
    rax = v7377;

    // 0x18070af60: sub rax, rsi
    rax = v9019;

    // 0x18070af63: add rax, qword ptr [rbp - 0x10]
    rax = v9021;

    // 0x18070af67: sub rax, rcx
    rax = v9029;

    // 0x18070af6e: add rdi, r8
    rdi = v9017;

    // 0x18070af71: sub rax, r8
    rax = v9037;

    // 0x18070af7e: xor r11, r8
    r11 = v9063;

    // 0x18070af85: mov rcx, r11
    rcx = v9072;

    // 0x18070af8c: mov r9, r11
    r9 = v9072;

    // 0x18070afbd: imul rcx, r15
    rcx = v9138;

    // 0x18070afcb: mov rax, rdx
    rax = v9150;

    // 0x18070afd5: add rax, rcx
    rax = v9146;

    // 0x18070afe2: mov r8, qword ptr [rbp - 0x20]
    r8 = v7532;

    // 0x18070afe6: xor r8, rdi
    r8 = t195;

    // 0x18070afe9: imul r8, rdi
    r8 = t196;

    // 0x18070afed: mov rcx, r8
    rcx = v9185;

    // 0x18070aff0: shr rcx, 0x3c
    rcx = t197;

    // 0x18070aff4: mov r9, r8
    r9 = v9185;

    // 0x18070aff7: shr r9, 0x20
    r9 = t198;

    // 0x18070affb: shr r9, cl
    r9 = t199;

    // 0x18070affe: xor r9, r8
    r9 = t200;

    // 0x18070b001: imul r9, rdi
    r9 = t201;

    // 0x18070b005: xor r9, qword ptr [rbp - 0x30]
    r9 = t202;

    // 0x18070b016: mov r12, qword ptr [rbp - 0x40]
    r12 = v8308;

    // 0x18070b01e: sub r9, rax
    r9 = t203;

    // 0x18070b021: sub r9, r8
    r9 = v9248;

    // 0x18070b02e: mov r11, qword ptr [rbp - 0x28]
    r11 = v7888;

    // 0x18070b032: xor r11, r10
    r11 = t204;

    // 0x18070b035: imul r11, r10
    r11 = t205;

    // 0x18070b039: mov rcx, r11
    rcx = v9275;

    // 0x18070b03c: shr rcx, 0x3c
    rcx = t206;

    // 0x18070b040: mov rdi, r11
    rdi = v9275;

    // 0x18070b043: shr rdi, 0x20
    rdi = t207;

    // 0x18070b047: shr rdi, cl
    rdi = t208;

    // 0x18070b054: add rcx, r9
    rcx = t209;

    // 0x18070b057: xor rdi, r11
    rdi = t210;

    // 0x18070b05a: imul rdi, r10
    rdi = t211;

    // 0x18070b05e: xor rdi, qword ptr [rbp - 0xa8]
    rdi = t212;

    // 0x18070b069: mov r13, qword ptr [rbp - 0x48]
    r13 = v7932;

    // 0x18070b071: mov r9, rdi
    r9 = v9325;

    // 0x18070b074: sub r9, rax
    r9 = t213;

    // 0x18070b077: sub r9, r8
    r9 = v9351;

    // 0x18070b07a: add r8, rcx
    r8 = v9345;

    // 0x18070b07d: sub r9, rcx
    r9 = v9359;

    // 0x18070b080: lea rcx, [rax + r8]
    rcx = v9166;

    // 0x18070b087: mov r15, qword ptr [rbp - 0x50]
    r15 = v8266;

    // 0x18070b08f: sub r9, rdx
    r9 = v9375;

    // 0x18070b09c: add r10, r9
    r10 = t214;

    // 0x18070b09f: mov r11, qword ptr [rbp - 0x58]
    r11 = v8237;

    // 0x18070b0a7: add rcx, rdx
    rcx = v9383;

    // 0x18070b0aa: add rcx, r10
    rcx = v9423;

    // 0x18070b0be: add rax, r8
    rax = v9449;

    // 0x18070b0c1: add rax, rdx
    rax = v9457;

    // 0x18070b0c4: add rax, r10
    rax = v9465;

    // 0x18070b0d4: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v8355;

    // 0x18070b0df: add rdx, r9
    rdx = v9483;

    // 0x18070b0f0: mov r14, qword ptr [rbp - 0x90]
    r14 = v7392;

    // 0x18070b0fa: mov rax, qword ptr [rbp - 0xb0]
    rax = v8419;

    // 0x18070b101: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8484;

    // 0x18070b105: sub rax, rcx
    rax = t215;

    // 0x18070b108: sub rax, r9
    rax = t216;

    // 0x18070b115: add r8, rax
    r8 = t217;

    // 0x18070b118: mov rdx, r12
    rdx = v9242;

    // 0x18070b11b: or rdx, qword ptr [rbp - 0x18]
    rdx = v7396;

    // 0x18070b11f: mov r10, rdx
    r10 = v9559;

    // 0x18070b122: or r10, r15
    r10 = v9393;

    // 0x18070b125: mov rbx, r13
    rbx = v9343;

    // 0x18070b128: mov rax, r13
    rax = v9343;

    // 0x18070b12b: or rbx, r11
    rbx = v9417;

    // 0x18070b12e: mov r12, r11
    r12 = v9417;

    // 0x18070b131: or rbx, r10
    rbx = v9568;

    // 0x18070b134: mov r10, rbx
    r10 = v9588;

    // 0x18070b137: mov r13, rbx
    r13 = v9588;

    // 0x18070b13e: mov r11, qword ptr [rbp - 0x78]
    r11 = v8947;

    // 0x18070b142: or r10, r11
    r10 = v9610;

    // 0x18070b145: imul r10, r8
    r10 = v9549;

    // 0x18070b149: add r9, rcx
    r9 = t218;

    // 0x18070b156: add r8, r9
    r8 = t219;

    // 0x18070b159: add r8, r10
    r8 = t220;

    // 0x18070b15c: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v8445;

    // 0x18070b163: sub rbx, rsi
    rbx = v9649;

    // 0x18070b16a: add rbx, rsi
    rbx = v8969;

    // 0x18070b17e: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8471;

    // 0x18070b185: sub rcx, rsi
    rcx = t221;

    // 0x18070b192: add rcx, r9
    rcx = t222;

    // 0x18070b195: or rdx, rax
    rdx = v9577;

    // 0x18070b198: or rdx, r11
    rdx = v9610;

    // 0x18070b19b: mov r13, r11
    r13 = v9610;

    // 0x18070b19e: imul rdx, rcx
    rdx = v9700;

    // 0x18070b1a2: mov r10, qword ptr [rbp - 0x10]
    r10 = v9105;

    // 0x18070b1a9: sub r10, rdx
    r10 = t223;

    // 0x18070b1ac: add r10, r9
    r10 = t224;

    // 0x18070b1b3: mov r9, r12
    r9 = v9586;

    // 0x18070b1b6: or r9, rdi
    r9 = v9491;

    // 0x18070b1b9: mov r15, rdi
    r15 = v9491;

    // 0x18070b1bc: sub rcx, rdx
    rcx = t225;

    // 0x18070b1bf: sub rcx, r10
    rcx = v9769;

    // 0x18070b1c6: add rdx, rsi
    rdx = t226;

    // 0x18070b1c9: add rdx, r10
    rdx = v9789;

    // 0x18070b1d6: add rsi, rdx
    rsi = t227;

    // 0x18070b1d9: add rsi, rcx
    rsi = v9807;

    // 0x18070b1dc: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v7866;

    // 0x18070b1e3: or rcx, qword ptr [rbp - 0x100]
    rcx = t228;

    // 0x18070b1ed: mov rax, r14
    rax = v9518;

    // 0x18070b1f2: mov r11, qword ptr [rbp - 0x38]
    r11 = v7377;

    // 0x18070b1f6: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v8499;

    // 0x18070b1fd: sub r11, rdi
    r11 = t229;

    // 0x18070b207: or rcx, qword ptr [rbp - 0x108]
    rcx = t230;

    // 0x18070b20e: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v6796;

    // 0x18070b215: mov r9, qword ptr [rbp - 0x20]
    r9 = v9497;

    // 0x18070b22b: setne sil
    rsi = t231;

    // 0x18070b239: imul r10, r13
    r10 = v9916;

    // 0x18070b250: mov r12, qword ptr [rbp - 0x48]
    r12 = v7932;

    // 0x18070b254: or r12, qword ptr [rbp - 0x40]
    r12 = v8308;

    // 0x18070b258: sub r10, r9
    r10 = v9918;

    // 0x18070b26c: or sil, r14b
    rsi = t232;

    // 0x18070b26f: and sil, dl
    rsi = t233;

    // 0x18070b272: sub r10, rbx
    r10 = v9939;

    // 0x18070b278: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v8281;

    // 0x18070b283: or rdx, r15
    rdx = v9767;

    // 0x18070b286: movzx esi, sil
    rsi = t234;

    // 0x18070b28a: or rdx, rsi
    rdx = v10006;

    // 0x18070b28d: imul rdx, r11
    rdx = t235;

    // 0x18070b291: add rdx, rdi
    rdx = t236;

    // 0x18070b29b: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v8391;

    // 0x18070b2a9: mov rdx, qword ptr [rbp - 0x110]
    rdx = v7379;

    // 0x18070b2b0: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9105;

    // 0x18070b2b4: sub rdx, rsi
    rdx = v10051;

    // 0x18070b2bc: add rdx, rsi
    rdx = v10053;

    // 0x18070b2c6: mov rdi, rax
    rdi = v9834;

    // 0x18070b2cd: mov r12, qword ptr [rbp - 0xe0]
    r12 = v8486;

    // 0x18070b2d4: mov rdx, r12
    rdx = v10103;

    // 0x18070b2d7: and rdx, 0xffffffffffffff00
    rdx = t237;

    // 0x18070b2e1: or rax, rdx
    rax = t238;

    // 0x18070b2ee: imul rsi, rax
    rsi = t239;

    // 0x18070b2fc: imul r11, rax
    r11 = t240;

    // 0x18070b300: mov rax, r12
    rax = v10103;

    // 0x18070b303: add rax, r11
    rax = t241;

    // 0x18070b306: imul rax, qword ptr [rbp - 0xf8]
    rax = v10137;

    // 0x18070b30e: mov r12, rax
    r12 = v10145;

    // 0x18070b311: mov rax, rdi
    rax = v10086;

    // 0x18070b31b: or rax, rdx
    rax = t242;

    // 0x18070b328: imul rdx, rax
    rdx = t243;

    // 0x18070b32c: add rdx, r11
    rdx = t244;

    // 0x18070b32f: add rsi, r12
    rsi = t245;

    // 0x18070b332: sub rdx, r12
    rdx = t246;

    // 0x18070b339: add rdx, rsi
    rdx = v10191;

    // 0x18070b34d: mov rsi, qword ptr [rbp - 0x50]
    rsi = v8266;

    // 0x18070b36d: add rsi, rdx
    rsi = v10244;

    // 0x18070b370: add rsi, qword ptr [rbp - 0x28]
    rsi = t247;

    // 0x18070b379: sub rdx, rsi
    rdx = v10240;

    // 0x18070b386: add rdi, rdx
    rdi = v10274;

    // 0x18070b389: add rax, qword ptr [rbp - 0x60]
    rax = v8406;

    // 0x18070b38d: add rax, rsi
    rax = v10284;

    // 0x18070b3a1: add rdx, rdi
    rdx = v10302;

    // 0x18070b3b5: imul rax, r13
    rax = v10333;

    // 0x18070b3b9: sub r10, r8
    r10 = v9975;

    // 0x18070b3d1: add rax, r9
    rax = v10361;

    // 0x18070b3d4: add rax, rbx
    rax = v10369;

    // 0x18070b3d7: add rax, r8
    rax = v10377;

    // 0x18070b3da: add rax, rdx
    rax = v10385;

    // 0x18070b3ee: mov r12, rcx
    r12 = v9866;

    // 0x18070b3f8: pop rbp
    rbp = v7350;

    // 0x1803faabd: mov rsp, r12
    rsp = v10419;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6811;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9641;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9663;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9815;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v10019;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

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
    rax = v10067;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v10211;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803faacd: call qword ptr [rax + 0x70]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t248;
    *(uint8_t*)0x7fff001fee4e = t249;
    *(uint8_t*)0x7fff001fee4d = t250;
    *(uint8_t*)0x7fff001fee4c = t251;
    *(uint8_t*)0x7fff001fee4b = t252;
    *(uint8_t*)0x7fff001fee4a = t253;
    *(uint8_t*)0x7fff001fee49 = t254;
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
    *(uint8_t*)0x7fff001fee7f = t255;
    *(uint8_t*)0x7fff001fee7e = t256;
    *(uint8_t*)0x7fff001fee7d = t257;
    *(uint8_t*)0x7fff001fee7c = t258;
    *(uint8_t*)0x7fff001fee7b = t259;
    *(uint8_t*)0x7fff001fee7a = t260;
    *(uint8_t*)0x7fff001fee79 = t261;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t262;
    *(uint8_t*)0x7fff001fee26 = t263;
    *(uint8_t*)0x7fff001fee25 = t264;
    *(uint8_t*)0x7fff001fee24 = t265;
    *(uint8_t*)0x7fff001fee23 = t266;
    *(uint8_t*)0x7fff001fee22 = t267;
    *(uint8_t*)0x7fff001fee21 = t268;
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
    *(uint8_t*)0x7fff001feebf = t269;
    *(uint8_t*)0x7fff001feebe = t270;
    *(uint8_t*)0x7fff001feebd = t271;
    *(uint8_t*)0x7fff001feebc = t272;
    *(uint8_t*)0x7fff001feebb = t273;
    *(uint8_t*)0x7fff001feeba = t274;
    *(uint8_t*)0x7fff001feeb9 = t275;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t276;
    *(uint8_t*)0x7fff001feec6 = t277;
    *(uint8_t*)0x7fff001feec5 = t278;
    *(uint8_t*)0x7fff001feec4 = t279;
    *(uint8_t*)0x7fff001feec3 = t280;
    *(uint8_t*)0x7fff001feec2 = t281;
    *(uint8_t*)0x7fff001feec1 = t282;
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
    *(uint8_t*)0x7fff001feee7 = t283;
    *(uint8_t*)0x7fff001feee6 = t284;
    *(uint8_t*)0x7fff001feee5 = t285;
    *(uint8_t*)0x7fff001feee4 = t286;
    *(uint8_t*)0x7fff001feee3 = t287;
    *(uint8_t*)0x7fff001feee2 = t288;
    *(uint8_t*)0x7fff001feee1 = t289;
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
    *(uint8_t*)0x7fff001feeff = t290;
    *(uint8_t*)0x7fff001feefe = t291;
    *(uint8_t*)0x7fff001feefd = t292;
    *(uint8_t*)0x7fff001feefc = t293;
    *(uint8_t*)0x7fff001feefb = t294;
    *(uint8_t*)0x7fff001feefa = t295;
    *(uint8_t*)0x7fff001feef9 = t296;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t297;
    *(uint8_t*)0x7fff001fef0e = t298;
    *(uint8_t*)0x7fff001fef0d = t299;
    *(uint8_t*)0x7fff001fef0c = t300;
    *(uint8_t*)0x7fff001fef0b = t301;
    *(uint8_t*)0x7fff001fef0a = t302;
    *(uint8_t*)0x7fff001fef09 = t303;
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
    *(uint8_t*)0x7fff001fef37 = t304;
    *(uint8_t*)0x7fff001fef36 = t305;
    *(uint8_t*)0x7fff001fef35 = t306;
    *(uint8_t*)0x7fff001fef34 = t307;
    *(uint8_t*)0x7fff001fef33 = t308;
    *(uint8_t*)0x7fff001fef32 = t309;
    *(uint8_t*)0x7fff001fef31 = t310;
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
    *(uint8_t*)0x7fff001fef67 = t311;
    *(uint8_t*)0x7fff001fef66 = t312;
    *(uint8_t*)0x7fff001fef65 = t313;
    *(uint8_t*)0x7fff001fef64 = t314;
    *(uint8_t*)0x7fff001fef63 = t315;
    *(uint8_t*)0x7fff001fef62 = t316;
    *(uint8_t*)0x7fff001fef61 = t317;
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
    *(uint8_t*)0x7fff001fef7f = t318;
    *(uint8_t*)0x7fff001fef7e = t319;
    *(uint8_t*)0x7fff001fef7d = t320;
    *(uint8_t*)0x7fff001fef7c = t321;
    *(uint8_t*)0x7fff001fef7b = t322;
    *(uint8_t*)0x7fff001fef7a = t323;
    *(uint8_t*)0x7fff001fef79 = t324;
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
    *(uint8_t*)0x7fff001fefbf = t325;
    *(uint8_t*)0x7fff001fefbe = t326;
    *(uint8_t*)0x7fff001fefbd = t327;
    *(uint8_t*)0x7fff001fefbc = t328;
    *(uint8_t*)0x7fff001fefbb = t329;
    *(uint8_t*)0x7fff001fefba = t330;
    *(uint8_t*)0x7fff001fefb9 = t331;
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

    // 0x180407a93: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1812479a3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1812479b4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180e13898: push rbp
    *(uint8_t*)0x7fff001fee37 = t325;
    *(uint8_t*)0x7fff001fee36 = t326;
    *(uint8_t*)0x7fff001fee35 = t327;
    *(uint8_t*)0x7fff001fee34 = t328;
    *(uint8_t*)0x7fff001fee33 = t329;
    *(uint8_t*)0x7fff001fee32 = t330;
    *(uint8_t*)0x7fff001fee31 = t331;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180e138ca: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xe4e9c85de568c205;

    // 0x180e138cd: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x180e138dd: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xe4e9c85de568c206;

    // 0x180e138e3: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2836;

    // 0x180e138fb: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xfb9a3cb1fd6d6ce2;

    // 0x180e13902: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2868;

    // 0x180e13910: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xfb9a3cb1fd6d6ce1;

    // 0x180e13945: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t332;
    *(uint8_t*)0x7fff001fee06 = t333;
    *(uint8_t*)0x7fff001fee05 = t334;
    *(uint8_t*)0x7fff001fee04 = t335;
    *(uint8_t*)0x7fff001fee03 = t336;
    *(uint8_t*)0x7fff001fee02 = t337;
    *(uint8_t*)0x7fff001fee01 = t338;
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x180e139fd: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v3156;

    // 0x180e13a11: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3176;

    // 0x180e13a57: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x619af09ebd9bbb6b;

    // 0x180e13a77: mov qword ptr [rbp - 0xf8], r9
    *(uint64_t*)0x7fff001fed38 = v3285;

    // 0x180e13a87: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v3313;

    // 0x180e13a92: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3332;

    // 0x180e13a9e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t339;
    *(uint8_t*)0x7fff001fee16 = t340;
    *(uint8_t*)0x7fff001fee15 = t341;
    *(uint8_t*)0x7fff001fee14 = t342;
    *(uint8_t*)0x7fff001fee13 = t343;
    *(uint8_t*)0x7fff001fee12 = t344;
    *(uint8_t*)0x7fff001fee11 = t345;
    *(uint64_t*)0x7fff001fee10 = v3345;

    // 0x180e13aa7: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t346;
    *(uint8_t*)0x7fff001fedfe = t347;
    *(uint8_t*)0x7fff001fedfd = t348;
    *(uint8_t*)0x7fff001fedfc = t349;
    *(uint8_t*)0x7fff001fedfb = t350;
    *(uint8_t*)0x7fff001fedfa = t351;
    *(uint8_t*)0x7fff001fedf9 = t352;
    *(uint64_t*)0x7fff001fedf8 = v3358;

    // 0x180e13ab0: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t353;
    *(uint8_t*)0x7fff001fedee = t354;
    *(uint8_t*)0x7fff001feded = t355;
    *(uint8_t*)0x7fff001fedec = t356;
    *(uint8_t*)0x7fff001fedeb = t357;
    *(uint8_t*)0x7fff001fedea = t358;
    *(uint8_t*)0x7fff001fede9 = t359;
    *(uint64_t*)0x7fff001fede8 = v3371;

    // 0x180e13abc: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t360;
    *(uint8_t*)0x7fff001fed36 = t361;
    *(uint8_t*)0x7fff001fed35 = t362;
    *(uint8_t*)0x7fff001fed34 = t363;
    *(uint8_t*)0x7fff001fed33 = t364;
    *(uint8_t*)0x7fff001fed32 = t365;
    *(uint8_t*)0x7fff001fed31 = t366;
    *(uint64_t*)0x7fff001fed30 = v3384;

    // 0x180e13ad3: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t367;
    *(uint8_t*)0x7fff001fedbe = t368;
    *(uint8_t*)0x7fff001fedbd = t369;
    *(uint8_t*)0x7fff001fedbc = t370;
    *(uint8_t*)0x7fff001fedbb = t371;
    *(uint8_t*)0x7fff001fedba = t372;
    *(uint8_t*)0x7fff001fedb9 = t373;
    *(uint64_t*)0x7fff001fedb8 = v3399;

    // 0x180e13adf: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t374;
    *(uint8_t*)0x7fff001fed2e = t375;
    *(uint8_t*)0x7fff001fed2d = t376;
    *(uint8_t*)0x7fff001fed2c = t377;
    *(uint8_t*)0x7fff001fed2b = t378;
    *(uint8_t*)0x7fff001fed2a = t379;
    *(uint8_t*)0x7fff001fed29 = t380;
    *(uint64_t*)0x7fff001fed28 = v3412;

    // 0x180e13af0: mov qword ptr [rcx + rdi], r13
    *(uint8_t*)0x7fff001fed17 = 0x3;
    *(uint8_t*)0x7fff001fed16 = 0x8b;
    *(uint8_t*)0x7fff001fed15 = 0xb2;
    *(uint8_t*)0x7fff001fed14 = 0x21;
    *(uint8_t*)0x7fff001fed13 = 0xdc;
    *(uint8_t*)0x7fff001fed12 = 0x68;
    *(uint8_t*)0x7fff001fed11 = 0xdf;
    *(uint64_t*)0x7fff001fed10 = v3184;

    // 0x180e13afe: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v2794;

    // 0x180e13b25: mov qword ptr [rbp - 0xf0], r10
    *(uint64_t*)0x7fff001fed40 = v3397;

    // 0x180e13b60: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v3560;

    // 0x180e13b91: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3630;

    // 0x180e13bb3: mov qword ptr [rbp - 0xe0], r15
    *(uint64_t*)0x7fff001fed50 = v3679;

    // 0x180e13bf2: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v3759;

    // 0x180e13c5b: mov qword ptr [rbp - 0xd8], r15
    *(uint64_t*)0x7fff001fed58 = v3885;

    // 0x180e13c83: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x180e13c91: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v3785;

    // 0x180e13cca: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x180e13d11: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa217fe87d72f0737;

    // 0x180e13d18: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180e13d43: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v4153;

    // 0x180e13e29: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4427;

    // 0x180e13e34: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v4444;

    // 0x180e13e7d: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v4531;

    // 0x180e13e91: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4555;

    // 0x180e13ec4: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v4624;

    // 0x180e13f21: mov qword ptr [rbp - 0xb8], r12
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x180e13fb4: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4895;

    // 0x180e13fe5: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4951;

    // 0x180e14001: mov qword ptr [rbp - 0xb0], r13
    *(uint64_t*)0x7fff001fed80 = v4672;

    // 0x180e14039: cmp r12, rax
    *(bytes<0>*)<sym> = 0x45e5b014be6b9111;

    // 0x180e140b5: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v5235;

    // 0x180e14106: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t381;
    *(uint8_t*)0x7fff001fedf6 = t382;
    *(uint8_t*)0x7fff001fedf5 = t383;
    *(uint8_t*)0x7fff001fedf4 = t384;
    *(uint8_t*)0x7fff001fedf3 = t385;
    *(uint8_t*)0x7fff001fedf2 = t386;
    *(uint8_t*)0x7fff001fedf1 = t387;
    *(uint64_t*)0x7fff001fedf0 = v5338;

    // 0x180e1411c: mov eax, edx
    *(bytes<0>*)<sym> = t388;

    // 0x180e1412f: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5401;

    // 0x180e14182: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v5323;

    // 0x180e1418c: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t389;
    *(uint8_t*)0x7fff001fedfe = t390;
    *(uint8_t*)0x7fff001fedfd = t391;
    *(uint8_t*)0x7fff001fedfc = t392;
    *(uint8_t*)0x7fff001fedfb = t393;
    *(uint8_t*)0x7fff001fedfa = t394;
    *(uint8_t*)0x7fff001fedf9 = t395;
    *(uint64_t*)0x7fff001fedf8 = v5537;

    // 0x180e1426c: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t396;
    *(uint8_t*)0x7fff001fedde = t397;
    *(uint8_t*)0x7fff001feddd = t398;
    *(uint8_t*)0x7fff001feddc = t399;
    *(uint8_t*)0x7fff001feddb = t400;
    *(uint8_t*)0x7fff001fedda = t401;
    *(uint8_t*)0x7fff001fedd9 = t402;
    *(uint64_t*)0x7fff001fedd8 = v5844;

    // 0x180e14291: and ecx, eax
    *(bytes<0>*)<sym> = t403;

    // 0x180e14293: add ecx, ecx
    *(bytes<0>*)<sym> = t404;

    // 0x180e14295: lea r10d, [r11 + rax]
    *(bytes<0>*)<sym> = t405;

    // 0x180e1429f: sub r10d, ecx
    *(bytes<0>*)<sym> = t406;

    // 0x180e142b0: and ecx, edx
    *(bytes<0>*)<sym> = t407;

    // 0x180e142bb: mov edi, edx
    *(bytes<0>*)<sym> = t408;

    // 0x180e142bd: and edi, r13d
    *(bytes<0>*)<sym> = t409;

    // 0x180e142c0: and eax, r13d
    *(bytes<0>*)<sym> = t410;

    // 0x180e142c3: and r10d, r13d
    *(bytes<0>*)<sym> = t411;

    // 0x180e142d4: lea r8d, [rdx + rsi]
    *(bytes<0>*)<sym> = t412;

    // 0x180e142d8: and esi, r13d
    *(bytes<0>*)<sym> = t413;

    // 0x180e142db: cmp edi, eax
    *(bytes<0>*)<sym> = t414;

    // 0x180e142e9: cmp r10d, eax
    *(bytes<0>*)<sym> = t415;

    // 0x180e142f0: add r8d, edi
    *(bytes<0>*)<sym> = t416;

    // 0x180e142f3: mov r12d, edi
    *(bytes<0>*)<sym> = t417;

    // 0x180e142f9: sub r8d, ecx
    *(bytes<0>*)<sym> = t418;

    // 0x180e142fc: sub r8d, r9d
    *(bytes<0>*)<sym> = t419;

    // 0x180e1431a: and edi, eax
    *(bytes<0>*)<sym> = t420;

    // 0x180e1431c: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t421;
    *(uint8_t*)0x7fff001fee26 = t422;
    *(uint8_t*)0x7fff001fee25 = t423;
    *(uint8_t*)0x7fff001fee24 = t424;
    *(uint8_t*)0x7fff001fee23 = t425;
    *(uint8_t*)0x7fff001fee22 = t426;
    *(uint8_t*)0x7fff001fee21 = t427;
    *(uint64_t*)0x7fff001fee20 = v6103;

    // 0x180e14320: and ebx, r13d
    *(bytes<0>*)<sym> = t428;

    // 0x180e14323: and r15d, r13d
    *(bytes<0>*)<sym> = t429;

    // 0x180e14331: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v6146;

    // 0x180e14335: add eax, r8d
    *(bytes<0>*)<sym> = t430;

    // 0x180e14338: and r8d, r13d
    *(bytes<0>*)<sym> = t431;

    // 0x180e1433e: cmp esi, ebx
    *(bytes<0>*)<sym> = t432;

    // 0x180e14344: mov dword ptr [rbp - 0x30], r12d
    *(uint32_t*)0x7fff001fee00 = v6043;

    // 0x180e14348: add edx, r12d
    *(bytes<0>*)<sym> = t433;

    // 0x180e1434d: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t434;

    // 0x180e14357: mov esi, edi
    *(bytes<0>*)<sym> = t435;

    // 0x180e14359: and esi, r12d
    *(bytes<0>*)<sym> = t436;

    // 0x180e1435c: or esi, r14d
    *(bytes<0>*)<sym> = t437;

    // 0x180e14362: cmp r15d, ebx
    *(bytes<0>*)<sym> = t438;

    // 0x180e14369: mov dword ptr [rbp - 0x20], r9d
    *(uint32_t*)0x7fff001fee10 = t439;

    // 0x180e1436d: add ecx, r9d
    *(bytes<0>*)<sym> = t440;

    // 0x180e14370: neg ecx
    *(bytes<0>*)<sym> = t441;

    // 0x180e14374: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t442;

    // 0x180e1438a: mov r10d, ebx
    *(bytes<0>*)<sym> = t443;

    // 0x180e1438d: and r10d, r9d
    *(bytes<0>*)<sym> = t444;

    // 0x180e14390: or r10d, r12d
    *(bytes<0>*)<sym> = t445;

    // 0x180e14393: add eax, esi
    *(bytes<0>*)<sym> = t446;

    // 0x180e14398: and r15d, r13d
    *(bytes<0>*)<sym> = t447;

    // 0x180e1439b: sub eax, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t448;

    // 0x180e1439e: sub eax, r10d
    *(bytes<0>*)<sym> = t449;

    // 0x180e143a1: and r13d, eax
    *(bytes<0>*)<sym> = t450;

    // 0x180e143bd: xor eax, r9d
    *(bytes<0>*)<sym> = t451;

    // 0x180e143c8: and edx, r11d
    *(bytes<0>*)<sym> = t452;

    // 0x180e143cb: xor edx, eax
    *(bytes<0>*)<sym> = t453;

    // 0x180e143d0: cmp r8d, r15d
    *(bytes<0>*)<sym> = t454;

    // 0x180e143dd: add esi, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t455;

    // 0x180e143e0: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t456;

    // 0x180e143f1: cmp r13d, r15d
    *(bytes<0>*)<sym> = t457;

    // 0x180e14410: add r10d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t458;

    // 0x180e14414: neg r10d
    *(bytes<0>*)<sym> = t459;

    // 0x180e14417: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = t460;

    // 0x180e1442b: movzx edx, sil
    *(bytes<0>*)<sym> = t461;
    *(bytes<0>*)<sym> = t462;

    // 0x180e144e1: mov qword ptr [r12], r10
    *(uint64_t*)0x7fff001fee40 = v6798;

    // 0x180e144e9: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t463;
    *(uint8_t*)0x7fff001fee4e = t464;
    *(uint8_t*)0x7fff001fee4d = t465;
    *(uint8_t*)0x7fff001fee4c = t466;
    *(uint8_t*)0x7fff001fee4b = t467;
    *(uint8_t*)0x7fff001fee4a = t468;
    *(uint8_t*)0x7fff001fee49 = t469;
    *(uint64_t*)0x7fff001fee48 = v6811;

    // 0x180e144f2: mov qword ptr [r12 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t470;
    *(uint8_t*)0x7fff001fee7e = t471;
    *(uint8_t*)0x7fff001fee7d = t472;
    *(uint8_t*)0x7fff001fee7c = t473;
    *(uint8_t*)0x7fff001fee7b = t474;
    *(uint8_t*)0x7fff001fee7a = t475;
    *(uint8_t*)0x7fff001fee79 = t476;
    *(uint64_t*)0x7fff001fee78 = v6824;

    // 0x180e144fb: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t477;
    *(uint8_t*)0x7fff001feebe = t478;
    *(uint8_t*)0x7fff001feebd = t479;
    *(uint8_t*)0x7fff001feebc = t480;
    *(uint8_t*)0x7fff001feebb = t481;
    *(uint8_t*)0x7fff001feeba = t482;
    *(uint8_t*)0x7fff001feeb9 = t483;
    *(uint64_t*)0x7fff001feeb8 = v6837;

    // 0x180e14500: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t484;
    *(uint8_t*)0x7fff001feec6 = t485;
    *(uint8_t*)0x7fff001feec5 = t486;
    *(uint8_t*)0x7fff001feec4 = t487;
    *(uint8_t*)0x7fff001feec3 = t488;
    *(uint8_t*)0x7fff001feec2 = t489;
    *(uint8_t*)0x7fff001feec1 = t490;
    *(uint64_t*)0x7fff001feec0 = v6753;

    // 0x180e1452a: mov qword ptr [r12 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v6908;

    // 0x180e1457b: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t491;
    *(uint8_t*)0x7fff001fefbe = t492;
    *(uint8_t*)0x7fff001fefbd = t493;
    *(uint8_t*)0x7fff001fefbc = t494;
    *(uint8_t*)0x7fff001fefbb = t495;
    *(uint8_t*)0x7fff001fefba = t496;
    *(uint8_t*)0x7fff001fefb9 = t497;
    *(uint64_t*)0x7fff001fefb8 = v6997;

    // 0x180e145fc: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7124;

    // 0x180e14604: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x61;
    *(uint8_t*)0x7fff001fefe6 = 0xc0;
    *(uint8_t*)0x7fff001fefe5 = 0x14;
    *(uint8_t*)0x7fff001fefe4 = 0x8;
    *(uint8_t*)0x7fff001fefe3 = 0xb3;
    *(uint8_t*)0x7fff001fefe2 = 0x61;
    *(uint8_t*)0x7fff001fefe1 = 0xfa;
    *(uint64_t*)0x7fff001fefe0 = v7054;

    // 0x18070a9ee: push rbp
    *(uint8_t*)0x7fff001fee37 = t498;
    *(uint8_t*)0x7fff001fee36 = t499;
    *(uint8_t*)0x7fff001fee35 = t500;
    *(uint8_t*)0x7fff001fee34 = t501;
    *(uint8_t*)0x7fff001fee33 = t502;
    *(uint8_t*)0x7fff001fee32 = t503;
    *(uint8_t*)0x7fff001fee31 = t504;
    *(uint64_t*)0x7fff001fee30 = v7350;

    // 0x18070aa09: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v7379;

    // 0x18070aa1d: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7396;

    // 0x18070aa28: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t505;
    *(uint8_t*)0x7fff001fedfe = t506;
    *(uint8_t*)0x7fff001fedfd = t507;
    *(uint8_t*)0x7fff001fedfc = t508;
    *(uint8_t*)0x7fff001fedfb = t509;
    *(uint8_t*)0x7fff001fedfa = t510;
    *(uint8_t*)0x7fff001fedf9 = t511;
    *(uint64_t*)0x7fff001fedf8 = v7377;

    // 0x18070aa33: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7435;

    // 0x18070aa41: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xebe40cf874fdafd1;

    // 0x18070aa44: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x18070aa55: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xebe40cf874fdafd2;

    // 0x18070aa7a: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x9f07018ea1a18104;

    // 0x18070aaf7: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t512;
    *(uint8_t*)0x7fff001fee16 = t513;
    *(uint8_t*)0x7fff001fee15 = t514;
    *(uint8_t*)0x7fff001fee14 = t515;
    *(uint8_t*)0x7fff001fee13 = t516;
    *(uint8_t*)0x7fff001fee12 = t517;
    *(uint8_t*)0x7fff001fee11 = t518;
    *(uint64_t*)0x7fff001fee10 = v7532;

    // 0x18070ab23: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t519;
    *(uint8_t*)0x7fff001fed2e = t520;
    *(uint8_t*)0x7fff001fed2d = t521;
    *(uint8_t*)0x7fff001fed2c = t522;
    *(uint8_t*)0x7fff001fed2b = t523;
    *(uint8_t*)0x7fff001fed2a = t524;
    *(uint8_t*)0x7fff001fed29 = t525;
    *(uint64_t*)0x7fff001fed28 = v7696;

    // 0x18070ab34: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t526;
    *(uint8_t*)0x7fff001fee06 = t527;
    *(uint8_t*)0x7fff001fee05 = t528;
    *(uint8_t*)0x7fff001fee04 = t529;
    *(uint8_t*)0x7fff001fee03 = t530;
    *(uint8_t*)0x7fff001fee02 = t531;
    *(uint8_t*)0x7fff001fee01 = t532;
    *(uint64_t*)0x7fff001fee00 = v7619;

    // 0x18070ab45: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t533;
    *(uint8_t*)0x7fff001fed36 = t534;
    *(uint8_t*)0x7fff001fed35 = t535;
    *(uint8_t*)0x7fff001fed34 = t536;
    *(uint8_t*)0x7fff001fed33 = t537;
    *(uint8_t*)0x7fff001fed32 = t538;
    *(uint8_t*)0x7fff001fed31 = t539;
    *(uint64_t*)0x7fff001fed30 = v7745;

    // 0x18070ab4c: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7483;

    // 0x18070aba1: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t540;
    *(uint8_t*)0x7fff001fed4e = t541;
    *(uint8_t*)0x7fff001fed4d = t542;
    *(uint8_t*)0x7fff001fed4c = t543;
    *(uint8_t*)0x7fff001fed4b = t544;
    *(uint8_t*)0x7fff001fed4a = t545;
    *(uint8_t*)0x7fff001fed49 = t546;
    *(uint64_t*)0x7fff001fed48 = v7866;

    // 0x18070abe2: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7932;

    // 0x18070ac39: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t547;
    *(uint8_t*)0x7fff001fee0e = t548;
    *(uint8_t*)0x7fff001fee0d = t549;
    *(uint8_t*)0x7fff001fee0c = t550;
    *(uint8_t*)0x7fff001fee0b = t551;
    *(uint8_t*)0x7fff001fee0a = t552;
    *(uint8_t*)0x7fff001fee09 = t553;
    *(uint64_t*)0x7fff001fee08 = v7888;

    // 0x18070ac5f: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t554;
    *(uint8_t*)0x7fff001fed8e = t555;
    *(uint8_t*)0x7fff001fed8d = t556;
    *(uint8_t*)0x7fff001fed8c = t557;
    *(uint8_t*)0x7fff001fed8b = t558;
    *(uint8_t*)0x7fff001fed8a = t559;
    *(uint8_t*)0x7fff001fed89 = t560;
    *(uint64_t*)0x7fff001fed88 = v8021;

    // 0x18070acb5: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x61;
    *(uint8_t*)0x7fff001feda6 = 0xc0;
    *(uint8_t*)0x7fff001feda5 = 0x14;
    *(uint8_t*)0x7fff001feda4 = 0x8;
    *(uint8_t*)0x7fff001feda3 = 0xb3;
    *(uint8_t*)0x7fff001feda2 = 0x61;
    *(uint8_t*)0x7fff001feda1 = 0xfa;
    *(uint64_t*)0x7fff001feda0 = v7392;

    // 0x18070acbc: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7526;

    // 0x18070acd4: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8237;

    // 0x18070ace5: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8266;

    // 0x18070acef: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8281;

    // 0x18070acff: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8308;

    // 0x18070ad0f: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v8337;

    // 0x18070ad19: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8355;

    // 0x18070ad47: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v8391;

    // 0x18070ad52: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xad;
    *(uint8_t*)0x7fff001fedd6 = 0xfc;
    *(uint8_t*)0x7fff001fedd5 = 0xde;
    *(uint8_t*)0x7fff001fedd4 = 0x30;
    *(uint8_t*)0x7fff001fedd3 = 0x97;
    *(uint8_t*)0x7fff001fedd2 = 0x89;
    *(uint8_t*)0x7fff001fedd1 = 0x80;
    *(uint64_t*)0x7fff001fedd0 = v8406;

    // 0x18070ad5b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t561;
    *(uint8_t*)0x7fff001fed86 = t562;
    *(uint8_t*)0x7fff001fed85 = t563;
    *(uint8_t*)0x7fff001fed84 = t564;
    *(uint8_t*)0x7fff001fed83 = t565;
    *(uint8_t*)0x7fff001fed82 = t566;
    *(uint8_t*)0x7fff001fed81 = t567;
    *(uint64_t*)0x7fff001fed80 = v8419;

    // 0x18070ad67: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x7f;
    *(uint8_t*)0x7fff001fedca = 0xff;
    *(uint8_t*)0x7fff001fedc9 = 0xb6;
    *(uint64_t*)0x7fff001fedc8 = v8432;

    // 0x18070ad70: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t568;
    *(uint8_t*)0x7fff001fed76 = t569;
    *(uint8_t*)0x7fff001fed75 = t570;
    *(uint8_t*)0x7fff001fed74 = t571;
    *(uint8_t*)0x7fff001fed73 = t572;
    *(uint8_t*)0x7fff001fed72 = t573;
    *(uint8_t*)0x7fff001fed71 = t574;
    *(uint64_t*)0x7fff001fed70 = v8445;

    // 0x18070ad7a: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v6796;

    // 0x18070ad89: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t575;
    *(uint8_t*)0x7fff001fed96 = t576;
    *(uint8_t*)0x7fff001fed95 = t577;
    *(uint8_t*)0x7fff001fed94 = t578;
    *(uint8_t*)0x7fff001fed93 = t579;
    *(uint8_t*)0x7fff001fed92 = t580;
    *(uint8_t*)0x7fff001fed91 = t581;
    *(uint64_t*)0x7fff001fed90 = v8471;

    // 0x18070ad9f: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t582;
    *(uint8_t*)0x7fff001fed56 = t583;
    *(uint8_t*)0x7fff001fed55 = t584;
    *(uint8_t*)0x7fff001fed54 = t585;
    *(uint8_t*)0x7fff001fed53 = t586;
    *(uint8_t*)0x7fff001fed52 = t587;
    *(uint8_t*)0x7fff001fed51 = t588;
    *(uint64_t*)0x7fff001fed50 = v8486;

    // 0x18070adad: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x1d;
    *(uint8_t*)0x7fff001fed6e = 0xb8;
    *(uint8_t*)0x7fff001fed6d = 0x5a;
    *(uint8_t*)0x7fff001fed6c = 0x57;
    *(uint8_t*)0x7fff001fed6b = 0x5;
    *(uint8_t*)0x7fff001fed6a = 0x39;
    *(uint8_t*)0x7fff001fed69 = 0xb7;
    *(uint64_t*)0x7fff001fed68 = v8499;

    // 0x18070ae35: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = t589;
    *(uint8_t*)0x7fff001fedb6 = t590;
    *(uint8_t*)0x7fff001fedb5 = t591;
    *(uint8_t*)0x7fff001fedb4 = t592;
    *(uint8_t*)0x7fff001fedb3 = t593;
    *(uint8_t*)0x7fff001fedb2 = t594;
    *(uint8_t*)0x7fff001fedb1 = t595;
    *(uint64_t*)0x7fff001fedb0 = v8484;

    // 0x18070ae54: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18070af33: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8947;

    // 0x18070afa2: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9105;

    // 0x18070b065: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t596;
    *(uint8_t*)0x7fff001fee0e = t597;
    *(uint8_t*)0x7fff001fee0d = t598;
    *(uint8_t*)0x7fff001fee0c = t599;
    *(uint8_t*)0x7fff001fee0b = t600;
    *(uint8_t*)0x7fff001fee0a = t601;
    *(uint8_t*)0x7fff001fee09 = t602;
    *(uint64_t*)0x7fff001fee08 = v9325;

    // 0x18070b0e2: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x81;
    *(uint8_t*)0x7fff001fee16 = 0x9f;
    *(uint8_t*)0x7fff001fee15 = 0x83;
    *(uint8_t*)0x7fff001fee14 = 0x5d;
    *(uint8_t*)0x7fff001fee13 = 0xc;
    *(uint8_t*)0x7fff001fee12 = 0xf9;
    *(uint8_t*)0x7fff001fee11 = 0xbc;
    *(uint64_t*)0x7fff001fee10 = v9497;

    // 0x18070b13a: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9588;

    // 0x18070b219: mov qword ptr [rcx], r9
    *(uint8_t*)0x7fff001fee47 = 0x81;
    *(uint8_t*)0x7fff001fee46 = 0x9f;
    *(uint8_t*)0x7fff001fee45 = 0x83;
    *(uint8_t*)0x7fff001fee44 = 0x5d;
    *(uint8_t*)0x7fff001fee43 = 0xc;
    *(uint8_t*)0x7fff001fee42 = 0xf9;
    *(uint8_t*)0x7fff001fee41 = 0xbc;
    *(uint64_t*)0x7fff001fee40 = v9868;

    // 0x18070b21c: mov qword ptr [rcx + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t603;
    *(uint8_t*)0x7fff001fee7e = t604;
    *(uint8_t*)0x7fff001fee7d = t605;
    *(uint8_t*)0x7fff001fee7c = t606;
    *(uint8_t*)0x7fff001fee7b = t607;
    *(uint8_t*)0x7fff001fee7a = t608;
    *(uint8_t*)0x7fff001fee79 = t609;
    *(uint64_t*)0x7fff001fee78 = v9641;

    // 0x18070b220: mov qword ptr [rcx + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v9663;

    // 0x18070b224: mov qword ptr [rcx + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t610;
    *(uint8_t*)0x7fff001feec6 = t611;
    *(uint8_t*)0x7fff001feec5 = t612;
    *(uint8_t*)0x7fff001feec4 = t613;
    *(uint8_t*)0x7fff001feec3 = t614;
    *(uint8_t*)0x7fff001feec2 = t615;
    *(uint8_t*)0x7fff001feec1 = t616;
    *(uint64_t*)0x7fff001feec0 = v9815;

    // 0x18070b286: movzx esi, sil
    *(bytes<0>*)<sym> = t617;
    *(bytes<0>*)<sym> = t618;

    // 0x18070b294: mov qword ptr [rcx + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t619;
    *(uint8_t*)0x7fff001feefe = t620;
    *(uint8_t*)0x7fff001feefd = t621;
    *(uint8_t*)0x7fff001feefc = t622;
    *(uint8_t*)0x7fff001feefb = t623;
    *(uint8_t*)0x7fff001feefa = t624;
    *(uint8_t*)0x7fff001feef9 = t625;
    *(uint64_t*)0x7fff001feef8 = v10019;

    // 0x18070b2a2: mov qword ptr [rcx + 0xc0], rdx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v10038;

    // 0x18070b2bf: mov qword ptr [rcx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10067;

    // 0x18070b33c: mov qword ptr [rcx + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t626;
    *(uint8_t*)0x7fff001fefbe = t627;
    *(uint8_t*)0x7fff001fefbd = t628;
    *(uint8_t*)0x7fff001fefbc = t629;
    *(uint8_t*)0x7fff001fefbb = t630;
    *(uint8_t*)0x7fff001fefba = t631;
    *(uint8_t*)0x7fff001fefb9 = t632;
    *(uint64_t*)0x7fff001fefb8 = v10211;

    // 0x18070b3a4: mov qword ptr [rcx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x21;
    *(uint8_t*)0x7fff001fefde = 0x1d;
    *(uint8_t*)0x7fff001fefdd = 0x35;
    *(uint8_t*)0x7fff001fefdc = 0x2b;
    *(uint8_t*)0x7fff001fefdb = 0x75;
    *(uint8_t*)0x7fff001fefda = 0x2f;
    *(uint8_t*)0x7fff001fefd9 = 0xfa;
    *(uint64_t*)0x7fff001fefd8 = v10314;

    // 0x1803faac0: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xaa;
    *(uint64_t*)0x7fff001fee38 = 0x1803faac5;

    // 0x1803faacd: call qword ptr [rax + 0x70]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xaa;
    *(uint64_t*)0x7fff001feff8 = 0x1803faad0;

    // 0x131e: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
