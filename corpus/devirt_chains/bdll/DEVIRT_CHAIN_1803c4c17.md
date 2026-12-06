# Devirtualized pseudocode — chain bdll_1803c4c17

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c4c17` |
| seed | `0x5fa3320091dc12ce` |
| insns_emulated | `4000` |
| expected_insns | `1505` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db68194f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1441 |
| raw mem_writes | 6484 |
| stmts after lifting | 3281 |
| constant-only writes before fold | 1702 |
| constant-only writes after fold  | 1702 |
| byte-stores coalesced | 182 |
| stmts killed by DCE | 1007 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.28 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x4
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681951
```

## CSE common sub-expressions

```
    t1 = (v2928 - v2805)
    t2 = (v2940 - v2811)
    t3 = (v2950 + v2942)
    t4 = (v2811 + v2805)
    t5 = (v2973 + v2969)
    t6 = (v2932 - v3205)
    t7 = (v3220 + v3212)
    t8 = (v3205 + v2981)
    t9 = (v3234 + v3230)
   t10 = (v3975 - v3977)
   t11 = (v3979 + v3966)
   t12 = (v3987 - v3997)
   t13 = (v4012 + v4004)
   t14 = (v5299 - v5292)
   t15 = (v5309 + v5301)
   t16 = (v6237 ^ v6233)
   t17 = (v6239 * v6233)
   t18 = (v6250 >> 0x3c)
   t19 = (v6259 >> 0x20)
   t20 = (v6261 >> (zext<64>(extract<7:0>(v6252)) & 0x3f))
   t21 = (v6268 ^ v6246)
   t22 = (v6283 * v6233)
   t23 = (v6296 ^ v6294)
   t24 = (v6298 * v6294)
   t25 = (v6309 >> 0x3c)
   t26 = (v6318 >> 0x20)
   t27 = (v6320 >> (zext<64>(extract<7:0>(v6311)) & 0x3f))
   t28 = (v6327 ^ v6305)
   t29 = (v6334 * v6294)
   t30 = (v6290 ^ v6341)
   t31 = (v6352 ^ v6345)
   t32 = (v6374 ^ v6372)
   t33 = (v6376 * v6372)
   t34 = (v6387 >> 0x3c)
   t35 = (v6396 >> 0x20)
   t36 = (v6398 >> (zext<64>(extract<7:0>(v6389)) & 0x3f))
   t37 = (v6405 ^ v6383)
   t38 = (v6412 * v6372)
   t39 = (v6419 ^ v6341)
   t40 = (v6432 ^ v6430)
   t41 = (v6436 * v6430)
   t42 = (v6447 >> 0x3c)
   t43 = (v6456 >> 0x20)
   t44 = (v6458 >> (zext<64>(extract<7:0>(v6449)) & 0x3f))
   t45 = (v6472 ^ v6423)
   t46 = (v6465 ^ v6443)
   t47 = (v6492 * v6430)
   t48 = (v6499 ^ v6341)
   t49 = (v6510 ^ v6503)
   t50 = (v6583 | v6354)
   t51 = (v6585 | v6519)
   t52 = concat(0x0, ((v6604 == 1) ? 0x1 : 0x0))
   t53 = (v6612 ^ v6610)
   t54 = (v6614 * v6610)
   t55 = (v6625 >> 0x3c)
   t56 = (v6634 >> 0x20)
   t57 = (v6636 >> (zext<64>(extract<7:0>(v6627)) & 0x3f))
   t58 = (v6643 ^ v6621)
   t59 = (v6683 * v6610)
   t60 = (v6690 ^ v6341)
   t61 = (v6752 + v6744)
   t62 = zext<?>(v6849)
   t63 = zext<?>(v6852)
   t64 = zext<?>(v6867)
   t65 = zext<?>(v6899)
   t66 = (v6907 >> 0x15)
   t67 = zext<?>(v6918)
   t68 = zext<?>(v6932)
   t69 = concat(0x0, (((~(v6981) & ~(v6985)) == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v7018)
   t71 = (v7031 << 0x15)
   t72 = (v6900 | v7041)
   t73 = zext<?>(v7057)
   t74 = (v6909 >> 0x2a)
   t75 = zext<?>(v7072)
   t76 = zext<?>(v7088)
   t77 = concat(0x0, ((v7124 == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v7128)
   t79 = zext<?>(v7131)
   t80 = concat(0x0, (((~(v7171) & ~(v7175)) == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v7196)
   t82 = zext<?>(v7245)
   t83 = (v7264 << 0x2a)
   t84 = (v7048 & v7281)
   t85 = (v7283 | v7274)
   t86 = zext<?>(v7307)
   t87 = (v7324 >> 0x3f)
   t88 = zext<?>(v7344)
   t89 = concat(0x1fff, (((~(v7369) & ~(v7373)) == 1) ? 0x1 : 0x0))
   t90 = concat(0x0, (((v7124 == 1) ? 0x1 : 0x0) & (((~(v6981) & ~(v6985)) == 1) ? 0x1 : 0x0)))
   t91 = concat(0x0, ((((~(v7171) & ~(v7175)) == 1) ? 0x1 : 0x0) | (((v7124 == 1) ? 0x1 : 0x0) & (((~(v6981) & ~(v6985)) == 1) ? 0x1 : 0x0))))
   t92 = concat(extract<63:8>(v7246), ((v7413 == 1) ? 0x1 : 0x0))
   t93 = concat(extract<63:8>(v7246), (((v7413 == 1) ? 0x1 : 0x0) & ((((~(v7171) & ~(v7175)) == 1) ? 0x1 : 0x0) | (((v7124 == 1) ? 0x1 : 0x0) & (((~(v6981) & ~(v6985)) == 1) ? 0x1 : 0x0)))))
   t94 = concat(extract<63:8>(v7246), ((((v7413 == 1) ? 0x1 : 0x0) & ((((~(v7171) & ~(v7175)) == 1) ? 0x1 : 0x0) | (((v7124 == 1) ? 0x1 : 0x0) & (((~(v6981) & ~(v6985)) == 1) ? 0x1 : 0x0)))) | (((~(v7369) & ~(v7373)) == 1) ? 0x1 : 0x0)))
   t95 = concat(0x0, extract<7:0>(v7326))
   t96 = concat(0x0, (extract<7:0>(v7326) ^ ((((v7413 == 1) ? 0x1 : 0x0) & ((((~(v7171) & ~(v7175)) == 1) ? 0x1 : 0x0) | (((v7124 == 1) ? 0x1 : 0x0) & (((~(v6981) & ~(v6985)) == 1) ? 0x1 : 0x0)))) | (((~(v7369) & ~(v7373)) == 1) ? 0x1 : 0x0))))
   t97 = zext<?>(v7485)
   t98 = (v7486 << 0x3f)
   t99 = ((extract<0:0>((v7290 >> 0x3f)) == 0) ? v7290 : (v7290 & (v7290 - 0x8000000000000000)))
  t100 = (v7496 | v7488)
  t101 = (v7507 ^ v7505)
  t102 = (v7509 * v7505)
  t103 = (v7520 >> 0x3c)
  t104 = (v7529 >> 0x20)
  t105 = (v7531 >> (zext<64>(extract<7:0>(v7522)) & 0x3f))
  t106 = (v7547 ^ v7545)
  t107 = (v7549 * v7545)
  t108 = (v7560 >> 0x3c)
  t109 = (v7569 >> 0x20)
  t110 = (v7571 >> (zext<64>(extract<7:0>(v7562)) & 0x3f))
  t111 = (v7538 ^ v7516)
  t112 = (v7585 * v7505)
  t113 = (v7578 ^ v7556)
  t114 = (v7596 * v7545)
  t115 = (v7603 ^ v7592)
  t116 = concat(0x0, ((v7622 == 1) ? 0x1 : 0x0))
  t117 = (v7632 ^ v7630)
  t118 = (v7634 * v7630)
  t119 = (v7645 >> 0x3c)
  t120 = (v7654 >> 0x20)
  t121 = (v7656 >> (zext<64>(extract<7:0>(v7647)) & 0x3f))
  t122 = (v7663 ^ v7641)
  t123 = (v7670 * v7630)
  t124 = (v7677 ^ v7592)
  t125 = concat(0x0, ((v7703 == 1) ? 0x1 : 0x0))
  t126 = (v7722 ^ v7720)
  t127 = (v7724 * v7720)
  t128 = (v7735 >> 0x3c)
  t129 = (v7744 >> 0x20)
  t130 = (v7746 >> (zext<64>(extract<7:0>(v7737)) & 0x3f))
  t131 = (v7753 ^ v7731)
  t132 = (v7777 * v7720)
  t133 = zext<?>(v7788)
  t134 = concat(extract<63:8>(v7789), (((v7622 == 1) ? 0x1 : 0x0) & ((v7703 == 1) ? 0x1 : 0x0)))
  t135 = concat(extract<63:8>(v7789), 0x0)
  t136 = (v7784 ^ v7592)
  t137 = concat(0x0, ((v7827 == 1) ? 0x1 : 0x0))
  t138 = zext<?>(v7831)
  t139 = (v7843 ^ v7841)
  t140 = (v7845 * v7841)
  t141 = (v7856 >> 0x3c)
  t142 = (v7865 >> 0x20)
  t143 = (v7867 >> (zext<64>(extract<7:0>(v7858)) & 0x3f))
  t144 = (v7874 ^ v7852)
  t145 = (v7881 * v7841)
  t146 = (v7888 ^ v7592)
  t147 = (v7930 + v7922)
  t148 = (v8031 - v8033)
  t149 = (v8043 + v8035)
  t150 = (v8053 | v6474)
  t151 = (v8055 | v6354)
  t152 = concat(extract<63:8>(v7832), ((v8098 == 0) ? 0x1 : 0x0))
  t153 = concat(extract<63:8>(v7832), (((v8098 == 0) ? 0x1 : 0x0) | 0x1))
  t154 = concat(extract<63:8>(v7832), ((((v8098 == 0) ? 0x1 : 0x0) | 0x1) & 0x89))
  t155 = zext<?>(v8136)
  t156 = (v8045 * v8152)
  t157 = (v8104 + v8170)
  t158 = (v8213 - v8211)
  t159 = (v8258 - v8211)
  t160 = (v8317 - v8211)
  t161 = (v8333 + v8325)
  t162 = (v8502 - v8504)
  t163 = (v8528 - v8520)
  t164 = (v8571 - v8520)
  t165 = (v8573 + v8562)
  t166 = (v8611 + v8603)
  t167 = (v8627 - v8520)
  t168 = (v8663 + v8655)
  t169 = (v8748 - v8750)
  t170 = (v8752 + v8739)
  t171 = (v8768 + v8760)
  t172 = (v8784 - v8790)
  t173 = (v8800 + v8792)
  t174 = (v8830 * v8750)
  t175 = (v8844 + v8836)
  t176 = (v8856 ^ v8854)
  t177 = (v8858 * v8854)
  t178 = (v8869 >> 0x3c)
  t179 = (v8878 >> 0x20)
  t180 = (v8880 >> (zext<64>(extract<7:0>(v8871)) & 0x3f))
  t181 = (v8887 ^ v8865)
  t182 = (v8908 * v8854)
  t183 = (v7498 ^ v8919)
  t184 = (v8921 * v8919)
  t185 = (v8932 >> 0x3c)
  t186 = (v8941 >> 0x20)
  t187 = (v8943 >> (zext<64>(extract<7:0>(v8934)) & 0x3f))
  t188 = (v8950 ^ v8928)
  t189 = (v8957 * v8919)
  t190 = (v8964 ^ v8915)
  t191 = (v8975 ^ v8968)
  t192 = (v8984 + v8977)
  t193 = zext<?>(v8994)
  t194 = zext<?>(v8999)
  t195 = (v9007 >> 0x15)
  t196 = concat(0x0, (((~(v9025) & ~(v9029)) == 1) ? 0x1 : 0x0))
  t197 = zext<?>(v9033)
  t198 = zext<?>(v9044)
  t199 = (v9045 << 0x15)
  t200 = (v9000 | v9055)
  t201 = zext<?>(v9069)
  t202 = (v9077 >> 0x2a)
  t203 = concat(0x0, (((~(v9095) & ~(v9099)) == 1) ? 0x1 : 0x0))
  t204 = concat(0x0, ((v9115 == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v9119)
  t206 = zext<?>(v9122)
  t207 = zext<?>(v9130)
  t208 = zext<?>(v9138)
  t209 = (v9062 & v9147)
  t210 = zext<?>(v9158)
  t211 = zext<?>(v9169)
  t212 = (v9159 << 0x2a)
  t213 = (v9149 | v9177)
  t214 = (v8986 >> 0x3f)
  t215 = zext<?>(v9198)
  t216 = concat(extract<63:8>(v9242), (((~(v9208) & ~(v9212)) == 1) ? 0x1 : 0x0))
  t217 = concat(0x0, (((v9115 == 1) ? 0x1 : 0x0) & (((~(v9025) & ~(v9029)) == 1) ? 0x1 : 0x0)))
  t218 = concat(0x0, ((((~(v9095) & ~(v9099)) == 1) ? 0x1 : 0x0) | (((v9115 == 1) ? 0x1 : 0x0) & (((~(v9025) & ~(v9029)) == 1) ? 0x1 : 0x0))))
  t219 = concat(0x0, ((v9298 == 1) ? 0x1 : 0x0))
  t220 = concat(0x0, (((v9298 == 1) ? 0x1 : 0x0) & ((((~(v9095) & ~(v9099)) == 1) ? 0x1 : 0x0) | (((v9115 == 1) ? 0x1 : 0x0) & (((~(v9025) & ~(v9029)) == 1) ? 0x1 : 0x0)))))
  t221 = concat(0x0, ((((v9298 == 1) ? 0x1 : 0x0) & ((((~(v9095) & ~(v9099)) == 1) ? 0x1 : 0x0) | (((v9115 == 1) ? 0x1 : 0x0) & (((~(v9025) & ~(v9029)) == 1) ? 0x1 : 0x0)))) | (((~(v9208) & ~(v9212)) == 1) ? 0x1 : 0x0)))
  t222 = concat(0x0, (((((v9298 == 1) ? 0x1 : 0x0) & ((((~(v9095) & ~(v9099)) == 1) ? 0x1 : 0x0) | (((v9115 == 1) ? 0x1 : 0x0) & (((~(v9025) & ~(v9029)) == 1) ? 0x1 : 0x0)))) | (((~(v9208) & ~(v9212)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v9198)))
  t223 = zext<?>(v9324)
  t224 = (v9325 << 0x3f)
  t225 = ((extract<0:0>((v9184 >> 0x3f)) == 0) ? v9184 : (v9184 & (v9184 - 0x8000000000000000)))
  t226 = (v9335 | v9327)
  t227 = (v9344 * v9337)
  t228 = (v9346 - v8900)
  t229 = (v9393 - v9397)
  t230 = (v9417 + v9407)
  t231 = (v9439 * v9397)
  t232 = (v9504 & v9506)
  t233 = (v9508 + v9508)
  t234 = (v9523 + v9506)
  t235 = (v9525 - v9515)
  t236 = (v9543 - v9545)
  t237 = (v9563 & v9561)
  t238 = (v9533 & v9561)
  t239 = (v9579 >> 0x23)
  t240 = (v9506 >> 0x22)
  t241 = zext<?>(v9595)
  t242 = zext<?>(v9611)
  t243 = (v9535 & v9561)
  t244 = zext<?>(v9635)
  t245 = zext<?>(v9644)
  t246 = (v9645 << 0x23)
  t247 = (v9653 | v9620)
  t248 = (v9667 * v9660)
  t249 = (v9673 - v9545)
  t250 = (v9669 - v9545)
  t251 = concat(extract<63:8>(v9938), 0x1)
  t252 = concat(extract<63:8>(v9938), 0x89)
  t253 = (v10015 - v10017)
  t254 = (v10019 * v8152)
  t255 = (v10027 + v10017)
  t256 = zext<?>(v10192)
  t257 = zext<?>(v10202)
  t258 = concat(extract<63:8>(v10203), (((v7827 == 1) ? 0x1 : 0x0) & ((v7622 == 1) ? 0x1 : 0x0)))
  t259 = concat(extract<63:8>(v10203), 0x0)
  t260 = (v10230 * v10154)
  t261 = extract<127:64>((zext<?>(v10230) * 0x2f301840e59d942a))
  t262 = (v10241 + v4952)
  t263 = ((v10246 + v4971) + zext<?>(v10255))
  t264 = (v10293 - v10291)
  t265 = (v10303 + v10295)
  t266 = (v10414 + v7892)
  t267 = zext<?>(v10731)
  t268 = (v10866 * v10864)
  t269 = (v10872 >> 0x20)
  t270 = (v10881 >> 0x3c)
  t271 = (v10874 >> (zext<64>(extract<7:0>(v10883)) & 0x3f))
  t272 = (v10868 ^ v10890)
  t273 = (v10928 * v10864)
  t274 = (v10935 ^ v10701)
  t275 = (v10990 * v10939)
  t276 = (v10996 ^ v10992)
  t277 = zext<?>(v11018)
  t278 = (v11028 * v10939)
  t279 = (v11034 ^ v11030)
  t280 = (((~(v11083) & ~(v11087)) == 1) ? v11036 : v11079)
  t281 = (v11091 * v10939)
  t282 = (v11097 ^ v10701)
  t283 = (v11110 ^ v11093)
  t284 = (v11124 * v10939)
  t285 = (v11130 - v11126)
  t286 = extract<63:56>(v2059)
  t287 = extract<55:48>(v2059)
  t288 = extract<47:40>(v2059)
  t289 = extract<39:32>(v2059)
  t290 = extract<31:24>(v2059)
  t291 = extract<23:16>(v2059)
  t292 = extract<15:8>(v2059)
  t293 = extract<63:56>(v2050)
  t294 = extract<55:48>(v2050)
  t295 = extract<47:40>(v2050)
  t296 = extract<39:32>(v2050)
  t297 = extract<31:24>(v2050)
  t298 = extract<23:16>(v2050)
  t299 = extract<15:8>(v2050)
  t300 = extract<63:56>(v2056)
  t301 = extract<55:48>(v2056)
  t302 = extract<47:40>(v2056)
  t303 = extract<39:32>(v2056)
  t304 = extract<31:24>(v2056)
  t305 = extract<23:16>(v2056)
  t306 = extract<15:8>(v2056)
  t307 = extract<63:56>(v2048)
  t308 = extract<55:48>(v2048)
  t309 = extract<47:40>(v2048)
  t310 = extract<39:32>(v2048)
  t311 = extract<31:24>(v2048)
  t312 = extract<23:16>(v2048)
  t313 = extract<15:8>(v2048)
  t314 = extract<63:56>(v2049)
  t315 = extract<55:48>(v2049)
  t316 = extract<47:40>(v2049)
  t317 = extract<39:32>(v2049)
  t318 = extract<31:24>(v2049)
  t319 = extract<23:16>(v2049)
  t320 = extract<15:8>(v2049)
  t321 = extract<63:56>(v2055)
  t322 = extract<55:48>(v2055)
  t323 = extract<47:40>(v2055)
  t324 = extract<39:32>(v2055)
  t325 = extract<31:24>(v2055)
  t326 = extract<23:16>(v2055)
  t327 = extract<15:8>(v2055)
  t328 = extract<63:56>(v2054)
  t329 = extract<55:48>(v2054)
  t330 = extract<47:40>(v2054)
  t331 = extract<39:32>(v2054)
  t332 = extract<31:24>(v2054)
  t333 = extract<23:16>(v2054)
  t334 = extract<15:8>(v2054)
  t335 = extract<63:56>(v2051)
  t336 = extract<55:48>(v2051)
  t337 = extract<47:40>(v2051)
  t338 = extract<39:32>(v2051)
  t339 = extract<31:24>(v2051)
  t340 = extract<23:16>(v2051)
  t341 = extract<15:8>(v2051)
  t342 = extract<63:56>(v2247)
  t343 = extract<55:48>(v2247)
  t344 = extract<47:40>(v2247)
  t345 = extract<39:32>(v2247)
  t346 = extract<31:24>(v2247)
  t347 = extract<23:16>(v2247)
  t348 = extract<15:8>(v2247)
  t349 = extract<63:56>(v2058)
  t350 = extract<55:48>(v2058)
  t351 = extract<47:40>(v2058)
  t352 = extract<39:32>(v2058)
  t353 = extract<31:24>(v2058)
  t354 = extract<23:16>(v2058)
  t355 = extract<15:8>(v2058)
  t356 = extract<63:56>(v2053)
  t357 = extract<55:48>(v2053)
  t358 = extract<47:40>(v2053)
  t359 = extract<39:32>(v2053)
  t360 = extract<31:24>(v2053)
  t361 = extract<23:16>(v2053)
  t362 = extract<15:8>(v2053)
  t363 = extract<63:56>(v2057)
  t364 = extract<55:48>(v2057)
  t365 = extract<47:40>(v2057)
  t366 = extract<39:32>(v2057)
  t367 = extract<31:24>(v2057)
  t368 = extract<23:16>(v2057)
  t369 = extract<15:8>(v2057)
  t370 = extract<63:56>(v2805)
  t371 = extract<55:48>(v2805)
  t372 = extract<47:40>(v2805)
  t373 = extract<39:32>(v2805)
  t374 = extract<31:24>(v2805)
  t375 = extract<23:16>(v2805)
  t376 = extract<15:8>(v2805)
  t377 = extract<63:56>(v3002)
  t378 = extract<55:48>(v3002)
  t379 = extract<47:40>(v3002)
  t380 = extract<39:32>(v3002)
  t381 = extract<31:24>(v3002)
  t382 = extract<23:16>(v3002)
  t383 = extract<15:8>(v3002)
  t384 = extract<63:56>(v3015)
  t385 = extract<55:48>(v3015)
  t386 = extract<47:40>(v3015)
  t387 = extract<39:32>(v3015)
  t388 = extract<31:24>(v3015)
  t389 = extract<23:16>(v3015)
  t390 = extract<15:8>(v3015)
  t391 = extract<63:56>(v3041)
  t392 = extract<55:48>(v3041)
  t393 = extract<47:40>(v3041)
  t394 = extract<39:32>(v3041)
  t395 = extract<31:24>(v3041)
  t396 = extract<23:16>(v3041)
  t397 = extract<15:8>(v3041)
  t398 = extract<63:56>(v3054)
  t399 = extract<55:48>(v3054)
  t400 = extract<47:40>(v3054)
  t401 = extract<39:32>(v3054)
  t402 = extract<31:24>(v3054)
  t403 = extract<23:16>(v3054)
  t404 = extract<15:8>(v3054)
  t405 = extract<63:56>(v3067)
  t406 = extract<55:48>(v3067)
  t407 = extract<47:40>(v3067)
  t408 = extract<39:32>(v3067)
  t409 = extract<31:24>(v3067)
  t410 = extract<23:16>(v3067)
  t411 = extract<15:8>(v3067)
  t412 = extract<63:56>(v3080)
  t413 = extract<55:48>(v3080)
  t414 = extract<47:40>(v3080)
  t415 = extract<39:32>(v3080)
  t416 = extract<31:24>(v3080)
  t417 = extract<23:16>(v3080)
  t418 = extract<15:8>(v3080)
  t419 = extract<63:56>(v3095)
  t420 = extract<55:48>(v3095)
  t421 = extract<47:40>(v3095)
  t422 = extract<39:32>(v3095)
  t423 = extract<31:24>(v3095)
  t424 = extract<23:16>(v3095)
  t425 = extract<15:8>(v3095)
  t426 = extract<63:56>(v3108)
  t427 = extract<55:48>(v3108)
  t428 = extract<47:40>(v3108)
  t429 = extract<39:32>(v3108)
  t430 = extract<31:24>(v3108)
  t431 = extract<23:16>(v3108)
  t432 = extract<15:8>(v3108)
  t433 = extract<63:56>(v3134)
  t434 = extract<55:48>(v3134)
  t435 = extract<47:40>(v3134)
  t436 = extract<39:32>(v3134)
  t437 = extract<31:24>(v3134)
  t438 = extract<23:16>(v3134)
  t439 = extract<15:8>(v3134)
  t440 = extract<63:56>(v3160)
  t441 = extract<55:48>(v3160)
  t442 = extract<47:40>(v3160)
  t443 = extract<39:32>(v3160)
  t444 = extract<31:24>(v3160)
  t445 = extract<23:16>(v3160)
  t446 = extract<15:8>(v3160)
  t447 = extract<63:56>(v4246)
  t448 = extract<55:48>(v4246)
  t449 = extract<47:40>(v4246)
  t450 = extract<39:32>(v4246)
  t451 = extract<31:24>(v4246)
  t452 = extract<23:16>(v4246)
  t453 = extract<15:8>(v4246)
  t454 = extract<63:56>(v3973)
  t455 = extract<55:48>(v3973)
  t456 = extract<47:40>(v3973)
  t457 = extract<39:32>(v3973)
  t458 = extract<31:24>(v3973)
  t459 = extract<23:16>(v3973)
  t460 = extract<15:8>(v3973)
  t461 = extract<63:56>(v4374)
  t462 = extract<55:48>(v4374)
  t463 = extract<47:40>(v4374)
  t464 = extract<39:32>(v4374)
  t465 = extract<31:24>(v4374)
  t466 = extract<23:16>(v4374)
  t467 = extract<15:8>(v4374)
  t468 = extract<63:56>(v4502)
  t469 = extract<55:48>(v4502)
  t470 = extract<47:40>(v4502)
  t471 = extract<39:32>(v4502)
  t472 = extract<31:24>(v4502)
  t473 = extract<23:16>(v4502)
  t474 = extract<15:8>(v4502)
  t475 = extract<63:56>(v4566)
  t476 = extract<55:48>(v4566)
  t477 = extract<47:40>(v4566)
  t478 = extract<39:32>(v4566)
  t479 = extract<31:24>(v4566)
  t480 = extract<23:16>(v4566)
  t481 = extract<15:8>(v4566)
  t482 = extract<63:56>(v4630)
  t483 = extract<55:48>(v4630)
  t484 = extract<47:40>(v4630)
  t485 = extract<39:32>(v4630)
  t486 = extract<31:24>(v4630)
  t487 = extract<23:16>(v4630)
  t488 = extract<15:8>(v4630)
  t489 = extract<63:56>(v4694)
  t490 = extract<55:48>(v4694)
  t491 = extract<47:40>(v4694)
  t492 = extract<39:32>(v4694)
  t493 = extract<31:24>(v4694)
  t494 = extract<23:16>(v4694)
  t495 = extract<15:8>(v4694)
  t496 = extract<63:56>(v6354)
  t497 = extract<55:48>(v6354)
  t498 = extract<47:40>(v6354)
  t499 = extract<39:32>(v6354)
  t500 = extract<31:24>(v6354)
  t501 = extract<23:16>(v6354)
  t502 = extract<15:8>(v6354)
  t503 = extract<63:56>(v6474)
  t504 = extract<55:48>(v6474)
  t505 = extract<47:40>(v6474)
  t506 = extract<39:32>(v6474)
  t507 = extract<31:24>(v6474)
  t508 = extract<23:16>(v6474)
  t509 = extract<15:8>(v6474)
  t510 = extract<63:56>(v6512)
  t511 = extract<55:48>(v6512)
  t512 = extract<47:40>(v6512)
  t513 = extract<39:32>(v6512)
  t514 = extract<31:24>(v6512)
  t515 = extract<23:16>(v6512)
  t516 = extract<15:8>(v6512)
  t517 = extract<63:56>(v6694)
  t518 = extract<55:48>(v6694)
  t519 = extract<47:40>(v6694)
  t520 = extract<39:32>(v6694)
  t521 = extract<31:24>(v6694)
  t522 = extract<23:16>(v6694)
  t523 = extract<15:8>(v6694)
  t524 = extract<31:0>(v6847)
  t525 = (v6849 & 0x1fffff)
  t526 = extract<31:24>(v6852)
  t527 = extract<23:16>(v6852)
  t528 = extract<15:8>(v6852)
  t529 = extract<7:0>(v6852)
  t530 = (v6867 & 0x1fffff)
  t531 = extract<31:0>(v6911)
  t532 = extract<63:56>(v6911)
  t533 = extract<55:48>(v6911)
  t534 = extract<47:40>(v6911)
  t535 = extract<39:32>(v6911)
  t536 = extract<31:24>(v6911)
  t537 = extract<23:16>(v6911)
  t538 = extract<15:8>(v6911)
  t539 = (v6918 & 0x1fffff)
  t540 = extract<31:24>(v6932)
  t541 = extract<23:16>(v6932)
  t542 = extract<15:8>(v6932)
  t543 = extract<7:0>(v6932)
  t544 = -(v6899)
  t545 = extract<31:0>((v6993 + v6911))
  t546 = (v7018 & 0x1fffff)
  t547 = extract<31:0>(v7065)
  t548 = extract<63:56>(v7065)
  t549 = extract<55:48>(v7065)
  t550 = extract<47:40>(v7065)
  t551 = extract<39:32>(v7065)
  t552 = extract<31:24>(v7065)
  t553 = extract<23:16>(v7065)
  t554 = extract<15:8>(v7065)
  t555 = (v7072 & 0x1fffff)
  t556 = extract<31:24>(v7088)
  t557 = extract<23:16>(v7088)
  t558 = extract<15:8>(v7088)
  t559 = extract<7:0>(v7088)
  t560 = extract<31:0>(v7126)
  t561 = (v7128 & extract<31:0>(v6993))
  t562 = -(v7057)
  t563 = (v7131 | extract<31:0>(v7177))
  t564 = (v7196 + extract<31:0>(v7075))
  t565 = (v7245 & 0x1fffff)
  t566 = extract<63:56>(v7326)
  t567 = extract<55:48>(v7326)
  t568 = extract<47:40>(v7326)
  t569 = extract<39:32>(v7326)
  t570 = extract<31:24>(v7326)
  t571 = extract<23:16>(v7326)
  t572 = extract<15:8>(v7326)
  t573 = extract<31:0>(v7326)
  t574 = -(v7307)
  t575 = extract<63:56>(v7379)
  t576 = extract<55:48>(v7379)
  t577 = extract<47:40>(v7379)
  t578 = extract<39:32>(v7379)
  t579 = extract<31:24>(v7379)
  t580 = extract<23:16>(v7379)
  t581 = extract<15:8>(v7379)
  t582 = (extract<7:0>(v7326) ^ ((((v7413 == 1) ? 0x1 : 0x0) & ((((~(v7171) & ~(v7175)) == 1) ? 0x1 : 0x0) | (((v7124 == 1) ? 0x1 : 0x0) & (((~(v6981) & ~(v6985)) == 1) ? 0x1 : 0x0)))) | (((~(v7369) & ~(v7373)) == 1) ? 0x1 : 0x0)))
  t583 = zext<?>(v7484)
  t584 = (v7607 - v7614)
  t585 = (v7681 - v7688)
  t586 = extract<31:0>(v7624)
  t587 = (v7805 - v7812)
  t588 = extract<31:0>(v7829)
  t589 = ((v7827 == 1) ? 0x1 : 0x0)
  t590 = extract<63:56>(v7892)
  t591 = extract<55:48>(v7892)
  t592 = extract<47:40>(v7892)
  t593 = extract<39:32>(v7892)
  t594 = extract<31:24>(v7892)
  t595 = extract<23:16>(v7892)
  t596 = extract<15:8>(v7892)
  t597 = ((((v8098 == 0) ? 0x1 : 0x0) | 0x1) & 0x89)
  t598 = zext<?>(v8135)
  t599 = extract<63:56>(v8137)
  t600 = extract<55:48>(v8137)
  t601 = extract<47:40>(v8137)
  t602 = extract<39:32>(v8137)
  t603 = extract<31:24>(v8136)
  t604 = extract<23:16>(v8136)
  t605 = extract<15:8>(v8136)
  t606 = extract<63:56>(v8152)
  t607 = extract<55:48>(v8152)
  t608 = extract<47:40>(v8152)
  t609 = extract<39:32>(v8152)
  t610 = extract<63:56>(v8174)
  t611 = extract<55:48>(v8174)
  t612 = extract<47:40>(v8174)
  t613 = extract<39:32>(v8174)
  t614 = extract<31:24>(v8174)
  t615 = extract<23:16>(v8174)
  t616 = extract<15:8>(v8174)
  t617 = extract<63:56>(v8260)
  t618 = extract<55:48>(v8260)
  t619 = extract<47:40>(v8260)
  t620 = extract<39:32>(v8260)
  t621 = extract<31:24>(v8260)
  t622 = extract<23:16>(v8260)
  t623 = extract<15:8>(v8260)
  t624 = extract<63:56>(v8381)
  t625 = extract<55:48>(v8381)
  t626 = extract<47:40>(v8381)
  t627 = extract<39:32>(v8381)
  t628 = extract<31:24>(v8381)
  t629 = extract<23:16>(v8381)
  t630 = extract<15:8>(v8381)
  t631 = extract<31:0>((v8986 + v8750))
  t632 = (v8994 & 0x1fffff)
  t633 = (v6852 - v8999)
  t634 = (extract<31:0>(v9009) + extract<31:0>(v9031))
  t635 = (extract<31:0>(v9042) + v9033)
  t636 = (v9044 & 0x1fffff)
  t637 = (v6932 - v9069)
  t638 = (v9033 & 0x1fffff)
  t639 = extract<31:0>(v9117)
  t640 = (v9119 & extract<31:0>(v9031))
  t641 = (v9122 | extract<31:0>(v9101))
  t642 = (v9130 + extract<31:0>(v9079))
  t643 = (extract<31:0>(v9156) + v9138)
  t644 = (0x1fffff & v9158)
  t645 = (extract<31:0>(v9191) ^ extract<31:0>(v7326))
  t646 = (v7088 - v9169)
  t647 = extract<63:56>(v9229)
  t648 = extract<55:48>(v9229)
  t649 = extract<47:40>(v9229)
  t650 = extract<39:32>(v9229)
  t651 = extract<31:24>(v9229)
  t652 = extract<23:16>(v9229)
  t653 = extract<15:8>(v9229)
  t654 = extract<63:56>(v9242)
  t655 = extract<55:48>(v9242)
  t656 = extract<47:40>(v9242)
  t657 = extract<39:32>(v9242)
  t658 = extract<31:24>(v9242)
  t659 = extract<23:16>(v9242)
  t660 = extract<15:8>(v9242)
  t661 = extract<63:56>(v8729)
  t662 = extract<55:48>(v8729)
  t663 = extract<47:40>(v8729)
  t664 = extract<39:32>(v8729)
  t665 = extract<31:24>(v8729)
  t666 = extract<23:16>(v8729)
  t667 = extract<15:8>(v8729)
  t668 = (v9138 & 0x1fffff)
  t669 = (((((v9298 == 1) ? 0x1 : 0x0) & ((((~(v9095) & ~(v9099)) == 1) ? 0x1 : 0x0) | (((v9115 == 1) ? 0x1 : 0x0) & (((~(v9025) & ~(v9029)) == 1) ? 0x1 : 0x0)))) | (((~(v9208) & ~(v9212)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v9198))
  t670 = zext<?>(v9323)
  t671 = extract<63:56>(v9364)
  t672 = extract<55:48>(v9364)
  t673 = extract<47:40>(v9364)
  t674 = extract<39:32>(v9364)
  t675 = extract<31:24>(v9364)
  t676 = extract<23:16>(v9364)
  t677 = extract<15:8>(v9364)
  t678 = extract<63:56>(v9485)
  t679 = extract<55:48>(v9485)
  t680 = extract<47:40>(v9485)
  t681 = extract<39:32>(v9485)
  t682 = extract<31:24>(v9485)
  t683 = extract<23:16>(v9485)
  t684 = extract<15:8>(v9485)
  t685 = (extract<31:0>(v9588) & 0x1de8939)
  t686 = (v9572 - v9565)
  t687 = (extract<31:0>(v9581) + zext<?>(v9605))
  t688 = (v9572 - v9620)
  t689 = (v9611 - (v9595 + zext<?>(v9629)))
  t690 = (v9635 + 0x10ef449c)
  t691 = extract<63:56>(v9919)
  t692 = extract<55:48>(v9919)
  t693 = extract<47:40>(v9919)
  t694 = extract<39:32>(v9919)
  t695 = extract<31:24>(v9919)
  t696 = extract<23:16>(v9919)
  t697 = extract<15:8>(v9919)
  t698 = extract<63:56>(v9938)
  t699 = extract<55:48>(v9938)
  t700 = extract<47:40>(v9938)
  t701 = extract<39:32>(v9938)
  t702 = extract<31:24>(v9938)
  t703 = extract<23:16>(v9938)
  t704 = extract<15:8>(v9938)
  t705 = extract<63:56>(v10031)
  t706 = extract<55:48>(v10031)
  t707 = extract<47:40>(v10031)
  t708 = extract<39:32>(v10031)
  t709 = extract<31:24>(v10031)
  t710 = extract<23:16>(v10031)
  t711 = extract<15:8>(v10031)
  t712 = extract<63:56>(v10066)
  t713 = extract<55:48>(v10066)
  t714 = extract<47:40>(v10066)
  t715 = extract<39:32>(v10066)
  t716 = extract<31:24>(v10066)
  t717 = extract<23:16>(v10066)
  t718 = extract<15:8>(v10066)
  t719 = extract<63:56>(v10126)
  t720 = extract<55:48>(v10126)
  t721 = extract<47:40>(v10126)
  t722 = extract<39:32>(v10126)
  t723 = extract<31:24>(v10126)
  t724 = extract<23:16>(v10126)
  t725 = extract<15:8>(v10126)
  t726 = concat(v8144, v8145, v8146, v8147)
  t727 = extract<63:56>(v10253)
  t728 = extract<55:48>(v10253)
  t729 = extract<47:40>(v10253)
  t730 = extract<39:32>(v10253)
  t731 = extract<31:24>(v10253)
  t732 = extract<23:16>(v10253)
  t733 = extract<15:8>(v10253)
  t734 = extract<63:56>(v10261)
  t735 = extract<55:48>(v10261)
  t736 = extract<47:40>(v10261)
  t737 = extract<39:32>(v10261)
  t738 = extract<31:24>(v10261)
  t739 = extract<23:16>(v10261)
  t740 = extract<15:8>(v10261)
  t741 = extract<63:56>(v10422)
  t742 = extract<55:48>(v10422)
  t743 = extract<47:40>(v10422)
  t744 = extract<39:32>(v10422)
  t745 = extract<31:24>(v10422)
  t746 = extract<23:16>(v10422)
  t747 = extract<15:8>(v10422)
  t748 = concat(v10281, v10282, v10283, v10284, v10285, v10286, v10287, v10288, v10270, v10271, v10272, v10273, v10274, v10275, v10276, v10277)
  t749 = extract<63:56>(v10695)
  t750 = extract<55:48>(v10695)
  t751 = extract<47:40>(v10695)
  t752 = extract<39:32>(v10695)
  t753 = extract<31:24>(v10695)
  t754 = extract<23:16>(v10695)
  t755 = extract<15:8>(v10695)
  t756 = extract<63:56>(v10699)
  t757 = extract<55:48>(v10699)
  t758 = extract<47:40>(v10699)
  t759 = extract<39:32>(v10699)
  t760 = extract<31:24>(v10699)
  t761 = extract<23:16>(v10699)
  t762 = extract<15:8>(v10699)
  t763 = extract<63:56>(v10719)
  t764 = extract<55:48>(v10719)
  t765 = extract<47:40>(v10719)
  t766 = extract<39:32>(v10719)
  t767 = extract<31:24>(v10719)
  t768 = extract<23:16>(v10719)
  t769 = extract<15:8>(v10719)
  t770 = extract<63:56>(v10715)
  t771 = extract<55:48>(v10715)
  t772 = extract<47:40>(v10715)
  t773 = extract<39:32>(v10715)
  t774 = extract<31:24>(v10715)
  t775 = extract<23:16>(v10715)
  t776 = extract<15:8>(v10715)
  t777 = extract<63:56>(v10673)
  t778 = extract<55:48>(v10673)
  t779 = extract<47:40>(v10673)
  t780 = extract<39:32>(v10673)
  t781 = extract<31:24>(v10673)
  t782 = extract<23:16>(v10673)
  t783 = extract<15:8>(v10673)
  t784 = extract<63:56>(v10729)
  t785 = extract<55:48>(v10729)
  t786 = extract<47:40>(v10729)
  t787 = extract<39:32>(v10729)
  t788 = extract<31:24>(v10729)
  t789 = extract<23:16>(v10729)
  t790 = extract<15:8>(v10729)
  t791 = extract<63:56>(v10707)
  t792 = extract<55:48>(v10707)
  t793 = extract<47:40>(v10707)
  t794 = extract<39:32>(v10707)
  t795 = extract<31:24>(v10707)
  t796 = extract<23:16>(v10707)
  t797 = extract<15:8>(v10707)
  t798 = extract<63:56>(v10856)
  t799 = extract<55:48>(v10856)
  t800 = extract<47:40>(v10856)
  t801 = extract<39:32>(v10856)
  t802 = extract<31:24>(v10856)
  t803 = extract<23:16>(v10856)
  t804 = extract<15:8>(v10856)
  t805 = extract<63:56>(v10858)
  t806 = extract<55:48>(v10858)
  t807 = extract<47:40>(v10858)
  t808 = extract<39:32>(v10858)
  t809 = extract<31:24>(v10858)
  t810 = extract<23:16>(v10858)
  t811 = extract<15:8>(v10858)
  t812 = extract<31:0>(v10998)
  t813 = -(v11045)
  t814 = extract<63:56>(v10701)
  t815 = extract<55:48>(v10701)
  t816 = extract<47:40>(v10701)
  t817 = extract<39:32>(v10701)
  t818 = extract<31:24>(v10701)
  t819 = extract<23:16>(v10701)
  t820 = extract<15:8>(v10701)
  t821 = extract<7:0>(v11126)
  t822 = (0x2 * extract<7:0>(v11126))
  t823 = (0x3 * extract<7:0>(v11126))
  t824 = (0x4 * extract<7:0>(v11126))
  t825 = (0x5 * extract<7:0>(v11126))
  t826 = (0x6 * extract<7:0>(v11126))
  t827 = (0x7 * extract<7:0>(v11126))
  t828 = (0x8 * extract<7:0>(v11126))
  t829 = (0x9 * extract<7:0>(v11126))
  t830 = (0xa * extract<7:0>(v11126))
  t831 = (0xb * extract<7:0>(v11126))
  t832 = (0xc * extract<7:0>(v11126))
  t833 = (0xd * extract<7:0>(v11126))
  t834 = (0xe * extract<7:0>(v11126))
  t835 = (0xf * extract<7:0>(v11126))
  t836 = (0x10 * extract<7:0>(v11126))
  t837 = (0x11 * extract<7:0>(v11126))
  t838 = (0x12 * extract<7:0>(v11126))
  t839 = (0x13 * extract<7:0>(v11126))
  t840 = (0x14 * extract<7:0>(v11126))
  t841 = (0x15 * extract<7:0>(v11126))
  t842 = (0x16 * extract<7:0>(v11126))
  t843 = (0x17 * extract<7:0>(v11126))
  t844 = (0x18 * extract<7:0>(v11126))
  t845 = (0x19 * extract<7:0>(v11126))
  t846 = (0x1a * extract<7:0>(v11126))
  t847 = (0x1b * extract<7:0>(v11126))
  t848 = (0x1c * extract<7:0>(v11126))
  t849 = (0x1d * extract<7:0>(v11126))
  t850 = (0x1e * extract<7:0>(v11126))
  t851 = (0x1f * extract<7:0>(v11126))
  t852 = (0x20 * extract<7:0>(v11126))
  t853 = (0x21 * extract<7:0>(v11126))
  t854 = (0x22 * extract<7:0>(v11126))
  t855 = (0x23 * extract<7:0>(v11126))
  t856 = (0x24 * extract<7:0>(v11126))
  t857 = (0x25 * extract<7:0>(v11126))
  t858 = (0x26 * extract<7:0>(v11126))
  t859 = (0x27 * extract<7:0>(v11126))
  t860 = (0x28 * extract<7:0>(v11126))
  t861 = (0x29 * extract<7:0>(v11126))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180bff5ac: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181429731: mov rbp, rsp
    rbp = v2770;

    // 0x18142973b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181429746: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2058;

    // 0x18142974e: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x181429787: mov r9, rsi
    r9 = v2849;

    // 0x1814297b8: mov r8, rsi
    r8 = v2911;

    // 0x1814297c9: mov rdx, rcx
    rdx = v2926;

    // 0x1814297cc: mov r10, rcx
    r10 = v2926;

    // 0x1814297cf: sub rdx, rdi
    rdx = t1;

    // 0x1814297d2: mov rcx, rdx
    rcx = v2932;

    // 0x1814297d5: sub rcx, rax
    rcx = t2;

    // 0x1814297e2: add rsi, rcx
    rsi = t3;

    // 0x1814297e5: mov rcx, r8
    rcx = v2913;

    // 0x1814297e8: or rcx, r9
    rcx = v2960;

    // 0x1814297eb: imul rsi, rcx
    rsi = v2952;

    // 0x1814297ef: add rax, rdi
    rax = t4;

    // 0x1814297f2: mov r8, rdi
    r8 = v2805;

    // 0x1814297fc: add rax, rsi
    rax = t5;

    // 0x1814297ff: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x181429808: mov rsi, qword ptr [r12 + 0x38]
    rsi = v2050;

    // 0x181429811: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x18142981d: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x181429829: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x181429838: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x181429844: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x181429853: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x18142985b: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x18142986a: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x181429888: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x181429897: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x1814298a6: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x1814298ed: sub rdx, rax
    rdx = t6;

    // 0x1814298fa: add rsi, rdx
    rsi = t7;

    // 0x1814298fd: imul rsi, rcx
    rsi = v3222;

    // 0x181429901: add rax, r8
    rax = t8;

    // 0x181429904: add rax, rsi
    rax = t9;

    // 0x181429929: mov rdx, r10
    rdx = v2930;

    // 0x181429947: imul rsi, rcx
    rsi = v3316;

    // 0x181429aa4: add rcx, rax
    rcx = v3927;

    // 0x181429aae: mov rax, qword ptr [rbp - 0x120]
    rax = v3349;

    // 0x181429ab5: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3324;

    // 0x181429ac6: mov r14, qword ptr [rbp - 0xb8]
    r14 = v2807;

    // 0x181429ad0: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3080;

    // 0x181429ad7: mov rcx, r8
    rcx = v3973;

    // 0x181429ada: mov r9, qword ptr [rbp - 0x60]
    r9 = v3093;

    // 0x181429ade: sub rcx, r9
    rcx = t10;

    // 0x181429ae1: add rcx, rax
    rcx = t11;

    // 0x181429af1: sub rcx, rdx
    rcx = t12;

    // 0x181429afe: add rax, rcx
    rax = t13;

    // 0x181429b01: mov r15, qword ptr [rbp - 0x40]
    r15 = v2881;

    // 0x181429b09: add rax, rdx
    rax = v3997;

    // 0x181429b0c: mov r10, qword ptr [rbp - 0x18]
    r10 = v3287;

    // 0x181429b10: mov rdx, r10
    rdx = v4036;

    // 0x181429b5d: sub rdx, rcx
    rdx = v4104;

    // 0x181429b70: add rax, rcx
    rax = v4130;

    // 0x181429b77: add rax, rsi
    rax = v4138;

    // 0x181429b9c: mov rcx, r10
    rcx = v4036;

    // 0x181429bbc: imul rdx, rcx
    rdx = v4194;

    // 0x181429bd0: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3067;

    // 0x181429be5: mov rdi, r10
    rdi = v4036;

    // 0x181429be8: mov rdx, r10
    rdx = v4036;

    // 0x181429bfb: imul rsi, rcx
    rsi = v4282;

    // 0x181429c20: mov rdx, r10
    rdx = v4036;

    // 0x181429c33: imul rsi, rcx
    rsi = v4344;

    // 0x181429c47: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3134;

    // 0x181429c5f: mov rdx, r10
    rdx = v4036;

    // 0x181429c72: imul rsi, rcx
    rsi = v4408;

    // 0x181429c86: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3121;

    // 0x181429c9e: mov rdx, r10
    rdx = v4036;

    // 0x181429cb1: imul rsi, rcx
    rsi = v4472;

    // 0x181429cc5: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2805;

    // 0x181429cdd: mov rdx, r10
    rdx = v4036;

    // 0x181429cf0: imul rsi, rcx
    rsi = v4536;

    // 0x181429d04: mov r10, qword ptr [rbp - 0x48]
    r10 = v3002;

    // 0x181429d19: mov rdx, rdi
    rdx = v4268;

    // 0x181429d2c: imul rsi, rcx
    rsi = v4600;

    // 0x181429d40: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3160;

    // 0x181429d58: mov rdx, rdi
    rdx = v4268;

    // 0x181429d6b: imul rsi, rcx
    rsi = v4664;

    // 0x181429d7f: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3108;

    // 0x181429d97: mov rdx, rdi
    rdx = v4268;

    // 0x181429e07: imul r13, rcx
    r13 = v4824;

    // 0x181429e1b: mov rdx, rdi
    rdx = v4268;

    // 0x181429e1e: mov r8, rdi
    r8 = v4268;

    // 0x181429e45: imul rbx, rcx
    rbx = v4728;

    // 0x181429e49: imul rsi, rcx
    rsi = v4867;

    // 0x181429e96: mov rax, rdi
    rax = v4268;

    // 0x181429ea9: imul rdx, rcx
    rdx = v5011;

    // 0x181429ee8: mov rax, rdi
    rax = v4268;

    // 0x181429efb: imul rdx, rcx
    rdx = v5101;

    // 0x181429f02: mov rdi, r9
    rdi = v3977;

    // 0x181429f19: mov r9, r14
    r9 = v3964;

    // 0x181429f40: add rdx, rax
    rdx = v5146;

    // 0x181429f60: mov r11, qword ptr [rbp - 0x10]
    r11 = v2849;

    // 0x181429f6b: sub r8, rcx
    r8 = v5225;

    // 0x181429f7e: add rdx, rcx
    rdx = v5251;

    // 0x181429f85: add rdx, rax
    rdx = v5259;

    // 0x181429f99: mov rcx, r10
    rcx = v4566;

    // 0x181429f9c: sub rcx, rax
    rcx = t14;

    // 0x181429fa9: add rdx, rcx
    rdx = t15;

    // 0x181429fc7: sub rcx, rdx
    rcx = v5343;

    // 0x181429fd7: add rdx, rax
    rdx = v5292;

    // 0x181429feb: add rax, rsi
    rax = v5379;

    // 0x181429ffc: mov r12, qword ptr [rbp - 0xf0]
    r12 = v4160;

    // 0x18142a003: mov rdx, r12
    rdx = v5412;

    // 0x18142a006: xor rdx, rax
    rdx = v5410;

    // 0x18142a00d: mov rcx, rdx
    rcx = v5423;

    // 0x18142a014: mov rsi, rdx
    rsi = v5423;

    // 0x18142a028: mov r10, r12
    r10 = v5412;

    // 0x18142a02b: xor r10, rdi
    r10 = v5452;

    // 0x18142a032: mov rcx, r10
    rcx = v5463;

    // 0x18142a039: mov r11, r10
    r11 = v5463;

    // 0x18142a05b: mov rdi, r12
    rdi = v5412;

    // 0x18142a05e: xor rdi, rdx
    rdi = v5514;

    // 0x18142a065: mov rcx, rdi
    rcx = v5525;

    // 0x18142a06c: mov rax, rdi
    rax = v5525;

    // 0x18142a08a: mov rdi, r12
    rdi = v5412;

    // 0x18142a08d: xor rdi, rdx
    rdi = v5572;

    // 0x18142a094: mov rcx, rdi
    rcx = v5583;

    // 0x18142a09b: mov r10, rdi
    r10 = v5583;

    // 0x18142a0f2: mov r10, r12
    r10 = v5412;

    // 0x18142a0f5: xor r10, rdx
    r10 = v5692;

    // 0x18142a0fc: mov rcx, r10
    rcx = v5703;

    // 0x18142a103: mov r11, r10
    r11 = v5703;

    // 0x18142a10d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4746;

    // 0x18142a111: mov r8, qword ptr [rbp - 0x50]
    r8 = v4776;

    // 0x18142a135: mov r11, rdx
    r11 = v5782;

    // 0x18142a142: mov r10, qword ptr [rbp - 0x110]
    r10 = v3147;

    // 0x18142a149: mov r8, r10
    r8 = v5788;

    // 0x18142a14c: xor r8, rsi
    r8 = v5786;

    // 0x18142a153: mov rcx, r8
    rcx = v5799;

    // 0x18142a15a: mov rdx, r8
    rdx = v5799;

    // 0x18142a17f: mov r8, r10
    r8 = v5788;

    // 0x18142a182: xor r8, rax
    r8 = v5857;

    // 0x18142a189: mov rcx, r8
    rcx = v5868;

    // 0x18142a190: mov rsi, r8
    rsi = v5868;

    // 0x18142a1bb: mov r8, r10
    r8 = v5788;

    // 0x18142a1be: mov rbx, r10
    rbx = v5788;

    // 0x18142a1c1: xor r8, rdx
    r8 = v5924;

    // 0x18142a1c8: mov rcx, r8
    rcx = v5937;

    // 0x18142a1cf: mov r10, r8
    r10 = v5937;

    // 0x18142a1f4: mov r10, r15
    r10 = v4022;

    // 0x18142a207: sub r8, rdi
    r8 = v6008;

    // 0x18142a228: mov r10, rbx
    r10 = v5928;

    // 0x18142a22b: xor r10, rdx
    r10 = v6051;

    // 0x18142a232: mov rcx, r10
    rcx = v6062;

    // 0x18142a239: mov r11, r10
    r11 = v6062;

    // 0x18142a267: mov r11, rcx
    r11 = v6125;

    // 0x18142a278: mov rdx, rbx
    rdx = v5928;

    // 0x18142a27b: xor rdx, rax
    rdx = v6145;

    // 0x18142a282: mov rcx, rdx
    rcx = v6156;

    // 0x18142a289: mov r10, rdx
    r10 = v6156;

    // 0x18142a29d: add r8, rdi
    r8 = v5993;

    // 0x18142a2a0: sub r10, r8
    r10 = v6196;

    // 0x18142a2be: mov r10, qword ptr [rbp - 0x68]
    r10 = v3015;

    // 0x18142a2c2: mov rsi, r10
    rsi = v6235;

    // 0x18142a2c5: xor rsi, rdx
    rsi = t16;

    // 0x18142a2c8: imul rsi, rdx
    rsi = t17;

    // 0x18142a2cc: mov rcx, rsi
    rcx = v6246;

    // 0x18142a2cf: shr rcx, 0x3c
    rcx = t18;

    // 0x18142a2d3: mov rax, rsi
    rax = v6246;

    // 0x18142a2d6: shr rax, 0x20
    rax = t19;

    // 0x18142a2da: shr rax, cl
    rax = t20;

    // 0x18142a2dd: add r15, r8
    r15 = v6203;

    // 0x18142a2e0: xor rax, rsi
    rax = t21;

    // 0x18142a2e3: imul rax, rdx
    rax = t22;

    // 0x18142a2f1: mov rdi, r10
    rdi = v6235;

    // 0x18142a2f4: xor rdi, rsi
    rdi = t23;

    // 0x18142a2f7: imul rdi, rsi
    rdi = t24;

    // 0x18142a2fb: mov rcx, rdi
    rcx = v6305;

    // 0x18142a2fe: shr rcx, 0x3c
    rcx = t25;

    // 0x18142a302: mov rdx, rdi
    rdx = v6305;

    // 0x18142a305: shr rdx, 0x20
    rdx = t26;

    // 0x18142a309: shr rdx, cl
    rdx = t27;

    // 0x18142a30c: xor rdx, rdi
    rdx = t28;

    // 0x18142a30f: imul rdx, rsi
    rdx = t29;

    // 0x18142a313: xor rax, rdx
    rax = t30;

    // 0x18142a320: xor r11, rax
    r11 = t31;

    // 0x18142a331: mov rdi, r10
    rdi = v6235;

    // 0x18142a334: xor rdi, rsi
    rdi = t32;

    // 0x18142a337: imul rdi, rsi
    rdi = t33;

    // 0x18142a33b: mov rcx, rdi
    rcx = v6383;

    // 0x18142a33e: shr rcx, 0x3c
    rcx = t34;

    // 0x18142a342: mov rax, rdi
    rax = v6383;

    // 0x18142a345: shr rax, 0x20
    rax = t35;

    // 0x18142a349: shr rax, cl
    rax = t36;

    // 0x18142a34c: xor rax, rdi
    rax = t37;

    // 0x18142a34f: imul rax, rsi
    rax = t38;

    // 0x18142a353: xor rax, rdx
    rax = t39;

    // 0x18142a360: mov rdi, r10
    rdi = v6235;

    // 0x18142a363: mov rbx, r10
    rbx = v6235;

    // 0x18142a366: xor rdi, rsi
    rdi = t40;

    // 0x18142a369: imul rdi, rsi
    rdi = t41;

    // 0x18142a36d: mov rcx, rdi
    rcx = v6443;

    // 0x18142a370: shr rcx, 0x3c
    rcx = t42;

    // 0x18142a374: mov r8, rdi
    r8 = v6443;

    // 0x18142a377: shr r8, 0x20
    r8 = t43;

    // 0x18142a37b: shr r8, cl
    r8 = t44;

    // 0x18142a388: xor rcx, rax
    rcx = t45;

    // 0x18142a38f: xor r8, rdi
    r8 = t46;

    // 0x18142a392: imul r8, rsi
    r8 = t47;

    // 0x18142a396: xor r8, rdx
    r8 = t48;

    // 0x18142a3a3: xor rax, r8
    rax = t49;

    // 0x18142a3a6: mov rsi, rax
    rsi = v6512;

    // 0x18142a3bb: mov r8, qword ptr [rbp - 0x10]
    r8 = v2849;

    // 0x18142a3cf: sub r14, r15
    r14 = v6556;

    // 0x18142a3e0: mov rax, rcx
    rax = v6474;

    // 0x18142a3e3: or rax, r11
    rax = t50;

    // 0x18142a3e8: or rax, rsi
    rax = t51;

    // 0x18142a3eb: sete cl
    rcx = t52;

    // 0x18142a3ee: mov r10, rcx
    r10 = v6606;

    // 0x18142a3fb: mov rsi, rbx
    rsi = v6434;

    // 0x18142a3fe: xor rsi, rax
    rsi = t53;

    // 0x18142a401: imul rsi, rax
    rsi = t54;

    // 0x18142a405: mov rcx, rsi
    rcx = v6621;

    // 0x18142a408: shr rcx, 0x3c
    rcx = t55;

    // 0x18142a40c: mov rdi, rsi
    rdi = v6621;

    // 0x18142a40f: shr rdi, 0x20
    rdi = t56;

    // 0x18142a413: shr rdi, cl
    rdi = t57;

    // 0x18142a420: mov r11, qword ptr [rbp - 0x28]
    r11 = v4746;

    // 0x18142a432: xor rdi, rsi
    rdi = t58;

    // 0x18142a435: imul rdi, rax
    rdi = t59;

    // 0x18142a439: xor rdi, rdx
    rdi = t60;

    // 0x18142a443: mov rax, rdi
    rax = v6694;

    // 0x18142a44d: sub rax, r15
    rax = v6712;

    // 0x18142a457: sub rax, r14
    rax = v6725;

    // 0x18142a464: add rcx, rax
    rcx = t61;

    // 0x18142a47c: add rdx, rcx
    rdx = v6762;

    // 0x18142a490: sub rcx, rdx
    rcx = v6807;

    // 0x18142a4aa: mov rax, qword ptr [rbp - 0x70]
    rax = v3067;

    // 0x18142a4ae: mov edx, eax
    rdx = t62;

    // 0x18142a4b0: and edx, ecx
    rdx = t63;

    // 0x18142a4b8: mov r11d, eax
    r11 = t64;

    // 0x18142a4bb: mov r13, r12
    r13 = v5412;

    // 0x18142a4be: sub r11d, r13d
    r11 = t64;

    // 0x18142a4cd: and r11d, edx
    r11 = t65;

    // 0x18142a4d0: mov rsi, rax
    rsi = v6847;

    // 0x18142a4d3: mov r8, rax
    r8 = v6847;

    // 0x18142a4d6: shr rsi, 0x15
    rsi = t66;

    // 0x18142a4da: mov eax, esi
    rax = t67;

    // 0x18142a4e3: and eax, edx
    rax = t68;

    // 0x18142a4eb: mov rax, r12
    rax = v5412;

    // 0x18142a514: seta r15b
    r15 = t69;

    // 0x18142a518: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4885;

    // 0x18142a51c: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4908;

    // 0x18142a527: lea ecx, [r15 + rsi]
    rcx = t70;

    // 0x18142a52b: mov esi, ecx
    rsi = t70;

    // 0x18142a52d: sub esi, eax
    rsi = t70;

    // 0x18142a52f: sub esi, r14d
    rsi = t70;

    // 0x18142a532: mov edx, esi
    rdx = t70;

    // 0x18142a534: shl rsi, 0x15
    rsi = t71;

    // 0x18142a538: or r11, rsi
    r11 = t72;

    // 0x18142a540: and edx, esi
    rdx = t73;

    // 0x18142a542: shr r8, 0x2a
    r8 = t74;

    // 0x18142a546: mov edi, r8d
    rdi = t75;

    // 0x18142a549: mov r12, r8
    r12 = v7065;

    // 0x18142a553: and edi, esi
    rdi = t76;

    // 0x18142a55b: mov r8, r13
    r8 = v6870;

    // 0x18142a56b: sete r10b
    r10 = t77;

    // 0x18142a56f: mov ecx, r10d
    rcx = t78;

    // 0x18142a572: and ecx, r15d
    rcx = t79;

    // 0x18142a580: seta bl
    rbx = t80;

    // 0x18142a58d: mov rsi, qword ptr [rbp - 0x108]
    rsi = v5061;

    // 0x18142a594: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5031;

    // 0x18142a59f: or ecx, ebx
    rcx = t81;

    // 0x18142a5b8: add ecx, r12d
    rcx = t82;

    // 0x18142a5bb: mov eax, ecx
    rax = t82;

    // 0x18142a5bd: sub eax, r8d
    rax = t82;

    // 0x18142a5c0: sub eax, edx
    rax = t82;

    // 0x18142a5c2: mov edi, eax
    rdi = t82;

    // 0x18142a5c4: shl rax, 0x2a
    rax = t83;

    // 0x18142a5d2: and r11, r12
    r11 = t84;

    // 0x18142a5d5: or r11, rax
    r11 = t85;

    // 0x18142a5e0: and edi, eax
    rdi = t86;

    // 0x18142a5e2: mov r8, r13
    r8 = v6870;

    // 0x18142a5e9: mov r12, qword ptr [rbp - 0x70]
    r12 = v3067;

    // 0x18142a5ed: shr r12, 0x3f
    r12 = t87;

    // 0x18142a5f8: xor r8d, r12d
    r8 = t88;

    // 0x18142a601: seta al
    rax = t89;

    // 0x18142a60e: mov r13, qword ptr [rbp - 0xd8]
    r13 = v3054;

    // 0x18142a615: mov r12, qword ptr [rbp - 0xa0]
    r12 = v5123;

    // 0x18142a620: and r10b, r15b
    r10 = t90;

    // 0x18142a623: or bl, r10b
    rbx = t91;

    // 0x18142a62c: sete cl
    rcx = t92;

    // 0x18142a62f: and cl, bl
    rcx = t93;

    // 0x18142a637: or cl, al
    rcx = t94;

    // 0x18142a646: xor dl, r8b
    rdx = t95;

    // 0x18142a649: xor dl, cl
    rdx = t96;

    // 0x18142a64b: movzx eax, dl
    rax = t97;

    // 0x18142a64e: shl rax, 0x3f
    rax = t98;

    // 0x18142a652: btr r11, 0x3f
    r11 = t99;

    // 0x18142a657: or r11, rax
    r11 = t100;

    // 0x18142a664: mov rsi, r11
    rsi = v7498;

    // 0x18142a667: xor rsi, rdx
    rsi = t101;

    // 0x18142a66a: imul rsi, rdx
    rsi = t102;

    // 0x18142a66e: mov rcx, rsi
    rcx = v7516;

    // 0x18142a671: shr rcx, 0x3c
    rcx = t103;

    // 0x18142a675: mov rax, rsi
    rax = v7516;

    // 0x18142a678: shr rax, 0x20
    rax = t104;

    // 0x18142a67c: shr rax, cl
    rax = t105;

    // 0x18142a689: mov r8, r11
    r8 = v7498;

    // 0x18142a68c: xor r8, rdi
    r8 = t106;

    // 0x18142a68f: imul r8, rdi
    r8 = t107;

    // 0x18142a693: mov rcx, r8
    rcx = v7556;

    // 0x18142a696: shr rcx, 0x3c
    rcx = t108;

    // 0x18142a69a: mov r9, r8
    r9 = v7556;

    // 0x18142a69d: shr r9, 0x20
    r9 = t109;

    // 0x18142a6a1: shr r9, cl
    r9 = t110;

    // 0x18142a6a4: xor rax, rsi
    rax = t111;

    // 0x18142a6a7: imul rax, rdx
    rax = t112;

    // 0x18142a6ab: xor r9, r8
    r9 = t113;

    // 0x18142a6ae: imul r9, rdi
    r9 = t114;

    // 0x18142a6b2: xor r9, rax
    r9 = t115;

    // 0x18142a6c2: sete bl
    rbx = t116;

    // 0x18142a6d5: mov rsi, r11
    rsi = v7498;

    // 0x18142a6d8: xor rsi, rdx
    rsi = t117;

    // 0x18142a6db: imul rsi, rdx
    rsi = t118;

    // 0x18142a6df: mov rcx, rsi
    rcx = v7641;

    // 0x18142a6e2: shr rcx, 0x3c
    rcx = t119;

    // 0x18142a6e6: mov rdi, rsi
    rdi = v7641;

    // 0x18142a6e9: shr rdi, 0x20
    rdi = t120;

    // 0x18142a6ed: shr rdi, cl
    rdi = t121;

    // 0x18142a6f0: xor rdi, rsi
    rdi = t122;

    // 0x18142a6f3: imul rdi, rdx
    rdi = t123;

    // 0x18142a6f7: xor rdi, rax
    rdi = t124;

    // 0x18142a709: sete dl
    rdx = t125;

    // 0x18142a70c: mov r8, rdx
    r8 = v7705;

    // 0x18142a720: mov rsi, r11
    rsi = v7498;

    // 0x18142a723: xor rsi, rdx
    rsi = t126;

    // 0x18142a726: imul rsi, rdx
    rsi = t127;

    // 0x18142a72a: mov rcx, rsi
    rcx = v7731;

    // 0x18142a72d: shr rcx, 0x3c
    rcx = t128;

    // 0x18142a731: mov rdi, rsi
    rdi = v7731;

    // 0x18142a734: shr rdi, 0x20
    rdi = t129;

    // 0x18142a738: shr rdi, cl
    rdi = t130;

    // 0x18142a745: mov r9, qword ptr [rbp - 0x18]
    r9 = v5271;

    // 0x18142a749: mov r10, qword ptr [rbp - 0x38]
    r10 = v5391;

    // 0x18142a751: xor rdi, rsi
    rdi = t131;

    // 0x18142a754: imul rdi, rdx
    rdi = t132;

    // 0x18142a758: mov edx, ebx
    rdx = t133;

    // 0x18142a75a: and dl, r8b
    rdx = t134;

    // 0x18142a75d: and dl, byte ptr [rbp - 0x30]
    rdx = t135;

    // 0x18142a760: xor rdi, rax
    rdi = t136;

    // 0x18142a772: sete sil
    rsi = t137;

    // 0x18142a776: mov ebx, esi
    rbx = t138;

    // 0x18142a788: mov rdi, r11
    rdi = v7498;

    // 0x18142a78b: xor rdi, rsi
    rdi = t139;

    // 0x18142a78e: imul rdi, rsi
    rdi = t140;

    // 0x18142a792: mov rcx, rdi
    rcx = v7852;

    // 0x18142a795: shr rcx, 0x3c
    rcx = t141;

    // 0x18142a799: mov r8, rdi
    r8 = v7852;

    // 0x18142a79c: shr r8, 0x20
    r8 = t142;

    // 0x18142a7a0: shr r8, cl
    r8 = t143;

    // 0x18142a7a3: xor r8, rdi
    r8 = t144;

    // 0x18142a7a6: imul r8, rsi
    r8 = t145;

    // 0x18142a7aa: xor r8, rax
    r8 = t146;

    // 0x18142a7b4: mov rax, r8
    rax = v7892;

    // 0x18142a7b7: sub rax, qword ptr [rbp - 0x168]
    rax = v7910;

    // 0x18142a7be: mov rsi, qword ptr [rbp - 0x160]
    rsi = v6830;

    // 0x18142a7c5: sub rax, rsi
    rax = v7912;

    // 0x18142a7d2: add rcx, rax
    rcx = t147;

    // 0x18142a7d5: mov rax, qword ptr [rbp - 0x170]
    rax = v6275;

    // 0x18142a7dc: add rax, qword ptr [rbp - 0x158]
    rax = v2792;

    // 0x18142a7e3: add rax, qword ptr [rbp - 0x180]
    rax = v7942;

    // 0x18142a7ea: add rax, qword ptr [rbp - 0x178]
    rax = v7950;

    // 0x18142a7f1: add rax, rsi
    rax = v7958;

    // 0x18142a7f4: mov rsi, rax
    rsi = v7966;

    // 0x18142a80d: mov r9, rdx
    r9 = v7988;

    // 0x18142a814: add rax, rcx
    rax = v7978;

    // 0x18142a81b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3002;

    // 0x18142a81f: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5325;

    // 0x18142a826: sub rcx, rsi
    rcx = t148;

    // 0x18142a833: add rax, rcx
    rax = t149;

    // 0x18142a836: mov r8, qword ptr [rbp - 0x188]
    r8 = v6512;

    // 0x18142a83d: or r8, qword ptr [rbp - 0x78]
    r8 = t150;

    // 0x18142a856: or r8, qword ptr [rbp - 0x80]
    r8 = t151;

    // 0x18142a85a: setne bl
    rbx = t152;

    // 0x18142a86a: or bl, dl
    rbx = t153;

    // 0x18142a86c: and bl, cl
    rbx = t154;

    // 0x18142a86e: mov rsi, r9
    rsi = v7999;

    // 0x18142a871: or rsi, qword ptr [rbp - 0x10]
    rsi = v6817;

    // 0x18142a875: movzx ecx, bl
    rcx = t155;

    // 0x18142a87c: mov rdx, rsi
    rdx = v8128;

    // 0x18142a87f: or rdx, rcx
    rdx = v8137;

    // 0x18142a889: imul rax, rdx
    rax = t156;

    // 0x18142a88d: add r8, rax
    r8 = t157;

    // 0x18142a894: or rdi, qword ptr [rbp - 0xb0]
    rdi = v2911;

    // 0x18142a8a2: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3080;

    // 0x18142a8a9: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3015;

    // 0x18142a8ad: sub rdx, r13
    rdx = t158;

    // 0x18142a8b0: mov r10, qword ptr [rbp - 0x100]
    r10 = v5828;

    // 0x18142a8ba: mov r14, qword ptr [rbp - 0x40]
    r14 = v6125;

    // 0x18142a8c1: mov rcx, rdi
    rcx = v8234;

    // 0x18142a8cc: mov r8, qword ptr [rbp - 0x20]
    r8 = v4885;

    // 0x18142a8d0: sub r8, r13
    r8 = t159;

    // 0x18142a8d7: sub r8, rcx
    r8 = v8260;

    // 0x18142a8da: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v6566;

    // 0x18142a8e5: lea rax, [rcx + r13]
    rax = v8211;

    // 0x18142a8e9: add rax, r8
    rax = v8293;

    // 0x18142a8ec: add r8, rcx
    r8 = v8254;

    // 0x18142a8fe: sub rcx, r8
    rcx = v8313;

    // 0x18142a901: sub rcx, r13
    rcx = t160;

    // 0x18142a90e: add r9, rcx
    r9 = t161;

    // 0x18142a911: mov rcx, rdx
    rcx = v8215;

    // 0x18142a914: sub rcx, r8
    rcx = v8343;

    // 0x18142a917: mov r13, qword ptr [rbp - 0x190]
    r13 = v6665;

    // 0x18142a922: add rax, r9
    rax = v8295;

    // 0x18142a925: sub rcx, r9
    rcx = v8345;

    // 0x18142a928: mov r8, rsi
    r8 = v8128;

    // 0x18142a92f: add rcx, rax
    rcx = v8359;

    // 0x18142a936: mov r15, qword ptr [rbp - 0x140]
    r15 = v3041;

    // 0x18142a93d: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v4160;

    // 0x18142a944: sub r15, rsi
    r15 = v8400;

    // 0x18142a947: mov rax, rdi
    rax = v8234;

    // 0x18142a94e: mov rcx, r13
    rcx = v8353;

    // 0x18142a951: or rcx, rbx
    rcx = v8287;

    // 0x18142a954: mov rdi, rbx
    rdi = v8287;

    // 0x18142a957: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5061;

    // 0x18142a95e: sub rdx, rsi
    rdx = v8429;

    // 0x18142a961: sub rdx, rax
    rdx = v8431;

    // 0x18142a96c: sub r15, rax
    r15 = v8404;

    // 0x18142a96f: add rcx, rdx
    rcx = v8447;

    // 0x18142a972: sub r15, rdx
    r15 = v8453;

    // 0x18142a979: mov rsi, r8
    rsi = v8375;

    // 0x18142a983: add r15, rcx
    r15 = v8461;

    // 0x18142a986: mov rax, qword ptr [rbp - 0xd8]
    rax = v3054;

    // 0x18142a98d: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2805;

    // 0x18142a994: sub rax, rcx
    rax = t162;

    // 0x18142a997: mov r8, r10
    r8 = v8223;

    // 0x18142a99e: add rcx, r8
    rcx = v8504;

    // 0x18142a9a1: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3349;

    // 0x18142a9a8: sub rdx, rcx
    rdx = t163;

    // 0x18142a9b0: add r8, rdx
    r8 = v8538;

    // 0x18142a9b3: sub rax, r8
    rax = v8506;

    // 0x18142a9c0: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2807;

    // 0x18142a9ca: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3028;

    // 0x18142a9d1: mov r9, rbx
    r9 = v8569;

    // 0x18142a9d4: sub r9, rcx
    r9 = t164;

    // 0x18142a9d7: add r9, r8
    r9 = t165;

    // 0x18142a9da: mov r10, rax
    r10 = v8550;

    // 0x18142a9e1: sub r9, rdx
    r9 = v8581;

    // 0x18142a9e4: sub r9, r10
    r9 = v8595;

    // 0x18142a9f1: add r8, r9
    r8 = t166;

    // 0x18142aa06: sub r9, rcx
    r9 = t167;

    // 0x18142aa09: sub r9, rdx
    r9 = v8631;

    // 0x18142aa0c: sub r9, r10
    r9 = v8639;

    // 0x18142aa0f: sub r9, r8
    r9 = v8647;

    // 0x18142aa1c: add rbx, r9
    rbx = t168;

    // 0x18142aa1f: add r8, r10
    r8 = v8591;

    // 0x18142aa22: add rdx, rcx
    rdx = v8520;

    // 0x18142aa25: sub rax, r8
    rax = v8550;

    // 0x18142aa28: add rdx, r8
    rdx = v8681;

    // 0x18142aa2f: sub rax, rbx
    rax = v8689;

    // 0x18142aa32: add rdx, rbx
    rdx = v8697;

    // 0x18142aa39: add rdx, rax
    rdx = v8717;

    // 0x18142aa49: mov r9, qword ptr [rbp - 0x60]
    r9 = v3093;

    // 0x18142aa4d: mov rcx, r9
    rcx = v8746;

    // 0x18142aa50: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3067;

    // 0x18142aa54: sub rcx, rsi
    rcx = t169;

    // 0x18142aa57: add rcx, rax
    rcx = t170;

    // 0x18142aa64: add r8, rcx
    r8 = t171;

    // 0x18142aa79: mov rdi, r9
    rdi = v8746;

    // 0x18142aa7c: lea rax, [r8 + rsi]
    rax = v8750;

    // 0x18142aa80: sub rcx, rax
    rcx = t172;

    // 0x18142aa8d: add r9, rcx
    r9 = t173;

    // 0x18142aa94: add rax, r9
    rax = v8790;

    // 0x18142aa97: add r9, r8
    r9 = v8778;

    // 0x18142aaa4: imul rcx, rsi
    rcx = t174;

    // 0x18142aaa8: sub rcx, r9
    rcx = v8832;

    // 0x18142aab5: add rbx, rcx
    rbx = t175;

    // 0x18142aac2: mov r10, r11
    r10 = v7498;

    // 0x18142aac5: xor r10, r9
    r10 = t176;

    // 0x18142aac8: imul r10, r9
    r10 = t177;

    // 0x18142aacc: mov rcx, r10
    rcx = v8865;

    // 0x18142aacf: shr rcx, 0x3c
    rcx = t178;

    // 0x18142aad3: mov r8, r10
    r8 = v8865;

    // 0x18142aad6: shr r8, 0x20
    r8 = t179;

    // 0x18142aada: shr r8, cl
    r8 = t180;

    // 0x18142aadd: mov r12, qword ptr [rbp - 0x10]
    r12 = v6817;

    // 0x18142aae5: add rbx, rax
    rbx = v8814;

    // 0x18142aae8: xor r8, r10
    r8 = t181;

    // 0x18142aaeb: imul r8, r9
    r8 = t182;

    // 0x18142aaf9: xor r11, rax
    r11 = t183;

    // 0x18142aafc: imul r11, rax
    r11 = t184;

    // 0x18142ab00: mov rcx, r11
    rcx = v8928;

    // 0x18142ab03: shr rcx, 0x3c
    rcx = t185;

    // 0x18142ab07: mov r9, r11
    r9 = v8928;

    // 0x18142ab0a: shr r9, 0x20
    r9 = t186;

    // 0x18142ab0e: shr r9, cl
    r9 = t187;

    // 0x18142ab11: xor r9, r11
    r9 = t188;

    // 0x18142ab14: imul r9, rax
    r9 = t189;

    // 0x18142ab18: xor r9, r8
    r9 = t190;

    // 0x18142ab25: xor rax, r9
    rax = t191;

    // 0x18142ab32: add rcx, rax
    rcx = t192;

    // 0x18142ab35: lea eax, [rcx + rsi]
    rax = t193;

    // 0x18142ab3e: and eax, r9d
    rax = t194;

    // 0x18142ab41: mov r14, rcx
    r14 = v8986;

    // 0x18142ab44: shr r14, 0x15
    r14 = t195;

    // 0x18142ab51: seta r8b
    r8 = t196;

    // 0x18142ab55: add r14d, r8d
    r14 = t197;

    // 0x18142ab58: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v6911;

    // 0x18142ab5f: add esi, r14d
    rsi = t198;

    // 0x18142ab62: mov r10d, esi
    r10 = t198;

    // 0x18142ab65: shl rsi, 0x15
    rsi = t199;

    // 0x18142ab69: or rax, rsi
    rax = t200;

    // 0x18142ab6c: and r10d, r9d
    r10 = t201;

    // 0x18142ab6f: mov r11, rcx
    r11 = v8986;

    // 0x18142ab72: shr r11, 0x2a
    r11 = t202;

    // 0x18142ab80: seta r9b
    r9 = t203;

    // 0x18142ab8e: sete r10b
    r10 = t204;

    // 0x18142ab92: mov r14d, r10d
    r14 = t205;

    // 0x18142ab95: and r14d, r8d
    r14 = t206;

    // 0x18142ab98: or r14d, r9d
    r14 = t207;

    // 0x18142ab9b: add r14d, r11d
    r14 = t208;

    // 0x18142aba8: and rax, rsi
    rax = t209;

    // 0x18142abab: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v7065;

    // 0x18142abb2: add esi, r14d
    rsi = t210;

    // 0x18142abbb: and r11d, esi
    r11 = t211;

    // 0x18142abbe: shl rsi, 0x2a
    rsi = t212;

    // 0x18142abc2: or rax, rsi
    rax = t213;

    // 0x18142abc5: shr rcx, 0x3f
    rcx = t214;

    // 0x18142abc9: xor ecx, dword ptr [rbp - 0x198]
    rcx = t215;

    // 0x18142abd6: mov r11, qword ptr [rbp - 0x1c8]
    r11 = v2673;

    // 0x18142abdd: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8012;

    // 0x18142abe4: mov rsi, qword ptr [rbp - 0x78]
    rsi = v8174;

    // 0x18142abec: mov rsi, qword ptr [rbp - 0x68]
    rsi = v8381;

    // 0x18142abff: seta sil
    rsi = t216;

    // 0x18142ac03: and r10b, r8b
    r10 = t217;

    // 0x18142ac06: or r9b, r10b
    r9 = t218;

    // 0x18142ac10: sete r8b
    r8 = t219;

    // 0x18142ac14: and r8b, r9b
    r8 = t220;

    // 0x18142ac17: or r8b, sil
    r8 = t221;

    // 0x18142ac1a: xor r8b, cl
    r8 = t222;

    // 0x18142ac1d: movzx ecx, r8b
    rcx = t223;

    // 0x18142ac21: shl rcx, 0x3f
    rcx = t224;

    // 0x18142ac25: btr rax, 0x3f
    rax = t225;

    // 0x18142ac2a: or rax, rcx
    rax = t226;

    // 0x18142ac37: imul rcx, rax
    rcx = t227;

    // 0x18142ac3b: sub rcx, rbx
    rcx = t228;

    // 0x18142ac3e: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7988;

    // 0x18142ac46: add rcx, rbx
    rcx = v8900;

    // 0x18142ac50: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8260;

    // 0x18142ac54: mov r15, qword ptr [rbp - 0xf8]
    r15 = v6566;

    // 0x18142ac6d: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3080;

    // 0x18142ac74: sub rax, rsi
    rax = t229;

    // 0x18142ac77: sub rax, rcx
    rax = v9399;

    // 0x18142ac7a: mov rdi, rcx
    rdi = v9387;

    // 0x18142ac87: add rcx, rax
    rcx = t230;

    // 0x18142ac8e: add rcx, rdi
    rcx = v9415;

    // 0x18142ac9b: imul rax, rsi
    rax = t231;

    // 0x18142ac9f: sub rax, rcx
    rax = v9441;

    // 0x18142aca6: add rax, rcx
    rax = v9431;

    // 0x18142aca9: add rsi, rax
    rsi = v9397;

    // 0x18142acb3: add rax, rsi
    rax = v9465;

    // 0x18142acc7: mov r14, qword ptr [rbp - 0xd8]
    r14 = v3054;

    // 0x18142acce: and rcx, r14
    rcx = t232;

    // 0x18142acd1: add rcx, rcx
    rcx = t233;

    // 0x18142acde: add rax, r14
    rax = t234;

    // 0x18142ace1: mov rsi, rax
    rsi = v9525;

    // 0x18142ace4: sub rax, rcx
    rax = t235;

    // 0x18142ace7: mov rbx, qword ptr [rbp - 0x1d8]
    rbx = v3095;

    // 0x18142acee: mov r10, qword ptr [rbp - 0x130]
    r10 = v3108;

    // 0x18142acf5: sub rbx, r10
    rbx = t236;

    // 0x18142acf8: mov rdi, qword ptr [rbp - 0x80]
    rdi = v8234;

    // 0x18142ad0a: mov r9, r14
    r9 = v9506;

    // 0x18142ad0d: and r9, r8
    r9 = t237;

    // 0x18142ad10: and rsi, r8
    rsi = t238;

    // 0x18142ad13: mov rcx, r14
    rcx = v9506;

    // 0x18142ad16: shr rcx, 0x23
    rcx = t239;

    // 0x18142ad1a: shr r14, 0x22
    r14 = t240;

    // 0x18142ad1e: and r14d, 0x1de8939
    r14 = t241;

    // 0x18142ad28: adc ecx, 0
    rcx = t242;

    // 0x18142ad2b: and rax, r8
    rax = t243;

    // 0x18142ad31: sbb ecx, r14d
    rcx = t244;

    // 0x18142ad34: add ecx, 0x10ef449c
    rcx = t245;

    // 0x18142ad3a: shl rcx, 0x23
    rcx = t246;

    // 0x18142ad3e: or rcx, rax
    rcx = t247;

    // 0x18142ad4b: imul rax, rcx
    rax = t248;

    // 0x18142ad4f: mov rsi, rcx
    rsi = v9660;

    // 0x18142ad52: sub rsi, r10
    rsi = t249;

    // 0x18142ad55: mov r12, r15
    r12 = v9385;

    // 0x18142ad58: mov r8, r15
    r8 = v9385;

    // 0x18142ad5f: sub rsi, rdi
    rsi = v9675;

    // 0x18142ad62: sub rbx, rdi
    rbx = v9547;

    // 0x18142ad65: lea rcx, [rdi + r10]
    rcx = v9545;

    // 0x18142ad6d: add rcx, rsi
    rcx = v9707;

    // 0x18142ad70: sub rbx, rsi
    rbx = v9699;

    // 0x18142ad73: sub rax, r10
    rax = t250;

    // 0x18142ad76: sub rax, r8
    rax = v9729;

    // 0x18142ad7d: mov r15, r13
    r15 = v8353;

    // 0x18142ad80: add rax, r8
    rax = v9687;

    // 0x18142ad89: mov r13, qword ptr [rbp - 0x40]
    r13 = v6125;

    // 0x18142ad8d: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v8193;

    // 0x18142ad94: or rdx, r13
    rdx = v9763;

    // 0x18142ada1: mov r8, qword ptr [rbp - 0x110]
    r8 = v3147;

    // 0x18142adac: sub r8, rdi
    r8 = v9774;

    // 0x18142adb3: mov r14, qword ptr [rbp - 0x28]
    r14 = v4746;

    // 0x18142adb7: sub r14, rdi
    r14 = v9792;

    // 0x18142adba: add rdi, r8
    rdi = v9788;

    // 0x18142adbd: sub r14, r8
    r14 = v9794;

    // 0x18142add3: sub r9, rdi
    r9 = v9820;

    // 0x18142add6: sub r9, r14
    r9 = v9828;

    // 0x18142ade6: add r10, rax
    r10 = v9545;

    // 0x18142adec: mov rdx, qword ptr [rbp - 0x88]
    rdx = v8375;

    // 0x18142adfb: sub rsi, rdi
    rsi = v9776;

    // 0x18142adfe: sub rsi, r14
    rsi = v9880;

    // 0x18142ae01: sub rsi, r8
    rsi = v9888;

    // 0x18142ae08: or rdx, r15
    rdx = v9749;

    // 0x18142ae0f: add rdx, rcx
    rdx = v9713;

    // 0x18142ae19: add rax, r10
    rax = v9854;

    // 0x18142ae23: mov al, byte ptr [rbp - 1]
    rax = t251;

    // 0x18142ae26: or al, byte ptr [rbp - 0x48]
    rax = t252;

    // 0x18142ae2f: mov rbx, qword ptr [rbp - 0x38]
    rbx = v7988;

    // 0x18142ae33: or rax, rbx
    rax = v9968;

    // 0x18142ae40: imul rcx, rax
    rcx = v9984;

    // 0x18142ae51: imul rdx, qword ptr [rbp - 0x138]
    rdx = v3121;

    // 0x18142ae60: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2805;

    // 0x18142ae67: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3041;

    // 0x18142ae6e: sub rcx, rdx
    rcx = t253;

    // 0x18142ae71: imul rcx, qword ptr [rbp - 0xa8]
    rcx = t254;

    // 0x18142ae79: add rcx, rdx
    rcx = t255;

    // 0x18142ae8d: imul rcx, rax
    rcx = v10050;

    // 0x18142ae9e: imul rdx, qword ptr [rbp - 0x148]
    rdx = v3134;

    // 0x18142aeb1: add rcx, r8
    rcx = v9876;

    // 0x18142aeb4: add rsi, rcx
    rsi = v10083;

    // 0x18142aec8: imul rcx, rax
    rcx = v10110;

    // 0x18142aed9: imul rax, qword ptr [rbp - 0x150]
    rax = v3160;

    // 0x18142aee1: mov rdi, qword ptr [rbp - 0x1e0]
    rdi = v3186;

    // 0x18142aef9: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v3173;

    // 0x18142af1a: mov rax, qword ptr [rbp - 0xb8]
    rax = v2807;

    // 0x18142af21: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4093;

    // 0x18142af27: or eax, dword ptr [rbp - 0x58]
    rax = t256;

    // 0x18142af2a: mov rcx, rax
    rcx = v10193;

    // 0x18142af2d: mov eax, dword ptr [rbp - 0xe8]
    rax = t257;

    // 0x18142af33: and al, byte ptr [rbp - 0x90]
    rax = t258;

    // 0x18142af39: and al, dil
    rax = t259;

    // 0x18142af3f: mov rax, qword ptr [rbp - 0x98]
    rax = v7705;

    // 0x18142af48: or eax, ecx
    rax = t256;

    // 0x18142af4e: mul rdx
    rax = t260;
    rdx = t261;

    // 0x18142af51: or rdx, rsi
    rdx = v10242;

    // 0x18142af54: add rax, qword ptr [rbp - 0x118]
    rax = t262;

    // 0x18142af5b: adc rdx, qword ptr [rbp - 0x128]
    rdx = t263;

    // 0x18142af70: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v5648;

    // 0x18142af77: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v6694;

    // 0x18142af7e: sub rdx, rcx
    rdx = t264;

    // 0x18142af8b: add rax, rdx
    rax = t265;

    // 0x18142af92: add rax, rcx
    rax = v10291;

    // 0x18142afa2: mov r10, qword ptr [rbp - 0x10]
    r10 = v6817;

    // 0x18142afaa: mov rdi, qword ptr [rbp - 0x158]
    rdi = v2792;

    // 0x18142afb1: lea rdx, [rcx + rdi]
    rdx = v10341;

    // 0x18142afc8: add rax, rcx
    rax = v10363;

    // 0x18142afdc: add rcx, rsi
    rcx = v10381;

    // 0x18142aff3: add rax, qword ptr [rbp - 0xa0]
    rax = t266;

    // 0x18142b00b: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5828;

    // 0x18142b02e: add rcx, rdx
    rcx = v10455;

    // 0x18142b036: sub rdx, rcx
    rdx = v10451;

    // 0x18142b039: mov rsi, rdx
    rsi = v10469;

    // 0x18142b040: sub rdx, rsi
    rdx = v10469;

    // 0x18142b04d: add rdi, rdx
    rdi = v10491;

    // 0x18142b054: sub rdx, rdi
    rdx = v10483;

    // 0x18142b061: add r8, rdx
    r8 = v10513;

    // 0x18142b068: sub rdx, r8
    rdx = v10505;

    // 0x18142b075: add r9, rdx
    r9 = v10535;

    // 0x18142b07c: sub rdx, r9
    rdx = v10527;

    // 0x18142b089: add r10, rdx
    r10 = v10557;

    // 0x18142b090: add rax, qword ptr [rbp - 0xd0]
    rax = v3028;

    // 0x18142b097: add rax, rcx
    rax = v10571;

    // 0x18142b09a: add rax, rsi
    rax = v10579;

    // 0x18142b09d: add rax, rdi
    rax = v10587;

    // 0x18142b0a0: add rax, r8
    rax = v10595;

    // 0x18142b0a3: add rax, r9
    rax = v10603;

    // 0x18142b0a6: add rax, r10
    rax = v10611;

    // 0x18142b0ba: mov r12, r11
    r12 = v9214;

    // 0x18142b0c4: pop rbp
    rbp = v2057;

    // 0x1803f02d8: mov rsp, r12
    rsp = v10645;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9229;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9242;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8494;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8729;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v9364;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9485;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9919;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9938;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v10000;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v10031;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v10066;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10091;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v10126;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t267;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v10679;

    // 0x180019c53: mov rbp, rdx
    rbp = v10689;

    // 0x180019c56: mov rsi, rcx
    rsi = v10687;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v7764;

    // 0x180019c6b: mov rdi, r9
    rdi = v10701;

    // 0x180019c6e: imul rdi, rdx
    rdi = t268;

    // 0x180019c72: mov r8, rdi
    r8 = v10868;

    // 0x180019c75: shr r8, 0x20
    r8 = t269;

    // 0x180019c79: mov rcx, rdi
    rcx = v10868;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t270;

    // 0x180019c80: shr r8, cl
    r8 = t271;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v10907;

    // 0x180019c97: sub rcx, r12
    rcx = v10909;

    // 0x180019ca3: xor rdi, r8
    rdi = t272;

    // 0x180019ca6: imul rdi, rdx
    rdi = t273;

    // 0x180019caa: xor rdi, r9
    rdi = t274;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v10905;

    // 0x180019cb8: sub rcx, r13
    rcx = v10959;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v10862;

    // 0x180019cc4: sub rax, r13
    rax = v10907;

    // 0x180019cd1: imul rcx, rdi
    rcx = t275;

    // 0x180019cdf: xor r15, rcx
    r15 = t276;

    // 0x180019ce7: mov rbp, rax
    rbp = v10982;

    // 0x180019cea: mov ecx, r15d
    rcx = t277;

    // 0x180019cfa: imul rcx, rdi
    rcx = t278;

    // 0x180019d08: xor rdx, rcx
    rdx = t279;

    // 0x180019d0b: mov rcx, rdx
    rcx = v11036;

    // 0x180019d0e: xor rcx, rbp
    rcx = v11043;

    // 0x180019d11: add rbp, rax
    rbp = v10982;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v10980;

    // 0x180019d23: cmova rbp, rdx
    rbp = t280;

    // 0x180019d31: imul rax, rdi
    rax = t281;

    // 0x180019d44: xor rcx, r9
    rcx = t282;

    // 0x180019d47: xor rcx, rax
    rcx = t283;

    // 0x180019d54: imul rax, rdi
    rax = t284;

    // 0x180019d5f: sub r8, rax
    r8 = t285;

    // 0x180019d62: mov rdx, rbp
    rdx = v11089;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t286;
    *(uint8_t*)0x7fff001fee4e = t287;
    *(uint8_t*)0x7fff001fee4d = t288;
    *(uint8_t*)0x7fff001fee4c = t289;
    *(uint8_t*)0x7fff001fee4b = t290;
    *(uint8_t*)0x7fff001fee4a = t291;
    *(uint8_t*)0x7fff001fee49 = t292;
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
    *(uint8_t*)0x7fff001fee7f = t293;
    *(uint8_t*)0x7fff001fee7e = t294;
    *(uint8_t*)0x7fff001fee7d = t295;
    *(uint8_t*)0x7fff001fee7c = t296;
    *(uint8_t*)0x7fff001fee7b = t297;
    *(uint8_t*)0x7fff001fee7a = t298;
    *(uint8_t*)0x7fff001fee79 = t299;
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
    *(uint8_t*)0x7fff001fee27 = t300;
    *(uint8_t*)0x7fff001fee26 = t301;
    *(uint8_t*)0x7fff001fee25 = t302;
    *(uint8_t*)0x7fff001fee24 = t303;
    *(uint8_t*)0x7fff001fee23 = t304;
    *(uint8_t*)0x7fff001fee22 = t305;
    *(uint8_t*)0x7fff001fee21 = t306;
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
    *(uint8_t*)0x7fff001feebf = t307;
    *(uint8_t*)0x7fff001feebe = t308;
    *(uint8_t*)0x7fff001feebd = t309;
    *(uint8_t*)0x7fff001feebc = t310;
    *(uint8_t*)0x7fff001feebb = t311;
    *(uint8_t*)0x7fff001feeba = t312;
    *(uint8_t*)0x7fff001feeb9 = t313;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t314;
    *(uint8_t*)0x7fff001feec6 = t315;
    *(uint8_t*)0x7fff001feec5 = t316;
    *(uint8_t*)0x7fff001feec4 = t317;
    *(uint8_t*)0x7fff001feec3 = t318;
    *(uint8_t*)0x7fff001feec2 = t319;
    *(uint8_t*)0x7fff001feec1 = t320;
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
    *(uint8_t*)0x7fff001feee7 = t321;
    *(uint8_t*)0x7fff001feee6 = t322;
    *(uint8_t*)0x7fff001feee5 = t323;
    *(uint8_t*)0x7fff001feee4 = t324;
    *(uint8_t*)0x7fff001feee3 = t325;
    *(uint8_t*)0x7fff001feee2 = t326;
    *(uint8_t*)0x7fff001feee1 = t327;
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
    *(uint8_t*)0x7fff001feeff = t328;
    *(uint8_t*)0x7fff001feefe = t329;
    *(uint8_t*)0x7fff001feefd = t330;
    *(uint8_t*)0x7fff001feefc = t331;
    *(uint8_t*)0x7fff001feefb = t332;
    *(uint8_t*)0x7fff001feefa = t333;
    *(uint8_t*)0x7fff001feef9 = t334;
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
    *(uint8_t*)0x7fff001fef0f = t335;
    *(uint8_t*)0x7fff001fef0e = t336;
    *(uint8_t*)0x7fff001fef0d = t337;
    *(uint8_t*)0x7fff001fef0c = t338;
    *(uint8_t*)0x7fff001fef0b = t339;
    *(uint8_t*)0x7fff001fef0a = t340;
    *(uint8_t*)0x7fff001fef09 = t341;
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
    *(uint8_t*)0x7fff001fef37 = t342;
    *(uint8_t*)0x7fff001fef36 = t343;
    *(uint8_t*)0x7fff001fef35 = t344;
    *(uint8_t*)0x7fff001fef34 = t345;
    *(uint8_t*)0x7fff001fef33 = t346;
    *(uint8_t*)0x7fff001fef32 = t347;
    *(uint8_t*)0x7fff001fef31 = t348;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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
    *(uint8_t*)0x7fff001fef67 = t349;
    *(uint8_t*)0x7fff001fef66 = t350;
    *(uint8_t*)0x7fff001fef65 = t351;
    *(uint8_t*)0x7fff001fef64 = t352;
    *(uint8_t*)0x7fff001fef63 = t353;
    *(uint8_t*)0x7fff001fef62 = t354;
    *(uint8_t*)0x7fff001fef61 = t355;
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
    *(uint8_t*)0x7fff001fef7f = t356;
    *(uint8_t*)0x7fff001fef7e = t357;
    *(uint8_t*)0x7fff001fef7d = t358;
    *(uint8_t*)0x7fff001fef7c = t359;
    *(uint8_t*)0x7fff001fef7b = t360;
    *(uint8_t*)0x7fff001fef7a = t361;
    *(uint8_t*)0x7fff001fef79 = t362;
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
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t363;
    *(uint8_t*)0x7fff001fefbe = t364;
    *(uint8_t*)0x7fff001fefbd = t365;
    *(uint8_t*)0x7fff001fefbc = t366;
    *(uint8_t*)0x7fff001fefbb = t367;
    *(uint8_t*)0x7fff001fefba = t368;
    *(uint8_t*)0x7fff001fefb9 = t369;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c4c2e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180bff5bd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180bff5ce: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181429730: push rbp
    *(uint8_t*)0x7fff001fee37 = t363;
    *(uint8_t*)0x7fff001fee36 = t364;
    *(uint8_t*)0x7fff001fee35 = t365;
    *(uint8_t*)0x7fff001fee34 = t366;
    *(uint8_t*)0x7fff001fee33 = t367;
    *(uint8_t*)0x7fff001fee32 = t368;
    *(uint8_t*)0x7fff001fee31 = t369;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18142973f: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x47;
    *(uint8_t*)0x7fff001fecde = 0xe7;
    *(uint8_t*)0x7fff001fecdd = 0xc2;
    *(uint8_t*)0x7fff001fecdc = 0x98;
    *(uint8_t*)0x7fff001fecdb = 0x76;
    *(uint8_t*)0x7fff001fecda = 0xfe;
    *(uint8_t*)0x7fff001fecd9 = 0xfd;
    *(uint64_t*)0x7fff001fecd8 = v2792;

    // 0x18142976d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd1755a4079a40563;

    // 0x181429780: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd1755a4079a40564;

    // 0x18142978a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2849;

    // 0x18142979a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xdfd145ddfb8dbdb2;

    // 0x1814297a1: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2881;

    // 0x1814297b1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xdfd145ddfb8dbdb1;

    // 0x1814297bb: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v2911;

    // 0x1814297f5: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t370;
    *(uint8_t*)0x7fff001fed6e = t371;
    *(uint8_t*)0x7fff001fed6d = t372;
    *(uint8_t*)0x7fff001fed6c = t373;
    *(uint8_t*)0x7fff001fed6b = t374;
    *(uint8_t*)0x7fff001fed6a = t375;
    *(uint8_t*)0x7fff001fed69 = t376;
    *(uint64_t*)0x7fff001fed68 = v2805;

    // 0x181429804: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t377;
    *(uint8_t*)0x7fff001fedee = t378;
    *(uint8_t*)0x7fff001feded = t379;
    *(uint8_t*)0x7fff001fedec = t380;
    *(uint8_t*)0x7fff001fedeb = t381;
    *(uint8_t*)0x7fff001fedea = t382;
    *(uint8_t*)0x7fff001fede9 = t383;
    *(uint64_t*)0x7fff001fede8 = v3002;

    // 0x18142980d: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t384;
    *(uint8_t*)0x7fff001fedce = t385;
    *(uint8_t*)0x7fff001fedcd = t386;
    *(uint8_t*)0x7fff001fedcc = t387;
    *(uint8_t*)0x7fff001fedcb = t388;
    *(uint8_t*)0x7fff001fedca = t389;
    *(uint8_t*)0x7fff001fedc9 = t390;
    *(uint64_t*)0x7fff001fedc8 = v3015;

    // 0x181429816: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x7f;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xb6;
    *(uint64_t*)0x7fff001fed60 = v3028;

    // 0x181429822: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t391;
    *(uint8_t*)0x7fff001fecf6 = t392;
    *(uint8_t*)0x7fff001fecf5 = t393;
    *(uint8_t*)0x7fff001fecf4 = t394;
    *(uint8_t*)0x7fff001fecf3 = t395;
    *(uint8_t*)0x7fff001fecf2 = t396;
    *(uint8_t*)0x7fff001fecf1 = t397;
    *(uint64_t*)0x7fff001fecf0 = v3041;

    // 0x181429831: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t398;
    *(uint8_t*)0x7fff001fed5e = t399;
    *(uint8_t*)0x7fff001fed5d = t400;
    *(uint8_t*)0x7fff001fed5c = t401;
    *(uint8_t*)0x7fff001fed5b = t402;
    *(uint8_t*)0x7fff001fed5a = t403;
    *(uint8_t*)0x7fff001fed59 = t404;
    *(uint64_t*)0x7fff001fed58 = v3054;

    // 0x181429840: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t405;
    *(uint8_t*)0x7fff001fedc6 = t406;
    *(uint8_t*)0x7fff001fedc5 = t407;
    *(uint8_t*)0x7fff001fedc4 = t408;
    *(uint8_t*)0x7fff001fedc3 = t409;
    *(uint8_t*)0x7fff001fedc2 = t410;
    *(uint8_t*)0x7fff001fedc1 = t411;
    *(uint64_t*)0x7fff001fedc0 = v3067;

    // 0x18142984c: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t412;
    *(uint8_t*)0x7fff001fed76 = t413;
    *(uint8_t*)0x7fff001fed75 = t414;
    *(uint8_t*)0x7fff001fed74 = t415;
    *(uint8_t*)0x7fff001fed73 = t416;
    *(uint8_t*)0x7fff001fed72 = t417;
    *(uint8_t*)0x7fff001fed71 = t418;
    *(uint64_t*)0x7fff001fed70 = v3080;

    // 0x181429863: mov qword ptr [rbp - 0x1d8], rsi
    *(uint8_t*)0x7fff001fec5f = t419;
    *(uint8_t*)0x7fff001fec5e = t420;
    *(uint8_t*)0x7fff001fec5d = t421;
    *(uint8_t*)0x7fff001fec5c = t422;
    *(uint8_t*)0x7fff001fec5b = t423;
    *(uint8_t*)0x7fff001fec5a = t424;
    *(uint8_t*)0x7fff001fec59 = t425;
    *(uint64_t*)0x7fff001fec58 = v3095;

    // 0x181429872: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t426;
    *(uint8_t*)0x7fff001fed06 = t427;
    *(uint8_t*)0x7fff001fed05 = t428;
    *(uint8_t*)0x7fff001fed04 = t429;
    *(uint8_t*)0x7fff001fed03 = t430;
    *(uint8_t*)0x7fff001fed02 = t431;
    *(uint8_t*)0x7fff001fed01 = t432;
    *(uint64_t*)0x7fff001fed00 = v3108;

    // 0x181429881: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x60;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x4;
    *(uint64_t*)0x7fff001fecf8 = v3121;

    // 0x181429890: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t433;
    *(uint8_t*)0x7fff001fecee = t434;
    *(uint8_t*)0x7fff001feced = t435;
    *(uint8_t*)0x7fff001fecec = t436;
    *(uint8_t*)0x7fff001feceb = t437;
    *(uint8_t*)0x7fff001fecea = t438;
    *(uint8_t*)0x7fff001fece9 = t439;
    *(uint64_t*)0x7fff001fece8 = v3134;

    // 0x18142989f: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3147;

    // 0x1814298ae: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t440;
    *(uint8_t*)0x7fff001fece6 = t441;
    *(uint8_t*)0x7fff001fece5 = t442;
    *(uint8_t*)0x7fff001fece4 = t443;
    *(uint8_t*)0x7fff001fece3 = t444;
    *(uint8_t*)0x7fff001fece2 = t445;
    *(uint8_t*)0x7fff001fece1 = t446;
    *(uint64_t*)0x7fff001fece0 = v3160;

    // 0x1814298bd: mov qword ptr [rbp - 0x1e8], rsi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v3173;

    // 0x1814298cc: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3186;

    // 0x181429922: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x44;
    *(uint8_t*)0x7fff001fed7e = 0xf;
    *(uint8_t*)0x7fff001fed7d = 0x8d;
    *(uint8_t*)0x7fff001fed7c = 0xc7;
    *(uint8_t*)0x7fff001fed7b = 0x64;
    *(uint8_t*)0x7fff001fed7a = 0x77;
    *(uint8_t*)0x7fff001fed79 = 0xaf;
    *(uint64_t*)0x7fff001fed78 = v2807;

    // 0x18142992c: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v3093;

    // 0x181429933: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3287;

    // 0x18142994b: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3324;

    // 0x18142995f: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xe4;
    *(uint8_t*)0x7fff001fed16 = 0x7e;
    *(uint8_t*)0x7fff001fed15 = 0x1e;
    *(uint8_t*)0x7fff001fed14 = 0x81;
    *(uint8_t*)0x7fff001fed13 = 0xd8;
    *(uint8_t*)0x7fff001fed12 = 0x3a;
    *(uint8_t*)0x7fff001fed11 = 0xd4;
    *(uint64_t*)0x7fff001fed10 = v3349;

    // 0x18142998a: mov dword ptr [rbp - 0x28], ebx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x18142999a: cmp dx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814299a3: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814299c1: mov qword ptr [rbp - 0x1c8], r12
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x7f;
    *(uint8_t*)0x7fff001fec6c = 0xff;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x1f;
    *(uint8_t*)0x7fff001fec69 = 0xee;
    *(uint64_t*)0x7fff001fec68 = v2673;

    // 0x1814299e1: cmp r8w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814299eb: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814299fe: test r8d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181429a42: cmp r14w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x181429a53: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181429a66: test r14d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181429aa7: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v3935;

    // 0x181429b32: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xc07af9786cda244d;

    // 0x181429b35: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x181429b46: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xc07af9786cda244e;

    // 0x181429b88: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4160;

    // 0x181429bb5: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4093;

    // 0x181429bd4: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001fec37 = t447;
    *(uint8_t*)0x7fff001fec36 = t448;
    *(uint8_t*)0x7fff001fec35 = t449;
    *(uint8_t*)0x7fff001fec34 = t450;
    *(uint8_t*)0x7fff001fec33 = t451;
    *(uint8_t*)0x7fff001fec32 = t452;
    *(uint8_t*)0x7fff001fec31 = t453;
    *(uint64_t*)0x7fff001fec30 = v4246;

    // 0x181429c0f: mov qword ptr [rdx + rax], r8
    *(uint8_t*)0x7fff001fec37 = t454;
    *(uint8_t*)0x7fff001fec36 = t455;
    *(uint8_t*)0x7fff001fec35 = t456;
    *(uint8_t*)0x7fff001fec34 = t457;
    *(uint8_t*)0x7fff001fec33 = t458;
    *(uint8_t*)0x7fff001fec32 = t459;
    *(uint8_t*)0x7fff001fec31 = t460;
    *(uint64_t*)0x7fff001fec30 = v3973;

    // 0x181429c4e: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001fec37 = t461;
    *(uint8_t*)0x7fff001fec36 = t462;
    *(uint8_t*)0x7fff001fec35 = t463;
    *(uint8_t*)0x7fff001fec34 = t464;
    *(uint8_t*)0x7fff001fec33 = t465;
    *(uint8_t*)0x7fff001fec32 = t466;
    *(uint8_t*)0x7fff001fec31 = t467;
    *(uint64_t*)0x7fff001fec30 = v4374;

    // 0x181429c8d: mov qword ptr [rdx + rax], rsi
    *(uint64_t*)0x7fff001fec30 = v4438;

    // 0x181429ccc: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001fec37 = t468;
    *(uint8_t*)0x7fff001fec36 = t469;
    *(uint8_t*)0x7fff001fec35 = t470;
    *(uint8_t*)0x7fff001fec34 = t471;
    *(uint8_t*)0x7fff001fec33 = t472;
    *(uint8_t*)0x7fff001fec32 = t473;
    *(uint8_t*)0x7fff001fec31 = t474;
    *(uint64_t*)0x7fff001fec30 = v4502;

    // 0x181429d08: mov qword ptr [rdx + rax], r10
    *(uint8_t*)0x7fff001fec37 = t475;
    *(uint8_t*)0x7fff001fec36 = t476;
    *(uint8_t*)0x7fff001fec35 = t477;
    *(uint8_t*)0x7fff001fec34 = t478;
    *(uint8_t*)0x7fff001fec33 = t479;
    *(uint8_t*)0x7fff001fec32 = t480;
    *(uint8_t*)0x7fff001fec31 = t481;
    *(uint64_t*)0x7fff001fec30 = v4566;

    // 0x181429d47: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001fec37 = t482;
    *(uint8_t*)0x7fff001fec36 = t483;
    *(uint8_t*)0x7fff001fec35 = t484;
    *(uint8_t*)0x7fff001fec34 = t485;
    *(uint8_t*)0x7fff001fec33 = t486;
    *(uint8_t*)0x7fff001fec32 = t487;
    *(uint8_t*)0x7fff001fec31 = t488;
    *(uint64_t*)0x7fff001fec30 = v4630;

    // 0x181429d86: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001fec37 = t489;
    *(uint8_t*)0x7fff001fec36 = t490;
    *(uint8_t*)0x7fff001fec35 = t491;
    *(uint8_t*)0x7fff001fec34 = t492;
    *(uint8_t*)0x7fff001fec33 = t493;
    *(uint8_t*)0x7fff001fec32 = t494;
    *(uint8_t*)0x7fff001fec31 = t495;
    *(uint64_t*)0x7fff001fec30 = v4694;

    // 0x181429dba: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0xef;
    *(uint8_t*)0x7fff001fee0e = 0x50;
    *(uint8_t*)0x7fff001fee0d = 0x28;
    *(uint8_t*)0x7fff001fee0c = 0xbe;
    *(uint8_t*)0x7fff001fee0b = 0x5a;
    *(uint8_t*)0x7fff001fee0a = 0x7d;
    *(uint8_t*)0x7fff001fee09 = 0x61;
    *(uint64_t*)0x7fff001fee08 = v4746;

    // 0x181429dd8: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4776;

    // 0x181429e41: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4885;

    // 0x181429e4d: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x30;
    *(uint8_t*)0x7fff001feda6 = 0x30;
    *(uint8_t*)0x7fff001feda5 = 0x18;
    *(uint8_t*)0x7fff001feda4 = 0x40;
    *(uint8_t*)0x7fff001feda3 = 0x5c;
    *(uint8_t*)0x7fff001feda2 = 0x61;
    *(uint8_t*)0x7fff001feda1 = 0x93;
    *(uint64_t*)0x7fff001feda0 = v4908;

    // 0x181429e61: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = 0x89;
    *(uint8_t*)0x7fff001fec76 = 0xf8;
    *(uint8_t*)0x7fff001fec75 = 0x78;
    *(uint8_t*)0x7fff001fec74 = 0x73;
    *(uint8_t*)0x7fff001fec73 = 0x8;
    *(uint8_t*)0x7fff001fec72 = 0x1a;
    *(uint8_t*)0x7fff001fec71 = 0x88;
    *(uint64_t*)0x7fff001fec70 = v4925;

    // 0x181429e77: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0xd0;
    *(uint8_t*)0x7fff001fed1e = 0xcf;
    *(uint8_t*)0x7fff001fed1d = 0xe7;
    *(uint8_t*)0x7fff001fed1c = 0xbf;
    *(uint8_t*)0x7fff001fed1b = 0x1a;
    *(uint8_t*)0x7fff001fed1a = 0x62;
    *(uint8_t*)0x7fff001fed19 = 0x6b;
    *(uint64_t*)0x7fff001fed18 = v4952;

    // 0x181429e82: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0xff;
    *(uint8_t*)0x7fff001fed0e = 0xff;
    *(uint8_t*)0x7fff001fed0d = 0xff;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0xff;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xff;
    *(uint64_t*)0x7fff001fed08 = v4971;

    // 0x181429eb3: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v5031;

    // 0x181429ed4: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0xf;
    *(uint8_t*)0x7fff001fed2e = 0x2f;
    *(uint8_t*)0x7fff001fed2d = 0x58;
    *(uint8_t*)0x7fff001fed2c = 0x3f;
    *(uint8_t*)0x7fff001fed2b = 0x1c;
    *(uint8_t*)0x7fff001fed2a = 0xa2;
    *(uint8_t*)0x7fff001fed29 = 0x8b;
    *(uint64_t*)0x7fff001fed28 = v5061;

    // 0x181429f08: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v5123;

    // 0x181429f88: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5271;

    // 0x181429fbd: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v5325;

    // 0x181429fee: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5391;

    // 0x18142a0cc: mov qword ptr [rbp - 0x1b8], r11
    *(uint8_t*)0x7fff001fec7f = 0xf2;
    *(uint8_t*)0x7fff001fec7e = 0xce;
    *(uint8_t*)0x7fff001fec7d = 0x71;
    *(uint8_t*)0x7fff001fec7c = 0xdc;
    *(uint8_t*)0x7fff001fec7b = 0x9c;
    *(uint8_t*)0x7fff001fec7a = 0x49;
    *(uint8_t*)0x7fff001fec79 = 0xef;
    *(uint64_t*)0x7fff001fec78 = v5648;

    // 0x18142a115: mov qword ptr [rbx + rcx], r8
    *(uint64_t*)0x7fff001fec30 = v5734;

    // 0x18142a12f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x146168b37ab97ffe;

    // 0x18142a167: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5828;

    // 0x18142a20d: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6018;

    // 0x18142a257: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xcc8b65dfcd3e5ec6;

    // 0x18142a26a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6125;

    // 0x18142a323: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t496;
    *(uint8_t*)0x7fff001fedb6 = t497;
    *(uint8_t*)0x7fff001fedb5 = t498;
    *(uint8_t*)0x7fff001fedb4 = t499;
    *(uint8_t*)0x7fff001fedb3 = t500;
    *(uint8_t*)0x7fff001fedb2 = t501;
    *(uint8_t*)0x7fff001fedb1 = t502;
    *(uint64_t*)0x7fff001fedb0 = v6354;

    // 0x18142a38b: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t503;
    *(uint8_t*)0x7fff001fedbe = t504;
    *(uint8_t*)0x7fff001fedbd = t505;
    *(uint8_t*)0x7fff001fedbc = t506;
    *(uint8_t*)0x7fff001fedbb = t507;
    *(uint8_t*)0x7fff001fedba = t508;
    *(uint8_t*)0x7fff001fedb9 = t509;
    *(uint64_t*)0x7fff001fedb8 = v6474;

    // 0x18142a3a9: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t510;
    *(uint8_t*)0x7fff001fecae = t511;
    *(uint8_t*)0x7fff001fecad = t512;
    *(uint8_t*)0x7fff001fecac = t513;
    *(uint8_t*)0x7fff001fecab = t514;
    *(uint8_t*)0x7fff001fecaa = t515;
    *(uint8_t*)0x7fff001feca9 = t516;
    *(uint64_t*)0x7fff001feca8 = v6512;

    // 0x18142a3d5: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6566;

    // 0x18142a424: mov qword ptr [rcx + r13], r11
    *(uint64_t*)0x7fff001fec30 = v6652;

    // 0x18142a42b: mov qword ptr [rbp - 0x190], r10
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v6665;

    // 0x18142a43c: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = t517;
    *(uint8_t*)0x7fff001fec86 = t518;
    *(uint8_t*)0x7fff001fec85 = t519;
    *(uint8_t*)0x7fff001fec84 = t520;
    *(uint8_t*)0x7fff001fec83 = t521;
    *(uint8_t*)0x7fff001fec82 = t522;
    *(uint8_t*)0x7fff001fec81 = t523;
    *(uint64_t*)0x7fff001fec80 = v6694;

    // 0x18142a446: mov qword ptr [rbp - 0x170], r15
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v6275;

    // 0x18142a450: mov qword ptr [rbp - 0x180], r14
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v6579;

    // 0x18142a46b: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v6762;

    // 0x18142a47f: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v6788;

    // 0x18142a496: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6817;

    // 0x18142a49e: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v6830;

    // 0x18142a4ae: mov edx, eax
    *(bytes<0>*)<sym> = t524;

    // 0x18142a4b0: and edx, ecx
    *(bytes<0>*)<sym> = t525;

    // 0x18142a4b2: mov dword ptr [rbp - 0xdc], edx
    *(uint8_t*)0x7fff001fed57 = t526;
    *(uint8_t*)0x7fff001fed56 = t527;
    *(uint8_t*)0x7fff001fed55 = t528;
    *(uint8_t*)0x7fff001fed54 = t529;
    *(uint32_t*)0x7fff001fed54 = v6852;

    // 0x18142a4b8: mov r11d, eax
    *(bytes<0>*)<sym> = t524;

    // 0x18142a4cd: and r11d, edx
    *(bytes<0>*)<sym> = t530;

    // 0x18142a4da: mov eax, esi
    *(bytes<0>*)<sym> = t531;

    // 0x18142a4dc: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = t532;
    *(uint8_t*)0x7fff001fec8e = t533;
    *(uint8_t*)0x7fff001fec8d = t534;
    *(uint8_t*)0x7fff001fec8c = t535;
    *(uint8_t*)0x7fff001fec8b = t536;
    *(uint8_t*)0x7fff001fec8a = t537;
    *(uint8_t*)0x7fff001fec89 = t538;
    *(uint64_t*)0x7fff001fec88 = v6911;

    // 0x18142a4e3: and eax, edx
    *(bytes<0>*)<sym> = t539;

    // 0x18142a4e5: mov dword ptr [rbp - 0xe4], eax
    *(uint8_t*)0x7fff001fed4f = t540;
    *(uint8_t*)0x7fff001fed4e = t541;
    *(uint8_t*)0x7fff001fed4d = t542;
    *(uint8_t*)0x7fff001fed4c = t543;
    *(uint32_t*)0x7fff001fed4c = v6932;

    // 0x18142a4f5: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18142a4fe: cmp ecx, r11d
    *(bytes<0>*)<sym> = t544;

    // 0x18142a523: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fec3f = 0xff;
    *(uint8_t*)0x7fff001fec3e = 0xff;
    *(uint8_t*)0x7fff001fec3d = 0xff;
    *(uint8_t*)0x7fff001fec3c = 0xff;
    *(uint8_t*)0x7fff001fec3b = 0xff;
    *(uint8_t*)0x7fff001fec3a = 0xff;
    *(uint8_t*)0x7fff001fec39 = 0xff;
    *(uint8_t*)0x7fff001fec38 = 0xff;
    *(uint128_t*)0x7fff001fec30 = 0xffffffffffffffffd0cfe7bf1a626bd6;

    // 0x18142a527: lea ecx, [r15 + rsi]
    *(bytes<0>*)<sym> = t545;

    // 0x18142a540: and edx, esi
    *(bytes<0>*)<sym> = t546;

    // 0x18142a546: mov edi, r8d
    *(bytes<0>*)<sym> = t547;

    // 0x18142a54c: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = t548;
    *(uint8_t*)0x7fff001fec96 = t549;
    *(uint8_t*)0x7fff001fec95 = t550;
    *(uint8_t*)0x7fff001fec94 = t551;
    *(uint8_t*)0x7fff001fec93 = t552;
    *(uint8_t*)0x7fff001fec92 = t553;
    *(uint8_t*)0x7fff001fec91 = t554;
    *(uint64_t*)0x7fff001fec90 = v7065;

    // 0x18142a553: and edi, esi
    *(bytes<0>*)<sym> = t555;

    // 0x18142a555: mov dword ptr [rbp - 0xe0], edi
    *(uint8_t*)0x7fff001fed53 = t556;
    *(uint8_t*)0x7fff001fed52 = t557;
    *(uint8_t*)0x7fff001fed51 = t558;
    *(uint8_t*)0x7fff001fed50 = t559;
    *(uint32_t*)0x7fff001fed50 = v7088;

    // 0x18142a565: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t546;

    // 0x18142a56f: mov ecx, r10d
    *(bytes<0>*)<sym> = t560;

    // 0x18142a572: and ecx, r15d
    *(bytes<0>*)<sym> = t561;

    // 0x18142a57e: cmp eax, edx
    *(bytes<0>*)<sym> = t562;

    // 0x18142a59b: mov qword ptr [rdx + rdi], rsi
    *(uint64_t*)0x7fff001fec30 = v7181;

    // 0x18142a59f: or ecx, ebx
    *(bytes<0>*)<sym> = t563;

    // 0x18142a5a6: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18142a5b8: add ecx, r12d
    *(bytes<0>*)<sym> = t564;

    // 0x18142a5e0: and edi, eax
    *(bytes<0>*)<sym> = t565;

    // 0x18142a5f1: mov qword ptr [rbp - 0x198], r12
    *(uint8_t*)0x7fff001fec9f = t566;
    *(uint8_t*)0x7fff001fec9e = t567;
    *(uint8_t*)0x7fff001fec9d = t568;
    *(uint8_t*)0x7fff001fec9c = t569;
    *(uint8_t*)0x7fff001fec9b = t570;
    *(uint8_t*)0x7fff001fec9a = t571;
    *(uint8_t*)0x7fff001fec99 = t572;
    *(uint64_t*)0x7fff001fec98 = v7326;

    // 0x18142a5f8: xor r8d, r12d
    *(bytes<0>*)<sym> = t573;

    // 0x18142a5ff: cmp edx, edi
    *(bytes<0>*)<sym> = t574;

    // 0x18142a61c: mov qword ptr [rdi + r12], r13
    *(uint8_t*)0x7fff001fec37 = t575;
    *(uint8_t*)0x7fff001fec36 = t576;
    *(uint8_t*)0x7fff001fec35 = t577;
    *(uint8_t*)0x7fff001fec34 = t578;
    *(uint8_t*)0x7fff001fec33 = t579;
    *(uint8_t*)0x7fff001fec32 = t580;
    *(uint8_t*)0x7fff001fec31 = t581;
    *(uint64_t*)0x7fff001fec30 = v7379;

    // 0x18142a626: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t565;

    // 0x18142a639: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18142a64b: movzx eax, dl
    *(bytes<0>*)<sym> = t582;
    *(bytes<0>*)<sym> = t583;

    // 0x18142a6bf: cmp r9, rcx
    *(bytes<0>*)<sym> = t584;

    // 0x18142a706: cmp rdi, rcx
    *(bytes<0>*)<sym> = t585;

    // 0x18142a70f: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7705;

    // 0x18142a74d: mov qword ptr [rcx + r9], r10
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v7764;

    // 0x18142a758: mov edx, ebx
    *(bytes<0>*)<sym> = t586;

    // 0x18142a76f: cmp rdi, rcx
    *(bytes<0>*)<sym> = t587;

    // 0x18142a776: mov ebx, esi
    *(bytes<0>*)<sym> = t588;

    // 0x18142a778: mov dword ptr [rbp - 0xe8], esi
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = t589;
    *(uint32_t*)0x7fff001fed48 = t588;

    // 0x18142a7ad: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t590;
    *(uint8_t*)0x7fff001fed96 = t591;
    *(uint8_t*)0x7fff001fed95 = t592;
    *(uint8_t*)0x7fff001fed94 = t593;
    *(uint8_t*)0x7fff001fed93 = t594;
    *(uint8_t*)0x7fff001fed92 = t595;
    *(uint8_t*)0x7fff001fed91 = t596;
    *(uint64_t*)0x7fff001fed90 = v7892;

    // 0x18142a810: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7988;

    // 0x18142a817: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0xf2;
    *(uint8_t*)0x7fff001fee1e = 0xf0;
    *(uint8_t*)0x7fff001fee1d = 0xfa;
    *(uint8_t*)0x7fff001fee1c = 0x3b;
    *(uint8_t*)0x7fff001fee1b = 0x51;
    *(uint8_t*)0x7fff001fee1a = 0x7b;
    *(uint8_t*)0x7fff001fee19 = 0xe5;
    *(uint64_t*)0x7fff001fee18 = v8012;

    // 0x18142a848: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8062;

    // 0x18142a875: movzx ecx, bl
    *(bytes<0>*)<sym> = t597;
    *(bytes<0>*)<sym> = t598;

    // 0x18142a878: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t599;
    *(uint8_t*)0x7fff001fedde = t600;
    *(uint8_t*)0x7fff001feddd = t601;
    *(uint8_t*)0x7fff001feddc = t602;
    *(uint8_t*)0x7fff001feddb = t603;
    *(uint8_t*)0x7fff001fedda = t604;
    *(uint8_t*)0x7fff001fedd9 = t605;
    *(uint64_t*)0x7fff001fedd8 = v8137;

    // 0x18142a882: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t606;
    *(uint8_t*)0x7fff001fed8e = t607;
    *(uint8_t*)0x7fff001fed8d = t608;
    *(uint8_t*)0x7fff001fed8c = t609;
    *(uint8_t*)0x7fff001fed8b = t603;
    *(uint8_t*)0x7fff001fed8a = t604;
    *(uint8_t*)0x7fff001fed89 = t605;
    *(uint64_t*)0x7fff001fed88 = v8152;

    // 0x18142a890: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t610;
    *(uint8_t*)0x7fff001fedbe = t611;
    *(uint8_t*)0x7fff001fedbd = t612;
    *(uint8_t*)0x7fff001fedbc = t613;
    *(uint8_t*)0x7fff001fedbb = t614;
    *(uint8_t*)0x7fff001fedba = t615;
    *(uint8_t*)0x7fff001fedb9 = t616;
    *(uint64_t*)0x7fff001fedb8 = v8174;

    // 0x18142a89b: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8193;

    // 0x18142a8c4: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8234;

    // 0x18142a8d3: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t617;
    *(uint8_t*)0x7fff001fee16 = t618;
    *(uint8_t*)0x7fff001fee15 = t619;
    *(uint8_t*)0x7fff001fee14 = t620;
    *(uint8_t*)0x7fff001fee13 = t621;
    *(uint8_t*)0x7fff001fee12 = t622;
    *(uint8_t*)0x7fff001fee11 = t623;
    *(uint64_t*)0x7fff001fee10 = v8260;

    // 0x18142a932: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t624;
    *(uint8_t*)0x7fff001fedce = t625;
    *(uint8_t*)0x7fff001fedcd = t626;
    *(uint8_t*)0x7fff001fedcc = t627;
    *(uint8_t*)0x7fff001fedcb = t628;
    *(uint8_t*)0x7fff001fedca = t629;
    *(uint8_t*)0x7fff001fedc9 = t630;
    *(uint64_t*)0x7fff001fedc8 = v8381;

    // 0x18142a97c: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8375;

    // 0x18142ab35: lea eax, [rcx + rsi]
    *(bytes<0>*)<sym> = t631;

    // 0x18142ab3e: and eax, r9d
    *(bytes<0>*)<sym> = t632;

    // 0x18142ab4b: cmp dword ptr [rbp - 0xdc], eax
    *(bytes<0>*)<sym> = t633;

    // 0x18142ab55: add r14d, r8d
    *(bytes<0>*)<sym> = t634;

    // 0x18142ab5f: add esi, r14d
    *(bytes<0>*)<sym> = t635;

    // 0x18142ab6c: and r10d, r9d
    *(bytes<0>*)<sym> = t636;

    // 0x18142ab79: cmp dword ptr [rbp - 0xe4], r10d
    *(bytes<0>*)<sym> = t637;

    // 0x18142ab87: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = t638;

    // 0x18142ab92: mov r14d, r10d
    *(bytes<0>*)<sym> = t639;

    // 0x18142ab95: and r14d, r8d
    *(bytes<0>*)<sym> = t640;

    // 0x18142ab98: or r14d, r9d
    *(bytes<0>*)<sym> = t641;

    // 0x18142ab9b: add r14d, r11d
    *(bytes<0>*)<sym> = t642;

    // 0x18142abb2: add esi, r14d
    *(bytes<0>*)<sym> = t643;

    // 0x18142abbb: and r11d, esi
    *(bytes<0>*)<sym> = t644;

    // 0x18142abc9: xor ecx, dword ptr [rbp - 0x198]
    *(bytes<0>*)<sym> = t645;

    // 0x18142abcf: cmp dword ptr [rbp - 0xe0], r11d
    *(bytes<0>*)<sym> = t646;

    // 0x18142abe1: mov qword ptr [r11], rsi
    *(uint8_t*)0x7fff001fee47 = 0xf2;
    *(uint8_t*)0x7fff001fee46 = 0xf0;
    *(uint8_t*)0x7fff001fee45 = 0xfa;
    *(uint8_t*)0x7fff001fee44 = 0x3b;
    *(uint8_t*)0x7fff001fee43 = 0x51;
    *(uint8_t*)0x7fff001fee42 = 0x7b;
    *(uint8_t*)0x7fff001fee41 = 0xe5;
    *(uint64_t*)0x7fff001fee40 = v9216;

    // 0x18142abe8: mov qword ptr [r11 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t647;
    *(uint8_t*)0x7fff001fee4e = t648;
    *(uint8_t*)0x7fff001fee4d = t649;
    *(uint8_t*)0x7fff001fee4c = t650;
    *(uint8_t*)0x7fff001fee4b = t651;
    *(uint8_t*)0x7fff001fee4a = t652;
    *(uint8_t*)0x7fff001fee49 = t653;
    *(uint64_t*)0x7fff001fee48 = v9229;

    // 0x18142abf0: mov qword ptr [r11 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t654;
    *(uint8_t*)0x7fff001fee7e = t655;
    *(uint8_t*)0x7fff001fee7d = t656;
    *(uint8_t*)0x7fff001fee7c = t657;
    *(uint8_t*)0x7fff001fee7b = t658;
    *(uint8_t*)0x7fff001fee7a = t659;
    *(uint8_t*)0x7fff001fee79 = t660;
    *(uint64_t*)0x7fff001fee78 = v9242;

    // 0x18142abf4: mov qword ptr [r11 + 0x78], r15
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v8494;

    // 0x18142abf8: mov qword ptr [r11 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t661;
    *(uint8_t*)0x7fff001feec6 = t662;
    *(uint8_t*)0x7fff001feec5 = t663;
    *(uint8_t*)0x7fff001feec4 = t664;
    *(uint8_t*)0x7fff001feec3 = t665;
    *(uint8_t*)0x7fff001feec2 = t666;
    *(uint8_t*)0x7fff001feec1 = t667;
    *(uint64_t*)0x7fff001feec0 = v8729;

    // 0x18142ac09: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = t668;

    // 0x18142ac1d: movzx ecx, r8b
    *(bytes<0>*)<sym> = t669;
    *(bytes<0>*)<sym> = t670;

    // 0x18142ac49: mov qword ptr [r11 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t671;
    *(uint8_t*)0x7fff001feee6 = t672;
    *(uint8_t*)0x7fff001feee5 = t673;
    *(uint8_t*)0x7fff001feee4 = t674;
    *(uint8_t*)0x7fff001feee3 = t675;
    *(uint8_t*)0x7fff001feee2 = t676;
    *(uint8_t*)0x7fff001feee1 = t677;
    *(uint64_t*)0x7fff001feee0 = v9364;

    // 0x18142acb6: mov qword ptr [r11 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t678;
    *(uint8_t*)0x7fff001feefe = t679;
    *(uint8_t*)0x7fff001feefd = t680;
    *(uint8_t*)0x7fff001feefc = t681;
    *(uint8_t*)0x7fff001feefb = t682;
    *(uint8_t*)0x7fff001feefa = t683;
    *(uint8_t*)0x7fff001feef9 = t684;
    *(uint64_t*)0x7fff001feef8 = v9485;

    // 0x18142ad1e: and r14d, 0x1de8939
    *(bytes<0>*)<sym> = t685;

    // 0x18142ad25: cmp rsi, r9
    *(bytes<0>*)<sym> = t686;

    // 0x18142ad28: adc ecx, 0
    *(bytes<0>*)<sym> = t687;

    // 0x18142ad2e: cmp rsi, rax
    *(bytes<0>*)<sym> = t688;

    // 0x18142ad31: sbb ecx, r14d
    *(bytes<0>*)<sym> = t689;

    // 0x18142ad34: add ecx, 0x10ef449c
    *(bytes<0>*)<sym> = t690;

    // 0x18142ae12: mov qword ptr [r11 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t691;
    *(uint8_t*)0x7fff001fef0e = t692;
    *(uint8_t*)0x7fff001fef0d = t693;
    *(uint8_t*)0x7fff001fef0c = t694;
    *(uint8_t*)0x7fff001fef0b = t695;
    *(uint8_t*)0x7fff001fef0a = t696;
    *(uint8_t*)0x7fff001fef09 = t697;
    *(uint64_t*)0x7fff001fef08 = v9919;

    // 0x18142ae1c: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t698;
    *(uint8_t*)0x7fff001fef36 = t699;
    *(uint8_t*)0x7fff001fef35 = t700;
    *(uint8_t*)0x7fff001fef34 = t701;
    *(uint8_t*)0x7fff001fef33 = t702;
    *(uint8_t*)0x7fff001fef32 = t703;
    *(uint8_t*)0x7fff001fef31 = t704;
    *(uint64_t*)0x7fff001fef30 = v9938;

    // 0x18142ae59: mov qword ptr [r11 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v10000;

    // 0x18142ae7c: mov qword ptr [r11 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t705;
    *(uint8_t*)0x7fff001fef66 = t706;
    *(uint8_t*)0x7fff001fef65 = t707;
    *(uint8_t*)0x7fff001fef64 = t708;
    *(uint8_t*)0x7fff001fef63 = t709;
    *(uint8_t*)0x7fff001fef62 = t710;
    *(uint8_t*)0x7fff001fef61 = t711;
    *(uint64_t*)0x7fff001fef60 = v10031;

    // 0x18142aea6: mov qword ptr [r11 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t712;
    *(uint8_t*)0x7fff001fef7e = t713;
    *(uint8_t*)0x7fff001fef7d = t714;
    *(uint8_t*)0x7fff001fef7c = t715;
    *(uint8_t*)0x7fff001fef7b = t716;
    *(uint8_t*)0x7fff001fef7a = t717;
    *(uint8_t*)0x7fff001fef79 = t718;
    *(uint64_t*)0x7fff001fef78 = v10066;

    // 0x18142aeb7: mov qword ptr [r11 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v10091;

    // 0x18142af13: mov qword ptr [r11 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t719;
    *(uint8_t*)0x7fff001fefbe = t720;
    *(uint8_t*)0x7fff001fefbd = t721;
    *(uint8_t*)0x7fff001fefbc = t722;
    *(uint8_t*)0x7fff001fefbb = t723;
    *(uint8_t*)0x7fff001fefba = t724;
    *(uint8_t*)0x7fff001fefb9 = t725;
    *(uint64_t*)0x7fff001fefb8 = v10126;

    // 0x18142af27: or eax, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t726;

    // 0x18142af2d: mov eax, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t588;

    // 0x18142af62: mov qword ptr [r11 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t727;
    *(uint8_t*)0x7fff001fefc6 = t728;
    *(uint8_t*)0x7fff001fefc5 = t729;
    *(uint8_t*)0x7fff001fefc4 = t730;
    *(uint8_t*)0x7fff001fefc3 = t731;
    *(uint8_t*)0x7fff001fefc2 = t732;
    *(uint8_t*)0x7fff001fefc1 = t733;
    *(uint64_t*)0x7fff001fefc0 = v10253;

    // 0x18142af69: mov qword ptr [r11 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t734;
    *(uint8_t*)0x7fff001fefce = t735;
    *(uint8_t*)0x7fff001fefcd = t736;
    *(uint8_t*)0x7fff001fefcc = t737;
    *(uint8_t*)0x7fff001fefcb = t738;
    *(uint8_t*)0x7fff001fefca = t739;
    *(uint8_t*)0x7fff001fefc9 = t740;
    *(uint64_t*)0x7fff001fefc8 = v10261;

    // 0x18142afdf: mov qword ptr [r11 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v10393;

    // 0x18142affa: mov qword ptr [r11 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t741;
    *(uint8_t*)0x7fff001fefe6 = t742;
    *(uint8_t*)0x7fff001fefe5 = t743;
    *(uint8_t*)0x7fff001fefe4 = t744;
    *(uint8_t*)0x7fff001fefe3 = t745;
    *(uint8_t*)0x7fff001fefe2 = t746;
    *(uint8_t*)0x7fff001fefe1 = t747;
    *(uint64_t*)0x7fff001fefe0 = v10422;

    // 0x1803f02db: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x2;
    *(uint64_t*)0x7fff001fee38 = 0x1803f02e0;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t748;

    // 0x1803f02e8: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x2;
    *(uint64_t*)0x7fff001feff8 = 0x1803f02ed;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t749;
    *(uint8_t*)0x7fff001feff6 = t750;
    *(uint8_t*)0x7fff001feff5 = t751;
    *(uint8_t*)0x7fff001feff4 = t752;
    *(uint8_t*)0x7fff001feff3 = t753;
    *(uint8_t*)0x7fff001feff2 = t754;
    *(uint8_t*)0x7fff001feff1 = t755;
    *(uint64_t*)0x7fff001feff0 = v10695;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t756;
    *(uint8_t*)0x7fff001fefee = t757;
    *(uint8_t*)0x7fff001fefed = t758;
    *(uint8_t*)0x7fff001fefec = t759;
    *(uint8_t*)0x7fff001fefeb = t760;
    *(uint8_t*)0x7fff001fefea = t761;
    *(uint8_t*)0x7fff001fefe9 = t762;
    *(uint64_t*)0x7fff001fefe8 = v10699;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t763;
    *(uint8_t*)0x7fff001fefe6 = t764;
    *(uint8_t*)0x7fff001fefe5 = t765;
    *(uint8_t*)0x7fff001fefe4 = t766;
    *(uint8_t*)0x7fff001fefe3 = t767;
    *(uint8_t*)0x7fff001fefe2 = t768;
    *(uint8_t*)0x7fff001fefe1 = t769;
    *(uint64_t*)0x7fff001fefe0 = v10719;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v10709;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t770;
    *(uint8_t*)0x7fff001fefd6 = t771;
    *(uint8_t*)0x7fff001fefd5 = t772;
    *(uint8_t*)0x7fff001fefd4 = t773;
    *(uint8_t*)0x7fff001fefd3 = t774;
    *(uint8_t*)0x7fff001fefd2 = t775;
    *(uint8_t*)0x7fff001fefd1 = t776;
    *(uint64_t*)0x7fff001fefd0 = v10715;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t777;
    *(uint8_t*)0x7fff001fefce = t778;
    *(uint8_t*)0x7fff001fefcd = t779;
    *(uint8_t*)0x7fff001fefcc = t780;
    *(uint8_t*)0x7fff001fefcb = t781;
    *(uint8_t*)0x7fff001fefca = t782;
    *(uint8_t*)0x7fff001fefc9 = t783;
    *(uint64_t*)0x7fff001fefc8 = v10673;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t784;
    *(uint8_t*)0x7fff001fefc6 = t785;
    *(uint8_t*)0x7fff001fefc5 = t786;
    *(uint8_t*)0x7fff001fefc4 = t787;
    *(uint8_t*)0x7fff001fefc3 = t788;
    *(uint8_t*)0x7fff001fefc2 = t789;
    *(uint8_t*)0x7fff001fefc1 = t790;
    *(uint64_t*)0x7fff001fefc0 = v10729;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t791;
    *(uint8_t*)0x7fff001fefbe = t792;
    *(uint8_t*)0x7fff001fefbd = t793;
    *(uint8_t*)0x7fff001fefbc = t794;
    *(uint8_t*)0x7fff001fefbb = t795;
    *(uint8_t*)0x7fff001fefba = t796;
    *(uint8_t*)0x7fff001fefb9 = t797;
    *(uint64_t*)0x7fff001fefb8 = v10707;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v10862;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v10862;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t798;
    *(uint8_t*)0x7fff001fefb6 = t799;
    *(uint8_t*)0x7fff001fefb5 = t800;
    *(uint8_t*)0x7fff001fefb4 = t801;
    *(uint8_t*)0x7fff001fefb3 = t802;
    *(uint8_t*)0x7fff001fefb2 = t803;
    *(uint8_t*)0x7fff001fefb1 = t804;
    *(uint64_t*)0x7fff001fefb0 = v10856;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v10961;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = t805;
    *(uint8_t*)0x7fff001fef86 = t806;
    *(uint8_t*)0x7fff001fef85 = t807;
    *(uint8_t*)0x7fff001fef84 = t808;
    *(uint8_t*)0x7fff001fef83 = t809;
    *(uint8_t*)0x7fff001fef82 = t810;
    *(uint8_t*)0x7fff001fef81 = t811;
    *(uint64_t*)0x7fff001fef80 = v10858;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t812;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffffc;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v10980;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t813;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t814;
    *(uint8_t*)0x7fff001fefa6 = t815;
    *(uint8_t*)0x7fff001fefa5 = t816;
    *(uint8_t*)0x7fff001fefa4 = t817;
    *(uint8_t*)0x7fff001fefa3 = t818;
    *(uint8_t*)0x7fff001fefa2 = t819;
    *(uint8_t*)0x7fff001fefa1 = t820;
    *(uint64_t*)0x7fff001fefa0 = v10701;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t844;
    *(uint8_t*)0x0 = t844;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t845;
    *(uint8_t*)0x0 = t845;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t846;
    *(uint8_t*)0x0 = t846;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t847;
    *(uint8_t*)0x0 = t847;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t848;
    *(uint8_t*)0x0 = t848;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t849;
    *(uint8_t*)0x0 = t849;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t850;
    *(uint8_t*)0x0 = t850;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t851;
    *(uint8_t*)0x0 = t851;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t856;
    *(uint8_t*)0x0 = t856;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t857;
    *(uint8_t*)0x0 = t857;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t860;
    *(uint8_t*)0x0 = t860;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t861;
    *(uint8_t*)0x0 = t861;
```
