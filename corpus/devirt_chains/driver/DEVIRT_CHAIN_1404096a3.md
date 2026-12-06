# Devirtualized pseudocode — chain driver_1404096a3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404096a3` |
| seed | `0xa7eddb52d96f79b5` |
| insns_emulated | `3532` |
| expected_insns | `894` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xeb4b40642f3273f7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 850 |
| raw mem_writes | 6219 |
| stmts after lifting | 2001 |
| constant-only writes before fold | 1056 |
| constant-only writes after fold  | 1056 |
| byte-stores coalesced | 101 |
| stmts killed by DCE | 553 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0xeb4b40642f325fd7
   rcx = 0xeb4b40642f325fd7
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xeb4b40642f3273f9
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2959)
    t2 = zext<?>(v2962)
    t3 = zext<?>(v2970)
    t4 = (v2979 + v2794)
    t5 = (v2991 & v2989)
    t6 = (v2981 - v2971)
    t7 = (v3008 >> 0x22)
    t8 = (v2794 >> 0x21)
    t9 = zext<?>(v3024)
   t10 = (v3032 >> 0x3)
   t11 = zext<?>(v3049)
   t12 = (v3000 & v2989)
   t13 = zext<?>(v3073)
   t14 = zext<?>(v3082)
   t15 = (v3083 << 0x22)
   t16 = (v3091 | v3058)
   t17 = (v3273 & v2989)
   t18 = (0x1000 + v3260)
   t19 = (v3282 & v2989)
   t20 = (v3335 >> 0x22)
   t21 = zext<?>(v3352)
   t22 = (v3353 << 0x22)
   t23 = (v3361 | v3284)
   t24 = (v3555 & v3553)
   t25 = (v3540 >> 0x1d)
   t26 = (v3575 & v3553)
   t27 = (v3747 - v3760)
   t28 = (v3770 + v3760)
   t29 = (v3720 & v3851)
   t30 = (v3880 >> 0x29)
   t31 = (v3912 >> 0x3a)
   t32 = (v3697 >> 0x28)
   t33 = zext<?>(v4046)
   t34 = (v3722 & v4160)
   t35 = zext<?>(v4177)
   t36 = (v4178 << 0x29)
   t37 = (v4186 | v4162)
   t38 = (v4364 + v4193)
   t39 = (v4622 - v4374)
   t40 = (v4374 + v3832)
   t41 = (v4646 + v4638)
   t42 = (v4648 + v4656)
   t43 = (v5494 ^ v5490)
   t44 = (v5496 * v5490)
   t45 = (v5507 >> 0x3c)
   t46 = (v5516 >> 0x20)
   t47 = (v5518 >> (zext<64>(extract<7:0>(v5509)) & 0x3f))
   t48 = (v5525 ^ v5503)
   t49 = (v5540 * v5490)
   t50 = (v5553 ^ v5551)
   t51 = (v5555 * v5551)
   t52 = (v5566 >> 0x3c)
   t53 = (v5575 >> 0x20)
   t54 = (v5577 >> (zext<64>(extract<7:0>(v5568)) & 0x3f))
   t55 = (v5584 ^ v5562)
   t56 = (v5591 * v5551)
   t57 = (v5598 ^ v5547)
   t58 = (v5609 ^ v5602)
   t59 = (v5620 ^ v5618)
   t60 = (v5622 * v5618)
   t61 = (v5633 >> 0x3c)
   t62 = (v5642 >> 0x20)
   t63 = (v5644 >> (zext<64>(extract<7:0>(v5635)) & 0x3f))
   t64 = (v5651 ^ v5629)
   t65 = (v5658 * v5618)
   t66 = (v5665 ^ v5547)
   t67 = (v5678 ^ v5676)
   t68 = (v5682 * v5676)
   t69 = (v5693 >> 0x3c)
   t70 = (v5702 >> 0x20)
   t71 = (v5704 >> (zext<64>(extract<7:0>(v5695)) & 0x3f))
   t72 = (v5718 ^ v5669)
   t73 = (v5720 | v5611)
   t74 = (v5711 ^ v5689)
   t75 = (v5734 * v5676)
   t76 = (v5741 ^ v5547)
   t77 = (v5752 ^ v5745)
   t78 = (v5754 | v5727)
   t79 = concat(0x0, ((v5813 == 1) ? 0x1 : 0x0))
   t80 = (v5821 ^ v5819)
   t81 = (v5823 * v5819)
   t82 = (v5834 >> 0x3c)
   t83 = (v5843 >> 0x20)
   t84 = (v5845 >> (zext<64>(extract<7:0>(v5836)) & 0x3f))
   t85 = zext<?>(v5874)
   t86 = (v5852 ^ v5830)
   t87 = (v5884 * v5819)
   t88 = (v5891 ^ v5547)
   t89 = (v5913 - v5532)
   t90 = (v5915 - v5797)
   t91 = (v5935 ^ v5931)
   t92 = (v5937 * v5931)
   t93 = (v5948 >> 0x3c)
   t94 = (v5957 >> 0x20)
   t95 = (v5959 >> (zext<64>(extract<7:0>(v5950)) & 0x3f))
   t96 = (v5973 + v5923)
   t97 = (v5966 ^ v5944)
   t98 = (v5983 * v5931)
   t99 = (v5996 ^ v5994)
  t100 = (v5998 * v5994)
  t101 = (v6009 >> 0x3c)
  t102 = (v6018 >> 0x20)
  t103 = (v6020 >> (zext<64>(extract<7:0>(v6011)) & 0x3f))
  t104 = (v6027 ^ v6005)
  t105 = (v6034 * v5994)
  t106 = (v6041 ^ v5990)
  t107 = (v6054 ^ v6052)
  t108 = (v6056 * v6052)
  t109 = (v6067 >> 0x3c)
  t110 = (v6076 >> 0x20)
  t111 = (v6078 >> (zext<64>(extract<7:0>(v6069)) & 0x3f))
  t112 = (v6092 ^ v6045)
  t113 = (v6085 ^ v6063)
  t114 = (v6101 * v6052)
  t115 = (v6108 ^ v5990)
  t116 = (v6119 ^ v6112)
  t117 = (v6121 | v6094)
  t118 = (v6137 ^ v6135)
  t119 = (v6139 * v6135)
  t120 = (v6150 >> 0x3c)
  t121 = (v6159 >> 0x20)
  t122 = (v6161 >> (zext<64>(extract<7:0>(v6152)) & 0x3f))
  t123 = (v6168 ^ v6146)
  t124 = (v6175 * v6135)
  t125 = (v6182 ^ v5990)
  t126 = (v6193 ^ v6186)
  t127 = (v5975 * v5875)
  t128 = (v5797 + v6202)
  t129 = (v6228 + v5532)
  t130 = (v6238 - v6230)
  t131 = (v6195 | v6128)
  t132 = concat(0x0, ((v6270 == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v6276)
  t134 = (v5933 ^ v6297)
  t135 = (v6299 * v6297)
  t136 = (v6310 >> 0x3c)
  t137 = (v6319 >> 0x20)
  t138 = (v6321 >> (zext<64>(extract<7:0>(v6312)) & 0x3f))
  t139 = (v6328 ^ v6306)
  t140 = (v6335 * v6297)
  t141 = (v6342 ^ v5990)
  t142 = (v6353 - v5532)
  t143 = (v6355 - v5797)
  t144 = (v6363 - v6202)
  t145 = (v6371 - v6261)
  t146 = (v6387 + v6379)
  t147 = (v6230 + v4057)
  t148 = (v6397 + v6261)
  t149 = (v6413 + v6405)
  t150 = (v6389 * v6284)
  t151 = (v6415 + v6423)
  t152 = (v6459 - v6457)
  t153 = (v5882 | v5784)
  t154 = concat(extract<63:8>(v6423), 0x1)
  t155 = (v6538 | v6469)
  t156 = (v6558 * v6461)
  t157 = (v6487 - v6457)
  t158 = (v6571 - v6565)
  t159 = (v6587 + v6579)
  t160 = (v6599 + v6565)
  t161 = (v6569 + v6603)
  t162 = -(v6603)
  t163 = (v6619 * v6627)
  t164 = (v6629 + v6611)
  t165 = (v6667 - v6665)
  t166 = (v6677 | v6627)
  t167 = (v6684 | v6545)
  t168 = (v6669 * v6700)
  t169 = (v6707 + v6665)
  t170 = (v6732 - v6730)
  t171 = (v6734 * v6700)
  t172 = (v6742 + v6730)
  t173 = (v6851 * v6469)
  t174 = (v6863 - v6859)
  t175 = -(v6859)
  t176 = (v6883 + v6909)
  t177 = (v6899 - v6909)
  t178 = (v6921 * v6929)
  t179 = (v6931 + v6913)
  t180 = (v6956 - v6954)
  t181 = (v6958 - v6496)
  t182 = (v6976 + v6974)
  t183 = (v6978 * v6700)
  t184 = (v7000 + v6986)
  t185 = (v7027 + v5895)
  t186 = (v7029 * v7037)
  t187 = (v6346 - v7039)
  t188 = (v7051 + v7043)
  t189 = (v7039 + v4057)
  t190 = (v7069 + v7061)
  t191 = (v7053 * v6929)
  t192 = (v7071 + v7079)
  t193 = (v7162 * v7154)
  t194 = (v7154 - v7164)
  t195 = (v7178 + v7168)
  t196 = (v7168 - v7188)
  t197 = (v7200 + v7192)
  t198 = (v7202 * v7083)
  t199 = (v7238 + v7176)
  t200 = (v7246 + v7188)
  t201 = (v7254 + v7210)
  t202 = (v7270 + v7262)
  t203 = (v7272 + v6427)
  t204 = extract<63:56>(v2048)
  t205 = extract<55:48>(v2048)
  t206 = extract<47:40>(v2048)
  t207 = extract<39:32>(v2048)
  t208 = extract<31:24>(v2048)
  t209 = extract<23:16>(v2048)
  t210 = extract<15:8>(v2048)
  t211 = extract<63:56>(v2050)
  t212 = extract<55:48>(v2050)
  t213 = extract<47:40>(v2050)
  t214 = extract<39:32>(v2050)
  t215 = extract<31:24>(v2050)
  t216 = extract<23:16>(v2050)
  t217 = extract<15:8>(v2050)
  t218 = extract<63:56>(v2054)
  t219 = extract<55:48>(v2054)
  t220 = extract<47:40>(v2054)
  t221 = extract<39:32>(v2054)
  t222 = extract<31:24>(v2054)
  t223 = extract<23:16>(v2054)
  t224 = extract<15:8>(v2054)
  t225 = extract<63:56>(v2058)
  t226 = extract<55:48>(v2058)
  t227 = extract<47:40>(v2058)
  t228 = extract<39:32>(v2058)
  t229 = extract<31:24>(v2058)
  t230 = extract<23:16>(v2058)
  t231 = extract<15:8>(v2058)
  t232 = extract<63:56>(v2056)
  t233 = extract<55:48>(v2056)
  t234 = extract<47:40>(v2056)
  t235 = extract<39:32>(v2056)
  t236 = extract<31:24>(v2056)
  t237 = extract<23:16>(v2056)
  t238 = extract<15:8>(v2056)
  t239 = extract<63:56>(v2051)
  t240 = extract<55:48>(v2051)
  t241 = extract<47:40>(v2051)
  t242 = extract<39:32>(v2051)
  t243 = extract<31:24>(v2051)
  t244 = extract<23:16>(v2051)
  t245 = extract<15:8>(v2051)
  t246 = extract<63:56>(v2053)
  t247 = extract<55:48>(v2053)
  t248 = extract<47:40>(v2053)
  t249 = extract<39:32>(v2053)
  t250 = extract<31:24>(v2053)
  t251 = extract<23:16>(v2053)
  t252 = extract<15:8>(v2053)
  t253 = extract<63:56>(v2055)
  t254 = extract<55:48>(v2055)
  t255 = extract<47:40>(v2055)
  t256 = extract<39:32>(v2055)
  t257 = extract<31:24>(v2055)
  t258 = extract<23:16>(v2055)
  t259 = extract<15:8>(v2055)
  t260 = extract<63:56>(v2057)
  t261 = extract<55:48>(v2057)
  t262 = extract<47:40>(v2057)
  t263 = extract<39:32>(v2057)
  t264 = extract<31:24>(v2057)
  t265 = extract<23:16>(v2057)
  t266 = extract<15:8>(v2057)
  t267 = extract<63:56>(v2403)
  t268 = extract<55:48>(v2403)
  t269 = extract<47:40>(v2403)
  t270 = extract<39:32>(v2403)
  t271 = extract<31:24>(v2403)
  t272 = extract<23:16>(v2403)
  t273 = extract<15:8>(v2403)
  t274 = extract<63:56>(v2059)
  t275 = extract<55:48>(v2059)
  t276 = extract<47:40>(v2059)
  t277 = extract<39:32>(v2059)
  t278 = extract<31:24>(v2059)
  t279 = extract<23:16>(v2059)
  t280 = extract<15:8>(v2059)
  t281 = extract<63:56>(v2049)
  t282 = extract<55:48>(v2049)
  t283 = extract<47:40>(v2049)
  t284 = extract<39:32>(v2049)
  t285 = extract<31:24>(v2049)
  t286 = extract<23:16>(v2049)
  t287 = extract<15:8>(v2049)
  t288 = extract<31:0>(v2794)
  t289 = (v2959 & 0x5ac1ef98)
  t290 = (v2962 + v2962)
  t291 = (extract<31:0>(v3017) & 0xf30f189)
  t292 = (extract<31:0>(v3034) - 0x4b583df3)
  t293 = (extract<31:0>(v3010) + zext<?>(v3043))
  t294 = (v2993 - v3058)
  t295 = (v3049 - (v3024 + zext<?>(v3067)))
  t296 = (v3073 + 0x279878c4)
  t297 = extract<63:56>(v3098)
  t298 = extract<55:48>(v3098)
  t299 = extract<47:40>(v3098)
  t300 = extract<39:32>(v3098)
  t301 = extract<31:24>(v3098)
  t302 = extract<23:16>(v3098)
  t303 = extract<15:8>(v3098)
  t304 = extract<63:56>(v3260)
  t305 = extract<55:48>(v3260)
  t306 = extract<47:40>(v3260)
  t307 = extract<39:32>(v3260)
  t308 = extract<31:24>(v3260)
  t309 = extract<23:16>(v3260)
  t310 = extract<15:8>(v3260)
  t311 = (v3284 - v3275)
  t312 = (extract<31:0>(v3337) + zext<?>(v3346))
  t313 = extract<63:56>(v3368)
  t314 = extract<55:48>(v3368)
  t315 = extract<47:40>(v3368)
  t316 = extract<39:32>(v3368)
  t317 = extract<31:24>(v3368)
  t318 = extract<23:16>(v3368)
  t319 = extract<15:8>(v3368)
  t320 = extract<63:56>(v3540)
  t321 = extract<55:48>(v3540)
  t322 = extract<47:40>(v3540)
  t323 = extract<39:32>(v3540)
  t324 = extract<31:24>(v3540)
  t325 = extract<23:16>(v3540)
  t326 = extract<15:8>(v3540)
  t327 = extract<63:56>(v3747)
  t328 = extract<55:48>(v3747)
  t329 = extract<47:40>(v3747)
  t330 = extract<39:32>(v3747)
  t331 = extract<31:24>(v3747)
  t332 = extract<23:16>(v3747)
  t333 = extract<15:8>(v3747)
  t334 = extract<63:56>(v3774)
  t335 = extract<55:48>(v3774)
  t336 = extract<47:40>(v3774)
  t337 = extract<39:32>(v3774)
  t338 = extract<31:24>(v3774)
  t339 = extract<23:16>(v3774)
  t340 = extract<15:8>(v3774)
  t341 = (extract<31:0>(v3882) + zext<?>(v4040))
  t342 = extract<63:56>(v4070)
  t343 = extract<55:48>(v4070)
  t344 = extract<47:40>(v4070)
  t345 = extract<39:32>(v4070)
  t346 = extract<31:24>(v4070)
  t347 = extract<23:16>(v4070)
  t348 = extract<15:8>(v4070)
  t349 = extract<63:56>(v4083)
  t350 = extract<55:48>(v4083)
  t351 = extract<47:40>(v4083)
  t352 = extract<39:32>(v4083)
  t353 = extract<31:24>(v4083)
  t354 = extract<23:16>(v4083)
  t355 = extract<15:8>(v4083)
  t356 = extract<63:56>(v4109)
  t357 = extract<55:48>(v4109)
  t358 = extract<47:40>(v4109)
  t359 = extract<39:32>(v4109)
  t360 = extract<31:24>(v4109)
  t361 = extract<23:16>(v4109)
  t362 = extract<15:8>(v4109)
  t363 = extract<63:56>(v4122)
  t364 = extract<55:48>(v4122)
  t365 = extract<47:40>(v4122)
  t366 = extract<39:32>(v4122)
  t367 = extract<31:24>(v4122)
  t368 = extract<23:16>(v4122)
  t369 = extract<15:8>(v4122)
  t370 = extract<63:56>(v4137)
  t371 = extract<55:48>(v4137)
  t372 = extract<47:40>(v4137)
  t373 = extract<39:32>(v4137)
  t374 = extract<31:24>(v4137)
  t375 = extract<23:16>(v4137)
  t376 = extract<15:8>(v4137)
  t377 = (v4036 - v4162)
  t378 = (v4046 - zext<?>(v4171))
  t379 = extract<63:56>(v4193)
  t380 = extract<55:48>(v4193)
  t381 = extract<47:40>(v4193)
  t382 = extract<39:32>(v4193)
  t383 = extract<31:24>(v4193)
  t384 = extract<23:16>(v4193)
  t385 = extract<15:8>(v4193)
  t386 = extract<63:56>(v4568)
  t387 = extract<55:48>(v4568)
  t388 = extract<47:40>(v4568)
  t389 = extract<39:32>(v4568)
  t390 = extract<31:24>(v4568)
  t391 = extract<23:16>(v4568)
  t392 = extract<15:8>(v4568)
  t393 = extract<63:56>(v4660)
  t394 = extract<55:48>(v4660)
  t395 = extract<47:40>(v4660)
  t396 = extract<39:32>(v4660)
  t397 = extract<31:24>(v4660)
  t398 = extract<23:16>(v4660)
  t399 = extract<15:8>(v4660)
  t400 = (extract<31:0>(v5817) & 0x1)
  t401 = extract<63:56>(v5895)
  t402 = extract<55:48>(v5895)
  t403 = extract<47:40>(v5895)
  t404 = extract<39:32>(v5895)
  t405 = extract<31:24>(v5895)
  t406 = extract<23:16>(v5895)
  t407 = extract<15:8>(v5895)
  t408 = extract<63:56>(v5875)
  t409 = extract<55:48>(v5875)
  t410 = extract<47:40>(v5875)
  t411 = extract<39:32>(v5875)
  t412 = extract<31:24>(v5874)
  t413 = extract<23:16>(v5874)
  t414 = extract<15:8>(v5874)
  t415 = (extract<31:0>(v6274) & 0x1)
  t416 = extract<63:56>(v6277)
  t417 = extract<55:48>(v6277)
  t418 = extract<47:40>(v6277)
  t419 = extract<39:32>(v6277)
  t420 = extract<31:24>(v6276)
  t421 = extract<23:16>(v6276)
  t422 = extract<15:8>(v6276)
  t423 = extract<63:56>(v6427)
  t424 = extract<55:48>(v6427)
  t425 = extract<47:40>(v6427)
  t426 = extract<39:32>(v6427)
  t427 = extract<31:24>(v6427)
  t428 = extract<23:16>(v6427)
  t429 = extract<15:8>(v6427)
  t430 = extract<63:56>(v6469)
  t431 = extract<55:48>(v6469)
  t432 = extract<47:40>(v6469)
  t433 = extract<39:32>(v6469)
  t434 = extract<31:24>(v6469)
  t435 = extract<23:16>(v6469)
  t436 = extract<15:8>(v6469)
  t437 = extract<63:56>(v6435)
  t438 = extract<55:48>(v6435)
  t439 = extract<47:40>(v6435)
  t440 = extract<39:32>(v6435)
  t441 = extract<31:24>(v6435)
  t442 = extract<23:16>(v6435)
  t443 = extract<15:8>(v6435)
  t444 = extract<63:56>(v6633)
  t445 = extract<55:48>(v6633)
  t446 = extract<47:40>(v6633)
  t447 = extract<39:32>(v6633)
  t448 = extract<31:24>(v6633)
  t449 = extract<23:16>(v6633)
  t450 = extract<15:8>(v6633)
  t451 = extract<63:56>(v6711)
  t452 = extract<55:48>(v6711)
  t453 = extract<47:40>(v6711)
  t454 = extract<39:32>(v6711)
  t455 = extract<31:24>(v6711)
  t456 = extract<23:16>(v6711)
  t457 = extract<15:8>(v6711)
  t458 = extract<63:56>(v6746)
  t459 = extract<55:48>(v6746)
  t460 = extract<47:40>(v6746)
  t461 = extract<39:32>(v6746)
  t462 = extract<31:24>(v6746)
  t463 = extract<23:16>(v6746)
  t464 = extract<15:8>(v6746)
  t465 = extract<63:56>(v6935)
  t466 = extract<55:48>(v6935)
  t467 = extract<47:40>(v6935)
  t468 = extract<39:32>(v6935)
  t469 = extract<31:24>(v6935)
  t470 = extract<23:16>(v6935)
  t471 = extract<15:8>(v6935)
  t472 = extract<63:56>(v7008)
  t473 = extract<55:48>(v7008)
  t474 = extract<47:40>(v7008)
  t475 = extract<39:32>(v7008)
  t476 = extract<31:24>(v7008)
  t477 = extract<23:16>(v7008)
  t478 = extract<15:8>(v7008)
  t479 = extract<63:56>(v7085)
  t480 = extract<55:48>(v7085)
  t481 = extract<47:40>(v7085)
  t482 = extract<39:32>(v7085)
  t483 = extract<31:24>(v7085)
  t484 = extract<23:16>(v7085)
  t485 = extract<15:8>(v7085)
  t486 = extract<7:0>(v7346)
  t487 = (0x2 * extract<7:0>(v7346))
  t488 = (0x3 * extract<7:0>(v7346))
  t489 = (0x4 * extract<7:0>(v7346))
  t490 = (0x5 * extract<7:0>(v7346))
  t491 = (0x6 * extract<7:0>(v7346))
  t492 = (0x7 * extract<7:0>(v7346))
  t493 = (0x8 * extract<7:0>(v7346))
  t494 = (0x9 * extract<7:0>(v7346))
  t495 = (0xa * extract<7:0>(v7346))
  t496 = (0xb * extract<7:0>(v7346))
  t497 = (0xc * extract<7:0>(v7346))
  t498 = (0xd * extract<7:0>(v7346))
  t499 = (0xe * extract<7:0>(v7346))
  t500 = (0xf * extract<7:0>(v7346))
  t501 = (0x10 * extract<7:0>(v7346))
  t502 = (0x11 * extract<7:0>(v7346))
  t503 = (0x12 * extract<7:0>(v7346))
  t504 = (0x13 * extract<7:0>(v7346))
  t505 = (0x14 * extract<7:0>(v7346))
  t506 = (0x15 * extract<7:0>(v7346))
  t507 = (0x16 * extract<7:0>(v7346))
  t508 = (0x17 * extract<7:0>(v7346))
  t509 = (0x18 * extract<7:0>(v7346))
  t510 = (0x19 * extract<7:0>(v7346))
  t511 = (0x1a * extract<7:0>(v7346))
  t512 = (0x1b * extract<7:0>(v7346))
  t513 = (0x1c * extract<7:0>(v7346))
  t514 = (0x1d * extract<7:0>(v7346))
  t515 = (0x1e * extract<7:0>(v7346))
  t516 = (0x1f * extract<7:0>(v7346))
  t517 = (0x20 * extract<7:0>(v7346))
  t518 = (0x21 * extract<7:0>(v7346))
  t519 = (0x22 * extract<7:0>(v7346))
  t520 = (0x23 * extract<7:0>(v7346))
  t521 = (0x24 * extract<7:0>(v7346))
  t522 = (0x25 * extract<7:0>(v7346))
  t523 = (0x26 * extract<7:0>(v7346))
  t524 = (0x27 * extract<7:0>(v7346))
  t525 = (0x28 * extract<7:0>(v7346))
  t526 = (0x29 * extract<7:0>(v7346))
  t527 = (0x2a * extract<7:0>(v7346))
  t528 = (0x2b * extract<7:0>(v7346))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1428d874f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141053375: mov rbp, rsp
    rbp = v2770;

    // 0x14105337f: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141053387: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14105338f: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1410533ab: mov rcx, rsi
    rcx = v2807;

    // 0x1410533ae: mov r11, rsi
    r11 = v2807;

    // 0x1410533b4: mov rsi, rdx
    rsi = v2792;

    // 0x1410533ef: mov r14, r9
    r14 = v2877;

    // 0x14105340e: or rcx, r8
    rcx = v2858;

    // 0x141053411: mov rbx, r8
    rbx = v2858;

    // 0x141053414: imul rcx, rdx
    rcx = v2833;

    // 0x14105341b: mov r8, rsi
    r8 = v2821;

    // 0x14105342c: mov esi, eax
    rsi = t1;

    // 0x14105342e: and esi, 0x5ac1ef98
    rsi = t2;

    // 0x141053434: add esi, esi
    rsi = t3;

    // 0x141053440: add rdx, rax
    rdx = t4;

    // 0x14105344d: mov rdi, rdx
    rdi = v2981;

    // 0x141053450: and rdi, rcx
    rdi = t5;

    // 0x141053453: sub rdx, rsi
    rdx = t6;

    // 0x141053456: mov r9, rax
    r9 = v2794;

    // 0x141053459: shr r9, 0x22
    r9 = t7;

    // 0x14105345d: shr rax, 0x21
    rax = t8;

    // 0x141053461: and eax, 0xf30f189
    rax = t9;

    // 0x141053466: mov rsi, rdi
    rsi = v2993;

    // 0x141053469: shr rsi, 3
    rsi = t10;

    // 0x141053473: adc r9d, 0
    r9 = t11;

    // 0x141053477: and rdx, rcx
    rdx = t12;

    // 0x14105347d: sbb r9d, eax
    r9 = t13;

    // 0x141053480: add r9d, 0x279878c4
    r9 = t14;

    // 0x141053487: shl r9, 0x22
    r9 = t15;

    // 0x14105348b: or r9, rdx
    r9 = t16;

    // 0x141053495: mov rax, r8
    rax = v2927;

    // 0x1410534bc: imul rsi, r14
    rsi = v3145;

    // 0x1410534e4: imul rdi, rbx
    rdi = v3195;

    // 0x1410534eb: mov r9, rdi
    r9 = v3218;

    // 0x141053501: mov r8, rsi
    r8 = v3245;

    // 0x141053508: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x141053511: mov rdx, rdi
    rdx = v3260;

    // 0x141053514: and rdx, rcx
    rdx = t17;

    // 0x141053517: lea rsi, [rdi + 0x1000]
    rsi = t18;

    // 0x14105351e: and rsi, rcx
    rsi = t19;

    // 0x141053533: imul r9, r8
    r9 = v3312;

    // 0x14105353b: mov rcx, rdi
    rcx = v3260;

    // 0x14105353e: shr rcx, 0x22
    rcx = t20;

    // 0x141053545: adc ecx, 0
    rcx = t21;

    // 0x141053548: shl rcx, 0x22
    rcx = t22;

    // 0x14105354c: or rcx, rsi
    rcx = t23;

    // 0x141053573: imul rdx, r14
    rdx = v3405;

    // 0x1410535ae: imul rdx, rbx
    rdx = v3463;

    // 0x1410535cd: mov r10, qword ptr [r12 + 0x150]
    r10 = v2403;

    // 0x1410535de: mov rdx, r10
    rdx = v3540;

    // 0x1410535e1: and rdx, rax
    rdx = t24;

    // 0x1410535e4: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1410535ec: mov rbx, rcx
    rbx = v3564;

    // 0x1410535f2: shr r10, 0x1d
    r10 = t25;

    // 0x1410535f6: and r10, rax
    r10 = t26;

    // 0x1410535f9: mov rdi, rcx
    rdi = v3564;

    // 0x1410535fc: mov r9, rcx
    r9 = v3564;

    // 0x141053612: mov rcx, rdx
    rcx = v3557;

    // 0x141053615: mov r14, rdx
    r14 = v3557;

    // 0x141053620: mov rax, rbx
    rax = v3637;

    // 0x14105362b: mov r11, rcx
    r11 = v3650;

    // 0x141053632: add r11, r14
    r11 = v3633;

    // 0x141053635: mov rsi, r11
    rsi = v3663;

    // 0x141053638: add r11, rax
    r11 = v3643;

    // 0x14105364b: mov r13, qword ptr [r12 + 0xf8]
    r13 = v2053;

    // 0x141053653: mov rdx, r11
    rdx = v3673;

    // 0x141053656: mov rax, r12
    rax = v2673;

    // 0x141053659: lea r8, [r11 + r13]
    r8 = v3697;

    // 0x141053660: add r11, r11
    r11 = v3705;

    // 0x141053663: mov r12, r8
    r12 = v3703;

    // 0x141053666: sub r8, r11
    r8 = v3703;

    // 0x14105366d: mov r11, rax
    r11 = v3701;

    // 0x141053677: mov rdi, qword ptr [rax + 0x88]
    rdi = v2058;

    // 0x141053682: mov rax, qword ptr [rbp - 0x90]
    rax = v3368;

    // 0x141053689: sub rdi, rax
    rdi = t27;

    // 0x14105368c: imul rdi, qword ptr [rbp - 0x20]
    rdi = v3762;

    // 0x141053691: add rdi, rax
    rdi = t28;

    // 0x141053698: mov rax, qword ptr [rbp - 8]
    rax = v3521;

    // 0x14105369c: imul rax, qword ptr [rbp - 0x10]
    rax = v3793;

    // 0x1410536b3: mov rax, qword ptr [r11 + 0xc0]
    rax = v2390;

    // 0x1410536d9: and r12, rax
    r12 = t29;

    // 0x1410536dc: mov rdx, r12
    rdx = v3871;

    // 0x1410536df: mov rdi, r13
    rdi = v3697;

    // 0x1410536e2: shr rdi, 0x29
    rdi = t30;

    // 0x1410536e6: mov r11, r15
    r11 = v3690;

    // 0x1410536f5: mov rax, qword ptr [rbp - 0x38]
    rax = v3540;

    // 0x1410536f9: shr rax, 0x3a
    rax = t31;

    // 0x141053701: mov r12, rax
    r12 = v3921;

    // 0x141053728: shr r13, 0x28
    r13 = t32;

    // 0x141053732: mov r9, rdx
    r9 = v3878;

    // 0x141053739: adc r11d, edi
    r11 = t33;

    // 0x14105373c: mov rax, qword ptr [rbp - 0x88]
    rax = v3701;

    // 0x141053743: mov rdx, qword ptr [rax]
    rdx = v2710;

    // 0x14105374a: mov rdx, qword ptr [rax + 8]
    rdx = v2048;

    // 0x141053755: mov rdx, qword ptr [rax + 0x30]
    rdx = v2050;

    // 0x14105376b: mov rdx, qword ptr [rax + 0xe8]
    rdx = v2051;

    // 0x141053779: mov rdx, qword ptr [rax + 0x170]
    rdx = v2049;

    // 0x14105378e: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3098;

    // 0x141053795: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2940;

    // 0x14105379d: add r11d, ecx
    r11 = t33;

    // 0x1410537aa: and r8, rbx
    r8 = t34;

    // 0x1410537b0: sbb r11d, r15d
    r11 = t35;

    // 0x1410537b3: shl r11, 0x29
    r11 = t36;

    // 0x1410537b7: or r11, r8
    r11 = t37;

    // 0x1410537c3: mov r15, qword ptr [rbp - 0x78]
    r15 = v3564;

    // 0x1410537c7: mov rdx, r15
    rdx = v4213;

    // 0x1410537cd: mov rax, r15
    rax = v4213;

    // 0x1410537de: mov rdi, r12
    rdi = v4240;

    // 0x1410537ec: add rdi, r13
    rdi = v4253;

    // 0x1410537f6: mov rsi, rcx
    rsi = v4265;

    // 0x1410537fd: add rsi, rdi
    rsi = v4257;

    // 0x14105381a: mov r10, rsi
    r10 = v4278;

    // 0x141053820: mov r14, rsi
    r14 = v4278;

    // 0x141053823: add rsi, r9
    rsi = v4302;

    // 0x141053826: add r10, r10
    r10 = v4306;

    // 0x141053829: mov r9, rsi
    r9 = v4315;

    // 0x14105382c: sub rsi, r10
    rsi = v4315;

    // 0x141053846: lea rbx, [r10 + r11]
    rbx = t38;

    // 0x14105384a: imul rbx, qword ptr [rbp - 0x20]
    rbx = v4372;

    // 0x141053871: mov rax, r15
    rax = v4213;

    // 0x141053883: mov rdx, r8
    rdx = v4295;

    // 0x1410538b5: mov rax, qword ptr [rbp - 0x60]
    rax = v3293;

    // 0x1410538b9: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3320;

    // 0x1410538bd: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3774;

    // 0x1410538dc: sub r10, rbx
    r10 = t39;

    // 0x1410538df: add rbx, qword ptr [rbp - 0x18]
    rbx = t40;

    // 0x1410538ed: add r9, rbx
    r9 = t41;

    // 0x1410538f0: imul r10, qword ptr [rbp - 0x10]
    r10 = v4630;

    // 0x1410538f5: add r9, r10
    r9 = t42;

    // 0x141053902: mov rdx, r15
    rdx = v4213;

    // 0x141053905: xor rdx, rax
    rdx = v4668;

    // 0x14105390c: mov rcx, rdx
    rcx = v4679;

    // 0x141053913: mov rsi, rdx
    rsi = v4679;

    // 0x141053927: mov r8, r15
    r8 = v4213;

    // 0x14105392a: xor r8, rdi
    r8 = v4708;

    // 0x141053931: mov rcx, r8
    rcx = v4719;

    // 0x141053938: mov r10, r8
    r10 = v4719;

    // 0x14105396a: mov rdi, r15
    rdi = v4213;

    // 0x14105396d: xor rdi, rax
    rdi = v4787;

    // 0x141053974: mov rcx, rdi
    rcx = v4798;

    // 0x14105397b: mov r8, rdi
    r8 = v4798;

    // 0x1410539a6: mov r8, r15
    r8 = v4213;

    // 0x1410539a9: xor r8, rax
    r8 = v4854;

    // 0x1410539b0: mov rcx, r8
    rcx = v4865;

    // 0x1410539b7: mov r10, r8
    r10 = v4865;

    // 0x1410539ea: xor r15, rdi
    r15 = v4937;

    // 0x1410539f1: mov rcx, r15
    rcx = v4946;

    // 0x1410539f8: mov r10, r15
    r10 = v4946;

    // 0x141053a23: mov rbx, rcx
    rbx = v5007;

    // 0x141053a34: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4096;

    // 0x141053a3b: mov rdi, r15
    rdi = v5029;

    // 0x141053a45: mov rcx, rdi
    rcx = v5040;

    // 0x141053a4c: mov rsi, rdi
    rsi = v5040;

    // 0x141053a60: mov r10, r15
    r10 = v5029;

    // 0x141053a6a: mov rcx, r10
    rcx = v5080;

    // 0x141053a71: mov r11, r10
    r11 = v5080;

    // 0x141053a99: mov r10, rax
    r10 = v5140;

    // 0x141053aad: mov rdi, r15
    rdi = v5029;

    // 0x141053ab7: mov rcx, rdi
    rcx = v5171;

    // 0x141053abe: mov r8, rdi
    r8 = v5171;

    // 0x141053adf: mov r11, rax
    r11 = v5220;

    // 0x141053af3: mov rdi, r15
    rdi = v5029;

    // 0x141053afd: mov rcx, rdi
    rcx = v5251;

    // 0x141053b04: mov r8, rdi
    r8 = v5251;

    // 0x141053b25: mov rdi, rax
    rdi = v5300;

    // 0x141053b33: mov r14, qword ptr [rbp - 0x80]
    r14 = v2796;

    // 0x141053b3a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2879;

    // 0x141053b4e: sub r8, rdx
    r8 = v5348;

    // 0x141053b51: imul r8, rax
    r8 = v5350;

    // 0x141053b55: mov rax, r11
    rax = v5227;

    // 0x141053b68: mov rdi, rax
    rdi = v5382;

    // 0x141053b79: mov r10, r15
    r10 = v5029;

    // 0x141053b83: mov rcx, r10
    rcx = v5413;

    // 0x141053b8a: mov r11, r10
    r11 = v5413;

    // 0x141053b9e: add r8, rdx
    r8 = v5358;

    // 0x141053bbf: mov r12, qword ptr [rbp - 0x30]
    r12 = v3747;

    // 0x141053bc3: mov rsi, r12
    rsi = v5492;

    // 0x141053bc6: xor rsi, rdx
    rsi = t43;

    // 0x141053bc9: imul rsi, rdx
    rsi = t44;

    // 0x141053bcd: mov rcx, rsi
    rcx = v5503;

    // 0x141053bd0: shr rcx, 0x3c
    rcx = t45;

    // 0x141053bd4: mov rax, rsi
    rax = v5503;

    // 0x141053bd7: shr rax, 0x20
    rax = t46;

    // 0x141053bdb: shr rax, cl
    rax = t47;

    // 0x141053bde: add r10, r8
    r10 = v5460;

    // 0x141053be1: xor rax, rsi
    rax = t48;

    // 0x141053be4: imul rax, rdx
    rax = t49;

    // 0x141053bf2: mov rsi, r12
    rsi = v5492;

    // 0x141053bf5: xor rsi, rdx
    rsi = t50;

    // 0x141053bf8: imul rsi, rdx
    rsi = t51;

    // 0x141053bfc: mov rcx, rsi
    rcx = v5562;

    // 0x141053bff: shr rcx, 0x3c
    rcx = t52;

    // 0x141053c03: mov r8, rsi
    r8 = v5562;

    // 0x141053c06: shr r8, 0x20
    r8 = t53;

    // 0x141053c0a: shr r8, cl
    r8 = t54;

    // 0x141053c0d: xor r8, rsi
    r8 = t55;

    // 0x141053c10: imul r8, rdx
    r8 = t56;

    // 0x141053c14: xor r8, rax
    r8 = t57;

    // 0x141053c21: xor rdx, r8
    rdx = t58;

    // 0x141053c2e: mov r11, r12
    r11 = v5492;

    // 0x141053c31: xor r11, r8
    r11 = t59;

    // 0x141053c34: imul r11, r8
    r11 = t60;

    // 0x141053c38: mov rcx, r11
    rcx = v5629;

    // 0x141053c3b: shr rcx, 0x3c
    rcx = t61;

    // 0x141053c3f: mov rsi, r11
    rsi = v5629;

    // 0x141053c42: shr rsi, 0x20
    rsi = t62;

    // 0x141053c46: shr rsi, cl
    rsi = t63;

    // 0x141053c49: xor rsi, r11
    rsi = t64;

    // 0x141053c4c: imul rsi, r8
    rsi = t65;

    // 0x141053c50: xor rsi, rax
    rsi = t66;

    // 0x141053c5d: mov r11, r12
    r11 = v5492;

    // 0x141053c60: mov r15, r12
    r15 = v5492;

    // 0x141053c63: xor r11, r8
    r11 = t67;

    // 0x141053c66: imul r11, r8
    r11 = t68;

    // 0x141053c6a: mov rcx, r11
    rcx = v5689;

    // 0x141053c6d: shr rcx, 0x3c
    rcx = t69;

    // 0x141053c71: mov rbx, r11
    rbx = v5689;

    // 0x141053c74: shr rbx, 0x20
    rbx = t70;

    // 0x141053c78: shr rbx, cl
    rbx = t71;

    // 0x141053c85: xor rcx, rsi
    rcx = t72;

    // 0x141053c88: or rcx, rdx
    rcx = t73;

    // 0x141053c8b: xor rbx, r11
    rbx = t74;

    // 0x141053c8e: imul rbx, r8
    rbx = t75;

    // 0x141053c92: xor rbx, rax
    rbx = t76;

    // 0x141053c9f: xor rdx, rbx
    rdx = t77;

    // 0x141053ca2: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2913;

    // 0x141053cab: mov r12, r14
    r12 = v5324;

    // 0x141053cc3: imul rsi, r8
    rsi = v5776;

    // 0x141053cca: or rdx, rcx
    rdx = t78;

    // 0x141053ccd: sete r8b
    r8 = t79;

    // 0x141053cd1: mov rbx, r8
    rbx = v5815;

    // 0x141053cde: mov r11, r15
    r11 = v5680;

    // 0x141053ce1: xor r11, rdx
    r11 = t80;

    // 0x141053ce4: imul r11, rdx
    r11 = t81;

    // 0x141053ce8: mov rcx, r11
    rcx = v5830;

    // 0x141053ceb: shr rcx, 0x3c
    rcx = t82;

    // 0x141053cef: mov r14, r11
    r14 = v5830;

    // 0x141053cf2: shr r14, 0x20
    r14 = t83;

    // 0x141053cf6: shr r14, cl
    r14 = t84;

    // 0x141053cf9: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3492;

    // 0x141053cfd: mov r8, qword ptr [rbp - 8]
    r8 = v3795;

    // 0x141053d05: and ebx, edi
    rbx = t85;

    // 0x141053d07: mov r8, rbx
    r8 = v5875;

    // 0x141053d0a: xor r14, r11
    r14 = t86;

    // 0x141053d0d: imul r14, rdx
    r14 = t87;

    // 0x141053d11: xor r14, rax
    r14 = t88;

    // 0x141053d18: mov r9, r14
    r9 = v5895;

    // 0x141053d1b: sub r9, r10
    r9 = t89;

    // 0x141053d1e: sub r9, rsi
    r9 = t90;

    // 0x141053d2b: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3260;

    // 0x141053d2f: mov r14, rdi
    r14 = v5933;

    // 0x141053d32: xor r14, r11
    r14 = t91;

    // 0x141053d35: imul r14, r11
    r14 = t92;

    // 0x141053d39: mov rcx, r14
    rcx = v5944;

    // 0x141053d3c: shr rcx, 0x3c
    rcx = t93;

    // 0x141053d40: mov rax, r14
    rax = v5944;

    // 0x141053d43: shr rax, 0x20
    rax = t94;

    // 0x141053d47: shr rax, cl
    rax = t95;

    // 0x141053d54: add rdx, r9
    rdx = t96;

    // 0x141053d57: xor rax, r14
    rax = t97;

    // 0x141053d5a: imul rax, r11
    rax = t98;

    // 0x141053d68: mov r14, rdi
    r14 = v5933;

    // 0x141053d6b: xor r14, r11
    r14 = t99;

    // 0x141053d6e: imul r14, r11
    r14 = t100;

    // 0x141053d72: mov rcx, r14
    rcx = v6005;

    // 0x141053d75: shr rcx, 0x3c
    rcx = t101;

    // 0x141053d79: mov r9, r14
    r9 = v6005;

    // 0x141053d7c: shr r9, 0x20
    r9 = t102;

    // 0x141053d80: shr r9, cl
    r9 = t103;

    // 0x141053d83: xor r9, r14
    r9 = t104;

    // 0x141053d86: imul r9, r11
    r9 = t105;

    // 0x141053d8a: xor r9, rax
    r9 = t106;

    // 0x141053d97: mov r14, rdi
    r14 = v5933;

    // 0x141053d9a: xor r14, r11
    r14 = t107;

    // 0x141053d9d: imul r14, r11
    r14 = t108;

    // 0x141053da1: mov rcx, r14
    rcx = v6063;

    // 0x141053da4: shr rcx, 0x3c
    rcx = t109;

    // 0x141053da8: mov r13, r14
    r13 = v6063;

    // 0x141053dab: shr r13, 0x20
    r13 = t110;

    // 0x141053daf: shr r13, cl
    r13 = t111;

    // 0x141053dbc: xor rcx, r9
    rcx = t112;

    // 0x141053dbf: xor r13, r14
    r13 = t113;

    // 0x141053dc2: imul r13, r11
    r13 = t114;

    // 0x141053dc6: xor r13, rax
    r13 = t115;

    // 0x141053dd3: xor r15, r13
    r15 = t116;

    // 0x141053dd6: or r15, rcx
    r15 = t117;

    // 0x141053de3: mov r11, rdi
    r11 = v5933;

    // 0x141053de6: xor r11, r9
    r11 = t118;

    // 0x141053de9: imul r11, r9
    r11 = t119;

    // 0x141053ded: mov rcx, r11
    rcx = v6146;

    // 0x141053df0: shr rcx, 0x3c
    rcx = t120;

    // 0x141053df4: mov r14, r11
    r14 = v6146;

    // 0x141053df7: shr r14, 0x20
    r14 = t121;

    // 0x141053dfb: shr r14, cl
    r14 = t122;

    // 0x141053dfe: xor r14, r11
    r14 = t123;

    // 0x141053e01: imul r14, r9
    r14 = t124;

    // 0x141053e05: xor r14, rax
    r14 = t125;

    // 0x141053e12: xor rcx, r14
    rcx = t126;

    // 0x141053e15: imul rdx, rbx
    rdx = t127;

    // 0x141053e1d: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3245;

    // 0x141053e27: lea r11, [rsi + rdx]
    r11 = t128;

    // 0x141053e2b: add r11, r10
    r11 = t129;

    // 0x141053e38: sub r14, r11
    r14 = t130;

    // 0x141053e43: imul r14, r9
    r14 = v6240;

    // 0x141053e47: or rcx, r15
    rcx = t131;

    // 0x141053e4f: sete cl
    rcx = t132;

    // 0x141053e52: and ecx, ebx
    rcx = t133;

    // 0x141053e54: mov r9, rcx
    r9 = v6277;

    // 0x141053e65: xor rdi, r13
    rdi = t134;

    // 0x141053e68: imul rdi, r13
    rdi = t135;

    // 0x141053e6c: mov rcx, rdi
    rcx = v6306;

    // 0x141053e6f: shr rcx, 0x3c
    rcx = t136;

    // 0x141053e73: mov r15, rdi
    r15 = v6306;

    // 0x141053e76: shr r15, 0x20
    r15 = t137;

    // 0x141053e7a: shr r15, cl
    r15 = t138;

    // 0x141053e7d: xor r15, rdi
    r15 = t139;

    // 0x141053e80: imul r15, r13
    r15 = t140;

    // 0x141053e84: xor r15, rax
    r15 = t141;

    // 0x141053e87: mov rax, r15
    rax = v6346;

    // 0x141053e8a: sub rax, r10
    rax = t142;

    // 0x141053e8d: sub rax, rsi
    rax = t143;

    // 0x141053e90: sub rax, rdx
    rax = t144;

    // 0x141053e93: sub rax, r14
    rax = t145;

    // 0x141053ea0: add rdx, rax
    rdx = t146;

    // 0x141053ea3: add r11, qword ptr [rbp - 0x38]
    r11 = t147;

    // 0x141053ea7: add r11, r14
    r11 = t148;

    // 0x141053eb4: add rax, r11
    rax = t149;

    // 0x141053eb7: imul rdx, r9
    rdx = t150;

    // 0x141053ebb: add rax, rdx
    rax = t151;

    // 0x141053ebe: mov r11, rax
    r11 = v6427;

    // 0x141053ec5: mov rax, qword ptr [rbp - 0xa8]
    rax = v5300;

    // 0x141053ed3: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4070;

    // 0x141053eda: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3747;

    // 0x141053ede: sub rbx, rcx
    rbx = t152;

    // 0x141053ee1: or r8, qword ptr [rbp - 0x18]
    r8 = t153;

    // 0x141053eec: setne dl
    rdx = t154;

    // 0x141053f16: mov rax, qword ptr [rbp - 0xe0]
    rax = v2893;

    // 0x141053f1d: or rsi, rax
    rsi = v6516;

    // 0x141053f29: mov r9, qword ptr [rbp - 0x40]
    r9 = v5330;

    // 0x141053f30: mov r14, r8
    r14 = v6469;

    // 0x141053f37: or rdx, r8
    rdx = t155;

    // 0x141053f3a: imul rdx, rbx
    rdx = t156;

    // 0x141053f3e: mov rax, rcx
    rax = v6457;

    // 0x141053f41: sub r13, rcx
    r13 = t157;

    // 0x141053f44: sub r13, rdx
    r13 = t158;

    // 0x141053f51: add rdi, r13
    rdi = t159;

    // 0x141053f54: mov r8, qword ptr [rbp - 8]
    r8 = v6248;

    // 0x141053f58: imul rdi, r8
    rdi = v6589;

    // 0x141053f5c: add rdi, rdx
    rdi = t160;

    // 0x141053f5f: add rax, rdi
    rax = t161;

    // 0x141053f62: neg rdi
    rdi = t162;

    // 0x141053f65: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6277;

    // 0x141053f69: imul rdi, rdx
    rdi = t163;

    // 0x141053f6d: add rdi, rax
    rdi = t164;

    // 0x141053f70: mov r12, qword ptr [rbp - 0x88]
    r12 = v3701;

    // 0x141053f80: mov rax, qword ptr [rbp - 0x98]
    rax = v3098;

    // 0x141053f87: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4083;

    // 0x141053f8e: sub rcx, rax
    rcx = t165;

    // 0x141053f91: or rsi, r8
    rsi = v6597;

    // 0x141053f94: or rsi, rdx
    rsi = t166;

    // 0x141053f97: or rsi, r14
    rsi = t167;

    // 0x141053f9a: mov r8, qword ptr [rbp - 0x28]
    r8 = v5382;

    // 0x141053f9e: or rsi, r8
    rsi = v6691;

    // 0x141053fa1: imul rcx, rsi
    rcx = t168;

    // 0x141053fa5: add rcx, rax
    rcx = t169;

    // 0x141053fad: mov rax, qword ptr [rbp - 0x90]
    rax = v3368;

    // 0x141053fb4: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4109;

    // 0x141053fbb: sub rcx, rax
    rcx = t170;

    // 0x141053fbe: imul rcx, rsi
    rcx = t171;

    // 0x141053fc2: add rcx, rax
    rcx = t172;

    // 0x141053fdb: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3564;

    // 0x141053fed: mov rbx, qword ptr [rbp - 0x48]
    rbx = v5007;

    // 0x141053fff: add rdx, rdi
    rdx = v6783;

    // 0x141054002: imul rdx, r9
    rdx = v6785;

    // 0x141054006: or r9, rbx
    r9 = v6536;

    // 0x141054009: or r9, r8
    r9 = v6797;

    // 0x14105401a: mov rax, r9
    rax = v6811;

    // 0x141054021: add rax, r14
    rax = v6771;

    // 0x141054030: add r11, r9
    r11 = v6831;

    // 0x141054033: mov r14, qword ptr [rbp - 0x68]
    r14 = v4193;

    // 0x141054037: add r14, r11
    r14 = v6849;

    // 0x14105403a: imul r14, qword ptr [rbp - 0x30]
    r14 = t173;

    // 0x14105403f: add r11, qword ptr [rbp - 0x60]
    r11 = v4604;

    // 0x141054047: add rcx, r9
    rcx = v6831;

    // 0x14105404a: add rax, r14
    rax = v6859;

    // 0x14105404d: sub r11, r14
    r11 = t174;

    // 0x141054050: sub rcx, r14
    rcx = t175;

    // 0x141054053: mov r14, qword ptr [rbp - 8]
    r14 = v6248;

    // 0x141054057: imul r11, r14
    r11 = v6891;

    // 0x14105405b: add rax, r11
    rax = t176;

    // 0x14105405e: sub rcx, r11
    rcx = t177;

    // 0x141054061: mov r8, qword ptr [rbp - 0x10]
    r8 = v6277;

    // 0x141054065: imul rcx, r8
    rcx = t178;

    // 0x141054069: add rcx, rax
    rcx = t179;

    // 0x141054074: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2821;

    // 0x14105407b: mov rax, qword ptr [rbp - 0x70]
    rax = v4122;

    // 0x14105407f: sub rax, rcx
    rax = t180;

    // 0x141054082: sub rax, r10
    rax = t181;

    // 0x141054085: mov r11, rax
    r11 = v6966;

    // 0x141054092: add rax, r11
    rax = t182;

    // 0x141054095: imul rax, rsi
    rax = t183;

    // 0x1410540a9: add rcx, rax
    rcx = t184;

    // 0x1410540be: add rax, qword ptr [rbp - 0x20]
    rax = t185;

    // 0x1410540c2: mov r9, qword ptr [rbp - 0x50]
    r9 = v5875;

    // 0x1410540c6: imul rax, r9
    rax = t186;

    // 0x1410540ca: sub r15, rax
    r15 = t187;

    // 0x1410540d7: add rcx, r15
    rcx = t188;

    // 0x1410540da: add rax, qword ptr [rbp - 0x38]
    rax = t189;

    // 0x1410540e8: add rsi, rax
    rsi = t190;

    // 0x1410540eb: imul rcx, r8
    rcx = t191;

    // 0x1410540ef: mov r11, r8
    r11 = v6929;

    // 0x1410540f2: add rsi, rcx
    rsi = t192;

    // 0x141054120: sub rdi, rsi
    rdi = v7110;

    // 0x141054130: imul r8, qword ptr [rbp - 0x18]
    r8 = v7142;

    // 0x141054138: mov rcx, r9
    rcx = v7037;

    // 0x14105413b: imul rcx, rdi
    rcx = t193;

    // 0x14105413f: sub rdi, rcx
    rdi = t194;

    // 0x141054142: mov r9, rcx
    r9 = v7164;

    // 0x14105414f: add rcx, rdi
    rcx = t195;

    // 0x141054152: imul rcx, r14
    rcx = v7180;

    // 0x141054156: sub rdi, rcx
    rdi = t196;

    // 0x141054163: add r10, rdi
    r10 = t197;

    // 0x141054166: imul r10, r11
    r10 = t198;

    // 0x14105416a: add rax, qword ptr [rbp - 0xd8]
    rax = v3819;

    // 0x141054174: add rax, rsi
    rax = v7222;

    // 0x14105417a: add rax, r9
    rax = t199;

    // 0x14105417d: add rax, rcx
    rax = t200;

    // 0x141054180: add rax, r10
    rax = t201;

    // 0x14105418d: add rcx, rax
    rcx = t202;

    // 0x141054190: add rcx, qword ptr [rbp - 0x58]
    rcx = t203;

    // 0x14105419b: pop rbp
    rbp = v2057;

    // 0x1403fe63d: mov rsp, r12
    rsp = v6641;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6633;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6711;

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
    r9 = v6746;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6935;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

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
    rdx = v7008;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403fe64d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t204;
    *(uint8_t*)0x7fff001fee4e = t205;
    *(uint8_t*)0x7fff001fee4d = t206;
    *(uint8_t*)0x7fff001fee4c = t207;
    *(uint8_t*)0x7fff001fee4b = t208;
    *(uint8_t*)0x7fff001fee4a = t209;
    *(uint8_t*)0x7fff001fee49 = t210;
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
    *(uint8_t*)0x7fff001fee77 = t211;
    *(uint8_t*)0x7fff001fee76 = t212;
    *(uint8_t*)0x7fff001fee75 = t213;
    *(uint8_t*)0x7fff001fee74 = t214;
    *(uint8_t*)0x7fff001fee73 = t215;
    *(uint8_t*)0x7fff001fee72 = t216;
    *(uint8_t*)0x7fff001fee71 = t217;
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
    *(uint8_t*)0x7fff001fee97 = t218;
    *(uint8_t*)0x7fff001fee96 = t219;
    *(uint8_t*)0x7fff001fee95 = t220;
    *(uint8_t*)0x7fff001fee94 = t221;
    *(uint8_t*)0x7fff001fee93 = t222;
    *(uint8_t*)0x7fff001fee92 = t223;
    *(uint8_t*)0x7fff001fee91 = t224;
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
    *(uint8_t*)0x7fff001feecf = t225;
    *(uint8_t*)0x7fff001feece = t226;
    *(uint8_t*)0x7fff001feecd = t227;
    *(uint8_t*)0x7fff001feecc = t228;
    *(uint8_t*)0x7fff001feecb = t229;
    *(uint8_t*)0x7fff001feeca = t230;
    *(uint8_t*)0x7fff001feec9 = t231;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t232;
    *(uint8_t*)0x7fff001fee26 = t233;
    *(uint8_t*)0x7fff001fee25 = t234;
    *(uint8_t*)0x7fff001fee24 = t235;
    *(uint8_t*)0x7fff001fee23 = t236;
    *(uint8_t*)0x7fff001fee22 = t237;
    *(uint8_t*)0x7fff001fee21 = t238;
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
    *(uint8_t*)0x7fff001fef2f = t239;
    *(uint8_t*)0x7fff001fef2e = t240;
    *(uint8_t*)0x7fff001fef2d = t241;
    *(uint8_t*)0x7fff001fef2c = t242;
    *(uint8_t*)0x7fff001fef2b = t243;
    *(uint8_t*)0x7fff001fef2a = t244;
    *(uint8_t*)0x7fff001fef29 = t245;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t246;
    *(uint8_t*)0x7fff001fef3e = t247;
    *(uint8_t*)0x7fff001fef3d = t248;
    *(uint8_t*)0x7fff001fef3c = t249;
    *(uint8_t*)0x7fff001fef3b = t250;
    *(uint8_t*)0x7fff001fef3a = t251;
    *(uint8_t*)0x7fff001fef39 = t252;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t253;
    *(uint8_t*)0x7fff001fef46 = t254;
    *(uint8_t*)0x7fff001fef45 = t255;
    *(uint8_t*)0x7fff001fef44 = t256;
    *(uint8_t*)0x7fff001fef43 = t257;
    *(uint8_t*)0x7fff001fef42 = t258;
    *(uint8_t*)0x7fff001fef41 = t259;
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
    *(uint8_t*)0x7fff001fef67 = t260;
    *(uint8_t*)0x7fff001fef66 = t261;
    *(uint8_t*)0x7fff001fef65 = t262;
    *(uint8_t*)0x7fff001fef64 = t263;
    *(uint8_t*)0x7fff001fef63 = t264;
    *(uint8_t*)0x7fff001fef62 = t265;
    *(uint8_t*)0x7fff001fef61 = t266;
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
    *(uint8_t*)0x7fff001fef97 = t267;
    *(uint8_t*)0x7fff001fef96 = t268;
    *(uint8_t*)0x7fff001fef95 = t269;
    *(uint8_t*)0x7fff001fef94 = t270;
    *(uint8_t*)0x7fff001fef93 = t271;
    *(uint8_t*)0x7fff001fef92 = t272;
    *(uint8_t*)0x7fff001fef91 = t273;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t274;
    *(uint8_t*)0x7fff001fef9e = t275;
    *(uint8_t*)0x7fff001fef9d = t276;
    *(uint8_t*)0x7fff001fef9c = t277;
    *(uint8_t*)0x7fff001fef9b = t278;
    *(uint8_t*)0x7fff001fef9a = t279;
    *(uint8_t*)0x7fff001fef99 = t280;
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
    *(uint8_t*)0x7fff001fefb7 = t281;
    *(uint8_t*)0x7fff001fefb6 = t282;
    *(uint8_t*)0x7fff001fefb5 = t283;
    *(uint8_t*)0x7fff001fefb4 = t284;
    *(uint8_t*)0x7fff001fefb3 = t285;
    *(uint8_t*)0x7fff001fefb2 = t286;
    *(uint8_t*)0x7fff001fefb1 = t287;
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

    // 0x1404096ba: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1428d8760: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1428d8771: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141053374: push rbp
    *(uint8_t*)0x7fff001fee37 = t260;
    *(uint8_t*)0x7fff001fee36 = t261;
    *(uint8_t*)0x7fff001fee35 = t262;
    *(uint8_t*)0x7fff001fee34 = t263;
    *(uint8_t*)0x7fff001fee33 = t264;
    *(uint8_t*)0x7fff001fee32 = t265;
    *(uint8_t*)0x7fff001fee31 = t266;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1410533d4: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x51020b900a0c2d34;

    // 0x1410533e8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9c4e3b1ce68f36b6;

    // 0x1410533fc: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9c4e3b1ce68f36b5;

    // 0x141053407: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2893;

    // 0x14105341e: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v2821;

    // 0x141053428: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v2940;

    // 0x14105342c: mov esi, eax
    *(bytes<0>*)<sym> = t288;

    // 0x14105342e: and esi, 0x5ac1ef98
    *(bytes<0>*)<sym> = t289;

    // 0x141053434: add esi, esi
    *(bytes<0>*)<sym> = t290;

    // 0x141053461: and eax, 0xf30f189
    *(bytes<0>*)<sym> = t291;

    // 0x14105346d: cmp esi, 0x4b583df3
    *(bytes<0>*)<sym> = t292;

    // 0x141053473: adc r9d, 0
    *(bytes<0>*)<sym> = t293;

    // 0x14105347a: cmp rdi, rdx
    *(bytes<0>*)<sym> = t294;

    // 0x14105347d: sbb r9d, eax
    *(bytes<0>*)<sym> = t295;

    // 0x141053480: add r9d, 0x279878c4
    *(bytes<0>*)<sym> = t296;

    // 0x14105348e: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t297;
    *(uint8_t*)0x7fff001fed9e = t298;
    *(uint8_t*)0x7fff001fed9d = t299;
    *(uint8_t*)0x7fff001fed9c = t300;
    *(uint8_t*)0x7fff001fed9b = t301;
    *(uint8_t*)0x7fff001fed9a = t302;
    *(uint8_t*)0x7fff001fed99 = t303;
    *(uint64_t*)0x7fff001fed98 = v3098;

    // 0x1410534b8: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v2879;

    // 0x1410534e0: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v2913;

    // 0x1410534fa: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xdbb2bb164a7d842;

    // 0x141053504: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3245;

    // 0x14105350d: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t304;
    *(uint8_t*)0x7fff001fedde = t305;
    *(uint8_t*)0x7fff001feddd = t306;
    *(uint8_t*)0x7fff001feddc = t307;
    *(uint8_t*)0x7fff001feddb = t308;
    *(uint8_t*)0x7fff001fedda = t309;
    *(uint8_t*)0x7fff001fedd9 = t310;
    *(uint64_t*)0x7fff001fedd8 = v3260;

    // 0x14105352c: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3293;

    // 0x141053537: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3320;

    // 0x141053542: cmp rsi, rdx
    *(bytes<0>*)<sym> = t311;

    // 0x141053545: adc ecx, 0
    *(bytes<0>*)<sym> = t312;

    // 0x14105354f: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t313;
    *(uint8_t*)0x7fff001feda6 = t314;
    *(uint8_t*)0x7fff001feda5 = t315;
    *(uint8_t*)0x7fff001feda4 = t316;
    *(uint8_t*)0x7fff001feda3 = t317;
    *(uint8_t*)0x7fff001feda2 = t318;
    *(uint8_t*)0x7fff001feda1 = t319;
    *(uint64_t*)0x7fff001feda0 = v3368;

    // 0x14105358a: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0xe8;
    *(uint8_t*)0x7fff001fedb6 = 0x36;
    *(uint8_t*)0x7fff001fedb5 = 0x54;
    *(uint8_t*)0x7fff001fedb4 = 0x9d;
    *(uint8_t*)0x7fff001fedb3 = 0x38;
    *(uint8_t*)0x7fff001fedb2 = 0xc0;
    *(uint8_t*)0x7fff001fedb1 = 0xec;
    *(uint64_t*)0x7fff001fedb0 = v2796;

    // 0x1410535b5: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v3492;

    // 0x1410535c9: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3521;

    // 0x1410535d5: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t320;
    *(uint8_t*)0x7fff001fedfe = t321;
    *(uint8_t*)0x7fff001fedfd = t322;
    *(uint8_t*)0x7fff001fedfc = t323;
    *(uint8_t*)0x7fff001fedfb = t324;
    *(uint8_t*)0x7fff001fedfa = t325;
    *(uint8_t*)0x7fff001fedf9 = t326;
    *(uint64_t*)0x7fff001fedf8 = v3540;

    // 0x1410535ff: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3564;

    // 0x141053670: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v3701;

    // 0x14105367e: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t327;
    *(uint8_t*)0x7fff001fee06 = t328;
    *(uint8_t*)0x7fff001fee05 = t329;
    *(uint8_t*)0x7fff001fee04 = t330;
    *(uint8_t*)0x7fff001fee03 = t331;
    *(uint8_t*)0x7fff001fee02 = t332;
    *(uint8_t*)0x7fff001fee01 = t333;
    *(uint64_t*)0x7fff001fee00 = v3747;

    // 0x141053694: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t334;
    *(uint8_t*)0x7fff001fedf6 = t335;
    *(uint8_t*)0x7fff001fedf5 = t336;
    *(uint8_t*)0x7fff001fedf4 = t337;
    *(uint8_t*)0x7fff001fedf3 = t338;
    *(uint8_t*)0x7fff001fedf2 = t339;
    *(uint8_t*)0x7fff001fedf1 = t340;
    *(uint64_t*)0x7fff001fedf0 = v3774;

    // 0x1410536a1: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3795;

    // 0x1410536ba: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3819;

    // 0x1410536c4: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3832;

    // 0x1410536d5: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v3853;

    // 0x141053706: cmp r14, rsi
    *(bytes<0>*)<sym> = v3633;

    // 0x141053717: cmp r15, rsi
    *(bytes<0>*)<sym> = v3690;

    // 0x141053735: cmp rdx, qword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = v3878;

    // 0x141053739: adc r11d, edi
    *(bytes<0>*)<sym> = t341;

    // 0x141053746: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0xe6;
    *(uint8_t*)0x7fff001fedfe = 0xfd;
    *(uint8_t*)0x7fff001fedfd = 0x2c;
    *(uint8_t*)0x7fff001fedfc = 0x85;
    *(uint8_t*)0x7fff001fedfb = 0x20;
    *(uint8_t*)0x7fff001fedfa = 0x16;
    *(uint8_t*)0x7fff001fedf9 = 0x47;
    *(uint64_t*)0x7fff001fedf8 = v4057;

    // 0x14105374e: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t342;
    *(uint8_t*)0x7fff001fed76 = t343;
    *(uint8_t*)0x7fff001fed75 = t344;
    *(uint8_t*)0x7fff001fed74 = t345;
    *(uint8_t*)0x7fff001fed73 = t346;
    *(uint8_t*)0x7fff001fed72 = t347;
    *(uint8_t*)0x7fff001fed71 = t348;
    *(uint64_t*)0x7fff001fed70 = v4070;

    // 0x141053759: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t349;
    *(uint8_t*)0x7fff001fed6e = t350;
    *(uint8_t*)0x7fff001fed6d = t351;
    *(uint8_t*)0x7fff001fed6c = t352;
    *(uint8_t*)0x7fff001fed6b = t353;
    *(uint8_t*)0x7fff001fed6a = t354;
    *(uint8_t*)0x7fff001fed69 = t355;
    *(uint64_t*)0x7fff001fed68 = v4083;

    // 0x141053764: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v4096;

    // 0x141053772: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t356;
    *(uint8_t*)0x7fff001fed66 = t357;
    *(uint8_t*)0x7fff001fed65 = t358;
    *(uint8_t*)0x7fff001fed64 = t359;
    *(uint8_t*)0x7fff001fed63 = t360;
    *(uint8_t*)0x7fff001fed62 = t361;
    *(uint8_t*)0x7fff001fed61 = t362;
    *(uint64_t*)0x7fff001fed60 = v4109;

    // 0x141053780: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t363;
    *(uint8_t*)0x7fff001fedc6 = t364;
    *(uint8_t*)0x7fff001fedc5 = t365;
    *(uint8_t*)0x7fff001fedc4 = t366;
    *(uint8_t*)0x7fff001fedc3 = t367;
    *(uint8_t*)0x7fff001fedc2 = t368;
    *(uint8_t*)0x7fff001fedc1 = t369;
    *(uint64_t*)0x7fff001fedc0 = v4122;

    // 0x141053799: mov qword ptr [rax + rsi], rdx
    *(uint8_t*)0x7fff001fed47 = t370;
    *(uint8_t*)0x7fff001fed46 = t371;
    *(uint8_t*)0x7fff001fed45 = t372;
    *(uint8_t*)0x7fff001fed44 = t373;
    *(uint8_t*)0x7fff001fed43 = t374;
    *(uint8_t*)0x7fff001fed42 = t375;
    *(uint8_t*)0x7fff001fed41 = t376;
    *(uint64_t*)0x7fff001fed40 = v4137;

    // 0x1410537ad: cmp r9, r8
    *(bytes<0>*)<sym> = t377;

    // 0x1410537b0: sbb r11d, r15d
    *(bytes<0>*)<sym> = t378;

    // 0x1410537ba: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t379;
    *(uint8_t*)0x7fff001fedce = t380;
    *(uint8_t*)0x7fff001fedcd = t381;
    *(uint8_t*)0x7fff001fedcc = t382;
    *(uint8_t*)0x7fff001fedcb = t383;
    *(uint8_t*)0x7fff001fedca = t384;
    *(uint8_t*)0x7fff001fedc9 = t385;
    *(uint64_t*)0x7fff001fedc8 = v4193;

    // 0x141053852: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x14105388c: cmp r13, rdi
    *(bytes<0>*)<sym> = v4253;

    // 0x141053892: cmp r8, rdi
    *(bytes<0>*)<sym> = v4295;

    // 0x1410538b0: cmp r9, r14
    *(bytes<0>*)<sym> = v4348;

    // 0x1410538c1: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x7fff001fed47 = t386;
    *(uint8_t*)0x7fff001fed46 = t387;
    *(uint8_t*)0x7fff001fed45 = t388;
    *(uint8_t*)0x7fff001fed44 = t389;
    *(uint8_t*)0x7fff001fed43 = t390;
    *(uint8_t*)0x7fff001fed42 = t391;
    *(uint8_t*)0x7fff001fed41 = t392;
    *(uint64_t*)0x7fff001fed40 = v4568;

    // 0x1410538d5: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0xeb;
    *(uint8_t*)0x7fff001fedd6 = 0x4b;
    *(uint8_t*)0x7fff001fedd5 = 0x40;
    *(uint8_t*)0x7fff001fedd4 = 0x64;
    *(uint8_t*)0x7fff001fedd3 = 0x2f;
    *(uint8_t*)0x7fff001fedd2 = 0x32;
    *(uint8_t*)0x7fff001fedd1 = 0x5f;
    *(uint64_t*)0x7fff001fedd0 = v4604;

    // 0x141053a16: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb5dc248321c1297e;

    // 0x141053a26: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5007;

    // 0x141053a9c: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x69;
    *(uint8_t*)0x7fff001fed7e = 0xea;
    *(uint8_t*)0x7fff001fed7d = 0x34;
    *(uint8_t*)0x7fff001fed7c = 0x4f;
    *(uint8_t*)0x7fff001fed7b = 0xa0;
    *(uint8_t*)0x7fff001fed7a = 0xd7;
    *(uint8_t*)0x7fff001fed79 = 0xf6;
    *(uint64_t*)0x7fff001fed78 = v5140;

    // 0x141053ae2: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xd1;
    *(uint8_t*)0x7fff001fed86 = 0xc;
    *(uint8_t*)0x7fff001fed85 = 0xc1;
    *(uint8_t*)0x7fff001fed84 = 0x39;
    *(uint8_t*)0x7fff001fed83 = 0x51;
    *(uint8_t*)0x7fff001fed82 = 0xe2;
    *(uint8_t*)0x7fff001fed81 = 0xff;
    *(uint64_t*)0x7fff001fed80 = v5220;

    // 0x141053b28: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xd9;
    *(uint8_t*)0x7fff001fed8e = 0xc7;
    *(uint8_t*)0x7fff001fed8d = 0x7e;
    *(uint8_t*)0x7fff001fed8c = 0x7e;
    *(uint8_t*)0x7fff001fed8b = 0x89;
    *(uint8_t*)0x7fff001fed8a = 0x83;
    *(uint8_t*)0x7fff001fed89 = 0x75;
    *(uint64_t*)0x7fff001fed88 = v5300;

    // 0x141053b40: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5330;

    // 0x141053b6b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5382;

    // 0x141053cbf: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5784;

    // 0x141053d01: mov qword ptr [r8 + rcx], r9
    *(uint8_t*)0x7fff001ff00f = t393;
    *(uint8_t*)0x7fff001ff00e = t394;
    *(uint8_t*)0x7fff001ff00d = t395;
    *(uint8_t*)0x7fff001ff00c = t396;
    *(uint8_t*)0x7fff001ff00b = t397;
    *(uint8_t*)0x7fff001ff00a = t398;
    *(uint8_t*)0x7fff001ff009 = t399;
    *(uint64_t*)0x7fff001ff008 = v4660;

    // 0x141053d05: and ebx, edi
    *(bytes<0>*)<sym> = t400;

    // 0x141053d14: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = t401;
    *(uint8_t*)0x7fff001fee16 = t402;
    *(uint8_t*)0x7fff001fee15 = t403;
    *(uint8_t*)0x7fff001fee14 = t404;
    *(uint8_t*)0x7fff001fee13 = t405;
    *(uint8_t*)0x7fff001fee12 = t406;
    *(uint8_t*)0x7fff001fee11 = t407;
    *(uint64_t*)0x7fff001fee10 = v5895;

    // 0x141053e19: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t408;
    *(uint8_t*)0x7fff001fede6 = t409;
    *(uint8_t*)0x7fff001fede5 = t410;
    *(uint8_t*)0x7fff001fede4 = t411;
    *(uint8_t*)0x7fff001fede3 = t412;
    *(uint8_t*)0x7fff001fede2 = t413;
    *(uint8_t*)0x7fff001fede1 = t414;
    *(uint64_t*)0x7fff001fede0 = v5875;

    // 0x141053e3f: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6248;

    // 0x141053e52: and ecx, ebx
    *(bytes<0>*)<sym> = t415;

    // 0x141053e57: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t416;
    *(uint8_t*)0x7fff001fee26 = t417;
    *(uint8_t*)0x7fff001fee25 = t418;
    *(uint8_t*)0x7fff001fee24 = t419;
    *(uint8_t*)0x7fff001fee23 = t420;
    *(uint8_t*)0x7fff001fee22 = t421;
    *(uint8_t*)0x7fff001fee21 = t422;
    *(uint64_t*)0x7fff001fee20 = v6277;

    // 0x141053ec1: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t423;
    *(uint8_t*)0x7fff001fedde = t424;
    *(uint8_t*)0x7fff001feddd = t425;
    *(uint8_t*)0x7fff001feddc = t426;
    *(uint8_t*)0x7fff001feddb = t427;
    *(uint8_t*)0x7fff001fedda = t428;
    *(uint8_t*)0x7fff001fedd9 = t429;
    *(uint64_t*)0x7fff001fedd8 = v6427;

    // 0x141053f33: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t430;
    *(uint8_t*)0x7fff001fee06 = t431;
    *(uint8_t*)0x7fff001fee05 = t432;
    *(uint8_t*)0x7fff001fee04 = t433;
    *(uint8_t*)0x7fff001fee03 = t434;
    *(uint8_t*)0x7fff001fee02 = t435;
    *(uint8_t*)0x7fff001fee01 = t436;
    *(uint64_t*)0x7fff001fee00 = v6469;

    // 0x141053f77: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t437;
    *(uint8_t*)0x7fff001fee46 = t438;
    *(uint8_t*)0x7fff001fee45 = t439;
    *(uint8_t*)0x7fff001fee44 = t440;
    *(uint8_t*)0x7fff001fee43 = t441;
    *(uint8_t*)0x7fff001fee42 = t442;
    *(uint8_t*)0x7fff001fee41 = t443;
    *(uint64_t*)0x7fff001fee40 = v6435;

    // 0x141053f7b: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t444;
    *(uint8_t*)0x7fff001fee4e = t445;
    *(uint8_t*)0x7fff001fee4d = t446;
    *(uint8_t*)0x7fff001fee4c = t447;
    *(uint8_t*)0x7fff001fee4b = t448;
    *(uint8_t*)0x7fff001fee4a = t449;
    *(uint8_t*)0x7fff001fee49 = t450;
    *(uint64_t*)0x7fff001fee48 = v6633;

    // 0x141053fa8: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t451;
    *(uint8_t*)0x7fff001fee76 = t452;
    *(uint8_t*)0x7fff001fee75 = t453;
    *(uint8_t*)0x7fff001fee74 = t454;
    *(uint8_t*)0x7fff001fee73 = t455;
    *(uint8_t*)0x7fff001fee72 = t456;
    *(uint8_t*)0x7fff001fee71 = t457;
    *(uint64_t*)0x7fff001fee70 = v6711;

    // 0x141053fc5: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t458;
    *(uint8_t*)0x7fff001fef2e = t459;
    *(uint8_t*)0x7fff001fef2d = t460;
    *(uint8_t*)0x7fff001fef2c = t461;
    *(uint8_t*)0x7fff001fef2b = t462;
    *(uint8_t*)0x7fff001fef2a = t463;
    *(uint8_t*)0x7fff001fef29 = t464;
    *(uint64_t*)0x7fff001fef28 = v6746;

    // 0x14105406c: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t465;
    *(uint8_t*)0x7fff001fef36 = t466;
    *(uint8_t*)0x7fff001fef35 = t467;
    *(uint8_t*)0x7fff001fef34 = t468;
    *(uint8_t*)0x7fff001fef33 = t469;
    *(uint8_t*)0x7fff001fef32 = t470;
    *(uint8_t*)0x7fff001fef31 = t471;
    *(uint64_t*)0x7fff001fef30 = v6935;

    // 0x1410540ac: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t472;
    *(uint8_t*)0x7fff001fefb6 = t473;
    *(uint8_t*)0x7fff001fefb5 = t474;
    *(uint8_t*)0x7fff001fefb4 = t475;
    *(uint8_t*)0x7fff001fefb3 = t476;
    *(uint8_t*)0x7fff001fefb2 = t477;
    *(uint8_t*)0x7fff001fefb1 = t478;
    *(uint64_t*)0x7fff001fefb0 = v7008;

    // 0x1410540f5: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t479;
    *(uint8_t*)0x7fff001fefde = t480;
    *(uint8_t*)0x7fff001fefdd = t481;
    *(uint8_t*)0x7fff001fefdc = t482;
    *(uint8_t*)0x7fff001fefdb = t483;
    *(uint8_t*)0x7fff001fefda = t484;
    *(uint8_t*)0x7fff001fefd9 = t485;
    *(uint64_t*)0x7fff001fefd8 = v7085;

    // 0x1403fe640: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xe6;
    *(uint64_t*)0x7fff001fee38 = 0x1403fe645;

    // 0x1403fe64d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xe6;
    *(uint64_t*)0x7fff001feff8 = 0x1403fe651;

    // 0xeb4b40642f325fd7: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t486;
    *(uint8_t*)0xeb4b40642f325fd7 = t486;

    // 0xeb4b40642f325fd9: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t487;
    *(uint8_t*)0xeb4b40642f325fd7 = t487;

    // 0xeb4b40642f325fdb: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t488;
    *(uint8_t*)0xeb4b40642f325fd7 = t488;

    // 0xeb4b40642f325fdd: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t489;
    *(uint8_t*)0xeb4b40642f325fd7 = t489;

    // 0xeb4b40642f325fdf: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t490;
    *(uint8_t*)0xeb4b40642f325fd7 = t490;

    // 0xeb4b40642f325fe1: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t491;
    *(uint8_t*)0xeb4b40642f325fd7 = t491;

    // 0xeb4b40642f325fe3: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t492;
    *(uint8_t*)0xeb4b40642f325fd7 = t492;

    // 0xeb4b40642f325fe5: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t493;
    *(uint8_t*)0xeb4b40642f325fd7 = t493;

    // 0xeb4b40642f325fe7: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t494;
    *(uint8_t*)0xeb4b40642f325fd7 = t494;

    // 0xeb4b40642f325fe9: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t495;
    *(uint8_t*)0xeb4b40642f325fd7 = t495;

    // 0xeb4b40642f325feb: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t496;
    *(uint8_t*)0xeb4b40642f325fd7 = t496;

    // 0xeb4b40642f325fed: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t497;
    *(uint8_t*)0xeb4b40642f325fd7 = t497;

    // 0xeb4b40642f325fef: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t498;
    *(uint8_t*)0xeb4b40642f325fd7 = t498;

    // 0xeb4b40642f325ff1: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t499;
    *(uint8_t*)0xeb4b40642f325fd7 = t499;

    // 0xeb4b40642f325ff3: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t500;
    *(uint8_t*)0xeb4b40642f325fd7 = t500;

    // 0xeb4b40642f325ff5: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t501;
    *(uint8_t*)0xeb4b40642f325fd7 = t501;

    // 0xeb4b40642f325ff7: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t502;
    *(uint8_t*)0xeb4b40642f325fd7 = t502;

    // 0xeb4b40642f325ff9: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t503;
    *(uint8_t*)0xeb4b40642f325fd7 = t503;

    // 0xeb4b40642f325ffb: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t504;
    *(uint8_t*)0xeb4b40642f325fd7 = t504;

    // 0xeb4b40642f325ffd: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t505;
    *(uint8_t*)0xeb4b40642f325fd7 = t505;

    // 0xeb4b40642f325fff: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t506;
    *(uint8_t*)0xeb4b40642f325fd7 = t506;

    // 0xeb4b40642f326001: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t507;
    *(uint8_t*)0xeb4b40642f325fd7 = t507;

    // 0xeb4b40642f326003: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t508;
    *(uint8_t*)0xeb4b40642f325fd7 = t508;

    // 0xeb4b40642f326005: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t509;
    *(uint8_t*)0xeb4b40642f325fd7 = t509;

    // 0xeb4b40642f326007: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t510;
    *(uint8_t*)0xeb4b40642f325fd7 = t510;

    // 0xeb4b40642f326009: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t511;
    *(uint8_t*)0xeb4b40642f325fd7 = t511;

    // 0xeb4b40642f32600b: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t512;
    *(uint8_t*)0xeb4b40642f325fd7 = t512;

    // 0xeb4b40642f32600d: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t513;
    *(uint8_t*)0xeb4b40642f325fd7 = t513;

    // 0xeb4b40642f32600f: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t514;
    *(uint8_t*)0xeb4b40642f325fd7 = t514;

    // 0xeb4b40642f326011: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t515;
    *(uint8_t*)0xeb4b40642f325fd7 = t515;

    // 0xeb4b40642f326013: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t516;
    *(uint8_t*)0xeb4b40642f325fd7 = t516;

    // 0xeb4b40642f326015: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t517;
    *(uint8_t*)0xeb4b40642f325fd7 = t517;

    // 0xeb4b40642f326017: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t518;
    *(uint8_t*)0xeb4b40642f325fd7 = t518;

    // 0xeb4b40642f326019: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t519;
    *(uint8_t*)0xeb4b40642f325fd7 = t519;

    // 0xeb4b40642f32601b: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t520;
    *(uint8_t*)0xeb4b40642f325fd7 = t520;

    // 0xeb4b40642f32601d: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t521;
    *(uint8_t*)0xeb4b40642f325fd7 = t521;

    // 0xeb4b40642f32601f: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t522;
    *(uint8_t*)0xeb4b40642f325fd7 = t522;

    // 0xeb4b40642f326021: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t523;
    *(uint8_t*)0xeb4b40642f325fd7 = t523;

    // 0xeb4b40642f326023: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t524;
    *(uint8_t*)0xeb4b40642f325fd7 = t524;

    // 0xeb4b40642f326025: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t525;
    *(uint8_t*)0xeb4b40642f325fd7 = t525;

    // 0xeb4b40642f326027: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t526;
    *(uint8_t*)0xeb4b40642f325fd7 = t526;

    // 0xeb4b40642f326029: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t527;
    *(uint8_t*)0xeb4b40642f325fd7 = t527;

    // 0xeb4b40642f32602b: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t528;
    *(uint8_t*)0xeb4b40642f325fd7 = t528;
```
