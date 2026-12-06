# Devirtualized pseudocode — chain driver_1404368ad

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404368ad` |
| seed | `0x63cbefce3348ce61` |
| insns_emulated | `1978` |
| expected_insns | `1847` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1817 |
| raw mem_writes | 1570 |
| stmts after lifting | 3387 |
| constant-only writes before fold | 1972 |
| constant-only writes after fold  | 1972 |
| byte-stores coalesced | 158 |
| stmts killed by DCE | 1380 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v2835 ^ v2833)
    t2 = (v2837 * v2833)
    t3 = (v2848 >> 0x3c)
    t4 = (v2874 >> 0x20)
    t5 = zext<?>(v2885)
    t6 = (v2878 >> (zext<64>(extract<7:0>(v2850)) & 0x3f))
    t7 = (v2888 ^ v2844)
    t8 = (v2906 ^ v2904)
    t9 = (v2908 * v2904)
   t10 = (v2919 >> 0x3c)
   t11 = (v2928 >> 0x20)
   t12 = zext<?>(v2939)
   t13 = (v2932 >> (zext<64>(extract<7:0>(v2921)) & 0x3f))
   t14 = (v2902 * v2833)
   t15 = (v2942 ^ v2915)
   t16 = (v2953 * v2904)
   t17 = (v2949 ^ v2960)
   t18 = (v2988 ^ v2986)
   t19 = (v2990 * v2986)
   t20 = (v3001 >> 0x3c)
   t21 = (v3010 >> 0x20)
   t22 = zext<?>(v3021)
   t23 = (v3014 >> (zext<64>(extract<7:0>(v3003)) & 0x3f))
   t24 = (v2984 + v2971)
   t25 = (v3024 ^ v2997)
   t26 = (v3039 * v2986)
   t27 = (v3046 ^ v2960)
   t28 = (v3061 ^ v3059)
   t29 = (v3063 * v3059)
   t30 = (v3074 >> 0x3c)
   t31 = (v3083 >> 0x20)
   t32 = zext<?>(v3094)
   t33 = (v3087 >> (zext<64>(extract<7:0>(v3076)) & 0x3f))
   t34 = (v3057 ^ v3050)
   t35 = (v3097 ^ v3070)
   t36 = (v3111 * v3059)
   t37 = (v3118 ^ v2960)
   t38 = (v3129 ^ v3122)
   t39 = (v3131 | v3104)
   t40 = concat(0x0, ((v3150 == 1) ? 0x1 : 0x0))
   t41 = (v2829 ^ v3154)
   t42 = (v3156 * v3154)
   t43 = (v3167 >> 0x3c)
   t44 = (v3176 >> 0x20)
   t45 = zext<?>(v3187)
   t46 = (v3180 >> (zext<64>(extract<7:0>(v3169)) & 0x3f))
   t47 = (v3190 ^ v3163)
   t48 = (v3197 * v3154)
   t49 = (v3204 ^ v2960)
   t50 = concat(0x0, ((v3223 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v3229)
   t52 = (v3031 * v3230)
   t53 = (v3660 - v3248)
   t54 = (v4119 - v4111)
   t55 = (v4129 + v4121)
   t56 = (v4539 - v4531)
   t57 = (v4549 + v4541)
   t58 = (v4837 - v4835)
   t59 = (v5038 - v4531)
   t60 = (v5064 + v5056)
   t61 = (v5458 - v4531)
   t62 = (v5492 + v5484)
   t63 = (v4835 + v5504)
   t64 = (v5541 + v5533)
   t65 = (v5641 * v5634)
   t66 = (v5647 + v5643)
   t67 = (v5649 * v2315)
   t68 = (v5918 * v5634)
   t69 = (v5924 + v5920)
   t70 = (v5936 + v2964)
   t71 = (v6092 & v6090)
   t72 = (v6082 + v5672)
   t73 = (v6101 & v6090)
   t74 = (v5926 * v5672)
   t75 = (v5990 * v5598)
   t76 = (v6120 - v6114)
   t77 = (v5672 >> 0x24)
   t78 = zext<?>(v6156)
   t79 = (v6157 << 0x24)
   t80 = (v6165 | v6103)
   t81 = (v6187 - v6179)
   t82 = (v6172 + v6189)
   t83 = (v6118 - v6209)
   t84 = (v6373 + v6189)
   t85 = (v6189 + v5755)
   t86 = (v6495 + v6487)
   t87 = (v6582 * v6584)
   t88 = (v6586 + v6590)
   t89 = (v6981 * v6584)
   t90 = (v6995 + v6987)
   t91 = (v7009 + v6590)
   t92 = (v7031 + v7023)
   t93 = (v6590 + v7045)
   t94 = (v7073 + v7065)
   t95 = (v6983 + v5659)
   t96 = (v7143 + v7135)
   t97 = (v7145 + v5566)
   t98 = (v7217 & v7215)
   t99 = (0x30 + v7198)
  t100 = (v7226 & v7215)
  t101 = (v7235 >> 0x25)
  t102 = zext<?>(v7252)
  t103 = zext<?>(v7255)
  t104 = (v7256 << 0x25)
  t105 = (v7264 | v7228)
  t106 = concat(extract<63:8>(v7228), 0x0)
  t107 = (v7335 - v7271)
  t108 = (v7377 * v7200)
  t109 = (v7394 >> 0x25)
  t110 = (v7379 + 0x14)
  t111 = (v7403 & v7215)
  t112 = zext<?>(v7426)
  t113 = (v7427 << 0x25)
  t114 = (v7435 | v7411)
  t115 = (v7449 - v7442)
  t116 = (v7198 + 0x38)
  t117 = (v7474 & v7215)
  t118 = zext<?>(v7497)
  t119 = (v7498 << 0x25)
  t120 = (v7506 | v7482)
  t121 = (v7661 - v7513)
  t122 = (v7699 * v7686)
  t123 = (v7716 >> 0x25)
  t124 = (0x8 + v7701)
  t125 = (v7725 & v7215)
  t126 = zext<?>(v7742)
  t127 = (v7743 << 0x25)
  t128 = (v7751 | v7727)
  t129 = (v7333 - v7758)
  t130 = (v9327 ^ v9323)
  t131 = (v9329 * v9323)
  t132 = (v9340 >> 0x3c)
  t133 = (v9366 >> 0x20)
  t134 = zext<?>(v9377)
  t135 = (v9370 >> (zext<64>(extract<7:0>(v9342)) & 0x3f))
  t136 = (v9399 ^ v9397)
  t137 = (v9401 * v9397)
  t138 = (v9412 >> 0x3c)
  t139 = (v9421 >> 0x20)
  t140 = zext<?>(v9432)
  t141 = (v9425 >> (zext<64>(extract<7:0>(v9414)) & 0x3f))
  t142 = (v9380 ^ v9336)
  t143 = (v9442 * v9323)
  t144 = (v9435 ^ v9408)
  t145 = (v9453 * v9397)
  t146 = (v9449 ^ v9460)
  t147 = (v9473 ^ v9471)
  t148 = (v9475 * v9471)
  t149 = (v9486 >> 0x3c)
  t150 = (v9495 >> 0x20)
  t151 = zext<?>(v9506)
  t152 = (v9499 >> (zext<64>(extract<7:0>(v9488)) & 0x3f))
  t153 = (v9516 ^ v9464)
  t154 = (v9509 ^ v9482)
  t155 = (v9525 * v9471)
  t156 = (v9532 ^ v9460)
  t157 = (v9543 ^ v9536)
  t158 = concat(extract<63:8>(v9536), 0x1)
  t159 = (v9552 | v9518)
  t160 = concat(extract<63:8>(v9408), ((v9627 == 1) ? 0x1 : 0x0))
  t161 = (v9644 ^ v9642)
  t162 = (v9646 * v9642)
  t163 = (v9657 >> 0x3c)
  t164 = (v9666 >> 0x20)
  t165 = zext<?>(v9677)
  t166 = (v9670 >> (zext<64>(extract<7:0>(v9659)) & 0x3f))
  t167 = (v9680 ^ v9653)
  t168 = (v9687 * v9642)
  t169 = concat(extract<63:8>(v9408), (((v9627 == 1) ? 0x1 : 0x0) & 0x1))
  t170 = (v9694 ^ v9460)
  t171 = (v9712 ^ v9705)
  t172 = concat(0x0, ((v9726 == 1) ? 0x1 : 0x0))
  t173 = (v9745 ^ v9743)
  t174 = (v9747 * v9743)
  t175 = (v9758 >> 0x3c)
  t176 = (v9767 >> 0x20)
  t177 = zext<?>(v9778)
  t178 = (v9771 >> (zext<64>(extract<7:0>(v9760)) & 0x3f))
  t179 = zext<?>(v9789)
  t180 = zext<?>(v9792)
  t181 = (v9781 ^ v9754)
  t182 = (v9813 * v9743)
  t183 = (v9820 ^ v9460)
  t184 = (v9842 - v9590)
  t185 = (v9844 - v9609)
  t186 = (v9873 + v9865)
  t187 = (v9875 * v9800)
  t188 = concat(extract<63:8>(v9800), 0x0)
  t189 = zext<?>(v10107)
  t190 = concat(extract<63:8>(v10108), 0x0)
  t191 = (v10117 + v10101)
  t192 = (v10119 + v9852)
  t193 = (v10135 - v10127)
  t194 = (v10353 - v10101)
  t195 = (v10377 + v10369)
  t196 = (v10127 + v8166)
  t197 = (v10403 + v10395)
  t198 = (v10475 * v10534)
  t199 = (v10564 - v10440)
  t200 = (v10574 + v10566)
  t201 = (v10576 * v10534)
  t202 = (v10586 + v10594)
  t203 = (v10613 | v9622)
  t204 = concat(0x7b567b3d614329, ((v10620 == 0) ? 0x1 : 0x0))
  t205 = concat(0x7b567b3d614329, (((v10620 == 0) ? 0x1 : 0x0) & 0x5a))
  t206 = zext<?>(v10639)
  t207 = (v10649 * v7686)
  t208 = (v10651 * v10642)
  t209 = (v10655 + v7701)
  t210 = (v10728 * v10534)
  t211 = (v10767 * v10923)
  t212 = (v10989 * v7200)
  t213 = (v10991 * v10642)
  t214 = (v10995 + v7379)
  t215 = (v11009 * v10534)
  t216 = zext<?>(v11031)
  t217 = zext<?>(v11034)
  t218 = zext<?>(v11042)
  t219 = zext<?>(v11045)
  t220 = (v11053 >> 0x1a)
  t221 = zext<?>(v11064)
  t222 = zext<?>(v11067)
  t223 = zext<?>(v11083)
  t224 = zext<?>(v11109)
  t225 = (v11084 << 0x1a)
  t226 = (v11046 | v11117)
  t227 = (v11055 >> 0x34)
  t228 = concat(extract<63:16>(v11131), (extract<15:0>(v11131) + zext<?>(v11140)))
  t229 = (v11250 & v11124)
  t230 = zext<?>(v11260)
  t231 = (v11261 << 0x34)
  t232 = (v11252 | v11263)
  t233 = (v11279 - v11270)
  t234 = (v11305 - v11295)
  t235 = (v11307 + v9824)
  t236 = (v11323 - v11295)
  t237 = (v11295 + v11335)
  t238 = (v11315 - v11335)
  t239 = (v11355 + v11347)
  t240 = (v11357 * v11365)
  t241 = (v11367 + v11339)
  t242 = (v11277 - v11371)
  t243 = (v11303 + v11412)
  t244 = (v11420 - v11414)
  t245 = (v11442 - v11434)
  t246 = (v11452 + v11434)
  t247 = (v11418 - v11456)
  t248 = (v11472 + v11456)
  t249 = (v11505 + v11416)
  t250 = (v11416 + v11515)
  t251 = (v11527 - v11517)
  t252 = (v11519 - v11537)
  t253 = (v11549 + v11541)
  t254 = (v11537 + v11517)
  t255 = (v11567 + v11559)
  t256 = (v11685 * v11365)
  t257 = (v11675 - v11693)
  t258 = (v11705 + v11697)
  t259 = (v11725 + v11719)
  t260 = (v11761 + v11693)
  t261 = (v11793 + v11785)
  t262 = (v11795 + v11148)
  t263 = (v11979 * v11977)
  t264 = (v11985 >> 0x20)
  t265 = (v11994 >> 0x3c)
  t266 = (v11987 >> (zext<64>(extract<7:0>(v11996)) & 0x3f))
  t267 = (v12003 ^ v11981)
  t268 = (v12012 * v11977)
  t269 = (v12019 ^ v11973)
  t270 = (v11975 << 0x30)
  t271 = (v12030 | v11869)
  t272 = (v12044 * v12023)
  t273 = -(v12046)
  t274 = (v12062 * v12023)
  t275 = (v12068 ^ v11973)
  t276 = (v12070 ^ v12064)
  t277 = (v12084 * v12023)
  t278 = (v12090 - v12086)
  t279 = (v12156 * v12154)
  t280 = (v12162 >> 0x20)
  t281 = (v12171 >> 0x3c)
  t282 = (v12164 >> (zext<64>(extract<7:0>(v12173)) & 0x3f))
  t283 = (v12180 ^ v12158)
  t284 = (v12187 * v12154)
  t285 = (v12194 ^ v12152)
  t286 = (v12205 * v12198)
  t287 = (v12211 ^ v12207)
  t288 = (v12220 * v12198)
  t289 = (v12226 ^ v12222)
  t290 = (v12235 * v12198)
  t291 = (v12241 ^ v12237)
  t292 = (v12260 * v12150)
  t293 = extract<127:64>((zext<?>(v12260) * zext<?>(v12150)))
  t294 = extract<63:0>(bvudiv(concat(v12263, v12262), 0x0))
  t295 = extract<63:0>(bvurem(concat(v12263, v12262), 0x0))
  t296 = extract<63:56>(v2048)
  t297 = extract<55:48>(v2048)
  t298 = extract<47:40>(v2048)
  t299 = extract<39:32>(v2048)
  t300 = extract<31:24>(v2048)
  t301 = extract<23:16>(v2048)
  t302 = extract<15:8>(v2048)
  t303 = extract<63:56>(v2050)
  t304 = extract<55:48>(v2050)
  t305 = extract<47:40>(v2050)
  t306 = extract<39:32>(v2050)
  t307 = extract<31:24>(v2050)
  t308 = extract<23:16>(v2050)
  t309 = extract<15:8>(v2050)
  t310 = extract<63:56>(v2054)
  t311 = extract<55:48>(v2054)
  t312 = extract<47:40>(v2054)
  t313 = extract<39:32>(v2054)
  t314 = extract<31:24>(v2054)
  t315 = extract<23:16>(v2054)
  t316 = extract<15:8>(v2054)
  t317 = extract<63:56>(v2058)
  t318 = extract<55:48>(v2058)
  t319 = extract<47:40>(v2058)
  t320 = extract<39:32>(v2058)
  t321 = extract<31:24>(v2058)
  t322 = extract<23:16>(v2058)
  t323 = extract<15:8>(v2058)
  t324 = extract<63:56>(v2056)
  t325 = extract<55:48>(v2056)
  t326 = extract<47:40>(v2056)
  t327 = extract<39:32>(v2056)
  t328 = extract<31:24>(v2056)
  t329 = extract<23:16>(v2056)
  t330 = extract<15:8>(v2056)
  t331 = extract<63:56>(v2051)
  t332 = extract<55:48>(v2051)
  t333 = extract<47:40>(v2051)
  t334 = extract<39:32>(v2051)
  t335 = extract<31:24>(v2051)
  t336 = extract<23:16>(v2051)
  t337 = extract<15:8>(v2051)
  t338 = extract<63:56>(v2053)
  t339 = extract<55:48>(v2053)
  t340 = extract<47:40>(v2053)
  t341 = extract<39:32>(v2053)
  t342 = extract<31:24>(v2053)
  t343 = extract<23:16>(v2053)
  t344 = extract<15:8>(v2053)
  t345 = extract<63:56>(v2055)
  t346 = extract<55:48>(v2055)
  t347 = extract<47:40>(v2055)
  t348 = extract<39:32>(v2055)
  t349 = extract<31:24>(v2055)
  t350 = extract<23:16>(v2055)
  t351 = extract<15:8>(v2055)
  t352 = extract<63:56>(v2057)
  t353 = extract<55:48>(v2057)
  t354 = extract<47:40>(v2057)
  t355 = extract<39:32>(v2057)
  t356 = extract<31:24>(v2057)
  t357 = extract<23:16>(v2057)
  t358 = extract<15:8>(v2057)
  t359 = extract<63:56>(v2403)
  t360 = extract<55:48>(v2403)
  t361 = extract<47:40>(v2403)
  t362 = extract<39:32>(v2403)
  t363 = extract<31:24>(v2403)
  t364 = extract<23:16>(v2403)
  t365 = extract<15:8>(v2403)
  t366 = extract<63:56>(v2059)
  t367 = extract<55:48>(v2059)
  t368 = extract<47:40>(v2059)
  t369 = extract<39:32>(v2059)
  t370 = extract<31:24>(v2059)
  t371 = extract<23:16>(v2059)
  t372 = extract<15:8>(v2059)
  t373 = extract<63:56>(v2049)
  t374 = extract<55:48>(v2049)
  t375 = extract<47:40>(v2049)
  t376 = extract<39:32>(v2049)
  t377 = extract<31:24>(v2049)
  t378 = extract<23:16>(v2049)
  t379 = extract<15:8>(v2049)
  t380 = extract<31:0>(v2850)
  t381 = extract<31:0>(v2921)
  t382 = extract<63:56>(v2964)
  t383 = extract<55:48>(v2964)
  t384 = extract<47:40>(v2964)
  t385 = extract<39:32>(v2964)
  t386 = extract<31:24>(v2964)
  t387 = extract<23:16>(v2964)
  t388 = extract<15:8>(v2964)
  t389 = extract<31:0>(v3003)
  t390 = extract<31:0>(v3076)
  t391 = extract<31:0>(v3169)
  t392 = (v3208 - v3215)
  t393 = (extract<31:0>(v3227) & extract<31:0>(v3152))
  t394 = extract<63:56>(v3230)
  t395 = extract<55:48>(v3230)
  t396 = extract<47:40>(v3230)
  t397 = extract<39:32>(v3230)
  t398 = extract<31:24>(v3229)
  t399 = extract<23:16>(v3229)
  t400 = extract<15:8>(v3229)
  t401 = extract<63:56>(v5566)
  t402 = extract<55:48>(v5566)
  t403 = extract<47:40>(v5566)
  t404 = extract<39:32>(v5566)
  t405 = extract<31:24>(v5566)
  t406 = extract<23:16>(v5566)
  t407 = extract<15:8>(v5566)
  t408 = extract<63:56>(v5574)
  t409 = extract<55:48>(v5574)
  t410 = extract<47:40>(v5574)
  t411 = extract<39:32>(v5574)
  t412 = extract<31:24>(v5574)
  t413 = extract<23:16>(v5574)
  t414 = extract<15:8>(v5574)
  t415 = extract<63:56>(v5685)
  t416 = extract<55:48>(v5685)
  t417 = extract<47:40>(v5685)
  t418 = extract<39:32>(v5685)
  t419 = extract<31:24>(v5685)
  t420 = extract<23:16>(v5685)
  t421 = extract<15:8>(v5685)
  t422 = (v6103 - v6094)
  t423 = ((0x9e1d165 + extract<31:0>(v6134)) + zext<?>(v6150))
  t424 = extract<63:56>(v6110)
  t425 = extract<55:48>(v6110)
  t426 = extract<47:40>(v6110)
  t427 = extract<39:32>(v6110)
  t428 = extract<31:24>(v6110)
  t429 = extract<23:16>(v6110)
  t430 = extract<15:8>(v6110)
  t431 = extract<63:56>(v6509)
  t432 = extract<55:48>(v6509)
  t433 = extract<47:40>(v6509)
  t434 = extract<39:32>(v6509)
  t435 = extract<31:24>(v6509)
  t436 = extract<23:16>(v6509)
  t437 = extract<15:8>(v6509)
  t438 = extract<63:56>(v7171)
  t439 = extract<55:48>(v7171)
  t440 = extract<47:40>(v7171)
  t441 = extract<39:32>(v7171)
  t442 = extract<31:24>(v7171)
  t443 = extract<23:16>(v7171)
  t444 = extract<15:8>(v7171)
  t445 = extract<63:56>(v7200)
  t446 = extract<55:48>(v7200)
  t447 = extract<47:40>(v7200)
  t448 = extract<39:32>(v7200)
  t449 = extract<31:24>(v7200)
  t450 = extract<23:16>(v7200)
  t451 = extract<15:8>(v7200)
  t452 = (v7228 - v7219)
  t453 = extract<31:0>(v7237)
  t454 = (v7252 + zext<?>(v7246))
  t455 = extract<63:56>(v7379)
  t456 = extract<55:48>(v7379)
  t457 = extract<47:40>(v7379)
  t458 = extract<39:32>(v7379)
  t459 = extract<31:24>(v7379)
  t460 = extract<23:16>(v7379)
  t461 = extract<15:8>(v7379)
  t462 = (v7411 - 0x14)
  t463 = (extract<31:0>(v7396) + zext<?>(v7420))
  t464 = (v7482 - 0x38)
  t465 = (extract<31:0>(v7237) + zext<?>(v7491))
  t466 = extract<63:56>(v7686)
  t467 = extract<55:48>(v7686)
  t468 = extract<47:40>(v7686)
  t469 = extract<39:32>(v7686)
  t470 = extract<31:24>(v7686)
  t471 = extract<23:16>(v7686)
  t472 = extract<15:8>(v7686)
  t473 = extract<63:56>(v7701)
  t474 = extract<55:48>(v7701)
  t475 = extract<47:40>(v7701)
  t476 = extract<39:32>(v7701)
  t477 = extract<31:24>(v7701)
  t478 = extract<23:16>(v7701)
  t479 = extract<15:8>(v7701)
  t480 = (v7727 - 0x8)
  t481 = (extract<31:0>(v7718) + zext<?>(v7736))
  t482 = extract<63:56>(v7758)
  t483 = extract<55:48>(v7758)
  t484 = extract<47:40>(v7758)
  t485 = extract<39:32>(v7758)
  t486 = extract<31:24>(v7758)
  t487 = extract<23:16>(v7758)
  t488 = extract<15:8>(v7758)
  t489 = extract<63:56>(v8166)
  t490 = extract<55:48>(v8166)
  t491 = extract<47:40>(v8166)
  t492 = extract<39:32>(v8166)
  t493 = extract<31:24>(v8166)
  t494 = extract<23:16>(v8166)
  t495 = extract<15:8>(v8166)
  t496 = extract<63:56>(v8179)
  t497 = extract<55:48>(v8179)
  t498 = extract<47:40>(v8179)
  t499 = extract<39:32>(v8179)
  t500 = extract<31:24>(v8179)
  t501 = extract<23:16>(v8179)
  t502 = extract<15:8>(v8179)
  t503 = extract<63:56>(v8192)
  t504 = extract<55:48>(v8192)
  t505 = extract<47:40>(v8192)
  t506 = extract<39:32>(v8192)
  t507 = extract<31:24>(v8192)
  t508 = extract<23:16>(v8192)
  t509 = extract<15:8>(v8192)
  t510 = extract<63:56>(v8205)
  t511 = extract<55:48>(v8205)
  t512 = extract<47:40>(v8205)
  t513 = extract<39:32>(v8205)
  t514 = extract<31:24>(v8205)
  t515 = extract<23:16>(v8205)
  t516 = extract<15:8>(v8205)
  t517 = extract<63:56>(v8231)
  t518 = extract<55:48>(v8231)
  t519 = extract<47:40>(v8231)
  t520 = extract<39:32>(v8231)
  t521 = extract<31:24>(v8231)
  t522 = extract<23:16>(v8231)
  t523 = extract<15:8>(v8231)
  t524 = extract<63:56>(v8244)
  t525 = extract<55:48>(v8244)
  t526 = extract<47:40>(v8244)
  t527 = extract<39:32>(v8244)
  t528 = extract<31:24>(v8244)
  t529 = extract<23:16>(v8244)
  t530 = extract<15:8>(v8244)
  t531 = extract<31:0>(v9342)
  t532 = extract<31:0>(v9414)
  t533 = extract<31:0>(v9488)
  t534 = extract<63:56>(v9622)
  t535 = extract<55:48>(v9622)
  t536 = extract<47:40>(v9622)
  t537 = extract<39:32>(v9622)
  t538 = extract<31:24>(v9622)
  t539 = extract<23:16>(v9622)
  t540 = extract<15:8>(v9622)
  t541 = extract<31:0>(v9659)
  t542 = extract<63:56>(v9721)
  t543 = extract<55:48>(v9721)
  t544 = extract<47:40>(v9721)
  t545 = extract<39:32>(v9721)
  t546 = extract<31:24>(v9721)
  t547 = extract<23:16>(v9721)
  t548 = extract<15:8>(v9721)
  t549 = extract<31:0>(v9760)
  t550 = (((v9627 == 1) ? 0x1 : 0x0) & 0x1)
  t551 = zext<?>(v9788)
  t552 = (extract<31:0>(v9741) & v9789)
  t553 = extract<63:56>(v9793)
  t554 = extract<55:48>(v9793)
  t555 = extract<47:40>(v9793)
  t556 = extract<39:32>(v9793)
  t557 = extract<31:24>(v9792)
  t558 = extract<23:16>(v9792)
  t559 = extract<15:8>(v9792)
  t560 = extract<63:56>(v9824)
  t561 = extract<55:48>(v9824)
  t562 = extract<47:40>(v9824)
  t563 = extract<39:32>(v9824)
  t564 = extract<31:24>(v9824)
  t565 = extract<23:16>(v9824)
  t566 = extract<15:8>(v9824)
  t567 = extract<31:0>(v10105)
  t568 = extract<63:56>(v10417)
  t569 = extract<55:48>(v10417)
  t570 = extract<47:40>(v10417)
  t571 = extract<39:32>(v10417)
  t572 = extract<31:24>(v10417)
  t573 = extract<23:16>(v10417)
  t574 = extract<15:8>(v10417)
  t575 = extract<63:56>(v10545)
  t576 = extract<55:48>(v10545)
  t577 = extract<47:40>(v10545)
  t578 = extract<39:32>(v10545)
  t579 = extract<31:24>(v10545)
  t580 = extract<23:16>(v10545)
  t581 = extract<15:8>(v10545)
  t582 = (((v10620 == 0) ? 0x1 : 0x0) & 0x5a)
  t583 = zext<?>(v10638)
  t584 = extract<63:56>(v10740)
  t585 = extract<55:48>(v10740)
  t586 = extract<47:40>(v10740)
  t587 = extract<39:32>(v10740)
  t588 = extract<31:24>(v10740)
  t589 = extract<23:16>(v10740)
  t590 = extract<15:8>(v10740)
  t591 = extract<31:0>(v10923)
  t592 = (v11031 & 0x3ffffff)
  t593 = extract<31:0>((0x10 + v10923))
  t594 = (v11042 & 0x3ffffff)
  t595 = extract<31:0>(v11057)
  t596 = (v11064 & 0x3ffffff)
  t597 = (v11045 - v11034)
  t598 = (extract<31:0>(v11057) + zext<?>(v11077))
  t599 = (0x3ffffff & v11083)
  t600 = (v11109 - v11067)
  t601 = extract<63:56>(v11148)
  t602 = extract<55:48>(v11148)
  t603 = extract<47:40>(v11148)
  t604 = extract<39:32>(v11148)
  t605 = extract<31:24>(v11148)
  t606 = extract<23:16>(v11148)
  t607 = extract<15:8>(v11148)
  t608 = extract<63:56>(v11161)
  t609 = extract<55:48>(v11161)
  t610 = extract<47:40>(v11161)
  t611 = extract<39:32>(v11161)
  t612 = extract<31:24>(v11161)
  t613 = extract<23:16>(v11161)
  t614 = extract<15:8>(v11161)
  t615 = extract<63:56>(v10598)
  t616 = extract<55:48>(v10598)
  t617 = extract<47:40>(v10598)
  t618 = extract<39:32>(v10598)
  t619 = extract<31:24>(v10598)
  t620 = extract<23:16>(v10598)
  t621 = extract<15:8>(v10598)
  t622 = extract<63:56>(v10659)
  t623 = extract<55:48>(v10659)
  t624 = extract<47:40>(v10659)
  t625 = extract<39:32>(v10659)
  t626 = extract<31:24>(v10659)
  t627 = extract<23:16>(v10659)
  t628 = extract<15:8>(v10659)
  t629 = extract<63:56>(v11196)
  t630 = extract<55:48>(v11196)
  t631 = extract<47:40>(v11196)
  t632 = extract<39:32>(v11196)
  t633 = extract<31:24>(v11196)
  t634 = extract<23:16>(v11196)
  t635 = extract<15:8>(v11196)
  t636 = extract<63:56>(v10999)
  t637 = extract<55:48>(v10999)
  t638 = extract<47:40>(v10999)
  t639 = extract<39:32>(v10999)
  t640 = extract<31:24>(v10999)
  t641 = extract<23:16>(v10999)
  t642 = extract<15:8>(v10999)
  t643 = extract<63:56>(v11021)
  t644 = extract<55:48>(v11021)
  t645 = extract<47:40>(v11021)
  t646 = extract<39:32>(v11021)
  t647 = extract<31:24>(v11021)
  t648 = extract<23:16>(v11021)
  t649 = extract<15:8>(v11021)
  t650 = (extract<15:0>(v11131) + zext<?>(v11140))
  t651 = zext<?>(v11259)
  t652 = extract<63:56>(v11393)
  t653 = extract<55:48>(v11393)
  t654 = extract<47:40>(v11393)
  t655 = extract<39:32>(v11393)
  t656 = extract<31:24>(v11393)
  t657 = extract<23:16>(v11393)
  t658 = extract<15:8>(v11393)
  t659 = extract<63:56>(v11486)
  t660 = extract<55:48>(v11486)
  t661 = extract<47:40>(v11486)
  t662 = extract<39:32>(v11486)
  t663 = extract<31:24>(v11486)
  t664 = extract<23:16>(v11486)
  t665 = extract<15:8>(v11486)
  t666 = extract<63:56>(v11581)
  t667 = extract<55:48>(v11581)
  t668 = extract<47:40>(v11581)
  t669 = extract<39:32>(v11581)
  t670 = extract<31:24>(v11581)
  t671 = extract<23:16>(v11581)
  t672 = extract<15:8>(v11581)
  t673 = extract<63:56>(v11614)
  t674 = extract<55:48>(v11614)
  t675 = extract<47:40>(v11614)
  t676 = extract<39:32>(v11614)
  t677 = extract<31:24>(v11614)
  t678 = extract<23:16>(v11614)
  t679 = extract<15:8>(v11614)
  t680 = extract<63:56>(v11851)
  t681 = extract<55:48>(v11851)
  t682 = extract<47:40>(v11851)
  t683 = extract<39:32>(v11851)
  t684 = extract<31:24>(v11851)
  t685 = extract<23:16>(v11851)
  t686 = extract<15:8>(v11851)
  t687 = extract<63:56>(v11859)
  t688 = extract<55:48>(v11859)
  t689 = extract<47:40>(v11859)
  t690 = extract<39:32>(v11859)
  t691 = extract<31:24>(v11859)
  t692 = extract<23:16>(v11859)
  t693 = extract<15:8>(v11859)
  t694 = extract<63:56>(v11891)
  t695 = extract<55:48>(v11891)
  t696 = extract<47:40>(v11891)
  t697 = extract<39:32>(v11891)
  t698 = extract<31:24>(v11891)
  t699 = extract<23:16>(v11891)
  t700 = extract<15:8>(v11891)
  t701 = extract<63:56>(v11889)
  t702 = extract<55:48>(v11889)
  t703 = extract<47:40>(v11889)
  t704 = extract<39:32>(v11889)
  t705 = extract<31:24>(v11889)
  t706 = extract<23:16>(v11889)
  t707 = extract<15:8>(v11889)
  t708 = extract<63:56>(v11973)
  t709 = extract<55:48>(v11973)
  t710 = extract<47:40>(v11973)
  t711 = extract<39:32>(v11973)
  t712 = extract<31:24>(v11973)
  t713 = extract<23:16>(v11973)
  t714 = extract<15:8>(v11973)
  t715 = extract<63:56>(v12010)
  t716 = extract<55:48>(v12010)
  t717 = extract<47:40>(v12010)
  t718 = extract<39:32>(v12010)
  t719 = extract<31:24>(v12010)
  t720 = extract<23:16>(v12010)
  t721 = extract<15:8>(v12010)
  t722 = extract<63:56>(v12023)
  t723 = extract<55:48>(v12023)
  t724 = extract<47:40>(v12023)
  t725 = extract<39:32>(v12023)
  t726 = extract<31:24>(v12023)
  t727 = extract<23:16>(v12023)
  t728 = extract<15:8>(v12023)
  t729 = (v12228 & v12213)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141828a47: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1419c607c: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1419c6084: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v2770;

    // 0x1419c6096: mov r8, rsi
    r8 = v2829;

    // 0x1419c6099: xor r8, rdi
    r8 = t1;

    // 0x1419c609c: imul r8, rdi
    r8 = t2;

    // 0x1419c60a0: mov rdx, r8
    rdx = v2844;

    // 0x1419c60a3: shr rdx, 0x3c
    rdx = t3;

    // 0x1419c60ae: mov r9, r8
    r9 = v2844;

    // 0x1419c60b3: shr r9, cl
    r9 = t4;

    // 0x1419c60b6: mov ecx, edx
    rcx = t5;

    // 0x1419c60b8: shr r9, cl
    r9 = t6;

    // 0x1419c60bb: xor r9, r8
    r9 = t7;

    // 0x1419c60be: mov r11, r9
    r11 = v2895;

    // 0x1419c60cb: mov r10, rsi
    r10 = v2829;

    // 0x1419c60ce: xor r10, r9
    r10 = t8;

    // 0x1419c60d1: imul r10, r9
    r10 = t9;

    // 0x1419c60d5: mov rdx, r10
    rdx = v2915;

    // 0x1419c60d8: shr rdx, 0x3c
    rdx = t10;

    // 0x1419c60dc: mov r8, r10
    r8 = v2915;

    // 0x1419c60e1: shr r8, cl
    r8 = t11;

    // 0x1419c60e4: mov ecx, edx
    rcx = t12;

    // 0x1419c60e6: shr r8, cl
    r8 = t13;

    // 0x1419c60e9: imul r11, rdi
    r11 = t14;

    // 0x1419c60ed: xor r8, r10
    r8 = t15;

    // 0x1419c60f0: imul r8, r9
    r8 = t16;

    // 0x1419c60f4: xor r11, r8
    r11 = t17;

    // 0x1419c60f7: mov rbx, r11
    rbx = v2964;

    // 0x1419c6116: mov r11, rsi
    r11 = v2829;

    // 0x1419c6119: xor r11, r10
    r11 = t18;

    // 0x1419c611c: imul r11, r10
    r11 = t19;

    // 0x1419c6120: mov rdx, r11
    rdx = v2997;

    // 0x1419c6123: shr rdx, 0x3c
    rdx = t20;

    // 0x1419c6127: mov r9, r11
    r9 = v2997;

    // 0x1419c612c: shr r9, cl
    r9 = t21;

    // 0x1419c612f: mov ecx, edx
    rcx = t22;

    // 0x1419c6131: shr r9, cl
    r9 = t23;

    // 0x1419c6134: add rdi, rbx
    rdi = t24;

    // 0x1419c6137: xor r9, r11
    r9 = t25;

    // 0x1419c613a: imul r9, r10
    r9 = t26;

    // 0x1419c613e: xor r9, r8
    r9 = t27;

    // 0x1419c6155: mov rbx, rsi
    rbx = v2829;

    // 0x1419c6158: xor rbx, r11
    rbx = t28;

    // 0x1419c615b: imul rbx, r11
    rbx = t29;

    // 0x1419c615f: mov rdx, rbx
    rdx = v3070;

    // 0x1419c6162: shr rdx, 0x3c
    rdx = t30;

    // 0x1419c6166: mov r14, rbx
    r14 = v3070;

    // 0x1419c616b: shr r14, cl
    r14 = t31;

    // 0x1419c616e: mov ecx, edx
    rcx = t32;

    // 0x1419c6170: shr r14, cl
    r14 = t33;

    // 0x1419c6173: xor r10, r9
    r10 = t34;

    // 0x1419c6176: xor r14, rbx
    r14 = t35;

    // 0x1419c6179: imul r14, r11
    r14 = t36;

    // 0x1419c617d: xor r14, r8
    r14 = t37;

    // 0x1419c618a: xor rcx, r14
    rcx = t38;

    // 0x1419c618f: or rcx, r10
    rcx = t39;

    // 0x1419c6192: sete bl
    rbx = t40;

    // 0x1419c619f: xor rsi, r9
    rsi = t41;

    // 0x1419c61a2: imul rsi, r9
    rsi = t42;

    // 0x1419c61a6: mov rdx, rsi
    rdx = v3163;

    // 0x1419c61a9: shr rdx, 0x3c
    rdx = t43;

    // 0x1419c61ad: mov r10, rsi
    r10 = v3163;

    // 0x1419c61b2: shr r10, cl
    r10 = t44;

    // 0x1419c61b5: mov ecx, edx
    rcx = t45;

    // 0x1419c61b7: shr r10, cl
    r10 = t46;

    // 0x1419c61ba: xor r10, rsi
    r10 = t47;

    // 0x1419c61bd: imul r10, r9
    r10 = t48;

    // 0x1419c61c1: xor r10, r8
    r10 = t49;

    // 0x1419c61d6: sete al
    rax = t50;

    // 0x1419c61d9: and eax, ebx
    rax = t51;

    // 0x1419c61e0: imul rdi, rax
    rdi = t52;

    // 0x1419c620e: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x1419c622a: mov r11, rcx
    r11 = v3307;

    // 0x1419c622d: mov rax, rcx
    rax = v3307;

    // 0x1419c6237: mov rdx, r11
    rdx = v3322;

    // 0x1419c6241: mov r13, r15
    r13 = v2831;

    // 0x1419c624f: mov r8, r11
    r8 = v3322;

    // 0x1419c625a: shr r8, cl
    r8 = v3369;

    // 0x1419c6267: mov r14, rax
    r14 = v3313;

    // 0x1419c6271: mov rdx, r14
    rdx = v3396;

    // 0x1419c6278: mov r10, r14
    r10 = v3396;

    // 0x1419c62a6: mov r11, rax
    r11 = v3313;

    // 0x1419c62b0: mov rdx, r11
    rdx = v3480;

    // 0x1419c62b7: mov rbx, r11
    rbx = v3480;

    // 0x1419c62f6: mov r11, rax
    r11 = v3313;

    // 0x1419c6300: mov rdx, r11
    rdx = v3567;

    // 0x1419c6307: mov rbx, r11
    rbx = v3567;

    // 0x1419c6310: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2742;

    // 0x1419c634d: sub r8, rdi
    r8 = t53;

    // 0x1419c6357: mov r9, qword ptr [r12 + 0x1a8]
    r9 = v2755;

    // 0x1419c637c: mov r12, r9
    r12 = v3696;

    // 0x1419c6386: mov rdx, r12
    rdx = v3725;

    // 0x1419c638d: mov r14, r12
    r14 = v3725;

    // 0x1419c639b: shr r14, cl
    r14 = v3744;

    // 0x1419c63a8: mov rbp, r9
    rbp = v3696;

    // 0x1419c63b2: mov rdx, rbp
    rdx = v3771;

    // 0x1419c63b9: mov r15, rbp
    r15 = v3771;

    // 0x1419c63e1: mov r12, r9
    r12 = v3696;

    // 0x1419c63eb: mov rdx, r12
    rdx = v3844;

    // 0x1419c63f2: mov r13, r12
    r13 = v3844;

    // 0x1419c6430: mov r12, r9
    r12 = v3696;

    // 0x1419c643a: mov rdx, r12
    rdx = v3931;

    // 0x1419c6441: mov r13, r12
    r13 = v3931;

    // 0x1419c6481: mov r15, qword ptr [rsp + 0x68]
    r15 = v3313;

    // 0x1419c648d: mov rdx, r15
    rdx = v4027;

    // 0x1419c6494: mov rax, r15
    rax = v4027;

    // 0x1419c64a8: mov r12, rcx
    r12 = v4062;

    // 0x1419c64c2: add r8, rdi
    r8 = v3248;

    // 0x1419c64c5: mov rcx, rax
    rcx = v4093;

    // 0x1419c64c8: sub rcx, r8
    rcx = t54;

    // 0x1419c64d5: add rbx, rcx
    rbx = t55;

    // 0x1419c64e2: mov rdi, r9
    rdi = v3696;

    // 0x1419c64ec: mov rdx, rdi
    rdx = v4150;

    // 0x1419c64f3: mov r10, rdi
    r10 = v4150;

    // 0x1419c650d: mov r15, r9
    r15 = v3696;

    // 0x1419c6517: mov rdx, r15
    rdx = v4201;

    // 0x1419c651e: mov rdi, r15
    rdi = v4201;

    // 0x1419c6543: mov r14, r9
    r14 = v3696;

    // 0x1419c654d: mov rdx, r14
    rdx = v4267;

    // 0x1419c6554: mov r15, r14
    r15 = v4267;

    // 0x1419c659a: mov r14, r9
    r14 = v3696;

    // 0x1419c65a4: mov rdx, r14
    rdx = v4360;

    // 0x1419c65ab: mov r15, r14
    r15 = v4360;

    // 0x1419c65e8: mov r10, rdx
    r10 = v4440;

    // 0x1419c6601: mov rdx, r9
    rdx = v4469;

    // 0x1419c6608: mov rax, r9
    rax = v4469;

    // 0x1419c6628: add rbx, r8
    rbx = v4111;

    // 0x1419c662b: mov rcx, rax
    rcx = v4513;

    // 0x1419c662e: sub rcx, rbx
    rcx = t56;

    // 0x1419c663b: add rbp, rcx
    rbp = t57;

    // 0x1419c664e: mov rdi, qword ptr [rsp + 0x50]
    rdi = v2831;

    // 0x1419c6666: mov rax, qword ptr [rsp + 0x60]
    rax = v3681;

    // 0x1419c666b: mov r11, rax
    r11 = v4588;

    // 0x1419c6675: mov rsi, r11
    rsi = v4599;

    // 0x1419c667e: mov r8, rdi
    r8 = v4572;

    // 0x1419c6687: mov r9, r11
    r9 = v4599;

    // 0x1419c669e: mov r15, rax
    r15 = v4588;

    // 0x1419c66a8: mov rsi, r15
    rsi = v4662;

    // 0x1419c66af: mov rdi, r15
    rdi = v4662;

    // 0x1419c66d7: mov r11, rax
    r11 = v4588;

    // 0x1419c66e1: mov rsi, r11
    rsi = v4735;

    // 0x1419c66e8: mov r14, r11
    r14 = v4735;

    // 0x1419c6730: lea r15, [rbx + rbp]
    r15 = v4531;

    // 0x1419c673e: sub r12, r15
    r12 = t58;

    // 0x1419c6756: mov r11, rax
    r11 = v4588;

    // 0x1419c6760: mov rsi, r11
    rsi = v4871;

    // 0x1419c6767: mov r13, r11
    r13 = v4871;

    // 0x1419c679d: mov r14, rsi
    r14 = v4945;

    // 0x1419c67af: mov r11, rax
    r11 = v4588;

    // 0x1419c67b9: mov rsi, r11
    rsi = v4976;

    // 0x1419c67c0: mov rax, r11
    rax = v4976;

    // 0x1419c67df: mov rcx, rax
    rcx = v5020;

    // 0x1419c67e2: sub rcx, rbx
    rcx = t59;

    // 0x1419c67e5: sub rcx, rbp
    rcx = v5040;

    // 0x1419c67e8: sub rcx, r12
    rcx = v5048;

    // 0x1419c67f5: add r9, rcx
    r9 = t60;

    // 0x1419c6802: mov rdi, qword ptr [rsp + 0x38]
    rdi = v3591;

    // 0x1419c6807: mov r11, rdi
    r11 = v5076;

    // 0x1419c6811: mov rsi, r11
    rsi = v5087;

    // 0x1419c6818: mov r13, r11
    r13 = v5087;

    // 0x1419c6832: mov rsi, rdi
    rsi = v5076;

    // 0x1419c683c: mov r10, rsi
    r10 = v5138;

    // 0x1419c6843: mov r11, rsi
    r11 = v5138;

    // 0x1419c684e: shr r11, cl
    r11 = v5155;

    // 0x1419c6869: mov r8, rdi
    r8 = v5076;

    // 0x1419c6873: mov rsi, r8
    rsi = v5204;

    // 0x1419c687a: mov r10, r8
    r10 = v5204;

    // 0x1419c68c0: mov r10, rdi
    r10 = v5076;

    // 0x1419c68c3: mov r14, rdi
    r14 = v5076;

    // 0x1419c68cd: mov rsi, r10
    rsi = v5299;

    // 0x1419c68d4: mov r8, r10
    r8 = v5299;

    // 0x1419c690e: mov rsi, r14
    rsi = v5290;

    // 0x1419c6918: mov rax, rsi
    rax = v5387;

    // 0x1419c691f: mov r8, rsi
    r8 = v5387;

    // 0x1419c6942: mov rax, r8
    rax = v5440;

    // 0x1419c6945: sub rax, rbx
    rax = t61;

    // 0x1419c6948: sub rax, rbp
    rax = v5460;

    // 0x1419c694b: sub rax, r12
    rax = v5468;

    // 0x1419c694e: sub rax, r9
    rax = v5476;

    // 0x1419c695b: add rcx, rax
    rcx = t62;

    // 0x1419c695e: mov rdi, qword ptr [rsp + 0x40]
    rdi = v2673;

    // 0x1419c6963: mov rax, qword ptr [rdi]
    rax = v2710;

    // 0x1419c696b: add r15, rax
    r15 = t63;

    // 0x1419c696e: add r15, r12
    r15 = v5517;

    // 0x1419c6971: add r15, r9
    r15 = v5525;

    // 0x1419c697e: add rax, r15
    rax = t64;

    // 0x1419c698a: add rax, rcx
    rax = v5543;

    // 0x1419c698d: mov r9, rax
    r9 = v5566;

    // 0x1419c6998: mov rcx, qword ptr [rsp + 0x48]
    rcx = v3622;

    // 0x1419c699d: mov r13, qword ptr [rsp + 0x20]
    r13 = v4822;

    // 0x1419c69a2: or rcx, r13
    rcx = v5589;

    // 0x1419c69a5: mov rbp, qword ptr [rsp + 0x70]
    rbp = v3230;

    // 0x1419c69aa: or rcx, rbp
    rcx = v5598;

    // 0x1419c69ad: or rcx, r10
    rcx = v5600;

    // 0x1419c69b0: mov r14, qword ptr [rsp + 0x28]
    r14 = v4945;

    // 0x1419c69b5: or rcx, r14
    rcx = v5607;

    // 0x1419c69b8: mov r10, qword ptr [rsp + 0x10]
    r10 = v4440;

    // 0x1419c69bd: or rcx, r10
    rcx = v5616;

    // 0x1419c69c0: mov rsi, qword ptr [rsp + 0x30]
    rsi = v4062;

    // 0x1419c69c5: or rcx, rsi
    rcx = v5625;

    // 0x1419c69d2: imul rax, rcx
    rax = t65;

    // 0x1419c69e0: add rdx, rax
    rdx = t66;

    // 0x1419c69e3: mov rax, rdi
    rax = v5502;

    // 0x1419c69e6: mov rdi, qword ptr [rdi + 0xc0]
    rdi = v2390;

    // 0x1419c69f2: mov r15, qword ptr [rax + 0x120]
    r15 = v2057;

    // 0x1419c69fc: imul rdx, qword ptr [rax + 0xa8]
    rdx = t67;

    // 0x1419c6a0b: mov rdx, rax
    rdx = v5657;

    // 0x1419c6a0e: mov rax, qword ptr [rsp + 0x50]
    rax = v2831;

    // 0x1419c6a23: mov r9, qword ptr [rsp + 0x68]
    r9 = v3313;

    // 0x1419c6a2c: mov rdx, qword ptr [rdx + 0xf0]
    rdx = v2406;

    // 0x1419c6a33: add rdx, rdi
    rdx = v5717;

    // 0x1419c6a3e: or r11, rsi
    r11 = v5733;

    // 0x1419c6a41: imul r11, rdx
    r11 = v5723;

    // 0x1419c6a45: mov rsi, qword ptr [rsp + 0x38]
    rsi = v3591;

    // 0x1419c6a4a: mov rbx, rsi
    rbx = v5751;

    // 0x1419c6a4d: mov r8, qword ptr [rsp + 0x90]
    r8 = v3294;

    // 0x1419c6a6b: add rbx, rdi
    rbx = v5766;

    // 0x1419c6a75: sub rdx, rbx
    rdx = v5790;

    // 0x1419c6a78: mov rax, r9
    rax = v5715;

    // 0x1419c6a86: add r12, rdi
    r12 = v5820;

    // 0x1419c6a89: lea rax, [rdi + r8]
    rax = v5755;

    // 0x1419c6a8d: sub rax, rbx
    rax = v5832;

    // 0x1419c6a90: sub r12, rbx
    r12 = v5824;

    // 0x1419c6a93: add r11, rbx
    r11 = v5786;

    // 0x1419c6a9a: sub r12, rax
    r12 = v5842;

    // 0x1419c6a9d: sub rdx, rax
    rdx = v5798;

    // 0x1419c6aa0: add r11, rax
    r11 = v5858;

    // 0x1419c6aa7: sub rdx, r12
    rdx = v5870;

    // 0x1419c6aaa: add r11, r12
    r11 = v5886;

    // 0x1419c6ab3: add r11, rdx
    r11 = v5906;

    // 0x1419c6ac0: imul rax, rcx
    rax = t68;

    // 0x1419c6ace: add rdi, rax
    rdi = t69;

    // 0x1419c6aea: mov rax, r9
    rax = v5715;

    // 0x1419c6af4: mov rdx, rax
    rdx = v5955;

    // 0x1419c6afb: mov r13, rax
    r13 = v5955;

    // 0x1419c6b0e: add r12, qword ptr [rsp + 0xa8]
    r12 = t70;

    // 0x1419c6b23: mov rax, r9
    rax = v5715;

    // 0x1419c6b2d: mov rdx, rax
    rdx = v6016;

    // 0x1419c6b34: mov r9, rax
    r9 = v6016;

    // 0x1419c6b74: mov r9, r15
    r9 = v5672;

    // 0x1419c6b77: and r9, rax
    r9 = t71;

    // 0x1419c6b7a: lea rbx, [rdx + r15]
    rbx = t72;

    // 0x1419c6b7e: and rbx, rax
    rbx = t73;

    // 0x1419c6b81: imul rdi, r15
    rdi = t74;

    // 0x1419c6b85: imul r12, rbp
    r12 = t75;

    // 0x1419c6b93: mov rsi, rcx
    rsi = v6118;

    // 0x1419c6b96: sub rsi, r12
    rsi = t76;

    // 0x1419c6b9f: shr r15, 0x24
    r15 = t77;

    // 0x1419c6baa: adc edx, r15d
    rdx = t78;

    // 0x1419c6bad: shl rdx, 0x24
    rdx = t79;

    // 0x1419c6bb1: or rdx, rbx
    rdx = t80;

    // 0x1419c6bb4: add rsi, r12
    rsi = v6114;

    // 0x1419c6bc1: sub rbx, rsi
    rbx = t81;

    // 0x1419c6bc4: add rdx, rbx
    rdx = t82;

    // 0x1419c6bcd: add rsi, rdx
    rsi = v6179;

    // 0x1419c6bd0: sub rcx, rsi
    rcx = t83;

    // 0x1419c6bd3: mov r15, rcx
    r15 = v6217;

    // 0x1419c6bf2: mov rbp, r8
    rbp = v5755;

    // 0x1419c6c0e: mov r13, r8
    r13 = v5755;

    // 0x1419c6c18: mov r10, qword ptr [rsp + 0x40]
    r10 = v2673;

    // 0x1419c6c48: add rdi, rbx
    rdi = t84;

    // 0x1419c6c4b: add rbx, r8
    rbx = t85;

    // 0x1419c6c4e: sub rdi, rdx
    rdi = v6381;

    // 0x1419c6c51: sub rbx, rdx
    rbx = v6389;

    // 0x1419c6c54: sub rdi, r15
    rdi = v6397;

    // 0x1419c6c57: sub rcx, r15
    rcx = v6217;

    // 0x1419c6c5a: sub rbx, r15
    rbx = v6405;

    // 0x1419c6c5d: add r15, rsi
    r15 = v6209;

    // 0x1419c6c60: mov r14, qword ptr [rsp + 0x20]
    r14 = v4822;

    // 0x1419c6c69: sub rcx, rdi
    rcx = v6421;

    // 0x1419c6c6c: sub rbx, rdi
    rbx = v6429;

    // 0x1419c6c6f: add r15, rdi
    r15 = v6437;

    // 0x1419c6c78: sub rbx, rcx
    rbx = v6459;

    // 0x1419c6c7b: add r15, rcx
    r15 = v6467;

    // 0x1419c6c88: add rax, r15
    rax = t86;

    // 0x1419c6c91: add rax, rbx
    rax = v6497;

    // 0x1419c6ca5: mov rsi, qword ptr [rsp + 0x48]
    rsi = v3622;

    // 0x1419c6cae: mov rcx, qword ptr [rsp + 0x58]
    rcx = v5659;

    // 0x1419c6cb3: mov r8, qword ptr [rsp + 8]
    r8 = v5504;

    // 0x1419c6cbc: add rdx, rax
    rdx = v6540;

    // 0x1419c6cef: mov rbp, qword ptr [rsp + 0x70]
    rbp = v3230;

    // 0x1419c6cf4: imul r15, rbp
    r15 = t87;

    // 0x1419c6d02: lea rbx, [r15 + r11]
    rbx = t88;

    // 0x1419c6d18: mov r10, qword ptr [rsp + 0x30]
    r10 = v4062;

    // 0x1419c6d21: sub rax, rcx
    rax = v6532;

    // 0x1419c6d24: add r9, rax
    r9 = v6598;

    // 0x1419c6d27: mov r12, r9
    r12 = v6618;

    // 0x1419c6d2a: mov r8, qword ptr [rsp + 0x10]
    r8 = v4440;

    // 0x1419c6d33: add rcx, r12
    rcx = v6630;

    // 0x1419c6d36: sub rdx, rcx
    rdx = v6542;

    // 0x1419c6d46: add rax, qword ptr [rsp + 0x38]
    rax = v3591;

    // 0x1419c6d4b: sub r9, r12
    r9 = v6618;

    // 0x1419c6d4e: sub rax, r12
    rax = v6660;

    // 0x1419c6d55: sub r9, r13
    r9 = v6668;

    // 0x1419c6d58: mov r12, qword ptr [rsp + 0x28]
    r12 = v4945;

    // 0x1419c6d61: sub rax, r13
    rax = v6676;

    // 0x1419c6d64: sub rax, r9
    rax = v6702;

    // 0x1419c6d74: add rcx, rsi
    rcx = v6600;

    // 0x1419c6d77: add rcx, r13
    rcx = v6684;

    // 0x1419c6d7a: add rcx, r9
    rcx = v6698;

    // 0x1419c6d87: add rax, rcx
    rax = v6752;

    // 0x1419c6d8a: mov r14, qword ptr [rsp + 0x18]
    r14 = v5422;

    // 0x1419c6d93: add rax, rdx
    rax = v6754;

    // 0x1419c6d96: mov r13, qword ptr [rsp + 0x40]
    r13 = v2673;

    // 0x1419c6dac: mov rcx, qword ptr [rsp + 8]
    rcx = v5504;

    // 0x1419c6db4: sub rcx, rdi
    rcx = v6791;

    // 0x1419c6dd8: sub rcx, rdx
    rcx = v6827;

    // 0x1419c6dec: mov rcx, qword ptr [rsp + 0x60]
    rcx = v3681;

    // 0x1419c6df1: sub rcx, rdi
    rcx = v6861;

    // 0x1419c6df4: sub rcx, rdx
    rcx = v6863;

    // 0x1419c6df7: sub rcx, rsi
    rcx = v6871;

    // 0x1419c6dfa: mov r9, rcx
    r9 = v6879;

    // 0x1419c6e0a: add rdx, rdi
    rdx = v6578;

    // 0x1419c6e0d: add rdx, rsi
    rdx = v6857;

    // 0x1419c6e1a: add rsi, rdx
    rsi = v6915;

    // 0x1419c6e21: add rsi, rcx
    rsi = v6917;

    // 0x1419c6e3e: add rax, rcx
    rax = v6793;

    // 0x1419c6e52: imul rax, rbp
    rax = t89;

    // 0x1419c6e56: sub r15, rbx
    r15 = v6586;

    // 0x1419c6e63: add rcx, r15
    rcx = t90;

    // 0x1419c6e6a: sub r15, rcx
    r15 = v6987;

    // 0x1419c6e6d: lea rdx, [r15 + r11]
    rdx = t91;

    // 0x1419c6e75: sub r15, rdx
    r15 = v7009;

    // 0x1419c6e82: add rsi, r15
    rsi = t92;

    // 0x1419c6e8b: sub r15, rsi
    r15 = v7023;

    // 0x1419c6e8e: add r11, r15
    r11 = t93;

    // 0x1419c6e95: sub r15, r11
    r15 = v7045;

    // 0x1419c6ea2: add rdi, r15
    rdi = t94;

    // 0x1419c6ea9: add rax, qword ptr [rsp + 0x58]
    rax = t95;

    // 0x1419c6eae: add rax, rbx
    rax = v7087;

    // 0x1419c6eb1: add rax, rcx
    rax = v7095;

    // 0x1419c6eb4: add rax, rdx
    rax = v7103;

    // 0x1419c6eb7: add rax, rsi
    rax = v7111;

    // 0x1419c6eba: add rax, r11
    rax = v7119;

    // 0x1419c6ebd: add rax, rdi
    rax = v7127;

    // 0x1419c6eca: add rcx, rax
    rcx = t96;

    // 0x1419c6ecd: add rcx, qword ptr [rsp + 0x80]
    rcx = t97;

    // 0x1419c6ed5: mov r12, r13
    r12 = v6776;

    // 0x1419c6edf: pop rbp
    rbp = v2057;

    // 0x1418a2372: mov rbp, rsp
    rbp = v7176;

    // 0x1418a237c: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1418a2384: mov rdi, qword ptr [r12 + 0x120]
    rdi = v6110;

    // 0x1418a2393: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v6962;

    // 0x1418a23a5: mov rax, rcx
    rax = v7198;

    // 0x1418a23a8: and rax, r10
    rax = t98;

    // 0x1418a23ab: lea rdx, [rcx + 0x30]
    rdx = t99;

    // 0x1418a23af: and rdx, r10
    rdx = t100;

    // 0x1418a23b2: mov r13, rcx
    r13 = v7198;

    // 0x1418a23b5: shr r13, 0x25
    r13 = t101;

    // 0x1418a23bc: mov esi, r13d
    rsi = t102;

    // 0x1418a23bf: adc esi, 0
    rsi = t103;

    // 0x1418a23c2: shl rsi, 0x25
    rsi = t104;

    // 0x1418a23c6: or rsi, rdx
    rsi = t105;

    // 0x1418a23d6: seta dl
    rdx = t106;

    // 0x1418a240c: mov rdx, r9
    rdx = v7333;

    // 0x1418a240f: sub rdx, rsi
    rdx = t107;

    // 0x1418a2433: imul rdx, rdi
    rdx = t108;

    // 0x1418a243e: mov r11, rdx
    r11 = v7379;

    // 0x1418a2441: shr r11, 0x25
    r11 = t109;

    // 0x1418a2445: add rdx, 0x14
    rdx = t110;

    // 0x1418a2449: and rdx, r10
    rdx = t111;

    // 0x1418a2450: adc r11d, 0
    r11 = t112;

    // 0x1418a2454: shl r11, 0x25
    r11 = t113;

    // 0x1418a2458: or r11, rdx
    r11 = t114;

    // 0x1418a245b: mov rdx, r9
    rdx = v7333;

    // 0x1418a245e: sub rdx, r11
    rdx = t115;

    // 0x1418a2469: add rcx, 0x38
    rcx = t116;

    // 0x1418a246d: and rcx, r10
    rcx = t117;

    // 0x1418a2474: adc r13d, 0
    r13 = t118;

    // 0x1418a2478: shl r13, 0x25
    r13 = t119;

    // 0x1418a247c: or r13, rcx
    r13 = t120;

    // 0x1418a248c: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1418a2494: mov rcx, r9
    rcx = v7333;

    // 0x1418a249a: mov rdx, rcx
    rdx = v7533;

    // 0x1418a24b4: add r14, r8
    r14 = v7565;

    // 0x1418a24e9: add r8, rdx
    r8 = v7623;

    // 0x1418a24f3: mov rcx, r9
    rcx = v7333;

    // 0x1418a24f6: sub rcx, r13
    rcx = t121;

    // 0x1418a2501: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v5685;

    // 0x1418a251a: imul r8, rcx
    r8 = t122;

    // 0x1418a2525: mov rdx, r8
    rdx = v7701;

    // 0x1418a2528: shr rdx, 0x25
    rdx = t123;

    // 0x1418a252c: lea rcx, [r8 + 8]
    rcx = t124;

    // 0x1418a2530: and rcx, r10
    rcx = t125;

    // 0x1418a2537: adc edx, 0
    rdx = t126;

    // 0x1418a253a: shl rdx, 0x25
    rdx = t127;

    // 0x1418a253e: or rdx, rcx
    rdx = t128;

    // 0x1418a2548: sub r9, rdx
    r9 = t129;

    // 0x1418a2574: mov rdi, rax
    rdi = v7821;

    // 0x1418a2577: mov r14, qword ptr [r12 + 0x1a8]
    r14 = v6929;

    // 0x1418a258d: mov r12, r14
    r12 = v7831;

    // 0x1418a2597: mov rdx, r12
    rdx = v7855;

    // 0x1418a25a5: mov r15, r12
    r15 = v7855;

    // 0x1418a25c6: mov rdx, r14
    rdx = v7831;

    // 0x1418a25d0: mov r8, rdx
    r8 = v7935;

    // 0x1418a25d7: mov rdi, rdx
    rdi = v7935;

    // 0x1418a25fd: mov r8, r14
    r8 = v7831;

    // 0x1418a2607: mov rdx, r8
    rdx = v8001;

    // 0x1418a260e: mov r9, r8
    r9 = v8001;

    // 0x1418a2663: mov rdx, r14
    rdx = v7831;

    // 0x1418a266d: mov r8, rdx
    r8 = v8131;

    // 0x1418a2674: mov r9, rdx
    r9 = v8131;

    // 0x1418a2682: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7161;

    // 0x1418a2686: mov r8, qword ptr [rcx]
    r8 = v5574;

    // 0x1418a268d: mov r8, qword ptr [rcx + 8]
    r8 = v2048;

    // 0x1418a2695: mov r8, qword ptr [rcx + 0x30]
    r8 = v2050;

    // 0x1418a269d: mov r8, qword ptr [rcx + 0xe8]
    r8 = v2051;

    // 0x1418a26a8: mov r8, qword ptr [rcx + 0xf0]
    r8 = v5910;

    // 0x1418a26b3: mov r8, qword ptr [rcx + 0x170]
    r8 = v2049;

    // 0x1418a26c1: mov r8, qword ptr [rcx + 0x198]
    r8 = v6509;

    // 0x1418a26cf: mov r10, qword ptr [rcx + 0x1a0]
    r10 = v6768;

    // 0x1418a26d6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7345;

    // 0x1418a2714: mov rdx, r14
    rdx = v8331;

    // 0x1418a271b: mov r8, r14
    r8 = v8331;

    // 0x1418a275d: mov rsi, r10
    rsi = v8257;

    // 0x1418a2760: mov r15, r10
    r15 = v8257;

    // 0x1418a276a: mov rdx, r15
    rdx = v8440;

    // 0x1418a2771: mov r10, r15
    r10 = v8440;

    // 0x1418a277e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7459;

    // 0x1418a2797: mov r8, rsi
    r8 = v8429;

    // 0x1418a279a: mov r12, rsi
    r12 = v8429;

    // 0x1418a27a4: mov rdx, r8
    rdx = v8501;

    // 0x1418a27ab: mov rsi, r8
    rsi = v8501;

    // 0x1418a27d3: mov r8, r12
    r8 = v8492;

    // 0x1418a27dd: mov rdx, r8
    rdx = v8574;

    // 0x1418a27e4: mov r9, r8
    r9 = v8574;

    // 0x1418a27fe: mov r14, rcx
    r14 = v8609;

    // 0x1418a2835: mov r8, r12
    r8 = v8492;

    // 0x1418a283f: mov rdx, r8
    rdx = v8687;

    // 0x1418a2846: mov r9, r8
    r9 = v8687;

    // 0x1418a2885: mov r14, qword ptr [rbp - 0x38]
    r14 = v8065;

    // 0x1418a2899: mov r15, qword ptr [rbp - 0x48]
    r15 = v7213;

    // 0x1418a28a3: mov rax, qword ptr [rbp - 0x20]
    rax = v7671;

    // 0x1418a28b5: mov r10, qword ptr [rbp - 0x68]
    r10 = v8218;

    // 0x1418a28b9: mov r8, r10
    r8 = v8841;

    // 0x1418a28bc: xor r8, rsi
    r8 = v8839;

    // 0x1418a28c3: mov rdx, r8
    rdx = v8852;

    // 0x1418a28d1: mov rdi, r8
    rdi = v8852;

    // 0x1418a28ef: mov r9, r10
    r9 = v8841;

    // 0x1418a28f2: xor r9, r8
    r9 = v8913;

    // 0x1418a28f9: mov rdx, r9
    rdx = v8924;

    // 0x1418a2900: mov rsi, r9
    rsi = v8924;

    // 0x1418a292e: mov r8, r10
    r8 = v8841;

    // 0x1418a2931: mov r11, r10
    r11 = v8841;

    // 0x1418a2934: xor r8, rdi
    r8 = v8984;

    // 0x1418a293b: mov rdx, r8
    rdx = v8997;

    // 0x1418a2942: mov r10, r8
    r10 = v8997;

    // 0x1418a297c: mov r13, r14
    r13 = v8801;

    // 0x1418a297f: sub rdi, r14
    rdi = v9079;

    // 0x1418a2982: imul rdi, rdx
    rdi = v9083;

    // 0x1418a2997: mov r10, r11
    r10 = v8988;

    // 0x1418a299a: mov r14, r11
    r14 = v8988;

    // 0x1418a299d: xor r10, r9
    r10 = v9104;

    // 0x1418a29a4: mov rdx, r10
    rdx = v9117;

    // 0x1418a29ab: mov r11, r10
    r11 = v9117;

    // 0x1418a29d7: mov r10, rdx
    r10 = v9192;

    // 0x1418a29e7: mov r9, r14
    r9 = v9108;

    // 0x1418a29ea: xor r9, r8
    r9 = v9198;

    // 0x1418a29f1: mov rdx, r9
    rdx = v9209;

    // 0x1418a29f8: mov r11, r9
    r11 = v9209;

    // 0x1418a2a1d: add rdi, r13
    rdi = v9091;

    // 0x1418a2a20: mov rax, r11
    rax = v9271;

    // 0x1418a2a37: mov r10, rcx
    r10 = v9317;

    // 0x1418a2a44: mov r14, qword ptr [rbp - 0x60]
    r14 = v8192;

    // 0x1418a2a48: mov r9, r14
    r9 = v9325;

    // 0x1418a2a4b: xor r9, r8
    r9 = t130;

    // 0x1418a2a4e: imul r9, r8
    r9 = t131;

    // 0x1418a2a52: mov rdx, r9
    rdx = v9336;

    // 0x1418a2a55: shr rdx, 0x3c
    rdx = t132;

    // 0x1418a2a60: mov rsi, r9
    rsi = v9336;

    // 0x1418a2a65: shr rsi, cl
    rsi = t133;

    // 0x1418a2a68: mov ecx, edx
    rcx = t134;

    // 0x1418a2a6a: shr rsi, cl
    rsi = t135;

    // 0x1418a2a6d: add r10, rdi
    r10 = v9289;

    // 0x1418a2a70: mov r11, r10
    r11 = v9387;

    // 0x1418a2a7d: mov rbx, r14
    rbx = v9325;

    // 0x1418a2a80: xor rbx, r10
    rbx = t136;

    // 0x1418a2a83: imul rbx, r10
    rbx = t137;

    // 0x1418a2a87: mov rdx, rbx
    rdx = v9408;

    // 0x1418a2a8a: shr rdx, 0x3c
    rdx = t138;

    // 0x1418a2a8e: mov rdi, rbx
    rdi = v9408;

    // 0x1418a2a93: shr rdi, cl
    rdi = t139;

    // 0x1418a2a96: mov ecx, edx
    rcx = t140;

    // 0x1418a2a98: shr rdi, cl
    rdi = t141;

    // 0x1418a2a9b: xor rsi, r9
    rsi = t142;

    // 0x1418a2a9e: imul rsi, r8
    rsi = t143;

    // 0x1418a2aa2: xor rdi, rbx
    rdi = t144;

    // 0x1418a2aa5: imul rdi, r10
    rdi = t145;

    // 0x1418a2aa9: xor rsi, rdi
    rsi = t146;

    // 0x1418a2ab6: mov r9, r14
    r9 = v9325;

    // 0x1418a2ab9: xor r9, r8
    r9 = t147;

    // 0x1418a2abc: imul r9, r8
    r9 = t148;

    // 0x1418a2ac0: mov rdx, r9
    rdx = v9482;

    // 0x1418a2ac3: shr rdx, 0x3c
    rdx = t149;

    // 0x1418a2ac7: mov r10, r9
    r10 = v9482;

    // 0x1418a2acc: shr r10, cl
    r10 = t150;

    // 0x1418a2acf: mov ecx, edx
    rcx = t151;

    // 0x1418a2ad1: shr r10, cl
    r10 = t152;

    // 0x1418a2ade: xor rcx, rsi
    rcx = t153;

    // 0x1418a2ae1: xor r10, r9
    r10 = t154;

    // 0x1418a2ae4: imul r10, r8
    r10 = t155;

    // 0x1418a2ae8: xor r10, rdi
    r10 = t156;

    // 0x1418a2af5: xor rdx, r10
    rdx = t157;

    // 0x1418a2af8: mov r8, rdx
    r8 = v9545;

    // 0x1418a2afb: mov rsi, r15
    rsi = v8814;

    // 0x1418a2b08: mov r10b, byte ptr [rbp - 0x18]
    r10 = t158;

    // 0x1418a2b1c: mov r15, r11
    r15 = v9395;

    // 0x1418a2b26: imul rsi, rdx
    rsi = v9582;

    // 0x1418a2b2a: mov r13, rsi
    r13 = v9605;

    // 0x1418a2b31: or r8, rcx
    r8 = t159;

    // 0x1418a2b3b: sete bl
    rbx = t160;

    // 0x1418a2b48: mov r8, r14
    r8 = v9325;

    // 0x1418a2b4b: xor r8, rsi
    r8 = t161;

    // 0x1418a2b4e: imul r8, rsi
    r8 = t162;

    // 0x1418a2b52: mov rdx, r8
    rdx = v9653;

    // 0x1418a2b55: shr rdx, 0x3c
    rdx = t163;

    // 0x1418a2b59: mov r9, r8
    r9 = v9653;

    // 0x1418a2b5e: shr r9, cl
    r9 = t164;

    // 0x1418a2b61: mov ecx, edx
    rcx = t165;

    // 0x1418a2b63: shr r9, cl
    r9 = t166;

    // 0x1418a2b66: xor r9, r8
    r9 = t167;

    // 0x1418a2b69: imul r9, rsi
    r9 = t168;

    // 0x1418a2b6d: and bl, r10b
    rbx = t169;

    // 0x1418a2b70: xor r9, rdi
    r9 = t170;

    // 0x1418a2b7f: xor rdx, r9
    rdx = t171;

    // 0x1418a2b89: sete cl
    rcx = t172;

    // 0x1418a2b8c: mov r9, rcx
    r9 = v9739;

    // 0x1418a2b99: mov r8, r14
    r8 = v9325;

    // 0x1418a2b9c: xor r8, rsi
    r8 = t173;

    // 0x1418a2b9f: imul r8, rsi
    r8 = t174;

    // 0x1418a2ba3: mov rdx, r8
    rdx = v9754;

    // 0x1418a2ba6: shr rdx, 0x3c
    rdx = t175;

    // 0x1418a2baa: mov r11, r8
    r11 = v9754;

    // 0x1418a2baf: shr r11, cl
    r11 = t176;

    // 0x1418a2bb2: mov ecx, edx
    rcx = t177;

    // 0x1418a2bb4: shr r11, cl
    r11 = t178;

    // 0x1418a2bb7: movzx eax, bl
    rax = t179;

    // 0x1418a2bba: and r9d, eax
    r9 = t180;

    // 0x1418a2bbd: mov r10, r9
    r10 = v9793;

    // 0x1418a2bc4: xor r11, r8
    r11 = t181;

    // 0x1418a2bc7: imul r11, rsi
    r11 = t182;

    // 0x1418a2bcb: xor r11, rdi
    r11 = t183;

    // 0x1418a2bd5: mov rax, r11
    rax = v9824;

    // 0x1418a2bd8: sub rax, r15
    rax = t184;

    // 0x1418a2bdb: mov r14, r15
    r14 = v9590;

    // 0x1418a2be2: sub rax, r13
    rax = t185;

    // 0x1418a2bef: add r13, rax
    r13 = t186;

    // 0x1418a2bfc: mov r11, r12
    r11 = v8492;

    // 0x1418a2bff: mov r8, r12
    r8 = v8492;

    // 0x1418a2c09: mov rdx, r8
    rdx = v9896;

    // 0x1418a2c10: mov r15, qword ptr [rbp - 0x48]
    r15 = v7213;

    // 0x1418a2c1b: mov rsi, r8
    rsi = v9896;

    // 0x1418a2c39: mov r8, r12
    r8 = v8492;

    // 0x1418a2c43: mov rdx, r8
    rdx = v9970;

    // 0x1418a2c4a: mov r9, r8
    r9 = v9970;

    // 0x1418a2c78: mov rdi, r12
    rdi = v8492;

    // 0x1418a2c82: mov rdx, rdi
    rdx = v10041;

    // 0x1418a2c89: mov rbx, rdi
    rbx = v10041;

    // 0x1418a2cad: imul r13, r10
    r13 = t187;

    // 0x1418a2cb1: mov r10b, byte ptr [rbp - 0x30]
    r10 = t188;

    // 0x1418a2cb5: mov edx, r10d
    rdx = t189;

    // 0x1418a2cb8: and dl, r15b
    rdx = t190;

    // 0x1418a2cbb: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9605;

    // 0x1418a2cbf: add rsi, r13
    rsi = t191;

    // 0x1418a2cc2: add rsi, r14
    rsi = t192;

    // 0x1418a2ccf: sub rdi, rsi
    rdi = t193;

    // 0x1418a2cfb: mov rdx, r12
    rdx = v10191;

    // 0x1418a2d02: mov r15, r12
    r15 = v10191;

    // 0x1418a2d36: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v7573;

    // 0x1418a2d56: mov r8, r11
    r8 = v10283;

    // 0x1418a2d5d: mov r12, r11
    r12 = v10283;

    // 0x1418a2d7b: mov rax, r12
    rax = v10336;

    // 0x1418a2d86: sub rax, r13
    rax = t194;

    // 0x1418a2d89: sub rax, rdi
    rax = v10361;

    // 0x1418a2d96: add rcx, rax
    rcx = t195;

    // 0x1418a2d99: add rsi, qword ptr [rbp - 0x78]
    rsi = t196;

    // 0x1418a2d9d: add rsi, rdi
    rsi = v10387;

    // 0x1418a2daa: add rax, rsi
    rax = t197;

    // 0x1418a2db1: add rax, rcx
    rax = v10405;

    // 0x1418a2dc2: mov rax, qword ptr [rbp - 0x48]
    rax = v7213;

    // 0x1418a2dd1: mov rsi, r15
    rsi = v10270;

    // 0x1418a2dd7: mov rax, qword ptr [rbp - 0x50]
    rax = v8179;

    // 0x1418a2ddb: sub rax, rsi
    rax = v10473;

    // 0x1418a2de8: mov r8, qword ptr [rbp - 0x10]
    r8 = v10145;

    // 0x1418a2e00: or r9, r14
    r9 = v10318;

    // 0x1418a2e03: or r9, qword ptr [rbp - 0x18]
    r9 = v9793;

    // 0x1418a2e07: imul rax, r9
    rax = t198;

    // 0x1418a2e0b: add rax, rsi
    rax = v10541;

    // 0x1418a2e12: mov rax, qword ptr [rbp - 0x60]
    rax = v8192;

    // 0x1418a2e16: sub rax, rdx
    rax = t199;

    // 0x1418a2e23: add rsi, rax
    rsi = t200;

    // 0x1418a2e33: imul rsi, r9
    rsi = t201;

    // 0x1418a2e37: add r13, rsi
    r13 = t202;

    // 0x1418a2e3a: or r14, r8
    r14 = v10494;

    // 0x1418a2e3d: mov rax, qword ptr [rbp - 0x90]
    rax = v9721;

    // 0x1418a2e44: or rax, qword ptr [rbp - 0x98]
    rax = t203;

    // 0x1418a2e4b: setne bl
    rbx = t204;

    // 0x1418a2e4e: or bl, dil
    rbx = t204;

    // 0x1418a2e51: and bl, r10b
    rbx = t205;

    // 0x1418a2e54: movzx r8d, bl
    r8 = t206;

    // 0x1418a2e58: or r8, r14
    r8 = v10640;

    // 0x1418a2e65: imul rdx, qword ptr [rbp - 0x108]
    rdx = t207;

    // 0x1418a2e6d: imul rdx, r8
    rdx = t208;

    // 0x1418a2e71: add rdx, qword ptr [rbp - 0x110]
    rdx = t209;

    // 0x1418a2e78: mov rsi, r15
    rsi = v10270;

    // 0x1418a2e9d: or r15, rsi
    r15 = v10712;

    // 0x1418a2ea0: mov rax, qword ptr [rbp - 0x58]
    rax = v8205;

    // 0x1418a2ea4: sub rax, r15
    rax = v10726;

    // 0x1418a2ea7: imul rax, r9
    rax = t210;

    // 0x1418a2eab: add rax, r15
    rax = v10736;

    // 0x1418a2ebc: mov r11, qword ptr [rbp - 0x88]
    r11 = v8492;

    // 0x1418a2ed5: mov r15, qword ptr [rbp - 0x68]
    r15 = v8218;

    // 0x1418a2ed9: add r15, r14
    r15 = v10763;

    // 0x1418a2ede: mov rax, qword ptr [rbp - 0xa8]
    rax = v8740;

    // 0x1418a2ef6: mov r10, qword ptr [rbp - 0x118]
    r10 = v7642;

    // 0x1418a2f04: mov rax, qword ptr [rbp - 0xc0]
    rax = v8663;

    // 0x1418a2f0d: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v8302;

    // 0x1418a2f1b: or rcx, qword ptr [rbp - 0xf0]
    rcx = v10818;

    // 0x1418a2f22: or rcx, rax
    rcx = v10825;

    // 0x1418a2f25: mov rax, qword ptr [rbp - 0x20]
    rax = v9066;

    // 0x1418a2f29: or rax, qword ptr [rbp - 0x40]
    rax = v10839;

    // 0x1418a2f31: or rcx, rax
    rcx = v10832;

    // 0x1418a2f34: mov rax, r15
    rax = v10775;

    // 0x1418a2f37: imul rcx, r15
    rcx = v10775;

    // 0x1418a2f3e: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v8475;

    // 0x1418a2f45: add rbx, r14
    rbx = v10872;

    // 0x1418a2f50: sub rax, rbx
    rax = v10894;

    // 0x1418a2f53: mov r10, qword ptr [rbp - 0x18]
    r10 = v9793;

    // 0x1418a2f57: or r10, qword ptr [rbp - 0x10]
    r10 = v10910;

    // 0x1418a2f5f: mov r10, qword ptr [rbp - 0xf8]
    r10 = v8244;

    // 0x1418a2f66: imul rsi, r10
    rsi = t211;

    // 0x1418a2f6a: add rsi, r14
    rsi = v10925;

    // 0x1418a2f70: sub rsi, rbx
    rsi = v10929;

    // 0x1418a2f73: add rcx, rbx
    rcx = v10890;

    // 0x1418a2f76: sub rsi, rax
    rsi = v10945;

    // 0x1418a2f79: add rcx, rax
    rcx = v10919;

    // 0x1418a2f81: add rcx, rsi
    rcx = v10977;

    // 0x1418a2f8e: imul rsi, qword ptr [rbp - 0x150]
    rsi = t212;

    // 0x1418a2f96: imul rsi, r8
    rsi = t213;

    // 0x1418a2f9a: add rsi, qword ptr [rbp - 0x148]
    rsi = t214;

    // 0x1418a2fa1: mov rax, qword ptr [rbp - 0x100]
    rax = v8231;

    // 0x1418a2fa8: sub rax, rdi
    rax = v11007;

    // 0x1418a2fab: imul rax, r9
    rax = t215;

    // 0x1418a2faf: add rax, rdi
    rax = v11017;

    // 0x1418a2fb7: mov r8d, r10d
    r8 = t216;

    // 0x1418a2fba: and r8d, ebx
    r8 = t217;

    // 0x1418a2fbd: lea edi, [r10 + 0x10]
    rdi = t218;

    // 0x1418a2fc1: and edi, ebx
    rdi = t219;

    // 0x1418a2fc3: mov r9, r10
    r9 = v10923;

    // 0x1418a2fc6: mov r15, r10
    r15 = v10923;

    // 0x1418a2fc9: shr r9, 0x1a
    r9 = t220;

    // 0x1418a2fcd: mov r10d, r9d
    r10 = t221;

    // 0x1418a2fd0: and r10d, ebx
    r10 = t222;

    // 0x1418a2fd6: adc r9d, 0
    r9 = t223;

    // 0x1418a2fda: mov r8, qword ptr [rbp - 0x130]
    r8 = v7758;

    // 0x1418a2fe1: mov r11, qword ptr [rbp - 0x128]
    r11 = v7784;

    // 0x1418a2fe8: mov r14, qword ptr [rbp - 0x120]
    r14 = v7905;

    // 0x1418a2ff3: and ebx, r9d
    rbx = t224;

    // 0x1418a2ff6: shl r9, 0x1a
    r9 = t225;

    // 0x1418a2ffa: or rdi, r9
    rdi = t226;

    // 0x1418a2ffd: shr r15, 0x34
    r15 = t227;

    // 0x1418a3004: mov r11, qword ptr [rbp - 0x70]
    r11 = v7161;

    // 0x1418a3008: mov r14, qword ptr [rbp - 0x28]
    r14 = v10417;

    // 0x1418a300f: mov r8, qword ptr [rbp - 0x50]
    r8 = v10545;

    // 0x1418a3022: mov rdx, qword ptr [rbp - 0x58]
    rdx = v10740;

    // 0x1418a3042: adc r15w, 0
    r15 = t228;

    // 0x1418a3051: and rsi, rdi
    rsi = t229;

    // 0x1418a3054: movzx ecx, r15w
    rcx = t230;

    // 0x1418a3058: shl rcx, 0x34
    rcx = t231;

    // 0x1418a305c: or rsi, rcx
    rsi = t232;

    // 0x1418a3069: mov rdx, rcx
    rdx = v11277;

    // 0x1418a306c: sub rdx, rsi
    rdx = t233;

    // 0x1418a306f: mov r10, qword ptr [rbp - 0xd0]
    r10 = v8781;

    // 0x1418a307a: add rdx, rsi
    rdx = v11270;

    // 0x1418a307d: mov r8, qword ptr [rbp - 0x78]
    r8 = v8166;

    // 0x1418a3081: mov rsi, r8
    rsi = v11303;

    // 0x1418a3084: sub rsi, rdx
    rsi = t234;

    // 0x1418a3087: add rsi, qword ptr [rbp - 0xa0]
    rsi = t235;

    // 0x1418a3098: sub rdi, rdx
    rdi = t236;

    // 0x1418a309b: mov r9, qword ptr [rbp - 0x20]
    r9 = v10841;

    // 0x1418a309f: imul rdi, r9
    rdi = v11325;

    // 0x1418a30a3: add rdx, rdi
    rdx = t237;

    // 0x1418a30a6: sub rsi, rdi
    rsi = t238;

    // 0x1418a30b3: add rdi, rsi
    rdi = t239;

    // 0x1418a30b6: mov rax, qword ptr [rbp - 0x18]
    rax = v9793;

    // 0x1418a30ba: imul rdi, rax
    rdi = t240;

    // 0x1418a30be: add rdi, rdx
    rdi = t241;

    // 0x1418a30c1: sub rcx, rdi
    rcx = t242;

    // 0x1418a30c4: mov r15, qword ptr [rbp - 0x30]
    r15 = v10318;

    // 0x1418a30cc: add rcx, rdi
    rcx = v11371;

    // 0x1418a30d6: mov rbx, qword ptr [rbp - 0x140]
    rbx = v7529;

    // 0x1418a30dd: lea rcx, [r8 + rbx]
    rcx = t243;

    // 0x1418a30e1: mov rdi, r8
    rdi = v11303;

    // 0x1418a30ee: mov rsi, rdx
    rsi = v11418;

    // 0x1418a30f1: sub rsi, rcx
    rsi = t244;

    // 0x1418a30f8: add rsi, rcx
    rsi = v11414;

    // 0x1418a3105: sub rcx, rsi
    rcx = t245;

    // 0x1418a3108: imul rcx, r9
    rcx = v11444;

    // 0x1418a310c: add rcx, rsi
    rcx = t246;

    // 0x1418a310f: sub rdx, rcx
    rdx = t247;

    // 0x1418a311c: add rsi, rcx
    rsi = t248;

    // 0x1418a3123: add rsi, rdx
    rsi = v11474;

    // 0x1418a3137: add rcx, rdi
    rcx = t249;

    // 0x1418a313a: mov rsi, qword ptr [rbp - 0x138]
    rsi = v8045;

    // 0x1418a3141: lea rdx, [rdi + rsi]
    rdx = t250;

    // 0x1418a3152: sub rsi, rdx
    rsi = t251;

    // 0x1418a3155: imul rsi, r9
    rsi = v11529;

    // 0x1418a3159: sub r12, rsi
    r12 = t252;

    // 0x1418a3166: add rdi, r12
    rdi = t253;

    // 0x1418a3169: add rsi, rdx
    rsi = t254;

    // 0x1418a3176: add rdx, rsi
    rdx = t255;

    // 0x1418a317d: add rdx, rdi
    rdx = v11569;

    // 0x1418a319d: add rcx, rdx
    rcx = v11507;

    // 0x1418a31bf: add rdx, rcx
    rdx = v11639;

    // 0x1418a31c2: imul rdx, r9
    rdx = v11641;

    // 0x1418a31d6: imul rsi, qword ptr [rbp - 0x38]
    rsi = v11663;

    // 0x1418a31eb: imul rdi, rax
    rdi = t256;

    // 0x1418a31ef: sub rcx, rdi
    rcx = t257;

    // 0x1418a31fc: add r8, rcx
    r8 = t258;

    // 0x1418a3212: sub rcx, r8
    rcx = v11697;

    // 0x1418a3215: add rcx, r9
    rcx = t259;

    // 0x1418a321c: add r10, rbx
    r10 = v11412;

    // 0x1418a3225: add r10, rdi
    r10 = t260;

    // 0x1418a3228: add r10, r8
    r10 = v11769;

    // 0x1418a322b: add r10, rcx
    r10 = v11777;

    // 0x1418a3238: add rcx, r10
    rcx = t261;

    // 0x1418a323b: add rcx, r14
    rcx = t262;

    // 0x1418a323e: mov r12, r11
    r12 = v11146;

    // 0x1418a3248: pop rbp
    rbp = v7171;

    // 0x1403a06c4: mov rsp, r12
    rsp = v11811;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11161;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10598;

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
    r9 = v11196;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10981;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10999;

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
    rdx = v11021;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11845;

    // 0x14014ff7b: mov rax, rcx
    rax = v11839;

    // 0x14014ff88: mov r10, rsi
    r10 = v11973;

    // 0x14014ff8b: imul r10, r8
    r10 = t263;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11981;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t264;

    // 0x14014ff96: mov rcx, r10
    rcx = v11981;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t265;

    // 0x14014ff9d: shr rbx, cl
    rbx = t266;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11895;

    // 0x14014ffa3: xor rbx, r10
    rbx = t267;

    // 0x14014ffa6: imul rbx, r8
    rbx = t268;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t269;

    // 0x14014ffad: shl rax, 0x30
    rax = t270;

    // 0x14014ffb1: or rax, r9
    rax = t271;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t272;

    // 0x14014ffc9: neg rcx
    rcx = t273;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t274;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t275;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t276;

    // 0x14014fff8: imul rdx, rbx
    rdx = t277;

    // 0x140150003: sub r9, rdx
    r9 = t278;

    // 0x140150006: mov rdx, rax
    rdx = v12037;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef90;

    // 0x140097d91: mov r9, rdx
    r9 = v12100;

    // 0x140097d94: mov rax, rcx
    rax = v12077;

    // 0x140097da1: mov r10, rcx
    r10 = v12077;

    // 0x140097da4: imul r10, rdx
    r10 = t279;

    // 0x140097da8: mov rsi, r10
    rsi = v12158;

    // 0x140097dab: shr rsi, 0x20
    rsi = t280;

    // 0x140097daf: mov rcx, r10
    rcx = v12158;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t281;

    // 0x140097db6: shr rsi, cl
    rsi = t282;

    // 0x140097db9: xor rsi, r10
    rsi = t283;

    // 0x140097dbc: imul rsi, rdx
    rsi = t284;

    // 0x140097dc0: xor rsi, rax
    rsi = t285;

    // 0x140097dcd: imul rax, rsi
    rax = t286;

    // 0x140097ddb: xor rcx, rax
    rcx = t287;

    // 0x140097de8: imul rax, rsi
    rax = t288;

    // 0x140097df6: xor r11, rax
    r11 = t289;

    // 0x140097e03: imul rax, rsi
    rax = t290;

    // 0x140097e11: xor rsi, rax
    rsi = t291;

    // 0x140097e14: mov r10, rcx
    r10 = v12213;

    // 0x140097e1c: mov rax, r10
    rax = v12250;

    // 0x140097e1f: mul r9
    rax = t292;
    rdx = t293;

    // 0x140097e22: div r8
    rax = t294;
    rdx = t295;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t296;
    *(uint8_t*)0x7fff001fee4e = t297;
    *(uint8_t*)0x7fff001fee4d = t298;
    *(uint8_t*)0x7fff001fee4c = t299;
    *(uint8_t*)0x7fff001fee4b = t300;
    *(uint8_t*)0x7fff001fee4a = t301;
    *(uint8_t*)0x7fff001fee49 = t302;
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
    *(uint8_t*)0x7fff001fee77 = t303;
    *(uint8_t*)0x7fff001fee76 = t304;
    *(uint8_t*)0x7fff001fee75 = t305;
    *(uint8_t*)0x7fff001fee74 = t306;
    *(uint8_t*)0x7fff001fee73 = t307;
    *(uint8_t*)0x7fff001fee72 = t308;
    *(uint8_t*)0x7fff001fee71 = t309;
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
    *(uint8_t*)0x7fff001fee97 = t310;
    *(uint8_t*)0x7fff001fee96 = t311;
    *(uint8_t*)0x7fff001fee95 = t312;
    *(uint8_t*)0x7fff001fee94 = t313;
    *(uint8_t*)0x7fff001fee93 = t314;
    *(uint8_t*)0x7fff001fee92 = t315;
    *(uint8_t*)0x7fff001fee91 = t316;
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
    *(uint8_t*)0x7fff001feecf = t317;
    *(uint8_t*)0x7fff001feece = t318;
    *(uint8_t*)0x7fff001feecd = t319;
    *(uint8_t*)0x7fff001feecc = t320;
    *(uint8_t*)0x7fff001feecb = t321;
    *(uint8_t*)0x7fff001feeca = t322;
    *(uint8_t*)0x7fff001feec9 = t323;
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
    *(uint8_t*)0x7fff001fee27 = t324;
    *(uint8_t*)0x7fff001fee26 = t325;
    *(uint8_t*)0x7fff001fee25 = t326;
    *(uint8_t*)0x7fff001fee24 = t327;
    *(uint8_t*)0x7fff001fee23 = t328;
    *(uint8_t*)0x7fff001fee22 = t329;
    *(uint8_t*)0x7fff001fee21 = t330;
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
    *(uint8_t*)0x7fff001fef2f = t331;
    *(uint8_t*)0x7fff001fef2e = t332;
    *(uint8_t*)0x7fff001fef2d = t333;
    *(uint8_t*)0x7fff001fef2c = t334;
    *(uint8_t*)0x7fff001fef2b = t335;
    *(uint8_t*)0x7fff001fef2a = t336;
    *(uint8_t*)0x7fff001fef29 = t337;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t338;
    *(uint8_t*)0x7fff001fef3e = t339;
    *(uint8_t*)0x7fff001fef3d = t340;
    *(uint8_t*)0x7fff001fef3c = t341;
    *(uint8_t*)0x7fff001fef3b = t342;
    *(uint8_t*)0x7fff001fef3a = t343;
    *(uint8_t*)0x7fff001fef39 = t344;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t345;
    *(uint8_t*)0x7fff001fef46 = t346;
    *(uint8_t*)0x7fff001fef45 = t347;
    *(uint8_t*)0x7fff001fef44 = t348;
    *(uint8_t*)0x7fff001fef43 = t349;
    *(uint8_t*)0x7fff001fef42 = t350;
    *(uint8_t*)0x7fff001fef41 = t351;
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
    *(uint8_t*)0x7fff001fef67 = t352;
    *(uint8_t*)0x7fff001fef66 = t353;
    *(uint8_t*)0x7fff001fef65 = t354;
    *(uint8_t*)0x7fff001fef64 = t355;
    *(uint8_t*)0x7fff001fef63 = t356;
    *(uint8_t*)0x7fff001fef62 = t357;
    *(uint8_t*)0x7fff001fef61 = t358;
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
    *(uint8_t*)0x7fff001fef97 = t359;
    *(uint8_t*)0x7fff001fef96 = t360;
    *(uint8_t*)0x7fff001fef95 = t361;
    *(uint8_t*)0x7fff001fef94 = t362;
    *(uint8_t*)0x7fff001fef93 = t363;
    *(uint8_t*)0x7fff001fef92 = t364;
    *(uint8_t*)0x7fff001fef91 = t365;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t366;
    *(uint8_t*)0x7fff001fef9e = t367;
    *(uint8_t*)0x7fff001fef9d = t368;
    *(uint8_t*)0x7fff001fef9c = t369;
    *(uint8_t*)0x7fff001fef9b = t370;
    *(uint8_t*)0x7fff001fef9a = t371;
    *(uint8_t*)0x7fff001fef99 = t372;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t373;
    *(uint8_t*)0x7fff001fefb6 = t374;
    *(uint8_t*)0x7fff001fefb5 = t375;
    *(uint8_t*)0x7fff001fefb4 = t376;
    *(uint8_t*)0x7fff001fefb3 = t377;
    *(uint8_t*)0x7fff001fefb2 = t378;
    *(uint8_t*)0x7fff001fefb1 = t379;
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

    // 0x1404368c4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141828a58: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141828a66: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141828a78: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x141828a8a: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x141828a9f: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x1419c6074: push rbp
    *(uint8_t*)0x7fff001fee37 = t352;
    *(uint8_t*)0x7fff001fee36 = t353;
    *(uint8_t*)0x7fff001fee35 = t354;
    *(uint8_t*)0x7fff001fee34 = t355;
    *(uint8_t*)0x7fff001fee33 = t356;
    *(uint8_t*)0x7fff001fee32 = t357;
    *(uint8_t*)0x7fff001fee31 = t358;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1419c60b6: mov ecx, edx
    *(bytes<0>*)<sym> = t380;

    // 0x1419c60e4: mov ecx, edx
    *(bytes<0>*)<sym> = t381;

    // 0x1419c60fa: mov qword ptr [rsp + 0xa8], r11
    *(uint8_t*)0x7fff001fee2f = t382;
    *(uint8_t*)0x7fff001fee2e = t383;
    *(uint8_t*)0x7fff001fee2d = t384;
    *(uint8_t*)0x7fff001fee2c = t385;
    *(uint8_t*)0x7fff001fee2b = t386;
    *(uint8_t*)0x7fff001fee2a = t387;
    *(uint8_t*)0x7fff001fee29 = t388;
    *(uint64_t*)0x7fff001fee28 = v2964;

    // 0x1419c612f: mov ecx, edx
    *(bytes<0>*)<sym> = t389;

    // 0x1419c616e: mov ecx, edx
    *(bytes<0>*)<sym> = t390;

    // 0x1419c61b5: mov ecx, edx
    *(bytes<0>*)<sym> = t391;

    // 0x1419c61ce: cmp r10, rax
    *(bytes<0>*)<sym> = t392;

    // 0x1419c61d9: and eax, ebx
    *(bytes<0>*)<sym> = t393;

    // 0x1419c61db: mov qword ptr [rsp + 0x70], rax
    *(uint8_t*)0x7fff001fedf7 = t394;
    *(uint8_t*)0x7fff001fedf6 = t395;
    *(uint8_t*)0x7fff001fedf5 = t396;
    *(uint8_t*)0x7fff001fedf4 = t397;
    *(uint8_t*)0x7fff001fedf3 = t398;
    *(uint8_t*)0x7fff001fedf2 = t399;
    *(uint8_t*)0x7fff001fedf1 = t400;
    *(uint64_t*)0x7fff001fedf0 = v3230;

    // 0x1419c61ee: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe394b1c24599f6cd;

    // 0x1419c6202: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe394b1c24599f6ce;

    // 0x1419c620a: mov dword ptr [rsp + 0x10], ecx
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x1419c6216: mov qword ptr [rsp + 0x90], rax
    *(uint64_t*)0x7fff001fee10 = v3294;

    // 0x1419c6244: mov qword ptr [rsp + 0x50], r15
    *(uint64_t*)0x7fff001fedd0 = v2831;

    // 0x1419c62a1: mov qword ptr [rsp + 0x68], rax
    *(uint64_t*)0x7fff001fede8 = v3313;

    // 0x1419c6318: mov qword ptr [rsp + 0x38], rsi
    *(uint64_t*)0x7fff001fedb8 = v3591;

    // 0x1419c632a: mov qword ptr [rsp + 0x48], rax
    *(uint64_t*)0x7fff001fedc8 = v3622;

    // 0x1419c635f: mov qword ptr [rsp + 0x60], r9
    *(uint64_t*)0x7fff001fede0 = v3681;

    // 0x1419c6377: mov qword ptr [rsp + 0x40], r12
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x1419c64ab: mov qword ptr [rsp + 0x30], rcx
    *(uint64_t*)0x7fff001fedb0 = v4062;

    // 0x1419c64ba: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001fee18 = v4093;

    // 0x1419c65d7: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd530c38e5ac6a3d7;

    // 0x1419c65eb: mov qword ptr [rsp + 0x10], rdx
    *(uint64_t*)0x7fff001fed90 = v4440;

    // 0x1419c6620: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001fee20 = v4513;

    // 0x1419c6653: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x9bfe1a2c7b6a69f0;

    // 0x1419c671f: mov dword ptr [rsp + 8], r12d
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1419c672b: mov qword ptr [rsp + 0x20], r8
    *(uint64_t*)0x7fff001feda0 = v4822;

    // 0x1419c678b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6e85aef132568071;

    // 0x1419c67a0: mov qword ptr [rsp + 0x28], rsi
    *(uint64_t*)0x7fff001feda8 = v4945;

    // 0x1419c67d7: mov qword ptr [rsp + 0x88], rax
    *(uint64_t*)0x7fff001fee08 = v5020;

    // 0x1419c68fd: cmp r8, rax
    *(bytes<0>*)<sym> = 0xbc06f3fb8802efdb;

    // 0x1419c693d: mov qword ptr [rsp + 0x78], r8
    *(uint64_t*)0x7fff001fedf8 = v5440;

    // 0x1419c6966: mov qword ptr [rsp + 8], rax
    *(uint64_t*)0x7fff001fed88 = v5504;

    // 0x1419c6981: mov qword ptr [rsp + 0x18], r10
    *(uint64_t*)0x7fff001fed98 = v5422;

    // 0x1419c6990: mov qword ptr [rsp + 0x80], rax
    *(uint8_t*)0x7fff001fee07 = t401;
    *(uint8_t*)0x7fff001fee06 = t402;
    *(uint8_t*)0x7fff001fee05 = t403;
    *(uint8_t*)0x7fff001fee04 = t404;
    *(uint8_t*)0x7fff001fee03 = t405;
    *(uint8_t*)0x7fff001fee02 = t406;
    *(uint8_t*)0x7fff001fee01 = t407;
    *(uint64_t*)0x7fff001fee00 = v5566;

    // 0x1419c69ed: mov qword ptr [rsp + 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v5659;

    // 0x1419c69f9: mov qword ptr [rax], r9
    *(uint8_t*)0x7fff001fee47 = t408;
    *(uint8_t*)0x7fff001fee46 = t409;
    *(uint8_t*)0x7fff001fee45 = t410;
    *(uint8_t*)0x7fff001fee44 = t411;
    *(uint8_t*)0x7fff001fee43 = t412;
    *(uint8_t*)0x7fff001fee42 = t413;
    *(uint8_t*)0x7fff001fee41 = t414;
    *(uint64_t*)0x7fff001fee40 = v5574;

    // 0x1419c6a04: mov qword ptr [rax + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t415;
    *(uint8_t*)0x7fff001feeee = t416;
    *(uint8_t*)0x7fff001feeed = t417;
    *(uint8_t*)0x7fff001feeec = t418;
    *(uint8_t*)0x7fff001feeeb = t419;
    *(uint8_t*)0x7fff001feeea = t420;
    *(uint8_t*)0x7fff001feee9 = t421;
    *(uint64_t*)0x7fff001feee8 = v5685;

    // 0x1419c6ba7: cmp rbx, r9
    *(bytes<0>*)<sym> = t422;

    // 0x1419c6baa: adc edx, r15d
    *(bytes<0>*)<sym> = t423;

    // 0x1419c6bfe: cmp r12d, r13d
    *(bytes<0>*)<sym> = 0x598;

    // 0x1419c6c15: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419c6c1d: mov qword ptr [r10 + 0xf0], r11
    *(uint64_t*)0x7fff001fef30 = v5910;

    // 0x1419c6c29: mov qword ptr [r10 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t424;
    *(uint8_t*)0x7fff001fef66 = t425;
    *(uint8_t*)0x7fff001fef65 = t426;
    *(uint8_t*)0x7fff001fef64 = t427;
    *(uint8_t*)0x7fff001fef63 = t428;
    *(uint8_t*)0x7fff001fef62 = t429;
    *(uint8_t*)0x7fff001fef61 = t430;
    *(uint64_t*)0x7fff001fef60 = v6110;

    // 0x1419c6c94: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t431;
    *(uint8_t*)0x7fff001fefde = t432;
    *(uint8_t*)0x7fff001fefdd = t433;
    *(uint8_t*)0x7fff001fefdc = t434;
    *(uint8_t*)0x7fff001fefdb = t435;
    *(uint8_t*)0x7fff001fefda = t436;
    *(uint8_t*)0x7fff001fefd9 = t437;
    *(uint64_t*)0x7fff001fefd8 = v6509;

    // 0x1419c6d9b: mov qword ptr [r13 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6768;

    // 0x1419c6e24: mov qword ptr [r13 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v6929;

    // 0x1419c6e41: mov qword ptr [r13 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v6962;

    // 0x1418a2371: push rbp
    *(uint8_t*)0x7fff001fee37 = t438;
    *(uint8_t*)0x7fff001fee36 = t439;
    *(uint8_t*)0x7fff001fee35 = t440;
    *(uint8_t*)0x7fff001fee34 = t441;
    *(uint8_t*)0x7fff001fee33 = t442;
    *(uint8_t*)0x7fff001fee32 = t443;
    *(uint8_t*)0x7fff001fee31 = t444;
    *(uint64_t*)0x7fff001fee30 = v7171;

    // 0x1418a238c: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t445;
    *(uint8_t*)0x7fff001fece6 = t446;
    *(uint8_t*)0x7fff001fece5 = t447;
    *(uint8_t*)0x7fff001fece4 = t448;
    *(uint8_t*)0x7fff001fece3 = t449;
    *(uint8_t*)0x7fff001fece2 = t450;
    *(uint8_t*)0x7fff001fece1 = t451;
    *(uint64_t*)0x7fff001fece0 = v7200;

    // 0x1418a23b9: cmp rdx, rax
    *(bytes<0>*)<sym> = t452;

    // 0x1418a23bc: mov esi, r13d
    *(bytes<0>*)<sym> = t453;

    // 0x1418a23bf: adc esi, 0
    *(bytes<0>*)<sym> = t454;

    // 0x1418a23d3: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf07bb25aa6405742;

    // 0x1418a23e6: cmp r15, rax
    *(bytes<0>*)<sym> = 0x477e0d280cffce10;

    // 0x1418a23f7: cmp r15, rax
    *(bytes<0>*)<sym> = 0x477e0d280cffce0f;

    // 0x1418a23fd: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1418a2416: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v7345;

    // 0x1418a2437: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t455;
    *(uint8_t*)0x7fff001fecee = t456;
    *(uint8_t*)0x7fff001feced = t457;
    *(uint8_t*)0x7fff001fecec = t458;
    *(uint8_t*)0x7fff001feceb = t459;
    *(uint8_t*)0x7fff001fecea = t460;
    *(uint8_t*)0x7fff001fece9 = t461;
    *(uint64_t*)0x7fff001fece8 = v7379;

    // 0x1418a244c: cmp rdx, 0x14
    *(bytes<0>*)<sym> = t462;

    // 0x1418a2450: adc r11d, 0
    *(bytes<0>*)<sym> = t463;

    // 0x1418a2465: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7459;

    // 0x1418a2470: cmp rcx, 0x38
    *(bytes<0>*)<sym> = t464;

    // 0x1418a2474: adc r13d, 0
    *(bytes<0>*)<sym> = t465;

    // 0x1418a24b7: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x64;
    *(uint8_t*)0x7fff001fed5e = 0x17;
    *(uint8_t*)0x7fff001fed5d = 0xe4;
    *(uint8_t*)0x7fff001fed5c = 0xc;
    *(uint8_t*)0x7fff001fed5b = 0xd1;
    *(uint8_t*)0x7fff001fed5a = 0x90;
    *(uint8_t*)0x7fff001fed59 = 0xf5;
    *(uint64_t*)0x7fff001fed58 = v7573;

    // 0x1418a24e2: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x3d;
    *(uint64_t*)0x7fff001fecf0 = v7529;

    // 0x1418a24ec: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x7a;
    *(uint8_t*)0x7fff001fed1e = 0xac;
    *(uint8_t*)0x7fff001fed1d = 0x86;
    *(uint8_t*)0x7fff001fed1c = 0x22;
    *(uint8_t*)0x7fff001fed1b = 0x18;
    *(uint8_t*)0x7fff001fed1a = 0xe;
    *(uint8_t*)0x7fff001fed19 = 0xdd;
    *(uint64_t*)0x7fff001fed18 = v7642;

    // 0x1418a24fd: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7671;

    // 0x1418a2509: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t466;
    *(uint8_t*)0x7fff001fed2e = t467;
    *(uint8_t*)0x7fff001fed2d = t468;
    *(uint8_t*)0x7fff001fed2c = t469;
    *(uint8_t*)0x7fff001fed2b = t470;
    *(uint8_t*)0x7fff001fed2a = t471;
    *(uint8_t*)0x7fff001fed29 = t472;
    *(uint64_t*)0x7fff001fed28 = v7686;

    // 0x1418a251e: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t473;
    *(uint8_t*)0x7fff001fed26 = t474;
    *(uint8_t*)0x7fff001fed25 = t475;
    *(uint8_t*)0x7fff001fed24 = t476;
    *(uint8_t*)0x7fff001fed23 = t477;
    *(uint8_t*)0x7fff001fed22 = t478;
    *(uint8_t*)0x7fff001fed21 = t479;
    *(uint64_t*)0x7fff001fed20 = v7701;

    // 0x1418a2533: cmp rcx, 8
    *(bytes<0>*)<sym> = t480;

    // 0x1418a2537: adc edx, 0
    *(bytes<0>*)<sym> = t481;

    // 0x1418a2541: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t482;
    *(uint8_t*)0x7fff001fed06 = t483;
    *(uint8_t*)0x7fff001fed05 = t484;
    *(uint8_t*)0x7fff001fed04 = t485;
    *(uint8_t*)0x7fff001fed03 = t486;
    *(uint8_t*)0x7fff001fed02 = t487;
    *(uint8_t*)0x7fff001fed01 = t488;
    *(uint64_t*)0x7fff001fed00 = v7758;

    // 0x1418a254f: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v7784;

    // 0x1418a2560: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0xd1;
    *(uint8_t*)0x7fff001fedee = 0xa9;
    *(uint8_t*)0x7fff001feded = 0x2c;
    *(uint8_t*)0x7fff001fedec = 0xcd;
    *(uint8_t*)0x7fff001fedeb = 0x52;
    *(uint8_t*)0x7fff001fedea = 0x12;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint64_t*)0x7fff001fede8 = v7213;

    // 0x1418a2589: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v7161;

    // 0x1418a25b5: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x14;
    *(uint8_t*)0x7fff001fed11 = 0xff;
    *(uint64_t*)0x7fff001fed10 = v7905;

    // 0x1418a2625: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0xe0;
    *(uint8_t*)0x7fff001fecfe = 0xed;
    *(uint8_t*)0x7fff001fecfd = 0x24;
    *(uint8_t*)0x7fff001fecfc = 0x73;
    *(uint8_t*)0x7fff001fecfb = 0x9e;
    *(uint8_t*)0x7fff001fecfa = 0xd;
    *(uint8_t*)0x7fff001fecf9 = 0xa6;
    *(uint64_t*)0x7fff001fecf8 = v8045;

    // 0x1418a2639: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v8065;

    // 0x1418a2652: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8107;

    // 0x1418a2689: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t489;
    *(uint8_t*)0x7fff001fedbe = t490;
    *(uint8_t*)0x7fff001fedbd = t491;
    *(uint8_t*)0x7fff001fedbc = t492;
    *(uint8_t*)0x7fff001fedbb = t493;
    *(uint8_t*)0x7fff001fedba = t494;
    *(uint8_t*)0x7fff001fedb9 = t495;
    *(uint64_t*)0x7fff001fedb8 = v8166;

    // 0x1418a2691: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t496;
    *(uint8_t*)0x7fff001fede6 = t497;
    *(uint8_t*)0x7fff001fede5 = t498;
    *(uint8_t*)0x7fff001fede4 = t499;
    *(uint8_t*)0x7fff001fede3 = t500;
    *(uint8_t*)0x7fff001fede2 = t501;
    *(uint8_t*)0x7fff001fede1 = t502;
    *(uint64_t*)0x7fff001fede0 = v8179;

    // 0x1418a2699: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t503;
    *(uint8_t*)0x7fff001fedd6 = t504;
    *(uint8_t*)0x7fff001fedd5 = t505;
    *(uint8_t*)0x7fff001fedd4 = t506;
    *(uint8_t*)0x7fff001fedd3 = t507;
    *(uint8_t*)0x7fff001fedd2 = t508;
    *(uint8_t*)0x7fff001fedd1 = t509;
    *(uint64_t*)0x7fff001fedd0 = v8192;

    // 0x1418a26a4: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t510;
    *(uint8_t*)0x7fff001fedde = t511;
    *(uint8_t*)0x7fff001feddd = t512;
    *(uint8_t*)0x7fff001feddc = t513;
    *(uint8_t*)0x7fff001feddb = t514;
    *(uint8_t*)0x7fff001fedda = t515;
    *(uint8_t*)0x7fff001fedd9 = t516;
    *(uint64_t*)0x7fff001fedd8 = v8205;

    // 0x1418a26af: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8218;

    // 0x1418a26ba: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t517;
    *(uint8_t*)0x7fff001fed36 = t518;
    *(uint8_t*)0x7fff001fed35 = t519;
    *(uint8_t*)0x7fff001fed34 = t520;
    *(uint8_t*)0x7fff001fed33 = t521;
    *(uint8_t*)0x7fff001fed32 = t522;
    *(uint8_t*)0x7fff001fed31 = t523;
    *(uint64_t*)0x7fff001fed30 = v8231;

    // 0x1418a26c8: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t524;
    *(uint8_t*)0x7fff001fed3e = t525;
    *(uint8_t*)0x7fff001fed3d = t526;
    *(uint8_t*)0x7fff001fed3c = t527;
    *(uint8_t*)0x7fff001fed3b = t528;
    *(uint8_t*)0x7fff001fed3a = t529;
    *(uint8_t*)0x7fff001fed39 = t530;
    *(uint64_t*)0x7fff001fed38 = v8244;

    // 0x1418a26da: mov dword ptr [rcx + rsi], ebx
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x0;
    *(uint8_t*)0x30 = 0x0;
    *(uint32_t*)0x30 = 0x0;

    // 0x1418a26f9: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8302;

    // 0x1418a2744: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8398;

    // 0x1418a2786: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8475;

    // 0x1418a2801: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x7;
    *(uint8_t*)0x7fff001fed86 = 0xa4;
    *(uint8_t*)0x7fff001fed85 = 0x2e;
    *(uint8_t*)0x7fff001fed84 = 0x7b;
    *(uint8_t*)0x7fff001fed83 = 0xc;
    *(uint8_t*)0x7fff001fed82 = 0xec;
    *(uint8_t*)0x7fff001fed81 = 0x8c;
    *(uint64_t*)0x7fff001fed80 = v8609;

    // 0x1418a2824: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8663;

    // 0x1418a286a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x7;
    *(uint8_t*)0x7fff001fed8e = 0x22;
    *(uint8_t*)0x7fff001fed8d = 0x18;
    *(uint8_t*)0x7fff001fed8c = 0x3a;
    *(uint8_t*)0x7fff001fed8b = 0x3a;
    *(uint8_t*)0x7fff001fed8a = 0x28;
    *(uint8_t*)0x7fff001fed89 = 0xc3;
    *(uint64_t*)0x7fff001fed88 = v8740;

    // 0x1418a287e: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v8781;

    // 0x1418a289d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xba761b35a5ed2802;

    // 0x1418a28a7: mov qword ptr [rax + r13], r11
    *(uint8_t*)0x3f = 0x0;
    *(uint8_t*)0x3e = 0x0;
    *(uint8_t*)0x3d = 0x0;
    *(uint8_t*)0x3c = 0x0;
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint64_t*)0x38 = v8475;

    // 0x1418a296e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v9066;

    // 0x1418a29d1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7d921ff4393b5616;

    // 0x1418a2a08: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9242;

    // 0x1418a2a16: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x17;
    *(uint8_t*)0x7fff001fed6e = 0x78;
    *(uint8_t*)0x7fff001fed6d = 0x95;
    *(uint8_t*)0x7fff001fed6c = 0x7e;
    *(uint8_t*)0x7fff001fed6b = 0xd;
    *(uint8_t*)0x7fff001fed6a = 0x9b;
    *(uint8_t*)0x7fff001fed69 = 0x31;
    *(uint64_t*)0x7fff001fed68 = v9271;

    // 0x1418a2a68: mov ecx, edx
    *(bytes<0>*)<sym> = t531;

    // 0x1418a2a96: mov ecx, edx
    *(bytes<0>*)<sym> = t532;

    // 0x1418a2acf: mov ecx, edx
    *(bytes<0>*)<sym> = t533;

    // 0x1418a2b03: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x5a;

    // 0x1418a2b22: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9592;

    // 0x1418a2b2d: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v9605;

    // 0x1418a2b34: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t534;
    *(uint8_t*)0x7fff001fed9e = t535;
    *(uint8_t*)0x7fff001fed9d = t536;
    *(uint8_t*)0x7fff001fed9c = t537;
    *(uint8_t*)0x7fff001fed9b = t538;
    *(uint8_t*)0x7fff001fed9a = t539;
    *(uint8_t*)0x7fff001fed99 = t540;
    *(uint64_t*)0x7fff001fed98 = v9622;

    // 0x1418a2b61: mov ecx, edx
    *(bytes<0>*)<sym> = t541;

    // 0x1418a2b82: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t542;
    *(uint8_t*)0x7fff001feda6 = t543;
    *(uint8_t*)0x7fff001feda5 = t544;
    *(uint8_t*)0x7fff001feda4 = t545;
    *(uint8_t*)0x7fff001feda3 = t546;
    *(uint8_t*)0x7fff001feda2 = t547;
    *(uint8_t*)0x7fff001feda1 = t548;
    *(uint64_t*)0x7fff001feda0 = v9721;

    // 0x1418a2bb2: mov ecx, edx
    *(bytes<0>*)<sym> = t549;

    // 0x1418a2bb7: movzx eax, bl
    *(bytes<0>*)<sym> = t550;
    *(bytes<0>*)<sym> = t551;

    // 0x1418a2bba: and r9d, eax
    *(bytes<0>*)<sym> = t552;

    // 0x1418a2bc0: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t553;
    *(uint8_t*)0x7fff001fee1e = t554;
    *(uint8_t*)0x7fff001fee1d = t555;
    *(uint8_t*)0x7fff001fee1c = t556;
    *(uint8_t*)0x7fff001fee1b = t557;
    *(uint8_t*)0x7fff001fee1a = t558;
    *(uint8_t*)0x7fff001fee19 = t559;
    *(uint64_t*)0x7fff001fee18 = v9793;

    // 0x1418a2bce: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t560;
    *(uint8_t*)0x7fff001fed96 = t561;
    *(uint8_t*)0x7fff001fed95 = t562;
    *(uint8_t*)0x7fff001fed94 = t563;
    *(uint8_t*)0x7fff001fed93 = t564;
    *(uint8_t*)0x7fff001fed92 = t565;
    *(uint8_t*)0x7fff001fed91 = t566;
    *(uint64_t*)0x7fff001fed90 = v9824;

    // 0x1418a2bde: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x9c;
    *(uint8_t*)0x7fff001fedb6 = 0x37;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0xcd;
    *(uint8_t*)0x7fff001fedb3 = 0x1d;
    *(uint8_t*)0x7fff001fedb2 = 0xc5;
    *(uint8_t*)0x7fff001fedb1 = 0xea;
    *(uint64_t*)0x7fff001fedb0 = v9590;

    // 0x1418a2cb5: mov edx, r10d
    *(bytes<0>*)<sym> = t567;

    // 0x1418a2cd5: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10145;

    // 0x1418a2ced: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0xad;
    *(uint8_t*)0x7fff001fedae = 0x21;
    *(uint8_t*)0x7fff001fedad = 0xaa;
    *(uint8_t*)0x7fff001fedac = 0x29;
    *(uint8_t*)0x7fff001fedab = 0xd4;
    *(uint8_t*)0x7fff001fedaa = 0xc6;
    *(uint8_t*)0x7fff001feda9 = 0x8;
    *(uint64_t*)0x7fff001feda8 = v8492;

    // 0x1418a2d29: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xaa6420be6e9d222a;

    // 0x1418a2db4: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t568;
    *(uint8_t*)0x7fff001fee0e = t569;
    *(uint8_t*)0x7fff001fee0d = t570;
    *(uint8_t*)0x7fff001fee0c = t571;
    *(uint8_t*)0x7fff001fee0b = t572;
    *(uint8_t*)0x7fff001fee0a = t573;
    *(uint8_t*)0x7fff001fee09 = t574;
    *(uint64_t*)0x7fff001fee08 = v10417;

    // 0x1418a2dfc: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10318;

    // 0x1418a2e0e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t575;
    *(uint8_t*)0x7fff001fede6 = t576;
    *(uint8_t*)0x7fff001fede5 = t577;
    *(uint8_t*)0x7fff001fede4 = t578;
    *(uint8_t*)0x7fff001fede3 = t579;
    *(uint8_t*)0x7fff001fede2 = t580;
    *(uint8_t*)0x7fff001fede1 = t581;
    *(uint64_t*)0x7fff001fede0 = v10545;

    // 0x1418a2e54: movzx r8d, bl
    *(bytes<0>*)<sym> = t582;
    *(bytes<0>*)<sym> = t583;

    // 0x1418a2eae: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t584;
    *(uint8_t*)0x7fff001fedde = t585;
    *(uint8_t*)0x7fff001feddd = t586;
    *(uint8_t*)0x7fff001feddc = t587;
    *(uint8_t*)0x7fff001feddb = t588;
    *(uint8_t*)0x7fff001fedda = t589;
    *(uint8_t*)0x7fff001fedd9 = t590;
    *(uint64_t*)0x7fff001fedd8 = v10740;

    // 0x1418a2f2d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10841;

    // 0x1418a2fb7: mov r8d, r10d
    *(bytes<0>*)<sym> = t591;

    // 0x1418a2fba: and r8d, ebx
    *(bytes<0>*)<sym> = t592;

    // 0x1418a2fbd: lea edi, [r10 + 0x10]
    *(bytes<0>*)<sym> = t593;

    // 0x1418a2fc1: and edi, ebx
    *(bytes<0>*)<sym> = t594;

    // 0x1418a2fcd: mov r10d, r9d
    *(bytes<0>*)<sym> = t595;

    // 0x1418a2fd0: and r10d, ebx
    *(bytes<0>*)<sym> = t596;

    // 0x1418a2fd3: cmp edi, r8d
    *(bytes<0>*)<sym> = t597;

    // 0x1418a2fd6: adc r9d, 0
    *(bytes<0>*)<sym> = t598;

    // 0x1418a2fef: mov qword ptr [r11 + r8], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v11096;

    // 0x1418a2ff3: and ebx, r9d
    *(bytes<0>*)<sym> = t599;

    // 0x1418a3001: cmp ebx, r10d
    *(bytes<0>*)<sym> = t600;

    // 0x1418a300c: mov qword ptr [r11], r14
    *(uint8_t*)0x7fff001fee47 = t601;
    *(uint8_t*)0x7fff001fee46 = t602;
    *(uint8_t*)0x7fff001fee45 = t603;
    *(uint8_t*)0x7fff001fee44 = t604;
    *(uint8_t*)0x7fff001fee43 = t605;
    *(uint8_t*)0x7fff001fee42 = t606;
    *(uint8_t*)0x7fff001fee41 = t607;
    *(uint64_t*)0x7fff001fee40 = v11148;

    // 0x1418a3013: mov qword ptr [r11 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t608;
    *(uint8_t*)0x7fff001fee4e = t609;
    *(uint8_t*)0x7fff001fee4d = t610;
    *(uint8_t*)0x7fff001fee4c = t611;
    *(uint8_t*)0x7fff001fee4b = t612;
    *(uint8_t*)0x7fff001fee4a = t613;
    *(uint8_t*)0x7fff001fee49 = t614;
    *(uint64_t*)0x7fff001fee48 = v11161;

    // 0x1418a3017: mov qword ptr [r11 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t615;
    *(uint8_t*)0x7fff001fee76 = t616;
    *(uint8_t*)0x7fff001fee75 = t617;
    *(uint8_t*)0x7fff001fee74 = t618;
    *(uint8_t*)0x7fff001fee73 = t619;
    *(uint8_t*)0x7fff001fee72 = t620;
    *(uint8_t*)0x7fff001fee71 = t621;
    *(uint64_t*)0x7fff001fee70 = v10598;

    // 0x1418a301b: mov qword ptr [r11 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t622;
    *(uint8_t*)0x7fff001feeee = t623;
    *(uint8_t*)0x7fff001feeed = t624;
    *(uint8_t*)0x7fff001feeec = t625;
    *(uint8_t*)0x7fff001feeeb = t626;
    *(uint8_t*)0x7fff001feeea = t627;
    *(uint8_t*)0x7fff001feee9 = t628;
    *(uint64_t*)0x7fff001feee8 = v10659;

    // 0x1418a3026: mov qword ptr [r11 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t629;
    *(uint8_t*)0x7fff001fef2e = t630;
    *(uint8_t*)0x7fff001fef2d = t631;
    *(uint8_t*)0x7fff001fef2c = t632;
    *(uint8_t*)0x7fff001fef2b = t633;
    *(uint8_t*)0x7fff001fef2a = t634;
    *(uint8_t*)0x7fff001fef29 = t635;
    *(uint64_t*)0x7fff001fef28 = v11196;

    // 0x1418a302d: mov qword ptr [r11 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v10981;

    // 0x1418a3034: mov qword ptr [r11 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t636;
    *(uint8_t*)0x7fff001fef66 = t637;
    *(uint8_t*)0x7fff001fef65 = t638;
    *(uint8_t*)0x7fff001fef64 = t639;
    *(uint8_t*)0x7fff001fef63 = t640;
    *(uint8_t*)0x7fff001fef62 = t641;
    *(uint8_t*)0x7fff001fef61 = t642;
    *(uint64_t*)0x7fff001fef60 = v10999;

    // 0x1418a303b: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t643;
    *(uint8_t*)0x7fff001fefb6 = t644;
    *(uint8_t*)0x7fff001fefb5 = t645;
    *(uint8_t*)0x7fff001fefb4 = t646;
    *(uint8_t*)0x7fff001fefb3 = t647;
    *(uint8_t*)0x7fff001fefb2 = t648;
    *(uint8_t*)0x7fff001fefb1 = t649;
    *(uint64_t*)0x7fff001fefb0 = v11021;

    // 0x1418a3054: movzx ecx, r15w
    *(bytes<0>*)<sym> = t650;
    *(bytes<0>*)<sym> = t651;

    // 0x1418a30cf: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t652;
    *(uint8_t*)0x7fff001fefde = t653;
    *(uint8_t*)0x7fff001fefdd = t654;
    *(uint8_t*)0x7fff001fefdc = t655;
    *(uint8_t*)0x7fff001fefdb = t656;
    *(uint8_t*)0x7fff001fefda = t657;
    *(uint8_t*)0x7fff001fefd9 = t658;
    *(uint64_t*)0x7fff001fefd8 = v11393;

    // 0x1418a3126: mov qword ptr [r11 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t659;
    *(uint8_t*)0x7fff001fefe6 = t660;
    *(uint8_t*)0x7fff001fefe5 = t661;
    *(uint8_t*)0x7fff001fefe4 = t662;
    *(uint8_t*)0x7fff001fefe3 = t663;
    *(uint8_t*)0x7fff001fefe2 = t664;
    *(uint8_t*)0x7fff001fefe1 = t665;
    *(uint64_t*)0x7fff001fefe0 = v11486;

    // 0x1418a3180: mov qword ptr [r11 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t666;
    *(uint8_t*)0x7fff001fefee = t667;
    *(uint8_t*)0x7fff001fefed = t668;
    *(uint8_t*)0x7fff001fefec = t669;
    *(uint8_t*)0x7fff001fefeb = t670;
    *(uint8_t*)0x7fff001fefea = t671;
    *(uint8_t*)0x7fff001fefe9 = t672;
    *(uint64_t*)0x7fff001fefe8 = v11581;

    // 0x1418a31a0: mov qword ptr [r11 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t673;
    *(uint8_t*)0x7fff001feff6 = t674;
    *(uint8_t*)0x7fff001feff5 = t675;
    *(uint8_t*)0x7fff001feff4 = t676;
    *(uint8_t*)0x7fff001feff3 = t677;
    *(uint8_t*)0x7fff001feff2 = t678;
    *(uint8_t*)0x7fff001feff1 = t679;
    *(uint64_t*)0x7fff001feff0 = v11614;

    // 0x1403a06c7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x6;
    *(uint64_t*)0x7fff001fee38 = 0x1403a06cc;

    // 0x1403a06d4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x6;
    *(uint64_t*)0x7fff001feff8 = 0x1403a06d8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t680;
    *(uint8_t*)0x7fff001feff6 = t681;
    *(uint8_t*)0x7fff001feff5 = t682;
    *(uint8_t*)0x7fff001feff4 = t683;
    *(uint8_t*)0x7fff001feff3 = t684;
    *(uint8_t*)0x7fff001feff2 = t685;
    *(uint8_t*)0x7fff001feff1 = t686;
    *(uint64_t*)0x7fff001feff0 = v11851;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t687;
    *(uint8_t*)0x7fff001fefee = t688;
    *(uint8_t*)0x7fff001fefed = t689;
    *(uint8_t*)0x7fff001fefec = t690;
    *(uint8_t*)0x7fff001fefeb = t691;
    *(uint8_t*)0x7fff001fefea = t692;
    *(uint8_t*)0x7fff001fefe9 = t693;
    *(uint64_t*)0x7fff001fefe8 = v11859;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t694;
    *(uint8_t*)0x7fff001fefe6 = t695;
    *(uint8_t*)0x7fff001fefe5 = t696;
    *(uint8_t*)0x7fff001fefe4 = t697;
    *(uint8_t*)0x7fff001fefe3 = t698;
    *(uint8_t*)0x7fff001fefe2 = t699;
    *(uint8_t*)0x7fff001fefe1 = t700;
    *(uint64_t*)0x7fff001fefe0 = v11891;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t701;
    *(uint8_t*)0x7fff001fefde = t702;
    *(uint8_t*)0x7fff001fefdd = t703;
    *(uint8_t*)0x7fff001fefdc = t704;
    *(uint8_t*)0x7fff001fefdb = t705;
    *(uint8_t*)0x7fff001fefda = t706;
    *(uint8_t*)0x7fff001fefd9 = t707;
    *(uint64_t*)0x7fff001fefd8 = v11889;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fefa7 = t708;
    *(uint8_t*)0x7fff001fefa6 = t709;
    *(uint8_t*)0x7fff001fefa5 = t710;
    *(uint8_t*)0x7fff001fefa4 = t711;
    *(uint8_t*)0x7fff001fefa3 = t712;
    *(uint8_t*)0x7fff001fefa2 = t713;
    *(uint8_t*)0x7fff001fefa1 = t714;
    *(uint64_t*)0x7fff001fefa0 = v11973;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef9f = t715;
    *(uint8_t*)0x7fff001fef9e = t716;
    *(uint8_t*)0x7fff001fef9d = t717;
    *(uint8_t*)0x7fff001fef9c = t718;
    *(uint8_t*)0x7fff001fef9b = t719;
    *(uint8_t*)0x7fff001fef9a = t720;
    *(uint8_t*)0x7fff001fef99 = t721;
    *(uint64_t*)0x7fff001fef98 = v12010;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef97 = t722;
    *(uint8_t*)0x7fff001fef96 = t723;
    *(uint8_t*)0x7fff001fef95 = t724;
    *(uint8_t*)0x7fff001fef94 = t725;
    *(uint8_t*)0x7fff001fef93 = t726;
    *(uint8_t*)0x7fff001fef92 = t727;
    *(uint8_t*)0x7fff001fef91 = t728;
    *(uint64_t*)0x7fff001fef90 = v12023;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t729;
```
