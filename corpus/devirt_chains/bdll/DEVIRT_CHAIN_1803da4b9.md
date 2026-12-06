# Devirtualized pseudocode — chain bdll_1803da4b9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803da4b9` |
| seed | `0xd55339ebddc6bf83` |
| insns_emulated | `1815` |
| expected_insns | `1685` |
| halt_reason | `cpu_fault=3 (disasm='vmcall' va=0x116)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x116` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1557 |
| raw mem_writes | 1997 |
| stmts after lifting | 3554 |
| constant-only writes before fold | 2386 |
| constant-only writes after fold  | 2386 |
| byte-stores coalesced | 188 |
| stmts killed by DCE | 1339 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001ff028
   rcx = 0x90909090
   rdx = 0x76543210
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0x116
```

## CSE common sub-expressions

```
    t1 = (v3149 + v3130)
    t2 = zext<?>(v3185)
    t3 = zext<?>(v3188)
    t4 = zext<?>(v3214)
    t5 = zext<?>(v3230)
    t6 = zext<?>(v3700)
    t7 = zext<?>(v3708)
    t8 = zext<?>(v3711)
    t9 = (v3723 >> 0x17)
   t10 = zext<?>(v3732)
   t11 = zext<?>(v3735)
   t12 = zext<?>(v3785)
   t13 = zext<?>(v3796)
   t14 = zext<?>(v3915)
   t15 = zext<?>(v3933)
   t16 = (v3934 << 0x17)
   t17 = (v3712 | v3944)
   t18 = zext<?>(v3960)
   t19 = (v3975 >> 0x2e)
   t20 = zext<?>(v3984)
   t21 = zext<?>(v4310)
   t22 = (v4311 << 0x2e)
   t23 = (v3951 & v4326)
   t24 = (v4328 | v4319)
   t25 = (v4344 - v4335)
   t26 = zext<?>(v4442)
   t27 = zext<?>(v4453)
   t28 = concat(0x0, ((v4470 == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v4480)
   t30 = (v4489 << 0x17)
   t31 = (v4454 | v4491)
   t32 = concat(0x0, ((v4517 == 1) ? 0x1 : 0x0))
   t33 = zext<?>(v4521)
   t34 = zext<?>(v4529)
   t35 = (v4530 << 0x2e)
   t36 = (v4498 & v4326)
   t37 = (v4545 | v4538)
   t38 = (v4570 - v4552)
   t39 = (v6439 ^ v6435)
   t40 = (v6441 * v6435)
   t41 = (v6452 >> 0x3c)
   t42 = (v6461 >> 0x20)
   t43 = (v6463 >> (zext<64>(extract<7:0>(v6454)) & 0x3f))
   t44 = (v6479 ^ v6477)
   t45 = (v6481 * v6477)
   t46 = (v6492 >> 0x3c)
   t47 = (v6501 >> 0x20)
   t48 = (v6503 >> (zext<64>(extract<7:0>(v6494)) & 0x3f))
   t49 = (v6470 ^ v6448)
   t50 = (v6517 * v6435)
   t51 = (v6510 ^ v6488)
   t52 = (v6528 * v6477)
   t53 = (v6524 ^ v6535)
   t54 = concat(0x0, ((v6635 == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v6639)
   t56 = (v6651 ^ v6649)
   t57 = (v6653 * v6649)
   t58 = (v6664 >> 0x3c)
   t59 = (v6673 >> 0x20)
   t60 = (v6675 >> (zext<64>(extract<7:0>(v6666)) & 0x3f))
   t61 = (v6682 ^ v6660)
   t62 = (v6689 * v6649)
   t63 = (v6696 ^ v6535)
   t64 = concat(0x0, ((v6731 == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v6735)
   t66 = (v6747 ^ v6745)
   t67 = (v6749 * v6745)
   t68 = (v6760 >> 0x3c)
   t69 = (v6769 >> 0x20)
   t70 = (v6771 >> (zext<64>(extract<7:0>(v6762)) & 0x3f))
   t71 = (v6778 ^ v6756)
   t72 = (v6785 * v6745)
   t73 = (v6792 ^ v6535)
   t74 = concat(0x0, ((v6811 == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v6826)
   t76 = (v6437 ^ v6836)
   t77 = (v6838 * v6836)
   t78 = (v6849 >> 0x3c)
   t79 = (v6858 >> 0x20)
   t80 = (v6860 >> (zext<64>(extract<7:0>(v6851)) & 0x3f))
   t81 = (v6867 ^ v6845)
   t82 = (v6881 * v6836)
   t83 = (v6888 ^ v6535)
   t84 = (v6892 - v6032)
   t85 = (v6931 + v6923)
   t86 = (v7108 - v7101)
   t87 = (v7118 + v7110)
   t88 = (v7464 + v4038)
   t89 = zext<?>(v9268)
   t90 = zext<?>(v9283)
   t91 = zext<?>(v9311)
   t92 = zext<?>(v9321)
   t93 = zext<?>(v9331)
   t94 = zext<?>(v9339)
   t95 = zext<?>(v9350)
   t96 = zext<?>(v9353)
   t97 = zext<?>(v9362)
   t98 = zext<?>(v9404)
   t99 = concat(0x0, (((~(v9458) & ~(v9462)) == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v9475)
  t101 = concat(0x0, (((~(v9503) & ~(v9507)) == 1) ? 0x1 : 0x0))
  t102 = concat(0x0, (((~(v9527) & ~(v9531)) == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v9546)
  t104 = zext<?>(v9555)
  t105 = concat(0x0, (((~(v9583) & ~(v9587)) == 1) ? 0x1 : 0x0))
  t106 = concat(0x0, (((~(v9607) & ~(v9611)) == 1) ? 0x1 : 0x0))
  t107 = zext<?>(v10364)
  t108 = zext<?>(v10372)
  t109 = zext<?>(v10375)
  t110 = zext<?>(v10386)
  t111 = zext<?>(v10402)
  t112 = zext<?>(v10405)
  t113 = zext<?>(v10415)
  t114 = zext<?>(v10424)
  t115 = zext<?>(v10427)
  t116 = zext<?>(v10436)
  t117 = zext<?>(v10447)
  t118 = zext<?>(v10450)
  t119 = zext<?>(v10467)
  t120 = zext<?>(v10476)
  t121 = (v10477 << 0x17)
  t122 = zext<?>(v10559)
  t123 = zext<?>(v10567)
  t124 = zext<?>(v10575)
  t125 = concat(0x0, (((~(v10635) & ~(v10639)) == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v10645)
  t127 = concat(0x0, ((v10666 == 1) ? 0x1 : 0x0))
  t128 = zext<?>(v10670)
  t129 = zext<?>(v10678)
  t130 = concat(0x0, ((v10716 == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v10720)
  t132 = concat(0x0, (((~(v10737) & ~(v10741)) == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v10745)
  t134 = zext<?>(v10755)
  t135 = concat(0x0, ((v10776 == 1) ? 0x1 : 0x0))
  t136 = zext<?>(v10780)
  t137 = zext<?>(v10790)
  t138 = concat(0x0, (((~(v10807) & ~(v10811)) == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v10815)
  t140 = zext<?>(v10823)
  t141 = zext<?>(v10841)
  t142 = zext<?>(v10857)
  t143 = zext<?>(v10877)
  t144 = zext<?>(v10880)
  t145 = zext<?>(v10890)
  t146 = zext<?>(v10893)
  t147 = concat(0x0, ((v10914 == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v10918)
  t149 = zext<?>(v10926)
  t150 = zext<?>(v10929)
  t151 = zext<?>(v10938)
  t152 = zext<?>(v10955)
  t153 = zext<?>(v10964)
  t154 = concat(0x0, (((~(v10981) & ~(v10985)) == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v10989)
  t156 = concat(0x0, (((~(v11006) & ~(v11010)) == 1) ? 0x1 : 0x0))
  t157 = concat(0x0, ((v11073 == 1) ? 0x1 : 0x0))
  t158 = zext<?>(v11077)
  t159 = zext<?>(v11085)
  t160 = zext<?>(v11105)
  t161 = zext<?>(v11122)
  t162 = zext<?>(v11131)
  t163 = zext<?>(v11140)
  t164 = zext<?>(v11149)
  t165 = (v9363 + v10487)
  t166 = (v11160 & v11158)
  t167 = (v11162 + v3130)
  t168 = zext<?>(v11177)
  t169 = (v11178 << 0x2e)
  t170 = (v11169 + v11186)
  t171 = (v11207 - v11203)
  t172 = (v11203 + v3109)
  t173 = (v11231 + v11223)
  t174 = (v11271 - v11269)
  t175 = -(v11269)
  t176 = (v10947 << 0x17)
  t177 = (v11341 | v11334)
  t178 = zext<?>(v11350)
  t179 = zext<?>(v11359)
  t180 = zext<?>(v11368)
  t181 = zext<?>(v11377)
  t182 = (v11343 & v11158)
  t183 = (v11378 << 0x2e)
  t184 = (v11386 - v11400)
  t185 = (v11402 + v11393)
  t186 = (v11418 + v11400)
  t187 = -(v11424)
  t188 = concat(extract<63:8>(v11424), 0x0)
  t189 = zext<?>(v11577)
  t190 = concat(extract<63:8>(v11578), 0x0)
  t191 = zext<?>(v11587)
  t192 = concat(extract<63:8>(v11588), 0x0)
  t193 = (v12245 + v11920)
  t194 = (v12268 ^ v12252)
  t195 = extract<63:56>(v2059)
  t196 = extract<55:48>(v2059)
  t197 = extract<47:40>(v2059)
  t198 = extract<39:32>(v2059)
  t199 = extract<31:24>(v2059)
  t200 = extract<23:16>(v2059)
  t201 = extract<15:8>(v2059)
  t202 = extract<63:56>(v2050)
  t203 = extract<55:48>(v2050)
  t204 = extract<47:40>(v2050)
  t205 = extract<39:32>(v2050)
  t206 = extract<31:24>(v2050)
  t207 = extract<23:16>(v2050)
  t208 = extract<15:8>(v2050)
  t209 = extract<63:56>(v2056)
  t210 = extract<55:48>(v2056)
  t211 = extract<47:40>(v2056)
  t212 = extract<39:32>(v2056)
  t213 = extract<31:24>(v2056)
  t214 = extract<23:16>(v2056)
  t215 = extract<15:8>(v2056)
  t216 = extract<63:56>(v2048)
  t217 = extract<55:48>(v2048)
  t218 = extract<47:40>(v2048)
  t219 = extract<39:32>(v2048)
  t220 = extract<31:24>(v2048)
  t221 = extract<23:16>(v2048)
  t222 = extract<15:8>(v2048)
  t223 = extract<63:56>(v2049)
  t224 = extract<55:48>(v2049)
  t225 = extract<47:40>(v2049)
  t226 = extract<39:32>(v2049)
  t227 = extract<31:24>(v2049)
  t228 = extract<23:16>(v2049)
  t229 = extract<15:8>(v2049)
  t230 = extract<63:56>(v2055)
  t231 = extract<55:48>(v2055)
  t232 = extract<47:40>(v2055)
  t233 = extract<39:32>(v2055)
  t234 = extract<31:24>(v2055)
  t235 = extract<23:16>(v2055)
  t236 = extract<15:8>(v2055)
  t237 = extract<63:56>(v2054)
  t238 = extract<55:48>(v2054)
  t239 = extract<47:40>(v2054)
  t240 = extract<39:32>(v2054)
  t241 = extract<31:24>(v2054)
  t242 = extract<23:16>(v2054)
  t243 = extract<15:8>(v2054)
  t244 = extract<63:56>(v2051)
  t245 = extract<55:48>(v2051)
  t246 = extract<47:40>(v2051)
  t247 = extract<39:32>(v2051)
  t248 = extract<31:24>(v2051)
  t249 = extract<23:16>(v2051)
  t250 = extract<15:8>(v2051)
  t251 = extract<63:56>(v2247)
  t252 = extract<55:48>(v2247)
  t253 = extract<47:40>(v2247)
  t254 = extract<39:32>(v2247)
  t255 = extract<31:24>(v2247)
  t256 = extract<23:16>(v2247)
  t257 = extract<15:8>(v2247)
  t258 = extract<63:56>(v2058)
  t259 = extract<55:48>(v2058)
  t260 = extract<47:40>(v2058)
  t261 = extract<39:32>(v2058)
  t262 = extract<31:24>(v2058)
  t263 = extract<23:16>(v2058)
  t264 = extract<15:8>(v2058)
  t265 = extract<63:56>(v2053)
  t266 = extract<55:48>(v2053)
  t267 = extract<47:40>(v2053)
  t268 = extract<39:32>(v2053)
  t269 = extract<31:24>(v2053)
  t270 = extract<23:16>(v2053)
  t271 = extract<15:8>(v2053)
  t272 = extract<63:56>(v2057)
  t273 = extract<55:48>(v2057)
  t274 = extract<47:40>(v2057)
  t275 = extract<39:32>(v2057)
  t276 = extract<31:24>(v2057)
  t277 = extract<23:16>(v2057)
  t278 = extract<15:8>(v2057)
  t279 = extract<63:56>(v3151)
  t280 = extract<55:48>(v3151)
  t281 = extract<47:40>(v3151)
  t282 = extract<39:32>(v3151)
  t283 = extract<31:24>(v3151)
  t284 = extract<23:16>(v3151)
  t285 = extract<15:8>(v3151)
  t286 = extract<63:56>(v3170)
  t287 = extract<55:48>(v3170)
  t288 = extract<47:40>(v3170)
  t289 = extract<39:32>(v3170)
  t290 = extract<31:24>(v3170)
  t291 = extract<23:16>(v3170)
  t292 = extract<15:8>(v3170)
  t293 = extract<31:0>(v3170)
  t294 = (v3185 & 0x7fffff)
  t295 = extract<31:24>(v3188)
  t296 = extract<23:16>(v3188)
  t297 = extract<15:8>(v3188)
  t298 = extract<63:56>(v3215)
  t299 = extract<55:48>(v3215)
  t300 = extract<47:40>(v3215)
  t301 = extract<39:32>(v3215)
  t302 = (v3214 & 0x7fffff)
  t303 = extract<31:24>(v3230)
  t304 = extract<23:16>(v3230)
  t305 = extract<15:8>(v3230)
  t306 = extract<63:56>(v3669)
  t307 = extract<55:48>(v3669)
  t308 = extract<47:40>(v3669)
  t309 = extract<39:32>(v3669)
  t310 = extract<31:0>((0x10e + v3669))
  t311 = (v3708 & 0x7fffff)
  t312 = extract<31:0>(v3725)
  t313 = (v3732 & 0x7fffff)
  t314 = (v3785 & 0x7fffff)
  t315 = extract<63:56>(v3786)
  t316 = extract<55:48>(v3786)
  t317 = extract<47:40>(v3786)
  t318 = extract<39:32>(v3786)
  t319 = extract<31:24>(v3725)
  t320 = extract<23:16>(v3725)
  t321 = extract<15:8>(v3725)
  t322 = extract<63:56>(v3892)
  t323 = extract<55:48>(v3892)
  t324 = extract<47:40>(v3892)
  t325 = extract<39:32>(v3892)
  t326 = (v3711 - v3700)
  t327 = (v3785 + zext<?>(v3925))
  t328 = (v3933 & 0x7fffff)
  t329 = extract<31:24>(v3960)
  t330 = extract<23:16>(v3960)
  t331 = extract<15:8>(v3960)
  t332 = extract<31:0>(v3977)
  t333 = extract<63:56>(v4025)
  t334 = extract<55:48>(v4025)
  t335 = extract<47:40>(v4025)
  t336 = extract<39:32>(v4025)
  t337 = extract<31:24>(v4025)
  t338 = extract<23:16>(v4025)
  t339 = extract<15:8>(v4025)
  t340 = extract<63:56>(v4038)
  t341 = extract<55:48>(v4038)
  t342 = extract<47:40>(v4038)
  t343 = extract<39:32>(v4038)
  t344 = extract<31:24>(v4038)
  t345 = extract<23:16>(v4038)
  t346 = extract<15:8>(v4038)
  t347 = extract<31:24>(v3977)
  t348 = extract<23:16>(v3977)
  t349 = extract<15:8>(v3977)
  t350 = extract<7:0>(v3977)
  t351 = (v3960 - v3915)
  t352 = (v3984 + zext<?>(v4302))
  t353 = (v3214 + 0x100)
  t354 = (v4442 & 0x7fffff)
  t355 = (v4453 - 0x100)
  t356 = (v3785 + extract<31:0>(v4476))
  t357 = (v4480 & 0x7fffff)
  t358 = (extract<31:0>(v4519) & extract<31:0>(v4476))
  t359 = (v4521 + v3984)
  t360 = extract<63:56>(v4552)
  t361 = extract<55:48>(v4552)
  t362 = extract<47:40>(v4552)
  t363 = extract<39:32>(v4552)
  t364 = extract<31:24>(v4552)
  t365 = extract<23:16>(v4552)
  t366 = extract<15:8>(v4552)
  t367 = (v6613 - v6620)
  t368 = extract<31:0>(v6637)
  t369 = ((v6635 == 1) ? 0x1 : 0x0)
  t370 = (v6709 - v6716)
  t371 = extract<31:0>(v6733)
  t372 = ((v6731 == 1) ? 0x1 : 0x0)
  t373 = (v6796 - v6803)
  t374 = ((v6811 == 1) ? 0x1 : 0x0)
  t375 = extract<31:0>(v6815)
  t376 = (v6735 & extract<31:0>(v6815))
  t377 = (v9268 + 0x2e93e298)
  t378 = (v9268 & 0x7fffff)
  t379 = (v9268 & 0x2e93e298)
  t380 = (v9331 + v9331)
  t381 = extract<31:0>((v9292 + v9348))
  t382 = (v9350 - v9339)
  t383 = (v9353 & 0x7fffff)
  t384 = extract<63:56>(v9363)
  t385 = extract<55:48>(v9363)
  t386 = extract<47:40>(v9363)
  t387 = extract<39:32>(v9363)
  t388 = extract<31:24>(v9362)
  t389 = extract<23:16>(v9362)
  t390 = extract<15:8>(v9362)
  t391 = (0x100 - v9311)
  t392 = (((~(v9458) & ~(v9462)) == 1) ? 0x1 : 0x0)
  t393 = extract<31:0>(v9464)
  t394 = (v9283 & 0x7fffff)
  t395 = extract<63:56>(v9322)
  t396 = extract<55:48>(v9322)
  t397 = extract<47:40>(v9322)
  t398 = extract<39:32>(v9322)
  t399 = extract<31:24>(v9321)
  t400 = extract<23:16>(v9321)
  t401 = extract<15:8>(v9321)
  t402 = (v9321 - v9475)
  t403 = (((~(v9503) & ~(v9507)) == 1) ? 0x1 : 0x0)
  t404 = extract<31:0>(v9509)
  t405 = -(v9321)
  t406 = (v9283 - v9339)
  t407 = (v9546 & 0x7fffff)
  t408 = extract<63:56>(v9556)
  t409 = extract<55:48>(v9556)
  t410 = extract<47:40>(v9556)
  t411 = extract<39:32>(v9556)
  t412 = extract<31:24>(v9555)
  t413 = extract<23:16>(v9555)
  t414 = extract<15:8>(v9555)
  t415 = (v9555 - v9362)
  t416 = (((~(v9583) & ~(v9587)) == 1) ? 0x1 : 0x0)
  t417 = extract<31:0>(v9589)
  t418 = (v9555 - v9475)
  t419 = extract<31:0>(v9613)
  t420 = (v9321 >> 0x16)
  t421 = (v9404 + v10372)
  t422 = extract<31:0>((v10384 + v10376))
  t423 = extract<63:56>(v10387)
  t424 = extract<55:48>(v10387)
  t425 = extract<47:40>(v10387)
  t426 = extract<39:32>(v10387)
  t427 = extract<31:24>((v10384 + v10376))
  t428 = extract<23:16>((v10384 + v10376))
  t429 = extract<15:8>((v10384 + v10376))
  t430 = extract<31:0>((v10365 + (v10400 * 0x2)))
  t431 = (v10402 & 0x8323ccba)
  t432 = (v10375 + 0xc191e65d)
  t433 = (v10415 + v10424)
  t434 = (v10427 + extract<31:0>(v10384))
  t435 = extract<31:0>((v10445 + v10437))
  t436 = (v10447 + extract<31:0>(v9589))
  t437 = (v10450 - extract<31:0>(v9613))
  t438 = (v10467 - v10405)
  t439 = extract<63:56>((v9363 + v10487))
  t440 = extract<55:48>((v9363 + v10487))
  t441 = extract<47:40>((v9363 + v10487))
  t442 = extract<39:32>((v9363 + v10487))
  t443 = extract<31:24>((v9363 + v10487))
  t444 = extract<23:16>((v9363 + v10487))
  t445 = extract<15:8>((v9363 + v10487))
  t446 = extract<63:56>(v10520)
  t447 = extract<55:48>(v10520)
  t448 = extract<47:40>(v10520)
  t449 = extract<39:32>(v10520)
  t450 = (v10375 & 0x7fffff)
  t451 = (v10386 & 0x7fffff)
  t452 = (v10476 & 0x7fffff)
  t453 = extract<31:24>(v10575)
  t454 = extract<23:16>(v10575)
  t455 = extract<15:8>(v10575)
  t456 = -(v10559)
  t457 = (v3785 + v10372)
  t458 = (v10645 & 0x7fffff)
  t459 = (extract<31:0>(v10668) & v10372)
  t460 = (v10670 | extract<31:0>(v10641))
  t461 = (extract<31:0>((v10384 + v10376)) & 0x7fffff)
  t462 = (extract<31:0>(v10718) & concat(v9540, v9541, v9542, v9543))
  t463 = -(v10567)
  t464 = (extract<31:0>(v10743) | v10720)
  t465 = (0xc191e65d + v10424)
  t466 = (v10755 & 0x7fffff)
  t467 = (extract<31:0>(v10778) & v10424)
  t468 = (v10436 & 0x7fffff)
  t469 = (v10567 - v10790)
  t470 = (extract<31:0>(v10813) | v10780)
  t471 = (v10678 + extract<31:0>(v3977))
  t472 = (v10567 >> 0x16)
  t473 = (v10823 + v10745)
  t474 = extract<63:56>(v10858)
  t475 = extract<55:48>(v10858)
  t476 = extract<47:40>(v10858)
  t477 = extract<39:32>(v10858)
  t478 = extract<31:24>(v10857)
  t479 = extract<23:16>(v10857)
  t480 = extract<15:8>(v10857)
  t481 = extract<31:0>((v10842 + (v10858 * 0x2)))
  t482 = (v10877 & 0x1306)
  t483 = (0xf5c24f10 + v10890)
  t484 = (v10893 & 0x7fffff)
  t485 = (extract<31:0>(v10916) & v10890)
  t486 = (v10405 + v10926)
  t487 = (v10436 - v10929)
  t488 = -(v10929)
  t489 = (0x7fffff & v10938)
  t490 = (v10964 - v10575)
  t491 = (extract<31:0>(v10987) | v10918)
  t492 = (v10964 - v10790)
  t493 = (v10955 & 0x7fffff)
  t494 = (extract<31:0>(v11075) & v10926)
  t495 = (v11077 | extract<31:0>(v11059))
  t496 = (0x1436e + v10823)
  t497 = (v11105 + v10745)
  t498 = (v11122 + v10815)
  t499 = (v11131 - v10880)
  t500 = (v11140 + v10989)
  t501 = (v11149 - v11085)
  t502 = extract<63:56>(v11241)
  t503 = extract<55:48>(v11241)
  t504 = extract<47:40>(v11241)
  t505 = extract<39:32>(v11241)
  t506 = extract<31:24>(v11241)
  t507 = extract<23:16>(v11241)
  t508 = extract<15:8>(v11241)
  t509 = extract<63:56>(v11315)
  t510 = extract<55:48>(v11315)
  t511 = extract<47:40>(v11315)
  t512 = extract<39:32>(v11315)
  t513 = extract<31:24>(v11315)
  t514 = extract<23:16>(v11315)
  t515 = extract<15:8>(v11315)
  t516 = (v10815 + 0x983)
  t517 = (v11350 + v10857)
  t518 = (v11359 - v10880)
  t519 = (v11368 - v11085)
  t520 = extract<63:56>(v11476)
  t521 = extract<55:48>(v11476)
  t522 = extract<47:40>(v11476)
  t523 = extract<39:32>(v11476)
  t524 = extract<31:24>(v11476)
  t525 = extract<23:16>(v11476)
  t526 = extract<15:8>(v11476)
  t527 = extract<63:56>(v11960)
  t528 = extract<55:48>(v11960)
  t529 = extract<47:40>(v11960)
  t530 = extract<39:32>(v11960)
  t531 = extract<31:24>(v11960)
  t532 = extract<23:16>(v11960)
  t533 = extract<15:8>(v11960)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18012110a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1816f6511: mov rbp, rsp
    rbp = v2783;

    // 0x1816f651b: mov rbx, qword ptr [r12 + 0x50]
    rbx = v2234;

    // 0x1816f6520: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x1816f6528: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x1816f656c: mov rax, rcx
    rax = v2863;

    // 0x1816f658d: add r8, rcx
    r8 = v2906;

    // 0x1816f6594: mov r8, rsi
    r8 = v2807;

    // 0x1816f65ab: mov rcx, rsi
    rcx = v2807;

    // 0x1816f65b8: mov r11, rcx
    r11 = v2986;

    // 0x1816f65bb: mov rax, rdi
    rax = v2993;

    // 0x1816f65c9: add rax, rcx
    rax = v3008;

    // 0x1816f65d3: mov rdx, r14
    rdx = v3020;

    // 0x1816f65da: add rdx, rax
    rdx = v3012;

    // 0x1816f65e4: mov r10, r9
    r10 = v3041;

    // 0x1816f65f6: mov rcx, r11
    rcx = v2997;

    // 0x1816f65fd: add r10, rax
    r10 = v3054;

    // 0x1816f6600: mov r11, r10
    r11 = v3082;

    // 0x1816f6603: add r10, rdx
    r10 = v3033;

    // 0x1816f6631: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1816f6639: add rax, rdx
    rax = t1;

    // 0x1816f6643: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x1816f6657: mov edx, eax
    rdx = t2;

    // 0x1816f6659: and edx, ebx
    rdx = t3;

    // 0x1816f6665: lea edx, [rsi + rax]
    rdx = t4;

    // 0x1816f666f: mov eax, edx
    rax = t4;

    // 0x1816f6671: and eax, ebx
    rax = t5;

    // 0x1816f6683: mov rax, rsi
    rax = v2807;

    // 0x1816f6691: mov rsi, r8
    rsi = v3263;

    // 0x1816f66aa: add r14, r12
    r14 = v3294;

    // 0x1816f66b7: mov r13, r14
    r13 = v3298;

    // 0x1816f66d4: add rdi, r14
    rdi = v3298;

    // 0x1816f66e4: add rsi, r15
    rsi = v3317;

    // 0x1816f66e7: mov r14, rsi
    r14 = v3388;

    // 0x1816f66ed: add rsi, r10
    rsi = v3092;

    // 0x1816f66f0: add rsi, rbx
    rsi = v3347;

    // 0x1816f66f3: add rsi, r12
    rsi = v3386;

    // 0x1816f66f9: mov rdi, rsi
    rdi = v3429;

    // 0x1816f6718: add r10, rbx
    r10 = v3347;

    // 0x1816f671b: add r10, r12
    r10 = v3386;

    // 0x1816f6729: add r8, r13
    r8 = v3459;

    // 0x1816f672c: add r8, r9
    r8 = v3445;

    // 0x1816f6767: mov rdi, r15
    rdi = v3624;

    // 0x1816f676e: add rdi, rcx
    rdi = v3593;

    // 0x1816f6785: mov rax, qword ptr [rbp - 0xc8]
    rax = v3215;

    // 0x1816f678c: mov ecx, eax
    rcx = t4;

    // 0x1816f678e: sub ecx, edi
    rcx = t4;

    // 0x1816f6796: mov ebx, ecx
    rbx = t4;

    // 0x1816f679d: and ebx, eax
    rbx = t6;

    // 0x1816f679f: lea r9d, [rcx + 0x10e]
    r9 = t7;

    // 0x1816f67a6: and r9d, eax
    r9 = t8;

    // 0x1816f67ae: mov r10, qword ptr [rbp - 0x188]
    r10 = v3170;

    // 0x1816f67b5: mov rax, r10
    rax = v3721;

    // 0x1816f67b8: shr rax, 0x17
    rax = t9;

    // 0x1816f67bc: mov r11d, eax
    r11 = t10;

    // 0x1816f67bf: and r11d, ecx
    r11 = t11;

    // 0x1816f67cb: mov edx, dword ptr [rbp - 0x28]
    rdx = t5;

    // 0x1816f67d5: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2946;

    // 0x1816f67e0: add eax, ecx
    rax = t12;

    // 0x1816f67e2: mov r13d, eax
    r13 = t12;

    // 0x1816f67e5: and r13d, r12d
    r13 = t13;

    // 0x1816f67e8: mov r12, rsi
    r12 = v3647;

    // 0x1816f6813: mov rcx, rax
    rcx = v3786;

    // 0x1816f681d: add eax, esi
    rax = t12;

    // 0x1816f6823: mov edx, eax
    rdx = t12;

    // 0x1816f682a: and edx, eax
    rdx = t14;

    // 0x1816f6831: adc eax, ecx
    rax = t15;

    // 0x1816f6833: mov ecx, eax
    rcx = t15;

    // 0x1816f6835: shl rax, 0x17
    rax = t16;

    // 0x1816f6839: or r9, rax
    r9 = t17;

    // 0x1816f6841: and ecx, eax
    rcx = t18;

    // 0x1816f6849: mov rax, r10
    rax = v3721;

    // 0x1816f684c: shr rax, 0x2e
    rax = t19;

    // 0x1816f6850: add eax, dword ptr [rbp - 0x30]
    rax = t20;

    // 0x1816f685b: mov r10, qword ptr [rbp - 0x180]
    r10 = v2673;

    // 0x1816f6862: mov rbx, qword ptr [r10]
    rbx = v2710;

    // 0x1816f686c: mov r11, qword ptr [r10 + 0x38]
    r11 = v2050;

    // 0x1816f6874: mov r11, qword ptr [r10 + 0x78]
    r11 = v2048;

    // 0x1816f687c: mov r11, qword ptr [r10 + 0xc0]
    r11 = v2398;

    // 0x1816f68a3: mov rbx, qword ptr [r10 + 0x198]
    rbx = v2729;

    // 0x1816f68b4: mov r11, qword ptr [rbp - 0x40]
    r11 = v2925;

    // 0x1816f68d1: add r10d, eax
    r10 = t20;

    // 0x1816f68d4: mov ecx, r10d
    rcx = t20;

    // 0x1816f68f1: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3647;

    // 0x1816f6902: sub ecx, r15d
    rcx = t20;

    // 0x1816f6907: mov r8d, edx
    r8 = t14;

    // 0x1816f6939: add edx, ecx
    rdx = t20;

    // 0x1816f693b: sub edx, esi
    rdx = t20;

    // 0x1816f6944: mov eax, edx
    rax = t20;

    // 0x1816f6946: adc eax, 0
    rax = t21;

    // 0x1816f6949: shl rax, 0x2e
    rax = t22;

    // 0x1816f6957: and r9, r8
    r9 = t23;

    // 0x1816f695a: or r9, rax
    r9 = t24;

    // 0x1816f6964: mov rax, r10
    rax = v4342;

    // 0x1816f6967: sub rax, r9
    rax = t25;

    // 0x1816f696a: mov r13, qword ptr [rbp - 0x168]
    r13 = v2848;

    // 0x1816f6984: mov r9, qword ptr [rbp - 0x78]
    r9 = v2809;

    // 0x1816f698b: mov r14, qword ptr [rbp - 0xc0]
    r14 = v2863;

    // 0x1816f6992: mov rcx, r14
    rcx = v4390;

    // 0x1816f69a9: mov r15, qword ptr [rbp - 0x178]
    r15 = v2805;

    // 0x1816f69b3: add rax, rsi
    rax = v4418;

    // 0x1816f69ca: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3669;

    // 0x1816f69ce: add edi, eax
    rdi = t26;

    // 0x1816f69d5: and edi, ecx
    rdi = t27;

    // 0x1816f69db: setb cl
    rcx = t28;

    // 0x1816f69de: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3892;

    // 0x1816f69e2: add esi, ecx
    rsi = t29;

    // 0x1816f69e4: mov rax, rsi
    rax = v4481;

    // 0x1816f69e7: shl rax, 0x17
    rax = t30;

    // 0x1816f69eb: or rdi, rax
    rdi = t31;

    // 0x1816f69f6: sete al
    rax = t32;

    // 0x1816f69f9: and eax, ecx
    rax = t33;

    // 0x1816f69fb: add eax, edx
    rax = t34;

    // 0x1816f69fd: shl rax, 0x2e
    rax = t35;

    // 0x1816f6a01: and rdi, r8
    rdi = t36;

    // 0x1816f6a04: or rdi, rax
    rdi = t37;

    // 0x1816f6a0b: mov rax, r10
    rax = v4342;

    // 0x1816f6a0e: sub rax, rdi
    rax = t38;

    // 0x1816f6a41: mov rdx, r10
    rdx = v4342;

    // 0x1816f6a44: mov r11, r10
    r11 = v4342;

    // 0x1816f6a47: mov r10, qword ptr [rbp - 0x20]
    r10 = v4051;

    // 0x1816f6aaf: mov rcx, rbx
    rcx = v4090;

    // 0x1816f6af1: mov rdi, r15
    rdi = v4416;

    // 0x1816f6b01: sub rdi, rsi
    rdi = v4870;

    // 0x1816f6b14: add rcx, rsi
    rcx = v4896;

    // 0x1816f6b1b: add rcx, rdx
    rcx = v4904;

    // 0x1816f6b22: mov rsi, r11
    rsi = v4633;

    // 0x1816f6b44: mov r10, r8
    r10 = v4740;

    // 0x1816f6b6f: mov rdx, r14
    rdx = v4390;

    // 0x1816f6b86: mov rdx, r15
    rdx = v4416;

    // 0x1816f6b8c: add rax, rcx
    rax = v5045;

    // 0x1816f6bbb: mov rdi, r11
    rdi = v5063;

    // 0x1816f6bbe: xor rdi, rsi
    rdi = v5090;

    // 0x1816f6bc5: mov rcx, rdi
    rcx = v5101;

    // 0x1816f6bcc: mov rax, rdi
    rax = v5101;

    // 0x1816f6be3: mov r9, rcx
    r9 = v5132;

    // 0x1816f6bf7: mov rsi, r11
    rsi = v5063;

    // 0x1816f6bfa: xor rsi, rdx
    rsi = v5153;

    // 0x1816f6c01: mov rcx, rsi
    rcx = v5164;

    // 0x1816f6c08: mov r8, rsi
    r8 = v5164;

    // 0x1816f6c33: mov rsi, r11
    rsi = v5063;

    // 0x1816f6c36: xor rsi, rdx
    rsi = v5221;

    // 0x1816f6c3d: mov rcx, rsi
    rcx = v5232;

    // 0x1816f6c44: mov r8, rsi
    r8 = v5232;

    // 0x1816f6c86: mov r8, r11
    r8 = v5063;

    // 0x1816f6c89: xor r8, rsi
    r8 = v5323;

    // 0x1816f6c90: mov rcx, r8
    rcx = v5334;

    // 0x1816f6c97: mov rbx, r8
    rbx = v5334;

    // 0x1816f6cc4: or rcx, rdx
    rcx = v5303;

    // 0x1816f6cd4: mov rsi, r11
    rsi = v5063;

    // 0x1816f6cd7: xor rsi, rdx
    rsi = v5426;

    // 0x1816f6cde: mov rcx, rsi
    rcx = v5437;

    // 0x1816f6ce5: mov r14, rsi
    r14 = v5437;

    // 0x1816f6d19: mov r8, rax
    r8 = v5518;

    // 0x1816f6d2d: mov rsi, qword ptr [rbp - 0x160]
    rsi = v2807;

    // 0x1816f6d34: mov rbx, rsi
    rbx = v5540;

    // 0x1816f6d37: xor rbx, rax
    rbx = v5538;

    // 0x1816f6d3e: mov rcx, rbx
    rcx = v5551;

    // 0x1816f6d45: mov r14, rbx
    r14 = v5551;

    // 0x1816f6d59: mov r15, rsi
    r15 = v5540;

    // 0x1816f6d5c: xor r15, rdx
    r15 = v5580;

    // 0x1816f6d63: mov rcx, r15
    rcx = v5591;

    // 0x1816f6d6a: mov r12, r15
    r12 = v5591;

    // 0x1816f6d9c: mov rdx, rsi
    rdx = v5540;

    // 0x1816f6d9f: xor rdx, rax
    rdx = v5658;

    // 0x1816f6da6: mov rcx, rdx
    rcx = v5669;

    // 0x1816f6dad: mov r15, rdx
    r15 = v5669;

    // 0x1816f6dce: imul rdi, r8
    rdi = v5213;

    // 0x1816f6dd2: mov r10, qword ptr [rbp - 0x78]
    r10 = v2809;

    // 0x1816f6e04: mov r15, rsi
    r15 = v5540;

    // 0x1816f6e07: mov r8, rsi
    r8 = v5540;

    // 0x1816f6e0a: xor r15, rbx
    r15 = v5774;

    // 0x1816f6e11: mov rcx, r15
    rcx = v5787;

    // 0x1816f6e18: mov r12, r15
    r12 = v5787;

    // 0x1816f6e5b: mov rbx, r8
    rbx = v5778;

    // 0x1816f6e5e: xor rbx, rdx
    rbx = v5875;

    // 0x1816f6e65: mov rcx, rbx
    rcx = v5886;

    // 0x1816f6e6c: mov r8, rbx
    r8 = v5886;

    // 0x1816f6e87: add rax, rdi
    rax = v5725;

    // 0x1816f6e8a: mov rcx, r8
    rcx = v5926;

    // 0x1816f6eab: mov rdi, r10
    rdi = v5729;

    // 0x1816f6ebf: mov r12, qword ptr [rbp - 0x158]
    r12 = v4090;

    // 0x1816f6ec6: mov r14, r12
    r14 = v5992;

    // 0x1816f6ed0: mov rcx, r14
    rcx = v6003;

    // 0x1816f6ed7: mov rbx, r14
    rbx = v6003;

    // 0x1816f6ee1: add r9, rax
    r9 = v5944;

    // 0x1816f6ef5: mov r14, r12
    r14 = v5992;

    // 0x1816f6eff: mov rcx, r14
    rcx = v6062;

    // 0x1816f6f06: mov rax, r14
    rax = v6062;

    // 0x1816f6f50: mov rdi, rdx
    rdi = v6166;

    // 0x1816f6f64: mov rbx, r12
    rbx = v5992;

    // 0x1816f6f6e: mov rcx, rbx
    rcx = v6192;

    // 0x1816f6f75: mov r15, rbx
    r15 = v6192;

    // 0x1816f6fa8: mov rbx, r12
    rbx = v5992;

    // 0x1816f6fb2: mov rcx, rbx
    rcx = v6266;

    // 0x1816f6fb9: mov r15, rbx
    r15 = v6266;

    // 0x1816f6fff: mov rcx, r12
    rcx = v6362;

    // 0x1816f7006: mov r13, r12
    r13 = v6362;

    // 0x1816f701d: sub r13, r14
    r13 = v6409;

    // 0x1816f7037: mov r8, qword ptr [rbp - 0x28]
    r8 = v4038;

    // 0x1816f703b: mov rax, r8
    rax = v6437;

    // 0x1816f703e: xor rax, r12
    rax = t39;

    // 0x1816f7041: imul rax, r12
    rax = t40;

    // 0x1816f7045: mov rcx, rax
    rcx = v6448;

    // 0x1816f7048: shr rcx, 0x3c
    rcx = t41;

    // 0x1816f704c: mov rbx, rax
    rbx = v6448;

    // 0x1816f704f: shr rbx, 0x20
    rbx = t42;

    // 0x1816f7053: shr rbx, cl
    rbx = t43;

    // 0x1816f7060: mov r13, r8
    r13 = v6437;

    // 0x1816f7063: xor r13, rsi
    r13 = t44;

    // 0x1816f7066: imul r13, rsi
    r13 = t45;

    // 0x1816f706a: mov rcx, r13
    rcx = v6488;

    // 0x1816f706d: shr rcx, 0x3c
    rcx = t46;

    // 0x1816f7071: mov rdx, r13
    rdx = v6488;

    // 0x1816f7074: shr rdx, 0x20
    rdx = t47;

    // 0x1816f7078: shr rdx, cl
    rdx = t48;

    // 0x1816f707b: xor rbx, rax
    rbx = t49;

    // 0x1816f707e: imul rbx, r12
    rbx = t50;

    // 0x1816f7082: xor rdx, r13
    rdx = t51;

    // 0x1816f7085: imul rdx, rsi
    rdx = t52;

    // 0x1816f709b: mov rax, qword ptr [rbp - 0x78]
    rax = v2809;

    // 0x1816f70a1: mov rsi, qword ptr [rbp - 0x150]
    rsi = v4740;

    // 0x1816f70af: add r12, r9
    r12 = v6032;

    // 0x1816f70cd: xor rbx, rdx
    rbx = t53;

    // 0x1816f70df: sete dil
    rdi = t54;

    // 0x1816f70e3: mov r10d, edi
    r10 = t55;

    // 0x1816f70f6: mov rdi, r8
    rdi = v6437;

    // 0x1816f70f9: xor rdi, rbx
    rdi = t56;

    // 0x1816f70fc: imul rdi, rbx
    rdi = t57;

    // 0x1816f7100: mov rcx, rdi
    rcx = v6660;

    // 0x1816f7103: shr rcx, 0x3c
    rcx = t58;

    // 0x1816f7107: mov r13, rdi
    r13 = v6660;

    // 0x1816f710a: shr r13, 0x20
    r13 = t59;

    // 0x1816f710e: shr r13, cl
    r13 = t60;

    // 0x1816f7111: xor r13, rdi
    r13 = t61;

    // 0x1816f7114: imul r13, rbx
    r13 = t62;

    // 0x1816f711d: xor r13, rdx
    r13 = t63;

    // 0x1816f712f: sete sil
    rsi = t64;

    // 0x1816f7133: mov r10d, esi
    r10 = t65;

    // 0x1816f7146: mov rdi, r8
    rdi = v6437;

    // 0x1816f7149: xor rdi, rsi
    rdi = t66;

    // 0x1816f714c: imul rdi, rsi
    rdi = t67;

    // 0x1816f7150: mov rcx, rdi
    rcx = v6756;

    // 0x1816f7153: shr rcx, 0x3c
    rcx = t68;

    // 0x1816f7157: mov r13, rdi
    r13 = v6756;

    // 0x1816f715a: shr r13, 0x20
    r13 = t69;

    // 0x1816f715e: shr r13, cl
    r13 = t70;

    // 0x1816f7161: xor r13, rdi
    r13 = t71;

    // 0x1816f7164: imul r13, rsi
    r13 = t72;

    // 0x1816f7168: xor r13, rdx
    r13 = t73;

    // 0x1816f717d: sete sil
    rsi = t74;

    // 0x1816f7187: mov ecx, r10d
    rcx = t65;

    // 0x1816f718a: and ecx, esi
    rcx = t75;

    // 0x1816f718c: mov r10, rcx
    r10 = v6827;

    // 0x1816f7199: xor r8, rsi
    r8 = t76;

    // 0x1816f719c: imul r8, rsi
    r8 = t77;

    // 0x1816f71a0: mov rcx, r8
    rcx = v6845;

    // 0x1816f71a3: shr rcx, 0x3c
    rcx = t78;

    // 0x1816f71a7: mov r13, r8
    r13 = v6845;

    // 0x1816f71aa: shr r13, 0x20
    r13 = t79;

    // 0x1816f71ae: shr r13, cl
    r13 = t80;

    // 0x1816f71b4: xor r13, r8
    r13 = t81;

    // 0x1816f71b7: imul r13, rsi
    r13 = t82;

    // 0x1816f71bb: xor r13, rdx
    r13 = t83;

    // 0x1816f71be: sub r13, r9
    r13 = t84;

    // 0x1816f71c1: sub r13, r14
    r13 = v6899;

    // 0x1816f71c4: sub r13, r15
    r13 = v6907;

    // 0x1816f71c7: sub r13, rax
    r13 = v6915;

    // 0x1816f71d4: add rcx, r13
    rcx = t85;

    // 0x1816f71de: add r12, rax
    r12 = v6941;

    // 0x1816f71f2: mov r8, r10
    r8 = v6874;

    // 0x1816f71f5: add rax, rcx
    rax = v6959;

    // 0x1816f7209: mov rsi, r11
    rsi = v5063;

    // 0x1816f720c: xor rsi, rax
    rsi = v6992;

    // 0x1816f7213: mov rcx, rsi
    rcx = v7003;

    // 0x1816f721a: mov rdx, rsi
    rdx = v7003;

    // 0x1816f7231: xor r11, rsi
    r11 = v7039;

    // 0x1816f7238: mov rcx, r11
    rcx = v7048;

    // 0x1816f723f: mov rdi, r11
    rdi = v7048;

    // 0x1816f7264: mov rax, qword ptr [rbp - 0x68]
    rax = v4025;

    // 0x1816f7268: sub rax, rcx
    rax = t86;

    // 0x1816f7275: add r11, rax
    r11 = t87;

    // 0x1816f7278: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5501;

    // 0x1816f727c: or rbx, qword ptr [rbp - 0x98]
    rbx = v5310;

    // 0x1816f7283: mov rax, qword ptr [rbp - 0xa8]
    rax = v6125;

    // 0x1816f728a: or rax, qword ptr [rbp - 0xc0]
    rax = v5733;

    // 0x1816f7291: mov rsi, rax
    rsi = v7139;

    // 0x1816f7294: mov r10, qword ptr [rbp - 0x148]
    r10 = v6596;

    // 0x1816f729b: or rsi, r10
    rsi = v7148;

    // 0x1816f729e: mov rdx, qword ptr [rbp - 0x140]
    rdx = v6541;

    // 0x1816f72a5: or rdx, qword ptr [rbp - 0xb8]
    rdx = v5857;

    // 0x1816f72ac: or rsi, r8
    rsi = v6971;

    // 0x1816f72af: mov r14, r8
    r14 = v6971;

    // 0x1816f72b9: or rsi, rdx
    rsi = v7159;

    // 0x1816f72c3: mov r15, rdx
    r15 = v7159;

    // 0x1816f72c6: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5397;

    // 0x1816f72ca: or rdx, rsi
    rdx = v7186;

    // 0x1816f72cd: or rdx, rbx
    rdx = v7130;

    // 0x1816f72d4: mov rsi, rdx
    rsi = v7222;

    // 0x1816f72e4: add rdx, rsi
    rdx = v7230;

    // 0x1816f7313: mov r12, qword ptr [rbp - 0x20]
    r12 = v4051;

    // 0x1816f731e: mov rdx, r12
    rdx = v7287;

    // 0x1816f7325: mov r9, rcx
    r9 = v7268;

    // 0x1816f734f: mov r9, r12
    r9 = v7287;

    // 0x1816f7380: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4647;

    // 0x1816f739e: or r15, rax
    r15 = v7139;

    // 0x1816f73a8: add rcx, qword ptr [rbp - 0x28]
    rcx = t88;

    // 0x1816f73c6: sub rcx, r13
    rcx = v7522;

    // 0x1816f73cd: sub rax, r13
    rax = v7539;

    // 0x1816f73d0: sub rax, rcx
    rax = v7563;

    // 0x1816f73d3: mov rdx, rcx
    rdx = v7559;

    // 0x1816f73e3: add r13, qword ptr [rbp - 0x10]
    r13 = v4693;

    // 0x1816f73e7: add r13, rdx
    r13 = v7591;

    // 0x1816f73ea: or r14, r10
    r14 = v7148;

    // 0x1816f73f8: add r13, rcx
    r13 = v7599;

    // 0x1816f74da: mov rdi, rcx
    rdi = v7838;

    // 0x1816f7507: sbb rdx, rdx
    rdx = v7829;

    // 0x1816f750d: mov r13, r15
    r13 = v7928;

    // 0x1816f7524: mov rdi, r15
    rdi = v7986;

    // 0x1816f7527: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2966;

    // 0x1816f752f: mov r8, rdx
    r8 = v7972;

    // 0x1816f7532: mov rax, qword ptr [rbp - 0x60]
    rax = v2997;

    // 0x1816f753a: mov r9, r8
    r9 = v8005;

    // 0x1816f753d: mov r14, r15
    r14 = v7986;

    // 0x1816f7544: mov r8, rdx
    r8 = v7972;

    // 0x1816f7553: mov rbx, r13
    rbx = v7963;

    // 0x1816f755a: mov rax, qword ptr [rbp - 0x30]
    rax = v3256;

    // 0x1816f7562: add rdi, rbx
    rdi = v8046;

    // 0x1816f7569: mov r10, r14
    r10 = v8058;

    // 0x1816f7570: mov rax, r15
    rax = v8013;

    // 0x1816f757f: mov r11, rcx
    r11 = v8034;

    // 0x1816f758a: add r15, r13
    r15 = v8040;

    // 0x1816f758d: mov rax, r15
    rax = v8114;

    // 0x1816f75a1: add rcx, r15
    rcx = v8114;

    // 0x1816f75b6: add rdi, r10
    rdi = v8064;

    // 0x1816f75b9: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8073;

    // 0x1816f75c1: add r13, r11
    r13 = v8100;

    // 0x1816f75c4: mov rsi, r9
    rsi = v8009;

    // 0x1816f75c7: add r13, r9
    r13 = v8009;

    // 0x1816f75ca: add r13, r8
    r13 = v8091;

    // 0x1816f75cd: add r13, r12
    r13 = v8146;

    // 0x1816f75d0: add r13, r15
    r13 = v8185;

    // 0x1816f75e0: mov r9, r13
    r9 = v8247;

    // 0x1816f75f0: add r10, rbx
    r10 = v8046;

    // 0x1816f75fe: add r11, rcx
    r11 = v8199;

    // 0x1816f7601: add r11, rdi
    r11 = v8191;

    // 0x1816f7604: add r11, r12
    r11 = v8146;

    // 0x1816f7607: add r11, r15
    r11 = v8185;

    // 0x1816f760a: add r8, rsi
    r8 = v8211;

    // 0x1816f7626: add r14, rdx
    r14 = v8187;

    // 0x1816f763d: or r14, r9
    r14 = v8256;

    // 0x1816f764d: mov r11, r14
    r11 = v8455;

    // 0x1816f7666: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7838;

    // 0x1816f7682: mov rcx, r11
    rcx = v8477;

    // 0x1816f7685: mov rax, qword ptr [rbp - 0x138]
    rax = v7889;

    // 0x1816f76b5: add r11, rcx
    r11 = v8551;

    // 0x1816f76b8: mov r9, r11
    r9 = v8610;

    // 0x1816f76bb: add r11, r14
    r11 = v8581;

    // 0x1816f76c8: mov r10, r11
    r10 = v8620;

    // 0x1816f7703: mov r13, rax
    r13 = v8702;

    // 0x1816f770f: mov rax, r12
    rax = v8358;

    // 0x1816f771c: mov r12, r10
    r12 = v8639;

    // 0x1816f776d: mov r10, qword ptr [rbp - 0x28]
    r10 = v7749;

    // 0x1816f77eb: mov r14, rdi
    r14 = v9042;

    // 0x1816f7832: mov rax, qword ptr [rbp - 0x120]
    rax = v8800;

    // 0x1816f7845: mov r12, r14
    r12 = v9049;

    // 0x1816f784e: mov rax, qword ptr [rbp - 0x110]
    rax = v8988;

    // 0x1816f7870: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3215;

    // 0x1816f7877: mov r13, qword ptr [rbp - 0x20]
    r13 = v7719;

    // 0x1816f787b: add r14d, r13d
    r14 = t89;

    // 0x1816f787e: mov ebx, r14d
    rbx = t89;

    // 0x1816f7881: lea edx, [rsi + r14]
    rdx = t89;

    // 0x1816f7885: mov rdi, qword ptr [rbp - 0x40]
    rdi = v7689;

    // 0x1816f7889: add r14d, edi
    r14 = t90;

    // 0x1816f788c: add r14d, esi
    r14 = t90;

    // 0x1816f789b: and ebx, r8d
    rbx = t91;

    // 0x1816f789e: mov esi, edx
    rsi = t89;

    // 0x1816f78a0: and esi, r8d
    rsi = t92;

    // 0x1816f78a9: and edx, edi
    rdx = t93;

    // 0x1816f78ab: add edx, edx
    rdx = t94;

    // 0x1816f78ad: mov r9, qword ptr [rbp - 0x68]
    r9 = v7659;

    // 0x1816f78b1: lea r8d, [r14 + r9]
    r8 = t95;

    // 0x1816f78b5: sub r8d, edx
    r8 = t96;

    // 0x1816f78b8: and r8d, r15d
    r8 = t97;

    // 0x1816f78d2: add r13d, dword ptr [rbp - 0x170]
    r13 = t98;

    // 0x1816f78f1: seta al
    rax = t99;

    // 0x1816f78fa: mov ebx, r14d
    rbx = t90;

    // 0x1816f78fd: and ebx, r15d
    rbx = t100;

    // 0x1816f790b: seta al
    rax = t101;

    // 0x1816f7919: seta al
    rax = t102;

    // 0x1816f7923: sub r14d, edx
    r14 = t103;

    // 0x1816f7926: and r14d, r15d
    r14 = t104;

    // 0x1816f7935: seta al
    rax = t105;

    // 0x1816f7943: seta al
    rax = t106;

    // 0x1816f7958: mov r14, qword ptr [rbp - 0x28]
    r14 = v7749;

    // 0x1816f798f: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v8835;

    // 0x1816f79d3: mov rax, qword ptr [rbp - 0x198]
    rax = v8943;

    // 0x1816f79da: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v8913;

    // 0x1816f79e6: mov r9, rax
    r9 = v9795;

    // 0x1816f79fc: mov r15, qword ptr [rbp - 0x110]
    r15 = v8988;

    // 0x1816f7a4f: mov r11, qword ptr [rbp - 0x1d0]
    r11 = v8518;

    // 0x1816f7a67: mov rax, qword ptr [rbp - 0x98]
    rax = v7838;

    // 0x1816f7a74: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v8477;

    // 0x1816f7a81: mov rax, qword ptr [rbp - 0x1e8]
    rax = v8566;

    // 0x1816f7a8e: mov rcx, rax
    rcx = v10026;

    // 0x1816f7a91: mov rax, qword ptr [rbp - 0x200]
    rax = v8455;

    // 0x1816f7a9c: mov r11, qword ptr [rbp - 0x138]
    r11 = v7889;

    // 0x1816f7aa7: mov rax, qword ptr [rbp - 0x1f0]
    rax = v8588;

    // 0x1816f7ab7: mov r11, rax
    r11 = v10068;

    // 0x1816f7aba: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v8757;

    // 0x1816f7ac1: mov rax, rdx
    rax = v10078;

    // 0x1816f7aca: mov r12, qword ptr [rbp - 0x1c8]
    r12 = v8737;

    // 0x1816f7b62: mov rbx, qword ptr [rbp - 0x40]
    rbx = v7689;

    // 0x1816f7b66: mov rcx, rbx
    rcx = v10351;

    // 0x1816f7b6d: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v9322;

    // 0x1816f7b74: shr edx, 0x16
    rdx = t107;

    // 0x1816f7b77: mov r15d, dword ptr [rbp - 0xe4]
    r15 = t108;

    // 0x1816f7b7e: add r13d, r15d
    r13 = t109;

    // 0x1816f7b81: mov rax, qword ptr [rbp - 0x118]
    rax = v9533;

    // 0x1816f7b88: lea esi, [rax + r13]
    rsi = t110;

    // 0x1816f7b90: lea r10d, [rdi + rsi]
    r10 = t110;

    // 0x1816f7b94: lea r8d, [rdx + r10*2]
    r8 = t111;

    // 0x1816f7b98: and r8d, ecx
    r8 = t112;

    // 0x1816f7b9b: mov r9d, r13d
    r9 = t109;

    // 0x1816f7b9e: add r13d, dword ptr [rbp - 0x128]
    r13 = t113;

    // 0x1816f7ba5: mov r12d, dword ptr [rbp - 0xe8]
    r12 = t114;

    // 0x1816f7bac: add r13d, r12d
    r13 = t115;

    // 0x1816f7baf: add r13d, eax
    r13 = t116;

    // 0x1816f7bb2: mov rax, qword ptr [rbp - 0x58]
    rax = v9413;

    // 0x1816f7bb6: lea ecx, [rax + r13]
    rcx = t117;

    // 0x1816f7bba: add ecx, dword ptr [rbp - 0x90]
    rcx = t118;

    // 0x1816f7bc0: add ecx, edi
    rcx = t118;

    // 0x1816f7bc2: sub ecx, dword ptr [rbp - 0x50]
    rcx = t119;

    // 0x1816f7bc5: sub ecx, r8d
    rcx = t120;

    // 0x1816f7bc8: mov esi, ecx
    rsi = t120;

    // 0x1816f7bca: shl rcx, 0x17
    rcx = t121;

    // 0x1816f7bd5: mov rax, qword ptr [rbp - 0x20]
    rax = v7719;

    // 0x1816f7bdd: add eax, dword ptr [rbp - 0x104]
    rax = t20;

    // 0x1816f7be7: mov rdx, r11
    rdx = v10334;

    // 0x1816f7bfb: and r9d, eax
    r9 = t122;

    // 0x1816f7bfe: and r10d, eax
    r10 = t123;

    // 0x1816f7c01: and esi, eax
    rsi = t124;

    // 0x1816f7c0b: mov rcx, rbx
    rcx = v10351;

    // 0x1816f7c1f: seta cl
    rcx = t125;

    // 0x1816f7c22: mov r9, qword ptr [rbp - 0x170]
    r9 = v3786;

    // 0x1816f7c29: add r9d, r15d
    r9 = t126;

    // 0x1816f7c36: sete r14b
    r14 = t127;

    // 0x1816f7c3a: and r14d, r15d
    r14 = t128;

    // 0x1816f7c3d: or r14d, ecx
    r14 = t129;

    // 0x1816f7c50: sete cl
    rcx = t130;

    // 0x1816f7c53: and ecx, dword ptr [rbp - 0x118]
    rcx = t131;

    // 0x1816f7c5f: seta r15b
    r15 = t132;

    // 0x1816f7c63: or r15d, ecx
    r15 = t133;

    // 0x1816f7c66: mov rsi, qword ptr [rbp - 0x128]
    rsi = v9431;

    // 0x1816f7c6d: add esi, r12d
    rsi = t134;

    // 0x1816f7c78: sete cl
    rcx = t135;

    // 0x1816f7c7b: and ecx, r12d
    rcx = t136;

    // 0x1816f7c7e: lea r12d, [rdi + r13]
    r12 = t116;

    // 0x1816f7c82: and r12d, eax
    r12 = t137;

    // 0x1816f7c8b: seta r9b
    r9 = t138;

    // 0x1816f7c8f: or r9d, ecx
    r9 = t139;

    // 0x1816f7c92: add r14d, dword ptr [rbp - 0x20]
    r14 = t140;

    // 0x1816f7c96: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7689;

    // 0x1816f7c9e: shr r10d, 0x16
    r10 = t141;

    // 0x1816f7ca2: add edx, r14d
    rdx = t140;

    // 0x1816f7ca5: add edx, r15d
    rdx = t142;

    // 0x1816f7cac: lea r10d, [r10 + rdx*2]
    r10 = t143;

    // 0x1816f7cb0: and r10d, ecx
    r10 = t144;

    // 0x1816f7cb3: mov rsi, qword ptr [rbp - 0x58]
    rsi = v9413;

    // 0x1816f7cb7: mov r11d, dword ptr [rbp - 0x90]
    r11 = t145;

    // 0x1816f7cbe: add esi, r11d
    rsi = t146;

    // 0x1816f7cc9: sete cl
    rcx = t147;

    // 0x1816f7ccc: and ecx, r11d
    rcx = t148;

    // 0x1816f7ccf: mov esi, dword ptr [rbp - 0x50]
    rsi = t149;

    // 0x1816f7cd2: add r8d, esi
    r8 = t150;

    // 0x1816f7cd5: sub r13d, r8d
    r13 = t151;

    // 0x1816f7cd8: add r13d, edi
    r13 = t151;

    // 0x1816f7cdb: neg r8d
    r8 = t152;

    // 0x1816f7cde: and eax, r13d
    rax = t153;

    // 0x1816f7ce7: seta r11b
    r11 = t154;

    // 0x1816f7ceb: or r11d, ecx
    r11 = t155;

    // 0x1816f7cfa: mov rcx, qword ptr [rbp - 0x248]
    rcx = v5272;

    // 0x1816f7d05: mov r12, qword ptr [rbp - 0x180]
    r12 = v2673;

    // 0x1816f7d0c: mov rax, qword ptr [rbp - 0xa0]
    rax = v6973;

    // 0x1816f7d17: mov rax, qword ptr [rbp - 0x218]
    rax = v7238;

    // 0x1816f7d23: mov rax, qword ptr [rbp - 0x208]
    rax = v7629;

    // 0x1816f7d2f: seta dl
    rdx = t156;

    // 0x1816f7d3b: sete cl
    rcx = t157;

    // 0x1816f7d3e: and ecx, esi
    rcx = t158;

    // 0x1816f7d40: or ecx, edx
    rcx = t159;

    // 0x1816f7d46: mov r8, qword ptr [rbp - 0x10]
    r8 = v10608;

    // 0x1816f7d4d: add eax, r14d
    rax = t160;

    // 0x1816f7d50: add eax, dword ptr [rbp - 0x18]
    rax = t160;

    // 0x1816f7d53: add eax, r15d
    rax = t161;

    // 0x1816f7d56: add eax, r9d
    rax = t162;

    // 0x1816f7d59: sub eax, r10d
    rax = t163;

    // 0x1816f7d5c: add eax, r11d
    rax = t164;

    // 0x1816f7d69: mov rsi, qword ptr [rbp - 0x130]
    rsi = t165;

    // 0x1816f7d70: and rsi, r15
    rsi = t166;

    // 0x1816f7d73: add rsi, qword ptr [rbp - 0x268]
    rsi = t167;

    // 0x1816f7d7a: sub eax, ecx
    rax = t168;

    // 0x1816f7d7c: shl rax, 0x2e
    rax = t169;

    // 0x1816f7d80: add rsi, rax
    rsi = t170;

    // 0x1816f7d83: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v5518;

    // 0x1816f7d8a: imul rsi, rdi
    rsi = v11193;

    // 0x1816f7d8e: mov rax, qword ptr [rbp - 0x270]
    rax = v3151;

    // 0x1816f7d95: sub rax, rsi
    rax = t171;

    // 0x1816f7da0: mov rdx, rax
    rdx = v11217;

    // 0x1816f7da3: add rsi, qword ptr [rbp - 0x278]
    rsi = t172;

    // 0x1816f7db4: add rax, rsi
    rax = t173;

    // 0x1816f7db7: add rax, rdx
    rax = v11233;

    // 0x1816f7dc2: mov r11, qword ptr [rbp - 0x140]
    r11 = v6541;

    // 0x1816f7dc9: or r11, qword ptr [rbp - 0xa8]
    r11 = v6125;

    // 0x1816f7dd0: mov rax, qword ptr [rbp - 0x188]
    rax = v3170;

    // 0x1816f7dd7: mov rdx, qword ptr [rbp - 0x158]
    rdx = v4090;

    // 0x1816f7dde: sub rdx, rax
    rdx = t174;

    // 0x1816f7de5: sub rbx, rax
    rbx = t175;

    // 0x1816f7de8: add rax, rdx
    rax = v11269;

    // 0x1816f7deb: sub rbx, rdx
    rbx = v11285;

    // 0x1816f7dee: mov r14, qword ptr [rbp - 0x210]
    r14 = v7607;

    // 0x1816f7df9: add rbx, rax
    rbx = v11293;

    // 0x1816f7e04: shl r13, 0x17
    r13 = t176;

    // 0x1816f7e08: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v9556;

    // 0x1816f7e0f: or rdx, r13
    rdx = t177;

    // 0x1816f7e12: add r9d, r8d
    r9 = t178;

    // 0x1816f7e15: add r9d, dword ptr [rbp - 0x20]
    r9 = t179;

    // 0x1816f7e19: sub r9d, r10d
    r9 = t180;

    // 0x1816f7e1c: sub r9d, ecx
    r9 = t181;

    // 0x1816f7e1f: and rdx, r15
    rdx = t182;

    // 0x1816f7e22: shl r9, 0x2e
    r9 = t183;

    // 0x1816f7e26: mov rax, qword ptr [rbp - 0x70]
    rax = v4552;

    // 0x1816f7e2a: sub rdx, rax
    rdx = t184;

    // 0x1816f7e2d: add rdx, r9
    rdx = t185;

    // 0x1816f7e30: imul rdx, rdi
    rdx = v11410;

    // 0x1816f7e34: mov r10, rdi
    r10 = v11201;

    // 0x1816f7e37: add rdx, rax
    rdx = t186;

    // 0x1816f7e3a: mov rax, qword ptr [rbp - 0x160]
    rax = v2807;

    // 0x1816f7e41: sub rax, rdx
    rax = t187;

    // 0x1816f7e4c: mov rcx, qword ptr [rbp - 0x250]
    rcx = v4930;

    // 0x1816f7e53: sub rcx, rdx
    rcx = t187;

    // 0x1816f7e56: sub rcx, rax
    rcx = v11448;

    // 0x1816f7e5d: add rax, rdx
    rax = v11424;

    // 0x1816f7e60: add rax, rcx
    rax = v11468;

    // 0x1816f7e75: mov r8, qword ptr [rbp - 0x258]
    r8 = v4077;

    // 0x1816f7e84: mov rdi, qword ptr [rbp - 0x260]
    rdi = v4064;

    // 0x1816f7e8e: mov rax, qword ptr [rbp - 0x168]
    rax = v2848;

    // 0x1816f7e95: mov dl, byte ptr [rbp - 1]
    rdx = t188;

    // 0x1816f7e9a: mov r9, qword ptr [rbp - 0x150]
    r9 = v4740;

    // 0x1816f7eb8: mov rax, qword ptr [rbp - 0x238]
    rax = v6166;

    // 0x1816f7ec1: mov r14d, dword ptr [rbp - 0xf4]
    r14 = t189;

    // 0x1816f7ec8: and r14b, r9b
    r14 = t190;

    // 0x1816f7ecb: mov edx, dword ptr [rbp - 0xf8]
    rdx = t191;

    // 0x1816f7ed1: and dl, r14b
    rdx = t192;

    // 0x1816f7edf: mov r9, qword ptr [rbp - 0xb8]
    r9 = v5857;

    // 0x1816f7ef2: add rdi, rdx
    rdi = v11634;

    // 0x1816f7ef5: add rax, rcx
    rax = v11497;

    // 0x1816f7ef8: mov rcx, rdi
    rcx = v11638;

    // 0x1816f7efb: adc rcx, rsi
    rcx = v11509;

    // 0x1816f7f34: add rcx, rax
    rcx = v11698;

    // 0x1816f7f49: imul rax, r10
    rax = v11729;

    // 0x1816f7f4d: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v5733;

    // 0x1816f7f54: or rsi, r9
    rsi = v11613;

    // 0x1816f7f61: imul rcx, r10
    rcx = v11744;

    // 0x1816f7f76: sub rcx, rdx
    rcx = v11746;

    // 0x1816f7f8a: sub rcx, rsi
    rcx = v11764;

    // 0x1816f7fa2: sub rcx, rdi
    rcx = v11786;

    // 0x1816f7fb4: add rax, rdx
    rax = v11820;

    // 0x1816f7fb7: add rax, rsi
    rax = v11828;

    // 0x1816f7fba: add rax, rdi
    rax = v11836;

    // 0x1816f7fbd: add rax, rcx
    rax = v11844;

    // 0x1816f7fdb: pop rbp
    rbp = v2057;

    // 0x1803b8e44: mov rsp, r12
    rsp = v11018;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11033;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11046;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11241;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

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
    rsi = v11315;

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
    rax = v11476;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x9090b94876543210c2c748c18b485251;

    // 0x180172177: lea rbp, [rsp + 0x50]
    rbp = 0x7fff001feff0;

    // 0x18017217c: mov rax, rcx
    rax = v11918;

    // 0x180172189: mov r11, r8
    r11 = v11910;

    // 0x18017218c: imul r11, r10
    r11 = 0x4d26a46db9d8dff7;

    // 0x180172190: mov r9, r11
    r9 = v12010;

    // 0x180172197: mov rcx, r11
    rcx = v12010;

    // 0x180172202: mov rcx, qword ptr [rbp - 0x28]
    rcx = v12065;

    // 0x180172212: mov rax, qword ptr [rbp - 0x20]
    rax = v12092;

    // 0x180172216: mov rcx, r8
    rcx = v12161;

    // 0x18017222e: mov rax, rcx
    rax = v12170;

    // 0x180172231: movabs r8, 0x94d049bb133111eb
    r8 = 0x94d049bb133111eb;

    // 0x18017223b: mov r9, rcx
    r9 = v12170;

    // 0x18017223e: imul r9, r8
    r9 = 0x4c9aa6f8b5eeac29;

    // 0x180172242: mov r10, r9
    r10 = v12190;

    // 0x180172249: mov rcx, r9
    rcx = v12190;

    // 0x18017225a: xor r10, rax
    r10 = 0x3b2acffdf9038979;

    // 0x180172278: add rcx, rdx
    rcx = t193;

    // 0x180172296: xor rax, rcx
    rax = t194;

    // 0x18017221c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v12137;

    // 0x180172220: mov rcx, qword ptr [rbp - 8]
    rcx = v12004;

    // 0x101: push rdx
    rsp = 0x7fff001fef88;

    // 0x102: mov rax, rcx
    rax = v12287;

    // 0x105: mov rdx, 0x76543210
    rdx = 0x76543210;

    // 0x10c: movabs rcx, 0x90909090
    rcx = 0x90909090;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t195;
    *(uint8_t*)0x7fff001fee4e = t196;
    *(uint8_t*)0x7fff001fee4d = t197;
    *(uint8_t*)0x7fff001fee4c = t198;
    *(uint8_t*)0x7fff001fee4b = t199;
    *(uint8_t*)0x7fff001fee4a = t200;
    *(uint8_t*)0x7fff001fee49 = t201;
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
    *(uint8_t*)0x7fff001fee7f = t202;
    *(uint8_t*)0x7fff001fee7e = t203;
    *(uint8_t*)0x7fff001fee7d = t204;
    *(uint8_t*)0x7fff001fee7c = t205;
    *(uint8_t*)0x7fff001fee7b = t206;
    *(uint8_t*)0x7fff001fee7a = t207;
    *(uint8_t*)0x7fff001fee79 = t208;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t209;
    *(uint8_t*)0x7fff001fee26 = t210;
    *(uint8_t*)0x7fff001fee25 = t211;
    *(uint8_t*)0x7fff001fee24 = t212;
    *(uint8_t*)0x7fff001fee23 = t213;
    *(uint8_t*)0x7fff001fee22 = t214;
    *(uint8_t*)0x7fff001fee21 = t215;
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
    *(uint8_t*)0x7fff001feebf = t216;
    *(uint8_t*)0x7fff001feebe = t217;
    *(uint8_t*)0x7fff001feebd = t218;
    *(uint8_t*)0x7fff001feebc = t219;
    *(uint8_t*)0x7fff001feebb = t220;
    *(uint8_t*)0x7fff001feeba = t221;
    *(uint8_t*)0x7fff001feeb9 = t222;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t223;
    *(uint8_t*)0x7fff001feec6 = t224;
    *(uint8_t*)0x7fff001feec5 = t225;
    *(uint8_t*)0x7fff001feec4 = t226;
    *(uint8_t*)0x7fff001feec3 = t227;
    *(uint8_t*)0x7fff001feec2 = t228;
    *(uint8_t*)0x7fff001feec1 = t229;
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
    *(uint8_t*)0x7fff001feee7 = t230;
    *(uint8_t*)0x7fff001feee6 = t231;
    *(uint8_t*)0x7fff001feee5 = t232;
    *(uint8_t*)0x7fff001feee4 = t233;
    *(uint8_t*)0x7fff001feee3 = t234;
    *(uint8_t*)0x7fff001feee2 = t235;
    *(uint8_t*)0x7fff001feee1 = t236;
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
    *(uint8_t*)0x7fff001feeff = t237;
    *(uint8_t*)0x7fff001feefe = t238;
    *(uint8_t*)0x7fff001feefd = t239;
    *(uint8_t*)0x7fff001feefc = t240;
    *(uint8_t*)0x7fff001feefb = t241;
    *(uint8_t*)0x7fff001feefa = t242;
    *(uint8_t*)0x7fff001feef9 = t243;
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
    *(uint8_t*)0x7fff001fef0f = t244;
    *(uint8_t*)0x7fff001fef0e = t245;
    *(uint8_t*)0x7fff001fef0d = t246;
    *(uint8_t*)0x7fff001fef0c = t247;
    *(uint8_t*)0x7fff001fef0b = t248;
    *(uint8_t*)0x7fff001fef0a = t249;
    *(uint8_t*)0x7fff001fef09 = t250;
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
    *(uint8_t*)0x7fff001fef37 = t251;
    *(uint8_t*)0x7fff001fef36 = t252;
    *(uint8_t*)0x7fff001fef35 = t253;
    *(uint8_t*)0x7fff001fef34 = t254;
    *(uint8_t*)0x7fff001fef33 = t255;
    *(uint8_t*)0x7fff001fef32 = t256;
    *(uint8_t*)0x7fff001fef31 = t257;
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
    *(uint8_t*)0x7fff001fef67 = t258;
    *(uint8_t*)0x7fff001fef66 = t259;
    *(uint8_t*)0x7fff001fef65 = t260;
    *(uint8_t*)0x7fff001fef64 = t261;
    *(uint8_t*)0x7fff001fef63 = t262;
    *(uint8_t*)0x7fff001fef62 = t263;
    *(uint8_t*)0x7fff001fef61 = t264;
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
    *(uint8_t*)0x7fff001fef7f = t265;
    *(uint8_t*)0x7fff001fef7e = t266;
    *(uint8_t*)0x7fff001fef7d = t267;
    *(uint8_t*)0x7fff001fef7c = t268;
    *(uint8_t*)0x7fff001fef7b = t269;
    *(uint8_t*)0x7fff001fef7a = t270;
    *(uint8_t*)0x7fff001fef79 = t271;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t272;
    *(uint8_t*)0x7fff001fefbe = t273;
    *(uint8_t*)0x7fff001fefbd = t274;
    *(uint8_t*)0x7fff001fefbc = t275;
    *(uint8_t*)0x7fff001fefbb = t276;
    *(uint8_t*)0x7fff001fefba = t277;
    *(uint8_t*)0x7fff001fefb9 = t278;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803da4d0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18012111b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180121129: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18012113e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1816f6510: push rbp
    *(uint8_t*)0x7fff001fee37 = t272;
    *(uint8_t*)0x7fff001fee36 = t273;
    *(uint8_t*)0x7fff001fee35 = t274;
    *(uint8_t*)0x7fff001fee34 = t275;
    *(uint8_t*)0x7fff001fee33 = t276;
    *(uint8_t*)0x7fff001fee32 = t277;
    *(uint8_t*)0x7fff001fee31 = t278;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1816f6549: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd29a776562d75a7c;

    // 0x1816f654c: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x27;
    *(uint8_t*)0x7fff001fedbe = 0x48;
    *(uint8_t*)0x7fff001fedbd = 0xef;
    *(uint8_t*)0x7fff001fedbc = 0x55;
    *(uint8_t*)0x7fff001fedbb = 0x5c;
    *(uint8_t*)0x7fff001fedba = 0x13;
    *(uint8_t*)0x7fff001fedb9 = 0x53;
    *(uint64_t*)0x7fff001fedb8 = v2809;

    // 0x1816f6554: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v2848;

    // 0x1816f6565: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v2863;

    // 0x1816f6586: mov qword ptr [rbp - 0x178], rbx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint8_t*)0x7fff001fecbb = 0x7f;
    *(uint8_t*)0x7fff001fecba = 0xff;
    *(uint8_t*)0x7fff001fecb9 = 0xb6;
    *(uint64_t*)0x7fff001fecb8 = v2805;

    // 0x1816f6590: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2925;

    // 0x1816f659b: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2946;

    // 0x1816f65a7: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v2966;

    // 0x1816f65f2: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3054;

    // 0x1816f65f9: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2997;

    // 0x1816f6616: mov qword ptr [rbp - 0x278], rax
    *(uint8_t*)0x7fff001febbf = 0x49;
    *(uint8_t*)0x7fff001febbe = 0x38;
    *(uint8_t*)0x7fff001febbd = 0x82;
    *(uint8_t*)0x7fff001febbc = 0xbe;
    *(uint8_t*)0x7fff001febbb = 0xbc;
    *(uint8_t*)0x7fff001febba = 0x6c;
    *(uint8_t*)0x7fff001febb9 = 0x30;
    *(uint64_t*)0x7fff001febb8 = v3109;

    // 0x1816f662a: mov qword ptr [rbp - 0x268], rdx
    *(uint8_t*)0x7fff001febcf = 0xff;
    *(uint8_t*)0x7fff001febce = 0xff;
    *(uint8_t*)0x7fff001febcd = 0xff;
    *(uint8_t*)0x7fff001febcc = 0xfe;
    *(uint8_t*)0x7fff001febcb = 0x7f;
    *(uint8_t*)0x7fff001febca = 0xce;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v3130;

    // 0x1816f663c: mov qword ptr [rbp - 0x270], rax
    *(uint8_t*)0x7fff001febc7 = t279;
    *(uint8_t*)0x7fff001febc6 = t280;
    *(uint8_t*)0x7fff001febc5 = t281;
    *(uint8_t*)0x7fff001febc4 = t282;
    *(uint8_t*)0x7fff001febc3 = t283;
    *(uint8_t*)0x7fff001febc2 = t284;
    *(uint8_t*)0x7fff001febc1 = t285;
    *(uint64_t*)0x7fff001febc0 = v3151;

    // 0x1816f664b: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t286;
    *(uint8_t*)0x7fff001fecae = t287;
    *(uint8_t*)0x7fff001fecad = t288;
    *(uint8_t*)0x7fff001fecac = t289;
    *(uint8_t*)0x7fff001fecab = t290;
    *(uint8_t*)0x7fff001fecaa = t291;
    *(uint8_t*)0x7fff001feca9 = t292;
    *(uint64_t*)0x7fff001feca8 = v3170;

    // 0x1816f6657: mov edx, eax
    *(bytes<0>*)<sym> = t293;

    // 0x1816f6659: and edx, ebx
    *(bytes<0>*)<sym> = t294;

    // 0x1816f665b: mov dword ptr [rbp - 0x20], edx
    *(uint8_t*)0x7fff001fee13 = t295;
    *(uint8_t*)0x7fff001fee12 = t296;
    *(uint8_t*)0x7fff001fee11 = t297;
    *(uint32_t*)0x7fff001fee10 = v3188;

    // 0x1816f665e: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v2807;

    // 0x1816f6665: lea edx, [rsi + rax]
    *(bytes<0>*)<sym> = t293;

    // 0x1816f6668: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t298;
    *(uint8_t*)0x7fff001fed6e = t299;
    *(uint8_t*)0x7fff001fed6d = t300;
    *(uint8_t*)0x7fff001fed6c = t301;
    *(uint8_t*)0x7fff001fed6b = t290;
    *(uint8_t*)0x7fff001fed6a = t291;
    *(uint8_t*)0x7fff001fed69 = t292;
    *(uint64_t*)0x7fff001fed68 = v3215;

    // 0x1816f6671: and eax, ebx
    *(bytes<0>*)<sym> = t302;

    // 0x1816f6673: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001fee0b = t303;
    *(uint8_t*)0x7fff001fee0a = t304;
    *(uint8_t*)0x7fff001fee09 = t305;
    *(uint32_t*)0x7fff001fee08 = v3230;

    // 0x1816f669c: mov qword ptr [rbp - 0x180], r12
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0xee;
    *(uint64_t*)0x7fff001fecb0 = v2673;

    // 0x1816f66c4: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3256;

    // 0x1816f66ca: cmp r12, r13
    *(bytes<0>*)<sym> = v3294;

    // 0x1816f66dd: cmp r13, rdi
    *(bytes<0>*)<sym> = v3310;

    // 0x1816f6711: cmp qword ptr [rbp - 0x70], r11
    *(bytes<0>*)<sym> = v3054;

    // 0x1816f6723: cmp r11, r10
    *(bytes<0>*)<sym> = v3247;

    // 0x1816f672f: cmp r14, r15
    *(bytes<0>*)<sym> = v3398;

    // 0x1816f6735: cmp rsi, r14
    *(bytes<0>*)<sym> = v3429;

    // 0x1816f6751: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3593;

    // 0x1816f677e: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v3647;

    // 0x1816f6790: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t306;
    *(uint8_t*)0x7fff001fedc6 = t307;
    *(uint8_t*)0x7fff001fedc5 = t308;
    *(uint8_t*)0x7fff001fedc4 = t309;
    *(uint8_t*)0x7fff001fedc3 = t290;
    *(uint8_t*)0x7fff001fedc2 = t291;
    *(uint8_t*)0x7fff001fedc1 = t292;
    *(uint64_t*)0x7fff001fedc0 = v3669;

    // 0x1816f679d: and ebx, eax
    *(bytes<0>*)<sym> = t302;

    // 0x1816f679f: lea r9d, [rcx + 0x10e]
    *(bytes<0>*)<sym> = t310;

    // 0x1816f67a6: and r9d, eax
    *(bytes<0>*)<sym> = t311;

    // 0x1816f67bc: mov r11d, eax
    *(bytes<0>*)<sym> = t312;

    // 0x1816f67bf: and r11d, ecx
    *(bytes<0>*)<sym> = t313;

    // 0x1816f67ce: cmp dword ptr [rbp - 0x20], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816f67dc: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3766;

    // 0x1816f67e0: add eax, ecx
    *(bytes<0>*)<sym> = t312;

    // 0x1816f67e5: and r13d, r12d
    *(bytes<0>*)<sym> = t314;

    // 0x1816f67f1: test edi, 0x7ffffe
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816f67fa: mov dword ptr [rbp - 0xb0], ecx
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x1816f6802: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816f6816: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t315;
    *(uint8_t*)0x7fff001fecc6 = t316;
    *(uint8_t*)0x7fff001fecc5 = t317;
    *(uint8_t*)0x7fff001fecc4 = t318;
    *(uint8_t*)0x7fff001fecc3 = t319;
    *(uint8_t*)0x7fff001fecc2 = t320;
    *(uint8_t*)0x7fff001fecc1 = t321;
    *(uint64_t*)0x7fff001fecc0 = v3786;

    // 0x1816f681f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t322;
    *(uint8_t*)0x7fff001fee1e = t323;
    *(uint8_t*)0x7fff001fee1d = t324;
    *(uint8_t*)0x7fff001fee1c = t325;
    *(uint8_t*)0x7fff001fee1b = t319;
    *(uint8_t*)0x7fff001fee1a = t320;
    *(uint8_t*)0x7fff001fee19 = t321;
    *(uint64_t*)0x7fff001fee18 = v3892;

    // 0x1816f682a: and edx, eax
    *(bytes<0>*)<sym> = t314;

    // 0x1816f682c: cmp r9d, ebx
    *(bytes<0>*)<sym> = t326;

    // 0x1816f6831: adc eax, ecx
    *(bytes<0>*)<sym> = t327;

    // 0x1816f6841: and ecx, eax
    *(bytes<0>*)<sym> = t328;

    // 0x1816f6843: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = t329;
    *(uint8_t*)0x7fff001fed8a = t330;
    *(uint8_t*)0x7fff001fed89 = t331;
    *(uint32_t*)0x7fff001fed88 = v3960;

    // 0x1816f6850: add eax, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t332;

    // 0x1816f6855: cmp r11d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816f6865: mov qword ptr [rbp - 0x190], rbx
    *(uint8_t*)0x7fff001feca7 = 0xf8;
    *(uint8_t*)0x7fff001feca6 = 0x9c;
    *(uint8_t*)0x7fff001feca5 = 0xfd;
    *(uint8_t*)0x7fff001feca4 = 0xfa;
    *(uint8_t*)0x7fff001feca3 = 0xe;
    *(uint8_t*)0x7fff001feca2 = 0xf2;
    *(uint8_t*)0x7fff001feca1 = 0x2;
    *(uint64_t*)0x7fff001feca0 = v4012;

    // 0x1816f6870: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t333;
    *(uint8_t*)0x7fff001fedce = t334;
    *(uint8_t*)0x7fff001fedcd = t335;
    *(uint8_t*)0x7fff001fedcc = t336;
    *(uint8_t*)0x7fff001fedcb = t337;
    *(uint8_t*)0x7fff001fedca = t338;
    *(uint8_t*)0x7fff001fedc9 = t339;
    *(uint64_t*)0x7fff001fedc8 = v4025;

    // 0x1816f6878: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t340;
    *(uint8_t*)0x7fff001fee0e = t341;
    *(uint8_t*)0x7fff001fee0d = t342;
    *(uint8_t*)0x7fff001fee0c = t343;
    *(uint8_t*)0x7fff001fee0b = t344;
    *(uint8_t*)0x7fff001fee0a = t345;
    *(uint8_t*)0x7fff001fee09 = t346;
    *(uint64_t*)0x7fff001fee08 = v4038;

    // 0x1816f6883: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v4051;

    // 0x1816f688e: mov qword ptr [rbp - 0x260], rbx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v4064;

    // 0x1816f689c: mov qword ptr [rbp - 0x258], rbx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v4077;

    // 0x1816f68c0: test dword ptr [rbp - 0x10], 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816f68d7: mov dword ptr [rbp - 0x104], r10d
    *(uint8_t*)0x7fff001fed2f = t347;
    *(uint8_t*)0x7fff001fed2e = t348;
    *(uint8_t*)0x7fff001fed2d = t349;
    *(uint8_t*)0x7fff001fed2c = t350;
    *(uint32_t*)0x7fff001fed2c = v3984;

    // 0x1816f68f8: cmp r8, qword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = v4170;

    // 0x1816f690a: cmp r13d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816f6912: test esi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816f6923: test r12d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816f693d: cmp dword ptr [rbp - 0xa8], r8d
    *(bytes<0>*)<sym> = t351;

    // 0x1816f6946: adc eax, 0
    *(bytes<0>*)<sym> = t352;

    // 0x1816f6975: movups xmmword ptr [rax + r9], xmm0
    *(uint8_t*)0x11d = 0xc3;
    *(uint8_t*)0x11c = 0x59;
    *(uint8_t*)0x11b = 0x2;
    *(uint8_t*)0x11a = 0x89;
    *(uint8_t*)0x119 = 0x5a;
    *(uint8_t*)0x118 = 0xc1;
    *(uint8_t*)0x117 = 0x1;
    *(uint8_t*)0x116 = 0xf;
    *(uint8_t*)0x115 = 0x0;
    *(uint8_t*)0x114 = 0x0;
    *(uint8_t*)0x113 = 0x0;
    *(uint8_t*)0x112 = 0x0;
    *(uint8_t*)0x111 = 0x90;
    *(uint8_t*)0x110 = 0x90;
    *(uint128_t*)0x10e = 0xc35902895ac1010f0000000090909090;

    // 0x1816f69ce: add edi, eax
    *(bytes<0>*)<sym> = t353;

    // 0x1816f69d5: and edi, ecx
    *(bytes<0>*)<sym> = t354;

    // 0x1816f69d9: cmp edi, eax
    *(bytes<0>*)<sym> = t355;

    // 0x1816f69e2: add esi, ecx
    *(bytes<0>*)<sym> = t356;

    // 0x1816f69f0: test esi, 0x7fffff
    *(bytes<0>*)<sym> = t357;

    // 0x1816f69f9: and eax, ecx
    *(bytes<0>*)<sym> = t358;

    // 0x1816f69fb: add eax, edx
    *(bytes<0>*)<sym> = t359;

    // 0x1816f6a07: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t360;
    *(uint8_t*)0x7fff001fedc6 = t361;
    *(uint8_t*)0x7fff001fedc5 = t362;
    *(uint8_t*)0x7fff001fedc4 = t363;
    *(uint8_t*)0x7fff001fedc3 = t364;
    *(uint8_t*)0x7fff001fedc2 = t365;
    *(uint8_t*)0x7fff001fedc1 = t366;
    *(uint64_t*)0x7fff001fedc0 = v4552;

    // 0x1816f6a15: movdqu xmmword ptr [rax + rdi], xmm0
    *(uint8_t*)0x10f = 0x90;
    *(uint8_t*)0x10d = 0xb9;
    *(uint8_t*)0x10c = 0x48;
    *(uint8_t*)0x10b = 0x76;
    *(uint8_t*)0x10a = 0x54;
    *(uint8_t*)0x109 = 0x32;
    *(uint8_t*)0x108 = 0x10;
    *(uint8_t*)0x107 = 0xc2;
    *(uint8_t*)0x106 = 0xc7;
    *(uint8_t*)0x105 = 0x48;
    *(uint8_t*)0x104 = 0xc1;
    *(uint8_t*)0x103 = 0x8b;
    *(uint8_t*)0x102 = 0x48;
    *(uint8_t*)0x101 = 0x52;
    *(uint128_t*)0x100 = 0x9090b94876543210c2c748c18b485251;

    // 0x1816f6a5b: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v4647;

    // 0x1816f6a62: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4666;

    // 0x1816f6a7b: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4693;

    // 0x1816f6a7f: mov qword ptr [rax + rsi], rcx
    *(uint8_t*)0x7fff001ff02f = 0xfe;
    *(uint8_t*)0x7fff001ff02e = 0xdc;
    *(uint8_t*)0x7fff001ff02d = 0xba;
    *(uint8_t*)0x7fff001ff02c = 0x98;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v4614;

    // 0x1816f6a90: cmp r9, rax
    *(bytes<0>*)<sym> = 0x949db56154485a44;

    // 0x1816f6a97: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = 0x60;
    *(uint8_t*)0x7fff001fecde = 0x2c;
    *(uint8_t*)0x7fff001fecdd = 0xbe;
    *(uint8_t*)0x7fff001fecdc = 0x42;
    *(uint8_t*)0x7fff001fecdb = 0x9c;
    *(uint8_t*)0x7fff001fecda = 0x73;
    *(uint8_t*)0x7fff001fecd9 = 0xf2;
    *(uint64_t*)0x7fff001fecd8 = v4090;

    // 0x1816f6ab6: cmp rax, 0x48
    *(bytes<0>*)<sym> = 0x29c73f2de;

    // 0x1816f6b29: mov qword ptr [rbp - 0x250], rdx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v4930;

    // 0x1816f6b47: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4740;

    // 0x1816f6b5f: mov dword ptr [rdx + rcx], eax
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint32_t*)0x7fff001ff030 = 0x0;

    // 0x1816f6c59: mov qword ptr [rbp - 0x248], r9
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v5272;

    // 0x1816f6c75: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v5310;

    // 0x1816f6cbe: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v5397;

    // 0x1816f6d05: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816f6d0b: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5501;

    // 0x1816f6d1c: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5518;

    // 0x1816f6ddc: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5733;

    // 0x1816f6e39: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x1ba27eac22354481;

    // 0x1816f6e4a: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5857;

    // 0x1816f6e80: mov qword ptr [rbp - 0x240], r8
    *(uint8_t*)0x7fff001febf7 = 0x4e;
    *(uint8_t*)0x7fff001febf6 = 0x10;
    *(uint8_t*)0x7fff001febf5 = 0xf4;
    *(uint8_t*)0x7fff001febf4 = 0xdd;
    *(uint8_t*)0x7fff001febf3 = 0x48;
    *(uint8_t*)0x7fff001febf2 = 0x22;
    *(uint8_t*)0x7fff001febf1 = 0x4c;
    *(uint64_t*)0x7fff001febf0 = v5926;

    // 0x1816f6eae: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc50775773e56e8c4;

    // 0x1816f6f19: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1816f6f30: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6125;

    // 0x1816f6f4a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa84f85993e1d38f9;

    // 0x1816f6f53: mov qword ptr [rbp - 0x238], rdx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v6166;

    // 0x1816f6f93: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8e213326c486c9ce;

    // 0x1816f6f9a: mov byte ptr [rbp - 2], r13b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1816f6fe0: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x2fbaccc1646b2edd;

    // 0x1816f6fe7: mov dword ptr [rbp - 0x100], r10d
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint8_t*)0x7fff001fed30 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x1816f7090: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v6541;

    // 0x1816f70c2: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v6596;

    // 0x1816f70dc: cmp rbx, rcx
    *(bytes<0>*)<sym> = t367;

    // 0x1816f70e3: mov r10d, edi
    *(bytes<0>*)<sym> = t368;

    // 0x1816f70e6: mov dword ptr [rbp - 0xfc], edi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = t369;
    *(uint32_t*)0x7fff001fed34 = t368;

    // 0x1816f712c: cmp r13, rcx
    *(bytes<0>*)<sym> = t370;

    // 0x1816f7133: mov r10d, esi
    *(bytes<0>*)<sym> = t371;

    // 0x1816f7136: mov dword ptr [rbp - 0xf8], esi
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = t372;
    *(uint32_t*)0x7fff001fed38 = t371;

    // 0x1816f7175: cmp r13, rcx
    *(bytes<0>*)<sym> = t373;

    // 0x1816f7181: mov dword ptr [rbp - 0xf4], esi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = t374;
    *(uint32_t*)0x7fff001fed3c = t375;

    // 0x1816f718a: and ecx, esi
    *(bytes<0>*)<sym> = t376;

    // 0x1816f71f8: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0xb8;
    *(uint8_t*)0x7fff001fed96 = 0x65;
    *(uint8_t*)0x7fff001fed95 = 0xbb;
    *(uint8_t*)0x7fff001fed94 = 0xc;
    *(uint8_t*)0x7fff001fed93 = 0xb9;
    *(uint8_t*)0x7fff001fed92 = 0x69;
    *(uint8_t*)0x7fff001fed91 = 0xa7;
    *(uint64_t*)0x7fff001fed90 = v6973;

    // 0x1816f72b2: mov qword ptr [rbp - 0x230], r8
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v6971;

    // 0x1816f72bc: mov qword ptr [rbp - 0x228], rsi
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v7186;

    // 0x1816f72e7: mov qword ptr [rbp - 0x218], rdx
    *(uint8_t*)0x7fff001fec1f = 0x4f;
    *(uint8_t*)0x7fff001fec1e = 0x5c;
    *(uint8_t*)0x7fff001fec1d = 0x52;
    *(uint8_t*)0x7fff001fec1c = 0x5c;
    *(uint8_t*)0x7fff001fec1b = 0xd7;
    *(uint8_t*)0x7fff001fec1a = 0xb8;
    *(uint8_t*)0x7fff001fec19 = 0x9b;
    *(uint64_t*)0x7fff001fec18 = v7238;

    // 0x1816f7339: cmp r8d, r13d
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x1816f7363: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0xff800200;

    // 0x1816f736d: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x7ffe00;

    // 0x1816f73a1: mov qword ptr [rbp - 0x220], r15
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v7504;

    // 0x1816f73ed: mov qword ptr [rbp - 0x210], r14
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v7607;

    // 0x1816f73fb: mov qword ptr [rbp - 0x208], r13
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x7f;
    *(uint8_t*)0x7fff001fec2c = 0xff;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x1f;
    *(uint8_t*)0x7fff001fec29 = 0xf0;
    *(uint64_t*)0x7fff001fec28 = v7629;

    // 0x1816f741c: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v7659;

    // 0x1816f743a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x2;
    *(uint8_t*)0x7fff001fedf6 = 0x60;
    *(uint8_t*)0x7fff001fedf5 = 0xc8;
    *(uint8_t*)0x7fff001fedf4 = 0xf3;
    *(uint8_t*)0x7fff001fedf3 = 0x2e;
    *(uint8_t*)0x7fff001fedf2 = 0x93;
    *(uint8_t*)0x7fff001fedf1 = 0xe2;
    *(uint64_t*)0x7fff001fedf0 = v7689;

    // 0x1816f7458: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7719;

    // 0x1816f7476: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v7749;

    // 0x1816f7497: mov dword ptr [rbp - 0x80], eax
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x7;
    *(uint8_t*)0x7fff001fedb0 = 0xff;
    *(uint32_t*)0x7fff001fedb0 = 0x7ff;

    // 0x1816f74b6: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x1d;
    *(uint64_t*)0x7fff001fed98 = v7838;

    // 0x1816f74c5: mov dword ptr [rbp - 0xf0], eax
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint8_t*)0x7fff001fed40 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x1816f74e5: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x1d;
    *(uint64_t*)0x7fff001fecf8 = v7889;

    // 0x1816f754b: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v8019;

    // 0x1816f7577: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8073;

    // 0x1816f7596: cmp r13, rax
    *(bytes<0>*)<sym> = v8040;

    // 0x1816f75aa: cmp rax, rcx
    *(bytes<0>*)<sym> = v8124;

    // 0x1816f75f8: cmp rbx, r10
    *(bytes<0>*)<sym> = v8046;

    // 0x1816f761f: cmp r10, r11
    *(bytes<0>*)<sym> = v8294;

    // 0x1816f762d: cmp r8, rsi
    *(bytes<0>*)<sym> = v8360;

    // 0x1816f7633: cmp r13, r8
    *(bytes<0>*)<sym> = v8247;

    // 0x1816f7646: mov qword ptr [rbp - 0x200], r14
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v8455;

    // 0x1816f765f: mov qword ptr [rbp - 0x1d8], r14
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v8491;

    // 0x1816f7674: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v8518;

    // 0x1816f767b: mov qword ptr [rbp - 0x1e0], r11
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v8477;

    // 0x1816f7690: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v8551;

    // 0x1816f769b: mov qword ptr [rbp - 0x1e8], r14
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v8566;

    // 0x1816f76aa: mov qword ptr [rbp - 0x1f0], r11
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v8588;

    // 0x1816f76ed: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x7ff;

    // 0x1816f7715: mov qword ptr [rbp - 0x1c8], r9
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v8737;

    // 0x1816f7722: mov qword ptr [rbp - 0x1c0], r12
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v8757;

    // 0x1816f773d: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v8800;

    // 0x1816f775e: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v8835;

    // 0x1816f7769: mov dword ptr [rbp - 0x18], r8d
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1816f7775: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x3;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint64_t*)0x7fff001fed58 = v8868;

    // 0x1816f7791: mov qword ptr [rbp - 0x1a8], r10
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v8913;

    // 0x1816f77ab: mov qword ptr [rbp - 0x198], r15
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v8943;

    // 0x1816f77ca: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v8988;

    // 0x1816f77f2: mov qword ptr [rbp - 0x1b0], r13
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v9051;

    // 0x1816f780b: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v9084;

    // 0x1816f7815: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816f781b: mov dword ptr [rbp - 0xe0], r8d
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x1816f7824: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816f782c: mov dword ptr [rbp - 0xdc], eax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x1816f786d: mov dword ptr [rbp - 0x7c], eax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x1816f787b: add r14d, r13d
    *(bytes<0>*)<sym> = t353;

    // 0x1816f7889: add r14d, edi
    *(bytes<0>*)<sym> = t377;

    // 0x1816f789b: and ebx, r8d
    *(bytes<0>*)<sym> = t378;

    // 0x1816f78a0: and esi, r8d
    *(bytes<0>*)<sym> = t378;

    // 0x1816f78a9: and edx, edi
    *(bytes<0>*)<sym> = t379;

    // 0x1816f78ab: add edx, edx
    *(bytes<0>*)<sym> = t380;

    // 0x1816f78b1: lea r8d, [r14 + r9]
    *(bytes<0>*)<sym> = t381;

    // 0x1816f78b5: sub r8d, edx
    *(bytes<0>*)<sym> = t382;

    // 0x1816f78b8: and r8d, r15d
    *(bytes<0>*)<sym> = t383;

    // 0x1816f78bb: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t384;
    *(uint8_t*)0x7fff001fed06 = t385;
    *(uint8_t*)0x7fff001fed05 = t386;
    *(uint8_t*)0x7fff001fed04 = t387;
    *(uint8_t*)0x7fff001fed03 = t388;
    *(uint8_t*)0x7fff001fed02 = t389;
    *(uint8_t*)0x7fff001fed01 = t390;
    *(uint64_t*)0x7fff001fed00 = v9363;

    // 0x1816f78cc: mov dword ptr [rbp - 0xec], eax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x1816f78d2: add r13d, dword ptr [rbp - 0x170]
    *(bytes<0>*)<sym> = t312;

    // 0x1816f78dd: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x9c;
    *(uint8_t*)0x7fff001feddb = 0xf5;
    *(uint8_t*)0x7fff001fedda = 0xc2;
    *(uint8_t*)0x7fff001fedd9 = 0x4f;
    *(uint64_t*)0x7fff001fedd8 = v9413;

    // 0x1816f78e5: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x4;
    *(uint8_t*)0x7fff001fed0b = 0xc1;
    *(uint8_t*)0x7fff001fed0a = 0x91;
    *(uint8_t*)0x7fff001fed09 = 0xe6;
    *(uint64_t*)0x7fff001fed08 = v9431;

    // 0x1816f78ee: cmp dword ptr [rbp - 0x50], ebx
    *(bytes<0>*)<sym> = t391;

    // 0x1816f78f4: mov dword ptr [rbp - 0xe4], eax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = t392;
    *(uint32_t*)0x7fff001fed4c = t393;

    // 0x1816f78fd: and ebx, r15d
    *(bytes<0>*)<sym> = t394;

    // 0x1816f7902: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = t395;
    *(uint8_t*)0x7fff001fec7e = t396;
    *(uint8_t*)0x7fff001fec7d = t397;
    *(uint8_t*)0x7fff001fec7c = t398;
    *(uint8_t*)0x7fff001fec7b = t399;
    *(uint8_t*)0x7fff001fec7a = t400;
    *(uint8_t*)0x7fff001fec79 = t401;
    *(uint64_t*)0x7fff001fec78 = v9322;

    // 0x1816f7909: cmp esi, ebx
    *(bytes<0>*)<sym> = t402;

    // 0x1816f790e: mov dword ptr [rbp - 0xe8], eax
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = t403;
    *(uint32_t*)0x7fff001fed48 = t404;

    // 0x1816f7916: cmp r10d, esi
    *(bytes<0>*)<sym> = t405;

    // 0x1816f791c: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v9533;

    // 0x1816f7923: sub r14d, edx
    *(bytes<0>*)<sym> = t406;

    // 0x1816f7926: and r14d, r15d
    *(bytes<0>*)<sym> = t407;

    // 0x1816f7929: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t408;
    *(uint8_t*)0x7fff001fed6e = t409;
    *(uint8_t*)0x7fff001fed6d = t410;
    *(uint8_t*)0x7fff001fed6c = t411;
    *(uint8_t*)0x7fff001fed6b = t412;
    *(uint8_t*)0x7fff001fed6a = t413;
    *(uint8_t*)0x7fff001fed69 = t414;
    *(uint64_t*)0x7fff001fed68 = v9556;

    // 0x1816f7932: cmp r14d, r8d
    *(bytes<0>*)<sym> = t415;

    // 0x1816f7938: mov dword ptr [rbp - 0x90], eax
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = t416;
    *(uint32_t*)0x7fff001feda0 = t417;

    // 0x1816f7940: cmp r14d, ebx
    *(bytes<0>*)<sym> = t418;

    // 0x1816f7946: mov dword ptr [rbp - 0x50], eax
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = t419;

    // 0x1816f7955: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1816f7986: mov dword ptr [rbp - 0xd8], eax
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1816f79a0: mov dword ptr [rbp - 0x38], r8d
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1816f79a9: mov dword ptr [rbp - 0x44], eax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x1816f79b0: mov dword ptr [rbp - 0xd0], edi
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x1816f79b6: shr dword ptr [rbp - 0x84], 0xb
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x1816f79bd: shr dword ptr [rbp - 0x8c], 0xb
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x1816f79c4: shr dword ptr [rbp - 0x88], 0xb
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1816f79f3: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816f79f9: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede8 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1816f7a1f: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816f7a49: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816f7ad1: cmp qword ptr [rbp - 0x1f8], r12
    *(bytes<0>*)<sym> = v8551;

    // 0x1816f7adb: cmp rdx, r12
    *(bytes<0>*)<sym> = v10078;

    // 0x1816f7b41: cmp r8d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816f7b48: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816f7b4f: cmp dword ptr [rbp - 0x7c], r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816f7b74: shr edx, 0x16
    *(bytes<0>*)<sym> = t420;

    // 0x1816f7b77: mov r15d, dword ptr [rbp - 0xe4]
    *(bytes<0>*)<sym> = t393;

    // 0x1816f7b7e: add r13d, r15d
    *(bytes<0>*)<sym> = t421;

    // 0x1816f7b88: lea esi, [rax + r13]
    *(bytes<0>*)<sym> = t422;

    // 0x1816f7b8c: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t423;
    *(uint8_t*)0x7fff001fee0e = t424;
    *(uint8_t*)0x7fff001fee0d = t425;
    *(uint8_t*)0x7fff001fee0c = t426;
    *(uint8_t*)0x7fff001fee0b = t427;
    *(uint8_t*)0x7fff001fee0a = t428;
    *(uint8_t*)0x7fff001fee09 = t429;
    *(uint64_t*)0x7fff001fee08 = v10387;

    // 0x1816f7b94: lea r8d, [rdx + r10*2]
    *(bytes<0>*)<sym> = t430;

    // 0x1816f7b98: and r8d, ecx
    *(bytes<0>*)<sym> = t431;

    // 0x1816f7b9e: add r13d, dword ptr [rbp - 0x128]
    *(bytes<0>*)<sym> = t432;

    // 0x1816f7ba5: mov r12d, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t404;

    // 0x1816f7bac: add r13d, r12d
    *(bytes<0>*)<sym> = t433;

    // 0x1816f7baf: add r13d, eax
    *(bytes<0>*)<sym> = t434;

    // 0x1816f7bb6: lea ecx, [rax + r13]
    *(bytes<0>*)<sym> = t435;

    // 0x1816f7bba: add ecx, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t436;

    // 0x1816f7bc2: sub ecx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t437;

    // 0x1816f7bc5: sub ecx, r8d
    *(bytes<0>*)<sym> = t438;

    // 0x1816f7bce: add qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t439;
    *(uint8_t*)0x7fff001fed06 = t440;
    *(uint8_t*)0x7fff001fed05 = t441;
    *(uint8_t*)0x7fff001fed04 = t442;
    *(uint8_t*)0x7fff001fed03 = t443;
    *(uint8_t*)0x7fff001fed02 = t444;
    *(uint8_t*)0x7fff001fed01 = t445;
    *(uint64_t*)0x7fff001fed00 = t165;

    // 0x1816f7be3: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t446;
    *(uint8_t*)0x7fff001fee16 = t447;
    *(uint8_t*)0x7fff001fee15 = t448;
    *(uint8_t*)0x7fff001fee14 = t449;
    *(uint8_t*)0x7fff001fee13 = t347;
    *(uint8_t*)0x7fff001fee12 = t348;
    *(uint8_t*)0x7fff001fee11 = t349;
    *(uint64_t*)0x7fff001fee10 = v10520;

    // 0x1816f7bfb: and r9d, eax
    *(bytes<0>*)<sym> = t450;

    // 0x1816f7bfe: and r10d, eax
    *(bytes<0>*)<sym> = t451;

    // 0x1816f7c01: and esi, eax
    *(bytes<0>*)<sym> = t452;

    // 0x1816f7c03: mov dword ptr [rbp - 0x30], esi
    *(uint8_t*)0x7fff001fee03 = t453;
    *(uint8_t*)0x7fff001fee02 = t454;
    *(uint8_t*)0x7fff001fee01 = t455;
    *(uint32_t*)0x7fff001fee00 = v10575;

    // 0x1816f7c06: shr qword ptr [rbp - 0x68], 0x2e
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1;
    *(uint8_t*)0x7fff001fedc9 = 0x39;
    *(uint64_t*)0x7fff001fedc8 = 0x139eb;

    // 0x1816f7c12: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x9;
    *(uint64_t*)0x7fff001fee20 = v10608;

    // 0x1816f7c18: cmp dword ptr [rbp - 0xec], r9d
    *(bytes<0>*)<sym> = t456;

    // 0x1816f7c29: add r9d, r15d
    *(bytes<0>*)<sym> = t457;

    // 0x1816f7c2f: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = t458;

    // 0x1816f7c3a: and r14d, r15d
    *(bytes<0>*)<sym> = t459;

    // 0x1816f7c3d: or r14d, ecx
    *(bytes<0>*)<sym> = t460;

    // 0x1816f7c43: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10686;

    // 0x1816f7c49: test dword ptr [rbp - 0x28], 0x7fffff
    *(bytes<0>*)<sym> = t461;

    // 0x1816f7c53: and ecx, dword ptr [rbp - 0x118]
    *(bytes<0>*)<sym> = t462;

    // 0x1816f7c5c: cmp r11d, r10d
    *(bytes<0>*)<sym> = t463;

    // 0x1816f7c63: or r15d, ecx
    *(bytes<0>*)<sym> = t464;

    // 0x1816f7c6d: add esi, r12d
    *(bytes<0>*)<sym> = t465;

    // 0x1816f7c72: test esi, 0x7fffff
    *(bytes<0>*)<sym> = t466;

    // 0x1816f7c7b: and ecx, r12d
    *(bytes<0>*)<sym> = t467;

    // 0x1816f7c82: and r12d, eax
    *(bytes<0>*)<sym> = t468;

    // 0x1816f7c88: cmp r10d, r12d
    *(bytes<0>*)<sym> = t469;

    // 0x1816f7c8f: or r9d, ecx
    *(bytes<0>*)<sym> = t470;

    // 0x1816f7c92: add r14d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t471;

    // 0x1816f7c9e: shr r10d, 0x16
    *(bytes<0>*)<sym> = t472;

    // 0x1816f7ca5: add edx, r15d
    *(bytes<0>*)<sym> = t473;

    // 0x1816f7ca8: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t474;
    *(uint8_t*)0x7fff001fee16 = t475;
    *(uint8_t*)0x7fff001fee15 = t476;
    *(uint8_t*)0x7fff001fee14 = t477;
    *(uint8_t*)0x7fff001fee13 = t478;
    *(uint8_t*)0x7fff001fee12 = t479;
    *(uint8_t*)0x7fff001fee11 = t480;
    *(uint64_t*)0x7fff001fee10 = v10858;

    // 0x1816f7cac: lea r10d, [r10 + rdx*2]
    *(bytes<0>*)<sym> = t481;

    // 0x1816f7cb0: and r10d, ecx
    *(bytes<0>*)<sym> = t482;

    // 0x1816f7cb7: mov r11d, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t417;

    // 0x1816f7cbe: add esi, r11d
    *(bytes<0>*)<sym> = t483;

    // 0x1816f7cc3: test esi, 0x7fffff
    *(bytes<0>*)<sym> = t484;

    // 0x1816f7ccc: and ecx, r11d
    *(bytes<0>*)<sym> = t485;

    // 0x1816f7ccf: mov esi, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t419;

    // 0x1816f7cd2: add r8d, esi
    *(bytes<0>*)<sym> = t486;

    // 0x1816f7cd5: sub r13d, r8d
    *(bytes<0>*)<sym> = t487;

    // 0x1816f7cdb: neg r8d
    *(bytes<0>*)<sym> = t488;

    // 0x1816f7cde: and eax, r13d
    *(bytes<0>*)<sym> = t489;

    // 0x1816f7ce4: cmp eax, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t490;

    // 0x1816f7ceb: or r11d, ecx
    *(bytes<0>*)<sym> = t491;

    // 0x1816f7cf0: cmp eax, r12d
    *(bytes<0>*)<sym> = t492;

    // 0x1816f7d13: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0xb8;
    *(uint8_t*)0x7fff001fee46 = 0x65;
    *(uint8_t*)0x7fff001fee45 = 0xbb;
    *(uint8_t*)0x7fff001fee44 = 0xc;
    *(uint8_t*)0x7fff001fee43 = 0xb9;
    *(uint8_t*)0x7fff001fee42 = 0x69;
    *(uint8_t*)0x7fff001fee41 = 0xa7;
    *(uint64_t*)0x7fff001fee40 = v11020;

    // 0x1816f7d1e: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = 0x4f;
    *(uint8_t*)0x7fff001fee7e = 0x5c;
    *(uint8_t*)0x7fff001fee7d = 0x52;
    *(uint8_t*)0x7fff001fee7c = 0x5c;
    *(uint8_t*)0x7fff001fee7b = 0xd7;
    *(uint8_t*)0x7fff001fee7a = 0xb8;
    *(uint8_t*)0x7fff001fee79 = 0x9b;
    *(uint64_t*)0x7fff001fee78 = v11033;

    // 0x1816f7d2a: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x7f;
    *(uint8_t*)0x7fff001feebc = 0xff;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x1f;
    *(uint8_t*)0x7fff001feeb9 = 0xf0;
    *(uint64_t*)0x7fff001feeb8 = v11046;

    // 0x1816f7d34: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = t493;

    // 0x1816f7d3e: and ecx, esi
    *(bytes<0>*)<sym> = t494;

    // 0x1816f7d40: or ecx, edx
    *(bytes<0>*)<sym> = t495;

    // 0x1816f7d4d: add eax, r14d
    *(bytes<0>*)<sym> = t496;

    // 0x1816f7d53: add eax, r15d
    *(bytes<0>*)<sym> = t497;

    // 0x1816f7d56: add eax, r9d
    *(bytes<0>*)<sym> = t498;

    // 0x1816f7d59: sub eax, r10d
    *(bytes<0>*)<sym> = t499;

    // 0x1816f7d5c: add eax, r11d
    *(bytes<0>*)<sym> = t500;

    // 0x1816f7d7a: sub eax, ecx
    *(bytes<0>*)<sym> = t501;

    // 0x1816f7dba: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t502;
    *(uint8_t*)0x7fff001feec6 = t503;
    *(uint8_t*)0x7fff001feec5 = t504;
    *(uint8_t*)0x7fff001feec4 = t505;
    *(uint8_t*)0x7fff001feec3 = t506;
    *(uint8_t*)0x7fff001feec2 = t507;
    *(uint8_t*)0x7fff001feec1 = t508;
    *(uint64_t*)0x7fff001feec0 = v11241;

    // 0x1816f7dfc: mov qword ptr [r12 + 0x120], rbx
    *(uint8_t*)0x7fff001fef67 = t509;
    *(uint8_t*)0x7fff001fef66 = t510;
    *(uint8_t*)0x7fff001fef65 = t511;
    *(uint8_t*)0x7fff001fef64 = t512;
    *(uint8_t*)0x7fff001fef63 = t513;
    *(uint8_t*)0x7fff001fef62 = t514;
    *(uint8_t*)0x7fff001fef61 = t515;
    *(uint64_t*)0x7fff001fef60 = v11315;

    // 0x1816f7e12: add r9d, r8d
    *(bytes<0>*)<sym> = t516;

    // 0x1816f7e15: add r9d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t517;

    // 0x1816f7e19: sub r9d, r10d
    *(bytes<0>*)<sym> = t518;

    // 0x1816f7e1c: sub r9d, ecx
    *(bytes<0>*)<sym> = t519;

    // 0x1816f7e63: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t520;
    *(uint8_t*)0x7fff001fefb6 = t521;
    *(uint8_t*)0x7fff001fefb5 = t522;
    *(uint8_t*)0x7fff001fefb4 = t523;
    *(uint8_t*)0x7fff001fefb3 = t524;
    *(uint8_t*)0x7fff001fefb2 = t525;
    *(uint8_t*)0x7fff001fefb1 = t526;
    *(uint64_t*)0x7fff001fefb0 = v11476;

    // 0x1816f7ec1: mov r14d, dword ptr [rbp - 0xf4]
    *(bytes<0>*)<sym> = t375;

    // 0x1816f7ecb: mov edx, dword ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = t371;

    // 0x1816f7efe: mov qword ptr [r12 + 0x188], rcx
    *(uint64_t*)0x7fff001fefc8 = v11656;

    // 0x1816f7f06: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0xc2;
    *(uint8_t*)0x7fff001fefc6 = 0xc7;
    *(uint8_t*)0x7fff001fefc5 = 0x48;
    *(uint8_t*)0x7fff001fefc4 = 0xc1;
    *(uint8_t*)0x7fff001fefc3 = 0x8b;
    *(uint8_t*)0x7fff001fefc2 = 0x48;
    *(uint8_t*)0x7fff001fefc1 = 0x52;
    *(uint64_t*)0x7fff001fefc0 = v11646;

    // 0x1816f7f37: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v11710;

    // 0x1803b8e47: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x8e;
    *(uint64_t*)0x7fff001fee38 = 0x1803b8e4c;

    // 0x1803b8e54: call 0x180172172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x8e;
    *(uint64_t*)0x7fff001feff8 = 0x1803b8e59;

    // 0x180172172: push rbp
    *(uint8_t*)0x7fff001feff7 = t527;
    *(uint8_t*)0x7fff001feff6 = t528;
    *(uint8_t*)0x7fff001feff5 = t529;
    *(uint8_t*)0x7fff001feff4 = t530;
    *(uint8_t*)0x7fff001feff3 = t531;
    *(uint8_t*)0x7fff001feff2 = t532;
    *(uint8_t*)0x7fff001feff1 = t533;
    *(uint64_t*)0x7fff001feff0 = v11960;

    // 0x1801721c3: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x1;
    *(uint8_t*)0x7fff001fefcb = 0x80;
    *(uint8_t*)0x7fff001fefca = 0x31;
    *(uint8_t*)0x7fff001fefc9 = 0xff;
    *(uint64_t*)0x7fff001fefc8 = v12065;

    // 0x1801721df: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x80;
    *(uint8_t*)0x7fff001fefd2 = 0x17;
    *(uint8_t*)0x7fff001fefd1 = 0x22;
    *(uint64_t*)0x7fff001fefd0 = v12092;

    // 0x1801721fe: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fefdf = 0x6e;
    *(uint8_t*)0x7fff001fefde = 0x8f;
    *(uint8_t*)0x7fff001fefdd = 0xbe;
    *(uint8_t*)0x7fff001fefdc = 0xbe;
    *(uint8_t*)0x7fff001fefdb = 0xb5;
    *(uint8_t*)0x7fff001fefda = 0x18;
    *(uint8_t*)0x7fff001fefd9 = 0x7a;
    *(uint64_t*)0x7fff001fefd8 = v12119;

    // 0x180172206: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x80;
    *(uint8_t*)0x7fff001fefe2 = 0x31;
    *(uint8_t*)0x7fff001fefe1 = 0xff;
    *(uint64_t*)0x7fff001fefe0 = v12137;

    // 0x18017220a: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x7f;
    *(uint8_t*)0x7fff001fefec = 0xff;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x1f;
    *(uint8_t*)0x7fff001fefe9 = 0xf0;
    *(uint64_t*)0x7fff001fefe8 = v12004;

    // 0x180172224: call rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x17;
    *(uint8_t*)0x7fff001fef99 = 0x22;
    *(uint64_t*)0x7fff001fef98 = 0x180172226;

    // 0x100: push rcx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x7f;
    *(uint8_t*)0x7fff001fef94 = 0xff;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x1f;
    *(uint8_t*)0x7fff001fef91 = 0xf0;
    *(uint64_t*)0x7fff001fef90 = v12287;

    // 0x101: push rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x80;
    *(uint8_t*)0x7fff001fef8a = 0x31;
    *(uint8_t*)0x7fff001fef89 = 0xff;
    *(uint64_t*)0x7fff001fef88 = v12285;
```
