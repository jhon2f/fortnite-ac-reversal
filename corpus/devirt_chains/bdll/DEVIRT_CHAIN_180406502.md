# Devirtualized pseudocode — chain bdll_180406502

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180406502` |
| seed | `0xc71c67e9e39ada1a` |
| insns_emulated | `1118` |
| expected_insns | `1026` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 997 |
| raw mem_writes | 1227 |
| stmts after lifting | 2224 |
| constant-only writes before fold | 1232 |
| constant-only writes after fold  | 1232 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 620 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x11af6ac2e7a29d5c
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2855 - v2853)
    t2 = (v2920 + v2901)
    t3 = (v2980 + v2961)
    t4 = (v3001 + v2961)
    t5 = (v3878 - v3880)
    t6 = (v4428 - v4435)
    t7 = (v4445 + v4437)
    t8 = (v4455 + v4435)
    t9 = (v4469 - v4459)
   t10 = (v4484 + v4476)
   t11 = (v4513 - v4459)
   t12 = (v4459 + v4494)
   t13 = (v4520 - v4494)
   t14 = (v4544 + v4536)
   t15 = (v4554 + v4528)
   t16 = (v3126 - v3880)
   t17 = (v4602 + v4592)
   t18 = (v4617 + v4609)
   t19 = (v3880 + v4635)
   t20 = (v4592 - v4635)
   t21 = (v4666 + v4647)
   t22 = (v4684 + v4647)
   t23 = (v4639 + v4699)
   t24 = (v4691 - v4699)
   t25 = (v4730 + v4722)
   t26 = (v4744 ^ v4740)
   t27 = (v4746 * v4740)
   t28 = (v4757 >> 0x3c)
   t29 = (v4766 >> 0x20)
   t30 = (v4768 >> (zext<64>(extract<7:0>(v4759)) & 0x3f))
   t31 = (v4775 ^ v4753)
   t32 = (v4791 ^ v4789)
   t33 = (v4793 * v4789)
   t34 = (v4804 >> 0x3c)
   t35 = (v4813 >> 0x20)
   t36 = (v4815 >> (zext<64>(extract<7:0>(v4806)) & 0x3f))
   t37 = (v4782 * v4740)
   t38 = (v4822 ^ v4800)
   t39 = (v4833 * v4789)
   t40 = (v4840 ^ v4829)
   t41 = (v4853 ^ v4851)
   t42 = (v4857 * v4851)
   t43 = (v4868 >> 0x3c)
   t44 = (v4877 >> 0x20)
   t45 = (v4879 >> (zext<64>(extract<7:0>(v4870)) & 0x3f))
   t46 = (v4893 + v4844)
   t47 = (v4886 ^ v4864)
   t48 = (v4903 * v4851)
   t49 = (v4910 ^ v4829)
   t50 = (v4921 ^ v4914)
   t51 = (v4932 ^ v4930)
   t52 = (v4934 * v4930)
   t53 = (v4945 >> 0x3c)
   t54 = (v4954 >> 0x20)
   t55 = (v4956 >> (zext<64>(extract<7:0>(v4947)) & 0x3f))
   t56 = (v4963 ^ v4941)
   t57 = (v4970 * v4930)
   t58 = (v4977 ^ v4829)
   t59 = (v4988 ^ v4981)
   t60 = (v4990 | v4923)
   t61 = concat(0x0, ((v5024 == 1) ? 0x1 : 0x0))
   t62 = (v5030 ^ v5028)
   t63 = (v5032 * v5028)
   t64 = (v5043 >> 0x3c)
   t65 = (v5052 >> 0x20)
   t66 = (v5054 >> (zext<64>(extract<7:0>(v5045)) & 0x3f))
   t67 = (v5061 ^ v5039)
   t68 = (v5068 * v5028)
   t69 = (v5075 ^ v4829)
   t70 = concat(0x0, ((v5094 == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v5100)
   t72 = (v4895 * v5101)
   t73 = (v5328 - v5304)
   t74 = (v5338 + v5304)
   t75 = (v5532 - v5524)
   t76 = (v5542 + v5534)
   t77 = (v5762 - v5556)
   t78 = (v5957 - v5556)
   t79 = (v5964 - v5789)
   t80 = (v6035 + v5972)
   t81 = (v6205 + v5556)
   t82 = (v6215 - v6207)
   t83 = concat(extract<63:8>(v5980), 0x0)
   t84 = (v6350 + v6348)
   t85 = (v6352 * v5101)
   t86 = (v6377 - v6360)
   t87 = (v6410 ^ v6418)
   t88 = (v6438 + v6348)
   t89 = (v6440 + v6375)
   t90 = (v6527 - v5556)
   t91 = (v6545 - v5789)
   t92 = (v6561 - v6238)
   t93 = (v6577 + v6569)
   t94 = (v6207 + v3022)
   t95 = (v6587 + v6238)
   t96 = (v6603 + v6595)
   t97 = (v6649 * v6651)
   t98 = (v6657 + v6653)
   t99 = (v6653 - v6669)
  t100 = (v6692 + v6684)
  t101 = (v6727 + v6719)
  t102 = (v6719 - v6739)
  t103 = (v6773 + v6754)
  t104 = (v6820 - v6822)
  t105 = (v6832 | v6667)
  t106 = (v6834 | v6225)
  t107 = (v6848 | v6800)
  t108 = (v6824 * v6862)
  t109 = (v6869 + v6822)
  t110 = (v6892 + v6894)
  t111 = (v6910 - v6912)
  t112 = (v6914 - v6906)
  t113 = (v6922 + v6894)
  t114 = (v6896 - v6906)
  t115 = (v6912 + v6948)
  t116 = (v6975 + v6906)
  t117 = (v7025 + v7023)
  t118 = (v7027 * v6651)
  t119 = (v7033 - v6822)
  t120 = (v7035 * v6651)
  t121 = (v7069 * v6651)
  t122 = (v7077 - v7079)
  t123 = (v7075 * v7081)
  t124 = (v7079 + v7089)
  t125 = (v7112 - v7093)
  t126 = (v7089 + v7122)
  t127 = (v7081 - v7137)
  t128 = (v7260 - v7093)
  t129 = (v7262 - v7122)
  t130 = (v7007 - v7312)
  t131 = (v7015 + v7312)
  t132 = (v7375 - v7029)
  t133 = (v7377 + v7385)
  t134 = (v7401 - v7029)
  t135 = (v7403 - v7397)
  t136 = (v7387 - v7397)
  t137 = (v7029 + v7367)
  t138 = (v7427 + v7397)
  t139 = (v7411 + v7385)
  t140 = (v7465 - v7481)
  t141 = (v7473 + v7481)
  t142 = (v7528 - v7530)
  t143 = (v7530 + v7540)
  t144 = (v7532 - v7540)
  t145 = (v7558 - v7566)
  t146 = (v7542 + v7568)
  t147 = (v7592 - v7568)
  t148 = (v7584 + v7602)
  t149 = (v7594 - v7602)
  t150 = (v7645 - v7647)
  t151 = (v7649 - v7657)
  t152 = (v7647 + v7657)
  t153 = (v7681 - v7657)
  t154 = (v7673 + v7669)
  t155 = (v7683 - v7669)
  t156 = (v7659 - v7669)
  t157 = (v7733 + v7729)
  t158 = (v7741 - v7729)
  t159 = (v7788 + v7790)
  t160 = (v7792 + v2961)
  t161 = (v7800 * v6862)
  t162 = (v7808 + v7367)
  t163 = (v7831 * v6862)
  t164 = (v7833 + v6948)
  t165 = (v8030 + v8022)
  t166 = (v8022 - v8040)
  t167 = (v8054 + v8052)
  t168 = (v7071 + v3048)
  t169 = (v8068 + v6669)
  t170 = (v8084 + v6739)
  t171 = (v8100 + v8040)
  t172 = (v8124 + v8116)
  t173 = (v8126 + v6628)
  t174 = (v8288 * v8286)
  t175 = (v8294 >> 0x20)
  t176 = (v8303 >> 0x3c)
  t177 = (v8296 >> (zext<64>(extract<7:0>(v8305)) & 0x3f))
  t178 = (v8312 ^ v8290)
  t179 = (v8319 * v8286)
  t180 = (v8326 ^ v8284)
  t181 = (v8337 * v8330)
  t182 = (v8343 ^ v8339)
  t183 = (v8330 * v8360)
  t184 = (v8366 ^ v8362)
  t185 = (v8385 * v8282)
  t186 = extract<127:64>((zext<?>(v8385) * zext<?>(v8282)))
  t187 = extract<63:0>(bvudiv(concat(v8388, v8387), zext<?>(v8174)))
  t188 = extract<63:0>(bvurem(concat(v8388, v8387), zext<?>(v8174)))
  t189 = extract<63:56>(v2059)
  t190 = extract<55:48>(v2059)
  t191 = extract<47:40>(v2059)
  t192 = extract<39:32>(v2059)
  t193 = extract<31:24>(v2059)
  t194 = extract<23:16>(v2059)
  t195 = extract<15:8>(v2059)
  t196 = extract<63:56>(v2050)
  t197 = extract<55:48>(v2050)
  t198 = extract<47:40>(v2050)
  t199 = extract<39:32>(v2050)
  t200 = extract<31:24>(v2050)
  t201 = extract<23:16>(v2050)
  t202 = extract<15:8>(v2050)
  t203 = extract<63:56>(v2056)
  t204 = extract<55:48>(v2056)
  t205 = extract<47:40>(v2056)
  t206 = extract<39:32>(v2056)
  t207 = extract<31:24>(v2056)
  t208 = extract<23:16>(v2056)
  t209 = extract<15:8>(v2056)
  t210 = extract<63:56>(v2048)
  t211 = extract<55:48>(v2048)
  t212 = extract<47:40>(v2048)
  t213 = extract<39:32>(v2048)
  t214 = extract<31:24>(v2048)
  t215 = extract<23:16>(v2048)
  t216 = extract<15:8>(v2048)
  t217 = extract<63:56>(v2049)
  t218 = extract<55:48>(v2049)
  t219 = extract<47:40>(v2049)
  t220 = extract<39:32>(v2049)
  t221 = extract<31:24>(v2049)
  t222 = extract<23:16>(v2049)
  t223 = extract<15:8>(v2049)
  t224 = extract<63:56>(v2055)
  t225 = extract<55:48>(v2055)
  t226 = extract<47:40>(v2055)
  t227 = extract<39:32>(v2055)
  t228 = extract<31:24>(v2055)
  t229 = extract<23:16>(v2055)
  t230 = extract<15:8>(v2055)
  t231 = extract<63:56>(v2054)
  t232 = extract<55:48>(v2054)
  t233 = extract<47:40>(v2054)
  t234 = extract<39:32>(v2054)
  t235 = extract<31:24>(v2054)
  t236 = extract<23:16>(v2054)
  t237 = extract<15:8>(v2054)
  t238 = extract<63:56>(v2051)
  t239 = extract<55:48>(v2051)
  t240 = extract<47:40>(v2051)
  t241 = extract<39:32>(v2051)
  t242 = extract<31:24>(v2051)
  t243 = extract<23:16>(v2051)
  t244 = extract<15:8>(v2051)
  t245 = extract<63:56>(v2247)
  t246 = extract<55:48>(v2247)
  t247 = extract<47:40>(v2247)
  t248 = extract<39:32>(v2247)
  t249 = extract<31:24>(v2247)
  t250 = extract<23:16>(v2247)
  t251 = extract<15:8>(v2247)
  t252 = extract<63:56>(v2058)
  t253 = extract<55:48>(v2058)
  t254 = extract<47:40>(v2058)
  t255 = extract<39:32>(v2058)
  t256 = extract<31:24>(v2058)
  t257 = extract<23:16>(v2058)
  t258 = extract<15:8>(v2058)
  t259 = extract<63:56>(v2053)
  t260 = extract<55:48>(v2053)
  t261 = extract<47:40>(v2053)
  t262 = extract<39:32>(v2053)
  t263 = extract<31:24>(v2053)
  t264 = extract<23:16>(v2053)
  t265 = extract<15:8>(v2053)
  t266 = extract<63:56>(v2057)
  t267 = extract<55:48>(v2057)
  t268 = extract<47:40>(v2057)
  t269 = extract<39:32>(v2057)
  t270 = extract<31:24>(v2057)
  t271 = extract<23:16>(v2057)
  t272 = extract<15:8>(v2057)
  t273 = extract<63:56>(v2805)
  t274 = extract<55:48>(v2805)
  t275 = extract<47:40>(v2805)
  t276 = extract<39:32>(v2805)
  t277 = extract<31:24>(v2805)
  t278 = extract<23:16>(v2805)
  t279 = extract<15:8>(v2805)
  t280 = extract<63:56>(v2922)
  t281 = extract<55:48>(v2922)
  t282 = extract<47:40>(v2922)
  t283 = extract<39:32>(v2922)
  t284 = extract<31:24>(v2922)
  t285 = extract<23:16>(v2922)
  t286 = extract<15:8>(v2922)
  t287 = extract<63:56>(v2982)
  t288 = extract<55:48>(v2982)
  t289 = extract<47:40>(v2982)
  t290 = extract<39:32>(v2982)
  t291 = extract<31:24>(v2982)
  t292 = extract<23:16>(v2982)
  t293 = extract<15:8>(v2982)
  t294 = extract<63:56>(v3003)
  t295 = extract<55:48>(v3003)
  t296 = extract<47:40>(v3003)
  t297 = extract<39:32>(v3003)
  t298 = extract<31:24>(v3003)
  t299 = extract<23:16>(v3003)
  t300 = extract<15:8>(v3003)
  t301 = extract<63:56>(v3035)
  t302 = extract<55:48>(v3035)
  t303 = extract<47:40>(v3035)
  t304 = extract<39:32>(v3035)
  t305 = extract<31:24>(v3035)
  t306 = extract<23:16>(v3035)
  t307 = extract<15:8>(v3035)
  t308 = extract<63:56>(v3061)
  t309 = extract<55:48>(v3061)
  t310 = extract<47:40>(v3061)
  t311 = extract<39:32>(v3061)
  t312 = extract<31:24>(v3061)
  t313 = extract<23:16>(v3061)
  t314 = extract<15:8>(v3061)
  t315 = extract<63:56>(v3074)
  t316 = extract<55:48>(v3074)
  t317 = extract<47:40>(v3074)
  t318 = extract<39:32>(v3074)
  t319 = extract<31:24>(v3074)
  t320 = extract<23:16>(v3074)
  t321 = extract<15:8>(v3074)
  t322 = extract<63:56>(v3087)
  t323 = extract<55:48>(v3087)
  t324 = extract<47:40>(v3087)
  t325 = extract<39:32>(v3087)
  t326 = extract<31:24>(v3087)
  t327 = extract<23:16>(v3087)
  t328 = extract<15:8>(v3087)
  t329 = extract<63:56>(v3100)
  t330 = extract<55:48>(v3100)
  t331 = extract<47:40>(v3100)
  t332 = extract<39:32>(v3100)
  t333 = extract<31:24>(v3100)
  t334 = extract<23:16>(v3100)
  t335 = extract<15:8>(v3100)
  t336 = extract<63:56>(v4571)
  t337 = extract<55:48>(v4571)
  t338 = extract<47:40>(v4571)
  t339 = extract<39:32>(v4571)
  t340 = extract<31:24>(v4571)
  t341 = extract<23:16>(v4571)
  t342 = extract<15:8>(v4571)
  t343 = extract<63:56>(v4703)
  t344 = extract<55:48>(v4703)
  t345 = extract<47:40>(v4703)
  t346 = extract<39:32>(v4703)
  t347 = extract<31:24>(v4703)
  t348 = extract<23:16>(v4703)
  t349 = extract<15:8>(v4703)
  t350 = extract<63:56>(v4997)
  t351 = extract<55:48>(v4997)
  t352 = extract<47:40>(v4997)
  t353 = extract<39:32>(v4997)
  t354 = extract<31:24>(v4997)
  t355 = extract<23:16>(v4997)
  t356 = extract<15:8>(v4997)
  t357 = (v5079 - v5086)
  t358 = (extract<31:0>(v5098) & extract<31:0>(v5026))
  t359 = extract<63:56>(v5101)
  t360 = extract<55:48>(v5101)
  t361 = extract<47:40>(v5101)
  t362 = extract<39:32>(v5101)
  t363 = extract<31:24>(v5100)
  t364 = extract<23:16>(v5100)
  t365 = extract<15:8>(v5100)
  t366 = extract<63:56>(v5789)
  t367 = extract<55:48>(v5789)
  t368 = extract<47:40>(v5789)
  t369 = extract<39:32>(v5789)
  t370 = extract<31:24>(v5789)
  t371 = extract<23:16>(v5789)
  t372 = extract<15:8>(v5789)
  t373 = extract<63:56>(v6360)
  t374 = extract<55:48>(v6360)
  t375 = extract<47:40>(v6360)
  t376 = extract<39:32>(v6360)
  t377 = extract<31:24>(v6360)
  t378 = extract<23:16>(v6360)
  t379 = extract<15:8>(v6360)
  t380 = extract<63:56>(v6420)
  t381 = extract<55:48>(v6420)
  t382 = extract<47:40>(v6420)
  t383 = extract<39:32>(v6420)
  t384 = extract<31:24>(v6420)
  t385 = extract<23:16>(v6420)
  t386 = extract<15:8>(v6420)
  t387 = extract<63:56>(v6448)
  t388 = extract<55:48>(v6448)
  t389 = extract<47:40>(v6448)
  t390 = extract<39:32>(v6448)
  t391 = extract<31:24>(v6448)
  t392 = extract<23:16>(v6448)
  t393 = extract<15:8>(v6448)
  t394 = extract<63:56>(v6628)
  t395 = extract<55:48>(v6628)
  t396 = extract<47:40>(v6628)
  t397 = extract<39:32>(v6628)
  t398 = extract<31:24>(v6628)
  t399 = extract<23:16>(v6628)
  t400 = extract<15:8>(v6628)
  t401 = extract<63:56>(v6669)
  t402 = extract<55:48>(v6669)
  t403 = extract<47:40>(v6669)
  t404 = extract<39:32>(v6669)
  t405 = extract<31:24>(v6669)
  t406 = extract<23:16>(v6669)
  t407 = extract<15:8>(v6669)
  t408 = extract<63:56>(v6739)
  t409 = extract<55:48>(v6739)
  t410 = extract<47:40>(v6739)
  t411 = extract<39:32>(v6739)
  t412 = extract<31:24>(v6739)
  t413 = extract<23:16>(v6739)
  t414 = extract<15:8>(v6739)
  t415 = extract<63:56>(v6754)
  t416 = extract<55:48>(v6754)
  t417 = extract<47:40>(v6754)
  t418 = extract<39:32>(v6754)
  t419 = extract<31:24>(v6754)
  t420 = extract<23:16>(v6754)
  t421 = extract<15:8>(v6754)
  t422 = extract<63:56>(v6636)
  t423 = extract<55:48>(v6636)
  t424 = extract<47:40>(v6636)
  t425 = extract<39:32>(v6636)
  t426 = extract<31:24>(v6636)
  t427 = extract<23:16>(v6636)
  t428 = extract<15:8>(v6636)
  t429 = extract<63:56>(v6873)
  t430 = extract<55:48>(v6873)
  t431 = extract<47:40>(v6873)
  t432 = extract<39:32>(v6873)
  t433 = extract<31:24>(v6873)
  t434 = extract<23:16>(v6873)
  t435 = extract<15:8>(v6873)
  t436 = extract<63:56>(v7035)
  t437 = extract<55:48>(v7035)
  t438 = extract<47:40>(v7035)
  t439 = extract<39:32>(v7035)
  t440 = extract<31:24>(v7035)
  t441 = extract<23:16>(v7035)
  t442 = extract<15:8>(v7035)
  t443 = extract<63:56>(v7054)
  t444 = extract<55:48>(v7054)
  t445 = extract<47:40>(v7054)
  t446 = extract<39:32>(v7054)
  t447 = extract<31:24>(v7054)
  t448 = extract<23:16>(v7054)
  t449 = extract<15:8>(v7054)
  t450 = extract<63:56>(v7093)
  t451 = extract<55:48>(v7093)
  t452 = extract<47:40>(v7093)
  t453 = extract<39:32>(v7093)
  t454 = extract<31:24>(v7093)
  t455 = extract<23:16>(v7093)
  t456 = extract<15:8>(v7093)
  t457 = extract<63:56>(v7122)
  t458 = extract<55:48>(v7122)
  t459 = extract<47:40>(v7122)
  t460 = extract<39:32>(v7122)
  t461 = extract<31:24>(v7122)
  t462 = extract<23:16>(v7122)
  t463 = extract<15:8>(v7122)
  t464 = extract<63:56>(v7145)
  t465 = extract<55:48>(v7145)
  t466 = extract<47:40>(v7145)
  t467 = extract<39:32>(v7145)
  t468 = extract<31:24>(v7145)
  t469 = extract<23:16>(v7145)
  t470 = extract<15:8>(v7145)
  t471 = extract<63:56>(v7286)
  t472 = extract<55:48>(v7286)
  t473 = extract<47:40>(v7286)
  t474 = extract<39:32>(v7286)
  t475 = extract<31:24>(v7286)
  t476 = extract<23:16>(v7286)
  t477 = extract<15:8>(v7286)
  t478 = extract<63:56>(v7336)
  t479 = extract<55:48>(v7336)
  t480 = extract<47:40>(v7336)
  t481 = extract<39:32>(v7336)
  t482 = extract<31:24>(v7336)
  t483 = extract<23:16>(v7336)
  t484 = extract<15:8>(v7336)
  t485 = extract<63:56>(v7507)
  t486 = extract<55:48>(v7507)
  t487 = extract<47:40>(v7507)
  t488 = extract<39:32>(v7507)
  t489 = extract<31:24>(v7507)
  t490 = extract<23:16>(v7507)
  t491 = extract<15:8>(v7507)
  t492 = extract<63:56>(v7626)
  t493 = extract<55:48>(v7626)
  t494 = extract<47:40>(v7626)
  t495 = extract<39:32>(v7626)
  t496 = extract<31:24>(v7626)
  t497 = extract<23:16>(v7626)
  t498 = extract<15:8>(v7626)
  t499 = extract<63:56>(v7769)
  t500 = extract<55:48>(v7769)
  t501 = extract<47:40>(v7769)
  t502 = extract<39:32>(v7769)
  t503 = extract<31:24>(v7769)
  t504 = extract<23:16>(v7769)
  t505 = extract<15:8>(v7769)
  t506 = extract<63:56>(v7812)
  t507 = extract<55:48>(v7812)
  t508 = extract<47:40>(v7812)
  t509 = extract<39:32>(v7812)
  t510 = extract<31:24>(v7812)
  t511 = extract<23:16>(v7812)
  t512 = extract<15:8>(v7812)
  t513 = extract<63:56>(v7837)
  t514 = extract<55:48>(v7837)
  t515 = extract<47:40>(v7837)
  t516 = extract<39:32>(v7837)
  t517 = extract<31:24>(v7837)
  t518 = extract<23:16>(v7837)
  t519 = extract<15:8>(v7837)
  t520 = extract<63:56>(v8210)
  t521 = extract<55:48>(v8210)
  t522 = extract<47:40>(v8210)
  t523 = extract<39:32>(v8210)
  t524 = extract<31:24>(v8210)
  t525 = extract<23:16>(v8210)
  t526 = extract<15:8>(v8210)
  t527 = extract<63:56>(v8168)
  t528 = extract<55:48>(v8168)
  t529 = extract<47:40>(v8168)
  t530 = extract<39:32>(v8168)
  t531 = extract<31:24>(v8168)
  t532 = extract<23:16>(v8168)
  t533 = extract<15:8>(v8168)
  t534 = extract<63:56>(v8202)
  t535 = extract<55:48>(v8202)
  t536 = extract<47:40>(v8202)
  t537 = extract<39:32>(v8202)
  t538 = extract<31:24>(v8202)
  t539 = extract<23:16>(v8202)
  t540 = extract<15:8>(v8202)
  t541 = (v8196 & v8345)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18144db78: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1815d9467: mov rbp, rsp
    rbp = v2770;

    // 0x1815d9471: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x1815d947d: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1815d948c: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1815d94be: mov rax, rcx
    rax = v2805;

    // 0x1815d94c1: sub rax, r11
    rax = t1;

    // 0x1815d94c4: imul rax, rdx
    rax = v2857;

    // 0x1815d94c8: mov rcx, rsi
    rcx = v2792;

    // 0x1815d94e2: mov rdi, rcx
    rdi = v2871;

    // 0x1815d94ec: mov rsi, qword ptr [r12 + 0x38]
    rsi = v2050;

    // 0x1815d94f1: add rsi, rdi
    rsi = t2;

    // 0x1815d9516: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x1815d951b: add rsi, rcx
    rsi = t3;

    // 0x1815d9525: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x1815d952d: add rsi, rcx
    rsi = t4;

    // 0x1815d9537: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1815d9542: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1815d954b: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1815d9557: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1815d9566: mov r13, qword ptr [r12 + 0xa0]
    r13 = v2055;

    // 0x1815d9572: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1815d9581: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1815d958d: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1815d959c: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1815d95b3: mov r8, rax
    r8 = v3128;

    // 0x1815d95c5: mov r9, r8
    r9 = v3167;

    // 0x1815d95cc: or rsi, r9
    rsi = v3134;

    // 0x1815d95cf: mov r9, rax
    r9 = v3128;

    // 0x1815d95fe: add r8, r10
    r8 = v3247;

    // 0x1815d9601: imul r8, rdx
    r8 = v3255;

    // 0x1815d9625: mov r10, rax
    r10 = v3128;

    // 0x1815d9638: mov r11, r10
    r11 = v3329;

    // 0x1815d963f: or r9, r11
    r9 = v3296;

    // 0x1815d9642: mov r11, rax
    r11 = v3128;

    // 0x1815d9672: add r10, r9
    r10 = v3397;

    // 0x1815d9697: mov r11, rax
    r11 = v3128;

    // 0x1815d96a9: mov r15, r11
    r15 = v3487;

    // 0x1815d96b0: or rdi, r15
    rdi = v3443;

    // 0x1815d96b3: mov r15, rax
    r15 = v3128;

    // 0x1815d96e9: add r11, r12
    r11 = v3571;

    // 0x1815d96ec: lea rdi, [r8 + r10]
    rdi = v3267;

    // 0x1815d96f0: sub r11, r10
    r11 = v3586;

    // 0x1815d971d: imul rbx, rsi
    rbx = v3632;

    // 0x1815d9741: mov rax, qword ptr [rbp - 0xb8]
    rax = v3048;

    // 0x1815d975b: imul r15, r9
    r15 = v3671;

    // 0x1815d9766: mov r12, r9
    r12 = v3441;

    // 0x1815d978a: mov r11, r8
    r11 = v3738;

    // 0x1815d97c5: imul r8, rsi
    r8 = v3777;

    // 0x1815d97c9: mov rdi, r10
    rdi = v3804;

    // 0x1815d97cf: imul rdi, r9
    rdi = v3829;

    // 0x1815d97ed: mov rdi, r13
    rdi = v3074;

    // 0x1815d97f7: sub rdi, r13
    rdi = t5;

    // 0x1815d97fa: imul rdi, rdx
    rdi = v3882;

    // 0x1815d982c: imul rdi, rdx
    rdi = v3933;

    // 0x1815d9850: imul r10, rsi
    r10 = v3972;

    // 0x1815d987a: imul r11, r9
    r11 = v4011;

    // 0x1815d989b: mov r15, r10
    r15 = v4058;

    // 0x1815d98e4: mov r8, r15
    r8 = v4066;

    // 0x1815d98e7: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3113;

    // 0x1815d98ee: sub r8, r15
    r8 = v4139;

    // 0x1815d98f1: imul r8, rdx
    r8 = v4143;

    // 0x1815d98f5: sub r10, r15
    r10 = v4090;

    // 0x1815d98fb: sub r11, r15
    r11 = v4120;

    // 0x1815d9901: add r8, r15
    r8 = v4151;

    // 0x1815d9904: imul r10, rsi
    r10 = v4163;

    // 0x1815d990e: imul r11, r9
    r11 = v4207;

    // 0x1815d994a: mov r10, rax
    r10 = v3679;

    // 0x1815d994d: mov r9, qword ptr [rbp - 0x80]
    r9 = v2792;

    // 0x1815d996a: imul r8, rdx
    r8 = v4305;

    // 0x1815d9991: imul rbx, rsi
    rbx = v4335;

    // 0x1815d99b1: imul r10, r12
    r10 = v4382;

    // 0x1815d99c5: mov rax, qword ptr [rbp - 0x40]
    rax = v3100;

    // 0x1815d99c9: sub r10, rax
    r10 = t6;

    // 0x1815d99d6: add r8, r10
    r8 = t7;

    // 0x1815d99d9: imul r8, rdx
    r8 = v4447;

    // 0x1815d99dd: add r8, rax
    r8 = t8;

    // 0x1815d99ed: sub r10, r8
    r10 = t9;

    // 0x1815d99fa: add r11, r10
    r11 = t10;

    // 0x1815d99fd: imul r11, rsi
    r11 = v4486;

    // 0x1815d9a01: mov rax, rsi
    rax = v3292;

    // 0x1815d9a15: sub r10, r8
    r10 = t11;

    // 0x1815d9a18: add r8, r11
    r8 = t12;

    // 0x1815d9a1b: sub r10, r11
    r10 = t13;

    // 0x1815d9a28: add r11, r10
    r11 = t14;

    // 0x1815d9a2b: imul r11, r12
    r11 = v4546;

    // 0x1815d9a2f: mov rsi, r12
    rsi = v3723;

    // 0x1815d9a36: add r11, r8
    r11 = t15;

    // 0x1815d9a47: sub rcx, r13
    rcx = t16;

    // 0x1815d9a57: add rdi, rcx
    rdi = t17;

    // 0x1815d9a64: add r8, rdi
    r8 = t18;

    // 0x1815d9a67: mov rdi, rdx
    rdi = v2851;

    // 0x1815d9a6a: imul rdi, rcx
    rdi = v4592;

    // 0x1815d9a6e: mov r9, qword ptr [rdi + r13]
    r9 = v3870;

    // 0x1815d9a72: imul r8, rdx
    r8 = v4619;

    // 0x1815d9a76: add r13, r8
    r13 = t19;

    // 0x1815d9a79: sub rcx, r8
    rcx = t20;

    // 0x1815d9a96: add r8, rcx
    r8 = t21;

    // 0x1815d9aa6: add rdi, rcx
    rdi = t22;

    // 0x1815d9aa9: imul r8, rax
    r8 = v4674;

    // 0x1815d9aad: add r13, r8
    r13 = t23;

    // 0x1815d9ab4: sub rdi, r8
    rdi = t24;

    // 0x1815d9ac1: add rax, rdi
    rax = t25;

    // 0x1815d9ace: mov r15, qword ptr [rbp - 0x28]
    r15 = v3035;

    // 0x1815d9ad2: mov r10, r15
    r10 = v4742;

    // 0x1815d9ad5: xor r10, rdi
    r10 = t26;

    // 0x1815d9ad8: imul r10, rdi
    r10 = t27;

    // 0x1815d9adc: mov rcx, r10
    rcx = v4753;

    // 0x1815d9adf: shr rcx, 0x3c
    rcx = t28;

    // 0x1815d9ae3: mov r8, r10
    r8 = v4753;

    // 0x1815d9ae6: shr r8, 0x20
    r8 = t29;

    // 0x1815d9aea: shr r8, cl
    r8 = t30;

    // 0x1815d9aed: xor r8, r10
    r8 = t31;

    // 0x1815d9afa: mov rbx, r15
    rbx = v4742;

    // 0x1815d9afd: xor rbx, r11
    rbx = t32;

    // 0x1815d9b00: imul rbx, r11
    rbx = t33;

    // 0x1815d9b04: mov rcx, rbx
    rcx = v4800;

    // 0x1815d9b07: shr rcx, 0x3c
    rcx = t34;

    // 0x1815d9b0b: mov r10, rbx
    r10 = v4800;

    // 0x1815d9b0e: shr r10, 0x20
    r10 = t35;

    // 0x1815d9b12: shr r10, cl
    r10 = t36;

    // 0x1815d9b15: imul r8, rdi
    r8 = t37;

    // 0x1815d9b19: xor r10, rbx
    r10 = t38;

    // 0x1815d9b1c: imul r10, r11
    r10 = t39;

    // 0x1815d9b20: xor r10, r8
    r10 = t40;

    // 0x1815d9b2d: mov rbx, r15
    rbx = v4742;

    // 0x1815d9b30: mov r12, r15
    r12 = v4742;

    // 0x1815d9b33: xor rbx, r11
    rbx = t41;

    // 0x1815d9b36: imul rbx, r11
    rbx = t42;

    // 0x1815d9b3a: mov rcx, rbx
    rcx = v4864;

    // 0x1815d9b3d: shr rcx, 0x3c
    rcx = t43;

    // 0x1815d9b41: mov r15, rbx
    r15 = v4864;

    // 0x1815d9b44: shr r15, 0x20
    r15 = t44;

    // 0x1815d9b48: shr r15, cl
    r15 = t45;

    // 0x1815d9b55: add rdi, r10
    rdi = t46;

    // 0x1815d9b58: xor r15, rbx
    r15 = t47;

    // 0x1815d9b5b: imul r15, r11
    r15 = t48;

    // 0x1815d9b5f: xor r15, r8
    r15 = t49;

    // 0x1815d9b6c: xor r10, r15
    r10 = t50;

    // 0x1815d9b79: mov rbx, r12
    rbx = v4855;

    // 0x1815d9b7c: xor rbx, r11
    rbx = t51;

    // 0x1815d9b7f: imul rbx, r11
    rbx = t52;

    // 0x1815d9b83: mov rcx, rbx
    rcx = v4941;

    // 0x1815d9b86: shr rcx, 0x3c
    rcx = t53;

    // 0x1815d9b8a: mov r15, rbx
    r15 = v4941;

    // 0x1815d9b8d: shr r15, 0x20
    r15 = t54;

    // 0x1815d9b91: shr r15, cl
    r15 = t55;

    // 0x1815d9b94: xor r15, rbx
    r15 = t56;

    // 0x1815d9b97: imul r15, r11
    r15 = t57;

    // 0x1815d9b9b: xor r15, r8
    r15 = t58;

    // 0x1815d9ba8: xor rcx, r15
    rcx = t59;

    // 0x1815d9bab: imul rax, rsi
    rax = v4732;

    // 0x1815d9bb5: or rcx, r10
    rcx = t60;

    // 0x1815d9bb8: sete bl
    rbx = t61;

    // 0x1815d9bc5: mov r11, r12
    r11 = v4855;

    // 0x1815d9bc8: xor r11, r10
    r11 = t62;

    // 0x1815d9bcb: imul r11, r10
    r11 = t63;

    // 0x1815d9bcf: mov rcx, r11
    rcx = v5039;

    // 0x1815d9bd2: shr rcx, 0x3c
    rcx = t64;

    // 0x1815d9bd6: mov r15, r11
    r15 = v5039;

    // 0x1815d9bd9: shr r15, 0x20
    r15 = t65;

    // 0x1815d9bdd: shr r15, cl
    r15 = t66;

    // 0x1815d9be0: xor r15, r11
    r15 = t67;

    // 0x1815d9be3: imul r15, r10
    r15 = t68;

    // 0x1815d9be7: xor r15, r8
    r15 = t69;

    // 0x1815d9bfc: sete al
    rax = t70;

    // 0x1815d9bff: and eax, ebx
    rax = t71;

    // 0x1815d9c12: mov r11, r9
    r11 = v4633;

    // 0x1815d9c1c: mov rcx, r11
    rcx = v5130;

    // 0x1815d9c23: mov r8, r11
    r8 = v5130;

    // 0x1815d9c37: mov r15, r9
    r15 = v4633;

    // 0x1815d9c41: mov rcx, r15
    rcx = v5170;

    // 0x1815d9c48: mov r12, r15
    r12 = v5170;

    // 0x1815d9c7a: mov rbx, r9
    rbx = v4633;

    // 0x1815d9c84: mov rcx, rbx
    rcx = v5248;

    // 0x1815d9c8b: mov r15, rbx
    r15 = v5248;

    // 0x1815d9cac: imul rdi, rax
    rdi = t72;

    // 0x1815d9cc3: sub r10, rdi
    r10 = t73;

    // 0x1815d9cc6: imul r10, rax
    r10 = v5330;

    // 0x1815d9cda: mov r15, r9
    r15 = v4633;

    // 0x1815d9ce4: mov rcx, r15
    rcx = v5362;

    // 0x1815d9ceb: mov r12, r15
    r12 = v5362;

    // 0x1815d9d1d: mov rbx, r9
    rbx = v4633;

    // 0x1815d9d27: mov rcx, rbx
    rcx = v5446;

    // 0x1815d9d2e: mov r15, rbx
    r15 = v5446;

    // 0x1815d9d52: add r10, rdi
    r10 = t74;

    // 0x1815d9d55: mov rcx, r15
    rcx = v5506;

    // 0x1815d9d58: sub rcx, r10
    rcx = t75;

    // 0x1815d9d65: add r12, rcx
    r12 = t76;

    // 0x1815d9d6c: add r12, r10
    r12 = v5524;

    // 0x1815d9d79: mov rax, qword ptr [rbp - 0x10]
    rax = v3128;

    // 0x1815d9d7d: mov r11, rax
    r11 = v5566;

    // 0x1815d9d80: xor r11, r10
    r11 = v5564;

    // 0x1815d9d87: mov rcx, r11
    rcx = v5577;

    // 0x1815d9d8e: mov r8, r11
    r8 = v5577;

    // 0x1815d9d95: shr r8, cl
    r8 = v5592;

    // 0x1815d9da2: mov r15, rax
    r15 = v5566;

    // 0x1815d9da5: xor r15, rbx
    r15 = v5606;

    // 0x1815d9dac: mov rcx, r15
    rcx = v5617;

    // 0x1815d9db3: mov rdx, r15
    rdx = v5617;

    // 0x1815d9de5: mov r11, rax
    r11 = v5566;

    // 0x1815d9de8: xor r11, r8
    r11 = v5684;

    // 0x1815d9def: mov rcx, r11
    rcx = v5695;

    // 0x1815d9df6: mov rbx, r11
    rbx = v5695;

    // 0x1815d9e17: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3292;

    // 0x1815d9e2a: sub r11, r12
    r11 = t77;

    // 0x1815d9e38: imul r11, r8
    r11 = v5764;

    // 0x1815d9e3c: mov r15, r11
    r15 = v5785;

    // 0x1815d9e4f: mov r10, rax
    r10 = v5566;

    // 0x1815d9e52: xor r10, r8
    r10 = v5800;

    // 0x1815d9e59: mov rcx, r10
    rcx = v5811;

    // 0x1815d9e60: mov r11, r10
    r11 = v5811;

    // 0x1815d9e8a: mov rdi, rsi
    rdi = v5882;

    // 0x1815d9e97: xor rax, r8
    rax = v5886;

    // 0x1815d9e9e: mov rcx, rax
    rcx = v5895;

    // 0x1815d9ea5: mov rsi, rax
    rsi = v5895;

    // 0x1815d9eb4: mov rbx, rdi
    rbx = v5926;

    // 0x1815d9ec5: sub rsi, r12
    rsi = t78;

    // 0x1815d9ec8: sub rsi, r15
    rsi = t79;

    // 0x1815d9ecb: mov rdi, r15
    rdi = v5789;

    // 0x1815d9edc: mov r15, r9
    r15 = v4633;

    // 0x1815d9edf: mov r10, r9
    r10 = v4633;

    // 0x1815d9ee9: mov rcx, r10
    rcx = v6006;

    // 0x1815d9ef0: mov r8, r10
    r8 = v6006;

    // 0x1815d9f04: add r13, rsi
    r13 = t80;

    // 0x1815d9f18: mov r10, r9
    r10 = v4633;

    // 0x1815d9f22: mov rcx, r10
    rcx = v6067;

    // 0x1815d9f29: mov rdx, r10
    rdx = v6067;

    // 0x1815d9f54: mov r8, r9
    r8 = v4633;

    // 0x1815d9f5e: mov rcx, r8
    rcx = v6134;

    // 0x1815d9f65: mov r11, r8
    r11 = v6134;

    // 0x1815d9f8a: mov rax, qword ptr [rbp - 0x60]
    rax = v3723;

    // 0x1815d9f93: lea r8, [rdi + r13]
    r8 = v5980;

    // 0x1815d9f97: add r8, r12
    r8 = t81;

    // 0x1815d9fa4: sub rsi, r8
    rsi = t82;

    // 0x1815d9faf: imul rsi, r9
    rsi = v6217;

    // 0x1815d9fb6: sete dil
    rdi = t83;

    // 0x1815d9fc4: mov r11, r15
    r11 = v5995;

    // 0x1815d9fd5: mov rcx, r11
    rcx = v6273;

    // 0x1815d9fdc: mov rbx, r11
    rbx = v6273;

    // 0x1815d9fe6: and dil, al
    rdi = t83;

    // 0x1815da005: mov r10, rax
    r10 = v6344;

    // 0x1815da012: mov rax, qword ptr [rbp - 0x30]
    rax = v2922;

    // 0x1815da016: add rax, rbx
    rax = t84;

    // 0x1815da019: imul rax, qword ptr [rbp - 0xa8]
    rax = t85;

    // 0x1815da025: mov r9, qword ptr [rbp - 0x18]
    r9 = v2901;

    // 0x1815da029: mov r11, r9
    r11 = v6375;

    // 0x1815da02c: sub r11, rax
    r11 = t86;

    // 0x1815da02f: mov rax, qword ptr [rbp - 0x20]
    rax = v4703;

    // 0x1815da033: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4997;

    // 0x1815da037: add r11, qword ptr [rcx + rax]
    r11 = v6379;

    // 0x1815da055: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3100;

    // 0x1815da059: xor rax, rcx
    rax = t87;

    // 0x1815da060: mov rax, rcx
    rax = v6418;

    // 0x1815da063: add rax, rbx
    rax = t88;

    // 0x1815da066: add rax, r9
    rax = t89;

    // 0x1815da071: mov rbx, r10
    rbx = v6346;

    // 0x1815da087: mov rcx, r15
    rcx = v6487;

    // 0x1815da08e: mov rax, r15
    rax = v6487;

    // 0x1815da0a6: sub rax, r12
    rax = t90;

    // 0x1815da0a9: sub rax, qword ptr [rbp - 0x58]
    rax = t91;

    // 0x1815da0ad: sub rax, r13
    rax = v6553;

    // 0x1815da0b0: sub rax, rsi
    rax = t92;

    // 0x1815da0bd: add rcx, rax
    rcx = t93;

    // 0x1815da0c0: add r8, qword ptr [rbp - 0xc8]
    r8 = t94;

    // 0x1815da0c7: add r8, rsi
    r8 = t95;

    // 0x1815da0d4: add rax, r8
    rax = t96;

    // 0x1815da0df: add rax, rcx
    rax = v6605;

    // 0x1815da0e2: mov rdi, rax
    rdi = v6628;

    // 0x1815da0f6: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5101;

    // 0x1815da0fd: imul rcx, rsi
    rcx = t97;

    // 0x1815da10b: add rax, rcx
    rax = t98;

    // 0x1815da10e: mov r10, qword ptr [rbp - 0x78]
    r10 = v5310;

    // 0x1815da112: imul rax, r10
    rax = v6659;

    // 0x1815da11a: sub rcx, rax
    rcx = t99;

    // 0x1815da127: add rax, rcx
    rax = t100;

    // 0x1815da12a: mov r12, qword ptr [rbp - 0x38]
    r12 = v5477;

    // 0x1815da139: sub rcx, rax
    rcx = v6684;

    // 0x1815da146: add r8, rcx
    r8 = t101;

    // 0x1815da149: mov rax, qword ptr [rbp - 0x100]
    rax = v5772;

    // 0x1815da150: imul r8, rax
    r8 = v6729;

    // 0x1815da15b: sub rcx, r8
    rcx = t102;

    // 0x1815da16f: add r8, rcx
    r8 = t103;

    // 0x1815da172: mov r15, qword ptr [rbp - 0x68]
    r15 = v5926;

    // 0x1815da181: or r15, rax
    r15 = v6737;

    // 0x1815da184: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2673;

    // 0x1815da18e: mov rax, qword ptr [rbp - 0x28]
    rax = v3035;

    // 0x1815da192: mov r8, qword ptr [rbp - 0x20]
    r8 = v6420;

    // 0x1815da196: sub rax, r8
    rax = t104;

    // 0x1815da199: mov r9, rsi
    r9 = v6651;

    // 0x1815da19c: or r9, r10
    r9 = t105;

    // 0x1815da19f: or r9, qword ptr [rbp - 0x10]
    r9 = t106;

    // 0x1815da1a3: or r9, r12
    r9 = v6841;

    // 0x1815da1a6: or r9, r15
    r9 = t107;

    // 0x1815da1a9: or r9, rbx
    r9 = v6855;

    // 0x1815da1ac: imul rax, r9
    rax = t108;

    // 0x1815da1b0: add rax, r8
    rax = t109;

    // 0x1815da1b7: mov rcx, r11
    rcx = v6391;

    // 0x1815da1c4: add rcx, rdi
    rcx = t110;

    // 0x1815da1c7: mov rax, rcx
    rax = v6896;

    // 0x1815da1ca: imul rax, r10
    rax = v6904;

    // 0x1815da1ce: mov r11, qword ptr [rbp - 0x30]
    r11 = v2922;

    // 0x1815da1d2: mov rbx, qword ptr [rbp - 0x60]
    rbx = v6360;

    // 0x1815da1d6: sub r11, rbx
    r11 = t111;

    // 0x1815da1d9: sub r11, rax
    r11 = t112;

    // 0x1815da1dc: add r11, rdi
    r11 = t113;

    // 0x1815da1f8: sub rcx, rax
    rcx = t114;

    // 0x1815da1fb: add rbx, rdx
    rbx = t115;

    // 0x1815da1fe: add rbx, rax
    rbx = t116;

    // 0x1815da201: mov rax, r12
    rax = v6702;

    // 0x1815da208: sub rcx, rax
    rcx = v6967;

    // 0x1815da20b: mov r12, rcx
    r12 = v6997;

    // 0x1815da20e: sub r11, rax
    r11 = v6930;

    // 0x1815da211: add rbx, rax
    rbx = v6983;

    // 0x1815da21e: mov rax, qword ptr [rbp - 0xc0]
    rax = v2982;

    // 0x1815da225: lea rdx, [rax + rcx]
    rdx = t117;

    // 0x1815da229: imul rdx, rsi
    rdx = t118;

    // 0x1815da22d: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3087;

    // 0x1815da234: sub rcx, r8
    rcx = t119;

    // 0x1815da23e: imul rcx, rsi
    rcx = t120;

    // 0x1815da250: imul r8, rsi
    r8 = t121;

    // 0x1815da254: mov rcx, rsi
    rcx = v6651;

    // 0x1815da257: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3061;

    // 0x1815da25e: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3074;

    // 0x1815da262: sub r13, rsi
    r13 = t122;

    // 0x1815da265: imul rcx, r13
    rcx = t123;

    // 0x1815da269: add rsi, rcx
    rsi = t124;

    // 0x1815da270: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4058;

    // 0x1815da274: sub rdi, rsi
    rdi = t125;

    // 0x1815da277: imul rdi, r10
    rdi = v7114;

    // 0x1815da27f: add rcx, rdi
    rcx = t126;

    // 0x1815da282: sub r13, rcx
    r13 = t127;

    // 0x1815da28c: mov rax, qword ptr [rbp - 0x118]
    rax = v3738;

    // 0x1815da293: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3113;

    // 0x1815da2cc: mov rax, qword ptr [rbp - 0x38]
    rax = v5477;

    // 0x1815da2d0: or r14, rax
    r14 = v7223;

    // 0x1815da2d7: sub rdi, r14
    rdi = v7195;

    // 0x1815da2e7: mov rdi, rax
    rdi = v7223;

    // 0x1815da2ee: mov rax, qword ptr [rbp - 0x88]
    rax = v4090;

    // 0x1815da2f5: sub rax, qword ptr [rbp - 0x50]
    rax = t128;

    // 0x1815da2f9: sub rax, qword ptr [rbp - 0x48]
    rax = t129;

    // 0x1815da2fd: sub rax, rdi
    rax = v7270;

    // 0x1815da300: imul rax, r15
    rax = v7278;

    // 0x1815da30b: imul r10, r15
    r10 = v7246;

    // 0x1815da313: imul r12, r15
    r12 = v7005;

    // 0x1815da317: sub r11, r12
    r11 = t130;

    // 0x1815da31a: add rbx, r12
    rbx = t131;

    // 0x1815da322: add rbx, r11
    rbx = v7324;

    // 0x1815da325: mov rax, qword ptr [rbp - 0x90]
    rax = v2673;

    // 0x1815da345: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3003;

    // 0x1815da34c: sub rcx, rdx
    rcx = t132;

    // 0x1815da359: add rcx, r11
    rcx = t133;

    // 0x1815da35c: mov r13, rcx
    r13 = v7387;

    // 0x1815da35f: imul r13, qword ptr [rbp - 0x78]
    r13 = v7395;

    // 0x1815da364: mov rax, qword ptr [rbp - 0xc0]
    rax = v2982;

    // 0x1815da36b: sub rax, rdx
    rax = t134;

    // 0x1815da36e: sub rax, r13
    rax = t135;

    // 0x1815da371: sub rcx, r13
    rcx = t136;

    // 0x1815da374: add rdx, r12
    rdx = t137;

    // 0x1815da377: add rdx, r13
    rdx = t138;

    // 0x1815da37a: add rax, r11
    rax = t139;

    // 0x1815da37d: mov r13, qword ptr [rbp - 0x38]
    r13 = v5477;

    // 0x1815da385: sub rcx, r13
    rcx = v7419;

    // 0x1815da388: sub rax, r13
    rax = v7443;

    // 0x1815da38b: add rdx, r13
    rdx = v7435;

    // 0x1815da38e: imul rcx, r15
    rcx = v7457;

    // 0x1815da392: sub rax, rcx
    rax = t140;

    // 0x1815da395: add rdx, rcx
    rdx = t141;

    // 0x1815da398: mov r11, qword ptr [rbp - 0x18]
    r11 = v6471;

    // 0x1815da3a0: add rdx, rax
    rdx = v7493;

    // 0x1815da3a3: mov rbx, qword ptr [rbp - 0x90]
    rbx = v2673;

    // 0x1815da3ae: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4120;

    // 0x1815da3b5: mov rax, qword ptr [rbp - 0x50]
    rax = v7093;

    // 0x1815da3b9: sub rcx, rax
    rcx = t142;

    // 0x1815da3bc: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7122;

    // 0x1815da3c0: add rax, rdx
    rax = t143;

    // 0x1815da3c3: sub rcx, rdx
    rcx = t144;

    // 0x1815da3c6: sub rcx, rdi
    rcx = v7550;

    // 0x1815da3c9: mov rdx, qword ptr [rbp - 0x88]
    rdx = v7286;

    // 0x1815da3d0: add rdi, rdx
    rdi = v7566;

    // 0x1815da3d3: sub rcx, rdx
    rcx = t145;

    // 0x1815da3d6: add rax, rdi
    rax = t146;

    // 0x1815da3d9: mov r13, qword ptr [rbp - 0xa0]
    r13 = v7145;

    // 0x1815da3e0: sub r13, rdi
    r13 = t147;

    // 0x1815da3e3: imul rcx, qword ptr [rbp - 0x10]
    rcx = v7576;

    // 0x1815da3e8: add rax, rcx
    rax = t148;

    // 0x1815da3eb: sub r13, rcx
    r13 = t149;

    // 0x1815da3f2: add r13, rax
    r13 = v7606;

    // 0x1815da3fc: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5995;

    // 0x1815da403: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6420;

    // 0x1815da407: sub rcx, rdi
    rcx = t150;

    // 0x1815da40a: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7054;

    // 0x1815da40e: sub rcx, rdx
    rcx = t151;

    // 0x1815da411: mov rax, rcx
    rax = v7659;

    // 0x1815da414: imul rax, qword ptr [rbp - 0x78]
    rax = v7667;

    // 0x1815da419: add rdi, rdx
    rdi = t152;

    // 0x1815da41c: mov r13, qword ptr [rbp - 0x98]
    r13 = v7035;

    // 0x1815da423: sub r13, rdx
    r13 = t153;

    // 0x1815da426: add rdi, rax
    rdi = t154;

    // 0x1815da429: sub r13, rax
    r13 = t155;

    // 0x1815da42c: sub rcx, rax
    rcx = t156;

    // 0x1815da42f: mov rax, qword ptr [rbp - 0x38]
    rax = v5477;

    // 0x1815da437: sub rcx, rax
    rcx = v7707;

    // 0x1815da43a: imul rcx, r15
    rcx = v7721;

    // 0x1815da43e: add rdi, rax
    rdi = v7691;

    // 0x1815da441: sub r13, rax
    r13 = v7699;

    // 0x1815da444: add rdi, rcx
    rdi = t157;

    // 0x1815da447: sub r13, rcx
    r13 = t158;

    // 0x1815da44e: add r13, rdi
    r13 = v7749;

    // 0x1815da458: mov rax, qword ptr [rbp - 0x150]
    rax = v2805;

    // 0x1815da469: add rax, rdx
    rax = t159;

    // 0x1815da46c: add rax, qword ptr [rbp - 0x148]
    rax = t160;

    // 0x1815da473: imul rax, r9
    rax = t161;

    // 0x1815da477: add rax, r12
    rax = t162;

    // 0x1815da481: mov rax, qword ptr [rbp - 0x40]
    rax = v6448;

    // 0x1815da485: imul rax, r9
    rax = t163;

    // 0x1815da489: add rax, qword ptr [rbp - 0x30]
    rax = t164;

    // 0x1815da494: mov r12, rbx
    r12 = v7515;

    // 0x1815da497: mov rax, qword ptr [rbp - 0x128]
    rax = v3804;

    // 0x1815da49e: sub rax, r14
    rax = v7858;

    // 0x1815da4a1: sub rsi, r14
    rsi = v7178;

    // 0x1815da4a4: add r14, qword ptr [rbp - 0x120]
    r14 = v3843;

    // 0x1815da4b4: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6225;

    // 0x1815da4b8: imul rax, rdi
    rax = v7884;

    // 0x1815da4c6: add r14, rsi
    r14 = v7922;

    // 0x1815da4d0: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5506;

    // 0x1815da4d7: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6527;

    // 0x1815da4f2: mov rdx, rcx
    rdx = v7975;

    // 0x1815da506: add rcx, rax
    rcx = v7987;

    // 0x1815da510: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v6785;

    // 0x1815da517: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v6754;

    // 0x1815da51e: sub rcx, rdx
    rcx = v8020;

    // 0x1815da52b: add rax, rcx
    rax = t165;

    // 0x1815da52e: imul rax, rdi
    rax = v8032;

    // 0x1815da532: sub rcx, rax
    rcx = t166;

    // 0x1815da535: mov rsi, rcx
    rsi = v8044;

    // 0x1815da542: add rcx, rsi
    rcx = t167;

    // 0x1815da549: add r8, qword ptr [rbp - 0xb8]
    r8 = t168;

    // 0x1815da550: add r8, qword ptr [rbp - 0x58]
    r8 = t169;

    // 0x1815da554: add r8, qword ptr [rbp - 0xf0]
    r8 = v8076;

    // 0x1815da55b: add r8, qword ptr [rbp - 0xe0]
    r8 = t170;

    // 0x1815da562: add r8, rdx
    r8 = v8092;

    // 0x1815da565: add r8, rax
    r8 = t171;

    // 0x1815da568: add r8, rcx
    r8 = v8108;

    // 0x1815da575: add rax, r8
    rax = t172;

    // 0x1815da578: add rax, qword ptr [rbp - 0xe8]
    rax = t173;

    // 0x1815da586: pop rbp
    rbp = v2057;

    // 0x1803bca30: mov rsp, r12
    rsp = v7856;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6873;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7336;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7507;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7626;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7769;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7812;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7837;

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
    rax = v7934;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v8184;

    // 0x18014a178: mov rax, rcx
    rax = v8182;

    // 0x18014a185: mov rsi, rcx
    rsi = v8182;

    // 0x18014a188: imul rsi, r11
    rsi = t174;

    // 0x18014a18c: mov rdx, rsi
    rdx = v8290;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t175;

    // 0x18014a193: mov rcx, rsi
    rcx = v8290;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t176;

    // 0x18014a19a: shr rdx, cl
    rdx = t177;

    // 0x18014a19d: xor rdx, rsi
    rdx = t178;

    // 0x18014a1a0: imul rdx, r11
    rdx = t179;

    // 0x18014a1a4: xor rdx, rax
    rdx = t180;

    // 0x18014a1b1: imul rax, rdx
    rax = t181;

    // 0x18014a1bf: xor rcx, rax
    rcx = t182;

    // 0x18014a1d1: imul rdx, rax
    rdx = t183;

    // 0x18014a1df: xor rsi, rdx
    rsi = t184;

    // 0x18014a1e2: mov r11, rcx
    r11 = v8345;

    // 0x18014a1ea: mov rax, r11
    rax = v8375;

    // 0x18014a1ed: mul r10
    rax = t185;
    rdx = t186;

    // 0x18014a1f0: div r8
    rax = t187;
    rdx = t188;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t189;
    *(uint8_t*)0x7fff001fee4e = t190;
    *(uint8_t*)0x7fff001fee4d = t191;
    *(uint8_t*)0x7fff001fee4c = t192;
    *(uint8_t*)0x7fff001fee4b = t193;
    *(uint8_t*)0x7fff001fee4a = t194;
    *(uint8_t*)0x7fff001fee49 = t195;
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
    *(uint8_t*)0x7fff001fee7f = t196;
    *(uint8_t*)0x7fff001fee7e = t197;
    *(uint8_t*)0x7fff001fee7d = t198;
    *(uint8_t*)0x7fff001fee7c = t199;
    *(uint8_t*)0x7fff001fee7b = t200;
    *(uint8_t*)0x7fff001fee7a = t201;
    *(uint8_t*)0x7fff001fee79 = t202;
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
    *(uint8_t*)0x7fff001fee27 = t203;
    *(uint8_t*)0x7fff001fee26 = t204;
    *(uint8_t*)0x7fff001fee25 = t205;
    *(uint8_t*)0x7fff001fee24 = t206;
    *(uint8_t*)0x7fff001fee23 = t207;
    *(uint8_t*)0x7fff001fee22 = t208;
    *(uint8_t*)0x7fff001fee21 = t209;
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
    *(uint8_t*)0x7fff001feebf = t210;
    *(uint8_t*)0x7fff001feebe = t211;
    *(uint8_t*)0x7fff001feebd = t212;
    *(uint8_t*)0x7fff001feebc = t213;
    *(uint8_t*)0x7fff001feebb = t214;
    *(uint8_t*)0x7fff001feeba = t215;
    *(uint8_t*)0x7fff001feeb9 = t216;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t217;
    *(uint8_t*)0x7fff001feec6 = t218;
    *(uint8_t*)0x7fff001feec5 = t219;
    *(uint8_t*)0x7fff001feec4 = t220;
    *(uint8_t*)0x7fff001feec3 = t221;
    *(uint8_t*)0x7fff001feec2 = t222;
    *(uint8_t*)0x7fff001feec1 = t223;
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
    *(uint8_t*)0x7fff001feee7 = t224;
    *(uint8_t*)0x7fff001feee6 = t225;
    *(uint8_t*)0x7fff001feee5 = t226;
    *(uint8_t*)0x7fff001feee4 = t227;
    *(uint8_t*)0x7fff001feee3 = t228;
    *(uint8_t*)0x7fff001feee2 = t229;
    *(uint8_t*)0x7fff001feee1 = t230;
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
    *(uint8_t*)0x7fff001feeff = t231;
    *(uint8_t*)0x7fff001feefe = t232;
    *(uint8_t*)0x7fff001feefd = t233;
    *(uint8_t*)0x7fff001feefc = t234;
    *(uint8_t*)0x7fff001feefb = t235;
    *(uint8_t*)0x7fff001feefa = t236;
    *(uint8_t*)0x7fff001feef9 = t237;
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
    *(uint8_t*)0x7fff001fef0f = t238;
    *(uint8_t*)0x7fff001fef0e = t239;
    *(uint8_t*)0x7fff001fef0d = t240;
    *(uint8_t*)0x7fff001fef0c = t241;
    *(uint8_t*)0x7fff001fef0b = t242;
    *(uint8_t*)0x7fff001fef0a = t243;
    *(uint8_t*)0x7fff001fef09 = t244;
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
    *(uint8_t*)0x7fff001fef37 = t245;
    *(uint8_t*)0x7fff001fef36 = t246;
    *(uint8_t*)0x7fff001fef35 = t247;
    *(uint8_t*)0x7fff001fef34 = t248;
    *(uint8_t*)0x7fff001fef33 = t249;
    *(uint8_t*)0x7fff001fef32 = t250;
    *(uint8_t*)0x7fff001fef31 = t251;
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
    *(uint8_t*)0x7fff001fef67 = t252;
    *(uint8_t*)0x7fff001fef66 = t253;
    *(uint8_t*)0x7fff001fef65 = t254;
    *(uint8_t*)0x7fff001fef64 = t255;
    *(uint8_t*)0x7fff001fef63 = t256;
    *(uint8_t*)0x7fff001fef62 = t257;
    *(uint8_t*)0x7fff001fef61 = t258;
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
    *(uint8_t*)0x7fff001fef7f = t259;
    *(uint8_t*)0x7fff001fef7e = t260;
    *(uint8_t*)0x7fff001fef7d = t261;
    *(uint8_t*)0x7fff001fef7c = t262;
    *(uint8_t*)0x7fff001fef7b = t263;
    *(uint8_t*)0x7fff001fef7a = t264;
    *(uint8_t*)0x7fff001fef79 = t265;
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
    *(uint8_t*)0x7fff001fefbf = t266;
    *(uint8_t*)0x7fff001fefbe = t267;
    *(uint8_t*)0x7fff001fefbd = t268;
    *(uint8_t*)0x7fff001fefbc = t269;
    *(uint8_t*)0x7fff001fefbb = t270;
    *(uint8_t*)0x7fff001fefba = t271;
    *(uint8_t*)0x7fff001fefb9 = t272;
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

    // 0x180406519: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18144db89: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18144db9a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1815d9466: push rbp
    *(uint8_t*)0x7fff001fee37 = t266;
    *(uint8_t*)0x7fff001fee36 = t267;
    *(uint8_t*)0x7fff001fee35 = t268;
    *(uint8_t*)0x7fff001fee34 = t269;
    *(uint8_t*)0x7fff001fee33 = t270;
    *(uint8_t*)0x7fff001fee32 = t271;
    *(uint8_t*)0x7fff001fee31 = t272;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1815d9479: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x1815d9485: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t273;
    *(uint8_t*)0x7fff001fece6 = t274;
    *(uint8_t*)0x7fff001fece5 = t275;
    *(uint8_t*)0x7fff001fece4 = t276;
    *(uint8_t*)0x7fff001fece3 = t277;
    *(uint8_t*)0x7fff001fece2 = t278;
    *(uint8_t*)0x7fff001fece1 = t279;
    *(uint64_t*)0x7fff001fece0 = v2805;

    // 0x1815d949e: cmp r14, rax
    *(bytes<0>*)<sym> = 0xc1d21345dc9ef6db;

    // 0x1815d94a1: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1815d94b1: cmp r14, rax
    *(bytes<0>*)<sym> = 0xc1d21345dc9ef6dc;

    // 0x1815d94db: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x23;
    *(uint8_t*)0x7fff001fed06 = 0x45;
    *(uint8_t*)0x7fff001fed05 = 0x25;
    *(uint8_t*)0x7fff001fed04 = 0x34;
    *(uint8_t*)0x7fff001fed03 = 0x34;
    *(uint8_t*)0x7fff001fed02 = 0x12;
    *(uint8_t*)0x7fff001fed01 = 0x98;
    *(uint64_t*)0x7fff001fed00 = v2881;

    // 0x1815d94e8: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2901;

    // 0x1815d94f4: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t280;
    *(uint8_t*)0x7fff001fee06 = t281;
    *(uint8_t*)0x7fff001fee05 = t282;
    *(uint8_t*)0x7fff001fee04 = t283;
    *(uint8_t*)0x7fff001fee03 = t284;
    *(uint8_t*)0x7fff001fee02 = t285;
    *(uint8_t*)0x7fff001fee01 = t286;
    *(uint64_t*)0x7fff001fee00 = v2922;

    // 0x1815d9505: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0xc5;
    *(uint8_t*)0x7fff001fecf6 = 0x99;
    *(uint8_t*)0x7fff001fecf5 = 0x2d;
    *(uint8_t*)0x7fff001fecf4 = 0xe6;
    *(uint8_t*)0x7fff001fecf3 = 0xcc;
    *(uint8_t*)0x7fff001fecf2 = 0x62;
    *(uint8_t*)0x7fff001fecf1 = 0xdc;
    *(uint64_t*)0x7fff001fecf0 = v2943;

    // 0x1815d950f: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x3a;
    *(uint8_t*)0x7fff001fecee = 0x66;
    *(uint8_t*)0x7fff001feced = 0x52;
    *(uint8_t*)0x7fff001fecec = 0x1a;
    *(uint8_t*)0x7fff001feceb = 0x33;
    *(uint8_t*)0x7fff001fecea = 0x7d;
    *(uint8_t*)0x7fff001fece9 = 0x33;
    *(uint64_t*)0x7fff001fece8 = v2961;

    // 0x1815d951e: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t287;
    *(uint8_t*)0x7fff001fed76 = t288;
    *(uint8_t*)0x7fff001fed75 = t289;
    *(uint8_t*)0x7fff001fed74 = t290;
    *(uint8_t*)0x7fff001fed73 = t291;
    *(uint8_t*)0x7fff001fed72 = t292;
    *(uint8_t*)0x7fff001fed71 = t293;
    *(uint64_t*)0x7fff001fed70 = v2982;

    // 0x1815d9530: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t294;
    *(uint8_t*)0x7fff001fecfe = t295;
    *(uint8_t*)0x7fff001fecfd = t296;
    *(uint8_t*)0x7fff001fecfc = t297;
    *(uint8_t*)0x7fff001fecfb = t298;
    *(uint8_t*)0x7fff001fecfa = t299;
    *(uint8_t*)0x7fff001fecf9 = t300;
    *(uint64_t*)0x7fff001fecf8 = v3003;

    // 0x1815d953b: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0xbb;
    *(uint8_t*)0x7fff001fed6e = 0x4;
    *(uint8_t*)0x7fff001fed6d = 0x3e;
    *(uint8_t*)0x7fff001fed6c = 0xe3;
    *(uint8_t*)0x7fff001fed6b = 0xec;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xcc;
    *(uint64_t*)0x7fff001fed68 = v3022;

    // 0x1815d9547: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t301;
    *(uint8_t*)0x7fff001fee0e = t302;
    *(uint8_t*)0x7fff001fee0d = t303;
    *(uint8_t*)0x7fff001fee0c = t304;
    *(uint8_t*)0x7fff001fee0b = t305;
    *(uint8_t*)0x7fff001fee0a = t306;
    *(uint8_t*)0x7fff001fee09 = t307;
    *(uint64_t*)0x7fff001fee08 = v3035;

    // 0x1815d9550: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x7f;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xb6;
    *(uint64_t*)0x7fff001fed78 = v3048;

    // 0x1815d955f: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t308;
    *(uint8_t*)0x7fff001fed96 = t309;
    *(uint8_t*)0x7fff001fed95 = t310;
    *(uint8_t*)0x7fff001fed94 = t311;
    *(uint8_t*)0x7fff001fed93 = t312;
    *(uint8_t*)0x7fff001fed92 = t313;
    *(uint8_t*)0x7fff001fed91 = t314;
    *(uint64_t*)0x7fff001fed90 = v3061;

    // 0x1815d956e: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t315;
    *(uint8_t*)0x7fff001fede6 = t316;
    *(uint8_t*)0x7fff001fede5 = t317;
    *(uint8_t*)0x7fff001fede4 = t318;
    *(uint8_t*)0x7fff001fede3 = t319;
    *(uint8_t*)0x7fff001fede2 = t320;
    *(uint8_t*)0x7fff001fede1 = t321;
    *(uint64_t*)0x7fff001fede0 = v3074;

    // 0x1815d957a: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t322;
    *(uint8_t*)0x7fff001fed9e = t323;
    *(uint8_t*)0x7fff001fed9d = t324;
    *(uint8_t*)0x7fff001fed9c = t325;
    *(uint8_t*)0x7fff001fed9b = t326;
    *(uint8_t*)0x7fff001fed9a = t327;
    *(uint8_t*)0x7fff001fed99 = t328;
    *(uint64_t*)0x7fff001fed98 = v3087;

    // 0x1815d9589: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t329;
    *(uint8_t*)0x7fff001fedf6 = t330;
    *(uint8_t*)0x7fff001fedf5 = t331;
    *(uint8_t*)0x7fff001fedf4 = t332;
    *(uint8_t*)0x7fff001fedf3 = t333;
    *(uint8_t*)0x7fff001fedf2 = t334;
    *(uint8_t*)0x7fff001fedf1 = t335;
    *(uint64_t*)0x7fff001fedf0 = v3100;

    // 0x1815d9595: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3113;

    // 0x1815d95bc: cmp esi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d95d9: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d9614: cmp r14, r9
    *(bytes<0>*)<sym> = 0xb11ddbdf3247880c;

    // 0x1815d962e: cmp r9d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d9649: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d9686: cmp r14, r11
    *(bytes<0>*)<sym> = 0x276e63557299938e;

    // 0x1815d9693: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3128;

    // 0x1815d96a0: cmp edi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d96ba: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x1815d96c4: test r11d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1815d9769: mov qword ptr [r11 + rdi], r10
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0xa;
    *(uint64_t*)0x18 = v3711;

    // 0x1815d978d: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x65;
    *(uint8_t*)0x7fff001fed1e = 0x85;
    *(uint8_t*)0x7fff001fed1d = 0xb0;
    *(uint8_t*)0x7fff001fed1c = 0x54;
    *(uint8_t*)0x7fff001fed1b = 0xc4;
    *(uint8_t*)0x7fff001fed1a = 0x79;
    *(uint8_t*)0x7fff001fed19 = 0x5b;
    *(uint64_t*)0x7fff001fed18 = v3738;

    // 0x1815d97be: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x2a;
    *(uint8_t*)0x7fff001fed0e = 0x4;
    *(uint8_t*)0x7fff001fed0d = 0xaa;
    *(uint8_t*)0x7fff001fed0c = 0xf9;
    *(uint8_t*)0x7fff001fed0b = 0x82;
    *(uint8_t*)0x7fff001fed0a = 0x14;
    *(uint8_t*)0x7fff001fed09 = 0xda;
    *(uint64_t*)0x7fff001fed08 = v3804;

    // 0x1815d97e0: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0x3b;
    *(uint8_t*)0x7fff001fed16 = 0x50;
    *(uint8_t*)0x7fff001fed15 = 0x33;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0xcf;
    *(uint8_t*)0x7fff001fed12 = 0x59;
    *(uint8_t*)0x7fff001fed11 = 0x7d;
    *(uint64_t*)0x7fff001fed10 = v3843;

    // 0x1815d97fe: mov qword ptr [rdi + r13], r8
    *(uint8_t*)0x7 = 0x65;
    *(uint8_t*)0x6 = 0x54;
    *(uint8_t*)0x5 = 0xdd;
    *(uint8_t*)0x4 = 0xfa;
    *(uint8_t*)0x3 = 0x51;
    *(uint8_t*)0x2 = 0x6e;
    *(uint8_t*)0x1 = 0x58;
    *(uint64_t*)0x0 = v3870;

    // 0x1815d989e: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v4058;

    // 0x1815d98bc: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v4090;

    // 0x1815d98dd: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x2b;
    *(uint8_t*)0x7fff001fed22 = 0xcb;
    *(uint8_t*)0x7fff001fed21 = 0xc4;
    *(uint64_t*)0x7fff001fed20 = v4120;

    // 0x1815d991f: mov qword ptr [r8 + rdi], r11
    *(uint8_t*)0x180320bdf = 0x0;
    *(uint8_t*)0x180320bde = 0x0;
    *(uint8_t*)0x180320bdd = 0x0;
    *(uint8_t*)0x180320bdc = 0x0;
    *(uint8_t*)0x180320bdb = 0x2b;
    *(uint8_t*)0x180320bda = 0xcb;
    *(uint8_t*)0x180320bd9 = 0xc4;
    *(uint64_t*)0x180320bd8 = v4219;

    // 0x1815d9a04: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3292;

    // 0x1815d9a32: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v3723;

    // 0x1815d9a43: mov qword ptr [r8 + rdi], r11
    *(uint8_t*)0x180320be7 = t336;
    *(uint8_t*)0x180320be6 = t337;
    *(uint8_t*)0x180320be5 = t338;
    *(uint8_t*)0x180320be4 = t339;
    *(uint8_t*)0x180320be3 = t340;
    *(uint8_t*)0x180320be2 = t341;
    *(uint8_t*)0x180320be1 = t342;
    *(uint64_t*)0x180320be0 = v4571;

    // 0x1815d9ab0: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t343;
    *(uint8_t*)0x7fff001fee16 = t344;
    *(uint8_t*)0x7fff001fee15 = t345;
    *(uint8_t*)0x7fff001fee14 = t346;
    *(uint8_t*)0x7fff001fee13 = t347;
    *(uint8_t*)0x7fff001fee12 = t348;
    *(uint8_t*)0x7fff001fee11 = t349;
    *(uint64_t*)0x7fff001fee10 = v4703;

    // 0x1815d9baf: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t350;
    *(uint8_t*)0x7fff001fedc6 = t351;
    *(uint8_t*)0x7fff001fedc5 = t352;
    *(uint8_t*)0x7fff001fedc4 = t353;
    *(uint8_t*)0x7fff001fedc3 = t354;
    *(uint8_t*)0x7fff001fedc2 = t355;
    *(uint8_t*)0x7fff001fedc1 = t356;
    *(uint64_t*)0x7fff001fedc0 = v4997;

    // 0x1815d9bf4: cmp r15, rcx
    *(bytes<0>*)<sym> = t357;

    // 0x1815d9bff: and eax, ebx
    *(bytes<0>*)<sym> = t358;

    // 0x1815d9c01: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t359;
    *(uint8_t*)0x7fff001fed8e = t360;
    *(uint8_t*)0x7fff001fed8d = t361;
    *(uint8_t*)0x7fff001fed8c = t362;
    *(uint8_t*)0x7fff001fed8b = t363;
    *(uint8_t*)0x7fff001fed8a = t364;
    *(uint8_t*)0x7fff001fed89 = t365;
    *(uint64_t*)0x7fff001fed88 = v5101;

    // 0x1815d9cb5: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5310;

    // 0x1815d9d0d: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x711e2ad60d449cf6;

    // 0x1815d9d3d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5477;

    // 0x1815d9d4b: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0x32;
    *(uint8_t*)0x7fff001fed2e = 0x51;
    *(uint8_t*)0x7fff001fed2d = 0x66;
    *(uint8_t*)0x7fff001fed2c = 0x67;
    *(uint8_t*)0x7fff001fed2b = 0xb1;
    *(uint8_t*)0x7fff001fed2a = 0xf3;
    *(uint8_t*)0x7fff001fed29 = 0x19;
    *(uint64_t*)0x7fff001fed28 = v5506;

    // 0x1815d9e31: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5772;

    // 0x1815d9e83: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5d1211cffdae3e18;

    // 0x1815d9eb7: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5926;

    // 0x1815d9ece: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t366;
    *(uint8_t*)0x7fff001fedde = t367;
    *(uint8_t*)0x7fff001feddd = t368;
    *(uint8_t*)0x7fff001feddc = t369;
    *(uint8_t*)0x7fff001feddb = t370;
    *(uint8_t*)0x7fff001fedda = t371;
    *(uint8_t*)0x7fff001fedd9 = t372;
    *(uint64_t*)0x7fff001fedd8 = v5789;

    // 0x1815d9fab: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6225;

    // 0x1815d9fc7: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0x65;
    *(uint8_t*)0x7fff001fed3e = 0x54;
    *(uint8_t*)0x7fff001fed3d = 0xdd;
    *(uint8_t*)0x7fff001fed3c = 0xfa;
    *(uint8_t*)0x7fff001fed3b = 0x51;
    *(uint8_t*)0x7fff001fed3a = 0x6e;
    *(uint8_t*)0x7fff001fed39 = 0x58;
    *(uint64_t*)0x7fff001fed38 = v5995;

    // 0x1815d9fff: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xdd9e2fca40be2a84;

    // 0x1815da021: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t373;
    *(uint8_t*)0x7fff001fedd6 = t374;
    *(uint8_t*)0x7fff001fedd5 = t375;
    *(uint8_t*)0x7fff001fedd4 = t376;
    *(uint8_t*)0x7fff001fedd3 = t377;
    *(uint8_t*)0x7fff001fedd2 = t378;
    *(uint8_t*)0x7fff001fedd1 = t379;
    *(uint64_t*)0x7fff001fedd0 = v6360;

    // 0x1815da05c: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t380;
    *(uint8_t*)0x7fff001fee16 = t381;
    *(uint8_t*)0x7fff001fee15 = t382;
    *(uint8_t*)0x7fff001fee14 = t383;
    *(uint8_t*)0x7fff001fee13 = t384;
    *(uint8_t*)0x7fff001fee12 = t385;
    *(uint8_t*)0x7fff001fee11 = t386;
    *(uint64_t*)0x7fff001fee10 = v6420;

    // 0x1815da069: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t387;
    *(uint8_t*)0x7fff001fedf6 = t388;
    *(uint8_t*)0x7fff001fedf5 = t389;
    *(uint8_t*)0x7fff001fedf4 = t390;
    *(uint8_t*)0x7fff001fedf3 = t391;
    *(uint8_t*)0x7fff001fedf2 = t392;
    *(uint8_t*)0x7fff001fedf1 = t393;
    *(uint64_t*)0x7fff001fedf0 = v6448;

    // 0x1815da0a2: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x98;
    *(uint8_t*)0x7fff001fedc6 = 0xf0;
    *(uint8_t*)0x7fff001fedc5 = 0x10;
    *(uint8_t*)0x7fff001fedc4 = 0xf1;
    *(uint8_t*)0x7fff001fedc3 = 0xf7;
    *(uint8_t*)0x7fff001fedc2 = 0x22;
    *(uint8_t*)0x7fff001fedc1 = 0x9b;
    *(uint64_t*)0x7fff001fedc0 = v6527;

    // 0x1815da0db: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6471;

    // 0x1815da0e5: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t394;
    *(uint8_t*)0x7fff001fed4e = t395;
    *(uint8_t*)0x7fff001fed4d = t396;
    *(uint8_t*)0x7fff001fed4c = t397;
    *(uint8_t*)0x7fff001fed4b = t398;
    *(uint8_t*)0x7fff001fed4a = t399;
    *(uint8_t*)0x7fff001fed49 = t400;
    *(uint64_t*)0x7fff001fed48 = v6628;

    // 0x1815da116: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t401;
    *(uint8_t*)0x7fff001fedde = t402;
    *(uint8_t*)0x7fff001feddd = t403;
    *(uint8_t*)0x7fff001feddc = t404;
    *(uint8_t*)0x7fff001feddb = t405;
    *(uint8_t*)0x7fff001fedda = t406;
    *(uint8_t*)0x7fff001fedd9 = t407;
    *(uint64_t*)0x7fff001fedd8 = v6669;

    // 0x1815da132: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6704;

    // 0x1815da154: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t408;
    *(uint8_t*)0x7fff001fed56 = t409;
    *(uint8_t*)0x7fff001fed55 = t410;
    *(uint8_t*)0x7fff001fed54 = t411;
    *(uint8_t*)0x7fff001fed53 = t412;
    *(uint8_t*)0x7fff001fed52 = t413;
    *(uint8_t*)0x7fff001fed51 = t414;
    *(uint64_t*)0x7fff001fed50 = v6739;

    // 0x1815da15e: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t415;
    *(uint8_t*)0x7fff001fed5e = t416;
    *(uint8_t*)0x7fff001fed5d = t417;
    *(uint8_t*)0x7fff001fed5c = t418;
    *(uint8_t*)0x7fff001fed5b = t419;
    *(uint8_t*)0x7fff001fed5a = t420;
    *(uint8_t*)0x7fff001fed59 = t421;
    *(uint64_t*)0x7fff001fed58 = v6754;

    // 0x1815da17a: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6785;

    // 0x1815da18b: mov qword ptr [rcx], rdi
    *(uint8_t*)0x7fff001fee47 = t422;
    *(uint8_t*)0x7fff001fee46 = t423;
    *(uint8_t*)0x7fff001fee45 = t424;
    *(uint8_t*)0x7fff001fee44 = t425;
    *(uint8_t*)0x7fff001fee43 = t426;
    *(uint8_t*)0x7fff001fee42 = t427;
    *(uint8_t*)0x7fff001fee41 = t428;
    *(uint64_t*)0x7fff001fee40 = v6636;

    // 0x1815da1b3: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t429;
    *(uint8_t*)0x7fff001fee4e = t430;
    *(uint8_t*)0x7fff001fee4d = t431;
    *(uint8_t*)0x7fff001fee4c = t432;
    *(uint8_t*)0x7fff001fee4b = t433;
    *(uint8_t*)0x7fff001fee4a = t434;
    *(uint8_t*)0x7fff001fee49 = t435;
    *(uint64_t*)0x7fff001fee48 = v6873;

    // 0x1815da1f4: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x2e;
    *(uint8_t*)0x7fff001fee06 = 0x69;
    *(uint8_t*)0x7fff001fee05 = 0x39;
    *(uint8_t*)0x7fff001fee04 = 0xd5;
    *(uint8_t*)0x7fff001fee03 = 0xc6;
    *(uint8_t*)0x7fff001fee02 = 0x8a;
    *(uint8_t*)0x7fff001fee01 = 0xd5;
    *(uint64_t*)0x7fff001fee00 = v6948;

    // 0x1815da237: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t436;
    *(uint8_t*)0x7fff001fed9e = t437;
    *(uint8_t*)0x7fff001fed9d = t438;
    *(uint8_t*)0x7fff001fed9c = t439;
    *(uint8_t*)0x7fff001fed9b = t440;
    *(uint8_t*)0x7fff001fed9a = t441;
    *(uint8_t*)0x7fff001fed99 = t442;
    *(uint64_t*)0x7fff001fed98 = v7035;

    // 0x1815da242: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t443;
    *(uint8_t*)0x7fff001fee0e = t444;
    *(uint8_t*)0x7fff001fee0d = t445;
    *(uint8_t*)0x7fff001fee0c = t446;
    *(uint8_t*)0x7fff001fee0b = t447;
    *(uint8_t*)0x7fff001fee0a = t448;
    *(uint8_t*)0x7fff001fee09 = t449;
    *(uint64_t*)0x7fff001fee08 = v7054;

    // 0x1815da26c: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t450;
    *(uint8_t*)0x7fff001fede6 = t451;
    *(uint8_t*)0x7fff001fede5 = t452;
    *(uint8_t*)0x7fff001fede4 = t453;
    *(uint8_t*)0x7fff001fede3 = t454;
    *(uint8_t*)0x7fff001fede2 = t455;
    *(uint8_t*)0x7fff001fede1 = t456;
    *(uint64_t*)0x7fff001fede0 = v7093;

    // 0x1815da27b: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t457;
    *(uint8_t*)0x7fff001fedee = t458;
    *(uint8_t*)0x7fff001feded = t459;
    *(uint8_t*)0x7fff001fedec = t460;
    *(uint8_t*)0x7fff001fedeb = t461;
    *(uint8_t*)0x7fff001fedea = t462;
    *(uint8_t*)0x7fff001fede9 = t463;
    *(uint64_t*)0x7fff001fede8 = v7122;

    // 0x1815da285: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = t464;
    *(uint8_t*)0x7fff001fed96 = t465;
    *(uint8_t*)0x7fff001fed95 = t466;
    *(uint8_t*)0x7fff001fed94 = t467;
    *(uint8_t*)0x7fff001fed93 = t468;
    *(uint8_t*)0x7fff001fed92 = t469;
    *(uint8_t*)0x7fff001fed91 = t470;
    *(uint64_t*)0x7fff001fed90 = v7145;

    // 0x1815da304: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t471;
    *(uint8_t*)0x7fff001fedae = t472;
    *(uint8_t*)0x7fff001fedad = t473;
    *(uint8_t*)0x7fff001fedac = t474;
    *(uint8_t*)0x7fff001fedab = t475;
    *(uint8_t*)0x7fff001fedaa = t476;
    *(uint8_t*)0x7fff001feda9 = t477;
    *(uint64_t*)0x7fff001feda8 = v7286;

    // 0x1815da32c: mov qword ptr [rax + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t478;
    *(uint8_t*)0x7fff001fee7e = t479;
    *(uint8_t*)0x7fff001fee7d = t480;
    *(uint8_t*)0x7fff001fee7c = t481;
    *(uint8_t*)0x7fff001fee7b = t482;
    *(uint8_t*)0x7fff001fee7a = t483;
    *(uint8_t*)0x7fff001fee79 = t484;
    *(uint64_t*)0x7fff001fee78 = v7336;

    // 0x1815da3aa: mov qword ptr [rbx + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t485;
    *(uint8_t*)0x7fff001feebe = t486;
    *(uint8_t*)0x7fff001feebd = t487;
    *(uint8_t*)0x7fff001feebc = t488;
    *(uint8_t*)0x7fff001feebb = t489;
    *(uint8_t*)0x7fff001feeba = t490;
    *(uint8_t*)0x7fff001feeb9 = t491;
    *(uint64_t*)0x7fff001feeb8 = v7507;

    // 0x1815da3f5: mov qword ptr [rbx + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = t492;
    *(uint8_t*)0x7fff001feec6 = t493;
    *(uint8_t*)0x7fff001feec5 = t494;
    *(uint8_t*)0x7fff001feec4 = t495;
    *(uint8_t*)0x7fff001feec3 = t496;
    *(uint8_t*)0x7fff001feec2 = t497;
    *(uint8_t*)0x7fff001feec1 = t498;
    *(uint64_t*)0x7fff001feec0 = v7626;

    // 0x1815da451: mov qword ptr [rbx + 0xc8], r13
    *(uint8_t*)0x7fff001fef0f = t499;
    *(uint8_t*)0x7fff001fef0e = t500;
    *(uint8_t*)0x7fff001fef0d = t501;
    *(uint8_t*)0x7fff001fef0c = t502;
    *(uint8_t*)0x7fff001fef0b = t503;
    *(uint8_t*)0x7fff001fef0a = t504;
    *(uint8_t*)0x7fff001fef09 = t505;
    *(uint64_t*)0x7fff001fef08 = v7769;

    // 0x1815da47a: mov qword ptr [rbx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t506;
    *(uint8_t*)0x7fff001fef36 = t507;
    *(uint8_t*)0x7fff001fef35 = t508;
    *(uint8_t*)0x7fff001fef34 = t509;
    *(uint8_t*)0x7fff001fef33 = t510;
    *(uint8_t*)0x7fff001fef32 = t511;
    *(uint8_t*)0x7fff001fef31 = t512;
    *(uint64_t*)0x7fff001fef30 = v7812;

    // 0x1815da48d: mov qword ptr [rbx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t513;
    *(uint8_t*)0x7fff001fef66 = t514;
    *(uint8_t*)0x7fff001fef65 = t515;
    *(uint8_t*)0x7fff001fef64 = t516;
    *(uint8_t*)0x7fff001fef63 = t517;
    *(uint8_t*)0x7fff001fef62 = t518;
    *(uint8_t*)0x7fff001fef61 = t519;
    *(uint64_t*)0x7fff001fef60 = v7837;

    // 0x1815da4c9: mov qword ptr [rbx + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = 0x65;
    *(uint8_t*)0x7fff001fefb6 = 0x54;
    *(uint8_t*)0x7fff001fefb5 = 0xdd;
    *(uint8_t*)0x7fff001fefb4 = 0xfa;
    *(uint8_t*)0x7fff001fefb3 = 0x51;
    *(uint8_t*)0x7fff001fefb2 = 0x6e;
    *(uint8_t*)0x7fff001fefb1 = 0x58;
    *(uint64_t*)0x7fff001fefb0 = v7934;

    // 0x1815da509: mov qword ptr [rbx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x67;
    *(uint8_t*)0x7fff001fefde = 0x25;
    *(uint8_t*)0x7fff001fefdd = 0x33;
    *(uint8_t*)0x7fff001fefdc = 0xc2;
    *(uint8_t*)0x7fff001fefdb = 0x47;
    *(uint8_t*)0x7fff001fefda = 0x9f;
    *(uint8_t*)0x7fff001fefd9 = 0xbb;
    *(uint64_t*)0x7fff001fefd8 = v7999;

    // 0x1803bca33: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xca;
    *(uint64_t*)0x7fff001fee38 = 0x1803bca38;

    // 0x1803bca40: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xca;
    *(uint64_t*)0x7fff001feff8 = 0x1803bca45;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t520;
    *(uint8_t*)0x7fff001feff6 = t521;
    *(uint8_t*)0x7fff001feff5 = t522;
    *(uint8_t*)0x7fff001feff4 = t523;
    *(uint8_t*)0x7fff001feff3 = t524;
    *(uint8_t*)0x7fff001feff2 = t525;
    *(uint8_t*)0x7fff001feff1 = t526;
    *(uint64_t*)0x7fff001feff0 = v8210;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t527;
    *(uint8_t*)0x7fff001fefee = t528;
    *(uint8_t*)0x7fff001fefed = t529;
    *(uint8_t*)0x7fff001fefec = t530;
    *(uint8_t*)0x7fff001fefeb = t531;
    *(uint8_t*)0x7fff001fefea = t532;
    *(uint8_t*)0x7fff001fefe9 = t533;
    *(uint64_t*)0x7fff001fefe8 = v8168;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t534;
    *(uint8_t*)0x7fff001fefe6 = t535;
    *(uint8_t*)0x7fff001fefe5 = t536;
    *(uint8_t*)0x7fff001fefe4 = t537;
    *(uint8_t*)0x7fff001fefe3 = t538;
    *(uint8_t*)0x7fff001fefe2 = t539;
    *(uint8_t*)0x7fff001fefe1 = t540;
    *(uint64_t*)0x7fff001fefe0 = v8202;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v8196;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t541;
```
