# Devirtualized pseudocode — chain bdll_1803d1417

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d1417` |
| seed | `0x2a668d918fa00035` |
| insns_emulated | `1748` |
| expected_insns | `795` |
| halt_reason | `cpu_fault=3 (disasm='int 0x29' va=0x1803e8ec1)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803e8ec1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1533 |
| raw mem_writes | 2011 |
| stmts after lifting | 3544 |
| constant-only writes before fold | 2236 |
| constant-only writes after fold  | 2236 |
| byte-stores coalesced | 199 |
| stmts killed by DCE | 1652 |
| CSE duplicate RHS avoided | 37 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0xeac
   rcx = 0x1803e8eb4
   rdx = 0x3babca3fd7fa782b
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001fee38
   rip = 0x1803e8ec1
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3343)
    t2 = (v4477 ^ v4475)
    t3 = (v4481 * v4475)
    t4 = (v4492 >> 0x3c)
    t5 = (v4501 >> 0x20)
    t6 = (v4503 >> (zext<64>(extract<7:0>(v4494)) & 0x3f))
    t7 = (v4510 ^ v4488)
    t8 = (v4527 * v4475)
    t9 = (v4540 ^ v4538)
   t10 = (v4542 * v4538)
   t11 = (v4553 >> 0x3c)
   t12 = (v4562 >> 0x20)
   t13 = (v4564 >> (zext<64>(extract<7:0>(v4555)) & 0x3f))
   t14 = (v4571 ^ v4549)
   t15 = (v4578 * v4538)
   t16 = (v4534 ^ v4585)
   t17 = (v4596 ^ v4589)
   t18 = (v4607 ^ v4605)
   t19 = (v4611 * v4605)
   t20 = (v4622 >> 0x3c)
   t21 = (v4631 >> 0x20)
   t22 = (v4633 >> (zext<64>(extract<7:0>(v4624)) & 0x3f))
   t23 = (v4640 ^ v4618)
   t24 = (v4647 * v4605)
   t25 = (v4654 ^ v4585)
   t26 = (v4665 ^ v4658)
   t27 = (v4667 | v4598)
   t28 = concat(0x0, ((v4731 == 1) ? 0x1 : 0x0))
   t29 = (v4737 ^ v4735)
   t30 = (v4752 * v4735)
   t31 = (v4763 >> 0x3c)
   t32 = (v4772 >> 0x20)
   t33 = (v4774 >> (zext<64>(extract<7:0>(v4765)) & 0x3f))
   t34 = (v4781 ^ v4759)
   t35 = (v4788 * v4735)
   t36 = (v4795 ^ v4585)
   t37 = concat(0x0, ((v4821 == 1) ? 0x1 : 0x0))
   t38 = (v4739 ^ v4957)
   t39 = (v4959 * v4957)
   t40 = (v4970 >> 0x3c)
   t41 = (v4979 >> 0x20)
   t42 = (v4981 >> (zext<64>(extract<7:0>(v4972)) & 0x3f))
   t43 = (v4988 ^ v4966)
   t44 = (v4995 * v4957)
   t45 = (v5002 ^ v4585)
   t46 = (v5045 + v5037)
   t47 = (v5700 - v5624)
   t48 = (v5710 + v5624)
   t49 = (v5741 - v5733)
   t50 = (v5751 + v5743)
   t51 = (v5767 + v5761)
   t52 = (v5792 - v5785)
   t53 = (v5802 + v5794)
   t54 = (v5960 - v5958)
   t55 = concat(extract<63:8>(v5714), 0x1)
   t56 = (v6087 + v5958)
   t57 = (v6131 ^ v6123)
   t58 = -(v6133)
   t59 = (v6099 + v6176)
   t60 = (v6207 + v6176)
   t61 = (v8373 ^ v8371)
   t62 = (v8375 * v8371)
   t63 = (v8386 >> 0x3c)
   t64 = (v8395 >> 0x20)
   t65 = (v8397 >> (zext<64>(extract<7:0>(v8388)) & 0x3f))
   t66 = (v8404 ^ v8382)
   t67 = (v8441 * v8371)
   t68 = (v8454 ^ v8452)
   t69 = (v8456 * v8452)
   t70 = (v8467 >> 0x3c)
   t71 = (v8476 >> 0x20)
   t72 = (v8478 >> (zext<64>(extract<7:0>(v8469)) & 0x3f))
   t73 = (v8485 ^ v8463)
   t74 = (v8492 * v8452)
   t75 = (v8499 ^ v8448)
   t76 = (v8512 ^ v8510)
   t77 = (v8514 * v8510)
   t78 = (v8525 >> 0x3c)
   t79 = (v8534 >> 0x20)
   t80 = (v8536 >> (zext<64>(extract<7:0>(v8527)) & 0x3f))
   t81 = (v8550 ^ v8503)
   t82 = (v8543 ^ v8521)
   t83 = (v8572 * v8510)
   t84 = (v8579 ^ v8448)
   t85 = (v8590 ^ v8583)
   t86 = (v8661 | v8599)
   t87 = concat(extract<63:8>(v8559), ((v8668 == 1) ? 0x1 : 0x0))
   t88 = (v8685 ^ v8672)
   t89 = (v8687 * v8672)
   t90 = (v8698 >> 0x3c)
   t91 = (v8707 >> 0x20)
   t92 = (v8709 >> (zext<64>(extract<7:0>(v8700)) & 0x3f))
   t93 = (v8716 ^ v8694)
   t94 = (v8723 * v8672)
   t95 = (v8730 ^ v8448)
   t96 = (v8748 ^ v8741)
   t97 = concat(0x0, ((v8762 == 1) ? 0x1 : 0x0))
   t98 = (v8781 ^ v8779)
   t99 = (v8783 * v8779)
  t100 = (v8794 >> 0x3c)
  t101 = (v8803 >> 0x20)
  t102 = (v8805 >> (zext<64>(extract<7:0>(v8796)) & 0x3f))
  t103 = (v8812 ^ v8790)
  t104 = (v8839 * v8779)
  t105 = (v8846 ^ v8448)
  t106 = (v8886 + v8878)
  t107 = (v8923 ^ v8919)
  t108 = (v8925 * v8919)
  t109 = (v8936 >> 0x3c)
  t110 = (v8945 >> 0x20)
  t111 = (v8947 >> (zext<64>(extract<7:0>(v8938)) & 0x3f))
  t112 = (v8954 ^ v8932)
  t113 = (v8969 * v8919)
  t114 = (v8982 ^ v8980)
  t115 = (v8984 * v8980)
  t116 = (v8995 >> 0x3c)
  t117 = (v9004 >> 0x20)
  t118 = (v9006 >> (zext<64>(extract<7:0>(v8997)) & 0x3f))
  t119 = (v9013 ^ v8991)
  t120 = (v9020 * v8980)
  t121 = (v8976 ^ v9027)
  t122 = (v9038 ^ v9031)
  t123 = (v9049 ^ v9047)
  t124 = (v9051 * v9047)
  t125 = (v9062 >> 0x3c)
  t126 = (v9071 >> 0x20)
  t127 = (v9073 >> (zext<64>(extract<7:0>(v9064)) & 0x3f))
  t128 = (v9080 ^ v9058)
  t129 = (v9087 * v9047)
  t130 = (v9094 ^ v9027)
  t131 = (v9107 ^ v9105)
  t132 = (v9111 * v9105)
  t133 = (v9122 >> 0x3c)
  t134 = (v9131 >> 0x20)
  t135 = (v9133 >> (zext<64>(extract<7:0>(v9124)) & 0x3f))
  t136 = (v9147 ^ v9098)
  t137 = (v9149 | v9040)
  t138 = (v9140 ^ v9118)
  t139 = (v9163 * v9105)
  t140 = (v9170 ^ v9027)
  t141 = (v9181 ^ v9174)
  t142 = (v9183 | v9156)
  t143 = concat(0x0, ((v9238 == 1) ? 0x1 : 0x0))
  t144 = (v9246 ^ v9244)
  t145 = (v9248 * v9244)
  t146 = (v9259 >> 0x3c)
  t147 = (v9268 >> 0x20)
  t148 = (v9270 >> (zext<64>(extract<7:0>(v9261)) & 0x3f))
  t149 = (v9277 ^ v9255)
  t150 = (v9304 * v9244)
  t151 = (v9311 ^ v9027)
  t152 = (v9353 ^ v9351)
  t153 = (v9355 * v9351)
  t154 = (v9366 >> 0x3c)
  t155 = (v9375 >> 0x20)
  t156 = (v9377 >> (zext<64>(extract<7:0>(v9368)) & 0x3f))
  t157 = (v9391 + v9343)
  t158 = (v9384 ^ v9362)
  t159 = (v9401 * v9351)
  t160 = (v9414 ^ v9412)
  t161 = (v9416 * v9412)
  t162 = (v9427 >> 0x3c)
  t163 = (v9436 >> 0x20)
  t164 = (v9438 >> (zext<64>(extract<7:0>(v9429)) & 0x3f))
  t165 = (v9445 ^ v9423)
  t166 = (v9452 * v9412)
  t167 = (v9408 ^ v9459)
  t168 = (v9470 ^ v9463)
  t169 = (v9481 ^ v9479)
  t170 = (v9483 * v9479)
  t171 = (v9494 >> 0x3c)
  t172 = (v9503 >> 0x20)
  t173 = (v9505 >> (zext<64>(extract<7:0>(v9496)) & 0x3f))
  t174 = (v9512 ^ v9490)
  t175 = (v9519 * v9479)
  t176 = (v9526 ^ v9459)
  t177 = (v9537 ^ v9530)
  t178 = (v9539 | v9472)
  t179 = concat(0x0, ((v9603 == 1) ? 0x1 : 0x0))
  t180 = (v9609 ^ v9607)
  t181 = (v9611 * v9607)
  t182 = (v9622 >> 0x3c)
  t183 = (v9631 >> 0x20)
  t184 = (v9633 >> (zext<64>(extract<7:0>(v9624)) & 0x3f))
  t185 = (v9640 ^ v9618)
  t186 = (v9654 * v9607)
  t187 = (v9661 ^ v9459)
  t188 = concat(0x0, ((v9687 == 1) ? 0x1 : 0x0))
  t189 = (v8229 ^ v9693)
  t190 = (v9695 * v9693)
  t191 = (v9706 >> 0x3c)
  t192 = (v9715 >> 0x20)
  t193 = (v9717 >> (zext<64>(extract<7:0>(v9708)) & 0x3f))
  t194 = (v9724 ^ v9702)
  t195 = (v9740 * v9693)
  t196 = (v9747 ^ v9459)
  t197 = (v9790 + v9782)
  t198 = (v9880 - v9873)
  t199 = (v9890 + v9882)
  t200 = (v9902 + v9961)
  t201 = (v10016 + v9997)
  t202 = (v10533 ^ v8244)
  t203 = (v10548 - v10541)
  t204 = (v10541 + v10592)
  t205 = (v10980 - v10607)
  t206 = (v10987 + v10971)
  t207 = (v11049 | v8552)
  t208 = zext<?>(v11060)
  t209 = (v11051 | v8592)
  t210 = concat(0x0, ((v11107 == 0) ? 0x1 : 0x0))
  t211 = concat(0x0, (((v11107 == 0) ? 0x1 : 0x0) | 0x1))
  t212 = concat(0x0, ((((v11107 == 0) ? 0x1 : 0x0) | 0x1) & 0x27))
  t213 = (v11198 * v11058)
  t214 = (v11189 + v11200)
  t215 = (v11290 + v11283)
  t216 = zext<?>(v11393)
  t217 = (v11396 * (v8231 - v11061))
  t218 = (v11403 + v11061)
  t219 = (v11428 - v11430)
  t220 = (v11440 + v11430)
  t221 = (v11463 * v11058)
  t222 = (v11058 * v11469)
  t223 = (v11638 - v11648)
  t224 = (v11658 + v11650)
  t225 = (v11650 + v9315)
  t226 = (v11688 + v11680)
  t227 = (v11702 + v11536)
  t228 = (v11722 + v11720)
  t229 = extract<63:56>(v2059)
  t230 = extract<55:48>(v2059)
  t231 = extract<47:40>(v2059)
  t232 = extract<39:32>(v2059)
  t233 = extract<31:24>(v2059)
  t234 = extract<23:16>(v2059)
  t235 = extract<15:8>(v2059)
  t236 = extract<63:56>(v2050)
  t237 = extract<55:48>(v2050)
  t238 = extract<47:40>(v2050)
  t239 = extract<39:32>(v2050)
  t240 = extract<31:24>(v2050)
  t241 = extract<23:16>(v2050)
  t242 = extract<15:8>(v2050)
  t243 = extract<63:56>(v2056)
  t244 = extract<55:48>(v2056)
  t245 = extract<47:40>(v2056)
  t246 = extract<39:32>(v2056)
  t247 = extract<31:24>(v2056)
  t248 = extract<23:16>(v2056)
  t249 = extract<15:8>(v2056)
  t250 = extract<63:56>(v2048)
  t251 = extract<55:48>(v2048)
  t252 = extract<47:40>(v2048)
  t253 = extract<39:32>(v2048)
  t254 = extract<31:24>(v2048)
  t255 = extract<23:16>(v2048)
  t256 = extract<15:8>(v2048)
  t257 = extract<63:56>(v2049)
  t258 = extract<55:48>(v2049)
  t259 = extract<47:40>(v2049)
  t260 = extract<39:32>(v2049)
  t261 = extract<31:24>(v2049)
  t262 = extract<23:16>(v2049)
  t263 = extract<15:8>(v2049)
  t264 = extract<63:56>(v2055)
  t265 = extract<55:48>(v2055)
  t266 = extract<47:40>(v2055)
  t267 = extract<39:32>(v2055)
  t268 = extract<31:24>(v2055)
  t269 = extract<23:16>(v2055)
  t270 = extract<15:8>(v2055)
  t271 = extract<63:56>(v2054)
  t272 = extract<55:48>(v2054)
  t273 = extract<47:40>(v2054)
  t274 = extract<39:32>(v2054)
  t275 = extract<31:24>(v2054)
  t276 = extract<23:16>(v2054)
  t277 = extract<15:8>(v2054)
  t278 = extract<63:56>(v2051)
  t279 = extract<55:48>(v2051)
  t280 = extract<47:40>(v2051)
  t281 = extract<39:32>(v2051)
  t282 = extract<31:24>(v2051)
  t283 = extract<23:16>(v2051)
  t284 = extract<15:8>(v2051)
  t285 = extract<63:56>(v2247)
  t286 = extract<55:48>(v2247)
  t287 = extract<47:40>(v2247)
  t288 = extract<39:32>(v2247)
  t289 = extract<31:24>(v2247)
  t290 = extract<23:16>(v2247)
  t291 = extract<15:8>(v2247)
  t292 = extract<63:56>(v2058)
  t293 = extract<55:48>(v2058)
  t294 = extract<47:40>(v2058)
  t295 = extract<39:32>(v2058)
  t296 = extract<31:24>(v2058)
  t297 = extract<23:16>(v2058)
  t298 = extract<15:8>(v2058)
  t299 = extract<63:56>(v2053)
  t300 = extract<55:48>(v2053)
  t301 = extract<47:40>(v2053)
  t302 = extract<39:32>(v2053)
  t303 = extract<31:24>(v2053)
  t304 = extract<23:16>(v2053)
  t305 = extract<15:8>(v2053)
  t306 = extract<63:56>(v2057)
  t307 = extract<55:48>(v2057)
  t308 = extract<47:40>(v2057)
  t309 = extract<39:32>(v2057)
  t310 = extract<31:24>(v2057)
  t311 = extract<23:16>(v2057)
  t312 = extract<15:8>(v2057)
  t313 = (0xe5037757 * extract<31:0>(v2247))
  t314 = extract<63:56>(v3344)
  t315 = extract<55:48>(v3344)
  t316 = extract<47:40>(v3344)
  t317 = extract<39:32>(v3344)
  t318 = extract<31:24>(v3343)
  t319 = extract<23:16>(v3343)
  t320 = extract<15:8>(v3343)
  t321 = extract<63:56>(v4609)
  t322 = extract<55:48>(v4609)
  t323 = extract<47:40>(v4609)
  t324 = extract<39:32>(v4609)
  t325 = extract<31:24>(v4609)
  t326 = extract<23:16>(v4609)
  t327 = extract<15:8>(v4609)
  t328 = (v4806 - v4813)
  t329 = extract<63:56>(v4838)
  t330 = extract<55:48>(v4838)
  t331 = extract<47:40>(v4838)
  t332 = extract<39:32>(v4838)
  t333 = extract<31:24>(v4838)
  t334 = extract<23:16>(v4838)
  t335 = extract<15:8>(v4838)
  t336 = extract<63:56>(v4864)
  t337 = extract<55:48>(v4864)
  t338 = extract<47:40>(v4864)
  t339 = extract<39:32>(v4864)
  t340 = extract<31:24>(v4864)
  t341 = extract<23:16>(v4864)
  t342 = extract<15:8>(v4864)
  t343 = extract<63:56>(v4877)
  t344 = extract<55:48>(v4877)
  t345 = extract<47:40>(v4877)
  t346 = extract<39:32>(v4877)
  t347 = extract<31:24>(v4877)
  t348 = extract<23:16>(v4877)
  t349 = extract<15:8>(v4877)
  t350 = extract<63:56>(v5714)
  t351 = extract<55:48>(v5714)
  t352 = extract<47:40>(v5714)
  t353 = extract<39:32>(v5714)
  t354 = extract<31:24>(v5714)
  t355 = extract<23:16>(v5714)
  t356 = extract<15:8>(v5714)
  t357 = extract<63:56>(v5775)
  t358 = extract<55:48>(v5775)
  t359 = extract<47:40>(v5775)
  t360 = extract<39:32>(v5775)
  t361 = extract<31:24>(v5775)
  t362 = extract<23:16>(v5775)
  t363 = extract<15:8>(v5775)
  t364 = extract<63:56>(v6091)
  t365 = extract<55:48>(v6091)
  t366 = extract<47:40>(v6091)
  t367 = extract<39:32>(v6091)
  t368 = extract<31:24>(v6091)
  t369 = extract<23:16>(v6091)
  t370 = extract<15:8>(v6091)
  t371 = extract<63:56>(v6331)
  t372 = extract<55:48>(v6331)
  t373 = extract<47:40>(v6331)
  t374 = extract<39:32>(v6331)
  t375 = extract<31:24>(v6331)
  t376 = extract<23:16>(v6331)
  t377 = extract<15:8>(v6331)
  t378 = extract<63:56>(v6667)
  t379 = extract<55:48>(v6667)
  t380 = extract<47:40>(v6667)
  t381 = extract<39:32>(v6667)
  t382 = extract<31:24>(v6667)
  t383 = extract<23:16>(v6667)
  t384 = extract<15:8>(v6667)
  t385 = extract<63:56>(v6721)
  t386 = extract<55:48>(v6721)
  t387 = extract<47:40>(v6721)
  t388 = extract<39:32>(v6721)
  t389 = extract<31:24>(v6721)
  t390 = extract<23:16>(v6721)
  t391 = extract<15:8>(v6721)
  t392 = extract<63:56>(v6673)
  t393 = extract<55:48>(v6673)
  t394 = extract<47:40>(v6673)
  t395 = extract<39:32>(v6673)
  t396 = extract<31:24>(v6673)
  t397 = extract<23:16>(v6673)
  t398 = extract<15:8>(v6673)
  t399 = extract<63:56>(v6799)
  t400 = extract<55:48>(v6799)
  t401 = extract<47:40>(v6799)
  t402 = extract<39:32>(v6799)
  t403 = extract<31:24>(v6799)
  t404 = extract<23:16>(v6799)
  t405 = extract<15:8>(v6799)
  t406 = extract<63:56>(v6701)
  t407 = extract<55:48>(v6701)
  t408 = extract<47:40>(v6701)
  t409 = extract<39:32>(v6701)
  t410 = extract<31:24>(v6701)
  t411 = extract<23:16>(v6701)
  t412 = extract<15:8>(v6701)
  t413 = extract<63:56>(v6689)
  t414 = extract<55:48>(v6689)
  t415 = extract<47:40>(v6689)
  t416 = extract<39:32>(v6689)
  t417 = extract<31:24>(v6689)
  t418 = extract<23:16>(v6689)
  t419 = extract<15:8>(v6689)
  t420 = extract<63:56>(v6693)
  t421 = extract<55:48>(v6693)
  t422 = extract<47:40>(v6693)
  t423 = extract<39:32>(v6693)
  t424 = extract<31:24>(v6693)
  t425 = extract<23:16>(v6693)
  t426 = extract<15:8>(v6693)
  t427 = extract<63:56>(v6926)
  t428 = extract<55:48>(v6926)
  t429 = extract<47:40>(v6926)
  t430 = extract<39:32>(v6926)
  t431 = extract<31:24>(v6926)
  t432 = extract<23:16>(v6926)
  t433 = extract<15:8>(v6926)
  t434 = extract<63:56>(v6695)
  t435 = extract<55:48>(v6695)
  t436 = extract<47:40>(v6695)
  t437 = extract<39:32>(v6695)
  t438 = extract<31:24>(v6695)
  t439 = extract<23:16>(v6695)
  t440 = extract<15:8>(v6695)
  t441 = extract<63:56>(v6923)
  t442 = extract<55:48>(v6923)
  t443 = extract<47:40>(v6923)
  t444 = extract<39:32>(v6923)
  t445 = extract<31:24>(v6923)
  t446 = extract<23:16>(v6923)
  t447 = extract<15:8>(v6923)
  t448 = extract<63:56>(v6709)
  t449 = extract<55:48>(v6709)
  t450 = extract<47:40>(v6709)
  t451 = extract<39:32>(v6709)
  t452 = extract<31:24>(v6709)
  t453 = extract<23:16>(v6709)
  t454 = extract<15:8>(v6709)
  t455 = extract<63:56>(v6713)
  t456 = extract<55:48>(v6713)
  t457 = extract<47:40>(v6713)
  t458 = extract<39:32>(v6713)
  t459 = extract<31:24>(v6713)
  t460 = extract<23:16>(v6713)
  t461 = extract<15:8>(v6713)
  t462 = extract<63:56>(v7087)
  t463 = extract<55:48>(v7087)
  t464 = extract<47:40>(v7087)
  t465 = extract<39:32>(v7087)
  t466 = extract<31:24>(v7087)
  t467 = extract<23:16>(v7087)
  t468 = extract<15:8>(v7087)
  t469 = extract<63:56>(v6723)
  t470 = extract<55:48>(v6723)
  t471 = extract<47:40>(v6723)
  t472 = extract<39:32>(v6723)
  t473 = extract<31:24>(v6723)
  t474 = extract<23:16>(v6723)
  t475 = extract<15:8>(v6723)
  t476 = extract<63:56>(v8177)
  t477 = extract<55:48>(v8177)
  t478 = extract<47:40>(v8177)
  t479 = extract<39:32>(v8177)
  t480 = extract<31:24>(v8177)
  t481 = extract<23:16>(v8177)
  t482 = extract<15:8>(v8177)
  t483 = extract<63:56>(v8190)
  t484 = extract<55:48>(v8190)
  t485 = extract<47:40>(v8190)
  t486 = extract<39:32>(v8190)
  t487 = extract<31:24>(v8190)
  t488 = extract<23:16>(v8190)
  t489 = extract<15:8>(v8190)
  t490 = extract<63:56>(v8231)
  t491 = extract<55:48>(v8231)
  t492 = extract<47:40>(v8231)
  t493 = extract<39:32>(v8231)
  t494 = extract<31:24>(v8231)
  t495 = extract<23:16>(v8231)
  t496 = extract<15:8>(v8231)
  t497 = extract<63:56>(v8244)
  t498 = extract<55:48>(v8244)
  t499 = extract<47:40>(v8244)
  t500 = extract<39:32>(v8244)
  t501 = extract<31:24>(v8244)
  t502 = extract<23:16>(v8244)
  t503 = extract<15:8>(v8244)
  t504 = extract<63:56>(v8552)
  t505 = extract<55:48>(v8552)
  t506 = extract<47:40>(v8552)
  t507 = extract<39:32>(v8552)
  t508 = extract<31:24>(v8552)
  t509 = extract<23:16>(v8552)
  t510 = extract<15:8>(v8552)
  t511 = extract<63:56>(v8592)
  t512 = extract<55:48>(v8592)
  t513 = extract<47:40>(v8592)
  t514 = extract<39:32>(v8592)
  t515 = extract<31:24>(v8592)
  t516 = extract<23:16>(v8592)
  t517 = extract<15:8>(v8592)
  t518 = extract<63:56>(v8257)
  t519 = extract<55:48>(v8257)
  t520 = extract<47:40>(v8257)
  t521 = extract<39:32>(v8257)
  t522 = extract<31:24>(v8257)
  t523 = extract<23:16>(v8257)
  t524 = extract<15:8>(v8257)
  t525 = extract<63:56>(v8757)
  t526 = extract<55:48>(v8757)
  t527 = extract<47:40>(v8757)
  t528 = extract<39:32>(v8757)
  t529 = extract<31:24>(v8757)
  t530 = extract<23:16>(v8757)
  t531 = extract<15:8>(v8757)
  t532 = extract<63:56>(v8850)
  t533 = extract<55:48>(v8850)
  t534 = extract<47:40>(v8850)
  t535 = extract<39:32>(v8850)
  t536 = extract<31:24>(v8850)
  t537 = extract<23:16>(v8850)
  t538 = extract<15:8>(v8850)
  t539 = extract<63:56>(v9315)
  t540 = extract<55:48>(v9315)
  t541 = extract<47:40>(v9315)
  t542 = extract<39:32>(v9315)
  t543 = extract<31:24>(v9315)
  t544 = extract<23:16>(v9315)
  t545 = extract<15:8>(v9315)
  t546 = (v9665 - v9672)
  t547 = extract<63:56>(v9965)
  t548 = extract<55:48>(v9965)
  t549 = extract<47:40>(v9965)
  t550 = extract<39:32>(v9965)
  t551 = extract<31:24>(v9965)
  t552 = extract<23:16>(v9965)
  t553 = extract<15:8>(v9965)
  t554 = extract<63:56>(v10550)
  t555 = extract<55:48>(v10550)
  t556 = extract<47:40>(v10550)
  t557 = extract<39:32>(v10550)
  t558 = extract<31:24>(v10550)
  t559 = extract<23:16>(v10550)
  t560 = extract<15:8>(v10550)
  t561 = extract<63:56>(v10592)
  t562 = extract<55:48>(v10592)
  t563 = extract<47:40>(v10592)
  t564 = extract<39:32>(v10592)
  t565 = extract<31:24>(v10592)
  t566 = extract<23:16>(v10592)
  t567 = extract<15:8>(v10592)
  t568 = extract<31:0>(v11058)
  t569 = extract<63:56>(v11061)
  t570 = extract<55:48>(v11061)
  t571 = extract<47:40>(v11061)
  t572 = extract<39:32>(v11061)
  t573 = extract<31:24>(v11058)
  t574 = extract<23:16>(v11058)
  t575 = extract<15:8>(v11058)
  t576 = extract<63:56>((v8231 - v11061))
  t577 = extract<55:48>((v8231 - v11061))
  t578 = extract<47:40>((v8231 - v11061))
  t579 = extract<39:32>((v8231 - v11061))
  t580 = extract<31:24>((v8231 - v11061))
  t581 = extract<23:16>((v8231 - v11061))
  t582 = extract<15:8>((v8231 - v11061))
  t583 = (v8231 - v11061)
  t584 = extract<63:56>(v11124)
  t585 = extract<55:48>(v11124)
  t586 = extract<47:40>(v11124)
  t587 = extract<39:32>(v11124)
  t588 = extract<31:24>(v11124)
  t589 = extract<23:16>(v11124)
  t590 = extract<15:8>(v11124)
  t591 = extract<63:56>(v11047)
  t592 = extract<55:48>(v11047)
  t593 = extract<47:40>(v11047)
  t594 = extract<39:32>(v11047)
  t595 = extract<31:24>(v11047)
  t596 = extract<23:16>(v11047)
  t597 = extract<15:8>(v11047)
  t598 = ((((v11107 == 0) ? 0x1 : 0x0) | 0x1) & 0x27)
  t599 = zext<?>(v11392)
  t600 = extract<63:56>(v11407)
  t601 = extract<55:48>(v11407)
  t602 = extract<47:40>(v11407)
  t603 = extract<39:32>(v11407)
  t604 = extract<31:24>(v11407)
  t605 = extract<23:16>(v11407)
  t606 = extract<15:8>(v11407)
  t607 = extract<63:56>(v11444)
  t608 = extract<55:48>(v11444)
  t609 = extract<47:40>(v11444)
  t610 = extract<39:32>(v11444)
  t611 = extract<31:24>(v11444)
  t612 = extract<23:16>(v11444)
  t613 = extract<15:8>(v11444)
  t614 = extract<63:56>(v11515)
  t615 = extract<55:48>(v11515)
  t616 = extract<47:40>(v11515)
  t617 = extract<39:32>(v11515)
  t618 = extract<31:24>(v11515)
  t619 = extract<23:16>(v11515)
  t620 = extract<15:8>(v11515)
  t621 = extract<63:56>(v11732)
  t622 = extract<55:48>(v11732)
  t623 = extract<47:40>(v11732)
  t624 = extract<39:32>(v11732)
  t625 = extract<31:24>(v11732)
  t626 = extract<23:16>(v11732)
  t627 = extract<15:8>(v11732)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801725ab: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180db159c: mov rbp, rsp
    rbp = v2783;

    // 0x180db15a6: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x180db15ae: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x180db15b6: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x180db15ce: mov rcx, rax
    rcx = v2807;

    // 0x180db15d1: mov rsi, rax
    rsi = v2807;

    // 0x180db15e3: mov rdx, rcx
    rdx = v2861;

    // 0x180db15ed: mov rdx, rsi
    rdx = v2835;

    // 0x180db15f0: mov r11, rsi
    r11 = v2835;

    // 0x180db161d: mov rdx, r11
    rdx = v2887;

    // 0x180db1638: btr r8, 0x3f
    r8 = v2950;

    // 0x180db163d: or r8, rax
    r8 = v2999;

    // 0x180db1686: imul rcx, rax
    rcx = v3065;

    // 0x180db1698: mov rdx, r15
    rdx = v2805;

    // 0x180db169b: xor rdx, rax
    rdx = v3088;

    // 0x180db16a2: mov rcx, rdx
    rcx = v3099;

    // 0x180db16a9: mov rsi, rdx
    rsi = v3099;

    // 0x180db16b6: mov r10, rsi
    r10 = v3128;

    // 0x180db16c3: mov rdi, r15
    rdi = v2805;

    // 0x180db16c6: xor rdi, rsi
    rdi = v3137;

    // 0x180db16cd: mov rcx, rdi
    rcx = v3148;

    // 0x180db16d4: mov rdx, rdi
    rdx = v3148;

    // 0x180db16f3: mov rsi, r15
    rsi = v2805;

    // 0x180db16f6: xor rsi, rax
    rsi = v3192;

    // 0x180db16fd: mov rcx, rsi
    rcx = v3203;

    // 0x180db1704: mov rdi, rsi
    rdi = v3203;

    // 0x180db172f: mov rdi, r15
    rdi = v2805;

    // 0x180db1732: xor rdi, rax
    rdi = v3259;

    // 0x180db1739: mov rcx, rdi
    rcx = v3270;

    // 0x180db1740: mov r9, rdi
    r9 = v3270;

    // 0x180db176e: imul eax, dword ptr [r12 + 0xf0]
    rax = t1;

    // 0x180db17a8: mov r9, r15
    r9 = v2805;

    // 0x180db17ab: xor r9, rsi
    r9 = v3403;

    // 0x180db17b2: mov rcx, r9
    rcx = v3414;

    // 0x180db17b9: mov r10, r9
    r10 = v3414;

    // 0x180db181d: mov r13, r11
    r13 = v2887;

    // 0x180db1820: mov r9, r11
    r9 = v2887;

    // 0x180db182a: mov rcx, r9
    rcx = v3543;

    // 0x180db1831: mov rdx, r9
    rdx = v3543;

    // 0x180db184f: mov rcx, r11
    rcx = v3588;

    // 0x180db1856: mov r9, r11
    r9 = v3588;

    // 0x180db185d: shr r9, cl
    r9 = v3603;

    // 0x180db1878: mov r10, r13
    r10 = v3532;

    // 0x180db1882: mov rcx, r10
    rcx = v3650;

    // 0x180db1889: mov r11, r10
    r11 = v3650;

    // 0x180db18c3: mov rbx, r14
    rbx = v2809;

    // 0x180db18d9: sub r9, rax
    r9 = v3750;

    // 0x180db18f8: mov r11, r13
    r11 = v3532;

    // 0x180db1909: mov rcx, r11
    rcx = v3806;

    // 0x180db1910: mov r14, r11
    r14 = v3806;

    // 0x180db194a: mov r11, rdi
    r11 = v3886;

    // 0x180db195b: mov rdi, r13
    rdi = v3532;

    // 0x180db1965: mov rcx, rdi
    rcx = v3917;

    // 0x180db196c: mov r10, rdi
    r10 = v3917;

    // 0x180db1980: add r9, rax
    r9 = v3493;

    // 0x180db1983: sub r10, r9
    r10 = v3957;

    // 0x180db1997: add r12, r9
    r12 = v3964;

    // 0x180db19a4: mov r9, r15
    r9 = v2805;

    // 0x180db19a7: xor r9, rsi
    r9 = v4002;

    // 0x180db19ae: mov rcx, r9
    rcx = v4013;

    // 0x180db19b5: mov rdx, r9
    rdx = v4013;

    // 0x180db19c9: mov r11, r15
    r11 = v2805;

    // 0x180db19cc: xor r11, r10
    r11 = v4042;

    // 0x180db19d3: mov rcx, r11
    rcx = v4053;

    // 0x180db19da: mov rax, r11
    rax = v4053;

    // 0x180db1a0c: mov r11, r15
    r11 = v2805;

    // 0x180db1a0f: mov r9, r15
    r9 = v2805;

    // 0x180db1a12: xor r9, rdx
    r9 = v4120;

    // 0x180db1a19: mov rcx, r9
    rcx = v4133;

    // 0x180db1a20: mov r10, r9
    r10 = v4133;

    // 0x180db1a41: mov r15, rbx
    r15 = v3730;

    // 0x180db1a5a: sub r9, r12
    r9 = v4213;

    // 0x180db1a7f: mov r10, r11
    r10 = v4122;

    // 0x180db1a82: mov r14, r11
    r14 = v4122;

    // 0x180db1a8c: xor r10, rsi
    r10 = v4260;

    // 0x180db1a93: mov rcx, r10
    rcx = v4284;

    // 0x180db1a9a: mov r11, r10
    r11 = v4284;

    // 0x180db1ad2: mov r13, rsi
    r13 = v4364;

    // 0x180db1ae6: mov rsi, r14
    rsi = v4264;

    // 0x180db1ae9: xor rsi, rdx
    rsi = v4384;

    // 0x180db1af0: mov rcx, rsi
    rcx = v4395;

    // 0x180db1af7: mov r10, rsi
    r10 = v4395;

    // 0x180db1b0f: mov rax, r10
    rax = v4435;

    // 0x180db1b12: sub rax, r12
    rax = v4453;

    // 0x180db1b15: sub rax, r9
    rax = v4455;

    // 0x180db1b18: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2673;

    // 0x180db1b1c: mov rcx, qword ptr [rcx + 0x120]
    rcx = v2058;

    // 0x180db1b2d: mov r11, rcx
    r11 = v4473;

    // 0x180db1b30: mov rbx, rcx
    rbx = v4473;

    // 0x180db1b33: xor r11, r10
    r11 = t2;

    // 0x180db1b36: imul r11, r10
    r11 = t3;

    // 0x180db1b3a: mov rcx, r11
    rcx = v4488;

    // 0x180db1b3d: shr rcx, 0x3c
    rcx = t4;

    // 0x180db1b41: mov rdx, r11
    rdx = v4488;

    // 0x180db1b44: shr rdx, 0x20
    rdx = t5;

    // 0x180db1b48: shr rdx, cl
    rdx = t6;

    // 0x180db1b58: xor rdx, r11
    rdx = t7;

    // 0x180db1b5b: imul rdx, r10
    rdx = t8;

    // 0x180db1b69: mov r11, rbx
    r11 = v4479;

    // 0x180db1b6c: xor r11, r10
    r11 = t9;

    // 0x180db1b6f: imul r11, r10
    r11 = t10;

    // 0x180db1b73: mov rcx, r11
    rcx = v4549;

    // 0x180db1b76: shr rcx, 0x3c
    rcx = t11;

    // 0x180db1b7a: mov rax, r11
    rax = v4549;

    // 0x180db1b7d: shr rax, 0x20
    rax = t12;

    // 0x180db1b81: shr rax, cl
    rax = t13;

    // 0x180db1b84: xor rax, r11
    rax = t14;

    // 0x180db1b87: imul rax, r10
    rax = t15;

    // 0x180db1b8b: xor rdx, rax
    rdx = t16;

    // 0x180db1b98: xor r10, rdx
    r10 = t17;

    // 0x180db1ba5: mov r11, rbx
    r11 = v4479;

    // 0x180db1ba8: mov r14, rbx
    r14 = v4479;

    // 0x180db1bab: xor r11, rdx
    r11 = t18;

    // 0x180db1bae: imul r11, rdx
    r11 = t19;

    // 0x180db1bb2: mov rcx, r11
    rcx = v4618;

    // 0x180db1bb5: shr rcx, 0x3c
    rcx = t20;

    // 0x180db1bb9: mov rbx, r11
    rbx = v4618;

    // 0x180db1bbc: shr rbx, 0x20
    rbx = t21;

    // 0x180db1bc0: shr rbx, cl
    rbx = t22;

    // 0x180db1bc3: xor rbx, r11
    rbx = t23;

    // 0x180db1bc6: imul rbx, rdx
    rbx = t24;

    // 0x180db1bca: xor rbx, rax
    rbx = t25;

    // 0x180db1bd7: xor rcx, rbx
    rcx = t26;

    // 0x180db1bec: add r15, r12
    r15 = v3994;

    // 0x180db1bf9: sub rdx, r15
    rdx = v4699;

    // 0x180db1c07: or rcx, r10
    rcx = t27;

    // 0x180db1c0a: sete bl
    rbx = t28;

    // 0x180db1c17: mov r11, r14
    r11 = v4609;

    // 0x180db1c1a: mov rsi, r14
    rsi = v4609;

    // 0x180db1c24: xor r11, r10
    r11 = t29;

    // 0x180db1c27: imul r11, r10
    r11 = t30;

    // 0x180db1c2b: mov rcx, r11
    rcx = v4759;

    // 0x180db1c2e: shr rcx, 0x3c
    rcx = t31;

    // 0x180db1c32: mov r14, r11
    r14 = v4759;

    // 0x180db1c35: shr r14, 0x20
    r14 = t32;

    // 0x180db1c39: shr r14, cl
    r14 = t33;

    // 0x180db1c3c: xor r14, r11
    r14 = t34;

    // 0x180db1c3f: imul r14, r10
    r14 = t35;

    // 0x180db1c46: xor r14, rax
    r14 = t36;

    // 0x180db1c56: mov r10, qword ptr [rbp - 0x38]
    r10 = v2673;

    // 0x180db1c5a: mov r14, qword ptr [r10]
    r14 = v2710;

    // 0x180db1c64: mov rcx, qword ptr [r10 + 0x38]
    rcx = v2050;

    // 0x180db1c6c: mov rcx, qword ptr [r10 + 0x50]
    rcx = v2234;

    // 0x180db1c74: mov rcx, qword ptr [r10 + 0x78]
    rcx = v2048;

    // 0x180db1c7c: mov rcx, qword ptr [r10 + 0x80]
    rcx = v2049;

    // 0x180db1c8a: mov r13, qword ptr [r10 + 0xc0]
    r13 = v2398;

    // 0x180db1ca3: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3073;

    // 0x180db1cb5: sete r8b
    r8 = t37;

    // 0x180db1cbf: mov rbx, r8
    rbx = v4937;

    // 0x180db1cd0: xor rsi, r8
    rsi = t38;

    // 0x180db1cd3: imul rsi, r8
    rsi = t39;

    // 0x180db1cd7: mov rcx, rsi
    rcx = v4966;

    // 0x180db1cda: shr rcx, 0x3c
    rcx = t40;

    // 0x180db1cde: mov r11, rsi
    r11 = v4966;

    // 0x180db1ce1: shr r11, 0x20
    r11 = t41;

    // 0x180db1ce5: shr r11, cl
    r11 = t42;

    // 0x180db1ce8: xor r11, rsi
    r11 = t43;

    // 0x180db1ceb: imul r11, r8
    r11 = t44;

    // 0x180db1cef: xor r11, rax
    r11 = t45;

    // 0x180db1cf2: sub r11, r12
    r11 = v5006;

    // 0x180db1cf5: sub r11, r9
    r11 = v5013;

    // 0x180db1cf8: sub r11, rdi
    r11 = v5021;

    // 0x180db1cfb: sub r11, rdx
    r11 = v5029;

    // 0x180db1d08: add rax, r11
    rax = t46;

    // 0x180db1d0b: add r15, r14
    r15 = v4825;

    // 0x180db1d0e: add r15, rdx
    r15 = v5055;

    // 0x180db1d15: add r15, rax
    r15 = v5063;

    // 0x180db1d3b: mov r12, qword ptr [rbp - 0x58]
    r12 = v4918;

    // 0x180db1d5c: mov r9, r12
    r9 = v5117;

    // 0x180db1d6e: mov rdx, rcx
    rdx = v5113;

    // 0x180db1d9b: mov r8, rsi
    r8 = v5254;

    // 0x180db1da5: mov r14, r12
    r14 = v5117;

    // 0x180db1db5: mov r8, rcx
    r8 = v5113;

    // 0x180db1e1b: mov r14, r10
    r14 = v5447;

    // 0x180db1e82: btr rax, 0x3f
    rax = v5464;

    // 0x180db1e8a: mov r15, qword ptr [rbp - 0x60]
    r15 = v4937;

    // 0x180db1e8e: mov r10, r15
    r10 = v5631;

    // 0x180db1e91: mov r11, qword ptr [rbp - 0x80]
    r11 = v4709;

    // 0x180db1e95: or r10, r11
    r10 = v5635;

    // 0x180db1ea2: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4340;

    // 0x180db1ebb: or rdx, r10
    rdx = v5680;

    // 0x180db1ec2: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4838;

    // 0x180db1ec6: sub rbx, rax
    rbx = t47;

    // 0x180db1ec9: imul rbx, rdx
    rbx = v5702;

    // 0x180db1ecd: add rbx, rax
    rbx = t48;

    // 0x180db1eda: mov r14, qword ptr [rbp - 0x48]
    r14 = v3730;

    // 0x180db1ee5: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4864;

    // 0x180db1ee9: sub rcx, rax
    rcx = t49;

    // 0x180db1ef6: add rdi, rcx
    rdi = t50;

    // 0x180db1ef9: imul rdi, rdx
    rdi = v5753;

    // 0x180db1f0a: add rsi, rdi
    rsi = t51;

    // 0x180db1f1a: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4877;

    // 0x180db1f21: sub rcx, rdx
    rcx = t52;

    // 0x180db1f2e: add rax, rcx
    rax = t53;

    // 0x180db1f31: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3886;

    // 0x180db1f35: or rdi, qword ptr [rbp - 0xc0]
    rdi = v3732;

    // 0x180db1f54: sub r8, rdi
    r8 = v5845;

    // 0x180db1f64: mov r13, qword ptr [rbp - 0x98]
    r13 = v4364;

    // 0x180db1f6b: mov r8, r13
    r8 = v5871;

    // 0x180db1f6e: mov r12, qword ptr [rbp - 0x50]
    r12 = v4223;

    // 0x180db1f72: or r8, r12
    r8 = v5875;

    // 0x180db1f79: sub rax, rdi
    rax = v5804;

    // 0x180db1f7c: add rdi, rdx
    rdi = v5785;

    // 0x180db1f7f: sub rax, r9
    rax = v5888;

    // 0x180db1f82: add rdi, r9
    rdi = v5896;

    // 0x180db1f96: add r8, rax
    r8 = v5922;

    // 0x180db1f99: mov rcx, r11
    rcx = v5635;

    // 0x180db1f9c: or rcx, r12
    rcx = v5875;

    // 0x180db1f9f: or rcx, r15
    rcx = v5631;

    // 0x180db1fa2: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3532;

    // 0x180db1fa9: mov r11, qword ptr [rbp - 0x90]
    r11 = v4609;

    // 0x180db1fb0: sub r11, rdi
    r11 = t54;

    // 0x180db1fb3: or rcx, r13
    rcx = v5871;

    // 0x180db1fb6: mov r15, r13
    r15 = v5871;

    // 0x180db1fc4: mov rax, qword ptr [rbp - 0xd8]
    rax = v3862;

    // 0x180db1fdc: mov rax, qword ptr [rbp - 0x28]
    rax = v5075;

    // 0x180db1fec: mov r12, qword ptr [rbp - 0x38]
    r12 = v2673;

    // 0x180db2006: setne bl
    rbx = t55;

    // 0x180db2009: or bl, r9b
    rbx = t55;

    // 0x180db200c: and bl, r10b
    rbx = t55;

    // 0x180db2012: or rsi, rcx
    rsi = v6078;

    // 0x180db2015: imul rsi, r11
    rsi = v5962;

    // 0x180db2019: add rsi, rdi
    rsi = t56;

    // 0x180db201c: mov rbx, rdi
    rbx = v5958;

    // 0x180db2041: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3344;

    // 0x180db2048: xor r10, rdi
    r10 = t57;

    // 0x180db204b: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3475;

    // 0x180db2084: add rdi, r10
    rdi = v6133;

    // 0x180db2087: sub r8, r10
    r8 = t58;

    // 0x180db2094: mov r11, qword ptr [rbp - 0xc8]
    r11 = v4122;

    // 0x180db209f: add r11, r8
    r11 = v6176;

    // 0x180db20a9: add rbx, r8
    rbx = t59;

    // 0x180db20ac: add r9, r8
    r9 = t60;

    // 0x180db20af: add r10, r8
    r10 = v6176;

    // 0x180db20b2: mov r13, qword ptr [rbp - 0x40]
    r13 = v5814;

    // 0x180db20ba: add rdi, r11
    rdi = v6168;

    // 0x180db20bd: sub rbx, r11
    rbx = v6211;

    // 0x180db20c0: sub r9, r11
    r9 = v6219;

    // 0x180db20c3: sub r10, r11
    r10 = v6227;

    // 0x180db20c6: mov rax, qword ptr [rbp - 0x50]
    rax = v4223;

    // 0x180db20ce: add rdi, rbx
    rdi = v6241;

    // 0x180db20d1: sub r9, rbx
    r9 = v6257;

    // 0x180db20d4: sub r10, rbx
    r10 = v6265;

    // 0x180db20d7: mov r11, r15
    r11 = v5977;

    // 0x180db20de: add rdi, r9
    rdi = v6279;

    // 0x180db20e1: sub r10, r9
    r10 = v6295;

    // 0x180db20e4: mov r15, qword ptr [rbp - 0x18]
    r15 = v5637;

    // 0x180db20ec: add r10, rdi
    r10 = v6309;

    // 0x180db2104: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4903;

    // 0x180db211b: or rcx, r13
    rcx = v6235;

    // 0x180db212f: add r8, rcx
    r8 = v6392;

    // 0x180db213a: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4851;

    // 0x180db213e: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4825;

    // 0x180db2167: add rdi, r8
    rdi = v6453;

    // 0x180db2198: add rdi, rsi
    rdi = v6503;

    // 0x180db219f: sub rsi, rdi
    rsi = v6148;

    // 0x180db21ac: add r8, rsi
    r8 = v6525;

    // 0x180db21b3: sub rsi, r8
    rsi = v6517;

    // 0x180db21c0: add r9, rsi
    r9 = v6547;

    // 0x180db21c7: sub rsi, r9
    rsi = v6539;

    // 0x180db21d4: add r10, rsi
    r10 = v6569;

    // 0x180db21db: add rdx, rbx
    rdx = v6419;

    // 0x180db21de: add rdx, rdi
    rdx = v6583;

    // 0x180db21e1: add rdx, r8
    rdx = v6591;

    // 0x180db21e4: add rdx, r9
    rdx = v6599;

    // 0x180db21e7: add rdx, r10
    rdx = v6607;

    // 0x180db2202: pop rbp
    rbp = v2057;

    // 0x1803d2c54: mov rsp, r12
    rsp = v6016;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5714;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5775;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5934;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6091;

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
    rax = v6331;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6400;

    // 0x180390143: pop rax
    rax = v6721;

    // 0x18039025e: pop rbx
    rbx = v6701;

    // 0x18039025f: pop rax
    rax = v6799;

    // 0x1803901b4: pop rax
    rax = v6926;

    // 0x1814cc883: mov rax, qword ptr [r12]
    rax = v7353;

    // 0x180558dac: mov rbp, rsp
    rbp = v7446;

    // 0x180558db6: mov r8, qword ptr [r12 + 0x50]
    r8 = v6910;

    // 0x180558dc2: mov r14, qword ptr [r12 + 0x198]
    r14 = v7407;

    // 0x180558df1: mov rax, qword ptr [r12 + 0xc0]
    rax = v7074;

    // 0x180558ea3: mov rcx, r8
    rcx = v7468;

    // 0x180558ec9: mov r8, qword ptr [r12 + 0x88]
    r8 = v6734;

    // 0x180558edb: mov r15, r8
    r15 = v7742;

    // 0x180558ee5: mov rcx, r15
    rcx = v7755;

    // 0x180558eec: mov rax, r15
    rax = v7755;

    // 0x180558f03: mov rdx, rcx
    rdx = v7786;

    // 0x180558f17: mov r15, r8
    r15 = v7742;

    // 0x180558f21: mov rcx, r15
    rcx = v7818;

    // 0x180558f28: mov r9, r15
    r9 = v7818;

    // 0x180558f57: mov r12, r8
    r12 = v7742;

    // 0x180558f61: mov rcx, r12
    rcx = v7897;

    // 0x180558f68: mov rax, r12
    rax = v7897;

    // 0x180558f86: mov r12, r8
    r12 = v7742;

    // 0x180558f90: mov rcx, r12
    rcx = v7955;

    // 0x180558f97: mov r13, r12
    r13 = v7955;

    // 0x180558fc5: mov rax, qword ptr [rbp - 0x18]
    rax = v7514;

    // 0x180558fd5: mov r13, qword ptr [rbp - 8]
    r13 = v7639;

    // 0x180559011: mov rcx, r8
    rcx = v8105;

    // 0x180559018: mov r12, r8
    r12 = v8105;

    // 0x180559039: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7349;

    // 0x18055903d: mov r8, qword ptr [rcx]
    r8 = v7386;

    // 0x180559047: mov rdx, qword ptr [rcx + 8]
    rdx = v6667;

    // 0x18055904f: mov rax, qword ptr [rcx + 0x38]
    rax = v6673;

    // 0x180559057: mov rax, qword ptr [rcx + 0x78]
    rax = v6733;

    // 0x18055905f: mov rax, qword ptr [rcx + 0x80]
    rax = v6683;

    // 0x18055906a: mov r15, qword ptr [rcx + 0xc8]
    r15 = v6695;

    // 0x180559071: mov rax, qword ptr [rcx + 0xf0]
    rax = v6923;

    // 0x18055907f: mov r8, qword ptr [rcx + 0x120]
    r8 = v6709;

    // 0x18055908d: mov r12, qword ptr [rcx + 0x170]
    r12 = v7087;

    // 0x1805590a4: mov rdi, rcx
    rdi = v8259;

    // 0x1805590f1: mov rbx, r12
    rbx = v8257;

    // 0x1805590f4: xor rbx, rdx
    rbx = t61;

    // 0x1805590f7: imul rbx, rdx
    rbx = t62;

    // 0x1805590fb: mov rcx, rbx
    rcx = v8382;

    // 0x1805590fe: shr rcx, 0x3c
    rcx = t63;

    // 0x180559102: mov r8, rbx
    r8 = v8382;

    // 0x180559105: shr r8, 0x20
    r8 = t64;

    // 0x180559109: shr r8, cl
    r8 = t65;

    // 0x18055910c: mov rsi, rdi
    rsi = v8294;

    // 0x18055910f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7669;

    // 0x180559118: mov rcx, qword ptr [rbp - 8]
    rcx = v7639;

    // 0x18055911c: mov rdi, qword ptr [rbp - 0x28]
    rdi = v8050;

    // 0x180559124: xor r8, rbx
    r8 = t66;

    // 0x180559127: imul r8, rdx
    r8 = t67;

    // 0x180559135: mov rdi, r12
    rdi = v8257;

    // 0x180559138: xor rdi, rsi
    rdi = t68;

    // 0x18055913b: imul rdi, rsi
    rdi = t69;

    // 0x18055913f: mov rcx, rdi
    rcx = v8463;

    // 0x180559142: shr rcx, 0x3c
    rcx = t70;

    // 0x180559146: mov rdx, rdi
    rdx = v8463;

    // 0x180559149: shr rdx, 0x20
    rdx = t71;

    // 0x18055914d: shr rdx, cl
    rdx = t72;

    // 0x180559150: xor rdx, rdi
    rdx = t73;

    // 0x180559153: imul rdx, rsi
    rdx = t74;

    // 0x180559157: xor rdx, r8
    rdx = t75;

    // 0x180559164: mov rdi, r12
    rdi = v8257;

    // 0x180559167: xor rdi, rsi
    rdi = t76;

    // 0x18055916a: imul rdi, rsi
    rdi = t77;

    // 0x18055916e: mov rcx, rdi
    rcx = v8521;

    // 0x180559171: shr rcx, 0x3c
    rcx = t78;

    // 0x180559175: mov r11, rdi
    r11 = v8521;

    // 0x180559178: shr r11, 0x20
    r11 = t79;

    // 0x18055917c: shr r11, cl
    r11 = t80;

    // 0x180559189: xor rcx, rdx
    rcx = t81;

    // 0x18055918c: mov rdx, rcx
    rdx = v8552;

    // 0x180559196: xor r11, rdi
    r11 = t82;

    // 0x180559199: imul r11, rsi
    r11 = t83;

    // 0x18055919d: xor r11, r8
    r11 = t84;

    // 0x1805591aa: xor rcx, r11
    rcx = t85;

    // 0x1805591ad: mov rsi, rcx
    rsi = v8592;

    // 0x1805591c3: mov r13, r14
    r13 = v7481;

    // 0x1805591d6: sub rdi, r10
    rdi = v8647;

    // 0x1805591dd: mov rcx, rdx
    rcx = v8559;

    // 0x1805591e0: or rcx, rsi
    rcx = t86;

    // 0x1805591e3: sete dl
    rdx = t87;

    // 0x1805591f7: mov r11, r12
    r11 = v8257;

    // 0x1805591fa: xor r11, rsi
    r11 = t88;

    // 0x1805591fd: imul r11, rsi
    r11 = t89;

    // 0x180559201: mov rcx, r11
    rcx = v8694;

    // 0x180559204: shr rcx, 0x3c
    rcx = t90;

    // 0x180559208: mov rbx, r11
    rbx = v8694;

    // 0x18055920b: shr rbx, 0x20
    rbx = t91;

    // 0x18055920f: shr rbx, cl
    rbx = t92;

    // 0x180559212: xor rbx, r11
    rbx = t93;

    // 0x180559215: imul rbx, rsi
    rbx = t94;

    // 0x18055921b: xor rbx, r8
    rbx = t95;

    // 0x18055922a: xor rdx, rbx
    rdx = t96;

    // 0x180559234: sete cl
    rcx = t97;

    // 0x180559237: mov rbx, rcx
    rbx = v8775;

    // 0x180559244: mov rsi, r12
    rsi = v8257;

    // 0x180559247: xor rsi, rdx
    rsi = t98;

    // 0x18055924a: imul rsi, rdx
    rsi = t99;

    // 0x18055924e: mov rcx, rsi
    rcx = v8790;

    // 0x180559251: shr rcx, 0x3c
    rcx = t100;

    // 0x180559255: mov r11, rsi
    r11 = v8790;

    // 0x180559258: shr r11, 0x20
    r11 = t101;

    // 0x18055925c: shr r11, cl
    r11 = t102;

    // 0x180559268: xor r11, rsi
    r11 = t103;

    // 0x18055926b: imul r11, rdx
    r11 = t104;

    // 0x18055926f: xor r11, r8
    r11 = t105;

    // 0x180559279: add rdi, r10
    rdi = v8318;

    // 0x18055927c: mov rax, r11
    rax = v8850;

    // 0x18055927f: sub rax, rdi
    rax = v8876;

    // 0x18055928c: add r9, rax
    r9 = t106;

    // 0x1805592af: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8190;

    // 0x1805592b3: mov r10, rsi
    r10 = v8921;

    // 0x1805592b6: xor r10, rdx
    r10 = t107;

    // 0x1805592b9: imul r10, rdx
    r10 = t108;

    // 0x1805592bd: mov rcx, r10
    rcx = v8932;

    // 0x1805592c0: shr rcx, 0x3c
    rcx = t109;

    // 0x1805592c4: mov r8, r10
    r8 = v8932;

    // 0x1805592c7: shr r8, 0x20
    r8 = t110;

    // 0x1805592cb: shr r8, cl
    r8 = t111;

    // 0x1805592ce: add r9, rdi
    r9 = v8868;

    // 0x1805592d1: xor r8, r10
    r8 = t112;

    // 0x1805592d4: imul r8, rdx
    r8 = t113;

    // 0x1805592e2: mov r10, rsi
    r10 = v8921;

    // 0x1805592e5: xor r10, rdx
    r10 = t114;

    // 0x1805592e8: imul r10, rdx
    r10 = t115;

    // 0x1805592ec: mov rcx, r10
    rcx = v8991;

    // 0x1805592ef: shr rcx, 0x3c
    rcx = t116;

    // 0x1805592f3: mov rdi, r10
    rdi = v8991;

    // 0x1805592f6: shr rdi, 0x20
    rdi = t117;

    // 0x1805592fa: shr rdi, cl
    rdi = t118;

    // 0x1805592fd: xor rdi, r10
    rdi = t119;

    // 0x180559300: imul rdi, rdx
    rdi = t120;

    // 0x180559304: xor r8, rdi
    r8 = t121;

    // 0x180559311: xor rdx, r8
    rdx = t122;

    // 0x18055931e: mov r11, rsi
    r11 = v8921;

    // 0x180559321: xor r11, r10
    r11 = t123;

    // 0x180559324: imul r11, r10
    r11 = t124;

    // 0x180559328: mov rcx, r11
    rcx = v9058;

    // 0x18055932b: shr rcx, 0x3c
    rcx = t125;

    // 0x18055932f: mov r8, r11
    r8 = v9058;

    // 0x180559332: shr r8, 0x20
    r8 = t126;

    // 0x180559336: shr r8, cl
    r8 = t127;

    // 0x180559339: xor r8, r11
    r8 = t128;

    // 0x18055933c: imul r8, r10
    r8 = t129;

    // 0x180559340: xor r8, rdi
    r8 = t130;

    // 0x18055934d: mov r11, rsi
    r11 = v8921;

    // 0x180559350: mov r14, rsi
    r14 = v8921;

    // 0x180559353: xor r11, r10
    r11 = t131;

    // 0x180559356: imul r11, r10
    r11 = t132;

    // 0x18055935a: mov rcx, r11
    rcx = v9118;

    // 0x18055935d: shr rcx, 0x3c
    rcx = t133;

    // 0x180559361: mov rbx, r11
    rbx = v9118;

    // 0x180559364: shr rbx, 0x20
    rbx = t134;

    // 0x180559368: shr rbx, cl
    rbx = t135;

    // 0x180559375: xor rcx, r8
    rcx = t136;

    // 0x180559378: or rcx, rdx
    rcx = t137;

    // 0x18055937b: xor rbx, r11
    rbx = t138;

    // 0x18055937e: imul rbx, r10
    rbx = t139;

    // 0x180559382: xor rbx, rdi
    rbx = t140;

    // 0x18055938f: xor r8, rbx
    r8 = t141;

    // 0x1805593a9: sub rsi, r9
    rsi = v9212;

    // 0x1805593b3: or r8, rcx
    r8 = t142;

    // 0x1805593b6: sete r10b
    r10 = t143;

    // 0x1805593ba: mov r11, r10
    r11 = v9240;

    // 0x1805593c7: mov r10, r14
    r10 = v9109;

    // 0x1805593ca: xor r10, r8
    r10 = t144;

    // 0x1805593cd: imul r10, r8
    r10 = t145;

    // 0x1805593d1: mov rcx, r10
    rcx = v9255;

    // 0x1805593d4: shr rcx, 0x3c
    rcx = t146;

    // 0x1805593d8: mov rbx, r10
    rbx = v9255;

    // 0x1805593db: shr rbx, 0x20
    rbx = t147;

    // 0x1805593df: shr rbx, cl
    rbx = t148;

    // 0x1805593e5: mov r14, r11
    r14 = v9284;

    // 0x1805593ef: xor rbx, r10
    rbx = t149;

    // 0x1805593f2: imul rbx, r8
    rbx = t150;

    // 0x1805593f6: xor rbx, rdi
    rbx = t151;

    // 0x180559400: mov rdi, rbx
    rdi = v9315;

    // 0x180559403: sub rdi, r9
    rdi = v9333;

    // 0x180559406: sub rdi, rsi
    rdi = v9335;

    // 0x180559413: mov r11, r15
    r11 = v8229;

    // 0x180559416: xor r11, r10
    r11 = t152;

    // 0x180559419: imul r11, r10
    r11 = t153;

    // 0x18055941d: mov rcx, r11
    rcx = v9362;

    // 0x180559420: shr rcx, 0x3c
    rcx = t154;

    // 0x180559424: mov r8, r11
    r8 = v9362;

    // 0x180559427: shr r8, 0x20
    r8 = t155;

    // 0x18055942b: shr r8, cl
    r8 = t156;

    // 0x180559438: add rdx, rdi
    rdx = t157;

    // 0x18055943b: xor r8, r11
    r8 = t158;

    // 0x18055943e: imul r8, r10
    r8 = t159;

    // 0x18055944c: mov r11, r15
    r11 = v8229;

    // 0x18055944f: xor r11, r10
    r11 = t160;

    // 0x180559452: imul r11, r10
    r11 = t161;

    // 0x180559456: mov rcx, r11
    rcx = v9423;

    // 0x180559459: shr rcx, 0x3c
    rcx = t162;

    // 0x18055945d: mov rdi, r11
    rdi = v9423;

    // 0x180559460: shr rdi, 0x20
    rdi = t163;

    // 0x180559464: shr rdi, cl
    rdi = t164;

    // 0x180559467: xor rdi, r11
    rdi = t165;

    // 0x18055946a: imul rdi, r10
    rdi = t166;

    // 0x18055946e: xor r8, rdi
    r8 = t167;

    // 0x18055947b: xor r10, r8
    r10 = t168;

    // 0x180559488: mov r11, r15
    r11 = v8229;

    // 0x18055948b: xor r11, r8
    r11 = t169;

    // 0x18055948e: imul r11, r8
    r11 = t170;

    // 0x180559492: mov rcx, r11
    rcx = v9490;

    // 0x180559495: shr rcx, 0x3c
    rcx = t171;

    // 0x180559499: mov rbx, r11
    rbx = v9490;

    // 0x18055949c: shr rbx, 0x20
    rbx = t172;

    // 0x1805594a0: shr rbx, cl
    rbx = t173;

    // 0x1805594a3: xor rbx, r11
    rbx = t174;

    // 0x1805594a6: imul rbx, r8
    rbx = t175;

    // 0x1805594aa: xor rbx, rdi
    rbx = t176;

    // 0x1805594b7: xor rcx, rbx
    rcx = t177;

    // 0x1805594be: mov rax, qword ptr [rbp - 0x18]
    rax = v7514;

    // 0x1805594cb: add r8, r9
    r8 = v8961;

    // 0x1805594d8: sub r14, r8
    r14 = v9571;

    // 0x1805594e7: or rcx, r10
    rcx = t178;

    // 0x1805594ea: sete bl
    rbx = t179;

    // 0x1805594f7: mov r11, r15
    r11 = v8229;

    // 0x1805594fa: xor r11, r10
    r11 = t180;

    // 0x1805594fd: imul r11, r10
    r11 = t181;

    // 0x180559501: mov rcx, r11
    rcx = v9618;

    // 0x180559504: shr rcx, 0x3c
    rcx = t182;

    // 0x180559508: mov r12, r11
    r12 = v9618;

    // 0x18055950b: shr r12, 0x20
    r12 = t183;

    // 0x18055950f: shr r12, cl
    r12 = t184;

    // 0x180559514: xor r12, r11
    r12 = t185;

    // 0x180559517: imul r12, r10
    r12 = t186;

    // 0x18055951b: xor r12, rdi
    r12 = t187;

    // 0x18055952e: sete r10b
    r10 = t188;

    // 0x180559532: mov r12, r10
    r12 = v9689;

    // 0x18055953f: xor r15, r10
    r15 = t189;

    // 0x180559542: imul r15, r10
    r15 = t190;

    // 0x180559546: mov rcx, r15
    rcx = v9702;

    // 0x180559549: shr rcx, 0x3c
    rcx = t191;

    // 0x18055954d: mov r11, r15
    r11 = v9702;

    // 0x180559550: shr r11, 0x20
    r11 = t192;

    // 0x180559554: shr r11, cl
    r11 = t193;

    // 0x18055955d: xor r11, r15
    r11 = t194;

    // 0x180559560: imul r11, r10
    r11 = t195;

    // 0x180559564: xor r11, rdi
    r11 = t196;

    // 0x180559567: sub r11, r9
    r11 = v9751;

    // 0x18055956a: sub r11, rsi
    r11 = v9758;

    // 0x18055956d: sub r11, rdx
    r11 = v9766;

    // 0x180559570: sub r11, r14
    r11 = v9774;

    // 0x18055957d: add rax, r11
    rax = t197;

    // 0x180559580: add r8, qword ptr [rbp - 0xb0]
    r8 = v8164;

    // 0x180559587: add r8, r14
    r8 = v9800;

    // 0x18055959f: add rcx, rax
    rcx = v9818;

    // 0x1805595b7: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8190;

    // 0x1805595bb: sub rdx, rcx
    rdx = t198;

    // 0x1805595c8: add rax, rdx
    rax = t199;

    // 0x1805595e1: mov rdi, rdx
    rdi = v9910;

    // 0x1805595f1: or rcx, r12
    rcx = v9936;

    // 0x1805595f8: imul rax, rcx
    rax = v9892;

    // 0x1805595fc: add rsi, rax
    rsi = t200;

    // 0x18055961a: mov rcx, rdx
    rcx = v9993;

    // 0x180559627: mov rax, qword ptr [rbp - 0x40]
    rax = v8177;

    // 0x18055962b: add rax, rcx
    rax = t201;

    // 0x18055962e: mov rcx, qword ptr [rbp - 8]
    rcx = v8821;

    // 0x180559632: or rcx, qword ptr [rbp - 0x30]
    rcx = v8629;

    // 0x18055963e: add r15, rcx
    r15 = v9986;

    // 0x180559641: mov rbx, qword ptr [rbp - 0x78]
    rbx = v8203;

    // 0x180559645: mov rsi, rbx
    rsi = v10058;

    // 0x180559655: mov rdi, qword ptr [rbp - 0x90]
    rdi = v9284;

    // 0x18055965c: or rdi, qword ptr [rbp - 0x28]
    rdi = v9199;

    // 0x180559694: mov r10, rbx
    r10 = v10058;

    // 0x18055969b: mov r9, rbx
    r9 = v10058;

    // 0x1805596ff: mov rax, qword ptr [rbp - 0xc8]
    rax = v8065;

    // 0x18055970a: mov r10, qword ptr [rax + rcx]
    r10 = v8426;

    // 0x18055974b: sub r13, rdi
    r13 = v10413;

    // 0x180559751: sub r13, qword ptr [rbp - 0x40]
    r13 = v10446;

    // 0x180559755: sub rsi, rdi
    rsi = v10070;

    // 0x180559758: add rdi, r15
    rdi = v10050;

    // 0x180559760: sub rsi, r13
    rsi = v10462;

    // 0x180559763: add rdi, r13
    rdi = v10470;

    // 0x180559773: mov r15, qword ptr [rbp - 0x60]
    r15 = v9733;

    // 0x18055977b: add r12, rsi
    r12 = v10500;

    // 0x180559799: xor rdx, qword ptr [rbp - 0xa8]
    rdx = t202;

    // 0x1805597a0: mov rax, qword ptr [rbp - 0x20]
    rax = v8216;

    // 0x1805597a4: sub rax, rdx
    rax = t203;

    // 0x1805597ab: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10078;

    // 0x1805597af: or rcx, qword ptr [rbp - 0x88]
    rcx = v8339;

    // 0x1805597b6: or rcx, qword ptr [rbp - 8]
    rcx = v10571;

    // 0x1805597ba: or rcx, qword ptr [rbp - 0x18]
    rcx = v10578;

    // 0x1805597be: imul rcx, rax
    rcx = v10550;

    // 0x1805597c6: add rdx, rcx
    rdx = t204;

    // 0x1805597f1: mov rcx, r10
    rcx = v10346;

    // 0x1805597fe: mov rdi, r10
    rdi = v10346;

    // 0x180559845: mov r14, r10
    r14 = v10346;

    // 0x1805598a6: sub r13, rdx
    r13 = t205;

    // 0x1805598a9: add r13, rax
    r13 = t206;

    // 0x1805598ac: mov rax, qword ptr [rbp - 0x20]
    rax = v10550;

    // 0x1805598b4: mov r11, qword ptr [rbp - 0x68]
    r11 = v9581;

    // 0x1805598bc: add rdx, r13
    rdx = v10607;

    // 0x1805598bf: sub rax, r13
    rax = v11005;

    // 0x1805598c6: add rax, rdx
    rax = v11019;

    // 0x1805598c9: mov rcx, rax
    rcx = v11039;

    // 0x1805598cc: mov rax, qword ptr [rbp - 0xd8]
    rax = v8757;

    // 0x1805598d3: or rax, qword ptr [rbp - 0xe0]
    rax = t207;

    // 0x1805598da: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v8257;

    // 0x1805598e1: mov edx, ebx
    rdx = t208;

    // 0x1805598ee: mov rdx, qword ptr [rbp - 0x88]
    rdx = v8339;

    // 0x1805598f5: mov r9, qword ptr [rbp - 0xc0]
    r9 = v9910;

    // 0x1805598ff: or rax, qword ptr [rbp - 0xe8]
    rax = t209;

    // 0x180559906: mov rax, qword ptr [rbp - 0x50]
    rax = v7349;

    // 0x18055990a: mov rdi, qword ptr [rbp - 0x80]
    rdi = v9841;

    // 0x180559911: mov rdi, qword ptr [rbp - 0x38]
    rdi = v9965;

    // 0x180559924: setne r15b
    r15 = t210;

    // 0x180559928: or r15b, dl
    r15 = t211;

    // 0x18055992b: and r15b, r9b
    r15 = t212;

    // 0x180559946: imul rcx, rbx
    rcx = t213;

    // 0x18055994a: add r8, rcx
    r8 = t214;

    // 0x180559957: mov rax, qword ptr [rbp - 0x98]
    rax = v8300;

    // 0x18055996c: add rdi, rcx
    rdi = v11220;

    // 0x18055996f: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8629;

    // 0x180559973: imul rdi, rdx
    rdi = 0x0;

    // 0x180559977: or rdx, rax
    rdx = v11214;

    // 0x18055997a: mov r10, qword ptr [rbp - 8]
    r10 = v8821;

    // 0x18055997e: or rdx, r10
    rdx = v11243;

    // 0x180559981: mov r12, qword ptr [rbp - 0x18]
    r12 = v10098;

    // 0x180559985: or rdx, r12
    rdx = v11252;

    // 0x180559996: mov r9, rdx
    r9 = v11261;

    // 0x1805599a9: add r8, rdx
    r8 = v11204;

    // 0x1805599ac: add r8, rsi
    r8 = t215;

    // 0x1805599b3: sub rcx, rdi
    rcx = v11216;

    // 0x1805599c0: add rsi, rcx
    rsi = v11318;

    // 0x1805599c3: imul rsi, r10
    rsi = 0x0;

    // 0x1805599c7: sub rcx, rsi
    rcx = v11310;

    // 0x1805599d4: add r10, rcx
    r10 = v11340;

    // 0x1805599d7: imul r10, r12
    r10 = 0x0;

    // 0x1805599db: sub rcx, r10
    rcx = v11332;

    // 0x1805599e8: add r14, rcx
    r14 = v11362;

    // 0x1805599eb: imul r14, r11
    r14 = 0x0;

    // 0x1805599ef: mov r13, qword ptr [rbp - 0x60]
    r13 = v9733;

    // 0x1805599f3: or r11, r13
    r11 = v11376;

    // 0x1805599f6: or r11, r12
    r11 = v11252;

    // 0x1805599f9: movzx r15d, r15b
    r15 = t216;

    // 0x1805599fd: or r11, r15
    r11 = v11394;

    // 0x180559a00: imul r11, qword ptr [rbp - 0xa0]
    r11 = t217;

    // 0x180559a08: add r11, qword ptr [rbp - 0x20]
    r11 = t218;

    // 0x180559a0c: mov r12, qword ptr [rbp - 0x50]
    r12 = v7349;

    // 0x180559a18: mov r11, qword ptr [rbp - 0xa8]
    r11 = v8244;

    // 0x180559a1f: mov r15, qword ptr [rbp - 0x78]
    r15 = v8203;

    // 0x180559a23: sub r11, r15
    r11 = t219;

    // 0x180559a26: imul r11, qword ptr [rbp - 0x48]
    r11 = v11432;

    // 0x180559a2b: add r11, r15
    r11 = t220;

    // 0x180559a3a: imul r11, rbx
    r11 = t221;

    // 0x180559a4c: add r9, r11
    r9 = v11465;

    // 0x180559a4f: imul rbx, rax
    rbx = t222;

    // 0x180559a53: add rbx, rdx
    rbx = v11483;

    // 0x180559a56: add r9, r8
    r9 = v11475;

    // 0x180559a59: sub rbx, r8
    rbx = v11487;

    // 0x180559a60: add rbx, r9
    rbx = v11495;

    // 0x180559a6b: mov r11, qword ptr [rbp - 0x100]
    r11 = v7468;

    // 0x180559a72: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v8164;

    // 0x180559aa0: sub r8, rdx
    r8 = v11563;

    // 0x180559ab5: add rdx, rax
    rdx = v11538;

    // 0x180559ac5: add rax, r9
    rax = v11603;

    // 0x180559ad0: mov rax, qword ptr [rbp - 0x98]
    rax = v8300;

    // 0x180559ad7: movabs rdx, 0x3babca3fd7fa782b
    rdx = 0x3babca3fd7fa782b;

    // 0x180559ae5: mov r8, r11
    r8 = v11534;

    // 0x180559ae8: add rax, r11
    rax = v11534;

    // 0x180559aeb: mov r15, qword ptr [rbp - 0xf8]
    r15 = v8850;

    // 0x180559af2: sub r8, r15
    r8 = t223;

    // 0x180559aff: add r9, r8
    r9 = t224;

    // 0x180559b07: add r8, qword ptr [rbp - 0xf0]
    r8 = t225;

    // 0x180559b0e: sub r8, r9
    r8 = v11672;

    // 0x180559b1b: add r11, r8
    r11 = t226;

    // 0x180559b1e: imul r11, qword ptr [rbp - 0x90]
    r11 = 0x0;

    // 0x180559b26: mov r8, r15
    r8 = v11648;

    // 0x180559b29: add r8, rbx
    r8 = t227;

    // 0x180559b2c: add r8, r9
    r8 = v11704;

    // 0x180559b2f: mov r9, r8
    r9 = v11712;

    // 0x180559b3c: add r8, r9
    r8 = t228;

    // 0x180559b3f: add r8, r11
    r8 = v11724;

    // 0x180559b4a: sub rcx, r14
    rcx = v11354;

    // 0x180559b4d: add rcx, rdx
    rcx = v11632;

    // 0x180559b54: add rax, rdi
    rax = v11640;

    // 0x180559b57: add rax, rsi
    rax = v11771;

    // 0x180559b5a: add rax, r10
    rax = v11779;

    // 0x180559b5d: add rax, r14
    rax = v11787;

    // 0x180559b60: add rax, rcx
    rax = v11795;

    // 0x180559b70: add rcx, qword ptr [rbp - 0x80]
    rcx = 0x1803e8eb4;

    // 0x180559b7b: pop rbp
    rbp = v6723;
    rsp = 0x7fff001fee38;

    // 0x1803e8eb4: mov rbp, qword ptr [r12 + 0x198]
    rbp = v11611;

    // 0x1803e8ebc: mov rax, qword ptr [r12 + 0x78]
    rax = v10514;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t229;
    *(uint8_t*)0x7fff001fee4e = t230;
    *(uint8_t*)0x7fff001fee4d = t231;
    *(uint8_t*)0x7fff001fee4c = t232;
    *(uint8_t*)0x7fff001fee4b = t233;
    *(uint8_t*)0x7fff001fee4a = t234;
    *(uint8_t*)0x7fff001fee49 = t235;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t236;
    *(uint8_t*)0x7fff001fee7e = t237;
    *(uint8_t*)0x7fff001fee7d = t238;
    *(uint8_t*)0x7fff001fee7c = t239;
    *(uint8_t*)0x7fff001fee7b = t240;
    *(uint8_t*)0x7fff001fee7a = t241;
    *(uint8_t*)0x7fff001fee79 = t242;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t243;
    *(uint8_t*)0x7fff001fee26 = t244;
    *(uint8_t*)0x7fff001fee25 = t245;
    *(uint8_t*)0x7fff001fee24 = t246;
    *(uint8_t*)0x7fff001fee23 = t247;
    *(uint8_t*)0x7fff001fee22 = t248;
    *(uint8_t*)0x7fff001fee21 = t249;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t250;
    *(uint8_t*)0x7fff001feebe = t251;
    *(uint8_t*)0x7fff001feebd = t252;
    *(uint8_t*)0x7fff001feebc = t253;
    *(uint8_t*)0x7fff001feebb = t254;
    *(uint8_t*)0x7fff001feeba = t255;
    *(uint8_t*)0x7fff001feeb9 = t256;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t257;
    *(uint8_t*)0x7fff001feec6 = t258;
    *(uint8_t*)0x7fff001feec5 = t259;
    *(uint8_t*)0x7fff001feec4 = t260;
    *(uint8_t*)0x7fff001feec3 = t261;
    *(uint8_t*)0x7fff001feec2 = t262;
    *(uint8_t*)0x7fff001feec1 = t263;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t264;
    *(uint8_t*)0x7fff001feee6 = t265;
    *(uint8_t*)0x7fff001feee5 = t266;
    *(uint8_t*)0x7fff001feee4 = t267;
    *(uint8_t*)0x7fff001feee3 = t268;
    *(uint8_t*)0x7fff001feee2 = t269;
    *(uint8_t*)0x7fff001feee1 = t270;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t271;
    *(uint8_t*)0x7fff001feefe = t272;
    *(uint8_t*)0x7fff001feefd = t273;
    *(uint8_t*)0x7fff001feefc = t274;
    *(uint8_t*)0x7fff001feefb = t275;
    *(uint8_t*)0x7fff001feefa = t276;
    *(uint8_t*)0x7fff001feef9 = t277;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t278;
    *(uint8_t*)0x7fff001fef0e = t279;
    *(uint8_t*)0x7fff001fef0d = t280;
    *(uint8_t*)0x7fff001fef0c = t281;
    *(uint8_t*)0x7fff001fef0b = t282;
    *(uint8_t*)0x7fff001fef0a = t283;
    *(uint8_t*)0x7fff001fef09 = t284;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t285;
    *(uint8_t*)0x7fff001fef36 = t286;
    *(uint8_t*)0x7fff001fef35 = t287;
    *(uint8_t*)0x7fff001fef34 = t288;
    *(uint8_t*)0x7fff001fef33 = t289;
    *(uint8_t*)0x7fff001fef32 = t290;
    *(uint8_t*)0x7fff001fef31 = t291;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t292;
    *(uint8_t*)0x7fff001fef66 = t293;
    *(uint8_t*)0x7fff001fef65 = t294;
    *(uint8_t*)0x7fff001fef64 = t295;
    *(uint8_t*)0x7fff001fef63 = t296;
    *(uint8_t*)0x7fff001fef62 = t297;
    *(uint8_t*)0x7fff001fef61 = t298;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t299;
    *(uint8_t*)0x7fff001fef7e = t300;
    *(uint8_t*)0x7fff001fef7d = t301;
    *(uint8_t*)0x7fff001fef7c = t302;
    *(uint8_t*)0x7fff001fef7b = t303;
    *(uint8_t*)0x7fff001fef7a = t304;
    *(uint8_t*)0x7fff001fef79 = t305;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t306;
    *(uint8_t*)0x7fff001fefbe = t307;
    *(uint8_t*)0x7fff001fefbd = t308;
    *(uint8_t*)0x7fff001fefbc = t309;
    *(uint8_t*)0x7fff001fefbb = t310;
    *(uint8_t*)0x7fff001fefba = t311;
    *(uint8_t*)0x7fff001fefb9 = t312;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803d142e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801725bc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801725ca: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1801725df: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180db159b: push rbp
    *(uint8_t*)0x7fff001fee37 = t306;
    *(uint8_t*)0x7fff001fee36 = t307;
    *(uint8_t*)0x7fff001fee35 = t308;
    *(uint8_t*)0x7fff001fee34 = t309;
    *(uint8_t*)0x7fff001fee33 = t310;
    *(uint8_t*)0x7fff001fee32 = t311;
    *(uint8_t*)0x7fff001fee31 = t312;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180db15be: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x180db15da: cmp r8d, 8
    *(bytes<0>*)<sym> = 0x1d5bd8;

    // 0x180db15f9: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x23b92;

    // 0x180db1624: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x2bf9f;

    // 0x180db164a: cmp r14, rax
    *(bytes<0>*)<sym> = 0x996f870e1979c7e8;

    // 0x180db165d: cmp r14, rax
    *(bytes<0>*)<sym> = 0xbc73e49cbf465f86;

    // 0x180db166e: cmp r14, rax
    *(bytes<0>*)<sym> = 0xbc73e49cbf465f85;

    // 0x180db168a: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3073;

    // 0x180db176e: imul eax, dword ptr [r12 + 0xf0]
    *(bytes<0>*)<sym> = t313;

    // 0x180db1777: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t314;
    *(uint8_t*)0x7fff001fed4e = t315;
    *(uint8_t*)0x7fff001fed4d = t316;
    *(uint8_t*)0x7fff001fed4c = t317;
    *(uint8_t*)0x7fff001fed4b = t318;
    *(uint8_t*)0x7fff001fed4a = t319;
    *(uint8_t*)0x7fff001fed49 = t320;
    *(uint64_t*)0x7fff001fed48 = v3344;

    // 0x180db1781: mov qword ptr [rbp - 0xf8], r10
    *(uint64_t*)0x7fff001fed38 = v3359;

    // 0x180db17d7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x2842943e5087daca;

    // 0x180db17e4: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v3475;

    // 0x180db17f9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xce5859d5c8838361;

    // 0x180db180c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xce5859d5c8838362;

    // 0x180db18c8: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v3732;

    // 0x180db18e3: mov qword ptr [rbp - 0xe0], r10
    *(uint64_t*)0x7fff001fed50 = v3764;

    // 0x180db18fb: mov qword ptr [rbp - 0xd0], r13
    *(uint64_t*)0x7fff001fed60 = v3532;

    // 0x180db1934: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v3862;

    // 0x180db194d: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3886;

    // 0x180db1a44: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v3730;

    // 0x180db1a60: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4223;

    // 0x180db1a6b: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v4240;

    // 0x180db1a85: mov qword ptr [rbp - 0xc8], r11
    *(uint64_t*)0x7fff001fed68 = v4122;

    // 0x180db1abd: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4340;

    // 0x180db1ad5: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v4364;

    // 0x180db1b0b: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v4435;

    // 0x180db1bff: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v4709;

    // 0x180db1c1d: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t321;
    *(uint8_t*)0x7fff001feda6 = t322;
    *(uint8_t*)0x7fff001feda5 = t323;
    *(uint8_t*)0x7fff001feda4 = t324;
    *(uint8_t*)0x7fff001feda3 = t325;
    *(uint8_t*)0x7fff001feda2 = t326;
    *(uint8_t*)0x7fff001feda1 = t327;
    *(uint64_t*)0x7fff001feda0 = v4609;

    // 0x180db1c53: cmp r14, rcx
    *(bytes<0>*)<sym> = t328;

    // 0x180db1c5d: mov qword ptr [rbp - 0xb0], r14
    *(uint64_t*)0x7fff001fed80 = v4825;

    // 0x180db1c68: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t329;
    *(uint8_t*)0x7fff001fedc6 = t330;
    *(uint8_t*)0x7fff001fedc5 = t331;
    *(uint8_t*)0x7fff001fedc4 = t332;
    *(uint8_t*)0x7fff001fedc3 = t333;
    *(uint8_t*)0x7fff001fedc2 = t334;
    *(uint8_t*)0x7fff001fedc1 = t335;
    *(uint64_t*)0x7fff001fedc0 = v4838;

    // 0x180db1c70: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4851;

    // 0x180db1c78: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t336;
    *(uint8_t*)0x7fff001fedbe = t337;
    *(uint8_t*)0x7fff001fedbd = t338;
    *(uint8_t*)0x7fff001fedbc = t339;
    *(uint8_t*)0x7fff001fedbb = t340;
    *(uint8_t*)0x7fff001fedba = t341;
    *(uint8_t*)0x7fff001fedb9 = t342;
    *(uint64_t*)0x7fff001fedb8 = v4864;

    // 0x180db1c83: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t343;
    *(uint8_t*)0x7fff001fedae = t344;
    *(uint8_t*)0x7fff001fedad = t345;
    *(uint8_t*)0x7fff001fedac = t346;
    *(uint8_t*)0x7fff001fedab = t347;
    *(uint8_t*)0x7fff001fedaa = t348;
    *(uint8_t*)0x7fff001feda9 = t349;
    *(uint64_t*)0x7fff001feda8 = v4877;

    // 0x180db1c91: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v4890;

    // 0x180db1c9c: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4903;

    // 0x180db1cab: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4918;

    // 0x180db1cc2: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v4937;

    // 0x180db1d18: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v5075;

    // 0x180db1d78: cmp esi, ebx
    *(bytes<0>*)<sym> = 0xffe9d000;

    // 0x180db1d8d: cmp eax, r8d
    *(bytes<0>*)<sym> = 0xfff63000;

    // 0x180db1db2: mov dword ptr [rbp - 0x18], ebx
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x180db1dbe: cmp edi, r13d
    *(bytes<0>*)<sym> = 0xfff1b7ee;

    // 0x180db1dc6: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0xe4812;

    // 0x180db1de8: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x11b7ed;

    // 0x180db1df4: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0xe4813;

    // 0x180db1e37: cmp dword ptr [rbp - 0x18], r8d
    *(bytes<0>*)<sym> = 0xffe6a3b3;

    // 0x180db1e45: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x195c4d;

    // 0x180db1e5b: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x195c4e;

    // 0x180db1e6b: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x6a3b2;

    // 0x180db1ebe: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v5637;

    // 0x180db1f3c: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v5814;

    // 0x180db1fe8: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6003;

    // 0x180db1ff0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v6003;

    // 0x180db1ff4: mov qword ptr [r12 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t350;
    *(uint8_t*)0x7fff001fee7e = t351;
    *(uint8_t*)0x7fff001fee7d = t352;
    *(uint8_t*)0x7fff001fee7c = t353;
    *(uint8_t*)0x7fff001fee7b = t354;
    *(uint8_t*)0x7fff001fee7a = t355;
    *(uint8_t*)0x7fff001fee79 = t356;
    *(uint64_t*)0x7fff001fee78 = v5714;

    // 0x180db1ff9: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t357;
    *(uint8_t*)0x7fff001feebe = t358;
    *(uint8_t*)0x7fff001feebd = t359;
    *(uint8_t*)0x7fff001feebc = t360;
    *(uint8_t*)0x7fff001feebb = t361;
    *(uint8_t*)0x7fff001feeba = t362;
    *(uint8_t*)0x7fff001feeb9 = t363;
    *(uint64_t*)0x7fff001feeb8 = v5775;

    // 0x180db1ffe: mov qword ptr [r12 + 0x80], r8
    *(uint64_t*)0x7fff001feec0 = v5934;

    // 0x180db201f: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t364;
    *(uint8_t*)0x7fff001fef66 = t365;
    *(uint8_t*)0x7fff001fef65 = t366;
    *(uint8_t*)0x7fff001fef64 = t367;
    *(uint8_t*)0x7fff001fef63 = t368;
    *(uint8_t*)0x7fff001fef62 = t369;
    *(uint8_t*)0x7fff001fef61 = t370;
    *(uint64_t*)0x7fff001fef60 = v6091;

    // 0x180db20ef: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t371;
    *(uint8_t*)0x7fff001fefb6 = t372;
    *(uint8_t*)0x7fff001fefb5 = t373;
    *(uint8_t*)0x7fff001fefb4 = t374;
    *(uint8_t*)0x7fff001fefb3 = t375;
    *(uint8_t*)0x7fff001fefb2 = t376;
    *(uint8_t*)0x7fff001fefb1 = t377;
    *(uint64_t*)0x7fff001fefb0 = v6331;

    // 0x180db2132: mov qword ptr [r12 + 0x190], r8
    *(uint64_t*)0x7fff001fefd0 = v6400;

    // 0x180db216a: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v6455;

    // 0x180db2186: mov qword ptr [r12 + 0x1a0], rdi
    *(uint64_t*)0x7fff001fefe0 = v6484;

    // 0x1803d2c6e: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x2c;
    *(uint64_t*)0x7fff001fee38 = 0x1803d2c73;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t378;
    *(uint8_t*)0x7fff001fee4e = t379;
    *(uint8_t*)0x7fff001fee4d = t380;
    *(uint8_t*)0x7fff001fee4c = t381;
    *(uint8_t*)0x7fff001fee4b = t382;
    *(uint8_t*)0x7fff001fee4a = t383;
    *(uint8_t*)0x7fff001fee49 = t384;
    *(uint64_t*)0x7fff001fee48 = v6667;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t385;
    *(uint8_t*)0x7fff001fee36 = t386;
    *(uint8_t*)0x7fff001fee35 = t387;
    *(uint8_t*)0x7fff001fee34 = t388;
    *(uint8_t*)0x7fff001fee33 = t389;
    *(uint8_t*)0x7fff001fee32 = t390;
    *(uint8_t*)0x7fff001fee31 = t391;
    *(uint64_t*)0x7fff001fee30 = v6721;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v6785;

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
    *(uint8_t*)0x7fff001fee7f = t392;
    *(uint8_t*)0x7fff001fee7e = t393;
    *(uint8_t*)0x7fff001fee7d = t394;
    *(uint8_t*)0x7fff001fee7c = t395;
    *(uint8_t*)0x7fff001fee7b = t396;
    *(uint8_t*)0x7fff001fee7a = t397;
    *(uint8_t*)0x7fff001fee79 = t398;
    *(uint64_t*)0x7fff001fee78 = v6673;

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
    *(uint8_t*)0x7fff001fee2f = t399;
    *(uint8_t*)0x7fff001fee2e = t400;
    *(uint8_t*)0x7fff001fee2d = t401;
    *(uint8_t*)0x7fff001fee2c = t402;
    *(uint8_t*)0x7fff001fee2b = t403;
    *(uint8_t*)0x7fff001fee2a = t404;
    *(uint8_t*)0x7fff001fee29 = t405;
    *(uint64_t*)0x7fff001fee28 = v6799;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t406;
    *(uint8_t*)0x7fff001fee26 = t407;
    *(uint8_t*)0x7fff001fee25 = t408;
    *(uint8_t*)0x7fff001fee24 = t409;
    *(uint8_t*)0x7fff001fee23 = t410;
    *(uint8_t*)0x7fff001fee22 = t411;
    *(uint8_t*)0x7fff001fee21 = t412;
    *(uint64_t*)0x7fff001fee20 = v6701;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v6910;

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
    *(uint64_t*)0x7fff001feeb8 = v6733;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v6683;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6734;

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
    *(uint8_t*)0x7fff001feee7 = t413;
    *(uint8_t*)0x7fff001feee6 = t414;
    *(uint8_t*)0x7fff001feee5 = t415;
    *(uint8_t*)0x7fff001feee4 = t416;
    *(uint8_t*)0x7fff001feee3 = t417;
    *(uint8_t*)0x7fff001feee2 = t418;
    *(uint8_t*)0x7fff001feee1 = t419;
    *(uint64_t*)0x7fff001feee0 = v6689;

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
    *(uint8_t*)0x7fff001feeff = t420;
    *(uint8_t*)0x7fff001feefe = t421;
    *(uint8_t*)0x7fff001feefd = t422;
    *(uint8_t*)0x7fff001feefc = t423;
    *(uint8_t*)0x7fff001feefb = t424;
    *(uint8_t*)0x7fff001feefa = t425;
    *(uint8_t*)0x7fff001feef9 = t426;
    *(uint64_t*)0x7fff001feef8 = v6693;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t427;
    *(uint8_t*)0x7fff001fee36 = t428;
    *(uint8_t*)0x7fff001fee35 = t429;
    *(uint8_t*)0x7fff001fee34 = t430;
    *(uint8_t*)0x7fff001fee33 = t431;
    *(uint8_t*)0x7fff001fee32 = t432;
    *(uint8_t*)0x7fff001fee31 = t433;
    *(uint64_t*)0x7fff001fee30 = v6926;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v7074;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t434;
    *(uint8_t*)0x7fff001fef0e = t435;
    *(uint8_t*)0x7fff001fef0d = t436;
    *(uint8_t*)0x7fff001fef0c = t437;
    *(uint8_t*)0x7fff001fef0b = t438;
    *(uint8_t*)0x7fff001fef0a = t439;
    *(uint8_t*)0x7fff001fef09 = t440;
    *(uint64_t*)0x7fff001fef08 = v6695;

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
    *(uint8_t*)0x7fff001fef37 = t441;
    *(uint8_t*)0x7fff001fef36 = t442;
    *(uint8_t*)0x7fff001fef35 = t443;
    *(uint8_t*)0x7fff001fef34 = t444;
    *(uint8_t*)0x7fff001fef33 = t445;
    *(uint8_t*)0x7fff001fef32 = t446;
    *(uint8_t*)0x7fff001fef31 = t447;
    *(uint64_t*)0x7fff001fef30 = v6923;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6703;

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
    *(uint8_t*)0x7fff001fef67 = t448;
    *(uint8_t*)0x7fff001fef66 = t449;
    *(uint8_t*)0x7fff001fef65 = t450;
    *(uint8_t*)0x7fff001fef64 = t451;
    *(uint8_t*)0x7fff001fef63 = t452;
    *(uint8_t*)0x7fff001fef62 = t453;
    *(uint8_t*)0x7fff001fef61 = t454;
    *(uint64_t*)0x7fff001fef60 = v6709;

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
    *(uint8_t*)0x7fff001fef7f = t455;
    *(uint8_t*)0x7fff001fef7e = t456;
    *(uint8_t*)0x7fff001fef7d = t457;
    *(uint8_t*)0x7fff001fef7c = t458;
    *(uint8_t*)0x7fff001fef7b = t459;
    *(uint8_t*)0x7fff001fef7a = t460;
    *(uint8_t*)0x7fff001fef79 = t461;
    *(uint64_t*)0x7fff001fef78 = v6713;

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
    *(uint8_t*)0x7fff001fefb7 = t462;
    *(uint8_t*)0x7fff001fefb6 = t463;
    *(uint8_t*)0x7fff001fefb5 = t464;
    *(uint8_t*)0x7fff001fefb4 = t465;
    *(uint8_t*)0x7fff001fefb3 = t466;
    *(uint8_t*)0x7fff001fefb2 = t467;
    *(uint8_t*)0x7fff001fefb1 = t468;
    *(uint64_t*)0x7fff001fefb0 = v7087;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t469;
    *(uint8_t*)0x7fff001fefbe = t470;
    *(uint8_t*)0x7fff001fefbd = t471;
    *(uint8_t*)0x7fff001fefbc = t472;
    *(uint8_t*)0x7fff001fefbb = t473;
    *(uint8_t*)0x7fff001fefba = t474;
    *(uint8_t*)0x7fff001fefb9 = t475;
    *(uint64_t*)0x7fff001fefb8 = v6723;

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
    *(uint8_t*)0x7fff001fefd7 = 0xff;
    *(uint8_t*)0x7fff001fefd6 = 0xff;
    *(uint8_t*)0x7fff001fefd5 = 0xff;
    *(uint8_t*)0x7fff001fefd4 = 0xff;
    *(uint8_t*)0x7fff001fefd3 = 0xff;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xff;
    *(uint64_t*)0x7fff001fefd0 = v6727;

    // 0x1803d2c7d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v7353;

    // 0x1814cc894: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v7386;

    // 0x1814cc8a5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7407;

    // 0x180558dab: push rbp
    *(uint8_t*)0x7fff001fee37 = t469;
    *(uint8_t*)0x7fff001fee36 = t470;
    *(uint8_t*)0x7fff001fee35 = t471;
    *(uint8_t*)0x7fff001fee34 = t472;
    *(uint8_t*)0x7fff001fee33 = t473;
    *(uint8_t*)0x7fff001fee32 = t474;
    *(uint8_t*)0x7fff001fee31 = t475;
    *(uint64_t*)0x7fff001fee30 = v6723;

    // 0x180558dbb: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x7f;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xb6;
    *(uint64_t*)0x7fff001fed30 = v7468;

    // 0x180558dd4: cmp r14, rax
    *(bytes<0>*)<sym> = 0x757ca394e05b92d5;

    // 0x180558de7: cmp r14, rax
    *(bytes<0>*)<sym> = 0x757ca394e05b92d6;

    // 0x180558ded: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7514;

    // 0x180558e74: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v7639;

    // 0x180558e92: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v7669;

    // 0x180558f53: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v7349;

    // 0x180558fe8: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v8050;

    // 0x180558ff0: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8065;

    // 0x180559036: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc8d04ea4fdfee39e;

    // 0x180559040: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0xbd;
    *(uint8_t*)0x7fff001fed86 = 0x63;
    *(uint8_t*)0x7fff001fed85 = 0x6e;
    *(uint8_t*)0x7fff001fed84 = 0x51;
    *(uint8_t*)0x7fff001fed83 = 0xe3;
    *(uint8_t*)0x7fff001fed82 = 0xb5;
    *(uint8_t*)0x7fff001fed81 = 0x4f;
    *(uint64_t*)0x7fff001fed80 = v8164;

    // 0x18055904b: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t476;
    *(uint8_t*)0x7fff001fedf6 = t477;
    *(uint8_t*)0x7fff001fedf5 = t478;
    *(uint8_t*)0x7fff001fedf4 = t479;
    *(uint8_t*)0x7fff001fedf3 = t480;
    *(uint8_t*)0x7fff001fedf2 = t481;
    *(uint8_t*)0x7fff001fedf1 = t482;
    *(uint64_t*)0x7fff001fedf0 = v8177;

    // 0x180559053: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t483;
    *(uint8_t*)0x7fff001fee26 = t484;
    *(uint8_t*)0x7fff001fee25 = t485;
    *(uint8_t*)0x7fff001fee24 = t486;
    *(uint8_t*)0x7fff001fee23 = t487;
    *(uint8_t*)0x7fff001fee22 = t488;
    *(uint8_t*)0x7fff001fee21 = t489;
    *(uint64_t*)0x7fff001fee20 = v8190;

    // 0x18055905b: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x80;
    *(uint8_t*)0x7fff001fedba = 0x3d;
    *(uint8_t*)0x7fff001fedb9 = 0x2c;
    *(uint64_t*)0x7fff001fedb8 = v8203;

    // 0x180559066: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v8216;

    // 0x180559078: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t490;
    *(uint8_t*)0x7fff001fed96 = t491;
    *(uint8_t*)0x7fff001fed95 = t492;
    *(uint8_t*)0x7fff001fed94 = t493;
    *(uint8_t*)0x7fff001fed93 = t494;
    *(uint8_t*)0x7fff001fed92 = t495;
    *(uint8_t*)0x7fff001fed91 = t496;
    *(uint64_t*)0x7fff001fed90 = v8231;

    // 0x180559086: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t497;
    *(uint8_t*)0x7fff001fed8e = t498;
    *(uint8_t*)0x7fff001fed8d = t499;
    *(uint8_t*)0x7fff001fed8c = t500;
    *(uint8_t*)0x7fff001fed8b = t501;
    *(uint8_t*)0x7fff001fed8a = t502;
    *(uint8_t*)0x7fff001fed89 = t503;
    *(uint64_t*)0x7fff001fed88 = v8244;

    // 0x180559098: mov qword ptr [rbx + rcx], r8
    *(uint8_t*)0x7fff001feddf = t497;
    *(uint8_t*)0x7fff001fedde = t498;
    *(uint8_t*)0x7fff001feddd = t499;
    *(uint8_t*)0x7fff001feddc = t500;
    *(uint8_t*)0x7fff001feddb = t501;
    *(uint8_t*)0x7fff001fedda = t502;
    *(uint8_t*)0x7fff001fedd9 = t503;
    *(uint64_t*)0x7fff001fedd8 = v8244;

    // 0x18055909c: mov qword ptr [r11 + rcx], rdx
    *(uint8_t*)0x7fff001feddf = t476;
    *(uint8_t*)0x7fff001fedde = t477;
    *(uint8_t*)0x7fff001feddd = t478;
    *(uint8_t*)0x7fff001feddc = t479;
    *(uint8_t*)0x7fff001feddb = t480;
    *(uint8_t*)0x7fff001fedda = t481;
    *(uint8_t*)0x7fff001fedd9 = t482;
    *(uint64_t*)0x7fff001fedd8 = v8177;

    // 0x1805590a0: mov qword ptr [rdi + rcx], rax
    *(uint8_t*)0x7fff001feddf = t490;
    *(uint8_t*)0x7fff001fedde = t491;
    *(uint8_t*)0x7fff001feddd = t492;
    *(uint8_t*)0x7fff001feddc = t493;
    *(uint8_t*)0x7fff001feddb = t494;
    *(uint8_t*)0x7fff001fedda = t495;
    *(uint8_t*)0x7fff001fedd9 = t496;
    *(uint64_t*)0x7fff001fedd8 = v8231;

    // 0x1805590b1: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8300;

    // 0x1805590c8: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe5e24989d82b6faf;

    // 0x1805590ce: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8339;

    // 0x1805590e1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe5e24989d82b6fb0;

    // 0x180559113: mov qword ptr [r13 + rdi], rcx
    *(uint64_t*)0x7fff001fedd8 = v8413;

    // 0x180559120: mov qword ptr [rdi + rsi], rcx
    *(uint8_t*)0x7fff001feddf = 0x75;
    *(uint8_t*)0x7fff001fedde = 0x58;
    *(uint8_t*)0x7fff001feddd = 0xa7;
    *(uint8_t*)0x7fff001feddc = 0xe7;
    *(uint8_t*)0x7fff001feddb = 0x81;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0x73;
    *(uint64_t*)0x7fff001fedd8 = v8426;

    // 0x18055918f: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t504;
    *(uint8_t*)0x7fff001fed56 = t505;
    *(uint8_t*)0x7fff001fed55 = t506;
    *(uint8_t*)0x7fff001fed54 = t507;
    *(uint8_t*)0x7fff001fed53 = t508;
    *(uint8_t*)0x7fff001fed52 = t509;
    *(uint8_t*)0x7fff001fed51 = t510;
    *(uint64_t*)0x7fff001fed50 = v8552;

    // 0x1805591b0: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t511;
    *(uint8_t*)0x7fff001fed4e = t512;
    *(uint8_t*)0x7fff001fed4d = t513;
    *(uint8_t*)0x7fff001fed4c = t514;
    *(uint8_t*)0x7fff001fed4b = t515;
    *(uint8_t*)0x7fff001fed4a = t516;
    *(uint8_t*)0x7fff001fed49 = t517;
    *(uint64_t*)0x7fff001fed48 = v8592;

    // 0x1805591c8: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8629;

    // 0x1805591f0: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = t518;
    *(uint8_t*)0x7fff001fed66 = t519;
    *(uint8_t*)0x7fff001fed65 = t520;
    *(uint8_t*)0x7fff001fed64 = t521;
    *(uint8_t*)0x7fff001fed63 = t522;
    *(uint8_t*)0x7fff001fed62 = t523;
    *(uint8_t*)0x7fff001fed61 = t524;
    *(uint64_t*)0x7fff001fed60 = v8257;

    // 0x18055922d: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t525;
    *(uint8_t*)0x7fff001fed5e = t526;
    *(uint8_t*)0x7fff001fed5d = t527;
    *(uint8_t*)0x7fff001fed5c = t528;
    *(uint8_t*)0x7fff001fed5b = t529;
    *(uint8_t*)0x7fff001fed5a = t530;
    *(uint8_t*)0x7fff001fed59 = t531;
    *(uint64_t*)0x7fff001fed58 = v8757;

    // 0x180559264: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8821;

    // 0x180559272: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t532;
    *(uint8_t*)0x7fff001fed3e = t533;
    *(uint8_t*)0x7fff001fed3d = t534;
    *(uint8_t*)0x7fff001fed3c = t535;
    *(uint8_t*)0x7fff001fed3b = t536;
    *(uint8_t*)0x7fff001fed3a = t537;
    *(uint8_t*)0x7fff001fed39 = t538;
    *(uint64_t*)0x7fff001fed38 = v8850;

    // 0x18055929f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc2c33d4f01b9a754;

    // 0x18055939b: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9199;

    // 0x1805593e8: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9284;

    // 0x1805593f9: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t539;
    *(uint8_t*)0x7fff001fed46 = t540;
    *(uint8_t*)0x7fff001fed45 = t541;
    *(uint8_t*)0x7fff001fed44 = t542;
    *(uint8_t*)0x7fff001fed43 = t543;
    *(uint8_t*)0x7fff001fed42 = t544;
    *(uint8_t*)0x7fff001fed41 = t545;
    *(uint64_t*)0x7fff001fed40 = v9315;

    // 0x1805594df: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9581;

    // 0x18055952b: cmp r12, rcx
    *(bytes<0>*)<sym> = t546;

    // 0x18055959b: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9733;

    // 0x1805595a2: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xb0;
    *(uint8_t*)0x7fff001fedb6 = 0xc2;
    *(uint8_t*)0x7fff001fedb5 = 0xb2;
    *(uint8_t*)0x7fff001fedb4 = 0x4;
    *(uint8_t*)0x7fff001fedb3 = 0xb0;
    *(uint8_t*)0x7fff001fedb2 = 0x53;
    *(uint8_t*)0x7fff001fedb1 = 0x8b;
    *(uint64_t*)0x7fff001fedb0 = v9841;

    // 0x1805595b0: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x64;
    *(uint8_t*)0x7fff001fedc6 = 0x38;
    *(uint8_t*)0x7fff001fedc5 = 0xf4;
    *(uint8_t*)0x7fff001fedc4 = 0x8d;
    *(uint8_t*)0x7fff001fedc3 = 0x26;
    *(uint8_t*)0x7fff001fedc2 = 0xc6;
    *(uint8_t*)0x7fff001fedc1 = 0x5;
    *(uint64_t*)0x7fff001fedc0 = v8627;

    // 0x1805595e4: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9910;

    // 0x1805595f4: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9943;

    // 0x1805595ff: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t547;
    *(uint8_t*)0x7fff001fedfe = t548;
    *(uint8_t*)0x7fff001fedfd = t549;
    *(uint8_t*)0x7fff001fedfc = t550;
    *(uint8_t*)0x7fff001fedfb = t551;
    *(uint8_t*)0x7fff001fedfa = t552;
    *(uint8_t*)0x7fff001fedf9 = t553;
    *(uint64_t*)0x7fff001fedf8 = v9965;

    // 0x180559620: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xff;
    *(uint8_t*)0x7fff001fed7e = 0xff;
    *(uint8_t*)0x7fff001fed7d = 0xff;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0xff;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xf1;
    *(uint64_t*)0x7fff001fed78 = v9997;

    // 0x18055963a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10035;

    // 0x180559651: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v10078;

    // 0x180559660: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10098;

    // 0x1805596ac: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x3d2c66;

    // 0x1805596b5: cmp r13d, r14d
    *(bytes<0>*)<sym> = 0xffbfaff8;

    // 0x1805596e5: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x3;

    // 0x1805596f3: cmp eax, r14d
    *(bytes<0>*)<sym> = 0x3;

    // 0x1805596fd: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xfffffffc;

    // 0x180559717: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x7ffffffc;

    // 0x1805597a7: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t554;
    *(uint8_t*)0x7fff001fee16 = t555;
    *(uint8_t*)0x7fff001fee15 = t556;
    *(uint8_t*)0x7fff001fee14 = t557;
    *(uint8_t*)0x7fff001fee13 = t558;
    *(uint8_t*)0x7fff001fee12 = t559;
    *(uint8_t*)0x7fff001fee11 = t560;
    *(uint64_t*)0x7fff001fee10 = v10550;

    // 0x1805597c2: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t561;
    *(uint8_t*)0x7fff001fee26 = t562;
    *(uint8_t*)0x7fff001fee25 = t563;
    *(uint8_t*)0x7fff001fee24 = t564;
    *(uint8_t*)0x7fff001fee23 = t565;
    *(uint8_t*)0x7fff001fee22 = t566;
    *(uint8_t*)0x7fff001fee21 = t567;
    *(uint64_t*)0x7fff001fee20 = v10592;

    // 0x180559812: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x1cf24942;

    // 0x180559823: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0xffdb7dfc;

    // 0x18055982b: cmp r13d, r8d
    *(bytes<0>*)<sym> = 0x3ba68be2;

    // 0x180559861: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0xf72e2870;

    // 0x18055986e: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0xbbbfef80;

    // 0x180559878: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x3bbfef80;

    // 0x18055988a: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0xf176f5d5;

    // 0x1805598e1: mov edx, ebx
    *(bytes<0>*)<sym> = t568;

    // 0x1805598e3: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t569;
    *(uint8_t*)0x7fff001fee16 = t570;
    *(uint8_t*)0x7fff001fee15 = t571;
    *(uint8_t*)0x7fff001fee14 = t572;
    *(uint8_t*)0x7fff001fee13 = t573;
    *(uint8_t*)0x7fff001fee12 = t574;
    *(uint8_t*)0x7fff001fee11 = t575;
    *(uint64_t*)0x7fff001fee10 = v11061;

    // 0x1805598e7: sub qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t576;
    *(uint8_t*)0x7fff001fed96 = t577;
    *(uint8_t*)0x7fff001fed95 = t578;
    *(uint8_t*)0x7fff001fed94 = t579;
    *(uint8_t*)0x7fff001fed93 = t580;
    *(uint8_t*)0x7fff001fed92 = t581;
    *(uint8_t*)0x7fff001fed91 = t582;
    *(uint64_t*)0x7fff001fed90 = t583;

    // 0x18055990e: mov qword ptr [rax], rdi
    *(uint8_t*)0x7fff001fee47 = 0xb0;
    *(uint8_t*)0x7fff001fee46 = 0xc2;
    *(uint8_t*)0x7fff001fee45 = 0xb2;
    *(uint8_t*)0x7fff001fee44 = 0x4;
    *(uint8_t*)0x7fff001fee43 = 0xb0;
    *(uint8_t*)0x7fff001fee42 = 0x53;
    *(uint8_t*)0x7fff001fee41 = 0x8b;
    *(uint64_t*)0x7fff001fee40 = v11111;

    // 0x180559915: mov qword ptr [rax + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t584;
    *(uint8_t*)0x7fff001fee7e = t585;
    *(uint8_t*)0x7fff001fee7d = t586;
    *(uint8_t*)0x7fff001fee7c = t587;
    *(uint8_t*)0x7fff001fee7b = t588;
    *(uint8_t*)0x7fff001fee7a = t589;
    *(uint8_t*)0x7fff001fee79 = t590;
    *(uint64_t*)0x7fff001fee78 = v11124;

    // 0x180559919: mov qword ptr [rax + 0x78], r12
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0xe;
    *(uint64_t*)0x7fff001feeb8 = v10514;

    // 0x18055991d: mov qword ptr [rax + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t591;
    *(uint8_t*)0x7fff001feec6 = t592;
    *(uint8_t*)0x7fff001feec5 = t593;
    *(uint8_t*)0x7fff001feec4 = t594;
    *(uint8_t*)0x7fff001feec3 = t595;
    *(uint8_t*)0x7fff001feec2 = t596;
    *(uint8_t*)0x7fff001feec1 = t597;
    *(uint64_t*)0x7fff001feec0 = v11047;

    // 0x1805599f9: movzx r15d, r15b
    *(bytes<0>*)<sym> = t598;
    *(bytes<0>*)<sym> = t599;

    // 0x180559a10: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t600;
    *(uint8_t*)0x7fff001fef36 = t601;
    *(uint8_t*)0x7fff001fef35 = t602;
    *(uint8_t*)0x7fff001fef34 = t603;
    *(uint8_t*)0x7fff001fef33 = t604;
    *(uint8_t*)0x7fff001fef32 = t605;
    *(uint8_t*)0x7fff001fef31 = t606;
    *(uint64_t*)0x7fff001fef30 = v11407;

    // 0x180559a2e: mov qword ptr [r12 + 0x120], r11
    *(uint8_t*)0x7fff001fef67 = t607;
    *(uint8_t*)0x7fff001fef66 = t608;
    *(uint8_t*)0x7fff001fef65 = t609;
    *(uint8_t*)0x7fff001fef64 = t610;
    *(uint8_t*)0x7fff001fef63 = t611;
    *(uint8_t*)0x7fff001fef62 = t612;
    *(uint8_t*)0x7fff001fef61 = t613;
    *(uint64_t*)0x7fff001fef60 = v11444;

    // 0x180559a63: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t614;
    *(uint8_t*)0x7fff001fefb6 = t615;
    *(uint8_t*)0x7fff001fefb5 = t616;
    *(uint8_t*)0x7fff001fefb4 = t617;
    *(uint8_t*)0x7fff001fefb3 = t618;
    *(uint8_t*)0x7fff001fefb2 = t619;
    *(uint8_t*)0x7fff001fefb1 = t620;
    *(uint64_t*)0x7fff001fefb0 = v11515;

    // 0x180559ac8: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x1;
    *(uint8_t*)0x7fff001fefdb = 0x80;
    *(uint8_t*)0x7fff001fefda = 0x39;
    *(uint8_t*)0x7fff001fefd9 = 0xcf;
    *(uint64_t*)0x7fff001fefd8 = v11611;

    // 0x180559b42: mov qword ptr [r12 + 0x1a0], r8
    *(uint8_t*)0x7fff001fefe7 = t621;
    *(uint8_t*)0x7fff001fefe6 = t622;
    *(uint8_t*)0x7fff001fefe5 = t623;
    *(uint8_t*)0x7fff001fefe4 = t624;
    *(uint8_t*)0x7fff001fefe3 = t625;
    *(uint8_t*)0x7fff001fefe2 = t626;
    *(uint8_t*)0x7fff001fefe1 = t627;
    *(uint64_t*)0x7fff001fefe0 = v11732;
```
