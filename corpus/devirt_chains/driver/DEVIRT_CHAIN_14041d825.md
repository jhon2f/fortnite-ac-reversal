# Devirtualized pseudocode — chain driver_14041d825

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041d825` |
| seed | `0x58aa00129ec36ea4` |
| insns_emulated | `3870` |
| expected_insns | `1172` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9a11ff36f999ae8f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1135 |
| raw mem_writes | 6723 |
| stmts after lifting | 2770 |
| constant-only writes before fold | 1618 |
| constant-only writes after fold  | 1618 |
| byte-stores coalesced | 147 |
| stmts killed by DCE | 953 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.61 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001ff2f0
   rcx = 0x37e1831aeefc181b
   rdx = 0xdb1d61ed198bc933
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0x9a11ff36f999ae91
```

## CSE common sub-expressions

```
    t1 = (v2871 - v2844)
    t2 = (v2892 - v2885)
    t3 = (v2902 + v2894)
    t4 = (v2885 + v2844)
    t5 = (v2929 + v2925)
    t6 = (v3137 - v3130)
    t7 = (v3147 + v3139)
    t8 = (v3130 + v2844)
    t9 = (v3161 + v3157)
   t10 = (v3190 - v3183)
   t11 = (v3200 + v3192)
   t12 = (v3183 + v2844)
   t13 = (v3214 + v3210)
   t14 = (v2875 - v3559)
   t15 = (v3574 + v3566)
   t16 = (v3559 + v2844)
   t17 = (v3588 + v3584)
   t18 = (v3120 + v3707)
   t19 = (v5671 ^ v5667)
   t20 = (v5673 * v5667)
   t21 = (v5684 >> 0x3c)
   t22 = (v5693 >> 0x20)
   t23 = (v5695 >> (zext<64>(extract<7:0>(v5686)) & 0x3f))
   t24 = (v5702 ^ v5680)
   t25 = (v5709 * v5667)
   t26 = (v5722 ^ v5720)
   t27 = (v5726 * v5720)
   t28 = (v5737 >> 0x3c)
   t29 = (v5746 >> 0x20)
   t30 = (v5748 >> (zext<64>(extract<7:0>(v5739)) & 0x3f))
   t31 = (v5755 ^ v5733)
   t32 = (v5762 * v5720)
   t33 = (v5769 ^ v5716)
   t34 = (v5780 ^ v5773)
   t35 = (v5791 ^ v5789)
   t36 = (v5795 * v5789)
   t37 = (v5806 >> 0x3c)
   t38 = (v5815 >> 0x20)
   t39 = (v5817 >> (zext<64>(extract<7:0>(v5808)) & 0x3f))
   t40 = (v5824 ^ v5802)
   t41 = (v5831 * v5789)
   t42 = (v5838 ^ v5716)
   t43 = (v5849 ^ v5842)
   t44 = (v5851 | v5782)
   t45 = concat(0x0, ((v5923 == 1) ? 0x1 : 0x0))
   t46 = (v5929 ^ v5927)
   t47 = (v5933 * v5927)
   t48 = (v5944 >> 0x3c)
   t49 = (v5953 >> 0x20)
   t50 = (v5955 >> (zext<64>(extract<7:0>(v5946)) & 0x3f))
   t51 = (v5962 ^ v5940)
   t52 = (v5969 * v5927)
   t53 = concat(0x0, (0x1 & ((v5923 == 1) ? 0x1 : 0x0)))
   t54 = (v5976 ^ v5716)
   t55 = concat(0x0, ((v6011 == 1) ? 0x1 : 0x0))
   t56 = (v6017 ^ v6015)
   t57 = (v6019 * v6015)
   t58 = (v6030 >> 0x3c)
   t59 = (v6039 >> 0x20)
   t60 = (v6041 >> (zext<64>(extract<7:0>(v6032)) & 0x3f))
   t61 = (v6048 ^ v6026)
   t62 = (v6055 * v6015)
   t63 = (v6062 ^ v5716)
   t64 = (v6092 - v6084)
   t65 = (v6102 + v6094)
   t66 = zext<?>(v6113)
   t67 = zext<?>(v6116)
   t68 = (v6104 * v6117)
   t69 = (v6135 + v6084)
   t70 = (v6151 ^ v6147)
   t71 = (v6153 * v6147)
   t72 = (v6164 >> 0x3c)
   t73 = (v6173 >> 0x20)
   t74 = (v6175 >> (zext<64>(extract<7:0>(v6166)) & 0x3f))
   t75 = (v6191 ^ v6189)
   t76 = (v6195 * v6189)
   t77 = (v6206 >> 0x3c)
   t78 = (v6215 >> 0x20)
   t79 = (v6217 >> (zext<64>(extract<7:0>(v6208)) & 0x3f))
   t80 = (v6182 ^ v6160)
   t81 = (v6231 * v6147)
   t82 = (v6224 ^ v6202)
   t83 = (v6242 * v6189)
   t84 = (v6286 - v6139)
   t85 = (v6238 ^ v6249)
   t86 = concat(0x7fff001ff2, ((v6328 == 1) ? 0x1 : 0x0))
   t87 = (v6338 ^ v6336)
   t88 = (v6340 * v6336)
   t89 = (v6351 >> 0x3c)
   t90 = (v6360 >> 0x20)
   t91 = (v6362 >> (zext<64>(extract<7:0>(v6353)) & 0x3f))
   t92 = (v6369 ^ v6347)
   t93 = (v6376 * v6336)
   t94 = (v6383 ^ v6249)
   t95 = concat(0xb0278d2eeb26c5, ((v6402 == 1) ? 0x1 : 0x0))
   t96 = (v6412 ^ v6410)
   t97 = (v6414 * v6410)
   t98 = (v6425 >> 0x3c)
   t99 = (v6434 >> 0x20)
  t100 = (v6436 >> (zext<64>(extract<7:0>(v6427)) & 0x3f))
  t101 = (v6443 ^ v6421)
  t102 = (v6450 * v6410)
  t103 = (v6457 ^ v6249)
  t104 = concat(extract<63:8>(v6202), ((v6476 == 1) ? 0x1 : 0x0))
  t105 = (v6486 ^ v6484)
  t106 = (v6488 * v6484)
  t107 = (v6499 >> 0x3c)
  t108 = (v6508 >> 0x20)
  t109 = (v6510 >> (zext<64>(extract<7:0>(v6501)) & 0x3f))
  t110 = (v6517 ^ v6495)
  t111 = (v6524 * v6484)
  t112 = (v6531 ^ v6249)
  t113 = (v6553 - v6139)
  t114 = (v6555 - v6309)
  t115 = (v6613 + v6563)
  t116 = concat(0xb0278d2eeb26c5, (((v6402 == 1) ? 0x1 : 0x0) & ((v6328 == 1) ? 0x1 : 0x0)))
  t117 = concat(0xb0278d2eeb26c5, ((((v6402 == 1) ? 0x1 : 0x0) & ((v6328 == 1) ? 0x1 : 0x0)) & ((v6476 == 1) ? 0x1 : 0x0)))
  t118 = zext<?>(v6857)
  t119 = zext<?>(v6860)
  t120 = (v6615 * v6861)
  t121 = (v6309 + v6868)
  t122 = (v6894 + v6139)
  t123 = (v6904 - v6896)
  t124 = (v7039 - v6139)
  t125 = (v7041 - v6309)
  t126 = (v7049 - v6868)
  t127 = (v7073 + v7065)
  t128 = (v6896 + v2805)
  t129 = (v7099 + v7091)
  t130 = (v7212 * v7214)
  t131 = (v7220 - v7216)
  t132 = (v7222 + v7205)
  t133 = (v7263 - v7216)
  t134 = (v7216 + v7240)
  t135 = concat(0x0, ((v6328 == 1) ? 0x1 : 0x0))
  t136 = concat(0x0, (((v6328 == 1) ? 0x1 : 0x0) & ((v6476 == 1) ? 0x1 : 0x0)))
  t137 = concat(0x0, ((((v6328 == 1) ? 0x1 : 0x0) & ((v6476 == 1) ? 0x1 : 0x0)) & ((v6402 == 1) ? 0x1 : 0x0)))
  t138 = zext<?>(v7480)
  t139 = zext<?>(v7483)
  t140 = zext<?>(v7491)
  t141 = zext<?>(v7499)
  t142 = zext<?>(v7596)
  t143 = zext<?>(v7604)
  t144 = (v7614 * v7584)
  t145 = (v7651 - v7653)
  t146 = (v7670 + v7653)
  t147 = (v7776 + v2975)
  t148 = (v7795 * v7778)
  t149 = (v7802 + v7240)
  t150 = (v7827 | v7829)
  t151 = (v7825 + v7829)
  t152 = (v7838 - v7831)
  t153 = (v7852 & v7850)
  t154 = (v7840 & v7850)
  t155 = (v7868 >> 0x28)
  t156 = zext<?>(v7888)
  t157 = zext<?>(v7904)
  t158 = (v7842 & v7850)
  t159 = zext<?>(v7928)
  t160 = (v7929 << 0x28)
  t161 = (v7937 | v7913)
  t162 = (v7951 - v7944)
  t163 = (v7961 + v7944)
  t164 = (v8023 | v6861)
  t165 = (v8030 | v8037)
  t166 = (v8046 * v8002)
  t167 = (v8065 + v8053)
  t168 = -(v7870)
  t169 = (v8144 - v8146)
  t170 = (v8136 - v8181)
  t171 = (v7870 - v8214)
  t172 = (v7177 * v8251)
  t173 = (v8265 - v8259)
  t174 = (v8251 - v8259)
  t175 = (v8465 - v8457)
  t176 = (v8475 + v8467)
  t177 = (v8477 * v8037)
  t178 = (v8489 - v8457)
  t179 = (v8491 - v8485)
  t180 = (v8509 + v8507)
  t181 = (v8511 * v8519)
  t182 = (v8525 - v8485)
  t183 = (v8533 - v8521)
  t184 = (v8549 + v8541)
  t185 = (v8559 + v8485)
  t186 = (v8567 + v8521)
  t187 = (v8583 + v8575)
  t188 = (v8652 * v8037)
  t189 = (v8642 - v8660)
  t190 = (v8672 + v8664)
  t191 = (v8664 - v8682)
  t192 = (v8694 + v8686)
  t193 = (v8696 * v8519)
  t194 = (v8686 - v8704)
  t195 = (v8716 + v8708)
  t196 = (v8738 + v8730)
  t197 = (v8760 + v8660)
  t198 = (v8768 + v8682)
  t199 = (v8776 + v8704)
  t200 = (v8808 + v8800)
  t201 = (v8810 + v7140)
  t202 = zext<?>(v9024)
  t203 = (v8858 * v9033)
  t204 = (v9039 >> 0x20)
  t205 = (v9048 >> 0x3c)
  t206 = (v9041 >> (zext<64>(extract<7:0>(v9050)) & 0x3f))
  t207 = (v9057 ^ v9035)
  t208 = (v9064 * v9033)
  t209 = (v9071 ^ v9022)
  t210 = (v9099 * v9075)
  t211 = (v9105 ^ v9022)
  t212 = (v9107 ^ v9101)
  t213 = (v9129 * v9075)
  t214 = (v9135 ^ v9131)
  t215 = zext<?>(v9144)
  t216 = zext<?>(v9149)
  t217 = (v9031 & v9027)
  t218 = (v9027 >> 0x3a)
  t219 = zext<?>(v9171)
  t220 = zext<?>(v9174)
  t221 = (v9114 >> 0x2)
  t222 = (v9029 * v9075)
  t223 = (v9193 - v9189)
  t224 = extract<63:56>(v2048)
  t225 = extract<55:48>(v2048)
  t226 = extract<47:40>(v2048)
  t227 = extract<39:32>(v2048)
  t228 = extract<31:24>(v2048)
  t229 = extract<23:16>(v2048)
  t230 = extract<15:8>(v2048)
  t231 = extract<63:56>(v2050)
  t232 = extract<55:48>(v2050)
  t233 = extract<47:40>(v2050)
  t234 = extract<39:32>(v2050)
  t235 = extract<31:24>(v2050)
  t236 = extract<23:16>(v2050)
  t237 = extract<15:8>(v2050)
  t238 = extract<63:56>(v2054)
  t239 = extract<55:48>(v2054)
  t240 = extract<47:40>(v2054)
  t241 = extract<39:32>(v2054)
  t242 = extract<31:24>(v2054)
  t243 = extract<23:16>(v2054)
  t244 = extract<15:8>(v2054)
  t245 = extract<63:56>(v2058)
  t246 = extract<55:48>(v2058)
  t247 = extract<47:40>(v2058)
  t248 = extract<39:32>(v2058)
  t249 = extract<31:24>(v2058)
  t250 = extract<23:16>(v2058)
  t251 = extract<15:8>(v2058)
  t252 = extract<63:56>(v2056)
  t253 = extract<55:48>(v2056)
  t254 = extract<47:40>(v2056)
  t255 = extract<39:32>(v2056)
  t256 = extract<31:24>(v2056)
  t257 = extract<23:16>(v2056)
  t258 = extract<15:8>(v2056)
  t259 = extract<63:56>(v2051)
  t260 = extract<55:48>(v2051)
  t261 = extract<47:40>(v2051)
  t262 = extract<39:32>(v2051)
  t263 = extract<31:24>(v2051)
  t264 = extract<23:16>(v2051)
  t265 = extract<15:8>(v2051)
  t266 = extract<63:56>(v2053)
  t267 = extract<55:48>(v2053)
  t268 = extract<47:40>(v2053)
  t269 = extract<39:32>(v2053)
  t270 = extract<31:24>(v2053)
  t271 = extract<23:16>(v2053)
  t272 = extract<15:8>(v2053)
  t273 = extract<63:56>(v2055)
  t274 = extract<55:48>(v2055)
  t275 = extract<47:40>(v2055)
  t276 = extract<39:32>(v2055)
  t277 = extract<31:24>(v2055)
  t278 = extract<23:16>(v2055)
  t279 = extract<15:8>(v2055)
  t280 = extract<63:56>(v2057)
  t281 = extract<55:48>(v2057)
  t282 = extract<47:40>(v2057)
  t283 = extract<39:32>(v2057)
  t284 = extract<31:24>(v2057)
  t285 = extract<23:16>(v2057)
  t286 = extract<15:8>(v2057)
  t287 = extract<63:56>(v2403)
  t288 = extract<55:48>(v2403)
  t289 = extract<47:40>(v2403)
  t290 = extract<39:32>(v2403)
  t291 = extract<31:24>(v2403)
  t292 = extract<23:16>(v2403)
  t293 = extract<15:8>(v2403)
  t294 = extract<63:56>(v2059)
  t295 = extract<55:48>(v2059)
  t296 = extract<47:40>(v2059)
  t297 = extract<39:32>(v2059)
  t298 = extract<31:24>(v2059)
  t299 = extract<23:16>(v2059)
  t300 = extract<15:8>(v2059)
  t301 = extract<63:56>(v2049)
  t302 = extract<55:48>(v2049)
  t303 = extract<47:40>(v2049)
  t304 = extract<39:32>(v2049)
  t305 = extract<31:24>(v2049)
  t306 = extract<23:16>(v2049)
  t307 = extract<15:8>(v2049)
  t308 = extract<63:56>(v2831)
  t309 = extract<55:48>(v2831)
  t310 = extract<47:40>(v2831)
  t311 = extract<39:32>(v2831)
  t312 = extract<31:24>(v2831)
  t313 = extract<23:16>(v2831)
  t314 = extract<15:8>(v2831)
  t315 = extract<63:56>(v2975)
  t316 = extract<55:48>(v2975)
  t317 = extract<47:40>(v2975)
  t318 = extract<39:32>(v2975)
  t319 = extract<31:24>(v2975)
  t320 = extract<23:16>(v2975)
  t321 = extract<15:8>(v2975)
  t322 = extract<63:56>(v3003)
  t323 = extract<55:48>(v3003)
  t324 = extract<47:40>(v3003)
  t325 = extract<39:32>(v3003)
  t326 = extract<31:24>(v3003)
  t327 = extract<23:16>(v3003)
  t328 = extract<15:8>(v3003)
  t329 = extract<63:56>(v3029)
  t330 = extract<55:48>(v3029)
  t331 = extract<47:40>(v3029)
  t332 = extract<39:32>(v3029)
  t333 = extract<31:24>(v3029)
  t334 = extract<23:16>(v3029)
  t335 = extract<15:8>(v3029)
  t336 = extract<63:56>(v3042)
  t337 = extract<55:48>(v3042)
  t338 = extract<47:40>(v3042)
  t339 = extract<39:32>(v3042)
  t340 = extract<31:24>(v3042)
  t341 = extract<23:16>(v3042)
  t342 = extract<15:8>(v3042)
  t343 = extract<63:56>(v3055)
  t344 = extract<55:48>(v3055)
  t345 = extract<47:40>(v3055)
  t346 = extract<39:32>(v3055)
  t347 = extract<31:24>(v3055)
  t348 = extract<23:16>(v3055)
  t349 = extract<15:8>(v3055)
  t350 = extract<63:56>(v3068)
  t351 = extract<55:48>(v3068)
  t352 = extract<47:40>(v3068)
  t353 = extract<39:32>(v3068)
  t354 = extract<31:24>(v3068)
  t355 = extract<23:16>(v3068)
  t356 = extract<15:8>(v3068)
  t357 = extract<63:56>(v3081)
  t358 = extract<55:48>(v3081)
  t359 = extract<47:40>(v3081)
  t360 = extract<39:32>(v3081)
  t361 = extract<31:24>(v3081)
  t362 = extract<23:16>(v3081)
  t363 = extract<15:8>(v3081)
  t364 = extract<63:56>(v2844)
  t365 = extract<55:48>(v2844)
  t366 = extract<47:40>(v2844)
  t367 = extract<39:32>(v2844)
  t368 = extract<31:24>(v2844)
  t369 = extract<23:16>(v2844)
  t370 = extract<15:8>(v2844)
  t371 = extract<63:56>(v3726)
  t372 = extract<55:48>(v3726)
  t373 = extract<47:40>(v3726)
  t374 = extract<39:32>(v3726)
  t375 = extract<31:24>(v3726)
  t376 = extract<23:16>(v3726)
  t377 = extract<15:8>(v3726)
  t378 = (v5989 - v5996)
  t379 = extract<63:56>(v6066)
  t380 = extract<55:48>(v6066)
  t381 = extract<47:40>(v6066)
  t382 = extract<39:32>(v6066)
  t383 = extract<31:24>(v6066)
  t384 = extract<23:16>(v6066)
  t385 = extract<15:8>(v6066)
  t386 = (0x1 & ((v5923 == 1) ? 0x1 : 0x0))
  t387 = zext<?>(v6112)
  t388 = (extract<31:0>(v6013) & v6113)
  t389 = extract<63:56>(v6117)
  t390 = extract<55:48>(v6117)
  t391 = extract<47:40>(v6117)
  t392 = extract<39:32>(v6117)
  t393 = extract<31:24>(v6116)
  t394 = extract<23:16>(v6116)
  t395 = extract<15:8>(v6116)
  t396 = (v6313 - v6320)
  t397 = ((v6328 == 1) ? 0x1 : 0x0)
  t398 = (v6387 - v6394)
  t399 = ((v6402 == 1) ? 0x1 : 0x0)
  t400 = (v6461 - v6468)
  t401 = ((v6476 == 1) ? 0x1 : 0x0)
  t402 = extract<63:56>(v6535)
  t403 = extract<55:48>(v6535)
  t404 = extract<47:40>(v6535)
  t405 = extract<39:32>(v6535)
  t406 = extract<31:24>(v6535)
  t407 = extract<23:16>(v6535)
  t408 = extract<15:8>(v6535)
  t409 = ((((v6402 == 1) ? 0x1 : 0x0) & ((v6328 == 1) ? 0x1 : 0x0)) & ((v6476 == 1) ? 0x1 : 0x0))
  t410 = zext<?>(v6856)
  t411 = (v6857 & 0x1)
  t412 = extract<63:56>(v6861)
  t413 = extract<55:48>(v6861)
  t414 = extract<47:40>(v6861)
  t415 = extract<39:32>(v6861)
  t416 = extract<31:24>(v6860)
  t417 = extract<23:16>(v6860)
  t418 = extract<15:8>(v6860)
  t419 = extract<63:56>(v7140)
  t420 = extract<55:48>(v7140)
  t421 = extract<47:40>(v7140)
  t422 = extract<39:32>(v7140)
  t423 = extract<31:24>(v7140)
  t424 = extract<23:16>(v7140)
  t425 = extract<15:8>(v7140)
  t426 = extract<63:56>(v7301)
  t427 = extract<55:48>(v7301)
  t428 = extract<47:40>(v7301)
  t429 = extract<39:32>(v7301)
  t430 = extract<31:24>(v7301)
  t431 = extract<23:16>(v7301)
  t432 = extract<15:8>(v7301)
  t433 = ((((v6328 == 1) ? 0x1 : 0x0) & ((v6476 == 1) ? 0x1 : 0x0)) & ((v6402 == 1) ? 0x1 : 0x0))
  t434 = zext<?>(v7479)
  t435 = (v7480 & 0x1)
  t436 = (v7483 | 0x1)
  t437 = (v7491 | v6116)
  t438 = (v6860 & 0xd)
  t439 = (v7596 & 0x1)
  t440 = extract<63:56>(v7625)
  t441 = extract<55:48>(v7625)
  t442 = extract<47:40>(v7625)
  t443 = extract<39:32>(v7625)
  t444 = extract<31:24>(v7625)
  t445 = extract<23:16>(v7625)
  t446 = extract<15:8>(v7625)
  t447 = extract<63:56>(v7674)
  t448 = extract<55:48>(v7674)
  t449 = extract<47:40>(v7674)
  t450 = extract<39:32>(v7674)
  t451 = extract<31:24>(v7674)
  t452 = extract<23:16>(v7674)
  t453 = extract<15:8>(v7674)
  t454 = extract<63:56>(v7806)
  t455 = extract<55:48>(v7806)
  t456 = extract<47:40>(v7806)
  t457 = extract<39:32>(v7806)
  t458 = extract<31:24>(v7806)
  t459 = extract<23:16>(v7806)
  t460 = extract<15:8>(v7806)
  t461 = (0x5abede | extract<31:0>(v7872))
  t462 = (v7861 - v7854)
  t463 = ((0x5abede + extract<31:0>(v7872)) + zext<?>(v7898))
  t464 = (v7861 - v7913)
  t465 = (v7904 - (v7888 + zext<?>(v7922)))
  t466 = extract<63:56>(v7965)
  t467 = extract<55:48>(v7965)
  t468 = extract<47:40>(v7965)
  t469 = extract<39:32>(v7965)
  t470 = extract<31:24>(v7965)
  t471 = extract<23:16>(v7965)
  t472 = extract<15:8>(v7965)
  t473 = extract<63:56>(v8073)
  t474 = extract<55:48>(v8073)
  t475 = extract<47:40>(v8073)
  t476 = extract<39:32>(v8073)
  t477 = extract<31:24>(v8073)
  t478 = extract<23:16>(v8073)
  t479 = extract<15:8>(v8073)
  t480 = extract<63:56>(v8106)
  t481 = extract<55:48>(v8106)
  t482 = extract<47:40>(v8106)
  t483 = extract<39:32>(v8106)
  t484 = extract<31:24>(v8106)
  t485 = extract<23:16>(v8106)
  t486 = extract<15:8>(v8106)
  t487 = extract<63:56>(v8162)
  t488 = extract<55:48>(v8162)
  t489 = extract<47:40>(v8162)
  t490 = extract<39:32>(v8162)
  t491 = extract<31:24>(v8162)
  t492 = extract<23:16>(v8162)
  t493 = extract<15:8>(v8162)
  t494 = extract<63:56>(v8195)
  t495 = extract<55:48>(v8195)
  t496 = extract<47:40>(v8195)
  t497 = extract<39:32>(v8195)
  t498 = extract<31:24>(v8195)
  t499 = extract<23:16>(v8195)
  t500 = extract<15:8>(v8195)
  t501 = extract<63:56>(v8228)
  t502 = extract<55:48>(v8228)
  t503 = extract<47:40>(v8228)
  t504 = extract<39:32>(v8228)
  t505 = extract<31:24>(v8228)
  t506 = extract<23:16>(v8228)
  t507 = extract<15:8>(v8228)
  t508 = extract<63:56>(v8331)
  t509 = extract<55:48>(v8331)
  t510 = extract<47:40>(v8331)
  t511 = extract<39:32>(v8331)
  t512 = extract<31:24>(v8331)
  t513 = extract<23:16>(v8331)
  t514 = extract<15:8>(v8331)
  t515 = extract<63:56>(v8597)
  t516 = extract<55:48>(v8597)
  t517 = extract<47:40>(v8597)
  t518 = extract<39:32>(v8597)
  t519 = extract<31:24>(v8597)
  t520 = extract<23:16>(v8597)
  t521 = extract<15:8>(v8597)
  t522 = extract<63:56>(v8888)
  t523 = extract<55:48>(v8888)
  t524 = extract<47:40>(v8888)
  t525 = extract<39:32>(v8888)
  t526 = extract<31:24>(v8888)
  t527 = extract<23:16>(v8888)
  t528 = extract<15:8>(v8888)
  t529 = extract<63:56>(v8864)
  t530 = extract<55:48>(v8864)
  t531 = extract<47:40>(v8864)
  t532 = extract<39:32>(v8864)
  t533 = extract<31:24>(v8864)
  t534 = extract<23:16>(v8864)
  t535 = extract<15:8>(v8864)
  t536 = extract<63:56>(v8872)
  t537 = extract<55:48>(v8872)
  t538 = extract<47:40>(v8872)
  t539 = extract<39:32>(v8872)
  t540 = extract<31:24>(v8872)
  t541 = extract<23:16>(v8872)
  t542 = extract<15:8>(v8872)
  t543 = extract<63:56>(v8904)
  t544 = extract<55:48>(v8904)
  t545 = extract<47:40>(v8904)
  t546 = extract<39:32>(v8904)
  t547 = extract<31:24>(v8904)
  t548 = extract<23:16>(v8904)
  t549 = extract<15:8>(v8904)
  t550 = extract<63:56>(v8894)
  t551 = extract<55:48>(v8894)
  t552 = extract<47:40>(v8894)
  t553 = extract<39:32>(v8894)
  t554 = extract<31:24>(v8894)
  t555 = extract<23:16>(v8894)
  t556 = extract<15:8>(v8894)
  t557 = extract<63:56>(v8902)
  t558 = extract<55:48>(v8902)
  t559 = extract<47:40>(v8902)
  t560 = extract<39:32>(v8902)
  t561 = extract<31:24>(v8902)
  t562 = extract<23:16>(v8902)
  t563 = extract<15:8>(v8902)
  t564 = extract<31:0>(v8908)
  t565 = (extract<31:0>(v9075) * 0x6efe)
  t566 = (v9144 ^ 0x611e)
  t567 = extract<31:0>(v9114)
  t568 = (v9171 & 0x3)
  t569 = extract<63:56>(v9157)
  t570 = extract<55:48>(v9157)
  t571 = extract<47:40>(v9157)
  t572 = extract<39:32>(v9157)
  t573 = extract<31:24>(v9157)
  t574 = extract<23:16>(v9157)
  t575 = extract<15:8>(v9157)
  t576 = extract<63:56>(v9164)
  t577 = extract<55:48>(v9164)
  t578 = extract<47:40>(v9164)
  t579 = extract<39:32>(v9164)
  t580 = extract<31:24>(v9164)
  t581 = extract<23:16>(v9164)
  t582 = extract<15:8>(v9164)
  t583 = extract<7:0>(v9157)
  t584 = (0x2 * extract<7:0>(v9157))
  t585 = (0x3 * extract<7:0>(v9157))
  t586 = (0x4 * extract<7:0>(v9157))
  t587 = (0x5 * extract<7:0>(v9157))
  t588 = (0x6 * extract<7:0>(v9157))
  t589 = (0x7 * extract<7:0>(v9157))
  t590 = (0x8 * extract<7:0>(v9157))
  t591 = (0x9 * extract<7:0>(v9157))
  t592 = (0xa * extract<7:0>(v9157))
  t593 = (0xb * extract<7:0>(v9157))
  t594 = (0xc * extract<7:0>(v9157))
  t595 = (0xd * extract<7:0>(v9157))
  t596 = (0xe * extract<7:0>(v9157))
  t597 = (0xf * extract<7:0>(v9157))
  t598 = (0x10 * extract<7:0>(v9157))
  t599 = (0x11 * extract<7:0>(v9157))
  t600 = (0x12 * extract<7:0>(v9157))
  t601 = (0x13 * extract<7:0>(v9157))
  t602 = (0x14 * extract<7:0>(v9157))
  t603 = (0x15 * extract<7:0>(v9157))
  t604 = (0x16 * extract<7:0>(v9157))
  t605 = (0x17 * extract<7:0>(v9157))
  t606 = (0x18 * extract<7:0>(v9157))
  t607 = (0x19 * extract<7:0>(v9157))
  t608 = (0x1a * extract<7:0>(v9157))
  t609 = (0x1b * extract<7:0>(v9157))
  t610 = (0x1c * extract<7:0>(v9157))
  t611 = (0x1d * extract<7:0>(v9157))
  t612 = (0x1e * extract<7:0>(v9157))
  t613 = (0x1f * extract<7:0>(v9157))
  t614 = (0x20 * extract<7:0>(v9157))
  t615 = (0x21 * extract<7:0>(v9157))
  t616 = (0x22 * extract<7:0>(v9157))
  t617 = (0x23 * extract<7:0>(v9157))
  t618 = (0x24 * extract<7:0>(v9157))
  t619 = (0x25 * extract<7:0>(v9157))
  t620 = (0x26 * extract<7:0>(v9157))
  t621 = (0x27 * extract<7:0>(v9157))
  t622 = (0x28 * extract<7:0>(v9157))
  t623 = (0x29 * extract<7:0>(v9157))
  t624 = (0x2a * extract<7:0>(v9157))
  t625 = (0x2b * extract<7:0>(v9157))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141786478: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1428a1733: mov rbp, rsp
    rbp = v2770;

    // 0x1428a1749: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1428a1760: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1428a176c: mov r10, qword ptr [r12 + 0x50]
    r10 = v2054;

    // 0x1428a1771: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1428a178b: mov rbx, rcx
    rbx = v2865;

    // 0x1428a1795: mov rcx, rax
    rcx = v2869;

    // 0x1428a1798: mov r9, rax
    r9 = v2869;

    // 0x1428a179b: sub rcx, r10
    rcx = t1;

    // 0x1428a17ab: mov rdx, rcx
    rdx = v2875;

    // 0x1428a17ae: sub rdx, rax
    rdx = t2;

    // 0x1428a17bb: add rsi, rdx
    rsi = t3;

    // 0x1428a17ca: imul rsi, rbx
    rsi = v2904;

    // 0x1428a17ce: add rax, r10
    rax = t4;

    // 0x1428a17d1: add rax, rsi
    rax = t5;

    // 0x1428a17d4: mov rdx, rbx
    rdx = v2867;

    // 0x1428a17d7: imul rdx, rcx
    rdx = v2875;

    // 0x1428a17ee: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1428a17fd: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x1428a1805: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1428a1811: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x1428a1820: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x1428a182c: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x1428a183b: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x1428a184a: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x1428a1859: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1428a1868: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x1428a1895: mov r14, qword ptr [r12 + 8]
    r14 = v2048;

    // 0x1428a18bb: mov rdi, rcx
    rdi = v2875;

    // 0x1428a18be: sub rdi, rax
    rdi = t6;

    // 0x1428a18cb: add r8, rdi
    r8 = t7;

    // 0x1428a18ce: imul r8, rbx
    r8 = v3149;

    // 0x1428a18d2: add rax, r10
    rax = t8;

    // 0x1428a18d5: add rax, r8
    rax = t9;

    // 0x1428a18f4: mov rdi, rcx
    rdi = v2875;

    // 0x1428a18f7: sub rdi, rax
    rdi = t10;

    // 0x1428a1904: add r8, rdi
    r8 = t11;

    // 0x1428a1907: imul r8, rbx
    r8 = v3202;

    // 0x1428a190b: add rax, r10
    rax = t12;

    // 0x1428a190e: add rax, r8
    rax = t13;

    // 0x1428a192d: mov rax, r9
    rax = v2873;

    // 0x1428a1933: mov r8, rax
    r8 = v3245;

    // 0x1428a1946: imul r9, rbx
    r9 = v3265;

    // 0x1428a196d: mov r8, rax
    r8 = v3245;

    // 0x1428a1980: imul r9, rbx
    r9 = v3335;

    // 0x1428a19a7: mov r8, rax
    r8 = v3245;

    // 0x1428a19ba: imul r9, rbx
    r9 = v3405;

    // 0x1428a19e1: mov r8, rax
    r8 = v3245;

    // 0x1428a19f4: imul r9, rbx
    r9 = v3475;

    // 0x1428a1a35: sub rcx, rdx
    rcx = t14;

    // 0x1428a1a42: add rdi, rcx
    rdi = t15;

    // 0x1428a1a45: imul rdi, rbx
    rdi = v3576;

    // 0x1428a1a49: add rdx, r10
    rdx = t16;

    // 0x1428a1a4c: add rdx, rdi
    rdx = t17;

    // 0x1428a1a79: mov rdx, rax
    rdx = v3245;

    // 0x1428a1a8c: imul rdi, rbx
    rdi = v3649;

    // 0x1428a1abe: add r14, rdx
    r14 = t18;

    // 0x1428a1b12: mov rdx, rax
    rdx = v3245;

    // 0x1428a1b25: imul rdi, rbx
    rdi = v3827;

    // 0x1428a1b4b: mov rdx, rax
    rdx = v3245;

    // 0x1428a1b5e: imul rdi, rbx
    rdi = v3897;

    // 0x1428a1b84: mov rdx, rax
    rdx = v3245;

    // 0x1428a1b97: imul rdi, rbx
    rdi = v3967;

    // 0x1428a1bbd: mov rdx, rax
    rdx = v3245;

    // 0x1428a1bd0: imul rdi, rbx
    rdi = v4037;

    // 0x1428a1bfa: mov rdx, rax
    rdx = v3245;

    // 0x1428a1c0d: imul rdi, rbx
    rdi = v4118;

    // 0x1428a1c9c: mov rax, rdx
    rax = v4267;

    // 0x1428a1c9f: or rax, rsi
    rax = v4186;

    // 0x1428a1ca9: add rdi, rcx
    rdi = v4311;

    // 0x1428a1cc0: mov rcx, r12
    rcx = v4336;

    // 0x1428a1ce8: mov r14, rsi
    r14 = v4377;

    // 0x1428a1ceb: xor r14, rbx
    r14 = v4379;

    // 0x1428a1cf2: mov rcx, r14
    rcx = v4390;

    // 0x1428a1cf9: mov r10, r14
    r10 = v4390;

    // 0x1428a1d10: mov r13, rsi
    r13 = v4377;

    // 0x1428a1d13: xor r13, r14
    r13 = v4426;

    // 0x1428a1d1a: mov rcx, r13
    rcx = v4437;

    // 0x1428a1d21: mov rdx, r13
    rdx = v4437;

    // 0x1428a1d28: shr rdx, cl
    rdx = v4452;

    // 0x1428a1d4a: mov r14, rsi
    r14 = v4377;

    // 0x1428a1d4d: xor r14, rbx
    r14 = v4488;

    // 0x1428a1d54: mov rcx, r14
    rcx = v4510;

    // 0x1428a1d5b: mov r13, r14
    r13 = v4510;

    // 0x1428a1d99: or r10, rcx
    r10 = v4541;

    // 0x1428a1daf: xor rsi, r10
    rsi = v4621;

    // 0x1428a1db6: mov rcx, rsi
    rcx = v4630;

    // 0x1428a1dbd: mov r14, rsi
    r14 = v4630;

    // 0x1428a1dc4: shr r14, cl
    r14 = v4645;

    // 0x1428a1e0f: imul r9, rax
    r9 = v4369;

    // 0x1428a1e23: mov r10, qword ptr [rbp - 0x30]
    r10 = v2990;

    // 0x1428a1e2a: mov rdi, r12
    rdi = v4768;

    // 0x1428a1e57: imul r9, rax
    r9 = v4788;

    // 0x1428a1e8b: imul r9, rax
    r9 = v4855;

    // 0x1428a1e8f: mov rsi, rax
    rsi = v4738;

    // 0x1428a1ea6: mov r12, r11
    r12 = v4588;

    // 0x1428a1eb9: mov r11, qword ptr [rbp - 0x20]
    r11 = v4216;

    // 0x1428a1ebd: imul rax, r11
    rax = v4927;

    // 0x1428a1ed4: mov r13, rax
    r13 = v4937;

    // 0x1428a1f0e: mov rax, qword ptr [rbp - 0x10]
    rax = v4340;

    // 0x1428a1f25: mov r12, qword ptr [rbp - 0x58]
    r12 = v4186;

    // 0x1428a1f67: imul r8, r11
    r8 = v4997;

    // 0x1428a1f85: imul r10, rsi
    r10 = v5026;

    // 0x1428a1f8c: mov r10, rax
    r10 = v5161;

    // 0x1428a1fce: add rcx, rdx
    rcx = v5217;

    // 0x1428a1fe2: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3016;

    // 0x1428a1fe6: mov rsi, rdx
    rsi = v5250;

    // 0x1428a1fe9: xor rsi, rax
    rsi = v5248;

    // 0x1428a1ff0: mov rcx, rsi
    rcx = v5261;

    // 0x1428a1ff7: mov r9, rsi
    r9 = v5261;

    // 0x1428a200b: mov r8, rdx
    r8 = v5250;

    // 0x1428a200e: mov r11, rdx
    r11 = v5250;

    // 0x1428a2011: xor r8, rdi
    r8 = v5290;

    // 0x1428a2018: mov rcx, r8
    rcx = v5303;

    // 0x1428a201f: mov rdx, r8
    rdx = v5303;

    // 0x1428a2041: mov rsi, r11
    rsi = v5294;

    // 0x1428a2044: xor rsi, rax
    rsi = v5354;

    // 0x1428a204b: mov rcx, rsi
    rcx = v5365;

    // 0x1428a2052: mov rdi, rsi
    rdi = v5365;

    // 0x1428a20b2: mov rdi, r11
    rdi = v5294;

    // 0x1428a20b5: xor rdi, rsi
    rdi = v5498;

    // 0x1428a20bc: mov rcx, rdi
    rcx = v5509;

    // 0x1428a20c3: mov r8, rdi
    r8 = v5509;

    // 0x1428a20f6: mov rdi, r11
    rdi = v5294;

    // 0x1428a20f9: xor rdi, rsi
    rdi = v5572;

    // 0x1428a2100: mov rcx, rdi
    rcx = v5583;

    // 0x1428a2107: mov r8, rdi
    r8 = v5583;

    // 0x1428a2143: mov r9, qword ptr [rbp - 0x98]
    r9 = v3068;

    // 0x1428a214a: mov r8, r9
    r8 = v5669;

    // 0x1428a214d: xor r8, rdi
    r8 = t19;

    // 0x1428a2150: imul r8, rdi
    r8 = t20;

    // 0x1428a2154: mov rcx, r8
    rcx = v5680;

    // 0x1428a2157: shr rcx, 0x3c
    rcx = t21;

    // 0x1428a215b: mov rdx, r8
    rdx = v5680;

    // 0x1428a215e: shr rdx, 0x20
    rdx = t22;

    // 0x1428a2162: shr rdx, cl
    rdx = t23;

    // 0x1428a2165: xor rdx, r8
    rdx = t24;

    // 0x1428a2168: imul rdx, rdi
    rdx = t25;

    // 0x1428a2176: mov r8, r9
    r8 = v5669;

    // 0x1428a2179: mov r10, r9
    r10 = v5669;

    // 0x1428a217c: xor r8, rdi
    r8 = t26;

    // 0x1428a217f: imul r8, rdi
    r8 = t27;

    // 0x1428a2183: mov rcx, r8
    rcx = v5733;

    // 0x1428a2186: shr rcx, 0x3c
    rcx = t28;

    // 0x1428a218a: mov r9, r8
    r9 = v5733;

    // 0x1428a218d: shr r9, 0x20
    r9 = t29;

    // 0x1428a2191: shr r9, cl
    r9 = t30;

    // 0x1428a2194: xor r9, r8
    r9 = t31;

    // 0x1428a2197: imul r9, rdi
    r9 = t32;

    // 0x1428a219b: xor r9, rdx
    r9 = t33;

    // 0x1428a21a8: xor r8, r9
    r8 = t34;

    // 0x1428a21b5: mov r9, r10
    r9 = v5724;

    // 0x1428a21b8: mov rbx, r10
    rbx = v5724;

    // 0x1428a21bb: xor r9, rdi
    r9 = t35;

    // 0x1428a21be: imul r9, rdi
    r9 = t36;

    // 0x1428a21c2: mov rcx, r9
    rcx = v5802;

    // 0x1428a21c5: shr rcx, 0x3c
    rcx = t37;

    // 0x1428a21c9: mov r10, r9
    r10 = v5802;

    // 0x1428a21cc: shr r10, 0x20
    r10 = t38;

    // 0x1428a21d0: shr r10, cl
    r10 = t39;

    // 0x1428a21d3: xor r10, r9
    r10 = t40;

    // 0x1428a21d6: imul r10, rdi
    r10 = t41;

    // 0x1428a21da: xor r10, rdx
    r10 = t42;

    // 0x1428a21e7: xor rcx, r10
    rcx = t43;

    // 0x1428a21ff: mov r11, qword ptr [rbp - 0x78]
    r11 = v2867;

    // 0x1428a2217: sub rdi, rax
    rdi = v5904;

    // 0x1428a221a: imul rdi, rsi
    rdi = v5906;

    // 0x1428a221e: or rcx, r8
    rcx = t44;

    // 0x1428a2221: sete sil
    rsi = t45;

    // 0x1428a222f: mov r9, rbx
    r9 = v5793;

    // 0x1428a2232: mov r12, rbx
    r12 = v5793;

    // 0x1428a2235: xor r9, r8
    r9 = t46;

    // 0x1428a2238: imul r9, r8
    r9 = t47;

    // 0x1428a223c: mov rcx, r9
    rcx = v5940;

    // 0x1428a223f: shr rcx, 0x3c
    rcx = t48;

    // 0x1428a2243: mov r10, r9
    r10 = v5940;

    // 0x1428a2246: shr r10, 0x20
    r10 = t49;

    // 0x1428a224a: shr r10, cl
    r10 = t50;

    // 0x1428a224d: xor r10, r9
    r10 = t51;

    // 0x1428a2250: imul r10, r8
    r10 = t52;

    // 0x1428a2257: and bl, sil
    rbx = t53;

    // 0x1428a225a: xor r10, rdx
    r10 = t54;

    // 0x1428a226d: sete r9b
    r9 = t55;

    // 0x1428a227b: mov r8, r12
    r8 = v5931;

    // 0x1428a227e: xor r8, rsi
    r8 = t56;

    // 0x1428a2281: imul r8, rsi
    r8 = t57;

    // 0x1428a2285: mov rcx, r8
    rcx = v6026;

    // 0x1428a2288: shr rcx, 0x3c
    rcx = t58;

    // 0x1428a228c: mov r10, r8
    r10 = v6026;

    // 0x1428a228f: shr r10, 0x20
    r10 = t59;

    // 0x1428a2293: shr r10, cl
    r10 = t60;

    // 0x1428a2296: xor r10, r8
    r10 = t61;

    // 0x1428a2299: imul r10, rsi
    r10 = t62;

    // 0x1428a229d: xor r10, rdx
    r10 = t63;

    // 0x1428a22a7: add rdi, rax
    rdi = v5914;

    // 0x1428a22aa: mov rax, r10
    rax = v6066;

    // 0x1428a22ad: sub rax, rdi
    rax = t64;

    // 0x1428a22ba: add r11, rax
    r11 = t65;

    // 0x1428a22bd: movzx eax, bl
    rax = t66;

    // 0x1428a22c0: and r9d, eax
    r9 = t67;

    // 0x1428a22c7: imul r11, r9
    r11 = t68;

    // 0x1428a22cb: add r11, rdi
    r11 = t69;

    // 0x1428a22d8: mov rax, qword ptr [rbp - 0xa0]
    rax = v2975;

    // 0x1428a22df: mov r8, rax
    r8 = v6149;

    // 0x1428a22e2: xor r8, rdx
    r8 = t70;

    // 0x1428a22e5: imul r8, rdx
    r8 = t71;

    // 0x1428a22e9: mov rcx, r8
    rcx = v6160;

    // 0x1428a22ec: shr rcx, 0x3c
    rcx = t72;

    // 0x1428a22f0: mov rdi, r8
    rdi = v6160;

    // 0x1428a22f3: shr rdi, 0x20
    rdi = t73;

    // 0x1428a22f7: shr rdi, cl
    rdi = t74;

    // 0x1428a2304: mov r10, rax
    r10 = v6149;

    // 0x1428a2307: mov rsi, rax
    rsi = v6149;

    // 0x1428a230a: xor r10, r9
    r10 = t75;

    // 0x1428a230d: imul r10, r9
    r10 = t76;

    // 0x1428a2311: mov rcx, r10
    rcx = v6202;

    // 0x1428a2314: shr rcx, 0x3c
    rcx = t77;

    // 0x1428a2318: mov rax, r10
    rax = v6202;

    // 0x1428a231b: shr rax, 0x20
    rax = t78;

    // 0x1428a231f: shr rax, cl
    rax = t79;

    // 0x1428a2322: xor rdi, r8
    rdi = t80;

    // 0x1428a2325: imul rdi, rdx
    rdi = t81;

    // 0x1428a2329: xor rax, r10
    rax = t82;

    // 0x1428a232c: imul rax, r9
    rax = t83;

    // 0x1428a233d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4216;

    // 0x1428a234e: sub r15, r11
    r15 = t84;

    // 0x1428a235b: imul r15, rcx
    r15 = v6288;

    // 0x1428a235f: xor rdi, rax
    rdi = t85;

    // 0x1428a236f: sete r13b
    r13 = t86;

    // 0x1428a2381: mov r8, rsi
    r8 = v6193;

    // 0x1428a2384: xor r8, rdi
    r8 = t87;

    // 0x1428a2387: imul r8, rdi
    r8 = t88;

    // 0x1428a238b: mov rcx, r8
    rcx = v6347;

    // 0x1428a238e: shr rcx, 0x3c
    rcx = t89;

    // 0x1428a2392: mov r9, r8
    r9 = v6347;

    // 0x1428a2395: shr r9, 0x20
    r9 = t90;

    // 0x1428a2399: shr r9, cl
    r9 = t91;

    // 0x1428a239c: xor r9, r8
    r9 = t92;

    // 0x1428a239f: imul r9, rdi
    r9 = t93;

    // 0x1428a23a3: xor r9, rax
    r9 = t94;

    // 0x1428a23b3: sete r14b
    r14 = t95;

    // 0x1428a23c5: mov r8, rsi
    r8 = v6193;

    // 0x1428a23c8: xor r8, rdi
    r8 = t96;

    // 0x1428a23cb: imul r8, rdi
    r8 = t97;

    // 0x1428a23cf: mov rcx, r8
    rcx = v6421;

    // 0x1428a23d2: shr rcx, 0x3c
    rcx = t98;

    // 0x1428a23d6: mov r9, r8
    r9 = v6421;

    // 0x1428a23d9: shr r9, 0x20
    r9 = t99;

    // 0x1428a23dd: shr r9, cl
    r9 = t100;

    // 0x1428a23e0: xor r9, r8
    r9 = t101;

    // 0x1428a23e3: imul r9, rdi
    r9 = t102;

    // 0x1428a23e7: xor r9, rax
    r9 = t103;

    // 0x1428a23f7: sete r10b
    r10 = t104;

    // 0x1428a2409: mov r8, rsi
    r8 = v6193;

    // 0x1428a240c: xor r8, rdi
    r8 = t105;

    // 0x1428a240f: imul r8, rdi
    r8 = t106;

    // 0x1428a2413: mov rcx, r8
    rcx = v6495;

    // 0x1428a2416: shr rcx, 0x3c
    rcx = t107;

    // 0x1428a241a: mov rdx, r8
    rdx = v6495;

    // 0x1428a241d: shr rdx, 0x20
    rdx = t108;

    // 0x1428a2421: shr rdx, cl
    rdx = t109;

    // 0x1428a2424: xor rdx, r8
    rdx = t110;

    // 0x1428a2427: imul rdx, rdi
    rdx = t111;

    // 0x1428a242b: xor rdx, rax
    rdx = t112;

    // 0x1428a2435: mov r8, rdx
    r8 = v6535;

    // 0x1428a2438: sub r8, r11
    r8 = t113;

    // 0x1428a243b: sub r8, r15
    r8 = t114;

    // 0x1428a2448: mov r12, qword ptr [rbp - 0x50]
    r12 = v3016;

    // 0x1428a244c: mov rbx, r12
    rbx = v6573;

    // 0x1428a244f: xor rbx, r9
    rbx = v6571;

    // 0x1428a2456: mov rcx, rbx
    rcx = v6584;

    // 0x1428a245d: mov rdx, rbx
    rdx = v6584;

    // 0x1428a2471: add rdi, r8
    rdi = t115;

    // 0x1428a2485: mov r9, r12
    r9 = v6573;

    // 0x1428a2488: xor r9, r8
    r9 = v6634;

    // 0x1428a248f: mov rcx, r9
    rcx = v6645;

    // 0x1428a2496: mov rbx, r9
    rbx = v6645;

    // 0x1428a24c1: mov rax, r12
    rax = v6573;

    // 0x1428a24c4: xor rax, rbx
    rax = v6701;

    // 0x1428a24cb: mov rcx, rax
    rcx = v6712;

    // 0x1428a24d2: mov r9, rax
    r9 = v6712;

    // 0x1428a24f0: mov rax, r12
    rax = v6573;

    // 0x1428a24f3: xor rax, rsi
    rax = v6759;

    // 0x1428a24fa: mov rcx, rax
    rcx = v6770;

    // 0x1428a2501: mov rbx, rax
    rbx = v6770;

    // 0x1428a2532: and r14b, r13b
    r14 = t116;

    // 0x1428a2535: and r14b, r10b
    r14 = t117;

    // 0x1428a2538: movzx r14d, r14b
    r14 = t118;

    // 0x1428a253c: and r14d, dword ptr [rbp - 0x20]
    r14 = t119;

    // 0x1428a2540: imul rdi, r14
    rdi = t120;

    // 0x1428a2548: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4186;

    // 0x1428a2551: lea r8, [r15 + rdi]
    r8 = t121;

    // 0x1428a2555: add r8, r11
    r8 = t122;

    // 0x1428a2562: sub r9, r8
    r9 = t123;

    // 0x1428a2576: mov rax, qword ptr [rbp - 0x18]
    rax = v5405;

    // 0x1428a257a: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5097;

    // 0x1428a2597: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4377;

    // 0x1428a259e: xor rsi, rdx
    rsi = v6964;

    // 0x1428a25a5: mov rcx, rsi
    rcx = v6975;

    // 0x1428a25ac: mov r13, rsi
    r13 = v6975;

    // 0x1428a25b6: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5120;

    // 0x1428a25bd: mov rax, qword ptr [rbp - 0xd8]
    rax = v5229;

    // 0x1428a25c4: mov r12, qword ptr [rbp - 0xd0]
    r12 = v5420;

    // 0x1428a25da: mov rcx, r13
    rcx = v7032;

    // 0x1428a25dd: sub rcx, r11
    rcx = t124;

    // 0x1428a25e0: sub rcx, r15
    rcx = t125;

    // 0x1428a25e3: sub rcx, rdi
    rcx = t126;

    // 0x1428a25e6: sub rcx, r9
    rcx = v7057;

    // 0x1428a25f3: add rdx, rcx
    rdx = t127;

    // 0x1428a25f6: add r8, qword ptr [rbp - 0xb0]
    r8 = t128;

    // 0x1428a25fd: add r8, r9
    r8 = v7083;

    // 0x1428a260a: add rax, r8
    rax = t129;

    // 0x1428a260d: mov r12, qword ptr [rbp - 0x28]
    r12 = v4738;

    // 0x1428a261f: add rax, rdx
    rax = v7101;

    // 0x1428a2632: or r15, qword ptr [rbp - 0x118]
    r15 = v4267;

    // 0x1428a2639: or r15, r14
    r15 = v6861;

    // 0x1428a263c: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2846;

    // 0x1428a2648: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5067;

    // 0x1428a2652: mov rcx, r15
    rcx = v7177;

    // 0x1428a2655: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3726;

    // 0x1428a265c: imul rcx, rsi
    rcx = t130;

    // 0x1428a2660: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3707;

    // 0x1428a2667: sub r8, rcx
    r8 = t131;

    // 0x1428a266a: add r8, rdx
    r8 = t132;

    // 0x1428a2684: mov rdx, rsi
    rdx = v7214;

    // 0x1428a2687: sub rdx, rcx
    rdx = t133;

    // 0x1428a268a: sub rdx, r8
    rdx = v7265;

    // 0x1428a268d: add rcx, rdi
    rcx = t134;

    // 0x1428a2690: add rcx, r8
    rcx = v7281;

    // 0x1428a2697: add rcx, rdx
    rcx = v7289;

    // 0x1428a269a: mov r12, qword ptr [rbp - 0x148]
    r12 = v2673;

    // 0x1428a26b4: mov rdi, qword ptr [rbp - 0x150]
    rdi = v2818;

    // 0x1428a26bb: sub rdi, r14
    rdi = v7337;

    // 0x1428a26c3: mov r11, qword ptr [rbp - 0x158]
    r11 = v2792;

    // 0x1428a26ca: sbb r11, r8
    r11 = v7349;

    // 0x1428a26df: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4186;

    // 0x1428a26ee: mov rax, qword ptr [rbp - 0x20]
    rax = v4216;

    // 0x1428a2708: mov dl, byte ptr [rbp - 2]
    rdx = t135;

    // 0x1428a270b: and dl, byte ptr [rbp - 1]
    rdx = t136;

    // 0x1428a270e: and dl, byte ptr [rbp - 3]
    rdx = t137;

    // 0x1428a2711: movzx ebx, dl
    rbx = t138;

    // 0x1428a2714: and ebx, eax
    rbx = t139;

    // 0x1428a2716: or ebx, ecx
    rbx = t140;

    // 0x1428a2718: or ebx, dword ptr [rbp - 0x80]
    rbx = t141;

    // 0x1428a271b: or ebx, esi
    rbx = t141;

    // 0x1428a271d: mov rcx, r11
    rcx = v7351;

    // 0x1428a2724: mov rax, rbx
    rax = v7507;

    // 0x1428a272a: add rdx, rcx
    rdx = v7516;

    // 0x1428a272d: add rax, r14
    rax = v7335;

    // 0x1428a2741: mov rcx, qword ptr [rbp - 0x170]
    rcx = v2831;

    // 0x1428a2748: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6949;

    // 0x1428a274c: sub rcx, rdx
    rcx = v7580;

    // 0x1428a2753: mov eax, r15d
    rax = t119;

    // 0x1428a2756: and eax, edi
    rax = t142;

    // 0x1428a2758: and eax, 1
    rax = t143;

    // 0x1428a275b: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7118;

    // 0x1428a275f: or eax, esi
    rax = t143;

    // 0x1428a2761: imul rax, rcx
    rax = t144;

    // 0x1428a2765: add rax, rdx
    rax = v7621;

    // 0x1428a2770: mov rax, qword ptr [rbp - 0x140]
    rax = v2844;

    // 0x1428a2777: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5050;

    // 0x1428a277e: sub rax, rcx
    rax = t145;

    // 0x1428a2781: or rdi, rsi
    rdi = v7644;

    // 0x1428a2784: imul rax, rdi
    rax = v7655;

    // 0x1428a2788: add rax, rcx
    rax = t146;

    // 0x1428a2795: mov rdx, qword ptr [rbp - 0x160]
    rdx = v2962;

    // 0x1428a279c: sub rdx, r8
    rdx = v7686;

    // 0x1428a27a4: mov rcx, qword ptr [rbp - 0x168]
    rcx = v2912;

    // 0x1428a27ab: sbb rcx, r9
    rcx = v7698;

    // 0x1428a27b3: mov rax, rbx
    rax = v7507;

    // 0x1428a27bd: add rdx, rcx
    rdx = v7726;

    // 0x1428a27c0: add rax, r8
    rax = v7684;

    // 0x1428a27d0: mov rax, qword ptr [rbp - 0xa8]
    rax = v3707;

    // 0x1428a27d7: add rax, qword ptr [rbp - 0xa0]
    rax = t147;

    // 0x1428a27de: or rsi, qword ptr [rbp - 0x10]
    rsi = v6914;

    // 0x1428a27e2: mov rdx, rsi
    rdx = v7786;

    // 0x1428a27e5: or rdx, r15
    rdx = v7177;

    // 0x1428a27e8: imul rdx, rax
    rdx = t148;

    // 0x1428a27ec: add rdx, qword ptr [rbp - 0x40]
    rdx = t149;

    // 0x1428a27f8: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5067;

    // 0x1428a27ff: mov r10, rdx
    r10 = v7825;

    // 0x1428a2802: mov rax, qword ptr [rbp - 0x178]
    rax = v3029;

    // 0x1428a2809: or r10, rax
    r10 = t150;

    // 0x1428a280c: lea r8, [rdx + rax]
    r8 = t151;

    // 0x1428a2810: mov r9, r8
    r9 = v7838;

    // 0x1428a2813: sub r8, r10
    r8 = t152;

    // 0x1428a2820: mov r10, rax
    r10 = v7829;

    // 0x1428a2823: and r10, r14
    r10 = t153;

    // 0x1428a2826: and r9, r14
    r9 = t154;

    // 0x1428a2829: mov r11, rax
    r11 = v7829;

    // 0x1428a282c: mov rcx, rax
    rcx = v7829;

    // 0x1428a282f: shr r11, 0x28
    r11 = t155;

    // 0x1428a2839: or eax, r11d
    rax = t156;

    // 0x1428a283f: adc edx, r11d
    rdx = t157;

    // 0x1428a2842: and r8, r14
    r8 = t158;

    // 0x1428a2848: sbb edx, eax
    rdx = t159;

    // 0x1428a284a: shl rdx, 0x28
    rdx = t160;

    // 0x1428a284e: or rdx, r8
    rdx = t161;

    // 0x1428a2851: mov rax, qword ptr [rbp - 0x180]
    rax = v3003;

    // 0x1428a2858: sub rax, rdx
    rax = t162;

    // 0x1428a285b: imul rax, rdi
    rax = v7953;

    // 0x1428a285f: add rax, rdx
    rax = t163;

    // 0x1428a2874: add rax, qword ptr [rbp - 0x50]
    rax = v7984;

    // 0x1428a2882: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2990;

    // 0x1428a288d: mov r9, qword ptr [rbp - 0xf0]
    r9 = v5886;

    // 0x1428a2894: mov rdx, r9
    rdx = v8010;

    // 0x1428a289e: mov r10, qword ptr [rbp - 0xf8]
    r10 = v5860;

    // 0x1428a28a5: or rdx, r10
    rdx = v8014;

    // 0x1428a28a8: or rdx, qword ptr [rbp - 0x70]
    rdx = t164;

    // 0x1428a28ac: mov r14, qword ptr [rbp - 0x80]
    r14 = v6117;

    // 0x1428a28b0: or rdx, r14
    rdx = t165;

    // 0x1428a28b3: or rdx, rsi
    rdx = v8039;

    // 0x1428a28b6: imul rdx, rax
    rdx = t166;

    // 0x1428a28d5: add rdi, rdx
    rdi = t167;

    // 0x1428a28e0: mov rax, qword ptr [rbp - 0x18]
    rax = v6949;

    // 0x1428a28e4: sub rax, rcx
    rax = t168;

    // 0x1428a28eb: add rax, rcx
    rax = v7870;

    // 0x1428a2911: mov rax, rdx
    rax = v8136;

    // 0x1428a2914: mov rdi, qword ptr [rbp - 0x188]
    rdi = v3042;

    // 0x1428a291b: sub rax, rdi
    rax = t169;

    // 0x1428a291e: mov r11, qword ptr [rbp - 0x28]
    r11 = v7118;

    // 0x1428a2926: add rax, rdi
    rax = v8146;

    // 0x1428a2931: mov rax, qword ptr [rbp - 0x190]
    rax = v3055;

    // 0x1428a2938: sub rdx, rax
    rdx = t170;

    // 0x1428a293f: add rdx, rax
    rdx = v8181;

    // 0x1428a294a: mov rax, qword ptr [rbp - 0x98]
    rax = v3068;

    // 0x1428a2951: sub rcx, rax
    rcx = t171;

    // 0x1428a2958: add rcx, rax
    rcx = v8214;

    // 0x1428a2963: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3081;

    // 0x1428a296a: mov rax, qword ptr [rbp - 0x138]
    rax = v4696;

    // 0x1428a2971: sub rdx, rax
    rdx = v8247;

    // 0x1428a2974: imul r15, rdx
    r15 = t172;

    // 0x1428a2978: mov rcx, qword ptr [rbp - 0x128]
    rcx = v5084;

    // 0x1428a297f: sub rcx, rax
    rcx = v8263;

    // 0x1428a2982: add rax, r15
    rax = v8259;

    // 0x1428a2985: sub rcx, r15
    rcx = t173;

    // 0x1428a2988: sub rdx, r15
    rdx = t174;

    // 0x1428a298b: mov r15, qword ptr [rbp - 0x10]
    r15 = v6914;

    // 0x1428a2993: add rax, rcx
    rax = v8273;

    // 0x1428a2996: sub rdx, rcx
    rdx = v8289;

    // 0x1428a299d: add rdx, rax
    rdx = v8303;

    // 0x1428a29a0: mov rax, rdx
    rax = v8323;

    // 0x1428a29ad: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v3107;

    // 0x1428a29b4: sub rdx, rsi
    rdx = v8337;

    // 0x1428a29bc: mov r8, qword ptr [rbp - 0x1a8]
    r8 = v3094;

    // 0x1428a29c3: sbb r8, rdi
    r8 = v8349;

    // 0x1428a29ce: mov rax, rbx
    rax = v7507;

    // 0x1428a29d8: add rdx, r8
    rdx = v8377;

    // 0x1428a29db: add rax, rsi
    rax = v8335;

    // 0x1428a2a02: mov r8, r10
    r8 = v8021;

    // 0x1428a2a13: sub rax, rcx
    rax = v8443;

    // 0x1428a2a16: imul rax, r9
    rax = v8445;

    // 0x1428a2a1a: add rax, rcx
    rax = v8453;

    // 0x1428a2a1d: mov rdx, qword ptr [rbp - 0x100]
    rdx = v6066;

    // 0x1428a2a24: sub rdx, rax
    rdx = t175;

    // 0x1428a2a31: add rcx, rdx
    rcx = t176;

    // 0x1428a2a34: imul rcx, r14
    rcx = t177;

    // 0x1428a2a38: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v6535;

    // 0x1428a2a3f: sub rdx, rax
    rdx = t178;

    // 0x1428a2a42: sub rdx, rcx
    rdx = t179;

    // 0x1428a2a45: mov rsi, rdx
    rsi = v8499;

    // 0x1428a2a52: add rdx, rsi
    rdx = t180;

    // 0x1428a2a55: mov r10, qword ptr [rbp - 0x70]
    r10 = v6861;

    // 0x1428a2a59: imul rdx, r10
    rdx = t181;

    // 0x1428a2a60: sub r13, rcx
    r13 = t182;

    // 0x1428a2a63: sub r13, rdx
    r13 = t183;

    // 0x1428a2a70: add rsi, r13
    rsi = t184;

    // 0x1428a2a7a: add rax, rcx
    rax = t185;

    // 0x1428a2a7d: add rax, rdx
    rax = t186;

    // 0x1428a2a8a: add rcx, rax
    rcx = t187;

    // 0x1428a2a91: add rcx, rsi
    rcx = v8585;

    // 0x1428a2ac2: add rcx, rdx
    rcx = v8628;

    // 0x1428a2ac5: imul rcx, r9
    rcx = v8630;

    // 0x1428a2ad9: imul rsi, r14
    rsi = t188;

    // 0x1428a2add: sub rdx, rsi
    rdx = t189;

    // 0x1428a2aea: add rdi, rdx
    rdi = t190;

    // 0x1428a2aed: imul rdi, qword ptr [rbp - 0x90]
    rdi = v8674;

    // 0x1428a2af5: sub rdx, rdi
    rdx = t191;

    // 0x1428a2b02: add r8, rdx
    r8 = t192;

    // 0x1428a2b05: imul r8, r10
    r8 = t193;

    // 0x1428a2b09: sub rdx, r8
    rdx = t194;

    // 0x1428a2b16: add r9, rdx
    r9 = t195;

    // 0x1428a2b1d: sub rdx, r9
    rdx = v8708;

    // 0x1428a2b2a: add r10, rdx
    r10 = t196;

    // 0x1428a2b31: add rax, qword ptr [rbp - 0x30]
    rax = v2990;

    // 0x1428a2b38: add rax, rsi
    rax = t197;

    // 0x1428a2b3b: add rax, rdi
    rax = t198;

    // 0x1428a2b3e: add rax, r8
    rax = t199;

    // 0x1428a2b41: add rax, r9
    rax = v8784;

    // 0x1428a2b44: add rax, r10
    rax = v8792;

    // 0x1428a2b51: add rcx, rax
    rcx = t200;

    // 0x1428a2b54: add rcx, qword ptr [rbp - 0x38]
    rcx = t201;

    // 0x1428a2b5f: pop rbp
    rbp = v2057;

    // 0x14041857b: mov rsp, r12
    rsp = v7309;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7301;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7625;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7674;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7806;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7965;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8073;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8106;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8162;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8195;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8228;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8331;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014646b: mov rdi, r8
    rdi = v8858;

    // 0x14014646e: mov ebx, edx
    rbx = t202;

    // 0x140146470: mov rsi, rcx
    rsi = v8852;

    // 0x140146491: imul r8, rdx
    r8 = t203;

    // 0x140146495: mov r14, r8
    r14 = v9035;

    // 0x140146498: shr r14, 0x20
    r14 = t204;

    // 0x14014649c: mov rcx, r8
    rcx = v9035;

    // 0x14014649f: shr rcx, 0x3c
    rcx = t205;

    // 0x1401464a3: shr r14, cl
    r14 = t206;

    // 0x1401464a6: xor r14, r8
    r14 = t207;

    // 0x1401464a9: imul r14, rdx
    r14 = t208;

    // 0x1401464ad: xor r14, rdi
    r14 = t209;

    // 0x1401464c3: imul rdx, r14
    rdx = t210;

    // 0x1401464d1: xor rcx, rdi
    rcx = t211;

    // 0x1401464d4: xor rcx, rdx
    rcx = t212;

    // 0x140146551: imul r8, r14
    r8 = t213;

    // 0x14014655f: xor rdx, r8
    rdx = t214;

    // 0x140146562: imul r9d, r14d, 0x6efe
    r9 = t215;

    // 0x140146569: xor r9d, 0x611e
    r9 = t216;

    // 0x140146570: and rax, rsi
    rax = t217;

    // 0x140146573: shr rsi, 0x3a
    rsi = t218;

    // 0x140146577: mov r8d, ecx
    r8 = t219;

    // 0x14014657a: and r8d, 3
    r8 = t220;

    // 0x14014657e: shr rcx, 2
    rcx = t221;

    // 0x140146582: imul r10, r14
    r10 = t222;

    // 0x14014658d: sub r11, r10
    r11 = t223;

    // 0x14014659a: call r11
    rsp = 0x7fff001fef88;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t224;
    *(uint8_t*)0x7fff001fee4e = t225;
    *(uint8_t*)0x7fff001fee4d = t226;
    *(uint8_t*)0x7fff001fee4c = t227;
    *(uint8_t*)0x7fff001fee4b = t228;
    *(uint8_t*)0x7fff001fee4a = t229;
    *(uint8_t*)0x7fff001fee49 = t230;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t231;
    *(uint8_t*)0x7fff001fee76 = t232;
    *(uint8_t*)0x7fff001fee75 = t233;
    *(uint8_t*)0x7fff001fee74 = t234;
    *(uint8_t*)0x7fff001fee73 = t235;
    *(uint8_t*)0x7fff001fee72 = t236;
    *(uint8_t*)0x7fff001fee71 = t237;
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
    *(uint8_t*)0x7fff001fee97 = t238;
    *(uint8_t*)0x7fff001fee96 = t239;
    *(uint8_t*)0x7fff001fee95 = t240;
    *(uint8_t*)0x7fff001fee94 = t241;
    *(uint8_t*)0x7fff001fee93 = t242;
    *(uint8_t*)0x7fff001fee92 = t243;
    *(uint8_t*)0x7fff001fee91 = t244;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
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
    *(uint8_t*)0x7fff001feecf = t245;
    *(uint8_t*)0x7fff001feece = t246;
    *(uint8_t*)0x7fff001feecd = t247;
    *(uint8_t*)0x7fff001feecc = t248;
    *(uint8_t*)0x7fff001feecb = t249;
    *(uint8_t*)0x7fff001feeca = t250;
    *(uint8_t*)0x7fff001feec9 = t251;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t252;
    *(uint8_t*)0x7fff001fee26 = t253;
    *(uint8_t*)0x7fff001fee25 = t254;
    *(uint8_t*)0x7fff001fee24 = t255;
    *(uint8_t*)0x7fff001fee23 = t256;
    *(uint8_t*)0x7fff001fee22 = t257;
    *(uint8_t*)0x7fff001fee21 = t258;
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
    *(uint8_t*)0x7fff001fef2f = t259;
    *(uint8_t*)0x7fff001fef2e = t260;
    *(uint8_t*)0x7fff001fef2d = t261;
    *(uint8_t*)0x7fff001fef2c = t262;
    *(uint8_t*)0x7fff001fef2b = t263;
    *(uint8_t*)0x7fff001fef2a = t264;
    *(uint8_t*)0x7fff001fef29 = t265;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t266;
    *(uint8_t*)0x7fff001fef3e = t267;
    *(uint8_t*)0x7fff001fef3d = t268;
    *(uint8_t*)0x7fff001fef3c = t269;
    *(uint8_t*)0x7fff001fef3b = t270;
    *(uint8_t*)0x7fff001fef3a = t271;
    *(uint8_t*)0x7fff001fef39 = t272;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t273;
    *(uint8_t*)0x7fff001fef46 = t274;
    *(uint8_t*)0x7fff001fef45 = t275;
    *(uint8_t*)0x7fff001fef44 = t276;
    *(uint8_t*)0x7fff001fef43 = t277;
    *(uint8_t*)0x7fff001fef42 = t278;
    *(uint8_t*)0x7fff001fef41 = t279;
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
    *(uint8_t*)0x7fff001fef67 = t280;
    *(uint8_t*)0x7fff001fef66 = t281;
    *(uint8_t*)0x7fff001fef65 = t282;
    *(uint8_t*)0x7fff001fef64 = t283;
    *(uint8_t*)0x7fff001fef63 = t284;
    *(uint8_t*)0x7fff001fef62 = t285;
    *(uint8_t*)0x7fff001fef61 = t286;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t287;
    *(uint8_t*)0x7fff001fef96 = t288;
    *(uint8_t*)0x7fff001fef95 = t289;
    *(uint8_t*)0x7fff001fef94 = t290;
    *(uint8_t*)0x7fff001fef93 = t291;
    *(uint8_t*)0x7fff001fef92 = t292;
    *(uint8_t*)0x7fff001fef91 = t293;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t294;
    *(uint8_t*)0x7fff001fef9e = t295;
    *(uint8_t*)0x7fff001fef9d = t296;
    *(uint8_t*)0x7fff001fef9c = t297;
    *(uint8_t*)0x7fff001fef9b = t298;
    *(uint8_t*)0x7fff001fef9a = t299;
    *(uint8_t*)0x7fff001fef99 = t300;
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
    *(uint8_t*)0x7fff001fefb7 = t301;
    *(uint8_t*)0x7fff001fefb6 = t302;
    *(uint8_t*)0x7fff001fefb5 = t303;
    *(uint8_t*)0x7fff001fefb4 = t304;
    *(uint8_t*)0x7fff001fefb3 = t305;
    *(uint8_t*)0x7fff001fefb2 = t306;
    *(uint8_t*)0x7fff001fefb1 = t307;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14041d83c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141786489: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14178649a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1428a1732: push rbp
    *(uint8_t*)0x7fff001fee37 = t280;
    *(uint8_t*)0x7fff001fee36 = t281;
    *(uint8_t*)0x7fff001fee35 = t282;
    *(uint8_t*)0x7fff001fee34 = t283;
    *(uint8_t*)0x7fff001fee33 = t284;
    *(uint8_t*)0x7fff001fee32 = t285;
    *(uint8_t*)0x7fff001fee31 = t286;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1428a1742: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v2792;

    // 0x1428a174d: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x60;
    *(uint8_t*)0x7fff001fed86 = 0x56;
    *(uint8_t*)0x7fff001fed85 = 0xc2;
    *(uint8_t*)0x7fff001fed84 = 0x79;
    *(uint8_t*)0x7fff001fed83 = 0xe1;
    *(uint8_t*)0x7fff001fed82 = 0xb4;
    *(uint8_t*)0x7fff001fed81 = 0xbb;
    *(uint64_t*)0x7fff001fed80 = v2805;

    // 0x1428a1759: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v2818;

    // 0x1428a1765: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t308;
    *(uint8_t*)0x7fff001fecc6 = t309;
    *(uint8_t*)0x7fff001fecc5 = t310;
    *(uint8_t*)0x7fff001fecc4 = t311;
    *(uint8_t*)0x7fff001fecc3 = t312;
    *(uint8_t*)0x7fff001fecc2 = t313;
    *(uint8_t*)0x7fff001fecc1 = t314;
    *(uint64_t*)0x7fff001fecc0 = v2831;

    // 0x1428a1785: cmp r15, rax
    *(bytes<0>*)<sym> = 0x552529718253ee22;

    // 0x1428a17c3: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v2912;

    // 0x1428a17db: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v2673;

    // 0x1428a17e7: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v2962;

    // 0x1428a17f6: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t315;
    *(uint8_t*)0x7fff001fed96 = t316;
    *(uint8_t*)0x7fff001fed95 = t317;
    *(uint8_t*)0x7fff001fed94 = t318;
    *(uint8_t*)0x7fff001fed93 = t319;
    *(uint8_t*)0x7fff001fed92 = t320;
    *(uint8_t*)0x7fff001fed91 = t321;
    *(uint64_t*)0x7fff001fed90 = v2975;

    // 0x1428a180d: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x1;
    *(uint8_t*)0x7fff001fee03 = 0x40;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x3d;
    *(uint64_t*)0x7fff001fee00 = v2990;

    // 0x1428a1819: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = t322;
    *(uint8_t*)0x7fff001fecb6 = t323;
    *(uint8_t*)0x7fff001fecb5 = t324;
    *(uint8_t*)0x7fff001fecb4 = t325;
    *(uint8_t*)0x7fff001fecb3 = t326;
    *(uint8_t*)0x7fff001fecb2 = t327;
    *(uint8_t*)0x7fff001fecb1 = t328;
    *(uint64_t*)0x7fff001fecb0 = v3003;

    // 0x1428a1828: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3016;

    // 0x1428a1834: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = t329;
    *(uint8_t*)0x7fff001fecbe = t330;
    *(uint8_t*)0x7fff001fecbd = t331;
    *(uint8_t*)0x7fff001fecbc = t332;
    *(uint8_t*)0x7fff001fecbb = t333;
    *(uint8_t*)0x7fff001fecba = t334;
    *(uint8_t*)0x7fff001fecb9 = t335;
    *(uint64_t*)0x7fff001fecb8 = v3029;

    // 0x1428a1843: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = t336;
    *(uint8_t*)0x7fff001fecae = t337;
    *(uint8_t*)0x7fff001fecad = t338;
    *(uint8_t*)0x7fff001fecac = t339;
    *(uint8_t*)0x7fff001fecab = t340;
    *(uint8_t*)0x7fff001fecaa = t341;
    *(uint8_t*)0x7fff001feca9 = t342;
    *(uint64_t*)0x7fff001feca8 = v3042;

    // 0x1428a1852: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = t343;
    *(uint8_t*)0x7fff001feca6 = t344;
    *(uint8_t*)0x7fff001feca5 = t345;
    *(uint8_t*)0x7fff001feca4 = t346;
    *(uint8_t*)0x7fff001feca3 = t347;
    *(uint8_t*)0x7fff001feca2 = t348;
    *(uint8_t*)0x7fff001feca1 = t349;
    *(uint64_t*)0x7fff001feca0 = v3055;

    // 0x1428a1861: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t350;
    *(uint8_t*)0x7fff001fed9e = t351;
    *(uint8_t*)0x7fff001fed9d = t352;
    *(uint8_t*)0x7fff001fed9c = t353;
    *(uint8_t*)0x7fff001fed9b = t354;
    *(uint8_t*)0x7fff001fed9a = t355;
    *(uint8_t*)0x7fff001fed99 = t356;
    *(uint64_t*)0x7fff001fed98 = v3068;

    // 0x1428a1870: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = t357;
    *(uint8_t*)0x7fff001fec9e = t358;
    *(uint8_t*)0x7fff001fec9d = t359;
    *(uint8_t*)0x7fff001fec9c = t360;
    *(uint8_t*)0x7fff001fec9b = t361;
    *(uint8_t*)0x7fff001fec9a = t362;
    *(uint8_t*)0x7fff001fec99 = t363;
    *(uint64_t*)0x7fff001fec98 = v3081;

    // 0x1428a187f: mov qword ptr [rbp - 0x1a8], r8
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3094;

    // 0x1428a188e: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3107;

    // 0x1428a1a1c: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t364;
    *(uint8_t*)0x7fff001fecf6 = t365;
    *(uint8_t*)0x7fff001fecf5 = t366;
    *(uint8_t*)0x7fff001fecf4 = t367;
    *(uint8_t*)0x7fff001fecf3 = t368;
    *(uint8_t*)0x7fff001fecf2 = t369;
    *(uint8_t*)0x7fff001fecf1 = t370;
    *(uint64_t*)0x7fff001fecf0 = v2844;

    // 0x1428a1a68: mov word ptr [rdi + rdx], cx
    *(uint16_t*)0x7fff001fed70 = 0xc0a4;

    // 0x1428a1aa6: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3686;

    // 0x1428a1ab7: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0xff;
    *(uint8_t*)0x7fff001fed8e = 0xff;
    *(uint8_t*)0x7fff001fed8d = 0x80;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0xff;
    *(uint8_t*)0x7fff001fed8a = 0xe0;
    *(uint8_t*)0x7fff001fed89 = 0xd;
    *(uint64_t*)0x7fff001fed88 = v3707;

    // 0x1428a1ac1: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = t371;
    *(uint8_t*)0x7fff001fed06 = t372;
    *(uint8_t*)0x7fff001fed05 = t373;
    *(uint8_t*)0x7fff001fed04 = t374;
    *(uint8_t*)0x7fff001fed03 = t375;
    *(uint8_t*)0x7fff001fed02 = t376;
    *(uint8_t*)0x7fff001fed01 = t377;
    *(uint64_t*)0x7fff001fed00 = v3726;

    // 0x1428a1bd4: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2867;

    // 0x1428a1c2e: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xd340b768bb7273d9;

    // 0x1428a1c31: setb byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x1428a1c41: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xd340b768bb7273da;

    // 0x1428a1c48: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4186;

    // 0x1428a1c59: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x13e24116bcde8e28;

    // 0x1428a1c60: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4216;

    // 0x1428a1c6e: movdqu xmmword ptr [rdx + rcx], xmm3
    *(uint8_t*)0x7fff001fed7f = 0xff;
    *(uint8_t*)0x7fff001fed7e = 0xff;
    *(uint8_t*)0x7fff001fed7d = 0xff;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0xff;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xff;
    *(uint8_t*)0x7fff001fed78 = 0xff;
    *(uint8_t*)0x7fff001fed77 = 0x5a;
    *(uint8_t*)0x7fff001fed76 = 0xbe;
    *(uint8_t*)0x7fff001fed75 = 0xde;
    *(uint8_t*)0x7fff001fed74 = 0x5a;
    *(uint8_t*)0x7fff001fed73 = 0xd3;
    *(uint8_t*)0x7fff001fed72 = 0x8c;
    *(uint8_t*)0x7fff001fed71 = 0xbc;
    *(uint128_t*)0x7fff001fed70 = 0xffffffffffffffff5abede5ad38cbcaa;

    // 0x1428a1c7f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x13e24116bcde8e27;

    // 0x1428a1c85: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4267;

    // 0x1428a1cc6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4340;

    // 0x1428a1d43: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4377;

    // 0x1428a1d7c: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4477;

    // 0x1428a1da2: mov dword ptr [rbp - 0x68], ebx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = 0x1;
    *(uint32_t*)0x7fff001fedc8 = 0x1;

    // 0x1428a1ddd: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1428a1ded: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4696;

    // 0x1428a1df7: mov dword ptr [rbp - 0x64], ebx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint32_t*)0x7fff001fedcc = 0x1;

    // 0x1428a1e92: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4738;

    // 0x1428a1f38: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x5a;
    *(uint8_t*)0x7fff001fed26 = 0xbe;
    *(uint8_t*)0x7fff001fed25 = 0xde;
    *(uint8_t*)0x7fff001fed24 = 0x5a;
    *(uint8_t*)0x7fff001fed23 = 0xd3;
    *(uint8_t*)0x7fff001fed22 = 0x8c;
    *(uint8_t*)0x7fff001fed21 = 0xbc;
    *(uint64_t*)0x7fff001fed20 = v5050;

    // 0x1428a1f47: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x5a;
    *(uint8_t*)0x7fff001fedae = 0xbe;
    *(uint8_t*)0x7fff001fedad = 0xde;
    *(uint8_t*)0x7fff001fedac = 0x5a;
    *(uint8_t*)0x7fff001fedab = 0xd3;
    *(uint8_t*)0x7fff001fedaa = 0x8c;
    *(uint8_t*)0x7fff001feda9 = 0xbc;
    *(uint64_t*)0x7fff001feda8 = v5067;

    // 0x1428a1f56: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x5a;
    *(uint8_t*)0x7fff001fed0e = 0xbe;
    *(uint8_t*)0x7fff001fed0d = 0xde;
    *(uint8_t*)0x7fff001fed0c = 0x5a;
    *(uint8_t*)0x7fff001fed0b = 0xd3;
    *(uint8_t*)0x7fff001fed0a = 0x8c;
    *(uint8_t*)0x7fff001fed09 = 0xbc;
    *(uint64_t*)0x7fff001fed08 = v5084;

    // 0x1428a1f60: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf2;
    *(uint64_t*)0x7fff001fed68 = v5097;

    // 0x1428a1f6e: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v5120;

    // 0x1428a1fd1: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x14;
    *(uint8_t*)0x7fff001fed59 = 0x64;
    *(uint64_t*)0x7fff001fed58 = v5229;

    // 0x1428a2067: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v5405;

    // 0x1428a206f: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5420;

    // 0x1428a2079: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x1b;
    *(uint8_t*)0x7fff001fed16 = 0xd8;
    *(uint8_t*)0x7fff001fed15 = 0x7a;
    *(uint8_t*)0x7fff001fed14 = 0x86;
    *(uint8_t*)0x7fff001fed13 = 0x14;
    *(uint8_t*)0x7fff001fed12 = 0xf;
    *(uint8_t*)0x7fff001fed11 = 0x3b;
    *(uint64_t*)0x7fff001fed10 = v5435;

    // 0x1428a209c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xd6646d2a915ba325;

    // 0x1428a20a5: mov dword ptr [rbp - 0x60], esi
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1428a20e1: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xda101e9a1000ed48;

    // 0x1428a20e8: mov byte ptr [rbp - 5], r9b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x1428a212d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x8360fa83733f6bb8;

    // 0x1428a2136: mov dword ptr [rbp - 0x5c], edx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x1428a21f1: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5860;

    // 0x1428a2206: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5886;

    // 0x1428a226a: cmp r10, rcx
    *(bytes<0>*)<sym> = t378;

    // 0x1428a22a0: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t379;
    *(uint8_t*)0x7fff001fed36 = t380;
    *(uint8_t*)0x7fff001fed35 = t381;
    *(uint8_t*)0x7fff001fed34 = t382;
    *(uint8_t*)0x7fff001fed33 = t383;
    *(uint8_t*)0x7fff001fed32 = t384;
    *(uint8_t*)0x7fff001fed31 = t385;
    *(uint64_t*)0x7fff001fed30 = v6066;

    // 0x1428a22bd: movzx eax, bl
    *(bytes<0>*)<sym> = t386;
    *(bytes<0>*)<sym> = t387;

    // 0x1428a22c0: and r9d, eax
    *(bytes<0>*)<sym> = t388;

    // 0x1428a22c3: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t389;
    *(uint8_t*)0x7fff001fedb6 = t390;
    *(uint8_t*)0x7fff001fedb5 = t391;
    *(uint8_t*)0x7fff001fedb4 = t392;
    *(uint8_t*)0x7fff001fedb3 = t393;
    *(uint8_t*)0x7fff001fedb2 = t394;
    *(uint8_t*)0x7fff001fedb1 = t395;
    *(uint64_t*)0x7fff001fedb0 = v6117;

    // 0x1428a2330: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x94;
    *(uint8_t*)0x7fff001fedee = 0x9a;
    *(uint8_t*)0x7fff001feded = 0xc3;
    *(uint8_t*)0x7fff001fedec = 0x43;
    *(uint8_t*)0x7fff001fedeb = 0x3b;
    *(uint8_t*)0x7fff001fedea = 0x8d;
    *(uint8_t*)0x7fff001fede9 = 0xe6;
    *(uint64_t*)0x7fff001fede8 = v2846;

    // 0x1428a233a: mov byte ptr [rbp - 4], cl
    *(uint8_t*)0x7fff001fee2c = 0xc;

    // 0x1428a2354: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6296;

    // 0x1428a236c: cmp rdi, rcx
    *(bytes<0>*)<sym> = t396;

    // 0x1428a2373: mov byte ptr [rbp - 2], r13b
    *(uint8_t*)0x7fff001fee2e = t397;
    *(uint8_t*)0x7fff001fee2e = t397;

    // 0x1428a23b0: cmp r9, rcx
    *(bytes<0>*)<sym> = t398;

    // 0x1428a23b7: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = t399;
    *(uint8_t*)0x7fff001fee2d = t399;

    // 0x1428a23f4: cmp r9, rcx
    *(bytes<0>*)<sym> = t400;

    // 0x1428a23fb: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = t401;
    *(uint8_t*)0x7fff001fee2f = t401;

    // 0x1428a242e: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t402;
    *(uint8_t*)0x7fff001fed56 = t403;
    *(uint8_t*)0x7fff001fed55 = t404;
    *(uint8_t*)0x7fff001fed54 = t405;
    *(uint8_t*)0x7fff001fed53 = t406;
    *(uint8_t*)0x7fff001fed52 = t407;
    *(uint8_t*)0x7fff001fed51 = t408;
    *(uint64_t*)0x7fff001fed50 = v6535;

    // 0x1428a2538: movzx r14d, r14b
    *(bytes<0>*)<sym> = t409;
    *(bytes<0>*)<sym> = t410;

    // 0x1428a253c: and r14d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t411;

    // 0x1428a2544: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = t412;
    *(uint8_t*)0x7fff001fedc6 = t413;
    *(uint8_t*)0x7fff001fedc5 = t414;
    *(uint8_t*)0x7fff001fedc4 = t415;
    *(uint8_t*)0x7fff001fedc3 = t416;
    *(uint8_t*)0x7fff001fedc2 = t417;
    *(uint8_t*)0x7fff001fedc1 = t418;
    *(uint64_t*)0x7fff001fedc0 = v6861;

    // 0x1428a2568: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6914;

    // 0x1428a2585: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6949;

    // 0x1428a25cb: mov qword ptr [r12 + rcx], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0x64;
    *(uint64_t*)0x7fff001ff008 = v7006;

    // 0x1428a261b: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7118;

    // 0x1428a2622: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t419;
    *(uint8_t*)0x7fff001fedfe = t420;
    *(uint8_t*)0x7fff001fedfd = t421;
    *(uint8_t*)0x7fff001fedfc = t422;
    *(uint8_t*)0x7fff001fedfb = t423;
    *(uint8_t*)0x7fff001fedfa = t424;
    *(uint8_t*)0x7fff001fedf9 = t425;
    *(uint64_t*)0x7fff001fedf8 = v7140;

    // 0x1428a267b: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf2;
    *(uint64_t*)0x7fff001fedf0 = v7240;

    // 0x1428a26a1: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t419;
    *(uint8_t*)0x7fff001fee46 = t420;
    *(uint8_t*)0x7fff001fee45 = t421;
    *(uint8_t*)0x7fff001fee44 = t422;
    *(uint8_t*)0x7fff001fee43 = t423;
    *(uint8_t*)0x7fff001fee42 = t424;
    *(uint8_t*)0x7fff001fee41 = t425;
    *(uint64_t*)0x7fff001fee40 = v7140;

    // 0x1428a26a5: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t426;
    *(uint8_t*)0x7fff001fee4e = t427;
    *(uint8_t*)0x7fff001fee4d = t428;
    *(uint8_t*)0x7fff001fee4c = t429;
    *(uint8_t*)0x7fff001fee4b = t430;
    *(uint8_t*)0x7fff001fee4a = t431;
    *(uint8_t*)0x7fff001fee49 = t432;
    *(uint64_t*)0x7fff001fee48 = v7301;

    // 0x1428a2711: movzx ebx, dl
    *(bytes<0>*)<sym> = t433;
    *(bytes<0>*)<sym> = t434;

    // 0x1428a2714: and ebx, eax
    *(bytes<0>*)<sym> = t435;

    // 0x1428a2716: or ebx, ecx
    *(bytes<0>*)<sym> = t436;

    // 0x1428a2718: or ebx, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t437;

    // 0x1428a2733: mov qword ptr [r12 + 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v7543;

    // 0x1428a2738: mov qword ptr [r12 + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v7535;

    // 0x1428a2756: and eax, edi
    *(bytes<0>*)<sym> = t438;

    // 0x1428a2758: and eax, 1
    *(bytes<0>*)<sym> = t439;

    // 0x1428a2768: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t440;
    *(uint8_t*)0x7fff001fee76 = t441;
    *(uint8_t*)0x7fff001fee75 = t442;
    *(uint8_t*)0x7fff001fee74 = t443;
    *(uint8_t*)0x7fff001fee73 = t444;
    *(uint8_t*)0x7fff001fee72 = t445;
    *(uint8_t*)0x7fff001fee71 = t446;
    *(uint64_t*)0x7fff001fee70 = v7625;

    // 0x1428a27ae: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t447;
    *(uint8_t*)0x7fff001fee96 = t448;
    *(uint8_t*)0x7fff001fee95 = t449;
    *(uint8_t*)0x7fff001fee94 = t450;
    *(uint8_t*)0x7fff001fee93 = t451;
    *(uint8_t*)0x7fff001fee92 = t452;
    *(uint8_t*)0x7fff001fee91 = t453;
    *(uint64_t*)0x7fff001fee90 = v7674;

    // 0x1428a27c6: mov qword ptr [r12 + 0x60], rdx
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v7746;

    // 0x1428a27cb: mov qword ptr [r12 + 0x58], rax
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v7738;

    // 0x1428a27f0: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t454;
    *(uint8_t*)0x7fff001feece = t455;
    *(uint8_t*)0x7fff001feecd = t456;
    *(uint8_t*)0x7fff001feecc = t457;
    *(uint8_t*)0x7fff001feecb = t458;
    *(uint8_t*)0x7fff001feeca = t459;
    *(uint8_t*)0x7fff001feec9 = t460;
    *(uint64_t*)0x7fff001feec8 = v7806;

    // 0x1428a2839: or eax, r11d
    *(bytes<0>*)<sym> = t461;

    // 0x1428a283c: cmp r9, r10
    *(bytes<0>*)<sym> = t462;

    // 0x1428a283f: adc edx, r11d
    *(bytes<0>*)<sym> = t463;

    // 0x1428a2845: cmp r9, r8
    *(bytes<0>*)<sym> = t464;

    // 0x1428a2848: sbb edx, eax
    *(bytes<0>*)<sym> = t465;

    // 0x1428a2862: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t466;
    *(uint8_t*)0x7fff001fef2e = t467;
    *(uint8_t*)0x7fff001fef2d = t468;
    *(uint8_t*)0x7fff001fef2c = t469;
    *(uint8_t*)0x7fff001fef2b = t470;
    *(uint8_t*)0x7fff001fef2a = t471;
    *(uint8_t*)0x7fff001fef29 = t472;
    *(uint64_t*)0x7fff001fef28 = v7965;

    // 0x1428a28d8: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t473;
    *(uint8_t*)0x7fff001fef36 = t474;
    *(uint8_t*)0x7fff001fef35 = t475;
    *(uint8_t*)0x7fff001fef34 = t476;
    *(uint8_t*)0x7fff001fef33 = t477;
    *(uint8_t*)0x7fff001fef32 = t478;
    *(uint8_t*)0x7fff001fef31 = t479;
    *(uint64_t*)0x7fff001fef30 = v8073;

    // 0x1428a28ee: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t480;
    *(uint8_t*)0x7fff001fef3e = t481;
    *(uint8_t*)0x7fff001fef3d = t482;
    *(uint8_t*)0x7fff001fef3c = t483;
    *(uint8_t*)0x7fff001fef3b = t484;
    *(uint8_t*)0x7fff001fef3a = t485;
    *(uint8_t*)0x7fff001fef39 = t486;
    *(uint64_t*)0x7fff001fef38 = v8106;

    // 0x1428a2929: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t487;
    *(uint8_t*)0x7fff001fef46 = t488;
    *(uint8_t*)0x7fff001fef45 = t489;
    *(uint8_t*)0x7fff001fef44 = t490;
    *(uint8_t*)0x7fff001fef43 = t491;
    *(uint8_t*)0x7fff001fef42 = t492;
    *(uint8_t*)0x7fff001fef41 = t493;
    *(uint64_t*)0x7fff001fef40 = v8162;

    // 0x1428a2942: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t494;
    *(uint8_t*)0x7fff001fef66 = t495;
    *(uint8_t*)0x7fff001fef65 = t496;
    *(uint8_t*)0x7fff001fef64 = t497;
    *(uint8_t*)0x7fff001fef63 = t498;
    *(uint8_t*)0x7fff001fef62 = t499;
    *(uint8_t*)0x7fff001fef61 = t500;
    *(uint64_t*)0x7fff001fef60 = v8195;

    // 0x1428a295b: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t501;
    *(uint8_t*)0x7fff001fef9e = t502;
    *(uint8_t*)0x7fff001fef9d = t503;
    *(uint8_t*)0x7fff001fef9c = t504;
    *(uint8_t*)0x7fff001fef9b = t505;
    *(uint8_t*)0x7fff001fef9a = t506;
    *(uint8_t*)0x7fff001fef99 = t507;
    *(uint64_t*)0x7fff001fef98 = v8228;

    // 0x1428a29c6: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t508;
    *(uint8_t*)0x7fff001fefb6 = t509;
    *(uint8_t*)0x7fff001fefb5 = t510;
    *(uint8_t*)0x7fff001fefb4 = t511;
    *(uint8_t*)0x7fff001fefb3 = t512;
    *(uint8_t*)0x7fff001fefb2 = t513;
    *(uint8_t*)0x7fff001fefb1 = t514;
    *(uint64_t*)0x7fff001fefb0 = v8331;

    // 0x1428a29e1: mov qword ptr [r12 + 0x180], rdx
    *(uint64_t*)0x7fff001fefc0 = v8397;

    // 0x1428a29e9: mov qword ptr [r12 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v8389;

    // 0x1428a2a94: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t515;
    *(uint8_t*)0x7fff001fefde = t516;
    *(uint8_t*)0x7fff001fefdd = t517;
    *(uint8_t*)0x7fff001fefdc = t518;
    *(uint8_t*)0x7fff001fefdb = t519;
    *(uint8_t*)0x7fff001fefda = t520;
    *(uint8_t*)0x7fff001fefd9 = t521;
    *(uint64_t*)0x7fff001fefd8 = v8597;

    // 0x14041857e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x85;
    *(uint64_t*)0x7fff001fee38 = 0x140418583;

    // 0x14041858b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x85;
    *(uint64_t*)0x7fff001feff8 = 0x14041858f;

    // 0x14014645d: push r15
    *(uint8_t*)0x7fff001feff7 = t522;
    *(uint8_t*)0x7fff001feff6 = t523;
    *(uint8_t*)0x7fff001feff5 = t524;
    *(uint8_t*)0x7fff001feff4 = t525;
    *(uint8_t*)0x7fff001feff3 = t526;
    *(uint8_t*)0x7fff001feff2 = t527;
    *(uint8_t*)0x7fff001feff1 = t528;
    *(uint64_t*)0x7fff001feff0 = v8888;

    // 0x14014645f: push r14
    *(uint8_t*)0x7fff001fefef = t529;
    *(uint8_t*)0x7fff001fefee = t530;
    *(uint8_t*)0x7fff001fefed = t531;
    *(uint8_t*)0x7fff001fefec = t532;
    *(uint8_t*)0x7fff001fefeb = t533;
    *(uint8_t*)0x7fff001fefea = t534;
    *(uint8_t*)0x7fff001fefe9 = t535;
    *(uint64_t*)0x7fff001fefe8 = v8864;

    // 0x140146461: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v8862;

    // 0x140146463: push rsi
    *(uint8_t*)0x7fff001fefdf = t536;
    *(uint8_t*)0x7fff001fefde = t537;
    *(uint8_t*)0x7fff001fefdd = t538;
    *(uint8_t*)0x7fff001fefdc = t539;
    *(uint8_t*)0x7fff001fefdb = t540;
    *(uint8_t*)0x7fff001fefda = t541;
    *(uint8_t*)0x7fff001fefd9 = t542;
    *(uint64_t*)0x7fff001fefd8 = v8872;

    // 0x140146464: push rdi
    *(uint8_t*)0x7fff001fefd7 = t543;
    *(uint8_t*)0x7fff001fefd6 = t544;
    *(uint8_t*)0x7fff001fefd5 = t545;
    *(uint8_t*)0x7fff001fefd4 = t546;
    *(uint8_t*)0x7fff001fefd3 = t547;
    *(uint8_t*)0x7fff001fefd2 = t548;
    *(uint8_t*)0x7fff001fefd1 = t549;
    *(uint64_t*)0x7fff001fefd0 = v8904;

    // 0x140146465: push rbp
    *(uint8_t*)0x7fff001fefcf = t550;
    *(uint8_t*)0x7fff001fefce = t551;
    *(uint8_t*)0x7fff001fefcd = t552;
    *(uint8_t*)0x7fff001fefcc = t553;
    *(uint8_t*)0x7fff001fefcb = t554;
    *(uint8_t*)0x7fff001fefca = t555;
    *(uint8_t*)0x7fff001fefc9 = t556;
    *(uint64_t*)0x7fff001fefc8 = v8894;

    // 0x140146466: push rbx
    *(uint8_t*)0x7fff001fefc7 = t557;
    *(uint8_t*)0x7fff001fefc6 = t558;
    *(uint8_t*)0x7fff001fefc5 = t559;
    *(uint8_t*)0x7fff001fefc4 = t560;
    *(uint8_t*)0x7fff001fefc3 = t561;
    *(uint8_t*)0x7fff001fefc2 = t562;
    *(uint8_t*)0x7fff001fefc1 = t563;
    *(uint64_t*)0x7fff001fefc0 = v8902;

    // 0x14014646e: mov ebx, edx
    *(bytes<0>*)<sym> = t564;

    // 0x1401464b2: mov word ptr [rsi], cx
    *(uint8_t*)0x7fff001ff2f1 = 0x0;
    *(uint16_t*)0x7fff001ff2f0 = 0x0;

    // 0x1401464b5: mov word ptr [rsi + 0x3e], cx
    *(uint8_t*)0x7fff001ff32f = 0x0;
    *(uint8_t*)0x7fff001ff32e = 0x0;
    *(uint16_t*)0x7fff001ff32e = 0x0;

    // 0x1401464d7: test ebx, ebx
    *(bytes<0>*)<sym> = v9024;

    // 0x140146562: imul r9d, r14d, 0x6efe
    *(bytes<0>*)<sym> = t565;

    // 0x140146569: xor r9d, 0x611e
    *(bytes<0>*)<sym> = t566;

    // 0x140146577: mov r8d, ecx
    *(bytes<0>*)<sym> = t567;

    // 0x14014657a: and r8d, 3
    *(bytes<0>*)<sym> = t568;

    // 0x140146590: mov qword ptr [rsp + 0x28], rax
    *(uint8_t*)0x7fff001fefbf = t569;
    *(uint8_t*)0x7fff001fefbe = t570;
    *(uint8_t*)0x7fff001fefbd = t571;
    *(uint8_t*)0x7fff001fefbc = t572;
    *(uint8_t*)0x7fff001fefbb = t573;
    *(uint8_t*)0x7fff001fefba = t574;
    *(uint8_t*)0x7fff001fefb9 = t575;
    *(uint64_t*)0x7fff001fefb8 = v9157;

    // 0x140146595: mov qword ptr [rsp + 0x20], rsi
    *(uint8_t*)0x7fff001fefb7 = t576;
    *(uint8_t*)0x7fff001fefb6 = t577;
    *(uint8_t*)0x7fff001fefb5 = t578;
    *(uint8_t*)0x7fff001fefb4 = t579;
    *(uint8_t*)0x7fff001fefb3 = t580;
    *(uint8_t*)0x7fff001fefb2 = t581;
    *(uint8_t*)0x7fff001fefb1 = t582;
    *(uint64_t*)0x7fff001fefb0 = v9164;

    // 0x14014659a: call r11
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x14;
    *(uint8_t*)0x7fff001fef89 = 0x65;
    *(uint64_t*)0x7fff001fef88 = 0x14014659d;

    // 0x9a11ff36f9999a5b: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t583;
    *(uint8_t*)0x7fff001ff2f0 = t583;

    // 0x9a11ff36f9999a5d: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t584;
    *(uint8_t*)0x7fff001ff2f0 = t584;

    // 0x9a11ff36f9999a5f: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t585;
    *(uint8_t*)0x7fff001ff2f0 = t585;

    // 0x9a11ff36f9999a61: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t586;
    *(uint8_t*)0x7fff001ff2f0 = t586;

    // 0x9a11ff36f9999a63: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t587;
    *(uint8_t*)0x7fff001ff2f0 = t587;

    // 0x9a11ff36f9999a65: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t588;
    *(uint8_t*)0x7fff001ff2f0 = t588;

    // 0x9a11ff36f9999a67: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t589;
    *(uint8_t*)0x7fff001ff2f0 = t589;

    // 0x9a11ff36f9999a69: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t590;
    *(uint8_t*)0x7fff001ff2f0 = t590;

    // 0x9a11ff36f9999a6b: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t591;
    *(uint8_t*)0x7fff001ff2f0 = t591;

    // 0x9a11ff36f9999a6d: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t592;
    *(uint8_t*)0x7fff001ff2f0 = t592;

    // 0x9a11ff36f9999a6f: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t593;
    *(uint8_t*)0x7fff001ff2f0 = t593;

    // 0x9a11ff36f9999a71: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t594;
    *(uint8_t*)0x7fff001ff2f0 = t594;

    // 0x9a11ff36f9999a73: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t595;
    *(uint8_t*)0x7fff001ff2f0 = t595;

    // 0x9a11ff36f9999a75: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t596;
    *(uint8_t*)0x7fff001ff2f0 = t596;

    // 0x9a11ff36f9999a77: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t597;
    *(uint8_t*)0x7fff001ff2f0 = t597;

    // 0x9a11ff36f9999a79: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t598;
    *(uint8_t*)0x7fff001ff2f0 = t598;

    // 0x9a11ff36f9999a7b: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t599;
    *(uint8_t*)0x7fff001ff2f0 = t599;

    // 0x9a11ff36f9999a7d: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t600;
    *(uint8_t*)0x7fff001ff2f0 = t600;

    // 0x9a11ff36f9999a7f: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t601;
    *(uint8_t*)0x7fff001ff2f0 = t601;

    // 0x9a11ff36f9999a81: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t602;
    *(uint8_t*)0x7fff001ff2f0 = t602;

    // 0x9a11ff36f9999a83: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t603;
    *(uint8_t*)0x7fff001ff2f0 = t603;

    // 0x9a11ff36f9999a85: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t604;
    *(uint8_t*)0x7fff001ff2f0 = t604;

    // 0x9a11ff36f9999a87: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t605;
    *(uint8_t*)0x7fff001ff2f0 = t605;

    // 0x9a11ff36f9999a89: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t606;
    *(uint8_t*)0x7fff001ff2f0 = t606;

    // 0x9a11ff36f9999a8b: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t607;
    *(uint8_t*)0x7fff001ff2f0 = t607;

    // 0x9a11ff36f9999a8d: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t608;
    *(uint8_t*)0x7fff001ff2f0 = t608;

    // 0x9a11ff36f9999a8f: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t609;
    *(uint8_t*)0x7fff001ff2f0 = t609;

    // 0x9a11ff36f9999a91: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t610;
    *(uint8_t*)0x7fff001ff2f0 = t610;

    // 0x9a11ff36f9999a93: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t611;
    *(uint8_t*)0x7fff001ff2f0 = t611;

    // 0x9a11ff36f9999a95: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t612;
    *(uint8_t*)0x7fff001ff2f0 = t612;

    // 0x9a11ff36f9999a97: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t613;
    *(uint8_t*)0x7fff001ff2f0 = t613;

    // 0x9a11ff36f9999a99: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t614;
    *(uint8_t*)0x7fff001ff2f0 = t614;

    // 0x9a11ff36f9999a9b: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t615;
    *(uint8_t*)0x7fff001ff2f0 = t615;

    // 0x9a11ff36f9999a9d: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t616;
    *(uint8_t*)0x7fff001ff2f0 = t616;

    // 0x9a11ff36f9999a9f: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t617;
    *(uint8_t*)0x7fff001ff2f0 = t617;

    // 0x9a11ff36f9999aa1: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t618;
    *(uint8_t*)0x7fff001ff2f0 = t618;

    // 0x9a11ff36f9999aa3: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t619;
    *(uint8_t*)0x7fff001ff2f0 = t619;

    // 0x9a11ff36f9999aa5: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t620;
    *(uint8_t*)0x7fff001ff2f0 = t620;

    // 0x9a11ff36f9999aa7: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t621;
    *(uint8_t*)0x7fff001ff2f0 = t621;

    // 0x9a11ff36f9999aa9: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t622;
    *(uint8_t*)0x7fff001ff2f0 = t622;

    // 0x9a11ff36f9999aab: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t623;
    *(uint8_t*)0x7fff001ff2f0 = t623;

    // 0x9a11ff36f9999aad: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t624;
    *(uint8_t*)0x7fff001ff2f0 = t624;

    // 0x9a11ff36f9999aaf: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = t625;
    *(uint8_t*)0x7fff001ff2f0 = t625;
```
