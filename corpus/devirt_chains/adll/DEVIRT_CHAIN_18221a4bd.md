# Devirtualized pseudocode — chain adll_18221a4bd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221a4bd` |
| seed | `0xdcb88609631136ad` |
| insns_emulated | `1075` |
| expected_insns | `984` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 960 |
| raw mem_writes | 1172 |
| stmts after lifting | 2132 |
| constant-only writes before fold | 1216 |
| constant-only writes after fold  | 1216 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 617 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x18edcc8ba3549c98
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2824 - v2818)
    t2 = (v3019 + v2059)
    t3 = (v3592 - v3594)
    t4 = (v3803 - v3810)
    t5 = (v3820 + v3812)
    t6 = (v4132 - v4130)
    t7 = (v4134 - v4161)
    t8 = (v4176 + v4168)
    t9 = (v4212 - v4188)
   t10 = (v4228 + v4220)
   t11 = (v4178 - v4188)
   t12 = (v4161 + v4130)
   t13 = (v4246 + v4188)
   t14 = (v4238 - v4262)
   t15 = (v4254 + v4262)
   t16 = concat(extract<63:8>(v4220), 0x0)
   t17 = concat(extract<63:8>(v4220), 0x1)
   t18 = (v4537 + v3037)
   t19 = (v4533 + v4539)
   t20 = (v5339 ^ v5335)
   t21 = (v5341 * v5335)
   t22 = (v5352 >> 0x3c)
   t23 = (v5361 >> 0x20)
   t24 = (v5363 >> (zext<64>(extract<7:0>(v5354)) & 0x3f))
   t25 = (v5370 ^ v5348)
   t26 = (v5389 * v5335)
   t27 = (v5402 ^ v5400)
   t28 = (v5406 * v5400)
   t29 = (v5417 >> 0x3c)
   t30 = (v5426 >> 0x20)
   t31 = (v5428 >> (zext<64>(extract<7:0>(v5419)) & 0x3f))
   t32 = (v5435 ^ v5413)
   t33 = (v5442 * v5400)
   t34 = (v5396 ^ v5449)
   t35 = (v5462 ^ v5460)
   t36 = (v5464 * v5460)
   t37 = (v5475 >> 0x3c)
   t38 = (v5484 >> 0x20)
   t39 = (v5486 >> (zext<64>(extract<7:0>(v5477)) & 0x3f))
   t40 = (v5500 ^ v5453)
   t41 = (v5493 ^ v5471)
   t42 = (v5509 * v5460)
   t43 = (v5516 ^ v5449)
   t44 = (v5527 ^ v5520)
   t45 = (v5529 | v5502)
   t46 = concat(extract<63:8>(v5574), ((v5579 == 1) ? 0x1 : 0x0))
   t47 = concat(extract<63:8>(v5574), (((v5579 == 1) ? 0x1 : 0x0) & 0x1))
   t48 = (v5594 ^ v5590)
   t49 = (v5596 * v5590)
   t50 = (v5607 >> 0x3c)
   t51 = (v5616 >> 0x20)
   t52 = (v5618 >> (zext<64>(extract<7:0>(v5609)) & 0x3f))
   t53 = (v5625 ^ v5603)
   t54 = (v5632 * v5590)
   t55 = (v5639 ^ v5449)
   t56 = concat(0x0, ((v5658 == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v5665)
   t58 = zext<?>(v5668)
   t59 = (v5678 ^ v5676)
   t60 = (v5680 * v5676)
   t61 = (v5691 >> 0x3c)
   t62 = (v5700 >> 0x20)
   t63 = (v5702 >> (zext<64>(extract<7:0>(v5693)) & 0x3f))
   t64 = (v5709 ^ v5687)
   t65 = (v5716 * v5676)
   t66 = (v5723 ^ v5449)
   t67 = (v5727 - v5381)
   t68 = (v5734 - v5570)
   t69 = (v5750 + v5742)
   t70 = (v5764 ^ v5760)
   t71 = (v5766 * v5760)
   t72 = (v5777 >> 0x3c)
   t73 = (v5786 >> 0x20)
   t74 = (v5788 >> (zext<64>(extract<7:0>(v5779)) & 0x3f))
   t75 = (v5795 ^ v5773)
   t76 = (v5592 ^ v5809)
   t77 = (v5811 * v5809)
   t78 = (v5822 >> 0x3c)
   t79 = (v5831 >> 0x20)
   t80 = (v5833 >> (zext<64>(extract<7:0>(v5824)) & 0x3f))
   t81 = (v5802 * v5760)
   t82 = (v5840 ^ v5818)
   t83 = (v5851 * v5809)
   t84 = (v5858 ^ v5847)
   t85 = (v5871 ^ v5869)
   t86 = (v5873 * v5869)
   t87 = (v5884 >> 0x3c)
   t88 = (v5893 >> 0x20)
   t89 = (v5895 >> (zext<64>(extract<7:0>(v5886)) & 0x3f))
   t90 = (v5909 ^ v5862)
   t91 = (v5902 ^ v5880)
   t92 = (v5918 * v5869)
   t93 = (v5925 ^ v5847)
   t94 = (v5936 ^ v5929)
   t95 = (v5752 * v5669)
   t96 = (v5570 + v5945)
   t97 = (v5971 + v5381)
   t98 = (v5981 - v5973)
   t99 = (v5938 | v5911)
  t100 = concat(0x0, ((v6013 == 1) ? 0x1 : 0x0))
  t101 = (v6026 ^ v6024)
  t102 = (v6028 * v6024)
  t103 = (v6039 >> 0x3c)
  t104 = (v6048 >> 0x20)
  t105 = (v6050 >> (zext<64>(extract<7:0>(v6041)) & 0x3f))
  t106 = (v6057 ^ v6035)
  t107 = (v6064 * v6024)
  t108 = (v6071 ^ v5847)
  t109 = concat(0x0, ((v6090 == 1) ? 0x1 : 0x0))
  t110 = (v5762 ^ v6107)
  t111 = (v6109 * v6107)
  t112 = (v6120 >> 0x3c)
  t113 = (v6129 >> 0x20)
  t114 = (v6131 >> (zext<64>(extract<7:0>(v6122)) & 0x3f))
  t115 = (v6138 ^ v6116)
  t116 = (v6145 * v6107)
  t117 = (v6152 ^ v5847)
  t118 = (v6156 - v5381)
  t119 = (v6163 - v5570)
  t120 = (v6171 - v5945)
  t121 = (v6195 + v6187)
  t122 = (v5973 + v2792)
  t123 = (v6221 + v6213)
  t124 = (v6269 - v6267)
  t125 = (v6271 - v6260)
  t126 = (v6289 + v6287)
  t127 = (v6362 + v6356)
  t128 = (v6389 - v6387)
  t129 = (v6399 | v5557)
  t130 = (v6517 | v6401)
  t131 = (v6524 * v6391)
  t132 = (v6544 - v6267)
  t133 = (v6267 - v6387)
  t134 = (v6564 + v6537)
  t135 = (v6572 - v6531)
  t136 = (v6588 + v6580)
  t137 = (v6387 + v6604)
  t138 = -(v6604)
  t139 = (v6662 - v6655)
  t140 = (v6672 + v6664)
  t141 = (v6682 + v6686)
  t142 = (v6686 - v6749)
  t143 = (v6715 - v6749)
  t144 = -(v6789)
  t145 = (v6797 * v6805)
  t146 = (v6811 - v6807)
  t147 = (v6843 - v6827)
  t148 = (v6835 + v6827)
  t149 = (v6906 - v6908)
  t150 = (v6910 + v6918)
  t151 = -(v6908)
  t152 = (v6942 + v6918)
  t153 = (v6310 - v6908)
  t154 = (v6970 - v6966)
  t155 = (v6920 - v6978)
  t156 = (v7002 - v6978)
  t157 = (v7012 * v6805)
  t158 = (v7024 - v7020)
  t159 = (v7042 + v7032)
  t160 = (v7052 + v6978)
  t161 = (v7062 - v7040)
  t162 = (v7070 + v7040)
  t163 = (v7167 - v7169)
  t164 = (v7185 - v7183)
  t165 = (v7207 - v7199)
  t166 = (v7209 - v7169)
  t167 = (v7171 - v7199)
  t168 = -(v7239)
  t169 = (v7247 * v6805)
  t170 = (v7259 - v7255)
  t171 = (v7195 + v7183)
  t172 = (v7225 - v7275)
  t173 = (v7283 + v7275)
  t174 = (v7407 * v6805)
  t175 = (v7487 * v5669)
  t176 = (v7477 - v7495)
  t177 = (v7507 + v7499)
  t178 = (v7529 + v7521)
  t179 = -(v7415)
  t180 = (v7731 + v7495)
  t181 = (v7763 + v7755)
  t182 = (v7765 + v6235)
  t183 = (v7925 * v7923)
  t184 = (v7931 >> 0x20)
  t185 = (v7940 >> 0x3c)
  t186 = (v7933 >> (zext<64>(extract<7:0>(v7942)) & 0x3f))
  t187 = (v7949 ^ v7927)
  t188 = (v7956 * v7923)
  t189 = (v7963 ^ v7815)
  t190 = (v7974 * v7967)
  t191 = (v7980 ^ v7976)
  t192 = (v7967 * v7997)
  t193 = (v8003 ^ v7999)
  t194 = (v8022 * v7921)
  t195 = extract<127:64>((zext<?>(v8022) * zext<?>(v7921)))
  t196 = extract<63:0>(bvudiv(concat(v8025, v8024), zext<?>(v7825)))
  t197 = extract<63:0>(bvurem(concat(v8025, v8024), zext<?>(v7825)))
  t198 = extract<63:56>(v2056)
  t199 = extract<55:48>(v2056)
  t200 = extract<47:40>(v2056)
  t201 = extract<39:32>(v2056)
  t202 = extract<31:24>(v2056)
  t203 = extract<23:16>(v2056)
  t204 = extract<15:8>(v2056)
  t205 = extract<63:56>(v2055)
  t206 = extract<55:48>(v2055)
  t207 = extract<47:40>(v2055)
  t208 = extract<39:32>(v2055)
  t209 = extract<31:24>(v2055)
  t210 = extract<23:16>(v2055)
  t211 = extract<15:8>(v2055)
  t212 = extract<63:56>(v2049)
  t213 = extract<55:48>(v2049)
  t214 = extract<47:40>(v2049)
  t215 = extract<39:32>(v2049)
  t216 = extract<31:24>(v2049)
  t217 = extract<23:16>(v2049)
  t218 = extract<15:8>(v2049)
  t219 = extract<63:56>(v2053)
  t220 = extract<55:48>(v2053)
  t221 = extract<47:40>(v2053)
  t222 = extract<39:32>(v2053)
  t223 = extract<31:24>(v2053)
  t224 = extract<23:16>(v2053)
  t225 = extract<15:8>(v2053)
  t226 = extract<63:56>(v2054)
  t227 = extract<55:48>(v2054)
  t228 = extract<47:40>(v2054)
  t229 = extract<39:32>(v2054)
  t230 = extract<31:24>(v2054)
  t231 = extract<23:16>(v2054)
  t232 = extract<15:8>(v2054)
  t233 = extract<63:56>(v2050)
  t234 = extract<55:48>(v2050)
  t235 = extract<47:40>(v2050)
  t236 = extract<39:32>(v2050)
  t237 = extract<31:24>(v2050)
  t238 = extract<23:16>(v2050)
  t239 = extract<15:8>(v2050)
  t240 = extract<63:56>(v2059)
  t241 = extract<55:48>(v2059)
  t242 = extract<47:40>(v2059)
  t243 = extract<39:32>(v2059)
  t244 = extract<31:24>(v2059)
  t245 = extract<23:16>(v2059)
  t246 = extract<15:8>(v2059)
  t247 = extract<63:56>(v2058)
  t248 = extract<55:48>(v2058)
  t249 = extract<47:40>(v2058)
  t250 = extract<39:32>(v2058)
  t251 = extract<31:24>(v2058)
  t252 = extract<23:16>(v2058)
  t253 = extract<15:8>(v2058)
  t254 = extract<63:56>(v2057)
  t255 = extract<55:48>(v2057)
  t256 = extract<47:40>(v2057)
  t257 = extract<39:32>(v2057)
  t258 = extract<31:24>(v2057)
  t259 = extract<23:16>(v2057)
  t260 = extract<15:8>(v2057)
  t261 = extract<63:56>(v2048)
  t262 = extract<55:48>(v2048)
  t263 = extract<47:40>(v2048)
  t264 = extract<39:32>(v2048)
  t265 = extract<31:24>(v2048)
  t266 = extract<23:16>(v2048)
  t267 = extract<15:8>(v2048)
  t268 = extract<63:56>(v2051)
  t269 = extract<55:48>(v2051)
  t270 = extract<47:40>(v2051)
  t271 = extract<39:32>(v2051)
  t272 = extract<31:24>(v2051)
  t273 = extract<23:16>(v2051)
  t274 = extract<15:8>(v2051)
  t275 = extract<63:56>(v2805)
  t276 = extract<55:48>(v2805)
  t277 = extract<47:40>(v2805)
  t278 = extract<39:32>(v2805)
  t279 = extract<31:24>(v2805)
  t280 = extract<23:16>(v2805)
  t281 = extract<15:8>(v2805)
  t282 = extract<63:56>(v2818)
  t283 = extract<55:48>(v2818)
  t284 = extract<47:40>(v2818)
  t285 = extract<39:32>(v2818)
  t286 = extract<31:24>(v2818)
  t287 = extract<23:16>(v2818)
  t288 = extract<15:8>(v2818)
  t289 = extract<63:56>(v3037)
  t290 = extract<55:48>(v3037)
  t291 = extract<47:40>(v3037)
  t292 = extract<39:32>(v3037)
  t293 = extract<31:24>(v3037)
  t294 = extract<23:16>(v3037)
  t295 = extract<15:8>(v3037)
  t296 = extract<63:56>(v3069)
  t297 = extract<55:48>(v3069)
  t298 = extract<47:40>(v3069)
  t299 = extract<39:32>(v3069)
  t300 = extract<31:24>(v3069)
  t301 = extract<23:16>(v3069)
  t302 = extract<15:8>(v3069)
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
  t338 = extract<63:56>(v3160)
  t339 = extract<55:48>(v3160)
  t340 = extract<47:40>(v3160)
  t341 = extract<39:32>(v3160)
  t342 = extract<31:24>(v3160)
  t343 = extract<23:16>(v3160)
  t344 = extract<15:8>(v3160)
  t345 = extract<63:56>(v3173)
  t346 = extract<55:48>(v3173)
  t347 = extract<47:40>(v3173)
  t348 = extract<39:32>(v3173)
  t349 = extract<31:24>(v3173)
  t350 = extract<23:16>(v3173)
  t351 = extract<15:8>(v3173)
  t352 = extract<63:56>(v3822)
  t353 = extract<55:48>(v3822)
  t354 = extract<47:40>(v3822)
  t355 = extract<39:32>(v3822)
  t356 = extract<31:24>(v3822)
  t357 = extract<23:16>(v3822)
  t358 = extract<15:8>(v3822)
  t359 = extract<63:56>(v4286)
  t360 = extract<55:48>(v4286)
  t361 = extract<47:40>(v4286)
  t362 = extract<39:32>(v4286)
  t363 = extract<31:24>(v4286)
  t364 = extract<23:16>(v4286)
  t365 = extract<15:8>(v4286)
  t366 = extract<63:56>(v4539)
  t367 = extract<55:48>(v4539)
  t368 = extract<47:40>(v4539)
  t369 = extract<39:32>(v4539)
  t370 = extract<31:24>(v4539)
  t371 = extract<23:16>(v4539)
  t372 = extract<15:8>(v4539)
  t373 = extract<63:56>(v4558)
  t374 = extract<55:48>(v4558)
  t375 = extract<47:40>(v4558)
  t376 = extract<39:32>(v4558)
  t377 = extract<31:24>(v4558)
  t378 = extract<23:16>(v4558)
  t379 = extract<15:8>(v4558)
  t380 = (v5643 - v5650)
  t381 = (((v5579 == 1) ? 0x1 : 0x0) & 0x1)
  t382 = zext<?>(v5664)
  t383 = (extract<31:0>(v5662) & v5665)
  t384 = extract<63:56>(v5669)
  t385 = extract<55:48>(v5669)
  t386 = extract<47:40>(v5669)
  t387 = extract<39:32>(v5669)
  t388 = extract<31:24>(v5668)
  t389 = extract<23:16>(v5668)
  t390 = extract<15:8>(v5668)
  t391 = (v6075 - v6082)
  t392 = extract<63:56>(v6235)
  t393 = extract<55:48>(v6235)
  t394 = extract<47:40>(v6235)
  t395 = extract<39:32>(v6235)
  t396 = extract<31:24>(v6235)
  t397 = extract<23:16>(v6235)
  t398 = extract<15:8>(v6235)
  t399 = extract<63:56>(v6401)
  t400 = extract<55:48>(v6401)
  t401 = extract<47:40>(v6401)
  t402 = extract<39:32>(v6401)
  t403 = extract<31:24>(v6401)
  t404 = extract<23:16>(v6401)
  t405 = extract<15:8>(v6401)
  t406 = extract<63:56>(v6243)
  t407 = extract<55:48>(v6243)
  t408 = extract<47:40>(v6243)
  t409 = extract<39:32>(v6243)
  t410 = extract<31:24>(v6243)
  t411 = extract<23:16>(v6243)
  t412 = extract<15:8>(v6243)
  t413 = extract<63:56>(v6370)
  t414 = extract<55:48>(v6370)
  t415 = extract<47:40>(v6370)
  t416 = extract<39:32>(v6370)
  t417 = extract<31:24>(v6370)
  t418 = extract<23:16>(v6370)
  t419 = extract<15:8>(v6370)
  t420 = extract<63:56>(v6632)
  t421 = extract<55:48>(v6632)
  t422 = extract<47:40>(v6632)
  t423 = extract<39:32>(v6632)
  t424 = extract<31:24>(v6632)
  t425 = extract<23:16>(v6632)
  t426 = extract<15:8>(v6632)
  t427 = extract<63:56>(v6694)
  t428 = extract<55:48>(v6694)
  t429 = extract<47:40>(v6694)
  t430 = extract<39:32>(v6694)
  t431 = extract<31:24>(v6694)
  t432 = extract<23:16>(v6694)
  t433 = extract<15:8>(v6694)
  t434 = extract<63:56>(v6887)
  t435 = extract<55:48>(v6887)
  t436 = extract<47:40>(v6887)
  t437 = extract<39:32>(v6887)
  t438 = extract<31:24>(v6887)
  t439 = extract<23:16>(v6887)
  t440 = extract<15:8>(v6887)
  t441 = extract<63:56>(v7118)
  t442 = extract<55:48>(v7118)
  t443 = extract<47:40>(v7118)
  t444 = extract<39:32>(v7118)
  t445 = extract<31:24>(v7118)
  t446 = extract<23:16>(v7118)
  t447 = extract<15:8>(v7118)
  t448 = extract<63:56>(v7333)
  t449 = extract<55:48>(v7333)
  t450 = extract<47:40>(v7333)
  t451 = extract<39:32>(v7333)
  t452 = extract<31:24>(v7333)
  t453 = extract<23:16>(v7333)
  t454 = extract<15:8>(v7333)
  t455 = extract<63:56>(v7586)
  t456 = extract<55:48>(v7586)
  t457 = extract<47:40>(v7586)
  t458 = extract<39:32>(v7586)
  t459 = extract<31:24>(v7586)
  t460 = extract<23:16>(v7586)
  t461 = extract<15:8>(v7586)
  t462 = extract<63:56>(v7851)
  t463 = extract<55:48>(v7851)
  t464 = extract<47:40>(v7851)
  t465 = extract<39:32>(v7851)
  t466 = extract<31:24>(v7851)
  t467 = extract<23:16>(v7851)
  t468 = extract<15:8>(v7851)
  t469 = extract<63:56>(v7841)
  t470 = extract<55:48>(v7841)
  t471 = extract<47:40>(v7841)
  t472 = extract<39:32>(v7841)
  t473 = extract<31:24>(v7841)
  t474 = extract<23:16>(v7841)
  t475 = extract<15:8>(v7841)
  t476 = extract<63:56>(v7807)
  t477 = extract<55:48>(v7807)
  t478 = extract<47:40>(v7807)
  t479 = extract<39:32>(v7807)
  t480 = extract<31:24>(v7807)
  t481 = extract<23:16>(v7807)
  t482 = extract<15:8>(v7807)
  t483 = (v7863 & v7982)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1822a4b13: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1822963a0: mov rbp, rsp
    rbp = v2770;

    // 0x1822963aa: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1822963b5: mov rax, qword ptr [r12 + 8]
    rax = v2056;

    // 0x1822963be: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x1822963c3: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x1822963d2: mov rsi, r13
    rsi = v2822;

    // 0x1822963d5: sub rsi, rdi
    rsi = t1;

    // 0x182296404: mov r9, r8
    r9 = v2876;

    // 0x182296430: mov r10, r8
    r10 = v2922;

    // 0x182296460: mov r11, r10
    r11 = v2924;

    // 0x182296467: or rbx, r9
    rbx = v2878;

    // 0x182296483: add rax, qword ptr [r12 + 0xd8]
    rax = t2;

    // 0x182296498: mov rax, qword ptr [r12 + 0x28]
    rax = v2055;

    // 0x1822964a4: mov rax, qword ptr [r12 + 0x30]
    rax = v2049;

    // 0x1822964b0: mov rax, qword ptr [r12 + 0x38]
    rax = v2053;

    // 0x1822964b9: mov rax, qword ptr [r12 + 0x68]
    rax = v2050;

    // 0x1822964c5: mov rax, qword ptr [r12 + 0x118]
    rax = v2058;

    // 0x1822964d4: mov rax, qword ptr [r12 + 0x130]
    rax = v2057;

    // 0x1822964e0: mov rax, qword ptr [r12 + 0x148]
    rax = v2484;

    // 0x1822964ef: mov rax, qword ptr [r12 + 0x160]
    rax = v2048;

    // 0x1822964fe: mov rax, qword ptr [r12 + 0x168]
    rax = v2051;

    // 0x18229650d: mov rax, qword ptr [r12 + 0x188]
    rax = v2598;

    // 0x18229651c: mov r10, qword ptr [r12 + 0x190]
    r10 = v2652;

    // 0x182296532: mov rsi, r12
    rsi = v3201;

    // 0x182296540: mov rdi, r12
    rdi = v3201;

    // 0x182296551: or rdi, r8
    rdi = v3216;

    // 0x182296554: mov rsi, r13
    rsi = v2822;

    // 0x18229655a: mov r8, rsi
    r8 = v3264;

    // 0x18229655d: imul r8, r11
    r8 = v3272;

    // 0x182296574: mov r14, r12
    r14 = v3201;

    // 0x18229658f: or r9, r14
    r9 = v3291;

    // 0x182296592: mov r11, r12
    r11 = v3201;

    // 0x1822965b9: add rax, r9
    rax = v3389;

    // 0x1822965c5: mov r11, qword ptr [rbp - 0x28]
    r11 = v2943;

    // 0x1822965c9: imul rax, r11
    rax = v3420;

    // 0x18229660d: imul r9, r11
    r9 = v3486;

    // 0x182296614: mov r14, qword ptr [rbp - 0x10]
    r14 = v2876;

    // 0x18229662a: mov r9, rcx
    r9 = v2820;

    // 0x182296640: mov rdi, rdx
    rdi = v3545;

    // 0x182296657: mov rax, r13
    rax = v2822;

    // 0x18229665a: mov r8, qword ptr [rbp - 0x38]
    r8 = v2805;

    // 0x18229665e: sub rax, r8
    rax = t3;

    // 0x182296665: imul rsi, r11
    rsi = v3584;

    // 0x182296669: mov rbx, r11
    rbx = v3436;

    // 0x182296697: mov rax, r13
    rax = v3663;

    // 0x1822966aa: mov rax, rsi
    rax = v3683;

    // 0x1822966ad: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2924;

    // 0x1822966b1: imul rax, rcx
    rax = v3691;

    // 0x1822966e5: imul r11, rbx
    r11 = v3726;

    // 0x1822966f3: add rdi, rsi
    rdi = v3781;

    // 0x182296703: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3037;

    // 0x182296707: sub rax, rdx
    rax = t4;

    // 0x182296714: add rsi, rax
    rsi = t5;

    // 0x182296745: imul r11, rcx
    r11 = v3869;

    // 0x182296749: mov rdx, rcx
    rdx = v3693;

    // 0x18229676c: imul rsi, rbx
    rsi = v3910;

    // 0x182296796: mov rcx, r14
    rcx = v3524;

    // 0x18229679d: add r11, r8
    r11 = v3965;

    // 0x1822967ad: mov r8, qword ptr [rbp - 0x90]
    r8 = v3186;

    // 0x1822967c4: mov r8, rsi
    r8 = v4008;

    // 0x1822967c7: imul r8, rdx
    r8 = v4016;

    // 0x1822967cb: mov r10, rdx
    r10 = v3881;

    // 0x1822967f4: imul r15, rbx
    r15 = v4051;

    // 0x18229680f: mov rdx, rcx
    rdx = v3973;

    // 0x182296812: add rax, rsi
    rax = v4097;

    // 0x182296819: mov r15, qword ptr [rbp - 0x78]
    r15 = v3095;

    // 0x182296824: sub rcx, r15
    rcx = t6;

    // 0x182296827: mov rax, qword ptr [rbp - 0x20]
    rax = v2995;

    // 0x182296840: sub rcx, r8
    rcx = t7;

    // 0x18229684d: add rsi, rcx
    rsi = t8;

    // 0x182296850: mov rax, rsi
    rax = v4178;

    // 0x182296853: imul rax, r10
    rax = v4186;

    // 0x18229686b: sub rcx, rax
    rcx = t9;

    // 0x182296878: add r14, rcx
    r14 = t10;

    // 0x18229687b: sub rsi, rax
    rsi = t11;

    // 0x18229687e: add r8, r15
    r8 = t12;

    // 0x182296881: add r8, rax
    r8 = t13;

    // 0x182296884: imul r14, rbx
    r14 = v4230;

    // 0x182296888: sub rsi, r14
    rsi = t14;

    // 0x18229688b: add r8, r14
    r8 = t15;

    // 0x182296892: add r8, rsi
    r8 = v4274;

    // 0x1822968ac: mov rsi, rax
    rsi = v4307;

    // 0x1822968bc: mov cl, byte ptr [rbp - 1]
    rcx = t16;

    // 0x1822968bf: or cl, bl
    rcx = t17;

    // 0x1822968c4: imul rax, rcx
    rax = v4326;

    // 0x1822968c8: mov r15, rsi
    r15 = v4322;

    // 0x1822968dc: mov r14, r12
    r14 = v3201;

    // 0x1822968df: xor r14, r9
    r14 = v4359;

    // 0x1822968e6: mov rcx, r14
    rcx = v4370;

    // 0x1822968ed: mov rsi, r14
    rsi = v4370;

    // 0x182296912: mov rax, r12
    rax = v3201;

    // 0x182296915: xor rax, r9
    rax = v4429;

    // 0x18229691c: mov rcx, rax
    rcx = v4440;

    // 0x182296923: mov r10, rax
    r10 = v4440;

    // 0x18229693a: mov r15, r12
    r15 = v3201;

    // 0x18229693d: xor r15, rax
    r15 = v4476;

    // 0x182296944: mov rcx, r15
    rcx = v4487;

    // 0x18229694b: mov r14, r15
    r14 = v4487;

    // 0x182296960: mov rax, qword ptr [rbp - 0x80]
    rax = v3822;

    // 0x182296964: imul rax, rbx
    rax = v4531;

    // 0x182296972: add rcx, qword ptr [rbp - 0x50]
    rcx = t18;

    // 0x18229697d: add rax, rcx
    rax = t19;

    // 0x1822969b9: mov rdx, r12
    rdx = v3201;

    // 0x1822969bc: xor rdx, r14
    rdx = v4626;

    // 0x1822969c3: mov rcx, rdx
    rcx = v4637;

    // 0x1822969ca: mov r10, rdx
    r10 = v4637;

    // 0x182296a14: xor r12, rax
    r12 = v4738;

    // 0x182296a1b: mov rcx, r12
    rcx = v4747;

    // 0x182296a22: mov rdx, r12
    rdx = v4747;

    // 0x182296a36: mov r8, qword ptr [rbp - 0x48]
    r8 = v4111;

    // 0x182296a67: mov r10, rax
    r10 = v4839;

    // 0x182296a7b: mov r9, qword ptr [rbp - 0x30]
    r9 = v3056;

    // 0x182296a7f: mov rax, r9
    rax = v4861;

    // 0x182296a89: mov rcx, rax
    rcx = v4872;

    // 0x182296a90: mov rsi, rax
    rsi = v4872;

    // 0x182296aa7: mov rdx, r9
    rdx = v4861;

    // 0x182296aaa: mov r8, r9
    r8 = v4861;

    // 0x182296ab4: mov rcx, rdx
    rcx = v4921;

    // 0x182296abb: mov r9, rdx
    r9 = v4921;

    // 0x182296add: mov rdx, r8
    rdx = v4912;

    // 0x182296ae7: mov rcx, rdx
    rcx = v4983;

    // 0x182296aee: mov rdi, rdx
    rdi = v4983;

    // 0x182296b05: mov r9, rcx
    r9 = v5014;

    // 0x182296b26: mov r11, rax
    r11 = v5054;

    // 0x182296b3a: mov rdx, r8
    rdx = v4912;

    // 0x182296b3d: mov rbx, r8
    rbx = v4912;

    // 0x182296b47: mov rcx, rdx
    rcx = v5087;

    // 0x182296b4e: mov rdi, rdx
    rdi = v5087;

    // 0x182296b6f: mov rdx, rax
    rdx = v5136;

    // 0x182296b7d: mov r12, qword ptr [rbp - 0x68]
    r12 = v3543;

    // 0x182296b84: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2924;

    // 0x182296b9b: sub rdi, r15
    rdi = v5184;

    // 0x182296b9e: imul rdi, rax
    rdi = v5186;

    // 0x182296ba2: mov rax, r11
    rax = v5061;

    // 0x182296bb5: mov r8, rax
    r8 = v5218;

    // 0x182296bc9: mov rdx, rbx
    rdx = v5078;

    // 0x182296bd3: mov rcx, rdx
    rcx = v5249;

    // 0x182296bda: mov r9, rdx
    r9 = v5249;

    // 0x182296bf2: add rdi, r15
    rdi = v5194;

    // 0x182296bf5: mov rax, r9
    rax = v5289;

    // 0x182296c12: mov r9, qword ptr [rbp - 0x70]
    r9 = v3134;

    // 0x182296c16: mov rdx, r9
    rdx = v5337;

    // 0x182296c19: xor rdx, rax
    rdx = t20;

    // 0x182296c1c: imul rdx, rax
    rdx = t21;

    // 0x182296c20: mov rcx, rdx
    rcx = v5348;

    // 0x182296c23: shr rcx, 0x3c
    rcx = t22;

    // 0x182296c27: mov rsi, rdx
    rsi = v5348;

    // 0x182296c2a: shr rsi, 0x20
    rsi = t23;

    // 0x182296c2e: shr rsi, cl
    rsi = t24;

    // 0x182296c35: add r13, rdi
    r13 = v5307;

    // 0x182296c38: xor rsi, rdx
    rsi = t25;

    // 0x182296c3b: imul rsi, rax
    rsi = t26;

    // 0x182296c49: mov rdi, r9
    rdi = v5337;

    // 0x182296c4c: mov r10, r9
    r10 = v5337;

    // 0x182296c4f: xor rdi, rax
    rdi = t27;

    // 0x182296c52: imul rdi, rax
    rdi = t28;

    // 0x182296c56: mov rcx, rdi
    rcx = v5413;

    // 0x182296c59: shr rcx, 0x3c
    rcx = t29;

    // 0x182296c5d: mov rdx, rdi
    rdx = v5413;

    // 0x182296c60: shr rdx, 0x20
    rdx = t30;

    // 0x182296c64: shr rdx, cl
    rdx = t31;

    // 0x182296c67: xor rdx, rdi
    rdx = t32;

    // 0x182296c6a: imul rdx, rax
    rdx = t33;

    // 0x182296c6e: xor rsi, rdx
    rsi = t34;

    // 0x182296c7b: mov rdi, r9
    rdi = v5337;

    // 0x182296c7e: xor rdi, rax
    rdi = t35;

    // 0x182296c81: imul rdi, rax
    rdi = t36;

    // 0x182296c85: mov rcx, rdi
    rcx = v5471;

    // 0x182296c88: shr rcx, 0x3c
    rcx = t37;

    // 0x182296c8c: mov r9, rdi
    r9 = v5471;

    // 0x182296c8f: shr r9, 0x20
    r9 = t38;

    // 0x182296c93: shr r9, cl
    r9 = t39;

    // 0x182296ca0: xor rcx, rsi
    rcx = t40;

    // 0x182296ca3: xor r9, rdi
    r9 = t41;

    // 0x182296ca6: imul r9, rax
    r9 = t42;

    // 0x182296caa: xor r9, rdx
    r9 = t43;

    // 0x182296cb7: xor rax, r9
    rax = t44;

    // 0x182296cbd: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2943;

    // 0x182296cd9: imul r8, r9
    r8 = v5549;

    // 0x182296cdd: or rax, rcx
    rax = t45;

    // 0x182296ce0: sete al
    rax = t46;

    // 0x182296ce3: and al, sil
    rax = t47;

    // 0x182296cf0: mov rbx, r10
    rbx = v5404;

    // 0x182296cf3: mov r9, r10
    r9 = v5404;

    // 0x182296cf6: xor r9, rsi
    r9 = t48;

    // 0x182296cf9: imul r9, rsi
    r9 = t49;

    // 0x182296cfd: mov rcx, r9
    rcx = v5603;

    // 0x182296d00: shr rcx, 0x3c
    rcx = t50;

    // 0x182296d04: mov r10, r9
    r10 = v5603;

    // 0x182296d07: shr r10, 0x20
    r10 = t51;

    // 0x182296d0b: shr r10, cl
    r10 = t52;

    // 0x182296d0e: xor r10, r9
    r10 = t53;

    // 0x182296d11: imul r10, rsi
    r10 = t54;

    // 0x182296d15: xor r10, rdx
    r10 = t55;

    // 0x182296d2b: sete r11b
    r11 = t56;

    // 0x182296d2f: movzx eax, al
    rax = t57;

    // 0x182296d32: and r11d, eax
    r11 = t58;

    // 0x182296d3f: mov rsi, rbx
    rsi = v5592;

    // 0x182296d42: xor rsi, rax
    rsi = t59;

    // 0x182296d45: imul rsi, rax
    rsi = t60;

    // 0x182296d49: mov rcx, rsi
    rcx = v5687;

    // 0x182296d4c: shr rcx, 0x3c
    rcx = t61;

    // 0x182296d50: mov r9, rsi
    r9 = v5687;

    // 0x182296d53: shr r9, 0x20
    r9 = t62;

    // 0x182296d57: shr r9, cl
    r9 = t63;

    // 0x182296d5a: xor r9, rsi
    r9 = t64;

    // 0x182296d5d: imul r9, rax
    r9 = t65;

    // 0x182296d61: xor r9, rdx
    r9 = t66;

    // 0x182296d64: sub r9, r13
    r9 = t67;

    // 0x182296d67: sub r9, r8
    r9 = t68;

    // 0x182296d74: add rdi, r9
    rdi = t69;

    // 0x182296d81: mov rsi, rbx
    rsi = v5592;

    // 0x182296d84: mov r9, rbx
    r9 = v5592;

    // 0x182296d87: xor r9, rdx
    r9 = t70;

    // 0x182296d8a: imul r9, rdx
    r9 = t71;

    // 0x182296d8e: mov rcx, r9
    rcx = v5773;

    // 0x182296d91: shr rcx, 0x3c
    rcx = t72;

    // 0x182296d95: mov rax, r9
    rax = v5773;

    // 0x182296d98: shr rax, 0x20
    rax = t73;

    // 0x182296d9c: shr rax, cl
    rax = t74;

    // 0x182296d9f: xor rax, r9
    rax = t75;

    // 0x182296dac: xor rbx, r10
    rbx = t76;

    // 0x182296daf: imul rbx, r10
    rbx = t77;

    // 0x182296db3: mov rcx, rbx
    rcx = v5818;

    // 0x182296db6: shr rcx, 0x3c
    rcx = t78;

    // 0x182296dba: mov r9, rbx
    r9 = v5818;

    // 0x182296dbd: shr r9, 0x20
    r9 = t79;

    // 0x182296dc1: shr r9, cl
    r9 = t80;

    // 0x182296dc4: imul rax, rdx
    rax = t81;

    // 0x182296dc8: xor r9, rbx
    r9 = t82;

    // 0x182296dcb: imul r9, r10
    r9 = t83;

    // 0x182296dcf: xor r9, rax
    r9 = t84;

    // 0x182296ddc: mov r10, rsi
    r10 = v5762;

    // 0x182296ddf: xor r10, rdx
    r10 = t85;

    // 0x182296de2: imul r10, rdx
    r10 = t86;

    // 0x182296de6: mov rcx, r10
    rcx = v5880;

    // 0x182296de9: shr rcx, 0x3c
    rcx = t87;

    // 0x182296ded: mov rbx, r10
    rbx = v5880;

    // 0x182296df0: shr rbx, 0x20
    rbx = t88;

    // 0x182296df4: shr rbx, cl
    rbx = t89;

    // 0x182296e01: xor rcx, r9
    rcx = t90;

    // 0x182296e04: xor rbx, r10
    rbx = t91;

    // 0x182296e07: imul rbx, rdx
    rbx = t92;

    // 0x182296e0b: xor rbx, rax
    rbx = t93;

    // 0x182296e18: xor r10, rbx
    r10 = t94;

    // 0x182296e1b: imul rdi, r11
    rdi = t95;

    // 0x182296e29: mov r14, qword ptr [rbp - 0x10]
    r14 = v2876;

    // 0x182296e30: lea r9, [r8 + rdi]
    r9 = t96;

    // 0x182296e34: add r9, r13
    r9 = t97;

    // 0x182296e41: sub rdx, r9
    rdx = t98;

    // 0x182296e52: or r10, rcx
    r10 = t99;

    // 0x182296e55: sete bl
    rbx = t100;

    // 0x182296e65: mov r15, rsi
    r15 = v5762;

    // 0x182296e68: xor r15, r10
    r15 = t101;

    // 0x182296e6b: imul r15, r10
    r15 = t102;

    // 0x182296e6f: mov rcx, r15
    rcx = v6035;

    // 0x182296e72: shr rcx, 0x3c
    rcx = t103;

    // 0x182296e76: mov r14, r15
    r14 = v6035;

    // 0x182296e79: shr r14, 0x20
    r14 = t104;

    // 0x182296e7d: shr r14, cl
    r14 = t105;

    // 0x182296e80: xor r14, r15
    r14 = t106;

    // 0x182296e83: imul r14, r10
    r14 = t107;

    // 0x182296e87: xor r14, rax
    r14 = t108;

    // 0x182296e9d: sete r10b
    r10 = t109;

    // 0x182296ea7: mov r15, r10
    r15 = v6098;

    // 0x182296eb4: xor rsi, r10
    rsi = t110;

    // 0x182296eb7: imul rsi, r10
    rsi = t111;

    // 0x182296ebb: mov rcx, rsi
    rcx = v6116;

    // 0x182296ebe: shr rcx, 0x3c
    rcx = t112;

    // 0x182296ec2: mov r14, rsi
    r14 = v6116;

    // 0x182296ec5: shr r14, 0x20
    r14 = t113;

    // 0x182296ec9: shr r14, cl
    r14 = t114;

    // 0x182296ecc: xor r14, rsi
    r14 = t115;

    // 0x182296ecf: imul r14, r10
    r14 = t116;

    // 0x182296ed3: xor r14, rax
    r14 = t117;

    // 0x182296ed6: sub r14, r13
    r14 = t118;

    // 0x182296ed9: sub r14, r8
    r14 = t119;

    // 0x182296edc: sub r14, rdi
    r14 = t120;

    // 0x182296edf: sub r14, rdx
    r14 = v6179;

    // 0x182296eec: add rax, r14
    rax = t121;

    // 0x182296eef: add r9, qword ptr [rbp - 0x98]
    r9 = t122;

    // 0x182296ef6: add r9, rdx
    r9 = v6205;

    // 0x182296f03: add rcx, r9
    rcx = t123;

    // 0x182296f0a: add rcx, rax
    rcx = v6223;

    // 0x182296f0d: mov rbx, rcx
    rbx = v6235;

    // 0x182296f1e: mov r9, r12
    r9 = v5160;

    // 0x182296f24: mov r10, qword ptr [rbp - 0xf8]
    r10 = v3147;

    // 0x182296f2b: mov rax, qword ptr [rbp - 0x38]
    rax = v2805;

    // 0x182296f2f: sub rax, r10
    rax = t124;

    // 0x182296f32: sub rax, rcx
    rax = t125;

    // 0x182296f35: mov rdx, rax
    rdx = v6279;

    // 0x182296f42: add rax, rdx
    rax = t126;

    // 0x182296f56: or rdx, r15
    rdx = v6320;

    // 0x182296f61: imul rax, rdx
    rax = v6291;

    // 0x182296f72: add rdx, rax
    rdx = t127;

    // 0x182296f75: mov rax, qword ptr [rbp - 0xa8]
    rax = v5136;

    // 0x182296f83: mov r14, qword ptr [rbp - 0x100]
    r14 = v3082;

    // 0x182296f8a: mov r12, qword ptr [rbp - 0x30]
    r12 = v3056;

    // 0x182296f8e: sub r12, r14
    r12 = t128;

    // 0x182296f91: mov rsi, r11
    rsi = v5669;

    // 0x182296f94: or rsi, qword ptr [rbp - 0x18]
    rsi = t129;

    // 0x182296fa3: mov rax, qword ptr [rbp - 0x20]
    rax = v4144;

    // 0x182296fa7: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3095;

    // 0x182296fab: mov rax, qword ptr [rax + rdi]
    rax = v3635;

    // 0x182296fbd: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4286;

    // 0x182296fd2: mov r8, qword ptr [rbp - 0xe8]
    r8 = v4399;

    // 0x182296fdd: mov rax, qword ptr [rbp - 0x40]
    rax = v2673;

    // 0x182296ff4: mov r13, qword ptr [rbp - 0xc8]
    r13 = v5166;

    // 0x18229700a: or r11, rsi
    r11 = t130;

    // 0x18229700d: imul r11, r12
    r11 = t131;

    // 0x18229701e: mov rbx, qword ptr [rbp - 0x110]
    rbx = v2818;

    // 0x182297025: sub rbx, r10
    rbx = t132;

    // 0x182297035: sub r10, r14
    r10 = t133;

    // 0x182297038: add r10, rdx
    r10 = t134;

    // 0x18229703b: sub r10, r11
    r10 = t135;

    // 0x182297048: add rdx, r10
    rdx = t136;

    // 0x18229704b: mov r12, qword ptr [rbp - 0xa0]
    r12 = v5991;

    // 0x182297056: add rdx, r11
    rdx = v6531;

    // 0x182297059: add r14, rdx
    r14 = t137;

    // 0x18229705c: neg rdx
    rdx = t138;

    // 0x182297063: add rdx, r14
    rdx = v6612;

    // 0x182297066: mov r15, qword ptr [rbp - 0x40]
    r15 = v2673;

    // 0x18229707b: mov r11, rbx
    r11 = v6546;

    // 0x18229707e: sub r11, rdx
    r11 = t139;

    // 0x18229708b: add r10, r11
    r10 = t140;

    // 0x18229708e: imul r10, qword ptr [rbp - 0x38]
    r10 = v6674;

    // 0x182297096: add r10, rax
    r10 = t141;

    // 0x18229709d: mov r11, qword ptr [rbp - 0x118]
    r11 = v3108;

    // 0x1822970a4: sub r11, rdi
    r11 = v6713;

    // 0x1822970a7: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v4839;

    // 0x1822970ae: mov rsi, rbx
    rsi = v6723;

    // 0x1822970b9: mov r10, qword ptr [rbp - 0x120]
    r10 = v3121;

    // 0x1822970c0: sub r10, rdx
    r10 = v6733;

    // 0x1822970c3: mov r14, r13
    r14 = v6492;

    // 0x1822970c6: imul r10, r13
    r10 = v6735;

    // 0x1822970ca: add rsi, r10
    rsi = v6745;

    // 0x1822970cd: sub rax, rsi
    rax = t142;

    // 0x1822970d0: sub rax, rdi
    rax = v6757;

    // 0x1822970d3: sub r11, rsi
    r11 = t143;

    // 0x1822970d6: mov rdi, r11
    rdi = v6773;

    // 0x1822970d9: mov r13, qword ptr [rbp - 0xd0]
    r13 = v5218;

    // 0x1822970e4: add rsi, rdi
    rsi = v6749;

    // 0x1822970e7: neg rsi
    rsi = t144;

    // 0x1822970ea: mov r9, qword ptr [rbp - 0x30]
    r9 = v6401;

    // 0x1822970ee: imul rsi, r9
    rsi = t145;

    // 0x1822970f2: sub rax, rdi
    rax = v6765;

    // 0x1822970f5: sub rax, rsi
    rax = t146;

    // 0x1822970f8: add rsi, rdi
    rsi = v6807;

    // 0x1822970fb: add r10, rdx
    r10 = v6745;

    // 0x1822970fe: mov rdx, r11
    rdx = v6773;

    // 0x182297101: sub rdx, rsi
    rdx = t147;

    // 0x182297104: add r10, rsi
    r10 = t148;

    // 0x18229710b: sub rdx, rax
    rdx = v6845;

    // 0x18229710e: add r10, rax
    r10 = v6853;

    // 0x182297111: mov r11, qword ptr [rbp - 0x10]
    r11 = v6105;

    // 0x182297119: add r10, rdx
    r10 = v6873;

    // 0x182297120: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3160;

    // 0x182297127: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3037;

    // 0x18229712b: sub rdi, rsi
    rdi = t149;

    // 0x182297138: add rdi, rax
    rdi = t150;

    // 0x18229713b: mov rdx, rbx
    rdx = v6723;

    // 0x182297142: sub r8, rsi
    r8 = t151;

    // 0x182297145: sub r8, rdx
    r8 = v6934;

    // 0x182297148: add r8, rax
    r8 = t152;

    // 0x18229714b: sub rcx, rsi
    rcx = t153;

    // 0x18229714e: imul r8, r14
    r8 = v6950;

    // 0x182297152: sub rcx, rdx
    rcx = v6958;

    // 0x182297155: lea rax, [rdx + r8]
    rax = v6966;

    // 0x182297159: sub rcx, r8
    rcx = t154;

    // 0x18229715c: sub rdi, rax
    rdi = t155;

    // 0x18229715f: mov rdx, rdi
    rdx = v6988;

    // 0x182297166: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3822;

    // 0x18229716a: sub rsi, rax
    rsi = t156;

    // 0x18229716d: sub rsi, rdx
    rsi = v7004;

    // 0x182297170: imul rsi, r9
    rsi = t157;

    // 0x182297174: sub rcx, rdx
    rcx = v6980;

    // 0x182297177: sub rcx, rsi
    rcx = t158;

    // 0x18229717a: mov r8, rsi
    r8 = v7020;

    // 0x182297187: add rsi, rcx
    rsi = t159;

    // 0x18229718a: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4539;

    // 0x182297191: add rcx, rax
    rcx = t160;

    // 0x182297194: sub rdi, rdx
    rdi = v6988;

    // 0x182297197: add rcx, rdx
    rcx = v7054;

    // 0x18229719a: sub rdi, r8
    rdi = t161;

    // 0x18229719d: add rcx, r8
    rcx = t162;

    // 0x1822971a4: sub rdi, rsi
    rdi = v7078;

    // 0x1822971a7: add rcx, rsi
    rcx = v7086;

    // 0x1822971ae: add rcx, rdi
    rcx = v7106;

    // 0x1822971b8: mov rax, r13
    rax = v6783;

    // 0x1822971bb: or rax, r14
    rax = v6743;

    // 0x1822971be: mov rsi, rbx
    rsi = v6723;

    // 0x1822971c1: or rax, rbx
    rax = v7139;

    // 0x1822971e0: mov rbx, qword ptr [rbp - 0x140]
    rbx = v3173;

    // 0x1822971e7: mov r8, qword ptr [rbp - 0x20]
    r8 = v6430;

    // 0x1822971eb: sub rbx, r8
    rbx = t163;

    // 0x1822971f2: lea rdi, [r8 + rsi]
    rdi = v7169;

    // 0x1822971f6: mov r10, qword ptr [rbp - 0x148]
    r10 = v3069;

    // 0x1822971fd: sub r10, rdi
    r10 = t164;

    // 0x182297200: imul r10, r14
    r10 = v7187;

    // 0x182297204: add rsi, r10
    rsi = v7195;

    // 0x182297207: mov r11, qword ptr [rbp - 0x70]
    r11 = v3134;

    // 0x18229720b: sub r11, rsi
    r11 = t165;

    // 0x18229720e: sub r11, r8
    r11 = t166;

    // 0x182297211: sub rbx, rsi
    rbx = t167;

    // 0x182297214: mov r8, rbx
    r8 = v7225;

    // 0x18229721b: add rsi, r8
    rsi = v7199;

    // 0x18229721e: neg rsi
    rsi = t168;

    // 0x182297221: imul rsi, r9
    rsi = t169;

    // 0x182297225: sub r11, r8
    r11 = v7217;

    // 0x182297228: sub r11, rsi
    r11 = t170;

    // 0x18229722b: add rsi, r8
    rsi = v7255;

    // 0x18229722e: add r10, rdi
    r10 = t171;

    // 0x182297231: sub rbx, rsi
    rbx = t172;

    // 0x182297234: add r10, rsi
    r10 = t173;

    // 0x18229723b: sub rbx, r11
    rbx = v7291;

    // 0x18229723e: add r10, r11
    r10 = v7299;

    // 0x182297241: mov r15, qword ptr [rbp - 0x10]
    r15 = v6105;

    // 0x182297249: add r10, rbx
    r10 = v7319;

    // 0x18229724c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2673;

    // 0x182297257: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3186;

    // 0x18229725e: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3545;

    // 0x182297286: imul rax, r8
    rax = v7368;

    // 0x18229729a: imul rbx, r9
    rbx = t174;

    // 0x1822972a8: add r10, rcx
    r10 = v7419;

    // 0x1822972ab: imul r10, r14
    r10 = v7421;

    // 0x1822972c3: sub rcx, rdi
    rcx = v7433;

    // 0x1822972d3: imul r9, qword ptr [rbp - 0x18]
    r9 = v7465;

    // 0x1822972e8: imul r11, qword ptr [rbp - 0xc0]
    r11 = t175;

    // 0x1822972f0: sub rcx, r11
    rcx = t176;

    // 0x1822972fd: add r14, rcx
    r14 = t177;

    // 0x182297304: sub rcx, r14
    rcx = v7499;

    // 0x182297311: add rsi, rcx
    rsi = t178;

    // 0x182297318: or r15, r12
    r15 = v6598;

    // 0x18229731e: sub r8, rbx
    r8 = t179;

    // 0x18229732c: add rax, rbx
    rax = v7415;

    // 0x18229732f: add rax, r8
    rax = v7578;

    // 0x182297332: mov r12, qword ptr [rbp - 0x40]
    r12 = v2673;

    // 0x182297348: mov r8, qword ptr [rbp - 0x98]
    r8 = v2792;

    // 0x182297364: add rcx, rax
    rcx = v7631;

    // 0x1822973af: add rdx, qword ptr [rbp - 0x88]
    rdx = v3199;

    // 0x1822973b9: add rdx, rdi
    rdx = v7715;

    // 0x1822973bf: add rdx, r11
    rdx = t180;

    // 0x1822973c2: add rdx, r14
    rdx = v7739;

    // 0x1822973c5: add rdx, rsi
    rdx = v7747;

    // 0x1822973d2: add rax, rdx
    rax = t181;

    // 0x1822973d5: add rax, qword ptr [rbp - 0x28]
    rax = t182;

    // 0x1822973e0: pop rbp
    rbp = v2057;

    // 0x18221f84a: mov rsp, r12
    rsp = v7594;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6370;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6632;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v6694;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6887;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v7118;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v7333;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7586;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7861;

    // 0x18005c632: mov rsi, rdx
    rsi = v7815;

    // 0x18005c635: imul rsi, r11
    rsi = t183;

    // 0x18005c639: mov rax, rsi
    rax = v7927;

    // 0x18005c63c: shr rax, 0x20
    rax = t184;

    // 0x18005c640: mov rcx, rsi
    rcx = v7927;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t185;

    // 0x18005c647: shr rax, cl
    rax = t186;

    // 0x18005c64a: xor rax, rsi
    rax = t187;

    // 0x18005c64d: imul rax, r11
    rax = t188;

    // 0x18005c651: xor rax, rdx
    rax = t189;

    // 0x18005c65e: imul rdx, rax
    rdx = t190;

    // 0x18005c66c: xor rcx, rdx
    rcx = t191;

    // 0x18005c67e: imul rax, rdx
    rax = t192;

    // 0x18005c68c: xor rsi, rax
    rsi = t193;

    // 0x18005c68f: mov r11, rcx
    r11 = v7982;

    // 0x18005c697: mov rax, r11
    rax = v8012;

    // 0x18005c69a: mul r10
    rax = t194;
    rdx = t195;

    // 0x18005c69d: div r8
    rax = t196;
    rdx = t197;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t198;
    *(uint8_t*)0x7fff001fee4e = t199;
    *(uint8_t*)0x7fff001fee4d = t200;
    *(uint8_t*)0x7fff001fee4c = t201;
    *(uint8_t*)0x7fff001fee4b = t202;
    *(uint8_t*)0x7fff001fee4a = t203;
    *(uint8_t*)0x7fff001fee49 = t204;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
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

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t205;
    *(uint8_t*)0x7fff001fee6e = t206;
    *(uint8_t*)0x7fff001fee6d = t207;
    *(uint8_t*)0x7fff001fee6c = t208;
    *(uint8_t*)0x7fff001fee6b = t209;
    *(uint8_t*)0x7fff001fee6a = t210;
    *(uint8_t*)0x7fff001fee69 = t211;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t212;
    *(uint8_t*)0x7fff001fee76 = t213;
    *(uint8_t*)0x7fff001fee75 = t214;
    *(uint8_t*)0x7fff001fee74 = t215;
    *(uint8_t*)0x7fff001fee73 = t216;
    *(uint8_t*)0x7fff001fee72 = t217;
    *(uint8_t*)0x7fff001fee71 = t218;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t219;
    *(uint8_t*)0x7fff001fee7e = t220;
    *(uint8_t*)0x7fff001fee7d = t221;
    *(uint8_t*)0x7fff001fee7c = t222;
    *(uint8_t*)0x7fff001fee7b = t223;
    *(uint8_t*)0x7fff001fee7a = t224;
    *(uint8_t*)0x7fff001fee79 = t225;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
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

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t226;
    *(uint8_t*)0x7fff001fee96 = t227;
    *(uint8_t*)0x7fff001fee95 = t228;
    *(uint8_t*)0x7fff001fee94 = t229;
    *(uint8_t*)0x7fff001fee93 = t230;
    *(uint8_t*)0x7fff001fee92 = t231;
    *(uint8_t*)0x7fff001fee91 = t232;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t233;
    *(uint8_t*)0x7fff001feeae = t234;
    *(uint8_t*)0x7fff001feead = t235;
    *(uint8_t*)0x7fff001feeac = t236;
    *(uint8_t*)0x7fff001feeab = t237;
    *(uint8_t*)0x7fff001feeaa = t238;
    *(uint8_t*)0x7fff001feea9 = t239;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t240;
    *(uint8_t*)0x7fff001fef1e = t241;
    *(uint8_t*)0x7fff001fef1d = t242;
    *(uint8_t*)0x7fff001fef1c = t243;
    *(uint8_t*)0x7fff001fef1b = t244;
    *(uint8_t*)0x7fff001fef1a = t245;
    *(uint8_t*)0x7fff001fef19 = t246;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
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

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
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

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t247;
    *(uint8_t*)0x7fff001fef5e = t248;
    *(uint8_t*)0x7fff001fef5d = t249;
    *(uint8_t*)0x7fff001fef5c = t250;
    *(uint8_t*)0x7fff001fef5b = t251;
    *(uint8_t*)0x7fff001fef5a = t252;
    *(uint8_t*)0x7fff001fef59 = t253;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t254;
    *(uint8_t*)0x7fff001fef76 = t255;
    *(uint8_t*)0x7fff001fef75 = t256;
    *(uint8_t*)0x7fff001fef74 = t257;
    *(uint8_t*)0x7fff001fef73 = t258;
    *(uint8_t*)0x7fff001fef72 = t259;
    *(uint8_t*)0x7fff001fef71 = t260;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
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

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t261;
    *(uint8_t*)0x7fff001fefa6 = t262;
    *(uint8_t*)0x7fff001fefa5 = t263;
    *(uint8_t*)0x7fff001fefa4 = t264;
    *(uint8_t*)0x7fff001fefa3 = t265;
    *(uint8_t*)0x7fff001fefa2 = t266;
    *(uint8_t*)0x7fff001fefa1 = t267;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t268;
    *(uint8_t*)0x7fff001fefae = t269;
    *(uint8_t*)0x7fff001fefad = t270;
    *(uint8_t*)0x7fff001fefac = t271;
    *(uint8_t*)0x7fff001fefab = t272;
    *(uint8_t*)0x7fff001fefaa = t273;
    *(uint8_t*)0x7fff001fefa9 = t274;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t198;
    *(uint8_t*)0x7fff001fee26 = t199;
    *(uint8_t*)0x7fff001fee25 = t200;
    *(uint8_t*)0x7fff001fee24 = t201;
    *(uint8_t*)0x7fff001fee23 = t202;
    *(uint8_t*)0x7fff001fee22 = t203;
    *(uint8_t*)0x7fff001fee21 = t204;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x18221a4d4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1822a4b24: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1822a4b35: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18229639f: push rbp
    *(uint8_t*)0x7fff001fee37 = t254;
    *(uint8_t*)0x7fff001fee36 = t255;
    *(uint8_t*)0x7fff001fee35 = t256;
    *(uint8_t*)0x7fff001fee34 = t257;
    *(uint8_t*)0x7fff001fee33 = t258;
    *(uint8_t*)0x7fff001fee32 = t259;
    *(uint8_t*)0x7fff001fee31 = t260;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1822963ae: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xbd;
    *(uint8_t*)0x7fff001fed9e = 0x9a;
    *(uint8_t*)0x7fff001fed9d = 0xa0;
    *(uint8_t*)0x7fff001fed9c = 0xbd;
    *(uint8_t*)0x7fff001fed9b = 0x3a;
    *(uint8_t*)0x7fff001fed9a = 0x3d;
    *(uint8_t*)0x7fff001fed99 = 0x18;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x1822963ba: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t275;
    *(uint8_t*)0x7fff001fedfe = t276;
    *(uint8_t*)0x7fff001fedfd = t277;
    *(uint8_t*)0x7fff001fedfc = t278;
    *(uint8_t*)0x7fff001fedfb = t279;
    *(uint8_t*)0x7fff001fedfa = t280;
    *(uint8_t*)0x7fff001fedf9 = t281;
    *(uint64_t*)0x7fff001fedf8 = v2805;

    // 0x1822963d8: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t282;
    *(uint8_t*)0x7fff001fed26 = t283;
    *(uint8_t*)0x7fff001fed25 = t284;
    *(uint8_t*)0x7fff001fed24 = t285;
    *(uint8_t*)0x7fff001fed23 = t286;
    *(uint8_t*)0x7fff001fed22 = t287;
    *(uint8_t*)0x7fff001fed21 = t288;
    *(uint64_t*)0x7fff001fed20 = v2818;

    // 0x1822963e9: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xebb580231892a581;

    // 0x1822963ec: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1822963fd: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xebb580231892a582;

    // 0x182296407: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2876;

    // 0x182296415: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x21757a41404f291f;

    // 0x182296418: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x182296429: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x21757a41404f2920;

    // 0x182296440: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x19d063ce5970c3a8;

    // 0x182296447: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2943;

    // 0x182296457: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x19d063ce5970c3a7;

    // 0x182296463: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2924;

    // 0x18229646e: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v2995;

    // 0x18229647f: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v2673;

    // 0x18229648b: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t289;
    *(uint8_t*)0x7fff001fede6 = t290;
    *(uint8_t*)0x7fff001fede5 = t291;
    *(uint8_t*)0x7fff001fede4 = t292;
    *(uint8_t*)0x7fff001fede3 = t293;
    *(uint8_t*)0x7fff001fede2 = t294;
    *(uint8_t*)0x7fff001fede1 = t295;
    *(uint64_t*)0x7fff001fede0 = v3037;

    // 0x182296494: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3056;

    // 0x18229649d: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t296;
    *(uint8_t*)0x7fff001fecee = t297;
    *(uint8_t*)0x7fff001feced = t298;
    *(uint8_t*)0x7fff001fecec = t299;
    *(uint8_t*)0x7fff001feceb = t300;
    *(uint8_t*)0x7fff001fecea = t301;
    *(uint8_t*)0x7fff001fece9 = t302;
    *(uint64_t*)0x7fff001fece8 = v3069;

    // 0x1822964a9: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t303;
    *(uint8_t*)0x7fff001fed36 = t304;
    *(uint8_t*)0x7fff001fed35 = t305;
    *(uint8_t*)0x7fff001fed34 = t306;
    *(uint8_t*)0x7fff001fed33 = t307;
    *(uint8_t*)0x7fff001fed32 = t308;
    *(uint8_t*)0x7fff001fed31 = t309;
    *(uint64_t*)0x7fff001fed30 = v3082;

    // 0x1822964b5: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t310;
    *(uint8_t*)0x7fff001fedbe = t311;
    *(uint8_t*)0x7fff001fedbd = t312;
    *(uint8_t*)0x7fff001fedbc = t313;
    *(uint8_t*)0x7fff001fedbb = t314;
    *(uint8_t*)0x7fff001fedba = t315;
    *(uint8_t*)0x7fff001fedb9 = t316;
    *(uint64_t*)0x7fff001fedb8 = v3095;

    // 0x1822964be: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t317;
    *(uint8_t*)0x7fff001fed1e = t318;
    *(uint8_t*)0x7fff001fed1d = t319;
    *(uint8_t*)0x7fff001fed1c = t320;
    *(uint8_t*)0x7fff001fed1b = t321;
    *(uint8_t*)0x7fff001fed1a = t322;
    *(uint8_t*)0x7fff001fed19 = t323;
    *(uint64_t*)0x7fff001fed18 = v3108;

    // 0x1822964cd: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t324;
    *(uint8_t*)0x7fff001fed16 = t325;
    *(uint8_t*)0x7fff001fed15 = t326;
    *(uint8_t*)0x7fff001fed14 = t327;
    *(uint8_t*)0x7fff001fed13 = t328;
    *(uint8_t*)0x7fff001fed12 = t329;
    *(uint8_t*)0x7fff001fed11 = t330;
    *(uint64_t*)0x7fff001fed10 = v3121;

    // 0x1822964dc: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t331;
    *(uint8_t*)0x7fff001fedc6 = t332;
    *(uint8_t*)0x7fff001fedc5 = t333;
    *(uint8_t*)0x7fff001fedc4 = t334;
    *(uint8_t*)0x7fff001fedc3 = t335;
    *(uint8_t*)0x7fff001fedc2 = t336;
    *(uint8_t*)0x7fff001fedc1 = t337;
    *(uint64_t*)0x7fff001fedc0 = v3134;

    // 0x1822964e8: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v3147;

    // 0x1822964f7: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t338;
    *(uint8_t*)0x7fff001fed0e = t339;
    *(uint8_t*)0x7fff001fed0d = t340;
    *(uint8_t*)0x7fff001fed0c = t341;
    *(uint8_t*)0x7fff001fed0b = t342;
    *(uint8_t*)0x7fff001fed0a = t343;
    *(uint8_t*)0x7fff001fed09 = t344;
    *(uint64_t*)0x7fff001fed08 = v3160;

    // 0x182296506: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t345;
    *(uint8_t*)0x7fff001fecf6 = t346;
    *(uint8_t*)0x7fff001fecf5 = t347;
    *(uint8_t*)0x7fff001fecf4 = t348;
    *(uint8_t*)0x7fff001fecf3 = t349;
    *(uint8_t*)0x7fff001fecf2 = t350;
    *(uint8_t*)0x7fff001fecf1 = t351;
    *(uint64_t*)0x7fff001fecf0 = v3173;

    // 0x182296515: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3186;

    // 0x182296547: cmp r8, rsi
    *(bytes<0>*)<sym> = v3216;

    // 0x182296581: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x18;

    // 0x182296599: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18229661c: mov qword ptr [rsi + rdi], r8
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x3a;
    *(uint64_t*)0x18 = v3516;

    // 0x182296643: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x89;
    *(uint8_t*)0x7fff001fed06 = 0x51;
    *(uint8_t*)0x7fff001fed05 = 0x48;
    *(uint8_t*)0x7fff001fed04 = 0x7b;
    *(uint8_t*)0x7fff001fed03 = 0xe2;
    *(uint8_t*)0x7fff001fed02 = 0x55;
    *(uint8_t*)0x7fff001fed01 = 0x58;
    *(uint64_t*)0x7fff001fed00 = v3545;

    // 0x182296679: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x4c;
    *(uint8_t*)0x7fff001fecfe = 0xbc;
    *(uint8_t*)0x7fff001fecfd = 0x8d;
    *(uint8_t*)0x7fff001fecfc = 0x50;
    *(uint8_t*)0x7fff001fecfb = 0xd5;
    *(uint8_t*)0x7fff001fecfa = 0x1a;
    *(uint8_t*)0x7fff001fecf9 = 0x30;
    *(uint64_t*)0x7fff001fecf8 = v3616;

    // 0x182296683: mov qword ptr [rax + r8], rsi
    *(uint8_t*)0x7 = 0x6a;
    *(uint8_t*)0x6 = 0xb8;
    *(uint8_t*)0x5 = 0xf9;
    *(uint8_t*)0x4 = 0xd1;
    *(uint8_t*)0x3 = 0x8c;
    *(uint8_t*)0x2 = 0x4a;
    *(uint8_t*)0x1 = 0xae;
    *(uint64_t*)0x0 = v3635;

    // 0x1822966db: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x7f;
    *(uint8_t*)0x7fff001fedaa = 0xff;
    *(uint8_t*)0x7fff001feda9 = 0xbd;
    *(uint64_t*)0x7fff001feda8 = v3199;

    // 0x182296717: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t352;
    *(uint8_t*)0x7fff001fedb6 = t353;
    *(uint8_t*)0x7fff001fedb5 = t354;
    *(uint8_t*)0x7fff001fedb4 = t355;
    *(uint8_t*)0x7fff001fedb3 = t356;
    *(uint8_t*)0x7fff001fedb2 = t357;
    *(uint8_t*)0x7fff001fedb1 = t358;
    *(uint64_t*)0x7fff001fedb0 = v3822;

    // 0x182296815: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4111;

    // 0x18229682f: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4144;

    // 0x182296864: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x4e;
    *(uint8_t*)0x7fff001fedce = 0xad;
    *(uint8_t*)0x7fff001fedcd = 0x35;
    *(uint8_t*)0x7fff001fedcc = 0x61;
    *(uint8_t*)0x7fff001fedcb = 0xdd;
    *(uint8_t*)0x7fff001fedca = 0x55;
    *(uint8_t*)0x7fff001fedc9 = 0xb7;
    *(uint64_t*)0x7fff001fedc8 = v3543;

    // 0x182296895: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t359;
    *(uint8_t*)0x7fff001fed56 = t360;
    *(uint8_t*)0x7fff001fed55 = t361;
    *(uint8_t*)0x7fff001fed54 = t362;
    *(uint8_t*)0x7fff001fed53 = t363;
    *(uint8_t*)0x7fff001fed52 = t364;
    *(uint8_t*)0x7fff001fed51 = t365;
    *(uint64_t*)0x7fff001fed50 = v4286;

    // 0x1822968fa: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0xa6;
    *(uint8_t*)0x7fff001fed4e = 0xe9;
    *(uint8_t*)0x7fff001fed4d = 0xba;
    *(uint8_t*)0x7fff001fed4c = 0xd3;
    *(uint8_t*)0x7fff001fed4b = 0x65;
    *(uint8_t*)0x7fff001fed4a = 0x94;
    *(uint8_t*)0x7fff001fed49 = 0xb2;
    *(uint64_t*)0x7fff001fed48 = v4399;

    // 0x182296976: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t366;
    *(uint8_t*)0x7fff001fed46 = t367;
    *(uint8_t*)0x7fff001fed45 = t368;
    *(uint8_t*)0x7fff001fed44 = t369;
    *(uint8_t*)0x7fff001fed43 = t370;
    *(uint8_t*)0x7fff001fed42 = t371;
    *(uint8_t*)0x7fff001fed41 = t372;
    *(uint64_t*)0x7fff001fed40 = v4539;

    // 0x182296983: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0xa8;
    *(uint8_t*)0x7fff001fed2e = 0xfe;
    *(uint8_t*)0x7fff001fed2d = 0x70;
    *(uint8_t*)0x7fff001fed2c = 0x2f;
    *(uint8_t*)0x7fff001fed2b = 0xc4;
    *(uint8_t*)0x7fff001fed2a = 0xd;
    *(uint8_t*)0x7fff001fed29 = 0x59;
    *(uint64_t*)0x7fff001fed28 = v4566;

    // 0x1822969ac: mov dword ptr [rbp - 0x5c], ecx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint32_t*)0x7fff001fedd4 = 0x1;

    // 0x1822969de: mov qword ptr [rcx + rdi], rax
    *(uint8_t*)0x1821d3ae7 = t373;
    *(uint8_t*)0x1821d3ae6 = t374;
    *(uint8_t*)0x1821d3ae5 = t375;
    *(uint8_t*)0x1821d3ae4 = t376;
    *(uint8_t*)0x1821d3ae3 = t377;
    *(uint8_t*)0x1821d3ae2 = t378;
    *(uint8_t*)0x1821d3ae1 = t379;
    *(uint64_t*)0x1821d3ae0 = v4558;

    // 0x1822969fe: mov dword ptr [rbp - 0x58], ecx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd8 = 0x1;
    *(uint32_t*)0x7fff001fedd8 = 0x1;

    // 0x182296a3a: mov qword ptr [rcx + r11], r8
    *(uint8_t*)0x1821d3aef = 0x0;
    *(uint8_t*)0x1821d3aee = 0x0;
    *(uint8_t*)0x1821d3aed = 0x0;
    *(uint8_t*)0x1821d3aec = 0x0;
    *(uint8_t*)0x1821d3aeb = 0x3f;
    *(uint8_t*)0x1821d3aea = 0x1e;
    *(uint8_t*)0x1821d3ae9 = 0xd9;
    *(uint64_t*)0x1821d3ae8 = v4778;

    // 0x182296a54: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x90dbd7dc60f24c85;

    // 0x182296a5a: mov dword ptr [rbp - 0x54], ecx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint32_t*)0x7fff001feddc = 0x1;

    // 0x182296a6a: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4839;

    // 0x182296b08: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xbd;
    *(uint8_t*)0x7fff001fed86 = 0xc0;
    *(uint8_t*)0x7fff001fed85 = 0x72;
    *(uint8_t*)0x7fff001fed84 = 0x23;
    *(uint8_t*)0x7fff001fed83 = 0x4f;
    *(uint8_t*)0x7fff001fed82 = 0x7a;
    *(uint8_t*)0x7fff001fed81 = 0x22;
    *(uint64_t*)0x7fff001fed80 = v5014;

    // 0x182296b29: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x69;
    *(uint8_t*)0x7fff001fed7e = 0xa7;
    *(uint8_t*)0x7fff001fed7d = 0x14;
    *(uint8_t*)0x7fff001fed7c = 0x77;
    *(uint8_t*)0x7fff001fed7b = 0x2;
    *(uint8_t*)0x7fff001fed7a = 0x49;
    *(uint8_t*)0x7fff001fed79 = 0xbf;
    *(uint64_t*)0x7fff001fed78 = v5054;

    // 0x182296b72: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xfd;
    *(uint8_t*)0x7fff001fed8e = 0x50;
    *(uint8_t*)0x7fff001fed8d = 0xe3;
    *(uint8_t*)0x7fff001fed8c = 0x3e;
    *(uint8_t*)0x7fff001fed8b = 0x71;
    *(uint8_t*)0x7fff001fed8a = 0x26;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v5136;

    // 0x182296b8a: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5166;

    // 0x182296bb8: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5218;

    // 0x182296bee: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x63;
    *(uint8_t*)0x7fff001fedee = 0x8;
    *(uint8_t*)0x7fff001feded = 0x3b;
    *(uint8_t*)0x7fff001fedec = 0x2c;
    *(uint8_t*)0x7fff001fedeb = 0x3e;
    *(uint8_t*)0x7fff001fedea = 0x4e;
    *(uint8_t*)0x7fff001fede9 = 0xda;
    *(uint64_t*)0x7fff001fede8 = v5289;

    // 0x182296cd5: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5557;

    // 0x182296d22: cmp r10, rcx
    *(bytes<0>*)<sym> = t380;

    // 0x182296d2f: movzx eax, al
    *(bytes<0>*)<sym> = t381;
    *(bytes<0>*)<sym> = t382;

    // 0x182296d32: and r11d, eax
    *(bytes<0>*)<sym> = t383;

    // 0x182296e1f: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t384;
    *(uint8_t*)0x7fff001fed76 = t385;
    *(uint8_t*)0x7fff001fed75 = t386;
    *(uint8_t*)0x7fff001fed74 = t387;
    *(uint8_t*)0x7fff001fed73 = t388;
    *(uint8_t*)0x7fff001fed72 = t389;
    *(uint8_t*)0x7fff001fed71 = t390;
    *(uint64_t*)0x7fff001fed70 = v5669;

    // 0x182296e47: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5991;

    // 0x182296e94: cmp r14, rcx
    *(bytes<0>*)<sym> = t391;

    // 0x182296f10: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t392;
    *(uint8_t*)0x7fff001fee0e = t393;
    *(uint8_t*)0x7fff001fee0d = t394;
    *(uint8_t*)0x7fff001fee0c = t395;
    *(uint8_t*)0x7fff001fee0b = t396;
    *(uint8_t*)0x7fff001fee0a = t397;
    *(uint8_t*)0x7fff001fee09 = t398;
    *(uint64_t*)0x7fff001fee08 = v6235;

    // 0x182296f59: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6327;

    // 0x182296f5d: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6105;

    // 0x182296f98: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t399;
    *(uint8_t*)0x7fff001fee06 = t400;
    *(uint8_t*)0x7fff001fee05 = t401;
    *(uint8_t*)0x7fff001fee04 = t402;
    *(uint8_t*)0x7fff001fee03 = t403;
    *(uint8_t*)0x7fff001fee02 = t404;
    *(uint8_t*)0x7fff001fee01 = t405;
    *(uint64_t*)0x7fff001fee00 = v6401;

    // 0x182296faf: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x6a;
    *(uint8_t*)0x7fff001fee16 = 0xb8;
    *(uint8_t*)0x7fff001fee15 = 0xf9;
    *(uint8_t*)0x7fff001fee14 = 0xd1;
    *(uint8_t*)0x7fff001fee13 = 0x8c;
    *(uint8_t*)0x7fff001fee12 = 0x4a;
    *(uint8_t*)0x7fff001fee11 = 0xae;
    *(uint64_t*)0x7fff001fee10 = v6430;

    // 0x182296fe1: mov qword ptr [rax], rbx
    *(uint8_t*)0x7fff001fee47 = t406;
    *(uint8_t*)0x7fff001fee46 = t407;
    *(uint8_t*)0x7fff001fee45 = t408;
    *(uint8_t*)0x7fff001fee44 = t409;
    *(uint8_t*)0x7fff001fee43 = t410;
    *(uint8_t*)0x7fff001fee42 = t411;
    *(uint8_t*)0x7fff001fee41 = t412;
    *(uint64_t*)0x7fff001fee40 = v6243;

    // 0x182296fe4: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t413;
    *(uint8_t*)0x7fff001fee4e = t414;
    *(uint8_t*)0x7fff001fee4d = t415;
    *(uint8_t*)0x7fff001fee4c = t416;
    *(uint8_t*)0x7fff001fee4b = t417;
    *(uint8_t*)0x7fff001fee4a = t418;
    *(uint8_t*)0x7fff001fee49 = t419;
    *(uint64_t*)0x7fff001fee48 = v6370;

    // 0x18229706a: mov qword ptr [r15 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t420;
    *(uint8_t*)0x7fff001fee76 = t421;
    *(uint8_t*)0x7fff001fee75 = t422;
    *(uint8_t*)0x7fff001fee74 = t423;
    *(uint8_t*)0x7fff001fee73 = t424;
    *(uint8_t*)0x7fff001fee72 = t425;
    *(uint8_t*)0x7fff001fee71 = t426;
    *(uint64_t*)0x7fff001fee70 = v6632;

    // 0x182297099: mov qword ptr [r15 + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t427;
    *(uint8_t*)0x7fff001fee96 = t428;
    *(uint8_t*)0x7fff001fee95 = t429;
    *(uint8_t*)0x7fff001fee94 = t430;
    *(uint8_t*)0x7fff001fee93 = t431;
    *(uint8_t*)0x7fff001fee92 = t432;
    *(uint8_t*)0x7fff001fee91 = t433;
    *(uint64_t*)0x7fff001fee90 = v6694;

    // 0x18229711c: mov qword ptr [r15 + 0x68], r10
    *(uint8_t*)0x7fff001feeaf = t434;
    *(uint8_t*)0x7fff001feeae = t435;
    *(uint8_t*)0x7fff001feead = t436;
    *(uint8_t*)0x7fff001feeac = t437;
    *(uint8_t*)0x7fff001feeab = t438;
    *(uint8_t*)0x7fff001feeaa = t439;
    *(uint8_t*)0x7fff001feea9 = t440;
    *(uint64_t*)0x7fff001feea8 = v6887;

    // 0x1822971b1: mov qword ptr [r15 + 0x160], rcx
    *(uint8_t*)0x7fff001fefa7 = t441;
    *(uint8_t*)0x7fff001fefa6 = t442;
    *(uint8_t*)0x7fff001fefa5 = t443;
    *(uint8_t*)0x7fff001fefa4 = t444;
    *(uint8_t*)0x7fff001fefa3 = t445;
    *(uint8_t*)0x7fff001fefa2 = t446;
    *(uint8_t*)0x7fff001fefa1 = t447;
    *(uint64_t*)0x7fff001fefa0 = v7118;

    // 0x182297250: mov qword ptr [rsi + 0x168], r10
    *(uint8_t*)0x7fff001fefaf = t448;
    *(uint8_t*)0x7fff001fefae = t449;
    *(uint8_t*)0x7fff001fefad = t450;
    *(uint8_t*)0x7fff001fefac = t451;
    *(uint8_t*)0x7fff001fefab = t452;
    *(uint8_t*)0x7fff001fefaa = t453;
    *(uint8_t*)0x7fff001fefa9 = t454;
    *(uint64_t*)0x7fff001fefa8 = v7333;

    // 0x182297336: mov qword ptr [r12 + 0x188], rax
    *(uint8_t*)0x7fff001fefcf = t455;
    *(uint8_t*)0x7fff001fefce = t456;
    *(uint8_t*)0x7fff001fefcd = t457;
    *(uint8_t*)0x7fff001fefcc = t458;
    *(uint8_t*)0x7fff001fefcb = t459;
    *(uint8_t*)0x7fff001fefca = t460;
    *(uint8_t*)0x7fff001fefc9 = t461;
    *(uint64_t*)0x7fff001fefc8 = v7586;

    // 0x182297367: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xc3;
    *(uint8_t*)0x7fff001fefde = 0xf1;
    *(uint8_t*)0x7fff001fefdd = 0x39;
    *(uint8_t*)0x7fff001fefdc = 0xd6;
    *(uint8_t*)0x7fff001fefdb = 0x7;
    *(uint8_t*)0x7fff001fefda = 0x5e;
    *(uint8_t*)0x7fff001fefd9 = 0x91;
    *(uint64_t*)0x7fff001fefd8 = v7633;

    // 0x182297379: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7652;

    // 0x18229738b: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7665;

    // 0x1822973a7: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v7688;

    // 0x18221f84d: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x21;
    *(uint8_t*)0x7fff001fee39 = 0xf8;
    *(uint64_t*)0x7fff001fee38 = 0x18221f852;

    // 0x18221f85a: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x21;
    *(uint8_t*)0x7fff001feff9 = 0xf8;
    *(uint64_t*)0x7fff001feff8 = 0x18221f85f;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t462;
    *(uint8_t*)0x7fff001feff6 = t463;
    *(uint8_t*)0x7fff001feff5 = t464;
    *(uint8_t*)0x7fff001feff4 = t465;
    *(uint8_t*)0x7fff001feff3 = t466;
    *(uint8_t*)0x7fff001feff2 = t467;
    *(uint8_t*)0x7fff001feff1 = t468;
    *(uint64_t*)0x7fff001feff0 = v7851;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t469;
    *(uint8_t*)0x7fff001fefee = t470;
    *(uint8_t*)0x7fff001fefed = t471;
    *(uint8_t*)0x7fff001fefec = t472;
    *(uint8_t*)0x7fff001fefeb = t473;
    *(uint8_t*)0x7fff001fefea = t474;
    *(uint8_t*)0x7fff001fefe9 = t475;
    *(uint64_t*)0x7fff001fefe8 = v7841;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t476;
    *(uint8_t*)0x7fff001fefe6 = t477;
    *(uint8_t*)0x7fff001fefe5 = t478;
    *(uint8_t*)0x7fff001fefe4 = t479;
    *(uint8_t*)0x7fff001fefe3 = t480;
    *(uint8_t*)0x7fff001fefe2 = t481;
    *(uint8_t*)0x7fff001fefe1 = t482;
    *(uint64_t*)0x7fff001fefe0 = v7807;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7863;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t483;
```
