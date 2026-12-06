# Devirtualized pseudocode — chain driver_14043eb05

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043eb05` |
| seed | `0x162a748bd1a7f4a9` |
| insns_emulated | `4000` |
| expected_insns | `1794` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25688` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1711 |
| raw mem_writes | 5931 |
| stmts after lifting | 3508 |
| constant-only writes before fold | 1728 |
| constant-only writes after fold  | 1728 |
| byte-stores coalesced | 176 |
| stmts killed by DCE | 1162 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2568a
```

## CSE common sub-expressions

```
    t1 = (v3292 ^ v3290)
    t2 = (v3294 * v3290)
    t3 = (v3305 >> 0x3c)
    t4 = (v3314 >> 0x20)
    t5 = (v3316 >> (zext<64>(extract<7:0>(v3307)) & 0x3f))
    t6 = (v3323 ^ v3301)
    t7 = (v3350 * v3290)
    t8 = (v3363 ^ v3361)
    t9 = (v3365 * v3361)
   t10 = (v3376 >> 0x3c)
   t11 = (v3385 >> 0x20)
   t12 = (v3387 >> (zext<64>(extract<7:0>(v3378)) & 0x3f))
   t13 = (v3394 ^ v3372)
   t14 = (v3401 * v3361)
   t15 = (v3357 ^ v3408)
   t16 = (v3423 ^ v3421)
   t17 = (v3436 * v3421)
   t18 = (v3447 >> 0x3c)
   t19 = (v3456 >> 0x20)
   t20 = (v3458 >> (zext<64>(extract<7:0>(v3449)) & 0x3f))
   t21 = (v3472 ^ v3412)
   t22 = (v3465 ^ v3443)
   t23 = (v3481 * v3421)
   t24 = (v3488 ^ v3419)
   t25 = (v3510 ^ v3503)
   t26 = (v3512 | v3474)
   t27 = (v3528 ^ v3526)
   t28 = (v3530 * v3526)
   t29 = (v3541 >> 0x3c)
   t30 = (v3550 >> 0x20)
   t31 = (v3552 >> (zext<64>(extract<7:0>(v3543)) & 0x3f))
   t32 = (v3559 ^ v3537)
   t33 = (v3566 * v3526)
   t34 = (v3573 ^ v3419)
   t35 = (v3584 ^ v3577)
   t36 = (v3586 | v3519)
   t37 = concat(0x0, ((v3607 == 1) ? 0x1 : 0x0))
   t38 = (v3735 * v2051)
   t39 = (v4550 ^ v4548)
   t40 = (v4552 * v4548)
   t41 = (v4563 >> 0x3c)
   t42 = (v4572 >> 0x20)
   t43 = (v4574 >> (zext<64>(extract<7:0>(v4565)) & 0x3f))
   t44 = (v4590 ^ v4588)
   t45 = (v4592 * v4588)
   t46 = (v4603 >> 0x3c)
   t47 = (v4612 >> 0x20)
   t48 = (v4614 >> (zext<64>(extract<7:0>(v4605)) & 0x3f))
   t49 = (v4581 ^ v4559)
   t50 = (v4628 * v4548)
   t51 = (v4621 ^ v4599)
   t52 = (v4639 * v4588)
   t53 = (v4646 ^ v4635)
   t54 = (v4657 + v4650)
   t55 = (v4669 ^ v4667)
   t56 = (v4671 * v4667)
   t57 = (v4682 >> 0x3c)
   t58 = (v4691 >> 0x20)
   t59 = (v4693 >> (zext<64>(extract<7:0>(v4684)) & 0x3f))
   t60 = (v4700 ^ v4678)
   t61 = (v4707 * v4667)
   t62 = (v4714 ^ v4635)
   t63 = (v4725 ^ v4718)
   t64 = (v4736 ^ v4734)
   t65 = (v4738 * v4734)
   t66 = (v4749 >> 0x3c)
   t67 = (v4758 >> 0x20)
   t68 = (v4760 >> (zext<64>(extract<7:0>(v4751)) & 0x3f))
   t69 = (v4767 ^ v4745)
   t70 = (v4774 * v4734)
   t71 = (v4781 ^ v4635)
   t72 = (v4792 ^ v4785)
   t73 = (v4794 | v4727)
   t74 = concat(0x0, ((v4813 == 1) ? 0x1 : 0x0))
   t75 = (v4819 ^ v4817)
   t76 = (v4821 * v4817)
   t77 = (v4832 >> 0x3c)
   t78 = (v4841 >> 0x20)
   t79 = (v4843 >> (zext<64>(extract<7:0>(v4834)) & 0x3f))
   t80 = (v4850 ^ v4828)
   t81 = (v4857 * v4817)
   t82 = (v4864 ^ v4635)
   t83 = concat(0x0, ((v4883 == 1) ? 0x1 : 0x0))
   t84 = zext<?>(v4889)
   t85 = (v4901 ^ v4899)
   t86 = (v4903 * v4899)
   t87 = (v4914 >> 0x3c)
   t88 = (v4923 >> 0x20)
   t89 = (v4925 >> (zext<64>(extract<7:0>(v4916)) & 0x3f))
   t90 = (v4941 ^ v4939)
   t91 = (v4943 * v4939)
   t92 = (v4954 >> 0x3c)
   t93 = (v4963 >> 0x20)
   t94 = (v4965 >> (zext<64>(extract<7:0>(v4956)) & 0x3f))
   t95 = (v4932 ^ v4910)
   t96 = (v4979 * v4899)
   t97 = (v4972 ^ v4950)
   t98 = (v4990 * v4939)
   t99 = (v4997 ^ v4986)
  t100 = (v5008 ^ v5001)
  t101 = (v5019 ^ v5017)
  t102 = (v5021 * v5017)
  t103 = (v5032 >> 0x3c)
  t104 = (v5041 >> 0x20)
  t105 = (v5043 >> (zext<64>(extract<7:0>(v5034)) & 0x3f))
  t106 = (v5050 ^ v5028)
  t107 = (v5057 * v5017)
  t108 = (v5064 ^ v4986)
  t109 = (v5075 ^ v5068)
  t110 = (v5086 ^ v5084)
  t111 = (v5088 * v5084)
  t112 = (v5099 >> 0x3c)
  t113 = (v5108 >> 0x20)
  t114 = (v5110 >> (zext<64>(extract<7:0>(v5101)) & 0x3f))
  t115 = (v5077 | v5010)
  t116 = (v5117 ^ v5095)
  t117 = (v5131 * v5084)
  t118 = (v5138 ^ v4986)
  t119 = (v5149 ^ v5142)
  t120 = (v4659 * v4897)
  t121 = (v5188 - v5158)
  t122 = (v5151 | v5124)
  t123 = concat(0x0, ((v5225 == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v5233)
  t125 = concat(extract<63:8>(v5124), 0x1)
  t126 = (v5250 | v5181)
  t127 = (v5252 | v5259)
  t128 = (v5279 | v5268)
  t129 = (v5304 * v5286)
  t130 = (v5310 + v5306)
  t131 = (v5312 * v3786)
  t132 = (v3786 ^ v5324)
  t133 = (v5326 * v5324)
  t134 = (v5337 >> 0x3c)
  t135 = (v5346 >> 0x20)
  t136 = (v5348 >> (zext<64>(extract<7:0>(v5339)) & 0x3f))
  t137 = (v5355 ^ v5333)
  t138 = (v5362 * v5324)
  t139 = (v5369 ^ v4986)
  t140 = (v5198 + v5158)
  t141 = (v5373 - v5380)
  t142 = (v5396 + v5388)
  t143 = (v5398 * v5234)
  t144 = (v5406 + v5380)
  t145 = (v5487 - v5410)
  t146 = (v5501 - v5410)
  t147 = (v5503 - v5497)
  t148 = (v5521 ^ v5519)
  t149 = (v5523 * v5519)
  t150 = (v5534 >> 0x3c)
  t151 = (v5543 >> 0x20)
  t152 = (v5545 >> (zext<64>(extract<7:0>(v5536)) & 0x3f))
  t153 = (v5559 + v5511)
  t154 = (v5552 ^ v5530)
  t155 = (v5569 * v5519)
  t156 = (v5576 ^ v3419)
  t157 = (v5591 + v5410)
  t158 = (v5580 - v5410)
  t159 = (v5601 - v5497)
  t160 = (v5625 - v5593)
  t161 = (v5647 + v5639)
  t162 = (v5593 + v3760)
  t163 = (v5673 + v5665)
  t164 = (v5712 * v5708)
  t165 = (v5718 * v5710)
  t166 = (v5726 + v5720)
  t167 = (v5720 - v5738)
  t168 = (v5708 + v5753)
  t169 = (v5761 * v5234)
  t170 = (v5234 | v5736)
  t171 = -(v5800)
  t172 = (v5810 * v5784)
  t173 = (v5822 * v5800)
  t174 = (v5824 - v5818)
  t175 = (v5836 + v5818)
  t176 = (v5840 + v5800)
  t177 = -(v5840)
  t178 = (v5858 - v5800)
  t179 = (v5860 + v3814)
  t180 = concat(extract<63:8>(v5977), 0x0)
  t181 = concat(extract<63:8>(v5800), ((v5225 == 0) ? 0x1 : 0x0))
  t182 = concat(extract<63:8>(v5800), (((v5225 == 0) ? 0x1 : 0x0) & 0x42))
  t183 = (v5784 | v5724)
  t184 = (v6035 * v6042)
  t185 = (v6026 + v6044)
  t186 = (v6056 + v6048)
  t187 = (v6017 * v6042)
  t188 = (v6066 * v6070)
  t189 = (v6058 + v6074)
  t190 = (v5753 - v5769)
  t191 = (v6112 + v6104)
  t192 = zext<?>(v6154)
  t193 = (v6146 | v6155)
  t194 = (v6170 * v6157)
  t195 = (v6178 + v6168)
  t196 = (v6201 * v6203)
  t197 = (v6209 + v6205)
  t198 = (v6211 * v6219)
  t199 = (v6236 * v6203)
  t200 = (v6242 + v6238)
  t201 = (v6244 * v3814)
  t202 = (v6269 * v6271)
  t203 = (v6072 * v6277)
  t204 = (v6279 + v6273)
  t205 = (v6301 * v6271)
  t206 = (v6271 * v6277)
  t207 = (v6074 - v6086)
  t208 = (v6303 + v6311)
  t209 = (v6293 + v6311)
  t210 = (v6307 + v6311)
  t211 = (v6086 + v6283)
  t212 = (v6435 - v6219)
  t213 = (v6452 + v6219)
  t214 = (v6104 - v6559)
  t215 = (v6569 + v6561)
  t216 = (v6591 + v6583)
  t217 = (v6613 + v6605)
  t218 = (v5714 + v3788)
  t219 = (v6627 + v5738)
  t220 = (v6635 + v5769)
  t221 = (v6643 + v6559)
  t222 = (v6683 + v6675)
  t223 = (v6685 + v5689)
  t224 = zext<?>(v7336)
  t225 = zext<?>(v7339)
  t226 = (v7307 * v7340)
  t227 = (v7347 + v7317)
  t228 = (v7353 + v7107)
  t229 = (v7418 * v7351)
  t230 = (v7436 + v7444)
  t231 = (v7511 * v7351)
  t232 = (v7529 + v7537)
  t233 = (v7613 * v7351)
  t234 = (v7631 + v7652)
  t235 = (v7685 * v7639)
  t236 = (v7703 + v7711)
  t237 = (v8368 * v8384)
  t238 = (v8376 + v8386)
  t239 = (v8390 - v8400)
  t240 = (v8420 + v8412)
  t241 = (v8482 - v8484)
  t242 = (v8451 + v8486)
  t243 = (v8502 + v8494)
  t244 = (v8526 + v8486)
  t245 = (v8543 * v8384)
  t246 = (v8551 + v8559)
  t247 = (v8565 - v8573)
  t248 = (v8585 + v8577)
  t249 = (v8573 + v8484)
  t250 = (v8702 * v8563)
  t251 = (v8714 + v8710)
  t252 = (v8722 - v8730)
  t253 = (v8742 + v8734)
  t254 = (v8883 ^ v8879)
  t255 = (v8885 * v8879)
  t256 = (v8896 >> 0x3c)
  t257 = (v8905 >> 0x20)
  t258 = (v8907 >> (zext<64>(extract<7:0>(v8898)) & 0x3f))
  t259 = (v8914 ^ v8892)
  t260 = (v8929 * v8879)
  t261 = (v8942 ^ v8940)
  t262 = (v8944 * v8940)
  t263 = (v8955 >> 0x3c)
  t264 = (v8964 >> 0x20)
  t265 = (v8966 >> (zext<64>(extract<7:0>(v8957)) & 0x3f))
  t266 = (v8973 ^ v8951)
  t267 = (v8980 * v8940)
  t268 = (v8936 ^ v8987)
  t269 = (v8998 + v8991)
  t270 = (v9010 ^ v9008)
  t271 = (v9012 * v9008)
  t272 = (v9023 >> 0x3c)
  t273 = (v9032 >> 0x20)
  t274 = (v9034 >> (zext<64>(extract<7:0>(v9025)) & 0x3f))
  t275 = (v9041 ^ v9019)
  t276 = (v9048 * v9008)
  t277 = (v9055 ^ v8987)
  t278 = (v9068 ^ v9066)
  t279 = (v9070 * v9066)
  t280 = (v9081 >> 0x3c)
  t281 = (v9090 >> 0x20)
  t282 = (v9092 >> (zext<64>(extract<7:0>(v9083)) & 0x3f))
  t283 = (v9106 ^ v9059)
  t284 = (v9099 ^ v9077)
  t285 = (v9115 * v9066)
  t286 = (v9122 ^ v8987)
  t287 = (v9133 ^ v9126)
  t288 = (v9135 | v9108)
  t289 = concat(0x0, ((v9154 == 1) ? 0x1 : 0x0))
  t290 = (v8881 ^ v9158)
  t291 = (v9160 * v9158)
  t292 = (v9171 >> 0x3c)
  t293 = (v9180 >> 0x20)
  t294 = (v9182 >> (zext<64>(extract<7:0>(v9173)) & 0x3f))
  t295 = (v9189 ^ v9167)
  t296 = (v9196 * v9158)
  t297 = (v9203 ^ v8987)
  t298 = concat(0x0, ((v9229 == 1) ? 0x1 : 0x0))
  t299 = (v9239 ^ v9235)
  t300 = (v9241 * v9235)
  t301 = (v9252 >> 0x3c)
  t302 = (v9261 >> 0x20)
  t303 = (v9263 >> (zext<64>(extract<7:0>(v9254)) & 0x3f))
  t304 = zext<?>(v9290)
  t305 = (v9270 ^ v9248)
  t306 = (v9309 * v9235)
  t307 = (v9322 ^ v9320)
  t308 = (v9326 * v9320)
  t309 = (v9337 >> 0x3c)
  t310 = (v9346 >> 0x20)
  t311 = (v9348 >> (zext<64>(extract<7:0>(v9339)) & 0x3f))
  t312 = (v9355 ^ v9333)
  t313 = (v9362 * v9320)
  t314 = (v9369 ^ v9316)
  t315 = (v9382 ^ v9380)
  t316 = (v9384 * v9380)
  t317 = (v9395 >> 0x3c)
  t318 = (v9404 >> 0x20)
  t319 = (v9406 >> (zext<64>(extract<7:0>(v9397)) & 0x3f))
  t320 = (v9420 ^ v9373)
  t321 = (v9413 ^ v9391)
  t322 = (v9429 * v9380)
  t323 = (v9436 ^ v9316)
  t324 = (v9447 ^ v9440)
  t325 = (v9449 | v9422)
  t326 = (v9465 ^ v9463)
  t327 = (v9467 * v9463)
  t328 = (v9478 >> 0x3c)
  t329 = (v9487 >> 0x20)
  t330 = (v9489 >> (zext<64>(extract<7:0>(v9480)) & 0x3f))
  t331 = (v9496 ^ v9474)
  t332 = (v9503 * v9463)
  t333 = (v9510 ^ v9316)
  t334 = (v9521 ^ v9514)
  t335 = (v9000 * v9291)
  t336 = (v9567 - v9530)
  t337 = (v9523 | v9456)
  t338 = concat(0x0, ((v9593 == 1) ? 0x1 : 0x0))
  t339 = (v9599 ^ v9597)
  t340 = (v9601 * v9597)
  t341 = (v9612 >> 0x3c)
  t342 = (v9621 >> 0x20)
  t343 = (v9623 >> (zext<64>(extract<7:0>(v9614)) & 0x3f))
  t344 = (v9630 ^ v9608)
  t345 = (v9637 * v9597)
  t346 = (v9644 ^ v9316)
  t347 = (v9577 + v9530)
  t348 = (v9674 - v9666)
  t349 = (v9684 + v9676)
  t350 = zext<?>(v9696)
  t351 = (v9686 * v9697)
  t352 = (v9722 + v9666)
  t353 = (v9853 - v9726)
  t354 = (v9878 - v9876)
  t355 = (v10148 - v9726)
  t356 = (v10179 + v10171)
  t357 = (v9851 - v10214)
  t358 = (v9726 + v6738)
  t359 = (v10262 + v10254)
  t360 = concat(extract<63:8>(v10272), 0x0)
  t361 = -(v10323)
  t362 = (v10333 * v10335)
  t363 = (v10335 - v10321)
  t364 = (v10381 * v10341)
  t365 = (v10387 - v10383)
  t366 = (v10337 + v10389)
  t367 = (v10383 + v10447)
  t368 = (v10429 - v10447)
  t369 = (v10437 - v10447)
  t370 = (v10341 - v10451)
  t371 = (v10451 + v10349)
  t372 = (v10459 * v10491)
  t373 = (v10483 + v10509)
  t374 = (v10467 - v10509)
  t375 = (v10475 - v10509)
  t376 = concat(extract<63:8>(v10308), 0xb6)
  t377 = zext<?>(v10617)
  t378 = zext<?>(v10627)
  t379 = (v10630 - v10632)
  t380 = concat(extract<63:8>(v10618), 0xb7)
  t381 = zext<?>(v10685)
  t382 = zext<?>(v10693)
  t383 = (v10634 * v10701)
  t384 = (v10708 + v10632)
  t385 = -(v10741)
  t386 = (v10489 | v10445)
  t387 = (v10751 * v10743)
  t388 = (v10325 - v10758)
  t389 = (v10758 + v10741)
  t390 = -(v10784)
  t391 = (v10800 - v10741)
  t392 = (v10802 + v6927)
  t393 = (v10810 + v7317)
  t394 = (v10731 * v10741)
  t395 = (v10826 + v10842)
  t396 = (v10923 & v10925)
  t397 = (v10913 & v10925)
  t398 = (v10950 >> 0x23)
  t399 = zext<?>(v10961)
  t400 = zext<?>(v10977)
  t401 = zext<?>(v11001)
  t402 = (v11002 << 0x23)
  t403 = (v11024 - v11026)
  t404 = (v11040 * v11026)
  t405 = (v11042 - v11036)
  t406 = (v11046 * v10491)
  t407 = (v11054 + v11036)
  t408 = (v11058 + v11026)
  t409 = -(v11058)
  t410 = (v11174 - v11026)
  t411 = (v11252 * v11254)
  t412 = (v11260 * v11256)
  t413 = (v11262 + v11254)
  t414 = (v11274 * v11254)
  t415 = (v11280 * v11256)
  t416 = (v11276 + v11282)
  t417 = concat(extract<63:8>(v11341), 0x1)
  t418 = concat(extract<63:8>(v11363), 0x1)
  t419 = (v11432 * v11434)
  t420 = (v11463 * v11465)
  t421 = (v11465 - v11017)
  t422 = (v10658 * v11471)
  t423 = (v11017 + v11479)
  t424 = (v11467 - v11483)
  t425 = (v11515 - v11503)
  t426 = (v11530 + v11522)
  t427 = (v11471 - v11540)
  t428 = -(v11503)
  t429 = (v11606 + v11598)
  t430 = (v11747 * v10701)
  t431 = (v11778 * v11780)
  t432 = (v11786 + v11782)
  t433 = (v11782 - v11796)
  t434 = (v11808 + v11800)
  t435 = (v11810 * v9697)
  t436 = (v11824 + v11822)
  t437 = (v11834 - v11826)
  t438 = (v11800 - v11818)
  t439 = (v11846 + v11854)
  t440 = (v11875 + v11844)
  t441 = (v11904 + v11822)
  t442 = (v11925 * v11780)
  t443 = (v11939 + v11931)
  t444 = (v11961 + v11953)
  t445 = (v11975 + v11854)
  t446 = (v11927 + v6958)
  t447 = (v11995 + v11796)
  t448 = (v12003 + v11818)
  t449 = (v12043 + v10300)
  t450 = (v12059 + v12051)
  t451 = (v12237 * v12235)
  t452 = (v12243 >> 0x20)
  t453 = (v12252 >> 0x3c)
  t454 = (v12245 >> (zext<64>(extract<7:0>(v12254)) & 0x3f))
  t455 = (v12261 ^ v12239)
  t456 = (v12270 * v12235)
  t457 = (v12277 ^ v12231)
  t458 = (v12233 << 0x30)
  t459 = (v12288 | v12127)
  t460 = (v12302 * v12281)
  t461 = -(v12304)
  t462 = (v12320 * v12281)
  t463 = (v12326 ^ v12231)
  t464 = (v12328 ^ v12322)
  t465 = (v12342 * v12281)
  t466 = (v12348 - v12344)
  t467 = extract<63:56>(v2048)
  t468 = extract<55:48>(v2048)
  t469 = extract<47:40>(v2048)
  t470 = extract<39:32>(v2048)
  t471 = extract<31:24>(v2048)
  t472 = extract<23:16>(v2048)
  t473 = extract<15:8>(v2048)
  t474 = extract<63:56>(v2050)
  t475 = extract<55:48>(v2050)
  t476 = extract<47:40>(v2050)
  t477 = extract<39:32>(v2050)
  t478 = extract<31:24>(v2050)
  t479 = extract<23:16>(v2050)
  t480 = extract<15:8>(v2050)
  t481 = extract<63:56>(v2054)
  t482 = extract<55:48>(v2054)
  t483 = extract<47:40>(v2054)
  t484 = extract<39:32>(v2054)
  t485 = extract<31:24>(v2054)
  t486 = extract<23:16>(v2054)
  t487 = extract<15:8>(v2054)
  t488 = extract<63:56>(v2058)
  t489 = extract<55:48>(v2058)
  t490 = extract<47:40>(v2058)
  t491 = extract<39:32>(v2058)
  t492 = extract<31:24>(v2058)
  t493 = extract<23:16>(v2058)
  t494 = extract<15:8>(v2058)
  t495 = extract<63:56>(v2056)
  t496 = extract<55:48>(v2056)
  t497 = extract<47:40>(v2056)
  t498 = extract<39:32>(v2056)
  t499 = extract<31:24>(v2056)
  t500 = extract<23:16>(v2056)
  t501 = extract<15:8>(v2056)
  t502 = extract<63:56>(v2051)
  t503 = extract<55:48>(v2051)
  t504 = extract<47:40>(v2051)
  t505 = extract<39:32>(v2051)
  t506 = extract<31:24>(v2051)
  t507 = extract<23:16>(v2051)
  t508 = extract<15:8>(v2051)
  t509 = extract<63:56>(v2053)
  t510 = extract<55:48>(v2053)
  t511 = extract<47:40>(v2053)
  t512 = extract<39:32>(v2053)
  t513 = extract<31:24>(v2053)
  t514 = extract<23:16>(v2053)
  t515 = extract<15:8>(v2053)
  t516 = extract<63:56>(v2055)
  t517 = extract<55:48>(v2055)
  t518 = extract<47:40>(v2055)
  t519 = extract<39:32>(v2055)
  t520 = extract<31:24>(v2055)
  t521 = extract<23:16>(v2055)
  t522 = extract<15:8>(v2055)
  t523 = extract<63:56>(v2057)
  t524 = extract<55:48>(v2057)
  t525 = extract<47:40>(v2057)
  t526 = extract<39:32>(v2057)
  t527 = extract<31:24>(v2057)
  t528 = extract<23:16>(v2057)
  t529 = extract<15:8>(v2057)
  t530 = extract<63:56>(v2403)
  t531 = extract<55:48>(v2403)
  t532 = extract<47:40>(v2403)
  t533 = extract<39:32>(v2403)
  t534 = extract<31:24>(v2403)
  t535 = extract<23:16>(v2403)
  t536 = extract<15:8>(v2403)
  t537 = extract<63:56>(v2059)
  t538 = extract<55:48>(v2059)
  t539 = extract<47:40>(v2059)
  t540 = extract<39:32>(v2059)
  t541 = extract<31:24>(v2059)
  t542 = extract<23:16>(v2059)
  t543 = extract<15:8>(v2059)
  t544 = extract<63:56>(v2049)
  t545 = extract<55:48>(v2049)
  t546 = extract<47:40>(v2049)
  t547 = extract<39:32>(v2049)
  t548 = extract<31:24>(v2049)
  t549 = extract<23:16>(v2049)
  t550 = extract<15:8>(v2049)
  t551 = extract<63:56>(v3288)
  t552 = extract<55:48>(v3288)
  t553 = extract<47:40>(v3288)
  t554 = extract<39:32>(v3288)
  t555 = extract<31:24>(v3288)
  t556 = extract<23:16>(v3288)
  t557 = extract<15:8>(v3288)
  t558 = extract<63:56>(v3419)
  t559 = extract<55:48>(v3419)
  t560 = extract<47:40>(v3419)
  t561 = extract<39:32>(v3419)
  t562 = extract<31:24>(v3419)
  t563 = extract<23:16>(v3419)
  t564 = extract<15:8>(v3419)
  t565 = extract<63:56>(v3745)
  t566 = extract<55:48>(v3745)
  t567 = extract<47:40>(v3745)
  t568 = extract<39:32>(v3745)
  t569 = extract<31:24>(v3745)
  t570 = extract<23:16>(v3745)
  t571 = extract<15:8>(v3745)
  t572 = extract<63:56>(v3773)
  t573 = extract<55:48>(v3773)
  t574 = extract<47:40>(v3773)
  t575 = extract<39:32>(v3773)
  t576 = extract<31:24>(v3773)
  t577 = extract<23:16>(v3773)
  t578 = extract<15:8>(v3773)
  t579 = extract<63:56>(v3801)
  t580 = extract<55:48>(v3801)
  t581 = extract<47:40>(v3801)
  t582 = extract<39:32>(v3801)
  t583 = extract<31:24>(v3801)
  t584 = extract<23:16>(v3801)
  t585 = extract<15:8>(v3801)
  t586 = extract<63:56>(v3814)
  t587 = extract<55:48>(v3814)
  t588 = extract<47:40>(v3814)
  t589 = extract<39:32>(v3814)
  t590 = extract<31:24>(v3814)
  t591 = extract<23:16>(v3814)
  t592 = extract<15:8>(v3814)
  t593 = extract<63:56>(v3827)
  t594 = extract<55:48>(v3827)
  t595 = extract<47:40>(v3827)
  t596 = extract<39:32>(v3827)
  t597 = extract<31:24>(v3827)
  t598 = extract<23:16>(v3827)
  t599 = extract<15:8>(v3827)
  t600 = extract<63:56>(v3840)
  t601 = extract<55:48>(v3840)
  t602 = extract<47:40>(v3840)
  t603 = extract<39:32>(v3840)
  t604 = extract<31:24>(v3840)
  t605 = extract<23:16>(v3840)
  t606 = extract<15:8>(v3840)
  t607 = (v4868 - v4875)
  t608 = (extract<31:0>(v4887) & extract<31:0>(v4815))
  t609 = extract<63:56>(v4897)
  t610 = extract<55:48>(v4897)
  t611 = extract<47:40>(v4897)
  t612 = extract<39:32>(v4897)
  t613 = extract<31:24>(v4889)
  t614 = extract<23:16>(v4889)
  t615 = extract<15:8>(v4889)
  t616 = (extract<31:0>(v5227) & 0x1)
  t617 = extract<63:56>(v5286)
  t618 = extract<55:48>(v5286)
  t619 = extract<47:40>(v5286)
  t620 = extract<39:32>(v5286)
  t621 = extract<31:24>(v5286)
  t622 = extract<23:16>(v5286)
  t623 = extract<15:8>(v5286)
  t624 = extract<63:56>(v5689)
  t625 = extract<55:48>(v5689)
  t626 = extract<47:40>(v5689)
  t627 = extract<39:32>(v5689)
  t628 = extract<31:24>(v5689)
  t629 = extract<23:16>(v5689)
  t630 = extract<15:8>(v5689)
  t631 = extract<63:56>(v5738)
  t632 = extract<55:48>(v5738)
  t633 = extract<47:40>(v5738)
  t634 = extract<39:32>(v5738)
  t635 = extract<31:24>(v5738)
  t636 = extract<23:16>(v5738)
  t637 = extract<15:8>(v5738)
  t638 = extract<63:56>(v5769)
  t639 = extract<55:48>(v5769)
  t640 = extract<47:40>(v5769)
  t641 = extract<39:32>(v5769)
  t642 = extract<31:24>(v5769)
  t643 = extract<23:16>(v5769)
  t644 = extract<15:8>(v5769)
  t645 = extract<63:56>(v5942)
  t646 = extract<55:48>(v5942)
  t647 = extract<47:40>(v5942)
  t648 = extract<39:32>(v5942)
  t649 = extract<31:24>(v5942)
  t650 = extract<23:16>(v5942)
  t651 = extract<15:8>(v5942)
  t652 = extract<63:56>(v5932)
  t653 = extract<55:48>(v5932)
  t654 = extract<47:40>(v5932)
  t655 = extract<39:32>(v5932)
  t656 = extract<31:24>(v5932)
  t657 = extract<23:16>(v5932)
  t658 = extract<15:8>(v5932)
  t659 = extract<63:56>(v5320)
  t660 = extract<55:48>(v5320)
  t661 = extract<47:40>(v5320)
  t662 = extract<39:32>(v5320)
  t663 = extract<31:24>(v5320)
  t664 = extract<23:16>(v5320)
  t665 = extract<15:8>(v5320)
  t666 = extract<63:56>(v5977)
  t667 = extract<55:48>(v5977)
  t668 = extract<47:40>(v5977)
  t669 = extract<39:32>(v5977)
  t670 = extract<31:24>(v5977)
  t671 = extract<23:16>(v5977)
  t672 = extract<15:8>(v5977)
  t673 = extract<63:56>(v6122)
  t674 = extract<55:48>(v6122)
  t675 = extract<47:40>(v6122)
  t676 = extract<39:32>(v6122)
  t677 = extract<31:24>(v6122)
  t678 = extract<23:16>(v6122)
  t679 = extract<15:8>(v6122)
  t680 = (((v5225 == 0) ? 0x1 : 0x0) & 0x42)
  t681 = zext<?>(v6153)
  t682 = extract<63:56>(v6182)
  t683 = extract<55:48>(v6182)
  t684 = extract<47:40>(v6182)
  t685 = extract<39:32>(v6182)
  t686 = extract<31:24>(v6182)
  t687 = extract<23:16>(v6182)
  t688 = extract<15:8>(v6182)
  t689 = extract<63:56>(v6221)
  t690 = extract<55:48>(v6221)
  t691 = extract<47:40>(v6221)
  t692 = extract<39:32>(v6221)
  t693 = extract<31:24>(v6221)
  t694 = extract<23:16>(v6221)
  t695 = extract<15:8>(v6221)
  t696 = extract<63:56>(v6252)
  t697 = extract<55:48>(v6252)
  t698 = extract<47:40>(v6252)
  t699 = extract<39:32>(v6252)
  t700 = extract<31:24>(v6252)
  t701 = extract<23:16>(v6252)
  t702 = extract<15:8>(v6252)
  t703 = extract<63:56>(v6407)
  t704 = extract<55:48>(v6407)
  t705 = extract<47:40>(v6407)
  t706 = extract<39:32>(v6407)
  t707 = extract<31:24>(v6407)
  t708 = extract<23:16>(v6407)
  t709 = extract<15:8>(v6407)
  t710 = extract<63:56>(v6456)
  t711 = extract<55:48>(v6456)
  t712 = extract<47:40>(v6456)
  t713 = extract<39:32>(v6456)
  t714 = extract<31:24>(v6456)
  t715 = extract<23:16>(v6456)
  t716 = extract<15:8>(v6456)
  t717 = extract<63:56>(v6711)
  t718 = extract<55:48>(v6711)
  t719 = extract<47:40>(v6711)
  t720 = extract<39:32>(v6711)
  t721 = extract<31:24>(v6711)
  t722 = extract<23:16>(v6711)
  t723 = extract<15:8>(v6711)
  t724 = extract<63:56>(v6738)
  t725 = extract<55:48>(v6738)
  t726 = extract<47:40>(v6738)
  t727 = extract<39:32>(v6738)
  t728 = extract<31:24>(v6738)
  t729 = extract<23:16>(v6738)
  t730 = extract<15:8>(v6738)
  t731 = extract<63:56>(v6751)
  t732 = extract<55:48>(v6751)
  t733 = extract<47:40>(v6751)
  t734 = extract<39:32>(v6751)
  t735 = extract<31:24>(v6751)
  t736 = extract<23:16>(v6751)
  t737 = extract<15:8>(v6751)
  t738 = extract<63:56>(v6764)
  t739 = extract<55:48>(v6764)
  t740 = extract<47:40>(v6764)
  t741 = extract<39:32>(v6764)
  t742 = extract<31:24>(v6764)
  t743 = extract<23:16>(v6764)
  t744 = extract<15:8>(v6764)
  t745 = extract<63:56>(v6914)
  t746 = extract<55:48>(v6914)
  t747 = extract<47:40>(v6914)
  t748 = extract<39:32>(v6914)
  t749 = extract<31:24>(v6914)
  t750 = extract<23:16>(v6914)
  t751 = extract<15:8>(v6914)
  t752 = extract<63:56>(v6945)
  t753 = extract<55:48>(v6945)
  t754 = extract<47:40>(v6945)
  t755 = extract<39:32>(v6945)
  t756 = extract<31:24>(v6945)
  t757 = extract<23:16>(v6945)
  t758 = extract<15:8>(v6945)
  t759 = extract<63:56>(v6960)
  t760 = extract<55:48>(v6960)
  t761 = extract<47:40>(v6960)
  t762 = extract<39:32>(v6960)
  t763 = extract<31:24>(v6960)
  t764 = extract<23:16>(v6960)
  t765 = extract<15:8>(v6960)
  t766 = extract<63:56>(v6973)
  t767 = extract<55:48>(v6973)
  t768 = extract<47:40>(v6973)
  t769 = extract<39:32>(v6973)
  t770 = extract<31:24>(v6973)
  t771 = extract<23:16>(v6973)
  t772 = extract<15:8>(v6973)
  t773 = extract<63:56>(v6986)
  t774 = extract<55:48>(v6986)
  t775 = extract<47:40>(v6986)
  t776 = extract<39:32>(v6986)
  t777 = extract<31:24>(v6986)
  t778 = extract<23:16>(v6986)
  t779 = extract<15:8>(v6986)
  t780 = extract<63:56>(v6999)
  t781 = extract<55:48>(v6999)
  t782 = extract<47:40>(v6999)
  t783 = extract<39:32>(v6999)
  t784 = extract<31:24>(v6999)
  t785 = extract<23:16>(v6999)
  t786 = extract<15:8>(v6999)
  t787 = extract<63:56>(v7012)
  t788 = extract<55:48>(v7012)
  t789 = extract<47:40>(v7012)
  t790 = extract<39:32>(v7012)
  t791 = extract<31:24>(v7012)
  t792 = extract<23:16>(v7012)
  t793 = extract<15:8>(v7012)
  t794 = extract<63:56>(v7025)
  t795 = extract<55:48>(v7025)
  t796 = extract<47:40>(v7025)
  t797 = extract<39:32>(v7025)
  t798 = extract<31:24>(v7025)
  t799 = extract<23:16>(v7025)
  t800 = extract<15:8>(v7025)
  t801 = extract<63:56>(v7064)
  t802 = extract<55:48>(v7064)
  t803 = extract<47:40>(v7064)
  t804 = extract<39:32>(v7064)
  t805 = extract<31:24>(v7064)
  t806 = extract<23:16>(v7064)
  t807 = extract<15:8>(v7064)
  t808 = extract<31:0>(v6973)
  t809 = (v7336 >> 0x1f)
  t810 = extract<63:56>(v7351)
  t811 = extract<55:48>(v7351)
  t812 = extract<47:40>(v7351)
  t813 = extract<39:32>(v7351)
  t814 = extract<31:24>(v7339)
  t815 = extract<23:16>(v7339)
  t816 = extract<15:8>(v7339)
  t817 = extract<63:56>(v8243)
  t818 = extract<55:48>(v8243)
  t819 = extract<47:40>(v8243)
  t820 = extract<39:32>(v8243)
  t821 = extract<31:24>(v8243)
  t822 = extract<23:16>(v8243)
  t823 = extract<15:8>(v8243)
  t824 = (v9207 - v9214)
  t825 = (extract<31:0>(v9233) & extract<31:0>(v9156))
  t826 = extract<63:56>(v9291)
  t827 = extract<55:48>(v9291)
  t828 = extract<47:40>(v9291)
  t829 = extract<39:32>(v9291)
  t830 = extract<31:24>(v9290)
  t831 = extract<23:16>(v9290)
  t832 = extract<15:8>(v9290)
  t833 = extract<63:56>(v9648)
  t834 = extract<55:48>(v9648)
  t835 = extract<47:40>(v9648)
  t836 = extract<39:32>(v9648)
  t837 = extract<31:24>(v9648)
  t838 = extract<23:16>(v9648)
  t839 = extract<15:8>(v9648)
  t840 = (extract<31:0>(v9595) & 0x1)
  t841 = extract<63:56>(v9697)
  t842 = extract<55:48>(v9697)
  t843 = extract<47:40>(v9697)
  t844 = extract<39:32>(v9697)
  t845 = extract<31:24>(v9696)
  t846 = extract<23:16>(v9696)
  t847 = extract<15:8>(v9696)
  t848 = extract<63:56>(v10300)
  t849 = extract<55:48>(v10300)
  t850 = extract<47:40>(v10300)
  t851 = extract<39:32>(v10300)
  t852 = extract<31:24>(v10300)
  t853 = extract<23:16>(v10300)
  t854 = extract<15:8>(v10300)
  t855 = extract<63:56>(v10491)
  t856 = extract<55:48>(v10491)
  t857 = extract<47:40>(v10491)
  t858 = extract<39:32>(v10491)
  t859 = extract<63:56>(v10308)
  t860 = extract<55:48>(v10308)
  t861 = extract<47:40>(v10308)
  t862 = extract<39:32>(v10308)
  t863 = extract<31:24>(v10308)
  t864 = extract<23:16>(v10308)
  t865 = extract<15:8>(v10308)
  t866 = extract<63:56>(v10583)
  t867 = extract<55:48>(v10583)
  t868 = extract<47:40>(v10583)
  t869 = extract<39:32>(v10583)
  t870 = extract<31:24>(v10583)
  t871 = extract<23:16>(v10583)
  t872 = extract<15:8>(v10583)
  t873 = extract<31:0>(v10615)
  t874 = extract<31:0>(v10620)
  t875 = (v9696 & 0xb7)
  t876 = (v10685 & 0x1)
  t877 = extract<63:56>(v10712)
  t878 = extract<55:48>(v10712)
  t879 = extract<47:40>(v10712)
  t880 = extract<39:32>(v10712)
  t881 = extract<31:24>(v10712)
  t882 = extract<23:16>(v10712)
  t883 = extract<15:8>(v10712)
  t884 = extract<31:0>(v10952)
  t885 = (v10934 - v10927)
  t886 = (extract<31:0>(v10952) + zext<?>(v10971))
  t887 = (v10977 - (v10961 + zext<?>(v10995)))
  t888 = extract<63:56>(v10890)
  t889 = extract<55:48>(v10890)
  t890 = extract<47:40>(v10890)
  t891 = extract<39:32>(v10890)
  t892 = extract<31:24>(v10890)
  t893 = extract<23:16>(v10890)
  t894 = extract<15:8>(v10890)
  t895 = extract<63:56>(v11233)
  t896 = extract<55:48>(v11233)
  t897 = extract<47:40>(v11233)
  t898 = extract<39:32>(v11233)
  t899 = extract<31:24>(v11233)
  t900 = extract<23:16>(v11233)
  t901 = extract<15:8>(v11233)
  t902 = extract<63:56>(v11363)
  t903 = extract<55:48>(v11363)
  t904 = extract<47:40>(v11363)
  t905 = extract<39:32>(v11363)
  t906 = extract<31:24>(v11363)
  t907 = extract<23:16>(v11363)
  t908 = extract<15:8>(v11363)
  t909 = extract<63:56>(v11444)
  t910 = extract<55:48>(v11444)
  t911 = extract<47:40>(v11444)
  t912 = extract<39:32>(v11444)
  t913 = extract<31:24>(v11444)
  t914 = extract<23:16>(v11444)
  t915 = extract<15:8>(v11444)
  t916 = extract<63:56>(v11620)
  t917 = extract<55:48>(v11620)
  t918 = extract<47:40>(v11620)
  t919 = extract<39:32>(v11620)
  t920 = extract<31:24>(v11620)
  t921 = extract<23:16>(v11620)
  t922 = extract<15:8>(v11620)
  t923 = extract<63:56>(v11759)
  t924 = extract<55:48>(v11759)
  t925 = extract<47:40>(v11759)
  t926 = extract<39:32>(v11759)
  t927 = extract<31:24>(v11759)
  t928 = extract<23:16>(v11759)
  t929 = extract<15:8>(v11759)
  t930 = extract<63:56>(v11885)
  t931 = extract<55:48>(v11885)
  t932 = extract<47:40>(v11885)
  t933 = extract<39:32>(v11885)
  t934 = extract<31:24>(v11885)
  t935 = extract<23:16>(v11885)
  t936 = extract<15:8>(v11885)
  t937 = extract<63:56>(v11906)
  t938 = extract<55:48>(v11906)
  t939 = extract<47:40>(v11906)
  t940 = extract<39:32>(v11906)
  t941 = extract<31:24>(v11906)
  t942 = extract<23:16>(v11906)
  t943 = extract<15:8>(v11906)
  t944 = extract<63:56>(v12109)
  t945 = extract<55:48>(v12109)
  t946 = extract<47:40>(v12109)
  t947 = extract<39:32>(v12109)
  t948 = extract<31:24>(v12109)
  t949 = extract<23:16>(v12109)
  t950 = extract<15:8>(v12109)
  t951 = extract<63:56>(v12117)
  t952 = extract<55:48>(v12117)
  t953 = extract<47:40>(v12117)
  t954 = extract<39:32>(v12117)
  t955 = extract<31:24>(v12117)
  t956 = extract<23:16>(v12117)
  t957 = extract<15:8>(v12117)
  t958 = extract<63:56>(v12149)
  t959 = extract<55:48>(v12149)
  t960 = extract<47:40>(v12149)
  t961 = extract<39:32>(v12149)
  t962 = extract<31:24>(v12149)
  t963 = extract<23:16>(v12149)
  t964 = extract<15:8>(v12149)
  t965 = extract<63:56>(v12147)
  t966 = extract<55:48>(v12147)
  t967 = extract<47:40>(v12147)
  t968 = extract<39:32>(v12147)
  t969 = extract<31:24>(v12147)
  t970 = extract<23:16>(v12147)
  t971 = extract<15:8>(v12147)
  t972 = extract<7:0>(v12295)
  t973 = (0x2 * extract<7:0>(v12295))
  t974 = (0x3 * extract<7:0>(v12295))
  t975 = (0x4 * extract<7:0>(v12295))
  t976 = (0x5 * extract<7:0>(v12295))
  t977 = (0x6 * extract<7:0>(v12295))
  t978 = (0x7 * extract<7:0>(v12295))
  t979 = (0x8 * extract<7:0>(v12295))
  t980 = (0x9 * extract<7:0>(v12295))
  t981 = (0xa * extract<7:0>(v12295))
  t982 = (0xb * extract<7:0>(v12295))
  t983 = (0xc * extract<7:0>(v12295))
  t984 = (0xd * extract<7:0>(v12295))
  t985 = (0xe * extract<7:0>(v12295))
  t986 = (0xf * extract<7:0>(v12295))
  t987 = (0x10 * extract<7:0>(v12295))
  t988 = (0x11 * extract<7:0>(v12295))
  t989 = (0x12 * extract<7:0>(v12295))
  t990 = (0x13 * extract<7:0>(v12295))
  t991 = (0x14 * extract<7:0>(v12295))
  t992 = (0x15 * extract<7:0>(v12295))
  t993 = (0x16 * extract<7:0>(v12295))
  t994 = (0x17 * extract<7:0>(v12295))
  t995 = (0x18 * extract<7:0>(v12295))
  t996 = (0x19 * extract<7:0>(v12295))
  t997 = (0x1a * extract<7:0>(v12295))
  t998 = (0x1b * extract<7:0>(v12295))
  t999 = (0x1c * extract<7:0>(v12295))
  t1000 = (0x1d * extract<7:0>(v12295))
  t1001 = (0x1e * extract<7:0>(v12295))
  t1002 = (0x1f * extract<7:0>(v12295))
  t1003 = (0x20 * extract<7:0>(v12295))
  t1004 = (0x21 * extract<7:0>(v12295))
  t1005 = (0x22 * extract<7:0>(v12295))
  t1006 = (0x23 * extract<7:0>(v12295))
  t1007 = (0x24 * extract<7:0>(v12295))
  t1008 = (0x25 * extract<7:0>(v12295))
  t1009 = (0x26 * extract<7:0>(v12295))
  t1010 = (0x27 * extract<7:0>(v12295))
  t1011 = (0x28 * extract<7:0>(v12295))
  t1012 = (0x29 * extract<7:0>(v12295))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1420d1613: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142a672ae: mov rbp, rsp
    rbp = v2770;

    // 0x142a672b8: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x142a672c4: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x142a67300: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x142a67326: imul rsi, rax
    rsi = v2893;

    // 0x142a67376: mov rax, r11
    rax = v2860;

    // 0x142a67379: xor r11, r10
    r11 = v2975;

    // 0x142a67380: mov rcx, r11
    rcx = v2986;

    // 0x142a67387: mov r9, r11
    r9 = v2986;

    // 0x142a67394: mov r11, rax
    r11 = v2977;

    // 0x142a673a1: xor r11, rbx
    r11 = v3024;

    // 0x142a673a8: mov rcx, r11
    rcx = v3033;

    // 0x142a673af: mov r14, r11
    r14 = v3033;

    // 0x142a673c4: mov r10, rax
    r10 = v2977;

    // 0x142a673c7: mov r13, rax
    r13 = v2977;

    // 0x142a673d1: mov rax, r14
    rax = v3073;

    // 0x142a673de: xor r10, r11
    r10 = v3101;

    // 0x142a673e5: mov rcx, r10
    rcx = v3110;

    // 0x142a673ec: mov rbx, r10
    rbx = v3110;

    // 0x142a67426: mov r10, r13
    r10 = v3079;

    // 0x142a67437: xor r10, r11
    r10 = v3206;

    // 0x142a6743e: mov rcx, r10
    rcx = v3215;

    // 0x142a67445: mov r14, r10
    r14 = v3215;

    // 0x142a6746f: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x142a67481: mov r14, rax
    r14 = v3288;

    // 0x142a67484: xor r14, r11
    r14 = t1;

    // 0x142a67487: imul r14, r11
    r14 = t2;

    // 0x142a6748b: mov rcx, r14
    rcx = v3301;

    // 0x142a6748e: shr rcx, 0x3c
    rcx = t3;

    // 0x142a67492: mov r10, r14
    r10 = v3301;

    // 0x142a67495: shr r10, 0x20
    r10 = t4;

    // 0x142a67499: shr r10, cl
    r10 = t5;

    // 0x142a674a6: xor r10, r14
    r10 = t6;

    // 0x142a674a9: imul r10, r11
    r10 = t7;

    // 0x142a674b7: mov r11, rax
    r11 = v3288;

    // 0x142a674ba: xor r11, r9
    r11 = t8;

    // 0x142a674bd: imul r11, r9
    r11 = t9;

    // 0x142a674c1: mov rcx, r11
    rcx = v3372;

    // 0x142a674c4: shr rcx, 0x3c
    rcx = t10;

    // 0x142a674c8: mov r14, r11
    r14 = v3372;

    // 0x142a674cb: shr r14, 0x20
    r14 = t11;

    // 0x142a674cf: shr r14, cl
    r14 = t12;

    // 0x142a674d2: xor r14, r11
    r14 = t13;

    // 0x142a674d5: imul r14, r9
    r14 = t14;

    // 0x142a674d9: xor r10, r14
    r10 = t15;

    // 0x142a674dc: mov r13, r14
    r13 = v3408;

    // 0x142a674e9: mov r11, rax
    r11 = v3288;

    // 0x142a674f0: xor r11, r9
    r11 = t16;

    // 0x142a674f3: imul r11, r9
    r11 = t17;

    // 0x142a674f7: mov rcx, r11
    rcx = v3443;

    // 0x142a674fa: shr rcx, 0x3c
    rcx = t18;

    // 0x142a674fe: mov r14, r11
    r14 = v3443;

    // 0x142a67501: shr r14, 0x20
    r14 = t19;

    // 0x142a67505: shr r14, cl
    r14 = t20;

    // 0x142a67512: xor rcx, r10
    rcx = t21;

    // 0x142a67515: xor r14, r11
    r14 = t22;

    // 0x142a67518: imul r14, r9
    r14 = t23;

    // 0x142a67523: xor r14, r13
    r14 = t24;

    // 0x142a67530: xor r9, r14
    r9 = t25;

    // 0x142a67533: or r9, rcx
    r9 = t26;

    // 0x142a67540: mov r11, rax
    r11 = v3288;

    // 0x142a67543: xor r11, r10
    r11 = t27;

    // 0x142a67546: imul r11, r10
    r11 = t28;

    // 0x142a6754a: mov rcx, r11
    rcx = v3537;

    // 0x142a6754d: shr rcx, 0x3c
    rcx = t29;

    // 0x142a67551: mov r14, r11
    r14 = v3537;

    // 0x142a67554: shr r14, 0x20
    r14 = t30;

    // 0x142a67558: shr r14, cl
    r14 = t31;

    // 0x142a6755b: xor r14, r11
    r14 = t32;

    // 0x142a6755e: imul r14, r10
    r14 = t33;

    // 0x142a67562: xor r14, r13
    r14 = t34;

    // 0x142a6756f: xor rcx, r14
    rcx = t35;

    // 0x142a67578: or rcx, r9
    rcx = t36;

    // 0x142a67580: sete al
    rax = t37;

    // 0x142a67596: mov r10, rax
    r10 = v3613;

    // 0x142a67599: or r10, r9
    r10 = v3642;

    // 0x142a675b4: or rdi, rcx
    rdi = v3688;

    // 0x142a675b7: or rdi, rsi
    rdi = v3332;

    // 0x142a675ba: or rdi, r10
    rdi = v3657;

    // 0x142a675d5: add rdi, rcx
    rdi = v3733;

    // 0x142a675e1: imul rdi, qword ptr [r12 + 0xe8]
    rdi = t38;

    // 0x142a675f1: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x142a675f9: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x142a67605: mov r13, qword ptr [r12 + 0x50]
    r13 = v2054;

    // 0x142a6760a: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142a67619: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x142a67628: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x142a67637: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x142a67643: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x142a6766b: mov rsi, rdx
    rsi = v2805;

    // 0x142a67675: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2864;

    // 0x142a67679: mov rcx, rdx
    rcx = v3896;

    // 0x142a6768c: imul r8, qword ptr [rbp - 8]
    r8 = v3910;

    // 0x142a67691: mov rax, qword ptr [rbp - 0x38]
    rax = v2792;

    // 0x142a676c1: imul rdx, r8
    rdx = v3959;

    // 0x142a67707: add rcx, r10
    rcx = v4055;

    // 0x142a6770a: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2977;

    // 0x142a6770e: mov r15, rdi
    r15 = v4075;

    // 0x142a6771d: mov r12, rdi
    r12 = v4075;

    // 0x142a6772e: mov rax, rdx
    rax = v4115;

    // 0x142a6773c: mov r8, r10
    r8 = v4128;

    // 0x142a6774a: add r8, r14
    r8 = v4141;

    // 0x142a6774d: mov rbx, r8
    rbx = v4145;

    // 0x142a67750: add r8, rax
    r8 = v4121;

    // 0x142a67760: add rax, rax
    rax = v4165;

    // 0x142a6776d: add r11, r8
    r11 = v4180;

    // 0x142a67770: mov rsi, r11
    rsi = v4182;

    // 0x142a67773: sub r11, rax
    r11 = v4182;

    // 0x142a67784: add r15, rax
    r15 = v4200;

    // 0x142a6778b: add r10, r15
    r10 = v4208;

    // 0x142a6779d: add rdx, rax
    rdx = v4238;

    // 0x142a677a0: add rdx, r10
    rdx = v4223;

    // 0x142a677b3: mov r15, r8
    r15 = v4155;

    // 0x142a677c6: mov rdi, r10
    rdi = v4274;

    // 0x142a677f3: mov rax, r10
    rax = v4274;

    // 0x142a67838: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2805;

    // 0x142a6785b: add rdx, rdi
    rdx = v4468;

    // 0x142a67876: mov rsi, r13
    rsi = v3786;

    // 0x142a67879: xor rsi, rdx
    rsi = t39;

    // 0x142a6787c: imul rsi, rdx
    rsi = t40;

    // 0x142a67880: mov rcx, rsi
    rcx = v4559;

    // 0x142a67883: shr rcx, 0x3c
    rcx = t41;

    // 0x142a67887: mov rax, rsi
    rax = v4559;

    // 0x142a6788a: shr rax, 0x20
    rax = t42;

    // 0x142a6788e: shr rax, cl
    rax = t43;

    // 0x142a6789b: mov r9, r13
    r9 = v3786;

    // 0x142a6789e: xor r9, r8
    r9 = t44;

    // 0x142a678a1: imul r9, r8
    r9 = t45;

    // 0x142a678a5: mov rcx, r9
    rcx = v4599;

    // 0x142a678a8: shr rcx, 0x3c
    rcx = t46;

    // 0x142a678ac: mov r11, r9
    r11 = v4599;

    // 0x142a678af: shr r11, 0x20
    r11 = t47;

    // 0x142a678b3: shr r11, cl
    r11 = t48;

    // 0x142a678b6: xor rax, rsi
    rax = t49;

    // 0x142a678b9: imul rax, rdx
    rax = t50;

    // 0x142a678bd: xor r11, r9
    r11 = t51;

    // 0x142a678c0: imul r11, r8
    r11 = t52;

    // 0x142a678c4: xor r11, rax
    r11 = t53;

    // 0x142a678d1: add r14, r11
    r14 = t54;

    // 0x142a678de: mov rsi, r13
    rsi = v3786;

    // 0x142a678e1: xor rsi, rdx
    rsi = t55;

    // 0x142a678e4: imul rsi, rdx
    rsi = t56;

    // 0x142a678e8: mov rcx, rsi
    rcx = v4678;

    // 0x142a678eb: shr rcx, 0x3c
    rcx = t57;

    // 0x142a678ef: mov r8, rsi
    r8 = v4678;

    // 0x142a678f2: shr r8, 0x20
    r8 = t58;

    // 0x142a678f6: shr r8, cl
    r8 = t59;

    // 0x142a678f9: xor r8, rsi
    r8 = t60;

    // 0x142a678fc: imul r8, rdx
    r8 = t61;

    // 0x142a67900: xor r8, rax
    r8 = t62;

    // 0x142a6790d: xor rsi, r8
    rsi = t63;

    // 0x142a6791a: mov r8, r13
    r8 = v3786;

    // 0x142a6791d: xor r8, rdx
    r8 = t64;

    // 0x142a67920: imul r8, rdx
    r8 = t65;

    // 0x142a67924: mov rcx, r8
    rcx = v4745;

    // 0x142a67927: shr rcx, 0x3c
    rcx = t66;

    // 0x142a6792b: mov r9, r8
    r9 = v4745;

    // 0x142a6792e: shr r9, 0x20
    r9 = t67;

    // 0x142a67932: shr r9, cl
    r9 = t68;

    // 0x142a67935: xor r9, r8
    r9 = t69;

    // 0x142a67938: imul r9, rdx
    r9 = t70;

    // 0x142a6793c: xor r9, rax
    r9 = t71;

    // 0x142a67949: xor rcx, r9
    rcx = t72;

    // 0x142a6794e: or rcx, rsi
    rcx = t73;

    // 0x142a67951: sete dl
    rdx = t74;

    // 0x142a6795e: mov r8, r13
    r8 = v3786;

    // 0x142a67961: xor r8, rsi
    r8 = t75;

    // 0x142a67964: imul r8, rsi
    r8 = t76;

    // 0x142a67968: mov rcx, r8
    rcx = v4828;

    // 0x142a6796b: shr rcx, 0x3c
    rcx = t77;

    // 0x142a6796f: mov r9, r8
    r9 = v4828;

    // 0x142a67972: shr r9, 0x20
    r9 = t78;

    // 0x142a67976: shr r9, cl
    r9 = t79;

    // 0x142a67979: xor r9, r8
    r9 = t80;

    // 0x142a6797c: imul r9, rsi
    r9 = t81;

    // 0x142a67980: xor r9, rax
    r9 = t82;

    // 0x142a67995: sete al
    rax = t83;

    // 0x142a67998: and eax, edx
    rax = t84;

    // 0x142a6799a: mov rdi, rax
    rdi = v4890;

    // 0x142a679a7: mov rsi, r13
    rsi = v3786;

    // 0x142a679aa: xor rsi, rdx
    rsi = t85;

    // 0x142a679ad: imul rsi, rdx
    rsi = t86;

    // 0x142a679b1: mov rcx, rsi
    rcx = v4910;

    // 0x142a679b4: shr rcx, 0x3c
    rcx = t87;

    // 0x142a679b8: mov rax, rsi
    rax = v4910;

    // 0x142a679bb: shr rax, 0x20
    rax = t88;

    // 0x142a679bf: shr rax, cl
    rax = t89;

    // 0x142a679cc: mov r9, r13
    r9 = v3786;

    // 0x142a679cf: xor r9, r8
    r9 = t90;

    // 0x142a679d2: imul r9, r8
    r9 = t91;

    // 0x142a679d6: mov rcx, r9
    rcx = v4950;

    // 0x142a679d9: shr rcx, 0x3c
    rcx = t92;

    // 0x142a679dd: mov r11, r9
    r11 = v4950;

    // 0x142a679e0: shr r11, 0x20
    r11 = t93;

    // 0x142a679e4: shr r11, cl
    r11 = t94;

    // 0x142a679e7: xor rax, rsi
    rax = t95;

    // 0x142a679ea: imul rax, rdx
    rax = t96;

    // 0x142a679ee: xor r11, r9
    r11 = t97;

    // 0x142a679f1: imul r11, r8
    r11 = t98;

    // 0x142a679f5: xor r11, rax
    r11 = t99;

    // 0x142a67a02: xor rdx, r11
    rdx = t100;

    // 0x142a67a0f: mov r8, r13
    r8 = v3786;

    // 0x142a67a12: xor r8, rsi
    r8 = t101;

    // 0x142a67a15: imul r8, rsi
    r8 = t102;

    // 0x142a67a19: mov rcx, r8
    rcx = v5028;

    // 0x142a67a1c: shr rcx, 0x3c
    rcx = t103;

    // 0x142a67a20: mov r9, r8
    r9 = v5028;

    // 0x142a67a23: shr r9, 0x20
    r9 = t104;

    // 0x142a67a27: shr r9, cl
    r9 = t105;

    // 0x142a67a2a: xor r9, r8
    r9 = t106;

    // 0x142a67a2d: imul r9, rsi
    r9 = t107;

    // 0x142a67a31: xor r9, rax
    r9 = t108;

    // 0x142a67a3e: xor rsi, r9
    rsi = t109;

    // 0x142a67a4b: mov r9, r13
    r9 = v3786;

    // 0x142a67a4e: xor r9, r8
    r9 = t110;

    // 0x142a67a51: imul r9, r8
    r9 = t111;

    // 0x142a67a55: mov rcx, r9
    rcx = v5095;

    // 0x142a67a58: shr rcx, 0x3c
    rcx = t112;

    // 0x142a67a5c: mov r11, r9
    r11 = v5095;

    // 0x142a67a5f: shr r11, 0x20
    r11 = t113;

    // 0x142a67a63: shr r11, cl
    r11 = t114;

    // 0x142a67a66: or rsi, rdx
    rsi = t115;

    // 0x142a67a69: xor r11, r9
    r11 = t116;

    // 0x142a67a6c: imul r11, r8
    r11 = t117;

    // 0x142a67a70: xor r11, rax
    r11 = t118;

    // 0x142a67a7d: xor rcx, r11
    rcx = t119;

    // 0x142a67a80: imul r14, rdi
    r14 = t120;

    // 0x142a67a84: mov r11, rdi
    r11 = v4897;

    // 0x142a67a8e: mov rdi, rbx
    rdi = v4488;

    // 0x142a67a94: mov r8, qword ptr [rbp - 8]
    r8 = v2847;

    // 0x142a67aa5: sub rdx, r14
    rdx = t121;

    // 0x142a67aa8: imul rdx, r9
    rdx = v5190;

    // 0x142a67ab5: or rcx, rsi
    rcx = t122;

    // 0x142a67ab8: sete bl
    rbx = t123;

    // 0x142a67abf: and ebx, r8d
    rbx = t124;

    // 0x142a67ac2: mov sil, byte ptr [rbp - 0x10]
    rsi = t125;

    // 0x142a67ac6: and sil, dil
    rsi = t125;

    // 0x142a67ac9: mov rcx, r11
    rcx = v5162;

    // 0x142a67acc: or rcx, r9
    rcx = t126;

    // 0x142a67ad3: or rcx, r12
    rcx = t127;

    // 0x142a67ad6: or rcx, qword ptr [rbp - 0x80]
    rcx = v5261;

    // 0x142a67ada: mov rsi, rbx
    rsi = v5234;

    // 0x142a67add: mov r9, qword ptr [rbp - 0x68]
    r9 = v3332;

    // 0x142a67ae1: or rsi, r9
    rsi = v5275;

    // 0x142a67ae4: or rsi, rcx
    rsi = t128;

    // 0x142a67af8: imul rcx, rsi
    rcx = t129;

    // 0x142a67b06: add r15, rcx
    r15 = t130;

    // 0x142a67b09: imul r15, r13
    r15 = t131;

    // 0x142a67b17: xor r13, rsi
    r13 = t132;

    // 0x142a67b1a: imul r13, rsi
    r13 = t133;

    // 0x142a67b1e: mov rcx, r13
    rcx = v5333;

    // 0x142a67b21: shr rcx, 0x3c
    rcx = t134;

    // 0x142a67b25: mov r8, r13
    r8 = v5333;

    // 0x142a67b28: shr r8, 0x20
    r8 = t135;

    // 0x142a67b2c: shr r8, cl
    r8 = t136;

    // 0x142a67b2f: xor r8, r13
    r8 = t137;

    // 0x142a67b32: imul r8, rsi
    r8 = t138;

    // 0x142a67b36: xor r8, rax
    r8 = t139;

    // 0x142a67b39: add rdx, r14
    rdx = t140;

    // 0x142a67b3c: sub r8, rdx
    r8 = t141;

    // 0x142a67b49: add rax, r8
    rax = t142;

    // 0x142a67b4c: imul rax, rbx
    rax = t143;

    // 0x142a67b50: add rax, rdx
    rax = t144;

    // 0x142a67b53: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2977;

    // 0x142a67b61: xor rdx, rsi
    rdx = v5420;

    // 0x142a67b68: mov rcx, rdx
    rcx = v5429;

    // 0x142a67b6f: mov rdi, rdx
    rdi = v5429;

    // 0x142a67b92: sub rdx, rax
    rdx = t145;

    // 0x142a67b95: imul rdx, r12
    rdx = v5489;

    // 0x142a67b99: mov rsi, rdi
    rsi = v5469;

    // 0x142a67b9c: sub rsi, rax
    rsi = t146;

    // 0x142a67b9f: sub rsi, rdx
    rsi = t147;

    // 0x142a67bac: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3288;

    // 0x142a67bb0: xor rdi, r8
    rdi = t148;

    // 0x142a67bb3: imul rdi, r8
    rdi = t149;

    // 0x142a67bb7: mov rcx, rdi
    rcx = v5530;

    // 0x142a67bba: shr rcx, 0x3c
    rcx = t150;

    // 0x142a67bbe: mov r11, rdi
    r11 = v5530;

    // 0x142a67bc1: shr r11, 0x20
    r11 = t151;

    // 0x142a67bc5: shr r11, cl
    r11 = t152;

    // 0x142a67bd2: add rcx, rsi
    rcx = t153;

    // 0x142a67bd5: xor r11, rdi
    r11 = t154;

    // 0x142a67bd8: imul r11, r8
    r11 = t155;

    // 0x142a67bdc: xor r11, qword ptr [rbp - 0xb8]
    r11 = t156;

    // 0x142a67be7: lea rsi, [rdx + rcx]
    rsi = v5497;

    // 0x142a67beb: add rsi, rax
    rsi = t157;

    // 0x142a67bee: sub r11, rax
    r11 = t158;

    // 0x142a67bf1: sub r11, rdx
    r11 = t159;

    // 0x142a67bf4: sub r11, rcx
    r11 = v5609;

    // 0x142a67c01: sub rax, rsi
    rax = t160;

    // 0x142a67c09: sub r11, rax
    r11 = v5617;

    // 0x142a67c16: add rcx, r11
    rcx = t161;

    // 0x142a67c19: add rsi, qword ptr [rbp - 0x50]
    rsi = t162;

    // 0x142a67c1d: add rsi, rax
    rsi = v5657;

    // 0x142a67c2a: add rax, rsi
    rax = t163;

    // 0x142a67c2d: mov r14, qword ptr [rbp - 0x70]
    r14 = v3613;

    // 0x142a67c35: add rax, rcx
    rax = v5675;

    // 0x142a67c46: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4897;

    // 0x142a67c4d: mov r9, rcx
    r9 = v5710;

    // 0x142a67c50: imul r9, rax
    r9 = t164;

    // 0x142a67c5e: imul r13, rcx
    r13 = t165;

    // 0x142a67c62: mov rdi, rcx
    rdi = v5710;

    // 0x142a67c6f: add rsi, r13
    rsi = t166;

    // 0x142a67c72: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5181;

    // 0x142a67c79: imul rsi, rcx
    rsi = v5728;

    // 0x142a67c81: sub r13, rsi
    r13 = t167;

    // 0x142a67c84: add rax, r13
    rax = t168;

    // 0x142a67c87: imul rax, rbx
    rax = t169;

    // 0x142a67c8f: or rbx, rcx
    rbx = t170;

    // 0x142a67c92: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4354;

    // 0x142a67c9d: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3773;

    // 0x142a67ca4: sub r10, rsi
    r10 = t171;

    // 0x142a67ca7: add r10, rcx
    r10 = v5802;

    // 0x142a67caa: imul r10, rbx
    r10 = t172;

    // 0x142a67cb8: imul rcx, rsi
    rcx = t173;

    // 0x142a67cbc: sub rcx, r10
    rcx = t174;

    // 0x142a67cbf: imul rcx, r12
    rcx = v5828;

    // 0x142a67cc3: add rcx, r10
    rcx = t175;

    // 0x142a67cc6: lea rdx, [rcx + rsi]
    rdx = t176;

    // 0x142a67cca: neg rcx
    rcx = t177;

    // 0x142a67ccd: mov r8, rcx
    r8 = v5850;

    // 0x142a67cd0: sub r8, rsi
    r8 = t178;

    // 0x142a67cd3: mov r10, rcx
    r10 = v5850;

    // 0x142a67cd6: mov r11, qword ptr [rbp - 0x68]
    r11 = v3332;

    // 0x142a67cde: add rdx, r10
    rdx = v5848;

    // 0x142a67ce1: add r8, qword ptr [rbp - 0x88]
    r8 = t179;

    // 0x142a67ce8: sub r8, r10
    r8 = v5884;

    // 0x142a67ceb: sub rcx, r10
    rcx = v5850;

    // 0x142a67cf3: add rdx, r8
    rdx = v5876;

    // 0x142a67cf6: sub rcx, r8
    rcx = v5900;

    // 0x142a67cfd: add rcx, rdx
    rcx = v5912;

    // 0x142a67d00: mov r14, qword ptr [rbp - 0x38]
    r14 = v2673;

    // 0x142a67d04: mov rdx, qword ptr [rbp - 8]
    rdx = v5689;

    // 0x142a67d13: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3745;

    // 0x142a67d21: mov cl, byte ptr [rbp - 0x18]
    rcx = t180;

    // 0x142a67d24: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3675;

    // 0x142a67d2d: mov sil, byte ptr [rbp - 0x20]
    rsi = t181;

    // 0x142a67d31: or sil, cl
    rsi = t181;

    // 0x142a67d34: and sil, dl
    rsi = t182;

    // 0x142a67d37: or rbx, rdi
    rbx = t183;

    // 0x142a67d55: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3827;

    // 0x142a67d59: imul rdx, rdi
    rdx = t184;

    // 0x142a67d5d: add rcx, rdx
    rcx = t185;

    // 0x142a67d6a: add r15, rcx
    r15 = t186;

    // 0x142a67d6d: imul rbx, rdi
    rbx = t187;

    // 0x142a67d7b: mov rcx, rbx
    rcx = v6066;

    // 0x142a67d7e: imul rbx, rdi
    rbx = t188;

    // 0x142a67d82: add r15, rbx
    r15 = t189;

    // 0x142a67d85: imul r15, r12
    r15 = v6078;

    // 0x142a67d97: imul r10, r12
    r10 = v6092;

    // 0x142a67d9b: sub r13, rax
    r13 = t190;

    // 0x142a67da8: add rax, r13
    rax = t191;

    // 0x142a67dab: imul rax, r12
    rax = v6114;

    // 0x142a67db3: or r12, r11
    r12 = v5259;

    // 0x142a67db6: mov r8, r11
    r8 = v5870;

    // 0x142a67db9: or r12, qword ptr [rbp - 0x80]
    r12 = v6137;

    // 0x142a67dbd: movzx r11d, sil
    r11 = t192;

    // 0x142a67dc1: or r12, r11
    r12 = t193;

    // 0x142a67dc4: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2977;

    // 0x142a67dc8: mov r11, rsi
    r11 = v6164;

    // 0x142a67dcb: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4468;

    // 0x142a67dd5: imul r11, r12
    r11 = t194;

    // 0x142a67dd9: add r11, rdi
    r11 = t195;

    // 0x142a67ded: mov rax, qword ptr [rbp - 0xa8]
    rax = v5286;

    // 0x142a67df4: imul r11, rax
    r11 = t196;

    // 0x142a67e02: add r12, r11
    r12 = t197;

    // 0x142a67e05: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3801;

    // 0x142a67e0c: imul r12, rdi
    r12 = t198;

    // 0x142a67e21: imul r11, rax
    r11 = t199;

    // 0x142a67e2f: add r12, r11
    r12 = t200;

    // 0x142a67e32: imul r12, qword ptr [rbp - 0x88]
    r12 = t201;

    // 0x142a67e4f: mov r12, qword ptr [rbp - 0x78]
    r12 = v3827;

    // 0x142a67e53: imul r11, r12
    r11 = t202;

    // 0x142a67e61: imul rcx, rax
    rcx = t203;

    // 0x142a67e65: add rcx, r11
    rcx = t204;

    // 0x142a67e6b: add r11, rdx
    r11 = v6044;

    // 0x142a67e78: imul rdx, r12
    rdx = t205;

    // 0x142a67e7c: imul r12, rax
    r12 = t206;

    // 0x142a67e80: sub rbx, r15
    rbx = t207;

    // 0x142a67e83: add rdx, rbx
    rdx = t208;

    // 0x142a67e86: add r11, rbx
    r11 = t209;

    // 0x142a67e89: add r12, rbx
    r12 = t210;

    // 0x142a67e8c: add r15, rcx
    r15 = t211;

    // 0x142a67e93: sub r11, rdx
    r11 = v6327;

    // 0x142a67e96: sub r12, rdx
    r12 = v6335;

    // 0x142a67e99: add r15, rdx
    r15 = v6343;

    // 0x142a67e9c: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3642;

    // 0x142a67ea4: sub r12, r11
    r12 = v6363;

    // 0x142a67ea7: add r15, r11
    r15 = v6371;

    // 0x142a67eaa: mov r11, qword ptr [rbp - 0x70]
    r11 = v3613;

    // 0x142a67eb2: add r15, r12
    r15 = v6393;

    // 0x142a67ebc: mov r15, qword ptr [rbp - 0x40]
    r15 = v3999;

    // 0x142a67ec0: or r15, qword ptr [rbp - 0xf0]
    r15 = v6426;

    // 0x142a67ec7: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3840;

    // 0x142a67ece: sub rdx, rdi
    rdx = t212;

    // 0x142a67ed1: or r15, r11
    r15 = v6428;

    // 0x142a67ed4: imul r15, rdx
    r15 = v6437;

    // 0x142a67ed8: add r15, rdi
    r15 = t213;

    // 0x142a67ee2: mov r15, qword ptr [rbp - 0x50]
    r15 = v3760;

    // 0x142a67ee6: mov rax, qword ptr [rbp - 0x10]
    rax = v5469;

    // 0x142a67f0e: add rdx, rcx
    rdx = v6507;

    // 0x142a67f2c: mov rax, qword ptr [rbp - 0x18]
    rax = v6122;

    // 0x142a67f30: sub r13, rax
    r13 = t214;

    // 0x142a67f3d: add rcx, r13
    rcx = t215;

    // 0x142a67f44: sub r13, rcx
    r13 = v6561;

    // 0x142a67f51: add rdx, r13
    rdx = t216;

    // 0x142a67f58: sub r13, rdx
    r13 = v6583;

    // 0x142a67f65: add rdi, r13
    rdi = t217;

    // 0x142a67f6c: add r9, qword ptr [rbp - 0x90]
    r9 = t218;

    // 0x142a67f73: add r9, qword ptr [rbp - 0x30]
    r9 = t219;

    // 0x142a67f77: add r9, qword ptr [rbp - 0x28]
    r9 = t220;

    // 0x142a67f7b: add r9, rax
    r9 = t221;

    // 0x142a67f7e: add r9, rcx
    r9 = v6651;

    // 0x142a67f81: add r9, rdx
    r9 = v6659;

    // 0x142a67f84: add r9, rdi
    r9 = v6667;

    // 0x142a67f91: add rcx, r9
    rcx = t222;

    // 0x142a67f94: add rcx, qword ptr [rbp - 8]
    rcx = t223;

    // 0x142a67f98: mov r12, r14
    r12 = v5940;

    // 0x142a67fa2: pop rbp
    rbp = v2057;

    // 0x142149736: mov rbp, rsp
    rbp = v6716;

    // 0x142149740: mov rax, qword ptr [r12]
    rax = v5942;

    // 0x14214974b: mov rax, qword ptr [r12 + 8]
    rax = v5932;

    // 0x142149754: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14214975d: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x142149765: mov rsi, qword ptr [r12 + 0x198]
    rsi = v6519;

    // 0x142149781: mov rcx, r11
    rcx = v6790;

    // 0x1421497e1: mov r9, rsi
    r9 = v6779;

    // 0x1421497f4: mov rdx, qword ptr [r12 + 0x50]
    rdx = v5320;

    // 0x142149800: mov rdx, rdi
    rdx = v6777;

    // 0x142149806: add rax, rcx
    rax = v6929;

    // 0x142149809: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x142149815: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x14214981d: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v5977;

    // 0x14214982c: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v6182;

    // 0x142149838: mov rcx, qword ptr [r12 + 0x100]
    rcx = v6221;

    // 0x142149847: mov rcx, qword ptr [r12 + 0x120]
    rcx = v6252;

    // 0x142149856: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x142149865: mov rcx, qword ptr [r12 + 0x158]
    rcx = v6407;

    // 0x14214988f: mov rcx, qword ptr [r12 + 0x170]
    rcx = v6456;

    // 0x1421498b0: mov rcx, rdx
    rcx = v6927;

    // 0x1421498b3: mov r10, rdx
    r10 = v6927;

    // 0x142149961: mov rsi, r15
    rsi = v7281;

    // 0x142149967: mov rdx, rsi
    rdx = v7285;

    // 0x14214996a: mov r14, rsi
    r14 = v7285;

    // 0x142149991: mov eax, ebx
    rax = t224;

    // 0x142149993: shr eax, 0x1f
    rax = t225;

    // 0x142149996: imul rsi, rax
    rsi = t226;

    // 0x14214999a: mov r10, rax
    r10 = v7340;

    // 0x14214999d: add rsi, rdx
    rsi = t227;

    // 0x1421499a0: add rsi, rcx
    rsi = t228;

    // 0x1421499c5: mov rdx, r14
    rdx = v7295;

    // 0x1421499e8: imul rsi, r10
    rsi = t229;

    // 0x1421499ec: add rdx, rsi
    rdx = t230;

    // 0x142149a1e: mov rdx, r14
    rdx = v7295;

    // 0x142149a41: imul rsi, r10
    rsi = t231;

    // 0x142149a45: add rdx, rsi
    rdx = t232;

    // 0x142149a6a: mov r13, r9
    r13 = v6893;

    // 0x142149a6d: mov rdx, r14
    rdx = v7295;

    // 0x142149a70: mov rbx, r14
    rbx = v7295;

    // 0x142149a97: mov r9, r10
    r9 = v7351;

    // 0x142149a9e: imul rsi, r10
    rsi = t233;

    // 0x142149aa2: add r14, rsi
    r14 = t234;

    // 0x142149ab2: mov rdx, rbx
    rdx = v7590;

    // 0x142149ad5: imul rsi, r9
    rsi = t235;

    // 0x142149ad9: add r10, rsi
    r10 = t236;

    // 0x142149af4: mov rax, r15
    rax = v7281;

    // 0x142149b2c: mov r8, qword ptr [rbp - 0x80]
    r8 = v7079;

    // 0x142149b30: mov rax, r8
    rax = v7853;

    // 0x142149b41: mov rcx, r8
    rcx = v7853;

    // 0x142149b5a: mov r15, r8
    r15 = v7853;

    // 0x142149b7b: mov rsi, r8
    rsi = v7853;

    // 0x142149b7e: xor rsi, r11
    rsi = v7955;

    // 0x142149b85: mov rcx, rsi
    rcx = v7966;

    // 0x142149b8c: mov rdi, rsi
    rdi = v7966;

    // 0x142149ba0: mov rdx, r8
    rdx = v7853;

    // 0x142149ba3: xor rdx, r9
    rdx = v7995;

    // 0x142149baa: mov rcx, rdx
    rcx = v8006;

    // 0x142149bb1: mov rax, rdx
    rax = v8006;

    // 0x142149be3: mov rdx, r8
    rdx = v7853;

    // 0x142149be6: mov r9, r8
    r9 = v7853;

    // 0x142149be9: xor rdx, rax
    rdx = v8073;

    // 0x142149bf0: mov rcx, rdx
    rcx = v8086;

    // 0x142149bf7: mov r8, rdx
    r8 = v8086;

    // 0x142149c22: mov r8, r9
    r8 = v8077;

    // 0x142149c25: xor r8, rdx
    r8 = v8142;

    // 0x142149c2c: mov rcx, r8
    rcx = v8153;

    // 0x142149c33: mov r11, r8
    r11 = v8153;

    // 0x142149c66: mov rax, qword ptr [rbp - 0xa0]
    rax = v6986;

    // 0x142149c81: mov r9, qword ptr [rbp - 0x50]
    r9 = v7834;

    // 0x142149c85: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7725;

    // 0x142149ca8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7796;

    // 0x142149cb0: add rax, rcx
    rax = v8293;

    // 0x142149cc0: mov r8, qword ptr [rbp - 0x48]
    r8 = v7756;

    // 0x142149cc4: mov rdx, r8
    rdx = v8354;

    // 0x142149cda: mov r11, qword ptr [rbp - 0x10]
    r11 = v7351;

    // 0x142149cde: imul rsi, r11
    rsi = t237;

    // 0x142149ce2: add rcx, rsi
    rcx = t238;

    // 0x142149ce5: mov r15, qword ptr [rbp - 0x20]
    r15 = v6870;

    // 0x142149ce9: imul rax, r15
    rax = v8337;

    // 0x142149cf0: sub rcx, rax
    rcx = t239;

    // 0x142149cfd: add rax, rcx
    rax = t240;

    // 0x142149d00: mov r9, qword ptr [rbp - 0x78]
    r9 = v6851;

    // 0x142149d1d: mov rax, r8
    rax = v8354;

    // 0x142149d20: mov rbx, r8
    rbx = v8354;

    // 0x142149d33: mov rdi, qword ptr [rbp - 0x90]
    rdi = v6958;

    // 0x142149d3a: mov rsi, rdi
    rsi = v8480;

    // 0x142149d3d: mov r8, qword ptr [rbp - 0x68]
    r8 = v7025;

    // 0x142149d41: sub rsi, r8
    rsi = t241;

    // 0x142149d44: add rcx, rsi
    rcx = t242;

    // 0x142149d51: add rax, rcx
    rax = t243;

    // 0x142149d58: add rax, rdx
    rax = v8504;

    // 0x142149d78: add rcx, rsi
    rcx = t244;

    // 0x142149d7b: imul rdx, r11
    rdx = t245;

    // 0x142149d7f: mov rbx, r11
    rbx = v8384;

    // 0x142149d82: add rcx, rdx
    rcx = t246;

    // 0x142149d85: imul rax, r15
    rax = v8516;

    // 0x142149d89: sub rcx, rax
    rcx = t247;

    // 0x142149d96: add rdx, rcx
    rdx = t248;

    // 0x142149d99: add rax, r8
    rax = t249;

    // 0x142149da0: mov r11, r9
    r11 = v8430;

    // 0x142149db4: mov r14, qword ptr [rbp - 0x18]
    r14 = v7295;

    // 0x142149db8: mov rax, r14
    rax = v8620;

    // 0x142149dec: add rcx, rsi
    rcx = v8661;

    // 0x142149dfc: mov rax, r14
    rax = v8620;

    // 0x142149e0f: imul rsi, rbx
    rsi = t250;

    // 0x142149e16: add rdx, rsi
    rdx = t251;

    // 0x142149e19: imul rcx, r15
    rcx = v8673;

    // 0x142149e1d: sub rdx, rcx
    rdx = t252;

    // 0x142149e2a: add rsi, rdx
    rsi = t253;

    // 0x142149e3b: add r8, rsi
    r8 = v8760;

    // 0x142149e58: mov rcx, rdi
    rcx = v8480;

    // 0x142149e5f: sub rcx, r9
    rcx = v8799;

    // 0x142149e75: imul rsi, r15
    rsi = v8820;

    // 0x142149e89: add rsi, r9
    rsi = v8845;

    // 0x142149e9a: mov rax, qword ptr [rbp - 0x28]
    rax = v6973;

    // 0x142149e9e: mov r10, rax
    r10 = v8881;

    // 0x142149ea1: xor r10, r9
    r10 = t254;

    // 0x142149ea4: imul r10, r9
    r10 = t255;

    // 0x142149ea8: mov rcx, r10
    rcx = v8892;

    // 0x142149eab: shr rcx, 0x3c
    rcx = t256;

    // 0x142149eaf: mov rdi, r10
    rdi = v8892;

    // 0x142149eb2: shr rdi, 0x20
    rdi = t257;

    // 0x142149eb6: shr rdi, cl
    rdi = t258;

    // 0x142149eb9: add rdx, rsi
    rdx = v8867;

    // 0x142149ebc: xor rdi, r10
    rdi = t259;

    // 0x142149ebf: imul rdi, r9
    rdi = t260;

    // 0x142149ecd: mov r10, rax
    r10 = v8881;

    // 0x142149ed0: xor r10, r9
    r10 = t261;

    // 0x142149ed3: imul r10, r9
    r10 = t262;

    // 0x142149ed7: mov rcx, r10
    rcx = v8951;

    // 0x142149eda: shr rcx, 0x3c
    rcx = t263;

    // 0x142149ede: mov rsi, r10
    rsi = v8951;

    // 0x142149ee1: shr rsi, 0x20
    rsi = t264;

    // 0x142149ee5: shr rsi, cl
    rsi = t265;

    // 0x142149ee8: xor rsi, r10
    rsi = t266;

    // 0x142149eeb: imul rsi, r9
    rsi = t267;

    // 0x142149eef: xor rdi, rsi
    rdi = t268;

    // 0x142149efc: add r9, rdi
    r9 = t269;

    // 0x142149f09: mov rbx, rax
    rbx = v8881;

    // 0x142149f0c: xor rbx, r10
    rbx = t270;

    // 0x142149f0f: imul rbx, r10
    rbx = t271;

    // 0x142149f13: mov rcx, rbx
    rcx = v9019;

    // 0x142149f16: shr rcx, 0x3c
    rcx = t272;

    // 0x142149f1a: mov rdi, rbx
    rdi = v9019;

    // 0x142149f1d: shr rdi, 0x20
    rdi = t273;

    // 0x142149f21: shr rdi, cl
    rdi = t274;

    // 0x142149f24: xor rdi, rbx
    rdi = t275;

    // 0x142149f27: imul rdi, r10
    rdi = t276;

    // 0x142149f2b: xor rdi, rsi
    rdi = t277;

    // 0x142149f38: mov rbx, rax
    rbx = v8881;

    // 0x142149f3b: xor rbx, r10
    rbx = t278;

    // 0x142149f3e: imul rbx, r10
    rbx = t279;

    // 0x142149f42: mov rcx, rbx
    rcx = v9077;

    // 0x142149f45: shr rcx, 0x3c
    rcx = t280;

    // 0x142149f49: mov r14, rbx
    r14 = v9077;

    // 0x142149f4c: shr r14, 0x20
    r14 = t281;

    // 0x142149f50: shr r14, cl
    r14 = t282;

    // 0x142149f5d: xor rcx, rdi
    rcx = t283;

    // 0x142149f60: xor r14, rbx
    r14 = t284;

    // 0x142149f63: imul r14, r10
    r14 = t285;

    // 0x142149f67: xor r14, rsi
    r14 = t286;

    // 0x142149f74: xor r10, r14
    r10 = t287;

    // 0x142149f79: or r10, rcx
    r10 = t288;

    // 0x142149f7c: sete dil
    rdi = t289;

    // 0x142149f8a: xor rax, r10
    rax = t290;

    // 0x142149f8d: imul rax, r10
    rax = t291;

    // 0x142149f91: mov rcx, rax
    rcx = v9167;

    // 0x142149f94: shr rcx, 0x3c
    rcx = t292;

    // 0x142149f98: mov rbx, rax
    rbx = v9167;

    // 0x142149f9b: shr rbx, 0x20
    rbx = t293;

    // 0x142149f9f: shr rbx, cl
    rbx = t294;

    // 0x142149fa2: xor rbx, rax
    rbx = t295;

    // 0x142149fa5: imul rbx, r10
    rbx = t296;

    // 0x142149fa9: xor rbx, rsi
    rbx = t297;

    // 0x142149fbb: sete sil
    rsi = t298;

    // 0x142149fbf: mov r14, rsi
    r14 = v9231;

    // 0x142149fcc: mov rax, qword ptr [rbp - 0x30]
    rax = v6945;

    // 0x142149fd0: mov rbx, rax
    rbx = v9237;

    // 0x142149fd3: xor rbx, r10
    rbx = t299;

    // 0x142149fd6: imul rbx, r10
    rbx = t300;

    // 0x142149fda: mov rcx, rbx
    rcx = v9248;

    // 0x142149fdd: shr rcx, 0x3c
    rcx = t301;

    // 0x142149fe1: mov rsi, rbx
    rsi = v9248;

    // 0x142149fe4: shr rsi, 0x20
    rsi = t302;

    // 0x142149fe8: shr rsi, cl
    rsi = t303;

    // 0x142149ff9: and r14d, edi
    r14 = t304;

    // 0x14214a000: xor rsi, rbx
    rsi = t305;

    // 0x14214a003: imul rsi, r10
    rsi = t306;

    // 0x14214a011: mov rdi, rax
    rdi = v9237;

    // 0x14214a014: mov rbx, rax
    rbx = v9237;

    // 0x14214a017: xor rdi, rdx
    rdi = t307;

    // 0x14214a01a: imul rdi, rdx
    rdi = t308;

    // 0x14214a01e: mov rcx, rdi
    rcx = v9333;

    // 0x14214a021: shr rcx, 0x3c
    rcx = t309;

    // 0x14214a025: mov rax, rdi
    rax = v9333;

    // 0x14214a028: shr rax, 0x20
    rax = t310;

    // 0x14214a02c: shr rax, cl
    rax = t311;

    // 0x14214a02f: xor rax, rdi
    rax = t312;

    // 0x14214a032: imul rax, rdx
    rax = t313;

    // 0x14214a036: xor rax, rsi
    rax = t314;

    // 0x14214a043: mov rdi, rbx
    rdi = v9324;

    // 0x14214a046: xor rdi, rdx
    rdi = t315;

    // 0x14214a049: imul rdi, rdx
    rdi = t316;

    // 0x14214a04d: mov rcx, rdi
    rcx = v9391;

    // 0x14214a050: shr rcx, 0x3c
    rcx = t317;

    // 0x14214a054: mov r10, rdi
    r10 = v9391;

    // 0x14214a057: shr r10, 0x20
    r10 = t318;

    // 0x14214a05b: shr r10, cl
    r10 = t319;

    // 0x14214a068: xor rcx, rax
    rcx = t320;

    // 0x14214a06b: xor r10, rdi
    r10 = t321;

    // 0x14214a06e: imul r10, rdx
    r10 = t322;

    // 0x14214a072: xor r10, rsi
    r10 = t323;

    // 0x14214a07f: xor rax, r10
    rax = t324;

    // 0x14214a082: or rax, rcx
    rax = t325;

    // 0x14214a08f: mov rdi, rbx
    rdi = v9324;

    // 0x14214a092: xor rdi, rdx
    rdi = t326;

    // 0x14214a095: imul rdi, rdx
    rdi = t327;

    // 0x14214a099: mov rcx, rdi
    rcx = v9474;

    // 0x14214a09c: shr rcx, 0x3c
    rcx = t328;

    // 0x14214a0a0: mov r10, rdi
    r10 = v9474;

    // 0x14214a0a3: shr r10, 0x20
    r10 = t329;

    // 0x14214a0a7: shr r10, cl
    r10 = t330;

    // 0x14214a0aa: xor r10, rdi
    r10 = t331;

    // 0x14214a0ad: imul r10, rdx
    r10 = t332;

    // 0x14214a0b1: xor r10, rsi
    r10 = t333;

    // 0x14214a0be: xor rcx, r10
    rcx = t334;

    // 0x14214a0c1: imul r9, r14
    r9 = t335;

    // 0x14214a0c5: mov r14, r13
    r14 = v7586;

    // 0x14214a0e0: sub rdx, r9
    rdx = t336;

    // 0x14214a0e3: imul rdx, rdi
    rdx = v9569;

    // 0x14214a0ea: or rcx, rax
    rcx = t337;

    // 0x14214a0ed: sete r8b
    r8 = t338;

    // 0x14214a0fb: mov rdi, rbx
    rdi = v9324;

    // 0x14214a0fe: xor rdi, rax
    rdi = t339;

    // 0x14214a101: imul rdi, rax
    rdi = t340;

    // 0x14214a105: mov rcx, rdi
    rcx = v9608;

    // 0x14214a108: shr rcx, 0x3c
    rcx = t341;

    // 0x14214a10c: mov r10, rdi
    r10 = v9608;

    // 0x14214a10f: shr r10, 0x20
    r10 = t342;

    // 0x14214a113: shr r10, cl
    r10 = t343;

    // 0x14214a116: xor r10, rdi
    r10 = t344;

    // 0x14214a119: imul r10, rax
    r10 = t345;

    // 0x14214a11d: xor r10, rsi
    r10 = t346;

    // 0x14214a127: add rdx, r9
    rdx = t347;

    // 0x14214a12a: mov rcx, r10
    rcx = v9648;

    // 0x14214a12d: sub rcx, rdx
    rcx = t348;

    // 0x14214a13a: add rax, rcx
    rax = t349;

    // 0x14214a13d: mov rcx, r15
    rcx = v8398;

    // 0x14214a140: and r8d, ecx
    r8 = t350;

    // 0x14214a14a: imul rax, r8
    rax = t351;

    // 0x14214a14e: add rax, rdx
    rax = t352;

    // 0x14214a15b: mov r10, qword ptr [rbp - 0x38]
    r10 = v8436;

    // 0x14214a15f: mov rdi, r10
    rdi = v9736;

    // 0x14214a162: xor rdi, rdx
    rdi = v9734;

    // 0x14214a169: mov rcx, rdi
    rcx = v9747;

    // 0x14214a170: mov rsi, rdi
    rsi = v9747;

    // 0x14214a184: mov rbx, r10
    rbx = v9736;

    // 0x14214a187: xor rbx, r9
    rbx = v9776;

    // 0x14214a18e: mov rcx, rbx
    rcx = v9787;

    // 0x14214a195: mov r15, rbx
    r15 = v9787;

    // 0x14214a1bf: mov r8, r13
    r8 = v9851;

    // 0x14214a1c2: sub r8, rax
    r8 = t353;

    // 0x14214a1cf: lea r14, [rax + r8]
    r14 = v9726;

    // 0x14214a1dd: sub r9, r14
    r9 = t354;

    // 0x14214a209: mov r15, r10
    r15 = v9736;

    // 0x14214a20c: mov rdx, r10
    rdx = v9736;

    // 0x14214a20f: xor r15, rbx
    r15 = v9925;

    // 0x14214a216: mov rcx, r15
    rcx = v9938;

    // 0x14214a21d: mov r12, r15
    r12 = v9938;

    // 0x14214a253: mov r15, r10
    r15 = v9736;

    // 0x14214a256: xor r15, rbx
    r15 = v10007;

    // 0x14214a25d: mov rcx, r15
    rcx = v10018;

    // 0x14214a264: mov r12, r15
    r12 = v10018;

    // 0x14214a2a7: xor rdx, rdi
    rdx = v10099;

    // 0x14214a2ae: mov rcx, rdx
    rcx = v10108;

    // 0x14214a2b5: mov r12, rdx
    r12 = v10108;

    // 0x14214a2c9: sub r12, rax
    r12 = t355;

    // 0x14214a2cc: sub r12, r8
    r12 = v10155;

    // 0x14214a2cf: sub r12, r9
    r12 = v10163;

    // 0x14214a2dc: add rcx, r12
    rcx = t356;

    // 0x14214a2e3: mov r15, r10
    r15 = v10092;

    // 0x14214a2ea: add r14, r9
    r14 = v9876;

    // 0x14214a2ed: add r14, rcx
    r14 = v10206;

    // 0x14214a2f0: sub r13, r14
    r13 = t357;

    // 0x14214a2f3: add rax, qword ptr [rbp - 0xa8]
    rax = t358;

    // 0x14214a2fa: add rax, r8
    rax = v10230;

    // 0x14214a2fd: add rax, r9
    rax = v10238;

    // 0x14214a300: add rax, rcx
    rax = v10246;

    // 0x14214a30d: add rcx, rax
    rcx = t359;

    // 0x14214a310: mov rax, qword ptr [rbp - 0x10]
    rax = v7351;

    // 0x14214a314: and al, r11b
    rax = t360;

    // 0x14214a31e: mov r12, rax
    r12 = v10281;

    // 0x14214a325: add rcx, r13
    rcx = v10264;

    // 0x14214a328: mov rax, rcx
    rax = v10300;

    // 0x14214a332: mov rbx, qword ptr [rbp - 0x88]
    rbx = v6914;

    // 0x14214a339: mov r10, rbx
    r10 = v10321;

    // 0x14214a33c: neg r10
    r10 = t361;

    // 0x14214a349: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6751;

    // 0x14214a34d: imul rsi, rdx
    rsi = t362;

    // 0x14214a351: sub rdx, rbx
    rdx = t363;

    // 0x14214a354: mov r11, rbx
    r11 = v10321;

    // 0x14214a357: mov r13, qword ptr [rbp - 0x70]
    r13 = v7586;

    // 0x14214a364: mov r9, qword ptr [rbp - 0x38]
    r9 = v8436;

    // 0x14214a368: mov r8, r9
    r8 = v10370;

    // 0x14214a36e: mov rdi, qword ptr [rbp - 0x48]
    rdi = v9291;

    // 0x14214a372: imul rdi, rdx
    rdi = t364;

    // 0x14214a376: mov r14, r10
    r14 = v10325;

    // 0x14214a379: sub r14, rdi
    r14 = t365;

    // 0x14214a37c: add r8, r14
    r8 = v10389;

    // 0x14214a38b: add rsi, r14
    rsi = t366;

    // 0x14214a38e: add r9, r14
    r9 = v10389;

    // 0x14214a391: mov rbx, qword ptr [rbp - 0x40]
    rbx = v9549;

    // 0x14214a395: imul r8, rbx
    r8 = v10397;

    // 0x14214a399: add rdi, r8
    rdi = t367;

    // 0x14214a39c: sub rsi, r8
    rsi = t368;

    // 0x14214a39f: sub r9, r8
    r9 = t369;

    // 0x14214a3a2: sub rdx, rdi
    rdx = t370;

    // 0x14214a3a5: lea rcx, [rdi + r11]
    rcx = t371;

    // 0x14214a3a9: mov r8, qword ptr [rbp - 0x18]
    r8 = v9838;

    // 0x14214a3ad: mov r11, r8
    r11 = v10485;

    // 0x14214a3b0: mov rdi, qword ptr [rbp - 0x30]
    rdi = v9697;

    // 0x14214a3b4: or r11, rdi
    r11 = v10489;

    // 0x14214a3be: imul rsi, r11
    rsi = t372;

    // 0x14214a3c2: add rcx, rsi
    rcx = t373;

    // 0x14214a3c5: sub r9, rsi
    r9 = t374;

    // 0x14214a3c8: sub rdx, rsi
    rdx = t375;

    // 0x14214a3cb: mov r14, qword ptr [rbp - 0x20]
    r14 = v9888;

    // 0x14214a3d3: add rcx, r9
    rcx = v10513;

    // 0x14214a3d6: sub rdx, r9
    rdx = v10529;

    // 0x14214a3d9: or r15, r12
    r15 = v10287;

    // 0x14214a3e0: mov r12, r15
    r12 = v10559;

    // 0x14214a3e7: add rdx, rcx
    rdx = v10543;

    // 0x14214a3ea: mov r13, qword ptr [rbp - 0xc8]
    r13 = v6701;

    // 0x14214a3f9: mov al, byte ptr [rbp - 5]
    rax = t376;

    // 0x14214a3fc: mov edx, eax
    rdx = t377;

    // 0x14214a3fe: or al, byte ptr [rbp - 6]
    rax = t376;

    // 0x14214a401: mov esi, eax
    rsi = t378;

    // 0x14214a403: mov rax, qword ptr [rbp - 0x60]
    rax = v6764;

    // 0x14214a407: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v7012;

    // 0x14214a40e: sub rax, rcx
    rax = t379;

    // 0x14214a411: or dl, byte ptr [rbp - 1]
    rdx = t380;

    // 0x14214a41c: or r11, rdi
    r11 = v10489;

    // 0x14214a41f: mov r15d, r11d
    r15 = t350;

    // 0x14214a422: mov rsi, r8
    rsi = v10485;

    // 0x14214a425: or r15d, esi
    r15 = t350;

    // 0x14214a42e: and r15d, edx
    r15 = t381;

    // 0x14214a431: and r15d, 1
    r15 = t382;

    // 0x14214a435: or r15, r12
    r15 = v10694;

    // 0x14214a438: imul rax, r15
    rax = t383;

    // 0x14214a43c: add rax, rcx
    rax = t384;

    // 0x14214a451: mov r12, qword ptr [rbp - 0x80]
    r12 = v7079;

    // 0x14214a459: mov rax, qword ptr [rbp - 0x88]
    rax = v6914;

    // 0x14214a460: sub r12, rax
    r12 = t385;

    // 0x14214a463: or rdi, rbx
    rdi = t386;

    // 0x14214a466: imul rdi, r12
    rdi = t387;

    // 0x14214a46a: sub r10, rdi
    r10 = t388;

    // 0x14214a46d: add r10, r8
    r10 = v10762;

    // 0x14214a474: lea r8, [rdi + rax]
    r8 = t389;

    // 0x14214a478: add rdi, r10
    rdi = v10758;

    // 0x14214a47b: neg rdi
    rdi = t390;

    // 0x14214a47e: mov r12, rdi
    r12 = v10792;

    // 0x14214a481: sub r12, rax
    r12 = t391;

    // 0x14214a484: add r12, qword ptr [rbp - 0x98]
    r12 = t392;

    // 0x14214a48b: add r12, qword ptr [rbp - 0xd0]
    r12 = t393;

    // 0x14214a492: imul rdx, rax
    rdx = t394;

    // 0x14214a496: add r10, r8
    r10 = v10782;

    // 0x14214a49d: sub rdi, r12
    rdi = v10792;

    // 0x14214a4a0: add r10, r12
    r10 = v10830;

    // 0x14214a4a3: add rdx, rdi
    rdx = t395;

    // 0x14214a4ab: sub rdx, rdi
    rdx = v10858;

    // 0x14214a4ae: add r10, rdi
    r10 = v10850;

    // 0x14214a4b6: add r10, rdx
    r10 = v10878;

    // 0x14214a4b9: mov r9, qword ptr [rbp - 0x38]
    r9 = v8436;

    // 0x14214a4bd: mov rdx, r9
    rdx = v10898;

    // 0x14214a4c0: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7025;

    // 0x14214a4c4: or rdx, rcx
    rdx = v10902;

    // 0x14214a4c7: lea rdi, [r9 + rcx]
    rdi = v10902;

    // 0x14214a4cb: mov r12, rdi
    r12 = v10911;

    // 0x14214a4d1: mov rdx, rcx
    rdx = v10902;

    // 0x14214a4de: and rdx, rsi
    rdx = t396;

    // 0x14214a4e1: and r12, rsi
    r12 = t397;

    // 0x14214a4e4: mov r8, r9
    r8 = v10898;

    // 0x14214a4eb: mov rax, rcx
    rax = v10902;

    // 0x14214a4ee: shr rax, 0x23
    rax = t398;

    // 0x14214a4f5: or ecx, eax
    rcx = t399;

    // 0x14214a4fa: adc r8d, eax
    r8 = t400;

    // 0x14214a503: sbb r8d, ecx
    r8 = t401;

    // 0x14214a506: shl r8, 0x23
    r8 = t402;

    // 0x14214a50a: or r8, rdi
    r8 = v11010;

    // 0x14214a50d: mov rax, r8
    rax = v11017;

    // 0x14214a510: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v6960;

    // 0x14214a517: sub rax, rsi
    rax = t403;

    // 0x14214a51a: imul rax, rbx
    rax = v11028;

    // 0x14214a528: imul rdx, rsi
    rdx = t404;

    // 0x14214a52c: sub rdx, rax
    rdx = t405;

    // 0x14214a52f: imul rdx, qword ptr [rbp - 0xb0]
    rdx = t406;

    // 0x14214a537: add rdx, rax
    rdx = t407;

    // 0x14214a53a: mov rax, r9
    rax = v10898;

    // 0x14214a55a: and r12, rcx
    r12 = v11088;

    // 0x14214a577: lea rax, [rdx + rsi]
    rax = t408;

    // 0x14214a57b: neg rdx
    rdx = t409;

    // 0x14214a57e: mov rcx, rdx
    rcx = v11166;

    // 0x14214a581: sub rcx, rsi
    rcx = t410;

    // 0x14214a588: add rdi, r9
    rdi = v11122;

    // 0x14214a58b: add rdi, rcx
    rdi = v11176;

    // 0x14214a58e: mov rbx, qword ptr [rbp - 0x20]
    rbx = v9888;

    // 0x14214a596: add rax, rdi
    rax = v11164;

    // 0x14214a599: sub rdx, rdi
    rdx = v11166;

    // 0x14214a5a1: add rdx, rax
    rdx = v11213;

    // 0x14214a5ab: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9697;

    // 0x14214a5af: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v6986;

    // 0x14214a5b6: imul rcx, rdi
    rcx = t411;

    // 0x14214a5c4: imul rax, rcx
    rax = t412;

    // 0x14214a5c8: add rax, rdi
    rax = t413;

    // 0x14214a5d5: imul rdx, rdi
    rdx = t414;

    // 0x14214a5e3: imul rdi, rcx
    rdi = t415;

    // 0x14214a5e7: add rdx, rdi
    rdx = t416;

    // 0x14214a5ea: mov r9, qword ptr [rbp - 0x18]
    r9 = v9838;

    // 0x14214a5ee: mov rcx, r9
    rcx = v11294;

    // 0x14214a5f5: mov rsi, qword ptr [rbp - 0x28]
    rsi = v10092;

    // 0x14214a5f9: mov r10, rsi
    r10 = v11302;

    // 0x14214a5fc: or r10, rbx
    r10 = v11207;

    // 0x14214a5ff: sub rdi, rcx
    rdi = v11282;

    // 0x14214a606: add rax, rcx
    rax = v11266;

    // 0x14214a609: sub rdx, rcx
    rdx = v11286;

    // 0x14214a60c: add rax, rdi
    rax = v11325;

    // 0x14214a60f: sub rdx, rdi
    rdx = v11333;

    // 0x14214a612: mov r14, qword ptr [rbp - 0x10]
    r14 = v10281;

    // 0x14214a61a: add rdx, rax
    rdx = v11341;

    // 0x14214a62a: mov al, byte ptr [rbp - 4]
    rax = t417;

    // 0x14214a62d: or al, byte ptr [rbp - 1]
    rax = t417;

    // 0x14214a630: mov dl, byte ptr [rbp - 2]
    rdx = t418;

    // 0x14214a633: or dl, byte ptr [rbp - 3]
    rdx = t418;

    // 0x14214a636: or dl, al
    rdx = t418;

    // 0x14214a63f: or rcx, r14
    rcx = v11357;

    // 0x14214a64c: mov rax, qword ptr [rbp - 0xe8]
    rax = v6999;

    // 0x14214a653: imul rdx, rax
    rdx = t419;

    // 0x14214a65b: add rdx, rax
    rdx = v11434;

    // 0x14214a66f: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7025;

    // 0x14214a673: imul rcx, rdx
    rcx = t420;

    // 0x14214a677: sub rdx, r8
    rdx = t421;

    // 0x14214a67a: imul r11, rdx
    r11 = t422;

    // 0x14214a67e: add r8, r11
    r8 = t423;

    // 0x14214a681: sub rcx, r8
    rcx = t424;

    // 0x14214a688: add r8, rcx
    r8 = v11483;

    // 0x14214a695: mov r9, qword ptr [rbp - 0x70]
    r9 = v7586;

    // 0x14214a69c: sub rdi, r8
    rdi = t425;

    // 0x14214a6a9: add r10, rdi
    r10 = t426;

    // 0x14214a6ac: add rcx, r11
    rcx = v11479;

    // 0x14214a6af: sub rdx, rcx
    rdx = t427;

    // 0x14214a6b6: sub rdx, r10
    rdx = v11548;

    // 0x14214a6b9: lea rcx, [r8 + r10]
    rcx = v11503;

    // 0x14214a6bd: neg r8
    r8 = t428;

    // 0x14214a6c0: sub r8, r10
    r8 = v11570;

    // 0x14214a6c7: add rcx, rdx
    rcx = v11568;

    // 0x14214a6ca: sub r8, rdx
    r8 = v11578;

    // 0x14214a6d7: add rdx, r8
    rdx = t429;

    // 0x14214a6de: add rdx, rcx
    rdx = v11590;

    // 0x14214a6e8: mov rsi, qword ptr [rbp - 0x100]
    rsi = v7051;

    // 0x14214a6ef: mov r8, qword ptr [rbp - 0xf0]
    r8 = v7157;

    // 0x14214a6f6: sub r8, rsi
    r8 = v11641;

    // 0x14214a6f9: mov rcx, qword ptr [rbp - 0x108]
    rcx = v7038;

    // 0x14214a700: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v7178;

    // 0x14214a707: sbb rdx, rcx
    rdx = v11653;

    // 0x14214a70a: mov rax, qword ptr [rbp - 0x78]
    rax = v6851;

    // 0x14214a714: or rax, r14
    rax = v11357;

    // 0x14214a71b: mov rdi, rdx
    rdi = v11686;

    // 0x14214a721: add rdx, rdi
    rdx = v11690;

    // 0x14214a724: add rax, rsi
    rax = v11639;

    // 0x14214a738: mov rax, qword ptr [rbp - 0x110]
    rax = v7064;

    // 0x14214a73f: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8609;

    // 0x14214a743: sub rax, rcx
    rax = v11743;

    // 0x14214a746: imul rax, r15
    rax = t430;

    // 0x14214a74a: add rax, rcx
    rax = v11755;

    // 0x14214a75e: mov r11, qword ptr [rbp - 0x48]
    r11 = v9291;

    // 0x14214a762: imul rax, r11
    rax = t431;

    // 0x14214a770: add rcx, rax
    rcx = t432;

    // 0x14214a773: imul rcx, qword ptr [rbp - 0x40]
    rcx = v11788;

    // 0x14214a778: sub rax, rcx
    rax = t433;

    // 0x14214a785: add rdx, rax
    rdx = t434;

    // 0x14214a788: imul rdx, qword ptr [rbp - 0x30]
    rdx = t435;

    // 0x14214a78d: mov r10, qword ptr [rbp - 0xa8]
    r10 = v6738;

    // 0x14214a794: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v9648;

    // 0x14214a79b: add rsi, r10
    rsi = t436;

    // 0x14214a7a8: sub rdi, rsi
    rdi = t437;

    // 0x14214a7ab: mov rbx, rsi
    rbx = v11826;

    // 0x14214a7ae: sub rax, rdx
    rax = t438;

    // 0x14214a7bb: lea rsi, [rax + r8]
    rsi = t439;

    // 0x14214a7bf: mov r9, qword ptr [rbp - 0x18]
    r9 = v9838;

    // 0x14214a7c7: or r9, r14
    r9 = v11357;

    // 0x14214a7d8: add rdi, rbx
    rdi = t440;

    // 0x14214a7db: add rdi, r9
    rdi = v11877;

    // 0x14214a7ef: add rdi, r10
    rdi = t441;

    // 0x14214a803: imul rdi, r11
    rdi = t442;

    // 0x14214a807: sub rax, rsi
    rax = v11846;

    // 0x14214a814: add r9, rax
    r9 = t443;

    // 0x14214a81c: sub rax, r9
    rax = v11931;

    // 0x14214a829: add r10, rax
    r10 = t444;

    // 0x14214a831: sub rax, r10
    rax = v11953;

    // 0x14214a834: add rax, r8
    rax = t445;

    // 0x14214a83b: add rdi, qword ptr [rbp - 0x90]
    rdi = t446;

    // 0x14214a842: add rdi, rcx
    rdi = t447;

    // 0x14214a845: add rdi, rdx
    rdi = t448;

    // 0x14214a848: add rdi, rsi
    rdi = v12011;

    // 0x14214a84b: add rdi, r9
    rdi = v12019;

    // 0x14214a84e: add rdi, r10
    rdi = v12027;

    // 0x14214a851: add rdi, rax
    rdi = v12035;

    // 0x14214a854: add rdi, qword ptr [rbp - 0xb8]
    rdi = t449;

    // 0x14214a865: add rax, rdi
    rax = t450;

    // 0x14214a868: mov r12, r13
    r12 = v10591;

    // 0x14214a872: pop rbp
    rbp = v6711;

    // 0x140494fe9: mov rsp, r12
    rsp = v12069;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10583;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10712;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10890;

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
    r9 = v11233;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6182;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11363;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v11444;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v11620;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11759;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12103;

    // 0x14014ff7b: mov rax, rcx
    rax = v12097;

    // 0x14014ff88: mov r10, rsi
    r10 = v12231;

    // 0x14014ff8b: imul r10, r8
    r10 = t451;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12239;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t452;

    // 0x14014ff96: mov rcx, r10
    rcx = v12239;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t453;

    // 0x14014ff9d: shr rbx, cl
    rbx = t454;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12153;

    // 0x14014ffa3: xor rbx, r10
    rbx = t455;

    // 0x14014ffa6: imul rbx, r8
    rbx = t456;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t457;

    // 0x14014ffad: shl rax, 0x30
    rax = t458;

    // 0x14014ffb1: or rax, r9
    rax = t459;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t460;

    // 0x14014ffc9: neg rcx
    rcx = t461;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t462;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t463;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t464;

    // 0x14014fff8: imul rdx, rbx
    rdx = t465;

    // 0x140150003: sub r9, rdx
    r9 = t466;

    // 0x140150006: mov rdx, rax
    rdx = v12295;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t467;
    *(uint8_t*)0x7fff001fee4e = t468;
    *(uint8_t*)0x7fff001fee4d = t469;
    *(uint8_t*)0x7fff001fee4c = t470;
    *(uint8_t*)0x7fff001fee4b = t471;
    *(uint8_t*)0x7fff001fee4a = t472;
    *(uint8_t*)0x7fff001fee49 = t473;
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
    *(uint8_t*)0x7fff001fee77 = t474;
    *(uint8_t*)0x7fff001fee76 = t475;
    *(uint8_t*)0x7fff001fee75 = t476;
    *(uint8_t*)0x7fff001fee74 = t477;
    *(uint8_t*)0x7fff001fee73 = t478;
    *(uint8_t*)0x7fff001fee72 = t479;
    *(uint8_t*)0x7fff001fee71 = t480;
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
    *(uint8_t*)0x7fff001fee97 = t481;
    *(uint8_t*)0x7fff001fee96 = t482;
    *(uint8_t*)0x7fff001fee95 = t483;
    *(uint8_t*)0x7fff001fee94 = t484;
    *(uint8_t*)0x7fff001fee93 = t485;
    *(uint8_t*)0x7fff001fee92 = t486;
    *(uint8_t*)0x7fff001fee91 = t487;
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
    *(uint8_t*)0x7fff001feecf = t488;
    *(uint8_t*)0x7fff001feece = t489;
    *(uint8_t*)0x7fff001feecd = t490;
    *(uint8_t*)0x7fff001feecc = t491;
    *(uint8_t*)0x7fff001feecb = t492;
    *(uint8_t*)0x7fff001feeca = t493;
    *(uint8_t*)0x7fff001feec9 = t494;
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
    *(uint8_t*)0x7fff001fee27 = t495;
    *(uint8_t*)0x7fff001fee26 = t496;
    *(uint8_t*)0x7fff001fee25 = t497;
    *(uint8_t*)0x7fff001fee24 = t498;
    *(uint8_t*)0x7fff001fee23 = t499;
    *(uint8_t*)0x7fff001fee22 = t500;
    *(uint8_t*)0x7fff001fee21 = t501;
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
    *(uint8_t*)0x7fff001fef2f = t502;
    *(uint8_t*)0x7fff001fef2e = t503;
    *(uint8_t*)0x7fff001fef2d = t504;
    *(uint8_t*)0x7fff001fef2c = t505;
    *(uint8_t*)0x7fff001fef2b = t506;
    *(uint8_t*)0x7fff001fef2a = t507;
    *(uint8_t*)0x7fff001fef29 = t508;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t509;
    *(uint8_t*)0x7fff001fef3e = t510;
    *(uint8_t*)0x7fff001fef3d = t511;
    *(uint8_t*)0x7fff001fef3c = t512;
    *(uint8_t*)0x7fff001fef3b = t513;
    *(uint8_t*)0x7fff001fef3a = t514;
    *(uint8_t*)0x7fff001fef39 = t515;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t516;
    *(uint8_t*)0x7fff001fef46 = t517;
    *(uint8_t*)0x7fff001fef45 = t518;
    *(uint8_t*)0x7fff001fef44 = t519;
    *(uint8_t*)0x7fff001fef43 = t520;
    *(uint8_t*)0x7fff001fef42 = t521;
    *(uint8_t*)0x7fff001fef41 = t522;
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
    *(uint8_t*)0x7fff001fef67 = t523;
    *(uint8_t*)0x7fff001fef66 = t524;
    *(uint8_t*)0x7fff001fef65 = t525;
    *(uint8_t*)0x7fff001fef64 = t526;
    *(uint8_t*)0x7fff001fef63 = t527;
    *(uint8_t*)0x7fff001fef62 = t528;
    *(uint8_t*)0x7fff001fef61 = t529;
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
    *(uint8_t*)0x7fff001fef97 = t530;
    *(uint8_t*)0x7fff001fef96 = t531;
    *(uint8_t*)0x7fff001fef95 = t532;
    *(uint8_t*)0x7fff001fef94 = t533;
    *(uint8_t*)0x7fff001fef93 = t534;
    *(uint8_t*)0x7fff001fef92 = t535;
    *(uint8_t*)0x7fff001fef91 = t536;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t537;
    *(uint8_t*)0x7fff001fef9e = t538;
    *(uint8_t*)0x7fff001fef9d = t539;
    *(uint8_t*)0x7fff001fef9c = t540;
    *(uint8_t*)0x7fff001fef9b = t541;
    *(uint8_t*)0x7fff001fef9a = t542;
    *(uint8_t*)0x7fff001fef99 = t543;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t544;
    *(uint8_t*)0x7fff001fefb6 = t545;
    *(uint8_t*)0x7fff001fefb5 = t546;
    *(uint8_t*)0x7fff001fefb4 = t547;
    *(uint8_t*)0x7fff001fefb3 = t548;
    *(uint8_t*)0x7fff001fefb2 = t549;
    *(uint8_t*)0x7fff001fefb1 = t550;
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

    // 0x14043eb1c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1420d1624: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1420d1635: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142a672ad: push rbp
    *(uint8_t*)0x7fff001fee37 = t523;
    *(uint8_t*)0x7fff001fee36 = t524;
    *(uint8_t*)0x7fff001fee35 = t525;
    *(uint8_t*)0x7fff001fee34 = t526;
    *(uint8_t*)0x7fff001fee33 = t527;
    *(uint8_t*)0x7fff001fee32 = t528;
    *(uint8_t*)0x7fff001fee31 = t529;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142a672c0: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x142a672e3: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x4083b742b4e8956f;

    // 0x142a672f6: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x4083b742b4e89570;

    // 0x142a672fc: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2847;

    // 0x142a67312: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2864;

    // 0x142a6733c: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x1e83b8cf254d776d;

    // 0x142a6734d: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x1e83b8cf254d776e;

    // 0x142a67365: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xdc6713663cb6c662;

    // 0x142a673ca: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2977;

    // 0x142a6740d: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v3073;

    // 0x142a67468: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4f00a770912c707e;

    // 0x142a674a2: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3332;

    // 0x142a674ec: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t551;
    *(uint8_t*)0x7fff001fee0e = t552;
    *(uint8_t*)0x7fff001fee0d = t553;
    *(uint8_t*)0x7fff001fee0c = t554;
    *(uint8_t*)0x7fff001fee0b = t555;
    *(uint8_t*)0x7fff001fee0a = t556;
    *(uint8_t*)0x7fff001fee09 = t557;
    *(uint64_t*)0x7fff001fee08 = v3288;

    // 0x142a6751c: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = t558;
    *(uint8_t*)0x7fff001fed7e = t559;
    *(uint8_t*)0x7fff001fed7d = t560;
    *(uint8_t*)0x7fff001fed7c = t561;
    *(uint8_t*)0x7fff001fed7b = t562;
    *(uint8_t*)0x7fff001fed7a = t563;
    *(uint8_t*)0x7fff001fed79 = t564;
    *(uint64_t*)0x7fff001fed78 = v3419;

    // 0x142a67586: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v2973;

    // 0x142a6758a: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3613;

    // 0x142a67592: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v3642;

    // 0x142a6759c: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v3657;

    // 0x142a675a3: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v3675;

    // 0x142a675ad: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v3688;

    // 0x142a675ea: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t565;
    *(uint8_t*)0x7fff001fed66 = t566;
    *(uint8_t*)0x7fff001fed65 = t567;
    *(uint8_t*)0x7fff001fed64 = t568;
    *(uint8_t*)0x7fff001fed63 = t569;
    *(uint8_t*)0x7fff001fed62 = t570;
    *(uint8_t*)0x7fff001fed61 = t571;
    *(uint64_t*)0x7fff001fed60 = v3745;

    // 0x142a675f5: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3760;

    // 0x142a675fe: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t572;
    *(uint8_t*)0x7fff001fed6e = t573;
    *(uint8_t*)0x7fff001fed6d = t574;
    *(uint8_t*)0x7fff001fed6c = t575;
    *(uint8_t*)0x7fff001fed6b = t576;
    *(uint8_t*)0x7fff001fed6a = t577;
    *(uint8_t*)0x7fff001fed69 = t578;
    *(uint64_t*)0x7fff001fed68 = v3773;

    // 0x142a67612: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3788;

    // 0x142a67621: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t579;
    *(uint8_t*)0x7fff001fed56 = t580;
    *(uint8_t*)0x7fff001fed55 = t581;
    *(uint8_t*)0x7fff001fed54 = t582;
    *(uint8_t*)0x7fff001fed53 = t583;
    *(uint8_t*)0x7fff001fed52 = t584;
    *(uint8_t*)0x7fff001fed51 = t585;
    *(uint64_t*)0x7fff001fed50 = v3801;

    // 0x142a67630: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t586;
    *(uint8_t*)0x7fff001fedae = t587;
    *(uint8_t*)0x7fff001fedad = t588;
    *(uint8_t*)0x7fff001fedac = t589;
    *(uint8_t*)0x7fff001fedab = t590;
    *(uint8_t*)0x7fff001fedaa = t591;
    *(uint8_t*)0x7fff001feda9 = t592;
    *(uint64_t*)0x7fff001feda8 = v3814;

    // 0x142a6763f: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t593;
    *(uint8_t*)0x7fff001fedbe = t594;
    *(uint8_t*)0x7fff001fedbd = t595;
    *(uint8_t*)0x7fff001fedbc = t596;
    *(uint8_t*)0x7fff001fedbb = t597;
    *(uint8_t*)0x7fff001fedba = t598;
    *(uint8_t*)0x7fff001fedb9 = t599;
    *(uint64_t*)0x7fff001fedb8 = v3827;

    // 0x142a6764b: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t600;
    *(uint8_t*)0x7fff001fed4e = t601;
    *(uint8_t*)0x7fff001fed4d = t602;
    *(uint8_t*)0x7fff001fed4c = t603;
    *(uint8_t*)0x7fff001fed4b = t604;
    *(uint8_t*)0x7fff001fed4a = t605;
    *(uint8_t*)0x7fff001fed49 = t606;
    *(uint64_t*)0x7fff001fed48 = v3840;

    // 0x142a6766e: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x142a676d2: cmp rsi, r8
    *(bytes<0>*)<sym> = 0xdc6713663cb6c661;

    // 0x142a676d9: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v3999;

    // 0x142a67719: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x142a677d0: cmp r14, rbx
    *(bytes<0>*)<sym> = v4141;

    // 0x142a677e1: movups xmmword ptr [rax + r9], xmm0
    *(uint128_t*)0x7fff001fed30 = 0x0;

    // 0x142a677e6: cmp r10, rbx
    *(bytes<0>*)<sym> = v4274;

    // 0x142a677ec: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v4354;

    // 0x142a6780d: cmp rsi, r15
    *(bytes<0>*)<sym> = v4292;

    // 0x142a67815: cmp rsi, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a67827: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v4468;

    // 0x142a67868: mov qword ptr [rax + rcx], rdx
    *(uint64_t*)0x7fff001fed30 = v4527;

    // 0x142a6798d: cmp r9, rax
    *(bytes<0>*)<sym> = t607;

    // 0x142a67998: and eax, edx
    *(bytes<0>*)<sym> = t608;

    // 0x142a67a87: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t609;
    *(uint8_t*)0x7fff001fed9e = t610;
    *(uint8_t*)0x7fff001fed9d = t611;
    *(uint8_t*)0x7fff001fed9c = t612;
    *(uint8_t*)0x7fff001fed9b = t613;
    *(uint8_t*)0x7fff001fed9a = t614;
    *(uint8_t*)0x7fff001fed99 = t615;
    *(uint64_t*)0x7fff001fed98 = v4897;

    // 0x142a67aac: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v5181;

    // 0x142a67abf: and ebx, r8d
    *(bytes<0>*)<sym> = t616;

    // 0x142a67ae7: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t617;
    *(uint8_t*)0x7fff001fed8e = t618;
    *(uint8_t*)0x7fff001fed8d = t619;
    *(uint8_t*)0x7fff001fed8c = t620;
    *(uint8_t*)0x7fff001fed8b = t621;
    *(uint8_t*)0x7fff001fed8a = t622;
    *(uint8_t*)0x7fff001fed89 = t623;
    *(uint64_t*)0x7fff001fed88 = v5286;

    // 0x142a67b84: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5469;

    // 0x142a67c38: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t624;
    *(uint8_t*)0x7fff001fee2e = t625;
    *(uint8_t*)0x7fff001fee2d = t626;
    *(uint8_t*)0x7fff001fee2c = t627;
    *(uint8_t*)0x7fff001fee2b = t628;
    *(uint8_t*)0x7fff001fee2a = t629;
    *(uint8_t*)0x7fff001fee29 = t630;
    *(uint64_t*)0x7fff001fee28 = v5689;

    // 0x142a67c7d: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t631;
    *(uint8_t*)0x7fff001fee06 = t632;
    *(uint8_t*)0x7fff001fee05 = t633;
    *(uint8_t*)0x7fff001fee04 = t634;
    *(uint8_t*)0x7fff001fee03 = t635;
    *(uint8_t*)0x7fff001fee02 = t636;
    *(uint8_t*)0x7fff001fee01 = t637;
    *(uint64_t*)0x7fff001fee00 = v5738;

    // 0x142a67c8b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t638;
    *(uint8_t*)0x7fff001fee0e = t639;
    *(uint8_t*)0x7fff001fee0d = t640;
    *(uint8_t*)0x7fff001fee0c = t641;
    *(uint8_t*)0x7fff001fee0b = t642;
    *(uint8_t*)0x7fff001fee0a = t643;
    *(uint8_t*)0x7fff001fee09 = t644;
    *(uint64_t*)0x7fff001fee08 = v5769;

    // 0x142a67d08: mov qword ptr [r14], rdx
    *(uint8_t*)0x7fff001fee47 = t645;
    *(uint8_t*)0x7fff001fee46 = t646;
    *(uint8_t*)0x7fff001fee45 = t647;
    *(uint8_t*)0x7fff001fee44 = t648;
    *(uint8_t*)0x7fff001fee43 = t649;
    *(uint8_t*)0x7fff001fee42 = t650;
    *(uint8_t*)0x7fff001fee41 = t651;
    *(uint64_t*)0x7fff001fee40 = v5942;

    // 0x142a67d0b: mov qword ptr [r14 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t652;
    *(uint8_t*)0x7fff001fee4e = t653;
    *(uint8_t*)0x7fff001fee4d = t654;
    *(uint8_t*)0x7fff001fee4c = t655;
    *(uint8_t*)0x7fff001fee4b = t656;
    *(uint8_t*)0x7fff001fee4a = t657;
    *(uint8_t*)0x7fff001fee49 = t658;
    *(uint64_t*)0x7fff001fee48 = v5932;

    // 0x142a67d0f: mov qword ptr [r14 + 0x50], r15
    *(uint8_t*)0x7fff001fee97 = t659;
    *(uint8_t*)0x7fff001fee96 = t660;
    *(uint8_t*)0x7fff001fee95 = t661;
    *(uint8_t*)0x7fff001fee94 = t662;
    *(uint8_t*)0x7fff001fee93 = t663;
    *(uint8_t*)0x7fff001fee92 = t664;
    *(uint8_t*)0x7fff001fee91 = t665;
    *(uint64_t*)0x7fff001fee90 = v5320;

    // 0x142a67d1a: mov qword ptr [r14 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t666;
    *(uint8_t*)0x7fff001fef2e = t667;
    *(uint8_t*)0x7fff001fef2d = t668;
    *(uint8_t*)0x7fff001fef2c = t669;
    *(uint8_t*)0x7fff001fef2b = t670;
    *(uint8_t*)0x7fff001fef2a = t671;
    *(uint8_t*)0x7fff001fef29 = t672;
    *(uint64_t*)0x7fff001fef28 = v5977;

    // 0x142a67daf: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t673;
    *(uint8_t*)0x7fff001fee1e = t674;
    *(uint8_t*)0x7fff001fee1d = t675;
    *(uint8_t*)0x7fff001fee1c = t676;
    *(uint8_t*)0x7fff001fee1b = t677;
    *(uint8_t*)0x7fff001fee1a = t678;
    *(uint8_t*)0x7fff001fee19 = t679;
    *(uint64_t*)0x7fff001fee18 = v6122;

    // 0x142a67dbd: movzx r11d, sil
    *(bytes<0>*)<sym> = t680;
    *(bytes<0>*)<sym> = t681;

    // 0x142a67ddc: mov qword ptr [r14 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t682;
    *(uint8_t*)0x7fff001fef36 = t683;
    *(uint8_t*)0x7fff001fef35 = t684;
    *(uint8_t*)0x7fff001fef34 = t685;
    *(uint8_t*)0x7fff001fef33 = t686;
    *(uint8_t*)0x7fff001fef32 = t687;
    *(uint8_t*)0x7fff001fef31 = t688;
    *(uint64_t*)0x7fff001fef30 = v6182;

    // 0x142a67e10: mov qword ptr [r14 + 0x100], r12
    *(uint8_t*)0x7fff001fef47 = t689;
    *(uint8_t*)0x7fff001fef46 = t690;
    *(uint8_t*)0x7fff001fef45 = t691;
    *(uint8_t*)0x7fff001fef44 = t692;
    *(uint8_t*)0x7fff001fef43 = t693;
    *(uint8_t*)0x7fff001fef42 = t694;
    *(uint8_t*)0x7fff001fef41 = t695;
    *(uint64_t*)0x7fff001fef40 = v6221;

    // 0x142a67e3a: mov qword ptr [r14 + 0x120], r12
    *(uint8_t*)0x7fff001fef67 = t696;
    *(uint8_t*)0x7fff001fef66 = t697;
    *(uint8_t*)0x7fff001fef65 = t698;
    *(uint8_t*)0x7fff001fef64 = t699;
    *(uint8_t*)0x7fff001fef63 = t700;
    *(uint8_t*)0x7fff001fef62 = t701;
    *(uint8_t*)0x7fff001fef61 = t702;
    *(uint64_t*)0x7fff001fef60 = v6252;

    // 0x142a67eb5: mov qword ptr [r14 + 0x158], r15
    *(uint8_t*)0x7fff001fef9f = t703;
    *(uint8_t*)0x7fff001fef9e = t704;
    *(uint8_t*)0x7fff001fef9d = t705;
    *(uint8_t*)0x7fff001fef9c = t706;
    *(uint8_t*)0x7fff001fef9b = t707;
    *(uint8_t*)0x7fff001fef9a = t708;
    *(uint8_t*)0x7fff001fef99 = t709;
    *(uint64_t*)0x7fff001fef98 = v6407;

    // 0x142a67edb: mov qword ptr [r14 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t710;
    *(uint8_t*)0x7fff001fefb6 = t711;
    *(uint8_t*)0x7fff001fefb5 = t712;
    *(uint8_t*)0x7fff001fefb4 = t713;
    *(uint8_t*)0x7fff001fefb3 = t714;
    *(uint8_t*)0x7fff001fefb2 = t715;
    *(uint8_t*)0x7fff001fefb1 = t716;
    *(uint64_t*)0x7fff001fefb0 = v6456;

    // 0x142a67f11: mov qword ptr [r14 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6519;

    // 0x142a67f25: mov qword ptr [r14 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6540;

    // 0x142149735: push rbp
    *(uint8_t*)0x7fff001fee37 = t717;
    *(uint8_t*)0x7fff001fee36 = t718;
    *(uint8_t*)0x7fff001fee35 = t719;
    *(uint8_t*)0x7fff001fee34 = t720;
    *(uint8_t*)0x7fff001fee33 = t721;
    *(uint8_t*)0x7fff001fee32 = t722;
    *(uint8_t*)0x7fff001fee31 = t723;
    *(uint64_t*)0x7fff001fee30 = v6711;

    // 0x142149744: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t724;
    *(uint8_t*)0x7fff001fed8e = t725;
    *(uint8_t*)0x7fff001fed8d = t726;
    *(uint8_t*)0x7fff001fed8c = t727;
    *(uint8_t*)0x7fff001fed8b = t728;
    *(uint8_t*)0x7fff001fed8a = t729;
    *(uint8_t*)0x7fff001fed89 = t730;
    *(uint64_t*)0x7fff001fed88 = v6738;

    // 0x142149750: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t731;
    *(uint8_t*)0x7fff001fedde = t732;
    *(uint8_t*)0x7fff001feddd = t733;
    *(uint8_t*)0x7fff001feddc = t734;
    *(uint8_t*)0x7fff001feddb = t735;
    *(uint8_t*)0x7fff001fedda = t736;
    *(uint8_t*)0x7fff001fedd9 = t737;
    *(uint64_t*)0x7fff001fedd8 = v6751;

    // 0x142149759: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t738;
    *(uint8_t*)0x7fff001fedd6 = t739;
    *(uint8_t*)0x7fff001fedd5 = t740;
    *(uint8_t*)0x7fff001fedd4 = t741;
    *(uint8_t*)0x7fff001fedd3 = t742;
    *(uint8_t*)0x7fff001fedd2 = t743;
    *(uint8_t*)0x7fff001fedd1 = t744;
    *(uint64_t*)0x7fff001fedd0 = v6764;

    // 0x1421497a1: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xa0a6edff6d355a4b;

    // 0x1421497a4: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1421497b5: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xa0a6edff6d355a4c;

    // 0x1421497c9: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x1d4a3a472c9831a;

    // 0x1421497d0: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v6870;

    // 0x1421497de: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x1d4a3a472c98319;

    // 0x1421497e7: mov byte ptr [rbp - 6], cl
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x1421497f9: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t745;
    *(uint8_t*)0x7fff001fedae = t746;
    *(uint8_t*)0x7fff001fedad = t747;
    *(uint8_t*)0x7fff001fedac = t748;
    *(uint8_t*)0x7fff001fedab = t749;
    *(uint8_t*)0x7fff001fedaa = t750;
    *(uint8_t*)0x7fff001feda9 = t751;
    *(uint64_t*)0x7fff001feda8 = v6914;

    // 0x142149811: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t752;
    *(uint8_t*)0x7fff001fee06 = t753;
    *(uint8_t*)0x7fff001fee05 = t754;
    *(uint8_t*)0x7fff001fee04 = t755;
    *(uint8_t*)0x7fff001fee03 = t756;
    *(uint8_t*)0x7fff001fee02 = t757;
    *(uint8_t*)0x7fff001fee01 = t758;
    *(uint64_t*)0x7fff001fee00 = v6945;

    // 0x142149825: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t759;
    *(uint8_t*)0x7fff001fed56 = t760;
    *(uint8_t*)0x7fff001fed55 = t761;
    *(uint8_t*)0x7fff001fed54 = t762;
    *(uint8_t*)0x7fff001fed53 = t763;
    *(uint8_t*)0x7fff001fed52 = t764;
    *(uint8_t*)0x7fff001fed51 = t765;
    *(uint64_t*)0x7fff001fed50 = v6960;

    // 0x142149834: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t766;
    *(uint8_t*)0x7fff001fee0e = t767;
    *(uint8_t*)0x7fff001fee0d = t768;
    *(uint8_t*)0x7fff001fee0c = t769;
    *(uint8_t*)0x7fff001fee0b = t770;
    *(uint8_t*)0x7fff001fee0a = t771;
    *(uint8_t*)0x7fff001fee09 = t772;
    *(uint64_t*)0x7fff001fee08 = v6973;

    // 0x142149840: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t773;
    *(uint8_t*)0x7fff001fed96 = t774;
    *(uint8_t*)0x7fff001fed95 = t775;
    *(uint8_t*)0x7fff001fed94 = t776;
    *(uint8_t*)0x7fff001fed93 = t777;
    *(uint8_t*)0x7fff001fed92 = t778;
    *(uint8_t*)0x7fff001fed91 = t779;
    *(uint64_t*)0x7fff001fed90 = v6986;

    // 0x14214984f: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t780;
    *(uint8_t*)0x7fff001fed4e = t781;
    *(uint8_t*)0x7fff001fed4d = t782;
    *(uint8_t*)0x7fff001fed4c = t783;
    *(uint8_t*)0x7fff001fed4b = t784;
    *(uint8_t*)0x7fff001fed4a = t785;
    *(uint8_t*)0x7fff001fed49 = t786;
    *(uint64_t*)0x7fff001fed48 = v6999;

    // 0x14214985e: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t787;
    *(uint8_t*)0x7fff001fed5e = t788;
    *(uint8_t*)0x7fff001fed5d = t789;
    *(uint8_t*)0x7fff001fed5c = t790;
    *(uint8_t*)0x7fff001fed5b = t791;
    *(uint8_t*)0x7fff001fed5a = t792;
    *(uint8_t*)0x7fff001fed59 = t793;
    *(uint64_t*)0x7fff001fed58 = v7012;

    // 0x14214986d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t794;
    *(uint8_t*)0x7fff001fedce = t795;
    *(uint8_t*)0x7fff001fedcd = t796;
    *(uint8_t*)0x7fff001fedcc = t797;
    *(uint8_t*)0x7fff001fedcb = t798;
    *(uint8_t*)0x7fff001fedca = t799;
    *(uint8_t*)0x7fff001fedc9 = t800;
    *(uint64_t*)0x7fff001fedc8 = v7025;

    // 0x142149879: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v7038;

    // 0x142149888: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7051;

    // 0x142149897: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t801;
    *(uint8_t*)0x7fff001fed26 = t802;
    *(uint8_t*)0x7fff001fed25 = t803;
    *(uint8_t*)0x7fff001fed24 = t804;
    *(uint8_t*)0x7fff001fed23 = t805;
    *(uint8_t*)0x7fff001fed22 = t806;
    *(uint8_t*)0x7fff001fed21 = t807;
    *(uint64_t*)0x7fff001fed20 = v7064;

    // 0x1421498ac: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7079;

    // 0x1421498b6: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v6927;

    // 0x1421498fb: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0xda;
    *(uint8_t*)0x7fff001fed46 = 0xa3;
    *(uint8_t*)0x7fff001fed45 = 0xe4;
    *(uint8_t*)0x7fff001fed44 = 0x46;
    *(uint8_t*)0x7fff001fed43 = 0x3f;
    *(uint8_t*)0x7fff001fed42 = 0xe0;
    *(uint8_t*)0x7fff001fed41 = 0xc3;
    *(uint64_t*)0x7fff001fed40 = v7157;

    // 0x14214990b: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0xff;
    *(uint8_t*)0x7fff001fed3e = 0xff;
    *(uint8_t*)0x7fff001fed3d = 0xff;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0xff;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xff;
    *(uint64_t*)0x7fff001fed38 = v7178;

    // 0x14214998a: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x9c;
    *(uint8_t*)0x7fff001fed66 = 0x5b;
    *(uint8_t*)0x7fff001fed65 = 0xe4;
    *(uint8_t*)0x7fff001fed64 = 0x39;
    *(uint8_t*)0x7fff001fed63 = 0xbf;
    *(uint8_t*)0x7fff001fed62 = 0xdd;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v7317;

    // 0x142149991: mov eax, ebx
    *(bytes<0>*)<sym> = t808;

    // 0x142149993: shr eax, 0x1f
    *(bytes<0>*)<sym> = t809;

    // 0x142149a0d: mov qword ptr [rdx + r11], rsi
    *(uint64_t*)0x7fff001fed10 = v7467;

    // 0x142149a59: mov dword ptr [rdx + r11], eax
    *(uint32_t*)0x7fff001fed10 = 0xc01b266c;

    // 0x142149a73: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v7295;

    // 0x142149a9a: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t810;
    *(uint8_t*)0x7fff001fee26 = t811;
    *(uint8_t*)0x7fff001fee25 = t812;
    *(uint8_t*)0x7fff001fee24 = t813;
    *(uint8_t*)0x7fff001fee23 = t814;
    *(uint8_t*)0x7fff001fee22 = t815;
    *(uint8_t*)0x7fff001fee21 = t816;
    *(uint64_t*)0x7fff001fee20 = v7351;

    // 0x142149ae9: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v7725;

    // 0x142149aed: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v6958;

    // 0x142149afa: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v7756;

    // 0x142149b01: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v6701;

    // 0x142149b15: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v7796;

    // 0x142149b19: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6851;

    // 0x142149b28: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v7834;

    // 0x142149b4e: cmp rdx, rcx
    *(bytes<0>*)<sym> = v7877;

    // 0x142149c5d: mov byte ptr [rbp - 5], dl
    *(uint8_t*)0x7fff001fee2b = 0xb6;

    // 0x142149c74: mov qword ptr [r14 + rdi], rax
    *(uint8_t*)0x7fff001fed17 = t817;
    *(uint8_t*)0x7fff001fed16 = t818;
    *(uint8_t*)0x7fff001fed15 = t819;
    *(uint8_t*)0x7fff001fed14 = t820;
    *(uint8_t*)0x7fff001fed13 = t821;
    *(uint8_t*)0x7fff001fed12 = t822;
    *(uint8_t*)0x7fff001fed11 = t823;
    *(uint64_t*)0x7fff001fed10 = v8243;

    // 0x142149c78: movdqu xmmword ptr [r10 + rdi], xmm0
    *(uint8_t*)0x7fff001fed1f = 0xff;
    *(uint8_t*)0x7fff001fed1e = 0xff;
    *(uint8_t*)0x7fff001fed1d = 0xff;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0xff;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xff;
    *(uint8_t*)0x7fff001fed18 = 0xff;
    *(uint8_t*)0x7fff001fed17 = 0xda;
    *(uint8_t*)0x7fff001fed16 = 0xa3;
    *(uint8_t*)0x7fff001fed15 = 0xe4;
    *(uint8_t*)0x7fff001fed14 = 0x46;
    *(uint8_t*)0x7fff001fed13 = 0x3f;
    *(uint8_t*)0x7fff001fed12 = 0xe0;
    *(uint8_t*)0x7fff001fed11 = 0xc3;
    *(uint128_t*)0x7fff001fed10 = 0xffffffffffffffffdaa3e4463fe0c3a4;

    // 0x142149d0c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8436;

    // 0x142149e5b: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8609;

    // 0x142149fb8: cmp rbx, rcx
    *(bytes<0>*)<sym> = t824;

    // 0x142149ff5: mov qword ptr [rcx + r8], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8921;

    // 0x142149ff9: and r14d, edi
    *(bytes<0>*)<sym> = t825;

    // 0x142149ffc: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t826;
    *(uint8_t*)0x7fff001fedee = t827;
    *(uint8_t*)0x7fff001feded = t828;
    *(uint8_t*)0x7fff001fedec = t829;
    *(uint8_t*)0x7fff001fedeb = t830;
    *(uint8_t*)0x7fff001fedea = t831;
    *(uint8_t*)0x7fff001fede9 = t832;
    *(uint64_t*)0x7fff001fede8 = v9291;

    // 0x14214a0c8: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x81;
    *(uint8_t*)0x7fff001fedc6 = 0xc1;
    *(uint8_t*)0x7fff001fedc5 = 0x44;
    *(uint8_t*)0x7fff001fedc4 = 0x38;
    *(uint8_t*)0x7fff001fedc3 = 0x75;
    *(uint8_t*)0x7fff001fedc2 = 0x9e;
    *(uint8_t*)0x7fff001fedc1 = 0x2a;
    *(uint64_t*)0x7fff001fedc0 = v7586;

    // 0x14214a0d2: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9549;

    // 0x14214a120: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t833;
    *(uint8_t*)0x7fff001fed76 = t834;
    *(uint8_t*)0x7fff001fed75 = t835;
    *(uint8_t*)0x7fff001fed74 = t836;
    *(uint8_t*)0x7fff001fed73 = t837;
    *(uint8_t*)0x7fff001fed72 = t838;
    *(uint8_t*)0x7fff001fed71 = t839;
    *(uint64_t*)0x7fff001fed70 = v9648;

    // 0x14214a140: and r8d, ecx
    *(bytes<0>*)<sym> = t840;

    // 0x14214a143: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t841;
    *(uint8_t*)0x7fff001fee06 = t842;
    *(uint8_t*)0x7fff001fee05 = t843;
    *(uint8_t*)0x7fff001fee04 = t844;
    *(uint8_t*)0x7fff001fee03 = t845;
    *(uint8_t*)0x7fff001fee02 = t846;
    *(uint8_t*)0x7fff001fee01 = t847;
    *(uint64_t*)0x7fff001fee00 = v9697;

    // 0x14214a1b1: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9838;

    // 0x14214a1e3: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9888;

    // 0x14214a1fb: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x14214a23e: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14214a285: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x8f0213a6faabba5f;

    // 0x14214a292: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14214a2e6: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10092;

    // 0x14214a321: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10281;

    // 0x14214a32b: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t848;
    *(uint8_t*)0x7fff001fed7e = t849;
    *(uint8_t*)0x7fff001fed7d = t850;
    *(uint8_t*)0x7fff001fed7c = t851;
    *(uint8_t*)0x7fff001fed7b = t852;
    *(uint8_t*)0x7fff001fed7a = t853;
    *(uint8_t*)0x7fff001fed79 = t854;
    *(uint64_t*)0x7fff001fed78 = v10300;

    // 0x14214a3b7: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t855;
    *(uint8_t*)0x7fff001fed86 = t856;
    *(uint8_t*)0x7fff001fed85 = t857;
    *(uint8_t*)0x7fff001fed84 = t858;
    *(uint8_t*)0x7fff001fed83 = t845;
    *(uint8_t*)0x7fff001fed82 = t846;
    *(uint8_t*)0x7fff001fed81 = t847;
    *(uint64_t*)0x7fff001fed80 = v10491;

    // 0x14214a3e3: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10559;

    // 0x14214a3f1: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fee47 = t859;
    *(uint8_t*)0x7fff001fee46 = t860;
    *(uint8_t*)0x7fff001fee45 = t861;
    *(uint8_t*)0x7fff001fee44 = t862;
    *(uint8_t*)0x7fff001fee43 = t863;
    *(uint8_t*)0x7fff001fee42 = t864;
    *(uint8_t*)0x7fff001fee41 = t865;
    *(uint64_t*)0x7fff001fee40 = v10308;

    // 0x14214a3f5: mov qword ptr [r13 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t866;
    *(uint8_t*)0x7fff001fee4e = t867;
    *(uint8_t*)0x7fff001fee4d = t868;
    *(uint8_t*)0x7fff001fee4c = t869;
    *(uint8_t*)0x7fff001fee4b = t870;
    *(uint8_t*)0x7fff001fee4a = t871;
    *(uint8_t*)0x7fff001fee49 = t872;
    *(uint64_t*)0x7fff001fee48 = v10583;

    // 0x14214a3fc: mov edx, eax
    *(bytes<0>*)<sym> = t873;

    // 0x14214a401: mov esi, eax
    *(bytes<0>*)<sym> = t874;

    // 0x14214a42b: mov dword ptr [rbp - 0x60], edx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0xb7;

    // 0x14214a42e: and r15d, edx
    *(bytes<0>*)<sym> = t875;

    // 0x14214a431: and r15d, 1
    *(bytes<0>*)<sym> = t876;

    // 0x14214a43f: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t877;
    *(uint8_t*)0x7fff001fee76 = t878;
    *(uint8_t*)0x7fff001fee75 = t879;
    *(uint8_t*)0x7fff001fee74 = t880;
    *(uint8_t*)0x7fff001fee73 = t881;
    *(uint8_t*)0x7fff001fee72 = t882;
    *(uint8_t*)0x7fff001fee71 = t883;
    *(uint64_t*)0x7fff001fee70 = v10712;

    // 0x14214a4f5: or ecx, eax
    *(bytes<0>*)<sym> = t884;

    // 0x14214a4f7: cmp r12, rdx
    *(bytes<0>*)<sym> = t885;

    // 0x14214a4fa: adc r8d, eax
    *(bytes<0>*)<sym> = t886;

    // 0x14214a500: cmp r12, rdi
    *(bytes<0>*)<sym> = v10934;

    // 0x14214a503: sbb r8d, ecx
    *(bytes<0>*)<sym> = t887;

    // 0x14214a55f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14214a56b: cmp r12, r9
    *(bytes<0>*)<sym> = v11090;

    // 0x14214a571: mov qword ptr [r13 + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t888;
    *(uint8_t*)0x7fff001fee96 = t889;
    *(uint8_t*)0x7fff001fee95 = t890;
    *(uint8_t*)0x7fff001fee94 = t891;
    *(uint8_t*)0x7fff001fee93 = t892;
    *(uint8_t*)0x7fff001fee92 = t893;
    *(uint8_t*)0x7fff001fee91 = t894;
    *(uint64_t*)0x7fff001fee90 = v10890;

    // 0x14214a5a4: mov qword ptr [r13 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t895;
    *(uint8_t*)0x7fff001fef2e = t896;
    *(uint8_t*)0x7fff001fef2d = t897;
    *(uint8_t*)0x7fff001fef2c = t898;
    *(uint8_t*)0x7fff001fef2b = t899;
    *(uint8_t*)0x7fff001fef2a = t900;
    *(uint8_t*)0x7fff001fef29 = t901;
    *(uint64_t*)0x7fff001fef28 = v11233;

    // 0x14214a61d: mov qword ptr [r13 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t902;
    *(uint8_t*)0x7fff001fef46 = t903;
    *(uint8_t*)0x7fff001fef45 = t904;
    *(uint8_t*)0x7fff001fef44 = t905;
    *(uint8_t*)0x7fff001fef43 = t906;
    *(uint8_t*)0x7fff001fef42 = t907;
    *(uint8_t*)0x7fff001fef41 = t908;
    *(uint64_t*)0x7fff001fef40 = v11363;

    // 0x14214a65e: mov qword ptr [r13 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t909;
    *(uint8_t*)0x7fff001fef66 = t910;
    *(uint8_t*)0x7fff001fef65 = t911;
    *(uint8_t*)0x7fff001fef64 = t912;
    *(uint8_t*)0x7fff001fef63 = t913;
    *(uint8_t*)0x7fff001fef62 = t914;
    *(uint8_t*)0x7fff001fef61 = t915;
    *(uint64_t*)0x7fff001fef60 = v11444;

    // 0x14214a6e1: mov qword ptr [r13 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t916;
    *(uint8_t*)0x7fff001fef9e = t917;
    *(uint8_t*)0x7fff001fef9d = t918;
    *(uint8_t*)0x7fff001fef9c = t919;
    *(uint8_t*)0x7fff001fef9b = t920;
    *(uint8_t*)0x7fff001fef9a = t921;
    *(uint8_t*)0x7fff001fef99 = t922;
    *(uint64_t*)0x7fff001fef98 = v11620;

    // 0x14214a72a: mov qword ptr [r13 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v11705;

    // 0x14214a731: mov qword ptr [r13 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v11713;

    // 0x14214a74d: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t923;
    *(uint8_t*)0x7fff001fefb6 = t924;
    *(uint8_t*)0x7fff001fefb5 = t925;
    *(uint8_t*)0x7fff001fefb4 = t926;
    *(uint8_t*)0x7fff001fefb3 = t927;
    *(uint8_t*)0x7fff001fefb2 = t928;
    *(uint8_t*)0x7fff001fefb1 = t929;
    *(uint64_t*)0x7fff001fefb0 = v11759;

    // 0x14214a7de: mov qword ptr [r13 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t930;
    *(uint8_t*)0x7fff001fefde = t931;
    *(uint8_t*)0x7fff001fefdd = t932;
    *(uint8_t*)0x7fff001fefdc = t933;
    *(uint8_t*)0x7fff001fefdb = t934;
    *(uint8_t*)0x7fff001fefda = t935;
    *(uint8_t*)0x7fff001fefd9 = t936;
    *(uint64_t*)0x7fff001fefd8 = v11885;

    // 0x14214a7f2: mov qword ptr [r13 + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = t937;
    *(uint8_t*)0x7fff001fefe6 = t938;
    *(uint8_t*)0x7fff001fefe5 = t939;
    *(uint8_t*)0x7fff001fefe4 = t940;
    *(uint8_t*)0x7fff001fefe3 = t941;
    *(uint8_t*)0x7fff001fefe2 = t942;
    *(uint8_t*)0x7fff001fefe1 = t943;
    *(uint64_t*)0x7fff001fefe0 = v11906;

    // 0x140494fec: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x4f;
    *(uint64_t*)0x7fff001fee38 = 0x140494ff1;

    // 0x140494ff9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x4f;
    *(uint64_t*)0x7fff001feff8 = 0x140494ffd;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t944;
    *(uint8_t*)0x7fff001feff6 = t945;
    *(uint8_t*)0x7fff001feff5 = t946;
    *(uint8_t*)0x7fff001feff4 = t947;
    *(uint8_t*)0x7fff001feff3 = t948;
    *(uint8_t*)0x7fff001feff2 = t949;
    *(uint8_t*)0x7fff001feff1 = t950;
    *(uint64_t*)0x7fff001feff0 = v12109;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t951;
    *(uint8_t*)0x7fff001fefee = t952;
    *(uint8_t*)0x7fff001fefed = t953;
    *(uint8_t*)0x7fff001fefec = t954;
    *(uint8_t*)0x7fff001fefeb = t955;
    *(uint8_t*)0x7fff001fefea = t956;
    *(uint8_t*)0x7fff001fefe9 = t957;
    *(uint64_t*)0x7fff001fefe8 = v12117;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t958;
    *(uint8_t*)0x7fff001fefe6 = t959;
    *(uint8_t*)0x7fff001fefe5 = t960;
    *(uint8_t*)0x7fff001fefe4 = t961;
    *(uint8_t*)0x7fff001fefe3 = t962;
    *(uint8_t*)0x7fff001fefe2 = t963;
    *(uint8_t*)0x7fff001fefe1 = t964;
    *(uint64_t*)0x7fff001fefe0 = v12149;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t965;
    *(uint8_t*)0x7fff001fefde = t966;
    *(uint8_t*)0x7fff001fefdd = t967;
    *(uint8_t*)0x7fff001fefdc = t968;
    *(uint8_t*)0x7fff001fefdb = t969;
    *(uint8_t*)0x7fff001fefda = t970;
    *(uint8_t*)0x7fff001fefd9 = t971;
    *(uint64_t*)0x7fff001fefd8 = v12147;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t972;
    *(uint8_t*)0x0 = t972;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t973;
    *(uint8_t*)0x0 = t973;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t974;
    *(uint8_t*)0x0 = t974;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t975;
    *(uint8_t*)0x0 = t975;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t976;
    *(uint8_t*)0x0 = t976;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t977;
    *(uint8_t*)0x0 = t977;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t978;
    *(uint8_t*)0x0 = t978;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t979;
    *(uint8_t*)0x0 = t979;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t980;
    *(uint8_t*)0x0 = t980;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t981;
    *(uint8_t*)0x0 = t981;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t982;
    *(uint8_t*)0x0 = t982;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t983;
    *(uint8_t*)0x0 = t983;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t984;
    *(uint8_t*)0x0 = t984;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t985;
    *(uint8_t*)0x0 = t985;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t986;
    *(uint8_t*)0x0 = t986;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t987;
    *(uint8_t*)0x0 = t987;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t988;
    *(uint8_t*)0x0 = t988;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t989;
    *(uint8_t*)0x0 = t989;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t990;
    *(uint8_t*)0x0 = t990;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t991;
    *(uint8_t*)0x0 = t991;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t992;
    *(uint8_t*)0x0 = t992;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t993;
    *(uint8_t*)0x0 = t993;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t994;
    *(uint8_t*)0x0 = t994;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t995;
    *(uint8_t*)0x0 = t995;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t996;
    *(uint8_t*)0x0 = t996;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t997;
    *(uint8_t*)0x0 = t997;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t998;
    *(uint8_t*)0x0 = t998;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t999;
    *(uint8_t*)0x0 = t999;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1000;
    *(uint8_t*)0x0 = t1000;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1001;
    *(uint8_t*)0x0 = t1001;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1002;
    *(uint8_t*)0x0 = t1002;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1003;
    *(uint8_t*)0x0 = t1003;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1004;
    *(uint8_t*)0x0 = t1004;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1005;
    *(uint8_t*)0x0 = t1005;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1006;
    *(uint8_t*)0x0 = t1006;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1007;
    *(uint8_t*)0x0 = t1007;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1008;
    *(uint8_t*)0x0 = t1008;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1009;
    *(uint8_t*)0x0 = t1009;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1010;
    *(uint8_t*)0x0 = t1010;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1011;
    *(uint8_t*)0x0 = t1011;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1012;
    *(uint8_t*)0x0 = t1012;
```
