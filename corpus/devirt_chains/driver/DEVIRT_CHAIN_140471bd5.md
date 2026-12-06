# Devirtualized pseudocode — chain driver_140471bd5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140471bd5` |
| seed | `0xa965e3653faba50f` |
| insns_emulated | `3942` |
| expected_insns | `1273` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x22c6bbec4efc3a1d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1172 |
| raw mem_writes | 6822 |
| stmts after lifting | 2864 |
| constant-only writes before fold | 1341 |
| constant-only writes after fold  | 1341 |
| byte-stores coalesced | 154 |
| stmts killed by DCE | 729 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x22c6bbec4efc25bf
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x22c6bbec4efc3a1f
```

## CSE common sub-expressions

```
    t1 = (v3859 ^ v3857)
    t2 = (v3863 * v3857)
    t3 = (v3874 >> 0x3c)
    t4 = (v3883 >> 0x20)
    t5 = (v3885 >> (zext<64>(extract<7:0>(v3876)) & 0x3f))
    t6 = (v3892 ^ v3870)
    t7 = (v3908 ^ v3906)
    t8 = (v3912 * v3906)
    t9 = (v3923 >> 0x3c)
   t10 = (v3932 >> 0x20)
   t11 = (v3934 >> (zext<64>(extract<7:0>(v3925)) & 0x3f))
   t12 = (v3899 * v3857)
   t13 = (v3941 ^ v3919)
   t14 = (v3952 * v3906)
   t15 = (v3948 ^ v3959)
   t16 = (v3970 ^ v3963)
   t17 = concat(0x0, ((v3984 == 0) ? 0x1 : 0x0))
   t18 = (v4001 ^ v3999)
   t19 = (v4014 * v3999)
   t20 = (v4025 >> 0x3c)
   t21 = (v4034 >> 0x20)
   t22 = (v4036 >> (zext<64>(extract<7:0>(v4027)) & 0x3f))
   t23 = (v4043 ^ v4021)
   t24 = (v4050 * v3999)
   t25 = (v4057 ^ v3959)
   t26 = (v4079 ^ v4061)
   t27 = concat(0x0, ((v4093 == 0) ? 0x1 : 0x0))
   t28 = (v4110 ^ v4108)
   t29 = (v4112 * v4108)
   t30 = (v4123 >> 0x3c)
   t31 = (v4132 >> 0x20)
   t32 = (v4134 >> (zext<64>(extract<7:0>(v4125)) & 0x3f))
   t33 = (v4141 ^ v4119)
   t34 = (v4148 * v4108)
   t35 = (v4155 ^ v3959)
   t36 = concat(0x0, ((v4188 == 1) ? 0x1 : 0x0))
   t37 = concat(0x0, ((v4188 == 0) ? 0x1 : 0x0))
   t38 = (v4565 * v4550)
   t39 = (v4573 ^ v4571)
   t40 = (v4575 * v4571)
   t41 = (v4586 >> 0x3c)
   t42 = (v4595 >> 0x20)
   t43 = (v4597 >> (zext<64>(extract<7:0>(v4588)) & 0x3f))
   t44 = (v4613 ^ v4611)
   t45 = (v4615 * v4611)
   t46 = (v4626 >> 0x3c)
   t47 = (v4635 >> 0x20)
   t48 = (v4637 >> (zext<64>(extract<7:0>(v4628)) & 0x3f))
   t49 = (v4604 ^ v4582)
   t50 = (v4651 * v4571)
   t51 = (v4644 ^ v4622)
   t52 = (v4662 * v4611)
   t53 = (v4669 ^ v4658)
   t54 = (v4680 ^ v4673)
   t55 = (v4691 ^ v4689)
   t56 = (v4693 * v4689)
   t57 = (v4704 >> 0x3c)
   t58 = (v4713 >> 0x20)
   t59 = (v4715 >> (zext<64>(extract<7:0>(v4706)) & 0x3f))
   t60 = (v4722 ^ v4700)
   t61 = (v4729 * v4689)
   t62 = (v4736 ^ v4658)
   t63 = (v4760 ^ v4740)
   t64 = (v4762 | v4682)
   t65 = concat(extract<63:8>(v4682), ((v4785 == 1) ? 0x1 : 0x0))
   t66 = (v4791 ^ v4789)
   t67 = (v4793 * v4789)
   t68 = (v4804 >> 0x3c)
   t69 = (v4813 >> 0x20)
   t70 = (v4815 >> (zext<64>(extract<7:0>(v4806)) & 0x3f))
   t71 = (v4822 ^ v4800)
   t72 = (v4829 * v4789)
   t73 = concat(extract<63:8>(v4682), 0x0)
   t74 = (v4836 ^ v4747)
   t75 = concat(0x0, ((v4862 == 1) ? 0x1 : 0x0))
   t76 = (v4203 | v4106)
   t77 = (v4995 | v4888)
   t78 = (v5009 * v5002)
   t79 = (v5015 + v5011)
   t80 = (v5027 - v5029)
   t81 = (v5060 ^ v5058)
   t82 = (v5062 * v5058)
   t83 = (v5073 >> 0x3c)
   t84 = (v5082 >> 0x20)
   t85 = (v5084 >> (zext<64>(extract<7:0>(v5075)) & 0x3f))
   t86 = (v5100 ^ v5098)
   t87 = (v5102 * v5098)
   t88 = (v5113 >> 0x3c)
   t89 = (v5122 >> 0x20)
   t90 = (v5124 >> (zext<64>(extract<7:0>(v5115)) & 0x3f))
   t91 = (v5091 ^ v5069)
   t92 = (v5138 * v5058)
   t93 = (v5131 ^ v5109)
   t94 = (v5149 * v5098)
   t95 = (v5162 ^ v5160)
   t96 = (v5164 * v5160)
   t97 = (v5175 >> 0x3c)
   t98 = (v5184 >> 0x20)
   t99 = (v5186 >> (zext<64>(extract<7:0>(v5177)) & 0x3f))
  t100 = (v5193 ^ v5171)
  t101 = (v5200 * v5160)
  t102 = (v5156 ^ v5145)
  t103 = (v5244 + v5226)
  t104 = (v5207 ^ v5145)
  t105 = (v5261 ^ v5254)
  t106 = concat(0x0, ((v5275 == 0) ? 0x1 : 0x0))
  t107 = (v5292 ^ v5290)
  t108 = (v5294 * v5290)
  t109 = (v5305 >> 0x3c)
  t110 = (v5314 >> 0x20)
  t111 = (v5316 >> (zext<64>(extract<7:0>(v5307)) & 0x3f))
  t112 = (v5323 ^ v5301)
  t113 = (v5330 * v5290)
  t114 = (v5337 ^ v5145)
  t115 = (v5348 ^ v5341)
  t116 = concat(0x0, ((v5362 == 0) ? 0x1 : 0x0))
  t117 = (v5357 | v5270)
  t118 = concat(0x0, ((v5389 == 1) ? 0x1 : 0x0))
  t119 = (v5395 ^ v5393)
  t120 = (v5397 * v5393)
  t121 = (v5408 >> 0x3c)
  t122 = (v5417 >> 0x20)
  t123 = (v5419 >> (zext<64>(extract<7:0>(v5410)) & 0x3f))
  t124 = (v5426 ^ v5404)
  t125 = (v5433 * v5393)
  t126 = (v5440 ^ v5145)
  t127 = concat(0x0, ((v5466 == 0) ? 0x1 : 0x0))
  t128 = concat(0x0, ((v5466 == 1) ? 0x1 : 0x0))
  t129 = zext<?>(v5485)
  t130 = (v5246 * v5486)
  t131 = (v5519 - v5504)
  t132 = (v5546 | v3979)
  t133 = concat(0x0, ((v5553 == 1) ? 0x1 : 0x0))
  t134 = concat(0x0, (((v5553 == 1) ? 0x1 : 0x0) & 0x1))
  t135 = (v5566 ^ v5564)
  t136 = (v5568 * v5564)
  t137 = (v5579 >> 0x3c)
  t138 = (v5588 >> 0x20)
  t139 = (v5590 >> (zext<64>(extract<7:0>(v5581)) & 0x3f))
  t140 = zext<?>(v5605)
  t141 = zext<?>(v5610)
  t142 = (v5597 ^ v5575)
  t143 = (v5629 * v5564)
  t144 = (v5636 ^ v3959)
  t145 = (v5542 + v5504)
  t146 = (v5666 - v5658)
  t147 = (v5676 + v5668)
  t148 = (v5678 * v5611)
  t149 = (v5686 + v5658)
  t150 = (v5767 - v5690)
  t151 = (v5781 - v5690)
  t152 = (v5841 + v5791)
  t153 = (v5862 - v5690)
  t154 = (v4567 ^ v5908)
  t155 = (v5910 * v5908)
  t156 = (v5921 >> 0x3c)
  t157 = (v5930 >> 0x20)
  t158 = (v5932 >> (zext<64>(extract<7:0>(v5923)) & 0x3f))
  t159 = (v5946 + v5900)
  t160 = (v5939 ^ v5917)
  t161 = (v5956 * v5908)
  t162 = (v5963 ^ v4658)
  t163 = (v5995 - v5690)
  t164 = (v6041 - v6025)
  t165 = (v6063 + v6055)
  t166 = (v6025 + v6075)
  t167 = zext<?>(v6129)
  t168 = zext<?>(v6132)
  t169 = zext<?>(v6140)
  t170 = zext<?>(v6149)
  t171 = zext<?>(v6154)
  t172 = zext<?>(v6162)
  t173 = zext<?>(v6171)
  t174 = zext<?>(v6174)
  t175 = zext<?>(v6183)
  t176 = (v6191 >> 0x18)
  t177 = (v6200 >> 0x17)
  t178 = zext<?>(v6220)
  t179 = zext<?>(v6223)
  t180 = concat(0x0, ((v6240 == 1) ? 0x1 : 0x0))
  t181 = concat(0x0, (((~(v6257) & ~(v6261)) == 1) ? 0x1 : 0x0))
  t182 = zext<?>(v6265)
  t183 = zext<?>(v6268)
  t184 = zext<?>(v6290)
  t185 = zext<?>(v6299)
  t186 = (v6300 << 0x18)
  t187 = (v6184 | v6310)
  t188 = zext<?>(v6326)
  t189 = zext<?>(v6334)
  t190 = (v6344 >> 0x30)
  t191 = (v6364 >> 0x2f)
  t192 = zext<?>(v6384)
  t193 = zext<?>(v6387)
  t194 = zext<?>(v6406)
  t195 = zext<?>(v6415)
  t196 = zext<?>(v6424)
  t197 = concat(0x0, ((v6447 == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v6451)
  t199 = concat(0x0, ((v6468 == 1) ? 0x1 : 0x0))
  t200 = zext<?>(v6476)
  t201 = zext<?>(v6484)
  t202 = zext<?>(v6493)
  t203 = zext<?>(v6502)
  t204 = zext<?>(v6511)
  t205 = concat(0x0, ((v6532 == 1) ? 0x1 : 0x0))
  t206 = zext<?>(v6536)
  t207 = concat(0x0, (((~(v6553) & ~(v6557)) == 1) ? 0x1 : 0x0))
  t208 = zext<?>(v6561)
  t209 = zext<?>(v6569)
  t210 = zext<?>(v6578)
  t211 = zext<?>(v6587)
  t212 = zext<?>(v6596)
  t213 = (v6597 << 0x30)
  t214 = (v6317 & v6612)
  t215 = (v6614 | v6605)
  t216 = (v6630 - v6621)
  t217 = (v6651 * v5486)
  t218 = (v6621 + v6653)
  t219 = (v6665 | v5529)
  t220 = (v6689 - v6657)
  t221 = (v6707 + v6715)
  t222 = (v6717 * v6667)
  t223 = zext<?>(v6729)
  t224 = zext<?>(v6732)
  t225 = zext<?>(v6740)
  t226 = zext<?>(v6749)
  t227 = zext<?>(v6758)
  t228 = zext<?>(v6761)
  t229 = zext<?>(v6770)
  t230 = zext<?>(v6775)
  t231 = zext<?>(v6783)
  t232 = zext<?>(v6793)
  t233 = concat(0x0, ((v6821 == 1) ? 0x1 : 0x0))
  t234 = concat(0x0, (((~(v6838) & ~(v6842)) == 1) ? 0x1 : 0x0))
  t235 = zext<?>(v6945)
  t236 = zext<?>(v6948)
  t237 = zext<?>(v6959)
  t238 = zext<?>(v6968)
  t239 = (v6969 << 0x18)
  t240 = (v6784 | v6979)
  t241 = zext<?>(v6993)
  t242 = zext<?>(v7004)
  t243 = zext<?>(v7012)
  t244 = zext<?>(v7024)
  t245 = zext<?>(v7041)
  t246 = zext<?>(v7050)
  t247 = concat(0x0, ((v7073 == 1) ? 0x1 : 0x0))
  t248 = zext<?>(v7079)
  t249 = concat(0x0, ((v7096 == 1) ? 0x1 : 0x0))
  t250 = zext<?>(v7104)
  t251 = zext<?>(v7112)
  t252 = zext<?>(v7121)
  t253 = zext<?>(v7130)
  t254 = zext<?>(v7141)
  t255 = concat(0x0, ((v7162 == 1) ? 0x1 : 0x0))
  t256 = zext<?>(v7166)
  t257 = concat(0x0, (((~(v7183) & ~(v7187)) == 1) ? 0x1 : 0x0))
  t258 = zext<?>(v7197)
  t259 = zext<?>(v7205)
  t260 = zext<?>(v7214)
  t261 = zext<?>(v7223)
  t262 = (v6986 & v7232)
  t263 = zext<?>(v7241)
  t264 = (v7242 << 0x30)
  t265 = (v7234 - v6657)
  t266 = (v7257 + v7250)
  t267 = (v6653 + v6725)
  t268 = (v6643 - v7273)
  t269 = (v7289 * v6630)
  t270 = (v7291 - v6657)
  t271 = -(v6657)
  t272 = (v6657 + v6725)
  t273 = (v7265 - v6725)
  t274 = (v7301 - v6725)
  t275 = (v7309 - v6725)
  t276 = (v7473 + v7471)
  t277 = (v7475 + 0x5874e)
  t278 = (v7526 | v5277)
  t279 = (v7567 * v7575)
  t280 = (v7577 + v7555)
  t281 = (v7604 - v7602)
  t282 = (v7606 + v7614)
  t283 = (v7635 - v7637)
  t284 = (v7639 + v7628)
  t285 = (v7657 * v7602)
  t286 = (v7663 * v7659)
  t287 = (v7669 + v7665)
  t288 = (v7671 * v7679)
  t289 = (v7696 - v7637)
  t290 = (v7679 | v7655)
  t291 = (v7717 * v7698)
  t292 = (v7647 - v7724)
  t293 = (v7747 + v7739)
  t294 = (v7759 * v7766)
  t295 = -(v7783)
  t296 = (v7847 * v7655)
  t297 = (v7853 + v7849)
  t298 = (v7849 - v7863)
  t299 = (v7886 + v7878)
  t300 = (v7888 * v7575)
  t301 = (v7878 - v7896)
  t302 = (v7919 + v7911)
  t303 = (v7966 | v7968)
  t304 = (v7970 | v7946)
  t305 = (v7977 | v7575)
  t306 = (v8000 * v7766)
  t307 = (v8006 * v8002)
  t308 = (v8008 + v7768)
  t309 = (v8031 * v7659)
  t310 = (v8033 + v8037)
  t311 = (v8058 * v8037)
  t312 = (v8037 * v8064)
  t313 = (v8070 | v7964)
  t314 = (v8072 | v7528)
  t315 = (v7665 - v7681)
  t316 = (v8060 + v8086)
  t317 = (v8066 + v8086)
  t318 = (v7993 * v8254)
  t319 = (v8260 * v8256)
  t320 = (v8277 * v8254)
  t321 = (v8256 * v8283)
  t322 = (v8279 + v8285)
  t323 = (v8297 * v8254)
  t324 = (v8299 + v8285)
  t325 = (v8313 - v8311)
  t326 = (v8323 + v8315)
  t327 = (v8325 * v8165)
  t328 = (v8311 + v8333)
  t329 = (v8350 - v8348)
  t330 = (v8360 + v8352)
  t331 = (v8393 - v8385)
  t332 = (v8403 + v8395)
  t333 = (v8436 - v8428)
  t334 = (v8428 + v8465)
  t335 = (v8481 - v8473)
  t336 = (v8501 + v8493)
  t337 = (v8534 + v8526)
  t338 = (v8569 + v8561)
  t339 = (v8777 * v6848)
  t340 = (v8002 * v8783)
  t341 = (v8785 + v8779)
  t342 = -(v8830)
  t343 = (v8252 * v8854)
  t344 = (v8860 * v8856)
  t345 = (v8866 * v8854)
  t346 = (v8856 * v8872)
  t347 = (v8874 + v8868)
  t348 = (v8898 * v8900)
  t349 = (v8906 * v5486)
  t350 = (v8926 | v5611)
  t351 = (v8942 * v8900)
  t352 = (v8900 - v8918)
  t353 = (v8935 * v8948)
  t354 = (v8944 - v8918)
  t355 = (v8964 - v8956)
  t356 = (v9052 * v8854)
  t357 = (v8862 + v9059)
  t358 = (v9090 + v7681)
  t359 = (v8918 + v8956)
  t360 = (v9243 * v9250)
  t361 = (v9256 + v9252)
  t362 = (v9293 + v9250)
  t363 = (v9297 - v9293)
  t364 = (v9348 + v9350)
  t365 = (v9352 + v8333)
  t366 = (v9394 + v9392)
  t367 = (v9425 + v5967)
  t368 = (v9454 * v5486)
  t369 = (v9456 + v3732)
  t370 = (v9460 + v7863)
  t371 = (v9468 + v7896)
  t372 = (v9518 + v9516)
  t373 = (v9520 + v7483)
  t374 = extract<63:56>(v2048)
  t375 = extract<55:48>(v2048)
  t376 = extract<47:40>(v2048)
  t377 = extract<39:32>(v2048)
  t378 = extract<31:24>(v2048)
  t379 = extract<23:16>(v2048)
  t380 = extract<15:8>(v2048)
  t381 = extract<63:56>(v2050)
  t382 = extract<55:48>(v2050)
  t383 = extract<47:40>(v2050)
  t384 = extract<39:32>(v2050)
  t385 = extract<31:24>(v2050)
  t386 = extract<23:16>(v2050)
  t387 = extract<15:8>(v2050)
  t388 = extract<63:56>(v2054)
  t389 = extract<55:48>(v2054)
  t390 = extract<47:40>(v2054)
  t391 = extract<39:32>(v2054)
  t392 = extract<31:24>(v2054)
  t393 = extract<23:16>(v2054)
  t394 = extract<15:8>(v2054)
  t395 = extract<63:56>(v2058)
  t396 = extract<55:48>(v2058)
  t397 = extract<47:40>(v2058)
  t398 = extract<39:32>(v2058)
  t399 = extract<31:24>(v2058)
  t400 = extract<23:16>(v2058)
  t401 = extract<15:8>(v2058)
  t402 = extract<63:56>(v2056)
  t403 = extract<55:48>(v2056)
  t404 = extract<47:40>(v2056)
  t405 = extract<39:32>(v2056)
  t406 = extract<31:24>(v2056)
  t407 = extract<23:16>(v2056)
  t408 = extract<15:8>(v2056)
  t409 = extract<63:56>(v2051)
  t410 = extract<55:48>(v2051)
  t411 = extract<47:40>(v2051)
  t412 = extract<39:32>(v2051)
  t413 = extract<31:24>(v2051)
  t414 = extract<23:16>(v2051)
  t415 = extract<15:8>(v2051)
  t416 = extract<63:56>(v2053)
  t417 = extract<55:48>(v2053)
  t418 = extract<47:40>(v2053)
  t419 = extract<39:32>(v2053)
  t420 = extract<31:24>(v2053)
  t421 = extract<23:16>(v2053)
  t422 = extract<15:8>(v2053)
  t423 = extract<63:56>(v2055)
  t424 = extract<55:48>(v2055)
  t425 = extract<47:40>(v2055)
  t426 = extract<39:32>(v2055)
  t427 = extract<31:24>(v2055)
  t428 = extract<23:16>(v2055)
  t429 = extract<15:8>(v2055)
  t430 = extract<63:56>(v2057)
  t431 = extract<55:48>(v2057)
  t432 = extract<47:40>(v2057)
  t433 = extract<39:32>(v2057)
  t434 = extract<31:24>(v2057)
  t435 = extract<23:16>(v2057)
  t436 = extract<15:8>(v2057)
  t437 = extract<63:56>(v2403)
  t438 = extract<55:48>(v2403)
  t439 = extract<47:40>(v2403)
  t440 = extract<39:32>(v2403)
  t441 = extract<31:24>(v2403)
  t442 = extract<23:16>(v2403)
  t443 = extract<15:8>(v2403)
  t444 = extract<63:56>(v2059)
  t445 = extract<55:48>(v2059)
  t446 = extract<47:40>(v2059)
  t447 = extract<39:32>(v2059)
  t448 = extract<31:24>(v2059)
  t449 = extract<23:16>(v2059)
  t450 = extract<15:8>(v2059)
  t451 = extract<63:56>(v2049)
  t452 = extract<55:48>(v2049)
  t453 = extract<47:40>(v2049)
  t454 = extract<39:32>(v2049)
  t455 = extract<31:24>(v2049)
  t456 = extract<23:16>(v2049)
  t457 = extract<15:8>(v2049)
  t458 = extract<63:56>(v3979)
  t459 = extract<55:48>(v3979)
  t460 = extract<47:40>(v3979)
  t461 = extract<39:32>(v3979)
  t462 = extract<31:24>(v3979)
  t463 = extract<23:16>(v3979)
  t464 = extract<15:8>(v3979)
  t465 = extract<63:56>(v3910)
  t466 = extract<55:48>(v3910)
  t467 = extract<47:40>(v3910)
  t468 = extract<39:32>(v3910)
  t469 = extract<31:24>(v3910)
  t470 = extract<23:16>(v3910)
  t471 = extract<15:8>(v3910)
  t472 = extract<63:56>(v3959)
  t473 = extract<55:48>(v3959)
  t474 = extract<47:40>(v3959)
  t475 = extract<39:32>(v3959)
  t476 = extract<31:24>(v3959)
  t477 = extract<23:16>(v3959)
  t478 = extract<15:8>(v3959)
  t479 = extract<63:56>(v4088)
  t480 = extract<55:48>(v4088)
  t481 = extract<47:40>(v4088)
  t482 = extract<39:32>(v4088)
  t483 = extract<31:24>(v4088)
  t484 = extract<23:16>(v4088)
  t485 = extract<15:8>(v4088)
  t486 = (v4159 - v4166)
  t487 = extract<63:56>(v4550)
  t488 = extract<55:48>(v4550)
  t489 = extract<47:40>(v4550)
  t490 = extract<39:32>(v4550)
  t491 = extract<31:24>(v4550)
  t492 = extract<23:16>(v4550)
  t493 = extract<15:8>(v4550)
  t494 = extract<63:56>(v4658)
  t495 = extract<55:48>(v4658)
  t496 = extract<47:40>(v4658)
  t497 = extract<39:32>(v4658)
  t498 = extract<31:24>(v4658)
  t499 = extract<23:16>(v4658)
  t500 = extract<15:8>(v4658)
  t501 = (v4847 - v4854)
  t502 = extract<63:56>(v5226)
  t503 = extract<55:48>(v5226)
  t504 = extract<47:40>(v5226)
  t505 = extract<39:32>(v5226)
  t506 = extract<31:24>(v5226)
  t507 = extract<23:16>(v5226)
  t508 = extract<15:8>(v5226)
  t509 = (v5444 - v5451)
  t510 = (extract<31:0>(v5483) & extract<31:0>(v5391))
  t511 = extract<63:56>(v5486)
  t512 = extract<55:48>(v5486)
  t513 = extract<47:40>(v5486)
  t514 = extract<39:32>(v5486)
  t515 = extract<31:24>(v5485)
  t516 = extract<23:16>(v5485)
  t517 = extract<15:8>(v5485)
  t518 = (((v5553 == 1) ? 0x1 : 0x0) & 0x1)
  t519 = zext<?>(v5604)
  t520 = (extract<31:0>(v5608) & v5605)
  t521 = extract<63:56>(v5611)
  t522 = extract<55:48>(v5611)
  t523 = extract<47:40>(v5611)
  t524 = extract<39:32>(v5611)
  t525 = extract<31:24>(v5610)
  t526 = extract<23:16>(v5610)
  t527 = extract<15:8>(v5610)
  t528 = extract<63:56>(v5640)
  t529 = extract<55:48>(v5640)
  t530 = extract<47:40>(v5640)
  t531 = extract<39:32>(v5640)
  t532 = extract<31:24>(v5640)
  t533 = extract<23:16>(v5640)
  t534 = extract<15:8>(v5640)
  t535 = extract<63:56>(v5967)
  t536 = extract<55:48>(v5967)
  t537 = extract<47:40>(v5967)
  t538 = extract<39:32>(v5967)
  t539 = extract<31:24>(v5967)
  t540 = extract<23:16>(v5967)
  t541 = extract<15:8>(v5967)
  t542 = extract<63:56>(v6108)
  t543 = extract<55:48>(v6108)
  t544 = extract<47:40>(v6108)
  t545 = extract<39:32>(v6108)
  t546 = extract<31:24>(v6108)
  t547 = extract<23:16>(v6108)
  t548 = extract<15:8>(v6108)
  t549 = extract<31:0>(v6127)
  t550 = (v6129 & 0x3eff95)
  t551 = (v6132 + v6132)
  t552 = extract<31:0>((0xffffffffffbeff95 + v5056))
  t553 = (v6149 & 0xffffff)
  t554 = -(v6140)
  t555 = extract<31:0>((v5056 + v6163))
  t556 = (v6171 + 0xffbeff95)
  t557 = (v6174 & 0xffffff)
  t558 = extract<63:56>(v6202)
  t559 = extract<55:48>(v6202)
  t560 = extract<47:40>(v6202)
  t561 = extract<39:32>(v6202)
  t562 = extract<31:24>(v6202)
  t563 = extract<23:16>(v6202)
  t564 = extract<15:8>(v6202)
  t565 = extract<31:0>(v6202)
  t566 = (v6220 & 0xffaffca5)
  t567 = (v6154 - 0xbeff95)
  t568 = (v6183 - v6154)
  t569 = extract<31:0>((v6246 + v6193))
  t570 = (v6265 + 0xffd7fe52)
  t571 = extract<63:56>(v6193)
  t572 = extract<55:48>(v6193)
  t573 = extract<47:40>(v6193)
  t574 = extract<39:32>(v6193)
  t575 = extract<31:24>(v6193)
  t576 = extract<23:16>(v6193)
  t577 = extract<15:8>(v6193)
  t578 = (v6268 - v6223)
  t579 = (v6290 - extract<31:0>(v6263))
  t580 = (v6268 & 0xffffff)
  t581 = (v6299 & 0xffffff)
  t582 = extract<63:56>(v6346)
  t583 = extract<55:48>(v6346)
  t584 = extract<47:40>(v6346)
  t585 = extract<39:32>(v6346)
  t586 = extract<31:24>(v6346)
  t587 = extract<23:16>(v6346)
  t588 = extract<15:8>(v6346)
  t589 = extract<63:56>(v6366)
  t590 = extract<55:48>(v6366)
  t591 = extract<47:40>(v6366)
  t592 = extract<39:32>(v6366)
  t593 = extract<31:24>(v6366)
  t594 = extract<23:16>(v6366)
  t595 = extract<15:8>(v6366)
  t596 = extract<31:0>(v6366)
  t597 = (v6384 & 0x279f)
  t598 = (extract<31:0>(v6193) + extract<31:0>(v6246))
  t599 = (v6406 - 0x3ecf6245)
  t600 = (v6415 & 0xffffff)
  t601 = (v6424 - 0xe16471)
  t602 = (extract<31:0>(v6449) & extract<31:0>(v6246))
  t603 = (v6326 - 0xd7fe52)
  t604 = (extract<31:0>(v6474) | v6451)
  t605 = (0x3ecf6245 + v6223)
  t606 = (v6484 + extract<31:0>(v6263))
  t607 = -(v6493)
  t608 = (v6502 & 0xffffff)
  t609 = (v6511 - 0xe16471)
  t610 = (extract<31:0>(v6534) & extract<31:0>(v6263))
  t611 = (v6334 - v6326)
  t612 = (extract<31:0>(v6559) | v6536)
  t613 = (v6561 + v6387)
  t614 = (v6476 + extract<31:0>(v6346))
  t615 = (v6578 - v6569)
  t616 = (v6587 + 0xffff93cf)
  t617 = extract<63:56>(v6630)
  t618 = extract<55:48>(v6630)
  t619 = extract<47:40>(v6630)
  t620 = extract<39:32>(v6630)
  t621 = extract<31:24>(v6630)
  t622 = extract<23:16>(v6630)
  t623 = extract<15:8>(v6630)
  t624 = extract<63:56>(v6667)
  t625 = extract<55:48>(v6667)
  t626 = extract<47:40>(v6667)
  t627 = extract<39:32>(v6667)
  t628 = extract<31:24>(v6667)
  t629 = extract<23:16>(v6667)
  t630 = extract<15:8>(v6667)
  t631 = (v6729 & 0x528053)
  t632 = (v6732 + v6732)
  t633 = -(v6740)
  t634 = extract<31:0>((v6127 + v6750))
  t635 = (v6758 + 0xffd28053)
  t636 = extract<31:0>((0xffffffffffd28053 + v6127))
  t637 = (v6770 & 0xffffff)
  t638 = (v6761 & 0xffffff)
  t639 = (extract<31:0>(v6791) & 0xffb3ccc9)
  t640 = extract<63:56>(v6794)
  t641 = extract<55:48>(v6794)
  t642 = extract<47:40>(v6794)
  t643 = extract<39:32>(v6794)
  t644 = extract<31:24>(v6793)
  t645 = extract<23:16>(v6793)
  t646 = extract<15:8>(v6793)
  t647 = (v6775 - 0xd28053)
  t648 = (v6783 - v6775)
  t649 = extract<63:56>(v6848)
  t650 = extract<55:48>(v6848)
  t651 = extract<47:40>(v6848)
  t652 = extract<39:32>(v6848)
  t653 = extract<31:24>(v6848)
  t654 = extract<23:16>(v6848)
  t655 = extract<15:8>(v6848)
  t656 = extract<63:56>(v6861)
  t657 = extract<55:48>(v6861)
  t658 = extract<47:40>(v6861)
  t659 = extract<39:32>(v6861)
  t660 = extract<31:24>(v6861)
  t661 = extract<23:16>(v6861)
  t662 = extract<15:8>(v6861)
  t663 = extract<63:56>(v6887)
  t664 = extract<55:48>(v6887)
  t665 = extract<47:40>(v6887)
  t666 = extract<39:32>(v6887)
  t667 = extract<31:24>(v6887)
  t668 = extract<23:16>(v6887)
  t669 = extract<15:8>(v6887)
  t670 = extract<63:56>(v6900)
  t671 = extract<55:48>(v6900)
  t672 = extract<47:40>(v6900)
  t673 = extract<39:32>(v6900)
  t674 = extract<31:24>(v6900)
  t675 = extract<23:16>(v6900)
  t676 = extract<15:8>(v6900)
  t677 = extract<63:56>(v6913)
  t678 = extract<55:48>(v6913)
  t679 = extract<47:40>(v6913)
  t680 = extract<39:32>(v6913)
  t681 = extract<31:24>(v6913)
  t682 = extract<23:16>(v6913)
  t683 = extract<15:8>(v6913)
  t684 = extract<31:0>((v6827 + v6943))
  t685 = (v6945 + 0xffd9e664)
  t686 = (v6948 - v6793)
  t687 = (v6959 - extract<31:0>(v6844))
  t688 = (extract<31:0>(v6943) + extract<31:0>(v6827))
  t689 = (v6948 & 0xffffff)
  t690 = (v6968 & 0xffffff)
  t691 = (extract<31:0>(v7022) & 0x2b79)
  t692 = (v6993 - 0xc16147ba)
  t693 = (v7041 & 0xffffff)
  t694 = (v7050 - 0x56df00)
  t695 = (extract<31:0>(v7077) & extract<31:0>(v6827))
  t696 = (v7004 - 0xd9e664)
  t697 = (extract<31:0>(v7102) | v7079)
  t698 = (0xc16147ba + v6793)
  t699 = (v7112 + extract<31:0>(v6844))
  t700 = -(v7121)
  t701 = (v7130 & 0xffffff)
  t702 = (v7141 - 0x56df00)
  t703 = (extract<31:0>(v7164) & extract<31:0>(v6844))
  t704 = (v7012 - v7004)
  t705 = (extract<31:0>(v7195) | v7166)
  t706 = (v7197 + v7024)
  t707 = (v7104 + extract<31:0>(v6346))
  t708 = (v7214 - v7205)
  t709 = (v7223 + 0x15bc)
  t710 = extract<63:56>(v7483)
  t711 = extract<55:48>(v7483)
  t712 = extract<47:40>(v7483)
  t713 = extract<39:32>(v7483)
  t714 = extract<31:24>(v7483)
  t715 = extract<23:16>(v7483)
  t716 = extract<15:8>(v7483)
  t717 = extract<63:56>(v7463)
  t718 = extract<55:48>(v7463)
  t719 = extract<47:40>(v7463)
  t720 = extract<39:32>(v7463)
  t721 = extract<31:24>(v7463)
  t722 = extract<23:16>(v7463)
  t723 = extract<15:8>(v7463)
  t724 = extract<63:56>(v7581)
  t725 = extract<55:48>(v7581)
  t726 = extract<47:40>(v7581)
  t727 = extract<39:32>(v7581)
  t728 = extract<31:24>(v7581)
  t729 = extract<23:16>(v7581)
  t730 = extract<15:8>(v7581)
  t731 = extract<63:56>(v7681)
  t732 = extract<55:48>(v7681)
  t733 = extract<47:40>(v7681)
  t734 = extract<39:32>(v7681)
  t735 = extract<31:24>(v7681)
  t736 = extract<23:16>(v7681)
  t737 = extract<15:8>(v7681)
  t738 = extract<63:56>(v7698)
  t739 = extract<55:48>(v7698)
  t740 = extract<47:40>(v7698)
  t741 = extract<39:32>(v7698)
  t742 = extract<31:24>(v7698)
  t743 = extract<23:16>(v7698)
  t744 = extract<15:8>(v7698)
  t745 = extract<63:56>(v7724)
  t746 = extract<55:48>(v7724)
  t747 = extract<47:40>(v7724)
  t748 = extract<39:32>(v7724)
  t749 = extract<31:24>(v7724)
  t750 = extract<23:16>(v7724)
  t751 = extract<15:8>(v7724)
  t752 = extract<63:56>(v7768)
  t753 = extract<55:48>(v7768)
  t754 = extract<47:40>(v7768)
  t755 = extract<39:32>(v7768)
  t756 = extract<31:24>(v7768)
  t757 = extract<23:16>(v7768)
  t758 = extract<15:8>(v7768)
  t759 = extract<63:56>(v7785)
  t760 = extract<55:48>(v7785)
  t761 = extract<47:40>(v7785)
  t762 = extract<39:32>(v7785)
  t763 = extract<31:24>(v7785)
  t764 = extract<23:16>(v7785)
  t765 = extract<15:8>(v7785)
  t766 = extract<63:56>(v7863)
  t767 = extract<55:48>(v7863)
  t768 = extract<47:40>(v7863)
  t769 = extract<39:32>(v7863)
  t770 = extract<31:24>(v7863)
  t771 = extract<23:16>(v7863)
  t772 = extract<15:8>(v7863)
  t773 = extract<63:56>(v7896)
  t774 = extract<55:48>(v7896)
  t775 = extract<47:40>(v7896)
  t776 = extract<39:32>(v7896)
  t777 = extract<31:24>(v7896)
  t778 = extract<23:16>(v7896)
  t779 = extract<15:8>(v7896)
  t780 = extract<63:56>(v8012)
  t781 = extract<55:48>(v8012)
  t782 = extract<47:40>(v8012)
  t783 = extract<39:32>(v8012)
  t784 = extract<31:24>(v8012)
  t785 = extract<23:16>(v8012)
  t786 = extract<15:8>(v8012)
  t787 = extract<63:56>(v8039)
  t788 = extract<55:48>(v8039)
  t789 = extract<47:40>(v8039)
  t790 = extract<39:32>(v8039)
  t791 = extract<31:24>(v8039)
  t792 = extract<23:16>(v8039)
  t793 = extract<15:8>(v8039)
  t794 = extract<63:56>(v8102)
  t795 = extract<55:48>(v8102)
  t796 = extract<47:40>(v8102)
  t797 = extract<39:32>(v8102)
  t798 = extract<31:24>(v8102)
  t799 = extract<23:16>(v8102)
  t800 = extract<15:8>(v8102)
  t801 = extract<63:56>(v8262)
  t802 = extract<55:48>(v8262)
  t803 = extract<47:40>(v8262)
  t804 = extract<39:32>(v8262)
  t805 = extract<31:24>(v8262)
  t806 = extract<23:16>(v8262)
  t807 = extract<15:8>(v8262)
  t808 = extract<63:56>(v8333)
  t809 = extract<55:48>(v8333)
  t810 = extract<47:40>(v8333)
  t811 = extract<39:32>(v8333)
  t812 = extract<31:24>(v8333)
  t813 = extract<23:16>(v8333)
  t814 = extract<15:8>(v8333)
  t815 = extract<63:56>(v8801)
  t816 = extract<55:48>(v8801)
  t817 = extract<47:40>(v8801)
  t818 = extract<39:32>(v8801)
  t819 = extract<31:24>(v8801)
  t820 = extract<23:16>(v8801)
  t821 = extract<15:8>(v8801)
  t822 = extract<63:56>(v9029)
  t823 = extract<55:48>(v9029)
  t824 = extract<47:40>(v9029)
  t825 = extract<39:32>(v9029)
  t826 = extract<31:24>(v9029)
  t827 = extract<23:16>(v9029)
  t828 = extract<15:8>(v9029)
  t829 = extract<63:56>(v9071)
  t830 = extract<55:48>(v9071)
  t831 = extract<47:40>(v9071)
  t832 = extract<39:32>(v9071)
  t833 = extract<31:24>(v9071)
  t834 = extract<23:16>(v9071)
  t835 = extract<15:8>(v9071)
  t836 = extract<63:56>(v9118)
  t837 = extract<55:48>(v9118)
  t838 = extract<47:40>(v9118)
  t839 = extract<39:32>(v9118)
  t840 = extract<31:24>(v9118)
  t841 = extract<23:16>(v9118)
  t842 = extract<15:8>(v9118)
  t843 = extract<63:56>(v9209)
  t844 = extract<55:48>(v9209)
  t845 = extract<47:40>(v9209)
  t846 = extract<39:32>(v9209)
  t847 = extract<31:24>(v9209)
  t848 = extract<23:16>(v9209)
  t849 = extract<15:8>(v9209)
  t850 = extract<63:56>(v9274)
  t851 = extract<55:48>(v9274)
  t852 = extract<47:40>(v9274)
  t853 = extract<39:32>(v9274)
  t854 = extract<31:24>(v9274)
  t855 = extract<23:16>(v9274)
  t856 = extract<15:8>(v9274)
  t857 = extract<63:56>(v9329)
  t858 = extract<55:48>(v9329)
  t859 = extract<47:40>(v9329)
  t860 = extract<39:32>(v9329)
  t861 = extract<31:24>(v9329)
  t862 = extract<23:16>(v9329)
  t863 = extract<15:8>(v9329)
  t864 = extract<63:56>(v9404)
  t865 = extract<55:48>(v9404)
  t866 = extract<47:40>(v9404)
  t867 = extract<39:32>(v9404)
  t868 = extract<31:24>(v9404)
  t869 = extract<23:16>(v9404)
  t870 = extract<15:8>(v9404)
  t871 = extract<63:56>(v9433)
  t872 = extract<55:48>(v9433)
  t873 = extract<47:40>(v9433)
  t874 = extract<39:32>(v9433)
  t875 = extract<31:24>(v9433)
  t876 = extract<23:16>(v9433)
  t877 = extract<15:8>(v9433)
  t878 = extract<7:0>(v9594)
  t879 = (0x2 * extract<7:0>(v9594))
  t880 = (0x3 * extract<7:0>(v9594))
  t881 = (0x4 * extract<7:0>(v9594))
  t882 = (0x5 * extract<7:0>(v9594))
  t883 = (0x6 * extract<7:0>(v9594))
  t884 = (0x7 * extract<7:0>(v9594))
  t885 = (0x8 * extract<7:0>(v9594))
  t886 = (0x9 * extract<7:0>(v9594))
  t887 = (0xa * extract<7:0>(v9594))
  t888 = (0xb * extract<7:0>(v9594))
  t889 = (0xc * extract<7:0>(v9594))
  t890 = (0xd * extract<7:0>(v9594))
  t891 = (0xe * extract<7:0>(v9594))
  t892 = (0xf * extract<7:0>(v9594))
  t893 = (0x10 * extract<7:0>(v9594))
  t894 = (0x11 * extract<7:0>(v9594))
  t895 = (0x12 * extract<7:0>(v9594))
  t896 = (0x13 * extract<7:0>(v9594))
  t897 = (0x14 * extract<7:0>(v9594))
  t898 = (0x15 * extract<7:0>(v9594))
  t899 = (0x16 * extract<7:0>(v9594))
  t900 = (0x17 * extract<7:0>(v9594))
  t901 = (0x18 * extract<7:0>(v9594))
  t902 = (0x19 * extract<7:0>(v9594))
  t903 = (0x1a * extract<7:0>(v9594))
  t904 = (0x1b * extract<7:0>(v9594))
  t905 = (0x1c * extract<7:0>(v9594))
  t906 = (0x1d * extract<7:0>(v9594))
  t907 = (0x1e * extract<7:0>(v9594))
  t908 = (0x1f * extract<7:0>(v9594))
  t909 = (0x20 * extract<7:0>(v9594))
  t910 = (0x21 * extract<7:0>(v9594))
  t911 = (0x22 * extract<7:0>(v9594))
  t912 = (0x23 * extract<7:0>(v9594))
  t913 = (0x24 * extract<7:0>(v9594))
  t914 = (0x25 * extract<7:0>(v9594))
  t915 = (0x26 * extract<7:0>(v9594))
  t916 = (0x27 * extract<7:0>(v9594))
  t917 = (0x28 * extract<7:0>(v9594))
  t918 = (0x29 * extract<7:0>(v9594))
  t919 = (0x2a * extract<7:0>(v9594))
  t920 = (0x2b * extract<7:0>(v9594))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401a7225: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1406385ad: mov rbp, rsp
    rbp = v2770;

    // 0x1406385b7: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1406385f8: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x140638621: imul r11, rax
    r11 = v2895;

    // 0x14063863b: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x14063866b: mov r10, rax
    r10 = v2966;

    // 0x14063866e: xor r10, r9
    r10 = v2968;

    // 0x140638675: mov rcx, r10
    rcx = v2979;

    // 0x14063867c: mov rdi, r10
    rdi = v2979;

    // 0x1406386a4: mov r9, rax
    r9 = v2966;

    // 0x1406386a7: xor r9, r8
    r9 = v3029;

    // 0x1406386ae: mov rcx, r9
    rcx = v3040;

    // 0x1406386b5: mov rbx, r9
    rbx = v3040;

    // 0x1406386e0: mov r9, rax
    r9 = v2966;

    // 0x1406386e7: xor r9, rdi
    r9 = v3096;

    // 0x1406386ee: mov rcx, r9
    rcx = v3118;

    // 0x1406386f5: mov r10, r9
    r10 = v3118;

    // 0x14063871c: or rcx, r8
    rcx = v3089;

    // 0x14063872d: xor rax, r8
    rax = v3201;

    // 0x140638734: mov rcx, rax
    rcx = v3210;

    // 0x14063873b: mov r10, rax
    r10 = v3210;

    // 0x14063877d: imul rsi, rcx
    rsi = v3010;

    // 0x140638784: mov r10, qword ptr [rbp - 0x18]
    r10 = v2924;

    // 0x140638798: mov rbx, qword ptr [rbp - 8]
    rbx = v2792;

    // 0x1406387a2: mov rsi, rdx
    rsi = v3352;

    // 0x1406387c0: sub rcx, rax
    rcx = v3388;

    // 0x1406387d3: add r11, rax
    r11 = v3414;

    // 0x1406387da: add r11, rdx
    r11 = v3422;

    // 0x1406387e4: mov rsi, r15
    rsi = v2937;

    // 0x1406387f5: mov rax, rsi
    rax = v3455;

    // 0x1406387fb: mov rcx, rax
    rcx = v3466;

    // 0x14063881c: mov r14, r15
    r14 = v2937;

    // 0x14063883b: add rax, rcx
    rax = v3471;

    // 0x140638843: mov r9, rax
    r9 = v3537;

    // 0x140638855: add rcx, rcx
    rcx = v3578;

    // 0x14063885d: lea rdi, [rax + rdx]
    rdi = v3593;

    // 0x140638871: add rcx, rax
    rcx = v3537;

    // 0x1406388b3: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1406388c5: mov rcx, r9
    rcx = v3714;

    // 0x1406388e8: imul rdx, qword ptr [rbp - 0x20]
    rdx = v3765;

    // 0x140638911: mov r15, r10
    r15 = v3327;

    // 0x140638914: add rax, rsi
    rax = v3822;

    // 0x14063891e: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140638930: mov rsi, rcx
    rsi = v3855;

    // 0x140638933: mov rdi, rcx
    rdi = v3855;

    // 0x140638936: xor rsi, rax
    rsi = t1;

    // 0x140638939: imul rsi, rax
    rsi = t2;

    // 0x14063893d: mov rcx, rsi
    rcx = v3870;

    // 0x140638940: shr rcx, 0x3c
    rcx = t3;

    // 0x140638944: mov rdx, rsi
    rdx = v3870;

    // 0x140638947: shr rdx, 0x20
    rdx = t4;

    // 0x14063894b: shr rdx, cl
    rdx = t5;

    // 0x14063894e: xor rdx, rsi
    rdx = t6;

    // 0x14063895b: mov r8, rdi
    r8 = v3861;

    // 0x14063895e: mov r9, rdi
    r9 = v3861;

    // 0x140638961: xor r8, rsi
    r8 = t7;

    // 0x140638964: imul r8, rsi
    r8 = t8;

    // 0x140638968: mov rcx, r8
    rcx = v3919;

    // 0x14063896b: shr rcx, 0x3c
    rcx = t9;

    // 0x14063896f: mov rdi, r8
    rdi = v3919;

    // 0x140638972: shr rdi, 0x20
    rdi = t10;

    // 0x140638976: shr rdi, cl
    rdi = t11;

    // 0x140638979: imul rdx, rax
    rdx = t12;

    // 0x14063897d: xor rdi, r8
    rdi = t13;

    // 0x140638980: imul rdi, rsi
    rdi = t14;

    // 0x140638984: xor rdx, rdi
    rdx = t15;

    // 0x140638994: xor rcx, rdx
    rcx = t16;

    // 0x14063899b: setne r10b
    r10 = t17;

    // 0x1406389a9: mov rsi, r9
    rsi = v3910;

    // 0x1406389b3: xor rsi, rdx
    rsi = t18;

    // 0x1406389b6: imul rsi, rdx
    rsi = t19;

    // 0x1406389ba: mov rcx, rsi
    rcx = v4021;

    // 0x1406389bd: shr rcx, 0x3c
    rcx = t20;

    // 0x1406389c1: mov r8, rsi
    r8 = v4021;

    // 0x1406389c4: shr r8, 0x20
    r8 = t21;

    // 0x1406389c8: shr r8, cl
    r8 = t22;

    // 0x1406389cb: xor r8, rsi
    r8 = t23;

    // 0x1406389ce: imul r8, rdx
    r8 = t24;

    // 0x1406389d2: xor r8, rdi
    r8 = t25;

    // 0x1406389e6: xor rcx, r8
    rcx = t26;

    // 0x1406389ed: setne r11b
    r11 = t27;

    // 0x1406389fb: mov rsi, r9
    rsi = v3910;

    // 0x1406389fe: xor rsi, rdx
    rsi = t28;

    // 0x140638a01: imul rsi, rdx
    rsi = t29;

    // 0x140638a05: mov rcx, rsi
    rcx = v4119;

    // 0x140638a08: shr rcx, 0x3c
    rcx = t30;

    // 0x140638a0c: mov r9, rsi
    r9 = v4119;

    // 0x140638a0f: shr r9, 0x20
    r9 = t31;

    // 0x140638a13: shr r9, cl
    r9 = t32;

    // 0x140638a16: xor r9, rsi
    r9 = t33;

    // 0x140638a19: imul r9, rdx
    r9 = t34;

    // 0x140638a1d: xor r9, rdi
    r9 = t35;

    // 0x140638a32: sete al
    rax = t36;

    // 0x140638a39: setne r8b
    r8 = t37;

    // 0x140638a47: mov rax, r14
    rax = v3511;

    // 0x140638a4a: mov rsi, r14
    rsi = v3511;

    // 0x140638a4d: xor rsi, rdx
    rsi = v4205;

    // 0x140638a54: mov rcx, rsi
    rcx = v4218;

    // 0x140638a5b: mov rdi, rsi
    rdi = v4218;

    // 0x140638a72: mov r14, r12
    r14 = v2673;

    // 0x140638a79: mov r12, rax
    r12 = v4207;

    // 0x140638a7c: xor r12, r9
    r12 = v4254;

    // 0x140638a83: mov rcx, r12
    rcx = v4278;

    // 0x140638a8a: mov rsi, r12
    rsi = v4278;

    // 0x140638aac: mov r9, rax
    r9 = v4207;

    // 0x140638ab6: xor r9, rdx
    r9 = v4329;

    // 0x140638abd: mov rcx, r9
    rcx = v4351;

    // 0x140638ac4: mov r12, r9
    r12 = v4351;

    // 0x140638b03: mov r9, rax
    r9 = v4207;

    // 0x140638b06: xor r9, rsi
    r9 = v4434;

    // 0x140638b0d: mov rcx, r9
    rcx = v4445;

    // 0x140638b14: mov r12, r9
    r12 = v4445;

    // 0x140638b35: mov rsi, r15
    rsi = v3834;

    // 0x140638b4f: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3271;

    // 0x140638b55: mov rax, qword ptr [r14 + 0x100]
    rax = v2055;

    // 0x140638b6e: imul r13, rax
    r13 = t38;

    // 0x140638b7c: mov r12, r13
    r12 = v4567;

    // 0x140638b7f: xor r12, r15
    r12 = t39;

    // 0x140638b82: imul r12, r15
    r12 = t40;

    // 0x140638b86: mov rcx, r12
    rcx = v4582;

    // 0x140638b89: shr rcx, 0x3c
    rcx = t41;

    // 0x140638b8d: mov r14, r12
    r14 = v4582;

    // 0x140638b90: shr r14, 0x20
    r14 = t42;

    // 0x140638b94: shr r14, cl
    r14 = t43;

    // 0x140638ba1: mov rsi, r13
    rsi = v4567;

    // 0x140638ba4: xor rsi, rax
    rsi = t44;

    // 0x140638ba7: imul rsi, rax
    rsi = t45;

    // 0x140638bab: mov rcx, rsi
    rcx = v4622;

    // 0x140638bae: shr rcx, 0x3c
    rcx = t46;

    // 0x140638bb2: mov rdx, rsi
    rdx = v4622;

    // 0x140638bb5: shr rdx, 0x20
    rdx = t47;

    // 0x140638bb9: shr rdx, cl
    rdx = t48;

    // 0x140638bbc: xor r14, r12
    r14 = t49;

    // 0x140638bbf: imul r14, r15
    r14 = t50;

    // 0x140638bc3: xor rdx, rsi
    rdx = t51;

    // 0x140638bc6: imul rdx, rax
    rdx = t52;

    // 0x140638bca: xor rdx, r14
    rdx = t53;

    // 0x140638bd7: xor rax, rdx
    rax = t54;

    // 0x140638be4: mov rsi, r13
    rsi = v4567;

    // 0x140638be7: xor rsi, rdx
    rsi = t55;

    // 0x140638bea: imul rsi, rdx
    rsi = t56;

    // 0x140638bee: mov rcx, rsi
    rcx = v4700;

    // 0x140638bf1: shr rcx, 0x3c
    rcx = t57;

    // 0x140638bf5: mov r15, rsi
    r15 = v4700;

    // 0x140638bf8: shr r15, 0x20
    r15 = t58;

    // 0x140638bfc: shr r15, cl
    r15 = t59;

    // 0x140638bff: xor r15, rsi
    r15 = t60;

    // 0x140638c02: imul r15, rdx
    r15 = t61;

    // 0x140638c06: xor r15, r14
    r15 = t62;

    // 0x140638c09: mov rdx, r14
    rdx = v4658;

    // 0x140638c1a: xor rcx, r15
    rcx = t63;

    // 0x140638c1d: mov r14, qword ptr [rbp - 0x88]
    r14 = v3352;

    // 0x140638c2a: or rcx, rax
    rcx = t64;

    // 0x140638c2d: sete al
    rax = t65;

    // 0x140638c3a: mov rsi, r13
    rsi = v4567;

    // 0x140638c3d: xor rsi, rbx
    rsi = t66;

    // 0x140638c40: imul rsi, rbx
    rsi = t67;

    // 0x140638c44: mov rcx, rsi
    rcx = v4800;

    // 0x140638c47: shr rcx, 0x3c
    rcx = t68;

    // 0x140638c4b: mov r12, rsi
    r12 = v4800;

    // 0x140638c4e: shr r12, 0x20
    r12 = t69;

    // 0x140638c52: shr r12, cl
    r12 = t70;

    // 0x140638c55: xor r12, rsi
    r12 = t71;

    // 0x140638c58: imul r12, rbx
    r12 = t72;

    // 0x140638c5c: and al, r14b
    rax = t73;

    // 0x140638c5f: xor r12, rdx
    r12 = t74;

    // 0x140638c74: sete cl
    rcx = t75;

    // 0x140638c83: or r8, r11
    r8 = t76;

    // 0x140638c86: mov rax, rdi
    rax = v4543;

    // 0x140638c89: mov r12, rdi
    r12 = v4543;

    // 0x140638c90: or rax, qword ptr [rbp - 0x60]
    rax = v4523;

    // 0x140638ca6: or rax, rsi
    rax = v4928;

    // 0x140638cb4: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2820;

    // 0x140638cb8: or rsi, r15
    rsi = v4959;

    // 0x140638cc2: or rsi, rax
    rsi = v4941;

    // 0x140638cc5: or r10, rcx
    r10 = v3997;

    // 0x140638cc8: or r10, rsi
    r10 = v4988;

    // 0x140638ccb: or r10, r8
    r10 = t77;

    // 0x140638cd8: imul rax, r10
    rax = t78;

    // 0x140638ce6: add r9, rax
    r9 = t79;

    // 0x140638ce9: mov r10, qword ptr [rbp - 0x108]
    r10 = v3910;

    // 0x140638cf0: mov rcx, r10
    rcx = v5025;

    // 0x140638cfa: sub rcx, rax
    rcx = t80;

    // 0x140638d08: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2673;

    // 0x140638d0c: mov rbx, qword ptr [rdi + 0x88]
    rbx = v2058;

    // 0x140638d1d: mov r11, rbx
    r11 = v5056;

    // 0x140638d20: xor r11, rax
    r11 = t81;

    // 0x140638d23: imul r11, rax
    r11 = t82;

    // 0x140638d27: mov rcx, r11
    rcx = v5069;

    // 0x140638d2a: shr rcx, 0x3c
    rcx = t83;

    // 0x140638d2e: mov r8, r11
    r8 = v5069;

    // 0x140638d31: shr r8, 0x20
    r8 = t84;

    // 0x140638d35: shr r8, cl
    r8 = t85;

    // 0x140638d42: mov rsi, rbx
    rsi = v5056;

    // 0x140638d45: xor rsi, rdx
    rsi = t86;

    // 0x140638d48: imul rsi, rdx
    rsi = t87;

    // 0x140638d4c: mov rcx, rsi
    rcx = v5109;

    // 0x140638d4f: shr rcx, 0x3c
    rcx = t88;

    // 0x140638d53: mov r14, rsi
    r14 = v5109;

    // 0x140638d56: shr r14, 0x20
    r14 = t89;

    // 0x140638d5a: shr r14, cl
    r14 = t90;

    // 0x140638d5d: xor r8, r11
    r8 = t91;

    // 0x140638d60: imul r8, rax
    r8 = t92;

    // 0x140638d64: xor r14, rsi
    r14 = t93;

    // 0x140638d67: imul r14, rdx
    r14 = t94;

    // 0x140638d75: mov rdx, rbx
    rdx = v5056;

    // 0x140638d78: xor rdx, rax
    rdx = t95;

    // 0x140638d7b: imul rdx, rax
    rdx = t96;

    // 0x140638d7f: mov rcx, rdx
    rcx = v5171;

    // 0x140638d82: shr rcx, 0x3c
    rcx = t97;

    // 0x140638d86: mov rsi, rdx
    rsi = v5171;

    // 0x140638d89: shr rsi, 0x20
    rsi = t98;

    // 0x140638d8d: shr rsi, cl
    rsi = t99;

    // 0x140638d90: xor rsi, rdx
    rsi = t100;

    // 0x140638d93: imul rsi, rax
    rsi = t101;

    // 0x140638da6: xor r14, r8
    r14 = t102;

    // 0x140638dba: add rax, r14
    rax = t103;

    // 0x140638dbd: xor rsi, r8
    rsi = t104;

    // 0x140638dcc: xor r14, rsi
    r14 = t105;

    // 0x140638dcf: setne cl
    rcx = t106;

    // 0x140638de3: mov rsi, rbx
    rsi = v5056;

    // 0x140638de6: xor rsi, rdx
    rsi = t107;

    // 0x140638de9: imul rsi, rdx
    rsi = t108;

    // 0x140638ded: mov rcx, rsi
    rcx = v5301;

    // 0x140638df0: shr rcx, 0x3c
    rcx = t109;

    // 0x140638df4: mov rdi, rsi
    rdi = v5301;

    // 0x140638df7: shr rdi, 0x20
    rdi = t110;

    // 0x140638dfb: shr rdi, cl
    rdi = t111;

    // 0x140638dfe: xor rdi, rsi
    rdi = t112;

    // 0x140638e01: imul rdi, rdx
    rdi = t113;

    // 0x140638e05: xor rdi, r8
    rdi = t114;

    // 0x140638e14: xor rcx, rdi
    rcx = t115;

    // 0x140638e17: setne dl
    rdx = t116;

    // 0x140638e24: or rcx, r14
    rcx = t117;

    // 0x140638e27: sete r11b
    r11 = t118;

    // 0x140638e35: mov rsi, rbx
    rsi = v5056;

    // 0x140638e38: xor rsi, rdx
    rsi = t119;

    // 0x140638e3b: imul rsi, rdx
    rsi = t120;

    // 0x140638e3f: mov rcx, rsi
    rcx = v5404;

    // 0x140638e42: shr rcx, 0x3c
    rcx = t121;

    // 0x140638e46: mov rdi, rsi
    rdi = v5404;

    // 0x140638e49: shr rdi, 0x20
    rdi = t122;

    // 0x140638e4d: shr rdi, cl
    rdi = t123;

    // 0x140638e50: xor rdi, rsi
    rdi = t124;

    // 0x140638e53: imul rdi, rdx
    rdi = t125;

    // 0x140638e57: xor rdi, r8
    rdi = t126;

    // 0x140638e69: setne dl
    rdx = t127;

    // 0x140638e78: sete cl
    rcx = t128;

    // 0x140638e7b: and ecx, r11d
    rcx = t129;

    // 0x140638e82: imul rax, rcx
    rax = t130;

    // 0x140638e86: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2850;

    // 0x140638e99: sub r8, rax
    r8 = t131;

    // 0x140638ea3: imul r8, rcx
    r8 = v5521;

    // 0x140638ea7: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4088;

    // 0x140638eab: or rcx, qword ptr [rbp - 0x40]
    rcx = t132;

    // 0x140638eaf: sete dl
    rdx = t133;

    // 0x140638eb2: and dl, sil
    rdx = t134;

    // 0x140638ebf: mov r11, r10
    r11 = v5025;

    // 0x140638ec2: xor r11, rsi
    r11 = t135;

    // 0x140638ec5: imul r11, rsi
    r11 = t136;

    // 0x140638ec9: mov rcx, r11
    rcx = v5575;

    // 0x140638ecc: shr rcx, 0x3c
    rcx = t137;

    // 0x140638ed0: mov rdi, r11
    rdi = v5575;

    // 0x140638ed3: shr rdi, 0x20
    rdi = t138;

    // 0x140638ed7: shr rdi, cl
    rdi = t139;

    // 0x140638eda: movzx ecx, dl
    rcx = t140;

    // 0x140638edd: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4190;

    // 0x140638ee1: and edx, ecx
    rdx = t141;

    // 0x140638ee7: xor rdi, r11
    rdi = t142;

    // 0x140638eea: imul rdi, rsi
    rdi = t143;

    // 0x140638eee: xor rdi, qword ptr [rbp - 0x10]
    rdi = t144;

    // 0x140638ef9: add r8, rax
    r8 = t145;

    // 0x140638efc: mov rcx, rdi
    rcx = v5640;

    // 0x140638eff: sub rcx, r8
    rcx = t146;

    // 0x140638f0c: add rax, rcx
    rax = t147;

    // 0x140638f0f: imul rax, rdx
    rax = t148;

    // 0x140638f13: add rax, r8
    rax = t149;

    // 0x140638f20: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4207;

    // 0x140638f27: xor rsi, rdx
    rsi = v5698;

    // 0x140638f2e: mov rcx, rsi
    rcx = v5709;

    // 0x140638f35: mov r8, rsi
    r8 = v5709;

    // 0x140638f5b: sub rdi, rax
    rdi = t150;

    // 0x140638f62: mov rdx, r8
    rdx = v5749;

    // 0x140638f65: sub rdx, rax
    rdx = t151;

    // 0x140638f68: sub rdx, rdi
    rdx = v5783;

    // 0x140638f75: mov r8, qword ptr [rbp - 0x48]
    r8 = v2966;

    // 0x140638f79: xor r8, rsi
    r8 = v5799;

    // 0x140638f80: mov rcx, r8
    rcx = v5810;

    // 0x140638f87: mov r10, r8
    r10 = v5810;

    // 0x140638f8a: mov r11, r8
    r11 = v5810;

    // 0x140638f9e: add r8, rdx
    r8 = t152;

    // 0x140638fb8: sub r10, rax
    r10 = t153;

    // 0x140638fbb: sub r10, rdi
    r10 = v5884;

    // 0x140638fbe: sub r10, r8
    r10 = v5892;

    // 0x140638fcb: xor r13, rdx
    r13 = t154;

    // 0x140638fce: imul r13, rdx
    r13 = t155;

    // 0x140638fd2: mov rcx, r13
    rcx = v5917;

    // 0x140638fd5: shr rcx, 0x3c
    rcx = t156;

    // 0x140638fd9: mov rsi, r13
    rsi = v5917;

    // 0x140638fdc: shr rsi, 0x20
    rsi = t157;

    // 0x140638fe0: shr rsi, cl
    rsi = t158;

    // 0x140638fed: add rcx, r10
    rcx = t159;

    // 0x140638ff0: xor rsi, r13
    rsi = t160;

    // 0x140638ff3: imul rsi, rdx
    rsi = t161;

    // 0x140638ff7: xor rsi, qword ptr [rbp - 0x70]
    rsi = t162;

    // 0x140639006: add r9, rax
    r9 = v5690;

    // 0x140639009: mov rdx, rsi
    rdx = v5967;

    // 0x14063900c: sub rdx, rax
    rdx = t163;

    // 0x14063900f: sub rdx, rdi
    rdx = v5997;

    // 0x140639012: sub rdx, r8
    rdx = v6005;

    // 0x140639019: add r9, rcx
    r9 = v5987;

    // 0x14063901c: sub rdx, rcx
    rdx = v6013;

    // 0x140639029: sub rax, r9
    rax = t164;

    // 0x140639034: sub rdx, rax
    rdx = v6033;

    // 0x140639041: add rcx, rdx
    rcx = t165;

    // 0x140639044: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2673;

    // 0x140639048: mov rdx, qword ptr [rdx]
    rdx = v2710;

    // 0x14063904f: add r9, rdx
    r9 = t166;

    // 0x140639052: add r9, rax
    r9 = v6088;

    // 0x14063905d: add r9, rcx
    r9 = v6096;

    // 0x140639067: mov r12, rbx
    r12 = v5056;

    // 0x14063906a: mov eax, r12d
    rax = t167;

    // 0x14063906d: and eax, 0x3eff95
    rax = t168;

    // 0x140639072: add eax, eax
    rax = t169;

    // 0x140639074: lea edx, [rbx - 0x41006b]
    rdx = t170;

    // 0x14063907f: and edx, ecx
    rdx = t171;

    // 0x140639081: neg eax
    rax = t172;

    // 0x140639083: lea r11d, [rbx + rax]
    r11 = t173;

    // 0x140639087: add r11d, 0xffbeff95
    r11 = t174;

    // 0x14063908e: and r11d, ecx
    r11 = t175;

    // 0x140639091: mov rsi, rbx
    rsi = v5056;

    // 0x140639094: shr rsi, 0x18
    rsi = t176;

    // 0x140639098: mov rax, rbx
    rax = v5056;

    // 0x14063909b: shr rax, 0x17
    rax = t177;

    // 0x1406390a3: mov r9d, eax
    r9 = t178;

    // 0x1406390a6: and r9d, 0xffaffca5
    r9 = t179;

    // 0x1406390b5: setb cl
    rcx = t180;

    // 0x1406390bd: seta dil
    rdi = t181;

    // 0x1406390c1: lea edx, [rcx + rsi]
    rdx = t182;

    // 0x1406390c4: add edx, 0xffd7fe52
    rdx = t183;

    // 0x1406390d1: mov ebx, edx
    rbx = t183;

    // 0x1406390d3: sub edx, r9d
    rdx = t184;

    // 0x1406390d6: sub edx, edi
    rdx = t185;

    // 0x1406390d8: mov r10d, edx
    r10 = t185;

    // 0x1406390db: shl rdx, 0x18
    rdx = t186;

    // 0x1406390df: or r11, rdx
    r11 = t187;

    // 0x1406390e7: and ebx, eax
    rbx = t188;

    // 0x1406390e9: and r10d, eax
    r10 = t189;

    // 0x1406390f2: mov r14, r12
    r14 = v6127;

    // 0x1406390f5: shr r14, 0x30
    r14 = t190;

    // 0x140639100: mov rax, r12
    rax = v6127;

    // 0x140639103: shr rax, 0x2f
    rax = t191;

    // 0x14063910e: mov edx, eax
    rdx = t192;

    // 0x140639110: and edx, 0x279f
    rdx = t193;

    // 0x140639116: mov rax, qword ptr [rbp - 8]
    rax = v2792;

    // 0x140639124: add esi, ecx
    rsi = t194;

    // 0x140639126: sub esi, r15d
    rsi = t195;

    // 0x140639129: and esi, r13d
    rsi = t196;

    // 0x140639137: sete al
    rax = t197;

    // 0x14063913a: and eax, ecx
    rax = t198;

    // 0x140639144: setb cl
    rcx = t199;

    // 0x140639147: or ecx, eax
    rcx = t200;

    // 0x140639149: add r15d, r9d
    r15 = t201;

    // 0x14063914c: add r15d, edi
    r15 = t202;

    // 0x14063914f: neg r15d
    r15 = t203;

    // 0x140639152: and r15d, r13d
    r15 = t204;

    // 0x14063915a: sete al
    rax = t205;

    // 0x14063915d: and eax, edi
    rax = t206;

    // 0x140639164: seta sil
    rsi = t207;

    // 0x140639168: or esi, eax
    rsi = t208;

    // 0x14063916a: add esi, edx
    rsi = t209;

    // 0x14063916c: add ecx, r14d
    rcx = t210;

    // 0x14063916f: sub ecx, esi
    rcx = t211;

    // 0x140639171: add ecx, 0xffff93cf
    rcx = t212;

    // 0x140639177: shl rcx, 0x30
    rcx = t213;

    // 0x140639185: and r11, rax
    r11 = t214;

    // 0x140639188: or r11, rcx
    r11 = t215;

    // 0x14063918b: mov r8, qword ptr [rbp - 0x30]
    r8 = v2673;

    // 0x14063918f: mov rdi, qword ptr [r8 + 8]
    rdi = v2048;

    // 0x14063919a: sub rdi, r11
    rdi = t216;

    // 0x14063919d: mov r13, rdi
    r13 = v6643;

    // 0x1406391a0: imul r13, qword ptr [rbp - 0x28]
    r13 = t217;

    // 0x1406391a5: add r11, r13
    r11 = t218;

    // 0x1406391a8: mov rax, qword ptr [rbp - 0x58]
    rax = v5611;

    // 0x1406391ac: or rax, qword ptr [rbp - 0x38]
    rax = t219;

    // 0x1406391be: mov rcx, qword ptr [rbp - 8]
    rcx = v2792;

    // 0x1406391c9: sub r10, r11
    r10 = t220;

    // 0x1406391d6: add r10, rdx
    r10 = t221;

    // 0x1406391d9: imul r10, rax
    r10 = t222;

    // 0x1406391dd: mov eax, r12d
    rax = t223;

    // 0x1406391e0: and eax, 0x528053
    rax = t224;

    // 0x1406391e5: add eax, eax
    rax = t225;

    // 0x1406391e7: neg eax
    rax = t226;

    // 0x1406391e9: lea esi, [r12 + rax]
    rsi = t227;

    // 0x1406391ed: add esi, 0xffd28053
    rsi = t228;

    // 0x1406391f3: lea eax, [r12 - 0x2d7fad]
    rax = t229;

    // 0x140639200: and eax, edx
    rax = t230;

    // 0x140639202: and esi, edx
    rsi = t231;

    // 0x140639204: mov r14, qword ptr [rbp - 0x10]
    r14 = v6202;

    // 0x140639208: and r14d, 0xffb3ccc9
    r14 = t232;

    // 0x14063921a: setb dl
    rdx = t233;

    // 0x140639222: seta r9b
    r9 = t234;

    // 0x140639226: mov rax, r8
    rax = v6628;

    // 0x140639229: mov r8, qword ptr [r8 + 0xe8]
    r8 = v2051;

    // 0x140639234: mov r8, qword ptr [rax + 0xf8]
    r8 = v2053;

    // 0x14063924d: mov r8, qword ptr [rax + 0x120]
    r8 = v2057;

    // 0x14063925b: mov r8, qword ptr [rax + 0x150]
    r8 = v2403;

    // 0x140639266: mov r8, qword ptr [rax + 0x170]
    r8 = v2049;

    // 0x14063927b: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3434;

    // 0x140639282: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v3836;

    // 0x14063928d: mov r8, qword ptr [rbp - 0x90]
    r8 = v6193;

    // 0x140639294: lea eax, [rdx + r8]
    rax = t235;

    // 0x140639298: add eax, 0xffd9e664
    rax = t236;

    // 0x14063929d: mov ebx, eax
    rbx = t236;

    // 0x14063929f: sub eax, r14d
    rax = t237;

    // 0x1406392a2: sub eax, r9d
    rax = t238;

    // 0x1406392a5: mov r12d, eax
    r12 = t238;

    // 0x1406392a8: shl rax, 0x18
    rax = t239;

    // 0x1406392ac: or rsi, rax
    rsi = t240;

    // 0x1406392af: add r8d, edx
    r8 = t241;

    // 0x1406392b7: and ebx, eax
    rbx = t242;

    // 0x1406392b9: and r12d, eax
    r12 = t243;

    // 0x1406392c2: mov r15, qword ptr [rbp - 0xa0]
    r15 = v6366;

    // 0x1406392c9: and r15d, 0x2b79
    r15 = t244;

    // 0x1406392d7: sub r8d, eax
    r8 = t245;

    // 0x1406392da: and r8d, r14d
    r8 = t246;

    // 0x1406392ee: sete cl
    rcx = t247;

    // 0x1406392f1: and ecx, edx
    rcx = t248;

    // 0x1406392fc: setb r14b
    r14 = t249;

    // 0x140639300: or r14d, ecx
    r14 = t250;

    // 0x140639303: add eax, dword ptr [rbp - 0x10]
    rax = t251;

    // 0x140639306: add eax, r9d
    rax = t252;

    // 0x140639309: neg eax
    rax = t253;

    // 0x140639310: and eax, ecx
    rax = t254;

    // 0x140639317: sete dl
    rdx = t255;

    // 0x14063931a: and edx, r9d
    rdx = t256;

    // 0x140639329: mov r8, qword ptr [rbp - 0xc8]
    r8 = v5039;

    // 0x140639334: seta al
    rax = t257;

    // 0x140639337: or eax, edx
    rax = t258;

    // 0x140639339: add eax, r15d
    rax = t259;

    // 0x14063933c: add r14d, dword ptr [rbp - 0x98]
    r14 = t260;

    // 0x140639343: sub r14d, eax
    r14 = t261;

    // 0x140639350: and rsi, rax
    rsi = t262;

    // 0x140639353: add r14d, 0x15bc
    r14 = t263;

    // 0x14063935a: shl r14, 0x30
    r14 = t264;

    // 0x14063935e: sub rsi, r11
    rsi = t265;

    // 0x140639361: add rsi, r14
    rsi = t266;

    // 0x140639364: add r13, r10
    r13 = t267;

    // 0x140639367: sub rdi, r13
    rdi = t268;

    // 0x140639374: imul rdx, qword ptr [rbp - 0xa8]
    rdx = t269;

    // 0x14063938a: sub rdx, r11
    rdx = t270;

    // 0x14063938d: sub r8, r11
    r8 = t271;

    // 0x140639390: lea rcx, [r11 + r10]
    rcx = t272;

    // 0x140639394: sub rsi, r10
    rsi = t273;

    // 0x140639397: sub rdx, r10
    rdx = t274;

    // 0x14063939a: sub r8, r10
    r8 = t275;

    // 0x14063939d: mov r11, qword ptr [rbp - 0xb8]
    r11 = v4959;

    // 0x1406393a8: add rcx, rsi
    rcx = v7317;

    // 0x1406393ab: sub rdi, rsi
    rdi = v7281;

    // 0x1406393ae: sub rdx, rsi
    rdx = v7327;

    // 0x1406393b1: sub r8, rsi
    r8 = v7335;

    // 0x1406393b4: mov rax, rdi
    rax = v7357;

    // 0x1406393bc: sub rdx, rax
    rdx = v7365;

    // 0x1406393c4: sub r8, rax
    r8 = v7373;

    // 0x1406393c7: add rax, rdx
    rax = v7395;

    // 0x1406393ca: sub r8, rdx
    r8 = v7399;

    // 0x1406393cd: add rcx, rax
    rcx = v7349;

    // 0x1406393d0: sub rdi, rax
    rdi = v7357;

    // 0x1406393db: add rcx, r8
    rcx = v7423;

    // 0x1406393de: sub rdi, r8
    rdi = v7431;

    // 0x1406393e9: add rdi, rcx
    rdi = v7443;

    // 0x1406393f6: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v6108;

    // 0x1406393fd: add rcx, rax
    rcx = t276;

    // 0x140639400: add rcx, 0x5874e
    rcx = t277;

    // 0x14063940e: mov rax, qword ptr [rbp - 0x30]
    rax = v2673;

    // 0x140639419: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v5468;

    // 0x140639420: or rbx, qword ptr [rbp - 0xd0]
    rbx = t278;

    // 0x140639431: mov rax, qword ptr [rbp - 0x110]
    rax = v3714;

    // 0x14063943c: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4207;

    // 0x140639443: sub rax, rdx
    rax = v7537;

    // 0x140639446: mov r14, qword ptr [rbp - 0x38]
    r14 = v5529;

    // 0x14063944a: imul rax, r14
    rax = v7545;

    // 0x14063944e: sub rcx, rdx
    rcx = v7539;

    // 0x140639454: mov r13, qword ptr [rbp - 0x58]
    r13 = v5611;

    // 0x140639458: imul rcx, r13
    rcx = t279;

    // 0x14063945c: add rcx, rax
    rcx = t280;

    // 0x14063945f: mov r15, rcx
    r15 = v7581;

    // 0x140639469: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4550;

    // 0x14063946d: mov rax, qword ptr [rbp - 0x20]
    rax = v6689;

    // 0x140639471: sub rax, rsi
    rax = t281;

    // 0x14063947e: add rax, rcx
    rax = t282;

    // 0x140639481: mov rdx, rax
    rdx = v7616;

    // 0x140639492: mov rcx, qword ptr [rbp - 0x118]
    rcx = v2863;

    // 0x140639499: mov r8, qword ptr [rbp - 0x40]
    r8 = v6900;

    // 0x14063949d: sub rcx, r8
    rcx = t283;

    // 0x1406394a0: add rcx, rax
    rcx = t284;

    // 0x1406394a3: mov r10, qword ptr [rbp - 0x28]
    r10 = v5486;

    // 0x1406394a7: mov rdi, r10
    rdi = v7655;

    // 0x1406394aa: imul rdi, rsi
    rdi = t285;

    // 0x1406394b8: imul r9, rdi
    r9 = t286;

    // 0x1406394bc: mov rsi, rdx
    rsi = v7624;

    // 0x1406394bf: add rsi, r9
    rsi = t287;

    // 0x1406394c2: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6667;

    // 0x1406394c6: imul rsi, rdx
    rsi = t288;

    // 0x1406394ce: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6913;

    // 0x1406394d2: sub rsi, r8
    rsi = t289;

    // 0x1406394d9: or rdx, r10
    rdx = t290;

    // 0x1406394dc: imul rdx, rsi
    rdx = t291;

    // 0x1406394e4: sub rcx, rdx
    rcx = t292;

    // 0x1406394f1: add rax, rcx
    rax = t293;

    // 0x140639501: mov r12, qword ptr [rbp - 0x70]
    r12 = v6848;

    // 0x140639505: imul rcx, r12
    rcx = t294;

    // 0x14063950d: mov rcx, r15
    rcx = v7589;

    // 0x140639510: neg rcx
    rcx = t295;

    // 0x14063951a: mov rdx, rcx
    rdx = v7785;

    // 0x140639528: mov rsi, qword ptr [rbp - 0x130]
    rsi = v4910;

    // 0x14063952f: mov r15, rsi
    r15 = v7821;

    // 0x140639532: or r15, r11
    r15 = v7343;

    // 0x14063954a: imul rdx, r10
    rdx = t296;

    // 0x140639558: add r10, rdx
    r10 = t297;

    // 0x14063955b: imul r10, r14
    r10 = v7855;

    // 0x140639566: sub rdx, r10
    rdx = t298;

    // 0x140639573: add r10, rdx
    r10 = t299;

    // 0x140639576: imul r10, r13
    r10 = t300;

    // 0x140639581: sub rdx, r10
    rdx = t301;

    // 0x14063958e: add r10, rdx
    r10 = t302;

    // 0x140639599: mov r8, r11
    r8 = v7343;

    // 0x14063959c: or r8, r14
    r8 = v7553;

    // 0x1406395a6: mov r10, r14
    r10 = v7553;

    // 0x1406395a9: mov rcx, rbx
    rcx = v7528;

    // 0x1406395ac: mov rax, qword ptr [rbp - 0x100]
    rax = v5364;

    // 0x1406395b3: or rcx, rax
    rcx = t303;

    // 0x1406395b6: or rcx, r8
    rcx = t304;

    // 0x1406395b9: or rcx, r13
    rcx = t305;

    // 0x1406395bc: mov r14, r13
    r14 = v7575;

    // 0x1406395bf: or rcx, rsi
    rcx = v7984;

    // 0x1406395c2: mov r11, rcx
    r11 = v7993;

    // 0x1406395c5: imul r11, r12
    r11 = t306;

    // 0x1406395d3: imul rsi, r11
    rsi = t307;

    // 0x1406395d7: add rsi, qword ptr [rbp - 8]
    rsi = t308;

    // 0x1406395ec: imul r8, rdi
    r8 = t309;

    // 0x1406395f0: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4550;

    // 0x1406395f4: add r8, rsi
    r8 = t310;

    // 0x140639608: imul r13, rsi
    r13 = t311;

    // 0x140639616: imul rsi, rdi
    rsi = t312;

    // 0x14063961a: mov rdi, rax
    rdi = v7968;

    // 0x14063961d: or rdi, r10
    rdi = t313;

    // 0x140639620: or rdi, rbx
    rdi = t314;

    // 0x140639623: sub r9, qword ptr [rbp - 0x20]
    r9 = t315;

    // 0x140639627: add r13, r9
    r13 = t316;

    // 0x14063962a: add rsi, r9
    rsi = t317;

    // 0x140639631: mov rbx, r9
    rbx = v8086;

    // 0x140639638: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6874;

    // 0x14063964a: mov r12, rdi
    r12 = v8129;

    // 0x14063966d: add r10, rdi
    r10 = v8149;

    // 0x140639674: mov r8, r14
    r8 = v7991;

    // 0x140639682: sub rdi, r10
    rdi = v8149;

    // 0x140639685: add r9, rdi
    r9 = v8182;

    // 0x14063969e: add rax, rdi
    rax = v8182;

    // 0x1406396b3: add r14, rdi
    r14 = v8182;

    // 0x1406396b6: mov r10, rcx
    r10 = v7993;

    // 0x1406396b9: mov rax, qword ptr [rbp - 0x40]
    rax = v6900;

    // 0x1406396bd: imul rcx, rax
    rcx = t318;

    // 0x1406396cb: imul rdi, rcx
    rdi = t319;

    // 0x1406396e0: imul r9, rax
    r9 = t320;

    // 0x1406396ee: imul rcx, rdi
    rcx = t321;

    // 0x1406396f2: add r9, rcx
    r9 = t322;

    // 0x1406396ff: imul r15, rax
    r15 = t323;

    // 0x140639703: add r15, rcx
    r15 = t324;

    // 0x140639706: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5226;

    // 0x14063970d: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5640;

    // 0x140639714: sub rcx, rsi
    rcx = t325;

    // 0x140639721: add rdi, rcx
    rdi = t326;

    // 0x140639724: imul rdi, r8
    rdi = t327;

    // 0x14063972f: lea rcx, [rsi + rdi]
    rcx = t328;

    // 0x140639733: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v5749;

    // 0x14063973a: sub rsi, rcx
    rsi = t329;

    // 0x140639747: add rdi, rsi
    rdi = t330;

    // 0x140639756: add rcx, rdi
    rcx = v8348;

    // 0x140639759: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v5862;

    // 0x140639760: sub rsi, rcx
    rsi = t331;

    // 0x14063976d: add rax, rsi
    rax = t332;

    // 0x14063977c: add rcx, rax
    rcx = v8385;

    // 0x140639789: sub rax, rcx
    rax = t333;

    // 0x14063978c: mov rdi, qword ptr [rbp - 0x138]
    rdi = v4928;

    // 0x14063979e: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6075;

    // 0x1406397a2: add rsi, rax
    rsi = v8463;

    // 0x1406397a5: add rcx, rsi
    rcx = t334;

    // 0x1406397b2: sub rax, rcx
    rax = t335;

    // 0x1406397b5: mov rsi, rax
    rsi = v8483;

    // 0x1406397b8: sub rdx, qword ptr [rbp - 0x10]
    rdx = v7911;

    // 0x1406397c6: add rcx, rdx
    rcx = t336;

    // 0x1406397d8: sub rdx, rcx
    rdx = v8493;

    // 0x1406397e5: add rax, rdx
    rax = t337;

    // 0x1406397e8: mov rcx, rdi
    rcx = v8446;

    // 0x1406397f6: sub rdx, rax
    rdx = v8526;

    // 0x140639803: add rax, rdx
    rax = t338;

    // 0x140639806: mov rdx, rax
    rdx = v8571;

    // 0x140639810: sub r13, rbx
    r13 = v8094;

    // 0x14063981e: mov r8, qword ptr [rbp - 0x18]
    r8 = v8102;

    // 0x140639822: sub r8, rbx
    r8 = v8615;

    // 0x140639825: sub r8, r13
    r8 = v8617;

    // 0x140639828: mov rdi, qword ptr [rbp - 0x120]
    rdi = v4870;

    // 0x140639837: mov r8, qword ptr [rbp - 0x38]
    r8 = v8198;

    // 0x14063983b: mov rax, qword ptr [rbp - 8]
    rax = v8219;

    // 0x14063983f: sub rax, r8
    rax = v8652;

    // 0x14063984a: sub r14, r8
    r14 = v8244;

    // 0x14063984d: sub r14, rax
    r14 = v8677;

    // 0x14063985f: sub r15, r9
    r15 = v8303;

    // 0x140639883: or rdi, rcx
    rdi = v8544;

    // 0x140639890: imul rax, qword ptr [rbp - 0x70]
    rax = t339;

    // 0x14063989f: imul r11, rcx
    r11 = t340;

    // 0x1406398a3: add r11, rax
    r11 = t341;

    // 0x1406398aa: add r11, qword ptr [rbp - 0x170]
    r11 = v8012;

    // 0x1406398b1: mov rax, qword ptr [rbp - 0x30]
    rax = v2673;

    // 0x1406398c6: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4207;

    // 0x1406398d1: mov r13, qword ptr [rbp - 0xd8]
    r13 = v7581;

    // 0x1406398d8: sub rcx, r13
    rcx = t342;

    // 0x1406398db: mov r8, qword ptr [rbp - 0xd0]
    r8 = v7806;

    // 0x1406398e2: sub rcx, r8
    rcx = v8832;

    // 0x1406398ea: mov r11, qword ptr [rbp - 0x180]
    r11 = v6861;

    // 0x1406398f1: imul r10, r11
    r10 = t343;

    // 0x1406398ff: imul r9, r10
    r9 = t344;

    // 0x14063990d: imul rax, r11
    rax = t345;

    // 0x14063991b: imul r10, rdx
    r10 = t346;

    // 0x14063991f: add r10, rax
    r10 = t347;

    // 0x140639922: mov rax, rsi
    rax = v8824;

    // 0x140639925: add rsi, r13
    rsi = v8830;

    // 0x140639934: mov r13, qword ptr [rbp - 0x188]
    r13 = v6887;

    // 0x14063993b: imul rax, r13
    rax = t348;

    // 0x14063993f: sub rax, rdx
    rax = v8902;

    // 0x140639942: imul rax, qword ptr [rbp - 0x28]
    rax = t349;

    // 0x140639947: add rax, rdx
    rax = v8914;

    // 0x14063994a: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v7946;

    // 0x140639951: or rbx, qword ptr [rbp - 0x58]
    rbx = t350;

    // 0x140639955: or rbx, qword ptr [rbp - 0x130]
    rbx = v8928;

    // 0x140639966: imul rdx, r13
    rdx = t351;

    // 0x14063996a: sub r13, rax
    r13 = t352;

    // 0x14063996d: imul rbx, r13
    rbx = t353;

    // 0x140639975: sub rdx, rax
    rdx = t354;

    // 0x140639978: sub rdx, rbx
    rdx = t355;

    // 0x14063997f: or rdi, qword ptr [rbp - 0x68]
    rdi = v4543;

    // 0x140639983: add rsi, r8
    rsi = v8888;

    // 0x140639986: mov r13, qword ptr [rbp - 0x110]
    r13 = v7785;

    // 0x14063998d: sub r13, r8
    r13 = v8999;

    // 0x140639990: add rsi, rcx
    rsi = v8991;

    // 0x140639993: sub r13, rcx
    r13 = v9001;

    // 0x14063999a: add r13, rsi
    r13 = v9009;

    // 0x14063999d: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2673;

    // 0x1406399b5: imul rcx, r11
    rcx = t356;

    // 0x1406399b9: add r9, rcx
    r9 = t357;

    // 0x1406399bc: add r10, r9
    r10 = v9063;

    // 0x1406399c6: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v8039;

    // 0x1406399cd: add rcx, qword ptr [rbp - 0x20]
    rcx = t358;

    // 0x1406399d1: add rcx, qword ptr [rbp - 0x150]
    rcx = v9092;

    // 0x1406399d8: add rcx, qword ptr [rbp - 0x158]
    rcx = v9100;

    // 0x1406399df: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8635;

    // 0x1406399e3: add rdi, rcx
    rdi = v9108;

    // 0x1406399ff: add r12, rcx
    r12 = v9146;

    // 0x140639a02: add r12, qword ptr [rbp - 0x100]
    r12 = v8161;

    // 0x140639a09: add r12, qword ptr [rbp - 0x38]
    r12 = v8198;

    // 0x140639a0d: add r12, qword ptr [rbp - 8]
    r12 = v8662;

    // 0x140639a11: add r14, r12
    r14 = v9174;

    // 0x140639a1b: add rax, rbx
    rax = t359;

    // 0x140639a1e: add rdx, rax
    rdx = v9201;

    // 0x140639a28: mov rax, qword ptr [rbp - 0x190]
    rax = v5211;

    // 0x140639a43: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6900;

    // 0x140639a47: imul rax, rdi
    rax = t360;

    // 0x140639a4b: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v8262;

    // 0x140639a52: add rcx, rax
    rcx = t361;

    // 0x140639a55: add rcx, qword ptr [rbp - 0x160]
    rcx = v9258;

    // 0x140639a5c: add r15, rcx
    r15 = v9266;

    // 0x140639a66: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7724;

    // 0x140639a6a: lea rax, [rdx + rdi]
    rax = t362;

    // 0x140639a6e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7698;

    // 0x140639a72: sub rcx, rdx
    rcx = t363;

    // 0x140639a75: mov rdx, qword ptr [rbp - 0x118]
    rdx = v7832;

    // 0x140639a7c: add rax, rdx
    rax = v9295;

    // 0x140639a7f: sub rcx, rdx
    rcx = v9299;

    // 0x140639a8a: add rcx, rax
    rcx = v9309;

    // 0x140639a94: mov rax, qword ptr [rbp - 0x88]
    rax = v5226;

    // 0x140639a9b: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6075;

    // 0x140639a9f: add rax, rdx
    rax = t364;

    // 0x140639aa2: add rax, qword ptr [rbp - 0xf0]
    rax = t365;

    // 0x140639aa9: add rax, qword ptr [rbp - 0xe8]
    rax = v9360;

    // 0x140639ab0: add rax, qword ptr [rbp - 0xa0]
    rax = v9368;

    // 0x140639ab7: add rax, qword ptr [rbp - 0x90]
    rax = v9376;

    // 0x140639abe: mov rcx, rax
    rcx = v9384;

    // 0x140639acb: add rax, rcx
    rax = t366;

    // 0x140639ace: add rax, qword ptr [rbp - 0x168]
    rax = v9396;

    // 0x140639ae9: add rax, qword ptr [rbp - 0x108]
    rax = t367;

    // 0x140639af7: mov r12, rsi
    r12 = v9037;

    // 0x140639b04: imul rax, qword ptr [rbp - 0x28]
    rax = t368;

    // 0x140639b09: add rax, qword ptr [rbp - 0x198]
    rax = t369;

    // 0x140639b10: add rax, qword ptr [rbp - 0xc8]
    rax = t370;

    // 0x140639b17: add rax, qword ptr [rbp - 0xc0]
    rax = t371;

    // 0x140639b1e: add rax, qword ptr [rbp - 0x10]
    rax = v9476;

    // 0x140639b22: add rax, qword ptr [rbp - 0xe0]
    rax = v9484;

    // 0x140639b29: add rax, qword ptr [rbp - 0x98]
    rax = v9492;

    // 0x140639b30: add rax, qword ptr [rbp - 0x178]
    rax = v9500;

    // 0x140639b37: mov rcx, rax
    rcx = v9508;

    // 0x140639b44: add rax, rcx
    rax = t372;

    // 0x140639b47: add rax, qword ptr [rbp - 0xf8]
    rax = t373;

    // 0x140639b55: pop rbp
    rbp = v2057;

    // 0x140471d3f: mov rsp, r12
    rsp = v9452;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7463;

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
    r9 = v8801;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9029;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9071;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9118;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v9182;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9209;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9228;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9274;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9329;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140471d4f: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t374;
    *(uint8_t*)0x7fff001fee4e = t375;
    *(uint8_t*)0x7fff001fee4d = t376;
    *(uint8_t*)0x7fff001fee4c = t377;
    *(uint8_t*)0x7fff001fee4b = t378;
    *(uint8_t*)0x7fff001fee4a = t379;
    *(uint8_t*)0x7fff001fee49 = t380;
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
    *(uint8_t*)0x7fff001fee77 = t381;
    *(uint8_t*)0x7fff001fee76 = t382;
    *(uint8_t*)0x7fff001fee75 = t383;
    *(uint8_t*)0x7fff001fee74 = t384;
    *(uint8_t*)0x7fff001fee73 = t385;
    *(uint8_t*)0x7fff001fee72 = t386;
    *(uint8_t*)0x7fff001fee71 = t387;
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
    *(uint8_t*)0x7fff001fee97 = t388;
    *(uint8_t*)0x7fff001fee96 = t389;
    *(uint8_t*)0x7fff001fee95 = t390;
    *(uint8_t*)0x7fff001fee94 = t391;
    *(uint8_t*)0x7fff001fee93 = t392;
    *(uint8_t*)0x7fff001fee92 = t393;
    *(uint8_t*)0x7fff001fee91 = t394;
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
    *(uint8_t*)0x7fff001feecf = t395;
    *(uint8_t*)0x7fff001feece = t396;
    *(uint8_t*)0x7fff001feecd = t397;
    *(uint8_t*)0x7fff001feecc = t398;
    *(uint8_t*)0x7fff001feecb = t399;
    *(uint8_t*)0x7fff001feeca = t400;
    *(uint8_t*)0x7fff001feec9 = t401;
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
    *(uint8_t*)0x7fff001fee27 = t402;
    *(uint8_t*)0x7fff001fee26 = t403;
    *(uint8_t*)0x7fff001fee25 = t404;
    *(uint8_t*)0x7fff001fee24 = t405;
    *(uint8_t*)0x7fff001fee23 = t406;
    *(uint8_t*)0x7fff001fee22 = t407;
    *(uint8_t*)0x7fff001fee21 = t408;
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
    *(uint8_t*)0x7fff001fef2f = t409;
    *(uint8_t*)0x7fff001fef2e = t410;
    *(uint8_t*)0x7fff001fef2d = t411;
    *(uint8_t*)0x7fff001fef2c = t412;
    *(uint8_t*)0x7fff001fef2b = t413;
    *(uint8_t*)0x7fff001fef2a = t414;
    *(uint8_t*)0x7fff001fef29 = t415;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t416;
    *(uint8_t*)0x7fff001fef3e = t417;
    *(uint8_t*)0x7fff001fef3d = t418;
    *(uint8_t*)0x7fff001fef3c = t419;
    *(uint8_t*)0x7fff001fef3b = t420;
    *(uint8_t*)0x7fff001fef3a = t421;
    *(uint8_t*)0x7fff001fef39 = t422;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t423;
    *(uint8_t*)0x7fff001fef46 = t424;
    *(uint8_t*)0x7fff001fef45 = t425;
    *(uint8_t*)0x7fff001fef44 = t426;
    *(uint8_t*)0x7fff001fef43 = t427;
    *(uint8_t*)0x7fff001fef42 = t428;
    *(uint8_t*)0x7fff001fef41 = t429;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t430;
    *(uint8_t*)0x7fff001fef66 = t431;
    *(uint8_t*)0x7fff001fef65 = t432;
    *(uint8_t*)0x7fff001fef64 = t433;
    *(uint8_t*)0x7fff001fef63 = t434;
    *(uint8_t*)0x7fff001fef62 = t435;
    *(uint8_t*)0x7fff001fef61 = t436;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t437;
    *(uint8_t*)0x7fff001fef96 = t438;
    *(uint8_t*)0x7fff001fef95 = t439;
    *(uint8_t*)0x7fff001fef94 = t440;
    *(uint8_t*)0x7fff001fef93 = t441;
    *(uint8_t*)0x7fff001fef92 = t442;
    *(uint8_t*)0x7fff001fef91 = t443;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t444;
    *(uint8_t*)0x7fff001fef9e = t445;
    *(uint8_t*)0x7fff001fef9d = t446;
    *(uint8_t*)0x7fff001fef9c = t447;
    *(uint8_t*)0x7fff001fef9b = t448;
    *(uint8_t*)0x7fff001fef9a = t449;
    *(uint8_t*)0x7fff001fef99 = t450;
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
    *(uint8_t*)0x7fff001fefb7 = t451;
    *(uint8_t*)0x7fff001fefb6 = t452;
    *(uint8_t*)0x7fff001fefb5 = t453;
    *(uint8_t*)0x7fff001fefb4 = t454;
    *(uint8_t*)0x7fff001fefb3 = t455;
    *(uint8_t*)0x7fff001fefb2 = t456;
    *(uint8_t*)0x7fff001fefb1 = t457;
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

    // 0x140471bec: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401a7236: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401a7247: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1406385ac: push rbp
    *(uint8_t*)0x7fff001fee37 = t430;
    *(uint8_t*)0x7fff001fee36 = t431;
    *(uint8_t*)0x7fff001fee35 = t432;
    *(uint8_t*)0x7fff001fee34 = t433;
    *(uint8_t*)0x7fff001fee33 = t434;
    *(uint8_t*)0x7fff001fee32 = t435;
    *(uint8_t*)0x7fff001fee31 = t436;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1406385d8: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x16a79f8c4d04df59;

    // 0x1406385de: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2820;

    // 0x1406385ee: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x16a79f8c4d04df5a;

    // 0x1406385f4: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2850;

    // 0x14063860d: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2792;

    // 0x140638631: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xfeeef50f8bf8ebe0;

    // 0x140638637: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2924;

    // 0x1406386e3: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2966;

    // 0x140638706: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v3076;

    // 0x140638759: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140638766: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3271;

    // 0x14063879c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa9d78c49cf21ec78;

    // 0x1406387a5: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3352;

    // 0x1406387b6: mov qword ptr [rbp - 0x118], r13
    *(uint64_t*)0x7fff001fed18 = v2863;

    // 0x1406387dd: mov qword ptr [rbp - 0xf8], r11
    *(uint64_t*)0x7fff001fed38 = v3434;

    // 0x14063888a: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140638894: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406388ac: mov qword ptr [rbp - 0x110], r9
    *(uint64_t*)0x7fff001fed20 = v3714;

    // 0x1406388bb: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x1;
    *(uint8_t*)0x7fff001fec9b = 0x40;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x3d;
    *(uint64_t*)0x7fff001fec98 = v3732;

    // 0x140638917: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v3836;

    // 0x140638997: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t458;
    *(uint8_t*)0x7fff001fedf6 = t459;
    *(uint8_t*)0x7fff001fedf5 = t460;
    *(uint8_t*)0x7fff001fedf4 = t461;
    *(uint8_t*)0x7fff001fedf3 = t462;
    *(uint8_t*)0x7fff001fedf2 = t463;
    *(uint8_t*)0x7fff001fedf1 = t464;
    *(uint64_t*)0x7fff001fedf0 = v3979;

    // 0x1406389ac: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t465;
    *(uint8_t*)0x7fff001fed2e = t466;
    *(uint8_t*)0x7fff001fed2d = t467;
    *(uint8_t*)0x7fff001fed2c = t468;
    *(uint8_t*)0x7fff001fed2b = t469;
    *(uint8_t*)0x7fff001fed2a = t470;
    *(uint8_t*)0x7fff001fed29 = t471;
    *(uint64_t*)0x7fff001fed28 = v3910;

    // 0x1406389d5: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t472;
    *(uint8_t*)0x7fff001fee26 = t473;
    *(uint8_t*)0x7fff001fee25 = t474;
    *(uint8_t*)0x7fff001fee24 = t475;
    *(uint8_t*)0x7fff001fee23 = t476;
    *(uint8_t*)0x7fff001fee22 = t477;
    *(uint8_t*)0x7fff001fee21 = t478;
    *(uint64_t*)0x7fff001fee20 = v3959;

    // 0x1406389e9: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t479;
    *(uint8_t*)0x7fff001fedb6 = t480;
    *(uint8_t*)0x7fff001fedb5 = t481;
    *(uint8_t*)0x7fff001fedb4 = t482;
    *(uint8_t*)0x7fff001fedb3 = t483;
    *(uint8_t*)0x7fff001fedb2 = t484;
    *(uint8_t*)0x7fff001fedb1 = t485;
    *(uint64_t*)0x7fff001fedb0 = v4088;

    // 0x140638a2f: cmp r9, rcx
    *(bytes<0>*)<sym> = t486;

    // 0x140638a35: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4190;

    // 0x140638a75: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x140638aaf: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4207;

    // 0x140638ae5: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v4307;

    // 0x140638b4b: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4523;

    // 0x140638b5c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t487;
    *(uint8_t*)0x7fff001fee1e = t488;
    *(uint8_t*)0x7fff001fee1d = t489;
    *(uint8_t*)0x7fff001fee1c = t490;
    *(uint8_t*)0x7fff001fee1b = t491;
    *(uint8_t*)0x7fff001fee1a = t492;
    *(uint8_t*)0x7fff001fee19 = t493;
    *(uint64_t*)0x7fff001fee18 = v4550;

    // 0x140638c0c: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = t494;
    *(uint8_t*)0x7fff001fedc6 = t495;
    *(uint8_t*)0x7fff001fedc5 = t496;
    *(uint8_t*)0x7fff001fedc4 = t497;
    *(uint8_t*)0x7fff001fedc3 = t498;
    *(uint8_t*)0x7fff001fedc2 = t499;
    *(uint8_t*)0x7fff001fedc1 = t500;
    *(uint64_t*)0x7fff001fedc0 = v4658;

    // 0x140638c6c: cmp r12, rcx
    *(bytes<0>*)<sym> = t501;

    // 0x140638c7c: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4870;

    // 0x140638c8c: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4543;

    // 0x140638c94: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4910;

    // 0x140638c9f: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4928;

    // 0x140638ca9: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v4941;

    // 0x140638cbb: mov qword ptr [rbp - 0xb8], r15
    *(uint64_t*)0x7fff001fed78 = v4959;

    // 0x140638d01: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v5039;

    // 0x140638d9f: mov qword ptr [rbp - 0x190], r9
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v5211;

    // 0x140638da9: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t502;
    *(uint8_t*)0x7fff001fedae = t503;
    *(uint8_t*)0x7fff001fedad = t504;
    *(uint8_t*)0x7fff001fedac = t505;
    *(uint8_t*)0x7fff001fedab = t506;
    *(uint8_t*)0x7fff001fedaa = t507;
    *(uint8_t*)0x7fff001feda9 = t508;
    *(uint64_t*)0x7fff001feda8 = v5226;

    // 0x140638dd2: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v5277;

    // 0x140638e1a: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v5364;

    // 0x140638e66: cmp rdi, rcx
    *(bytes<0>*)<sym> = t509;

    // 0x140638e6c: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v5468;

    // 0x140638e7b: and ecx, r11d
    *(bytes<0>*)<sym> = t510;

    // 0x140638e7e: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t511;
    *(uint8_t*)0x7fff001fee0e = t512;
    *(uint8_t*)0x7fff001fee0d = t513;
    *(uint8_t*)0x7fff001fee0c = t514;
    *(uint8_t*)0x7fff001fee0b = t515;
    *(uint8_t*)0x7fff001fee0a = t516;
    *(uint8_t*)0x7fff001fee09 = t517;
    *(uint64_t*)0x7fff001fee08 = v5486;

    // 0x140638e9f: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5529;

    // 0x140638eda: movzx ecx, dl
    *(bytes<0>*)<sym> = t518;
    *(bytes<0>*)<sym> = t519;

    // 0x140638ee1: and edx, ecx
    *(bytes<0>*)<sym> = t520;

    // 0x140638ee3: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t521;
    *(uint8_t*)0x7fff001fedde = t522;
    *(uint8_t*)0x7fff001feddd = t523;
    *(uint8_t*)0x7fff001feddc = t524;
    *(uint8_t*)0x7fff001feddb = t525;
    *(uint8_t*)0x7fff001fedda = t526;
    *(uint8_t*)0x7fff001fedd9 = t527;
    *(uint64_t*)0x7fff001fedd8 = v5611;

    // 0x140638ef2: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t528;
    *(uint8_t*)0x7fff001fed46 = t529;
    *(uint8_t*)0x7fff001fed45 = t530;
    *(uint8_t*)0x7fff001fed44 = t531;
    *(uint8_t*)0x7fff001fed43 = t532;
    *(uint8_t*)0x7fff001fed42 = t533;
    *(uint8_t*)0x7fff001fed41 = t534;
    *(uint64_t*)0x7fff001fed40 = v5640;

    // 0x140638f4a: mov qword ptr [rbp - 0xe8], r8
    *(uint64_t*)0x7fff001fed48 = v5749;

    // 0x140638fac: mov qword ptr [rbp - 0xe0], r10
    *(uint64_t*)0x7fff001fed50 = v5862;

    // 0x140638ffb: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t535;
    *(uint8_t*)0x7fff001fed2e = t536;
    *(uint8_t*)0x7fff001fed2d = t537;
    *(uint8_t*)0x7fff001fed2c = t538;
    *(uint8_t*)0x7fff001fed2b = t539;
    *(uint8_t*)0x7fff001fed2a = t540;
    *(uint8_t*)0x7fff001fed29 = t541;
    *(uint64_t*)0x7fff001fed28 = v5967;

    // 0x14063904b: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x4e;
    *(uint8_t*)0x7fff001fedb6 = 0x4;
    *(uint8_t*)0x7fff001fedb5 = 0x2c;
    *(uint8_t*)0x7fff001fedb4 = 0x5d;
    *(uint8_t*)0x7fff001fedb3 = 0xa0;
    *(uint8_t*)0x7fff001fedb2 = 0xc0;
    *(uint8_t*)0x7fff001fedb1 = 0x10;
    *(uint64_t*)0x7fff001fedb0 = v6075;

    // 0x140639060: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t542;
    *(uint8_t*)0x7fff001fed86 = t543;
    *(uint8_t*)0x7fff001fed85 = t544;
    *(uint8_t*)0x7fff001fed84 = t545;
    *(uint8_t*)0x7fff001fed83 = t546;
    *(uint8_t*)0x7fff001fed82 = t547;
    *(uint8_t*)0x7fff001fed81 = t548;
    *(uint64_t*)0x7fff001fed80 = v6108;

    // 0x14063906a: mov eax, r12d
    *(bytes<0>*)<sym> = t549;

    // 0x14063906d: and eax, 0x3eff95
    *(bytes<0>*)<sym> = t550;

    // 0x140639072: add eax, eax
    *(bytes<0>*)<sym> = t551;

    // 0x140639074: lea edx, [rbx - 0x41006b]
    *(bytes<0>*)<sym> = t552;

    // 0x14063907f: and edx, ecx
    *(bytes<0>*)<sym> = t553;

    // 0x140639081: neg eax
    *(bytes<0>*)<sym> = t554;

    // 0x140639083: lea r11d, [rbx + rax]
    *(bytes<0>*)<sym> = t555;

    // 0x140639087: add r11d, 0xffbeff95
    *(bytes<0>*)<sym> = t556;

    // 0x14063908e: and r11d, ecx
    *(bytes<0>*)<sym> = t557;

    // 0x14063909f: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t558;
    *(uint8_t*)0x7fff001fee26 = t559;
    *(uint8_t*)0x7fff001fee25 = t560;
    *(uint8_t*)0x7fff001fee24 = t561;
    *(uint8_t*)0x7fff001fee23 = t562;
    *(uint8_t*)0x7fff001fee22 = t563;
    *(uint8_t*)0x7fff001fee21 = t564;
    *(uint64_t*)0x7fff001fee20 = v6202;

    // 0x1406390a3: mov r9d, eax
    *(bytes<0>*)<sym> = t565;

    // 0x1406390a6: and r9d, 0xffaffca5
    *(bytes<0>*)<sym> = t566;

    // 0x1406390af: cmp edx, 0xbeff95
    *(bytes<0>*)<sym> = t567;

    // 0x1406390ba: cmp r11d, edx
    *(bytes<0>*)<sym> = t568;

    // 0x1406390c1: lea edx, [rcx + rsi]
    *(bytes<0>*)<sym> = t569;

    // 0x1406390c4: add edx, 0xffd7fe52
    *(bytes<0>*)<sym> = t570;

    // 0x1406390ca: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t571;
    *(uint8_t*)0x7fff001feda6 = t572;
    *(uint8_t*)0x7fff001feda5 = t573;
    *(uint8_t*)0x7fff001feda4 = t574;
    *(uint8_t*)0x7fff001feda3 = t575;
    *(uint8_t*)0x7fff001feda2 = t576;
    *(uint8_t*)0x7fff001feda1 = t577;
    *(uint64_t*)0x7fff001feda0 = v6193;

    // 0x1406390d3: sub edx, r9d
    *(bytes<0>*)<sym> = t578;

    // 0x1406390d6: sub edx, edi
    *(bytes<0>*)<sym> = t579;

    // 0x1406390e7: and ebx, eax
    *(bytes<0>*)<sym> = t580;

    // 0x1406390e9: and r10d, eax
    *(bytes<0>*)<sym> = t581;

    // 0x1406390f9: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = t582;
    *(uint8_t*)0x7fff001fed9e = t583;
    *(uint8_t*)0x7fff001fed9d = t584;
    *(uint8_t*)0x7fff001fed9c = t585;
    *(uint8_t*)0x7fff001fed9b = t586;
    *(uint8_t*)0x7fff001fed9a = t587;
    *(uint8_t*)0x7fff001fed99 = t588;
    *(uint64_t*)0x7fff001fed98 = v6346;

    // 0x140639107: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t589;
    *(uint8_t*)0x7fff001fed96 = t590;
    *(uint8_t*)0x7fff001fed95 = t591;
    *(uint8_t*)0x7fff001fed94 = t592;
    *(uint8_t*)0x7fff001fed93 = t593;
    *(uint8_t*)0x7fff001fed92 = t594;
    *(uint8_t*)0x7fff001fed91 = t595;
    *(uint64_t*)0x7fff001fed90 = v6366;

    // 0x14063910e: mov edx, eax
    *(bytes<0>*)<sym> = t596;

    // 0x140639110: and edx, 0x279f
    *(bytes<0>*)<sym> = t597;

    // 0x140639124: add esi, ecx
    *(bytes<0>*)<sym> = t598;

    // 0x140639126: sub esi, r15d
    *(bytes<0>*)<sym> = t599;

    // 0x140639129: and esi, r13d
    *(bytes<0>*)<sym> = t600;

    // 0x140639134: cmp esi, r8d
    *(bytes<0>*)<sym> = t601;

    // 0x14063913a: and eax, ecx
    *(bytes<0>*)<sym> = t602;

    // 0x14063913e: cmp ebx, 0xd7fe52
    *(bytes<0>*)<sym> = t603;

    // 0x140639147: or ecx, eax
    *(bytes<0>*)<sym> = t604;

    // 0x140639149: add r15d, r9d
    *(bytes<0>*)<sym> = t605;

    // 0x14063914c: add r15d, edi
    *(bytes<0>*)<sym> = t606;

    // 0x14063914f: neg r15d
    *(bytes<0>*)<sym> = t607;

    // 0x140639152: and r15d, r13d
    *(bytes<0>*)<sym> = t608;

    // 0x140639157: cmp r15d, r8d
    *(bytes<0>*)<sym> = t609;

    // 0x14063915d: and eax, edi
    *(bytes<0>*)<sym> = t610;

    // 0x140639161: cmp r10d, ebx
    *(bytes<0>*)<sym> = t611;

    // 0x140639168: or esi, eax
    *(bytes<0>*)<sym> = t612;

    // 0x14063916a: add esi, edx
    *(bytes<0>*)<sym> = t613;

    // 0x14063916c: add ecx, r14d
    *(bytes<0>*)<sym> = t614;

    // 0x14063916f: sub ecx, esi
    *(bytes<0>*)<sym> = t615;

    // 0x140639171: add ecx, 0xffff93cf
    *(bytes<0>*)<sym> = t616;

    // 0x140639193: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t617;
    *(uint8_t*)0x7fff001fed8e = t618;
    *(uint8_t*)0x7fff001fed8d = t619;
    *(uint8_t*)0x7fff001fed8c = t620;
    *(uint8_t*)0x7fff001fed8b = t621;
    *(uint8_t*)0x7fff001fed8a = t622;
    *(uint8_t*)0x7fff001fed89 = t623;
    *(uint64_t*)0x7fff001fed88 = v6630;

    // 0x1406391b0: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t624;
    *(uint8_t*)0x7fff001fede6 = t625;
    *(uint8_t*)0x7fff001fede5 = t626;
    *(uint8_t*)0x7fff001fede4 = t627;
    *(uint8_t*)0x7fff001fede3 = t628;
    *(uint8_t*)0x7fff001fede2 = t629;
    *(uint8_t*)0x7fff001fede1 = t630;
    *(uint64_t*)0x7fff001fede0 = v6667;

    // 0x1406391c5: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v6689;

    // 0x1406391dd: mov eax, r12d
    *(bytes<0>*)<sym> = t549;

    // 0x1406391e0: and eax, 0x528053
    *(bytes<0>*)<sym> = t631;

    // 0x1406391e5: add eax, eax
    *(bytes<0>*)<sym> = t632;

    // 0x1406391e7: neg eax
    *(bytes<0>*)<sym> = t633;

    // 0x1406391e9: lea esi, [r12 + rax]
    *(bytes<0>*)<sym> = t634;

    // 0x1406391ed: add esi, 0xffd28053
    *(bytes<0>*)<sym> = t635;

    // 0x1406391f3: lea eax, [r12 - 0x2d7fad]
    *(bytes<0>*)<sym> = t636;

    // 0x140639200: and eax, edx
    *(bytes<0>*)<sym> = t637;

    // 0x140639202: and esi, edx
    *(bytes<0>*)<sym> = t638;

    // 0x140639208: and r14d, 0xffb3ccc9
    *(bytes<0>*)<sym> = t639;

    // 0x14063920f: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t640;
    *(uint8_t*)0x7fff001fee26 = t641;
    *(uint8_t*)0x7fff001fee25 = t642;
    *(uint8_t*)0x7fff001fee24 = t643;
    *(uint8_t*)0x7fff001fee23 = t644;
    *(uint8_t*)0x7fff001fee22 = t645;
    *(uint8_t*)0x7fff001fee21 = t646;
    *(uint64_t*)0x7fff001fee20 = v6794;

    // 0x140639215: cmp eax, 0xd28053
    *(bytes<0>*)<sym> = t647;

    // 0x140639220: cmp esi, eax
    *(bytes<0>*)<sym> = t648;

    // 0x140639230: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t649;
    *(uint8_t*)0x7fff001fedc6 = t650;
    *(uint8_t*)0x7fff001fedc5 = t651;
    *(uint8_t*)0x7fff001fedc4 = t652;
    *(uint8_t*)0x7fff001fedc3 = t653;
    *(uint8_t*)0x7fff001fedc2 = t654;
    *(uint8_t*)0x7fff001fedc1 = t655;
    *(uint64_t*)0x7fff001fedc0 = v6848;

    // 0x14063923b: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = t656;
    *(uint8_t*)0x7fff001fecb6 = t657;
    *(uint8_t*)0x7fff001fecb5 = t658;
    *(uint8_t*)0x7fff001fecb4 = t659;
    *(uint8_t*)0x7fff001fecb3 = t660;
    *(uint8_t*)0x7fff001fecb2 = t661;
    *(uint8_t*)0x7fff001fecb1 = t662;
    *(uint64_t*)0x7fff001fecb0 = v6861;

    // 0x140639249: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6874;

    // 0x140639254: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = t663;
    *(uint8_t*)0x7fff001fecae = t664;
    *(uint8_t*)0x7fff001fecad = t665;
    *(uint8_t*)0x7fff001fecac = t666;
    *(uint8_t*)0x7fff001fecab = t667;
    *(uint8_t*)0x7fff001fecaa = t668;
    *(uint8_t*)0x7fff001feca9 = t669;
    *(uint64_t*)0x7fff001feca8 = v6887;

    // 0x140639262: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t670;
    *(uint8_t*)0x7fff001fedf6 = t671;
    *(uint8_t*)0x7fff001fedf5 = t672;
    *(uint8_t*)0x7fff001fedf4 = t673;
    *(uint8_t*)0x7fff001fedf3 = t674;
    *(uint8_t*)0x7fff001fedf2 = t675;
    *(uint8_t*)0x7fff001fedf1 = t676;
    *(uint64_t*)0x7fff001fedf0 = v6900;

    // 0x14063926d: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t677;
    *(uint8_t*)0x7fff001fedee = t678;
    *(uint8_t*)0x7fff001feded = t679;
    *(uint8_t*)0x7fff001fedec = t680;
    *(uint8_t*)0x7fff001fedeb = t681;
    *(uint8_t*)0x7fff001fedea = t682;
    *(uint8_t*)0x7fff001fede9 = t683;
    *(uint64_t*)0x7fff001fede8 = v6913;

    // 0x140639289: mov qword ptr [rax + r8], rbx
    *(uint8_t*)0x7fff001ff00f = 0x22;
    *(uint8_t*)0x7fff001ff00e = 0xc6;
    *(uint8_t*)0x7fff001ff00d = 0xbb;
    *(uint8_t*)0x7fff001ff00c = 0xec;
    *(uint8_t*)0x7fff001ff00b = 0x4e;
    *(uint8_t*)0x7fff001ff00a = 0xfc;
    *(uint8_t*)0x7fff001ff009 = 0x25;
    *(uint64_t*)0x7fff001ff008 = v6930;

    // 0x140639294: lea eax, [rdx + r8]
    *(bytes<0>*)<sym> = t684;

    // 0x140639298: add eax, 0xffd9e664
    *(bytes<0>*)<sym> = t685;

    // 0x14063929f: sub eax, r14d
    *(bytes<0>*)<sym> = t686;

    // 0x1406392a2: sub eax, r9d
    *(bytes<0>*)<sym> = t687;

    // 0x1406392af: add r8d, edx
    *(bytes<0>*)<sym> = t688;

    // 0x1406392b7: and ebx, eax
    *(bytes<0>*)<sym> = t689;

    // 0x1406392b9: and r12d, eax
    *(bytes<0>*)<sym> = t690;

    // 0x1406392c9: and r15d, 0x2b79
    *(bytes<0>*)<sym> = t691;

    // 0x1406392d7: sub r8d, eax
    *(bytes<0>*)<sym> = t692;

    // 0x1406392da: and r8d, r14d
    *(bytes<0>*)<sym> = t693;

    // 0x1406392e5: cmp r8d, r14d
    *(bytes<0>*)<sym> = t694;

    // 0x1406392f1: and ecx, edx
    *(bytes<0>*)<sym> = t695;

    // 0x1406392f6: cmp ebx, 0xd9e664
    *(bytes<0>*)<sym> = t696;

    // 0x140639300: or r14d, ecx
    *(bytes<0>*)<sym> = t697;

    // 0x140639303: add eax, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t698;

    // 0x140639306: add eax, r9d
    *(bytes<0>*)<sym> = t699;

    // 0x140639309: neg eax
    *(bytes<0>*)<sym> = t700;

    // 0x140639310: and eax, ecx
    *(bytes<0>*)<sym> = t701;

    // 0x140639314: cmp eax, r8d
    *(bytes<0>*)<sym> = t702;

    // 0x14063931a: and edx, r9d
    *(bytes<0>*)<sym> = t703;

    // 0x14063931f: cmp r12d, ebx
    *(bytes<0>*)<sym> = t704;

    // 0x140639337: or eax, edx
    *(bytes<0>*)<sym> = t705;

    // 0x140639339: add eax, r15d
    *(bytes<0>*)<sym> = t706;

    // 0x14063933c: add r14d, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t707;

    // 0x140639343: sub r14d, eax
    *(bytes<0>*)<sym> = t708;

    // 0x140639353: add r14d, 0x15bc
    *(bytes<0>*)<sym> = t709;

    // 0x140639407: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t710;
    *(uint8_t*)0x7fff001fed3e = t711;
    *(uint8_t*)0x7fff001fed3d = t712;
    *(uint8_t*)0x7fff001fed3c = t713;
    *(uint8_t*)0x7fff001fed3b = t714;
    *(uint8_t*)0x7fff001fed3a = t715;
    *(uint8_t*)0x7fff001fed39 = t716;
    *(uint64_t*)0x7fff001fed38 = v7483;

    // 0x140639412: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = t710;
    *(uint8_t*)0x7fff001fee46 = t711;
    *(uint8_t*)0x7fff001fee45 = t712;
    *(uint8_t*)0x7fff001fee44 = t713;
    *(uint8_t*)0x7fff001fee43 = t714;
    *(uint8_t*)0x7fff001fee42 = t715;
    *(uint8_t*)0x7fff001fee41 = t716;
    *(uint64_t*)0x7fff001fee40 = v7483;

    // 0x140639415: mov qword ptr [rax + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t717;
    *(uint8_t*)0x7fff001fee4e = t718;
    *(uint8_t*)0x7fff001fee4d = t719;
    *(uint8_t*)0x7fff001fee4c = t720;
    *(uint8_t*)0x7fff001fee4b = t721;
    *(uint8_t*)0x7fff001fee4a = t722;
    *(uint8_t*)0x7fff001fee49 = t723;
    *(uint64_t*)0x7fff001fee48 = v7463;

    // 0x140639462: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t724;
    *(uint8_t*)0x7fff001fed5e = t725;
    *(uint8_t*)0x7fff001fed5d = t726;
    *(uint8_t*)0x7fff001fed5c = t727;
    *(uint8_t*)0x7fff001fed5b = t728;
    *(uint8_t*)0x7fff001fed5a = t729;
    *(uint8_t*)0x7fff001fed59 = t730;
    *(uint64_t*)0x7fff001fed58 = v7581;

    // 0x1406394ca: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t731;
    *(uint8_t*)0x7fff001fee16 = t732;
    *(uint8_t*)0x7fff001fee15 = t733;
    *(uint8_t*)0x7fff001fee14 = t734;
    *(uint8_t*)0x7fff001fee13 = t735;
    *(uint8_t*)0x7fff001fee12 = t736;
    *(uint8_t*)0x7fff001fee11 = t737;
    *(uint64_t*)0x7fff001fee10 = v7681;

    // 0x1406394d5: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t738;
    *(uint8_t*)0x7fff001fedee = t739;
    *(uint8_t*)0x7fff001feded = t740;
    *(uint8_t*)0x7fff001fedec = t741;
    *(uint8_t*)0x7fff001fedeb = t742;
    *(uint8_t*)0x7fff001fedea = t743;
    *(uint8_t*)0x7fff001fede9 = t744;
    *(uint64_t*)0x7fff001fede8 = v7698;

    // 0x1406394e0: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t745;
    *(uint8_t*)0x7fff001fede6 = t746;
    *(uint8_t*)0x7fff001fede5 = t747;
    *(uint8_t*)0x7fff001fede4 = t748;
    *(uint8_t*)0x7fff001fede3 = t749;
    *(uint8_t*)0x7fff001fede2 = t750;
    *(uint8_t*)0x7fff001fede1 = t751;
    *(uint64_t*)0x7fff001fede0 = v7724;

    // 0x140639509: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t752;
    *(uint8_t*)0x7fff001fee2e = t753;
    *(uint8_t*)0x7fff001fee2d = t754;
    *(uint8_t*)0x7fff001fee2c = t755;
    *(uint8_t*)0x7fff001fee2b = t756;
    *(uint8_t*)0x7fff001fee2a = t757;
    *(uint8_t*)0x7fff001fee29 = t758;
    *(uint64_t*)0x7fff001fee28 = v7768;

    // 0x140639513: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t759;
    *(uint8_t*)0x7fff001fed26 = t760;
    *(uint8_t*)0x7fff001fed25 = t761;
    *(uint8_t*)0x7fff001fed24 = t762;
    *(uint8_t*)0x7fff001fed23 = t763;
    *(uint8_t*)0x7fff001fed22 = t764;
    *(uint8_t*)0x7fff001fed21 = t765;
    *(uint64_t*)0x7fff001fed20 = v7785;

    // 0x140639521: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7806;

    // 0x140639539: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v7832;

    // 0x14063955f: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t766;
    *(uint8_t*)0x7fff001fed6e = t767;
    *(uint8_t*)0x7fff001fed6d = t768;
    *(uint8_t*)0x7fff001fed6c = t769;
    *(uint8_t*)0x7fff001fed6b = t770;
    *(uint8_t*)0x7fff001fed6a = t771;
    *(uint8_t*)0x7fff001fed69 = t772;
    *(uint64_t*)0x7fff001fed68 = v7863;

    // 0x14063957a: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t773;
    *(uint8_t*)0x7fff001fed76 = t774;
    *(uint8_t*)0x7fff001fed75 = t775;
    *(uint8_t*)0x7fff001fed74 = t776;
    *(uint8_t*)0x7fff001fed73 = t777;
    *(uint8_t*)0x7fff001fed72 = t778;
    *(uint8_t*)0x7fff001fed71 = t779;
    *(uint64_t*)0x7fff001fed70 = v7896;

    // 0x140639595: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7929;

    // 0x14063959f: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7946;

    // 0x1406395db: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t780;
    *(uint8_t*)0x7fff001fecc6 = t781;
    *(uint8_t*)0x7fff001fecc5 = t782;
    *(uint8_t*)0x7fff001fecc4 = t783;
    *(uint8_t*)0x7fff001fecc3 = t784;
    *(uint8_t*)0x7fff001fecc2 = t785;
    *(uint8_t*)0x7fff001fecc1 = t786;
    *(uint64_t*)0x7fff001fecc0 = v8012;

    // 0x1406395f7: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t787;
    *(uint8_t*)0x7fff001fed7e = t788;
    *(uint8_t*)0x7fff001fed7d = t789;
    *(uint8_t*)0x7fff001fed7c = t790;
    *(uint8_t*)0x7fff001fed7b = t791;
    *(uint8_t*)0x7fff001fed7a = t792;
    *(uint8_t*)0x7fff001fed79 = t793;
    *(uint64_t*)0x7fff001fed78 = v8039;

    // 0x14063962d: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t794;
    *(uint8_t*)0x7fff001fee1e = t795;
    *(uint8_t*)0x7fff001fee1d = t796;
    *(uint8_t*)0x7fff001fee1c = t797;
    *(uint8_t*)0x7fff001fee1b = t798;
    *(uint8_t*)0x7fff001fee1a = t799;
    *(uint8_t*)0x7fff001fee19 = t800;
    *(uint64_t*)0x7fff001fee18 = v8102;

    // 0x140639677: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v8161;

    // 0x14063968c: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8198;

    // 0x1406396a1: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v8219;

    // 0x1406396cf: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t801;
    *(uint8_t*)0x7fff001fed8e = t802;
    *(uint8_t*)0x7fff001fed8d = t803;
    *(uint8_t*)0x7fff001fed8c = t804;
    *(uint8_t*)0x7fff001fed8b = t805;
    *(uint8_t*)0x7fff001fed8a = t806;
    *(uint8_t*)0x7fff001fed89 = t807;
    *(uint64_t*)0x7fff001fed88 = v8262;

    // 0x140639728: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t808;
    *(uint8_t*)0x7fff001fed46 = t809;
    *(uint8_t*)0x7fff001fed45 = t810;
    *(uint8_t*)0x7fff001fed44 = t811;
    *(uint8_t*)0x7fff001fed43 = t812;
    *(uint8_t*)0x7fff001fed42 = t813;
    *(uint8_t*)0x7fff001fed41 = t814;
    *(uint64_t*)0x7fff001fed40 = v8333;

    // 0x14063974f: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8370;

    // 0x140639775: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8413;

    // 0x140639797: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8448;

    // 0x1406397d1: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8511;

    // 0x1406397ef: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8546;

    // 0x140639809: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v8123;

    // 0x140639817: mov qword ptr [rbp - 0x158], r13
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v8600;

    // 0x140639833: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8635;

    // 0x140639846: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8662;

    // 0x140639858: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v8697;

    // 0x140639866: or qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v8633;

    // 0x140639871: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v8740;

    // 0x14063987c: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v8755;

    // 0x1406398b5: mov qword ptr [rax + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t815;
    *(uint8_t*)0x7fff001fef2e = t816;
    *(uint8_t*)0x7fff001fef2d = t817;
    *(uint8_t*)0x7fff001fef2c = t818;
    *(uint8_t*)0x7fff001fef2b = t819;
    *(uint8_t*)0x7fff001fef2a = t820;
    *(uint8_t*)0x7fff001fef29 = t821;
    *(uint64_t*)0x7fff001fef28 = v8801;

    // 0x1406399a1: mov qword ptr [rsi + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t822;
    *(uint8_t*)0x7fff001fef36 = t823;
    *(uint8_t*)0x7fff001fef35 = t824;
    *(uint8_t*)0x7fff001fef34 = t825;
    *(uint8_t*)0x7fff001fef33 = t826;
    *(uint8_t*)0x7fff001fef32 = t827;
    *(uint8_t*)0x7fff001fef31 = t828;
    *(uint64_t*)0x7fff001fef30 = v9029;

    // 0x1406399bf: mov qword ptr [rsi + 0xf8], r10
    *(uint8_t*)0x7fff001fef3f = t829;
    *(uint8_t*)0x7fff001fef3e = t830;
    *(uint8_t*)0x7fff001fef3d = t831;
    *(uint8_t*)0x7fff001fef3c = t832;
    *(uint8_t*)0x7fff001fef3b = t833;
    *(uint8_t*)0x7fff001fef3a = t834;
    *(uint8_t*)0x7fff001fef39 = t835;
    *(uint64_t*)0x7fff001fef38 = v9071;

    // 0x1406399e6: mov qword ptr [rsi + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t836;
    *(uint8_t*)0x7fff001fef46 = t837;
    *(uint8_t*)0x7fff001fef45 = t838;
    *(uint8_t*)0x7fff001fef44 = t839;
    *(uint8_t*)0x7fff001fef43 = t840;
    *(uint8_t*)0x7fff001fef42 = t841;
    *(uint8_t*)0x7fff001fef41 = t842;
    *(uint64_t*)0x7fff001fef40 = v9118;

    // 0x140639a14: mov qword ptr [rsi + 0x108], r14
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v9182;

    // 0x140639a21: mov qword ptr [rsi + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t843;
    *(uint8_t*)0x7fff001fef66 = t844;
    *(uint8_t*)0x7fff001fef65 = t845;
    *(uint8_t*)0x7fff001fef64 = t846;
    *(uint8_t*)0x7fff001fef63 = t847;
    *(uint8_t*)0x7fff001fef62 = t848;
    *(uint8_t*)0x7fff001fef61 = t849;
    *(uint64_t*)0x7fff001fef60 = v9209;

    // 0x140639a2f: mov qword ptr [rsi + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9228;

    // 0x140639a5f: mov qword ptr [rsi + 0x150], r15
    *(uint8_t*)0x7fff001fef97 = t850;
    *(uint8_t*)0x7fff001fef96 = t851;
    *(uint8_t*)0x7fff001fef95 = t852;
    *(uint8_t*)0x7fff001fef94 = t853;
    *(uint8_t*)0x7fff001fef93 = t854;
    *(uint8_t*)0x7fff001fef92 = t855;
    *(uint8_t*)0x7fff001fef91 = t856;
    *(uint64_t*)0x7fff001fef90 = v9274;

    // 0x140639a8d: mov qword ptr [rsi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t857;
    *(uint8_t*)0x7fff001fefb6 = t858;
    *(uint8_t*)0x7fff001fefb5 = t859;
    *(uint8_t*)0x7fff001fefb4 = t860;
    *(uint8_t*)0x7fff001fefb3 = t861;
    *(uint8_t*)0x7fff001fefb2 = t862;
    *(uint8_t*)0x7fff001fefb1 = t863;
    *(uint64_t*)0x7fff001fefb0 = v9329;

    // 0x140639ad5: mov qword ptr [rsi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t864;
    *(uint8_t*)0x7fff001fefde = t865;
    *(uint8_t*)0x7fff001fefdd = t866;
    *(uint8_t*)0x7fff001fefdc = t867;
    *(uint8_t*)0x7fff001fefdb = t868;
    *(uint8_t*)0x7fff001fefda = t869;
    *(uint8_t*)0x7fff001fefd9 = t870;
    *(uint64_t*)0x7fff001fefd8 = v9404;

    // 0x140639af0: mov qword ptr [rsi + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t871;
    *(uint8_t*)0x7fff001fefe6 = t872;
    *(uint8_t*)0x7fff001fefe5 = t873;
    *(uint8_t*)0x7fff001fefe4 = t874;
    *(uint8_t*)0x7fff001fefe3 = t875;
    *(uint8_t*)0x7fff001fefe2 = t876;
    *(uint8_t*)0x7fff001fefe1 = t877;
    *(uint64_t*)0x7fff001fefe0 = v9433;

    // 0x140471d42: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x1d;
    *(uint64_t*)0x7fff001fee38 = 0x140471d47;

    // 0x140471d4f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x1d;
    *(uint64_t*)0x7fff001feff8 = 0x140471d53;

    // 0x22c6bbec4efc25bf: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t878;
    *(uint8_t*)0x22c6bbec4efc25bf = t878;

    // 0x22c6bbec4efc25c1: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t879;
    *(uint8_t*)0x22c6bbec4efc25bf = t879;

    // 0x22c6bbec4efc25c3: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t880;
    *(uint8_t*)0x22c6bbec4efc25bf = t880;

    // 0x22c6bbec4efc25c5: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t881;
    *(uint8_t*)0x22c6bbec4efc25bf = t881;

    // 0x22c6bbec4efc25c7: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t882;
    *(uint8_t*)0x22c6bbec4efc25bf = t882;

    // 0x22c6bbec4efc25c9: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t883;
    *(uint8_t*)0x22c6bbec4efc25bf = t883;

    // 0x22c6bbec4efc25cb: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t884;
    *(uint8_t*)0x22c6bbec4efc25bf = t884;

    // 0x22c6bbec4efc25cd: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t885;
    *(uint8_t*)0x22c6bbec4efc25bf = t885;

    // 0x22c6bbec4efc25cf: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t886;
    *(uint8_t*)0x22c6bbec4efc25bf = t886;

    // 0x22c6bbec4efc25d1: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t887;
    *(uint8_t*)0x22c6bbec4efc25bf = t887;

    // 0x22c6bbec4efc25d3: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t888;
    *(uint8_t*)0x22c6bbec4efc25bf = t888;

    // 0x22c6bbec4efc25d5: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t889;
    *(uint8_t*)0x22c6bbec4efc25bf = t889;

    // 0x22c6bbec4efc25d7: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t890;
    *(uint8_t*)0x22c6bbec4efc25bf = t890;

    // 0x22c6bbec4efc25d9: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t891;
    *(uint8_t*)0x22c6bbec4efc25bf = t891;

    // 0x22c6bbec4efc25db: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t892;
    *(uint8_t*)0x22c6bbec4efc25bf = t892;

    // 0x22c6bbec4efc25dd: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t893;
    *(uint8_t*)0x22c6bbec4efc25bf = t893;

    // 0x22c6bbec4efc25df: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t894;
    *(uint8_t*)0x22c6bbec4efc25bf = t894;

    // 0x22c6bbec4efc25e1: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t895;
    *(uint8_t*)0x22c6bbec4efc25bf = t895;

    // 0x22c6bbec4efc25e3: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t896;
    *(uint8_t*)0x22c6bbec4efc25bf = t896;

    // 0x22c6bbec4efc25e5: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t897;
    *(uint8_t*)0x22c6bbec4efc25bf = t897;

    // 0x22c6bbec4efc25e7: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t898;
    *(uint8_t*)0x22c6bbec4efc25bf = t898;

    // 0x22c6bbec4efc25e9: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t899;
    *(uint8_t*)0x22c6bbec4efc25bf = t899;

    // 0x22c6bbec4efc25eb: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t900;
    *(uint8_t*)0x22c6bbec4efc25bf = t900;

    // 0x22c6bbec4efc25ed: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t901;
    *(uint8_t*)0x22c6bbec4efc25bf = t901;

    // 0x22c6bbec4efc25ef: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t902;
    *(uint8_t*)0x22c6bbec4efc25bf = t902;

    // 0x22c6bbec4efc25f1: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t903;
    *(uint8_t*)0x22c6bbec4efc25bf = t903;

    // 0x22c6bbec4efc25f3: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t904;
    *(uint8_t*)0x22c6bbec4efc25bf = t904;

    // 0x22c6bbec4efc25f5: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t905;
    *(uint8_t*)0x22c6bbec4efc25bf = t905;

    // 0x22c6bbec4efc25f7: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t906;
    *(uint8_t*)0x22c6bbec4efc25bf = t906;

    // 0x22c6bbec4efc25f9: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t907;
    *(uint8_t*)0x22c6bbec4efc25bf = t907;

    // 0x22c6bbec4efc25fb: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t908;
    *(uint8_t*)0x22c6bbec4efc25bf = t908;

    // 0x22c6bbec4efc25fd: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t909;
    *(uint8_t*)0x22c6bbec4efc25bf = t909;

    // 0x22c6bbec4efc25ff: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t910;
    *(uint8_t*)0x22c6bbec4efc25bf = t910;

    // 0x22c6bbec4efc2601: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t911;
    *(uint8_t*)0x22c6bbec4efc25bf = t911;

    // 0x22c6bbec4efc2603: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t912;
    *(uint8_t*)0x22c6bbec4efc25bf = t912;

    // 0x22c6bbec4efc2605: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t913;
    *(uint8_t*)0x22c6bbec4efc25bf = t913;

    // 0x22c6bbec4efc2607: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t914;
    *(uint8_t*)0x22c6bbec4efc25bf = t914;

    // 0x22c6bbec4efc2609: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t915;
    *(uint8_t*)0x22c6bbec4efc25bf = t915;

    // 0x22c6bbec4efc260b: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t916;
    *(uint8_t*)0x22c6bbec4efc25bf = t916;

    // 0x22c6bbec4efc260d: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t917;
    *(uint8_t*)0x22c6bbec4efc25bf = t917;

    // 0x22c6bbec4efc260f: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t918;
    *(uint8_t*)0x22c6bbec4efc25bf = t918;

    // 0x22c6bbec4efc2611: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t919;
    *(uint8_t*)0x22c6bbec4efc25bf = t919;

    // 0x22c6bbec4efc2613: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = t920;
    *(uint8_t*)0x22c6bbec4efc25bf = t920;
```
