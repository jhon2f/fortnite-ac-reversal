# Devirtualized pseudocode — chain driver_140393df3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140393df3` |
| seed | `0x6e0c12a612b00403` |
| insns_emulated | `3225` |
| expected_insns | `771` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe14ba353f1cb245c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 737 |
| raw mem_writes | 5771 |
| stmts after lifting | 1808 |
| constant-only writes before fold | 972 |
| constant-only writes after fold  | 972 |
| byte-stores coalesced | 93 |
| stmts killed by DCE | 439 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0xe14ba353f1cb11ac
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe14ba353f1cb245e
```

## CSE common sub-expressions

```
    t1 = (v2841 - v2805)
    t2 = (v2851 + v2805)
    t3 = (v2928 - v2805)
    t4 = (v2921 + v2930)
    t5 = (v2938 - v2851)
    t6 = (v2954 + v2946)
    t7 = (v2855 + v2964)
    t8 = (v3049 + v2930)
    t9 = (v3069 - v2851)
   t10 = (v3077 - v2964)
   t11 = (v3106 + v3087)
   t12 = (v4450 ^ v4448)
   t13 = (v4452 * v4448)
   t14 = (v4463 >> 0x3c)
   t15 = (v4472 >> 0x20)
   t16 = (v4474 >> (zext<64>(extract<7:0>(v4465)) & 0x3f))
   t17 = (v4490 ^ v4488)
   t18 = (v4492 * v4488)
   t19 = (v4503 >> 0x3c)
   t20 = (v4512 >> 0x20)
   t21 = (v4514 >> (zext<64>(extract<7:0>(v4505)) & 0x3f))
   t22 = (v4481 ^ v4459)
   t23 = (v4528 * v4448)
   t24 = (v4521 ^ v4499)
   t25 = (v4539 * v4488)
   t26 = (v4535 ^ v4546)
   t27 = (v4557 ^ v4550)
   t28 = (v4568 ^ v4566)
   t29 = (v4570 * v4566)
   t30 = (v4581 >> 0x3c)
   t31 = (v4590 >> 0x20)
   t32 = (v4592 >> (zext<64>(extract<7:0>(v4583)) & 0x3f))
   t33 = (v4599 ^ v4577)
   t34 = (v4606 * v4566)
   t35 = (v4613 ^ v4546)
   t36 = (v4624 ^ v4617)
   t37 = (v4626 | v4559)
   t38 = concat(0x0, ((v4683 == 1) ? 0x1 : 0x0))
   t39 = (v4689 ^ v4687)
   t40 = (v4691 * v4687)
   t41 = (v4702 >> 0x3c)
   t42 = (v4711 >> 0x20)
   t43 = (v4713 >> (zext<64>(extract<7:0>(v4704)) & 0x3f))
   t44 = (v4720 ^ v4698)
   t45 = (v4727 * v4687)
   t46 = concat(0x0, (0x1 & ((v4683 == 1) ? 0x1 : 0x0)))
   t47 = (v4734 ^ v4546)
   t48 = concat(0x0, ((v4767 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v4774)
   t50 = (v3715 ^ v4777)
   t51 = (v4779 * v4777)
   t52 = (v4790 >> 0x3c)
   t53 = (v4799 >> 0x20)
   t54 = (v4801 >> (zext<64>(extract<7:0>(v4792)) & 0x3f))
   t55 = zext<?>(v4815)
   t56 = (v4808 ^ v4786)
   t57 = (v4834 * v4777)
   t58 = (v4841 ^ v4546)
   t59 = (v4871 - v4863)
   t60 = (v4881 + v4873)
   t61 = (v4883 * v4816)
   t62 = (v4891 + v4863)
   t63 = (v4905 ^ v4903)
   t64 = (v4907 * v4903)
   t65 = (v4918 >> 0x3c)
   t66 = (v4927 >> 0x20)
   t67 = (v4929 >> (zext<64>(extract<7:0>(v4920)) & 0x3f))
   t68 = (v4936 ^ v4914)
   t69 = (v4952 ^ v4950)
   t70 = (v4954 * v4950)
   t71 = (v4965 >> 0x3c)
   t72 = (v4974 >> 0x20)
   t73 = (v4976 >> (zext<64>(extract<7:0>(v4967)) & 0x3f))
   t74 = (v4943 * v4903)
   t75 = (v4983 ^ v4961)
   t76 = (v4994 * v4950)
   t77 = (v5001 ^ v4990)
   t78 = (v5014 ^ v5012)
   t79 = (v5016 * v5012)
   t80 = (v5027 >> 0x3c)
   t81 = (v5036 >> 0x20)
   t82 = (v5038 >> (zext<64>(extract<7:0>(v5029)) & 0x3f))
   t83 = (v5052 ^ v5005)
   t84 = (v5045 ^ v5023)
   t85 = (v5061 * v5012)
   t86 = (v5068 ^ v4990)
   t87 = (v5079 ^ v5072)
   t88 = (v5097 - v4895)
   t89 = (v5081 | v5054)
   t90 = concat(extract<63:8>(v5124), ((v5129 == 1) ? 0x1 : 0x0))
   t91 = concat(extract<63:8>(v5124), (((v5129 == 1) ? 0x1 : 0x0) & 0x1))
   t92 = (v5153 ^ v5140)
   t93 = (v5155 * v5140)
   t94 = (v5166 >> 0x3c)
   t95 = (v5175 >> 0x20)
   t96 = (v5177 >> (zext<64>(extract<7:0>(v5168)) & 0x3f))
   t97 = (v5184 ^ v5162)
   t98 = (v5191 * v5140)
   t99 = (v5198 ^ v4990)
  t100 = concat(0x0, ((v5224 == 1) ? 0x1 : 0x0))
  t101 = (v3730 ^ v5230)
  t102 = (v5232 * v5230)
  t103 = (v5243 >> 0x3c)
  t104 = (v5252 >> 0x20)
  t105 = (v5254 >> (zext<64>(extract<7:0>(v5245)) & 0x3f))
  t106 = zext<?>(v5269)
  t107 = zext<?>(v5272)
  t108 = (v5261 ^ v5239)
  t109 = (v5293 * v5230)
  t110 = (v5300 ^ v4990)
  t111 = (v5304 - v4895)
  t112 = (v5311 - v5120)
  t113 = (v5327 + v5319)
  t114 = (v5341 ^ v5337)
  t115 = (v5343 * v5337)
  t116 = (v5354 >> 0x3c)
  t117 = (v5363 >> 0x20)
  t118 = (v5365 >> (zext<64>(extract<7:0>(v5356)) & 0x3f))
  t119 = (v5381 ^ v5379)
  t120 = (v5383 * v5379)
  t121 = (v5394 >> 0x3c)
  t122 = (v5403 >> 0x20)
  t123 = (v5405 >> (zext<64>(extract<7:0>(v5396)) & 0x3f))
  t124 = (v5372 ^ v5350)
  t125 = (v5419 * v5337)
  t126 = (v5412 ^ v5390)
  t127 = (v5430 * v5379)
  t128 = (v5437 ^ v5426)
  t129 = (v5448 ^ v5441)
  t130 = (v5459 ^ v5457)
  t131 = (v5461 * v5457)
  t132 = (v5472 >> 0x3c)
  t133 = (v5481 >> 0x20)
  t134 = (v5483 >> (zext<64>(extract<7:0>(v5474)) & 0x3f))
  t135 = (v5490 ^ v5468)
  t136 = (v5497 * v5457)
  t137 = (v5504 ^ v5426)
  t138 = (v5515 ^ v5508)
  t139 = (v5526 ^ v5524)
  t140 = (v5530 * v5524)
  t141 = (v5541 >> 0x3c)
  t142 = (v5550 >> 0x20)
  t143 = (v5552 >> (zext<64>(extract<7:0>(v5543)) & 0x3f))
  t144 = (v5517 | v5450)
  t145 = (v5559 ^ v5537)
  t146 = (v5573 * v5524)
  t147 = (v5580 ^ v5426)
  t148 = (v5591 ^ v5584)
  t149 = (v5329 * v5280)
  t150 = (v5120 + v5600)
  t151 = (v5615 + v4895)
  t152 = (v5625 - v5617)
  t153 = (v5593 | v5566)
  t154 = concat(0x0, ((v5646 == 1) ? 0x1 : 0x0))
  t155 = (v5661 ^ v5659)
  t156 = (v5663 * v5659)
  t157 = (v5674 >> 0x3c)
  t158 = (v5683 >> 0x20)
  t159 = (v5685 >> (zext<64>(extract<7:0>(v5676)) & 0x3f))
  t160 = (v5692 ^ v5670)
  t161 = (v5699 * v5659)
  t162 = (v5706 ^ v5426)
  t163 = (v5710 - v4895)
  t164 = (v5717 - v5120)
  t165 = (v5725 - v5600)
  t166 = (v5749 + v5741)
  t167 = (v5617 + v5759)
  t168 = (v5777 + v5769)
  t169 = (v5864 - v5862)
  t170 = (v5823 ^ v3730)
  t171 = (v5874 - v5862)
  t172 = (v5916 * v5866)
  t173 = (v5881 - v5920)
  t174 = (v5866 - v5920)
  t175 = (v5920 + v5862)
  t176 = (v6042 | v6044)
  t177 = (v6095 | v6040)
  t178 = (v6122 | v6129)
  t179 = (v6025 * v6131)
  t180 = (v6177 - v5862)
  t181 = (v6187 + v5862)
  t182 = (v6203 * v6131)
  t183 = (v6245 * v6234)
  t184 = (v6253 + v6243)
  t185 = (v6280 * v6131)
  t186 = (v6315 * v6131)
  t187 = (v6369 * v6046)
  t188 = (v6073 + v4845)
  t189 = (v6400 - v6091)
  t190 = (v6416 + v6408)
  t191 = (v6418 * v4816)
  t192 = (v6440 + v6426)
  t193 = (v6129 | v5107)
  t194 = (v6493 * v6046)
  t195 = (v6501 * v6046)
  t196 = (v6513 + v6509)
  t197 = (v6515 * v6486)
  t198 = (v6509 - v6523)
  t199 = (v6537 + v6535)
  t200 = (v6495 + v3586)
  t201 = (v6551 + v6523)
  t202 = (v6575 + v6567)
  t203 = (v6577 + v5791)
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
  t288 = extract<63:56>(v2968)
  t289 = extract<55:48>(v2968)
  t290 = extract<47:40>(v2968)
  t291 = extract<39:32>(v2968)
  t292 = extract<31:24>(v2968)
  t293 = extract<23:16>(v2968)
  t294 = extract<15:8>(v2968)
  t295 = extract<63:56>(v3676)
  t296 = extract<55:48>(v3676)
  t297 = extract<47:40>(v3676)
  t298 = extract<39:32>(v3676)
  t299 = extract<31:24>(v3676)
  t300 = extract<23:16>(v3676)
  t301 = extract<15:8>(v3676)
  t302 = extract<63:56>(v3689)
  t303 = extract<55:48>(v3689)
  t304 = extract<47:40>(v3689)
  t305 = extract<39:32>(v3689)
  t306 = extract<31:24>(v3689)
  t307 = extract<23:16>(v3689)
  t308 = extract<15:8>(v3689)
  t309 = extract<63:56>(v3702)
  t310 = extract<55:48>(v3702)
  t311 = extract<47:40>(v3702)
  t312 = extract<39:32>(v3702)
  t313 = extract<31:24>(v3702)
  t314 = extract<23:16>(v3702)
  t315 = extract<15:8>(v3702)
  t316 = extract<63:56>(v3717)
  t317 = extract<55:48>(v3717)
  t318 = extract<47:40>(v3717)
  t319 = extract<39:32>(v3717)
  t320 = extract<31:24>(v3717)
  t321 = extract<23:16>(v3717)
  t322 = extract<15:8>(v3717)
  t323 = extract<63:56>(v3732)
  t324 = extract<55:48>(v3732)
  t325 = extract<47:40>(v3732)
  t326 = extract<39:32>(v3732)
  t327 = extract<31:24>(v3732)
  t328 = extract<23:16>(v3732)
  t329 = extract<15:8>(v3732)
  t330 = (v4745 - v4752)
  t331 = (0x1 & ((v4683 == 1) ? 0x1 : 0x0))
  t332 = zext<?>(v4773)
  t333 = (extract<31:0>(v4771) & v4774)
  t334 = extract<63:56>(v4816)
  t335 = extract<55:48>(v4816)
  t336 = extract<47:40>(v4816)
  t337 = extract<39:32>(v4816)
  t338 = extract<31:24>(v4815)
  t339 = extract<23:16>(v4815)
  t340 = extract<15:8>(v4815)
  t341 = extract<63:56>(v4845)
  t342 = extract<55:48>(v4845)
  t343 = extract<47:40>(v4845)
  t344 = extract<39:32>(v4845)
  t345 = extract<31:24>(v4845)
  t346 = extract<23:16>(v4845)
  t347 = extract<15:8>(v4845)
  t348 = extract<63:56>(v3730)
  t349 = extract<55:48>(v3730)
  t350 = extract<47:40>(v3730)
  t351 = extract<39:32>(v3730)
  t352 = extract<31:24>(v3730)
  t353 = extract<23:16>(v3730)
  t354 = extract<15:8>(v3730)
  t355 = (v5202 - v5209)
  t356 = (((v5129 == 1) ? 0x1 : 0x0) & 0x1)
  t357 = zext<?>(v5268)
  t358 = (extract<31:0>(v5228) & v5269)
  t359 = extract<63:56>(v5273)
  t360 = extract<55:48>(v5273)
  t361 = extract<47:40>(v5273)
  t362 = extract<39:32>(v5273)
  t363 = extract<31:24>(v5272)
  t364 = extract<23:16>(v5272)
  t365 = extract<15:8>(v5272)
  t366 = extract<63:56>(v5791)
  t367 = extract<55:48>(v5791)
  t368 = extract<47:40>(v5791)
  t369 = extract<39:32>(v5791)
  t370 = extract<31:24>(v5791)
  t371 = extract<23:16>(v5791)
  t372 = extract<15:8>(v5791)
  t373 = extract<63:56>(v5799)
  t374 = extract<55:48>(v5799)
  t375 = extract<47:40>(v5799)
  t376 = extract<39:32>(v5799)
  t377 = extract<31:24>(v5799)
  t378 = extract<23:16>(v5799)
  t379 = extract<15:8>(v5799)
  t380 = extract<63:56>(v5993)
  t381 = extract<55:48>(v5993)
  t382 = extract<47:40>(v5993)
  t383 = extract<39:32>(v5993)
  t384 = extract<31:24>(v5993)
  t385 = extract<23:16>(v5993)
  t386 = extract<15:8>(v5993)
  t387 = extract<63:56>(v6142)
  t388 = extract<55:48>(v6142)
  t389 = extract<47:40>(v6142)
  t390 = extract<39:32>(v6142)
  t391 = extract<31:24>(v6142)
  t392 = extract<23:16>(v6142)
  t393 = extract<15:8>(v6142)
  t394 = extract<63:56>(v6215)
  t395 = extract<55:48>(v6215)
  t396 = extract<47:40>(v6215)
  t397 = extract<39:32>(v6215)
  t398 = extract<31:24>(v6215)
  t399 = extract<23:16>(v6215)
  t400 = extract<15:8>(v6215)
  t401 = extract<63:56>(v6257)
  t402 = extract<55:48>(v6257)
  t403 = extract<47:40>(v6257)
  t404 = extract<39:32>(v6257)
  t405 = extract<31:24>(v6257)
  t406 = extract<23:16>(v6257)
  t407 = extract<15:8>(v6257)
  t408 = extract<63:56>(v6292)
  t409 = extract<55:48>(v6292)
  t410 = extract<47:40>(v6292)
  t411 = extract<39:32>(v6292)
  t412 = extract<31:24>(v6292)
  t413 = extract<23:16>(v6292)
  t414 = extract<15:8>(v6292)
  t415 = extract<63:56>(v6327)
  t416 = extract<55:48>(v6327)
  t417 = extract<47:40>(v6327)
  t418 = extract<39:32>(v6327)
  t419 = extract<31:24>(v6327)
  t420 = extract<23:16>(v6327)
  t421 = extract<15:8>(v6327)
  t422 = extract<63:56>(v6191)
  t423 = extract<55:48>(v6191)
  t424 = extract<47:40>(v6191)
  t425 = extract<39:32>(v6191)
  t426 = extract<31:24>(v6191)
  t427 = extract<23:16>(v6191)
  t428 = extract<15:8>(v6191)
  t429 = extract<63:56>(v6381)
  t430 = extract<55:48>(v6381)
  t431 = extract<47:40>(v6381)
  t432 = extract<39:32>(v6381)
  t433 = extract<31:24>(v6381)
  t434 = extract<23:16>(v6381)
  t435 = extract<15:8>(v6381)
  t436 = extract<63:56>(v6448)
  t437 = extract<55:48>(v6448)
  t438 = extract<47:40>(v6448)
  t439 = extract<39:32>(v6448)
  t440 = extract<31:24>(v6448)
  t441 = extract<23:16>(v6448)
  t442 = extract<15:8>(v6448)
  t443 = extract<7:0>(v6653)
  t444 = (0x2 * extract<7:0>(v6653))
  t445 = (0x3 * extract<7:0>(v6653))
  t446 = (0x4 * extract<7:0>(v6653))
  t447 = (0x5 * extract<7:0>(v6653))
  t448 = (0x6 * extract<7:0>(v6653))
  t449 = (0x7 * extract<7:0>(v6653))
  t450 = (0x8 * extract<7:0>(v6653))
  t451 = (0x9 * extract<7:0>(v6653))
  t452 = (0xa * extract<7:0>(v6653))
  t453 = (0xb * extract<7:0>(v6653))
  t454 = (0xc * extract<7:0>(v6653))
  t455 = (0xd * extract<7:0>(v6653))
  t456 = (0xe * extract<7:0>(v6653))
  t457 = (0xf * extract<7:0>(v6653))
  t458 = (0x10 * extract<7:0>(v6653))
  t459 = (0x11 * extract<7:0>(v6653))
  t460 = (0x12 * extract<7:0>(v6653))
  t461 = (0x13 * extract<7:0>(v6653))
  t462 = (0x14 * extract<7:0>(v6653))
  t463 = (0x15 * extract<7:0>(v6653))
  t464 = (0x16 * extract<7:0>(v6653))
  t465 = (0x17 * extract<7:0>(v6653))
  t466 = (0x18 * extract<7:0>(v6653))
  t467 = (0x19 * extract<7:0>(v6653))
  t468 = (0x1a * extract<7:0>(v6653))
  t469 = (0x1b * extract<7:0>(v6653))
  t470 = (0x1c * extract<7:0>(v6653))
  t471 = (0x1d * extract<7:0>(v6653))
  t472 = (0x1e * extract<7:0>(v6653))
  t473 = (0x1f * extract<7:0>(v6653))
  t474 = (0x20 * extract<7:0>(v6653))
  t475 = (0x21 * extract<7:0>(v6653))
  t476 = (0x22 * extract<7:0>(v6653))
  t477 = (0x23 * extract<7:0>(v6653))
  t478 = (0x24 * extract<7:0>(v6653))
  t479 = (0x25 * extract<7:0>(v6653))
  t480 = (0x26 * extract<7:0>(v6653))
  t481 = (0x27 * extract<7:0>(v6653))
  t482 = (0x28 * extract<7:0>(v6653))
  t483 = (0x29 * extract<7:0>(v6653))
  t484 = (0x2a * extract<7:0>(v6653))
  t485 = (0x2b * extract<7:0>(v6653))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1416d4887: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141782735: mov rbp, rsp
    rbp = v2770;

    // 0x14178273f: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14178274b: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141782753: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x141782778: mov rax, r15
    rax = v2839;

    // 0x14178277b: sub rax, rcx
    rax = t1;

    // 0x14178277e: imul rax, rdx
    rax = v2843;

    // 0x141782782: lea r10, [rax + rcx]
    r10 = t2;

    // 0x1417827b0: mov rdi, rsi
    rdi = v2904;

    // 0x1417827c4: mov rsi, r9
    rsi = v2792;

    // 0x1417827c7: sub rsi, rcx
    rsi = t3;

    // 0x1417827ca: add rdx, rsi
    rdx = t4;

    // 0x1417827cd: sub rdx, rax
    rdx = t5;

    // 0x1417827da: add rcx, rdx
    rcx = t6;

    // 0x1417827dd: imul rcx, rdi
    rcx = v2956;

    // 0x1417827e1: add r10, rcx
    r10 = t7;

    // 0x141782826: mov r10, r8
    r10 = v2807;

    // 0x14178282d: add rdx, rsi
    rdx = t8;

    // 0x141782830: sub rdx, rax
    rdx = t9;

    // 0x141782833: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14178283b: sub rdx, rcx
    rdx = t10;

    // 0x14178284c: add r12, rdx
    r12 = t11;

    // 0x14178284f: mov rdx, rax
    rdx = v3085;

    // 0x141782886: add r9, rcx
    r9 = v3138;

    // 0x1417828c2: mov rax, r9
    rax = v3157;

    // 0x1417828c9: mov r11, r9
    r11 = v3157;

    // 0x141782910: mov r13, r9
    r13 = v3157;

    // 0x141782983: mov rax, rcx
    rax = v3529;

    // 0x141782996: mov r11, qword ptr [rbp - 0x28]
    r11 = v2904;

    // 0x14178299a: imul rcx, r11
    rcx = v3559;

    // 0x1417829a8: mov r14, qword ptr [rbp - 0x60]
    r14 = v2807;

    // 0x1417829af: mov r9, qword ptr [rbp - 0x48]
    r9 = v2673;

    // 0x1417829b3: mov rdx, qword ptr [r9 + 0xc0]
    rdx = v2390;

    // 0x1417829e9: add rsi, rdx
    rsi = v3643;

    // 0x1417829ec: mov rax, qword ptr [r9]
    rax = v2710;

    // 0x1417829f3: mov rax, qword ptr [r9 + 8]
    rax = v2048;

    // 0x1417829fe: mov rax, qword ptr [r9 + 0x50]
    rax = v2054;

    // 0x141782a09: mov rax, qword ptr [r9 + 0x88]
    rax = v2058;

    // 0x141782a14: mov rax, qword ptr [r9 + 0xe8]
    rax = v2051;

    // 0x141782a1b: mov rdx, qword ptr [r9 + 0x150]
    rdx = v2403;

    // 0x141782a29: mov r13, qword ptr [r9 + 0x158]
    r13 = v2059;

    // 0x141782a30: mov rdx, qword ptr [r9 + 0x170]
    rdx = v2049;

    // 0x141782a3e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2968;

    // 0x141782a53: mov r8, qword ptr [rbp - 0x18]
    r8 = v2792;

    // 0x141782a5a: mov rdx, r15
    rdx = v3769;

    // 0x141782a6d: mov r12, qword ptr [rbp - 0x20]
    r12 = v2826;

    // 0x141782a71: imul rsi, r12
    rsi = v3789;

    // 0x141782a9d: mov rdx, r15
    rdx = v3769;

    // 0x141782ab0: imul rsi, r12
    rsi = v3855;

    // 0x141782adc: mov rdx, r15
    rdx = v3769;

    // 0x141782aef: imul rsi, r12
    rsi = v3919;

    // 0x141782b1b: mov rdx, r15
    rdx = v3769;

    // 0x141782b2e: imul rsi, r12
    rsi = v3983;

    // 0x141782b6d: imul rdx, r12
    rdx = v4045;

    // 0x141782b8c: mov rdi, rcx
    rdi = v4075;

    // 0x141782b8f: mov r8, rcx
    r8 = v4075;

    // 0x141782b92: xor rdi, rdx
    rdi = v4077;

    // 0x141782b99: mov rcx, rdi
    rcx = v4090;

    // 0x141782ba0: mov rsi, rdi
    rsi = v4090;

    // 0x141782bb7: mov r9, r8
    r9 = v4081;

    // 0x141782bba: mov r10, r8
    r10 = v4081;

    // 0x141782bbd: xor r9, rdi
    r9 = v4126;

    // 0x141782bc4: mov rcx, r9
    rcx = v4139;

    // 0x141782bcb: mov r8, r9
    r8 = v4139;

    // 0x141782bed: mov r9, r10
    r9 = v4130;

    // 0x141782bf0: mov rbx, r10
    rbx = v4130;

    // 0x141782bf3: xor r9, rdx
    r9 = v4190;

    // 0x141782bfa: mov rcx, r9
    rcx = v4203;

    // 0x141782c01: mov r10, r9
    r10 = v4203;

    // 0x141782c39: mov r9, rbx
    r9 = v4194;

    // 0x141782c43: xor r9, rdx
    r9 = v4269;

    // 0x141782c4a: mov rcx, r9
    rcx = v4291;

    // 0x141782c51: mov r10, r9
    r10 = v4291;

    // 0x141782c84: mov r9, rbx
    r9 = v4194;

    // 0x141782c87: xor r9, r8
    r9 = v4363;

    // 0x141782c8e: mov rcx, r9
    rcx = v4374;

    // 0x141782c95: mov r10, r9
    r10 = v4374;

    // 0x141782cc4: mov rbx, rcx
    rbx = v4442;

    // 0x141782cd1: mov r8, rax
    r8 = v3715;

    // 0x141782cd4: xor r8, rdi
    r8 = t12;

    // 0x141782cd7: imul r8, rdi
    r8 = t13;

    // 0x141782cdb: mov rcx, r8
    rcx = v4459;

    // 0x141782cde: shr rcx, 0x3c
    rcx = t14;

    // 0x141782ce2: mov rdx, r8
    rdx = v4459;

    // 0x141782ce5: shr rdx, 0x20
    rdx = t15;

    // 0x141782ce9: shr rdx, cl
    rdx = t16;

    // 0x141782cf6: mov r10, rax
    r10 = v3715;

    // 0x141782cf9: xor r10, r9
    r10 = t17;

    // 0x141782cfc: imul r10, r9
    r10 = t18;

    // 0x141782d00: mov rcx, r10
    rcx = v4499;

    // 0x141782d03: shr rcx, 0x3c
    rcx = t19;

    // 0x141782d07: mov rsi, r10
    rsi = v4499;

    // 0x141782d0a: shr rsi, 0x20
    rsi = t20;

    // 0x141782d0e: shr rsi, cl
    rsi = t21;

    // 0x141782d11: xor rdx, r8
    rdx = t22;

    // 0x141782d14: imul rdx, rdi
    rdx = t23;

    // 0x141782d18: xor rsi, r10
    rsi = t24;

    // 0x141782d1b: imul rsi, r9
    rsi = t25;

    // 0x141782d1f: xor rdx, rsi
    rdx = t26;

    // 0x141782d2c: xor r8, rdx
    r8 = t27;

    // 0x141782d39: mov rdi, rax
    rdi = v3715;

    // 0x141782d3c: xor rdi, rdx
    rdi = t28;

    // 0x141782d3f: imul rdi, rdx
    rdi = t29;

    // 0x141782d43: mov rcx, rdi
    rcx = v4577;

    // 0x141782d46: shr rcx, 0x3c
    rcx = t30;

    // 0x141782d4a: mov r9, rdi
    r9 = v4577;

    // 0x141782d4d: shr r9, 0x20
    r9 = t31;

    // 0x141782d51: shr r9, cl
    r9 = t32;

    // 0x141782d54: xor r9, rdi
    r9 = t33;

    // 0x141782d57: imul r9, rdx
    r9 = t34;

    // 0x141782d5b: xor r9, rsi
    r9 = t35;

    // 0x141782d68: xor rcx, r9
    rcx = t36;

    // 0x141782d7f: sub rdi, rbx
    rdi = v4653;

    // 0x141782d86: imul rdi, rdx
    rdi = v4655;

    // 0x141782d8a: or rcx, r8
    rcx = t37;

    // 0x141782d8d: sete dl
    rdx = t38;

    // 0x141782d9a: mov r9, rax
    r9 = v3715;

    // 0x141782d9d: xor r9, r8
    r9 = t39;

    // 0x141782da0: imul r9, r8
    r9 = t40;

    // 0x141782da4: mov rcx, r9
    rcx = v4698;

    // 0x141782da7: shr rcx, 0x3c
    rcx = t41;

    // 0x141782dab: mov r10, r9
    r10 = v4698;

    // 0x141782dae: shr r10, 0x20
    r10 = t42;

    // 0x141782db2: shr r10, cl
    r10 = t43;

    // 0x141782db5: xor r10, r9
    r10 = t44;

    // 0x141782db8: imul r10, r8
    r10 = t45;

    // 0x141782dbc: and r12b, dl
    r12 = t46;

    // 0x141782dbf: xor r10, rsi
    r10 = t47;

    // 0x141782dd1: sete dl
    rdx = t48;

    // 0x141782dd4: mov r9, rdx
    r9 = v4769;

    // 0x141782dd7: movzx edx, r12b
    rdx = t49;

    // 0x141782de5: xor rax, r8
    rax = t50;

    // 0x141782de8: imul rax, r8
    rax = t51;

    // 0x141782dec: mov rcx, rax
    rcx = v4786;

    // 0x141782def: shr rcx, 0x3c
    rcx = t52;

    // 0x141782df3: mov r10, rax
    r10 = v4786;

    // 0x141782df6: shr r10, 0x20
    r10 = t53;

    // 0x141782dfa: shr r10, cl
    r10 = t54;

    // 0x141782dfd: and r9d, edx
    r9 = t55;

    // 0x141782e04: xor r10, rax
    r10 = t56;

    // 0x141782e07: imul r10, r8
    r10 = t57;

    // 0x141782e0b: xor r10, rsi
    r10 = t58;

    // 0x141782e12: add rdi, rbx
    rdi = v4674;

    // 0x141782e15: mov rax, r10
    rax = v4845;

    // 0x141782e18: sub rax, rdi
    rax = t59;

    // 0x141782e25: add r8, rax
    r8 = t60;

    // 0x141782e28: imul r8, r9
    r8 = t61;

    // 0x141782e2c: add r8, rdi
    r8 = t62;

    // 0x141782e39: mov rsi, r13
    rsi = v3730;

    // 0x141782e3c: xor rsi, rdx
    rsi = t63;

    // 0x141782e3f: imul rsi, rdx
    rsi = t64;

    // 0x141782e43: mov rcx, rsi
    rcx = v4914;

    // 0x141782e46: shr rcx, 0x3c
    rcx = t65;

    // 0x141782e4a: mov rax, rsi
    rax = v4914;

    // 0x141782e4d: shr rax, 0x20
    rax = t66;

    // 0x141782e51: shr rax, cl
    rax = t67;

    // 0x141782e54: xor rax, rsi
    rax = t68;

    // 0x141782e61: mov r9, r13
    r9 = v3730;

    // 0x141782e64: xor r9, rdi
    r9 = t69;

    // 0x141782e67: imul r9, rdi
    r9 = t70;

    // 0x141782e6b: mov rcx, r9
    rcx = v4961;

    // 0x141782e6e: shr rcx, 0x3c
    rcx = t71;

    // 0x141782e72: mov rsi, r9
    rsi = v4961;

    // 0x141782e75: shr rsi, 0x20
    rsi = t72;

    // 0x141782e79: shr rsi, cl
    rsi = t73;

    // 0x141782e7c: imul rax, rdx
    rax = t74;

    // 0x141782e80: xor rsi, r9
    rsi = t75;

    // 0x141782e83: imul rsi, rdi
    rsi = t76;

    // 0x141782e87: xor rsi, rax
    rsi = t77;

    // 0x141782e94: mov rdi, r13
    rdi = v3730;

    // 0x141782e97: xor rdi, rdx
    rdi = t78;

    // 0x141782e9a: imul rdi, rdx
    rdi = t79;

    // 0x141782e9e: mov rcx, rdi
    rcx = v5023;

    // 0x141782ea1: shr rcx, 0x3c
    rcx = t80;

    // 0x141782ea5: mov r9, rdi
    r9 = v5023;

    // 0x141782ea8: shr r9, 0x20
    r9 = t81;

    // 0x141782eac: shr r9, cl
    r9 = t82;

    // 0x141782eb9: xor rcx, rsi
    rcx = t83;

    // 0x141782ebc: xor r9, rdi
    r9 = t84;

    // 0x141782ebf: imul r9, rdx
    r9 = t85;

    // 0x141782ec3: xor r9, rax
    r9 = t86;

    // 0x141782ed0: xor rdx, r9
    rdx = t87;

    // 0x141782ee3: sub rbx, r8
    rbx = t88;

    // 0x141782eee: imul rbx, rsi
    rbx = v5099;

    // 0x141782ef2: or rdx, rcx
    rdx = t89;

    // 0x141782ef5: sete dl
    rdx = t90;

    // 0x141782ef8: and dl, r11b
    rdx = t91;

    // 0x141782f09: mov r9, r13
    r9 = v3730;

    // 0x141782f0c: xor r9, rsi
    r9 = t92;

    // 0x141782f0f: imul r9, rsi
    r9 = t93;

    // 0x141782f13: mov rcx, r9
    rcx = v5162;

    // 0x141782f16: shr rcx, 0x3c
    rcx = t94;

    // 0x141782f1a: mov r10, r9
    r10 = v5162;

    // 0x141782f1d: shr r10, 0x20
    r10 = t95;

    // 0x141782f21: shr r10, cl
    r10 = t96;

    // 0x141782f24: xor r10, r9
    r10 = t97;

    // 0x141782f27: imul r10, rsi
    r10 = t98;

    // 0x141782f2b: xor r10, rax
    r10 = t99;

    // 0x141782f3d: sete sil
    rsi = t100;

    // 0x141782f41: mov r11, rsi
    r11 = v5226;

    // 0x141782f4e: xor r13, rsi
    r13 = t101;

    // 0x141782f51: imul r13, rsi
    r13 = t102;

    // 0x141782f55: mov rcx, r13
    rcx = v5239;

    // 0x141782f58: shr rcx, 0x3c
    rcx = t103;

    // 0x141782f5c: mov r10, r13
    r10 = v5239;

    // 0x141782f5f: shr r10, 0x20
    r10 = t104;

    // 0x141782f63: shr r10, cl
    r10 = t105;

    // 0x141782f66: movzx ecx, dl
    rcx = t106;

    // 0x141782f69: and r11d, ecx
    r11 = t107;

    // 0x141782f6c: mov r15, r11
    r15 = v5273;

    // 0x141782f73: xor r10, r13
    r10 = t108;

    // 0x141782f76: imul r10, rsi
    r10 = t109;

    // 0x141782f7a: xor r10, rax
    r10 = t110;

    // 0x141782f7d: sub r10, r8
    r10 = t111;

    // 0x141782f80: sub r10, rbx
    r10 = t112;

    // 0x141782f8d: add rdi, r10
    rdi = t113;

    // 0x141782f9a: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3702;

    // 0x141782f9e: mov rdx, rsi
    rdx = v5339;

    // 0x141782fa1: xor rdx, rax
    rdx = t114;

    // 0x141782fa4: imul rdx, rax
    rdx = t115;

    // 0x141782fa8: mov rcx, rdx
    rcx = v5350;

    // 0x141782fab: shr rcx, 0x3c
    rcx = t116;

    // 0x141782faf: mov r10, rdx
    r10 = v5350;

    // 0x141782fb2: shr r10, 0x20
    r10 = t117;

    // 0x141782fb6: shr r10, cl
    r10 = t118;

    // 0x141782fc3: mov r11, rsi
    r11 = v5339;

    // 0x141782fc6: xor r11, r9
    r11 = t119;

    // 0x141782fc9: imul r11, r9
    r11 = t120;

    // 0x141782fcd: mov rcx, r11
    rcx = v5390;

    // 0x141782fd0: shr rcx, 0x3c
    rcx = t121;

    // 0x141782fd4: mov r12, r11
    r12 = v5390;

    // 0x141782fd7: shr r12, 0x20
    r12 = t122;

    // 0x141782fdb: shr r12, cl
    r12 = t123;

    // 0x141782fde: xor r10, rdx
    r10 = t124;

    // 0x141782fe1: imul r10, rax
    r10 = t125;

    // 0x141782fe5: xor r12, r11
    r12 = t126;

    // 0x141782fe8: imul r12, r9
    r12 = t127;

    // 0x141782fec: xor r12, r10
    r12 = t128;

    // 0x141782ff9: xor rax, r12
    rax = t129;

    // 0x141783006: mov r9, rsi
    r9 = v5339;

    // 0x141783009: xor r9, rdx
    r9 = t130;

    // 0x14178300c: imul r9, rdx
    r9 = t131;

    // 0x141783010: mov rcx, r9
    rcx = v5468;

    // 0x141783013: shr rcx, 0x3c
    rcx = t132;

    // 0x141783017: mov r11, r9
    r11 = v5468;

    // 0x14178301a: shr r11, 0x20
    r11 = t133;

    // 0x14178301e: shr r11, cl
    r11 = t134;

    // 0x141783021: xor r11, r9
    r11 = t135;

    // 0x141783024: imul r11, rdx
    r11 = t136;

    // 0x141783028: xor r11, r10
    r11 = t137;

    // 0x141783035: xor r12, r11
    r12 = t138;

    // 0x141783042: mov r9, rsi
    r9 = v5339;

    // 0x141783045: mov r13, rsi
    r13 = v5339;

    // 0x141783048: xor r9, rdx
    r9 = t139;

    // 0x14178304b: imul r9, rdx
    r9 = t140;

    // 0x14178304f: mov rcx, r9
    rcx = v5537;

    // 0x141783052: shr rcx, 0x3c
    rcx = t141;

    // 0x141783056: mov r11, r9
    r11 = v5537;

    // 0x141783059: shr r11, 0x20
    r11 = t142;

    // 0x14178305d: shr r11, cl
    r11 = t143;

    // 0x141783060: or r12, rax
    r12 = t144;

    // 0x141783063: xor r11, r9
    r11 = t145;

    // 0x141783066: imul r11, rdx
    r11 = t146;

    // 0x14178306a: xor r11, r10
    r11 = t147;

    // 0x141783077: xor rcx, r11
    rcx = t148;

    // 0x14178307a: imul rdi, r15
    rdi = t149;

    // 0x14178307e: mov rax, qword ptr [rbp - 8]
    rax = v3034;

    // 0x141783088: lea rdx, [rbx + rdi]
    rdx = t150;

    // 0x14178308c: add rdx, r8
    rdx = t151;

    // 0x141783099: sub rsi, rdx
    rsi = t152;

    // 0x1417830a4: or rcx, r12
    rcx = t153;

    // 0x1417830ad: sete r11b
    r11 = t154;

    // 0x1417830be: mov rax, r13
    rax = v5528;

    // 0x1417830c1: xor rax, r12
    rax = t155;

    // 0x1417830c4: imul rax, r12
    rax = t156;

    // 0x1417830c8: mov rcx, rax
    rcx = v5670;

    // 0x1417830cb: shr rcx, 0x3c
    rcx = t157;

    // 0x1417830cf: mov r13, rax
    r13 = v5670;

    // 0x1417830d2: shr r13, 0x20
    r13 = t158;

    // 0x1417830d6: shr r13, cl
    r13 = t159;

    // 0x1417830d9: xor r13, rax
    r13 = t160;

    // 0x1417830dc: imul r13, r12
    r13 = t161;

    // 0x1417830e0: xor r13, r10
    r13 = t162;

    // 0x1417830e3: sub r13, r8
    r13 = t163;

    // 0x1417830e6: sub r13, rbx
    r13 = t164;

    // 0x1417830e9: sub r13, rdi
    r13 = t165;

    // 0x1417830ec: sub r13, rsi
    r13 = v5733;

    // 0x1417830f9: add rax, r13
    rax = t166;

    // 0x1417830fc: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3663;

    // 0x141783100: add rdx, rbx
    rdx = t167;

    // 0x141783103: add rdx, rsi
    rdx = v5761;

    // 0x141783110: add rcx, rdx
    rcx = t168;

    // 0x141783117: add rcx, rax
    rcx = v5779;

    // 0x14178311a: mov r10, rcx
    r10 = v5791;

    // 0x141783145: mov rax, r14
    rax = v3575;

    // 0x14178315c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3702;

    // 0x141783160: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3676;

    // 0x141783167: sub rdx, rsi
    rdx = t169;

    // 0x14178316a: xor rcx, qword ptr [rbp - 0x38]
    rcx = t170;

    // 0x14178316e: sub rcx, rsi
    rcx = t171;

    // 0x141783179: mov r8, qword ptr [rbp - 0x30]
    r8 = v2874;

    // 0x14178317d: or r8, rdi
    r8 = v5893;

    // 0x141783180: or r8, qword ptr [rbp - 0x10]
    r8 = v5273;

    // 0x141783184: mov rax, r8
    rax = v5909;

    // 0x141783187: mov r13, r8
    r13 = v5909;

    // 0x14178318a: imul rax, rdx
    rax = t172;

    // 0x14178318e: sub rcx, rax
    rcx = t173;

    // 0x141783191: sub rdx, rax
    rdx = t174;

    // 0x141783194: add rax, rsi
    rax = t175;

    // 0x14178319b: add rax, rcx
    rax = v5940;

    // 0x14178319e: sub rdx, rcx
    rdx = v5932;

    // 0x1417831a1: mov rcx, r11
    rcx = v5652;

    // 0x1417831ac: add rdx, rax
    rdx = v5952;

    // 0x1417831af: mov rax, rdx
    rax = v5985;

    // 0x1417831b2: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2673;

    // 0x1417831bd: mov r10, rdx
    r10 = v5995;

    // 0x1417831c0: mov rax, qword ptr [rbp - 0xa8]
    rax = v3689;

    // 0x1417831c7: mov r11, qword ptr [rbp - 0x90]
    r11 = v4013;

    // 0x1417831ce: sub rax, r11
    rax = v6021;

    // 0x1417831d1: or r9, rcx
    r9 = v5968;

    // 0x1417831d4: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4816;

    // 0x1417831d8: mov r14, rdx
    r14 = v6040;

    // 0x1417831db: mov r12, qword ptr [rbp - 0x68]
    r12 = v4635;

    // 0x1417831df: or r14, r12
    r14 = t176;

    // 0x1417831e2: mov r8, rbx
    r8 = v5759;

    // 0x141783207: imul rcx, r12
    rcx = v6083;

    // 0x14178320f: or r12, rdx
    r12 = t177;

    // 0x141783212: mov rdx, r9
    rdx = v6033;

    // 0x141783219: or r12, r9
    r12 = v6102;

    // 0x14178321c: mov r9, qword ptr [rbp - 0x10]
    r9 = v5273;

    // 0x141783220: or r12, r9
    r12 = t178;

    // 0x141783223: imul rax, r12
    rax = t179;

    // 0x141783227: add rax, r11
    rax = v6138;

    // 0x14178322e: mov rax, qword ptr [rbp - 0xe0]
    rax = v3004;

    // 0x141783235: or rax, rdi
    rax = v6161;

    // 0x141783238: or rax, qword ptr [rbp - 0x58]
    rax = v6163;

    // 0x14178323c: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3732;

    // 0x141783243: sub rdi, rsi
    rdi = t180;

    // 0x141783246: imul rax, rdi
    rax = v6179;

    // 0x14178324a: add rax, rsi
    rax = t181;

    // 0x14178324d: mov rdi, rsi
    rdi = v5862;

    // 0x141783250: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3949;

    // 0x141783257: sub rdi, rsi
    rdi = v6199;

    // 0x14178325a: imul rdi, r12
    rdi = t182;

    // 0x14178325e: add rdi, rsi
    rdi = v6211;

    // 0x141783268: or r13, rdx
    r13 = v5918;

    // 0x14178326b: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3085;

    // 0x141783272: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3529;

    // 0x14178327c: imul rdi, r13
    rdi = t183;

    // 0x141783280: add rdi, r11
    rdi = t184;

    // 0x14178328a: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3717;

    // 0x141783291: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3821;

    // 0x141783298: sub r11, rsi
    r11 = v6276;

    // 0x14178329b: imul r11, r12
    r11 = t185;

    // 0x14178329f: add r11, rsi
    r11 = v6288;

    // 0x1417832a9: mov r11, qword ptr [rbp - 0x38]
    r11 = v3730;

    // 0x1417832ad: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3885;

    // 0x1417832b4: sub r11, rdx
    r11 = v6311;

    // 0x1417832b7: imul r11, r12
    r11 = t186;

    // 0x1417832bb: add r11, rdx
    r11 = v6323;

    // 0x1417832cc: mov rax, qword ptr [rbp - 0x88]
    rax = v4194;

    // 0x1417832d3: sub r15, rax
    r15 = v5835;

    // 0x1417832e3: imul rdi, r14
    rdi = t187;

    // 0x1417832e7: add rdi, rax
    rdi = v6377;

    // 0x1417832f1: add r8, qword ptr [rbp - 0x70]
    r8 = t188;

    // 0x1417832f5: sub r8, rcx
    r8 = t189;

    // 0x141783302: add rdx, r8
    rdx = t190;

    // 0x141783305: imul rdx, qword ptr [rbp - 0x18]
    rdx = t191;

    // 0x14178331b: add rsi, rdx
    rsi = t192;

    // 0x141783325: add rbx, qword ptr [rbp - 0x78]
    rbx = v6065;

    // 0x141783330: or r9, qword ptr [rbp - 0x20]
    r9 = t193;

    // 0x14178333e: imul rax, r14
    rax = t194;

    // 0x141783353: imul rdx, r14
    rdx = t195;

    // 0x141783361: add rcx, rdx
    rcx = t196;

    // 0x141783364: imul rcx, r9
    rcx = t197;

    // 0x141783368: sub rdx, rcx
    rdx = t198;

    // 0x14178336b: mov rsi, rdx
    rsi = v6527;

    // 0x141783378: add rdx, rsi
    rdx = t199;

    // 0x141783380: add rax, qword ptr [rbp - 0x50]
    rax = t200;

    // 0x141783384: add rax, rcx
    rax = t201;

    // 0x141783387: add rax, rdx
    rax = v6559;

    // 0x141783394: add rcx, rax
    rcx = t202;

    // 0x141783397: add rcx, qword ptr [rbp - 0x28]
    rcx = t203;

    // 0x14178339b: mov r12, r10
    r12 = v6019;

    // 0x1417833a5: pop rbp
    rbp = v2057;

    // 0x1403a17e9: mov rsp, r12
    rsp = v6593;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5993;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6142;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6215;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6257;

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
    rbx = v6292;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6327;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6191;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a17f9: call qword ptr [rsp + 8]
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

    // 0x140393e0a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1416d4898: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1416d48a9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141782734: push rbp
    *(uint8_t*)0x7fff001fee37 = t260;
    *(uint8_t*)0x7fff001fee36 = t261;
    *(uint8_t*)0x7fff001fee35 = t262;
    *(uint8_t*)0x7fff001fee34 = t263;
    *(uint8_t*)0x7fff001fee33 = t264;
    *(uint8_t*)0x7fff001fee32 = t265;
    *(uint8_t*)0x7fff001fee31 = t266;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141782747: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x141782767: cmp r8, rax
    *(bytes<0>*)<sym> = 0x8844415157b325b4;

    // 0x14178276d: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2826;

    // 0x141782792: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x2127696fd8cd9f6b;

    // 0x141782799: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2874;

    // 0x1417827a9: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x2127696fd8cd9f6c;

    // 0x1417827b3: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2904;

    // 0x1417827e4: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t288;
    *(uint8_t*)0x7fff001fee26 = t289;
    *(uint8_t*)0x7fff001fee25 = t290;
    *(uint8_t*)0x7fff001fee24 = t291;
    *(uint8_t*)0x7fff001fee23 = t292;
    *(uint8_t*)0x7fff001fee22 = t293;
    *(uint8_t*)0x7fff001fee21 = t294;
    *(uint64_t*)0x7fff001fee20 = v2968;

    // 0x1417827f4: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xe3c41334636e90c7;

    // 0x1417827fb: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3004;

    // 0x14178280e: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xe3c41334636e90c8;

    // 0x141782815: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v3034;

    // 0x141782829: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0xbd;
    *(uint8_t*)0x7fff001fedd6 = 0xf4;
    *(uint8_t*)0x7fff001fedd5 = 0xae;
    *(uint8_t*)0x7fff001fedd4 = 0xd9;
    *(uint8_t*)0x7fff001fedd3 = 0x36;
    *(uint8_t*)0x7fff001fedd2 = 0xa1;
    *(uint8_t*)0x7fff001fedd1 = 0xfa;
    *(uint64_t*)0x7fff001fedd0 = v2807;

    // 0x14178283e: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x141782852: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3085;

    // 0x1417828d9: cmp edx, 0xcb11ac
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417828e6: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141782924: cmp edx, 0xa353f1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14178292f: test edi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141782944: test r11d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141782953: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14178297c: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xe1;
    *(uint8_t*)0x7fff001fed66 = 0x4b;
    *(uint8_t*)0x7fff001fed65 = 0xa3;
    *(uint8_t*)0x7fff001fed64 = 0x53;
    *(uint8_t*)0x7fff001fed63 = 0xf1;
    *(uint8_t*)0x7fff001fed62 = 0xcb;
    *(uint8_t*)0x7fff001fed61 = 0x11;
    *(uint64_t*)0x7fff001fed60 = v3529;

    // 0x1417829ba: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x40;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x3d;
    *(uint64_t*)0x7fff001fede0 = v3586;

    // 0x1417829ef: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x11;
    *(uint8_t*)0x7fff001fedb6 = 0x4a;
    *(uint8_t*)0x7fff001fedb5 = 0xf7;
    *(uint8_t*)0x7fff001fedb4 = 0x7;
    *(uint8_t*)0x7fff001fedb3 = 0xe1;
    *(uint8_t*)0x7fff001fedb2 = 0xd5;
    *(uint8_t*)0x7fff001fedb1 = 0xc;
    *(uint64_t*)0x7fff001fedb0 = v3663;

    // 0x1417829f7: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t295;
    *(uint8_t*)0x7fff001fed9e = t296;
    *(uint8_t*)0x7fff001fed9d = t297;
    *(uint8_t*)0x7fff001fed9c = t298;
    *(uint8_t*)0x7fff001fed9b = t299;
    *(uint8_t*)0x7fff001fed9a = t300;
    *(uint8_t*)0x7fff001fed99 = t301;
    *(uint64_t*)0x7fff001fed98 = v3676;

    // 0x141782a02: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t302;
    *(uint8_t*)0x7fff001fed8e = t303;
    *(uint8_t*)0x7fff001fed8d = t304;
    *(uint8_t*)0x7fff001fed8c = t305;
    *(uint8_t*)0x7fff001fed8b = t306;
    *(uint8_t*)0x7fff001fed8a = t307;
    *(uint8_t*)0x7fff001fed89 = t308;
    *(uint64_t*)0x7fff001fed88 = v3689;

    // 0x141782a10: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t309;
    *(uint8_t*)0x7fff001fedf6 = t310;
    *(uint8_t*)0x7fff001fedf5 = t311;
    *(uint8_t*)0x7fff001fedf4 = t312;
    *(uint8_t*)0x7fff001fedf3 = t313;
    *(uint8_t*)0x7fff001fedf2 = t314;
    *(uint8_t*)0x7fff001fedf1 = t315;
    *(uint64_t*)0x7fff001fedf0 = v3702;

    // 0x141782a22: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t316;
    *(uint8_t*)0x7fff001fed6e = t317;
    *(uint8_t*)0x7fff001fed6d = t318;
    *(uint8_t*)0x7fff001fed6c = t319;
    *(uint8_t*)0x7fff001fed6b = t320;
    *(uint8_t*)0x7fff001fed6a = t321;
    *(uint8_t*)0x7fff001fed69 = t322;
    *(uint64_t*)0x7fff001fed68 = v3717;

    // 0x141782a37: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t323;
    *(uint8_t*)0x7fff001fed76 = t324;
    *(uint8_t*)0x7fff001fed75 = t325;
    *(uint8_t*)0x7fff001fed74 = t326;
    *(uint8_t*)0x7fff001fed73 = t327;
    *(uint8_t*)0x7fff001fed72 = t328;
    *(uint8_t*)0x7fff001fed71 = t329;
    *(uint64_t*)0x7fff001fed70 = v3732;

    // 0x141782a42: mov qword ptr [r12 + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0xe1;
    *(uint8_t*)0x7fff001ff00e = 0x4b;
    *(uint8_t*)0x7fff001ff00d = 0xa3;
    *(uint8_t*)0x7fff001ff00c = 0x53;
    *(uint8_t*)0x7fff001ff00b = 0xf1;
    *(uint8_t*)0x7fff001ff00a = 0xcb;
    *(uint8_t*)0x7fff001ff009 = 0x11;
    *(uint64_t*)0x7fff001ff008 = v3655;

    // 0x141782a89: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3821;

    // 0x141782ac8: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3885;

    // 0x141782b07: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3949;

    // 0x141782b46: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4013;

    // 0x141782c3c: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4194;

    // 0x141782cb3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x90fb438c92bae3ae;

    // 0x141782d71: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4635;

    // 0x141782d82: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4446;

    // 0x141782dce: cmp r10, rcx
    *(bytes<0>*)<sym> = t330;

    // 0x141782dd7: movzx edx, r12b
    *(bytes<0>*)<sym> = t331;
    *(bytes<0>*)<sym> = t332;

    // 0x141782dfd: and r9d, edx
    *(bytes<0>*)<sym> = t333;

    // 0x141782e00: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t334;
    *(uint8_t*)0x7fff001fee1e = t335;
    *(uint8_t*)0x7fff001fee1d = t336;
    *(uint8_t*)0x7fff001fee1c = t337;
    *(uint8_t*)0x7fff001fee1b = t338;
    *(uint8_t*)0x7fff001fee1a = t339;
    *(uint8_t*)0x7fff001fee19 = t340;
    *(uint64_t*)0x7fff001fee18 = v4816;

    // 0x141782e0e: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t341;
    *(uint8_t*)0x7fff001fedc6 = t342;
    *(uint8_t*)0x7fff001fedc5 = t343;
    *(uint8_t*)0x7fff001fedc4 = t344;
    *(uint8_t*)0x7fff001fedc3 = t345;
    *(uint8_t*)0x7fff001fedc2 = t346;
    *(uint8_t*)0x7fff001fedc1 = t347;
    *(uint64_t*)0x7fff001fedc0 = v4845;

    // 0x141782eea: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5107;

    // 0x141782f05: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t348;
    *(uint8_t*)0x7fff001fedfe = t349;
    *(uint8_t*)0x7fff001fedfd = t350;
    *(uint8_t*)0x7fff001fedfc = t351;
    *(uint8_t*)0x7fff001fedfb = t352;
    *(uint8_t*)0x7fff001fedfa = t353;
    *(uint8_t*)0x7fff001fedf9 = t354;
    *(uint64_t*)0x7fff001fedf8 = v3730;

    // 0x141782f3a: cmp r10, rcx
    *(bytes<0>*)<sym> = t355;

    // 0x141782f66: movzx ecx, dl
    *(bytes<0>*)<sym> = t356;
    *(bytes<0>*)<sym> = t357;

    // 0x141782f69: and r11d, ecx
    *(bytes<0>*)<sym> = t358;

    // 0x141782f6f: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t359;
    *(uint8_t*)0x7fff001fee26 = t360;
    *(uint8_t*)0x7fff001fee25 = t361;
    *(uint8_t*)0x7fff001fee24 = t362;
    *(uint8_t*)0x7fff001fee23 = t363;
    *(uint8_t*)0x7fff001fee22 = t364;
    *(uint8_t*)0x7fff001fee21 = t365;
    *(uint64_t*)0x7fff001fee20 = v5273;

    // 0x14178311d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t366;
    *(uint8_t*)0x7fff001fee0e = t367;
    *(uint8_t*)0x7fff001fee0d = t368;
    *(uint8_t*)0x7fff001fee0c = t369;
    *(uint8_t*)0x7fff001fee0b = t370;
    *(uint8_t*)0x7fff001fee0a = t371;
    *(uint8_t*)0x7fff001fee09 = t372;
    *(uint64_t*)0x7fff001fee08 = v5791;

    // 0x141783158: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x19;
    *(uint8_t*)0x7fff001fee2e = 0x66;
    *(uint8_t*)0x7fff001fee2d = 0x17;
    *(uint8_t*)0x7fff001fee2c = 0x7f;
    *(uint8_t*)0x7fff001fee2b = 0xe2;
    *(uint8_t*)0x7fff001fee2a = 0x15;
    *(uint8_t*)0x7fff001fee29 = 0x98;
    *(uint64_t*)0x7fff001fee28 = v5844;

    // 0x1417831a4: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5652;

    // 0x1417831b6: mov qword ptr [rdx], r10
    *(uint8_t*)0x7fff001fee47 = t373;
    *(uint8_t*)0x7fff001fee46 = t374;
    *(uint8_t*)0x7fff001fee45 = t375;
    *(uint8_t*)0x7fff001fee44 = t376;
    *(uint8_t*)0x7fff001fee43 = t377;
    *(uint8_t*)0x7fff001fee42 = t378;
    *(uint8_t*)0x7fff001fee41 = t379;
    *(uint64_t*)0x7fff001fee40 = v5799;

    // 0x1417831b9: mov qword ptr [rdx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t380;
    *(uint8_t*)0x7fff001fee4e = t381;
    *(uint8_t*)0x7fff001fee4d = t382;
    *(uint8_t*)0x7fff001fee4c = t383;
    *(uint8_t*)0x7fff001fee4b = t384;
    *(uint8_t*)0x7fff001fee4a = t385;
    *(uint8_t*)0x7fff001fee49 = t386;
    *(uint64_t*)0x7fff001fee48 = v5993;

    // 0x141783215: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6033;

    // 0x14178322a: mov qword ptr [r10 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t387;
    *(uint8_t*)0x7fff001fee96 = t388;
    *(uint8_t*)0x7fff001fee95 = t389;
    *(uint8_t*)0x7fff001fee94 = t390;
    *(uint8_t*)0x7fff001fee93 = t391;
    *(uint8_t*)0x7fff001fee92 = t392;
    *(uint8_t*)0x7fff001fee91 = t393;
    *(uint64_t*)0x7fff001fee90 = v6142;

    // 0x141783261: mov qword ptr [r10 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t394;
    *(uint8_t*)0x7fff001feece = t395;
    *(uint8_t*)0x7fff001feecd = t396;
    *(uint8_t*)0x7fff001feecc = t397;
    *(uint8_t*)0x7fff001feecb = t398;
    *(uint8_t*)0x7fff001feeca = t399;
    *(uint8_t*)0x7fff001feec9 = t400;
    *(uint64_t*)0x7fff001feec8 = v6215;

    // 0x141783283: mov qword ptr [r10 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t401;
    *(uint8_t*)0x7fff001fef36 = t402;
    *(uint8_t*)0x7fff001fef35 = t403;
    *(uint8_t*)0x7fff001fef34 = t404;
    *(uint8_t*)0x7fff001fef33 = t405;
    *(uint8_t*)0x7fff001fef32 = t406;
    *(uint8_t*)0x7fff001fef31 = t407;
    *(uint64_t*)0x7fff001fef30 = v6257;

    // 0x1417832a2: mov qword ptr [r10 + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = t408;
    *(uint8_t*)0x7fff001fef96 = t409;
    *(uint8_t*)0x7fff001fef95 = t410;
    *(uint8_t*)0x7fff001fef94 = t411;
    *(uint8_t*)0x7fff001fef93 = t412;
    *(uint8_t*)0x7fff001fef92 = t413;
    *(uint8_t*)0x7fff001fef91 = t414;
    *(uint64_t*)0x7fff001fef90 = v6292;

    // 0x1417832be: mov qword ptr [r10 + 0x158], r11
    *(uint8_t*)0x7fff001fef9f = t415;
    *(uint8_t*)0x7fff001fef9e = t416;
    *(uint8_t*)0x7fff001fef9d = t417;
    *(uint8_t*)0x7fff001fef9c = t418;
    *(uint8_t*)0x7fff001fef9b = t419;
    *(uint8_t*)0x7fff001fef9a = t420;
    *(uint8_t*)0x7fff001fef99 = t421;
    *(uint64_t*)0x7fff001fef98 = v6327;

    // 0x1417832c5: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t422;
    *(uint8_t*)0x7fff001fefb6 = t423;
    *(uint8_t*)0x7fff001fefb5 = t424;
    *(uint8_t*)0x7fff001fefb4 = t425;
    *(uint8_t*)0x7fff001fefb3 = t426;
    *(uint8_t*)0x7fff001fefb2 = t427;
    *(uint8_t*)0x7fff001fefb1 = t428;
    *(uint64_t*)0x7fff001fefb0 = v6191;

    // 0x1417832ea: mov qword ptr [r10 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t429;
    *(uint8_t*)0x7fff001fefde = t430;
    *(uint8_t*)0x7fff001fefdd = t431;
    *(uint8_t*)0x7fff001fefdc = t432;
    *(uint8_t*)0x7fff001fefdb = t433;
    *(uint8_t*)0x7fff001fefda = t434;
    *(uint8_t*)0x7fff001fefd9 = t435;
    *(uint64_t*)0x7fff001fefd8 = v6381;

    // 0x14178331e: mov qword ptr [r10 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t436;
    *(uint8_t*)0x7fff001fefe6 = t437;
    *(uint8_t*)0x7fff001fefe5 = t438;
    *(uint8_t*)0x7fff001fefe4 = t439;
    *(uint8_t*)0x7fff001fefe3 = t440;
    *(uint8_t*)0x7fff001fefe2 = t441;
    *(uint8_t*)0x7fff001fefe1 = t442;
    *(uint64_t*)0x7fff001fefe0 = v6448;

    // 0x141783329: mov qword ptr [r10 + 0x1a8], rbx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x44;
    *(uint8_t*)0x7fff001fefe9 = 0x30;
    *(uint64_t*)0x7fff001fefe8 = v6467;

    // 0x1403a17ec: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x17;
    *(uint64_t*)0x7fff001fee38 = 0x1403a17f1;

    // 0x1403a17f9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x17;
    *(uint64_t*)0x7fff001feff8 = 0x1403a17fd;

    // 0xe14ba353f1cb11ac: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t443;
    *(uint8_t*)0xe14ba353f1cb11ac = t443;

    // 0xe14ba353f1cb11ae: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t444;
    *(uint8_t*)0xe14ba353f1cb11ac = t444;

    // 0xe14ba353f1cb11b0: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t445;
    *(uint8_t*)0xe14ba353f1cb11ac = t445;

    // 0xe14ba353f1cb11b2: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t446;
    *(uint8_t*)0xe14ba353f1cb11ac = t446;

    // 0xe14ba353f1cb11b4: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t447;
    *(uint8_t*)0xe14ba353f1cb11ac = t447;

    // 0xe14ba353f1cb11b6: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t448;
    *(uint8_t*)0xe14ba353f1cb11ac = t448;

    // 0xe14ba353f1cb11b8: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t449;
    *(uint8_t*)0xe14ba353f1cb11ac = t449;

    // 0xe14ba353f1cb11ba: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t450;
    *(uint8_t*)0xe14ba353f1cb11ac = t450;

    // 0xe14ba353f1cb11bc: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t451;
    *(uint8_t*)0xe14ba353f1cb11ac = t451;

    // 0xe14ba353f1cb11be: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t452;
    *(uint8_t*)0xe14ba353f1cb11ac = t452;

    // 0xe14ba353f1cb11c0: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t453;
    *(uint8_t*)0xe14ba353f1cb11ac = t453;

    // 0xe14ba353f1cb11c2: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t454;
    *(uint8_t*)0xe14ba353f1cb11ac = t454;

    // 0xe14ba353f1cb11c4: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t455;
    *(uint8_t*)0xe14ba353f1cb11ac = t455;

    // 0xe14ba353f1cb11c6: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t456;
    *(uint8_t*)0xe14ba353f1cb11ac = t456;

    // 0xe14ba353f1cb11c8: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t457;
    *(uint8_t*)0xe14ba353f1cb11ac = t457;

    // 0xe14ba353f1cb11ca: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t458;
    *(uint8_t*)0xe14ba353f1cb11ac = t458;

    // 0xe14ba353f1cb11cc: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t459;
    *(uint8_t*)0xe14ba353f1cb11ac = t459;

    // 0xe14ba353f1cb11ce: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t460;
    *(uint8_t*)0xe14ba353f1cb11ac = t460;

    // 0xe14ba353f1cb11d0: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t461;
    *(uint8_t*)0xe14ba353f1cb11ac = t461;

    // 0xe14ba353f1cb11d2: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t462;
    *(uint8_t*)0xe14ba353f1cb11ac = t462;

    // 0xe14ba353f1cb11d4: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t463;
    *(uint8_t*)0xe14ba353f1cb11ac = t463;

    // 0xe14ba353f1cb11d6: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t464;
    *(uint8_t*)0xe14ba353f1cb11ac = t464;

    // 0xe14ba353f1cb11d8: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t465;
    *(uint8_t*)0xe14ba353f1cb11ac = t465;

    // 0xe14ba353f1cb11da: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t466;
    *(uint8_t*)0xe14ba353f1cb11ac = t466;

    // 0xe14ba353f1cb11dc: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t467;
    *(uint8_t*)0xe14ba353f1cb11ac = t467;

    // 0xe14ba353f1cb11de: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t468;
    *(uint8_t*)0xe14ba353f1cb11ac = t468;

    // 0xe14ba353f1cb11e0: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t469;
    *(uint8_t*)0xe14ba353f1cb11ac = t469;

    // 0xe14ba353f1cb11e2: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t470;
    *(uint8_t*)0xe14ba353f1cb11ac = t470;

    // 0xe14ba353f1cb11e4: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t471;
    *(uint8_t*)0xe14ba353f1cb11ac = t471;

    // 0xe14ba353f1cb11e6: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t472;
    *(uint8_t*)0xe14ba353f1cb11ac = t472;

    // 0xe14ba353f1cb11e8: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t473;
    *(uint8_t*)0xe14ba353f1cb11ac = t473;

    // 0xe14ba353f1cb11ea: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t474;
    *(uint8_t*)0xe14ba353f1cb11ac = t474;

    // 0xe14ba353f1cb11ec: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t475;
    *(uint8_t*)0xe14ba353f1cb11ac = t475;

    // 0xe14ba353f1cb11ee: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t476;
    *(uint8_t*)0xe14ba353f1cb11ac = t476;

    // 0xe14ba353f1cb11f0: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t477;
    *(uint8_t*)0xe14ba353f1cb11ac = t477;

    // 0xe14ba353f1cb11f2: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t478;
    *(uint8_t*)0xe14ba353f1cb11ac = t478;

    // 0xe14ba353f1cb11f4: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t479;
    *(uint8_t*)0xe14ba353f1cb11ac = t479;

    // 0xe14ba353f1cb11f6: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t480;
    *(uint8_t*)0xe14ba353f1cb11ac = t480;

    // 0xe14ba353f1cb11f8: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t481;
    *(uint8_t*)0xe14ba353f1cb11ac = t481;

    // 0xe14ba353f1cb11fa: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t482;
    *(uint8_t*)0xe14ba353f1cb11ac = t482;

    // 0xe14ba353f1cb11fc: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t483;
    *(uint8_t*)0xe14ba353f1cb11ac = t483;

    // 0xe14ba353f1cb11fe: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t484;
    *(uint8_t*)0xe14ba353f1cb11ac = t484;

    // 0xe14ba353f1cb1200: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = t485;
    *(uint8_t*)0xe14ba353f1cb11ac = t485;
```
