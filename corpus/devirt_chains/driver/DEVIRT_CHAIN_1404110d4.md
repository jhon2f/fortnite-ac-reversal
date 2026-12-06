# Devirtualized pseudocode — chain driver_1404110d4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404110d4` |
| seed | `0xb2974116c58aa600` |
| insns_emulated | `3289` |
| expected_insns | `3228` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14039edad` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2869 |
| raw mem_writes | 3223 |
| stmts after lifting | 6092 |
| constant-only writes before fold | 4183 |
| constant-only writes after fold  | 4183 |
| byte-stores coalesced | 344 |
| stmts killed by DCE | 3143 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff0f0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v4304 + v4285)
    t3 = (v4197 * v2057)
    t4 = (v6585 - v6558)
    t5 = (v6597 + v6558)
    t6 = (v6614 - v6601)
    t7 = (v6587 - v6639)
    t8 = (v7168 - v6601)
    t9 = (v7510 + v4390)
   t10 = (v7746 - v4367)
   t11 = (v7748 + v7756)
   t12 = (v7781 + v7768)
   t13 = (v7774 - v7783)
   t14 = (v7799 + v7791)
   t15 = (v7758 - v7768)
   t16 = (v8180 - v7768)
   t17 = (v8188 + v8171)
   t18 = (v7768 + v4390)
   t19 = (v8994 - v8897)
   t20 = (v8998 - v9033)
   t21 = (v9048 + v9040)
   t22 = (v9033 + v8897)
   t23 = (v9062 + v9058)
   t24 = (v8988 + v9186)
   t25 = (v13009 - v13007)
   t26 = (v13046 + v13007)
   t27 = -(v13089)
   t28 = (v13137 - v13129)
   t29 = (v13194 - v13192)
   t30 = concat(extract<63:8>(v13011), 0x8c)
   t31 = (v13242 + v13192)
   t32 = concat(extract<63:8>(v13246), 0x1)
   t33 = concat(extract<63:8>(v13246), 0x0)
   t34 = (v13449 & v13495)
   t35 = (v13438 >> 0x27)
   t36 = zext<?>(v13529)
   t37 = zext<?>(v13545)
   t38 = zext<?>(v13569)
   t39 = (v13570 << 0x27)
   t40 = (v13603 - v13596)
   t41 = (v13613 + v13596)
   t42 = zext<?>(v13753)
   t43 = (v13776 - v13770)
   t44 = -(v13798)
   t45 = (v13876 - v13874)
   t46 = (v13931 + v13874)
   t47 = (v14054 + v14052)
   t48 = (v14056 - v14048)
   t49 = (v14339 - v14331)
   t50 = (v14329 - v14331)
   t51 = (v14331 + v14078)
   t52 = zext<?>(v14846)
   t53 = zext<?>(v15057)
   t54 = zext<?>(v15088)
   t55 = zext<?>(v15119)
   t56 = zext<?>(v15450)
   t57 = zext<?>(v15541)
   t58 = (v16204 + v16196)
   t59 = (v16265 + v16246)
   t60 = concat(v15100, v15101, v15102, v15103, v15104, v15105, v15106, v15107)
   t61 = (v16448 >> 0x28)
   t62 = (v16457 * v16450)
   t63 = (v16463 & v16435)
   t64 = (v16472 * v16465)
   t65 = (v16474 + v16459)
   t66 = (v16520 + v16435)
   t67 = zext<?>(v16534)
   t68 = zext<?>(v16537)
   t69 = zext<?>(v16545)
   t70 = zext<?>(v16556)
   t71 = zext<?>(v16561)
   t72 = zext<?>(v16569)
   t73 = zext<?>(v16578)
   t74 = zext<?>(v16581)
   t75 = zext<?>(v16590)
   t76 = (v16598 >> 0x1c)
   t77 = (v16618 >> 0x1b)
   t78 = zext<?>(v16627)
   t79 = concat(0x0, ((v16644 == 1) ? 0x1 : 0x0))
   t80 = concat(0x0, (((~(v16661) & ~(v16665)) == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v16669)
   t82 = zext<?>(v16680)
   t83 = zext<?>(v16685)
   t84 = zext<?>(v16693)
   t85 = zext<?>(v16702)
   t86 = zext<?>(v16711)
   t87 = (v16703 << 0x1c)
   t88 = (v16591 | v16719)
   t89 = (v16733 >> 0x38)
   t90 = (v16478 >> 0x37)
   t91 = concat(extract<63:8>(v16742), (extract<7:0>(v16742) & 0x1f))
   t92 = concat(0xf5484, ((v16758 == 1) ? 0x1 : 0x0))
   t93 = concat(extract<63:8>(v16670), ((v16771 == 1) ? 0x1 : 0x0))
   t94 = concat(0x0, (((v16644 == 1) ? 0x1 : 0x0) & ((v16771 == 1) ? 0x1 : 0x0)))
   t95 = concat(0x0, ((((v16644 == 1) ? 0x1 : 0x0) & ((v16771 == 1) ? 0x1 : 0x0)) | ((v16758 == 1) ? 0x1 : 0x0)))
   t96 = concat(extract<63:8>(v16686), (((~(v16791) & ~(v16795)) == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v16799)
   t98 = zext<?>(v16808)
   t99 = concat(0xf5484, ((v16822 == 1) ? 0x1 : 0x0))
  t100 = concat(0x0, ((((~(v16661) & ~(v16665)) == 1) ? 0x1 : 0x0) & ((v16822 == 1) ? 0x1 : 0x0)))
  t101 = concat(0x0, (((((~(v16661) & ~(v16665)) == 1) ? 0x1 : 0x0) & ((v16822 == 1) ? 0x1 : 0x0)) | (((~(v16791) & ~(v16795)) == 1) ? 0x1 : 0x0)))
  t102 = concat(0x0, ((((((~(v16661) & ~(v16665)) == 1) ? 0x1 : 0x0) & ((v16822 == 1) ? 0x1 : 0x0)) | (((~(v16791) & ~(v16795)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v16742) & 0x1f)))
  t103 = concat(0x0, (((((v16644 == 1) ? 0x1 : 0x0) & ((v16771 == 1) ? 0x1 : 0x0)) | ((v16758 == 1) ? 0x1 : 0x0)) + extract<7:0>(v16735)))
  t104 = concat(0x0, ((((((v16644 == 1) ? 0x1 : 0x0) & ((v16771 == 1) ? 0x1 : 0x0)) | ((v16758 == 1) ? 0x1 : 0x0)) + extract<7:0>(v16735)) - ((((((~(v16661) & ~(v16665)) == 1) ? 0x1 : 0x0) & ((v16822 == 1) ? 0x1 : 0x0)) | (((~(v16791) & ~(v16795)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v16742) & 0x1f))))
  t105 = (v16864 & v16726)
  t106 = concat(0x0, (((((((v16644 == 1) ? 0x1 : 0x0) & ((v16771 == 1) ? 0x1 : 0x0)) | ((v16758 == 1) ? 0x1 : 0x0)) + extract<7:0>(v16735)) - ((((((~(v16661) & ~(v16665)) == 1) ? 0x1 : 0x0) & ((v16822 == 1) ? 0x1 : 0x0)) | (((~(v16791) & ~(v16795)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v16742) & 0x1f))) + 0xf))
  t107 = zext<?>(v16882)
  t108 = (v16883 << 0x38)
  t109 = (v16866 | v16885)
  t110 = (v16910 + v16892)
  t111 = zext<?>(v17819)
  t112 = (v19016 - v19157)
  t113 = (v19169 + v19161)
  t114 = (v19295 + v19249)
  t115 = (v19334 * v19336)
  t116 = (v19355 * v19353)
  t117 = (v19357 + v19338)
  t118 = (v19349 * v19332)
  t119 = (v19373 * v19336)
  t120 = (v19375 + v19369)
  t121 = (v19379 + v16892)
  t122 = (v19336 * v19353)
  t123 = (v19395 + v19369)
  t124 = zext<?>(v19555)
  t125 = extract<63:0>(v17819)
  t126 = -(v19558)
  t127 = extract<63:0>(v19555)
  t128 = -((v19570 + zext<?>(v19564)))
  t129 = extract<127:64>(zext<?>(v19562))
  t130 = (v19687 + v19682)
  t131 = (v19686 + v19558)
  t132 = ((v19691 + v19570) + zext<?>(v19701))
  t133 = (v19746 - v19756)
  t134 = (v19768 + v19760)
  t135 = (v19756 + v19528)
  t136 = zext<?>(v20150)
  t137 = extract<63:56>(v2048)
  t138 = extract<55:48>(v2048)
  t139 = extract<47:40>(v2048)
  t140 = extract<39:32>(v2048)
  t141 = extract<31:24>(v2048)
  t142 = extract<23:16>(v2048)
  t143 = extract<15:8>(v2048)
  t144 = extract<63:56>(v2050)
  t145 = extract<55:48>(v2050)
  t146 = extract<47:40>(v2050)
  t147 = extract<39:32>(v2050)
  t148 = extract<31:24>(v2050)
  t149 = extract<23:16>(v2050)
  t150 = extract<15:8>(v2050)
  t151 = extract<63:56>(v2054)
  t152 = extract<55:48>(v2054)
  t153 = extract<47:40>(v2054)
  t154 = extract<39:32>(v2054)
  t155 = extract<31:24>(v2054)
  t156 = extract<23:16>(v2054)
  t157 = extract<15:8>(v2054)
  t158 = extract<63:56>(v2058)
  t159 = extract<55:48>(v2058)
  t160 = extract<47:40>(v2058)
  t161 = extract<39:32>(v2058)
  t162 = extract<31:24>(v2058)
  t163 = extract<23:16>(v2058)
  t164 = extract<15:8>(v2058)
  t165 = extract<63:56>(v2056)
  t166 = extract<55:48>(v2056)
  t167 = extract<47:40>(v2056)
  t168 = extract<39:32>(v2056)
  t169 = extract<31:24>(v2056)
  t170 = extract<23:16>(v2056)
  t171 = extract<15:8>(v2056)
  t172 = extract<63:56>(v2051)
  t173 = extract<55:48>(v2051)
  t174 = extract<47:40>(v2051)
  t175 = extract<39:32>(v2051)
  t176 = extract<31:24>(v2051)
  t177 = extract<23:16>(v2051)
  t178 = extract<15:8>(v2051)
  t179 = extract<63:56>(v2053)
  t180 = extract<55:48>(v2053)
  t181 = extract<47:40>(v2053)
  t182 = extract<39:32>(v2053)
  t183 = extract<31:24>(v2053)
  t184 = extract<23:16>(v2053)
  t185 = extract<15:8>(v2053)
  t186 = extract<63:56>(v2055)
  t187 = extract<55:48>(v2055)
  t188 = extract<47:40>(v2055)
  t189 = extract<39:32>(v2055)
  t190 = extract<31:24>(v2055)
  t191 = extract<23:16>(v2055)
  t192 = extract<15:8>(v2055)
  t193 = extract<63:56>(v2057)
  t194 = extract<55:48>(v2057)
  t195 = extract<47:40>(v2057)
  t196 = extract<39:32>(v2057)
  t197 = extract<31:24>(v2057)
  t198 = extract<23:16>(v2057)
  t199 = extract<15:8>(v2057)
  t200 = extract<63:56>(v2403)
  t201 = extract<55:48>(v2403)
  t202 = extract<47:40>(v2403)
  t203 = extract<39:32>(v2403)
  t204 = extract<31:24>(v2403)
  t205 = extract<23:16>(v2403)
  t206 = extract<15:8>(v2403)
  t207 = extract<63:56>(v2059)
  t208 = extract<55:48>(v2059)
  t209 = extract<47:40>(v2059)
  t210 = extract<39:32>(v2059)
  t211 = extract<31:24>(v2059)
  t212 = extract<23:16>(v2059)
  t213 = extract<15:8>(v2059)
  t214 = extract<63:56>(v2049)
  t215 = extract<55:48>(v2049)
  t216 = extract<47:40>(v2049)
  t217 = extract<39:32>(v2049)
  t218 = extract<31:24>(v2049)
  t219 = extract<23:16>(v2049)
  t220 = extract<15:8>(v2049)
  t221 = extract<63:56>(v4306)
  t222 = extract<55:48>(v4306)
  t223 = extract<47:40>(v4306)
  t224 = extract<39:32>(v4306)
  t225 = extract<31:24>(v4306)
  t226 = extract<23:16>(v4306)
  t227 = extract<15:8>(v4306)
  t228 = extract<63:56>(v4325)
  t229 = extract<55:48>(v4325)
  t230 = extract<47:40>(v4325)
  t231 = extract<39:32>(v4325)
  t232 = extract<31:24>(v4325)
  t233 = extract<23:16>(v4325)
  t234 = extract<15:8>(v4325)
  t235 = extract<63:56>(v5042)
  t236 = extract<55:48>(v5042)
  t237 = extract<47:40>(v5042)
  t238 = extract<39:32>(v5042)
  t239 = extract<31:24>(v5042)
  t240 = extract<23:16>(v5042)
  t241 = extract<15:8>(v5042)
  t242 = extract<63:56>(v5055)
  t243 = extract<55:48>(v5055)
  t244 = extract<47:40>(v5055)
  t245 = extract<39:32>(v5055)
  t246 = extract<31:24>(v5055)
  t247 = extract<23:16>(v5055)
  t248 = extract<15:8>(v5055)
  t249 = extract<63:56>(v5094)
  t250 = extract<55:48>(v5094)
  t251 = extract<47:40>(v5094)
  t252 = extract<39:32>(v5094)
  t253 = extract<31:24>(v5094)
  t254 = extract<23:16>(v5094)
  t255 = extract<15:8>(v5094)
  t256 = extract<63:56>(v6491)
  t257 = extract<55:48>(v6491)
  t258 = extract<47:40>(v6491)
  t259 = extract<39:32>(v6491)
  t260 = extract<31:24>(v6491)
  t261 = extract<23:16>(v6491)
  t262 = extract<15:8>(v6491)
  t263 = extract<63:56>(v6601)
  t264 = extract<55:48>(v6601)
  t265 = extract<47:40>(v6601)
  t266 = extract<39:32>(v6601)
  t267 = extract<31:24>(v6601)
  t268 = extract<23:16>(v6601)
  t269 = extract<15:8>(v6601)
  t270 = extract<63:56>(v6647)
  t271 = extract<55:48>(v6647)
  t272 = extract<47:40>(v6647)
  t273 = extract<39:32>(v6647)
  t274 = extract<31:24>(v6647)
  t275 = extract<23:16>(v6647)
  t276 = extract<15:8>(v6647)
  t277 = extract<63:56>(v7248)
  t278 = extract<55:48>(v7248)
  t279 = extract<47:40>(v7248)
  t280 = extract<39:32>(v7248)
  t281 = extract<31:24>(v7248)
  t282 = extract<23:16>(v7248)
  t283 = extract<15:8>(v7248)
  t284 = extract<63:56>(v8022)
  t285 = extract<55:48>(v8022)
  t286 = extract<47:40>(v8022)
  t287 = extract<39:32>(v8022)
  t288 = extract<31:24>(v8022)
  t289 = extract<23:16>(v8022)
  t290 = extract<15:8>(v8022)
  t291 = extract<63:56>(v7516)
  t292 = extract<55:48>(v7516)
  t293 = extract<47:40>(v7516)
  t294 = extract<39:32>(v7516)
  t295 = extract<31:24>(v7516)
  t296 = extract<23:16>(v7516)
  t297 = extract<15:8>(v7516)
  t298 = extract<63:56>(v8083)
  t299 = extract<55:48>(v8083)
  t300 = extract<47:40>(v8083)
  t301 = extract<39:32>(v8083)
  t302 = extract<31:24>(v8083)
  t303 = extract<23:16>(v8083)
  t304 = extract<15:8>(v8083)
  t305 = extract<63:56>(v8272)
  t306 = extract<55:48>(v8272)
  t307 = extract<47:40>(v8272)
  t308 = extract<39:32>(v8272)
  t309 = extract<31:24>(v8272)
  t310 = extract<23:16>(v8272)
  t311 = extract<15:8>(v8272)
  t312 = extract<63:56>(v8662)
  t313 = extract<55:48>(v8662)
  t314 = extract<47:40>(v8662)
  t315 = extract<39:32>(v8662)
  t316 = extract<31:24>(v8662)
  t317 = extract<23:16>(v8662)
  t318 = extract<15:8>(v8662)
  t319 = extract<63:56>(v8702)
  t320 = extract<55:48>(v8702)
  t321 = extract<47:40>(v8702)
  t322 = extract<39:32>(v8702)
  t323 = extract<31:24>(v8702)
  t324 = extract<23:16>(v8702)
  t325 = extract<15:8>(v8702)
  t326 = extract<63:56>(v8715)
  t327 = extract<55:48>(v8715)
  t328 = extract<47:40>(v8715)
  t329 = extract<39:32>(v8715)
  t330 = extract<31:24>(v8715)
  t331 = extract<23:16>(v8715)
  t332 = extract<15:8>(v8715)
  t333 = extract<63:56>(v8819)
  t334 = extract<55:48>(v8819)
  t335 = extract<47:40>(v8819)
  t336 = extract<39:32>(v8819)
  t337 = extract<31:24>(v8819)
  t338 = extract<23:16>(v8819)
  t339 = extract<15:8>(v8819)
  t340 = extract<63:56>(v8856)
  t341 = extract<55:48>(v8856)
  t342 = extract<47:40>(v8856)
  t343 = extract<39:32>(v8856)
  t344 = extract<31:24>(v8856)
  t345 = extract<23:16>(v8856)
  t346 = extract<15:8>(v8856)
  t347 = extract<63:56>(v8871)
  t348 = extract<55:48>(v8871)
  t349 = extract<47:40>(v8871)
  t350 = extract<39:32>(v8871)
  t351 = extract<31:24>(v8871)
  t352 = extract<23:16>(v8871)
  t353 = extract<15:8>(v8871)
  t354 = extract<63:56>(v8897)
  t355 = extract<55:48>(v8897)
  t356 = extract<47:40>(v8897)
  t357 = extract<39:32>(v8897)
  t358 = extract<31:24>(v8897)
  t359 = extract<23:16>(v8897)
  t360 = extract<15:8>(v8897)
  t361 = extract<63:56>(v8910)
  t362 = extract<55:48>(v8910)
  t363 = extract<47:40>(v8910)
  t364 = extract<39:32>(v8910)
  t365 = extract<31:24>(v8910)
  t366 = extract<23:16>(v8910)
  t367 = extract<15:8>(v8910)
  t368 = extract<63:56>(v8923)
  t369 = extract<55:48>(v8923)
  t370 = extract<47:40>(v8923)
  t371 = extract<39:32>(v8923)
  t372 = extract<31:24>(v8923)
  t373 = extract<23:16>(v8923)
  t374 = extract<15:8>(v8923)
  t375 = extract<63:56>(v8936)
  t376 = extract<55:48>(v8936)
  t377 = extract<47:40>(v8936)
  t378 = extract<39:32>(v8936)
  t379 = extract<31:24>(v8936)
  t380 = extract<23:16>(v8936)
  t381 = extract<15:8>(v8936)
  t382 = extract<63:56>(v8949)
  t383 = extract<55:48>(v8949)
  t384 = extract<47:40>(v8949)
  t385 = extract<39:32>(v8949)
  t386 = extract<31:24>(v8949)
  t387 = extract<23:16>(v8949)
  t388 = extract<15:8>(v8949)
  t389 = extract<63:56>(v9194)
  t390 = extract<55:48>(v9194)
  t391 = extract<47:40>(v9194)
  t392 = extract<39:32>(v9194)
  t393 = extract<31:24>(v9194)
  t394 = extract<23:16>(v9194)
  t395 = extract<15:8>(v9194)
  t396 = extract<63:56>(v13181)
  t397 = extract<55:48>(v13181)
  t398 = extract<47:40>(v13181)
  t399 = extract<39:32>(v13181)
  t400 = extract<31:24>(v13181)
  t401 = extract<23:16>(v13181)
  t402 = extract<15:8>(v13181)
  t403 = extract<63:56>(v13246)
  t404 = extract<55:48>(v13246)
  t405 = extract<47:40>(v13246)
  t406 = extract<39:32>(v13246)
  t407 = extract<31:24>(v13246)
  t408 = extract<23:16>(v13246)
  t409 = extract<15:8>(v13246)
  t410 = extract<31:0>(v13513)
  t411 = (extract<31:0>(v13513) + zext<?>(v13539))
  t412 = (v13545 - (v13529 + zext<?>(v13563)))
  t413 = extract<63:56>(v13625)
  t414 = extract<55:48>(v13625)
  t415 = extract<47:40>(v13625)
  t416 = extract<39:32>(v13625)
  t417 = extract<31:24>(v13625)
  t418 = extract<23:16>(v13625)
  t419 = extract<15:8>(v13625)
  t420 = (extract<31:0>(v13751) * 0x43684ec9)
  t421 = extract<63:56>(v13820)
  t422 = extract<55:48>(v13820)
  t423 = extract<47:40>(v13820)
  t424 = extract<39:32>(v13820)
  t425 = extract<31:24>(v13753)
  t426 = extract<23:16>(v13753)
  t427 = extract<15:8>(v13753)
  t428 = extract<63:56>(v13935)
  t429 = extract<55:48>(v13935)
  t430 = extract<47:40>(v13935)
  t431 = extract<39:32>(v13935)
  t432 = extract<31:24>(v13935)
  t433 = extract<23:16>(v13935)
  t434 = extract<15:8>(v13935)
  t435 = extract<63:56>(v14395)
  t436 = extract<55:48>(v14395)
  t437 = extract<47:40>(v14395)
  t438 = extract<39:32>(v14395)
  t439 = extract<31:24>(v14395)
  t440 = extract<23:16>(v14395)
  t441 = extract<15:8>(v14395)
  t442 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v14404, v14405, v14406, v14407, v14408, v14409, v14410, v14411)
  t443 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v13944, v13945, v13946, v13947, v13948, v13949, v13950, v13951)
  t444 = concat(v13864, v13865, v13866, v13867, v13868, v13869, v13870, v13871, v13829, v13830, v13831, v13832, v13833, v13834, v13835, v13836)
  t445 = concat(v13741, v13742, v13743, v13744, v13745, v13746, v13747, v13748, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t446 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v13369, v13370, v13371, v13372, v13373, v13374, v13375, v13376)
  t447 = concat(v13358, v13359, v13360, v13361, v13362, v13363, v13364, v13365, v13347, v13348, v13349, v13350, v13351, v13352, v13353, v13354)
  t448 = extract<63:56>(v14756)
  t449 = extract<55:48>(v14756)
  t450 = extract<47:40>(v14756)
  t451 = extract<39:32>(v14756)
  t452 = extract<31:24>(v14756)
  t453 = extract<23:16>(v14756)
  t454 = extract<15:8>(v14756)
  t455 = extract<63:56>(v16206)
  t456 = extract<55:48>(v16206)
  t457 = extract<47:40>(v16206)
  t458 = extract<39:32>(v16206)
  t459 = extract<31:24>(v16206)
  t460 = extract<23:16>(v16206)
  t461 = extract<15:8>(v16206)
  t462 = extract<63:56>(v16267)
  t463 = extract<55:48>(v16267)
  t464 = extract<47:40>(v16267)
  t465 = extract<39:32>(v16267)
  t466 = extract<31:24>(v16267)
  t467 = extract<23:16>(v16267)
  t468 = extract<15:8>(v16267)
  t469 = extract<31:0>(v16478)
  t470 = (v16534 & 0x1099fd7)
  t471 = (v16537 + v16537)
  t472 = extract<31:0>((v16478 + v16554))
  t473 = (v16556 & 0xfffffff)
  t474 = -(v16545)
  t475 = extract<31:0>((v16478 + v16570))
  t476 = (v16578 + 0x9099fd7)
  t477 = (v16581 & 0xfffffff)
  t478 = (extract<31:0>(v16620) & 0xea90871)
  t479 = (v16561 - 0x9099fd7)
  t480 = (v16590 - v16561)
  t481 = (extract<31:0>(v16600) + extract<31:0>(v16650))
  t482 = extract<31:0>((v16678 + v16670))
  t483 = (v16680 & 0xfffffff)
  t484 = (v16680 - v16627)
  t485 = (v16693 - extract<31:0>(v16667))
  t486 = (0xfffffff & v16702)
  t487 = (v16685 - 0xf548438)
  t488 = (v16669 & 0xfffffff)
  t489 = (v16711 - v16685)
  t490 = (v16627 + extract<31:0>(v16667))
  t491 = -(v16799)
  t492 = (v16808 & 0xfffffff)
  t493 = (((((((v16644 == 1) ? 0x1 : 0x0) & ((v16771 == 1) ? 0x1 : 0x0)) | ((v16758 == 1) ? 0x1 : 0x0)) + extract<7:0>(v16735)) - ((((((~(v16661) & ~(v16665)) == 1) ? 0x1 : 0x0) & ((v16822 == 1) ? 0x1 : 0x0)) | (((~(v16791) & ~(v16795)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v16742) & 0x1f))) + 0xf)
  t494 = zext<?>(v16881)
  t495 = extract<63:56>(v16892)
  t496 = extract<55:48>(v16892)
  t497 = extract<47:40>(v16892)
  t498 = extract<39:32>(v16892)
  t499 = extract<31:24>(v16892)
  t500 = extract<23:16>(v16892)
  t501 = extract<15:8>(v16892)
  t502 = extract<63:56>(v17660)
  t503 = extract<55:48>(v17660)
  t504 = extract<47:40>(v17660)
  t505 = extract<39:32>(v17660)
  t506 = extract<31:24>(v17660)
  t507 = extract<23:16>(v17660)
  t508 = extract<15:8>(v17660)
  t509 = extract<63:56>(v17675)
  t510 = extract<55:48>(v17675)
  t511 = extract<47:40>(v17675)
  t512 = extract<39:32>(v17675)
  t513 = extract<31:24>(v17675)
  t514 = extract<23:16>(v17675)
  t515 = extract<15:8>(v17675)
  t516 = concat(v12724, v12725, v12726, v12727, v12728, v12729, v12730, v12731, v17734, v17735, v17736, v17737, v17738, v17739, v17740, v17741)
  t517 = extract<63:56>(v19213)
  t518 = extract<55:48>(v19213)
  t519 = extract<47:40>(v19213)
  t520 = extract<39:32>(v19213)
  t521 = extract<31:24>(v19213)
  t522 = extract<23:16>(v19213)
  t523 = extract<15:8>(v19213)
  t524 = extract<63:56>(v19299)
  t525 = extract<55:48>(v19299)
  t526 = extract<47:40>(v19299)
  t527 = extract<39:32>(v19299)
  t528 = extract<31:24>(v19299)
  t529 = extract<23:16>(v19299)
  t530 = extract<15:8>(v19299)
  t531 = extract<63:56>(v19431)
  t532 = extract<55:48>(v19431)
  t533 = extract<47:40>(v19431)
  t534 = extract<39:32>(v19431)
  t535 = extract<31:24>(v19431)
  t536 = extract<23:16>(v19431)
  t537 = extract<15:8>(v19431)
  t538 = concat(extract<31:0>((v17819 >> 0x60)), extract<31:0>((v17819 >> 0x40)), extract<31:0>((v17819 >> 0x60)), extract<31:0>((v17819 >> 0x40)))
  t539 = extract<63:56>(v19707)
  t540 = extract<55:48>(v19707)
  t541 = extract<47:40>(v19707)
  t542 = extract<39:32>(v19707)
  t543 = extract<31:24>(v19707)
  t544 = extract<23:16>(v19707)
  t545 = extract<15:8>(v19707)
  t546 = extract<63:56>(v19699)
  t547 = extract<55:48>(v19699)
  t548 = extract<47:40>(v19699)
  t549 = extract<39:32>(v19699)
  t550 = extract<31:24>(v19699)
  t551 = extract<23:16>(v19699)
  t552 = extract<15:8>(v19699)
  t553 = extract<63:56>(v19824)
  t554 = extract<55:48>(v19824)
  t555 = extract<47:40>(v19824)
  t556 = extract<39:32>(v19824)
  t557 = extract<31:24>(v19824)
  t558 = extract<23:16>(v19824)
  t559 = extract<15:8>(v19824)
  t560 = concat(v19716, v19717, v19718, v19719, v19720, v19721, v19722, v19723, v19727, v19728, v19729, v19730, v19731, v19732, v19733, v19734)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141670c41: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140c0f744: mov rbp, rsp
    rbp = v2770;

    // 0x140c0f74e: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x140c0f786: mov rax, rdx
    rax = v2834;

    // 0x140c0f790: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x140c0f7b9: imul rdx, rax
    rdx = v2882;

    // 0x140c0f81c: mov r14, rdx
    r14 = v3011;

    // 0x140c0f829: mov rdx, rax
    rdx = v3009;

    // 0x140c0f833: mov rcx, rdx
    rcx = v3026;

    // 0x140c0f83a: mov r11, rdx
    r11 = v3026;

    // 0x140c0f841: shr r11, cl
    r11 = v3041;

    // 0x140c0f851: mov r8, rax
    r8 = v3009;

    // 0x140c0f85b: mov rcx, r8
    rcx = v3073;

    // 0x140c0f862: mov rdx, r8
    rdx = v3073;

    // 0x140c0f881: mov r8, rax
    r8 = v3009;

    // 0x140c0f884: mov r9, rax
    r9 = v3009;

    // 0x140c0f895: mov rcx, r8
    rcx = v3141;

    // 0x140c0f89c: mov rsi, r8
    rsi = v3141;

    // 0x140c0f8ba: mov rcx, r9
    rcx = v3186;

    // 0x140c0f8c1: mov r10, r9
    r10 = v3186;

    // 0x140c0f91e: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x140c0f930: mov rsi, r11
    rsi = v3323;

    // 0x140c0f933: xor rsi, rdx
    rsi = v3325;

    // 0x140c0f93a: mov rcx, rsi
    rcx = v3336;

    // 0x140c0f941: mov r8, rsi
    r8 = v3336;

    // 0x140c0f95c: mov rsi, r11
    rsi = v3323;

    // 0x140c0f95f: xor rsi, rdx
    rsi = v3376;

    // 0x140c0f966: mov rcx, rsi
    rcx = v3387;

    // 0x140c0f96d: mov rdi, rsi
    rdi = v3387;

    // 0x140c0f9b3: mov rsi, r11
    rsi = v3323;

    // 0x140c0f9b6: xor rsi, rdx
    rsi = v3482;

    // 0x140c0f9bd: mov rcx, rsi
    rcx = v3493;

    // 0x140c0f9c4: mov rdi, rsi
    rdi = v3493;

    // 0x140c0f9f9: mov rsi, r11
    rsi = v3323;

    // 0x140c0f9fc: xor rsi, rdx
    rsi = v3567;

    // 0x140c0fa03: mov rcx, rsi
    rcx = v3578;

    // 0x140c0fa0a: mov rdi, rsi
    rdi = v3578;

    // 0x140c0fa48: mov r9, r11
    r9 = v3323;

    // 0x140c0fa4b: xor r9, rdi
    r9 = v3667;

    // 0x140c0fa52: mov rcx, r9
    rcx = v3678;

    // 0x140c0fa59: mov rsi, r9
    rsi = v3678;

    // 0x140c0fa74: mov r12, r11
    r12 = v3323;

    // 0x140c0fa77: xor r12, r14
    r12 = v3707;

    // 0x140c0fa7e: mov rcx, r12
    rcx = v3729;

    // 0x140c0fa85: mov r8, r12
    r8 = v3729;

    // 0x140c0faa2: mov r12, rcx
    r12 = v3782;

    // 0x140c0faac: mov rax, qword ptr [rbp - 0xa8]
    rax = v2979;

    // 0x140c0fac6: sete bl
    rbx = t1;

    // 0x140c0fad6: mov rsi, r11
    rsi = v3323;

    // 0x140c0fad9: xor rsi, rdx
    rsi = v3836;

    // 0x140c0fae0: mov rcx, rsi
    rcx = v3847;

    // 0x140c0fae7: mov rdi, rsi
    rdi = v3847;

    // 0x140c0fb24: mov rsi, r11
    rsi = v3323;

    // 0x140c0fb27: xor rsi, rdx
    rsi = v3933;

    // 0x140c0fb2e: mov rcx, rsi
    rcx = v3944;

    // 0x140c0fb35: mov rdi, rsi
    rdi = v3944;

    // 0x140c0fb46: and bl, r9b
    rbx = t1;

    // 0x140c0fb49: and bl, al
    rbx = t1;

    // 0x140c0fb4b: mov r9, rax
    r9 = v3804;

    // 0x140c0fb86: or rcx, rsi
    rcx = v4064;

    // 0x140c0fb89: mov rax, rcx
    rax = v4077;

    // 0x140c0fb93: mov bl, byte ptr [rbp - 0x20]
    rbx = t1;

    // 0x140c0fbab: mov rsi, rax
    rsi = v4084;

    // 0x140c0fbae: or rsi, rdx
    rsi = v4129;

    // 0x140c0fbbb: or rax, r12
    rax = v3789;

    // 0x140c0fbbe: or rax, rsi
    rax = v4144;

    // 0x140c0fbdd: add rax, rcx
    rax = v4195;

    // 0x140c0fbe0: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2673;

    // 0x140c0fbe7: mov rdi, qword ptr [r10 + 0xa8]
    rdi = v2315;

    // 0x140c0fc05: mov rcx, rbx
    rcx = v4211;

    // 0x140c0fc18: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2834;

    // 0x140c0fc1f: imul rdx, rcx
    rdx = v4240;

    // 0x140c0fc2d: mov r8, qword ptr [rbp - 0x10]
    r8 = v2943;

    // 0x140c0fc31: mov rdx, r8
    rdx = v4281;

    // 0x140c0fc3e: mov rsi, qword ptr [r10 + 0xf8]
    rsi = v2053;

    // 0x140c0fc45: add rsi, rdx
    rsi = t2;

    // 0x140c0fc4f: imul rax, qword ptr [r10 + 0x120]
    rax = t3;

    // 0x140c0fc61: imul r8, rcx
    r8 = v4340;

    // 0x140c0fc69: mov r10, rcx
    r10 = v4248;

    // 0x140c0fc6c: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2923;

    // 0x140c0fc76: mov r8, rdi
    r8 = v4207;

    // 0x140c0fcc1: mov rdx, rbx
    rdx = v4211;

    // 0x140c0fcd4: mov rdi, r9
    rdi = v3998;

    // 0x140c0fcdd: imul rsi, rcx
    rsi = v4466;

    // 0x140c0fcff: mov rax, rbx
    rax = v4211;

    // 0x140c0fd12: imul rsi, r10
    rsi = v4548;

    // 0x140c0fd36: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3013;

    // 0x140c0fd4e: mov r13, r15
    r13 = v2792;

    // 0x140c0fd58: sub rax, rcx
    rax = v4623;

    // 0x140c0fd6b: add rsi, rcx
    rsi = v4649;

    // 0x140c0fd72: add rsi, rdx
    rsi = v4657;

    // 0x140c0fd81: mov rsi, r11
    rsi = v3323;

    // 0x140c0fd87: mov rax, r11
    rax = v3323;

    // 0x140c0fd98: mov rdi, rdx
    rdi = v4715;

    // 0x140c0fda6: add rdi, r12
    rdi = v4728;

    // 0x140c0fdb0: mov rcx, r14
    rcx = v4740;

    // 0x140c0fdb7: add rcx, rdi
    rcx = v4732;

    // 0x140c0fdd4: mov r8, rcx
    r8 = v4753;

    // 0x140c0fdda: add r8, r8
    r8 = v4781;

    // 0x140c0fddd: add rcx, r10
    rcx = v4777;

    // 0x140c0fde0: mov r15, rcx
    r15 = v4796;

    // 0x140c0fde3: sub rcx, r8
    rcx = v4796;

    // 0x140c0fe13: mov r13, r11
    r13 = v3323;

    // 0x140c0fe3b: mov rsi, rbx
    rsi = v4770;

    // 0x140c0fe76: mov rax, qword ptr [rbp - 0xa0]
    rax = v2673;

    // 0x140c0fe7d: mov rdi, qword ptr [rax]
    rdi = v2710;

    // 0x140c0fe87: mov rdi, qword ptr [rax + 8]
    rdi = v2048;

    // 0x140c0fe8f: mov rdi, qword ptr [rax + 0x100]
    rdi = v2055;

    // 0x140c0feb6: mov rax, qword ptr [rax + 0x170]
    rax = v2049;

    // 0x140c0fece: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2902;

    // 0x140c0feed: mov rax, qword ptr [rbp - 0xf0]
    rax = v2849;

    // 0x140c0fef7: mov rcx, rsi
    rcx = v5136;

    // 0x140c0ff14: mov r14, qword ptr [rbp - 0x48]
    r14 = v2792;

    // 0x140c0ff22: sub rcx, rdx
    rcx = v5195;

    // 0x140c0ff32: add rdx, rax
    rdx = v5156;

    // 0x140c0ff42: mov r8, rax
    r8 = v5235;

    // 0x140c0ff4f: mov rdx, r11
    rdx = v3323;

    // 0x140c0ff52: xor rdx, rax
    rdx = v5245;

    // 0x140c0ff59: mov rcx, rdx
    rcx = v5256;

    // 0x140c0ff60: mov r9, rdx
    r9 = v5256;

    // 0x140c0ff72: add r8, rsi
    r8 = v5243;

    // 0x140c0ff8d: mov rsi, r11
    rsi = v3323;

    // 0x140c0ff90: xor rsi, rdx
    rsi = v5319;

    // 0x140c0ff97: mov rcx, rsi
    rcx = v5330;

    // 0x140c0ff9e: mov r10, rsi
    r10 = v5330;

    // 0x140c0ffb2: mov rdi, r11
    rdi = v3323;

    // 0x140c0ffb5: xor rdi, rax
    rdi = v5359;

    // 0x140c0ffbc: mov rcx, rdi
    rcx = v5370;

    // 0x140c0ffc3: mov r8, rdi
    r8 = v5370;

    // 0x140c0fff5: mov rsi, r11
    rsi = v3323;

    // 0x140c0fff8: xor rsi, rax
    rsi = v5437;

    // 0x140c0ffff: mov rcx, rsi
    rcx = v5448;

    // 0x140c10006: mov rdi, rsi
    rdi = v5448;

    // 0x140c10027: mov rcx, r10
    rcx = v5406;

    // 0x140c10046: mov rax, qword ptr [rbp - 0xb0]
    rax = v4390;

    // 0x140c1004d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4348;

    // 0x140c10063: mov rdx, r11
    rdx = v3323;

    // 0x140c10066: xor rdx, rax
    rdx = v5573;

    // 0x140c1006d: mov rcx, rdx
    rcx = v5584;

    // 0x140c10074: mov rsi, rdx
    rsi = v5584;

    // 0x140c10088: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4262;

    // 0x140c100bb: mov r12, qword ptr [rbp - 0x98]
    r12 = v3009;

    // 0x140c100c2: mov rdx, r12
    rdx = v5665;

    // 0x140c100cc: mov rcx, rdx
    rcx = v5676;

    // 0x140c100d3: mov rsi, rdx
    rsi = v5676;

    // 0x140c100f6: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2834;

    // 0x140c1010c: sub rcx, r10
    rcx = v5767;

    // 0x140c10116: imul rcx, rax
    rcx = v5769;

    // 0x140c1011a: add rcx, r10
    rcx = v5790;

    // 0x140c1011d: mov rax, rsi
    rax = v5734;

    // 0x140c10146: add rsi, rcx
    rsi = v5794;

    // 0x140c1015a: mov rdx, r11
    rdx = v3323;

    // 0x140c1015d: xor rdx, rax
    rdx = v5870;

    // 0x140c10164: mov rcx, rdx
    rcx = v5892;

    // 0x140c1016b: mov rdi, rdx
    rdi = v5892;

    // 0x140c10191: mov rax, qword ptr [rbp - 0x20]
    rax = v4129;

    // 0x140c1019c: sub rdi, rdx
    rdi = v5966;

    // 0x140c101a9: xor r11, rax
    r11 = v5982;

    // 0x140c101b0: mov rcx, r11
    rcx = v5991;

    // 0x140c101b7: mov r9, r11
    r9 = v5991;

    // 0x140c101dd: mov r13, qword ptr [rbp - 0x50]
    r13 = v3782;

    // 0x140c101e9: add rax, rsi
    rax = v5862;

    // 0x140c101ec: mov rdi, r9
    rdi = v6041;

    // 0x140c101f2: sub rdi, rdx
    rdi = v6077;

    // 0x140c101f5: sub rdi, rcx
    rdi = v6085;

    // 0x140c1020d: sub rdi, rcx
    rdi = v6093;

    // 0x140c10224: add rax, rcx
    rax = v6133;

    // 0x140c10239: add rcx, rdx
    rcx = v6151;

    // 0x140c10268: mov r8, r12
    r8 = v5665;

    // 0x140c1026f: mov rsi, r12
    rsi = v5665;

    // 0x140c102af: mov r11, r12
    r11 = v5665;

    // 0x140c102b6: mov r14, r12
    r14 = v5665;

    // 0x140c10306: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4508;

    // 0x140c1030a: mov r9, qword ptr [rbp - 0x28]
    r9 = v5055;

    // 0x140c10338: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5840;

    // 0x140c1033c: or rdx, qword ptr [rbp - 0x40]
    rdx = v5777;

    // 0x140c10344: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5042;

    // 0x140c10348: sub rdi, r8
    rdi = t4;

    // 0x140c1034b: mov rax, rdi
    rax = v6587;

    // 0x140c1034e: imul rax, rdx
    rax = v6595;

    // 0x140c10352: lea rcx, [rax + r8]
    rcx = t5;

    // 0x140c1035d: mov rdx, r9
    rdx = v6491;

    // 0x140c10360: sub rdx, rcx
    rdx = t6;

    // 0x140c1036c: add rax, rdx
    rax = v6597;

    // 0x140c1036f: sub rdi, rax
    rdi = t7;

    // 0x140c1037a: lea r9, [rcx + rdx]
    r9 = v6601;

    // 0x140c1037e: add r9, rdi
    r9 = v6670;

    // 0x140c10386: mov rcx, r12
    rcx = v5665;

    // 0x140c103ab: mov r13, r12
    r13 = v5665;

    // 0x140c103ba: mov rdx, r12
    rdx = v5665;

    // 0x140c104ba: sub r10, qword ptr [rbp - 0xf8]
    r10 = t8;

    // 0x140c104c5: add r10, r15
    r10 = v7175;

    // 0x140c104c8: sub r10, qword ptr [rbp - 0x28]
    r10 = v7190;

    // 0x140c104cc: sub r10, rdi
    r10 = v7198;

    // 0x140c104cf: mov rax, qword ptr [rbp - 0x18]
    rax = v6647;

    // 0x140c104d3: sub rax, rdi
    rax = v7214;

    // 0x140c104de: add r9, r10
    r9 = v6672;

    // 0x140c104e1: sub rax, r10
    rax = v7216;

    // 0x140c104e9: add rax, r9
    rax = v7228;

    // 0x140c104f0: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6567;

    // 0x140c104f4: mov rbx, rsi
    rbx = v7267;

    // 0x140c104f7: mov r9, qword ptr [rbp - 0x50]
    r9 = v3782;

    // 0x140c104fb: or rbx, r9
    rbx = v7269;

    // 0x140c104fe: or rbx, qword ptr [rbp - 0x150]
    rbx = v7273;

    // 0x140c10505: mov rax, qword ptr [rbp - 0x98]
    rax = v3009;

    // 0x140c1050f: imul rax, rbx
    rax = v7289;

    // 0x140c10533: add rcx, rax
    rcx = v7326;

    // 0x140c1054c: mov r14, qword ptr [rbp - 0x48]
    r14 = v2792;

    // 0x140c1055d: mov rax, qword ptr [rbp - 0x110]
    rax = v3323;

    // 0x140c10579: imul r10, rsi
    r10 = v7380;

    // 0x140c10580: mov rsi, r8
    rsi = v7386;

    // 0x140c10586: mov rdi, qword ptr [rbp - 0x120]
    rdi = v5136;

    // 0x140c1058d: add rdi, rsi
    rdi = v7404;

    // 0x140c10590: add rdx, rsi
    rdx = v7396;

    // 0x140c10596: mov rax, rdi
    rax = v7406;

    // 0x140c1059e: sub rdx, rax
    rdx = v7414;

    // 0x140c105a5: sub r8, rax
    r8 = v7422;

    // 0x140c105a8: sub r8, rdx
    r8 = v7448;

    // 0x140c105b6: add r10, rax
    r10 = v7468;

    // 0x140c105b9: add r10, rdx
    r10 = v7476;

    // 0x140c105c9: add r15, r8
    r15 = v7464;

    // 0x140c105cc: imul rbx, qword ptr [rbp - 0x160]
    rbx = v4306;

    // 0x140c105d9: add rbx, qword ptr [rbp - 0xb0]
    rbx = t9;

    // 0x140c105e5: mov rsi, qword ptr [rbp - 0x128]
    rsi = v5081;

    // 0x140c105ec: sub rsi, r11
    rsi = v7526;

    // 0x140c105f4: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5068;

    // 0x140c105fb: sbb rdi, r10
    rdi = v7538;

    // 0x140c10607: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3013;

    // 0x140c10628: mov r9, qword ptr [rbp - 0x88]
    r9 = v2834;

    // 0x140c10632: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2979;

    // 0x140c10661: mov r9, r14
    r9 = v7353;

    // 0x140c1066c: mov rax, rcx
    rax = v7674;

    // 0x140c10672: mov r14, rax
    r14 = v7683;

    // 0x140c10679: add rdi, rdx
    rdi = v7684;

    // 0x140c1067c: add r14, r11
    r14 = v7524;

    // 0x140c10693: mov rcx, qword ptr [rbp - 0x158]
    rcx = v4669;

    // 0x140c1069a: mov rdx, qword ptr [rbp - 0x130]
    rdx = v5289;

    // 0x140c106a5: mov r11, qword ptr [rbp - 0x140]
    r11 = v5094;

    // 0x140c106ac: sub r11, qword ptr [rbp - 0x170]
    r11 = t10;

    // 0x140c106bd: add r11, rax
    r11 = t11;

    // 0x140c106c0: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6567;

    // 0x140c106c4: imul rdx, r11
    rdx = v7758;

    // 0x140c106d5: mov rax, qword ptr [rbp - 0xe8]
    rax = v2923;

    // 0x140c106dc: add rax, rdx
    rax = t12;

    // 0x140c106df: sub rcx, rax
    rcx = t13;

    // 0x140c106ec: add rdi, rcx
    rdi = t14;

    // 0x140c106f4: sub r11, rdx
    r11 = t15;

    // 0x140c106f7: sub r11, rdi
    r11 = v7813;

    // 0x140c10715: mov r8, r11
    r8 = v7821;

    // 0x140c1071d: mov rax, r9
    rax = v7658;

    // 0x140c10728: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3009;

    // 0x140c1072f: mov r10, rcx
    r10 = v7897;

    // 0x140c10740: mov rsi, qword ptr [rbp - 0x108]
    rsi = v6771;

    // 0x140c10751: mov r9, rsi
    r9 = v7934;

    // 0x140c1077b: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2673;

    // 0x140c10782: mov r13, qword ptr [rbp - 0x118]
    r13 = v6163;

    // 0x140c1078c: mov rax, qword ptr [rbp - 0x18]
    rax = v7248;

    // 0x140c10794: mov rax, qword ptr [rbp - 0x28]
    rax = v7301;

    // 0x140c1079c: mov rax, qword ptr [rbp - 0x80]
    rax = v7336;

    // 0x140c107b5: mov rsi, qword ptr [rbp - 0x178]
    rsi = v4325;

    // 0x140c107ca: mov rax, qword ptr [rbp - 0x90]
    rax = v7710;

    // 0x140c107d8: mov rbx, rcx
    rbx = v8007;

    // 0x140c107fe: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7878;

    // 0x140c10805: mov rcx, qword ptr [rbp - 0x180]
    rcx = v4285;

    // 0x140c1080c: sub rcx, rdi
    rcx = v8178;

    // 0x140c1080f: sub rcx, rdx
    rcx = t16;

    // 0x140c10812: add rcx, r12
    rcx = t17;

    // 0x140c10815: add rdx, qword ptr [rbp - 0xb0]
    rdx = t18;

    // 0x140c1081c: add rdx, rdi
    rdx = v8204;

    // 0x140c1081f: sub rcx, r8
    rcx = v8196;

    // 0x140c10822: sub r11, r8
    r11 = v7821;

    // 0x140c10825: add rdx, r8
    rdx = v8212;

    // 0x140c10828: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4064;

    // 0x140c10833: sub r11, rcx
    r11 = v8228;

    // 0x140c10836: add rdx, rcx
    rdx = v8236;

    // 0x140c10839: mov r10, qword ptr [rbp - 0x30]
    r10 = v4046;

    // 0x140c10841: add rdx, r11
    rdx = v8258;

    // 0x140c10855: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5506;

    // 0x140c1085f: imul rax, qword ptr [rbp - 0x40]
    rax = v8295;

    // 0x140c10867: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5734;

    // 0x140c10880: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5932;

    // 0x140c10887: sub rdx, rcx
    rdx = v8341;

    // 0x140c1088a: mov rsi, rdx
    rsi = v8349;

    // 0x140c1089a: mov r11, qword ptr [rbp - 0x50]
    r11 = v3782;

    // 0x140c108a2: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6041;

    // 0x140c108a9: sub rsi, rcx
    rsi = v8377;

    // 0x140c108ac: sub rsi, rdx
    rsi = v8385;

    // 0x140c108af: mov r8, rsi
    r8 = v8393;

    // 0x140c108c6: add rax, rcx
    rax = v8413;

    // 0x140c108c9: add rax, rdx
    rax = v8421;

    // 0x140c108dd: add rcx, rsi
    rcx = v8439;

    // 0x140c108f1: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5705;

    // 0x140c10911: add rcx, rdx
    rcx = v8484;

    // 0x140c10914: imul rcx, qword ptr [rbp - 0x10]
    rcx = v8486;

    // 0x140c1092e: sub rdx, rsi
    rdx = v8498;

    // 0x140c10942: sub rdx, rdi
    rdx = v8520;

    // 0x140c10956: sub rdx, r8
    rdx = v8542;

    // 0x140c1096a: add rax, qword ptr [rbp - 0xf0]
    rax = v2849;

    // 0x140c10974: add rax, rsi
    rax = v8594;

    // 0x140c10977: add rax, rdi
    rax = v8602;

    // 0x140c1097a: add rax, r8
    rax = v8610;

    // 0x140c1097d: add rax, r9
    rax = v8618;

    // 0x140c10990: mov r12, rbx
    r12 = v8120;

    // 0x140c1099a: pop rbp
    rbp = v2057;

    // 0x141bf7f04: mov rbp, rsp
    rbp = v8667;

    // 0x141bf7f0e: mov rax, qword ptr [r12]
    rax = v8009;

    // 0x141bf7f19: mov rax, qword ptr [r12 + 8]
    rax = v8022;

    // 0x141bf7f22: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141bf7f2b: mov rax, qword ptr [r12 + 0x48]
    rax = v8035;

    // 0x141bf7f34: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x141bf7f3c: mov r15, qword ptr [r12 + 0x198]
    r15 = v8451;

    // 0x141bf7f7c: mov rcx, rdx
    rcx = v8787;

    // 0x141bf7f7f: mov r11, rdx
    r11 = v8787;

    // 0x141bf7f95: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141bf7fa1: imul rdx, rdi
    rdx = v8811;

    // 0x141bf7fa5: mov r10, rdi
    r10 = v8785;

    // 0x141bf7fab: mov rdi, rsi
    rdi = v8741;

    // 0x141bf7fb1: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141bf7fc0: mov r9, qword ptr [r12 + 0xa8]
    r9 = v8048;

    // 0x141bf7fc8: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141bf7fd7: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v7502;

    // 0x141bf7fe3: mov r8, qword ptr [r12 + 0xf8]
    r8 = v7516;

    // 0x141bf7ff2: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141bf8001: mov rcx, qword ptr [r12 + 0x120]
    rcx = v8083;

    // 0x141bf8010: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141bf801f: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141bf802e: mov rcx, qword ptr [r12 + 0x168]
    rcx = v8107;

    // 0x141bf803d: mov rcx, qword ptr [r12 + 0x160]
    rcx = v7702;

    // 0x141bf804c: mov rsi, qword ptr [r12 + 0x170]
    rsi = v8272;

    // 0x141bf8063: mov rax, r11
    rax = v8791;

    // 0x141bf8066: mov r14, r11
    r14 = v8791;

    // 0x141bf8069: sub rax, r8
    rax = t19;

    // 0x141bf806c: mov rcx, r10
    rcx = v8836;

    // 0x141bf806f: imul rcx, rax
    rcx = v8998;

    // 0x141bf8086: sub rax, rcx
    rax = t20;

    // 0x141bf8093: add rdx, rax
    rdx = t21;

    // 0x141bf8096: imul rdx, r10
    rdx = v9050;

    // 0x141bf809a: add rcx, r8
    rcx = t22;

    // 0x141bf809d: add rcx, rdx
    rcx = t23;

    // 0x141bf80c4: mov rax, r9
    rax = v8869;

    // 0x141bf811c: add rsi, rdx
    rsi = t24;

    // 0x141bf8126: mov r11, rdx
    r11 = v9186;

    // 0x141bf8130: imul rcx, r10
    rcx = v9148;

    // 0x141bf8134: mov r13, r10
    r13 = v8836;

    // 0x141bf8151: mov r8, rsi
    r8 = v9260;

    // 0x141bf8154: mov r10, r14
    r10 = v8996;

    // 0x141bf8157: mov rdx, r14
    rdx = v8996;

    // 0x141bf817a: mov r14, r8
    r14 = v9262;

    // 0x141bf817d: add rax, rsi
    rax = v9310;

    // 0x141bf818a: mov r8, r15
    r8 = v8743;

    // 0x141bf81c7: imul rsi, r13
    rsi = v9381;

    // 0x141bf81f3: mov rcx, r9
    rcx = v8869;

    // 0x141bf81fe: mov rsi, rax
    rsi = v9449;

    // 0x141bf8218: mov r13, r9
    r13 = v8869;

    // 0x141bf8222: mov r15, rbx
    r15 = v9478;

    // 0x141bf8236: add rdx, rdi
    rdx = v9512;

    // 0x141bf825b: mov rsi, rax
    rsi = v9449;

    // 0x141bf8275: add rdx, rdi
    rdx = v9576;

    // 0x141bf829a: mov rsi, rax
    rsi = v9449;

    // 0x141bf82b4: add rdx, rdi
    rdx = v9640;

    // 0x141bf82c4: mov rsi, rax
    rsi = v9449;

    // 0x141bf82de: add rbx, rdi
    rbx = v9689;

    // 0x141bf8300: mov rdx, rax
    rdx = v9449;

    // 0x141bf831a: add rbx, rsi
    rbx = v9753;

    // 0x141bf832e: mov rdx, rax
    rdx = v9449;

    // 0x141bf8348: add rbx, rsi
    rbx = v9813;

    // 0x141bf8370: add rdi, r11
    rdi = v9213;

    // 0x141bf83ac: mov rdi, qword ptr [rbp - 0x98]
    rdi = v8846;

    // 0x141bf83bc: sub rax, rdx
    rax = v9950;

    // 0x141bf83d6: add rsi, rdx
    rsi = v9987;

    // 0x141bf83dd: add rsi, rcx
    rsi = v9995;

    // 0x141bf83fe: mov rax, r15
    rax = v9495;

    // 0x141bf8407: imul rcx, qword ptr [rbp - 0x90]
    rcx = v10055;

    // 0x141bf840f: mov rax, r13
    rax = v9482;

    // 0x141bf8459: add rcx, rsi
    rcx = v10145;

    // 0x141bf8460: sub rdi, rsi
    rdi = v10137;

    // 0x141bf8470: mov rbx, rcx
    rbx = v10197;

    // 0x141bf84a8: add r10, rdx
    r10 = v9264;

    // 0x141bf84af: sub rcx, rdx
    rcx = v10254;

    // 0x141bf84bf: mov rsi, rax
    rsi = v10295;

    // 0x141bf84c7: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8884;

    // 0x141bf84cb: mov r10, rdx
    r10 = v10307;

    // 0x141bf84df: mov rax, r13
    rax = v10332;

    // 0x141bf84ed: mov r9, rdi
    r9 = v10345;

    // 0x141bf84ff: add r9, rcx
    r9 = v10358;

    // 0x141bf8509: mov r12, r9
    r12 = v10373;

    // 0x141bf850c: add r9, rax
    r9 = v10338;

    // 0x141bf8561: mov rcx, rsi
    rcx = v10452;

    // 0x141bf85de: mov rax, qword ptr [rbp - 0x70]
    rax = v8884;

    // 0x141bf85f1: mov rdx, rsi
    rdx = v10452;

    // 0x141bf8668: mov r14, qword ptr [rbp - 0x68]
    r14 = v9334;

    // 0x141bf8679: mov r10, rcx
    r10 = v10947;

    // 0x141bf869a: mov rax, qword ptr [rbp - 0x70]
    rax = v8884;

    // 0x141bf869e: mov rsi, rax
    rsi = v11006;

    // 0x141bf86a1: xor rsi, rdx
    rsi = v11004;

    // 0x141bf86a8: mov rcx, rsi
    rcx = v11017;

    // 0x141bf86af: mov r9, rsi
    r9 = v11017;

    // 0x141bf86c3: mov r8, rax
    r8 = v11006;

    // 0x141bf86c6: mov rbx, rax
    rbx = v11006;

    // 0x141bf86c9: xor r8, rdi
    r8 = v11046;

    // 0x141bf86d0: mov rcx, r8
    rcx = v11059;

    // 0x141bf86d7: mov rax, r8
    rax = v11059;

    // 0x141bf86f9: mov rsi, rbx
    rsi = v11050;

    // 0x141bf86fc: xor rsi, rdx
    rsi = v11110;

    // 0x141bf8703: mov rcx, rsi
    rcx = v11121;

    // 0x141bf870a: mov rdi, rsi
    rdi = v11121;

    // 0x141bf8723: add r11, r10
    r11 = v10981;

    // 0x141bf8759: mov r8, rdx
    r8 = v11236;

    // 0x141bf876d: mov r9, rbx
    r9 = v11050;

    // 0x141bf8770: mov rsi, rbx
    rsi = v11050;

    // 0x141bf8773: xor rsi, rdx
    rsi = v11251;

    // 0x141bf877a: mov rcx, rsi
    rcx = v11264;

    // 0x141bf8781: mov rdi, rsi
    rdi = v11264;

    // 0x141bf87b2: mov rsi, r9
    rsi = v11253;

    // 0x141bf87b5: xor rsi, rdx
    rsi = v11327;

    // 0x141bf87bc: mov rcx, rsi
    rcx = v11338;

    // 0x141bf87c3: mov rdi, rsi
    rdi = v11338;

    // 0x141bf87f5: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9697;

    // 0x141bf880b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v9761;

    // 0x141bf8824: mov rsi, qword ptr [rbp - 0x60]
    rsi = v9821;

    // 0x141bf883d: mov rsi, qword ptr [rbp - 0x48]
    rsi = v10007;

    // 0x141bf885a: mov r8, r13
    r8 = v11466;

    // 0x141bf885d: xor r8, rax
    r8 = v11479;

    // 0x141bf8864: mov rcx, r8
    rcx = v11490;

    // 0x141bf886b: mov rsi, r8
    rsi = v11490;

    // 0x141bf8872: shr rsi, cl
    rsi = v11505;

    // 0x141bf8886: mov r9, r13
    r9 = v11466;

    // 0x141bf8889: xor r9, r8
    r9 = v11530;

    // 0x141bf8890: mov rcx, r9
    rcx = v11541;

    // 0x141bf8897: mov rax, r9
    rax = v11541;

    // 0x141bf88b8: mov r10, rcx
    r10 = v11590;

    // 0x141bf88cc: mov r8, r13
    r8 = v11466;

    // 0x141bf88cf: xor r8, rsi
    r8 = v11610;

    // 0x141bf88d6: mov rcx, r8
    rcx = v11621;

    // 0x141bf88dd: mov r9, r8
    r9 = v11621;

    // 0x141bf8915: mov rdi, qword ptr [rbp - 0x90]
    rdi = v8836;

    // 0x141bf892c: sub rdx, r11
    rdx = v11734;

    // 0x141bf892f: imul rdx, rcx
    rdx = v11736;

    // 0x141bf8933: mov rcx, r10
    rcx = v11597;

    // 0x141bf8946: mov r8, r13
    r8 = v11466;

    // 0x141bf8949: xor r8, rsi
    r8 = v11759;

    // 0x141bf8950: mov rcx, r8
    rcx = v11770;

    // 0x141bf8957: mov r10, r8
    r10 = v11770;

    // 0x141bf8961: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10168;

    // 0x141bf8965: mov r9, qword ptr [rbp - 0x50]
    r9 = v10413;

    // 0x141bf899c: mov rbx, rsi
    rbx = v11856;

    // 0x141bf89ad: mov r8, r13
    r8 = v11466;

    // 0x141bf89b0: xor r8, rsi
    r8 = v11876;

    // 0x141bf89b7: mov rcx, r8
    rcx = v11887;

    // 0x141bf89be: mov rdi, r8
    rdi = v11887;

    // 0x141bf89d9: add rdx, r11
    rdx = v11744;

    // 0x141bf89dc: mov rax, rdi
    rax = v11927;

    // 0x141bf89f9: mov r10, r12
    r10 = v11803;

    // 0x141bf89fc: xor r10, rax
    r10 = v11973;

    // 0x141bf8a03: mov rcx, r10
    rcx = v11984;

    // 0x141bf8a0a: mov rsi, r10
    rsi = v11984;

    // 0x141bf8a18: add r8, rdx
    r8 = v11945;

    // 0x141bf8a2c: mov r10, r12
    r10 = v11803;

    // 0x141bf8a2f: xor r10, rdx
    r10 = v12036;

    // 0x141bf8a36: mov rcx, r10
    rcx = v12047;

    // 0x141bf8a3d: mov rax, r10
    rax = v12047;

    // 0x141bf8a5b: mov r10, r12
    r10 = v11803;

    // 0x141bf8a5e: xor r10, rdx
    r10 = v12094;

    // 0x141bf8a65: mov rcx, r10
    rcx = v12105;

    // 0x141bf8a6c: mov r11, r10
    r11 = v12105;

    // 0x141bf8a9a: mov rsi, r14
    rsi = v10956;

    // 0x141bf8aa7: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v9322;

    // 0x141bf8ac9: mov r14, r10
    r14 = v12219;

    // 0x141bf8adc: mov r10, r12
    r10 = v11803;

    // 0x141bf8adf: xor r10, rsi
    r10 = v12234;

    // 0x141bf8ae6: mov rcx, r10
    rcx = v12245;

    // 0x141bf8aed: mov rbx, r10
    rbx = v12245;

    // 0x141bf8b1f: mov r11, rsi
    r11 = v12315;

    // 0x141bf8b33: mov rsi, r12
    rsi = v11803;

    // 0x141bf8b36: xor rsi, rdx
    rsi = v12335;

    // 0x141bf8b3d: mov rcx, rsi
    rcx = v12346;

    // 0x141bf8b44: mov rdi, rsi
    rdi = v12346;

    // 0x141bf8b5f: mov rax, rdi
    rax = v12386;

    // 0x141bf8b6c: sub rax, r14
    rax = v12406;

    // 0x141bf8b8d: mov rax, r12
    rax = v11803;

    // 0x141bf8b90: xor rax, rdi
    rax = v12454;

    // 0x141bf8b97: mov rcx, rax
    rcx = v12465;

    // 0x141bf8b9e: mov rdx, rax
    rdx = v12465;

    // 0x141bf8bb5: mov rbx, r12
    rbx = v11803;

    // 0x141bf8bb8: xor r12, r10
    r12 = v12501;

    // 0x141bf8bbf: mov rcx, r12
    rcx = v12512;

    // 0x141bf8bc6: mov rsi, r12
    rsi = v12512;

    // 0x141bf8bdf: mov rax, qword ptr [rbp - 0x68]
    rax = v9334;

    // 0x141bf8be5: mov r9, qword ptr [rbp - 0x88]
    r9 = v9921;

    // 0x141bf8bf3: add rdi, r8
    rdi = v12017;

    // 0x141bf8c30: mov rax, rbx
    rax = v12503;

    // 0x141bf8c33: xor rax, rdx
    rax = v12633;

    // 0x141bf8c3a: mov rcx, rax
    rcx = v12644;

    // 0x141bf8c41: mov r12, rax
    r12 = v12644;

    // 0x141bf8c48: shr r12, cl
    r12 = v12659;

    // 0x141bf8c79: mov r12, rbx
    r12 = v12503;

    // 0x141bf8c80: xor r12, r8
    r12 = v12719;

    // 0x141bf8c87: mov rcx, r12
    rcx = v12741;

    // 0x141bf8c8e: mov rdx, r12
    rdx = v12741;

    // 0x141bf8ccd: mov rdx, rbx
    rdx = v12503;

    // 0x141bf8cd0: xor rdx, r8
    rdx = v12830;

    // 0x141bf8cd7: mov rcx, rdx
    rcx = v12841;

    // 0x141bf8cde: mov rax, rdx
    rax = v12841;

    // 0x141bf8ce8: mov rcx, qword ptr [rbp - 0x40]
    rcx = v10266;

    // 0x141bf8cec: mov r12, qword ptr [rbp - 0x30]
    r12 = v10428;

    // 0x141bf8cf0: mov r11, qword ptr [rbp - 0xf8]
    r11 = v11165;

    // 0x141bf8d0c: sub rax, qword ptr [rbp - 0xd8]
    rax = v12905;

    // 0x141bf8d13: sub rax, r15
    rax = v12913;

    // 0x141bf8d16: sub rax, r10
    rax = v12921;

    // 0x141bf8d2d: add rdi, r10
    rdi = v12947;

    // 0x141bf8d48: mov r15, rdx
    r15 = v12975;

    // 0x141bf8d4b: add rax, rcx
    rax = v12965;

    // 0x141bf8d52: mov rdi, qword ptr [rbp - 0x80]
    rdi = v8728;

    // 0x141bf8d56: mov r8, qword ptr [rbp - 0x28]
    r8 = v8702;

    // 0x141bf8d5a: sub r8, rdi
    r8 = t25;

    // 0x141bf8d5d: mov rax, qword ptr [rbp - 0x50]
    rax = v11856;

    // 0x141bf8d61: or rax, qword ptr [rbp - 0x10]
    rax = v11716;

    // 0x141bf8d69: or rax, qword ptr [rbp - 0x60]
    rax = v13021;

    // 0x141bf8d6d: imul rax, r8
    rax = v13011;

    // 0x141bf8d71: mov rcx, qword ptr [rbp - 0x68]
    rcx = v9334;

    // 0x141bf8d7b: mov rdx, r13
    rdx = v11466;

    // 0x141bf8d81: mov r9, qword ptr [rbp - 0xb0]
    r9 = v12315;

    // 0x141bf8d88: mov r14, r9
    r14 = v13076;

    // 0x141bf8d8b: mov r11, qword ptr [rbp - 0x18]
    r11 = v12206;

    // 0x141bf8d8f: or r14, r11
    r14 = v13080;

    // 0x141bf8d92: lea rcx, [rax + rdi]
    rcx = t26;

    // 0x141bf8d96: mov rsi, qword ptr [rbp - 0x48]
    rsi = v12503;

    // 0x141bf8d9a: sub rsi, rcx
    rsi = t27;

    // 0x141bf8da1: sub rdx, rcx
    rdx = t27;

    // 0x141bf8da4: add rcx, rsi
    rcx = v13089;

    // 0x141bf8da7: sub rdx, rsi
    rdx = v13105;

    // 0x141bf8daa: add rsi, rax
    rsi = v13046;

    // 0x141bf8dad: mov rax, r8
    rax = v13011;

    // 0x141bf8db0: sub rax, rsi
    rax = t28;

    // 0x141bf8db3: mov rsi, qword ptr [rbp - 0x20]
    rsi = v12593;

    // 0x141bf8dbb: add rcx, rdx
    rcx = v13113;

    // 0x141bf8dbe: sub rax, rdx
    rax = v13139;

    // 0x141bf8dc5: add rax, rcx
    rax = v13153;

    // 0x141bf8dc8: mov rcx, rax
    rcx = v13173;

    // 0x141bf8dcb: mov r12, qword ptr [rbp - 0xe0]
    r12 = v11832;

    // 0x141bf8dd9: mov rax, qword ptr [rbp - 0xc0]
    rax = v8936;

    // 0x141bf8de0: mov rdx, qword ptr [rbp - 0x38]
    rdx = v8715;

    // 0x141bf8de4: sub rdx, rax
    rdx = t29;

    // 0x141bf8dea: mov r8b, byte ptr [rbp - 2]
    r8 = t30;

    // 0x141bf8dfd: or r10, r15
    r10 = v13217;

    // 0x141bf8e00: imul rdx, r10
    rdx = v13196;

    // 0x141bf8e04: add rdx, rax
    rdx = t31;

    // 0x141bf8e07: mov rax, rdi
    rax = v13007;

    // 0x141bf8e0a: mov rdi, qword ptr [rbp - 0x100]
    rdi = v11432;

    // 0x141bf8e11: sub rax, rdi
    rax = v13254;

    // 0x141bf8e14: mov rbx, r15
    rbx = v12986;

    // 0x141bf8e17: or rbx, rsi
    rbx = v13147;

    // 0x141bf8e1e: or rbx, r9
    rbx = v13076;

    // 0x141bf8e25: mov rsi, rbx
    rsi = v13286;

    // 0x141bf8e28: or rsi, r11
    rsi = v13080;

    // 0x141bf8e2b: mov r9, rsi
    r9 = v13306;

    // 0x141bf8e35: or r8b, bl
    r8 = t30;

    // 0x141bf8e3f: mov r12, qword ptr [rbp - 0x130]
    r12 = v8652;

    // 0x141bf8e46: mov rsi, qword ptr [rbp - 0x40]
    rsi = v12988;

    // 0x141bf8e58: setne dl
    rdx = t32;

    // 0x141bf8e5b: or dl, bl
    rdx = t32;

    // 0x141bf8e5d: and dl, r8b
    rdx = t33;

    // 0x141bf8e63: mov r11, r9
    r11 = v13313;

    // 0x141bf8e66: or r11, rdx
    r11 = v13395;

    // 0x141bf8e6d: add rax, rdi
    rax = v13256;

    // 0x141bf8e75: or r14, rdx
    r14 = v13395;

    // 0x141bf8e78: mov rdx, r13
    rdx = v11466;

    // 0x141bf8e7b: mov r9, qword ptr [rbp - 0x170]
    r9 = v8856;

    // 0x141bf8e82: or rdx, r9
    rdx = v13438;

    // 0x141bf8e85: lea r8, [r9 + r13]
    r8 = v13438;

    // 0x141bf8e89: mov rdi, r8
    rdi = v13447;

    // 0x141bf8e8f: mov rsi, qword ptr [rbp - 0x178]
    rsi = v8819;

    // 0x141bf8e96: sub rsi, r13
    rsi = v13459;

    // 0x141bf8e9d: add rsi, r13
    rsi = v11466;

    // 0x141bf8ea0: mov rdx, r9
    rdx = v13438;

    // 0x141bf8ea3: sub rdx, qword ptr [rbp - 0x58]
    rdx = v13481;

    // 0x141bf8eb5: mov rbx, r13
    rbx = v11466;

    // 0x141bf8ebb: and rdi, rcx
    rdi = t34;

    // 0x141bf8ebe: shr r9, 0x27
    r9 = t35;

    // 0x141bf8ec9: or eax, r9d
    rax = t36;

    // 0x141bf8ecf: adc r13d, r9d
    r13 = t37;

    // 0x141bf8ed8: sbb r13d, eax
    r13 = t38;

    // 0x141bf8ee0: shl r13, 0x27
    r13 = t39;

    // 0x141bf8ee4: or r13, r8
    r13 = v13589;

    // 0x141bf8ee7: mov rax, qword ptr [rbp - 0x180]
    rax = v8871;

    // 0x141bf8eee: sub rax, r13
    rax = t40;

    // 0x141bf8ef1: imul rax, r10
    rax = v13605;

    // 0x141bf8ef5: add rax, r13
    rax = t41;

    // 0x141bf8ef8: mov rcx, rax
    rcx = v13617;

    // 0x141bf8efb: mov rax, qword ptr [rbp - 0x58]
    rax = v11415;

    // 0x141bf8eff: sub r13, rax
    r13 = v13596;

    // 0x141bf8f02: add rax, r14
    rax = v13491;

    // 0x141bf8f05: sub r13, r14
    r13 = v13629;

    // 0x141bf8f08: sub rdx, r14
    rdx = v13483;

    // 0x141bf8f10: add rax, r13
    rax = v13661;

    // 0x141bf8f13: sub rdx, r13
    rdx = v13653;

    // 0x141bf8f1b: add rdx, rax
    rdx = v13665;

    // 0x141bf8f3f: add rax, qword ptr [rbp - 0x148]
    rax = v9495;

    // 0x141bf8f56: mov rdx, qword ptr [rbp - 0x190]
    rdx = v8923;

    // 0x141bf8f5d: imul eax, edx, 0x43684ec9
    rax = t42;

    // 0x141bf8f63: mov rdi, qword ptr [rbp - 0x70]
    rdi = v8884;

    // 0x141bf8f67: sub rax, rdi
    rax = v13754;

    // 0x141bf8f6a: mov r8, qword ptr [rbp - 0x28]
    r8 = v13021;

    // 0x141bf8f6e: imul rax, r8
    rax = v13760;

    // 0x141bf8f72: mov rcx, qword ptr [rbp - 0x120]
    rcx = v10947;

    // 0x141bf8f79: sub rcx, rdi
    rcx = v13774;

    // 0x141bf8f7c: sub rcx, rax
    rcx = t43;

    // 0x141bf8f7f: mov r9, qword ptr [rbp - 0x18]
    r9 = v12206;

    // 0x141bf8f87: add rcx, rax
    rcx = v13770;

    // 0x141bf8f8a: lea rax, [rcx + rdi]
    rax = v13798;

    // 0x141bf8f8e: neg rcx
    rcx = t44;

    // 0x141bf8f96: add rcx, rax
    rcx = v13806;

    // 0x141bf8fa1: mov rax, qword ptr [rbp - 0x188]
    rax = v8897;

    // 0x141bf8fa8: mov rcx, qword ptr [rbp - 0x110]
    rcx = v11449;

    // 0x141bf8faf: sub rax, rcx
    rax = v13839;

    // 0x141bf8fb6: add rax, rcx
    rax = v13841;

    // 0x141bf8fc1: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v8949;

    // 0x141bf8fc8: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v8910;

    // 0x141bf8fcf: sub rsi, rcx
    rsi = t45;

    // 0x141bf8fd2: mov rax, qword ptr [rbp - 0x10]
    rax = v11716;

    // 0x141bf8fd6: or rax, r9
    rax = v13886;

    // 0x141bf8fdd: mov r14, qword ptr [rbp - 0x50]
    r14 = v11856;

    // 0x141bf8fe1: or rax, r14
    rax = v13888;

    // 0x141bf8fe4: mov r13, qword ptr [rbp - 0xb0]
    r13 = v12315;

    // 0x141bf8feb: or rax, r13
    rax = v13908;

    // 0x141bf8fee: or rax, qword ptr [rbp - 0x38]
    rax = v13917;

    // 0x141bf8ff2: imul rax, rsi
    rax = v13878;

    // 0x141bf8ff6: add rax, rcx
    rax = t46;

    // 0x141bf9001: mov rsi, qword ptr [rbp - 0x160]
    rsi = v9594;

    // 0x141bf9008: sub rsi, rdi
    rsi = v13954;

    // 0x141bf900f: sub rdx, rdi
    rdx = v13751;

    // 0x141bf9016: sub rdx, rsi
    rdx = v13968;

    // 0x141bf9019: mov rsi, qword ptr [rbp - 0x80]
    rsi = v13306;

    // 0x141bf9021: add rdx, rax
    rdx = v13976;

    // 0x141bf902c: mov rax, qword ptr [rbp - 0xc0]
    rax = v8936;

    // 0x141bf9033: mov rdx, qword ptr [rbp - 0x168]
    rdx = v9530;

    // 0x141bf903a: sub rax, rdx
    rax = v14011;

    // 0x141bf9041: add rax, rdx
    rax = v14013;

    // 0x141bf904c: mov rdx, qword ptr [rbp - 0x150]
    rdx = v9871;

    // 0x141bf9053: imul rdx, r8
    rdx = v14046;

    // 0x141bf9057: mov r11, qword ptr [rbp - 0x158]
    r11 = v9186;

    // 0x141bf905e: mov rax, rcx
    rax = v13874;

    // 0x141bf9061: add rax, r11
    rax = t47;

    // 0x141bf9064: sub rax, rdx
    rax = t48;

    // 0x141bf907f: add rdx, rax
    rdx = v14072;

    // 0x141bf9094: mov r9, qword ptr [rbp - 0x1b8]
    r9 = v8975;

    // 0x141bf909b: sub r9, rsi
    r9 = v14117;

    // 0x141bf90a3: mov r8, qword ptr [rbp - 0x1c0]
    r8 = v8962;

    // 0x141bf90aa: sbb r8, rdi
    r8 = v14129;

    // 0x141bf90ad: mov rax, qword ptr [rbp - 0x90]
    rax = v8836;

    // 0x141bf90b4: mov r10, qword ptr [rbp - 0x88]
    r10 = v9921;

    // 0x141bf90c4: mov rdx, rax
    rdx = v14150;

    // 0x141bf90d3: mov rbx, qword ptr [rbp - 0x128]
    rbx = v11236;

    // 0x141bf90df: mov r15, qword ptr [rbp - 0x68]
    r15 = v9334;

    // 0x141bf90e8: mov rdx, rbx
    rdx = v14190;

    // 0x141bf9102: mov rax, rdx
    rax = v14197;

    // 0x141bf9114: add rdx, r8
    rdx = v14249;

    // 0x141bf9117: add rax, rsi
    rax = v14115;

    // 0x141bf912d: mov rdi, qword ptr [rbp - 0x60]
    rdi = v11690;

    // 0x141bf9131: mov rsi, qword ptr [rbp - 0x10]
    rsi = v13888;

    // 0x141bf9135: or rsi, rdi
    rsi = v14306;

    // 0x141bf9138: or rsi, r14
    rsi = v14308;

    // 0x141bf913b: or rsi, r13
    rsi = v14315;

    // 0x141bf913e: mov rax, qword ptr [rbp - 0x1b0]
    rax = v9194;

    // 0x141bf9145: imul rsi, rax
    rsi = v14329;

    // 0x141bf9149: mov rdx, r11
    rdx = v14052;

    // 0x141bf914c: mov r9, qword ptr [rbp - 0x48]
    r9 = v12503;

    // 0x141bf9150: add rdx, r9
    rdx = v14335;

    // 0x141bf9153: sub rdx, rsi
    rdx = t49;

    // 0x141bf915b: sub rax, rsi
    rax = t50;

    // 0x141bf915e: sub rax, rdx
    rax = v14359;

    // 0x141bf9166: add rsi, rcx
    rsi = t51;

    // 0x141bf9169: add rsi, rdx
    rsi = v14379;

    // 0x141bf916c: add rsi, rax
    rsi = v14387;

    // 0x141bf9177: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v8689;

    // 0x141bf917e: mov rdx, qword ptr [rbp - 0x138]
    rdx = v11184;

    // 0x141bf9199: mov r9, qword ptr [rbp - 0x108]
    r9 = v12386;

    // 0x141bf91a3: mov r11, qword ptr [rbp - 0x28]
    r11 = v13021;

    // 0x141bf91a7: imul rcx, r11
    rcx = v14430;

    // 0x141bf91cf: add rax, rdx
    rax = v14490;

    // 0x141bf9211: mov rdx, rsi
    rdx = v14414;

    // 0x141bf9214: mov r9, qword ptr [rbp - 0x98]
    r9 = v8846;

    // 0x141bf922b: add rcx, rax
    rcx = v14571;

    // 0x141bf925c: add rcx, rdx
    rcx = v14610;

    // 0x141bf925f: imul rcx, r11
    rcx = v14612;

    // 0x141bf9278: sub rdx, rsi
    rdx = v14624;

    // 0x141bf928c: sub rdx, rdi
    rdx = v14646;

    // 0x141bf92a1: add rax, r9
    rax = v14559;

    // 0x141bf92a7: add rax, rsi
    rax = v14698;

    // 0x141bf92aa: add rax, rdi
    rax = v14706;

    // 0x141bf92ad: add rax, r8
    rax = v14714;

    // 0x141bf92c8: pop rbp
    rbp = v8662;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v14524;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v14579;

    // 0x14038d65a: mov rsp, r12
    rsp = v13342;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t52;
    zmm0 = t53;
    zmm0 = t54;
    zmm0 = t55;
    zmm0 = t56;
    zmm0 = t57;

    // 0x14038d691: mov r12, rsp
    r12 = v15564;

    // 0x141c3ca87: mov rbp, rsp
    rbp = v15656;

    // 0x141c3ca99: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v15617;

    // 0x141c3caf7: mov rbx, r8
    rbx = v15759;

    // 0x141c3cb14: mov r11, rsi
    r11 = v15738;

    // 0x141c3cb21: mov rcx, rsi
    rcx = v15801;

    // 0x141c3cb24: mov r9, rsi
    r9 = v15801;

    // 0x141c3cb3a: imul rsi, rax
    rsi = v15825;

    // 0x141c3cb55: mov rcx, r9
    rcx = v15805;

    // 0x141c3cb6f: imul rsi, rax
    rsi = v15904;

    // 0x141c3cb76: mov r8, rdi
    r8 = v15740;

    // 0x141c3cb88: mov rdi, r9
    rdi = v15805;

    // 0x141c3cb8b: mov rcx, r9
    rcx = v15805;

    // 0x141c3cb8e: sub rcx, r10
    rcx = v15949;

    // 0x141c3cb95: mov rsi, rax
    rsi = v15799;

    // 0x141c3cb98: imul rsi, rcx
    rsi = v15951;

    // 0x141c3cbbd: imul rsi, rax
    rsi = v16006;

    // 0x141c3cbc1: add r9, r10
    r9 = v15989;

    // 0x141c3cbdb: mov rsi, rax
    rsi = v16054;

    // 0x141c3cbe8: mov r10, rdi
    r10 = v15947;

    // 0x141c3cc26: add r10, rax
    r10 = v16083;

    // 0x141c3cc29: mov rcx, r8
    rcx = v15924;

    // 0x141c3cc2c: mov r9, r8
    r9 = v15924;

    // 0x141c3cc5a: mov r8, qword ptr [r12 + 0x30]
    r8 = v13246;

    // 0x141c3cc5f: add r8, rcx
    r8 = t58;

    // 0x141c3cc69: add rcx, qword ptr [r12 + 0x120]
    rcx = v16196;

    // 0x141c3cc8c: mov rcx, qword ptr [r12 + 0x170]
    rcx = v14395;

    // 0x141c3cc94: add rcx, r8
    rcx = t59;

    // 0x141c3ccb8: add r10, rdi
    r10 = v16135;

    // 0x141c3cce3: mov r10, rsi
    r10 = v16375;

    // 0x141c3ccfa: sub rcx, rax
    rcx = v16399;

    // 0x141c3ccfd: sub rcx, rdi
    rcx = v16407;

    // 0x141c3cd0d: mov rsi, rax
    rsi = v16425;

    // 0x141c3cd10: mov rdx, qword ptr [r12 + 0xf0]
    rdx = t60;

    // 0x141c3cd1f: mov rax, rdx
    rax = v16435;

    // 0x141c3cd22: shr rax, 0x28
    rax = t61;

    // 0x141c3cd30: imul rcx, rax
    rcx = t62;

    // 0x141c3cd3e: and rax, rdx
    rax = t63;

    // 0x141c3cd4b: imul r8, rax
    r8 = t64;

    // 0x141c3cd4f: add r8, rcx
    r8 = t65;

    // 0x141c3cd77: lea rdi, [rcx + rdx]
    rdi = t66;

    // 0x141c3cd7f: mov eax, r8d
    rax = t67;

    // 0x141c3cd82: and eax, 0x1099fd7
    rax = t68;

    // 0x141c3cd87: add eax, eax
    rax = t69;

    // 0x141c3cd8f: lea edx, [r8 + r14]
    rdx = t70;

    // 0x141c3cd99: and edx, r11d
    rdx = t71;

    // 0x141c3cd9c: neg eax
    rax = t72;

    // 0x141c3cd9e: lea r10d, [r8 + rax]
    r10 = t73;

    // 0x141c3cda2: add r10d, 0x9099fd7
    r10 = t74;

    // 0x141c3cda9: and r10d, r11d
    r10 = t75;

    // 0x141c3cdac: mov r13, r8
    r13 = v16478;

    // 0x141c3cdaf: shr r13, 0x1c
    r13 = t76;

    // 0x141c3cdba: mov r12, r8
    r12 = v16478;

    // 0x141c3cdbd: shr r12, 0x1b
    r12 = t77;

    // 0x141c3cdc1: and r12d, 0xea90871
    r12 = t78;

    // 0x141c3cdcd: setb bl
    rbx = t79;

    // 0x141c3cdd6: seta r14b
    r14 = t80;

    // 0x141c3cdda: add r13d, ebx
    r13 = t81;

    // 0x141c3cde3: lea edx, [r9 + r13]
    rdx = t82;

    // 0x141c3cde7: mov eax, edx
    rax = t82;

    // 0x141c3cde9: and eax, r11d
    rax = t83;

    // 0x141c3cdec: sub edx, r12d
    rdx = t84;

    // 0x141c3cdef: sub edx, r14d
    rdx = t85;

    // 0x141c3cdf2: and r11d, edx
    r11 = t86;

    // 0x141c3cdf5: shl rdx, 0x1c
    rdx = t87;

    // 0x141c3cdf9: or r10, rdx
    r10 = t88;

    // 0x141c3cdfc: mov rdx, r8
    rdx = v16478;

    // 0x141c3cdff: shr rdx, 0x38
    rdx = t89;

    // 0x141c3ce03: shr r8, 0x37
    r8 = t90;

    // 0x141c3ce07: and r8b, 0x1f
    r8 = t91;

    // 0x141c3ce0e: setb r9b
    r9 = t92;

    // 0x141c3ce19: sete r13b
    r13 = t93;

    // 0x141c3ce1d: and bl, r13b
    rbx = t94;

    // 0x141c3ce20: or bl, r9b
    rbx = t95;

    // 0x141c3ce26: seta al
    rax = t96;

    // 0x141c3ce29: add r12d, r14d
    r12 = t97;

    // 0x141c3ce2c: neg r12d
    r12 = t98;

    // 0x141c3ce36: sete r9b
    r9 = t99;

    // 0x141c3ce3a: and r14b, r9b
    r14 = t100;

    // 0x141c3ce3d: or r14b, al
    r14 = t101;

    // 0x141c3ce40: add r14b, r8b
    r14 = t102;

    // 0x141c3ce43: add bl, dl
    rbx = t103;

    // 0x141c3ce45: sub bl, r14b
    rbx = t104;

    // 0x141c3ce52: and rdx, r10
    rdx = t105;

    // 0x141c3ce55: add bl, 0xf
    rbx = t106;

    // 0x141c3ce58: movzx eax, bl
    rax = t107;

    // 0x141c3ce5b: shl rax, 0x38
    rax = t108;

    // 0x141c3ce5f: or rdx, rax
    rdx = t109;

    // 0x141c3ce69: sub rcx, rdi
    rcx = v16520;

    // 0x141c3ce6c: add rdi, rsi
    rdi = v16510;

    // 0x141c3ce7c: add rcx, rdx
    rcx = t110;

    // 0x141c3ce7f: mov rsi, qword ptr [rbp - 0x48]
    rsi = v16375;

    // 0x141c3ce87: add rax, rcx
    rax = v16928;

    // 0x141c3ce9b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v15875;

    // 0x141c3ceaf: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v15708;

    // 0x141c3ceb6: or rdx, rsi
    rdx = v16998;

    // 0x141c3ceb9: imul rdx, rax
    rdx = v16990;

    // 0x141c3cecb: mov r8, qword ptr [rbp - 0x68]
    r8 = v15945;

    // 0x141c3cecf: mov rdi, r8
    rdi = v17021;

    // 0x141c3ced2: xor rdi, rax
    rdi = v17019;

    // 0x141c3ced9: mov rcx, rdi
    rcx = v17032;

    // 0x141c3cee0: mov rsi, rdi
    rsi = v17032;

    // 0x141c3cf05: mov rdi, r8
    rdi = v17021;

    // 0x141c3cf08: mov r9, r8
    r9 = v17021;

    // 0x141c3cf0b: xor rdi, rax
    rdi = v17091;

    // 0x141c3cf12: mov rcx, rdi
    rcx = v17104;

    // 0x141c3cf19: mov rdx, rdi
    rdx = v17104;

    // 0x141c3cf44: xor r8, rdi
    r8 = v17161;

    // 0x141c3cf4b: mov rcx, r8
    rcx = v17170;

    // 0x141c3cf52: mov rsi, r8
    rsi = v17170;

    // 0x141c3cf70: mov r8, r9
    r8 = v17095;

    // 0x141c3cf73: mov r10, r9
    r10 = v17095;

    // 0x141c3cf76: xor r8, rdi
    r8 = v17217;

    // 0x141c3cf7d: mov rcx, r8
    rcx = v17230;

    // 0x141c3cf84: mov r9, r8
    r9 = v17230;

    // 0x141c3cfd1: mov r8, r10
    r8 = v17221;

    // 0x141c3cfd4: xor r8, rdi
    r8 = v17332;

    // 0x141c3cfdb: mov rcx, r8
    rcx = v17343;

    // 0x141c3cfe2: mov r9, r8
    r9 = v17343;

    // 0x141c3d011: mov r11, qword ptr [rbp - 0x88]
    r11 = v15573;

    // 0x141c3d026: mov rsi, r14
    rsi = v17422;

    // 0x141c3d029: xor rsi, rdx
    rsi = v17424;

    // 0x141c3d030: mov rcx, rsi
    rcx = v17435;

    // 0x141c3d037: mov rax, rsi
    rax = v17435;

    // 0x141c3d04e: mov rdi, r14
    rdi = v17422;

    // 0x141c3d051: xor rdi, rsi
    rdi = v17471;

    // 0x141c3d058: mov rcx, rdi
    rcx = v17482;

    // 0x141c3d05f: mov r9, rdi
    r9 = v17482;

    // 0x141c3d080: mov r12, r15
    r12 = v15680;

    // 0x141c3d083: mov r10, qword ptr [rbp - 0x20]
    r10 = v15759;

    // 0x141c3d09b: sub rdx, r8
    rdx = v17563;

    // 0x141c3d0c7: mov r9, r14
    r9 = v17422;

    // 0x141c3d0ca: xor r9, rsi
    r9 = v17605;

    // 0x141c3d0d1: mov rcx, r9
    rcx = v17616;

    // 0x141c3d0d8: mov r13, r9
    r13 = v17616;

    // 0x141c3d0e2: mov rcx, r11
    rcx = v17420;

    // 0x141c3d0e5: mov r11, qword ptr [r11]
    r11 = v15596;

    // 0x141c3d0ec: mov r11, qword ptr [rcx + 8]
    r11 = v13181;

    // 0x141c3d0fb: mov r11, qword ptr [rcx + 0x100]
    r11 = v13935;

    // 0x141c3d13d: mov r11, qword ptr [rbp - 0x98]
    r11 = v16435;

    // 0x141c3d144: mov r15, qword ptr [rbp - 0x18]
    r15 = v15845;

    // 0x141c3d171: mov r9, r14
    r9 = v17422;

    // 0x141c3d174: xor r9, rsi
    r9 = v17775;

    // 0x141c3d17b: mov rcx, r9
    rcx = v17786;

    // 0x141c3d182: mov r13, r9
    r13 = v17786;

    // 0x141c3d196: mov r11, qword ptr [rbp - 0x38]
    r11 = v15926;

    // 0x141c3d19a: movdqu xmm0, xmmword ptr [rcx + r11]
    zmm0 = t111;

    // 0x141c3d1cc: mov r9, rcx
    r9 = v17871;

    // 0x141c3d1dd: xor r14, rsi
    r14 = v17891;

    // 0x141c3d1e4: mov rcx, r14
    rcx = v17900;

    // 0x141c3d1eb: mov rdi, r14
    rdi = v17900;

    // 0x141c3d1ff: add rdx, r8
    rdx = v17416;

    // 0x141c3d202: sub rdi, rdx
    rdi = v17940;

    // 0x141c3d216: mov rdi, rax
    rdi = v17973;

    // 0x141c3d223: mov rsi, rbx
    rsi = v17673;

    // 0x141c3d226: xor rsi, rax
    rsi = v17979;

    // 0x141c3d22d: mov rcx, rsi
    rcx = v17990;

    // 0x141c3d234: mov r14, rsi
    r14 = v17990;

    // 0x141c3d23e: add rdi, rdx
    rdi = v17947;

    // 0x141c3d241: mov r8, rdi
    r8 = v18019;

    // 0x141c3d255: mov rdx, rbx
    rdx = v17673;

    // 0x141c3d258: xor rdx, rax
    rdx = v18040;

    // 0x141c3d25f: mov rcx, rdx
    rcx = v18051;

    // 0x141c3d266: mov rsi, rdx
    rsi = v18051;

    // 0x141c3d291: mov rdi, rbx
    rdi = v17673;

    // 0x141c3d294: xor rdi, rsi
    rdi = v18107;

    // 0x141c3d29b: mov rcx, rdi
    rcx = v18118;

    // 0x141c3d2a2: mov rdx, rdi
    rdx = v18118;

    // 0x141c3d2c0: mov rdi, rbx
    rdi = v17673;

    // 0x141c3d2c3: xor rdi, rsi
    rdi = v18165;

    // 0x141c3d2ca: mov rcx, rdi
    rcx = v18176;

    // 0x141c3d2d1: mov r9, rdi
    r9 = v18176;

    // 0x141c3d302: mov r9, qword ptr [rbp - 0x80]
    r9 = v15797;

    // 0x141c3d31a: sub rdi, r8
    rdi = v18270;

    // 0x141c3d33c: mov rdx, rbx
    rdx = v17673;

    // 0x141c3d33f: xor rdx, rax
    rdx = v18313;

    // 0x141c3d346: mov rcx, rdx
    rcx = v18324;

    // 0x141c3d34d: mov rsi, rdx
    rsi = v18324;

    // 0x141c3d368: mov rax, rsi
    rax = v18364;

    // 0x141c3d36b: sub rax, r8
    rax = v18382;

    // 0x141c3d375: sub rax, rdi
    rax = v18384;

    // 0x141c3d38f: mov rsi, rbx
    rsi = v17673;

    // 0x141c3d392: xor rsi, rdx
    rsi = v18421;

    // 0x141c3d399: mov rcx, rsi
    rcx = v18432;

    // 0x141c3d3a0: mov r15, rsi
    r15 = v18432;

    // 0x141c3d3a7: shr r15, cl
    r15 = v18447;

    // 0x141c3d3b4: mov r11, rbx
    r11 = v17673;

    // 0x141c3d3b7: xor r11, r13
    r11 = v18461;

    // 0x141c3d3be: mov rcx, r11
    rcx = v18472;

    // 0x141c3d3c5: mov rax, r11
    rax = v18472;

    // 0x141c3d3eb: mov rcx, qword ptr [rbp - 0x48]
    rcx = v16375;

    // 0x141c3d3f6: add rdx, r8
    rdx = v18027;

    // 0x141c3d403: sub rsi, rdx
    rsi = v18564;

    // 0x141c3d421: mov rcx, qword ptr [rbp - 0x28]
    rcx = v15972;

    // 0x141c3d425: mov r10, qword ptr [rbp - 0x68]
    r10 = v15945;

    // 0x141c3d43d: mov r15, rbx
    r15 = v17673;

    // 0x141c3d440: mov r8, rbx
    r8 = v17673;

    // 0x141c3d443: xor r15, r11
    r15 = v18635;

    // 0x141c3d44a: mov rcx, r15
    rcx = v18648;

    // 0x141c3d451: mov r13, r15
    r13 = v18648;

    // 0x141c3d465: mov r10, qword ptr [rbp - 0x30]
    r10 = v16026;

    // 0x141c3d471: mov rcx, qword ptr [rbp - 0x60]
    rcx = v16325;

    // 0x141c3d475: mov r10, qword ptr [rbp - 0x58]
    r10 = v16486;

    // 0x141c3d479: mov r12, qword ptr [rbp - 0x50]
    r12 = v16950;

    // 0x141c3d4aa: mov r15, rbx
    r15 = v17673;

    // 0x141c3d4ad: xor r15, r11
    r15 = v18741;

    // 0x141c3d4b4: mov rcx, r15
    rcx = v18752;

    // 0x141c3d4bb: mov r13, r15
    r13 = v18752;

    // 0x141c3d4cf: mov r10, qword ptr [rbp - 0xc8]
    r10 = v17061;

    // 0x141c3d505: mov r11, r8
    r11 = v18639;

    // 0x141c3d508: xor r11, r10
    r11 = v18825;

    // 0x141c3d50f: mov rcx, r11
    rcx = v18836;

    // 0x141c3d516: mov r13, r11
    r13 = v18836;

    // 0x141c3d52a: sub r13, qword ptr [rbp - 0xa8]
    r13 = v18876;

    // 0x141c3d531: sub r13, rdi
    r13 = v18883;

    // 0x141c3d534: sub r13, r14
    r13 = v18891;

    // 0x141c3d537: sub r13, rsi
    r13 = v18899;

    // 0x141c3d547: add rdx, qword ptr [rbp - 0x40]
    rdx = v17647;

    // 0x141c3d54b: add rdx, rsi
    rdx = v18925;

    // 0x141c3d56e: add rsi, rax
    rsi = v18943;

    // 0x141c3d575: mov rsi, qword ptr [rbp - 0x70]
    rsi = v15924;

    // 0x141c3d579: sub rsi, r8
    rsi = v18997;

    // 0x141c3d59f: mov r15, qword ptr [rbp - 0xb8]
    r15 = v17660;

    // 0x141c3d5a6: sub r15, r8
    r15 = v19051;

    // 0x141c3d5a9: mov rax, r8
    rax = v18639;

    // 0x141c3d5ba: mov r12, qword ptr [rbp - 0x18]
    r12 = v18574;

    // 0x141c3d5be: mov rdi, r12
    rdi = v19085;

    // 0x141c3d5c1: mov r11, qword ptr [rbp - 0x20]
    r11 = v18280;

    // 0x141c3d5c5: or rdi, r11
    rdi = v19089;

    // 0x141c3d5c8: mov r14, qword ptr [rbp - 0xb0]
    r14 = v18523;

    // 0x141c3d5cf: or rdi, r14
    rdi = v19098;

    // 0x141c3d5d2: or rdi, r10
    rdi = v18967;

    // 0x141c3d5d5: mov r8, qword ptr [rbp - 0x90]
    r8 = v17545;

    // 0x141c3d5dc: or r8, qword ptr [rbp - 0x38]
    r8 = v17871;

    // 0x141c3d5e0: or r8, rdi
    r8 = v19107;

    // 0x141c3d5e7: or rdi, r9
    rdi = v19130;

    // 0x141c3d5ea: or r9, r14
    r9 = v19130;

    // 0x141c3d5ed: or r9, r11
    r9 = v19139;

    // 0x141c3d5f0: mov r11, r9
    r11 = v19146;

    // 0x141c3d5f3: mov rbx, r15
    rbx = v19053;

    // 0x141c3d5f6: imul r11, r15
    r11 = v19053;

    // 0x141c3d5fa: sub rsi, r11
    rsi = t112;

    // 0x141c3d607: add r13, rsi
    r13 = t113;

    // 0x141c3d60a: lea rsi, [r11 + rax]
    rsi = v19157;

    // 0x141c3d615: add rsi, r13
    rsi = v19179;

    // 0x141c3d618: sub rbx, r13
    rbx = v19181;

    // 0x141c3d61f: add rbx, rsi
    rbx = v19193;

    // 0x141c3d622: mov r15, qword ptr [rbp - 0x88]
    r15 = v15573;

    // 0x141c3d629: mov rcx, qword ptr [rbp - 0x30]
    rcx = v18978;

    // 0x141c3d652: or r11, r10
    r11 = v19268;

    // 0x141c3d659: mov rax, qword ptr [rbp - 0x100]
    rax = v16206;

    // 0x141c3d660: imul rax, r11
    rax = v19293;

    // 0x141c3d664: add rax, rsi
    rax = t114;

    // 0x141c3d66e: or rdx, qword ptr [rbp - 0xa0]
    rdx = v15708;

    // 0x141c3d684: mov rax, qword ptr [rbp - 0x98]
    rax = v16435;

    // 0x141c3d68b: imul r13, rax
    r13 = t115;

    // 0x141c3d68f: or rdx, r14
    rdx = v19325;

    // 0x141c3d692: imul rdx, rax
    rdx = v19336;

    // 0x141c3d6a0: mov rcx, rdx
    rcx = v19349;

    // 0x141c3d6a3: imul rcx, rbx
    rcx = t116;

    // 0x141c3d6a7: add rcx, r13
    rcx = t117;

    // 0x141c3d6aa: imul rdx, r12
    rdx = t118;

    // 0x141c3d6b2: imul r12, rax
    r12 = t119;

    // 0x141c3d6b6: add r12, rdx
    r12 = t120;

    // 0x141c3d6b9: add r12, qword ptr [rbp - 0xf0]
    r12 = t121;

    // 0x141c3d6c0: imul rax, rbx
    rax = t122;

    // 0x141c3d6c4: add rax, rdx
    rax = t123;

    // 0x141c3d6cc: add rcx, r12
    rcx = v19361;

    // 0x141c3d6cf: sub rax, r12
    rax = v19399;

    // 0x141c3d6d6: add rax, rcx
    rax = v19411;

    // 0x141c3d6e0: mov rax, qword ptr [rbp - 0xd8]
    rax = v17675;

    // 0x141c3d6e7: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v17714;

    // 0x141c3d6ee: sub rax, rcx
    rax = v19450;

    // 0x141c3d6f5: add r8, rcx
    r8 = v19452;

    // 0x141c3d6ff: imul r11, qword ptr [rbp - 0x110]
    r11 = v16225;

    // 0x141c3d711: mov r12, r15
    r12 = v19221;

    // 0x141c3d714: mov rax, qword ptr [rbp - 0x108]
    rax = v16246;

    // 0x141c3d71b: add rax, qword ptr [rbp - 0x68]
    rax = v19510;

    // 0x141c3d71f: imul rdi, rax
    rdi = v19512;

    // 0x141c3d72d: mov rcx, qword ptr [rbp - 0x118]
    rcx = v16054;

    // 0x141c3d741: pshufd xmm1, xmm0, 0xee
    zmm1 = t124;

    // 0x141c3d746: movq rdi, xmm0
    rdi = t125;

    // 0x141c3d74b: mov r13, qword ptr [rbp - 0xe0]
    r13 = v17701;

    // 0x141c3d752: sub r13, rdi
    r13 = t126;

    // 0x141c3d755: movq r8, xmm1
    r8 = t127;

    // 0x141c3d75a: mov r11, qword ptr [rbp - 0xe8]
    r11 = v17688;

    // 0x141c3d761: sbb r11, r8
    r11 = t128;

    // 0x141c3d770: mov rax, qword ptr [rbp - 0x48]
    rax = v16375;

    // 0x141c3d77c: mov r10, qword ptr [rbp - 0x78]
    r10 = v17541;

    // 0x141c3d79f: or rax, rdx
    rax = v19673;

    // 0x141c3d7a2: imul r11, rax
    r11 = v19574;

    // 0x141c3d7a6: mul r13
    rax = v19562;
    rdx = t129;

    // 0x141c3d7a9: add rdx, r11
    rdx = t130;

    // 0x141c3d7ac: add rax, rdi
    rax = t131;

    // 0x141c3d7af: adc rdx, r8
    rdx = t132;

    // 0x141c3d7d2: mov rdi, qword ptr [rbp - 0x120]
    rdi = v16267;

    // 0x141c3d7d9: imul r9, rdi
    r9 = v19754;

    // 0x141c3d7dd: sub rax, r9
    rax = t133;

    // 0x141c3d7ea: add rdx, rax
    rdx = t134;

    // 0x141c3d7ed: mov rax, rdi
    rax = v19754;

    // 0x141c3d7f3: add r9, rsi
    r9 = t135;

    // 0x141c3d7f6: mov r10, qword ptr [rbp - 0x18]
    r10 = v18574;

    // 0x141c3d7fe: sub rax, rdx
    rax = v19780;

    // 0x141c3d801: add r9, rdx
    r9 = v19788;

    // 0x141c3d804: mov r11, qword ptr [rbp - 0x50]
    r11 = v18967;

    // 0x141c3d80c: add r9, rax
    r9 = v19810;

    // 0x141c3d83a: add rcx, rax
    rcx = v19855;

    // 0x141c3d84f: mov r8, qword ptr [rbp - 0x90]
    r8 = v17545;

    // 0x141c3d872: add rcx, r8
    rcx = v19900;

    // 0x141c3d87a: sub r8, rcx
    r8 = v19896;

    // 0x141c3d887: add rdx, r8
    rdx = v19922;

    // 0x141c3d88f: sub r8, rdx
    r8 = v19914;

    // 0x141c3d89c: add rsi, r8
    rsi = v19944;

    // 0x141c3d8a3: sub r8, rsi
    r8 = v19936;

    // 0x141c3d8b0: add rdi, r8
    rdi = v19966;

    // 0x141c3d8b7: sub r8, rdi
    r8 = v19958;

    // 0x141c3d8ba: mov r9, r8
    r9 = v19980;

    // 0x141c3d8c7: add r8, r9
    r8 = v19990;

    // 0x141c3d8ce: add rax, qword ptr [rbp - 0x70]
    rax = v15924;

    // 0x141c3d8d2: add rax, rcx
    rax = v20004;

    // 0x141c3d8d5: add rax, rdx
    rax = v20012;

    // 0x141c3d8d8: add rax, rsi
    rax = v20020;

    // 0x141c3d8db: add rax, rdi
    rax = v20028;

    // 0x141c3d8de: add rax, r8
    rax = v20036;

    // 0x141c3d8f9: pop rbp
    rbp = v14756;

    // 0x14039ed9d: mov rsp, r12
    rsp = v19508;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v19213;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v19299;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = 0x0;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = 0x0;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13625;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v19431;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = 0x0;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v19466;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v19489;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = 0x0;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v19536;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t136;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v19824;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14039edad: ret
    rsp = 0x7fff001ff0f0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t137;
    *(uint8_t*)0x7fff001fee4e = t138;
    *(uint8_t*)0x7fff001fee4d = t139;
    *(uint8_t*)0x7fff001fee4c = t140;
    *(uint8_t*)0x7fff001fee4b = t141;
    *(uint8_t*)0x7fff001fee4a = t142;
    *(uint8_t*)0x7fff001fee49 = t143;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t144;
    *(uint8_t*)0x7fff001fee76 = t145;
    *(uint8_t*)0x7fff001fee75 = t146;
    *(uint8_t*)0x7fff001fee74 = t147;
    *(uint8_t*)0x7fff001fee73 = t148;
    *(uint8_t*)0x7fff001fee72 = t149;
    *(uint8_t*)0x7fff001fee71 = t150;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t151;
    *(uint8_t*)0x7fff001fee96 = t152;
    *(uint8_t*)0x7fff001fee95 = t153;
    *(uint8_t*)0x7fff001fee94 = t154;
    *(uint8_t*)0x7fff001fee93 = t155;
    *(uint8_t*)0x7fff001fee92 = t156;
    *(uint8_t*)0x7fff001fee91 = t157;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t158;
    *(uint8_t*)0x7fff001feece = t159;
    *(uint8_t*)0x7fff001feecd = t160;
    *(uint8_t*)0x7fff001feecc = t161;
    *(uint8_t*)0x7fff001feecb = t162;
    *(uint8_t*)0x7fff001feeca = t163;
    *(uint8_t*)0x7fff001feec9 = t164;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t165;
    *(uint8_t*)0x7fff001fee26 = t166;
    *(uint8_t*)0x7fff001fee25 = t167;
    *(uint8_t*)0x7fff001fee24 = t168;
    *(uint8_t*)0x7fff001fee23 = t169;
    *(uint8_t*)0x7fff001fee22 = t170;
    *(uint8_t*)0x7fff001fee21 = t171;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t172;
    *(uint8_t*)0x7fff001fef2e = t173;
    *(uint8_t*)0x7fff001fef2d = t174;
    *(uint8_t*)0x7fff001fef2c = t175;
    *(uint8_t*)0x7fff001fef2b = t176;
    *(uint8_t*)0x7fff001fef2a = t177;
    *(uint8_t*)0x7fff001fef29 = t178;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t179;
    *(uint8_t*)0x7fff001fef3e = t180;
    *(uint8_t*)0x7fff001fef3d = t181;
    *(uint8_t*)0x7fff001fef3c = t182;
    *(uint8_t*)0x7fff001fef3b = t183;
    *(uint8_t*)0x7fff001fef3a = t184;
    *(uint8_t*)0x7fff001fef39 = t185;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t186;
    *(uint8_t*)0x7fff001fef46 = t187;
    *(uint8_t*)0x7fff001fef45 = t188;
    *(uint8_t*)0x7fff001fef44 = t189;
    *(uint8_t*)0x7fff001fef43 = t190;
    *(uint8_t*)0x7fff001fef42 = t191;
    *(uint8_t*)0x7fff001fef41 = t192;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t193;
    *(uint8_t*)0x7fff001fef66 = t194;
    *(uint8_t*)0x7fff001fef65 = t195;
    *(uint8_t*)0x7fff001fef64 = t196;
    *(uint8_t*)0x7fff001fef63 = t197;
    *(uint8_t*)0x7fff001fef62 = t198;
    *(uint8_t*)0x7fff001fef61 = t199;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t200;
    *(uint8_t*)0x7fff001fef96 = t201;
    *(uint8_t*)0x7fff001fef95 = t202;
    *(uint8_t*)0x7fff001fef94 = t203;
    *(uint8_t*)0x7fff001fef93 = t204;
    *(uint8_t*)0x7fff001fef92 = t205;
    *(uint8_t*)0x7fff001fef91 = t206;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t207;
    *(uint8_t*)0x7fff001fef9e = t208;
    *(uint8_t*)0x7fff001fef9d = t209;
    *(uint8_t*)0x7fff001fef9c = t210;
    *(uint8_t*)0x7fff001fef9b = t211;
    *(uint8_t*)0x7fff001fef9a = t212;
    *(uint8_t*)0x7fff001fef99 = t213;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t214;
    *(uint8_t*)0x7fff001fefb6 = t215;
    *(uint8_t*)0x7fff001fefb5 = t216;
    *(uint8_t*)0x7fff001fefb4 = t217;
    *(uint8_t*)0x7fff001fefb3 = t218;
    *(uint8_t*)0x7fff001fefb2 = t219;
    *(uint8_t*)0x7fff001fefb1 = t220;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1404110eb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141670c52: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141670c63: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140c0f743: push rbp
    *(uint8_t*)0x7fff001fee37 = t193;
    *(uint8_t*)0x7fff001fee36 = t194;
    *(uint8_t*)0x7fff001fee35 = t195;
    *(uint8_t*)0x7fff001fee34 = t196;
    *(uint8_t*)0x7fff001fee33 = t197;
    *(uint8_t*)0x7fff001fee32 = t198;
    *(uint8_t*)0x7fff001fee31 = t199;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140c0f76d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf7dd9b7654f6bfb;

    // 0x140c0f780: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf7dd9b7654f6bfc;

    // 0x140c0f789: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v2834;

    // 0x140c0f798: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v2849;

    // 0x140c0f7c3: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v2902;

    // 0x140c0f7d4: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v2923;

    // 0x140c0f7e8: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2943;

    // 0x140c0f7f8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x57c25be42de30228;

    // 0x140c0f7fe: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2979;

    // 0x140c0f811: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xec26ad1a5dd16042;

    // 0x140c0f887: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3009;

    // 0x140c0f8d6: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3102;

    // 0x140c0f8f0: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3264;

    // 0x140c0f916: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3301;

    // 0x140c0f981: mov qword ptr [rbp - 0xe0], r14
    *(uint64_t*)0x7fff001fed50 = v3013;

    // 0x140c0f99a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x2009b84f90cd8ea;

    // 0x140c0f9a3: mov dword ptr [rbp - 0xd0], edx
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x140c0f9d8: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3372;

    // 0x140c0f9e6: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x285b7e50ae8d1f22;

    // 0x140c0fa32: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfbd3e3d74a19c1a2;

    // 0x140c0fa38: mov dword ptr [rbp - 0xcc], eax
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x140c0fa6d: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x140c0faa5: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3782;

    // 0x140c0fac3: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x9e5741f061dab9de;

    // 0x140c0fafb: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3776;

    // 0x140c0fb0b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x2c8f7ac850ad5f7e;

    // 0x140c0fb14: mov dword ptr [rbp - 0xc8], edx
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x140c0fb5d: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xd530d634b7f40c5d;

    // 0x140c0fb63: mov dword ptr [rbp - 0xc4], eax
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x140c0fb77: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4046;

    // 0x140c0fb7f: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v4064;

    // 0x140c0fb8c: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v4077;

    // 0x140c0fba7: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4129;

    // 0x140c0fbb1: mov qword ptr [rbp - 0x150], rsi
    *(uint64_t*)0x7fff001fece0 = v4144;

    // 0x140c0fbc1: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4171;

    // 0x140c0fc29: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v4262;

    // 0x140c0fc37: mov qword ptr [rbp - 0x180], rdx
    *(uint64_t*)0x7fff001fecb0 = v4285;

    // 0x140c0fc48: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t221;
    *(uint8_t*)0x7fff001fecd6 = t222;
    *(uint8_t*)0x7fff001fecd5 = t223;
    *(uint8_t*)0x7fff001fecd4 = t224;
    *(uint8_t*)0x7fff001fecd3 = t225;
    *(uint8_t*)0x7fff001fecd2 = t226;
    *(uint8_t*)0x7fff001fecd1 = t227;
    *(uint64_t*)0x7fff001fecd0 = v4306;

    // 0x140c0fc57: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t228;
    *(uint8_t*)0x7fff001fecbe = t229;
    *(uint8_t*)0x7fff001fecbd = t230;
    *(uint8_t*)0x7fff001fecbc = t231;
    *(uint8_t*)0x7fff001fecbb = t232;
    *(uint8_t*)0x7fff001fecba = t233;
    *(uint8_t*)0x7fff001fecb9 = t234;
    *(uint64_t*)0x7fff001fecb8 = v4325;

    // 0x140c0fc65: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4348;

    // 0x140c0fc79: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v4367;

    // 0x140c0fc8d: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4390;

    // 0x140c0fca1: mov dword ptr [rbp - 0x70], eax
    *(uint32_t*)0x7fff001fedc0 = 0xb84e5c33;

    // 0x140c0fcbb: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xec26ad1a5dd16041;

    // 0x140c0fce4: mov qword ptr [rbp - 0x138], r8
    *(uint64_t*)0x7fff001fecf8 = v4375;

    // 0x140c0fcee: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4508;

    // 0x140c0fd51: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x140c0fd75: mov qword ptr [rbp - 0x158], rsi
    *(uint64_t*)0x7fff001fecd8 = v4669;

    // 0x140c0fe06: cmp rcx, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0fe44: cmp r12, rdi
    *(bytes<0>*)<sym> = v4728;

    // 0x140c0fe4a: cmp rbx, rdi
    *(bytes<0>*)<sym> = v4770;

    // 0x140c0fe71: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c0fe80: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v5029;

    // 0x140c0fe8b: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t235;
    *(uint8_t*)0x7fff001fee1e = t236;
    *(uint8_t*)0x7fff001fee1d = t237;
    *(uint8_t*)0x7fff001fee1c = t238;
    *(uint8_t*)0x7fff001fee1b = t239;
    *(uint8_t*)0x7fff001fee1a = t240;
    *(uint8_t*)0x7fff001fee19 = t241;
    *(uint64_t*)0x7fff001fee18 = v5042;

    // 0x140c0fe96: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t242;
    *(uint8_t*)0x7fff001fee0e = t243;
    *(uint8_t*)0x7fff001fee0d = t244;
    *(uint8_t*)0x7fff001fee0c = t245;
    *(uint8_t*)0x7fff001fee0b = t246;
    *(uint8_t*)0x7fff001fee0a = t247;
    *(uint8_t*)0x7fff001fee09 = t248;
    *(uint64_t*)0x7fff001fee08 = v5055;

    // 0x140c0fea1: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v5068;

    // 0x140c0feaf: mov qword ptr [rbp - 0x128], rdi
    *(uint64_t*)0x7fff001fed08 = v5081;

    // 0x140c0febd: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t249;
    *(uint8_t*)0x7fff001fecf6 = t250;
    *(uint8_t*)0x7fff001fecf5 = t251;
    *(uint8_t*)0x7fff001fecf4 = t252;
    *(uint8_t*)0x7fff001fecf3 = t253;
    *(uint8_t*)0x7fff001fecf2 = t254;
    *(uint8_t*)0x7fff001fecf1 = t255;
    *(uint64_t*)0x7fff001fecf0 = v5094;

    // 0x140c0fee6: mov qword ptr [rbp - 0x120], rsi
    *(uint64_t*)0x7fff001fed10 = v5136;

    // 0x140c0ff75: mov qword ptr [rbp - 0x130], r8
    *(uint64_t*)0x7fff001fed00 = v5289;

    // 0x140c1002d: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v5506;

    // 0x140c10051: movdqu xmmword ptr [rcx + rax], xmm0
    *(uint128_t*)0x7fff001feca0 = 0x0;

    // 0x140c10090: mov dword ptr [rcx + rdi], r15d
    *(uint32_t*)0x7fff001feca0 = 0xb84e5c33;

    // 0x140c100aa: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x180ccdfc7e62a746;

    // 0x140c100df: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v5705;

    // 0x140c100ee: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v5734;

    // 0x140c10112: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5777;

    // 0x140c1013e: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5840;

    // 0x140c10153: mov qword ptr [rbp - 0x110], r11
    *(uint64_t*)0x7fff001fed20 = v3323;

    // 0x140c10180: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v5932;

    // 0x140c101d9: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v6041;

    // 0x140c1023c: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v6163;

    // 0x140c1027e: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x400;

    // 0x140c10286: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c102c7: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x300000;

    // 0x140c102d1: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x300000;

    // 0x140c102e8: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c102f5: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c1030e: mov qword ptr [rcx + rdi], r9
    *(uint8_t*)0x7fff001feca7 = t256;
    *(uint8_t*)0x7fff001feca6 = t257;
    *(uint8_t*)0x7fff001feca5 = t258;
    *(uint8_t*)0x7fff001feca4 = t259;
    *(uint8_t*)0x7fff001feca3 = t260;
    *(uint8_t*)0x7fff001feca2 = t261;
    *(uint8_t*)0x7fff001feca1 = t262;
    *(uint64_t*)0x7fff001feca0 = v6491;

    // 0x140c10340: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6567;

    // 0x140c10356: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t263;
    *(uint8_t*)0x7fff001fed3e = t264;
    *(uint8_t*)0x7fff001fed3d = t265;
    *(uint8_t*)0x7fff001fed3c = t266;
    *(uint8_t*)0x7fff001fed3b = t267;
    *(uint8_t*)0x7fff001fed3a = t268;
    *(uint8_t*)0x7fff001fed39 = t269;
    *(uint64_t*)0x7fff001fed38 = v6601;

    // 0x140c10368: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v6624;

    // 0x140c10372: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t270;
    *(uint8_t*)0x7fff001fee1e = t271;
    *(uint8_t*)0x7fff001fee1d = t272;
    *(uint8_t*)0x7fff001fee1c = t273;
    *(uint8_t*)0x7fff001fee1b = t274;
    *(uint8_t*)0x7fff001fee1a = t275;
    *(uint8_t*)0x7fff001fee19 = t276;
    *(uint64_t*)0x7fff001fee18 = v6647;

    // 0x140c103b7: mov dword ptr [rbp - 0x58], edx
    *(uint32_t*)0x7fff001fedd8 = 0xc0000;

    // 0x140c103c7: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v6771;

    // 0x140c103d2: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x66f00c5;

    // 0x140c103f4: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xfe6f04c5;

    // 0x140c103fd: cmp r15d, eax
    *(bytes<0>*)<sym> = 0x1;

    // 0x140c10404: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c10407: mov qword ptr [rbp - 0x100], r15
    *(uint64_t*)0x7fff001fed30 = v6730;

    // 0x140c1041f: mov dword ptr [rbp - 0xbc], eax
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x140c10437: mov dword ptr [rbp - 0xc0], edx
    *(uint32_t*)0x7fff001fed70 = 0x6b74fb5;

    // 0x140c10475: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x6b74fb6;

    // 0x140c1047e: cmp esi, 0x144b04b
    *(bytes<0>*)<sym> = 0x6b74fb6;

    // 0x140c10490: cmp edx, ecx
    *(bytes<0>*)<sym> = 0xf9488000;

    // 0x140c1049c: test ebx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x1488000;

    // 0x140c104ec: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t277;
    *(uint8_t*)0x7fff001fee1e = t278;
    *(uint8_t*)0x7fff001fee1d = t279;
    *(uint8_t*)0x7fff001fee1c = t280;
    *(uint8_t*)0x7fff001fee1b = t281;
    *(uint8_t*)0x7fff001fee1a = t282;
    *(uint8_t*)0x7fff001fee19 = t283;
    *(uint64_t*)0x7fff001fee18 = v7248;

    // 0x140c10516: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7301;

    // 0x140c1053e: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v7336;

    // 0x140c10682: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v7710;

    // 0x140c106a1: mov qword ptr [rax + rcx], rdx
    *(uint64_t*)0x7fff001feca0 = v7733;

    // 0x140c10724: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v7878;

    // 0x140c10756: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x7f00000;

    // 0x140c10766: cmp dword ptr [rbp - 0xc0], r13d
    *(bytes<0>*)<sym> = 0xfff00000;

    // 0x140c10777: cmp r13d, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x6bb4fb5;

    // 0x140c10789: mov qword ptr [rcx], r13
    *(uint64_t*)0x7fff001fee40 = v8009;

    // 0x140c10790: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t284;
    *(uint8_t*)0x7fff001fee4e = t285;
    *(uint8_t*)0x7fff001fee4d = t286;
    *(uint8_t*)0x7fff001fee4c = t287;
    *(uint8_t*)0x7fff001fee4b = t288;
    *(uint8_t*)0x7fff001fee4a = t289;
    *(uint8_t*)0x7fff001fee49 = t290;
    *(uint64_t*)0x7fff001fee48 = v8022;

    // 0x140c10798: mov qword ptr [rcx + 0x48], rax
    *(uint64_t*)0x7fff001fee88 = v8035;

    // 0x140c107a0: mov qword ptr [rcx + 0xa8], rax
    *(uint64_t*)0x7fff001feee8 = v8048;

    // 0x140c107a7: mov qword ptr [rcx + 0xf0], r15
    *(uint64_t*)0x7fff001fef30 = v7502;

    // 0x140c107ae: mov qword ptr [rcx + 0xf8], rbx
    *(uint8_t*)0x7fff001fef3f = t291;
    *(uint8_t*)0x7fff001fef3e = t292;
    *(uint8_t*)0x7fff001fef3d = t293;
    *(uint8_t*)0x7fff001fef3c = t294;
    *(uint8_t*)0x7fff001fef3b = t295;
    *(uint8_t*)0x7fff001fef3a = t296;
    *(uint8_t*)0x7fff001fef39 = t297;
    *(uint64_t*)0x7fff001fef38 = v7516;

    // 0x140c107bc: mov qword ptr [rcx + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t298;
    *(uint8_t*)0x7fff001fef66 = t299;
    *(uint8_t*)0x7fff001fef65 = t300;
    *(uint8_t*)0x7fff001fef64 = t301;
    *(uint8_t*)0x7fff001fef63 = t302;
    *(uint8_t*)0x7fff001fef62 = t303;
    *(uint8_t*)0x7fff001fef61 = t304;
    *(uint64_t*)0x7fff001fef60 = v8083;

    // 0x140c107c3: mov qword ptr [rcx + 0x160], r14
    *(uint64_t*)0x7fff001fefa0 = v7702;

    // 0x140c107d1: mov qword ptr [rcx + 0x168], rax
    *(uint64_t*)0x7fff001fefa8 = v8107;

    // 0x140c10844: mov qword ptr [rbx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t305;
    *(uint8_t*)0x7fff001fefb6 = t306;
    *(uint8_t*)0x7fff001fefb5 = t307;
    *(uint8_t*)0x7fff001fefb4 = t308;
    *(uint8_t*)0x7fff001fefb3 = t309;
    *(uint8_t*)0x7fff001fefb2 = t310;
    *(uint8_t*)0x7fff001fefb1 = t311;
    *(uint64_t*)0x7fff001fefb0 = v8272;

    // 0x140c108e0: mov qword ptr [rbx + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8451;

    // 0x141bf7f03: push rbp
    *(uint8_t*)0x7fff001fee37 = t312;
    *(uint8_t*)0x7fff001fee36 = t313;
    *(uint8_t*)0x7fff001fee35 = t314;
    *(uint8_t*)0x7fff001fee34 = t315;
    *(uint8_t*)0x7fff001fee33 = t316;
    *(uint8_t*)0x7fff001fee32 = t317;
    *(uint8_t*)0x7fff001fee31 = t318;
    *(uint64_t*)0x7fff001fee30 = v8662;

    // 0x141bf7f12: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xfc;
    *(uint8_t*)0x7fff001fed6e = 0x69;
    *(uint8_t*)0x7fff001fed6d = 0x9d;
    *(uint8_t*)0x7fff001fed6c = 0x10;
    *(uint8_t*)0x7fff001fed6b = 0x51;
    *(uint8_t*)0x7fff001fed6a = 0xe0;
    *(uint8_t*)0x7fff001fed69 = 0xdc;
    *(uint64_t*)0x7fff001fed68 = v8689;

    // 0x141bf7f1e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t319;
    *(uint8_t*)0x7fff001fee0e = t320;
    *(uint8_t*)0x7fff001fee0d = t321;
    *(uint8_t*)0x7fff001fee0c = t322;
    *(uint8_t*)0x7fff001fee0b = t323;
    *(uint8_t*)0x7fff001fee0a = t324;
    *(uint8_t*)0x7fff001fee09 = t325;
    *(uint64_t*)0x7fff001fee08 = v8702;

    // 0x141bf7f27: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t326;
    *(uint8_t*)0x7fff001fedfe = t327;
    *(uint8_t*)0x7fff001fedfd = t328;
    *(uint8_t*)0x7fff001fedfc = t329;
    *(uint8_t*)0x7fff001fedfb = t330;
    *(uint8_t*)0x7fff001fedfa = t331;
    *(uint8_t*)0x7fff001fedf9 = t332;
    *(uint64_t*)0x7fff001fedf8 = v8715;

    // 0x141bf7f30: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v8728;

    // 0x141bf7f5b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd633fa6b324a7d5;

    // 0x141bf7f6e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd633fa6b324a7d6;

    // 0x141bf7f9a: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t333;
    *(uint8_t*)0x7fff001fecbe = t334;
    *(uint8_t*)0x7fff001fecbd = t335;
    *(uint8_t*)0x7fff001fecbc = t336;
    *(uint8_t*)0x7fff001fecbb = t337;
    *(uint8_t*)0x7fff001fecba = t338;
    *(uint8_t*)0x7fff001fecb9 = t339;
    *(uint64_t*)0x7fff001fecb8 = v8819;

    // 0x141bf7fb9: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t340;
    *(uint8_t*)0x7fff001fecc6 = t341;
    *(uint8_t*)0x7fff001fecc5 = t342;
    *(uint8_t*)0x7fff001fecc4 = t343;
    *(uint8_t*)0x7fff001fecc3 = t344;
    *(uint8_t*)0x7fff001fecc2 = t345;
    *(uint8_t*)0x7fff001fecc1 = t346;
    *(uint64_t*)0x7fff001fecc0 = v8856;

    // 0x141bf7fd0: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t347;
    *(uint8_t*)0x7fff001fecb6 = t348;
    *(uint8_t*)0x7fff001fecb5 = t349;
    *(uint8_t*)0x7fff001fecb4 = t350;
    *(uint8_t*)0x7fff001fecb3 = t351;
    *(uint8_t*)0x7fff001fecb2 = t352;
    *(uint8_t*)0x7fff001fecb1 = t353;
    *(uint64_t*)0x7fff001fecb0 = v8871;

    // 0x141bf7fdf: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8884;

    // 0x141bf7feb: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = t354;
    *(uint8_t*)0x7fff001fecae = t355;
    *(uint8_t*)0x7fff001fecad = t356;
    *(uint8_t*)0x7fff001fecac = t357;
    *(uint8_t*)0x7fff001fecab = t358;
    *(uint8_t*)0x7fff001fecaa = t359;
    *(uint8_t*)0x7fff001feca9 = t360;
    *(uint64_t*)0x7fff001feca8 = v8897;

    // 0x141bf7ffa: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t361;
    *(uint8_t*)0x7fff001fec8e = t362;
    *(uint8_t*)0x7fff001fec8d = t363;
    *(uint8_t*)0x7fff001fec8c = t364;
    *(uint8_t*)0x7fff001fec8b = t365;
    *(uint8_t*)0x7fff001fec8a = t366;
    *(uint8_t*)0x7fff001fec89 = t367;
    *(uint64_t*)0x7fff001fec88 = v8910;

    // 0x141bf8009: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t368;
    *(uint8_t*)0x7fff001feca6 = t369;
    *(uint8_t*)0x7fff001feca5 = t370;
    *(uint8_t*)0x7fff001feca4 = t371;
    *(uint8_t*)0x7fff001feca3 = t372;
    *(uint8_t*)0x7fff001feca2 = t373;
    *(uint8_t*)0x7fff001feca1 = t374;
    *(uint64_t*)0x7fff001feca0 = v8923;

    // 0x141bf8018: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t375;
    *(uint8_t*)0x7fff001fed76 = t376;
    *(uint8_t*)0x7fff001fed75 = t377;
    *(uint8_t*)0x7fff001fed74 = t378;
    *(uint8_t*)0x7fff001fed73 = t379;
    *(uint8_t*)0x7fff001fed72 = t380;
    *(uint8_t*)0x7fff001fed71 = t381;
    *(uint64_t*)0x7fff001fed70 = v8936;

    // 0x141bf8027: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t382;
    *(uint8_t*)0x7fff001fec96 = t383;
    *(uint8_t*)0x7fff001fec95 = t384;
    *(uint8_t*)0x7fff001fec94 = t385;
    *(uint8_t*)0x7fff001fec93 = t386;
    *(uint8_t*)0x7fff001fec92 = t387;
    *(uint8_t*)0x7fff001fec91 = t388;
    *(uint64_t*)0x7fff001fec90 = v8949;

    // 0x141bf8036: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v8962;

    // 0x141bf8045: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v8975;

    // 0x141bf8073: movdqu xmmword ptr [rcx + r8], xmm0
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint128_t*)0x7fff001fec60 = 0x0;

    // 0x141bf80b7: mov dword ptr [rdx + rcx], eax
    *(uint32_t*)0x7fff001fec60 = 0x92a8c5d5;

    // 0x141bf8108: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = 0x11;
    *(uint8_t*)0x7fff001fec9e = 0x21;
    *(uint8_t*)0x7fff001fec9d = 0xa5;
    *(uint8_t*)0x7fff001fec9c = 0x97;
    *(uint8_t*)0x7fff001fec9b = 0xf4;
    *(uint8_t*)0x7fff001fec9a = 0x9a;
    *(uint8_t*)0x7fff001fec99 = 0x68;
    *(uint64_t*)0x7fff001fec98 = v9165;

    // 0x141bf811f: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = t389;
    *(uint8_t*)0x7fff001fec86 = t390;
    *(uint8_t*)0x7fff001fec85 = t391;
    *(uint8_t*)0x7fff001fec84 = t392;
    *(uint8_t*)0x7fff001fec83 = t393;
    *(uint8_t*)0x7fff001fec82 = t394;
    *(uint8_t*)0x7fff001fec81 = t395;
    *(uint64_t*)0x7fff001fec80 = v9194;

    // 0x141bf8129: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x7b;
    *(uint8_t*)0x7fff001fecde = 0x32;
    *(uint8_t*)0x7fff001fecdd = 0xb;
    *(uint8_t*)0x7fff001fecdc = 0xd3;
    *(uint8_t*)0x7fff001fecdb = 0x9a;
    *(uint8_t*)0x7fff001fecda = 0x16;
    *(uint8_t*)0x7fff001fecd9 = 0x7b;
    *(uint64_t*)0x7fff001fecd8 = v9186;

    // 0x141bf8137: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8836;

    // 0x141bf814a: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xc20540dfb1bf7f36;

    // 0x141bf819d: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v8846;

    // 0x141bf81d8: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001ff0a0 = v9411;

    // 0x141bf821b: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x6d;
    *(uint8_t*)0x7fff001fecf6 = 0x1a;
    *(uint8_t*)0x7fff001fecf5 = 0xe3;
    *(uint8_t*)0x7fff001fecf4 = 0xa9;
    *(uint8_t*)0x7fff001fecf3 = 0xb6;
    *(uint8_t*)0x7fff001fecf2 = 0xaa;
    *(uint8_t*)0x7fff001fecf1 = 0xd0;
    *(uint64_t*)0x7fff001fecf0 = v8869;

    // 0x141bf8247: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v9530;

    // 0x141bf8286: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v9594;

    // 0x141bf82e1: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v9697;

    // 0x141bf831d: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v9761;

    // 0x141bf834b: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v9821;

    // 0x141bf8373: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x7b;
    *(uint8_t*)0x7fff001fece6 = 0x32;
    *(uint8_t*)0x7fff001fece5 = 0xb;
    *(uint8_t*)0x7fff001fece4 = 0xd3;
    *(uint8_t*)0x7fff001fece3 = 0x9a;
    *(uint8_t*)0x7fff001fece2 = 0x16;
    *(uint8_t*)0x7fff001fece1 = 0x7b;
    *(uint64_t*)0x7fff001fece0 = v9871;

    // 0x141bf8384: cmp r8, rax
    *(bytes<0>*)<sym> = 0x5e673881c7bb5cd3;

    // 0x141bf8398: cmp r8, rax
    *(bytes<0>*)<sym> = 0x5e673881c7bb5cd4;

    // 0x141bf83cc: mov qword ptr [rbp - 0x148], r15
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xf0;
    *(uint64_t*)0x7fff001fece8 = v9495;

    // 0x141bf83e0: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v10007;

    // 0x141bf844e: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9322;

    // 0x141bf845c: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v10168;

    // 0x141bf847d: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x3b;
    *(uint8_t*)0x7fff001fedce = 0x80;
    *(uint8_t*)0x7fff001fedcd = 0x28;
    *(uint8_t*)0x7fff001fedcc = 0xa0;
    *(uint8_t*)0x7fff001fedcb = 0x63;
    *(uint8_t*)0x7fff001fedca = 0x82;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v9334;

    // 0x141bf84ab: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v10266;

    // 0x141bf84fb: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v10358;

    // 0x141bf8502: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v8652;

    // 0x141bf850f: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9921;

    // 0x141bf851a: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v10413;

    // 0x141bf8522: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v10428;

    // 0x141bf8576: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bf8580: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bf85a8: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bf85bc: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bf85fa: cmp qword ptr [rbp - 0x58], r12
    *(bytes<0>*)<sym> = v10358;

    // 0x141bf8602: cmp rsi, r12
    *(bytes<0>*)<sym> = v10452;

    // 0x141bf8623: test r9d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bf8632: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bf867c: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xb4;
    *(uint8_t*)0x7fff001fed16 = 0x73;
    *(uint8_t*)0x7fff001fed15 = 0xee;
    *(uint8_t*)0x7fff001fed14 = 0x7a;
    *(uint8_t*)0x7fff001fed13 = 0xc7;
    *(uint8_t*)0x7fff001fed12 = 0xc8;
    *(uint8_t*)0x7fff001fed11 = 0xba;
    *(uint64_t*)0x7fff001fed10 = v10947;

    // 0x141bf8726: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0xb4;
    *(uint8_t*)0x7fff001fed3e = 0x73;
    *(uint8_t*)0x7fff001fed3d = 0xee;
    *(uint8_t*)0x7fff001fed3c = 0x7a;
    *(uint8_t*)0x7fff001fed3b = 0xc7;
    *(uint8_t*)0x7fff001fed3a = 0xc8;
    *(uint8_t*)0x7fff001fed39 = 0xba;
    *(uint64_t*)0x7fff001fed38 = v11165;

    // 0x141bf8730: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x37;
    *(uint8_t*)0x7fff001fecfe = 0x30;
    *(uint8_t*)0x7fff001fecfd = 0x71;
    *(uint8_t*)0x7fff001fecfc = 0xe5;
    *(uint8_t*)0x7fff001fecfb = 0xad;
    *(uint8_t*)0x7fff001fecfa = 0x5d;
    *(uint8_t*)0x7fff001fecf9 = 0xbe;
    *(uint64_t*)0x7fff001fecf8 = v11184;

    // 0x141bf8753: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x6558364cfc7e8f9d;

    // 0x141bf875c: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v11236;

    // 0x141bf879f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb0d64a5f2e29af97;

    // 0x141bf87e8: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xc67533bdd323e2f9;

    // 0x141bf87fd: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11415;

    // 0x141bf8813: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v11432;

    // 0x141bf882c: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v11449;

    // 0x141bf884a: mov dword ptr [rbp - 0xa4], ecx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x141bf88bb: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0xd7;
    *(uint8_t*)0x7fff001fed46 = 0x6;
    *(uint8_t*)0x7fff001fed45 = 0xcc;
    *(uint8_t*)0x7fff001fed44 = 0xc;
    *(uint8_t*)0x7fff001fed43 = 0x79;
    *(uint8_t*)0x7fff001fed42 = 0xdd;
    *(uint8_t*)0x7fff001fed41 = 0xa7;
    *(uint64_t*)0x7fff001fed40 = v11590;

    // 0x141bf88fe: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x9f;
    *(uint8_t*)0x7fff001fed4e = 0xf7;
    *(uint8_t*)0x7fff001fed4d = 0x42;
    *(uint8_t*)0x7fff001fed4c = 0x4c;
    *(uint8_t*)0x7fff001fed4b = 0x45;
    *(uint8_t*)0x7fff001fed4a = 0x61;
    *(uint8_t*)0x7fff001fed49 = 0x15;
    *(uint64_t*)0x7fff001fed48 = v11670;

    // 0x141bf890a: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11690;

    // 0x141bf891e: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v11716;

    // 0x141bf8987: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x86;
    *(uint8_t*)0x7fff001fed56 = 0xd;
    *(uint8_t*)0x7fff001fed55 = 0x96;
    *(uint8_t*)0x7fff001fed54 = 0x60;
    *(uint8_t*)0x7fff001fed53 = 0x2;
    *(uint8_t*)0x7fff001fed52 = 0x1b;
    *(uint8_t*)0x7fff001fed51 = 0xc;
    *(uint64_t*)0x7fff001fed50 = v11832;

    // 0x141bf899f: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v11856;

    // 0x141bf89d2: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0xaf;
    *(uint8_t*)0x7fff001fed1e = 0xeb;
    *(uint8_t*)0x7fff001fed1d = 0xe6;
    *(uint8_t*)0x7fff001fed1c = 0x5a;
    *(uint8_t*)0x7fff001fed1b = 0x4c;
    *(uint8_t*)0x7fff001fed1a = 0x56;
    *(uint8_t*)0x7fff001fed19 = 0x4b;
    *(uint64_t*)0x7fff001fed18 = v11927;

    // 0x141bf8ac1: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v12206;

    // 0x141bf8b0e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x843b6c6dd2af257f;

    // 0x141bf8b22: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v12315;

    // 0x141bf8b58: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0xa7;
    *(uint8_t*)0x7fff001fed2e = 0xac;
    *(uint8_t*)0x7fff001fed2d = 0x89;
    *(uint8_t*)0x7fff001fed2c = 0x93;
    *(uint8_t*)0x7fff001fed2b = 0x80;
    *(uint8_t*)0x7fff001fed2a = 0xc9;
    *(uint8_t*)0x7fff001fed29 = 0xa9;
    *(uint64_t*)0x7fff001fed28 = v12386;

    // 0x141bf8b65: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x22;
    *(uint8_t*)0x7fff001fed66 = 0x7b;
    *(uint8_t*)0x7fff001fed65 = 0x9;
    *(uint8_t*)0x7fff001fed64 = 0x8;
    *(uint8_t*)0x7fff001fed63 = 0x82;
    *(uint8_t*)0x7fff001fed62 = 0xba;
    *(uint8_t*)0x7fff001fed61 = 0x9c;
    *(uint64_t*)0x7fff001fed60 = v12017;

    // 0x141bf8b6f: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v12223;

    // 0x141bf8c06: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v12593;

    // 0x141bf8c1b: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x2183341fd0ff0390;

    // 0x141bf8c61: cmp r12, rax
    *(bytes<0>*)<sym> = 0x324f3c2ff0b0911e;

    // 0x141bf8c69: mov dword ptr [rbp - 0xa0], ecx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x141bf8c7c: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v12503;

    // 0x141bf8cb4: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xddf5679c49e8f9a6;

    // 0x141bf8cbd: mov dword ptr [rbp - 0x9c], eax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x141bf8cf7: mov qword ptr [r12 + rcx], r11
    *(uint8_t*)0x7fff001fec67 = 0xb4;
    *(uint8_t*)0x7fff001fec66 = 0x73;
    *(uint8_t*)0x7fff001fec65 = 0xee;
    *(uint8_t*)0x7fff001fec64 = 0x7a;
    *(uint8_t*)0x7fff001fec63 = 0xc7;
    *(uint8_t*)0x7fff001fec62 = 0xc8;
    *(uint8_t*)0x7fff001fec61 = 0xba;
    *(uint64_t*)0x7fff001fec60 = v12874;

    // 0x141bf8d4e: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v12988;

    // 0x141bf8d65: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v13021;

    // 0x141bf8df9: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v12986;

    // 0x141bf8e1a: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v13268;

    // 0x141bf8e21: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v13286;

    // 0x141bf8e2e: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v13306;

    // 0x141bf8e4a: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fee40 = v13344;

    // 0x141bf8e4e: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t396;
    *(uint8_t*)0x7fff001fee4e = t397;
    *(uint8_t*)0x7fff001fee4d = t398;
    *(uint8_t*)0x7fff001fee4c = t399;
    *(uint8_t*)0x7fff001fee4b = t400;
    *(uint8_t*)0x7fff001fee4a = t401;
    *(uint8_t*)0x7fff001fee49 = t402;
    *(uint64_t*)0x7fff001fee48 = v13181;

    // 0x141bf8e53: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t403;
    *(uint8_t*)0x7fff001fee76 = t404;
    *(uint8_t*)0x7fff001fee75 = t405;
    *(uint8_t*)0x7fff001fee74 = t406;
    *(uint8_t*)0x7fff001fee73 = t407;
    *(uint8_t*)0x7fff001fee72 = t408;
    *(uint8_t*)0x7fff001fee71 = t409;
    *(uint64_t*)0x7fff001fee70 = v13246;

    // 0x141bf8e70: mov qword ptr [r12 + 0x48], rax
    *(uint64_t*)0x7fff001fee88 = v13410;

    // 0x141bf8ec9: or eax, r9d
    *(bytes<0>*)<sym> = t410;

    // 0x141bf8ecc: cmp rdi, rbx
    *(bytes<0>*)<sym> = v13506;

    // 0x141bf8ecf: adc r13d, r9d
    *(bytes<0>*)<sym> = t411;

    // 0x141bf8ed5: cmp rdi, r8
    *(bytes<0>*)<sym> = v13506;

    // 0x141bf8ed8: sbb r13d, eax
    *(bytes<0>*)<sym> = t412;

    // 0x141bf8edb: mov qword ptr [r12 + 0x50], rsi
    *(uint64_t*)0x7fff001fee90 = v13473;

    // 0x141bf8f1e: mov qword ptr [r12 + 0x88], rdx
    *(uint64_t*)0x7fff001feec8 = v13685;

    // 0x141bf8f46: mov qword ptr [r12 + 0xa8], rax
    *(uint64_t*)0x7fff001feee8 = v13721;

    // 0x141bf8f4e: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t413;
    *(uint8_t*)0x7fff001fef2e = t414;
    *(uint8_t*)0x7fff001fef2d = t415;
    *(uint8_t*)0x7fff001fef2c = t416;
    *(uint8_t*)0x7fff001fef2b = t417;
    *(uint8_t*)0x7fff001fef2a = t418;
    *(uint8_t*)0x7fff001fef29 = t419;
    *(uint64_t*)0x7fff001fef28 = v13625;

    // 0x141bf8f5d: imul eax, edx, 0x43684ec9
    *(bytes<0>*)<sym> = t420;

    // 0x141bf8f99: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t421;
    *(uint8_t*)0x7fff001fef36 = t422;
    *(uint8_t*)0x7fff001fef35 = t423;
    *(uint8_t*)0x7fff001fef34 = t424;
    *(uint8_t*)0x7fff001fef33 = t425;
    *(uint8_t*)0x7fff001fef32 = t426;
    *(uint8_t*)0x7fff001fef31 = t427;
    *(uint64_t*)0x7fff001fef30 = v13820;

    // 0x141bf8fb9: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fef38 = v13855;

    // 0x141bf8fd9: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v13888;

    // 0x141bf8ff9: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t428;
    *(uint8_t*)0x7fff001fef46 = t429;
    *(uint8_t*)0x7fff001fef45 = t430;
    *(uint8_t*)0x7fff001fef44 = t431;
    *(uint8_t*)0x7fff001fef43 = t432;
    *(uint8_t*)0x7fff001fef42 = t433;
    *(uint8_t*)0x7fff001fef41 = t434;
    *(uint64_t*)0x7fff001fef40 = v13935;

    // 0x141bf9024: mov qword ptr [r12 + 0x120], rdx
    *(uint64_t*)0x7fff001fef60 = v13992;

    // 0x141bf9044: mov qword ptr [r12 + 0x150], rax
    *(uint64_t*)0x7fff001fef90 = v14027;

    // 0x141bf9082: mov qword ptr [r12 + 0x158], rdx
    *(uint64_t*)0x7fff001fef98 = v14094;

    // 0x141bf911d: mov qword ptr [r12 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v14266;

    // 0x141bf9125: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v14274;

    // 0x141bf916f: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t435;
    *(uint8_t*)0x7fff001fefb6 = t436;
    *(uint8_t*)0x7fff001fefb5 = t437;
    *(uint8_t*)0x7fff001fefb4 = t438;
    *(uint8_t*)0x7fff001fefb3 = t439;
    *(uint8_t*)0x7fff001fefb2 = t440;
    *(uint8_t*)0x7fff001fefb1 = t441;
    *(uint64_t*)0x7fff001fefb0 = v14395;

    // 0x141bf91d2: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v14494;

    // 0x141bf91f4: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v14524;

    // 0x141bf922e: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v14579;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v14760;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint128_t*)0x7fff001ff0b8 = 0x0;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint8_t*)0x7fff001ff0b0 = 0x0;
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint128_t*)0x7fff001ff0a8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t442;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0a7 = v2644;
    *(uint8_t*)0x7fff001ff0a6 = v2645;
    *(uint8_t*)0x7fff001ff0a5 = v2646;
    *(uint8_t*)0x7fff001ff0a4 = v2647;
    *(uint8_t*)0x7fff001ff0a3 = v2648;
    *(uint8_t*)0x7fff001ff0a2 = v2649;
    *(uint8_t*)0x7fff001ff0a1 = v2650;
    *(uint8_t*)0x7fff001ff09f = v14404;
    *(uint8_t*)0x7fff001ff09e = v14405;
    *(uint8_t*)0x7fff001ff09d = v14406;
    *(uint8_t*)0x7fff001ff09c = v14407;
    *(uint8_t*)0x7fff001ff09b = v14408;
    *(uint8_t*)0x7fff001ff09a = v14409;
    *(uint8_t*)0x7fff001ff099 = v14410;
    *(uint128_t*)0x7fff001ff098 = v14846;
    *(uint128_t*)0x7fff001ff088 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint8_t*)0x7fff001ff070 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint8_t*)0x7fff001ff060 = 0x0;
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x0;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t443;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff037 = v2494;
    *(uint8_t*)0x7fff001ff036 = v2495;
    *(uint8_t*)0x7fff001ff035 = v2496;
    *(uint8_t*)0x7fff001ff034 = v2497;
    *(uint8_t*)0x7fff001ff033 = v2498;
    *(uint8_t*)0x7fff001ff032 = v2499;
    *(uint8_t*)0x7fff001ff031 = v2500;
    *(uint8_t*)0x7fff001ff030 = v2501;
    *(uint8_t*)0x7fff001ff02f = v13944;
    *(uint8_t*)0x7fff001ff02e = v13945;
    *(uint8_t*)0x7fff001ff02d = v13946;
    *(uint8_t*)0x7fff001ff02c = v13947;
    *(uint8_t*)0x7fff001ff02b = v13948;
    *(uint8_t*)0x7fff001ff02a = v13949;
    *(uint8_t*)0x7fff001ff029 = v13950;
    *(uint128_t*)0x7fff001ff028 = v15057;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t444;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff027 = v13864;
    *(uint8_t*)0x7fff001ff026 = v13865;
    *(uint8_t*)0x7fff001ff025 = v13866;
    *(uint8_t*)0x7fff001ff024 = v13867;
    *(uint8_t*)0x7fff001ff023 = v13868;
    *(uint8_t*)0x7fff001ff022 = v13869;
    *(uint8_t*)0x7fff001ff021 = v13870;
    *(uint8_t*)0x7fff001ff020 = v13871;
    *(uint8_t*)0x7fff001ff01f = v13829;
    *(uint8_t*)0x7fff001ff01e = v13830;
    *(uint8_t*)0x7fff001ff01d = v13831;
    *(uint8_t*)0x7fff001ff01c = v13832;
    *(uint8_t*)0x7fff001ff01b = v13833;
    *(uint8_t*)0x7fff001ff01a = v13834;
    *(uint8_t*)0x7fff001ff019 = v13835;
    *(uint128_t*)0x7fff001ff018 = v15088;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t445;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v13741;
    *(uint8_t*)0x7fff001ff016 = v13742;
    *(uint8_t*)0x7fff001ff015 = v13743;
    *(uint8_t*)0x7fff001ff014 = v13744;
    *(uint8_t*)0x7fff001ff013 = v13745;
    *(uint8_t*)0x7fff001ff012 = v13746;
    *(uint8_t*)0x7fff001ff011 = v13747;
    *(uint8_t*)0x7fff001ff010 = v13748;
    *(uint8_t*)0x7fff001ff00f = v2431;
    *(uint8_t*)0x7fff001ff00e = v2432;
    *(uint8_t*)0x7fff001ff00d = v2433;
    *(uint8_t*)0x7fff001ff00c = v2434;
    *(uint8_t*)0x7fff001ff00b = v2435;
    *(uint8_t*)0x7fff001ff00a = v2436;
    *(uint8_t*)0x7fff001ff009 = v2437;
    *(uint128_t*)0x7fff001ff008 = v15119;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x3d;
    *(uint128_t*)0x7fff001fefe8 = 0x140003dc3;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x7f;
    *(uint8_t*)0x7fff001fefd4 = 0xff;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x1f;
    *(uint8_t*)0x7fff001fefd1 = 0xf0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001fefb8 = 0x2;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t446;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef67 = v2143;
    *(uint8_t*)0x7fff001fef66 = v2144;
    *(uint8_t*)0x7fff001fef65 = v2145;
    *(uint8_t*)0x7fff001fef64 = v2146;
    *(uint8_t*)0x7fff001fef63 = v2147;
    *(uint8_t*)0x7fff001fef62 = v2148;
    *(uint8_t*)0x7fff001fef61 = v2149;
    *(uint8_t*)0x7fff001fef5f = v13369;
    *(uint8_t*)0x7fff001fef5e = v13370;
    *(uint8_t*)0x7fff001fef5d = v13371;
    *(uint8_t*)0x7fff001fef5c = v13372;
    *(uint8_t*)0x7fff001fef5b = v13373;
    *(uint8_t*)0x7fff001fef5a = v13374;
    *(uint8_t*)0x7fff001fef59 = v13375;
    *(uint128_t*)0x7fff001fef58 = v15450;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t447;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef37 = v13358;
    *(uint8_t*)0x7fff001fef36 = v13359;
    *(uint8_t*)0x7fff001fef35 = v13360;
    *(uint8_t*)0x7fff001fef34 = v13361;
    *(uint8_t*)0x7fff001fef33 = v13362;
    *(uint8_t*)0x7fff001fef32 = v13363;
    *(uint8_t*)0x7fff001fef31 = v13364;
    *(uint8_t*)0x7fff001fef2f = v13347;
    *(uint8_t*)0x7fff001fef2e = v13348;
    *(uint8_t*)0x7fff001fef2d = v13349;
    *(uint8_t*)0x7fff001fef2c = v13350;
    *(uint8_t*)0x7fff001fef2b = v13351;
    *(uint8_t*)0x7fff001fef2a = v13352;
    *(uint8_t*)0x7fff001fef29 = v13353;
    *(uint128_t*)0x7fff001fef28 = v15541;

    // 0x14206ae8f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fef28 = v15596;

    // 0x14206aea0: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff0cf = 0x48;
    *(uint8_t*)0x7fff001ff0ce = 0x93;
    *(uint8_t*)0x7fff001ff0cd = 0xa5;
    *(uint8_t*)0x7fff001ff0cc = 0xfd;
    *(uint8_t*)0x7fff001ff0cb = 0x15;
    *(uint8_t*)0x7fff001ff0ca = 0xc2;
    *(uint8_t*)0x7fff001ff0c9 = 0x9c;
    *(uint64_t*)0x7fff001ff0c8 = v15617;

    // 0x141c3ca86: push rbp
    *(uint8_t*)0x7fff001fef17 = t448;
    *(uint8_t*)0x7fff001fef16 = t449;
    *(uint8_t*)0x7fff001fef15 = t450;
    *(uint8_t*)0x7fff001fef14 = t451;
    *(uint8_t*)0x7fff001fef13 = t452;
    *(uint8_t*)0x7fff001fef12 = t453;
    *(uint8_t*)0x7fff001fef11 = t454;
    *(uint64_t*)0x7fff001fef10 = v14756;

    // 0x141c3caba: cmp r15, rax
    *(bytes<0>*)<sym> = 0xbaa39fd652433a05;

    // 0x141c3cac1: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v15708;

    // 0x141c3cad4: cmp r15, rax
    *(bytes<0>*)<sym> = 0xbaa39fd652433a06;

    // 0x141c3caf0: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfa1dd65836e6c19c;

    // 0x141c3cafa: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001feef0 = v15759;

    // 0x141c3cb08: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfa1dd65836e6c19b;

    // 0x141c3cb0e: mov byte ptr [rbp - 4], al
    *(uint8_t*)0x7fff001fef0c = 0x1;

    // 0x141c3cb44: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001feef8 = v15845;

    // 0x141c3cb5b: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001feed0 = v15875;

    // 0x141c3cb7c: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001feed8 = v15926;

    // 0x141c3cb91: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v15945;

    // 0x141c3cb9c: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xed;
    *(uint64_t*)0x7fff001feee8 = v15972;

    // 0x141c3cbc7: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001feee0 = v16026;

    // 0x141c3cbde: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fedff = 0x17;
    *(uint8_t*)0x7fff001fedfe = 0xc1;
    *(uint8_t*)0x7fff001fedfd = 0xa;
    *(uint8_t*)0x7fff001fedfc = 0x61;
    *(uint8_t*)0x7fff001fedfb = 0xef;
    *(uint8_t*)0x7fff001fedfa = 0x74;
    *(uint8_t*)0x7fff001fedf9 = 0xb3;
    *(uint64_t*)0x7fff001fedf8 = v16054;

    // 0x141c3cc2f: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x1;
    *(uint8_t*)0x7fff001feea3 = 0x40;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x3d;
    *(uint64_t*)0x7fff001feea0 = v15924;

    // 0x141c3cc46: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fee1f = 0x83;
    *(uint8_t*)0x7fff001fee1e = 0x67;
    *(uint8_t*)0x7fff001fee1d = 0x9a;
    *(uint8_t*)0x7fff001fee1c = 0x67;
    *(uint8_t*)0x7fff001fee1b = 0x12;
    *(uint8_t*)0x7fff001fee1a = 0x16;
    *(uint8_t*)0x7fff001fee19 = 0x94;
    *(uint64_t*)0x7fff001fee18 = v16176;

    // 0x141c3cc62: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fee17 = t455;
    *(uint8_t*)0x7fff001fee16 = t456;
    *(uint8_t*)0x7fff001fee15 = t457;
    *(uint8_t*)0x7fff001fee14 = t458;
    *(uint8_t*)0x7fff001fee13 = t459;
    *(uint8_t*)0x7fff001fee12 = t460;
    *(uint8_t*)0x7fff001fee11 = t461;
    *(uint64_t*)0x7fff001fee10 = v16206;

    // 0x141c3cc71: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fee07 = 0xb0;
    *(uint8_t*)0x7fff001fee06 = 0x73;
    *(uint8_t*)0x7fff001fee05 = 0xfa;
    *(uint8_t*)0x7fff001fee04 = 0xb8;
    *(uint8_t*)0x7fff001fee03 = 0xd5;
    *(uint8_t*)0x7fff001fee02 = 0x86;
    *(uint8_t*)0x7fff001fee01 = 0x3d;
    *(uint64_t*)0x7fff001fee00 = v16225;

    // 0x141c3cc85: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fee0f = 0x18;
    *(uint8_t*)0x7fff001fee0e = 0xc4;
    *(uint8_t*)0x7fff001fee0d = 0x9f;
    *(uint8_t*)0x7fff001fee0c = 0xba;
    *(uint8_t*)0x7fff001fee0b = 0xd6;
    *(uint8_t*)0x7fff001fee0a = 0xc;
    *(uint8_t*)0x7fff001fee09 = 0x23;
    *(uint64_t*)0x7fff001fee08 = v16246;

    // 0x141c3cc97: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fedf7 = t462;
    *(uint8_t*)0x7fff001fedf6 = t463;
    *(uint8_t*)0x7fff001fedf5 = t464;
    *(uint8_t*)0x7fff001fedf4 = t465;
    *(uint8_t*)0x7fff001fedf3 = t466;
    *(uint8_t*)0x7fff001fedf2 = t467;
    *(uint8_t*)0x7fff001fedf1 = t468;
    *(uint64_t*)0x7fff001fedf0 = v16267;

    // 0x141c3ccad: mov dword ptr [rbp - 0xc], ecx
    *(uint8_t*)0x7fff001fef07 = 0x49;
    *(uint8_t*)0x7fff001fef06 = 0x1;
    *(uint8_t*)0x7fff001fef05 = 0x53;
    *(uint32_t*)0x7fff001fef04 = 0x490153ad;

    // 0x141c3ccb4: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v15797;

    // 0x141c3ccbb: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x7f;
    *(uint8_t*)0x7fff001feeb4 = 0xff;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x1f;
    *(uint8_t*)0x7fff001feeb1 = 0xed;
    *(uint64_t*)0x7fff001feeb0 = v16325;

    // 0x141c3ccc9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x60d23885eae77837;

    // 0x141c3cccc: setb byte ptr [rbp - 7]
    *(uint8_t*)0x7fff001fef09 = 0x1;

    // 0x141c3ccdc: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x60d23885eae77838;

    // 0x141c3cce6: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v16375;

    // 0x141c3cd18: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fee7f = v15100;
    *(uint8_t*)0x7fff001fee7e = v15101;
    *(uint8_t*)0x7fff001fee7d = v15102;
    *(uint8_t*)0x7fff001fee7c = v15103;
    *(uint8_t*)0x7fff001fee7b = v15104;
    *(uint8_t*)0x7fff001fee7a = v15105;
    *(uint8_t*)0x7fff001fee79 = v15106;
    *(uint64_t*)0x7fff001fee78 = v16435;

    // 0x141c3cd56: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v16486;

    // 0x141c3cd7f: mov eax, r8d
    *(bytes<0>*)<sym> = t469;

    // 0x141c3cd82: and eax, 0x1099fd7
    *(bytes<0>*)<sym> = t470;

    // 0x141c3cd87: add eax, eax
    *(bytes<0>*)<sym> = t471;

    // 0x141c3cd8f: lea edx, [r8 + r14]
    *(bytes<0>*)<sym> = t472;

    // 0x141c3cd99: and edx, r11d
    *(bytes<0>*)<sym> = t473;

    // 0x141c3cd9c: neg eax
    *(bytes<0>*)<sym> = t474;

    // 0x141c3cd9e: lea r10d, [r8 + rax]
    *(bytes<0>*)<sym> = t475;

    // 0x141c3cda2: add r10d, 0x9099fd7
    *(bytes<0>*)<sym> = t476;

    // 0x141c3cda9: and r10d, r11d
    *(bytes<0>*)<sym> = t477;

    // 0x141c3cdb3: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x7f;
    *(uint8_t*)0x7fff001fee8c = 0xff;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x1f;
    *(uint8_t*)0x7fff001fee89 = 0xef;
    *(uint64_t*)0x7fff001fee88 = v15573;

    // 0x141c3cdc1: and r12d, 0xea90871
    *(bytes<0>*)<sym> = t478;

    // 0x141c3cdca: cmp edx, r14d
    *(bytes<0>*)<sym> = t479;

    // 0x141c3cdd3: cmp r10d, edx
    *(bytes<0>*)<sym> = t480;

    // 0x141c3cdda: add r13d, ebx
    *(bytes<0>*)<sym> = t481;

    // 0x141c3cde3: lea edx, [r9 + r13]
    *(bytes<0>*)<sym> = t482;

    // 0x141c3cde9: and eax, r11d
    *(bytes<0>*)<sym> = t483;

    // 0x141c3cdec: sub edx, r12d
    *(bytes<0>*)<sym> = t484;

    // 0x141c3cdef: sub edx, r14d
    *(bytes<0>*)<sym> = t485;

    // 0x141c3cdf2: and r11d, edx
    *(bytes<0>*)<sym> = t486;

    // 0x141c3ce0b: cmp eax, r9d
    *(bytes<0>*)<sym> = t487;

    // 0x141c3ce12: test r13d, 0xfffffff
    *(bytes<0>*)<sym> = t488;

    // 0x141c3ce23: cmp r11d, eax
    *(bytes<0>*)<sym> = t489;

    // 0x141c3ce29: add r12d, r14d
    *(bytes<0>*)<sym> = t490;

    // 0x141c3ce2c: neg r12d
    *(bytes<0>*)<sym> = t491;

    // 0x141c3ce2f: test r12d, 0xfffffff
    *(bytes<0>*)<sym> = t492;

    // 0x141c3ce58: movzx eax, bl
    *(bytes<0>*)<sym> = t493;
    *(bytes<0>*)<sym> = t494;

    // 0x141c3ce62: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fee27 = t495;
    *(uint8_t*)0x7fff001fee26 = t496;
    *(uint8_t*)0x7fff001fee25 = t497;
    *(uint8_t*)0x7fff001fee24 = t498;
    *(uint8_t*)0x7fff001fee23 = t499;
    *(uint8_t*)0x7fff001fee22 = t500;
    *(uint8_t*)0x7fff001fee21 = t501;
    *(uint64_t*)0x7fff001fee20 = v16892;

    // 0x141c3ce8a: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001feec0 = v16950;

    // 0x141c3ceed: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fee4f = 0xa;
    *(uint8_t*)0x7fff001fee4e = 0xac;
    *(uint8_t*)0x7fff001fee4d = 0x57;
    *(uint8_t*)0x7fff001fee4c = 0x24;
    *(uint8_t*)0x7fff001fee4b = 0x11;
    *(uint8_t*)0x7fff001fee4a = 0xf7;
    *(uint8_t*)0x7fff001fee49 = 0xac;
    *(uint64_t*)0x7fff001fee48 = v17061;

    // 0x141c3cfbb: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fef0b = 0x23;

    // 0x141c3d003: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x536e1b8e7fc48fb9;

    // 0x141c3d07a: mov byte ptr [rbp - 6], cl
    *(uint8_t*)0x7fff001fef0a = 0x98;

    // 0x141c3d08a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v17545;

    // 0x141c3d0b9: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fef0d = 0x1;

    // 0x141c3d0e8: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001feed7 = 0x92;
    *(uint8_t*)0x7fff001feed6 = 0x6a;
    *(uint8_t*)0x7fff001feed5 = 0x54;
    *(uint8_t*)0x7fff001feed4 = 0x60;
    *(uint8_t*)0x7fff001feed3 = 0x43;
    *(uint8_t*)0x7fff001feed2 = 0xfd;
    *(uint8_t*)0x7fff001feed1 = 0x7a;
    *(uint64_t*)0x7fff001feed0 = v17647;

    // 0x141c3d0f0: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fee5f = t502;
    *(uint8_t*)0x7fff001fee5e = t503;
    *(uint8_t*)0x7fff001fee5d = t504;
    *(uint8_t*)0x7fff001fee5c = t505;
    *(uint8_t*)0x7fff001fee5b = t506;
    *(uint8_t*)0x7fff001fee5a = t507;
    *(uint8_t*)0x7fff001fee59 = t508;
    *(uint64_t*)0x7fff001fee58 = v17660;

    // 0x141c3d102: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fee3f = t509;
    *(uint8_t*)0x7fff001fee3e = t510;
    *(uint8_t*)0x7fff001fee3d = t511;
    *(uint8_t*)0x7fff001fee3c = t512;
    *(uint8_t*)0x7fff001fee3b = t513;
    *(uint8_t*)0x7fff001fee3a = t514;
    *(uint8_t*)0x7fff001fee39 = t515;
    *(uint64_t*)0x7fff001fee38 = v17675;

    // 0x141c3d110: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v17688;

    // 0x141c3d11e: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v17701;

    // 0x141c3d12c: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint64_t*)0x7fff001fee40 = v17714;

    // 0x141c3d148: mov qword ptr [rcx + r15], r11
    *(uint8_t*)0x7fff001fede7 = v15100;
    *(uint8_t*)0x7fff001fede6 = v15101;
    *(uint8_t*)0x7fff001fede5 = v15102;
    *(uint8_t*)0x7fff001fede4 = v15103;
    *(uint8_t*)0x7fff001fede3 = v15104;
    *(uint8_t*)0x7fff001fede2 = v15105;
    *(uint8_t*)0x7fff001fede1 = v15106;
    *(uint64_t*)0x7fff001fede0 = v17729;

    // 0x141c3d163: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fef0e = 0x1;

    // 0x141c3d19a: movdqu xmm0, xmmword ptr [rcx + r11]
    *(bytes<0>*)<sym> = t516;

    // 0x141c3d1b7: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fef0f = 0x1;

    // 0x141c3d1cf: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint64_t*)0x7fff001feed8 = v17871;

    // 0x141c3d30c: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fee9f = 0x48;
    *(uint8_t*)0x7fff001fee9e = 0x93;
    *(uint8_t*)0x7fff001fee9d = 0xa5;
    *(uint8_t*)0x7fff001fee9c = 0xfd;
    *(uint8_t*)0x7fff001fee9b = 0x15;
    *(uint8_t*)0x7fff001fee9a = 0xc2;
    *(uint8_t*)0x7fff001fee99 = 0x9c;
    *(uint64_t*)0x7fff001fee98 = v17541;

    // 0x141c3d320: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v18280;

    // 0x141c3d361: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fee57 = 0x25;
    *(uint8_t*)0x7fff001fee56 = 0x1e;
    *(uint8_t*)0x7fff001fee55 = 0x10;
    *(uint8_t*)0x7fff001fee54 = 0xa3;
    *(uint8_t*)0x7fff001fee53 = 0x53;
    *(uint8_t*)0x7fff001fee52 = 0x8;
    *(uint8_t*)0x7fff001fee51 = 0xc0;
    *(uint64_t*)0x7fff001fee50 = v18364;

    // 0x141c3d36e: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v18027;

    // 0x141c3d3e0: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v18523;

    // 0x141c3d409: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v18574;

    // 0x141c3d41e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd0463e6eee231cb9;

    // 0x141c3d429: movdqu xmmword ptr [rcx + r10], xmm0
    *(uint8_t*)0x7fff001fedef = v12724;
    *(uint8_t*)0x7fff001fedee = v12725;
    *(uint8_t*)0x7fff001feded = v12726;
    *(uint8_t*)0x7fff001fedec = v12727;
    *(uint8_t*)0x7fff001fedeb = v12728;
    *(uint8_t*)0x7fff001fedea = v12729;
    *(uint8_t*)0x7fff001fede9 = v12730;
    *(uint8_t*)0x7fff001fede7 = v17734;
    *(uint8_t*)0x7fff001fede6 = v17735;
    *(uint8_t*)0x7fff001fede5 = v17736;
    *(uint8_t*)0x7fff001fede4 = v17737;
    *(uint8_t*)0x7fff001fede3 = v17738;
    *(uint8_t*)0x7fff001fede2 = v17739;
    *(uint8_t*)0x7fff001fede1 = v17740;
    *(uint128_t*)0x7fff001fede0 = v17819;

    // 0x141c3d46d: mov dword ptr [rcx + r10], r12d
    *(uint32_t*)0x7fff001fede0 = 0x490153ad;

    // 0x141c3d47d: mov qword ptr [r10 + rcx], r12
    *(uint8_t*)0x7fff001fede7 = 0x19;
    *(uint8_t*)0x7fff001fede6 = 0x45;
    *(uint8_t*)0x7fff001fede5 = 0x1f;
    *(uint8_t*)0x7fff001fede4 = 0xbf;
    *(uint8_t*)0x7fff001fede3 = 0x2a;
    *(uint8_t*)0x7fff001fede2 = 0xef;
    *(uint8_t*)0x7fff001fede1 = 0x5c;
    *(uint64_t*)0x7fff001fede0 = v18694;

    // 0x141c3d495: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xb616f53ef91c722e;

    // 0x141c3d49c: mov byte ptr [rbp - 0xc], r9b
    *(uint8_t*)0x7fff001fef04 = 0x0;

    // 0x141c3d4f2: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x7a55ba1e61faba43;

    // 0x141c3d571: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001feee7 = 0x34;
    *(uint8_t*)0x7fff001feee6 = 0xb4;
    *(uint8_t*)0x7fff001feee5 = 0x47;
    *(uint8_t*)0x7fff001feee4 = 0x2e;
    *(uint8_t*)0x7fff001feee3 = 0x75;
    *(uint8_t*)0x7fff001feee2 = 0x6b;
    *(uint8_t*)0x7fff001feee1 = 0x56;
    *(uint64_t*)0x7fff001feee0 = v18978;

    // 0x141c3d62d: mov qword ptr [r15], rcx
    *(uint8_t*)0x7fff001fef2f = 0x34;
    *(uint8_t*)0x7fff001fef2e = 0xb4;
    *(uint8_t*)0x7fff001fef2d = 0x47;
    *(uint8_t*)0x7fff001fef2c = 0x2e;
    *(uint8_t*)0x7fff001fef2b = 0x75;
    *(uint8_t*)0x7fff001fef2a = 0x6b;
    *(uint8_t*)0x7fff001fef29 = 0x56;
    *(uint64_t*)0x7fff001fef28 = v19223;

    // 0x141c3d630: mov qword ptr [r15 + 8], rbx
    *(uint8_t*)0x7fff001fef37 = t517;
    *(uint8_t*)0x7fff001fef36 = t518;
    *(uint8_t*)0x7fff001fef35 = t519;
    *(uint8_t*)0x7fff001fef34 = t520;
    *(uint8_t*)0x7fff001fef33 = t521;
    *(uint8_t*)0x7fff001fef32 = t522;
    *(uint8_t*)0x7fff001fef31 = t523;
    *(uint64_t*)0x7fff001fef30 = v19213;

    // 0x141c3d655: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v18967;

    // 0x141c3d667: mov qword ptr [r15 + 0x30], rax
    *(uint8_t*)0x7fff001fef5f = t524;
    *(uint8_t*)0x7fff001fef5e = t525;
    *(uint8_t*)0x7fff001fef5d = t526;
    *(uint8_t*)0x7fff001fef5c = t527;
    *(uint8_t*)0x7fff001fef5b = t528;
    *(uint8_t*)0x7fff001fef5a = t529;
    *(uint8_t*)0x7fff001fef59 = t530;
    *(uint64_t*)0x7fff001fef58 = v19299;

    // 0x141c3d6d9: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001ff01f = t531;
    *(uint8_t*)0x7fff001ff01e = t532;
    *(uint8_t*)0x7fff001ff01d = t533;
    *(uint8_t*)0x7fff001ff01c = t534;
    *(uint8_t*)0x7fff001ff01b = t535;
    *(uint8_t*)0x7fff001ff01a = t536;
    *(uint8_t*)0x7fff001ff019 = t537;
    *(uint64_t*)0x7fff001ff018 = v19431;

    // 0x141c3d6f8: mov qword ptr [r15 + 0x100], r8
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v19466;

    // 0x141c3d70a: mov qword ptr [r15 + 0x120], r11
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint64_t*)0x7fff001ff048 = v19489;

    // 0x141c3d73a: mov qword ptr [r15 + 0x158], rdi
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint64_t*)0x7fff001ff080 = v19536;

    // 0x141c3d741: pshufd xmm1, xmm0, 0xee
    *(bytes<0>*)<sym> = t538;

    // 0x141c3d7b2: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001ff097 = t539;
    *(uint8_t*)0x7fff001ff096 = t540;
    *(uint8_t*)0x7fff001ff095 = t541;
    *(uint8_t*)0x7fff001ff094 = t542;
    *(uint8_t*)0x7fff001ff093 = t543;
    *(uint8_t*)0x7fff001ff092 = t544;
    *(uint8_t*)0x7fff001ff091 = t545;
    *(uint64_t*)0x7fff001ff090 = v19707;

    // 0x141c3d7ba: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001ff08f = t546;
    *(uint8_t*)0x7fff001ff08e = t547;
    *(uint8_t*)0x7fff001ff08d = t548;
    *(uint8_t*)0x7fff001ff08c = t549;
    *(uint8_t*)0x7fff001ff08b = t550;
    *(uint8_t*)0x7fff001ff08a = t551;
    *(uint8_t*)0x7fff001ff089 = t552;
    *(uint64_t*)0x7fff001ff088 = v19699;

    // 0x141c3d80f: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001ff09f = t553;
    *(uint8_t*)0x7fff001ff09e = t554;
    *(uint8_t*)0x7fff001ff09d = t555;
    *(uint8_t*)0x7fff001ff09c = t556;
    *(uint8_t*)0x7fff001ff09b = t557;
    *(uint8_t*)0x7fff001ff09a = t558;
    *(uint8_t*)0x7fff001ff099 = t559;
    *(uint64_t*)0x7fff001ff098 = v19824;

    // 0x141c3d83d: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001ff0c7 = 0x12;
    *(uint8_t*)0x7fff001ff0c6 = 0xa8;
    *(uint8_t*)0x7fff001ff0c5 = 0x47;
    *(uint8_t*)0x7fff001ff0c4 = 0x11;
    *(uint8_t*)0x7fff001ff0c3 = 0x89;
    *(uint8_t*)0x7fff001ff0c2 = 0xdf;
    *(uint8_t*)0x7fff001ff0c1 = 0xbc;
    *(uint64_t*)0x7fff001ff0c0 = v19867;

    // 0x14039eda0: call 0x14038d18e
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x1;
    *(uint8_t*)0x7fff001fef23 = 0x40;
    *(uint8_t*)0x7fff001fef22 = 0x39;
    *(uint8_t*)0x7fff001fef21 = 0xed;
    *(uint64_t*)0x7fff001fef20 = 0x14039eda5;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t560;
```
