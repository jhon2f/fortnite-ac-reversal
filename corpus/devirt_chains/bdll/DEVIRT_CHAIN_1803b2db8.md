# Devirtualized pseudocode — chain bdll_1803b2db8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b2db8` |
| seed | `0x6aacaff086b6538c` |
| insns_emulated | `972` |
| expected_insns | `880` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 876 |
| raw mem_writes | 1050 |
| stmts after lifting | 1926 |
| constant-only writes before fold | 1068 |
| constant-only writes after fold  | 1068 |
| byte-stores coalesced | 101 |
| stmts killed by DCE | 500 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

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
    t1 = (v2927 - v2859)
    t2 = (v3340 - v2954)
    t3 = (v3961 - v3023)
    t4 = (v3963 - v3925)
    t5 = (v3981 - v3977)
    t6 = (v3997 + v3989)
    t7 = (v3925 + v3023)
    t8 = (v4020 + v3977)
    t9 = (v4028 + v4036)
   t10 = (v4936 ^ v4932)
   t11 = (v4938 * v4932)
   t12 = (v4949 >> 0x3c)
   t13 = (v4958 >> 0x20)
   t14 = (v4960 >> (zext<64>(extract<7:0>(v4951)) & 0x3f))
   t15 = (v4967 ^ v4945)
   t16 = (v4982 * v4932)
   t17 = (v4995 ^ v4993)
   t18 = (v4999 * v4993)
   t19 = (v5010 >> 0x3c)
   t20 = (v5019 >> 0x20)
   t21 = (v5021 >> (zext<64>(extract<7:0>(v5012)) & 0x3f))
   t22 = (v5028 ^ v5006)
   t23 = (v5035 * v4993)
   t24 = (v4989 ^ v5042)
   t25 = (v5053 ^ v5046)
   t26 = (v5064 ^ v5062)
   t27 = (v5066 * v5062)
   t28 = (v5077 >> 0x3c)
   t29 = (v5086 >> 0x20)
   t30 = (v5088 >> (zext<64>(extract<7:0>(v5079)) & 0x3f))
   t31 = (v5095 ^ v5073)
   t32 = (v5102 * v5062)
   t33 = (v5109 ^ v5042)
   t34 = (v5122 ^ v5120)
   t35 = (v5124 * v5120)
   t36 = (v5135 >> 0x3c)
   t37 = (v5144 >> 0x20)
   t38 = (v5146 >> (zext<64>(extract<7:0>(v5137)) & 0x3f))
   t39 = (v5160 ^ v5113)
   t40 = (v5162 | v5055)
   t41 = (v5153 ^ v5131)
   t42 = (v5176 * v5120)
   t43 = (v5183 ^ v5042)
   t44 = (v5194 ^ v5187)
   t45 = (v5196 | v5169)
   t46 = concat(0x0, ((v5251 == 1) ? 0x1 : 0x0))
   t47 = (v5259 ^ v5257)
   t48 = (v5261 * v5257)
   t49 = (v5272 >> 0x3c)
   t50 = (v5281 >> 0x20)
   t51 = (v5283 >> (zext<64>(extract<7:0>(v5274)) & 0x3f))
   t52 = zext<?>(v5297)
   t53 = (v5290 ^ v5268)
   t54 = (v5318 * v5257)
   t55 = (v5325 ^ v5042)
   t56 = (v5347 - v4974)
   t57 = (v5349 - v5235)
   t58 = (v5369 ^ v5365)
   t59 = (v5371 * v5365)
   t60 = (v5382 >> 0x3c)
   t61 = (v5391 >> 0x20)
   t62 = (v5393 >> (zext<64>(extract<7:0>(v5384)) & 0x3f))
   t63 = (v5407 + v5357)
   t64 = (v5400 ^ v5378)
   t65 = (v5417 * v5365)
   t66 = (v5430 ^ v5428)
   t67 = (v5432 * v5428)
   t68 = (v5443 >> 0x3c)
   t69 = (v5452 >> 0x20)
   t70 = (v5454 >> (zext<64>(extract<7:0>(v5445)) & 0x3f))
   t71 = (v5461 ^ v5439)
   t72 = (v5468 * v5428)
   t73 = (v5424 ^ v5475)
   t74 = (v5488 ^ v5486)
   t75 = (v5490 * v5486)
   t76 = (v5501 >> 0x3c)
   t77 = (v5510 >> 0x20)
   t78 = (v5512 >> (zext<64>(extract<7:0>(v5503)) & 0x3f))
   t79 = (v5526 ^ v5479)
   t80 = (v5519 ^ v5497)
   t81 = (v5535 * v5486)
   t82 = (v5542 ^ v5475)
   t83 = (v5553 ^ v5546)
   t84 = (v5555 | v5528)
   t85 = (v5571 ^ v5569)
   t86 = (v5573 * v5569)
   t87 = (v5584 >> 0x3c)
   t88 = (v5593 >> 0x20)
   t89 = (v5595 >> (zext<64>(extract<7:0>(v5586)) & 0x3f))
   t90 = (v5602 ^ v5580)
   t91 = (v5609 * v5569)
   t92 = (v5616 ^ v5475)
   t93 = (v5627 ^ v5620)
   t94 = (v5409 * v5305)
   t95 = (v5235 + v5636)
   t96 = (v5671 + v4974)
   t97 = (v5681 - v5673)
   t98 = (v5629 | v5562)
   t99 = concat(0x0, ((v5704 == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v5727)
  t101 = (v5367 ^ v5735)
  t102 = (v5737 * v5735)
  t103 = (v5748 >> 0x3c)
  t104 = (v5757 >> 0x20)
  t105 = (v5759 >> (zext<64>(extract<7:0>(v5750)) & 0x3f))
  t106 = (v5766 ^ v5744)
  t107 = (v5773 * v5735)
  t108 = (v5780 ^ v5475)
  t109 = (v5802 - v4974)
  t110 = (v5804 - v5235)
  t111 = (v5812 - v5636)
  t112 = (v5820 - v5693)
  t113 = (v5836 + v5828)
  t114 = (v5673 + v2792)
  t115 = (v5846 + v5693)
  t116 = (v5862 + v5854)
  t117 = (v5838 * v5728)
  t118 = (v5864 + v5872)
  t119 = (v5930 | v5728)
  t120 = (v5949 | v5956)
  t121 = (v5958 * v5941)
  t122 = (v6008 - v6010)
  t123 = (v6031 | v6033)
  t124 = (v6042 | v5728)
  t125 = (v6051 | v6035)
  t126 = (v6065 | v6049)
  t127 = (v6067 | v6035)
  t128 = (v6097 * v6012)
  t129 = (v6103 - v6010)
  t130 = (v6099 + v6010)
  t131 = (v6105 - v6099)
  t132 = (v6012 - v6099)
  t133 = (v6113 + v6131)
  t134 = (v6123 - v6131)
  t135 = (v6143 * v6049)
  t136 = (v6151 + v6135)
  t137 = (v6176 - v6178)
  t138 = (v6199 - v6178)
  t139 = (v6178 + v6223)
  t140 = (v6180 - v6223)
  t141 = (v6247 * v6249)
  t142 = (v6231 + v6251)
  t143 = (v6223 + v6251)
  t144 = (v6239 - v6251)
  t145 = -(v6263)
  t146 = (v6255 + v6287)
  t147 = (v6271 - v6287)
  t148 = (v6299 * v6049)
  t149 = (v6307 + v6291)
  t150 = (v6330 - v6332)
  t151 = (v6334 + v6342)
  t152 = (v6389 ^ v2859)
  t153 = (v6397 + v6412)
  t154 = (v6344 - v6370)
  t155 = (v6462 - v6458)
  t156 = (v6436 - v6470)
  t157 = (v6486 + v6470)
  t158 = (v6510 * v6249)
  t159 = (v6478 - v6512)
  t160 = (v6494 - v6512)
  t161 = (v6502 + v6512)
  t162 = (v6524 - v6540)
  t163 = (v6532 + v6540)
  t164 = (v6544 * v6049)
  t165 = (v6552 + v6562)
  t166 = (v6587 - v6589)
  t167 = (v6090 * v6591)
  t168 = (v6599 + v6589)
  t169 = (v6605 - v6599)
  t170 = (v6591 - v6599)
  t171 = (v6613 + v6631)
  t172 = (v6623 - v6631)
  t173 = (v6645 * v6560)
  t174 = (v6653 + v6637)
  t175 = (v6678 - v6680)
  t176 = (v6690 + v6682)
  t177 = (v6702 * v6692)
  t178 = (v6715 + v6709)
  t179 = (v6837 * v6820)
  t180 = (v6857 + v6845)
  t181 = (v6886 - v6884)
  t182 = (v6896 + v6888)
  t183 = (v6898 * v6906)
  t184 = (v6912 - v6884)
  t185 = (v6914 - v6908)
  t186 = (v6932 + v6930)
  t187 = (v6942 + v6908)
  t188 = (v6958 + v6950)
  t189 = (v6934 * v6560)
  t190 = (v6960 + v6968)
  t191 = (v7059 * v6906)
  t192 = (v7049 - v7067)
  t193 = (v7079 + v7071)
  t194 = (v7071 - v7089)
  t195 = (v7101 + v7093)
  t196 = (v7103 * v6560)
  t197 = (v7139 + v7067)
  t198 = (v7147 + v7089)
  t199 = (v7155 + v7111)
  t200 = (v7171 + v7163)
  t201 = (v7173 + v5876)
  t202 = (v7337 * v7335)
  t203 = (v7343 >> 0x20)
  t204 = (v7352 >> 0x3c)
  t205 = (v7345 >> (zext<64>(extract<7:0>(v7354)) & 0x3f))
  t206 = (v7361 ^ v7339)
  t207 = (v7368 * v7335)
  t208 = (v7375 ^ v7333)
  t209 = (v7386 * v7379)
  t210 = (v7392 ^ v7388)
  t211 = (v7379 * v7409)
  t212 = (v7415 ^ v7411)
  t213 = (v7434 * v7331)
  t214 = extract<127:64>((zext<?>(v7434) * zext<?>(v7331)))
  t215 = extract<63:0>(bvudiv(concat(v7437, v7436), zext<?>(v7223)))
  t216 = extract<63:0>(bvurem(concat(v7437, v7436), zext<?>(v7223)))
  t217 = extract<63:56>(v2059)
  t218 = extract<55:48>(v2059)
  t219 = extract<47:40>(v2059)
  t220 = extract<39:32>(v2059)
  t221 = extract<31:24>(v2059)
  t222 = extract<23:16>(v2059)
  t223 = extract<15:8>(v2059)
  t224 = extract<63:56>(v2050)
  t225 = extract<55:48>(v2050)
  t226 = extract<47:40>(v2050)
  t227 = extract<39:32>(v2050)
  t228 = extract<31:24>(v2050)
  t229 = extract<23:16>(v2050)
  t230 = extract<15:8>(v2050)
  t231 = extract<63:56>(v2056)
  t232 = extract<55:48>(v2056)
  t233 = extract<47:40>(v2056)
  t234 = extract<39:32>(v2056)
  t235 = extract<31:24>(v2056)
  t236 = extract<23:16>(v2056)
  t237 = extract<15:8>(v2056)
  t238 = extract<63:56>(v2048)
  t239 = extract<55:48>(v2048)
  t240 = extract<47:40>(v2048)
  t241 = extract<39:32>(v2048)
  t242 = extract<31:24>(v2048)
  t243 = extract<23:16>(v2048)
  t244 = extract<15:8>(v2048)
  t245 = extract<63:56>(v2049)
  t246 = extract<55:48>(v2049)
  t247 = extract<47:40>(v2049)
  t248 = extract<39:32>(v2049)
  t249 = extract<31:24>(v2049)
  t250 = extract<23:16>(v2049)
  t251 = extract<15:8>(v2049)
  t252 = extract<63:56>(v2055)
  t253 = extract<55:48>(v2055)
  t254 = extract<47:40>(v2055)
  t255 = extract<39:32>(v2055)
  t256 = extract<31:24>(v2055)
  t257 = extract<23:16>(v2055)
  t258 = extract<15:8>(v2055)
  t259 = extract<63:56>(v2054)
  t260 = extract<55:48>(v2054)
  t261 = extract<47:40>(v2054)
  t262 = extract<39:32>(v2054)
  t263 = extract<31:24>(v2054)
  t264 = extract<23:16>(v2054)
  t265 = extract<15:8>(v2054)
  t266 = extract<63:56>(v2051)
  t267 = extract<55:48>(v2051)
  t268 = extract<47:40>(v2051)
  t269 = extract<39:32>(v2051)
  t270 = extract<31:24>(v2051)
  t271 = extract<23:16>(v2051)
  t272 = extract<15:8>(v2051)
  t273 = extract<63:56>(v2247)
  t274 = extract<55:48>(v2247)
  t275 = extract<47:40>(v2247)
  t276 = extract<39:32>(v2247)
  t277 = extract<31:24>(v2247)
  t278 = extract<23:16>(v2247)
  t279 = extract<15:8>(v2247)
  t280 = extract<63:56>(v2058)
  t281 = extract<55:48>(v2058)
  t282 = extract<47:40>(v2058)
  t283 = extract<39:32>(v2058)
  t284 = extract<31:24>(v2058)
  t285 = extract<23:16>(v2058)
  t286 = extract<15:8>(v2058)
  t287 = extract<63:56>(v2053)
  t288 = extract<55:48>(v2053)
  t289 = extract<47:40>(v2053)
  t290 = extract<39:32>(v2053)
  t291 = extract<31:24>(v2053)
  t292 = extract<23:16>(v2053)
  t293 = extract<15:8>(v2053)
  t294 = extract<63:56>(v2057)
  t295 = extract<55:48>(v2057)
  t296 = extract<47:40>(v2057)
  t297 = extract<39:32>(v2057)
  t298 = extract<31:24>(v2057)
  t299 = extract<23:16>(v2057)
  t300 = extract<15:8>(v2057)
  t301 = extract<63:56>(v2805)
  t302 = extract<55:48>(v2805)
  t303 = extract<47:40>(v2805)
  t304 = extract<39:32>(v2805)
  t305 = extract<31:24>(v2805)
  t306 = extract<23:16>(v2805)
  t307 = extract<15:8>(v2805)
  t308 = extract<63:56>(v2818)
  t309 = extract<55:48>(v2818)
  t310 = extract<47:40>(v2818)
  t311 = extract<39:32>(v2818)
  t312 = extract<31:24>(v2818)
  t313 = extract<23:16>(v2818)
  t314 = extract<15:8>(v2818)
  t315 = extract<63:56>(v2833)
  t316 = extract<55:48>(v2833)
  t317 = extract<47:40>(v2833)
  t318 = extract<39:32>(v2833)
  t319 = extract<31:24>(v2833)
  t320 = extract<23:16>(v2833)
  t321 = extract<15:8>(v2833)
  t322 = extract<63:56>(v2846)
  t323 = extract<55:48>(v2846)
  t324 = extract<47:40>(v2846)
  t325 = extract<39:32>(v2846)
  t326 = extract<31:24>(v2846)
  t327 = extract<23:16>(v2846)
  t328 = extract<15:8>(v2846)
  t329 = extract<63:56>(v2859)
  t330 = extract<55:48>(v2859)
  t331 = extract<47:40>(v2859)
  t332 = extract<39:32>(v2859)
  t333 = extract<31:24>(v2859)
  t334 = extract<23:16>(v2859)
  t335 = extract<15:8>(v2859)
  t336 = extract<63:56>(v2956)
  t337 = extract<55:48>(v2956)
  t338 = extract<47:40>(v2956)
  t339 = extract<39:32>(v2956)
  t340 = extract<31:24>(v2956)
  t341 = extract<23:16>(v2956)
  t342 = extract<15:8>(v2956)
  t343 = extract<63:56>(v2969)
  t344 = extract<55:48>(v2969)
  t345 = extract<47:40>(v2969)
  t346 = extract<39:32>(v2969)
  t347 = extract<31:24>(v2969)
  t348 = extract<23:16>(v2969)
  t349 = extract<15:8>(v2969)
  t350 = extract<63:56>(v2995)
  t351 = extract<55:48>(v2995)
  t352 = extract<47:40>(v2995)
  t353 = extract<39:32>(v2995)
  t354 = extract<31:24>(v2995)
  t355 = extract<23:16>(v2995)
  t356 = extract<15:8>(v2995)
  t357 = extract<63:56>(v3008)
  t358 = extract<55:48>(v3008)
  t359 = extract<47:40>(v3008)
  t360 = extract<39:32>(v3008)
  t361 = extract<31:24>(v3008)
  t362 = extract<23:16>(v3008)
  t363 = extract<15:8>(v3008)
  t364 = (extract<31:0>(v5255) & 0x1)
  t365 = extract<63:56>(v5298)
  t366 = extract<55:48>(v5298)
  t367 = extract<47:40>(v5298)
  t368 = extract<39:32>(v5298)
  t369 = extract<31:24>(v5297)
  t370 = extract<23:16>(v5297)
  t371 = extract<15:8>(v5297)
  t372 = extract<63:56>(v5329)
  t373 = extract<55:48>(v5329)
  t374 = extract<47:40>(v5329)
  t375 = extract<39:32>(v5329)
  t376 = extract<31:24>(v5329)
  t377 = extract<23:16>(v5329)
  t378 = extract<15:8>(v5329)
  t379 = (extract<31:0>(v5725) & 0x1)
  t380 = extract<63:56>(v5784)
  t381 = extract<55:48>(v5784)
  t382 = extract<47:40>(v5784)
  t383 = extract<39:32>(v5784)
  t384 = extract<31:24>(v5784)
  t385 = extract<23:16>(v5784)
  t386 = extract<15:8>(v5784)
  t387 = extract<63:56>(v5876)
  t388 = extract<55:48>(v5876)
  t389 = extract<47:40>(v5876)
  t390 = extract<39:32>(v5876)
  t391 = extract<31:24>(v5876)
  t392 = extract<23:16>(v5876)
  t393 = extract<15:8>(v5876)
  t394 = extract<63:56>(v5884)
  t395 = extract<55:48>(v5884)
  t396 = extract<47:40>(v5884)
  t397 = extract<39:32>(v5884)
  t398 = extract<31:24>(v5884)
  t399 = extract<23:16>(v5884)
  t400 = extract<15:8>(v5884)
  t401 = extract<63:56>(v5969)
  t402 = extract<55:48>(v5969)
  t403 = extract<47:40>(v5969)
  t404 = extract<39:32>(v5969)
  t405 = extract<31:24>(v5969)
  t406 = extract<23:16>(v5969)
  t407 = extract<15:8>(v5969)
  t408 = extract<63:56>(v6155)
  t409 = extract<55:48>(v6155)
  t410 = extract<47:40>(v6155)
  t411 = extract<39:32>(v6155)
  t412 = extract<31:24>(v6155)
  t413 = extract<23:16>(v6155)
  t414 = extract<15:8>(v6155)
  t415 = extract<63:56>(v6311)
  t416 = extract<55:48>(v6311)
  t417 = extract<47:40>(v6311)
  t418 = extract<39:32>(v6311)
  t419 = extract<31:24>(v6311)
  t420 = extract<23:16>(v6311)
  t421 = extract<15:8>(v6311)
  t422 = extract<63:56>(v6566)
  t423 = extract<55:48>(v6566)
  t424 = extract<47:40>(v6566)
  t425 = extract<39:32>(v6566)
  t426 = extract<31:24>(v6566)
  t427 = extract<23:16>(v6566)
  t428 = extract<15:8>(v6566)
  t429 = extract<63:56>(v6657)
  t430 = extract<55:48>(v6657)
  t431 = extract<47:40>(v6657)
  t432 = extract<39:32>(v6657)
  t433 = extract<31:24>(v6657)
  t434 = extract<23:16>(v6657)
  t435 = extract<15:8>(v6657)
  t436 = extract<63:56>(v6723)
  t437 = extract<55:48>(v6723)
  t438 = extract<47:40>(v6723)
  t439 = extract<39:32>(v6723)
  t440 = extract<31:24>(v6723)
  t441 = extract<23:16>(v6723)
  t442 = extract<15:8>(v6723)
  t443 = extract<63:56>(v6865)
  t444 = extract<55:48>(v6865)
  t445 = extract<47:40>(v6865)
  t446 = extract<39:32>(v6865)
  t447 = extract<31:24>(v6865)
  t448 = extract<23:16>(v6865)
  t449 = extract<15:8>(v6865)
  t450 = extract<63:56>(v6972)
  t451 = extract<55:48>(v6972)
  t452 = extract<47:40>(v6972)
  t453 = extract<39:32>(v6972)
  t454 = extract<31:24>(v6972)
  t455 = extract<23:16>(v6972)
  t456 = extract<15:8>(v6972)
  t457 = extract<63:56>(v7259)
  t458 = extract<55:48>(v7259)
  t459 = extract<47:40>(v7259)
  t460 = extract<39:32>(v7259)
  t461 = extract<31:24>(v7259)
  t462 = extract<23:16>(v7259)
  t463 = extract<15:8>(v7259)
  t464 = extract<63:56>(v7217)
  t465 = extract<55:48>(v7217)
  t466 = extract<47:40>(v7217)
  t467 = extract<39:32>(v7217)
  t468 = extract<31:24>(v7217)
  t469 = extract<23:16>(v7217)
  t470 = extract<15:8>(v7217)
  t471 = extract<63:56>(v7251)
  t472 = extract<55:48>(v7251)
  t473 = extract<47:40>(v7251)
  t474 = extract<39:32>(v7251)
  t475 = extract<31:24>(v7251)
  t476 = extract<23:16>(v7251)
  t477 = extract<15:8>(v7251)
  t478 = (v7245 & v7394)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18100d5e6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18174de1f: mov rbp, rsp
    rbp = v2770;

    // 0x18174de29: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18174de31: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18174de3d: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18174de49: mov rbx, qword ptr [r12 + 0x50]
    rbx = v2234;

    // 0x18174de4e: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18174de5a: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18174de69: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2247;

    // 0x18174de71: mov rsi, r12
    rsi = v2673;

    // 0x18174de78: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x18174deb3: mov rax, rcx
    rax = v2925;

    // 0x18174deb6: mov r13, rcx
    r13 = v2925;

    // 0x18174dec0: sub rax, r8
    rax = t1;

    // 0x18174dec3: imul rax, rdi
    rax = v2942;

    // 0x18174dec7: mov rdx, qword ptr [rsi + 0xa0]
    rdx = v2055;

    // 0x18174dece: mov rcx, qword ptr [rsi + 0xb8]
    rcx = v2054;

    // 0x18174ded9: mov rcx, qword ptr [rsi + 0xc8]
    rcx = v2051;

    // 0x18174def5: mov rcx, qword ptr [rsi + 0x120]
    rcx = v2058;

    // 0x18174df00: mov rcx, qword ptr [rsi + 0x138]
    rcx = v2053;

    // 0x18174df0e: mov r14, qword ptr [rsi + 0x170]
    r14 = v2411;

    // 0x18174df15: mov rcx, qword ptr [rsi + 0x178]
    rcx = v2057;

    // 0x18174df20: mov r8, rsi
    r8 = v3025;

    // 0x18174df44: or r8, rax
    r8 = v3040;

    // 0x18174df90: or rsi, r10
    rsi = v3128;

    // 0x18174df9a: mov r9, r13
    r9 = v2929;

    // 0x18174dfa0: add r8, rsi
    r8 = v3070;

    // 0x18174dfa3: sub r9, rsi
    r9 = v3186;

    // 0x18174dfe0: imul r11, rax
    r11 = v3238;

    // 0x18174dfe7: imul r9, rdi
    r9 = v3202;

    // 0x18174e00c: mov r10, r8
    r10 = v3293;

    // 0x18174e023: mov rsi, r13
    rsi = v2929;

    // 0x18174e026: sub rsi, rdx
    rsi = t2;

    // 0x18174e029: imul rsi, rdi
    rsi = v3342;

    // 0x18174e02d: imul r8, rax
    r8 = v3332;

    // 0x18174e076: imul r8, rax
    r8 = v3426;

    // 0x18174e07a: mov rsi, r13
    rsi = v2929;

    // 0x18174e080: mov r9, rsi
    r9 = v3440;

    // 0x18174e09c: imul r10, rdi
    r10 = v3468;

    // 0x18174e0e2: mov r8, r10
    r8 = v3554;

    // 0x18174e0e5: imul r8, rax
    r8 = v3573;

    // 0x18174e138: imul rdx, rax
    rdx = v3649;

    // 0x18174e14f: imul r8, rdi
    r8 = v3679;

    // 0x18174e167: mov r10, r9
    r10 = v3708;

    // 0x18174e197: imul r9, r10
    r9 = v3739;

    // 0x18174e19b: mov r11, r10
    r11 = v3710;

    // 0x18174e1d2: imul r9, rax
    r9 = v3827;

    // 0x18174e1d6: mov r8, r14
    r8 = v3021;

    // 0x18174e1fc: imul r10, r11
    r10 = v3859;

    // 0x18174e200: mov r15, r11
    r15 = v3778;

    // 0x18174e242: mov r11, r13
    r11 = v2929;

    // 0x18174e245: mov rsi, r13
    rsi = v2929;

    // 0x18174e248: sub rsi, rcx
    rsi = t3;

    // 0x18174e24b: mov r9, rdi
    r9 = v2923;

    // 0x18174e24e: imul r9, rsi
    r9 = v3963;

    // 0x18174e252: imul r8, rax
    r8 = v3951;

    // 0x18174e256: sub rsi, rdx
    rsi = t4;

    // 0x18174e259: sub rsi, r8
    rsi = t5;

    // 0x18174e266: add r10, rsi
    r10 = t6;

    // 0x18174e269: mov rsi, qword ptr [r9 + rcx]
    rsi = v3600;

    // 0x18174e274: add rdx, rcx
    rdx = t7;

    // 0x18174e277: add rdx, r8
    rdx = t8;

    // 0x18174e27a: imul r10, rdi
    r10 = v3999;

    // 0x18174e27e: add rdx, r10
    rdx = t9;

    // 0x18174e28b: mov r13, qword ptr [rcx + rdx]
    r13 = v3600;

    // 0x18174e29c: mov rdx, rbx
    rdx = v2831;

    // 0x18174e2b2: mov rbx, rcx
    rbx = v4081;

    // 0x18174e2bf: mov r8, r13
    r8 = v4050;

    // 0x18174e2c9: mov rcx, r8
    rcx = v4102;

    // 0x18174e2d0: mov rsi, r8
    rsi = v4102;

    // 0x18174e2e7: mov r9, r13
    r9 = v4050;

    // 0x18174e2f1: mov rcx, r9
    rcx = v4149;

    // 0x18174e2f8: mov r10, r9
    r10 = v4149;

    // 0x18174e30d: mov r11, r10
    r11 = v4189;

    // 0x18174e31a: mov r8, r13
    r8 = v4050;

    // 0x18174e324: mov rcx, r8
    rcx = v4206;

    // 0x18174e32b: mov r9, r8
    r9 = v4206;

    // 0x18174e332: shr r9, cl
    r9 = v4221;

    // 0x18174e356: mov r9, r13
    r9 = v4050;

    // 0x18174e364: mov rcx, r9
    rcx = v4284;

    // 0x18174e36b: mov r10, r9
    r10 = v4284;

    // 0x18174e38c: imul rbx, r15
    rbx = v4089;

    // 0x18174e3bd: mov r9, r13
    r9 = v4050;

    // 0x18174e3c7: mov rcx, r9
    rcx = v4410;

    // 0x18174e3ce: mov r10, r9
    r10 = v4410;

    // 0x18174e3f5: mov r10, rsi
    r10 = v4474;

    // 0x18174e402: mov r8, r14
    r8 = v3021;

    // 0x18174e405: xor r8, rsi
    r8 = v4478;

    // 0x18174e40c: mov rcx, r8
    rcx = v4489;

    // 0x18174e413: mov r9, r8
    r9 = v4489;

    // 0x18174e420: mov rbx, r10
    rbx = v4518;

    // 0x18174e438: mov r10, r14
    r10 = v3021;

    // 0x18174e43b: xor r10, r8
    r10 = v4549;

    // 0x18174e442: mov rcx, r10
    rcx = v4560;

    // 0x18174e449: mov rsi, r10
    rsi = v4560;

    // 0x18174e474: mov r10, r14
    r10 = v3021;

    // 0x18174e477: xor r10, r9
    r10 = v4616;

    // 0x18174e47e: mov rcx, r10
    rcx = v4627;

    // 0x18174e485: mov r11, r10
    r11 = v4627;

    // 0x18174e4b9: sub r9, rdx
    r9 = v4696;

    // 0x18174e4c4: imul r9, r10
    r9 = v4698;

    // 0x18174e4de: mov r8, r14
    r8 = v3021;

    // 0x18174e4e1: xor r8, rax
    r8 = v4739;

    // 0x18174e4e8: mov rcx, r8
    rcx = v4761;

    // 0x18174e4ef: mov r10, r8
    r10 = v4761;

    // 0x18174e51d: mov r10, rcx
    r10 = v4824;

    // 0x18174e52e: mov r8, r14
    r8 = v3021;

    // 0x18174e531: xor r8, rax
    r8 = v4844;

    // 0x18174e538: mov rcx, r8
    rcx = v4855;

    // 0x18174e53f: mov r11, r8
    r11 = v4855;

    // 0x18174e553: add r9, rdx
    r9 = v4719;

    // 0x18174e574: mov r10, qword ptr [rbp - 0x30]
    r10 = v2956;

    // 0x18174e578: mov rdx, r10
    rdx = v4934;

    // 0x18174e57b: xor rdx, rax
    rdx = t10;

    // 0x18174e57e: imul rdx, rax
    rdx = t11;

    // 0x18174e582: mov rcx, rdx
    rcx = v4945;

    // 0x18174e585: shr rcx, 0x3c
    rcx = t12;

    // 0x18174e589: mov rsi, rdx
    rsi = v4945;

    // 0x18174e58c: shr rsi, 0x20
    rsi = t13;

    // 0x18174e590: shr rsi, cl
    rsi = t14;

    // 0x18174e593: add r15, r9
    r15 = v4902;

    // 0x18174e596: xor rsi, rdx
    rsi = t15;

    // 0x18174e599: imul rsi, rax
    rsi = t16;

    // 0x18174e5a7: mov r8, r10
    r8 = v4934;

    // 0x18174e5aa: mov r13, r10
    r13 = v4934;

    // 0x18174e5ad: xor r8, rdx
    r8 = t17;

    // 0x18174e5b0: imul r8, rdx
    r8 = t18;

    // 0x18174e5b4: mov rcx, r8
    rcx = v5006;

    // 0x18174e5b7: shr rcx, 0x3c
    rcx = t19;

    // 0x18174e5bb: mov rax, r8
    rax = v5006;

    // 0x18174e5be: shr rax, 0x20
    rax = t20;

    // 0x18174e5c2: shr rax, cl
    rax = t21;

    // 0x18174e5c5: xor rax, r8
    rax = t22;

    // 0x18174e5c8: imul rax, rdx
    rax = t23;

    // 0x18174e5cc: xor rsi, rax
    rsi = t24;

    // 0x18174e5d9: xor rdx, rsi
    rdx = t25;

    // 0x18174e5e6: mov r9, r10
    r9 = v4934;

    // 0x18174e5e9: xor r9, r8
    r9 = t26;

    // 0x18174e5ec: imul r9, r8
    r9 = t27;

    // 0x18174e5f0: mov rcx, r9
    rcx = v5073;

    // 0x18174e5f3: shr rcx, 0x3c
    rcx = t28;

    // 0x18174e5f7: mov rsi, r9
    rsi = v5073;

    // 0x18174e5fa: shr rsi, 0x20
    rsi = t29;

    // 0x18174e5fe: shr rsi, cl
    rsi = t30;

    // 0x18174e601: xor rsi, r9
    rsi = t31;

    // 0x18174e604: imul rsi, r8
    rsi = t32;

    // 0x18174e608: xor rsi, rax
    rsi = t33;

    // 0x18174e615: mov r9, r10
    r9 = v4934;

    // 0x18174e618: xor r9, r8
    r9 = t34;

    // 0x18174e61b: imul r9, r8
    r9 = t35;

    // 0x18174e61f: mov rcx, r9
    rcx = v5131;

    // 0x18174e622: shr rcx, 0x3c
    rcx = t36;

    // 0x18174e626: mov r11, r9
    r11 = v5131;

    // 0x18174e629: shr r11, 0x20
    r11 = t37;

    // 0x18174e62d: shr r11, cl
    r11 = t38;

    // 0x18174e63a: xor rcx, rsi
    rcx = t39;

    // 0x18174e63d: or rcx, rdx
    rcx = t40;

    // 0x18174e640: xor r11, r9
    r11 = t41;

    // 0x18174e643: imul r11, r8
    r11 = t42;

    // 0x18174e647: xor r11, rax
    r11 = t43;

    // 0x18174e654: xor rdx, r11
    rdx = t44;

    // 0x18174e670: imul r14, rsi
    r14 = v5214;

    // 0x18174e676: or rdx, rcx
    rdx = t45;

    // 0x18174e679: sete sil
    rsi = t46;

    // 0x18174e67d: mov r9, rsi
    r9 = v5253;

    // 0x18174e68a: mov rsi, r10
    rsi = v4934;

    // 0x18174e68d: xor rsi, rdx
    rsi = t47;

    // 0x18174e690: imul rsi, rdx
    rsi = t48;

    // 0x18174e694: mov rcx, rsi
    rcx = v5268;

    // 0x18174e697: shr rcx, 0x3c
    rcx = t49;

    // 0x18174e69b: mov r10, rsi
    r10 = v5268;

    // 0x18174e69e: shr r10, 0x20
    r10 = t50;

    // 0x18174e6a2: shr r10, cl
    r10 = t51;

    // 0x18174e6a5: and r9d, edi
    r9 = t52;

    // 0x18174e6a8: mov rbx, r9
    rbx = v5298;

    // 0x18174e6af: xor r10, rsi
    r10 = t53;

    // 0x18174e6b2: imul r10, rdx
    r10 = t54;

    // 0x18174e6b6: xor r10, rax
    r10 = t55;

    // 0x18174e6bd: mov rdx, r10
    rdx = v5329;

    // 0x18174e6c0: sub rdx, r15
    rdx = t56;

    // 0x18174e6c3: sub rdx, r14
    rdx = t57;

    // 0x18174e6d0: mov r8, r13
    r8 = v4997;

    // 0x18174e6d3: mov r9, r13
    r9 = v4997;

    // 0x18174e6d6: xor r9, rsi
    r9 = t58;

    // 0x18174e6d9: imul r9, rsi
    r9 = t59;

    // 0x18174e6dd: mov rcx, r9
    rcx = v5378;

    // 0x18174e6e0: shr rcx, 0x3c
    rcx = t60;

    // 0x18174e6e4: mov rax, r9
    rax = v5378;

    // 0x18174e6e7: shr rax, 0x20
    rax = t61;

    // 0x18174e6eb: shr rax, cl
    rax = t62;

    // 0x18174e6f8: add rdi, rdx
    rdi = t63;

    // 0x18174e6fb: xor rax, r9
    rax = t64;

    // 0x18174e6fe: imul rax, rsi
    rax = t65;

    // 0x18174e70c: mov r9, r13
    r9 = v4997;

    // 0x18174e70f: xor r9, rsi
    r9 = t66;

    // 0x18174e712: imul r9, rsi
    r9 = t67;

    // 0x18174e716: mov rcx, r9
    rcx = v5439;

    // 0x18174e719: shr rcx, 0x3c
    rcx = t68;

    // 0x18174e71d: mov rdx, r9
    rdx = v5439;

    // 0x18174e720: shr rdx, 0x20
    rdx = t69;

    // 0x18174e724: shr rdx, cl
    rdx = t70;

    // 0x18174e727: xor rdx, r9
    rdx = t71;

    // 0x18174e72a: imul rdx, rsi
    rdx = t72;

    // 0x18174e72e: xor rax, rdx
    rax = t73;

    // 0x18174e73b: mov r9, r13
    r9 = v4997;

    // 0x18174e73e: xor r9, rsi
    r9 = t74;

    // 0x18174e741: imul r9, rsi
    r9 = t75;

    // 0x18174e745: mov rcx, r9
    rcx = v5497;

    // 0x18174e748: shr rcx, 0x3c
    rcx = t76;

    // 0x18174e74c: mov r11, r9
    r11 = v5497;

    // 0x18174e74f: shr r11, 0x20
    r11 = t77;

    // 0x18174e753: shr r11, cl
    r11 = t78;

    // 0x18174e760: xor rcx, rax
    rcx = t79;

    // 0x18174e763: xor r11, r9
    r11 = t80;

    // 0x18174e766: imul r11, rsi
    r11 = t81;

    // 0x18174e76a: xor r11, rdx
    r11 = t82;

    // 0x18174e777: xor r9, r11
    r9 = t83;

    // 0x18174e77a: or r9, rcx
    r9 = t84;

    // 0x18174e787: mov rsi, r13
    rsi = v4997;

    // 0x18174e78a: xor rsi, rax
    rsi = t85;

    // 0x18174e78d: imul rsi, rax
    rsi = t86;

    // 0x18174e791: mov rcx, rsi
    rcx = v5580;

    // 0x18174e794: shr rcx, 0x3c
    rcx = t87;

    // 0x18174e798: mov r11, rsi
    r11 = v5580;

    // 0x18174e79b: shr r11, 0x20
    r11 = t88;

    // 0x18174e79f: shr r11, cl
    r11 = t89;

    // 0x18174e7a2: xor r11, rsi
    r11 = t90;

    // 0x18174e7a5: imul r11, rax
    r11 = t91;

    // 0x18174e7a9: xor r11, rdx
    r11 = t92;

    // 0x18174e7b6: xor rcx, r11
    rcx = t93;

    // 0x18174e7b9: imul rdi, rbx
    rdi = t94;

    // 0x18174e7c7: mov r10, qword ptr [rbp - 8]
    r10 = v3778;

    // 0x18174e7d1: lea rax, [r14 + rdi]
    rax = t95;

    // 0x18174e7d5: add rax, r15
    rax = t96;

    // 0x18174e7e2: sub rsi, rax
    rsi = t97;

    // 0x18174e7e9: imul rsi, r11
    rsi = v5683;

    // 0x18174e7ed: mov r12, r11
    r12 = v5691;

    // 0x18174e7f0: or rcx, r9
    rcx = t98;

    // 0x18174e7fa: mov r9, qword ptr [rbp - 0x10]
    r9 = v4340;

    // 0x18174e80c: sete r11b
    r11 = t99;

    // 0x18174e810: and r11d, r10d
    r11 = t100;

    // 0x18174e81d: xor r8, r13
    r8 = t101;

    // 0x18174e820: imul r8, r13
    r8 = t102;

    // 0x18174e824: mov rcx, r8
    rcx = v5744;

    // 0x18174e827: shr rcx, 0x3c
    rcx = t103;

    // 0x18174e82b: mov r10, r8
    r10 = v5744;

    // 0x18174e82e: shr r10, 0x20
    r10 = t104;

    // 0x18174e832: shr r10, cl
    r10 = t105;

    // 0x18174e835: xor r10, r8
    r10 = t106;

    // 0x18174e838: imul r10, r13
    r10 = t107;

    // 0x18174e83c: xor r10, rdx
    r10 = t108;

    // 0x18174e843: mov rcx, r10
    rcx = v5784;

    // 0x18174e846: sub rcx, r15
    rcx = t109;

    // 0x18174e849: sub rcx, r14
    rcx = t110;

    // 0x18174e84c: sub rcx, rdi
    rcx = t111;

    // 0x18174e84f: sub rcx, rsi
    rcx = t112;

    // 0x18174e85c: add rdx, rcx
    rdx = t113;

    // 0x18174e85f: add rax, qword ptr [rbp - 0x58]
    rax = t114;

    // 0x18174e863: add rax, rsi
    rax = t115;

    // 0x18174e870: add rcx, rax
    rcx = t116;

    // 0x18174e873: imul rdx, r11
    rdx = t117;

    // 0x18174e877: add rcx, rdx
    rcx = t118;

    // 0x18174e87a: mov rsi, rcx
    rsi = v5876;

    // 0x18174e884: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3094;

    // 0x18174e896: mov rdx, r12
    rdx = v5697;

    // 0x18174e899: mov r15, r12
    r15 = v5697;

    // 0x18174e89c: or rdx, r10
    rdx = v5919;

    // 0x18174e89f: or rdx, qword ptr [rbp - 0x98]
    rdx = v5923;

    // 0x18174e8a9: mov rax, qword ptr [rbp - 0xa8]
    rax = v2805;

    // 0x18174e8b0: sub rax, rdi
    rax = v5939;

    // 0x18174e8b3: or rdx, r11
    rdx = t119;

    // 0x18174e8b6: mov r9, qword ptr [rbp - 0x18]
    r9 = v5298;

    // 0x18174e8ba: or rdx, r9
    rdx = t120;

    // 0x18174e8bd: imul rdx, rax
    rdx = t121;

    // 0x18174e8c1: add rdx, rdi
    rdx = v5965;

    // 0x18174e8c4: mov rax, qword ptr [rbp - 0x20]
    rax = v2673;

    // 0x18174e8cf: or r10, rcx
    r10 = v5899;

    // 0x18174e8d2: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2818;

    // 0x18174e8d9: mov rax, qword ptr [rbp - 0x80]
    rax = v4050;

    // 0x18174e8dd: sub rcx, rax
    rcx = t122;

    // 0x18174e8e4: mov r12, qword ptr [rbp - 0x38]
    r12 = v4518;

    // 0x18174e8eb: mov rdx, r9
    rdx = v5956;

    // 0x18174e8ee: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5222;

    // 0x18174e8f2: or rdx, rsi
    rdx = t123;

    // 0x18174e8f5: or r10, r15
    r10 = v5921;

    // 0x18174e8f8: mov r13, r11
    r13 = v5728;

    // 0x18174e8fb: or r10, r11
    r10 = t124;

    // 0x18174e8fe: or r10, rdx
    r10 = t125;

    // 0x18174e901: mov r11, r15
    r11 = v5921;

    // 0x18174e904: or r11, r13
    r11 = t126;

    // 0x18174e907: or r11, rdx
    r11 = t127;

    // 0x18174e90a: mov r14, qword ptr [rbp - 0x70]
    r14 = v4824;

    // 0x18174e90e: or rdx, r14
    rdx = v6035;

    // 0x18174e911: or rdx, r8
    rdx = v6083;

    // 0x18174e914: mov rdi, rdx
    rdi = v6090;

    // 0x18174e917: imul rdi, rcx
    rdi = t128;

    // 0x18174e91b: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2956;

    // 0x18174e91f: sub rbx, rax
    rbx = t129;

    // 0x18174e922: lea r9, [rdi + rax]
    r9 = t130;

    // 0x18174e926: sub rbx, rdi
    rbx = t131;

    // 0x18174e929: sub rcx, rdi
    rcx = t132;

    // 0x18174e92c: imul rbx, r15
    rbx = v6115;

    // 0x18174e930: add r9, rbx
    r9 = t133;

    // 0x18174e933: sub rcx, rbx
    rcx = t134;

    // 0x18174e936: imul rcx, r13
    rcx = t135;

    // 0x18174e93a: add rcx, r9
    rcx = t136;

    // 0x18174e93d: mov rax, qword ptr [rbp - 0x20]
    rax = v2673;

    // 0x18174e945: mov r9, qword ptr [rbp - 0x100]
    r9 = v2833;

    // 0x18174e94c: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v3008;

    // 0x18174e953: sub r9, rbx
    r9 = t137;

    // 0x18174e956: or r8, r14
    r8 = v6081;

    // 0x18174e95d: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2995;

    // 0x18174e961: sub rdi, rbx
    rdi = t138;

    // 0x18174e964: sub rdi, r8
    rdi = v6201;

    // 0x18174e967: mov rcx, rsi
    rcx = v6033;

    // 0x18174e96a: imul rdi, rsi
    rdi = v6209;

    // 0x18174e96e: add rdi, r8
    rdi = v6219;

    // 0x18174e971: add rbx, rdi
    rbx = t139;

    // 0x18174e974: sub r9, rdi
    r9 = t140;

    // 0x18174e977: mov r8, r9
    r8 = v6239;

    // 0x18174e97a: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5298;

    // 0x18174e97e: imul r8, rsi
    r8 = t141;

    // 0x18174e982: add rbx, r8
    rbx = t142;

    // 0x18174e985: add rdi, r8
    rdi = t143;

    // 0x18174e988: sub r9, r8
    r9 = t144;

    // 0x18174e98b: neg rdi
    rdi = t145;

    // 0x18174e98e: imul rdi, r15
    rdi = v6279;

    // 0x18174e992: add rbx, rdi
    rbx = t146;

    // 0x18174e995: sub r9, rdi
    r9 = t147;

    // 0x18174e998: imul r9, r13
    r9 = t148;

    // 0x18174e99c: add r9, rbx
    r9 = t149;

    // 0x18174e9a3: mov rbx, qword ptr [rbp - 0x110]
    rbx = v2846;

    // 0x18174e9aa: mov rax, qword ptr [rbp - 0xb0]
    rax = v3506;

    // 0x18174e9b1: sub rbx, rax
    rbx = t150;

    // 0x18174e9be: add rbx, rdi
    rbx = t151;

    // 0x18174e9c5: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3554;

    // 0x18174e9cc: sub r9, r12
    r9 = v6356;

    // 0x18174e9cf: imul r9, qword ptr [rbp - 0x40]
    r9 = v6358;

    // 0x18174e9d4: add r9, r12
    r9 = v6366;

    // 0x18174e9f2: xor r12, qword ptr [rbp - 0xf8]
    r12 = t152;

    // 0x18174e9ff: add r12, rdi
    r12 = t153;

    // 0x18174ea02: add rdi, qword ptr [rbp - 0x60]
    rdi = v6412;

    // 0x18174ea06: sub rbx, r9
    rbx = t154;

    // 0x18174ea09: mov r8, rbx
    r8 = v6436;

    // 0x18174ea10: sub r12, r8
    r12 = v6420;

    // 0x18174ea13: imul r12, rcx
    r12 = v6450;

    // 0x18174ea17: sub rdi, r8
    rdi = v6428;

    // 0x18174ea1a: add r8, r12
    r8 = v6458;

    // 0x18174ea1d: sub rdi, r12
    rdi = t155;

    // 0x18174ea27: sub rbx, r8
    rbx = t156;

    // 0x18174ea2a: add r9, r8
    r9 = t157;

    // 0x18174ea2d: mov r8, rbx
    r8 = v6494;

    // 0x18174ea30: imul r8, rsi
    r8 = t158;

    // 0x18174ea34: sub rdi, r8
    rdi = t159;

    // 0x18174ea37: sub rbx, r8
    rbx = t160;

    // 0x18174ea3a: add r9, r8
    r9 = t161;

    // 0x18174ea3d: imul rdi, r15
    rdi = v6516;

    // 0x18174ea41: sub rbx, rdi
    rbx = t162;

    // 0x18174ea44: add r9, rdi
    r9 = t163;

    // 0x18174ea47: mov r12, r13
    r12 = v6049;

    // 0x18174ea4a: imul rbx, r13
    rbx = t164;

    // 0x18174ea4e: add r9, rbx
    r9 = t165;

    // 0x18174ea51: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2673;

    // 0x18174ea5c: mov r8, qword ptr [rbp - 0x118]
    r8 = v2969;

    // 0x18174ea63: mov rax, qword ptr [rbp - 0xa0]
    rax = v4007;

    // 0x18174ea6a: sub r8, rax
    r8 = t166;

    // 0x18174ea6d: imul rdx, r8
    rdx = t167;

    // 0x18174ea71: mov r9, qword ptr [rbp - 0x120]
    r9 = v2982;

    // 0x18174ea7b: lea rdi, [rdx + rax]
    rdi = t168;

    // 0x18174ea7f: sub r9, rdx
    r9 = t169;

    // 0x18174ea82: sub r8, rdx
    r8 = t170;

    // 0x18174ea85: imul r9, r15
    r9 = v6615;

    // 0x18174ea89: mov r13, r15
    r13 = v5921;

    // 0x18174ea8c: add rdi, r9
    rdi = t171;

    // 0x18174ea8f: sub r8, r9
    r8 = t172;

    // 0x18174ea92: imul r8, r12
    r8 = t173;

    // 0x18174ea96: add r8, rdi
    r8 = t174;

    // 0x18174ea99: mov rax, rsi
    rax = v6574;

    // 0x18174eaa3: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2995;

    // 0x18174eaa7: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3526;

    // 0x18174eaae: sub rdi, rcx
    rdi = t175;

    // 0x18174eabb: add rdx, rdi
    rdx = t176;

    // 0x18174eabe: mov rsi, r14
    rsi = v6081;

    // 0x18174eac1: or r10, r14
    r10 = v6058;

    // 0x18174eac4: imul r10, rdx
    r10 = t177;

    // 0x18174ead5: add rdx, r10
    rdx = t178;

    // 0x18174eadf: mov r14, rax
    r14 = v6665;

    // 0x18174eae2: mov rax, qword ptr [rbp - 0x48]
    rax = v3021;

    // 0x18174eae6: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3293;

    // 0x18174eafd: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3799;

    // 0x18174eb11: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4518;

    // 0x18174eb2b: mov rcx, r9
    rcx = v6768;

    // 0x18174eb2e: sub rcx, rdi
    rcx = v6794;

    // 0x18174eb3e: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4706;

    // 0x18174eb42: imul r9, rbx
    r9 = v6806;

    // 0x18174eb46: or r11, rsi
    r11 = v6074;

    // 0x18174eb49: mov r15, rsi
    r15 = v6700;

    // 0x18174eb4c: sub r8, rdi
    r8 = v6758;

    // 0x18174eb52: imul r8, r11
    r8 = t179;

    // 0x18174eb56: add rdi, qword ptr [rbp - 0x108]
    rdi = v3360;

    // 0x18174eb60: add rdi, r8
    rdi = t180;

    // 0x18174eb6a: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4355;

    // 0x18174eb71: mov rdi, qword ptr [rbp - 0x78]
    rdi = v5329;

    // 0x18174eb75: sub rdi, rcx
    rdi = t181;

    // 0x18174eb82: add rsi, rdi
    rsi = t182;

    // 0x18174eb85: mov r10, qword ptr [rbp - 0x18]
    r10 = v5298;

    // 0x18174eb89: imul rsi, r10
    rsi = t183;

    // 0x18174eb8d: mov rdi, qword ptr [rbp - 8]
    rdi = v5784;

    // 0x18174eb91: sub rdi, rcx
    rdi = t184;

    // 0x18174eb94: sub rdi, rsi
    rdi = t185;

    // 0x18174eb97: mov r8, rdi
    r8 = v6922;

    // 0x18174eba4: add rdi, r8
    rdi = t186;

    // 0x18174ebab: add rcx, rsi
    rcx = t187;

    // 0x18174ebb8: add rsi, rcx
    rsi = t188;

    // 0x18174ebbb: imul rdi, r12
    rdi = t189;

    // 0x18174ebbf: add rsi, rdi
    rsi = t190;

    // 0x18174ebd3: add rsi, rdx
    rsi = v6991;

    // 0x18174ebd6: imul rsi, rbx
    rsi = v6993;

    // 0x18174ebee: sub rdx, rdi
    rdx = v7005;

    // 0x18174ebfe: imul r8, qword ptr [rbp - 0x28]
    r8 = v7037;

    // 0x18174ec13: imul r9, r10
    r9 = t191;

    // 0x18174ec17: sub rdx, r9
    rdx = t192;

    // 0x18174ec24: add r10, rdx
    r10 = t193;

    // 0x18174ec27: imul r10, r13
    r10 = v7081;

    // 0x18174ec2b: sub rdx, r10
    rdx = t194;

    // 0x18174ec38: add rbx, rdx
    rbx = t195;

    // 0x18174ec3b: imul rbx, r12
    rbx = t196;

    // 0x18174ec3f: add rax, qword ptr [rbp - 0xd0]
    rax = v2831;

    // 0x18174ec49: add rax, rdi
    rax = v7123;

    // 0x18174ec4f: add rax, r9
    rax = t197;

    // 0x18174ec52: add rax, r10
    rax = t198;

    // 0x18174ec55: add rax, rbx
    rax = t199;

    // 0x18174ec62: add rdx, rax
    rdx = t200;

    // 0x18174ec65: add rdx, qword ptr [rbp - 0x10]
    rdx = t201;

    // 0x18174ec69: mov r12, r14
    r12 = v6742;

    // 0x18174ec73: pop rbp
    rbp = v2057;

    // 0x1803d240b: mov rsp, r12
    rsp = v7189;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5969;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6155;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6311;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6566;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6657;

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
    rsi = v6723;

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
    rax = v6865;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7233;

    // 0x18014a178: mov rax, rcx
    rax = v7231;

    // 0x18014a185: mov rsi, rcx
    rsi = v7231;

    // 0x18014a188: imul rsi, r11
    rsi = t202;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7339;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t203;

    // 0x18014a193: mov rcx, rsi
    rcx = v7339;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t204;

    // 0x18014a19a: shr rdx, cl
    rdx = t205;

    // 0x18014a19d: xor rdx, rsi
    rdx = t206;

    // 0x18014a1a0: imul rdx, r11
    rdx = t207;

    // 0x18014a1a4: xor rdx, rax
    rdx = t208;

    // 0x18014a1b1: imul rax, rdx
    rax = t209;

    // 0x18014a1bf: xor rcx, rax
    rcx = t210;

    // 0x18014a1d1: imul rdx, rax
    rdx = t211;

    // 0x18014a1df: xor rsi, rdx
    rsi = t212;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7394;

    // 0x18014a1ea: mov rax, r11
    rax = v7424;

    // 0x18014a1ed: mul r10
    rax = t213;
    rdx = t214;

    // 0x18014a1f0: div r8
    rax = t215;
    rdx = t216;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t217;
    *(uint8_t*)0x7fff001fee4e = t218;
    *(uint8_t*)0x7fff001fee4d = t219;
    *(uint8_t*)0x7fff001fee4c = t220;
    *(uint8_t*)0x7fff001fee4b = t221;
    *(uint8_t*)0x7fff001fee4a = t222;
    *(uint8_t*)0x7fff001fee49 = t223;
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
    *(uint8_t*)0x7fff001fee7f = t224;
    *(uint8_t*)0x7fff001fee7e = t225;
    *(uint8_t*)0x7fff001fee7d = t226;
    *(uint8_t*)0x7fff001fee7c = t227;
    *(uint8_t*)0x7fff001fee7b = t228;
    *(uint8_t*)0x7fff001fee7a = t229;
    *(uint8_t*)0x7fff001fee79 = t230;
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
    *(uint8_t*)0x7fff001fee27 = t231;
    *(uint8_t*)0x7fff001fee26 = t232;
    *(uint8_t*)0x7fff001fee25 = t233;
    *(uint8_t*)0x7fff001fee24 = t234;
    *(uint8_t*)0x7fff001fee23 = t235;
    *(uint8_t*)0x7fff001fee22 = t236;
    *(uint8_t*)0x7fff001fee21 = t237;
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
    *(uint8_t*)0x7fff001feebf = t238;
    *(uint8_t*)0x7fff001feebe = t239;
    *(uint8_t*)0x7fff001feebd = t240;
    *(uint8_t*)0x7fff001feebc = t241;
    *(uint8_t*)0x7fff001feebb = t242;
    *(uint8_t*)0x7fff001feeba = t243;
    *(uint8_t*)0x7fff001feeb9 = t244;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t245;
    *(uint8_t*)0x7fff001feec6 = t246;
    *(uint8_t*)0x7fff001feec5 = t247;
    *(uint8_t*)0x7fff001feec4 = t248;
    *(uint8_t*)0x7fff001feec3 = t249;
    *(uint8_t*)0x7fff001feec2 = t250;
    *(uint8_t*)0x7fff001feec1 = t251;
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
    *(uint8_t*)0x7fff001feee7 = t252;
    *(uint8_t*)0x7fff001feee6 = t253;
    *(uint8_t*)0x7fff001feee5 = t254;
    *(uint8_t*)0x7fff001feee4 = t255;
    *(uint8_t*)0x7fff001feee3 = t256;
    *(uint8_t*)0x7fff001feee2 = t257;
    *(uint8_t*)0x7fff001feee1 = t258;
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
    *(uint8_t*)0x7fff001feeff = t259;
    *(uint8_t*)0x7fff001feefe = t260;
    *(uint8_t*)0x7fff001feefd = t261;
    *(uint8_t*)0x7fff001feefc = t262;
    *(uint8_t*)0x7fff001feefb = t263;
    *(uint8_t*)0x7fff001feefa = t264;
    *(uint8_t*)0x7fff001feef9 = t265;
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
    *(uint8_t*)0x7fff001fef0f = t266;
    *(uint8_t*)0x7fff001fef0e = t267;
    *(uint8_t*)0x7fff001fef0d = t268;
    *(uint8_t*)0x7fff001fef0c = t269;
    *(uint8_t*)0x7fff001fef0b = t270;
    *(uint8_t*)0x7fff001fef0a = t271;
    *(uint8_t*)0x7fff001fef09 = t272;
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
    *(uint8_t*)0x7fff001fef37 = t273;
    *(uint8_t*)0x7fff001fef36 = t274;
    *(uint8_t*)0x7fff001fef35 = t275;
    *(uint8_t*)0x7fff001fef34 = t276;
    *(uint8_t*)0x7fff001fef33 = t277;
    *(uint8_t*)0x7fff001fef32 = t278;
    *(uint8_t*)0x7fff001fef31 = t279;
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
    *(uint8_t*)0x7fff001fef67 = t280;
    *(uint8_t*)0x7fff001fef66 = t281;
    *(uint8_t*)0x7fff001fef65 = t282;
    *(uint8_t*)0x7fff001fef64 = t283;
    *(uint8_t*)0x7fff001fef63 = t284;
    *(uint8_t*)0x7fff001fef62 = t285;
    *(uint8_t*)0x7fff001fef61 = t286;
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
    *(uint8_t*)0x7fff001fef7f = t287;
    *(uint8_t*)0x7fff001fef7e = t288;
    *(uint8_t*)0x7fff001fef7d = t289;
    *(uint8_t*)0x7fff001fef7c = t290;
    *(uint8_t*)0x7fff001fef7b = t291;
    *(uint8_t*)0x7fff001fef7a = t292;
    *(uint8_t*)0x7fff001fef79 = t293;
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
    *(uint8_t*)0x7fff001fefbf = t294;
    *(uint8_t*)0x7fff001fefbe = t295;
    *(uint8_t*)0x7fff001fefbd = t296;
    *(uint8_t*)0x7fff001fefbc = t297;
    *(uint8_t*)0x7fff001fefbb = t298;
    *(uint8_t*)0x7fff001fefba = t299;
    *(uint8_t*)0x7fff001fefb9 = t300;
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

    // 0x1803b2dcf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18100d5f7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18100d608: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18174de1e: push rbp
    *(uint8_t*)0x7fff001fee37 = t294;
    *(uint8_t*)0x7fff001fee36 = t295;
    *(uint8_t*)0x7fff001fee35 = t296;
    *(uint8_t*)0x7fff001fee34 = t297;
    *(uint8_t*)0x7fff001fee33 = t298;
    *(uint8_t*)0x7fff001fee32 = t299;
    *(uint8_t*)0x7fff001fee31 = t300;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18174de2d: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xa4;
    *(uint8_t*)0x7fff001fedde = 0x5f;
    *(uint8_t*)0x7fff001feddd = 0x13;
    *(uint8_t*)0x7fff001feddc = 0x66;
    *(uint8_t*)0x7fff001feddb = 0x7a;
    *(uint8_t*)0x7fff001fedda = 0x72;
    *(uint8_t*)0x7fff001fedd9 = 0x1e;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x18174de36: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t301;
    *(uint8_t*)0x7fff001fed8e = t302;
    *(uint8_t*)0x7fff001fed8d = t303;
    *(uint8_t*)0x7fff001fed8c = t304;
    *(uint8_t*)0x7fff001fed8b = t305;
    *(uint8_t*)0x7fff001fed8a = t306;
    *(uint8_t*)0x7fff001fed89 = t307;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x18174de42: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t308;
    *(uint8_t*)0x7fff001fed4e = t309;
    *(uint8_t*)0x7fff001fed4d = t310;
    *(uint8_t*)0x7fff001fed4c = t311;
    *(uint8_t*)0x7fff001fed4b = t312;
    *(uint8_t*)0x7fff001fed4a = t313;
    *(uint8_t*)0x7fff001fed49 = t314;
    *(uint64_t*)0x7fff001fed48 = v2818;

    // 0x18174de53: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t315;
    *(uint8_t*)0x7fff001fed36 = t316;
    *(uint8_t*)0x7fff001fed35 = t317;
    *(uint8_t*)0x7fff001fed34 = t318;
    *(uint8_t*)0x7fff001fed33 = t319;
    *(uint8_t*)0x7fff001fed32 = t320;
    *(uint8_t*)0x7fff001fed31 = t321;
    *(uint64_t*)0x7fff001fed30 = v2833;

    // 0x18174de62: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t322;
    *(uint8_t*)0x7fff001fed26 = t323;
    *(uint8_t*)0x7fff001fed25 = t324;
    *(uint8_t*)0x7fff001fed24 = t325;
    *(uint8_t*)0x7fff001fed23 = t326;
    *(uint8_t*)0x7fff001fed22 = t327;
    *(uint8_t*)0x7fff001fed21 = t328;
    *(uint64_t*)0x7fff001fed20 = v2846;

    // 0x18174de74: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xee;
    *(uint64_t*)0x7fff001fee10 = v2673;

    // 0x18174de8c: cmp r12, rax
    *(bytes<0>*)<sym> = 0x48d3d9738e3b8583;

    // 0x18174de92: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2893;

    // 0x18174dea5: cmp r12, rax
    *(bytes<0>*)<sym> = 0x48d3d9738e3b8584;

    // 0x18174deb9: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t329;
    *(uint8_t*)0x7fff001fed3e = t330;
    *(uint8_t*)0x7fff001fed3d = t331;
    *(uint8_t*)0x7fff001fed3c = t332;
    *(uint8_t*)0x7fff001fed3b = t333;
    *(uint8_t*)0x7fff001fed3a = t334;
    *(uint8_t*)0x7fff001fed39 = t335;
    *(uint64_t*)0x7fff001fed38 = v2859;

    // 0x18174ded5: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t336;
    *(uint8_t*)0x7fff001fee06 = t337;
    *(uint8_t*)0x7fff001fee05 = t338;
    *(uint8_t*)0x7fff001fee04 = t339;
    *(uint8_t*)0x7fff001fee03 = t340;
    *(uint8_t*)0x7fff001fee02 = t341;
    *(uint8_t*)0x7fff001fee01 = t342;
    *(uint64_t*)0x7fff001fee00 = v2956;

    // 0x18174dee0: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t343;
    *(uint8_t*)0x7fff001fed1e = t344;
    *(uint8_t*)0x7fff001fed1d = t345;
    *(uint8_t*)0x7fff001fed1c = t346;
    *(uint8_t*)0x7fff001fed1b = t347;
    *(uint8_t*)0x7fff001fed1a = t348;
    *(uint8_t*)0x7fff001fed19 = t349;
    *(uint64_t*)0x7fff001fed18 = v2969;

    // 0x18174deee: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x60;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x4;
    *(uint64_t*)0x7fff001fed10 = v2982;

    // 0x18174defc: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t350;
    *(uint8_t*)0x7fff001fede6 = t351;
    *(uint8_t*)0x7fff001fede5 = t352;
    *(uint8_t*)0x7fff001fede4 = t353;
    *(uint8_t*)0x7fff001fede3 = t354;
    *(uint8_t*)0x7fff001fede2 = t355;
    *(uint8_t*)0x7fff001fede1 = t356;
    *(uint64_t*)0x7fff001fede0 = v2995;

    // 0x18174df07: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t357;
    *(uint8_t*)0x7fff001fed46 = t358;
    *(uint8_t*)0x7fff001fed45 = t359;
    *(uint8_t*)0x7fff001fed44 = t360;
    *(uint8_t*)0x7fff001fed43 = t361;
    *(uint8_t*)0x7fff001fed42 = t362;
    *(uint8_t*)0x7fff001fed41 = t363;
    *(uint64_t*)0x7fff001fed40 = v3008;

    // 0x18174df38: cmp rax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18174df54: cmp r12, rax
    *(bytes<0>*)<sym> = 0x777a925eb7fc5efb;

    // 0x18174df5b: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3094;

    // 0x18174df6e: cmp r12, r10
    *(bytes<0>*)<sym> = 0x777a925eb7fc5efc;

    // 0x18174df85: cmp r10, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18174dfeb: mov qword ptr [r9 + r8], r10
    *(uint64_t*)0x7fff001fed08 = v3268;

    // 0x18174e00f: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x69;
    *(uint8_t*)0x7fff001fed56 = 0x1a;
    *(uint8_t*)0x7fff001fed55 = 0xb1;
    *(uint8_t*)0x7fff001fed54 = 0x74;
    *(uint8_t*)0x7fff001fed53 = 0x6c;
    *(uint8_t*)0x7fff001fed52 = 0x34;
    *(uint8_t*)0x7fff001fed51 = 0x95;
    *(uint64_t*)0x7fff001fed50 = v3293;

    // 0x18174e03e: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x15;
    *(uint8_t*)0x7fff001fed2e = 0xa7;
    *(uint8_t*)0x7fff001fed2d = 0x26;
    *(uint8_t*)0x7fff001fed2c = 0xb5;
    *(uint8_t*)0x7fff001fed2b = 0x96;
    *(uint8_t*)0x7fff001fed2a = 0x18;
    *(uint8_t*)0x7fff001fed29 = 0xba;
    *(uint64_t*)0x7fff001fed28 = v3360;

    // 0x18174e048: mov qword ptr [rsi + rdx], r8
    *(uint64_t*)0x7fff001fed08 = v3379;

    // 0x18174e0b0: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0xe6;
    *(uint8_t*)0x7fff001fed86 = 0x3c;
    *(uint8_t*)0x7fff001fed85 = 0x2b;
    *(uint8_t*)0x7fff001fed84 = 0x19;
    *(uint8_t*)0x7fff001fed83 = 0xad;
    *(uint8_t*)0x7fff001fed82 = 0xf;
    *(uint8_t*)0x7fff001fed81 = 0xd8;
    *(uint64_t*)0x7fff001fed80 = v3506;

    // 0x18174e0c4: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0xa0;
    *(uint8_t*)0x7fff001fed5e = 0xe2;
    *(uint8_t*)0x7fff001fed5d = 0x3;
    *(uint8_t*)0x7fff001fed5c = 0xb6;
    *(uint8_t*)0x7fff001fed5b = 0x66;
    *(uint8_t*)0x7fff001fed5a = 0xb2;
    *(uint8_t*)0x7fff001fed59 = 0xcc;
    *(uint64_t*)0x7fff001fed58 = v3526;

    // 0x18174e0db: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x22;
    *(uint8_t*)0x7fff001fed76 = 0x9e;
    *(uint8_t*)0x7fff001fed75 = 0x99;
    *(uint8_t*)0x7fff001fed74 = 0xd0;
    *(uint8_t*)0x7fff001fed73 = 0x31;
    *(uint8_t*)0x7fff001fed72 = 0x6c;
    *(uint8_t*)0x7fff001fed71 = 0x93;
    *(uint64_t*)0x7fff001fed70 = v3554;

    // 0x18174e0f6: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x8f;
    *(uint8_t*)0x7fff001fed6e = 0x9e;
    *(uint8_t*)0x7fff001fed6d = 0x41;
    *(uint8_t*)0x7fff001fed6c = 0xc0;
    *(uint8_t*)0x7fff001fed6b = 0xf9;
    *(uint8_t*)0x7fff001fed6a = 0x82;
    *(uint8_t*)0x7fff001fed69 = 0xf5;
    *(uint64_t*)0x7fff001fed68 = v3581;

    // 0x18174e10a: mov qword ptr [r9 + rdx], r8
    *(uint8_t*)0x7fff001fed0f = 0xb2;
    *(uint8_t*)0x7fff001fed0e = 0x3c;
    *(uint8_t*)0x7fff001fed0d = 0xdb;
    *(uint8_t*)0x7fff001fed0c = 0x91;
    *(uint8_t*)0x7fff001fed0b = 0x2a;
    *(uint8_t*)0x7fff001fed0a = 0xef;
    *(uint8_t*)0x7fff001fed09 = 0x89;
    *(uint64_t*)0x7fff001fed08 = v3600;

    // 0x18174e160: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x18a6db220dc9f606;

    // 0x18174e18d: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x7f;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xb6;
    *(uint64_t*)0x7fff001fed60 = v2831;

    // 0x18174e1bb: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0xa3;
    *(uint8_t*)0x7fff001fed7e = 0xbd;
    *(uint8_t*)0x7fff001fed7d = 0xa1;
    *(uint8_t*)0x7fff001fed7c = 0xbd;
    *(uint8_t*)0x7fff001fed7b = 0x36;
    *(uint8_t*)0x7fff001fed7a = 0x4f;
    *(uint8_t*)0x7fff001fed79 = 0x7e;
    *(uint64_t*)0x7fff001fed78 = v3799;

    // 0x18174e203: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v3778;

    // 0x18174e214: mov qword ptr [r8 + rdx], rsi
    *(uint8_t*)0x180320a0f = 0x0;
    *(uint8_t*)0x180320a0e = 0x0;
    *(uint8_t*)0x180320a0d = 0x0;
    *(uint8_t*)0x180320a0c = 0x0;
    *(uint8_t*)0x180320a0b = 0x0;
    *(uint8_t*)0x180320a0a = 0x0;
    *(uint8_t*)0x180320a09 = 0x0;
    *(uint64_t*)0x180320a08 = v3902;

    // 0x18174e26d: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0xb2;
    *(uint8_t*)0x7fff001fed96 = 0x3c;
    *(uint8_t*)0x7fff001fed95 = 0xdb;
    *(uint8_t*)0x7fff001fed94 = 0x91;
    *(uint8_t*)0x7fff001fed93 = 0x2a;
    *(uint8_t*)0x7fff001fed92 = 0xef;
    *(uint8_t*)0x7fff001fed91 = 0x89;
    *(uint64_t*)0x7fff001fed90 = v4007;

    // 0x18174e359: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0xb2;
    *(uint8_t*)0x7fff001fedb6 = 0x3c;
    *(uint8_t*)0x7fff001fedb5 = 0xdb;
    *(uint8_t*)0x7fff001fedb4 = 0x91;
    *(uint8_t*)0x7fff001fedb3 = 0x2a;
    *(uint8_t*)0x7fff001fedb2 = 0xef;
    *(uint8_t*)0x7fff001fedb1 = 0x89;
    *(uint64_t*)0x7fff001fedb0 = v4050;

    // 0x18174e390: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v4340;

    // 0x18174e397: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x7f;
    *(uint8_t*)0x7fff001feda6 = 0xd6;
    *(uint8_t*)0x7fff001feda5 = 0x75;
    *(uint8_t*)0x7fff001feda4 = 0x82;
    *(uint8_t*)0x7fff001feda3 = 0xb8;
    *(uint8_t*)0x7fff001feda2 = 0xfc;
    *(uint8_t*)0x7fff001feda1 = 0x84;
    *(uint64_t*)0x7fff001feda0 = v4355;

    // 0x18174e3ee: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe6f6f336897741c6;

    // 0x18174e423: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4518;

    // 0x18174e4c0: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4706;

    // 0x18174e4da: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3021;

    // 0x18174e50d: cmp r10, rax
    *(bytes<0>*)<sym> = 0x62d3b6860d79e23c;

    // 0x18174e520: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4824;

    // 0x18174e66c: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5222;

    // 0x18174e6a5: and r9d, edi
    *(bytes<0>*)<sym> = t364;

    // 0x18174e6ab: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t365;
    *(uint8_t*)0x7fff001fee1e = t366;
    *(uint8_t*)0x7fff001fee1d = t367;
    *(uint8_t*)0x7fff001fee1c = t368;
    *(uint8_t*)0x7fff001fee1b = t369;
    *(uint8_t*)0x7fff001fee1a = t370;
    *(uint8_t*)0x7fff001fee19 = t371;
    *(uint64_t*)0x7fff001fee18 = v5298;

    // 0x18174e6b9: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t372;
    *(uint8_t*)0x7fff001fedbe = t373;
    *(uint8_t*)0x7fff001fedbd = t374;
    *(uint8_t*)0x7fff001fedbc = t375;
    *(uint8_t*)0x7fff001fedbb = t376;
    *(uint8_t*)0x7fff001fedba = t377;
    *(uint8_t*)0x7fff001fedb9 = t378;
    *(uint64_t*)0x7fff001fedb8 = v5329;

    // 0x18174e7bd: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0xfe;
    *(uint8_t*)0x7fff001fedce = 0x3b;
    *(uint8_t*)0x7fff001fedcd = 0x17;
    *(uint8_t*)0x7fff001fedcc = 0x8;
    *(uint8_t*)0x7fff001fedcb = 0x26;
    *(uint8_t*)0x7fff001fedca = 0xc9;
    *(uint8_t*)0x7fff001fedc9 = 0xc0;
    *(uint64_t*)0x7fff001fedc8 = v2874;

    // 0x18174e802: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5710;

    // 0x18174e810: and r11d, r10d
    *(bytes<0>*)<sym> = t379;

    // 0x18174e83f: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t380;
    *(uint8_t*)0x7fff001fee2e = t381;
    *(uint8_t*)0x7fff001fee2d = t382;
    *(uint8_t*)0x7fff001fee2c = t383;
    *(uint8_t*)0x7fff001fee2b = t384;
    *(uint8_t*)0x7fff001fee2a = t385;
    *(uint8_t*)0x7fff001fee29 = t386;
    *(uint64_t*)0x7fff001fee28 = v5784;

    // 0x18174e87d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t387;
    *(uint8_t*)0x7fff001fee26 = t388;
    *(uint8_t*)0x7fff001fee25 = t389;
    *(uint8_t*)0x7fff001fee24 = t390;
    *(uint8_t*)0x7fff001fee23 = t391;
    *(uint8_t*)0x7fff001fee22 = t392;
    *(uint8_t*)0x7fff001fee21 = t393;
    *(uint64_t*)0x7fff001fee20 = v5876;

    // 0x18174e8c8: mov qword ptr [rax], rsi
    *(uint8_t*)0x7fff001fee47 = t394;
    *(uint8_t*)0x7fff001fee46 = t395;
    *(uint8_t*)0x7fff001fee45 = t396;
    *(uint8_t*)0x7fff001fee44 = t397;
    *(uint8_t*)0x7fff001fee43 = t398;
    *(uint8_t*)0x7fff001fee42 = t399;
    *(uint8_t*)0x7fff001fee41 = t400;
    *(uint64_t*)0x7fff001fee40 = v5884;

    // 0x18174e8cb: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t401;
    *(uint8_t*)0x7fff001fee4e = t402;
    *(uint8_t*)0x7fff001fee4d = t403;
    *(uint8_t*)0x7fff001fee4c = t404;
    *(uint8_t*)0x7fff001fee4b = t405;
    *(uint8_t*)0x7fff001fee4a = t406;
    *(uint8_t*)0x7fff001fee49 = t407;
    *(uint64_t*)0x7fff001fee48 = v5969;

    // 0x18174e941: mov qword ptr [rax + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t408;
    *(uint8_t*)0x7fff001fee7e = t409;
    *(uint8_t*)0x7fff001fee7d = t410;
    *(uint8_t*)0x7fff001fee7c = t411;
    *(uint8_t*)0x7fff001fee7b = t412;
    *(uint8_t*)0x7fff001fee7a = t413;
    *(uint8_t*)0x7fff001fee79 = t414;
    *(uint64_t*)0x7fff001fee78 = v6155;

    // 0x18174e99f: mov qword ptr [rax + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t415;
    *(uint8_t*)0x7fff001feebe = t416;
    *(uint8_t*)0x7fff001feebd = t417;
    *(uint8_t*)0x7fff001feebc = t418;
    *(uint8_t*)0x7fff001feebb = t419;
    *(uint8_t*)0x7fff001feeba = t420;
    *(uint8_t*)0x7fff001feeb9 = t421;
    *(uint64_t*)0x7fff001feeb8 = v6311;

    // 0x18174ea55: mov qword ptr [rsi + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t422;
    *(uint8_t*)0x7fff001feec6 = t423;
    *(uint8_t*)0x7fff001feec5 = t424;
    *(uint8_t*)0x7fff001feec4 = t425;
    *(uint8_t*)0x7fff001feec3 = t426;
    *(uint8_t*)0x7fff001feec2 = t427;
    *(uint8_t*)0x7fff001feec1 = t428;
    *(uint64_t*)0x7fff001feec0 = v6566;

    // 0x18174ea9c: mov qword ptr [rsi + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t429;
    *(uint8_t*)0x7fff001fef0e = t430;
    *(uint8_t*)0x7fff001fef0d = t431;
    *(uint8_t*)0x7fff001fef0c = t432;
    *(uint8_t*)0x7fff001fef0b = t433;
    *(uint8_t*)0x7fff001fef0a = t434;
    *(uint8_t*)0x7fff001fef09 = t435;
    *(uint64_t*)0x7fff001fef08 = v6657;

    // 0x18174ead8: mov qword ptr [rax + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t436;
    *(uint8_t*)0x7fff001fef66 = t437;
    *(uint8_t*)0x7fff001fef65 = t438;
    *(uint8_t*)0x7fff001fef64 = t439;
    *(uint8_t*)0x7fff001fef63 = t440;
    *(uint8_t*)0x7fff001fef62 = t441;
    *(uint8_t*)0x7fff001fef61 = t442;
    *(uint64_t*)0x7fff001fef60 = v6723;

    // 0x18174eb63: mov qword ptr [r14 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t443;
    *(uint8_t*)0x7fff001fefb6 = t444;
    *(uint8_t*)0x7fff001fefb5 = t445;
    *(uint8_t*)0x7fff001fefb4 = t446;
    *(uint8_t*)0x7fff001fefb3 = t447;
    *(uint8_t*)0x7fff001fefb2 = t448;
    *(uint8_t*)0x7fff001fefb1 = t449;
    *(uint64_t*)0x7fff001fefb0 = v6865;

    // 0x18174ebc2: mov qword ptr [r14 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t450;
    *(uint8_t*)0x7fff001fefde = t451;
    *(uint8_t*)0x7fff001fefdd = t452;
    *(uint8_t*)0x7fff001fefdc = t453;
    *(uint8_t*)0x7fff001fefdb = t454;
    *(uint8_t*)0x7fff001fefda = t455;
    *(uint8_t*)0x7fff001fefd9 = t456;
    *(uint64_t*)0x7fff001fefd8 = v6972;

    // 0x1803d240e: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x24;
    *(uint64_t*)0x7fff001fee38 = 0x1803d2413;

    // 0x1803d241b: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x24;
    *(uint64_t*)0x7fff001feff8 = 0x1803d2420;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t457;
    *(uint8_t*)0x7fff001feff6 = t458;
    *(uint8_t*)0x7fff001feff5 = t459;
    *(uint8_t*)0x7fff001feff4 = t460;
    *(uint8_t*)0x7fff001feff3 = t461;
    *(uint8_t*)0x7fff001feff2 = t462;
    *(uint8_t*)0x7fff001feff1 = t463;
    *(uint64_t*)0x7fff001feff0 = v7259;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t464;
    *(uint8_t*)0x7fff001fefee = t465;
    *(uint8_t*)0x7fff001fefed = t466;
    *(uint8_t*)0x7fff001fefec = t467;
    *(uint8_t*)0x7fff001fefeb = t468;
    *(uint8_t*)0x7fff001fefea = t469;
    *(uint8_t*)0x7fff001fefe9 = t470;
    *(uint64_t*)0x7fff001fefe8 = v7217;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t471;
    *(uint8_t*)0x7fff001fefe6 = t472;
    *(uint8_t*)0x7fff001fefe5 = t473;
    *(uint8_t*)0x7fff001fefe4 = t474;
    *(uint8_t*)0x7fff001fefe3 = t475;
    *(uint8_t*)0x7fff001fefe2 = t476;
    *(uint8_t*)0x7fff001fefe1 = t477;
    *(uint64_t*)0x7fff001fefe0 = v7251;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7245;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t478;
```
