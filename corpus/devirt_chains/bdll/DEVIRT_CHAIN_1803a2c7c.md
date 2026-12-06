# Devirtualized pseudocode — chain bdll_1803a2c7c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a2c7c` |
| seed | `0xd3484052e7625124` |
| insns_emulated | `987` |
| expected_insns | `895` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 878 |
| raw mem_writes | 1117 |
| stmts after lifting | 1995 |
| constant-only writes before fold | 1021 |
| constant-only writes after fold  | 1021 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 506 |
| CSE duplicate RHS avoided | 10 |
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
    t1 = (v2865 - v2859)
    t2 = (v3535 - v2933)
    t3 = (v3699 + v3706)
    t4 = (v3708 - v3679)
    t5 = (v3724 + v3716)
    t6 = (v3747 + v3753)
    t7 = (v3991 + v3706)
    t8 = (v3998 - v3982)
    t9 = (v4014 + v4006)
   t10 = (v4093 - v4089)
   t11 = (v4089 + v4068)
   t12 = (v4107 + v4103)
   t13 = (v2863 - v3026)
   t14 = (v4172 - v4138)
   t15 = (v4201 - v4197)
   t16 = (v4217 + v4209)
   t17 = (v4138 + v3026)
   t18 = (v4229 + v4197)
   t19 = (v4237 + v4245)
   t20 = concat(extract<63:8>(v4209), 0x0)
   t21 = (v4339 ^ v4337)
   t22 = (v4341 * v4337)
   t23 = (v4352 >> 0x3c)
   t24 = (v4361 >> 0x20)
   t25 = (v4363 >> (zext<64>(extract<7:0>(v4354)) & 0x3f))
   t26 = (v4379 ^ v4377)
   t27 = (v4381 * v4377)
   t28 = (v4392 >> 0x3c)
   t29 = (v4401 >> 0x20)
   t30 = (v4403 >> (zext<64>(extract<7:0>(v4394)) & 0x3f))
   t31 = (v4370 ^ v4348)
   t32 = (v4417 * v4337)
   t33 = (v4410 ^ v4388)
   t34 = (v4428 * v4377)
   t35 = (v4441 ^ v4439)
   t36 = (v4443 * v4439)
   t37 = (v4454 >> 0x3c)
   t38 = (v4463 >> 0x20)
   t39 = (v4465 >> (zext<64>(extract<7:0>(v4456)) & 0x3f))
   t40 = (v4472 ^ v4450)
   t41 = (v4479 * v4439)
   t42 = (v4486 ^ v4424)
   t43 = (v4499 ^ v4497)
   t44 = (v4512 * v4497)
   t45 = (v4523 >> 0x3c)
   t46 = (v4532 >> 0x20)
   t47 = (v4534 >> (zext<64>(extract<7:0>(v4525)) & 0x3f))
   t48 = (v4548 ^ v4490)
   t49 = (v4541 ^ v4519)
   t50 = (v4557 * v4497)
   t51 = (v4564 ^ v4424)
   t52 = (v4575 ^ v4568)
   t53 = (v4435 ^ v4424)
   t54 = (v4602 + v4584)
   t55 = (v4577 | v4550)
   t56 = concat(0x0, ((v4624 == 1) ? 0x1 : 0x0))
   t57 = (v4630 ^ v4628)
   t58 = (v4632 * v4628)
   t59 = (v4643 >> 0x3c)
   t60 = (v4652 >> 0x20)
   t61 = (v4654 >> (zext<64>(extract<7:0>(v4645)) & 0x3f))
   t62 = (v4661 ^ v4639)
   t63 = (v4668 * v4628)
   t64 = (v4675 ^ v4424)
   t65 = concat(0x0, ((v4701 == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v4749)
   t67 = (v4604 * v4757)
   t68 = (v4954 - v4915)
   t69 = (v4964 + v4915)
   t70 = (v5129 - v5136)
   t71 = (v5152 + v5144)
   t72 = (v5178 ^ v5174)
   t73 = (v5180 * v5174)
   t74 = (v5191 >> 0x3c)
   t75 = (v5200 >> 0x20)
   t76 = (v5202 >> (zext<64>(extract<7:0>(v5193)) & 0x3f))
   t77 = (v5218 ^ v5216)
   t78 = (v5220 * v5216)
   t79 = (v5231 >> 0x3c)
   t80 = (v5240 >> 0x20)
   t81 = (v5242 >> (zext<64>(extract<7:0>(v5233)) & 0x3f))
   t82 = (v5209 ^ v5187)
   t83 = (v5256 * v5174)
   t84 = (v5249 ^ v5227)
   t85 = (v5267 * v5216)
   t86 = (v5263 ^ v5274)
   t87 = (v5285 ^ v5278)
   t88 = (v5296 ^ v5294)
   t89 = (v5298 * v5294)
   t90 = (v5309 >> 0x3c)
   t91 = (v5318 >> 0x20)
   t92 = (v5320 >> (zext<64>(extract<7:0>(v5311)) & 0x3f))
   t93 = (v5327 ^ v5305)
   t94 = (v5334 * v5294)
   t95 = (v5341 ^ v5274)
   t96 = (v5352 ^ v5345)
   t97 = (v5363 ^ v5361)
   t98 = (v5365 * v5361)
   t99 = (v5376 >> 0x3c)
  t100 = (v5385 >> 0x20)
  t101 = (v5387 >> (zext<64>(extract<7:0>(v5378)) & 0x3f))
  t102 = (v5354 | v5287)
  t103 = (v5394 ^ v5372)
  t104 = (v5408 * v5361)
  t105 = (v5415 ^ v5274)
  t106 = (v5426 ^ v5419)
  t107 = (v5459 - v5166)
  t108 = (v5428 | v5401)
  t109 = concat(0x0, ((v5491 == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v5497)
  t111 = (v5176 ^ v5516)
  t112 = (v5518 * v5516)
  t113 = (v5529 >> 0x3c)
  t114 = (v5538 >> 0x20)
  t115 = (v5540 >> (zext<64>(extract<7:0>(v5531)) & 0x3f))
  t116 = (v5547 ^ v5525)
  t117 = (v5554 * v5516)
  t118 = (v5561 ^ v5274)
  t119 = (v5583 - v5166)
  t120 = (v5585 - v5482)
  t121 = (v5601 + v5593)
  t122 = (v5603 * v5498)
  t123 = (v5482 + v5796)
  t124 = (v5811 + v5166)
  t125 = (v5821 - v5813)
  t126 = (v6011 - v5166)
  t127 = (v6018 - v5482)
  t128 = (v6026 - v5796)
  t129 = (v6050 + v6042)
  t130 = (v5813 + v2805)
  t131 = (v6076 + v6068)
  t132 = (v6109 - v5932)
  t133 = zext<?>(v6132)
  t134 = (v6149 * v6111)
  t135 = (v5932 + v6164)
  t136 = (v6176 - v6168)
  t137 = (v6164 + v6188)
  t138 = (v6111 - v6192)
  t139 = (v6208 * v6130)
  t140 = (v6214 + v6210)
  t141 = (v6210 - v6226)
  t142 = (v6249 + v6241)
  t143 = (v6282 + v6274)
  t144 = (v6274 - v6292)
  t145 = (v6315 + v6307)
  t146 = (v6317 * v6325)
  t147 = (v6307 - v6327)
  t148 = (v6350 + v6342)
  t149 = (v6385 + v6375)
  t150 = (v6417 - v6168)
  t151 = (v6419 - v6188)
  t152 = (v6188 + v6168)
  t153 = (v6443 * v6325)
  t154 = (v6427 - v6445)
  t155 = (v6435 + v6445)
  t156 = concat(extract<63:8>(v6477), 0x18)
  t157 = (v6510 - v6512)
  t158 = zext<?>(v6524)
  t159 = zext<?>(v6532)
  t160 = (v6533 * v6514)
  t161 = (v6556 - v6512)
  t162 = (v6540 + v6512)
  t163 = (v6558 + v6572)
  t164 = (v6579 - v6540)
  t165 = (v6618 - v6620)
  t166 = (v6622 + v6630)
  t167 = (v6640 * v6632)
  t168 = (v6646 - v6642)
  t169 = (v6656 + v6642)
  t170 = (v6660 + v6620)
  t171 = -(v6668)
  t172 = (v6632 - v6660)
  t173 = (v6698 + v6630)
  t174 = (v6723 - v6660)
  t175 = (v6725 + v6716)
  t176 = (v6733 - v6670)
  t177 = (v6755 - v6751)
  t178 = (v6763 * v6771)
  t179 = (v6777 - v6751)
  t180 = (v6785 - v6773)
  t181 = (v6801 + v6793)
  t182 = (v6660 + v3753)
  t183 = (v6819 + v6751)
  t184 = (v6827 + v6773)
  t185 = (v6866 - v6874)
  t186 = (v6884 + v6876)
  t187 = (v6917 - v6919)
  t188 = (v6929 * v6921)
  t189 = (v6919 + v6931)
  t190 = (v6943 - v6935)
  t191 = (v6931 + v6953)
  t192 = (v6921 - v6957)
  t193 = (v6973 - v6935)
  t194 = (v6975 - v6953)
  t195 = (v6953 + v6935)
  t196 = (v6965 * v6771)
  t197 = (v6983 - v6999)
  t198 = (v6991 + v6999)
  t199 = (v6548 - v7042)
  t200 = (v7044 + v6572)
  t201 = (v7083 * v7085)
  t202 = (v7085 * v7091)
  t203 = (v7097 - v7093)
  t204 = (v7111 | v6771)
  t205 = (v7091 - v7093)
  t206 = (v7134 - v7107)
  t207 = (v7142 * v7127)
  t208 = (v7093 + v4068)
  t209 = (v7154 + v7107)
  t210 = (v7162 + v7150)
  t211 = (v7191 - v7189)
  t212 = (v7201 + v7193)
  t213 = (v7203 * v6771)
  t214 = (v7189 + v2805)
  t215 = (v7225 + v7223)
  t216 = (v7227 + v7211)
  t217 = (v7087 + v2844)
  t218 = (v7254 + v6226)
  t219 = (v7270 + v6292)
  t220 = (v7278 + v6327)
  t221 = (v7310 + v7302)
  t222 = (v7312 + v6090)
  t223 = (v7474 * v7472)
  t224 = (v7480 >> 0x20)
  t225 = (v7489 >> 0x3c)
  t226 = (v7482 >> (zext<64>(extract<7:0>(v7491)) & 0x3f))
  t227 = (v7498 ^ v7476)
  t228 = (v7505 * v7472)
  t229 = (v7512 ^ v7470)
  t230 = (v7523 * v7516)
  t231 = (v7529 ^ v7525)
  t232 = (v7516 * v7546)
  t233 = (v7552 ^ v7548)
  t234 = (v7571 * v7468)
  t235 = extract<127:64>((zext<?>(v7571) * zext<?>(v7468)))
  t236 = extract<63:0>(bvudiv(concat(v7574, v7573), zext<?>(v7360)))
  t237 = extract<63:0>(bvurem(concat(v7574, v7573), zext<?>(v7360)))
  t238 = extract<63:56>(v2059)
  t239 = extract<55:48>(v2059)
  t240 = extract<47:40>(v2059)
  t241 = extract<39:32>(v2059)
  t242 = extract<31:24>(v2059)
  t243 = extract<23:16>(v2059)
  t244 = extract<15:8>(v2059)
  t245 = extract<63:56>(v2050)
  t246 = extract<55:48>(v2050)
  t247 = extract<47:40>(v2050)
  t248 = extract<39:32>(v2050)
  t249 = extract<31:24>(v2050)
  t250 = extract<23:16>(v2050)
  t251 = extract<15:8>(v2050)
  t252 = extract<63:56>(v2056)
  t253 = extract<55:48>(v2056)
  t254 = extract<47:40>(v2056)
  t255 = extract<39:32>(v2056)
  t256 = extract<31:24>(v2056)
  t257 = extract<23:16>(v2056)
  t258 = extract<15:8>(v2056)
  t259 = extract<63:56>(v2048)
  t260 = extract<55:48>(v2048)
  t261 = extract<47:40>(v2048)
  t262 = extract<39:32>(v2048)
  t263 = extract<31:24>(v2048)
  t264 = extract<23:16>(v2048)
  t265 = extract<15:8>(v2048)
  t266 = extract<63:56>(v2049)
  t267 = extract<55:48>(v2049)
  t268 = extract<47:40>(v2049)
  t269 = extract<39:32>(v2049)
  t270 = extract<31:24>(v2049)
  t271 = extract<23:16>(v2049)
  t272 = extract<15:8>(v2049)
  t273 = extract<63:56>(v2055)
  t274 = extract<55:48>(v2055)
  t275 = extract<47:40>(v2055)
  t276 = extract<39:32>(v2055)
  t277 = extract<31:24>(v2055)
  t278 = extract<23:16>(v2055)
  t279 = extract<15:8>(v2055)
  t280 = extract<63:56>(v2054)
  t281 = extract<55:48>(v2054)
  t282 = extract<47:40>(v2054)
  t283 = extract<39:32>(v2054)
  t284 = extract<31:24>(v2054)
  t285 = extract<23:16>(v2054)
  t286 = extract<15:8>(v2054)
  t287 = extract<63:56>(v2051)
  t288 = extract<55:48>(v2051)
  t289 = extract<47:40>(v2051)
  t290 = extract<39:32>(v2051)
  t291 = extract<31:24>(v2051)
  t292 = extract<23:16>(v2051)
  t293 = extract<15:8>(v2051)
  t294 = extract<63:56>(v2247)
  t295 = extract<55:48>(v2247)
  t296 = extract<47:40>(v2247)
  t297 = extract<39:32>(v2247)
  t298 = extract<31:24>(v2247)
  t299 = extract<23:16>(v2247)
  t300 = extract<15:8>(v2247)
  t301 = extract<63:56>(v2058)
  t302 = extract<55:48>(v2058)
  t303 = extract<47:40>(v2058)
  t304 = extract<39:32>(v2058)
  t305 = extract<31:24>(v2058)
  t306 = extract<23:16>(v2058)
  t307 = extract<15:8>(v2058)
  t308 = extract<63:56>(v2053)
  t309 = extract<55:48>(v2053)
  t310 = extract<47:40>(v2053)
  t311 = extract<39:32>(v2053)
  t312 = extract<31:24>(v2053)
  t313 = extract<23:16>(v2053)
  t314 = extract<15:8>(v2053)
  t315 = extract<63:56>(v2057)
  t316 = extract<55:48>(v2057)
  t317 = extract<47:40>(v2057)
  t318 = extract<39:32>(v2057)
  t319 = extract<31:24>(v2057)
  t320 = extract<23:16>(v2057)
  t321 = extract<15:8>(v2057)
  t322 = extract<63:56>(v2818)
  t323 = extract<55:48>(v2818)
  t324 = extract<47:40>(v2818)
  t325 = extract<39:32>(v2818)
  t326 = extract<31:24>(v2818)
  t327 = extract<23:16>(v2818)
  t328 = extract<15:8>(v2818)
  t329 = extract<63:56>(v2831)
  t330 = extract<55:48>(v2831)
  t331 = extract<47:40>(v2831)
  t332 = extract<39:32>(v2831)
  t333 = extract<31:24>(v2831)
  t334 = extract<23:16>(v2831)
  t335 = extract<15:8>(v2831)
  t336 = extract<63:56>(v2846)
  t337 = extract<55:48>(v2846)
  t338 = extract<47:40>(v2846)
  t339 = extract<39:32>(v2846)
  t340 = extract<31:24>(v2846)
  t341 = extract<23:16>(v2846)
  t342 = extract<15:8>(v2846)
  t343 = extract<63:56>(v2859)
  t344 = extract<55:48>(v2859)
  t345 = extract<47:40>(v2859)
  t346 = extract<39:32>(v2859)
  t347 = extract<31:24>(v2859)
  t348 = extract<23:16>(v2859)
  t349 = extract<15:8>(v2859)
  t350 = extract<63:56>(v2910)
  t351 = extract<55:48>(v2910)
  t352 = extract<47:40>(v2910)
  t353 = extract<39:32>(v2910)
  t354 = extract<31:24>(v2910)
  t355 = extract<23:16>(v2910)
  t356 = extract<15:8>(v2910)
  t357 = extract<63:56>(v2935)
  t358 = extract<55:48>(v2935)
  t359 = extract<47:40>(v2935)
  t360 = extract<39:32>(v2935)
  t361 = extract<31:24>(v2935)
  t362 = extract<23:16>(v2935)
  t363 = extract<15:8>(v2935)
  t364 = extract<63:56>(v2961)
  t365 = extract<55:48>(v2961)
  t366 = extract<47:40>(v2961)
  t367 = extract<39:32>(v2961)
  t368 = extract<31:24>(v2961)
  t369 = extract<23:16>(v2961)
  t370 = extract<15:8>(v2961)
  t371 = extract<63:56>(v2987)
  t372 = extract<55:48>(v2987)
  t373 = extract<47:40>(v2987)
  t374 = extract<39:32>(v2987)
  t375 = extract<31:24>(v2987)
  t376 = extract<23:16>(v2987)
  t377 = extract<15:8>(v2987)
  t378 = extract<63:56>(v3000)
  t379 = extract<55:48>(v3000)
  t380 = extract<47:40>(v3000)
  t381 = extract<39:32>(v3000)
  t382 = extract<31:24>(v3000)
  t383 = extract<23:16>(v3000)
  t384 = extract<15:8>(v3000)
  t385 = extract<63:56>(v2933)
  t386 = extract<55:48>(v2933)
  t387 = extract<47:40>(v2933)
  t388 = extract<39:32>(v2933)
  t389 = extract<31:24>(v2933)
  t390 = extract<23:16>(v2933)
  t391 = extract<15:8>(v2933)
  t392 = extract<63:56>(v3726)
  t393 = extract<55:48>(v3726)
  t394 = extract<47:40>(v3726)
  t395 = extract<39:32>(v3726)
  t396 = extract<31:24>(v3726)
  t397 = extract<23:16>(v3726)
  t398 = extract<15:8>(v3726)
  t399 = extract<63:56>(v3772)
  t400 = extract<55:48>(v3772)
  t401 = extract<47:40>(v3772)
  t402 = extract<39:32>(v3772)
  t403 = extract<31:24>(v3772)
  t404 = extract<23:16>(v3772)
  t405 = extract<15:8>(v3772)
  t406 = extract<63:56>(v4016)
  t407 = extract<55:48>(v4016)
  t408 = extract<47:40>(v4016)
  t409 = extract<39:32>(v4016)
  t410 = extract<31:24>(v4016)
  t411 = extract<23:16>(v4016)
  t412 = extract<15:8>(v4016)
  t413 = extract<63:56>(v4115)
  t414 = extract<55:48>(v4115)
  t415 = extract<47:40>(v4115)
  t416 = extract<39:32>(v4115)
  t417 = extract<31:24>(v4115)
  t418 = extract<23:16>(v4115)
  t419 = extract<15:8>(v4115)
  t420 = extract<63:56>(v4249)
  t421 = extract<55:48>(v4249)
  t422 = extract<47:40>(v4249)
  t423 = extract<39:32>(v4249)
  t424 = extract<31:24>(v4249)
  t425 = extract<23:16>(v4249)
  t426 = extract<15:8>(v4249)
  t427 = extract<63:56>(v4227)
  t428 = extract<55:48>(v4227)
  t429 = extract<47:40>(v4227)
  t430 = extract<39:32>(v4227)
  t431 = extract<31:24>(v4227)
  t432 = extract<23:16>(v4227)
  t433 = extract<15:8>(v4227)
  t434 = extract<63:56>(v4584)
  t435 = extract<55:48>(v4584)
  t436 = extract<47:40>(v4584)
  t437 = extract<39:32>(v4584)
  t438 = extract<31:24>(v4584)
  t439 = extract<23:16>(v4584)
  t440 = extract<15:8>(v4584)
  t441 = (v4679 - v4686)
  t442 = (extract<31:0>(v4705) & extract<31:0>(v4626))
  t443 = extract<63:56>(v4750)
  t444 = extract<55:48>(v4750)
  t445 = extract<47:40>(v4750)
  t446 = extract<39:32>(v4750)
  t447 = extract<31:24>(v4749)
  t448 = extract<23:16>(v4749)
  t449 = extract<15:8>(v4749)
  t450 = (extract<31:0>(v5495) & 0x1)
  t451 = extract<63:56>(v5498)
  t452 = extract<55:48>(v5498)
  t453 = extract<47:40>(v5498)
  t454 = extract<39:32>(v5498)
  t455 = extract<31:24>(v5497)
  t456 = extract<23:16>(v5497)
  t457 = extract<15:8>(v5497)
  t458 = extract<63:56>(v5565)
  t459 = extract<55:48>(v5565)
  t460 = extract<47:40>(v5565)
  t461 = extract<39:32>(v5565)
  t462 = extract<31:24>(v5565)
  t463 = extract<23:16>(v5565)
  t464 = extract<15:8>(v5565)
  t465 = extract<63:56>(v6090)
  t466 = extract<55:48>(v6090)
  t467 = extract<47:40>(v6090)
  t468 = extract<39:32>(v6090)
  t469 = extract<31:24>(v6090)
  t470 = extract<23:16>(v6090)
  t471 = extract<15:8>(v6090)
  t472 = (0x18 & v4749)
  t473 = extract<63:56>(v6142)
  t474 = extract<55:48>(v6142)
  t475 = extract<47:40>(v6142)
  t476 = extract<39:32>(v6142)
  t477 = extract<31:24>(v6132)
  t478 = extract<23:16>(v6132)
  t479 = extract<15:8>(v6132)
  t480 = extract<63:56>(v6226)
  t481 = extract<55:48>(v6226)
  t482 = extract<47:40>(v6226)
  t483 = extract<39:32>(v6226)
  t484 = extract<31:24>(v6226)
  t485 = extract<23:16>(v6226)
  t486 = extract<15:8>(v6226)
  t487 = extract<63:56>(v6292)
  t488 = extract<55:48>(v6292)
  t489 = extract<47:40>(v6292)
  t490 = extract<39:32>(v6292)
  t491 = extract<31:24>(v6292)
  t492 = extract<23:16>(v6292)
  t493 = extract<15:8>(v6292)
  t494 = extract<63:56>(v6327)
  t495 = extract<55:48>(v6327)
  t496 = extract<47:40>(v6327)
  t497 = extract<39:32>(v6327)
  t498 = extract<31:24>(v6327)
  t499 = extract<23:16>(v6327)
  t500 = extract<15:8>(v6327)
  t501 = extract<63:56>(v6477)
  t502 = extract<55:48>(v6477)
  t503 = extract<47:40>(v6477)
  t504 = extract<39:32>(v6477)
  t505 = extract<31:24>(v6477)
  t506 = extract<23:16>(v6477)
  t507 = extract<15:8>(v6477)
  t508 = extract<63:56>(v6469)
  t509 = extract<55:48>(v6469)
  t510 = extract<47:40>(v6469)
  t511 = extract<39:32>(v6469)
  t512 = extract<31:24>(v6469)
  t513 = extract<23:16>(v6469)
  t514 = extract<15:8>(v6469)
  t515 = (0x18 & v6132)
  t516 = (v6524 | v5497)
  t517 = extract<63:56>(v6599)
  t518 = extract<55:48>(v6599)
  t519 = extract<47:40>(v6599)
  t520 = extract<39:32>(v6599)
  t521 = extract<31:24>(v6599)
  t522 = extract<23:16>(v6599)
  t523 = extract<15:8>(v6599)
  t524 = extract<63:56>(v6847)
  t525 = extract<55:48>(v6847)
  t526 = extract<47:40>(v6847)
  t527 = extract<39:32>(v6847)
  t528 = extract<31:24>(v6847)
  t529 = extract<23:16>(v6847)
  t530 = extract<15:8>(v6847)
  t531 = extract<63:56>(v6898)
  t532 = extract<55:48>(v6898)
  t533 = extract<47:40>(v6898)
  t534 = extract<39:32>(v6898)
  t535 = extract<31:24>(v6898)
  t536 = extract<23:16>(v6898)
  t537 = extract<15:8>(v6898)
  t538 = extract<63:56>(v7023)
  t539 = extract<55:48>(v7023)
  t540 = extract<47:40>(v7023)
  t541 = extract<39:32>(v7023)
  t542 = extract<31:24>(v7023)
  t543 = extract<23:16>(v7023)
  t544 = extract<15:8>(v7023)
  t545 = extract<63:56>(v7064)
  t546 = extract<55:48>(v7064)
  t547 = extract<47:40>(v7064)
  t548 = extract<39:32>(v7064)
  t549 = extract<31:24>(v7064)
  t550 = extract<23:16>(v7064)
  t551 = extract<15:8>(v7064)
  t552 = extract<63:56>(v7170)
  t553 = extract<55:48>(v7170)
  t554 = extract<47:40>(v7170)
  t555 = extract<39:32>(v7170)
  t556 = extract<31:24>(v7170)
  t557 = extract<23:16>(v7170)
  t558 = extract<15:8>(v7170)
  t559 = extract<63:56>(v7235)
  t560 = extract<55:48>(v7235)
  t561 = extract<47:40>(v7235)
  t562 = extract<39:32>(v7235)
  t563 = extract<31:24>(v7235)
  t564 = extract<23:16>(v7235)
  t565 = extract<15:8>(v7235)
  t566 = extract<63:56>(v7396)
  t567 = extract<55:48>(v7396)
  t568 = extract<47:40>(v7396)
  t569 = extract<39:32>(v7396)
  t570 = extract<31:24>(v7396)
  t571 = extract<23:16>(v7396)
  t572 = extract<15:8>(v7396)
  t573 = extract<63:56>(v7354)
  t574 = extract<55:48>(v7354)
  t575 = extract<47:40>(v7354)
  t576 = extract<39:32>(v7354)
  t577 = extract<31:24>(v7354)
  t578 = extract<23:16>(v7354)
  t579 = extract<15:8>(v7354)
  t580 = extract<63:56>(v7388)
  t581 = extract<55:48>(v7388)
  t582 = extract<47:40>(v7388)
  t583 = extract<39:32>(v7388)
  t584 = extract<31:24>(v7388)
  t585 = extract<23:16>(v7388)
  t586 = extract<15:8>(v7388)
  t587 = (v7382 & v7531)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180e722a9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18150c5ea: mov rbp, rsp
    rbp = v2770;

    // 0x18150c5f4: mov rdi, r12
    rdi = v2673;

    // 0x18150c5fe: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18150c606: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18150c612: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18150c61b: mov r15, qword ptr [r12 + 0x50]
    r15 = v2234;

    // 0x18150c620: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18150c62c: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x18150c634: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x18150c643: mov rdx, rcx
    rdx = v2863;

    // 0x18150c646: sub rdx, rsi
    rdx = t1;

    // 0x18150c66e: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18150c685: imul rdx, rax
    rdx = v2867;

    // 0x18150c689: mov r12, rax
    r12 = v2925;

    // 0x18150c68c: mov r13, qword ptr [rdi + 0xa0]
    r13 = v2055;

    // 0x18150c693: mov rax, qword ptr [rdi + 0xb8]
    rax = v2054;

    // 0x18150c69e: mov rax, qword ptr [rdi + 0xc0]
    rax = v2398;

    // 0x18150c6ac: mov rax, qword ptr [rdi + 0xc8]
    rax = v2051;

    // 0x18150c6c8: mov rax, qword ptr [rdi + 0x120]
    rax = v2058;

    // 0x18150c6d3: mov rax, qword ptr [rdi + 0x138]
    rax = v2053;

    // 0x18150c6e1: mov rax, qword ptr [rdi + 0x170]
    rax = v2411;

    // 0x18150c6ec: mov rax, qword ptr [rdi + 0x178]
    rax = v2057;

    // 0x18150c702: mov r8, rsi
    r8 = v3028;

    // 0x18150c714: mov r10, r8
    r10 = v3067;

    // 0x18150c71b: or rdx, r10
    rdx = v3034;

    // 0x18150c71e: mov r10, rsi
    r10 = v3028;

    // 0x18150c74a: or r8, r11
    r8 = v3133;

    // 0x18150c776: mov r10, rsi
    r10 = v3028;

    // 0x18150c788: mov r11, r10
    r11 = v3220;

    // 0x18150c78f: or rdi, r11
    rdi = v3187;

    // 0x18150c792: mov r11, rsi
    r11 = v3028;

    // 0x18150c7c1: or r11, r14
    r11 = v3286;

    // 0x18150c7e0: btr r11, 0x3f
    r11 = v3307;

    // 0x18150c7e8: add r11, rsi
    r11 = v3346;

    // 0x18150c7ef: mov rsi, rcx
    rsi = v2863;

    // 0x18150c7f5: lea rdi, [r11 + r8]
    rdi = v3147;

    // 0x18150c7f9: sub rsi, r11
    rsi = v3378;

    // 0x18150c836: imul r11, rdx
    r11 = v3424;

    // 0x18150c83d: imul rsi, r12
    rsi = v3388;

    // 0x18150c87c: imul r8, rdx
    r8 = v3505;

    // 0x18150c883: mov rsi, rcx
    rsi = v2863;

    // 0x18150c88d: sub rsi, r13
    rsi = t2;

    // 0x18150c890: imul rsi, r12
    rsi = v3548;

    // 0x18150c8c2: imul r8, rdx
    r8 = v3599;

    // 0x18150c8c6: mov rsi, rcx
    rsi = v2863;

    // 0x18150c8cc: mov r10, rsi
    r10 = v3613;

    // 0x18150c8e8: imul r11, r12
    r11 = v3641;

    // 0x18150c910: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2987;

    // 0x18150c914: add r8, rbx
    r8 = t3;

    // 0x18150c917: sub r8, r10
    r8 = t4;

    // 0x18150c924: add r11, r8
    r11 = t5;

    // 0x18150c92e: mov r8, r11
    r8 = v3726;

    // 0x18150c931: imul r8, rdx
    r8 = v3745;

    // 0x18150c949: add r8, r11
    r8 = t6;

    // 0x18150c984: imul rdi, rdx
    rdi = v3821;

    // 0x18150c9a8: imul r10, r12
    r10 = v3860;

    // 0x18150c9c0: mov r13, r11
    r13 = v3889;

    // 0x18150c9e6: mov r14, r15
    r14 = v2844;

    // 0x18150c9fb: add rdi, r11
    rdi = v3949;

    // 0x18150ca18: add r10, rbx
    r10 = t7;

    // 0x18150ca1b: sub r10, r8
    r10 = t8;

    // 0x18150ca28: add r11, r10
    r11 = t9;

    // 0x18150ca32: mov r10, qword ptr [rbp - 0x10]
    r10 = v3013;

    // 0x18150ca61: mov r8, r11
    r8 = v4016;

    // 0x18150ca64: imul r8, rdx
    r8 = v4087;

    // 0x18150ca68: mov r10, r15
    r10 = v4047;

    // 0x18150ca6b: sub r10, r8
    r10 = t10;

    // 0x18150ca6e: imul r10, r12
    r10 = v4095;

    // 0x18150ca72: add r8, rbx
    r8 = t11;

    // 0x18150ca75: add r8, r10
    r8 = t12;

    // 0x18150cab0: sub rcx, rax
    rcx = t13;

    // 0x18150cab7: mov rdi, r12
    rdi = v2931;

    // 0x18150caba: imul rdi, rcx
    rdi = v4172;

    // 0x18150cabe: imul r8, rdx
    r8 = v4164;

    // 0x18150cac2: sub rcx, rbx
    rcx = t14;

    // 0x18150cac5: sub rcx, r8
    rcx = t15;

    // 0x18150cad2: add r10, rcx
    r10 = t16;

    // 0x18150cad5: mov r11, qword ptr [rdi + rax]
    r11 = v3772;

    // 0x18150cad9: add rbx, rax
    rbx = t17;

    // 0x18150cadc: add rbx, r8
    rbx = t18;

    // 0x18150cadf: imul r10, r12
    r10 = v4219;

    // 0x18150cae3: add rbx, r10
    rbx = t19;

    // 0x18150cb07: mov cl, byte ptr [rbp - 2]
    rcx = t20;

    // 0x18150cb0a: or cl, r13b
    rcx = t20;

    // 0x18150cb17: add rdi, rax
    rdi = v4310;

    // 0x18150cb28: mov rdi, r11
    rdi = v4227;

    // 0x18150cb2b: xor rdi, rax
    rdi = t21;

    // 0x18150cb2e: imul rdi, rax
    rdi = t22;

    // 0x18150cb32: mov rcx, rdi
    rcx = v4348;

    // 0x18150cb35: shr rcx, 0x3c
    rcx = t23;

    // 0x18150cb39: mov rsi, rdi
    rsi = v4348;

    // 0x18150cb3c: shr rsi, 0x20
    rsi = t24;

    // 0x18150cb40: shr rsi, cl
    rsi = t25;

    // 0x18150cb4d: mov r10, r11
    r10 = v4227;

    // 0x18150cb50: xor r10, r8
    r10 = t26;

    // 0x18150cb53: imul r10, r8
    r10 = t27;

    // 0x18150cb57: mov rcx, r10
    rcx = v4388;

    // 0x18150cb5a: shr rcx, 0x3c
    rcx = t28;

    // 0x18150cb5e: mov rbx, r10
    rbx = v4388;

    // 0x18150cb61: shr rbx, 0x20
    rbx = t29;

    // 0x18150cb65: shr rbx, cl
    rbx = t30;

    // 0x18150cb68: xor rsi, rdi
    rsi = t31;

    // 0x18150cb6b: imul rsi, rax
    rsi = t32;

    // 0x18150cb6f: xor rbx, r10
    rbx = t33;

    // 0x18150cb72: imul rbx, r8
    rbx = t34;

    // 0x18150cb80: mov r8, r11
    r8 = v4227;

    // 0x18150cb83: xor r8, rdi
    r8 = t35;

    // 0x18150cb86: imul r8, rdi
    r8 = t36;

    // 0x18150cb8a: mov rcx, r8
    rcx = v4450;

    // 0x18150cb8d: shr rcx, 0x3c
    rcx = t37;

    // 0x18150cb91: mov rax, r8
    rax = v4450;

    // 0x18150cb94: shr rax, 0x20
    rax = t38;

    // 0x18150cb98: shr rax, cl
    rax = t39;

    // 0x18150cb9b: xor rax, r8
    rax = t40;

    // 0x18150cb9e: imul rax, rdi
    rax = t41;

    // 0x18150cba2: xor rax, rsi
    rax = t42;

    // 0x18150cbaf: mov r8, r11
    r8 = v4227;

    // 0x18150cbb9: xor r8, rdi
    r8 = t43;

    // 0x18150cbbc: imul r8, rdi
    r8 = t44;

    // 0x18150cbc0: mov rcx, r8
    rcx = v4519;

    // 0x18150cbc3: shr rcx, 0x3c
    rcx = t45;

    // 0x18150cbc7: mov r10, r8
    r10 = v4519;

    // 0x18150cbca: shr r10, 0x20
    r10 = t46;

    // 0x18150cbce: shr r10, cl
    r10 = t47;

    // 0x18150cbdb: xor rcx, rax
    rcx = t48;

    // 0x18150cbde: xor r10, r8
    r10 = t49;

    // 0x18150cbe1: imul r10, rdi
    r10 = t50;

    // 0x18150cbe5: xor r10, rsi
    r10 = t51;

    // 0x18150cbf2: xor r8, r10
    r8 = t52;

    // 0x18150cbf5: xor rbx, rsi
    rbx = t53;

    // 0x18150cc09: add rax, rbx
    rax = t54;

    // 0x18150cc0e: or r8, rcx
    r8 = t55;

    // 0x18150cc11: sete dil
    rdi = t56;

    // 0x18150cc1f: mov r10, r11
    r10 = v4227;

    // 0x18150cc22: xor r10, r8
    r10 = t57;

    // 0x18150cc25: imul r10, r8
    r10 = t58;

    // 0x18150cc29: mov rcx, r10
    rcx = v4639;

    // 0x18150cc2c: shr rcx, 0x3c
    rcx = t59;

    // 0x18150cc30: mov r11, r10
    r11 = v4639;

    // 0x18150cc33: shr r11, 0x20
    r11 = t60;

    // 0x18150cc37: shr r11, cl
    r11 = t61;

    // 0x18150cc3a: xor r11, r10
    r11 = t62;

    // 0x18150cc3d: imul r11, r8
    r11 = t63;

    // 0x18150cc41: xor r11, rsi
    r11 = t64;

    // 0x18150cc53: sete sil
    rsi = t65;

    // 0x18150cc57: mov r11, rsi
    r11 = v4703;

    // 0x18150cc64: mov r12, qword ptr [rbp - 0x10]
    r12 = v3013;

    // 0x18150cc68: mov r10, r12
    r10 = v4709;

    // 0x18150cc6b: xor r10, rsi
    r10 = v4707;

    // 0x18150cc72: mov rcx, r10
    rcx = v4720;

    // 0x18150cc79: mov r8, r10
    r8 = v4720;

    // 0x18150cc83: and r11d, edi
    r11 = t66;

    // 0x18150cc86: mov rbx, r11
    rbx = v4750;

    // 0x18150cc9e: mov r10, r12
    r10 = v4709;

    // 0x18150cca1: xor r10, rdi
    r10 = v4781;

    // 0x18150cca8: mov rcx, r10
    rcx = v4792;

    // 0x18150ccaf: mov rsi, r10
    rsi = v4792;

    // 0x18150cccd: mov r10, r12
    r10 = v4709;

    // 0x18150ccd0: xor r10, rdi
    r10 = v4839;

    // 0x18150ccd7: mov rcx, r10
    rcx = v4850;

    // 0x18150ccde: mov r11, r10
    r11 = v4850;

    // 0x18150cd0c: imul rax, rbx
    rax = t67;

    // 0x18150cd10: mov r13, r9
    r13 = v2861;

    // 0x18150cd30: sub r8, rax
    r8 = t68;

    // 0x18150cd33: imul r8, r10
    r8 = v4956;

    // 0x18150cd48: mov r11, r12
    r11 = v4709;

    // 0x18150cd4b: xor r11, r10
    r11 = v4977;

    // 0x18150cd52: mov rcx, r11
    rcx = v4988;

    // 0x18150cd59: mov r14, r11
    r14 = v4988;

    // 0x18150cd8b: mov r9, rdi
    r9 = v5058;

    // 0x18150cd9c: mov rdi, r12
    rdi = v4709;

    // 0x18150cd9f: xor rdi, rdx
    rdi = v5078;

    // 0x18150cda6: mov rcx, rdi
    rcx = v5089;

    // 0x18150cdad: mov r10, rdi
    r10 = v5089;

    // 0x18150cdc1: add r8, rax
    r8 = t69;

    // 0x18150cdc4: sub r10, r8
    r10 = t70;

    // 0x18150cdd1: add rbx, r10
    rbx = t71;

    // 0x18150cdd8: add rbx, r8
    rbx = v5136;

    // 0x18150cde5: mov r14, qword ptr [rbp - 0x20]
    r14 = v2935;

    // 0x18150cde9: mov r8, r14
    r8 = v5176;

    // 0x18150cdec: xor r8, rax
    r8 = t72;

    // 0x18150cdef: imul r8, rax
    r8 = t73;

    // 0x18150cdf3: mov rcx, r8
    rcx = v5187;

    // 0x18150cdf6: shr rcx, 0x3c
    rcx = t74;

    // 0x18150cdfa: mov rsi, r8
    rsi = v5187;

    // 0x18150cdfd: shr rsi, 0x20
    rsi = t75;

    // 0x18150ce01: shr rsi, cl
    rsi = t76;

    // 0x18150ce0e: mov r11, r14
    r11 = v5176;

    // 0x18150ce11: xor r11, r10
    r11 = t77;

    // 0x18150ce14: imul r11, r10
    r11 = t78;

    // 0x18150ce18: mov rcx, r11
    rcx = v5227;

    // 0x18150ce1b: shr rcx, 0x3c
    rcx = t79;

    // 0x18150ce1f: mov rdx, r11
    rdx = v5227;

    // 0x18150ce22: shr rdx, 0x20
    rdx = t80;

    // 0x18150ce26: shr rdx, cl
    rdx = t81;

    // 0x18150ce29: xor rsi, r8
    rsi = t82;

    // 0x18150ce2c: imul rsi, rax
    rsi = t83;

    // 0x18150ce30: xor rdx, r11
    rdx = t84;

    // 0x18150ce33: imul rdx, r10
    rdx = t85;

    // 0x18150ce37: xor rsi, rdx
    rsi = t86;

    // 0x18150ce44: xor rax, rsi
    rax = t87;

    // 0x18150ce51: mov r8, r14
    r8 = v5176;

    // 0x18150ce54: xor r8, rsi
    r8 = t88;

    // 0x18150ce57: imul r8, rsi
    r8 = t89;

    // 0x18150ce5b: mov rcx, r8
    rcx = v5305;

    // 0x18150ce5e: shr rcx, 0x3c
    rcx = t90;

    // 0x18150ce62: mov r10, r8
    r10 = v5305;

    // 0x18150ce65: shr r10, 0x20
    r10 = t91;

    // 0x18150ce69: shr r10, cl
    r10 = t92;

    // 0x18150ce6c: xor r10, r8
    r10 = t93;

    // 0x18150ce6f: imul r10, rsi
    r10 = t94;

    // 0x18150ce73: xor r10, rdx
    r10 = t95;

    // 0x18150ce80: xor r8, r10
    r8 = t96;

    // 0x18150ce8d: mov r10, r14
    r10 = v5176;

    // 0x18150ce90: xor r10, rsi
    r10 = t97;

    // 0x18150ce93: imul r10, rsi
    r10 = t98;

    // 0x18150ce97: mov rcx, r10
    rcx = v5372;

    // 0x18150ce9a: shr rcx, 0x3c
    rcx = t99;

    // 0x18150ce9e: mov r11, r10
    r11 = v5372;

    // 0x18150cea1: shr r11, 0x20
    r11 = t100;

    // 0x18150cea5: shr r11, cl
    r11 = t101;

    // 0x18150cea8: or r8, rax
    r8 = t102;

    // 0x18150ceab: xor r11, r10
    r11 = t103;

    // 0x18150ceae: imul r11, rsi
    r11 = t104;

    // 0x18150ceb2: xor r11, rdx
    r11 = t105;

    // 0x18150cebf: xor rax, r11
    rax = t106;

    // 0x18150cec2: mov r9, qword ptr [rbp - 0x18]
    r9 = v2931;

    // 0x18150cec9: mov rsi, r13
    rsi = v4919;

    // 0x18150cee0: sub rdi, rbx
    rdi = t107;

    // 0x18150ceea: imul rdi, rcx
    rdi = v5461;

    // 0x18150ceee: or rax, r8
    rax = t108;

    // 0x18150cef7: sete r15b
    r15 = t109;

    // 0x18150cefb: and r15d, r9d
    r15 = t110;

    // 0x18150cf0c: xor r14, rax
    r14 = t111;

    // 0x18150cf0f: imul r14, rax
    r14 = t112;

    // 0x18150cf13: mov rcx, r14
    rcx = v5525;

    // 0x18150cf16: shr rcx, 0x3c
    rcx = t113;

    // 0x18150cf1a: mov r9, r14
    r9 = v5525;

    // 0x18150cf1d: shr r9, 0x20
    r9 = t114;

    // 0x18150cf21: shr r9, cl
    r9 = t115;

    // 0x18150cf24: xor r9, r14
    r9 = t116;

    // 0x18150cf27: imul r9, rax
    r9 = t117;

    // 0x18150cf2b: xor r9, rdx
    r9 = t118;

    // 0x18150cf35: mov rax, r9
    rax = v5565;

    // 0x18150cf38: sub rax, rbx
    rax = t119;

    // 0x18150cf3b: sub rax, rdi
    rax = t120;

    // 0x18150cf48: add r13, rax
    r13 = t121;

    // 0x18150cf55: mov r9, r12
    r9 = v4709;

    // 0x18150cf58: xor r9, r8
    r9 = v5611;

    // 0x18150cf5f: mov rcx, r9
    rcx = v5622;

    // 0x18150cf66: mov rax, r9
    rax = v5622;

    // 0x18150cf7a: mov r11, r12
    r11 = v4709;

    // 0x18150cf7d: xor r11, r10
    r11 = v5651;

    // 0x18150cf84: mov rcx, r11
    rcx = v5662;

    // 0x18150cf8b: mov rdx, r11
    rdx = v5662;

    // 0x18150cfbd: mov r8, r12
    r8 = v4709;

    // 0x18150cfc0: xor r8, rax
    r8 = v5729;

    // 0x18150cfc7: mov rcx, r8
    rcx = v5740;

    // 0x18150cfce: mov r10, r8
    r10 = v5740;

    // 0x18150cfef: imul r13, r15
    r13 = t122;

    // 0x18150cff6: mov rax, qword ptr [rbp - 0x30]
    rax = v3891;

    // 0x18150cffd: lea r8, [rdi + r13]
    r8 = t123;

    // 0x18150d001: add r8, rbx
    r8 = t124;

    // 0x18150d00e: sub rsi, r8
    rsi = t125;

    // 0x18150d02d: mov rax, r12
    rax = v4709;

    // 0x18150d030: xor rax, r10
    rax = v5853;

    // 0x18150d037: mov rcx, rax
    rcx = v5864;

    // 0x18150d03e: mov r11, rax
    r11 = v5864;

    // 0x18150d06c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4249;

    // 0x18150d070: mov r11, qword ptr [rax + rcx]
    r11 = v3772;

    // 0x18150d07e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4318;

    // 0x18150d09e: xor r12, rax
    r12 = v5962;

    // 0x18150d0a5: mov rcx, r12
    rcx = v5971;

    // 0x18150d0ac: mov r9, r12
    r9 = v5971;

    // 0x18150d0c0: sub r9, rbx
    r9 = t126;

    // 0x18150d0c3: sub r9, rdi
    r9 = t127;

    // 0x18150d0c6: sub r9, r13
    r9 = t128;

    // 0x18150d0c9: sub r9, rsi
    r9 = v6034;

    // 0x18150d0d6: add rax, r9
    rax = t129;

    // 0x18150d0d9: add r8, qword ptr [rbp - 0x78]
    r8 = t130;

    // 0x18150d0dd: add r8, rsi
    r8 = v6060;

    // 0x18150d0ea: add rcx, r8
    rcx = t131;

    // 0x18150d0f1: add rcx, rax
    rcx = v6078;

    // 0x18150d0f8: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2831;

    // 0x18150d0fc: sub rcx, r11
    rcx = t132;

    // 0x18150d108: mov r9, qword ptr [rbp - 0x60]
    r9 = v4750;

    // 0x18150d10c: and edx, r9d
    rdx = t133;

    // 0x18150d10f: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5058;

    // 0x18150d113: or edx, edi
    rdx = t133;

    // 0x18150d115: mov rax, rdx
    rax = v6142;

    // 0x18150d118: mov r13, rdx
    r13 = v6142;

    // 0x18150d11f: imul rax, rcx
    rax = t134;

    // 0x18150d123: add r11, rax
    r11 = t135;

    // 0x18150d126: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2935;

    // 0x18150d12a: sub rdx, r11
    rdx = t136;

    // 0x18150d12d: mov r8, qword ptr [rbp - 0x58]
    r8 = v5469;

    // 0x18150d131: imul rdx, r8
    rdx = v6178;

    // 0x18150d135: add rax, rdx
    rax = t137;

    // 0x18150d138: sub rcx, rax
    rcx = t138;

    // 0x18150d145: imul rax, r9
    rax = t139;

    // 0x18150d153: add rsi, rax
    rsi = t140;

    // 0x18150d156: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4936;

    // 0x18150d15a: imul rsi, rbx
    rsi = v6216;

    // 0x18150d162: sub rax, rsi
    rax = t141;

    // 0x18150d16f: add rsi, rax
    rsi = t142;

    // 0x18150d17a: sub rax, rsi
    rax = v6241;

    // 0x18150d187: add rsi, rax
    rsi = t143;

    // 0x18150d18a: imul rsi, r8
    rsi = v6284;

    // 0x18150d192: sub rax, rsi
    rax = t144;

    // 0x18150d19f: add rsi, rax
    rsi = t145;

    // 0x18150d1a2: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5498;

    // 0x18150d1a6: imul rsi, rdi
    rsi = t146;

    // 0x18150d1ae: sub rax, rsi
    rax = t147;

    // 0x18150d1bb: add rsi, rax
    rsi = t148;

    // 0x18150d1c9: sub rax, rsi
    rax = v6342;

    // 0x18150d1cc: mov r12, qword ptr [rbp - 0xf0]
    r12 = v2673;

    // 0x18150d1dd: add rsi, rax
    rsi = t149;

    // 0x18150d1e8: or r10, r14
    r10 = v5831;

    // 0x18150d1eb: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2987;

    // 0x18150d1ef: sub rsi, r11
    rsi = t150;

    // 0x18150d1f2: sub rsi, rdx
    rsi = t151;

    // 0x18150d1f5: add rdx, r11
    rdx = t152;

    // 0x18150d1f8: mov rax, rcx
    rax = v6200;

    // 0x18150d1fb: imul rax, rdi
    rax = t153;

    // 0x18150d1ff: sub rsi, rax
    rsi = t154;

    // 0x18150d202: add rdx, rax
    rdx = t155;

    // 0x18150d209: add rdx, rsi
    rdx = v6457;

    // 0x18150d20c: mov rax, qword ptr [rbp - 0x10]
    rax = v6090;

    // 0x18150d219: mov al, byte ptr [rbp - 1]
    rax = t156;

    // 0x18150d21c: or al, byte ptr [rbp - 2]
    rax = t156;

    // 0x18150d21f: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2846;

    // 0x18150d226: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3000;

    // 0x18150d22d: sub rcx, rdx
    rcx = t157;

    // 0x18150d233: and eax, r13d
    rax = t158;

    // 0x18150d236: or eax, edi
    rax = t159;

    // 0x18150d238: imul rax, rcx
    rax = t160;

    // 0x18150d246: mov r15, qword ptr [rbp - 0x100]
    r15 = v2948;

    // 0x18150d250: mov rcx, rdi
    rcx = v6548;

    // 0x18150d253: sub rcx, rdx
    rcx = t161;

    // 0x18150d256: lea rsi, [rax + rdx]
    rsi = t162;

    // 0x18150d264: mov r11, qword ptr [rbp - 0x90]
    r11 = v4919;

    // 0x18150d26e: add rcx, r14
    rcx = t163;

    // 0x18150d271: sub rcx, rax
    rcx = t164;

    // 0x18150d278: add rcx, rsi
    rcx = v6566;

    // 0x18150d280: mov rsi, qword ptr [rbp - 0x108]
    rsi = v2910;

    // 0x18150d287: mov rax, qword ptr [rbp - 0xd0]
    rax = v3679;

    // 0x18150d28e: sub rsi, rax
    rsi = t165;

    // 0x18150d29b: add rsi, r13
    rsi = t166;

    // 0x18150d29e: mov rcx, r9
    rcx = v6130;

    // 0x18150d2a1: imul rcx, rsi
    rcx = t167;

    // 0x18150d2a5: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3726;

    // 0x18150d2ac: sub r9, rcx
    r9 = t168;

    // 0x18150d2af: imul r9, rbx
    r9 = v6648;

    // 0x18150d2b3: add r9, rcx
    r9 = t169;

    // 0x18150d2b6: lea rcx, [r9 + rax]
    rcx = t170;

    // 0x18150d2ba: mov rbx, rax
    rbx = v6620;

    // 0x18150d2bd: mov rax, qword ptr [rbp - 0x38]
    rax = v5938;

    // 0x18150d2c1: sub rax, rcx
    rax = t171;

    // 0x18150d2c4: sub rsi, r9
    rsi = t172;

    // 0x18150d2c7: mov rdx, rsi
    rdx = v6682;

    // 0x18150d2ca: mov rcx, rsi
    rcx = v6682;

    // 0x18150d2d2: sub rax, rdx
    rax = v6674;

    // 0x18150d2d5: add rax, r13
    rax = t173;

    // 0x18150d2e5: mov rsi, r15
    rsi = v6546;

    // 0x18150d2e8: sub rsi, r9
    rsi = t174;

    // 0x18150d2eb: add rsi, r13
    rsi = t175;

    // 0x18150d2ee: sub rsi, rbx
    rsi = t176;

    // 0x18150d2f1: mov rbx, qword ptr [rbp - 0x58]
    rbx = v5469;

    // 0x18150d2f5: imul rax, rbx
    rax = v6706;

    // 0x18150d2f9: sub rcx, rdx
    rcx = v6692;

    // 0x18150d2fc: sub rcx, rax
    rcx = t177;

    // 0x18150d2ff: mov r8, qword ptr [rbp - 0x18]
    r8 = v5498;

    // 0x18150d303: imul rcx, r8
    rcx = t178;

    // 0x18150d307: sub rsi, rdx
    rsi = v6741;

    // 0x18150d30a: sub rsi, rax
    rsi = t179;

    // 0x18150d30d: sub rsi, rcx
    rsi = t180;

    // 0x18150d31a: add r11, rsi
    r11 = t181;

    // 0x18150d31d: add r9, qword ptr [rbp - 0xe0]
    r9 = t182;

    // 0x18150d324: add r9, rdx
    r9 = v6811;

    // 0x18150d327: add r9, rax
    r9 = t183;

    // 0x18150d32a: add r9, rcx
    r9 = t184;

    // 0x18150d331: add r9, r11
    r9 = v6835;

    // 0x18150d33f: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v2933;

    // 0x18150d346: sub r13, rdx
    r13 = t185;

    // 0x18150d353: add rax, r13
    rax = t186;

    // 0x18150d35a: add rax, rdx
    rax = v6874;

    // 0x18150d365: mov rdx, qword ptr [rbp - 0x118]
    rdx = v2961;

    // 0x18150d36c: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4227;

    // 0x18150d373: sub rdx, rsi
    rdx = t187;

    // 0x18150d376: mov rax, qword ptr [rbp - 0x80]
    rax = v6142;

    // 0x18150d37a: imul rax, rdx
    rax = t188;

    // 0x18150d37e: add rsi, rax
    rsi = t189;

    // 0x18150d381: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2974;

    // 0x18150d388: sub rcx, rsi
    rcx = t190;

    // 0x18150d38b: imul rcx, rbx
    rcx = v6945;

    // 0x18150d38f: add rax, rcx
    rax = t191;

    // 0x18150d392: sub rdx, rax
    rdx = t192;

    // 0x18150d395: mov rax, qword ptr [rbp - 0x130]
    rax = v2818;

    // 0x18150d39c: sub rax, rsi
    rax = t193;

    // 0x18150d39f: sub rax, rcx
    rax = t194;

    // 0x18150d3a2: add rcx, rsi
    rcx = t195;

    // 0x18150d3a5: imul rdx, r8
    rdx = t196;

    // 0x18150d3a9: sub rax, rdx
    rax = t197;

    // 0x18150d3ac: add rcx, rdx
    rcx = t198;

    // 0x18150d3b3: add rcx, rax
    rcx = v7011;

    // 0x18150d3be: mov rax, qword ptr [rbp - 0x128]
    rax = v2859;

    // 0x18150d3c5: sub rdi, rax
    rdi = t199;

    // 0x18150d3c8: add rdi, r14
    rdi = t200;

    // 0x18150d3cf: add rdi, rax
    rdi = v7042;

    // 0x18150d3e4: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4750;

    // 0x18150d3e8: imul rax, rcx
    rax = t201;

    // 0x18150d3ec: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4047;

    // 0x18150d3f3: imul rcx, rdi
    rcx = t202;

    // 0x18150d3f7: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4016;

    // 0x18150d3fe: sub rsi, rcx
    rsi = t203;

    // 0x18150d401: imul rsi, qword ptr [rbp - 0x68]
    rsi = v7099;

    // 0x18150d406: mov rdx, rbx
    rdx = v6749;

    // 0x18150d409: or rdx, r8
    rdx = t204;

    // 0x18150d40c: or rdx, r10
    rdx = v7113;

    // 0x18150d40f: or rdx, qword ptr [rbp - 0x50]
    rdx = v7120;

    // 0x18150d413: sub rdi, rcx
    rdi = t205;

    // 0x18150d416: sub rdi, rsi
    rdi = t206;

    // 0x18150d419: imul rdi, rdx
    rdi = t207;

    // 0x18150d41d: add rcx, qword ptr [rbp - 0xc8]
    rcx = t208;

    // 0x18150d424: add rcx, rsi
    rcx = t209;

    // 0x18150d427: add rcx, rdi
    rcx = t210;

    // 0x18150d432: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4584;

    // 0x18150d439: mov rsi, qword ptr [rbp - 0x98]
    rsi = v5565;

    // 0x18150d440: sub rsi, rdx
    rsi = t211;

    // 0x18150d44d: add rcx, rsi
    rcx = t212;

    // 0x18150d450: imul rcx, r8
    rcx = t213;

    // 0x18150d454: add rdx, qword ptr [rbp - 0x78]
    rdx = t214;

    // 0x18150d458: mov rsi, rdx
    rsi = v7215;

    // 0x18150d465: add rdx, rsi
    rdx = t215;

    // 0x18150d468: add rdx, rcx
    rdx = t216;

    // 0x18150d473: add rax, qword ptr [rbp - 0xb0]
    rax = t217;

    // 0x18150d47a: add rax, qword ptr [rbp - 0x20]
    rax = t218;

    // 0x18150d47e: add rax, qword ptr [rbp - 0x48]
    rax = v7262;

    // 0x18150d482: add rax, qword ptr [rbp - 0x40]
    rax = t219;

    // 0x18150d486: add rax, qword ptr [rbp - 0x30]
    rax = t220;

    // 0x18150d48a: add rax, qword ptr [rbp - 0x88]
    rax = v7286;

    // 0x18150d491: add rax, qword ptr [rbp - 0x28]
    rax = v7294;

    // 0x18150d49f: add rcx, rax
    rcx = t221;

    // 0x18150d4a2: add rcx, qword ptr [rbp - 0x10]
    rcx = t222;

    // 0x18150d4ad: pop rbp
    rbp = v2057;

    // 0x1803d245c: mov rsp, r12
    rsp = v6383;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6469;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6599;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6847;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6898;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7023;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7064;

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
    rax = v7170;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7370;

    // 0x18014a178: mov rax, rcx
    rax = v7368;

    // 0x18014a185: mov rsi, rcx
    rsi = v7368;

    // 0x18014a188: imul rsi, r11
    rsi = t223;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7476;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t224;

    // 0x18014a193: mov rcx, rsi
    rcx = v7476;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t225;

    // 0x18014a19a: shr rdx, cl
    rdx = t226;

    // 0x18014a19d: xor rdx, rsi
    rdx = t227;

    // 0x18014a1a0: imul rdx, r11
    rdx = t228;

    // 0x18014a1a4: xor rdx, rax
    rdx = t229;

    // 0x18014a1b1: imul rax, rdx
    rax = t230;

    // 0x18014a1bf: xor rcx, rax
    rcx = t231;

    // 0x18014a1d1: imul rdx, rax
    rdx = t232;

    // 0x18014a1df: xor rsi, rdx
    rsi = t233;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7531;

    // 0x18014a1ea: mov rax, r11
    rax = v7561;

    // 0x18014a1ed: mul r10
    rax = t234;
    rdx = t235;

    // 0x18014a1f0: div r8
    rax = t236;
    rdx = t237;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t238;
    *(uint8_t*)0x7fff001fee4e = t239;
    *(uint8_t*)0x7fff001fee4d = t240;
    *(uint8_t*)0x7fff001fee4c = t241;
    *(uint8_t*)0x7fff001fee4b = t242;
    *(uint8_t*)0x7fff001fee4a = t243;
    *(uint8_t*)0x7fff001fee49 = t244;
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
    *(uint8_t*)0x7fff001fee7f = t245;
    *(uint8_t*)0x7fff001fee7e = t246;
    *(uint8_t*)0x7fff001fee7d = t247;
    *(uint8_t*)0x7fff001fee7c = t248;
    *(uint8_t*)0x7fff001fee7b = t249;
    *(uint8_t*)0x7fff001fee7a = t250;
    *(uint8_t*)0x7fff001fee79 = t251;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t252;
    *(uint8_t*)0x7fff001fee26 = t253;
    *(uint8_t*)0x7fff001fee25 = t254;
    *(uint8_t*)0x7fff001fee24 = t255;
    *(uint8_t*)0x7fff001fee23 = t256;
    *(uint8_t*)0x7fff001fee22 = t257;
    *(uint8_t*)0x7fff001fee21 = t258;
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
    *(uint8_t*)0x7fff001feebf = t259;
    *(uint8_t*)0x7fff001feebe = t260;
    *(uint8_t*)0x7fff001feebd = t261;
    *(uint8_t*)0x7fff001feebc = t262;
    *(uint8_t*)0x7fff001feebb = t263;
    *(uint8_t*)0x7fff001feeba = t264;
    *(uint8_t*)0x7fff001feeb9 = t265;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t266;
    *(uint8_t*)0x7fff001feec6 = t267;
    *(uint8_t*)0x7fff001feec5 = t268;
    *(uint8_t*)0x7fff001feec4 = t269;
    *(uint8_t*)0x7fff001feec3 = t270;
    *(uint8_t*)0x7fff001feec2 = t271;
    *(uint8_t*)0x7fff001feec1 = t272;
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
    *(uint8_t*)0x7fff001feee7 = t273;
    *(uint8_t*)0x7fff001feee6 = t274;
    *(uint8_t*)0x7fff001feee5 = t275;
    *(uint8_t*)0x7fff001feee4 = t276;
    *(uint8_t*)0x7fff001feee3 = t277;
    *(uint8_t*)0x7fff001feee2 = t278;
    *(uint8_t*)0x7fff001feee1 = t279;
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
    *(uint8_t*)0x7fff001feeff = t280;
    *(uint8_t*)0x7fff001feefe = t281;
    *(uint8_t*)0x7fff001feefd = t282;
    *(uint8_t*)0x7fff001feefc = t283;
    *(uint8_t*)0x7fff001feefb = t284;
    *(uint8_t*)0x7fff001feefa = t285;
    *(uint8_t*)0x7fff001feef9 = t286;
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
    *(uint8_t*)0x7fff001fef0f = t287;
    *(uint8_t*)0x7fff001fef0e = t288;
    *(uint8_t*)0x7fff001fef0d = t289;
    *(uint8_t*)0x7fff001fef0c = t290;
    *(uint8_t*)0x7fff001fef0b = t291;
    *(uint8_t*)0x7fff001fef0a = t292;
    *(uint8_t*)0x7fff001fef09 = t293;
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
    *(uint8_t*)0x7fff001fef37 = t294;
    *(uint8_t*)0x7fff001fef36 = t295;
    *(uint8_t*)0x7fff001fef35 = t296;
    *(uint8_t*)0x7fff001fef34 = t297;
    *(uint8_t*)0x7fff001fef33 = t298;
    *(uint8_t*)0x7fff001fef32 = t299;
    *(uint8_t*)0x7fff001fef31 = t300;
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
    *(uint8_t*)0x7fff001fef67 = t301;
    *(uint8_t*)0x7fff001fef66 = t302;
    *(uint8_t*)0x7fff001fef65 = t303;
    *(uint8_t*)0x7fff001fef64 = t304;
    *(uint8_t*)0x7fff001fef63 = t305;
    *(uint8_t*)0x7fff001fef62 = t306;
    *(uint8_t*)0x7fff001fef61 = t307;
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
    *(uint8_t*)0x7fff001fef7f = t308;
    *(uint8_t*)0x7fff001fef7e = t309;
    *(uint8_t*)0x7fff001fef7d = t310;
    *(uint8_t*)0x7fff001fef7c = t311;
    *(uint8_t*)0x7fff001fef7b = t312;
    *(uint8_t*)0x7fff001fef7a = t313;
    *(uint8_t*)0x7fff001fef79 = t314;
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
    *(uint8_t*)0x7fff001fefbf = t315;
    *(uint8_t*)0x7fff001fefbe = t316;
    *(uint8_t*)0x7fff001fefbd = t317;
    *(uint8_t*)0x7fff001fefbc = t318;
    *(uint8_t*)0x7fff001fefbb = t319;
    *(uint8_t*)0x7fff001fefba = t320;
    *(uint8_t*)0x7fff001fefb9 = t321;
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

    // 0x1803a2c93: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180e722ba: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180e722cb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18150c5e9: push rbp
    *(uint8_t*)0x7fff001fee37 = t315;
    *(uint8_t*)0x7fff001fee36 = t316;
    *(uint8_t*)0x7fff001fee35 = t317;
    *(uint8_t*)0x7fff001fee34 = t318;
    *(uint8_t*)0x7fff001fee33 = t319;
    *(uint8_t*)0x7fff001fee32 = t320;
    *(uint8_t*)0x7fff001fee31 = t321;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18150c5f7: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x18150c602: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x32;
    *(uint8_t*)0x7fff001fedbe = 0xd1;
    *(uint8_t*)0x7fff001fedbd = 0x65;
    *(uint8_t*)0x7fff001fedbc = 0x62;
    *(uint8_t*)0x7fff001fedbb = 0x1c;
    *(uint8_t*)0x7fff001fedba = 0xb7;
    *(uint8_t*)0x7fff001fedb9 = 0x93;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x18150c60b: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t322;
    *(uint8_t*)0x7fff001fed06 = t323;
    *(uint8_t*)0x7fff001fed05 = t324;
    *(uint8_t*)0x7fff001fed04 = t325;
    *(uint8_t*)0x7fff001fed03 = t326;
    *(uint8_t*)0x7fff001fed02 = t327;
    *(uint8_t*)0x7fff001fed01 = t328;
    *(uint64_t*)0x7fff001fed00 = v2818;

    // 0x18150c617: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t329;
    *(uint8_t*)0x7fff001fedee = t330;
    *(uint8_t*)0x7fff001feded = t331;
    *(uint8_t*)0x7fff001fedec = t332;
    *(uint8_t*)0x7fff001fedeb = t333;
    *(uint8_t*)0x7fff001fedea = t334;
    *(uint8_t*)0x7fff001fede9 = t335;
    *(uint64_t*)0x7fff001fede8 = v2831;

    // 0x18150c625: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t336;
    *(uint8_t*)0x7fff001fed26 = t337;
    *(uint8_t*)0x7fff001fed25 = t338;
    *(uint8_t*)0x7fff001fed24 = t339;
    *(uint8_t*)0x7fff001fed23 = t340;
    *(uint8_t*)0x7fff001fed22 = t341;
    *(uint8_t*)0x7fff001fed21 = t342;
    *(uint64_t*)0x7fff001fed20 = v2846;

    // 0x18150c649: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t343;
    *(uint8_t*)0x7fff001fed0e = t344;
    *(uint8_t*)0x7fff001fed0d = t345;
    *(uint8_t*)0x7fff001fed0c = t346;
    *(uint8_t*)0x7fff001fed0b = t347;
    *(uint8_t*)0x7fff001fed0a = t348;
    *(uint8_t*)0x7fff001fed09 = t349;
    *(uint64_t*)0x7fff001fed08 = v2859;

    // 0x18150c65a: cmp r9, rax
    *(bytes<0>*)<sym> = 0x5ecf0a1d39fad17;

    // 0x18150c65d: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x18150c66b: cmp r9, rax
    *(bytes<0>*)<sym> = 0x5ecf0a1d39fad18;

    // 0x18150c676: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t350;
    *(uint8_t*)0x7fff001fed2e = t351;
    *(uint8_t*)0x7fff001fed2d = t352;
    *(uint8_t*)0x7fff001fed2c = t353;
    *(uint8_t*)0x7fff001fed2b = t354;
    *(uint8_t*)0x7fff001fed2a = t355;
    *(uint8_t*)0x7fff001fed29 = t356;
    *(uint64_t*)0x7fff001fed28 = v2910;

    // 0x18150c69a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t357;
    *(uint8_t*)0x7fff001fee16 = t358;
    *(uint8_t*)0x7fff001fee15 = t359;
    *(uint8_t*)0x7fff001fee14 = t360;
    *(uint8_t*)0x7fff001fee13 = t361;
    *(uint8_t*)0x7fff001fee12 = t362;
    *(uint8_t*)0x7fff001fee11 = t363;
    *(uint64_t*)0x7fff001fee10 = v2935;

    // 0x18150c6a5: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v2948;

    // 0x18150c6b3: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t364;
    *(uint8_t*)0x7fff001fed1e = t365;
    *(uint8_t*)0x7fff001fed1d = t366;
    *(uint8_t*)0x7fff001fed1c = t367;
    *(uint8_t*)0x7fff001fed1b = t368;
    *(uint8_t*)0x7fff001fed1a = t369;
    *(uint8_t*)0x7fff001fed19 = t370;
    *(uint64_t*)0x7fff001fed18 = v2961;

    // 0x18150c6c1: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x60;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x4;
    *(uint64_t*)0x7fff001fed10 = v2974;

    // 0x18150c6cf: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t371;
    *(uint8_t*)0x7fff001fedc6 = t372;
    *(uint8_t*)0x7fff001fedc5 = t373;
    *(uint8_t*)0x7fff001fedc4 = t374;
    *(uint8_t*)0x7fff001fedc3 = t375;
    *(uint8_t*)0x7fff001fedc2 = t376;
    *(uint8_t*)0x7fff001fedc1 = t377;
    *(uint64_t*)0x7fff001fedc0 = v2987;

    // 0x18150c6da: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t378;
    *(uint8_t*)0x7fff001fed3e = t379;
    *(uint8_t*)0x7fff001fed3d = t380;
    *(uint8_t*)0x7fff001fed3c = t381;
    *(uint8_t*)0x7fff001fed3b = t382;
    *(uint8_t*)0x7fff001fed3a = t383;
    *(uint8_t*)0x7fff001fed39 = t384;
    *(uint64_t*)0x7fff001fed38 = v3000;

    // 0x18150c6e8: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3013;

    // 0x18150c70b: cmp edx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18150c728: test r8d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18150c757: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x287e2a3d6bbd8c1b;

    // 0x18150c76a: cmp r9, r10
    *(bytes<0>*)<sym> = 0x287e2a3d6bbd8c1c;

    // 0x18150c77f: cmp edi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18150c79c: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18150c7c8: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18150c841: mov qword ptr [rsi + rdi], r10
    *(uint64_t*)0x7fff001fecf8 = v3454;

    // 0x18150c886: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = t385;
    *(uint8_t*)0x7fff001fed4e = t386;
    *(uint8_t*)0x7fff001fed4d = t387;
    *(uint8_t*)0x7fff001fed4c = t388;
    *(uint8_t*)0x7fff001fed4b = t389;
    *(uint8_t*)0x7fff001fed4a = t390;
    *(uint8_t*)0x7fff001fed49 = t391;
    *(uint64_t*)0x7fff001fed48 = v2933;

    // 0x18150c894: mov qword ptr [rsi + r13], rdi
    *(uint64_t*)0x7fff001fecf8 = v3527;

    // 0x18150c8fc: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x3f;
    *(uint8_t*)0x7fff001fed66 = 0x33;
    *(uint8_t*)0x7fff001fed65 = 0xf0;
    *(uint8_t*)0x7fff001fed64 = 0xd2;
    *(uint8_t*)0x7fff001fed63 = 0xca;
    *(uint8_t*)0x7fff001fed62 = 0x3e;
    *(uint8_t*)0x7fff001fed61 = 0xf5;
    *(uint64_t*)0x7fff001fed60 = v3679;

    // 0x18150c927: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t392;
    *(uint8_t*)0x7fff001fed5e = t393;
    *(uint8_t*)0x7fff001fed5d = t394;
    *(uint8_t*)0x7fff001fed5c = t395;
    *(uint8_t*)0x7fff001fed5b = t396;
    *(uint8_t*)0x7fff001fed5a = t397;
    *(uint8_t*)0x7fff001fed59 = t398;
    *(uint64_t*)0x7fff001fed58 = v3726;

    // 0x18150c942: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0xdc;
    *(uint8_t*)0x7fff001fed56 = 0x43;
    *(uint8_t*)0x7fff001fed55 = 0xba;
    *(uint8_t*)0x7fff001fed54 = 0x8;
    *(uint8_t*)0x7fff001fed53 = 0xd7;
    *(uint8_t*)0x7fff001fed52 = 0xb7;
    *(uint8_t*)0x7fff001fed51 = 0xb4;
    *(uint64_t*)0x7fff001fed50 = v3753;

    // 0x18150c956: mov qword ptr [r10 + rdi], r8
    *(uint8_t*)0x7fff001fecff = t399;
    *(uint8_t*)0x7fff001fecfe = t400;
    *(uint8_t*)0x7fff001fecfd = t401;
    *(uint8_t*)0x7fff001fecfc = t402;
    *(uint8_t*)0x7fff001fecfb = t403;
    *(uint8_t*)0x7fff001fecfa = t404;
    *(uint8_t*)0x7fff001fecf9 = t405;
    *(uint64_t*)0x7fff001fecf8 = v3772;

    // 0x18150c9b9: cmp r9, r8
    *(bytes<0>*)<sym> = 0xf8887ca411594d92;

    // 0x18150c9e9: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x7f;
    *(uint8_t*)0x7fff001fed82 = 0xff;
    *(uint8_t*)0x7fff001fed81 = 0xb6;
    *(uint64_t*)0x7fff001fed80 = v2844;

    // 0x18150c9f7: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v3891;

    // 0x18150ca2b: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t406;
    *(uint8_t*)0x7fff001fed76 = t407;
    *(uint8_t*)0x7fff001fed75 = t408;
    *(uint8_t*)0x7fff001fed74 = t409;
    *(uint8_t*)0x7fff001fed73 = t410;
    *(uint8_t*)0x7fff001fed72 = t411;
    *(uint8_t*)0x7fff001fed71 = t412;
    *(uint64_t*)0x7fff001fed70 = v4016;

    // 0x18150ca46: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0xd5;
    *(uint8_t*)0x7fff001fed7e = 0xbf;
    *(uint8_t*)0x7fff001fed7d = 0xba;
    *(uint8_t*)0x7fff001fed7c = 0x17;
    *(uint8_t*)0x7fff001fed7b = 0x58;
    *(uint8_t*)0x7fff001fed7a = 0xfd;
    *(uint8_t*)0x7fff001fed79 = 0x84;
    *(uint64_t*)0x7fff001fed78 = v4047;

    // 0x18150ca5a: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x2a;
    *(uint8_t*)0x7fff001fed6e = 0x40;
    *(uint8_t*)0x7fff001fed6d = 0x45;
    *(uint8_t*)0x7fff001fed6c = 0xe8;
    *(uint8_t*)0x7fff001fed6b = 0xa7;
    *(uint8_t*)0x7fff001fed6a = 0x2;
    *(uint8_t*)0x7fff001fed69 = 0x7b;
    *(uint64_t*)0x7fff001fed68 = v4068;

    // 0x18150ca82: mov qword ptr [r10 + rdi], r8
    *(uint8_t*)0x18032083f = t413;
    *(uint8_t*)0x18032083e = t414;
    *(uint8_t*)0x18032083d = t415;
    *(uint8_t*)0x18032083c = t416;
    *(uint8_t*)0x18032083b = t417;
    *(uint8_t*)0x18032083a = t418;
    *(uint8_t*)0x180320839 = t419;
    *(uint64_t*)0x180320838 = v4115;

    // 0x18150cab3: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v2931;

    // 0x18150cae6: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t420;
    *(uint8_t*)0x7fff001fee0e = t421;
    *(uint8_t*)0x7fff001fee0d = t422;
    *(uint8_t*)0x7fff001fee0c = t423;
    *(uint8_t*)0x7fff001fee0b = t424;
    *(uint8_t*)0x7fff001fee0a = t425;
    *(uint8_t*)0x7fff001fee09 = t426;
    *(uint64_t*)0x7fff001fee08 = v4249;

    // 0x18150cb1a: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4318;

    // 0x18150cbb2: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t427;
    *(uint8_t*)0x7fff001fed96 = t428;
    *(uint8_t*)0x7fff001fed95 = t429;
    *(uint8_t*)0x7fff001fed94 = t430;
    *(uint8_t*)0x7fff001fed93 = t431;
    *(uint8_t*)0x7fff001fed92 = t432;
    *(uint8_t*)0x7fff001fed91 = t433;
    *(uint64_t*)0x7fff001fed90 = v4227;

    // 0x18150cbf8: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = t434;
    *(uint8_t*)0x7fff001fed8e = t435;
    *(uint8_t*)0x7fff001fed8d = t436;
    *(uint8_t*)0x7fff001fed8c = t437;
    *(uint8_t*)0x7fff001fed8b = t438;
    *(uint8_t*)0x7fff001fed8a = t439;
    *(uint8_t*)0x7fff001fed89 = t440;
    *(uint64_t*)0x7fff001fed88 = v4584;

    // 0x18150cc50: cmp r11, rcx
    *(bytes<0>*)<sym> = t441;

    // 0x18150cc83: and r11d, edi
    *(bytes<0>*)<sym> = t442;

    // 0x18150cc89: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t443;
    *(uint8_t*)0x7fff001fedd6 = t444;
    *(uint8_t*)0x7fff001fedd5 = t445;
    *(uint8_t*)0x7fff001fedd4 = t446;
    *(uint8_t*)0x7fff001fedd3 = t447;
    *(uint8_t*)0x7fff001fedd2 = t448;
    *(uint8_t*)0x7fff001fedd1 = t449;
    *(uint64_t*)0x7fff001fedd0 = v4750;

    // 0x18150cd19: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x18;

    // 0x18150cd22: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4936;

    // 0x18150cd7a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc7f8819b9d0295b6;

    // 0x18150cd8e: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5058;

    // 0x18150cecc: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x70;
    *(uint8_t*)0x7fff001feda6 = 0xdf;
    *(uint8_t*)0x7fff001feda5 = 0x44;
    *(uint8_t*)0x7fff001feda4 = 0x12;
    *(uint8_t*)0x7fff001feda3 = 0xf4;
    *(uint8_t*)0x7fff001feda2 = 0x5b;
    *(uint8_t*)0x7fff001feda1 = 0xf4;
    *(uint64_t*)0x7fff001feda0 = v4919;

    // 0x18150cee6: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5469;

    // 0x18150cefb: and r15d, r9d
    *(bytes<0>*)<sym> = t450;

    // 0x18150cefe: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t451;
    *(uint8_t*)0x7fff001fee1e = t452;
    *(uint8_t*)0x7fff001fee1d = t453;
    *(uint8_t*)0x7fff001fee1c = t454;
    *(uint8_t*)0x7fff001fee1b = t455;
    *(uint8_t*)0x7fff001fee1a = t456;
    *(uint8_t*)0x7fff001fee19 = t457;
    *(uint64_t*)0x7fff001fee18 = v5498;

    // 0x18150cf2e: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t458;
    *(uint8_t*)0x7fff001fed9e = t459;
    *(uint8_t*)0x7fff001fed9d = t460;
    *(uint8_t*)0x7fff001fed9c = t461;
    *(uint8_t*)0x7fff001fed9b = t462;
    *(uint8_t*)0x7fff001fed9a = t463;
    *(uint8_t*)0x7fff001fed99 = t464;
    *(uint64_t*)0x7fff001fed98 = v5565;

    // 0x18150d05f: cmp r11, rax
    *(bytes<0>*)<sym> = 0xad97d3196417c82c;

    // 0x18150d085: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5938;

    // 0x18150d0f4: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t465;
    *(uint8_t*)0x7fff001fee26 = t466;
    *(uint8_t*)0x7fff001fee25 = t467;
    *(uint8_t*)0x7fff001fee24 = t468;
    *(uint8_t*)0x7fff001fee23 = t469;
    *(uint8_t*)0x7fff001fee22 = t470;
    *(uint8_t*)0x7fff001fee21 = t471;
    *(uint64_t*)0x7fff001fee20 = v6090;

    // 0x18150d10c: and edx, r9d
    *(bytes<0>*)<sym> = t472;

    // 0x18150d11b: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t473;
    *(uint8_t*)0x7fff001fedb6 = t474;
    *(uint8_t*)0x7fff001fedb5 = t475;
    *(uint8_t*)0x7fff001fedb4 = t476;
    *(uint8_t*)0x7fff001fedb3 = t477;
    *(uint8_t*)0x7fff001fedb2 = t478;
    *(uint8_t*)0x7fff001fedb1 = t479;
    *(uint64_t*)0x7fff001fedb0 = v6142;

    // 0x18150d15e: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t480;
    *(uint8_t*)0x7fff001fee16 = t481;
    *(uint8_t*)0x7fff001fee15 = t482;
    *(uint8_t*)0x7fff001fee14 = t483;
    *(uint8_t*)0x7fff001fee13 = t484;
    *(uint8_t*)0x7fff001fee12 = t485;
    *(uint8_t*)0x7fff001fee11 = t486;
    *(uint64_t*)0x7fff001fee10 = v6226;

    // 0x18150d176: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6259;

    // 0x18150d18e: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t487;
    *(uint8_t*)0x7fff001fedf6 = t488;
    *(uint8_t*)0x7fff001fedf5 = t489;
    *(uint8_t*)0x7fff001fedf4 = t490;
    *(uint8_t*)0x7fff001fedf3 = t491;
    *(uint8_t*)0x7fff001fedf2 = t492;
    *(uint8_t*)0x7fff001fedf1 = t493;
    *(uint64_t*)0x7fff001fedf0 = v6292;

    // 0x18150d1aa: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t494;
    *(uint8_t*)0x7fff001fee06 = t495;
    *(uint8_t*)0x7fff001fee05 = t496;
    *(uint8_t*)0x7fff001fee04 = t497;
    *(uint8_t*)0x7fff001fee03 = t498;
    *(uint8_t*)0x7fff001fee02 = t499;
    *(uint8_t*)0x7fff001fee01 = t500;
    *(uint64_t*)0x7fff001fee00 = v6327;

    // 0x18150d1c2: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6360;

    // 0x18150d1e4: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6395;

    // 0x18150d210: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t501;
    *(uint8_t*)0x7fff001fee46 = t502;
    *(uint8_t*)0x7fff001fee45 = t503;
    *(uint8_t*)0x7fff001fee44 = t504;
    *(uint8_t*)0x7fff001fee43 = t505;
    *(uint8_t*)0x7fff001fee42 = t506;
    *(uint8_t*)0x7fff001fee41 = t507;
    *(uint64_t*)0x7fff001fee40 = v6477;

    // 0x18150d214: mov qword ptr [r12 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t508;
    *(uint8_t*)0x7fff001fee7e = t509;
    *(uint8_t*)0x7fff001fee7d = t510;
    *(uint8_t*)0x7fff001fee7c = t511;
    *(uint8_t*)0x7fff001fee7b = t512;
    *(uint8_t*)0x7fff001fee7a = t513;
    *(uint8_t*)0x7fff001fee79 = t514;
    *(uint64_t*)0x7fff001fee78 = v6469;

    // 0x18150d233: and eax, r13d
    *(bytes<0>*)<sym> = t515;

    // 0x18150d236: or eax, edi
    *(bytes<0>*)<sym> = t516;

    // 0x18150d27b: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t517;
    *(uint8_t*)0x7fff001feebe = t518;
    *(uint8_t*)0x7fff001feebd = t519;
    *(uint8_t*)0x7fff001feebc = t520;
    *(uint8_t*)0x7fff001feebb = t521;
    *(uint8_t*)0x7fff001feeba = t522;
    *(uint8_t*)0x7fff001feeb9 = t523;
    *(uint64_t*)0x7fff001feeb8 = v6599;

    // 0x18150d334: mov qword ptr [r12 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t524;
    *(uint8_t*)0x7fff001feec6 = t525;
    *(uint8_t*)0x7fff001feec5 = t526;
    *(uint8_t*)0x7fff001feec4 = t527;
    *(uint8_t*)0x7fff001feec3 = t528;
    *(uint8_t*)0x7fff001feec2 = t529;
    *(uint8_t*)0x7fff001feec1 = t530;
    *(uint64_t*)0x7fff001feec0 = v6847;

    // 0x18150d35d: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t531;
    *(uint8_t*)0x7fff001feee6 = t532;
    *(uint8_t*)0x7fff001feee5 = t533;
    *(uint8_t*)0x7fff001feee4 = t534;
    *(uint8_t*)0x7fff001feee3 = t535;
    *(uint8_t*)0x7fff001feee2 = t536;
    *(uint8_t*)0x7fff001feee1 = t537;
    *(uint64_t*)0x7fff001feee0 = v6898;

    // 0x18150d3b6: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t538;
    *(uint8_t*)0x7fff001fef0e = t539;
    *(uint8_t*)0x7fff001fef0d = t540;
    *(uint8_t*)0x7fff001fef0c = t541;
    *(uint8_t*)0x7fff001fef0b = t542;
    *(uint8_t*)0x7fff001fef0a = t543;
    *(uint8_t*)0x7fff001fef09 = t544;
    *(uint64_t*)0x7fff001fef08 = v7023;

    // 0x18150d3d2: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t545;
    *(uint8_t*)0x7fff001fef36 = t546;
    *(uint8_t*)0x7fff001fef35 = t547;
    *(uint8_t*)0x7fff001fef34 = t548;
    *(uint8_t*)0x7fff001fef33 = t549;
    *(uint8_t*)0x7fff001fef32 = t550;
    *(uint8_t*)0x7fff001fef31 = t551;
    *(uint64_t*)0x7fff001fef30 = v7064;

    // 0x18150d42a: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t552;
    *(uint8_t*)0x7fff001fefb6 = t553;
    *(uint8_t*)0x7fff001fefb5 = t554;
    *(uint8_t*)0x7fff001fefb4 = t555;
    *(uint8_t*)0x7fff001fefb3 = t556;
    *(uint8_t*)0x7fff001fefb2 = t557;
    *(uint8_t*)0x7fff001fefb1 = t558;
    *(uint64_t*)0x7fff001fefb0 = v7170;

    // 0x18150d46b: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t559;
    *(uint8_t*)0x7fff001fefde = t560;
    *(uint8_t*)0x7fff001fefdd = t561;
    *(uint8_t*)0x7fff001fefdc = t562;
    *(uint8_t*)0x7fff001fefdb = t563;
    *(uint8_t*)0x7fff001fefda = t564;
    *(uint8_t*)0x7fff001fefd9 = t565;
    *(uint64_t*)0x7fff001fefd8 = v7235;

    // 0x1803d245f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x24;
    *(uint64_t*)0x7fff001fee38 = 0x1803d2464;

    // 0x1803d246c: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x24;
    *(uint64_t*)0x7fff001feff8 = 0x1803d2471;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t566;
    *(uint8_t*)0x7fff001feff6 = t567;
    *(uint8_t*)0x7fff001feff5 = t568;
    *(uint8_t*)0x7fff001feff4 = t569;
    *(uint8_t*)0x7fff001feff3 = t570;
    *(uint8_t*)0x7fff001feff2 = t571;
    *(uint8_t*)0x7fff001feff1 = t572;
    *(uint64_t*)0x7fff001feff0 = v7396;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t573;
    *(uint8_t*)0x7fff001fefee = t574;
    *(uint8_t*)0x7fff001fefed = t575;
    *(uint8_t*)0x7fff001fefec = t576;
    *(uint8_t*)0x7fff001fefeb = t577;
    *(uint8_t*)0x7fff001fefea = t578;
    *(uint8_t*)0x7fff001fefe9 = t579;
    *(uint64_t*)0x7fff001fefe8 = v7354;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t580;
    *(uint8_t*)0x7fff001fefe6 = t581;
    *(uint8_t*)0x7fff001fefe5 = t582;
    *(uint8_t*)0x7fff001fefe4 = t583;
    *(uint8_t*)0x7fff001fefe3 = t584;
    *(uint8_t*)0x7fff001fefe2 = t585;
    *(uint8_t*)0x7fff001fefe1 = t586;
    *(uint64_t*)0x7fff001fefe0 = v7388;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7382;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t587;
```
