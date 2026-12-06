# Devirtualized pseudocode — chain bdll_1803ae7b5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ae7b5` |
| seed | `0xc76f9440bbf60bcb` |
| insns_emulated | `934` |
| expected_insns | `842` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 821 |
| raw mem_writes | 1161 |
| stmts after lifting | 1982 |
| constant-only writes before fold | 1057 |
| constant-only writes after fold  | 1057 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 489 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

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
    t1 = (v2852 - v2846)
    t2 = (v3168 - v2923)
    t3 = (v2850 - v2992)
    t4 = (v3660 - v3687)
    t5 = (v3702 + v3694)
    t6 = (v3687 + v2992)
    t7 = (v3716 + v3712)
    t8 = (v4259 ^ v4255)
    t9 = (v4261 * v4255)
   t10 = (v4272 >> 0x3c)
   t11 = (v4281 >> 0x20)
   t12 = (v4283 >> (zext<64>(extract<7:0>(v4274)) & 0x3f))
   t13 = (v4290 ^ v4268)
   t14 = (v4306 ^ v4304)
   t15 = (v4308 * v4304)
   t16 = (v4319 >> 0x3c)
   t17 = (v4328 >> 0x20)
   t18 = (v4330 >> (zext<64>(extract<7:0>(v4321)) & 0x3f))
   t19 = (v4297 * v4255)
   t20 = (v4337 ^ v4315)
   t21 = (v4348 * v4304)
   t22 = (v4344 ^ v4355)
   t23 = (v4368 ^ v4366)
   t24 = (v4370 * v4366)
   t25 = (v4381 >> 0x3c)
   t26 = (v4390 >> 0x20)
   t27 = (v4392 >> (zext<64>(extract<7:0>(v4383)) & 0x3f))
   t28 = (v4406 ^ v4359)
   t29 = (v4399 ^ v4377)
   t30 = (v4426 * v4366)
   t31 = (v4433 ^ v4355)
   t32 = (v4444 ^ v4437)
   t33 = (v4468 ^ v4466)
   t34 = (v4470 * v4466)
   t35 = (v4481 >> 0x3c)
   t36 = (v4490 >> 0x20)
   t37 = (v4492 >> (zext<64>(extract<7:0>(v4483)) & 0x3f))
   t38 = (v4499 ^ v4477)
   t39 = (v4506 * v4466)
   t40 = (v4513 ^ v4355)
   t41 = (v4524 ^ v4517)
   t42 = (v4628 | v4408)
   t43 = (v4630 | v4533)
   t44 = concat(0x0, ((v4649 == 1) ? 0x1 : 0x0))
   t45 = (v4657 ^ v4655)
   t46 = (v4659 * v4655)
   t47 = (v4670 >> 0x3c)
   t48 = (v4679 >> 0x20)
   t49 = (v4681 >> (zext<64>(extract<7:0>(v4672)) & 0x3f))
   t50 = zext<?>(v4710)
   t51 = (v4688 ^ v4666)
   t52 = (v4729 * v4655)
   t53 = (v4736 ^ v4355)
   t54 = (v4766 - v4758)
   t55 = (v4776 + v4768)
   t56 = (v4778 * v4711)
   t57 = (v4786 + v4758)
   t58 = (v4802 ^ v4798)
   t59 = (v4804 * v4798)
   t60 = (v4815 >> 0x3c)
   t61 = (v4824 >> 0x20)
   t62 = (v4826 >> (zext<64>(extract<7:0>(v4817)) & 0x3f))
   t63 = (v4842 ^ v4840)
   t64 = (v4844 * v4840)
   t65 = (v4855 >> 0x3c)
   t66 = (v4864 >> 0x20)
   t67 = (v4866 >> (zext<64>(extract<7:0>(v4857)) & 0x3f))
   t68 = (v4833 ^ v4811)
   t69 = (v4880 * v4798)
   t70 = (v4873 ^ v4851)
   t71 = (v4891 * v4840)
   t72 = (v4887 ^ v4898)
   t73 = (v4909 ^ v4902)
   t74 = (v4920 ^ v4918)
   t75 = (v4922 * v4918)
   t76 = (v4933 >> 0x3c)
   t77 = (v4942 >> 0x20)
   t78 = (v4944 >> (zext<64>(extract<7:0>(v4935)) & 0x3f))
   t79 = (v4951 ^ v4929)
   t80 = (v4958 * v4918)
   t81 = (v4965 ^ v4898)
   t82 = (v4976 ^ v4969)
   t83 = (v4987 ^ v4985)
   t84 = (v4989 * v4985)
   t85 = (v5000 >> 0x3c)
   t86 = (v5009 >> 0x20)
   t87 = (v5011 >> (zext<64>(extract<7:0>(v5002)) & 0x3f))
   t88 = (v4978 | v4911)
   t89 = (v5018 ^ v4996)
   t90 = (v5032 * v4985)
   t91 = (v5039 ^ v4898)
   t92 = (v5050 ^ v5043)
   t93 = (v5072 - v4790)
   t94 = (v5052 | v5025)
   t95 = concat(0x0, ((v5104 == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v5110)
   t97 = (v5131 ^ v5129)
   t98 = (v5133 * v5129)
   t99 = (v5144 >> 0x3c)
  t100 = (v5164 >> 0x20)
  t101 = (v5166 >> (zext<64>(extract<7:0>(v5146)) & 0x3f))
  t102 = (v5173 ^ v5140)
  t103 = (v5180 * v5129)
  t104 = (v5187 ^ v4898)
  t105 = (v5209 - v4790)
  t106 = (v5211 - v5095)
  t107 = (v5227 + v5219)
  t108 = (v5229 * v5111)
  t109 = (v5095 + v5424)
  t110 = (v5439 + v4790)
  t111 = (v5449 - v5441)
  t112 = (v5651 - v4790)
  t113 = (v5658 - v5095)
  t114 = (v5666 - v5424)
  t115 = (v5690 + v5682)
  t116 = (v5441 + v2792)
  t117 = (v5716 + v5708)
  t118 = (v5762 - v5583)
  t119 = (v5788 | v4596)
  t120 = (v5790 | v5082)
  t121 = (v5815 - v5780)
  t122 = (v5817 * v5808)
  t123 = (v5764 - v5840)
  t124 = (v5856 - v5780)
  t125 = (v5780 + v5825)
  t126 = (v5858 - v5825)
  t127 = (v5848 * v5876)
  t128 = (v5866 + v5878)
  t129 = (v5868 - v5878)
  t130 = (v5917 | v4446)
  t131 = (v5926 - v5928)
  t132 = concat(extract<63:8>(v5878), 0x0)
  t133 = concat(extract<63:8>(v5882), 0x3e)
  t134 = concat(extract<63:8>(v5878), 0x3e)
  t135 = concat(extract<63:8>(v4790), 0x0)
  t136 = zext<?>(v5958)
  t137 = (v5919 | v4408)
  t138 = concat(extract<63:8>(v5909), ((v5966 == 0) ? 0x1 : 0x0))
  t139 = zext<?>(v6033)
  t140 = (v6043 * v5930)
  t141 = (v6098 - v5928)
  t142 = (v6100 - v6052)
  t143 = (v6120 + v5928)
  t144 = (v6147 - v6149)
  t145 = (v6151 + v6159)
  t146 = (v6191 * v5808)
  t147 = (v6230 - v6226)
  t148 = (v6238 * v6050)
  t149 = (v6218 - v6226)
  t150 = (v6252 - v6246)
  t151 = (v6268 + v6260)
  t152 = (v6278 + v6226)
  t153 = (v6286 + v6246)
  t154 = (v6208 - v6336)
  t155 = (v6346 + v6338)
  t156 = (v6422 * v4711)
  t157 = (v6412 - v6430)
  t158 = (v6442 + v6434)
  t159 = (v6434 - v6454)
  t160 = (v6466 + v6458)
  t161 = (v6468 * v6250)
  t162 = (v6458 - v6476)
  t163 = (v6488 + v6480)
  t164 = (v6524 - v6526)
  t165 = (v6569 * v5790)
  t166 = (v6590 - v6577)
  t167 = (v6606 + v6598)
  t168 = (v6528 - v6620)
  t169 = (v6636 - v6540)
  t170 = (v6540 + v6577)
  t171 = (v6638 - v6577)
  t172 = (v6646 + v6616)
  t173 = (v6628 - v6616)
  t174 = (v6648 - v6616)
  t175 = (v6664 * v6680)
  t176 = (v6656 + v6682)
  t177 = (v6672 - v6682)
  t178 = (v6731 - v6729)
  t179 = (v6511 | v5808)
  t180 = (v6795 * v6778)
  t181 = (v6802 + v3215)
  t182 = (v6827 - v6825)
  t183 = (v6837 + v6829)
  t184 = (v6839 * v4711)
  t185 = (v6851 - v6825)
  t186 = (v6853 - v6847)
  t187 = (v6871 + v6869)
  t188 = (v6873 * v6680)
  t189 = (v6885 + v6847)
  t190 = (v6901 + v6893)
  t191 = (v6903 + v6881)
  t192 = (v6938 + v6930)
  t193 = (v6960 + v6430)
  t194 = (v6968 + v6454)
  t195 = (v6976 + v6476)
  t196 = (v7008 + v7000)
  t197 = (v7010 + v5743)
  t198 = (v7174 * v7172)
  t199 = (v7180 >> 0x20)
  t200 = (v7189 >> 0x3c)
  t201 = (v7182 >> (zext<64>(extract<7:0>(v7191)) & 0x3f))
  t202 = (v7198 ^ v7176)
  t203 = (v7205 * v7172)
  t204 = (v7212 ^ v7170)
  t205 = (v7223 * v7216)
  t206 = (v7229 ^ v7225)
  t207 = (v7216 * v7246)
  t208 = (v7252 ^ v7248)
  t209 = (v7271 * v7168)
  t210 = extract<127:64>((zext<?>(v7271) * zext<?>(v7168)))
  t211 = extract<63:0>(bvudiv(concat(v7274, v7273), zext<?>(v7060)))
  t212 = extract<63:0>(bvurem(concat(v7274, v7273), zext<?>(v7060)))
  t213 = extract<63:56>(v2059)
  t214 = extract<55:48>(v2059)
  t215 = extract<47:40>(v2059)
  t216 = extract<39:32>(v2059)
  t217 = extract<31:24>(v2059)
  t218 = extract<23:16>(v2059)
  t219 = extract<15:8>(v2059)
  t220 = extract<63:56>(v2050)
  t221 = extract<55:48>(v2050)
  t222 = extract<47:40>(v2050)
  t223 = extract<39:32>(v2050)
  t224 = extract<31:24>(v2050)
  t225 = extract<23:16>(v2050)
  t226 = extract<15:8>(v2050)
  t227 = extract<63:56>(v2056)
  t228 = extract<55:48>(v2056)
  t229 = extract<47:40>(v2056)
  t230 = extract<39:32>(v2056)
  t231 = extract<31:24>(v2056)
  t232 = extract<23:16>(v2056)
  t233 = extract<15:8>(v2056)
  t234 = extract<63:56>(v2048)
  t235 = extract<55:48>(v2048)
  t236 = extract<47:40>(v2048)
  t237 = extract<39:32>(v2048)
  t238 = extract<31:24>(v2048)
  t239 = extract<23:16>(v2048)
  t240 = extract<15:8>(v2048)
  t241 = extract<63:56>(v2049)
  t242 = extract<55:48>(v2049)
  t243 = extract<47:40>(v2049)
  t244 = extract<39:32>(v2049)
  t245 = extract<31:24>(v2049)
  t246 = extract<23:16>(v2049)
  t247 = extract<15:8>(v2049)
  t248 = extract<63:56>(v2055)
  t249 = extract<55:48>(v2055)
  t250 = extract<47:40>(v2055)
  t251 = extract<39:32>(v2055)
  t252 = extract<31:24>(v2055)
  t253 = extract<23:16>(v2055)
  t254 = extract<15:8>(v2055)
  t255 = extract<63:56>(v2054)
  t256 = extract<55:48>(v2054)
  t257 = extract<47:40>(v2054)
  t258 = extract<39:32>(v2054)
  t259 = extract<31:24>(v2054)
  t260 = extract<23:16>(v2054)
  t261 = extract<15:8>(v2054)
  t262 = extract<63:56>(v2051)
  t263 = extract<55:48>(v2051)
  t264 = extract<47:40>(v2051)
  t265 = extract<39:32>(v2051)
  t266 = extract<31:24>(v2051)
  t267 = extract<23:16>(v2051)
  t268 = extract<15:8>(v2051)
  t269 = extract<63:56>(v2247)
  t270 = extract<55:48>(v2247)
  t271 = extract<47:40>(v2247)
  t272 = extract<39:32>(v2247)
  t273 = extract<31:24>(v2247)
  t274 = extract<23:16>(v2247)
  t275 = extract<15:8>(v2247)
  t276 = extract<63:56>(v2058)
  t277 = extract<55:48>(v2058)
  t278 = extract<47:40>(v2058)
  t279 = extract<39:32>(v2058)
  t280 = extract<31:24>(v2058)
  t281 = extract<23:16>(v2058)
  t282 = extract<15:8>(v2058)
  t283 = extract<63:56>(v2053)
  t284 = extract<55:48>(v2053)
  t285 = extract<47:40>(v2053)
  t286 = extract<39:32>(v2053)
  t287 = extract<31:24>(v2053)
  t288 = extract<23:16>(v2053)
  t289 = extract<15:8>(v2053)
  t290 = extract<63:56>(v2057)
  t291 = extract<55:48>(v2057)
  t292 = extract<47:40>(v2057)
  t293 = extract<39:32>(v2057)
  t294 = extract<31:24>(v2057)
  t295 = extract<23:16>(v2057)
  t296 = extract<15:8>(v2057)
  t297 = extract<63:56>(v2805)
  t298 = extract<55:48>(v2805)
  t299 = extract<47:40>(v2805)
  t300 = extract<39:32>(v2805)
  t301 = extract<31:24>(v2805)
  t302 = extract<23:16>(v2805)
  t303 = extract<15:8>(v2805)
  t304 = extract<63:56>(v2818)
  t305 = extract<55:48>(v2818)
  t306 = extract<47:40>(v2818)
  t307 = extract<39:32>(v2818)
  t308 = extract<31:24>(v2818)
  t309 = extract<23:16>(v2818)
  t310 = extract<15:8>(v2818)
  t311 = extract<63:56>(v2833)
  t312 = extract<55:48>(v2833)
  t313 = extract<47:40>(v2833)
  t314 = extract<39:32>(v2833)
  t315 = extract<31:24>(v2833)
  t316 = extract<23:16>(v2833)
  t317 = extract<15:8>(v2833)
  t318 = extract<63:56>(v2846)
  t319 = extract<55:48>(v2846)
  t320 = extract<47:40>(v2846)
  t321 = extract<39:32>(v2846)
  t322 = extract<31:24>(v2846)
  t323 = extract<23:16>(v2846)
  t324 = extract<15:8>(v2846)
  t325 = extract<63:56>(v2904)
  t326 = extract<55:48>(v2904)
  t327 = extract<47:40>(v2904)
  t328 = extract<39:32>(v2904)
  t329 = extract<31:24>(v2904)
  t330 = extract<23:16>(v2904)
  t331 = extract<15:8>(v2904)
  t332 = extract<63:56>(v2925)
  t333 = extract<55:48>(v2925)
  t334 = extract<47:40>(v2925)
  t335 = extract<39:32>(v2925)
  t336 = extract<31:24>(v2925)
  t337 = extract<23:16>(v2925)
  t338 = extract<15:8>(v2925)
  t339 = extract<63:56>(v2951)
  t340 = extract<55:48>(v2951)
  t341 = extract<47:40>(v2951)
  t342 = extract<39:32>(v2951)
  t343 = extract<31:24>(v2951)
  t344 = extract<23:16>(v2951)
  t345 = extract<15:8>(v2951)
  t346 = extract<63:56>(v2964)
  t347 = extract<55:48>(v2964)
  t348 = extract<47:40>(v2964)
  t349 = extract<39:32>(v2964)
  t350 = extract<31:24>(v2964)
  t351 = extract<23:16>(v2964)
  t352 = extract<15:8>(v2964)
  t353 = extract<63:56>(v2977)
  t354 = extract<55:48>(v2977)
  t355 = extract<47:40>(v2977)
  t356 = extract<39:32>(v2977)
  t357 = extract<31:24>(v2977)
  t358 = extract<23:16>(v2977)
  t359 = extract<15:8>(v2977)
  t360 = extract<63:56>(v2923)
  t361 = extract<55:48>(v2923)
  t362 = extract<47:40>(v2923)
  t363 = extract<39:32>(v2923)
  t364 = extract<31:24>(v2923)
  t365 = extract<23:16>(v2923)
  t366 = extract<15:8>(v2923)
  t367 = extract<63:56>(v2992)
  t368 = extract<55:48>(v2992)
  t369 = extract<47:40>(v2992)
  t370 = extract<39:32>(v2992)
  t371 = extract<31:24>(v2992)
  t372 = extract<23:16>(v2992)
  t373 = extract<15:8>(v2992)
  t374 = extract<63:56>(v3670)
  t375 = extract<55:48>(v3670)
  t376 = extract<47:40>(v3670)
  t377 = extract<39:32>(v3670)
  t378 = extract<31:24>(v3670)
  t379 = extract<23:16>(v3670)
  t380 = extract<15:8>(v3670)
  t381 = extract<63:56>(v3724)
  t382 = extract<55:48>(v3724)
  t383 = extract<47:40>(v3724)
  t384 = extract<39:32>(v3724)
  t385 = extract<31:24>(v3724)
  t386 = extract<23:16>(v3724)
  t387 = extract<15:8>(v3724)
  t388 = extract<63:56>(v4408)
  t389 = extract<55:48>(v4408)
  t390 = extract<47:40>(v4408)
  t391 = extract<39:32>(v4408)
  t392 = extract<31:24>(v4408)
  t393 = extract<23:16>(v4408)
  t394 = extract<15:8>(v4408)
  t395 = extract<63:56>(v4446)
  t396 = extract<55:48>(v4446)
  t397 = extract<47:40>(v4446)
  t398 = extract<39:32>(v4446)
  t399 = extract<31:24>(v4446)
  t400 = extract<23:16>(v4446)
  t401 = extract<15:8>(v4446)
  t402 = extract<63:56>(v4526)
  t403 = extract<55:48>(v4526)
  t404 = extract<47:40>(v4526)
  t405 = extract<39:32>(v4526)
  t406 = extract<31:24>(v4526)
  t407 = extract<23:16>(v4526)
  t408 = extract<15:8>(v4526)
  t409 = (extract<31:0>(v4653) & 0x1)
  t410 = extract<63:56>(v4711)
  t411 = extract<55:48>(v4711)
  t412 = extract<47:40>(v4711)
  t413 = extract<39:32>(v4711)
  t414 = extract<31:24>(v4710)
  t415 = extract<23:16>(v4710)
  t416 = extract<15:8>(v4710)
  t417 = extract<63:56>(v4740)
  t418 = extract<55:48>(v4740)
  t419 = extract<47:40>(v4740)
  t420 = extract<39:32>(v4740)
  t421 = extract<31:24>(v4740)
  t422 = extract<23:16>(v4740)
  t423 = extract<15:8>(v4740)
  t424 = (extract<31:0>(v5108) & 0x1)
  t425 = extract<63:56>(v5111)
  t426 = extract<55:48>(v5111)
  t427 = extract<47:40>(v5111)
  t428 = extract<39:32>(v5111)
  t429 = extract<31:24>(v5110)
  t430 = extract<23:16>(v5110)
  t431 = extract<15:8>(v5110)
  t432 = extract<63:56>(v5191)
  t433 = extract<55:48>(v5191)
  t434 = extract<47:40>(v5191)
  t435 = extract<39:32>(v5191)
  t436 = extract<31:24>(v5191)
  t437 = extract<23:16>(v5191)
  t438 = extract<15:8>(v5191)
  t439 = extract<63:56>(v5743)
  t440 = extract<55:48>(v5743)
  t441 = extract<47:40>(v5743)
  t442 = extract<39:32>(v5743)
  t443 = extract<31:24>(v5743)
  t444 = extract<23:16>(v5743)
  t445 = extract<15:8>(v5743)
  t446 = extract<63:56>(v5790)
  t447 = extract<55:48>(v5790)
  t448 = extract<47:40>(v5790)
  t449 = extract<39:32>(v5790)
  t450 = extract<31:24>(v5790)
  t451 = extract<23:16>(v5790)
  t452 = extract<15:8>(v5790)
  t453 = extract<63:56>(v5808)
  t454 = extract<55:48>(v5808)
  t455 = extract<47:40>(v5808)
  t456 = extract<39:32>(v5808)
  t457 = extract<31:24>(v5808)
  t458 = extract<23:16>(v5808)
  t459 = extract<15:8>(v5808)
  t460 = extract<31:0>(v5951)
  t461 = extract<63:56>(v5909)
  t462 = extract<55:48>(v5909)
  t463 = extract<47:40>(v5909)
  t464 = extract<39:32>(v5909)
  t465 = extract<31:24>(v5909)
  t466 = extract<23:16>(v5909)
  t467 = extract<15:8>(v5909)
  t468 = ((v5966 == 0) ? 0x1 : 0x0)
  t469 = zext<?>(v6032)
  t470 = extract<63:56>(v6128)
  t471 = extract<55:48>(v6128)
  t472 = extract<47:40>(v6128)
  t473 = extract<39:32>(v6128)
  t474 = extract<31:24>(v6128)
  t475 = extract<23:16>(v6128)
  t476 = extract<15:8>(v6128)
  t477 = extract<63:56>(v6317)
  t478 = extract<55:48>(v6317)
  t479 = extract<47:40>(v6317)
  t480 = extract<39:32>(v6317)
  t481 = extract<31:24>(v6317)
  t482 = extract<23:16>(v6317)
  t483 = extract<15:8>(v6317)
  t484 = extract<63:56>(v6360)
  t485 = extract<55:48>(v6360)
  t486 = extract<47:40>(v6360)
  t487 = extract<39:32>(v6360)
  t488 = extract<31:24>(v6360)
  t489 = extract<23:16>(v6360)
  t490 = extract<15:8>(v6360)
  t491 = extract<63:56>(v6708)
  t492 = extract<55:48>(v6708)
  t493 = extract<47:40>(v6708)
  t494 = extract<39:32>(v6708)
  t495 = extract<31:24>(v6708)
  t496 = extract<23:16>(v6708)
  t497 = extract<15:8>(v6708)
  t498 = extract<63:56>(v6745)
  t499 = extract<55:48>(v6745)
  t500 = extract<47:40>(v6745)
  t501 = extract<39:32>(v6745)
  t502 = extract<31:24>(v6745)
  t503 = extract<23:16>(v6745)
  t504 = extract<15:8>(v6745)
  t505 = extract<63:56>(v6806)
  t506 = extract<55:48>(v6806)
  t507 = extract<47:40>(v6806)
  t508 = extract<39:32>(v6806)
  t509 = extract<31:24>(v6806)
  t510 = extract<23:16>(v6806)
  t511 = extract<15:8>(v6806)
  t512 = extract<63:56>(v6911)
  t513 = extract<55:48>(v6911)
  t514 = extract<47:40>(v6911)
  t515 = extract<39:32>(v6911)
  t516 = extract<31:24>(v6911)
  t517 = extract<23:16>(v6911)
  t518 = extract<15:8>(v6911)
  t519 = extract<63:56>(v7096)
  t520 = extract<55:48>(v7096)
  t521 = extract<47:40>(v7096)
  t522 = extract<39:32>(v7096)
  t523 = extract<31:24>(v7096)
  t524 = extract<23:16>(v7096)
  t525 = extract<15:8>(v7096)
  t526 = extract<63:56>(v7054)
  t527 = extract<55:48>(v7054)
  t528 = extract<47:40>(v7054)
  t529 = extract<39:32>(v7054)
  t530 = extract<31:24>(v7054)
  t531 = extract<23:16>(v7054)
  t532 = extract<15:8>(v7054)
  t533 = extract<63:56>(v7088)
  t534 = extract<55:48>(v7088)
  t535 = extract<47:40>(v7088)
  t536 = extract<39:32>(v7088)
  t537 = extract<31:24>(v7088)
  t538 = extract<23:16>(v7088)
  t539 = extract<15:8>(v7088)
  t540 = (v7082 & v7231)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1816ea177: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ad502a: mov rbp, rsp
    rbp = v2770;

    // 0x180ad5034: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180ad503f: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180ad504b: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180ad5054: mov r9, qword ptr [r12 + 0x50]
    r9 = v2234;

    // 0x180ad5059: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180ad5065: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2247;

    // 0x180ad506d: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x180ad507c: mov rax, rcx
    rax = v2850;

    // 0x180ad507f: sub rax, rdi
    rax = t1;

    // 0x180ad50a9: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x180ad50bb: imul rax, rdx
    rax = v2854;

    // 0x180ad50bf: mov r10, qword ptr [r12 + 0xa0]
    r10 = v2055;

    // 0x180ad50c7: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x180ad50d3: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x180ad50e2: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x180ad50f1: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x180ad5100: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x180ad510f: mov r13, qword ptr [r12 + 0x170]
    r13 = v2411;

    // 0x180ad5117: mov r14, qword ptr [r12 + 0x178]
    r14 = v2057;

    // 0x180ad512b: mov rdi, rsi
    rdi = v2994;

    // 0x180ad513c: mov r8, rdi
    r8 = v3031;

    // 0x180ad5143: or rax, r8
    rax = v2998;

    // 0x180ad516e: or rsi, r8
    rsi = v3095;

    // 0x180ad518e: mov rax, rcx
    rax = v2850;

    // 0x180ad5194: imul rax, rdx
    rax = v3145;

    // 0x180ad519c: mov rax, rcx
    rax = v2850;

    // 0x180ad51a6: sub rax, r10
    rax = t2;

    // 0x180ad51a9: imul rax, rdx
    rax = v3181;

    // 0x180ad51e9: mov rsi, rcx
    rsi = v2850;

    // 0x180ad51fc: imul rdi, rdx
    rdi = v3274;

    // 0x180ad5263: imul r8, rdx
    r8 = v3376;

    // 0x180ad52ab: imul rsi, rdi
    rsi = v3448;

    // 0x180ad52af: mov rbx, rdi
    rbx = v3419;

    // 0x180ad52ff: add r8, rdi
    r8 = v3546;

    // 0x180ad530f: mov rax, r13
    rax = v2990;

    // 0x180ad532f: imul rdi, rdx
    rdi = v3598;

    // 0x180ad533a: mov rsi, r9
    rsi = v2831;

    // 0x180ad5344: sub rcx, r14
    rcx = t3;

    // 0x180ad5347: mov rax, rdx
    rax = v2917;

    // 0x180ad534a: imul rax, rcx
    rax = v3660;

    // 0x180ad535f: sub rcx, rax
    rcx = t4;

    // 0x180ad536c: add rdi, rcx
    rdi = t5;

    // 0x180ad536f: imul rdi, rdx
    rdi = v3704;

    // 0x180ad5373: add rax, r14
    rax = t6;

    // 0x180ad5376: add rax, rdi
    rax = t7;

    // 0x180ad53aa: imul rdi, rdx
    rdi = v3762;

    // 0x180ad53be: imul r14, rbx
    r14 = v3801;

    // 0x180ad53cf: mov rdi, r13
    rdi = v2990;

    // 0x180ad53d2: xor rdi, rsi
    rdi = v3821;

    // 0x180ad53d9: mov rcx, rdi
    rcx = v3832;

    // 0x180ad53e0: mov r9, rdi
    r9 = v3832;

    // 0x180ad53ed: mov rbx, r9
    rbx = v3861;

    // 0x180ad53fa: mov r10, r13
    r10 = v2990;

    // 0x180ad53fd: xor r10, r9
    r10 = v3870;

    // 0x180ad5404: mov rcx, r10
    rcx = v3881;

    // 0x180ad540b: mov rdi, r10
    rdi = v3881;

    // 0x180ad542a: mov r9, r13
    r9 = v2990;

    // 0x180ad542d: xor r9, rsi
    r9 = v3925;

    // 0x180ad5434: mov rcx, r9
    rcx = v3936;

    // 0x180ad543b: mov r10, r9
    r10 = v3936;

    // 0x180ad54a1: mov r10, r13
    r10 = v2990;

    // 0x180ad54a8: xor r10, r9
    r10 = v4074;

    // 0x180ad54af: mov rcx, r10
    rcx = v4096;

    // 0x180ad54b6: mov r14, r10
    r14 = v4096;

    // 0x180ad54ee: mov r10, r13
    r10 = v2990;

    // 0x180ad54f1: xor r10, r9
    r10 = v4171;

    // 0x180ad54f8: mov rcx, r10
    rcx = v4182;

    // 0x180ad54ff: mov rbx, r10
    rbx = v4182;

    // 0x180ad5535: mov r15, qword ptr [rbp - 0x28]
    r15 = v2925;

    // 0x180ad5539: mov rdi, r15
    rdi = v4257;

    // 0x180ad553c: xor rdi, r10
    rdi = t8;

    // 0x180ad553f: imul rdi, r10
    rdi = t9;

    // 0x180ad5543: mov rcx, rdi
    rcx = v4268;

    // 0x180ad5546: shr rcx, 0x3c
    rcx = t10;

    // 0x180ad554a: mov r9, rdi
    r9 = v4268;

    // 0x180ad554d: shr r9, 0x20
    r9 = t11;

    // 0x180ad5551: shr r9, cl
    r9 = t12;

    // 0x180ad5554: xor r9, rdi
    r9 = t13;

    // 0x180ad5561: mov r14, r15
    r14 = v4257;

    // 0x180ad5564: xor r14, rbx
    r14 = t14;

    // 0x180ad5567: imul r14, rbx
    r14 = t15;

    // 0x180ad556b: mov rcx, r14
    rcx = v4315;

    // 0x180ad556e: shr rcx, 0x3c
    rcx = t16;

    // 0x180ad5572: mov rdi, r14
    rdi = v4315;

    // 0x180ad5575: shr rdi, 0x20
    rdi = t17;

    // 0x180ad5579: shr rdi, cl
    rdi = t18;

    // 0x180ad557c: imul r9, r10
    r9 = t19;

    // 0x180ad5580: xor rdi, r14
    rdi = t20;

    // 0x180ad5583: imul rdi, rbx
    rdi = t21;

    // 0x180ad5587: xor r9, rdi
    r9 = t22;

    // 0x180ad5594: mov rbx, r15
    rbx = v4257;

    // 0x180ad5597: xor rbx, r10
    rbx = t23;

    // 0x180ad559a: imul rbx, r10
    rbx = t24;

    // 0x180ad559e: mov rcx, rbx
    rcx = v4377;

    // 0x180ad55a1: shr rcx, 0x3c
    rcx = t25;

    // 0x180ad55a5: mov r14, rbx
    r14 = v4377;

    // 0x180ad55a8: shr r14, 0x20
    r14 = t26;

    // 0x180ad55ac: shr r14, cl
    r14 = t27;

    // 0x180ad55b9: xor rax, r9
    rax = t28;

    // 0x180ad55c3: xor r14, rbx
    r14 = t29;

    // 0x180ad55c6: imul r14, r10
    r14 = t30;

    // 0x180ad55ca: xor r14, rdi
    r14 = t31;

    // 0x180ad55d7: xor rcx, r14
    rcx = t32;

    // 0x180ad55da: mov r14, rcx
    r14 = v4446;

    // 0x180ad55ee: mov r10, r15
    r10 = v4257;

    // 0x180ad55f1: xor r10, r9
    r10 = t33;

    // 0x180ad55f4: imul r10, r9
    r10 = t34;

    // 0x180ad55f8: mov rcx, r10
    rcx = v4477;

    // 0x180ad55fb: shr rcx, 0x3c
    rcx = t35;

    // 0x180ad55ff: mov rbx, r10
    rbx = v4477;

    // 0x180ad5602: shr rbx, 0x20
    rbx = t36;

    // 0x180ad5606: shr rbx, cl
    rbx = t37;

    // 0x180ad5609: xor rbx, r10
    rbx = t38;

    // 0x180ad560c: imul rbx, r9
    rbx = t39;

    // 0x180ad5610: xor rbx, rdi
    rbx = t40;

    // 0x180ad561d: xor rcx, rbx
    rcx = t41;

    // 0x180ad5620: mov rbx, rcx
    rbx = v4526;

    // 0x180ad565b: sub r9, rsi
    r9 = v4614;

    // 0x180ad565e: imul r9, rcx
    r9 = v4616;

    // 0x180ad5662: mov rcx, r14
    rcx = v4453;

    // 0x180ad5665: or rcx, rax
    rcx = t42;

    // 0x180ad566b: or rcx, rbx
    rcx = t43;

    // 0x180ad566e: sete r10b
    r10 = t44;

    // 0x180ad5672: mov r11, r10
    r11 = v4651;

    // 0x180ad567f: mov rbx, r15
    rbx = v4257;

    // 0x180ad5682: xor rbx, r10
    rbx = t45;

    // 0x180ad5685: imul rbx, r10
    rbx = t46;

    // 0x180ad5689: mov rcx, rbx
    rcx = v4666;

    // 0x180ad568c: shr rcx, 0x3c
    rcx = t47;

    // 0x180ad5690: mov r14, rbx
    r14 = v4666;

    // 0x180ad5693: shr r14, 0x20
    r14 = t48;

    // 0x180ad5697: shr r14, cl
    r14 = t49;

    // 0x180ad56a4: mov rax, qword ptr [rbp - 0x18]
    rax = v3620;

    // 0x180ad56ac: and r11d, edx
    r11 = t50;

    // 0x180ad56b3: xor r14, rbx
    r14 = t51;

    // 0x180ad56b6: imul r14, r10
    r14 = t52;

    // 0x180ad56ba: xor r14, rdi
    r14 = t53;

    // 0x180ad56c4: add r9, rsi
    r9 = v4624;

    // 0x180ad56c7: mov rax, r14
    rax = v4740;

    // 0x180ad56ca: sub rax, r9
    rax = t54;

    // 0x180ad56d7: add rbx, rax
    rbx = t55;

    // 0x180ad56da: imul rbx, r11
    rbx = t56;

    // 0x180ad56de: add rbx, r9
    rbx = t57;

    // 0x180ad56eb: mov r13, r15
    r13 = v4257;

    // 0x180ad56ee: mov r8, r15
    r8 = v4257;

    // 0x180ad56f1: xor r8, rdx
    r8 = t58;

    // 0x180ad56f4: imul r8, rdx
    r8 = t59;

    // 0x180ad56f8: mov rcx, r8
    rcx = v4811;

    // 0x180ad56fb: shr rcx, 0x3c
    rcx = t60;

    // 0x180ad56ff: mov rsi, r8
    rsi = v4811;

    // 0x180ad5702: shr rsi, 0x20
    rsi = t61;

    // 0x180ad5706: shr rsi, cl
    rsi = t62;

    // 0x180ad5713: mov r10, r15
    r10 = v4257;

    // 0x180ad5716: xor r10, r9
    r10 = t63;

    // 0x180ad5719: imul r10, r9
    r10 = t64;

    // 0x180ad571d: mov rcx, r10
    rcx = v4851;

    // 0x180ad5720: shr rcx, 0x3c
    rcx = t65;

    // 0x180ad5724: mov rax, r10
    rax = v4851;

    // 0x180ad5727: shr rax, 0x20
    rax = t66;

    // 0x180ad572b: shr rax, cl
    rax = t67;

    // 0x180ad572e: xor rsi, r8
    rsi = t68;

    // 0x180ad5731: imul rsi, rdx
    rsi = t69;

    // 0x180ad5735: xor rax, r10
    rax = t70;

    // 0x180ad5738: imul rax, r9
    rax = t71;

    // 0x180ad573c: xor rsi, rax
    rsi = t72;

    // 0x180ad5749: xor rdx, rsi
    rdx = t73;

    // 0x180ad5756: mov r8, r15
    r8 = v4257;

    // 0x180ad5759: xor r8, rsi
    r8 = t74;

    // 0x180ad575c: imul r8, rsi
    r8 = t75;

    // 0x180ad5760: mov rcx, r8
    rcx = v4929;

    // 0x180ad5763: shr rcx, 0x3c
    rcx = t76;

    // 0x180ad5767: mov r9, r8
    r9 = v4929;

    // 0x180ad576a: shr r9, 0x20
    r9 = t77;

    // 0x180ad576e: shr r9, cl
    r9 = t78;

    // 0x180ad5771: xor r9, r8
    r9 = t79;

    // 0x180ad5774: imul r9, rsi
    r9 = t80;

    // 0x180ad5778: xor r9, rax
    r9 = t81;

    // 0x180ad5785: xor r8, r9
    r8 = t82;

    // 0x180ad5792: mov r9, r15
    r9 = v4257;

    // 0x180ad5795: xor r9, rsi
    r9 = t83;

    // 0x180ad5798: imul r9, rsi
    r9 = t84;

    // 0x180ad579c: mov rcx, r9
    rcx = v4996;

    // 0x180ad579f: shr rcx, 0x3c
    rcx = t85;

    // 0x180ad57a3: mov r10, r9
    r10 = v4996;

    // 0x180ad57a6: shr r10, 0x20
    r10 = t86;

    // 0x180ad57aa: shr r10, cl
    r10 = t87;

    // 0x180ad57ad: or r8, rdx
    r8 = t88;

    // 0x180ad57b0: xor r10, r9
    r10 = t89;

    // 0x180ad57b3: imul r10, rsi
    r10 = t90;

    // 0x180ad57b7: xor r10, rax
    r10 = t91;

    // 0x180ad57c4: xor rcx, r10
    rcx = t92;

    // 0x180ad57c7: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3419;

    // 0x180ad57cd: mov r15, qword ptr [rbp - 0x60]
    r15 = v2848;

    // 0x180ad57de: sub r11, rbx
    r11 = t93;

    // 0x180ad57e8: imul r11, rdx
    r11 = v5074;

    // 0x180ad57ec: or rcx, r8
    rcx = t94;

    // 0x180ad57f4: sete cl
    rcx = t95;

    // 0x180ad57f7: and ecx, esi
    rcx = t96;

    // 0x180ad5807: mov r8, r13
    r8 = v4800;

    // 0x180ad580a: xor r8, rdx
    r8 = t97;

    // 0x180ad580d: imul r8, rdx
    r8 = t98;

    // 0x180ad5811: mov rcx, r8
    rcx = v5140;

    // 0x180ad5814: shr rcx, 0x3c
    rcx = t99;

    // 0x180ad581c: mov rsi, r8
    rsi = v5140;

    // 0x180ad581f: shr rsi, 0x20
    rsi = t100;

    // 0x180ad5823: shr rsi, cl
    rsi = t101;

    // 0x180ad5826: xor rsi, r8
    rsi = t102;

    // 0x180ad5829: imul rsi, rdx
    rsi = t103;

    // 0x180ad582d: xor rsi, rax
    rsi = t104;

    // 0x180ad5837: mov rax, rsi
    rax = v5191;

    // 0x180ad583a: sub rax, rbx
    rax = t105;

    // 0x180ad583d: sub rax, r11
    rax = t106;

    // 0x180ad584a: add r10, rax
    r10 = t107;

    // 0x180ad5857: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2990;

    // 0x180ad585b: mov r14, rdi
    r14 = v5239;

    // 0x180ad585e: xor r14, r9
    r14 = v5237;

    // 0x180ad5865: mov rcx, r14
    rcx = v5250;

    // 0x180ad586c: mov r8, r14
    r8 = v5250;

    // 0x180ad5880: mov rax, rdi
    rax = v5239;

    // 0x180ad5883: xor rax, r13
    rax = v5279;

    // 0x180ad588a: mov rcx, rax
    rcx = v5290;

    // 0x180ad5891: mov rdx, rax
    rdx = v5290;

    // 0x180ad58c3: mov r8, rdi
    r8 = v5239;

    // 0x180ad58c6: xor r8, rax
    r8 = v5357;

    // 0x180ad58cd: mov rcx, r8
    rcx = v5368;

    // 0x180ad58d4: mov r14, r8
    r14 = v5368;

    // 0x180ad58f5: imul r10, qword ptr [rbp - 0x10]
    r10 = t108;

    // 0x180ad58fd: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3490;

    // 0x180ad5904: lea r8, [r11 + r10]
    r8 = t109;

    // 0x180ad5908: add r8, rbx
    r8 = t110;

    // 0x180ad5915: sub r14, r8
    r14 = t111;

    // 0x180ad593b: mov rax, rdi
    rax = v5239;

    // 0x180ad593e: mov r15, rdi
    r15 = v5239;

    // 0x180ad5941: xor rax, rsi
    rax = v5492;

    // 0x180ad5948: mov rcx, rax
    rcx = v5505;

    // 0x180ad594f: mov r9, rax
    r9 = v5505;

    // 0x180ad5970: mov rax, qword ptr [rbp - 0x50]
    rax = v3670;

    // 0x180ad5974: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2992;

    // 0x180ad5978: mov rax, qword ptr [rax + rcx]
    rax = v3316;

    // 0x180ad598a: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3724;

    // 0x180ad598e: mov r9, qword ptr [rax + rcx]
    r9 = v3316;

    // 0x180ad59a0: mov rdi, rcx
    rdi = v5591;

    // 0x180ad59ad: mov rsi, r15
    rsi = v5496;

    // 0x180ad59b0: xor rsi, rax
    rsi = v5600;

    // 0x180ad59b7: mov rcx, rsi
    rcx = v5611;

    // 0x180ad59be: mov r13, rsi
    r13 = v5611;

    // 0x180ad59d2: sub r13, rbx
    r13 = t112;

    // 0x180ad59d5: sub r13, r11
    r13 = t113;

    // 0x180ad59d8: sub r13, r10
    r13 = t114;

    // 0x180ad59db: sub r13, r14
    r13 = v5674;

    // 0x180ad59e8: add rax, r13
    rax = t115;

    // 0x180ad59eb: add r8, qword ptr [rbp - 0x88]
    r8 = t116;

    // 0x180ad59f2: add r8, r14
    r8 = v5700;

    // 0x180ad59ff: add r10, r8
    r10 = t117;

    // 0x180ad5a02: mov r14, rdi
    r14 = v5598;

    // 0x180ad5a0d: add r10, rax
    r10 = v5718;

    // 0x180ad5a14: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2818;

    // 0x180ad5a18: sub rcx, r9
    rcx = t118;

    // 0x180ad5a1b: mov r11, qword ptr [rbp - 0x98]
    r11 = v4548;

    // 0x180ad5a22: mov rax, r11
    rax = v5772;

    // 0x180ad5a29: add r9, rax
    r9 = v5583;

    // 0x180ad5a2c: mov r13, qword ptr [rbp - 0x18]
    r13 = v4711;

    // 0x180ad5a30: or r13, qword ptr [rbp - 0x20]
    r13 = t119;

    // 0x180ad5a38: or r13, qword ptr [rbp - 0x78]
    r13 = t120;

    // 0x180ad5a3c: mov r15, qword ptr [rbp - 0x28]
    r15 = v2925;

    // 0x180ad5a40: sub r15, r9
    r15 = t121;

    // 0x180ad5a43: imul r15, r13
    r15 = t122;

    // 0x180ad5a4b: add rax, r15
    rax = v5825;

    // 0x180ad5a4e: sub rcx, rax
    rcx = t123;

    // 0x180ad5a51: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2964;

    // 0x180ad5a58: sub rdx, r9
    rdx = t124;

    // 0x180ad5a5b: lea rax, [r9 + r15]
    rax = t125;

    // 0x180ad5a5f: sub rdx, r15
    rdx = t126;

    // 0x180ad5a62: mov r9, qword ptr [rbp - 0x10]
    r9 = v5111;

    // 0x180ad5a66: imul rcx, r9
    rcx = t127;

    // 0x180ad5a6a: add rax, rcx
    rax = t128;

    // 0x180ad5a6d: sub rdx, rcx
    rdx = t129;

    // 0x180ad5a70: or r14, r12
    r14 = v5459;

    // 0x180ad5a77: add rdx, rax
    rdx = v5882;

    // 0x180ad5a7a: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4526;

    // 0x180ad5a81: or rsi, qword ptr [rbp - 0xa8]
    rsi = t130;

    // 0x180ad5a88: mov rdi, qword ptr [rbp - 0x108]
    rdi = v2833;

    // 0x180ad5a8f: mov r8, qword ptr [rbp - 0xf8]
    r8 = v2977;

    // 0x180ad5a96: sub rdi, r8
    rdi = t131;

    // 0x180ad5a99: mov cl, byte ptr [rbp - 2]
    rcx = t132;

    // 0x180ad5a9c: mov al, byte ptr [rbp - 1]
    rax = t133;

    // 0x180ad5a9f: or cl, al
    rcx = t134;

    // 0x180ad5aa1: mov bl, byte ptr [rbp - 3]
    rbx = t135;

    // 0x180ad5aa4: or al, bl
    rax = t133;

    // 0x180ad5aa6: mov r15d, eax
    r15 = t136;

    // 0x180ad5aa9: or rsi, qword ptr [rbp - 0xb0]
    rsi = t137;

    // 0x180ad5ab0: mov rax, qword ptr [rbp - 0xc8]
    rax = v3978;

    // 0x180ad5ab7: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4005;

    // 0x180ad5ac1: mov r12, qword ptr [rbp - 0x70]
    r12 = v2673;

    // 0x180ad5ace: setne dl
    rdx = t138;

    // 0x180ad5ae0: or dl, bl
    rdx = t138;

    // 0x180ad5ae2: movzx edx, dl
    rdx = t139;

    // 0x180ad5ae7: or ecx, r9d
    rcx = t96;

    // 0x180ad5aea: mov rbx, r9
    rbx = v5876;

    // 0x180ad5aed: imul rcx, rdi
    rcx = t140;

    // 0x180ad5afb: mov r9, qword ptr [rbp - 0x60]
    r9 = v2848;

    // 0x180ad5b0c: mov rdi, qword ptr [rbp - 0x110]
    rdi = v2938;

    // 0x180ad5b1d: mov rdx, rsi
    rdx = v6079;

    // 0x180ad5b20: sub rdx, r8
    rdx = t141;

    // 0x180ad5b23: sub rdx, rcx
    rdx = t142;

    // 0x180ad5b2a: add rdx, rcx
    rdx = v6052;

    // 0x180ad5b2d: add rdx, r8
    rdx = t143;

    // 0x180ad5b35: mov r8, qword ptr [rbp - 0x118]
    r8 = v2904;

    // 0x180ad5b3c: mov r15, qword ptr [rbp - 0xd8]
    r15 = v3296;

    // 0x180ad5b43: sub r8, r15
    r8 = t144;

    // 0x180ad5b50: add r8, rdx
    r8 = t145;

    // 0x180ad5b53: mov rcx, r11
    rcx = v5772;

    // 0x180ad5b5a: add r15, rcx
    r15 = v6149;

    // 0x180ad5b73: mov rsi, rdx
    rsi = v6208;

    // 0x180ad5b79: imul rax, r13
    rax = t146;

    // 0x180ad5b7d: sub r8, rcx
    r8 = v6161;

    // 0x180ad5b80: sub r8, rax
    r8 = t147;

    // 0x180ad5b83: imul r8, rbx
    r8 = t148;

    // 0x180ad5b87: mov r9, rbx
    r9 = v6050;

    // 0x180ad5b8a: sub rsi, rax
    rsi = t149;

    // 0x180ad5b8d: sub rsi, r8
    rsi = t150;

    // 0x180ad5b9a: add rdi, rsi
    rdi = t151;

    // 0x180ad5b9d: add rcx, qword ptr [rbp - 0xf0]
    rcx = v3316;

    // 0x180ad5ba4: add rcx, rax
    rcx = t152;

    // 0x180ad5ba7: add rcx, r8
    rcx = t153;

    // 0x180ad5bb2: add rcx, rdi
    rcx = v6294;

    // 0x180ad5bbd: mov rcx, qword ptr [rbp - 0x100]
    rcx = v2923;

    // 0x180ad5bc4: sub rdx, rcx
    rdx = t154;

    // 0x180ad5bd1: add rax, rdx
    rax = t155;

    // 0x180ad5bd8: add rax, rcx
    rax = v6336;

    // 0x180ad5bed: mov r10, r11
    r10 = v5772;

    // 0x180ad5bfe: add rax, rdi
    rax = v6387;

    // 0x180ad5c01: imul rax, qword ptr [rbp - 0x20]
    rax = v6389;

    // 0x180ad5c1a: imul r12, qword ptr [rbp - 0x18]
    r12 = t156;

    // 0x180ad5c1f: sub rdi, r12
    rdi = t157;

    // 0x180ad5c2c: add r15, rdi
    r15 = t158;

    // 0x180ad5c2f: mov r14, qword ptr [rbp - 0x78]
    r14 = v5082;

    // 0x180ad5c33: imul r15, r14
    r15 = v6444;

    // 0x180ad5c37: sub rdi, r15
    rdi = t159;

    // 0x180ad5c44: add rbx, rdi
    rbx = t160;

    // 0x180ad5c47: imul rbx, r9
    rbx = t161;

    // 0x180ad5c4b: sub rdi, rbx
    rdi = t162;

    // 0x180ad5c58: add r11, rdi
    r11 = t163;

    // 0x180ad5c5b: mov r13, qword ptr [rbp - 0x90]
    r13 = v5459;

    // 0x180ad5c66: or r13, r9
    r13 = v6250;

    // 0x180ad5c69: or r13, r10
    r13 = v6504;

    // 0x180ad5c7a: mov r9, qword ptr [rbp - 0x138]
    r9 = v2951;

    // 0x180ad5c81: mov r8, qword ptr [rbp - 0x50]
    r8 = v5566;

    // 0x180ad5c85: sub r9, r8
    r9 = t164;

    // 0x180ad5c8c: add r8, r10
    r8 = v6526;

    // 0x180ad5c99: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2848;

    // 0x180ad5cb0: imul rax, qword ptr [rbp - 0x58]
    rax = t165;

    // 0x180ad5cc5: sub rcx, rax
    rcx = t166;

    // 0x180ad5cd2: add rdx, rcx
    rdx = t167;

    // 0x180ad5cd5: imul rdx, r14
    rdx = v6608;

    // 0x180ad5cd9: add r10, rax
    r10 = v6577;

    // 0x180ad5cdc: sub r9, r10
    r9 = t168;

    // 0x180ad5cdf: mov r10, qword ptr [rbp - 0x148]
    r10 = v2805;

    // 0x180ad5ce6: sub r10, r8
    r10 = t169;

    // 0x180ad5ce9: lea rcx, [r8 + rax]
    rcx = t170;

    // 0x180ad5ced: sub r10, rax
    r10 = t171;

    // 0x180ad5cf0: add rcx, rdx
    rcx = t172;

    // 0x180ad5cf3: sub r9, rdx
    r9 = t173;

    // 0x180ad5cf6: sub r10, rdx
    r10 = t174;

    // 0x180ad5cf9: mov r14, qword ptr [rbp - 0x10]
    r14 = v5111;

    // 0x180ad5cfd: imul r9, r14
    r9 = t175;

    // 0x180ad5d01: add rcx, r9
    rcx = t176;

    // 0x180ad5d04: sub r10, r9
    r10 = t177;

    // 0x180ad5d07: mov r8, qword ptr [rbp - 0x28]
    r8 = v5898;

    // 0x180ad5d0f: add r10, rcx
    r10 = v6686;

    // 0x180ad5d12: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2673;

    // 0x180ad5d1d: mov rax, qword ptr [rbp - 0x140]
    rax = v2846;

    // 0x180ad5d24: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6079;

    // 0x180ad5d28: sub rdx, rax
    rdx = t178;

    // 0x180ad5d2f: add rdx, rax
    rdx = v6729;

    // 0x180ad5d39: mov r10, rcx
    r10 = v6716;

    // 0x180ad5d3c: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2990;

    // 0x180ad5d54: or r13, qword ptr [rbp - 0x38]
    r13 = t179;

    // 0x180ad5d58: mov r9, qword ptr [rbp - 0x40]
    r9 = v5598;

    // 0x180ad5d5c: or r13, r9
    r13 = v6786;

    // 0x180ad5d5f: imul r13, rax
    r13 = t180;

    // 0x180ad5d63: add r13, qword ptr [rbp - 0x130]
    r13 = t181;

    // 0x180ad5d71: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4020;

    // 0x180ad5d78: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4740;

    // 0x180ad5d7f: sub rcx, rdx
    rcx = t182;

    // 0x180ad5d8c: add rax, rcx
    rax = t183;

    // 0x180ad5d8f: imul rax, qword ptr [rbp - 0x18]
    rax = t184;

    // 0x180ad5d94: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5191;

    // 0x180ad5d9b: sub rcx, rdx
    rcx = t185;

    // 0x180ad5d9e: sub rcx, rax
    rcx = t186;

    // 0x180ad5da1: mov r8, rcx
    r8 = v6861;

    // 0x180ad5dae: add rcx, r8
    rcx = t187;

    // 0x180ad5db1: imul rcx, r14
    rcx = t188;

    // 0x180ad5dbc: add rdx, rax
    rdx = t189;

    // 0x180ad5dc9: add rax, rdx
    rax = t190;

    // 0x180ad5dcc: add rax, rcx
    rax = t191;

    // 0x180ad5dd6: sub rdi, r11
    rdi = v6480;

    // 0x180ad5de3: add rax, rdi
    rax = t192;

    // 0x180ad5dea: add rsi, qword ptr [rbp - 0x120]
    rsi = v2831;

    // 0x180ad5df5: add rsi, r12
    rsi = t193;

    // 0x180ad5df8: add rsi, r15
    rsi = t194;

    // 0x180ad5dfb: add rsi, rbx
    rsi = t195;

    // 0x180ad5dfe: add rsi, r11
    rsi = v6984;

    // 0x180ad5e01: add rsi, rax
    rsi = v6992;

    // 0x180ad5e0e: add rax, rsi
    rax = t196;

    // 0x180ad5e11: add rax, qword ptr [rbp - 0x48]
    rax = t197;

    // 0x180ad5e15: mov r12, r10
    r12 = v6764;

    // 0x180ad5e1f: pop rbp
    rbp = v2057;

    // 0x1803cb661: mov rsp, r12
    rsp = v7026;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5909;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6128;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6317;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6360;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6708;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6745;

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
    rax = v6806;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7070;

    // 0x18014a178: mov rax, rcx
    rax = v7068;

    // 0x18014a185: mov rsi, rcx
    rsi = v7068;

    // 0x18014a188: imul rsi, r11
    rsi = t198;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7176;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t199;

    // 0x18014a193: mov rcx, rsi
    rcx = v7176;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t200;

    // 0x18014a19a: shr rdx, cl
    rdx = t201;

    // 0x18014a19d: xor rdx, rsi
    rdx = t202;

    // 0x18014a1a0: imul rdx, r11
    rdx = t203;

    // 0x18014a1a4: xor rdx, rax
    rdx = t204;

    // 0x18014a1b1: imul rax, rdx
    rax = t205;

    // 0x18014a1bf: xor rcx, rax
    rcx = t206;

    // 0x18014a1d1: imul rdx, rax
    rdx = t207;

    // 0x18014a1df: xor rsi, rdx
    rsi = t208;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7231;

    // 0x18014a1ea: mov rax, r11
    rax = v7261;

    // 0x18014a1ed: mul r10
    rax = t209;
    rdx = t210;

    // 0x18014a1f0: div r8
    rax = t211;
    rdx = t212;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t213;
    *(uint8_t*)0x7fff001fee4e = t214;
    *(uint8_t*)0x7fff001fee4d = t215;
    *(uint8_t*)0x7fff001fee4c = t216;
    *(uint8_t*)0x7fff001fee4b = t217;
    *(uint8_t*)0x7fff001fee4a = t218;
    *(uint8_t*)0x7fff001fee49 = t219;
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
    *(uint8_t*)0x7fff001fee7f = t220;
    *(uint8_t*)0x7fff001fee7e = t221;
    *(uint8_t*)0x7fff001fee7d = t222;
    *(uint8_t*)0x7fff001fee7c = t223;
    *(uint8_t*)0x7fff001fee7b = t224;
    *(uint8_t*)0x7fff001fee7a = t225;
    *(uint8_t*)0x7fff001fee79 = t226;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t227;
    *(uint8_t*)0x7fff001fee26 = t228;
    *(uint8_t*)0x7fff001fee25 = t229;
    *(uint8_t*)0x7fff001fee24 = t230;
    *(uint8_t*)0x7fff001fee23 = t231;
    *(uint8_t*)0x7fff001fee22 = t232;
    *(uint8_t*)0x7fff001fee21 = t233;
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
    *(uint8_t*)0x7fff001feebf = t234;
    *(uint8_t*)0x7fff001feebe = t235;
    *(uint8_t*)0x7fff001feebd = t236;
    *(uint8_t*)0x7fff001feebc = t237;
    *(uint8_t*)0x7fff001feebb = t238;
    *(uint8_t*)0x7fff001feeba = t239;
    *(uint8_t*)0x7fff001feeb9 = t240;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t241;
    *(uint8_t*)0x7fff001feec6 = t242;
    *(uint8_t*)0x7fff001feec5 = t243;
    *(uint8_t*)0x7fff001feec4 = t244;
    *(uint8_t*)0x7fff001feec3 = t245;
    *(uint8_t*)0x7fff001feec2 = t246;
    *(uint8_t*)0x7fff001feec1 = t247;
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
    *(uint8_t*)0x7fff001feee7 = t248;
    *(uint8_t*)0x7fff001feee6 = t249;
    *(uint8_t*)0x7fff001feee5 = t250;
    *(uint8_t*)0x7fff001feee4 = t251;
    *(uint8_t*)0x7fff001feee3 = t252;
    *(uint8_t*)0x7fff001feee2 = t253;
    *(uint8_t*)0x7fff001feee1 = t254;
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
    *(uint8_t*)0x7fff001feeff = t255;
    *(uint8_t*)0x7fff001feefe = t256;
    *(uint8_t*)0x7fff001feefd = t257;
    *(uint8_t*)0x7fff001feefc = t258;
    *(uint8_t*)0x7fff001feefb = t259;
    *(uint8_t*)0x7fff001feefa = t260;
    *(uint8_t*)0x7fff001feef9 = t261;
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
    *(uint8_t*)0x7fff001fef0f = t262;
    *(uint8_t*)0x7fff001fef0e = t263;
    *(uint8_t*)0x7fff001fef0d = t264;
    *(uint8_t*)0x7fff001fef0c = t265;
    *(uint8_t*)0x7fff001fef0b = t266;
    *(uint8_t*)0x7fff001fef0a = t267;
    *(uint8_t*)0x7fff001fef09 = t268;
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
    *(uint8_t*)0x7fff001fef37 = t269;
    *(uint8_t*)0x7fff001fef36 = t270;
    *(uint8_t*)0x7fff001fef35 = t271;
    *(uint8_t*)0x7fff001fef34 = t272;
    *(uint8_t*)0x7fff001fef33 = t273;
    *(uint8_t*)0x7fff001fef32 = t274;
    *(uint8_t*)0x7fff001fef31 = t275;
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
    *(uint8_t*)0x7fff001fef67 = t276;
    *(uint8_t*)0x7fff001fef66 = t277;
    *(uint8_t*)0x7fff001fef65 = t278;
    *(uint8_t*)0x7fff001fef64 = t279;
    *(uint8_t*)0x7fff001fef63 = t280;
    *(uint8_t*)0x7fff001fef62 = t281;
    *(uint8_t*)0x7fff001fef61 = t282;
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
    *(uint8_t*)0x7fff001fef7f = t283;
    *(uint8_t*)0x7fff001fef7e = t284;
    *(uint8_t*)0x7fff001fef7d = t285;
    *(uint8_t*)0x7fff001fef7c = t286;
    *(uint8_t*)0x7fff001fef7b = t287;
    *(uint8_t*)0x7fff001fef7a = t288;
    *(uint8_t*)0x7fff001fef79 = t289;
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
    *(uint8_t*)0x7fff001fefbf = t290;
    *(uint8_t*)0x7fff001fefbe = t291;
    *(uint8_t*)0x7fff001fefbd = t292;
    *(uint8_t*)0x7fff001fefbc = t293;
    *(uint8_t*)0x7fff001fefbb = t294;
    *(uint8_t*)0x7fff001fefba = t295;
    *(uint8_t*)0x7fff001fefb9 = t296;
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

    // 0x1803ae7cc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1816ea188: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1816ea199: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180ad5029: push rbp
    *(uint8_t*)0x7fff001fee37 = t290;
    *(uint8_t*)0x7fff001fee36 = t291;
    *(uint8_t*)0x7fff001fee35 = t292;
    *(uint8_t*)0x7fff001fee34 = t293;
    *(uint8_t*)0x7fff001fee33 = t294;
    *(uint8_t*)0x7fff001fee32 = t295;
    *(uint8_t*)0x7fff001fee31 = t296;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ad5038: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x7;
    *(uint8_t*)0x7fff001fedae = 0x7;
    *(uint8_t*)0x7fff001fedad = 0xf4;
    *(uint8_t*)0x7fff001fedac = 0x1c;
    *(uint8_t*)0x7fff001fedab = 0x45;
    *(uint8_t*)0x7fff001fedaa = 0xf2;
    *(uint8_t*)0x7fff001feda9 = 0x7a;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x180ad5044: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t297;
    *(uint8_t*)0x7fff001fecee = t298;
    *(uint8_t*)0x7fff001feced = t299;
    *(uint8_t*)0x7fff001fecec = t300;
    *(uint8_t*)0x7fff001feceb = t301;
    *(uint8_t*)0x7fff001fecea = t302;
    *(uint8_t*)0x7fff001fece9 = t303;
    *(uint64_t*)0x7fff001fece8 = v2805;

    // 0x180ad5050: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t304;
    *(uint8_t*)0x7fff001fedde = t305;
    *(uint8_t*)0x7fff001feddd = t306;
    *(uint8_t*)0x7fff001feddc = t307;
    *(uint8_t*)0x7fff001feddb = t308;
    *(uint8_t*)0x7fff001fedda = t309;
    *(uint8_t*)0x7fff001fedd9 = t310;
    *(uint64_t*)0x7fff001fedd8 = v2818;

    // 0x180ad505e: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t311;
    *(uint8_t*)0x7fff001fed2e = t312;
    *(uint8_t*)0x7fff001fed2d = t313;
    *(uint8_t*)0x7fff001fed2c = t314;
    *(uint8_t*)0x7fff001fed2b = t315;
    *(uint8_t*)0x7fff001fed2a = t316;
    *(uint8_t*)0x7fff001fed29 = t317;
    *(uint64_t*)0x7fff001fed28 = v2833;

    // 0x180ad5082: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t318;
    *(uint8_t*)0x7fff001fecf6 = t319;
    *(uint8_t*)0x7fff001fecf5 = t320;
    *(uint8_t*)0x7fff001fecf4 = t321;
    *(uint8_t*)0x7fff001fecf3 = t322;
    *(uint8_t*)0x7fff001fecf2 = t323;
    *(uint8_t*)0x7fff001fecf1 = t324;
    *(uint64_t*)0x7fff001fecf0 = v2846;

    // 0x180ad5093: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x59e1866c862fceb9;

    // 0x180ad5096: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x180ad50a6: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x59e1866c862fceba;

    // 0x180ad50b1: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t325;
    *(uint8_t*)0x7fff001fed1e = t326;
    *(uint8_t*)0x7fff001fed1d = t327;
    *(uint8_t*)0x7fff001fed1c = t328;
    *(uint8_t*)0x7fff001fed1b = t329;
    *(uint8_t*)0x7fff001fed1a = t330;
    *(uint8_t*)0x7fff001fed19 = t331;
    *(uint64_t*)0x7fff001fed18 = v2904;

    // 0x180ad50cf: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t332;
    *(uint8_t*)0x7fff001fee0e = t333;
    *(uint8_t*)0x7fff001fee0d = t334;
    *(uint8_t*)0x7fff001fee0c = t335;
    *(uint8_t*)0x7fff001fee0b = t336;
    *(uint8_t*)0x7fff001fee0a = t337;
    *(uint8_t*)0x7fff001fee09 = t338;
    *(uint64_t*)0x7fff001fee08 = v2925;

    // 0x180ad50db: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v2938;

    // 0x180ad50ea: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t339;
    *(uint8_t*)0x7fff001fecfe = t340;
    *(uint8_t*)0x7fff001fecfd = t341;
    *(uint8_t*)0x7fff001fecfc = t342;
    *(uint8_t*)0x7fff001fecfb = t343;
    *(uint8_t*)0x7fff001fecfa = t344;
    *(uint8_t*)0x7fff001fecf9 = t345;
    *(uint64_t*)0x7fff001fecf8 = v2951;

    // 0x180ad50f9: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t346;
    *(uint8_t*)0x7fff001fed56 = t347;
    *(uint8_t*)0x7fff001fed55 = t348;
    *(uint8_t*)0x7fff001fed54 = t349;
    *(uint8_t*)0x7fff001fed53 = t350;
    *(uint8_t*)0x7fff001fed52 = t351;
    *(uint8_t*)0x7fff001fed51 = t352;
    *(uint64_t*)0x7fff001fed50 = v2964;

    // 0x180ad5108: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t353;
    *(uint8_t*)0x7fff001fed3e = t354;
    *(uint8_t*)0x7fff001fed3d = t355;
    *(uint8_t*)0x7fff001fed3c = t356;
    *(uint8_t*)0x7fff001fed3b = t357;
    *(uint8_t*)0x7fff001fed3a = t358;
    *(uint8_t*)0x7fff001fed39 = t359;
    *(uint64_t*)0x7fff001fed38 = v2977;

    // 0x180ad5134: cmp eax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ad514d: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ad5198: mov qword ptr [rax + rsi], rdi
    *(uint64_t*)0x7fff001fece0 = v3135;

    // 0x180ad519f: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t360;
    *(uint8_t*)0x7fff001fed36 = t361;
    *(uint8_t*)0x7fff001fed35 = t362;
    *(uint8_t*)0x7fff001fed34 = t363;
    *(uint8_t*)0x7fff001fed33 = t364;
    *(uint8_t*)0x7fff001fed32 = t365;
    *(uint8_t*)0x7fff001fed31 = t366;
    *(uint64_t*)0x7fff001fed30 = v2923;

    // 0x180ad51ba: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x87;
    *(uint8_t*)0x7fff001fed0e = 0xf0;
    *(uint8_t*)0x7fff001fed0d = 0x6;
    *(uint8_t*)0x7fff001fed0c = 0x3f;
    *(uint8_t*)0x7fff001fed0b = 0xbc;
    *(uint8_t*)0x7fff001fed0a = 0x3b;
    *(uint8_t*)0x7fff001fed09 = 0xef;
    *(uint64_t*)0x7fff001fed08 = v3195;

    // 0x180ad51ce: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0xd1;
    *(uint8_t*)0x7fff001fed06 = 0xe9;
    *(uint8_t*)0x7fff001fed05 = 0xf7;
    *(uint8_t*)0x7fff001fed04 = 0x46;
    *(uint8_t*)0x7fff001fed03 = 0x4a;
    *(uint8_t*)0x7fff001fed02 = 0x80;
    *(uint8_t*)0x7fff001fed01 = 0x98;
    *(uint64_t*)0x7fff001fed00 = v3215;

    // 0x180ad51d5: mov qword ptr [rax + r10], rsi
    *(uint64_t*)0x7fff001fece0 = v3215;

    // 0x180ad5210: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xf4;
    *(uint8_t*)0x7fff001fed5e = 0xaf;
    *(uint8_t*)0x7fff001fed5d = 0x92;
    *(uint8_t*)0x7fff001fed5c = 0x3d;
    *(uint8_t*)0x7fff001fed5b = 0xc3;
    *(uint8_t*)0x7fff001fed5a = 0x1d;
    *(uint8_t*)0x7fff001fed59 = 0xaf;
    *(uint64_t*)0x7fff001fed58 = v3296;

    // 0x180ad5224: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0xd6;
    *(uint8_t*)0x7fff001fed46 = 0xbd;
    *(uint8_t*)0x7fff001fed45 = 0x96;
    *(uint8_t*)0x7fff001fed44 = 0xe1;
    *(uint8_t*)0x7fff001fed43 = 0x13;
    *(uint8_t*)0x7fff001fed42 = 0x72;
    *(uint8_t*)0x7fff001fed41 = 0x64;
    *(uint64_t*)0x7fff001fed40 = v3316;

    // 0x180ad5235: mov qword ptr [rax + rdi], rsi
    *(uint8_t*)0x7fff001fece7 = 0xd6;
    *(uint8_t*)0x7fff001fece6 = 0xbd;
    *(uint8_t*)0x7fff001fece5 = 0x96;
    *(uint8_t*)0x7fff001fece4 = 0xe1;
    *(uint8_t*)0x7fff001fece3 = 0x13;
    *(uint8_t*)0x7fff001fece2 = 0x72;
    *(uint8_t*)0x7fff001fece1 = 0x64;
    *(uint64_t*)0x7fff001fece0 = v3316;

    // 0x180ad5271: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x5124a4e32c66a07;

    // 0x180ad5274: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180ad5284: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x5124a4e32c66a08;

    // 0x180ad52b2: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3419;

    // 0x180ad52c3: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe3b52d1d1c99e0b0;

    // 0x180ad52ed: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x7f;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xb6;
    *(uint64_t*)0x7fff001fed10 = v2831;

    // 0x180ad52fb: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v3490;

    // 0x180ad5336: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3620;

    // 0x180ad5340: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t367;
    *(uint8_t*)0x7fff001fedf6 = t368;
    *(uint8_t*)0x7fff001fedf5 = t369;
    *(uint8_t*)0x7fff001fedf4 = t370;
    *(uint8_t*)0x7fff001fedf3 = t371;
    *(uint8_t*)0x7fff001fedf2 = t372;
    *(uint8_t*)0x7fff001fedf1 = t373;
    *(uint64_t*)0x7fff001fedf0 = v2992;

    // 0x180ad534e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t374;
    *(uint8_t*)0x7fff001fede6 = t375;
    *(uint8_t*)0x7fff001fede5 = t376;
    *(uint8_t*)0x7fff001fede4 = t377;
    *(uint8_t*)0x7fff001fede3 = t378;
    *(uint8_t*)0x7fff001fede2 = t379;
    *(uint8_t*)0x7fff001fede1 = t380;
    *(uint64_t*)0x7fff001fede0 = v3670;

    // 0x180ad5379: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t381;
    *(uint8_t*)0x7fff001fedee = t382;
    *(uint8_t*)0x7fff001feded = t383;
    *(uint8_t*)0x7fff001fedec = t384;
    *(uint8_t*)0x7fff001fedeb = t385;
    *(uint8_t*)0x7fff001fedea = t386;
    *(uint8_t*)0x7fff001fede9 = t387;
    *(uint64_t*)0x7fff001fede8 = v3724;

    // 0x180ad5456: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x80;
    *(uint8_t*)0x7fff001fed6a = 0x32;
    *(uint8_t*)0x7fff001fed69 = 0xb;
    *(uint64_t*)0x7fff001fed68 = v3978;

    // 0x180ad5464: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4005;

    // 0x180ad546e: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x2c;
    *(uint8_t*)0x7fff001fed4e = 0x33;
    *(uint8_t*)0x7fff001fed4d = 0x49;
    *(uint8_t*)0x7fff001fed4c = 0xd1;
    *(uint8_t*)0x7fff001fed4b = 0x67;
    *(uint8_t*)0x7fff001fed4a = 0x7a;
    *(uint8_t*)0x7fff001fed49 = 0x1e;
    *(uint64_t*)0x7fff001fed48 = v4020;

    // 0x180ad5491: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x17e7edfb964917c2;

    // 0x180ad54a4: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2990;

    // 0x180ad54d4: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x29a657a7a378bc9e;

    // 0x180ad54e1: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x180ad5520: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc36e8a74c3f44a19;

    // 0x180ad5527: mov dword ptr [rbp - 0x64], r13d
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x180ad55bc: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t388;
    *(uint8_t*)0x7fff001fed86 = t389;
    *(uint8_t*)0x7fff001fed85 = t390;
    *(uint8_t*)0x7fff001fed84 = t391;
    *(uint8_t*)0x7fff001fed83 = t392;
    *(uint8_t*)0x7fff001fed82 = t393;
    *(uint8_t*)0x7fff001fed81 = t394;
    *(uint64_t*)0x7fff001fed80 = v4408;

    // 0x180ad55dd: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t395;
    *(uint8_t*)0x7fff001fed8e = t396;
    *(uint8_t*)0x7fff001fed8d = t397;
    *(uint8_t*)0x7fff001fed8c = t398;
    *(uint8_t*)0x7fff001fed8b = t399;
    *(uint8_t*)0x7fff001fed8a = t400;
    *(uint8_t*)0x7fff001fed89 = t401;
    *(uint64_t*)0x7fff001fed88 = v4446;

    // 0x180ad5623: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t402;
    *(uint8_t*)0x7fff001fed96 = t403;
    *(uint8_t*)0x7fff001fed95 = t404;
    *(uint8_t*)0x7fff001fed94 = t405;
    *(uint8_t*)0x7fff001fed93 = t406;
    *(uint8_t*)0x7fff001fed92 = t407;
    *(uint8_t*)0x7fff001fed91 = t408;
    *(uint64_t*)0x7fff001fed90 = v4526;

    // 0x180ad5630: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4548;

    // 0x180ad563b: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0xd5;
    *(uint8_t*)0x7fff001fedd6 = 0xc2;
    *(uint8_t*)0x7fff001fedd5 = 0x5a;
    *(uint8_t*)0x7fff001fedd4 = 0xf;
    *(uint8_t*)0x7fff001fedd3 = 0x60;
    *(uint8_t*)0x7fff001fedd2 = 0xfb;
    *(uint8_t*)0x7fff001fedd1 = 0x7a;
    *(uint64_t*)0x7fff001fedd0 = v2848;

    // 0x180ad5645: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x3e;

    // 0x180ad564d: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4596;

    // 0x180ad56a8: mov qword ptr [rcx + r8], rax
    *(uint8_t*)0x180320bbf = 0x0;
    *(uint8_t*)0x180320bbe = 0x0;
    *(uint8_t*)0x180320bbd = 0x0;
    *(uint8_t*)0x180320bbc = 0x0;
    *(uint8_t*)0x180320bbb = 0x0;
    *(uint8_t*)0x180320bba = 0x0;
    *(uint8_t*)0x180320bb9 = 0x0;
    *(uint64_t*)0x180320bb8 = v4697;

    // 0x180ad56ac: and r11d, edx
    *(bytes<0>*)<sym> = t409;

    // 0x180ad56af: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t410;
    *(uint8_t*)0x7fff001fee1e = t411;
    *(uint8_t*)0x7fff001fee1d = t412;
    *(uint8_t*)0x7fff001fee1c = t413;
    *(uint8_t*)0x7fff001fee1b = t414;
    *(uint8_t*)0x7fff001fee1a = t415;
    *(uint8_t*)0x7fff001fee19 = t416;
    *(uint64_t*)0x7fff001fee18 = v4711;

    // 0x180ad56bd: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = t417;
    *(uint8_t*)0x7fff001fed66 = t418;
    *(uint8_t*)0x7fff001fed65 = t419;
    *(uint8_t*)0x7fff001fed64 = t420;
    *(uint8_t*)0x7fff001fed63 = t421;
    *(uint8_t*)0x7fff001fed62 = t422;
    *(uint8_t*)0x7fff001fed61 = t423;
    *(uint64_t*)0x7fff001fed60 = v4740;

    // 0x180ad57e4: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5082;

    // 0x180ad57f7: and ecx, esi
    *(bytes<0>*)<sym> = t424;

    // 0x180ad57f9: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t425;
    *(uint8_t*)0x7fff001fee26 = t426;
    *(uint8_t*)0x7fff001fee25 = t427;
    *(uint8_t*)0x7fff001fee24 = t428;
    *(uint8_t*)0x7fff001fee23 = t429;
    *(uint8_t*)0x7fff001fee22 = t430;
    *(uint8_t*)0x7fff001fee21 = t431;
    *(uint64_t*)0x7fff001fee20 = v5111;

    // 0x180ad5818: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x180ad5830: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t432;
    *(uint8_t*)0x7fff001fed7e = t433;
    *(uint8_t*)0x7fff001fed7d = t434;
    *(uint8_t*)0x7fff001fed7c = t435;
    *(uint8_t*)0x7fff001fed7b = t436;
    *(uint8_t*)0x7fff001fed7a = t437;
    *(uint8_t*)0x7fff001fed79 = t438;
    *(uint64_t*)0x7fff001fed78 = v5191;

    // 0x180ad5920: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5459;

    // 0x180ad596d: cmp r9, rax
    *(bytes<0>*)<sym> = 0x8d3009077547a8c;

    // 0x180ad597c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xd6;
    *(uint8_t*)0x7fff001fede6 = 0xbd;
    *(uint8_t*)0x7fff001fede5 = 0x96;
    *(uint8_t*)0x7fff001fede4 = 0xe1;
    *(uint8_t*)0x7fff001fede3 = 0x13;
    *(uint8_t*)0x7fff001fede2 = 0x72;
    *(uint8_t*)0x7fff001fede1 = 0x64;
    *(uint64_t*)0x7fff001fede0 = v5566;

    // 0x180ad5a05: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5598;

    // 0x180ad5a10: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t439;
    *(uint8_t*)0x7fff001fedee = t440;
    *(uint8_t*)0x7fff001feded = t441;
    *(uint8_t*)0x7fff001fedec = t442;
    *(uint8_t*)0x7fff001fedeb = t443;
    *(uint8_t*)0x7fff001fedea = t444;
    *(uint8_t*)0x7fff001fede9 = t445;
    *(uint64_t*)0x7fff001fede8 = v5743;

    // 0x180ad5a34: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = t446;
    *(uint8_t*)0x7fff001fedde = t447;
    *(uint8_t*)0x7fff001feddd = t448;
    *(uint8_t*)0x7fff001feddc = t449;
    *(uint8_t*)0x7fff001feddb = t450;
    *(uint8_t*)0x7fff001fedda = t451;
    *(uint8_t*)0x7fff001fedd9 = t452;
    *(uint64_t*)0x7fff001fedd8 = v5790;

    // 0x180ad5a47: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t453;
    *(uint8_t*)0x7fff001fedfe = t454;
    *(uint8_t*)0x7fff001fedfd = t455;
    *(uint8_t*)0x7fff001fedfc = t456;
    *(uint8_t*)0x7fff001fedfb = t457;
    *(uint8_t*)0x7fff001fedfa = t458;
    *(uint8_t*)0x7fff001fedf9 = t459;
    *(uint64_t*)0x7fff001fedf8 = v5808;

    // 0x180ad5aa6: mov r15d, eax
    *(bytes<0>*)<sym> = t460;

    // 0x180ad5ac5: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t439;
    *(uint8_t*)0x7fff001fee46 = t440;
    *(uint8_t*)0x7fff001fee45 = t441;
    *(uint8_t*)0x7fff001fee44 = t442;
    *(uint8_t*)0x7fff001fee43 = t443;
    *(uint8_t*)0x7fff001fee42 = t444;
    *(uint8_t*)0x7fff001fee41 = t445;
    *(uint64_t*)0x7fff001fee40 = v5743;

    // 0x180ad5ac9: mov qword ptr [r12 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t461;
    *(uint8_t*)0x7fff001fee7e = t462;
    *(uint8_t*)0x7fff001fee7d = t463;
    *(uint8_t*)0x7fff001fee7c = t464;
    *(uint8_t*)0x7fff001fee7b = t465;
    *(uint8_t*)0x7fff001fee7a = t466;
    *(uint8_t*)0x7fff001fee79 = t467;
    *(uint64_t*)0x7fff001fee78 = v5909;

    // 0x180ad5ae2: movzx edx, dl
    *(bytes<0>*)<sym> = t468;
    *(bytes<0>*)<sym> = t469;

    // 0x180ad5b19: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x25;
    *(uint8_t*)0x7fff001fee06 = 0xe0;
    *(uint8_t*)0x7fff001fee05 = 0xdd;
    *(uint8_t*)0x7fff001fee04 = 0x89;
    *(uint8_t*)0x7fff001fee03 = 0x8c;
    *(uint8_t*)0x7fff001fee02 = 0x22;
    *(uint8_t*)0x7fff001fee01 = 0xa3;
    *(uint64_t*)0x7fff001fee00 = v6079;

    // 0x180ad5b30: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t470;
    *(uint8_t*)0x7fff001feebe = t471;
    *(uint8_t*)0x7fff001feebd = t472;
    *(uint8_t*)0x7fff001feebc = t473;
    *(uint8_t*)0x7fff001feebb = t474;
    *(uint8_t*)0x7fff001feeba = t475;
    *(uint8_t*)0x7fff001feeb9 = t476;
    *(uint64_t*)0x7fff001feeb8 = v6128;

    // 0x180ad5baa: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5898;

    // 0x180ad5bb5: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t477;
    *(uint8_t*)0x7fff001feec6 = t478;
    *(uint8_t*)0x7fff001feec5 = t479;
    *(uint8_t*)0x7fff001feec4 = t480;
    *(uint8_t*)0x7fff001feec3 = t481;
    *(uint8_t*)0x7fff001feec2 = t482;
    *(uint8_t*)0x7fff001feec1 = t483;
    *(uint64_t*)0x7fff001feec0 = v6317;

    // 0x180ad5bdb: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t484;
    *(uint8_t*)0x7fff001feee6 = t485;
    *(uint8_t*)0x7fff001feee5 = t486;
    *(uint8_t*)0x7fff001feee4 = t487;
    *(uint8_t*)0x7fff001feee3 = t488;
    *(uint8_t*)0x7fff001feee2 = t489;
    *(uint8_t*)0x7fff001feee1 = t490;
    *(uint64_t*)0x7fff001feee0 = v6360;

    // 0x180ad5c06: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x25;
    *(uint8_t*)0x7fff001fee16 = 0x21;
    *(uint8_t*)0x7fff001fee15 = 0xbb;
    *(uint8_t*)0x7fff001fee14 = 0x33;
    *(uint8_t*)0x7fff001fee13 = 0x36;
    *(uint8_t*)0x7fff001fee12 = 0x79;
    *(uint8_t*)0x7fff001fee11 = 0x87;
    *(uint64_t*)0x7fff001fee10 = v6397;

    // 0x180ad5d16: mov qword ptr [rcx + 0xc8], r10
    *(uint8_t*)0x7fff001fef0f = t491;
    *(uint8_t*)0x7fff001fef0e = t492;
    *(uint8_t*)0x7fff001fef0d = t493;
    *(uint8_t*)0x7fff001fef0c = t494;
    *(uint8_t*)0x7fff001fef0b = t495;
    *(uint8_t*)0x7fff001fef0a = t496;
    *(uint8_t*)0x7fff001fef09 = t497;
    *(uint64_t*)0x7fff001fef08 = v6708;

    // 0x180ad5d32: mov qword ptr [rcx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t498;
    *(uint8_t*)0x7fff001fef36 = t499;
    *(uint8_t*)0x7fff001fef35 = t500;
    *(uint8_t*)0x7fff001fef34 = t501;
    *(uint8_t*)0x7fff001fef33 = t502;
    *(uint8_t*)0x7fff001fef32 = t503;
    *(uint8_t*)0x7fff001fef31 = t504;
    *(uint64_t*)0x7fff001fef30 = v6745;

    // 0x180ad5d6a: mov qword ptr [r10 + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = t505;
    *(uint8_t*)0x7fff001fefb6 = t506;
    *(uint8_t*)0x7fff001fefb5 = t507;
    *(uint8_t*)0x7fff001fefb4 = t508;
    *(uint8_t*)0x7fff001fefb3 = t509;
    *(uint8_t*)0x7fff001fefb2 = t510;
    *(uint8_t*)0x7fff001fefb1 = t511;
    *(uint64_t*)0x7fff001fefb0 = v6806;

    // 0x180ad5dcf: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t512;
    *(uint8_t*)0x7fff001fefde = t513;
    *(uint8_t*)0x7fff001fefdd = t514;
    *(uint8_t*)0x7fff001fefdc = t515;
    *(uint8_t*)0x7fff001fefdb = t516;
    *(uint8_t*)0x7fff001fefda = t517;
    *(uint8_t*)0x7fff001fefd9 = t518;
    *(uint64_t*)0x7fff001fefd8 = v6911;

    // 0x1803cb664: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xb6;
    *(uint64_t*)0x7fff001fee38 = 0x1803cb669;

    // 0x1803cb671: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xb6;
    *(uint64_t*)0x7fff001feff8 = 0x1803cb676;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t519;
    *(uint8_t*)0x7fff001feff6 = t520;
    *(uint8_t*)0x7fff001feff5 = t521;
    *(uint8_t*)0x7fff001feff4 = t522;
    *(uint8_t*)0x7fff001feff3 = t523;
    *(uint8_t*)0x7fff001feff2 = t524;
    *(uint8_t*)0x7fff001feff1 = t525;
    *(uint64_t*)0x7fff001feff0 = v7096;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t526;
    *(uint8_t*)0x7fff001fefee = t527;
    *(uint8_t*)0x7fff001fefed = t528;
    *(uint8_t*)0x7fff001fefec = t529;
    *(uint8_t*)0x7fff001fefeb = t530;
    *(uint8_t*)0x7fff001fefea = t531;
    *(uint8_t*)0x7fff001fefe9 = t532;
    *(uint64_t*)0x7fff001fefe8 = v7054;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t533;
    *(uint8_t*)0x7fff001fefe6 = t534;
    *(uint8_t*)0x7fff001fefe5 = t535;
    *(uint8_t*)0x7fff001fefe4 = t536;
    *(uint8_t*)0x7fff001fefe3 = t537;
    *(uint8_t*)0x7fff001fefe2 = t538;
    *(uint8_t*)0x7fff001fefe1 = t539;
    *(uint64_t*)0x7fff001fefe0 = v7088;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7082;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t540;
```
