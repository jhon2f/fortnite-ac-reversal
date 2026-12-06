# Devirtualized pseudocode — chain driver_140445978

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140445978` |
| seed | `0xa4898ac8a47fad9b` |
| insns_emulated | `3094` |
| expected_insns | `1216` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14045e9a8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2764 |
| raw mem_writes | 2663 |
| stmts after lifting | 5427 |
| constant-only writes before fold | 3429 |
| constant-only writes after fold  | 3429 |
| byte-stores coalesced | 269 |
| stmts killed by DCE | 2477 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff130
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2875 - v2805)
    t2 = (v2885 - v2811)
    t3 = (v2895 + v2887)
    t4 = (v2811 + v2805)
    t5 = (v3163 - v2805)
    t6 = (v3153 + v2877)
    t7 = (v3447 - v3455)
    t8 = (v3144 + v3179)
    t9 = (v3480 + v3455)
   t10 = (v3516 & v3514)
   t11 = (v3307 + v3525)
   t12 = (v3529 & v3514)
   t13 = (v3538 >> 0x21)
   t14 = zext<?>(v3555)
   t15 = (v3556 << 0x21)
   t16 = (v3564 | v3531)
   t17 = (v3580 - v3571)
   t18 = (v3307 >> 0x22)
   t19 = (v3527 & v3601)
   t20 = zext<?>(v3618)
   t21 = (v3619 << 0x22)
   t22 = (v3627 | v3603)
   t23 = (v3634 - v3571)
   t24 = (v3571 + v3590)
   t25 = (v3641 - v3590)
   t26 = (v4409 ^ v4405)
   t27 = (v4411 * v4405)
   t28 = (v4422 >> 0x3c)
   t29 = (v4431 >> 0x20)
   t30 = (v4433 >> (zext<64>(extract<7:0>(v4424)) & 0x3f))
   t31 = (v4440 ^ v4418)
   t32 = (v4457 * v4405)
   t33 = (v4470 ^ v4468)
   t34 = (v4472 * v4468)
   t35 = (v4483 >> 0x3c)
   t36 = (v4492 >> 0x20)
   t37 = (v4494 >> (zext<64>(extract<7:0>(v4485)) & 0x3f))
   t38 = (v4501 ^ v4479)
   t39 = (v4508 * v4468)
   t40 = (v4464 ^ v4515)
   t41 = (v4530 ^ v4528)
   t42 = (v4534 * v4528)
   t43 = (v4545 >> 0x3c)
   t44 = (v4554 >> 0x20)
   t45 = (v4556 >> (zext<64>(extract<7:0>(v4547)) & 0x3f))
   t46 = (v4570 ^ v4519)
   t47 = (v4563 ^ v4541)
   t48 = (v4579 * v4528)
   t49 = (v4586 ^ v4526)
   t50 = (v4608 ^ v4590)
   t51 = (v4610 | v4572)
   t52 = concat(0x0, ((v4651 == 1) ? 0x1 : 0x0))
   t53 = (v4532 ^ v4655)
   t54 = (v4657 * v4655)
   t55 = (v4668 >> 0x3c)
   t56 = (v4677 >> 0x20)
   t57 = (v4679 >> (zext<64>(extract<7:0>(v4670)) & 0x3f))
   t58 = (v4686 ^ v4664)
   t59 = (v4693 * v4655)
   t60 = (v4700 ^ v4526)
   t61 = concat(0x0, ((v4726 == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v4770)
   t63 = zext<?>(v5064)
   t64 = (v4449 * v5065)
   t65 = (v5078 + v5072)
   t66 = (v5086 - v4635)
   t67 = (v5102 + v5094)
   t68 = zext<?>(v5157)
   t69 = zext<?>(v5160)
   t70 = (v5168 + v5155)
   t71 = (v5178 - v5161)
   t72 = (v5180 - v5161)
   t73 = (v5196 & v5198)
   t74 = (v5188 & v5198)
   t75 = (v5214 >> 0x21)
   t76 = (v5223 >> 0x20)
   t77 = zext<?>(v5232)
   t78 = (v5240 >> 0x1)
   t79 = concat(0x0, (((~(v5258) & ~(v5262)) == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v5266)
   t81 = zext<?>(v5282)
   t82 = zext<?>(v5285)
   t83 = zext<?>(v5294)
   t84 = zext<?>(v5303)
   t85 = (v5304 << 0x21)
   t86 = (v5312 | v5207)
   t87 = (v5161 + v5161)
   t88 = (v5170 - v5328)
   t89 = (v5336 & v5346)
   t90 = (v5338 & v5346)
   t91 = (v5155 >> 0x22)
   t92 = zext<?>(v5369)
   t93 = (v5377 >> 0x1)
   t94 = concat(0x0, (((~(v5395) & ~(v5399)) == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v5403)
   t96 = zext<?>(v5419)
   t97 = zext<?>(v5428)
   t98 = zext<?>(v5437)
   t99 = (v5438 << 0x22)
  t100 = (v5446 | v5355)
  t101 = (v5512 * v5065)
  t102 = (v5524 + v5520)
  t103 = (v5532 - v5540)
  t104 = (v5552 + v5544)
  t105 = (v5839 - v5326)
  t106 = (v6277 ^ v6275)
  t107 = (v6279 * v6275)
  t108 = (v6290 >> 0x3c)
  t109 = (v6299 >> 0x20)
  t110 = (v6301 >> (zext<64>(extract<7:0>(v6292)) & 0x3f))
  t111 = (v6308 ^ v6286)
  t112 = (v6360 * v6275)
  t113 = (v6367 ^ v4526)
  t114 = (v6415 - v6329)
  t115 = (v6417 - v6325)
  t116 = (v6481 + v6433)
  t117 = (v7143 - v7137)
  t118 = (v7116 - v7137)
  t119 = (v7297 - v7290)
  t120 = (v7299 + v7307)
  t121 = (v7337 - v7311)
  t122 = (v7353 + v7345)
  t123 = (v7299 - v7311)
  t124 = (v7377 + v7307)
  t125 = (v7311 + v7290)
  t126 = (v7471 + v7463)
  t127 = (v7658 - v7651)
  t128 = (v7660 + v7668)
  t129 = (v7685 - v7672)
  t130 = (v7701 + v7693)
  t131 = (v7660 - v7672)
  t132 = (v7725 + v7668)
  t133 = (v7672 + v7651)
  t134 = (v7817 + v7809)
  t135 = -(v7889)
  t136 = (v7879 - v7905)
  t137 = (v7891 - v7919)
  t138 = (v7935 - v7919)
  t139 = -(v7919)
  t140 = (v7945 - v7889)
  t141 = (v7915 + v7905)
  t142 = (v7937 - v7971)
  t143 = (v7953 - v7971)
  t144 = (v7961 + v7971)
  t145 = (v8105 * v2805)
  t146 = concat(extract<63:8>(v7889), 0x1)
  t147 = concat(extract<63:8>(v7983), 0x1)
  t148 = (v8592 - v8566)
  t149 = (v8594 - v8588)
  t150 = (v8612 + v8610)
  t151 = (v8983 * v8968)
  t152 = zext<?>(v8991)
  t153 = zext<?>(v8996)
  t154 = (v9004 >> 0x1e)
  t155 = concat(0x0, ((v9035 == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v9043)
  t157 = zext<?>(v9052)
  t158 = (v9055 << 0x1e)
  t159 = (v8997 | v9057)
  t160 = (v9071 >> 0x3c)
  t161 = concat(0x0, ((v9085 == 1) ? 0x1 : 0x0))
  t162 = concat(0x0, (((v9035 == 1) ? 0x1 : 0x0) & ((v9085 == 1) ? 0x1 : 0x0)))
  t163 = zext<?>(v9096)
  t164 = concat(extract<63:8>(v9097), ((v9104 == 0) ? 0x1 : 0x0))
  t165 = concat(extract<63:8>(v9097), (((v9104 == 0) ? 0x1 : 0x0) | (((v9035 == 1) ? 0x1 : 0x0) & ((v9085 == 1) ? 0x1 : 0x0))))
  t166 = concat(extract<63:8>(v9097), ((((v9104 == 0) ? 0x1 : 0x0) | (((v9035 == 1) ? 0x1 : 0x0) & ((v9085 == 1) ? 0x1 : 0x0))) + extract<7:0>(v9073)))
  t167 = concat(extract<63:8>(v9097), (((((v9104 == 0) ? 0x1 : 0x0) | (((v9035 == 1) ? 0x1 : 0x0) & ((v9085 == 1) ? 0x1 : 0x0))) + extract<7:0>(v9073)) - 0x1))
  t168 = zext<?>(v9131)
  t169 = (v9132 << 0x3c)
  t170 = (v9064 & v9141)
  t171 = (v9143 | v9134)
  t172 = concat(extract<63:8>(v9097), 0x0)
  t173 = (v9290 - v9150)
  t174 = (v12588 - v12590)
  t175 = (v12868 * v10805)
  t176 = (v12926 * v12928)
  t177 = (v12928 - v13106)
  t178 = (v13125 + v13118)
  t179 = (v13133 - v13169)
  t180 = (v13189 + v13181)
  t181 = zext<?>(v13902)
  t182 = zext<?>(v14053)
  t183 = zext<?>(v14144)
  t184 = zext<?>(v14175)
  t185 = zext<?>(v14506)
  t186 = zext<?>(v14597)
  t187 = (v15605 ^ v15603)
  t188 = (v15609 * v15603)
  t189 = (v15620 >> 0x3c)
  t190 = (v15629 >> 0x20)
  t191 = (v15631 >> (zext<64>(extract<7:0>(v15622)) & 0x3f))
  t192 = (v15638 ^ v15616)
  t193 = (v15653 * v15603)
  t194 = (v15666 ^ v15664)
  t195 = (v15668 * v15664)
  t196 = (v15679 >> 0x3c)
  t197 = (v15688 >> 0x20)
  t198 = (v15690 >> (zext<64>(extract<7:0>(v15681)) & 0x3f))
  t199 = (v15697 ^ v15675)
  t200 = (v15704 * v15664)
  t201 = (v15660 ^ v15711)
  t202 = (v15722 ^ v15715)
  t203 = (v15733 ^ v15731)
  t204 = (v15737 * v15731)
  t205 = (v15748 >> 0x3c)
  t206 = (v15757 >> 0x20)
  t207 = (v15759 >> (zext<64>(extract<7:0>(v15750)) & 0x3f))
  t208 = (v15766 ^ v15744)
  t209 = (v15773 * v15731)
  t210 = (v15780 ^ v15711)
  t211 = (v15791 ^ v15784)
  t212 = (v15793 | v15724)
  t213 = concat(0x7fff001fef, ((v15839 == 1) ? 0x1 : 0x0))
  t214 = (v15856 ^ v15854)
  t215 = (v15869 * v15854)
  t216 = (v15880 >> 0x3c)
  t217 = (v15889 >> 0x20)
  t218 = (v15891 >> (zext<64>(extract<7:0>(v15882)) & 0x3f))
  t219 = (v15898 ^ v15876)
  t220 = (v15905 * v15854)
  t221 = concat(0x7fff001fef, (((v15839 == 1) ? 0x1 : 0x0) & 0x1))
  t222 = (v15912 ^ v15711)
  t223 = (v15930 ^ v15923)
  t224 = concat(0x0, ((v15937 == 1) ? 0x1 : 0x0))
  t225 = zext<?>(v15955)
  t226 = zext<?>(v15958)
  t227 = (v15981 ^ v15979)
  t228 = (v15983 * v15979)
  t229 = (v15994 >> 0x3c)
  t230 = (v16003 >> 0x20)
  t231 = (v16005 >> (zext<64>(extract<7:0>(v15996)) & 0x3f))
  t232 = (v16012 ^ v15990)
  t233 = (v16019 * v15979)
  t234 = (v16026 ^ v15711)
  t235 = (v16050 - v15830)
  t236 = (v16110 + v16058)
  t237 = (v16112 * v15966)
  t238 = (v16476 - v16267)
  t239 = (v16492 + v16484)
  t240 = (v15830 + v16267)
  t241 = (v16583 - v16535)
  t242 = (v16943 - v16267)
  t243 = (v16959 - v16760)
  t244 = (v16975 + v16967)
  t245 = (v17000 + v16531)
  t246 = (v17016 + v16760)
  t247 = (v17032 + v17024)
  t248 = (v17777 | v15834)
  t249 = concat(extract<63:8>(v17779), ((v17784 == 0) ? 0x1 : 0x0))
  t250 = concat(extract<63:8>(v17779), (((v17784 == 0) ? 0x1 : 0x0) & 0x36))
  t251 = zext<?>(v17803)
  t252 = (v17804 | v17755)
  t253 = (v17837 * v17828)
  t254 = -(v17870)
  t255 = (v17882 + v17870)
  t256 = (v17870 + v17898)
  t257 = (v17915 - v17907)
  t258 = (v17886 - v17933)
  t259 = (v17949 + v17941)
  t260 = (v18002 | v18004)
  t261 = (v17992 * v18006)
  t262 = (v18025 - v18013)
  t263 = (v18041 + v18013)
  t264 = (v18065 + v18057)
  t265 = (v18184 - v18178)
  t266 = (v18202 + v18200)
  t267 = (v18204 * v18000)
  t268 = (v18220 - v18244)
  t269 = (v18236 + v18244)
  t270 = (v18264 + v18256)
  t271 = (v18544 * v18000)
  t272 = (v18534 - v18552)
  t273 = (v18556 + v18562)
  t274 = (v18590 + v18582)
  t275 = (v18620 + v18552)
  t276 = (v18636 + v18600)
  t277 = (v18652 + v18644)
  t278 = (v18654 + v18324)
  t279 = extract<63:56>(v2048)
  t280 = extract<55:48>(v2048)
  t281 = extract<47:40>(v2048)
  t282 = extract<39:32>(v2048)
  t283 = extract<31:24>(v2048)
  t284 = extract<23:16>(v2048)
  t285 = extract<15:8>(v2048)
  t286 = extract<63:56>(v2050)
  t287 = extract<55:48>(v2050)
  t288 = extract<47:40>(v2050)
  t289 = extract<39:32>(v2050)
  t290 = extract<31:24>(v2050)
  t291 = extract<23:16>(v2050)
  t292 = extract<15:8>(v2050)
  t293 = extract<63:56>(v2054)
  t294 = extract<55:48>(v2054)
  t295 = extract<47:40>(v2054)
  t296 = extract<39:32>(v2054)
  t297 = extract<31:24>(v2054)
  t298 = extract<23:16>(v2054)
  t299 = extract<15:8>(v2054)
  t300 = extract<63:56>(v2058)
  t301 = extract<55:48>(v2058)
  t302 = extract<47:40>(v2058)
  t303 = extract<39:32>(v2058)
  t304 = extract<31:24>(v2058)
  t305 = extract<23:16>(v2058)
  t306 = extract<15:8>(v2058)
  t307 = extract<63:56>(v2056)
  t308 = extract<55:48>(v2056)
  t309 = extract<47:40>(v2056)
  t310 = extract<39:32>(v2056)
  t311 = extract<31:24>(v2056)
  t312 = extract<23:16>(v2056)
  t313 = extract<15:8>(v2056)
  t314 = extract<63:56>(v2051)
  t315 = extract<55:48>(v2051)
  t316 = extract<47:40>(v2051)
  t317 = extract<39:32>(v2051)
  t318 = extract<31:24>(v2051)
  t319 = extract<23:16>(v2051)
  t320 = extract<15:8>(v2051)
  t321 = extract<63:56>(v2053)
  t322 = extract<55:48>(v2053)
  t323 = extract<47:40>(v2053)
  t324 = extract<39:32>(v2053)
  t325 = extract<31:24>(v2053)
  t326 = extract<23:16>(v2053)
  t327 = extract<15:8>(v2053)
  t328 = extract<63:56>(v2055)
  t329 = extract<55:48>(v2055)
  t330 = extract<47:40>(v2055)
  t331 = extract<39:32>(v2055)
  t332 = extract<31:24>(v2055)
  t333 = extract<23:16>(v2055)
  t334 = extract<15:8>(v2055)
  t335 = extract<63:56>(v2057)
  t336 = extract<55:48>(v2057)
  t337 = extract<47:40>(v2057)
  t338 = extract<39:32>(v2057)
  t339 = extract<31:24>(v2057)
  t340 = extract<23:16>(v2057)
  t341 = extract<15:8>(v2057)
  t342 = extract<63:56>(v2403)
  t343 = extract<55:48>(v2403)
  t344 = extract<47:40>(v2403)
  t345 = extract<39:32>(v2403)
  t346 = extract<31:24>(v2403)
  t347 = extract<23:16>(v2403)
  t348 = extract<15:8>(v2403)
  t349 = extract<63:56>(v2059)
  t350 = extract<55:48>(v2059)
  t351 = extract<47:40>(v2059)
  t352 = extract<39:32>(v2059)
  t353 = extract<31:24>(v2059)
  t354 = extract<23:16>(v2059)
  t355 = extract<15:8>(v2059)
  t356 = extract<63:56>(v2049)
  t357 = extract<55:48>(v2049)
  t358 = extract<47:40>(v2049)
  t359 = extract<39:32>(v2049)
  t360 = extract<31:24>(v2049)
  t361 = extract<23:16>(v2049)
  t362 = extract<15:8>(v2049)
  t363 = extract<63:56>(v2805)
  t364 = extract<55:48>(v2805)
  t365 = extract<47:40>(v2805)
  t366 = extract<39:32>(v2805)
  t367 = extract<31:24>(v2805)
  t368 = extract<23:16>(v2805)
  t369 = extract<15:8>(v2805)
  t370 = extract<63:56>(v3281)
  t371 = extract<55:48>(v3281)
  t372 = extract<47:40>(v3281)
  t373 = extract<39:32>(v3281)
  t374 = extract<31:24>(v3281)
  t375 = extract<23:16>(v3281)
  t376 = extract<15:8>(v3281)
  t377 = extract<63:56>(v3294)
  t378 = extract<55:48>(v3294)
  t379 = extract<47:40>(v3294)
  t380 = extract<39:32>(v3294)
  t381 = extract<31:24>(v3294)
  t382 = extract<23:16>(v3294)
  t383 = extract<15:8>(v3294)
  t384 = extract<63:56>(v3309)
  t385 = extract<55:48>(v3309)
  t386 = extract<47:40>(v3309)
  t387 = extract<39:32>(v3309)
  t388 = extract<31:24>(v3309)
  t389 = extract<23:16>(v3309)
  t390 = extract<15:8>(v3309)
  t391 = extract<63:56>(v3348)
  t392 = extract<55:48>(v3348)
  t393 = extract<47:40>(v3348)
  t394 = extract<39:32>(v3348)
  t395 = extract<31:24>(v3348)
  t396 = extract<23:16>(v3348)
  t397 = extract<15:8>(v3348)
  t398 = extract<63:56>(v3361)
  t399 = extract<55:48>(v3361)
  t400 = extract<47:40>(v3361)
  t401 = extract<39:32>(v3361)
  t402 = extract<31:24>(v3361)
  t403 = extract<23:16>(v3361)
  t404 = extract<15:8>(v3361)
  t405 = extract<63:56>(v3374)
  t406 = extract<55:48>(v3374)
  t407 = extract<47:40>(v3374)
  t408 = extract<39:32>(v3374)
  t409 = extract<31:24>(v3374)
  t410 = extract<23:16>(v3374)
  t411 = extract<15:8>(v3374)
  t412 = (v3531 - v3518)
  t413 = (extract<31:0>(v3540) + zext<?>(v3549))
  t414 = (v3603 - v3525)
  t415 = (extract<31:0>(v3594) + zext<?>(v3612))
  t416 = extract<63:56>(v4526)
  t417 = extract<55:48>(v4526)
  t418 = extract<47:40>(v4526)
  t419 = extract<39:32>(v4526)
  t420 = extract<31:24>(v4526)
  t421 = extract<23:16>(v4526)
  t422 = extract<15:8>(v4526)
  t423 = (v4704 - v4711)
  t424 = (extract<31:0>(v4728) & extract<31:0>(v4653))
  t425 = extract<63:56>(v4771)
  t426 = extract<55:48>(v4771)
  t427 = extract<47:40>(v4771)
  t428 = extract<39:32>(v4771)
  t429 = extract<31:24>(v4770)
  t430 = extract<23:16>(v4770)
  t431 = extract<15:8>(v4770)
  t432 = (0x1 | v4770)
  t433 = extract<31:0>(v5155)
  t434 = (v5157 & 0x82434a9a)
  t435 = (extract<31:0>(v5225) & 0x5cfa7ff8)
  t436 = (v5207 - v5200)
  t437 = (extract<31:0>(v5264) | v5232)
  t438 = (extract<31:0>(v5242) - 0x4121a54d)
  t439 = extract<31:0>(v5216)
  t440 = (v5282 + zext<?>(v5276))
  t441 = (v5285 - v5266)
  t442 = (v5294 + 0x6e7d3ffc)
  t443 = (extract<31:0>(v5216) & 0x2e7d3ffc)
  t444 = (v5355 - v5348)
  t445 = (extract<31:0>(v5401) | v5369)
  t446 = (v5379 - 0x4121a54d)
  t447 = (extract<31:0>(v5362) + zext<?>(v5413))
  t448 = (v5419 - v5403)
  t449 = (v5428 + 0x373e9ffe)
  t450 = extract<63:56>(v5326)
  t451 = extract<55:48>(v5326)
  t452 = extract<47:40>(v5326)
  t453 = extract<39:32>(v5326)
  t454 = extract<31:24>(v5326)
  t455 = extract<23:16>(v5326)
  t456 = extract<15:8>(v5326)
  t457 = extract<63:56>(v5841)
  t458 = extract<55:48>(v5841)
  t459 = extract<47:40>(v5841)
  t460 = extract<39:32>(v5841)
  t461 = extract<31:24>(v5841)
  t462 = extract<23:16>(v5841)
  t463 = extract<15:8>(v5841)
  t464 = extract<63:56>(v5866)
  t465 = extract<55:48>(v5866)
  t466 = extract<47:40>(v5866)
  t467 = extract<39:32>(v5866)
  t468 = extract<31:24>(v5866)
  t469 = extract<23:16>(v5866)
  t470 = extract<15:8>(v5866)
  t471 = extract<63:56>(v6371)
  t472 = extract<55:48>(v6371)
  t473 = extract<47:40>(v6371)
  t474 = extract<39:32>(v6371)
  t475 = extract<31:24>(v6371)
  t476 = extract<23:16>(v6371)
  t477 = extract<15:8>(v6371)
  t478 = extract<63:56>(v7267)
  t479 = extract<55:48>(v7267)
  t480 = extract<47:40>(v7267)
  t481 = extract<39:32>(v7267)
  t482 = extract<31:24>(v7267)
  t483 = extract<23:16>(v7267)
  t484 = extract<15:8>(v7267)
  t485 = extract<63:56>(v7487)
  t486 = extract<55:48>(v7487)
  t487 = extract<47:40>(v7487)
  t488 = extract<39:32>(v7487)
  t489 = extract<31:24>(v7487)
  t490 = extract<23:16>(v7487)
  t491 = extract<15:8>(v7487)
  t492 = extract<63:56>(v8278)
  t493 = extract<55:48>(v8278)
  t494 = extract<47:40>(v8278)
  t495 = extract<39:32>(v8278)
  t496 = extract<31:24>(v8278)
  t497 = extract<23:16>(v8278)
  t498 = extract<15:8>(v8278)
  t499 = extract<63:56>(v8291)
  t500 = extract<55:48>(v8291)
  t501 = extract<47:40>(v8291)
  t502 = extract<39:32>(v8291)
  t503 = extract<31:24>(v8291)
  t504 = extract<23:16>(v8291)
  t505 = extract<15:8>(v8291)
  t506 = extract<63:56>(v7831)
  t507 = extract<55:48>(v7831)
  t508 = extract<47:40>(v7831)
  t509 = extract<39:32>(v7831)
  t510 = extract<31:24>(v7831)
  t511 = extract<23:16>(v7831)
  t512 = extract<15:8>(v7831)
  t513 = extract<63:56>(v8089)
  t514 = extract<55:48>(v8089)
  t515 = extract<47:40>(v8089)
  t516 = extract<39:32>(v8089)
  t517 = extract<31:24>(v8089)
  t518 = extract<23:16>(v8089)
  t519 = extract<15:8>(v8089)
  t520 = extract<63:56>(v8113)
  t521 = extract<55:48>(v8113)
  t522 = extract<47:40>(v8113)
  t523 = extract<39:32>(v8113)
  t524 = extract<31:24>(v8113)
  t525 = extract<23:16>(v8113)
  t526 = extract<15:8>(v8113)
  t527 = extract<63:56>(v8207)
  t528 = extract<55:48>(v8207)
  t529 = extract<47:40>(v8207)
  t530 = extract<39:32>(v8207)
  t531 = extract<31:24>(v8207)
  t532 = extract<23:16>(v8207)
  t533 = extract<15:8>(v8207)
  t534 = extract<63:56>(v8941)
  t535 = extract<55:48>(v8941)
  t536 = extract<47:40>(v8941)
  t537 = extract<39:32>(v8941)
  t538 = extract<31:24>(v8941)
  t539 = extract<23:16>(v8941)
  t540 = extract<15:8>(v8941)
  t541 = extract<63:56>(v8968)
  t542 = extract<55:48>(v8968)
  t543 = extract<47:40>(v8968)
  t544 = extract<39:32>(v8968)
  t545 = extract<31:24>(v8968)
  t546 = extract<23:16>(v8968)
  t547 = extract<15:8>(v8968)
  t548 = extract<31:0>((v8985 + v8989))
  t549 = (v8991 & 0x3fffffff)
  t550 = extract<63:56>(v8985)
  t551 = extract<55:48>(v8985)
  t552 = extract<47:40>(v8985)
  t553 = extract<39:32>(v8985)
  t554 = extract<31:24>(v8985)
  t555 = extract<23:16>(v8985)
  t556 = extract<15:8>(v8985)
  t557 = (v8996 - 0x3ffffff8)
  t558 = (extract<31:0>(v9019) + extract<31:0>(v9041))
  t559 = extract<31:0>((v9044 + v8994))
  t560 = (v9043 & 0x3fffffff)
  t561 = ~(v9052)
  t562 = (v9096 & 0x3fffffff)
  t563 = (((((v9104 == 0) ? 0x1 : 0x0) | (((v9035 == 1) ? 0x1 : 0x0) & ((v9085 == 1) ? 0x1 : 0x0))) + extract<7:0>(v9073)) - 0x1)
  t564 = zext<?>(v9130)
  t565 = extract<63:56>(v9150)
  t566 = extract<55:48>(v9150)
  t567 = extract<47:40>(v9150)
  t568 = extract<39:32>(v9150)
  t569 = extract<31:24>(v9150)
  t570 = extract<23:16>(v9150)
  t571 = extract<15:8>(v9150)
  t572 = extract<63:56>(v10753)
  t573 = extract<55:48>(v10753)
  t574 = extract<47:40>(v10753)
  t575 = extract<39:32>(v10753)
  t576 = extract<31:24>(v10753)
  t577 = extract<23:16>(v10753)
  t578 = extract<15:8>(v10753)
  t579 = extract<63:56>(v10766)
  t580 = extract<55:48>(v10766)
  t581 = extract<47:40>(v10766)
  t582 = extract<39:32>(v10766)
  t583 = extract<31:24>(v10766)
  t584 = extract<23:16>(v10766)
  t585 = extract<15:8>(v10766)
  t586 = extract<63:56>(v10779)
  t587 = extract<55:48>(v10779)
  t588 = extract<47:40>(v10779)
  t589 = extract<39:32>(v10779)
  t590 = extract<31:24>(v10779)
  t591 = extract<23:16>(v10779)
  t592 = extract<15:8>(v10779)
  t593 = extract<63:56>(v10805)
  t594 = extract<55:48>(v10805)
  t595 = extract<47:40>(v10805)
  t596 = extract<39:32>(v10805)
  t597 = extract<31:24>(v10805)
  t598 = extract<23:16>(v10805)
  t599 = extract<15:8>(v10805)
  t600 = extract<63:56>(v10818)
  t601 = extract<55:48>(v10818)
  t602 = extract<47:40>(v10818)
  t603 = extract<39:32>(v10818)
  t604 = extract<31:24>(v10818)
  t605 = extract<23:16>(v10818)
  t606 = extract<15:8>(v10818)
  t607 = extract<63:56>(v10831)
  t608 = extract<55:48>(v10831)
  t609 = extract<47:40>(v10831)
  t610 = extract<39:32>(v10831)
  t611 = extract<31:24>(v10831)
  t612 = extract<23:16>(v10831)
  t613 = extract<15:8>(v10831)
  t614 = extract<63:56>(v10844)
  t615 = extract<55:48>(v10844)
  t616 = extract<47:40>(v10844)
  t617 = extract<39:32>(v10844)
  t618 = extract<31:24>(v10844)
  t619 = extract<23:16>(v10844)
  t620 = extract<15:8>(v10844)
  t621 = extract<63:56>(v12649)
  t622 = extract<55:48>(v12649)
  t623 = extract<47:40>(v12649)
  t624 = extract<39:32>(v12649)
  t625 = extract<31:24>(v12649)
  t626 = extract<23:16>(v12649)
  t627 = extract<15:8>(v12649)
  t628 = extract<63:56>(v12876)
  t629 = extract<55:48>(v12876)
  t630 = extract<47:40>(v12876)
  t631 = extract<39:32>(v12876)
  t632 = extract<31:24>(v12876)
  t633 = extract<23:16>(v12876)
  t634 = extract<15:8>(v12876)
  t635 = extract<63:56>(v12938)
  t636 = extract<55:48>(v12938)
  t637 = extract<47:40>(v12938)
  t638 = extract<39:32>(v12938)
  t639 = extract<31:24>(v12938)
  t640 = extract<23:16>(v12938)
  t641 = extract<15:8>(v12938)
  t642 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v8351, v8352, v8353, v8354, v8355, v8356, v8357, v8358)
  t643 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v12947, v12948, v12949, v12950, v12951, v12952, v12953, v12954)
  t644 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v12881, v12882, v12883, v12884, v12885, v12886, v12887, v12888)
  t645 = concat(v8318, v8319, v8320, v8321, v8322, v8323, v8324, v8325, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t646 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v8294, v8295, v8296, v8297, v8298, v8299, v8300, v8301)
  t647 = concat(v12718, v12719, v12720, v12721, v12722, v12723, v12724, v12725, v12707, v12708, v12709, v12710, v12711, v12712, v12713, v12714)
  t648 = extract<63:56>(v13812)
  t649 = extract<55:48>(v13812)
  t650 = extract<47:40>(v13812)
  t651 = extract<39:32>(v13812)
  t652 = extract<31:24>(v13812)
  t653 = extract<23:16>(v13812)
  t654 = extract<15:8>(v13812)
  t655 = extract<63:56>(v15834)
  t656 = extract<55:48>(v15834)
  t657 = extract<47:40>(v15834)
  t658 = extract<39:32>(v15834)
  t659 = extract<31:24>(v15834)
  t660 = extract<23:16>(v15834)
  t661 = extract<15:8>(v15834)
  t662 = extract<63:56>(v15735)
  t663 = extract<55:48>(v15735)
  t664 = extract<47:40>(v15735)
  t665 = extract<39:32>(v15735)
  t666 = extract<31:24>(v15735)
  t667 = extract<23:16>(v15735)
  t668 = extract<15:8>(v15735)
  t669 = extract<63:56>(v15932)
  t670 = extract<55:48>(v15932)
  t671 = extract<47:40>(v15932)
  t672 = extract<39:32>(v15932)
  t673 = extract<31:24>(v15932)
  t674 = extract<23:16>(v15932)
  t675 = extract<15:8>(v15932)
  t676 = (((v15839 == 1) ? 0x1 : 0x0) & 0x1)
  t677 = zext<?>(v15954)
  t678 = (extract<31:0>(v15952) & v15955)
  t679 = extract<63:56>(v15959)
  t680 = extract<55:48>(v15959)
  t681 = extract<47:40>(v15959)
  t682 = extract<39:32>(v15959)
  t683 = extract<31:24>(v15958)
  t684 = extract<23:16>(v15958)
  t685 = extract<15:8>(v15958)
  t686 = extract<63:56>(v16030)
  t687 = extract<55:48>(v16030)
  t688 = extract<47:40>(v16030)
  t689 = extract<39:32>(v16030)
  t690 = extract<31:24>(v16030)
  t691 = extract<23:16>(v16030)
  t692 = extract<15:8>(v16030)
  t693 = extract<63:56>(v17046)
  t694 = extract<55:48>(v17046)
  t695 = extract<47:40>(v17046)
  t696 = extract<39:32>(v17046)
  t697 = extract<31:24>(v17046)
  t698 = extract<23:16>(v17046)
  t699 = extract<15:8>(v17046)
  t700 = (((v17784 == 0) ? 0x1 : 0x0) & 0x36)
  t701 = zext<?>(v17802)
  t702 = extract<63:56>(v17849)
  t703 = extract<55:48>(v17849)
  t704 = extract<47:40>(v17849)
  t705 = extract<39:32>(v17849)
  t706 = extract<31:24>(v17849)
  t707 = extract<23:16>(v17849)
  t708 = extract<15:8>(v17849)
  t709 = extract<63:56>(v18324)
  t710 = extract<55:48>(v18324)
  t711 = extract<47:40>(v18324)
  t712 = extract<39:32>(v18324)
  t713 = extract<31:24>(v18324)
  t714 = extract<23:16>(v18324)
  t715 = extract<15:8>(v18324)
  t716 = extract<63:56>(v18337)
  t717 = extract<55:48>(v18337)
  t718 = extract<47:40>(v18337)
  t719 = extract<39:32>(v18337)
  t720 = extract<31:24>(v18337)
  t721 = extract<23:16>(v18337)
  t722 = extract<15:8>(v18337)
  t723 = extract<63:56>(v17888)
  t724 = extract<55:48>(v17888)
  t725 = extract<47:40>(v17888)
  t726 = extract<39:32>(v17888)
  t727 = extract<31:24>(v17888)
  t728 = extract<23:16>(v17888)
  t729 = extract<15:8>(v17888)
  t730 = extract<63:56>(v18079)
  t731 = extract<55:48>(v18079)
  t732 = extract<47:40>(v18079)
  t733 = extract<39:32>(v18079)
  t734 = extract<31:24>(v18079)
  t735 = extract<23:16>(v18079)
  t736 = extract<15:8>(v18079)
  t737 = extract<63:56>(v18278)
  t738 = extract<55:48>(v18278)
  t739 = extract<47:40>(v18278)
  t740 = extract<39:32>(v18278)
  t741 = extract<31:24>(v18278)
  t742 = extract<23:16>(v18278)
  t743 = extract<15:8>(v18278)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142ba4949: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141aab644: mov rbp, rsp
    rbp = v2770;

    // 0x141aab64e: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x141aab65a: mov r11, qword ptr [r12 + 0x120]
    r11 = v2057;

    // 0x141aab662: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141aab69f: mov rcx, rsi
    rcx = v2860;

    // 0x141aab6ad: sub rsi, r11
    rsi = t1;

    // 0x141aab6b0: mov rax, rsi
    rax = v2877;

    // 0x141aab6b3: sub rax, rdi
    rax = t2;

    // 0x141aab6c0: add rdx, rax
    rdx = t3;

    // 0x141aab6d4: mov r9, rax
    r9 = v2909;

    // 0x141aab6d7: mov rbx, rax
    rbx = v2909;

    // 0x141aab6da: xor r9, r8
    r9 = v2911;

    // 0x141aab6e1: mov rcx, r9
    rcx = v2924;

    // 0x141aab6e8: mov rax, r9
    rax = v2924;

    // 0x141aab6f2: add rdi, r11
    rdi = t4;

    // 0x141aab6f5: add rdi, rdx
    rdi = v2953;

    // 0x141aab709: mov r8, rbx
    r8 = v2915;

    // 0x141aab70c: xor r8, rdx
    r8 = v2980;

    // 0x141aab713: mov rcx, r8
    rcx = v2991;

    // 0x141aab71a: mov r9, r8
    r9 = v2991;

    // 0x141aab72e: mov r10, r9
    r10 = v3027;

    // 0x141aab73b: mov r8, rbx
    r8 = v2915;

    // 0x141aab73e: mov r14, rbx
    r14 = v2915;

    // 0x141aab745: xor r8, rdx
    r8 = v3040;

    // 0x141aab74c: mov rcx, r8
    rcx = v3064;

    // 0x141aab753: mov r9, r8
    r9 = v3064;

    // 0x141aab774: mov rdx, r10
    rdx = v3038;

    // 0x141aab7ac: sub r10, r11
    r10 = t5;

    // 0x141aab7af: mov r13, r11
    r13 = v2805;

    // 0x141aab7bb: or rax, rcx
    rax = v3095;

    // 0x141aab7d2: xor r14, r11
    r14 = v3219;

    // 0x141aab7d9: mov rcx, r14
    rcx = v3228;

    // 0x141aab7e0: mov r15, r14
    r15 = v3228;

    // 0x141aab7f1: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141aab7fc: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141aab808: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141aab811: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141aab816: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141aab822: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141aab82e: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141aab83d: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141aab84c: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141aab858: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141aab871: mov r12, qword ptr [rbp - 0x80]
    r12 = v2792;

    // 0x141aab8a1: add r9, rsi
    r9 = t6;

    // 0x141aab8a4: imul r10, rcx
    r10 = v3171;

    // 0x141aab8a8: mov r11, rcx
    r11 = v3440;

    // 0x141aab8b2: sub r9, r10
    r9 = t7;

    // 0x141aab8b5: add r8, r13
    r8 = t8;

    // 0x141aab8b8: add r8, r10
    r8 = t9;

    // 0x141aab8bb: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2860;

    // 0x141aab8c3: add r8, r9
    r8 = v3488;

    // 0x141aab8de: mov rdi, rax
    rdi = v3307;

    // 0x141aab8e1: and rdi, rcx
    rdi = t10;

    // 0x141aab8ea: lea rsi, [rax + r8]
    rsi = t11;

    // 0x141aab8ee: mov r10, rsi
    r10 = v3527;

    // 0x141aab8f1: and r10, rcx
    r10 = t12;

    // 0x141aab8f4: mov rcx, rax
    rcx = v3307;

    // 0x141aab8f7: shr rcx, 0x21
    rcx = t13;

    // 0x141aab8fe: adc ecx, 0
    rcx = t14;

    // 0x141aab901: shl rcx, 0x21
    rcx = t15;

    // 0x141aab905: or rcx, r10
    rcx = t16;

    // 0x141aab90f: mov r10, r12
    r10 = v3578;

    // 0x141aab912: sub r10, rcx
    r10 = t17;

    // 0x141aab915: imul r10, r11
    r10 = v3582;

    // 0x141aab919: shr rax, 0x22
    rax = t18;

    // 0x141aab927: and rsi, rdi
    rsi = t19;

    // 0x141aab92d: adc eax, 0
    rax = t20;

    // 0x141aab930: shl rax, 0x22
    rax = t21;

    // 0x141aab934: or rax, rsi
    rax = t22;

    // 0x141aab937: sub rax, rcx
    rax = t23;

    // 0x141aab93a: add rcx, r10
    rcx = t24;

    // 0x141aab93d: sub rax, r10
    rax = t25;

    // 0x141aab952: mov r8, qword ptr [rbp - 0x10]
    r8 = v2807;

    // 0x141aab95d: mov rax, r12
    rax = v3682;

    // 0x141aab97a: mov rbx, rdx
    rbx = v3512;

    // 0x141aab97d: xor rbx, r10
    rbx = v3710;

    // 0x141aab984: mov rcx, rbx
    rcx = v3721;

    // 0x141aab98b: mov rsi, rbx
    rsi = v3721;

    // 0x141aab99f: mov r15, rdx
    r15 = v3512;

    // 0x141aab9a2: xor r15, r14
    r15 = v3750;

    // 0x141aab9a9: mov rcx, r15
    rcx = v3761;

    // 0x141aab9b0: mov rax, r15
    rax = v3761;

    // 0x141aab9d8: mov r14, rcx
    r14 = v3821;

    // 0x141aab9f3: mov r10, rdx
    r10 = v3512;

    // 0x141aab9f6: xor r10, rsi
    r10 = v3841;

    // 0x141aab9fd: mov rcx, r10
    rcx = v3863;

    // 0x141aaba04: mov rbx, r10
    rbx = v3863;

    // 0x141aaba2e: or rcx, r14
    rcx = v3828;

    // 0x141aaba3f: mov rbx, rdx
    rbx = v3512;

    // 0x141aaba42: xor rbx, r10
    rbx = v3946;

    // 0x141aaba49: mov rcx, rbx
    rcx = v3957;

    // 0x141aaba50: mov r14, rbx
    r14 = v3957;

    // 0x141aaba89: mov rbx, rdi
    rbx = v3669;

    // 0x141aaba8c: xor rbx, r10
    rbx = v4040;

    // 0x141aaba93: mov rcx, rbx
    rcx = v4051;

    // 0x141aaba9a: mov rsi, rbx
    rsi = v4051;

    // 0x141aabaae: mov r15, rdi
    r15 = v3669;

    // 0x141aabab1: xor r15, r14
    r15 = v4080;

    // 0x141aabab8: mov rcx, r15
    rcx = v4091;

    // 0x141aababf: mov r13, r15
    r13 = v4091;

    // 0x141aabafe: mov rbx, rdi
    rbx = v3669;

    // 0x141aabb01: xor rbx, r10
    rbx = v4175;

    // 0x141aabb08: mov rcx, rbx
    rcx = v4186;

    // 0x141aabb0f: mov r14, rbx
    r14 = v4186;

    // 0x141aabb49: mov rbx, rdi
    rbx = v3669;

    // 0x141aabb4c: xor rbx, r10
    rbx = v4259;

    // 0x141aabb53: mov rcx, rbx
    rcx = v4270;

    // 0x141aabb5a: mov r14, rbx
    r14 = v4270;

    // 0x141aabb9c: mov rdx, rcx
    rdx = v4366;

    // 0x141aabbb3: mov rax, r12
    rax = v3682;

    // 0x141aabbc3: mov r13, qword ptr [rbp - 0x28]
    r13 = v3361;

    // 0x141aabbc7: mov r14, r13
    r14 = v4407;

    // 0x141aabbca: xor r14, rbx
    r14 = t26;

    // 0x141aabbcd: imul r14, rbx
    r14 = t27;

    // 0x141aabbd1: mov rcx, r14
    rcx = v4418;

    // 0x141aabbd4: shr rcx, 0x3c
    rcx = t28;

    // 0x141aabbd8: mov rsi, r14
    rsi = v4418;

    // 0x141aabbdb: shr rsi, 0x20
    rsi = t29;

    // 0x141aabbdf: shr rsi, cl
    rsi = t30;

    // 0x141aabbef: xor rsi, r14
    rsi = t31;

    // 0x141aabbf2: imul rsi, rbx
    rsi = t32;

    // 0x141aabc00: mov r14, r13
    r14 = v4407;

    // 0x141aabc03: xor r14, rbx
    r14 = t33;

    // 0x141aabc06: imul r14, rbx
    r14 = t34;

    // 0x141aabc0a: mov rcx, r14
    rcx = v4479;

    // 0x141aabc0d: shr rcx, 0x3c
    rcx = t35;

    // 0x141aabc11: mov rax, r14
    rax = v4479;

    // 0x141aabc14: shr rax, 0x20
    rax = t36;

    // 0x141aabc18: shr rax, cl
    rax = t37;

    // 0x141aabc1b: xor rax, r14
    rax = t38;

    // 0x141aabc1e: imul rax, rbx
    rax = t39;

    // 0x141aabc22: xor rsi, rax
    rsi = t40;

    // 0x141aabc25: mov r8, rax
    r8 = v4515;

    // 0x141aabc32: mov r14, r13
    r14 = v4407;

    // 0x141aabc35: mov rax, r13
    rax = v4407;

    // 0x141aabc38: xor r14, rbx
    r14 = t41;

    // 0x141aabc3b: imul r14, rbx
    r14 = t42;

    // 0x141aabc3f: mov rcx, r14
    rcx = v4541;

    // 0x141aabc42: shr rcx, 0x3c
    rcx = t43;

    // 0x141aabc46: mov r13, r14
    r13 = v4541;

    // 0x141aabc49: shr r13, 0x20
    r13 = t44;

    // 0x141aabc4d: shr r13, cl
    r13 = t45;

    // 0x141aabc5a: xor rcx, rsi
    rcx = t46;

    // 0x141aabc5d: xor r13, r14
    r13 = t47;

    // 0x141aabc60: imul r13, rbx
    r13 = t48;

    // 0x141aabc64: xor r13, r8
    r13 = t49;

    // 0x141aabc75: xor rbx, r13
    rbx = t50;

    // 0x141aabc83: imul r9, rdx
    r9 = v3702;

    // 0x141aabc89: or rbx, rcx
    rbx = t51;

    // 0x141aabc8c: sete sil
    rsi = t52;

    // 0x141aabc9a: xor rax, rbx
    rax = t53;

    // 0x141aabc9d: imul rax, rbx
    rax = t54;

    // 0x141aabca1: mov rcx, rax
    rcx = v4664;

    // 0x141aabca4: shr rcx, 0x3c
    rcx = t55;

    // 0x141aabca8: mov r13, rax
    r13 = v4664;

    // 0x141aabcab: shr r13, 0x20
    r13 = t56;

    // 0x141aabcaf: shr r13, cl
    r13 = t57;

    // 0x141aabcb2: xor r13, rax
    r13 = t58;

    // 0x141aabcb5: imul r13, rbx
    r13 = t59;

    // 0x141aabcb9: xor r13, r8
    r13 = t60;

    // 0x141aabccb: sete al
    rax = t61;

    // 0x141aabcd8: mov r13, rdi
    r13 = v3669;

    // 0x141aabcdb: xor r13, r14
    r13 = v4730;

    // 0x141aabce2: mov rcx, r13
    rcx = v4741;

    // 0x141aabce9: mov rbx, r13
    rbx = v4741;

    // 0x141aabcf3: and eax, esi
    rax = t62;

    // 0x141aabd0a: mov rdx, rdi
    rdx = v3669;

    // 0x141aabd0d: mov r14, rdi
    r14 = v3669;

    // 0x141aabd10: xor r14, rsi
    r14 = v4800;

    // 0x141aabd17: mov rcx, r14
    rcx = v4813;

    // 0x141aabd1e: mov rdi, r14
    rdi = v4813;

    // 0x141aabd49: mov rbx, rdx
    rbx = v4802;

    // 0x141aabd53: xor rbx, rsi
    rbx = v4869;

    // 0x141aabd5a: mov rcx, rbx
    rcx = v4891;

    // 0x141aabd61: mov r13, rbx
    r13 = v4891;

    // 0x141aabd68: shr r13, cl
    r13 = v4906;

    // 0x141aabd8b: or rcx, r14
    rcx = v4862;

    // 0x141aabd9c: mov r14, rdx
    r14 = v4802;

    // 0x141aabd9f: xor r14, rbx
    r14 = v4974;

    // 0x141aabda6: mov rcx, r14
    rcx = v4985;

    // 0x141aabdad: mov r13, r14
    r13 = v4985;

    // 0x141aabddc: or ecx, eax
    rcx = t63;

    // 0x141aabdde: imul r10, rcx
    r10 = t64;

    // 0x141aabde2: mov rax, r11
    rax = v3675;

    // 0x141aabde8: add r15, r10
    r15 = t65;

    // 0x141aabdeb: sub r15, r9
    r15 = t66;

    // 0x141aabdf8: add rsi, r15
    rsi = t67;

    // 0x141aabdfb: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3322;

    // 0x141aabe05: mov r11, qword ptr [rbp - 0x40]
    r11 = v2860;

    // 0x141aabe0d: add rax, rsi
    rax = v5122;

    // 0x141aabe14: mov rax, qword ptr [rbp - 0x78]
    rax = v3309;

    // 0x141aabe18: mov r8d, eax
    r8 = t68;

    // 0x141aabe1b: and r8d, 0x82434a9a
    r8 = t69;

    // 0x141aabe27: add rsi, rax
    rsi = t70;

    // 0x141aabe2a: mov r10, rsi
    r10 = v5170;

    // 0x141aabe2d: sub r10, r8
    r10 = t71;

    // 0x141aabe30: sub r10, r8
    r10 = t72;

    // 0x141aabe33: mov rbx, rsi
    rbx = v5170;

    // 0x141aabe40: and rbx, rdi
    rbx = t73;

    // 0x141aabe43: and r10, rdi
    r10 = t74;

    // 0x141aabe46: mov r9, rax
    r9 = v5155;

    // 0x141aabe49: shr r9, 0x21
    r9 = t75;

    // 0x141aabe4d: mov r14, rax
    r14 = v5155;

    // 0x141aabe50: shr r14, 0x20
    r14 = t76;

    // 0x141aabe54: and r14d, 0x5cfa7ff8
    r14 = t77;

    // 0x141aabe5b: mov r15, rsi
    r15 = v5170;

    // 0x141aabe5e: shr r15, 1
    r15 = t78;

    // 0x141aabe67: seta r13b
    r13 = t79;

    // 0x141aabe6b: or r13d, r14d
    r13 = t80;

    // 0x141aabe75: mov edi, r9d
    rdi = t81;

    // 0x141aabe78: adc edi, 0
    rdi = t82;

    // 0x141aabe7b: sub edi, r13d
    rdi = t83;

    // 0x141aabe7e: add edi, 0x6e7d3ffc
    rdi = t84;

    // 0x141aabe84: shl rdi, 0x21
    rdi = t85;

    // 0x141aabe88: or rdi, r10
    rdi = t86;

    // 0x141aabe8b: mov r14, rdi
    r14 = v5319;

    // 0x141aabe8e: add r8, r8
    r8 = t87;

    // 0x141aabe91: mov r10, rsi
    r10 = v5170;

    // 0x141aabe94: sub rsi, r8
    rsi = t88;

    // 0x141aabea1: and r10, rdi
    r10 = t89;

    // 0x141aabea4: and rsi, rdi
    rsi = t90;

    // 0x141aabea7: shr rax, 0x22
    rax = t91;

    // 0x141aabeab: and r9d, 0x2e7d3ffc
    r9 = t92;

    // 0x141aabeb2: mov rdi, r10
    rdi = v5348;

    // 0x141aabeb5: shr rdi, 1
    rdi = t93;

    // 0x141aabebd: seta bl
    rbx = t94;

    // 0x141aabec0: or ebx, r9d
    rbx = t95;

    // 0x141aabeca: adc eax, 0
    rax = t96;

    // 0x141aabecd: sub eax, ebx
    rax = t97;

    // 0x141aabecf: add eax, 0x373e9ffe
    rax = t98;

    // 0x141aabed4: shl rax, 0x22
    rax = t99;

    // 0x141aabed8: or rax, rsi
    rax = t100;

    // 0x141aabedb: mov r15, rax
    r15 = v5453;

    // 0x141aabee8: mov rax, qword ptr [rbp - 0x10]
    rax = v2807;

    // 0x141aabeef: mov rdi, r12
    rdi = v3682;

    // 0x141aabf1f: imul r8, rcx
    r8 = t101;

    // 0x141aabf26: add rdi, r8
    rdi = t102;

    // 0x141aabf29: imul rsi, qword ptr [rbp - 0x50]
    rsi = v5485;

    // 0x141aabf2e: sub rdi, rsi
    rdi = t103;

    // 0x141aabf3b: add rcx, rdi
    rcx = t104;

    // 0x141aabf44: mov r10, r11
    r10 = v5130;

    // 0x141aabf4b: add rbx, rcx
    rbx = v5570;

    // 0x141aabf8c: mov r11, rax
    r11 = v5638;

    // 0x141aabf99: mov r13, qword ptr [rbp - 0x80]
    r13 = v2792;

    // 0x141aabf9d: mov r8, r13
    r8 = v5650;

    // 0x141aabfa0: xor r8, rdx
    r8 = v5648;

    // 0x141aabfa7: mov rcx, r8
    rcx = v5661;

    // 0x141aabfae: mov rsi, r8
    rsi = v5661;

    // 0x141aabfb5: shr rsi, cl
    rsi = v5676;

    // 0x141aabfbc: mov rax, r10
    rax = v5578;

    // 0x141aabfbf: add r11, rdi
    r11 = v5646;

    // 0x141aabfd7: mov rdi, r13
    rdi = v5650;

    // 0x141aabfda: xor rdi, rdx
    rdi = v5726;

    // 0x141aabfe1: mov rcx, rdi
    rcx = v5737;

    // 0x141aabfe8: mov r11, rdi
    r11 = v5737;

    // 0x141aabffc: mov r9, r13
    r9 = v5650;

    // 0x141aabfff: xor r9, r8
    r9 = v5766;

    // 0x141aac006: mov rcx, r9
    rcx = v5777;

    // 0x141aac00d: mov r10, r9
    r10 = v5777;

    // 0x141aac02c: mov rdx, r15
    rdx = v5460;

    // 0x141aac02f: sub rdx, r14
    rdx = t105;

    // 0x141aac03a: mov r15, rax
    r15 = v5694;

    // 0x141aac03d: add rdx, r14
    rdx = v5326;

    // 0x141aac07c: mov r10, r13
    r10 = v5650;

    // 0x141aac07f: xor r10, rdi
    r10 = v5934;

    // 0x141aac086: mov rcx, r10
    rcx = v5945;

    // 0x141aac08d: mov r14, r10
    r14 = v5945;

    // 0x141aac0a1: mov rax, qword ptr [rbp - 0x68]
    rax = v5136;

    // 0x141aac0de: mov r8, r13
    r8 = v5650;

    // 0x141aac0e1: xor r8, rdx
    r8 = v6048;

    // 0x141aac0e8: mov rcx, r8
    rcx = v6059;

    // 0x141aac0ef: mov r10, r8
    r10 = v6059;

    // 0x141aac12c: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2915;

    // 0x141aac130: xor rsi, rdx
    rsi = v6141;

    // 0x141aac137: mov rcx, rsi
    rcx = v6152;

    // 0x141aac13e: mov r10, rsi
    r10 = v6152;

    // 0x141aac16c: sub rax, r9
    rax = v6232;

    // 0x141aac16f: imul rax, qword ptr [rbp - 0x88]
    rax = v6234;

    // 0x141aac17e: add rax, r9
    rax = v6242;

    // 0x141aac181: mov rdi, r10
    rdi = v6210;

    // 0x141aac191: mov r14, qword ptr [rbp - 0x28]
    r14 = v3361;

    // 0x141aac195: xor r14, rdx
    r14 = t106;

    // 0x141aac198: imul r14, rdx
    r14 = t107;

    // 0x141aac19c: mov rcx, r14
    rcx = v6286;

    // 0x141aac19f: shr rcx, 0x3c
    rcx = t108;

    // 0x141aac1a3: mov rsi, r14
    rsi = v6286;

    // 0x141aac1a6: shr rsi, 0x20
    rsi = t109;

    // 0x141aac1aa: shr rsi, cl
    rsi = t110;

    // 0x141aac1ba: imul r8, qword ptr [rbp - 0x90]
    r8 = v6317;

    // 0x141aac1c2: mov rdi, rax
    rdi = v6257;

    // 0x141aac1dc: xor rsi, r14
    rsi = t111;

    // 0x141aac1df: imul rsi, rdx
    rsi = t112;

    // 0x141aac1e3: xor rsi, qword ptr [rbp - 0x60]
    rsi = t113;

    // 0x141aac1fc: mov rdx, rsi
    rdx = v6371;

    // 0x141aac1ff: sub rdx, rdi
    rdx = t114;

    // 0x141aac202: sub rdx, r8
    rdx = t115;

    // 0x141aac205: sub rdx, r11
    rdx = v6425;

    // 0x141aac212: mov rax, r13
    rax = v5650;

    // 0x141aac215: xor rax, r14
    rax = v6441;

    // 0x141aac21c: mov rcx, rax
    rcx = v6452;

    // 0x141aac223: mov rsi, rax
    rsi = v6452;

    // 0x141aac237: add r10, rdx
    r10 = t116;

    // 0x141aac24b: mov r14, r13
    r14 = v5650;

    // 0x141aac24e: xor r14, rax
    r14 = v6502;

    // 0x141aac255: mov rcx, r14
    rcx = v6513;

    // 0x141aac25c: mov rdx, r14
    rdx = v6513;

    // 0x141aac27a: mov rax, r13
    rax = v5650;

    // 0x141aac27d: xor rax, rdi
    rax = v6560;

    // 0x141aac284: mov rcx, rax
    rcx = v6571;

    // 0x141aac28b: mov r14, rax
    r14 = v6571;

    // 0x141aac2c7: mov rax, qword ptr [rbp - 0x38]
    rax = v4771;

    // 0x141aac2d6: mov rax, rcx
    rax = v6602;

    // 0x141aac2e9: mov rdi, r13
    rdi = v5650;

    // 0x141aac2ec: xor rdi, rax
    rdi = v6693;

    // 0x141aac2f3: mov rcx, rdi
    rcx = v6704;

    // 0x141aac2fa: mov r14, rdi
    r14 = v6704;

    // 0x141aac30e: mov r12, qword ptr [rbp - 0x58]
    r12 = v5696;

    // 0x141aac34e: xor r13, rax
    r13 = v6806;

    // 0x141aac355: mov rcx, r13
    rcx = v6815;

    // 0x141aac35c: mov rdi, r13
    rdi = v6815;

    // 0x141aac370: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v6257;

    // 0x141aac37d: sub rdi, r11
    rdi = v6872;

    // 0x141aac380: sub rdi, r10
    rdi = v6880;

    // 0x141aac39a: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4802;

    // 0x141aac3a1: xor rsi, rdx
    rsi = v6906;

    // 0x141aac3a8: mov rcx, rsi
    rcx = v6917;

    // 0x141aac3af: mov r13, rsi
    r13 = v6917;

    // 0x141aac3b9: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5046;

    // 0x141aac3ce: mov rcx, r13
    rcx = v6966;

    // 0x141aac3db: sub rcx, r11
    rcx = v6987;

    // 0x141aac3de: sub rcx, r10
    rcx = v6995;

    // 0x141aac3e1: sub rcx, rax
    rcx = v7003;

    // 0x141aac3f1: add r9, qword ptr [rbp - 0xb8]
    r9 = v3268;

    // 0x141aac402: add r9, r11
    r9 = v7045;

    // 0x141aac405: add r9, r10
    r9 = v7053;

    // 0x141aac408: add r9, rax
    r9 = v7061;

    // 0x141aac41c: mov r9, rdi
    r9 = v6948;

    // 0x141aac41f: add rax, rdx
    rax = v7079;

    // 0x141aac426: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3281;

    // 0x141aac42d: mov rax, qword ptr [rbp - 0x108]
    rax = v3512;

    // 0x141aac434: sub rdx, rax
    rdx = v7112;

    // 0x141aac437: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4617;

    // 0x141aac43b: or rsi, qword ptr [rbp - 0x30]
    rsi = v7124;

    // 0x141aac43f: mov rcx, rsi
    rcx = v7126;

    // 0x141aac442: mov rdi, rsi
    rdi = v7126;

    // 0x141aac445: imul rcx, rdx
    rcx = v7116;

    // 0x141aac449: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3361;

    // 0x141aac44d: sub rsi, rax
    rsi = v7141;

    // 0x141aac450: add rax, rcx
    rax = v7137;

    // 0x141aac453: sub rsi, rcx
    rsi = t117;

    // 0x141aac456: sub rdx, rcx
    rdx = t118;

    // 0x141aac459: mov rcx, rsi
    rcx = v7159;

    // 0x141aac45c: mov r11, qword ptr [rbp - 0x18]
    r11 = v6398;

    // 0x141aac464: add rax, rcx
    rax = v7151;

    // 0x141aac467: sub rdx, rcx
    rdx = v7167;

    // 0x141aac46a: sub rsi, rcx
    rsi = v7159;

    // 0x141aac46d: mov rcx, rdx
    rcx = v7191;

    // 0x141aac470: mov r14, rdx
    r14 = v7191;

    // 0x141aac473: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6660;

    // 0x141aac47b: add rax, rcx
    rax = v7183;

    // 0x141aac47e: sub rsi, rcx
    rsi = v7199;

    // 0x141aac481: sub r14, rcx
    r14 = v7209;

    // 0x141aac488: add rax, rsi
    rax = v7217;

    // 0x141aac48b: mov rcx, r14
    rcx = v7233;

    // 0x141aac48e: sub rcx, rsi
    rcx = v7253;

    // 0x141aac495: add rcx, rax
    rcx = v7245;

    // 0x141aac4a9: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2807;

    // 0x141aac4b0: mov r8, qword ptr [rbp - 0x70]
    r8 = v3294;

    // 0x141aac4b4: sub r8, rdx
    r8 = t119;

    // 0x141aac4c1: lea rax, [r8 + rsi]
    rax = t120;

    // 0x141aac4c5: imul rax, rdi
    rax = v7309;

    // 0x141aac4c9: mov r15, rdi
    r15 = v7135;

    // 0x141aac4e0: sub rdi, rax
    rdi = t121;

    // 0x141aac4ed: add rcx, rdi
    rcx = t122;

    // 0x141aac4f0: mov rdi, rcx
    rdi = v7355;

    // 0x141aac4f7: sub r8, rax
    r8 = t123;

    // 0x141aac4fa: sub r8, rdi
    r8 = v7369;

    // 0x141aac4fd: add r8, rsi
    r8 = t124;

    // 0x141aac500: add rax, rdx
    rax = t125;

    // 0x141aac503: sub rcx, rdi
    rcx = v7355;

    // 0x141aac506: add rax, rdi
    rax = v7393;

    // 0x141aac509: mov rdi, r8
    rdi = v7385;

    // 0x141aac50c: mov rdx, r8
    rdx = v7385;

    // 0x141aac513: sub rcx, rdx
    rcx = v7401;

    // 0x141aac516: sub rdi, rdx
    rdi = v7417;

    // 0x141aac519: add rax, rdx
    rax = v7409;

    // 0x141aac51c: mov r10, r12
    r10 = v6799;

    // 0x141aac523: sub rdi, rcx
    rdi = v7433;

    // 0x141aac526: add rax, rcx
    rax = v7441;

    // 0x141aac533: add rcx, rax
    rcx = t126;

    // 0x141aac536: mov rsi, r9
    rsi = v7091;

    // 0x141aac53d: add rcx, rdi
    rcx = v7473;

    // 0x141aac546: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3418;

    // 0x141aac54d: or rcx, qword ptr [rbp - 0x130]
    rcx = v3199;

    // 0x141aac56b: mov r14, qword ptr [rbp - 0x88]
    r14 = v4366;

    // 0x141aac577: mov rcx, r9
    rcx = v7091;

    // 0x141aac57e: or rcx, rbx
    rcx = v7211;

    // 0x141aac585: mov r12, rbx
    r12 = v7211;

    // 0x141aac588: mov rbx, r11
    rbx = v7177;

    // 0x141aac58b: mov rdi, r11
    rdi = v7177;

    // 0x141aac58e: or rdi, r10
    rdi = v7449;

    // 0x141aac591: or rdi, rcx
    rdi = v7571;

    // 0x141aac594: or rdi, rax
    rdi = v7551;

    // 0x141aac5af: add rcx, rax
    rcx = v7622;

    // 0x141aac5c5: mov rax, qword ptr [rbp - 0x10]
    rax = v2807;

    // 0x141aac5cc: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3348;

    // 0x141aac5d3: sub rcx, r8
    rcx = t127;

    // 0x141aac5e0: lea r9, [rcx + rdx]
    r9 = t128;

    // 0x141aac5e4: imul r9, r15
    r9 = v7670;

    // 0x141aac5f8: sub r11, r9
    r11 = t129;

    // 0x141aac605: add rax, r11
    rax = t130;

    // 0x141aac608: mov r11, rax
    r11 = v7703;

    // 0x141aac60f: sub rcx, r9
    rcx = t131;

    // 0x141aac612: sub rcx, r11
    rcx = v7717;

    // 0x141aac615: add rcx, rdx
    rcx = t132;

    // 0x141aac618: add r9, r8
    r9 = t133;

    // 0x141aac61b: sub rax, r11
    rax = v7703;

    // 0x141aac61e: add r9, r11
    r9 = v7741;

    // 0x141aac621: mov r8, rcx
    r8 = v7733;

    // 0x141aac628: sub rax, r8
    rax = v7749;

    // 0x141aac62b: sub rcx, r8
    rcx = v7733;

    // 0x141aac62e: add r9, r8
    r9 = v7757;

    // 0x141aac635: mov r12, r10
    r12 = v7449;

    // 0x141aac638: sub rcx, rax
    rcx = v7779;

    // 0x141aac63b: add r9, rax
    r9 = v7787;

    // 0x141aac648: add r8, r9
    r8 = t134;

    // 0x141aac64f: add r8, rcx
    r8 = v7819;

    // 0x141aac660: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2792;

    // 0x141aac664: mov rax, rbx
    rax = v7857;

    // 0x141aac671: or r9, rax
    r9 = v7868;

    // 0x141aac67e: imul r11, r9
    r11 = v7877;

    // 0x141aac690: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5326;

    // 0x141aac697: sub r9, rcx
    r9 = t135;

    // 0x141aac69a: mov r10, r9
    r10 = v7891;

    // 0x141aac6a2: lea rax, [r10 + rcx]
    rax = v7889;

    // 0x141aac6a6: sub r11, rax
    r11 = t136;

    // 0x141aac6a9: imul r11, r14
    r11 = v7907;

    // 0x141aac6ad: add r10, r11
    r10 = v7915;

    // 0x141aac6b0: sub r9, r10
    r9 = t137;

    // 0x141aac6b3: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5841;

    // 0x141aac6b7: sub rdx, r10
    rdx = t138;

    // 0x141aac6ba: sub rbx, r10
    rbx = t139;

    // 0x141aac6bd: sub rbx, rcx
    rbx = t140;

    // 0x141aac6c0: add r11, rax
    r11 = t141;

    // 0x141aac6c3: mov r15, qword ptr [rbp - 0x90]
    r15 = v3440;

    // 0x141aac6ca: imul r9, r15
    r9 = v7927;

    // 0x141aac6ce: sub rdx, r9
    rdx = t142;

    // 0x141aac6d1: sub rbx, r9
    rbx = t143;

    // 0x141aac6d4: add r11, r9
    r11 = t144;

    // 0x141aac6d7: mov rax, rdx
    rax = v7975;

    // 0x141aac6df: mov r9, rbx
    r9 = v7983;

    // 0x141aac6e2: sub r9, rax
    r9 = v8005;

    // 0x141aac6e5: sub rdx, rax
    rdx = v7975;

    // 0x141aac6e8: add r11, rax
    r11 = v7991;

    // 0x141aac6eb: mov rax, r9
    rax = v8007;

    // 0x141aac6ee: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6660;

    // 0x141aac6f6: sub rdx, rax
    rdx = v8015;

    // 0x141aac6f9: sub r9, rax
    r9 = v8007;

    // 0x141aac6fc: add r11, rax
    r11 = v8023;

    // 0x141aac703: sub r9, rdx
    r9 = v8047;

    // 0x141aac706: add r11, rdx
    r11 = v8055;

    // 0x141aac709: mov r14, qword ptr [rbp - 0x48]
    r14 = v7091;

    // 0x141aac711: add r11, r9
    r11 = v8075;

    // 0x141aac72c: add r9, rax
    r9 = v8103;

    // 0x141aac72f: imul r9, qword ptr [rbp - 0x158]
    r9 = t145;

    // 0x141aac737: mov rax, qword ptr [rbp - 0x58]
    rax = v6775;

    // 0x141aac742: mov r10, qword ptr [rbp - 0x160]
    r10 = v3374;

    // 0x141aac749: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4802;

    // 0x141aac750: sub r10, rdx
    r10 = v8126;

    // 0x141aac75a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2807;

    // 0x141aac761: setne cl
    rcx = t146;

    // 0x141aac764: mov bl, byte ptr [rbp - 3]
    rbx = t147;

    // 0x141aac76e: mov rax, qword ptr [rbp - 0x50]
    rax = v7135;

    // 0x141aac774: or cl, bl
    rcx = t146;

    // 0x141aac778: mov rdi, rax
    rdi = v8178;

    // 0x141aac783: imul rax, r10
    rax = v8130;

    // 0x141aac787: add rax, rdx
    rax = v8203;

    // 0x141aac78a: mov r10, qword ptr [rbp - 0x110]
    r10 = v4328;

    // 0x141aac791: or r10, qword ptr [rbp - 0x118]
    r10 = v4235;

    // 0x141aac79a: or r10, qword ptr [rbp - 0x128]
    r10 = v4151;

    // 0x141aac7a5: mov r10, qword ptr [rbp - 0x140]
    r10 = v4013;

    // 0x141aac7ac: or r10, qword ptr [rbp - 0x148]
    r10 = v3821;

    // 0x141aac7b5: or r10, qword ptr [rbp - 0x150]
    r10 = v3912;

    // 0x141aac7bc: mov rdx, qword ptr [rbp - 0x100]
    rdx = v2673;

    // 0x141aac7c3: mov r14, qword ptr [rbp - 0x40]
    r14 = v7093;

    // 0x141aac7ca: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7267;

    // 0x141aac7d5: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7487;

    // 0x141aac7dd: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7632;

    // 0x141aac804: mov r11, rdx
    r11 = v8263;

    // 0x141aac80c: mov r8, r15
    r8 = v7969;

    // 0x141aac81c: imul rax, rdi
    rax = v8381;

    // 0x141aac837: imul rax, rdi
    rax = v8397;

    // 0x141aac848: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7571;

    // 0x141aac850: add rsi, rdx
    rsi = v8405;

    // 0x141aac864: imul rax, rdi
    rax = v8438;

    // 0x141aac87f: imul rax, rdi
    rax = v8454;

    // 0x141aac894: add rsi, rdx
    rsi = v8462;

    // 0x141aac8a8: imul rax, rdi
    rax = v8493;

    // 0x141aac8b6: imul rdx, rdi
    rdx = v8499;

    // 0x141aac8d8: add rcx, rsi
    rcx = v8521;

    // 0x141aac8ec: mov r15, qword ptr [rbp - 0xd8]
    r15 = v5874;

    // 0x141aac8f6: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4366;

    // 0x141aac8fd: imul rax, rdi
    rax = v8552;

    // 0x141aac905: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6210;

    // 0x141aac919: imul rcx, r8
    rcx = v8580;

    // 0x141aac91d: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6371;

    // 0x141aac921: sub rsi, rdx
    rsi = t148;

    // 0x141aac924: sub rsi, rcx
    rsi = t149;

    // 0x141aac927: mov r9, rsi
    r9 = v8602;

    // 0x141aac934: add rsi, r9
    rsi = t150;

    // 0x141aac93a: mov r10, qword ptr [rbp - 0x38]
    r10 = v6660;

    // 0x141aac945: sub r13, rsi
    r13 = v8636;

    // 0x141aac962: mov rbx, qword ptr [rbp - 0x48]
    rbx = v7091;

    // 0x141aac96a: add r15, rsi
    r15 = v8678;

    // 0x141aac97a: add rax, rdx
    rax = v8702;

    // 0x141aac998: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6181;

    // 0x141aac9ae: add rcx, rax
    rcx = v8743;

    // 0x141aac9b1: imul rcx, rdi
    rcx = v8745;

    // 0x141aac9bb: imul rsi, r8
    rsi = v8765;

    // 0x141aac9d4: sub rax, rdi
    rax = v8777;

    // 0x141aac9e9: sub rax, r9
    rax = v8799;

    // 0x141aac9fd: sub rax, r10
    rax = v8815;

    // 0x141aaca07: add rdx, qword ptr [rbp - 0xc0]
    rdx = v3335;

    // 0x141aaca14: add rdx, rdi
    rdx = v8873;

    // 0x141aaca17: add rdx, r9
    rdx = v8881;

    // 0x141aaca1a: add rdx, r10
    rdx = v8889;

    // 0x141aaca1d: add rdx, rax
    rdx = v8897;

    // 0x141aaca30: mov r12, r11
    r12 = v8361;

    // 0x141aaca3a: pop rbp
    rbp = v2057;

    // 0x1423934f5: mov rbp, rsp
    rbp = v8946;

    // 0x1423934ff: mov rax, qword ptr [r12 + 0x120]
    rax = v8113;

    // 0x14239350b: mov r8, qword ptr [r12 + 0x1b0]
    r8 = v8710;

    // 0x14239351d: imul rdi, rax
    rdi = t151;

    // 0x142393526: lea r10d, [rdi + rdx]
    r10 = t152;

    // 0x14239352f: and r10d, ecx
    r10 = t153;

    // 0x142393532: mov rsi, rdi
    rsi = v8985;

    // 0x142393535: mov r9, rdi
    r9 = v8985;

    // 0x14239353f: shr rsi, 0x1e
    rsi = t154;

    // 0x142393548: setb al
    rax = t155;

    // 0x14239354b: add esi, eax
    rsi = t156;

    // 0x14239354d: lea edx, [rsi + rcx]
    rdx = t157;

    // 0x142393550: mov rdi, rdx
    rdi = v9053;

    // 0x142393553: shl rdi, 0x1e
    rdi = t158;

    // 0x142393557: or r10, rdi
    r10 = t159;

    // 0x14239355a: mov rdi, r9
    rdi = v9006;

    // 0x14239355d: shr rdi, 0x3c
    rdi = t160;

    // 0x142393567: sete bl
    rbx = t161;

    // 0x14239356a: and al, bl
    rax = t162;

    // 0x14239356c: not edx
    rdx = t163;

    // 0x142393574: setne dl
    rdx = t164;

    // 0x142393577: or dl, al
    rdx = t165;

    // 0x142393579: add dl, dil
    rdx = t166;

    // 0x14239357c: dec dl
    rdx = t167;

    // 0x14239357e: movzx eax, dl
    rax = t168;

    // 0x142393581: shl rax, 0x3c
    rax = t169;

    // 0x14239358f: and r10, rbx
    r10 = t170;

    // 0x142393592: or r10, rax
    r10 = t171;

    // 0x1423935b7: seta dl
    rdx = t172;

    // 0x142393614: mov rdx, r14
    rdx = v9258;

    // 0x142393617: sub rdx, r10
    rdx = t173;

    // 0x142393626: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v8304;

    // 0x142393651: mov r11, rax
    r11 = v9332;

    // 0x142393654: mov rdi, rax
    rdi = v9332;

    // 0x142393675: mov rax, rdi
    rax = v9356;

    // 0x14239368d: mov r10, rbx
    r10 = v9141;

    // 0x142393693: or r8, rsi
    r8 = v9453;

    // 0x14239369a: mov rsi, r14
    rsi = v9258;

    // 0x1423936ae: mov r13, rdi
    r13 = v9356;

    // 0x1423936da: mov r8, r10
    r8 = v9451;

    // 0x1423936dd: or rbx, rsi
    rbx = v9582;

    // 0x1423936e0: mov rsi, r14
    rsi = v9258;

    // 0x142393720: or r10, rsi
    r10 = v9700;

    // 0x142393737: mov r8, r13
    r8 = v9505;

    // 0x14239374d: mov rsi, r13
    rsi = v9778;

    // 0x14239377d: or rdi, rsi
    rdi = v9831;

    // 0x142393787: mov rsi, r14
    rsi = v9845;

    // 0x1423937da: or rsi, r12
    rsi = v9962;

    // 0x1423937dd: mov r12, r14
    r12 = v9845;

    // 0x142393815: or r8, rax
    r8 = v10069;

    // 0x14239382d: mov rax, qword ptr [rbp - 0x30]
    rax = v8931;

    // 0x142393831: mov rax, qword ptr [rax + 0x90]
    rax = v2267;

    // 0x142393842: mov r11, rax
    r11 = v10128;

    // 0x14239384c: mov rcx, r11
    rcx = v10141;

    // 0x142393853: mov rdx, r11
    rdx = v10141;

    // 0x142393867: mov r12, rax
    r12 = v10128;

    // 0x142393871: mov rcx, r12
    rcx = v10181;

    // 0x142393878: mov r13, r12
    r13 = v10181;

    // 0x1423938aa: mov r15, rax
    r15 = v10128;

    // 0x1423938b4: mov rcx, r15
    rcx = v10260;

    // 0x1423938bb: mov r12, r15
    r12 = v10260;

    // 0x1423938e6: mov r12, rax
    r12 = v10128;

    // 0x1423938f0: mov rcx, r12
    rcx = v10327;

    // 0x1423938f7: mov r13, r12
    r13 = v10327;

    // 0x142393933: mov rcx, rax
    rcx = v10408;

    // 0x14239393a: mov r12, rax
    r12 = v10408;

    // 0x142393966: mov r8, rax
    r8 = v10469;

    // 0x142393970: mov rax, qword ptr [rbp - 0x30]
    rax = v8931;

    // 0x142393974: mov r14, qword ptr [rax + 0x1a8]
    r14 = v8529;

    // 0x142393985: mov r15, r14
    r15 = v10491;

    // 0x14239398f: mov rcx, r15
    rcx = v10504;

    // 0x142393996: mov rdx, r15
    rdx = v10504;

    // 0x1423939aa: mov rax, r14
    rax = v10491;

    // 0x1423939b4: mov rcx, rax
    rcx = v10544;

    // 0x1423939bb: mov r13, rax
    r13 = v10544;

    // 0x1423939ed: mov r15, r14
    r15 = v10491;

    // 0x1423939f7: mov rcx, r15
    rcx = v10622;

    // 0x1423939fe: mov r12, r15
    r12 = v10622;

    // 0x142393a37: mov r11, r14
    r11 = v10491;

    // 0x142393a41: mov rcx, r11
    rcx = v10709;

    // 0x142393a48: mov r13, r11
    r13 = v10709;

    // 0x142393a52: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8931;

    // 0x142393a56: mov r8, qword ptr [rcx]
    r8 = v8265;

    // 0x142393a5d: mov r8, qword ptr [rcx + 8]
    r8 = v8278;

    // 0x142393a68: mov r8, qword ptr [rcx + 0x50]
    r8 = v2054;

    // 0x142393a73: mov r8, qword ptr [rcx + 0x88]
    r8 = v2058;

    // 0x142393a81: mov r8, qword ptr [rcx + 0xc0]
    r8 = v2390;

    // 0x142393a8f: mov r8, qword ptr [rcx + 0xf0]
    r8 = v8089;

    // 0x142393a9d: mov r8, qword ptr [rcx + 0x100]
    r8 = v2055;

    // 0x142393aab: mov r8, qword ptr [rcx + 0x150]
    r8 = v2403;

    // 0x142393ab9: mov r8, qword ptr [rcx + 0x158]
    r8 = v2059;

    // 0x142393ac7: mov r8, qword ptr [rcx + 0x198]
    r8 = v8419;

    // 0x142393ad5: mov rcx, qword ptr [rcx + 0x1a0]
    rcx = v8474;

    // 0x142393ae0: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9271;

    // 0x142393ae4: mov r8, qword ptr [rbp - 0x18]
    r8 = v9150;

    // 0x142393ae8: mov r12, qword ptr [rbp - 0x70]
    r12 = v9302;

    // 0x142393b0a: mov rax, qword ptr [rbp - 0x68]
    rax = v9460;

    // 0x142393b0e: mov rcx, qword ptr [rbp - 0x60]
    rcx = v9488;

    // 0x142393b1d: mov rax, qword ptr [rbp - 0x58]
    rax = v9608;

    // 0x142393b29: mov rax, qword ptr [rbp - 0x50]
    rax = v9722;

    // 0x142393b35: mov rax, qword ptr [rbp - 0x48]
    rax = v9857;

    // 0x142393b4f: mov rdi, r14
    rdi = v10491;

    // 0x142393b59: mov rcx, rdi
    rcx = v11010;

    // 0x142393b60: mov r8, rdi
    r8 = v11010;

    // 0x142393b6a: mov rcx, qword ptr [rbp - 0x40]
    rcx = v9986;

    // 0x142393b87: mov rax, r8
    rax = v11072;

    // 0x142393b8a: sub rax, r9
    rax = v11090;

    // 0x142393b9e: add rdi, r9
    rdi = v10678;

    // 0x142393bab: mov r8, rcx
    r8 = v11041;

    // 0x142393bae: mov rax, rcx
    rax = v11041;

    // 0x142393bb1: xor rax, rdx
    rax = v11122;

    // 0x142393bb8: mov rcx, rax
    rcx = v11135;

    // 0x142393bbf: mov rsi, rax
    rsi = v11135;

    // 0x142393bd6: mov r9, r8
    r9 = v11124;

    // 0x142393bd9: mov r10, r8
    r10 = v11124;

    // 0x142393bdc: xor r9, rax
    r9 = v11171;

    // 0x142393be3: mov rcx, r9
    rcx = v11184;

    // 0x142393bea: mov r8, r9
    r8 = v11184;

    // 0x142393c0c: mov rdx, r10
    rdx = v11175;

    // 0x142393c0f: mov r11, r10
    r11 = v11175;

    // 0x142393c12: xor rdx, rax
    rdx = v11235;

    // 0x142393c19: mov rcx, rdx
    rcx = v11248;

    // 0x142393c20: mov r9, rdx
    r9 = v11248;

    // 0x142393c5c: mov r15, qword ptr [rbp - 0x88]
    r15 = v8981;

    // 0x142393c7e: sub r8, rdi
    r8 = v11361;

    // 0x142393c81: imul r8, rax
    r8 = v11363;

    // 0x142393c85: mov rbx, r8
    rbx = v11371;

    // 0x142393c88: mov rax, rcx
    rax = v11279;

    // 0x142393c9b: mov r8, r11
    r8 = v11239;

    // 0x142393ca2: xor r8, rdx
    r8 = v11388;

    // 0x142393ca9: mov rcx, r8
    rcx = v11410;

    // 0x142393cb0: mov r9, r8
    r9 = v11410;

    // 0x142393cea: mov r8, rcx
    r8 = v11492;

    // 0x142393cfb: mov rdx, r11
    rdx = v11239;

    // 0x142393cfe: xor rdx, rax
    rdx = v11512;

    // 0x142393d05: mov rcx, rdx
    rcx = v11523;

    // 0x142393d0c: mov r9, rdx
    r9 = v11523;

    // 0x142393d24: mov rax, r9
    rax = v11563;

    // 0x142393d27: sub rax, rdi
    rax = v11581;

    // 0x142393d2a: mov r9, rbx
    r9 = v11375;

    // 0x142393d47: mov rdx, r14
    rdx = v10491;

    // 0x142393d51: mov rcx, rdx
    rcx = v11622;

    // 0x142393d58: mov rsi, rdx
    rsi = v11622;

    // 0x142393d66: lea rcx, [r9 + rbx]
    rcx = v11591;

    // 0x142393d71: mov r12, r9
    r12 = v11591;

    // 0x142393d74: add rcx, rdi
    rcx = v11655;

    // 0x142393d95: mov r8, r14
    r8 = v10491;

    // 0x142393d9f: mov rcx, r8
    rcx = v11710;

    // 0x142393da6: mov rdx, r8
    rdx = v11710;

    // 0x142393dc7: mov r11, rax
    r11 = v11759;

    // 0x142393ddb: mov rsi, r14
    rsi = v10491;

    // 0x142393de5: mov rcx, rsi
    rcx = v11790;

    // 0x142393dec: mov r8, rsi
    r8 = v11790;

    // 0x142393e2c: mov rax, r11
    rax = v11766;

    // 0x142393e3f: mov r8, r14
    r8 = v10491;

    // 0x142393e49: mov rcx, r8
    rcx = v11907;

    // 0x142393e50: mov r15, r8
    r15 = v11907;

    // 0x142393e81: mov r11, rcx
    r11 = v11976;

    // 0x142393e99: mov rcx, r14
    rcx = v12005;

    // 0x142393ea0: mov rsi, r14
    rsi = v12005;

    // 0x142393ebb: mov rdx, rsi
    rdx = v12045;

    // 0x142393ebe: sub rdx, rdi
    rdx = v12063;

    // 0x142393ec4: mov r13, r12
    r13 = v11668;

    // 0x142393ec7: sub rdx, rbx
    rdx = v12073;

    // 0x142393eca: sub rdx, r10
    rdx = v12083;

    // 0x142393ed7: mov r12, qword ptr [rbp - 0x38]
    r12 = v10870;

    // 0x142393edb: mov r14, r12
    r14 = v12101;

    // 0x142393ee5: mov rcx, r14
    rcx = v12112;

    // 0x142393eec: mov rax, r14
    rax = v12112;

    // 0x142393f14: mov r8, r12
    r8 = v12101;

    // 0x142393f1e: mov rcx, r8
    rcx = v12173;

    // 0x142393f25: mov r14, r8
    r14 = v12173;

    // 0x142393f50: mov r14, r12
    r14 = v12101;

    // 0x142393f5a: mov rcx, r14
    rcx = v12240;

    // 0x142393f61: mov r15, r14
    r15 = v12240;

    // 0x142393f96: mov r15, r12
    r15 = v12101;

    // 0x142393fa0: mov rcx, r15
    rcx = v12320;

    // 0x142393fa7: mov r14, r15
    r14 = v12320;

    // 0x142393fdc: mov r8, r12
    r8 = v12101;

    // 0x142393fe6: mov rcx, r8
    rcx = v12404;

    // 0x142393fed: mov r11, r8
    r11 = v12404;

    // 0x142394007: mov rax, r11
    rax = v12453;

    // 0x14239400a: sub rax, rdi
    rax = v12460;

    // 0x142394010: sub rax, rbx
    rax = v12470;

    // 0x142394013: sub rax, r10
    rax = v12478;

    // 0x142394016: sub rax, rsi
    rax = v12486;

    // 0x142394026: add rdi, qword ptr [rbp - 0x80]
    rdi = v10740;

    // 0x142394031: add rdi, r10
    rdi = v12520;

    // 0x142394034: add rdi, rsi
    rdi = v12528;

    // 0x142394048: add rax, rdx
    rax = v12546;

    // 0x14239404b: mov rbx, rax
    rbx = v12558;

    // 0x142394059: mov r14, qword ptr [rbp - 0xd8]
    r14 = v10857;

    // 0x142394060: mov rax, r14
    rax = v12586;

    // 0x142394063: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v10753;

    // 0x14239406a: sub rax, rcx
    rax = t174;

    // 0x14239407d: mov r9, qword ptr [rbp - 0xb0]
    r9 = v11868;

    // 0x142394092: add rsi, rcx
    rsi = v12590;

    // 0x142394095: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v11468;

    // 0x1423940a3: mov r10, qword ptr [rbp - 0xe8]
    r10 = v10766;

    // 0x1423940aa: mov r8, qword ptr [rbp - 0x48]
    r8 = v10984;

    // 0x1423940ae: sub r10, r8
    r10 = v12666;

    // 0x1423940b1: mov rax, qword ptr [rbp - 0x88]
    rax = v8981;

    // 0x1423940c8: mov rcx, qword ptr [rbp - 0x128]
    rcx = v10085;

    // 0x1423940cf: mov rdx, qword ptr [rbp - 0x120]
    rdx = v10111;

    // 0x1423940da: mov r12, qword ptr [rbp - 0x30]
    r12 = v8931;

    // 0x1423940ef: mov rax, r15
    rax = v12435;

    // 0x1423940f2: or rax, r9
    rax = v12618;

    // 0x1423940f5: mov r15, r9
    r15 = v12618;

    // 0x1423940f8: or rax, qword ptr [rbp - 0x18]
    rax = v11976;

    // 0x1423940ff: or rax, rsi
    rax = v12762;

    // 0x142394102: mov rcx, r10
    rcx = v12670;

    // 0x142394109: add rcx, r8
    rcx = v12668;

    // 0x142394111: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v10779;

    // 0x142394118: mov rsi, qword ptr [rbp - 0x50]
    rsi = v10969;

    // 0x14239411c: sub rcx, rsi
    rcx = v12796;

    // 0x142394123: add rcx, rsi
    rcx = v12798;

    // 0x142394144: add rsi, qword ptr [rbp - 0x138]
    rsi = v9741;

    // 0x14239416b: add rdi, rsi
    rdi = v12866;

    // 0x14239416e: imul rdi, qword ptr [rbp - 0xf8]
    rdi = t175;

    // 0x14239417e: mov rcx, qword ptr [rbp - 0x100]
    rcx = v10818;

    // 0x142394185: mov rsi, qword ptr [rbp - 0x40]
    rsi = v11239;

    // 0x142394189: sub rcx, rsi
    rcx = v12891;

    // 0x142394190: add rcx, rsi
    rcx = v12893;

    // 0x1423941a5: mov r9, qword ptr [rbp - 0x78]
    r9 = v8968;

    // 0x1423941a9: imul rsi, r9
    rsi = t176;

    // 0x1423941b1: add rsi, qword ptr [rbp - 0x148]
    rsi = v8985;

    // 0x1423941c0: mov rcx, qword ptr [rbp - 0x110]
    rcx = v10831;

    // 0x1423941c7: mov rsi, qword ptr [rbp - 0x108]
    rsi = v10939;

    // 0x1423941ce: sub rcx, rsi
    rcx = v12957;

    // 0x1423941d5: add rcx, rsi
    rcx = v12959;

    // 0x1423941e0: mov rcx, qword ptr [rbp - 0x118]
    rcx = v10844;

    // 0x1423941e7: mov rsi, qword ptr [rbp - 0x60]
    rsi = v10954;

    // 0x1423941eb: sub rcx, rsi
    rcx = v12992;

    // 0x1423941f2: add rcx, rsi
    rcx = v12994;

    // 0x1423941f5: mov r10, rcx
    r10 = v13008;

    // 0x142394202: mov rcx, r14
    rcx = v12586;

    // 0x142394205: mov rsi, r14
    rsi = v12586;

    // 0x142394238: mov rsi, rdi
    rsi = v13088;

    // 0x14239423e: mov r14, qword ptr [rbp - 0x58]
    r14 = v11043;

    // 0x142394246: add rsi, rcx
    rsi = v13081;

    // 0x142394253: mov r10, qword ptr [rbp - 0x88]
    r10 = v8981;

    // 0x14239425d: sub r9, rsi
    r9 = t177;

    // 0x142394260: add r9, rax
    r9 = t178;

    // 0x142394263: mov rax, qword ptr [rbp - 0x20]
    rax = v11492;

    // 0x142394267: or rax, qword ptr [rbp - 0x28]
    rax = v11348;

    // 0x142394272: imul rdx, rax
    rdx = v13161;

    // 0x142394279: sub r9, rdx
    r9 = t179;

    // 0x142394286: add rdx, r9
    rdx = t180;

    // 0x142394289: mov r9, rdx
    r9 = v13191;

    // 0x142394290: add rsi, r9
    rsi = v13201;

    // 0x142394293: sub rdx, r9
    rdx = v13191;

    // 0x142394296: sub rdi, rsi
    rdi = v13088;

    // 0x142394299: mov r8, qword ptr [rbp - 0x18]
    r8 = v11976;

    // 0x1423942a1: add rsi, rdi
    rsi = v13231;

    // 0x1423942a4: sub rdx, rdi
    rdx = v13213;

    // 0x1423942ac: add rdx, rsi
    rdx = v13235;

    // 0x1423942c4: mov rax, qword ptr [rbp - 0x90]
    rax = v10792;

    // 0x1423942cb: mov rcx, qword ptr [rbp - 0x80]
    rcx = v10740;

    // 0x1423942ea: mov r13, qword ptr [rbp - 0x130]
    r13 = v10469;

    // 0x1423942ff: lea rcx, [rbx + r10]
    rcx = v13307;

    // 0x142394303: mov r9, r14
    r9 = v13100;

    // 0x142394311: sub rdi, r9
    rdi = v13321;

    // 0x142394321: mov rax, qword ptr [rbp - 0x78]
    rax = v13143;

    // 0x142394325: imul r14, rax
    r14 = v13339;

    // 0x142394329: add r14, r9
    r14 = v13349;

    // 0x14239433d: sub rdx, rdi
    rdx = v13375;

    // 0x142394347: sub r11, rdi
    r11 = v13395;

    // 0x14239434a: sub r11, rdx
    r11 = v13403;

    // 0x14239435d: add r14, rdi
    r14 = v13429;

    // 0x142394360: add r14, rdx
    r14 = v13437;

    // 0x142394370: mov r11, qword ptr [rbp - 0x10]
    r11 = v12435;

    // 0x142394378: add rdx, r9
    rdx = v13455;

    // 0x142394390: imul rdx, qword ptr [rbp - 0x28]
    rdx = v13490;

    // 0x1423943ae: add rdi, rdx
    rdi = v13498;

    // 0x1423943c5: add rdx, rdi
    rdx = v13542;

    // 0x1423943d0: mov rsi, qword ptr [rbp - 0x70]
    rsi = v11072;

    // 0x1423943d4: mov rdi, qword ptr [rbp - 0x98]
    rdi = v12045;

    // 0x1423943ef: mov rdi, rsi
    rdi = v13603;

    // 0x142394403: add rsi, rdx
    rsi = v13615;

    // 0x14239441c: sub rbx, rcx
    rbx = v13303;

    // 0x142394429: add rsi, rbx
    rsi = v13660;

    // 0x14239442c: imul rsi, rax
    rsi = v13662;

    // 0x142394444: sub rbx, rax
    rbx = v13674;

    // 0x14239444e: sub rbx, r10
    rbx = v13696;

    // 0x142394462: add rdx, qword ptr [rbp - 0x90]
    rdx = v10792;

    // 0x142394469: add rdx, rcx
    rdx = v13738;

    // 0x14239446f: add rdx, rax
    rdx = v13754;

    // 0x142394472: add rdx, r10
    rdx = v13762;

    // 0x142394475: add rdx, rdi
    rdx = v13770;

    // 0x142394490: pop rbp
    rbp = v8941;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v13469;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v13562;

    // 0x14038d65a: mov rsp, r12
    rsp = v12704;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t181;
    zmm0 = t182;
    zmm0 = t183;
    zmm0 = t184;
    zmm0 = t185;
    zmm0 = t186;

    // 0x14038d691: mov r12, rsp
    r12 = v14620;

    // 0x141232bea: mov rax, r12
    rax = v14629;

    // 0x141232bf5: mov rcx, qword ptr [rax + 0x1a0]
    rcx = v14671;

    // 0x141232bfc: mov r15, qword ptr [rax + 0x1a8]
    r15 = v14686;

    // 0x141232c03: mov rbx, rax
    rbx = v14745;

    // 0x141232c10: mov rdx, rcx
    rdx = v14749;

    // 0x141232c13: mov r9, rcx
    r9 = v14749;

    // 0x141232c1d: mov rcx, rdx
    rcx = v14768;

    // 0x141232c24: mov rsi, rdx
    rsi = v14768;

    // 0x141232c31: mov r8, rsi
    r8 = v14797;

    // 0x141232c3e: mov rdi, r9
    rdi = v14759;

    // 0x141232c41: mov r10, r9
    r10 = v14759;

    // 0x141232c4b: mov rcx, rdi
    rcx = v14819;

    // 0x141232c52: mov rdx, rdi
    rdx = v14819;

    // 0x141232c6a: mov r9, r8
    r9 = v14863;

    // 0x141232c7f: mov rdi, r10
    rdi = v14810;

    // 0x141232c89: mov rcx, rdi
    rcx = v14894;

    // 0x141232c90: mov r8, rdi
    r8 = v14894;

    // 0x141232cc8: mov r8, r10
    r8 = v14810;

    // 0x141232cda: mov rcx, r8
    rcx = v14982;

    // 0x141232ce1: mov r9, r8
    r9 = v14982;

    // 0x141232d15: mov r8, r10
    r8 = v14810;

    // 0x141232d1f: mov rcx, r8
    rcx = v15065;

    // 0x141232d26: mov r9, r8
    r9 = v15065;

    // 0x141232d64: mov r8, r12
    r8 = v14747;

    // 0x141232d67: xor r8, rdi
    r8 = v15148;

    // 0x141232d6e: mov rcx, r8
    rcx = v15159;

    // 0x141232d75: mov rsi, r8
    rsi = v15159;

    // 0x141232d89: mov r10, r12
    r10 = v14747;

    // 0x141232d8c: xor r10, r9
    r10 = v15188;

    // 0x141232d93: mov rcx, r10
    rcx = v15199;

    // 0x141232d9a: mov rdx, r10
    rdx = v15199;

    // 0x141232dcc: mov r8, r12
    r8 = v14747;

    // 0x141232dcf: xor r8, rsi
    r8 = v15266;

    // 0x141232dd6: mov rcx, r8
    rcx = v15277;

    // 0x141232ddd: mov r9, r8
    r9 = v15277;

    // 0x141232e19: mov r8, r12
    r8 = v14747;

    // 0x141232e1c: xor r8, rdi
    r8 = v15360;

    // 0x141232e23: mov rcx, r8
    rcx = v15371;

    // 0x141232e2a: mov r9, r8
    r9 = v15371;

    // 0x141232e5d: mov r8, rcx
    r8 = v15442;

    // 0x141232e72: mov rdi, r12
    rdi = v14747;

    // 0x141232e75: xor rdi, rsi
    rdi = v15462;

    // 0x141232e7c: mov rcx, rdi
    rcx = v15473;

    // 0x141232e83: mov r9, rdi
    r9 = v15473;

    // 0x141232e9f: mov rcx, r9
    rcx = v15513;

    // 0x141232ea2: sub rcx, rax
    rcx = v15531;

    // 0x141232ed6: mov r11, rbx
    r11 = v14753;

    // 0x141232ede: mov rcx, qword ptr [rbx + 0xf0]
    rcx = v12876;

    // 0x141232ef3: mov r9, rcx
    r9 = v15599;

    // 0x141232ef6: mov r10, rcx
    r10 = v15599;

    // 0x141232ef9: xor r9, r8
    r9 = t187;

    // 0x141232efc: imul r9, r8
    r9 = t188;

    // 0x141232f00: mov rcx, r9
    rcx = v15616;

    // 0x141232f03: shr rcx, 0x3c
    rcx = t189;

    // 0x141232f07: mov rdi, r9
    rdi = v15616;

    // 0x141232f0a: shr rdi, 0x20
    rdi = t190;

    // 0x141232f0e: shr rdi, cl
    rdi = t191;

    // 0x141232f11: add rdx, rax
    rdx = v15144;

    // 0x141232f14: xor rdi, r9
    rdi = t192;

    // 0x141232f17: imul rdi, r8
    rdi = t193;

    // 0x141232f25: mov r9, r10
    r9 = v15607;

    // 0x141232f28: xor r9, r8
    r9 = t194;

    // 0x141232f2b: imul r9, r8
    r9 = t195;

    // 0x141232f2f: mov rcx, r9
    rcx = v15675;

    // 0x141232f32: shr rcx, 0x3c
    rcx = t196;

    // 0x141232f36: mov rax, r9
    rax = v15675;

    // 0x141232f39: shr rax, 0x20
    rax = t197;

    // 0x141232f3d: shr rax, cl
    rax = t198;

    // 0x141232f40: xor rax, r9
    rax = t199;

    // 0x141232f43: imul rax, r8
    rax = t200;

    // 0x141232f47: xor rdi, rax
    rdi = t201;

    // 0x141232f54: xor r8, rdi
    r8 = t202;

    // 0x141232f61: mov r9, r10
    r9 = v15607;

    // 0x141232f64: mov r14, r10
    r14 = v15607;

    // 0x141232f67: xor r9, rdi
    r9 = t203;

    // 0x141232f6a: imul r9, rdi
    r9 = t204;

    // 0x141232f6e: mov rcx, r9
    rcx = v15744;

    // 0x141232f71: shr rcx, 0x3c
    rcx = t205;

    // 0x141232f75: mov r10, r9
    r10 = v15744;

    // 0x141232f78: shr r10, 0x20
    r10 = t206;

    // 0x141232f7c: shr r10, cl
    r10 = t207;

    // 0x141232f7f: xor r10, r9
    r10 = t208;

    // 0x141232f82: imul r10, rdi
    r10 = t209;

    // 0x141232f86: xor r10, rax
    r10 = t210;

    // 0x141232f93: xor rdi, r10
    rdi = t211;

    // 0x141232fad: sub r10, rdx
    r10 = v15820;

    // 0x141232fb0: imul r10, rcx
    r10 = v15822;

    // 0x141232fb4: or rdi, r8
    rdi = t212;

    // 0x141232fbc: sete bl
    rbx = t213;

    // 0x141232fc9: mov r8, r14
    r8 = v15735;

    // 0x141232fd1: xor r8, rdi
    r8 = t214;

    // 0x141232fd4: imul r8, rdi
    r8 = t215;

    // 0x141232fd8: mov rcx, r8
    rcx = v15876;

    // 0x141232fdb: shr rcx, 0x3c
    rcx = t216;

    // 0x141232fdf: mov r9, r8
    r9 = v15876;

    // 0x141232fe2: shr r9, 0x20
    r9 = t217;

    // 0x141232fe6: shr r9, cl
    r9 = t218;

    // 0x141232fe9: xor r9, r8
    r9 = t219;

    // 0x141232fec: imul r9, rdi
    r9 = t220;

    // 0x141232ff0: and bl, sil
    rbx = t221;

    // 0x141232ff3: xor r9, rax
    r9 = t222;

    // 0x141233000: xor rcx, r9
    rcx = t223;

    // 0x14123300d: sete dil
    rdi = t224;

    // 0x141233011: movzx ecx, bl
    rcx = t225;

    // 0x141233014: and edi, ecx
    rdi = t226;

    // 0x141233016: mov r13, rdi
    r13 = v15959;

    // 0x141233028: mov r8, r14
    r8 = v15735;

    // 0x14123302b: xor r8, rdi
    r8 = t227;

    // 0x14123302e: imul r8, rdi
    r8 = t228;

    // 0x141233032: mov rcx, r8
    rcx = v15990;

    // 0x141233035: shr rcx, 0x3c
    rcx = t229;

    // 0x141233039: mov r9, r8
    r9 = v15990;

    // 0x14123303c: shr r9, 0x20
    r9 = t230;

    // 0x141233040: shr r9, cl
    r9 = t231;

    // 0x141233043: xor r9, r8
    r9 = t232;

    // 0x141233046: imul r9, rdi
    r9 = t233;

    // 0x14123304a: xor r9, rax
    r9 = t234;

    // 0x141233052: mov r8, r9
    r8 = v16030;

    // 0x141233055: sub r8, rdx
    r8 = v16048;

    // 0x141233058: sub r8, r10
    r8 = t235;

    // 0x14123306c: mov rbx, rax
    rbx = v16066;

    // 0x14123306f: mov r14, rax
    r14 = v16066;

    // 0x141233072: xor rbx, r11
    rbx = v16068;

    // 0x141233079: mov rcx, rbx
    rcx = v16081;

    // 0x141233080: mov rax, rbx
    rax = v16081;

    // 0x141233094: add rdi, r8
    rdi = t236;

    // 0x1412330a8: mov r11, r14
    r11 = v16072;

    // 0x1412330ab: xor r11, r8
    r11 = v16131;

    // 0x1412330b2: mov rcx, r11
    rcx = v16142;

    // 0x1412330b9: mov rbx, r11
    rbx = v16142;

    // 0x1412330e4: mov rbx, r14
    rbx = v16072;

    // 0x1412330e7: mov rbp, r14
    rbp = v16072;

    // 0x1412330ea: xor rbx, r11
    rbx = v16198;

    // 0x1412330f1: mov rcx, rbx
    rcx = v16211;

    // 0x1412330f8: mov r14, rbx
    r14 = v16211;

    // 0x141233119: imul rdi, r13
    rdi = t237;

    // 0x14123312d: mov r11, rbp
    r11 = v16202;

    // 0x141233135: xor r11, r8
    r11 = v16280;

    // 0x14123313c: mov rcx, r11
    rcx = v16302;

    // 0x141233143: mov r14, r11
    r14 = v16302;

    // 0x14123316d: mov r14, rsi
    r14 = v16373;

    // 0x14123317a: mov r8, rbp
    r8 = v16202;

    // 0x14123317d: xor r8, rsi
    r8 = v16377;

    // 0x141233184: mov rcx, r8
    rcx = v16388;

    // 0x14123318b: mov r11, r8
    r11 = v16388;

    // 0x1412331af: mov rax, r11
    rax = v16448;

    // 0x1412331b2: sub rax, rdx
    rax = v16466;

    // 0x1412331b8: sub rax, rdi
    rax = t238;

    // 0x1412331c5: add rsi, rax
    rsi = t239;

    // 0x1412331d6: mov r14, r15
    r14 = v14751;

    // 0x1412331e4: lea r9, [r10 + rdi]
    r9 = t240;

    // 0x1412331e8: lea r8, [r9 + rdx]
    r8 = v16531;

    // 0x1412331ec: add r8, rsi
    r8 = v16533;

    // 0x1412331f9: mov r15, r12
    r15 = v14747;

    // 0x1412331fc: xor r15, r11
    r15 = v16543;

    // 0x141233203: mov rcx, r15
    rcx = v16554;

    // 0x14123320a: mov rax, r15
    rax = v16554;

    // 0x14123321e: sub rbp, r8
    rbp = t241;

    // 0x141233232: mov r11, r12
    r11 = v14747;

    // 0x141233235: xor r11, r8
    r11 = v16604;

    // 0x14123323c: mov rcx, r11
    rcx = v16615;

    // 0x141233243: mov r15, r11
    r15 = v16615;

    // 0x141233261: mov r13, r12
    r13 = v14747;

    // 0x141233264: xor r13, r8
    r13 = v16662;

    // 0x14123326b: mov rcx, r13
    rcx = v16673;

    // 0x141233272: mov r11, r13
    r11 = v16673;

    // 0x1412332af: imul rbp, r11
    rbp = v16585;

    // 0x1412332c4: mov r15, r12
    r15 = v14747;

    // 0x1412332c7: xor r15, r8
    r15 = v16773;

    // 0x1412332ce: mov rcx, r15
    rcx = v16784;

    // 0x1412332d5: mov r13, r15
    r13 = v16784;

    // 0x141233300: mov r14, r8
    r14 = v16855;

    // 0x14123330d: xor r12, r8
    r12 = v16859;

    // 0x141233314: mov rcx, r12
    rcx = v16868;

    // 0x14123331b: mov rbx, r12
    rbx = v16868;

    // 0x141233322: shr rbx, cl
    rbx = v16883;

    // 0x14123333b: sub rbx, rdx
    rbx = v16928;

    // 0x141233341: sub rbx, rdi
    rbx = t242;

    // 0x141233344: sub rbx, rsi
    rbx = v16951;

    // 0x141233347: sub rbx, rbp
    rbx = t243;

    // 0x141233354: add rax, rbx
    rax = t244;

    // 0x141233357: mov rcx, qword ptr [rsp + 0x18]
    rcx = v14753;

    // 0x14123335c: mov rdi, qword ptr [rcx]
    rdi = v14652;

    // 0x141233364: add rdx, rdi
    rdx = v16987;

    // 0x141233367: add rdx, r9
    rdx = t245;

    // 0x14123336a: add rdx, rsi
    rdx = v17008;

    // 0x14123336d: add rdx, rbp
    rdx = t246;

    // 0x14123337a: add rsi, rdx
    rsi = t247;

    // 0x141233381: add rsi, rax
    rsi = v17034;

    // 0x141233397: mov rbx, r9
    rbx = v17065;

    // 0x14123339d: mov rdx, r9
    rdx = v17065;

    // 0x1412333b7: mov r10, rcx
    r10 = v17103;

    // 0x1412333d3: sbb rdi, rdi
    rdi = v17129;

    // 0x1412333f5: mov rdi, rdx
    rdi = v17163;

    // 0x141233407: add rcx, r12
    rcx = v17176;

    // 0x141233414: mov rax, rcx
    rax = v17187;

    // 0x141233427: add rdx, rcx
    rdx = v17187;

    // 0x14123342a: add r10, r14
    r10 = v17125;

    // 0x14123342d: add r10, rdi
    r10 = v17169;

    // 0x141233433: or rbp, r11
    rbp = v17159;

    // 0x141233436: add r10, rbp
    r10 = v17261;

    // 0x141233442: mov rcx, r10
    rcx = v17292;

    // 0x141233449: mov rdx, rcx
    rdx = v17301;

    // 0x14123344f: mov rsi, rcx
    rsi = v17301;

    // 0x141233458: mov rdi, r9
    rdi = v17065;

    // 0x14123345b: sub rdi, rcx
    rdi = v17334;

    // 0x141233461: mov r12, rdi
    r12 = v17344;

    // 0x141233467: mov rax, r10
    rax = v17292;

    // 0x141233498: add r12, rcx
    r12 = v17301;

    // 0x1412334a4: add r12, rdi
    r12 = v17476;

    // 0x1412334ae: mov rcx, r12
    rcx = v17483;

    // 0x1412334b4: mov rbp, rcx
    rbp = v17500;

    // 0x1412334cb: or r10, rbp
    r10 = v17509;

    // 0x1412334ce: mov rax, r10
    rax = v17548;

    // 0x1412334d1: add r10, r9
    r10 = v17065;

    // 0x1412334ea: mov rdx, r10
    rdx = v17557;

    // 0x141233501: add rcx, rbp
    rcx = v17604;

    // 0x141233504: sub r10, rcx
    r10 = v17557;

    // 0x141233539: or rdi, r10
    rdi = v17684;

    // 0x14123353c: mov r8, qword ptr [rsp + 8]
    r8 = v16899;

    // 0x141233541: or r8, qword ptr [rsp + 0x28]
    r8 = v16747;

    // 0x141233546: mov rsi, qword ptr [rsp + 0x30]
    rsi = v14751;

    // 0x141233554: mov rcx, qword ptr [rsp + 0x60]
    rcx = v15932;

    // 0x141233559: or rcx, qword ptr [rsp + 0x70]
    rcx = t248;

    // 0x14123355e: setne cl
    rcx = t249;

    // 0x141233561: or cl, dl
    rcx = t249;

    // 0x141233563: and cl, al
    rcx = t250;

    // 0x141233565: movzx eax, cl
    rax = t251;

    // 0x141233568: or rax, r8
    rax = t252;

    // 0x14123356b: mov rdx, r8
    rdx = v17755;

    // 0x141233573: mov rbp, qword ptr [rsp + 0x48]
    rbp = v16419;

    // 0x141233578: or rax, rbp
    rax = v17806;

    // 0x14123357b: mov rcx, qword ptr [rsp + 0x10]
    rcx = v15735;

    // 0x141233580: sub rcx, rdi
    rcx = v17835;

    // 0x141233583: imul rcx, rax
    rcx = t253;

    // 0x141233587: add rcx, rdi
    rcx = v17845;

    // 0x14123358f: mov r14, qword ptr [rsp + 0x18]
    r14 = v14753;

    // 0x141233594: mov rax, qword ptr [r14 + 0x120]
    rax = v12938;

    // 0x14123359b: mov rcx, qword ptr [rsp + 0x50]
    rcx = v16202;

    // 0x1412335a0: sub rcx, rax
    rcx = t254;

    // 0x1412335a3: imul rdx, rcx
    rdx = v17874;

    // 0x1412335a7: mov r9, rcx
    r9 = v17874;

    // 0x1412335aa: add rdx, rax
    rdx = t255;

    // 0x1412335ba: mov r10, rsi
    r10 = v17762;

    // 0x1412335bd: add rax, r8
    rax = t256;

    // 0x1412335ca: sub rcx, rax
    rcx = t257;

    // 0x1412335cd: mov r11, qword ptr [rsp + 0x20]
    r11 = v15126;

    // 0x1412335d2: mov rdi, r11
    rdi = v17925;

    // 0x1412335d9: add r8, rdi
    r8 = v17898;

    // 0x1412335dc: sub r9, r8
    r9 = t258;

    // 0x1412335e9: add rsi, r9
    rsi = t259;

    // 0x1412335fc: mov rbx, qword ptr [rsp + 0x88]
    rbx = v15442;

    // 0x141233608: sub r9, rsi
    r9 = v17968;

    // 0x141233618: mov r12, qword ptr [rsp + 0x58]
    r12 = v15959;

    // 0x14123361d: mov r9, r12
    r9 = v18000;

    // 0x141233620: mov r15, qword ptr [rsp + 0x80]
    r15 = v15802;

    // 0x141233628: or r9, r15
    r9 = t260;

    // 0x14123362b: imul r8, r9
    r8 = t261;

    // 0x14123362f: sub rcx, rsi
    rcx = v17917;

    // 0x141233632: sub rcx, rdi
    rcx = v18017;

    // 0x141233635: add rdi, rax
    rdi = v17907;

    // 0x141233638: add rdi, rsi
    rdi = v18033;

    // 0x14123363b: sub rcx, r8
    rcx = t262;

    // 0x14123363e: add rdi, r8
    rdi = t263;

    // 0x14123364b: add rsi, rdi
    rsi = t264;

    // 0x141233652: add rsi, rcx
    rsi = v18067;

    // 0x141233660: mov rax, qword ptr [rsp + 0x38]
    rax = v16987;

    // 0x141233675: mov r9, r11
    r9 = v17925;

    // 0x14123367c: mov r8, qword ptr [rsp + 0xa8]
    r8 = v14810;

    // 0x141233687: sub r8, r9
    r8 = v18128;

    // 0x14123368a: mov r10, r8
    r10 = v18136;

    // 0x14123369e: add r8, r9
    r8 = v18122;

    // 0x1412336a7: sub r9, r8
    r9 = v18168;

    // 0x1412336aa: imul r9, r15
    r9 = v18170;

    // 0x1412336ae: mov r10, qword ptr [rsp + 0x78]
    r10 = v16030;

    // 0x1412336b3: sub r10, r8
    r10 = v18182;

    // 0x1412336b6: sub r10, r9
    r10 = t265;

    // 0x1412336b9: mov r13, r10
    r13 = v18192;

    // 0x1412336c6: add r10, r13
    r10 = t266;

    // 0x1412336c9: sub rdi, r8
    rdi = v18112;

    // 0x1412336cf: add r8, rcx
    r8 = v18102;

    // 0x1412336d5: imul r10, r12
    r10 = t267;

    // 0x1412336d9: sub rdi, r10
    rdi = t268;

    // 0x1412336dc: add r8, r10
    r8 = t269;

    // 0x1412336e9: add r9, r8
    r9 = t270;

    // 0x1412336f0: add r9, rdi
    r9 = v18266;

    // 0x1412336f3: mov rdi, qword ptr [rsp + 0x90]
    rdi = v15513;

    // 0x14123370b: mov r10, rdi
    r10 = v18288;

    // 0x141233710: mov r8, qword ptr [rsp + 0x98]
    r8 = v15420;

    // 0x141233720: mov r11, qword ptr [rsp + 0x40]
    r11 = v17046;

    // 0x141233728: mov r8, qword ptr [rsp + 0x10]
    r8 = v17849;

    // 0x14123374d: or rdi, rbp
    rdi = v18383;

    // 0x141233750: imul rdi, rcx
    rdi = v18298;

    // 0x14123376b: mov rdx, qword ptr [rsp + 0xb0]
    rdx = v14863;

    // 0x141233773: mov rsi, qword ptr [rsp + 0x68]
    rsi = v16448;

    // 0x14123378b: mov rsi, rdx
    rsi = v18447;

    // 0x14123379f: add rdx, rcx
    rdx = v18459;

    // 0x1412337b3: mov r9, qword ptr [rsp + 0x20]
    r9 = v15126;

    // 0x1412337c6: add rcx, rdx
    rcx = v18498;

    // 0x1412337cd: sub rdx, rcx
    rdx = v18494;

    // 0x1412337da: add rsi, rdx
    rsi = v18520;

    // 0x1412337dd: imul rsi, r15
    rsi = v18522;

    // 0x1412337f1: imul rdi, r12
    rdi = t271;

    // 0x141233803: sub rdx, rdi
    rdx = t272;

    // 0x141233806: add r8, rdx
    r8 = t273;

    // 0x14123380d: sub rdx, r8
    rdx = v18562;

    // 0x14123381a: add r10, rdx
    r10 = t274;

    // 0x14123381d: imul r10, qword ptr [rsp + 8]
    r10 = v18592;

    // 0x141233823: add r9, qword ptr [rsp]
    r9 = v18087;

    // 0x141233827: add r9, rcx
    r9 = v18604;

    // 0x14123382d: add r9, rdi
    r9 = t275;

    // 0x141233830: add r9, r8
    r9 = v18628;

    // 0x141233833: add r9, r10
    r9 = t276;

    // 0x141233840: add rax, r9
    rax = t277;

    // 0x141233843: add rax, r11
    rax = t278;

    // 0x141233846: mov r12, r14
    r12 = v17868;

    // 0x141233850: pop rbp
    rbp = v13812;

    // 0x14045e998: mov rsp, r12
    rsp = v18670;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12649;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8291;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = 0x0;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = 0x0;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7831;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v18337;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = 0x0;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v17888;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = 0x0;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = 0x0;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8207;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14045e9a8: ret
    rsp = 0x7fff001ff130;

    // 0x140445980: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x59;
    *(uint64_t*)0x7fff001fee38 = 0x140445985;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t279;
    *(uint8_t*)0x7fff001fee4e = t280;
    *(uint8_t*)0x7fff001fee4d = t281;
    *(uint8_t*)0x7fff001fee4c = t282;
    *(uint8_t*)0x7fff001fee4b = t283;
    *(uint8_t*)0x7fff001fee4a = t284;
    *(uint8_t*)0x7fff001fee49 = t285;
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
    *(uint8_t*)0x7fff001fee77 = t286;
    *(uint8_t*)0x7fff001fee76 = t287;
    *(uint8_t*)0x7fff001fee75 = t288;
    *(uint8_t*)0x7fff001fee74 = t289;
    *(uint8_t*)0x7fff001fee73 = t290;
    *(uint8_t*)0x7fff001fee72 = t291;
    *(uint8_t*)0x7fff001fee71 = t292;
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
    *(uint8_t*)0x7fff001fee97 = t293;
    *(uint8_t*)0x7fff001fee96 = t294;
    *(uint8_t*)0x7fff001fee95 = t295;
    *(uint8_t*)0x7fff001fee94 = t296;
    *(uint8_t*)0x7fff001fee93 = t297;
    *(uint8_t*)0x7fff001fee92 = t298;
    *(uint8_t*)0x7fff001fee91 = t299;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t300;
    *(uint8_t*)0x7fff001feece = t301;
    *(uint8_t*)0x7fff001feecd = t302;
    *(uint8_t*)0x7fff001feecc = t303;
    *(uint8_t*)0x7fff001feecb = t304;
    *(uint8_t*)0x7fff001feeca = t305;
    *(uint8_t*)0x7fff001feec9 = t306;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t307;
    *(uint8_t*)0x7fff001fee26 = t308;
    *(uint8_t*)0x7fff001fee25 = t309;
    *(uint8_t*)0x7fff001fee24 = t310;
    *(uint8_t*)0x7fff001fee23 = t311;
    *(uint8_t*)0x7fff001fee22 = t312;
    *(uint8_t*)0x7fff001fee21 = t313;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t314;
    *(uint8_t*)0x7fff001fef2e = t315;
    *(uint8_t*)0x7fff001fef2d = t316;
    *(uint8_t*)0x7fff001fef2c = t317;
    *(uint8_t*)0x7fff001fef2b = t318;
    *(uint8_t*)0x7fff001fef2a = t319;
    *(uint8_t*)0x7fff001fef29 = t320;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t321;
    *(uint8_t*)0x7fff001fef3e = t322;
    *(uint8_t*)0x7fff001fef3d = t323;
    *(uint8_t*)0x7fff001fef3c = t324;
    *(uint8_t*)0x7fff001fef3b = t325;
    *(uint8_t*)0x7fff001fef3a = t326;
    *(uint8_t*)0x7fff001fef39 = t327;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t328;
    *(uint8_t*)0x7fff001fef46 = t329;
    *(uint8_t*)0x7fff001fef45 = t330;
    *(uint8_t*)0x7fff001fef44 = t331;
    *(uint8_t*)0x7fff001fef43 = t332;
    *(uint8_t*)0x7fff001fef42 = t333;
    *(uint8_t*)0x7fff001fef41 = t334;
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
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t335;
    *(uint8_t*)0x7fff001fef66 = t336;
    *(uint8_t*)0x7fff001fef65 = t337;
    *(uint8_t*)0x7fff001fef64 = t338;
    *(uint8_t*)0x7fff001fef63 = t339;
    *(uint8_t*)0x7fff001fef62 = t340;
    *(uint8_t*)0x7fff001fef61 = t341;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t342;
    *(uint8_t*)0x7fff001fef96 = t343;
    *(uint8_t*)0x7fff001fef95 = t344;
    *(uint8_t*)0x7fff001fef94 = t345;
    *(uint8_t*)0x7fff001fef93 = t346;
    *(uint8_t*)0x7fff001fef92 = t347;
    *(uint8_t*)0x7fff001fef91 = t348;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t349;
    *(uint8_t*)0x7fff001fef9e = t350;
    *(uint8_t*)0x7fff001fef9d = t351;
    *(uint8_t*)0x7fff001fef9c = t352;
    *(uint8_t*)0x7fff001fef9b = t353;
    *(uint8_t*)0x7fff001fef9a = t354;
    *(uint8_t*)0x7fff001fef99 = t355;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t356;
    *(uint8_t*)0x7fff001fefb6 = t357;
    *(uint8_t*)0x7fff001fefb5 = t358;
    *(uint8_t*)0x7fff001fefb4 = t359;
    *(uint8_t*)0x7fff001fefb3 = t360;
    *(uint8_t*)0x7fff001fefb2 = t361;
    *(uint8_t*)0x7fff001fefb1 = t362;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14044598f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142ba495a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142ba496b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141aab643: push rbp
    *(uint8_t*)0x7fff001fee37 = t335;
    *(uint8_t*)0x7fff001fee36 = t336;
    *(uint8_t*)0x7fff001fee35 = t337;
    *(uint8_t*)0x7fff001fee34 = t338;
    *(uint8_t*)0x7fff001fee33 = t339;
    *(uint8_t*)0x7fff001fee32 = t340;
    *(uint8_t*)0x7fff001fee31 = t341;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141aab656: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x141aab681: cmp r15, rax
    *(bytes<0>*)<sym> = 0xda09f6e5be1d699f;

    // 0x141aab684: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x141aab694: cmp r15, rax
    *(bytes<0>*)<sym> = 0xda09f6e5be1d69a0;

    // 0x141aab697: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2807;

    // 0x141aab6a2: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2860;

    // 0x141aab741: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v2915;

    // 0x141aab777: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3038;

    // 0x141aab7b2: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = t363;
    *(uint8_t*)0x7fff001fecde = t364;
    *(uint8_t*)0x7fff001fecdd = t365;
    *(uint8_t*)0x7fff001fecdc = t366;
    *(uint8_t*)0x7fff001fecdb = t367;
    *(uint8_t*)0x7fff001fecda = t368;
    *(uint8_t*)0x7fff001fecd9 = t369;
    *(uint64_t*)0x7fff001fecd8 = v2805;

    // 0x141aab7be: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v3199;

    // 0x141aab7ea: mov qword ptr [rbp - 0x100], r12
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x141aab7f5: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3268;

    // 0x141aab801: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t370;
    *(uint8_t*)0x7fff001fed9e = t371;
    *(uint8_t*)0x7fff001fed9d = t372;
    *(uint8_t*)0x7fff001fed9c = t373;
    *(uint8_t*)0x7fff001fed9b = t374;
    *(uint8_t*)0x7fff001fed9a = t375;
    *(uint8_t*)0x7fff001fed99 = t376;
    *(uint64_t*)0x7fff001fed98 = v3281;

    // 0x141aab80d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t377;
    *(uint8_t*)0x7fff001fedc6 = t378;
    *(uint8_t*)0x7fff001fedc5 = t379;
    *(uint8_t*)0x7fff001fedc4 = t380;
    *(uint8_t*)0x7fff001fedc3 = t381;
    *(uint8_t*)0x7fff001fedc2 = t382;
    *(uint8_t*)0x7fff001fedc1 = t383;
    *(uint64_t*)0x7fff001fedc0 = v3294;

    // 0x141aab81e: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t384;
    *(uint8_t*)0x7fff001fedbe = t385;
    *(uint8_t*)0x7fff001fedbd = t386;
    *(uint8_t*)0x7fff001fedbc = t387;
    *(uint8_t*)0x7fff001fedbb = t388;
    *(uint8_t*)0x7fff001fedba = t389;
    *(uint8_t*)0x7fff001fedb9 = t390;
    *(uint64_t*)0x7fff001fedb8 = v3309;

    // 0x141aab82a: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3322;

    // 0x141aab836: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3335;

    // 0x141aab845: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t391;
    *(uint8_t*)0x7fff001fecfe = t392;
    *(uint8_t*)0x7fff001fecfd = t393;
    *(uint8_t*)0x7fff001fecfc = t394;
    *(uint8_t*)0x7fff001fecfb = t395;
    *(uint8_t*)0x7fff001fecfa = t396;
    *(uint8_t*)0x7fff001fecf9 = t397;
    *(uint64_t*)0x7fff001fecf8 = v3348;

    // 0x141aab854: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t398;
    *(uint8_t*)0x7fff001fee0e = t399;
    *(uint8_t*)0x7fff001fee0d = t400;
    *(uint8_t*)0x7fff001fee0c = t401;
    *(uint8_t*)0x7fff001fee0b = t402;
    *(uint8_t*)0x7fff001fee0a = t403;
    *(uint8_t*)0x7fff001fee09 = t404;
    *(uint64_t*)0x7fff001fee08 = v3361;

    // 0x141aab860: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t405;
    *(uint8_t*)0x7fff001fecd6 = t406;
    *(uint8_t*)0x7fff001fecd5 = t407;
    *(uint8_t*)0x7fff001fecd4 = t408;
    *(uint8_t*)0x7fff001fecd3 = t409;
    *(uint8_t*)0x7fff001fecd2 = t410;
    *(uint8_t*)0x7fff001fecd1 = t411;
    *(uint64_t*)0x7fff001fecd0 = v3374;

    // 0x141aab875: mov dword ptr [rcx + rdi], r12d
    *(uint8_t*)0x77 = 0x0;
    *(uint8_t*)0x76 = 0x0;
    *(uint8_t*)0x75 = 0x0;
    *(uint8_t*)0x74 = 0x0;
    *(uint32_t*)0x74 = 0x0;

    // 0x141aab890: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v3418;

    // 0x141aab8ab: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3440;

    // 0x141aab8fb: cmp r10, rdi
    *(bytes<0>*)<sym> = t412;

    // 0x141aab8fe: adc ecx, 0
    *(bytes<0>*)<sym> = t413;

    // 0x141aab92a: cmp rsi, r8
    *(bytes<0>*)<sym> = t414;

    // 0x141aab92d: adc eax, 0
    *(bytes<0>*)<sym> = t415;

    // 0x141aab9db: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v3821;

    // 0x141aab9ec: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v3512;

    // 0x141aaba25: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3912;

    // 0x141aaba73: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v4013;

    // 0x141aabae7: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v4151;

    // 0x141aabb30: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v4235;

    // 0x141aabb80: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v4328;

    // 0x141aabb8f: mov dword ptr [rbp - 0xa8], edx
    *(uint32_t*)0x7fff001fed88 = 0x1;

    // 0x141aabb9f: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4366;

    // 0x141aabc67: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t416;
    *(uint8_t*)0x7fff001fedd6 = t417;
    *(uint8_t*)0x7fff001fedd5 = t418;
    *(uint8_t*)0x7fff001fedd4 = t419;
    *(uint8_t*)0x7fff001fedd3 = t420;
    *(uint8_t*)0x7fff001fedd2 = t421;
    *(uint8_t*)0x7fff001fedd1 = t422;
    *(uint64_t*)0x7fff001fedd0 = v4526;

    // 0x141aabc7f: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4617;

    // 0x141aabcc8: cmp r13, rcx
    *(bytes<0>*)<sym> = t423;

    // 0x141aabcf3: and eax, esi
    *(bytes<0>*)<sym> = t424;

    // 0x141aabcf5: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t425;
    *(uint8_t*)0x7fff001fedfe = t426;
    *(uint8_t*)0x7fff001fedfd = t427;
    *(uint8_t*)0x7fff001fedfc = t428;
    *(uint8_t*)0x7fff001fedfb = t429;
    *(uint8_t*)0x7fff001fedfa = t430;
    *(uint8_t*)0x7fff001fedf9 = t431;
    *(uint64_t*)0x7fff001fedf8 = v4771;

    // 0x141aabd4c: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v4802;

    // 0x141aabd75: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v4849;

    // 0x141aabdcb: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141aabdd8: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5046;

    // 0x141aabddc: or ecx, eax
    *(bytes<0>*)<sym> = t432;

    // 0x141aabe10: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v5136;

    // 0x141aabe18: mov r8d, eax
    *(bytes<0>*)<sym> = t433;

    // 0x141aabe1b: and r8d, 0x82434a9a
    *(bytes<0>*)<sym> = t434;

    // 0x141aabe54: and r14d, 0x5cfa7ff8
    *(bytes<0>*)<sym> = t435;

    // 0x141aabe64: cmp r10, rbx
    *(bytes<0>*)<sym> = t436;

    // 0x141aabe6b: or r13d, r14d
    *(bytes<0>*)<sym> = t437;

    // 0x141aabe6e: cmp r15d, 0x4121a54d
    *(bytes<0>*)<sym> = t438;

    // 0x141aabe75: mov edi, r9d
    *(bytes<0>*)<sym> = t439;

    // 0x141aabe78: adc edi, 0
    *(bytes<0>*)<sym> = t440;

    // 0x141aabe7b: sub edi, r13d
    *(bytes<0>*)<sym> = t441;

    // 0x141aabe7e: add edi, 0x6e7d3ffc
    *(bytes<0>*)<sym> = t442;

    // 0x141aabeab: and r9d, 0x2e7d3ffc
    *(bytes<0>*)<sym> = t443;

    // 0x141aabeba: cmp rsi, r10
    *(bytes<0>*)<sym> = t444;

    // 0x141aabec0: or ebx, r9d
    *(bytes<0>*)<sym> = t445;

    // 0x141aabec3: cmp rdi, 0x4121a54d
    *(bytes<0>*)<sym> = t446;

    // 0x141aabeca: adc eax, 0
    *(bytes<0>*)<sym> = t447;

    // 0x141aabecd: sub eax, ebx
    *(bytes<0>*)<sym> = t448;

    // 0x141aabecf: add eax, 0x373e9ffe
    *(bytes<0>*)<sym> = t449;

    // 0x141aabfc2: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v5696;

    // 0x141aac025: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t450;
    *(uint8_t*)0x7fff001fed3e = t451;
    *(uint8_t*)0x7fff001fed3d = t452;
    *(uint8_t*)0x7fff001fed3c = t453;
    *(uint8_t*)0x7fff001fed3b = t454;
    *(uint8_t*)0x7fff001fed3a = t455;
    *(uint8_t*)0x7fff001fed39 = t456;
    *(uint64_t*)0x7fff001fed38 = v5326;

    // 0x141aac032: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t457;
    *(uint8_t*)0x7fff001fedbe = t458;
    *(uint8_t*)0x7fff001fedbd = t459;
    *(uint8_t*)0x7fff001fedbc = t460;
    *(uint8_t*)0x7fff001fedbb = t461;
    *(uint8_t*)0x7fff001fedba = t462;
    *(uint8_t*)0x7fff001fedb9 = t463;
    *(uint64_t*)0x7fff001fedb8 = v5841;

    // 0x141aac043: mov qword ptr [rbp - 0xd8], r11
    *(uint64_t*)0x7fff001fed58 = v5874;

    // 0x141aac06c: mov dword ptr [rbp - 0xa4], eax
    *(uint32_t*)0x7fff001fed8c = 0x1;

    // 0x141aac0a5: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001feccf = t464;
    *(uint8_t*)0x7fff001fecce = t465;
    *(uint8_t*)0x7fff001feccd = t466;
    *(uint8_t*)0x7fff001feccc = t467;
    *(uint8_t*)0x7fff001feccb = t468;
    *(uint8_t*)0x7fff001fecca = t469;
    *(uint8_t*)0x7fff001fecc9 = t470;
    *(uint64_t*)0x7fff001fecc8 = v5866;

    // 0x141aac0c5: mov dword ptr [rbp - 0xa0], eax
    *(uint32_t*)0x7fff001fed90 = 0x1;

    // 0x141aac112: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3032114f457c95c2;

    // 0x141aac118: mov dword ptr [rbp - 0x9c], eax
    *(uint32_t*)0x7fff001fed94 = 0x1;

    // 0x141aac14b: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v6181;

    // 0x141aac15a: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v6210;

    // 0x141aac177: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v6242;

    // 0x141aac1c5: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v6257;

    // 0x141aac1e7: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t471;
    *(uint8_t*)0x7fff001fedd6 = t472;
    *(uint8_t*)0x7fff001fedd5 = t473;
    *(uint8_t*)0x7fff001fedd4 = t474;
    *(uint8_t*)0x7fff001fedd3 = t475;
    *(uint8_t*)0x7fff001fedd2 = t476;
    *(uint8_t*)0x7fff001fedd1 = t477;
    *(uint64_t*)0x7fff001fedd0 = v6371;

    // 0x141aac1f4: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6398;

    // 0x141aac2a2: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v6602;

    // 0x141aac2c0: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v6640;

    // 0x141aac2ce: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6660;

    // 0x141aac312: mov qword ptr [rcx + rbx], r12
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x40;
    *(uint8_t*)0x7fff001fecca = 0x1b;
    *(uint8_t*)0x7fff001fecc9 = 0xd2;
    *(uint64_t*)0x7fff001fecc8 = v6735;

    // 0x141aac330: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v6775;

    // 0x141aac422: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v7093;

    // 0x141aac498: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t478;
    *(uint8_t*)0x7fff001fed9e = t479;
    *(uint8_t*)0x7fff001fed9d = t480;
    *(uint8_t*)0x7fff001fed9c = t481;
    *(uint8_t*)0x7fff001fed9b = t482;
    *(uint8_t*)0x7fff001fed9a = t483;
    *(uint8_t*)0x7fff001fed99 = t484;
    *(uint64_t*)0x7fff001fed98 = v7267;

    // 0x141aac4cc: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v7135;

    // 0x141aac540: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t485;
    *(uint8_t*)0x7fff001fedc6 = t486;
    *(uint8_t*)0x7fff001fedc5 = t487;
    *(uint8_t*)0x7fff001fedc4 = t488;
    *(uint8_t*)0x7fff001fedc3 = t489;
    *(uint8_t*)0x7fff001fedc2 = t490;
    *(uint8_t*)0x7fff001fedc1 = t491;
    *(uint64_t*)0x7fff001fedc0 = v7487;

    // 0x141aac57a: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v7091;

    // 0x141aac581: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v7571;

    // 0x141aac5b7: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7632;

    // 0x141aac7c7: mov qword ptr [rdx], r14
    *(uint64_t*)0x7fff001fee40 = v8265;

    // 0x141aac7d1: mov qword ptr [rdx + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t492;
    *(uint8_t*)0x7fff001fee4e = t493;
    *(uint8_t*)0x7fff001fee4d = t494;
    *(uint8_t*)0x7fff001fee4c = t495;
    *(uint8_t*)0x7fff001fee4b = t496;
    *(uint8_t*)0x7fff001fee4a = t497;
    *(uint8_t*)0x7fff001fee49 = t498;
    *(uint64_t*)0x7fff001fee48 = v8278;

    // 0x141aac7d9: mov qword ptr [rdx + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t499;
    *(uint8_t*)0x7fff001fee76 = t500;
    *(uint8_t*)0x7fff001fee75 = t501;
    *(uint8_t*)0x7fff001fee74 = t502;
    *(uint8_t*)0x7fff001fee73 = t503;
    *(uint8_t*)0x7fff001fee72 = t504;
    *(uint8_t*)0x7fff001fee71 = t505;
    *(uint64_t*)0x7fff001fee70 = v8291;

    // 0x141aac7e1: mov qword ptr [rdx + 0xa8], rcx
    *(uint64_t*)0x7fff001feee8 = v8304;

    // 0x141aac7e8: mov qword ptr [rdx + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t506;
    *(uint8_t*)0x7fff001fef2e = t507;
    *(uint8_t*)0x7fff001fef2d = t508;
    *(uint8_t*)0x7fff001fef2c = t509;
    *(uint8_t*)0x7fff001fef2b = t510;
    *(uint8_t*)0x7fff001fef2a = t511;
    *(uint8_t*)0x7fff001fef29 = t512;
    *(uint64_t*)0x7fff001fef28 = v7831;

    // 0x141aac7ef: mov qword ptr [rdx + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t513;
    *(uint8_t*)0x7fff001fef36 = t514;
    *(uint8_t*)0x7fff001fef35 = t515;
    *(uint8_t*)0x7fff001fef34 = t516;
    *(uint8_t*)0x7fff001fef33 = t517;
    *(uint8_t*)0x7fff001fef32 = t518;
    *(uint8_t*)0x7fff001fef31 = t519;
    *(uint64_t*)0x7fff001fef30 = v8089;

    // 0x141aac7f6: mov qword ptr [rdx + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t520;
    *(uint8_t*)0x7fff001fef66 = t521;
    *(uint8_t*)0x7fff001fef65 = t522;
    *(uint8_t*)0x7fff001fef64 = t523;
    *(uint8_t*)0x7fff001fef63 = t524;
    *(uint8_t*)0x7fff001fef62 = t525;
    *(uint8_t*)0x7fff001fef61 = t526;
    *(uint64_t*)0x7fff001fef60 = v8113;

    // 0x141aac7fd: mov qword ptr [rdx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t527;
    *(uint8_t*)0x7fff001fefb6 = t528;
    *(uint8_t*)0x7fff001fefb5 = t529;
    *(uint8_t*)0x7fff001fefb4 = t530;
    *(uint8_t*)0x7fff001fefb3 = t531;
    *(uint8_t*)0x7fff001fefb2 = t532;
    *(uint8_t*)0x7fff001fefb1 = t533;
    *(uint64_t*)0x7fff001fefb0 = v8207;

    // 0x141aac853: mov qword ptr [r11 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v8419;

    // 0x141aac897: mov qword ptr [r11 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v8474;

    // 0x141aac8db: mov qword ptr [r11 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8529;

    // 0x141aac97d: mov qword ptr [r11 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v8710;

    // 0x1423934f4: push rbp
    *(uint8_t*)0x7fff001fee37 = t534;
    *(uint8_t*)0x7fff001fee36 = t535;
    *(uint8_t*)0x7fff001fee35 = t536;
    *(uint8_t*)0x7fff001fee34 = t537;
    *(uint8_t*)0x7fff001fee33 = t538;
    *(uint8_t*)0x7fff001fee32 = t539;
    *(uint8_t*)0x7fff001fee31 = t540;
    *(uint64_t*)0x7fff001fee30 = v8941;

    // 0x142393507: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t541;
    *(uint8_t*)0x7fff001fedbe = t542;
    *(uint8_t*)0x7fff001fedbd = t543;
    *(uint8_t*)0x7fff001fedbc = t544;
    *(uint8_t*)0x7fff001fedbb = t545;
    *(uint8_t*)0x7fff001fedba = t546;
    *(uint8_t*)0x7fff001fedb9 = t547;
    *(uint64_t*)0x7fff001fedb8 = v8968;

    // 0x142393526: lea r10d, [rdi + rdx]
    *(bytes<0>*)<sym> = t548;

    // 0x14239352f: and r10d, ecx
    *(bytes<0>*)<sym> = t549;

    // 0x142393538: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t550;
    *(uint8_t*)0x7fff001fecee = t551;
    *(uint8_t*)0x7fff001feced = t552;
    *(uint8_t*)0x7fff001fecec = t553;
    *(uint8_t*)0x7fff001feceb = t554;
    *(uint8_t*)0x7fff001fecea = t555;
    *(uint8_t*)0x7fff001fece9 = t556;
    *(uint64_t*)0x7fff001fece8 = v8985;

    // 0x142393545: cmp r10d, edx
    *(bytes<0>*)<sym> = t557;

    // 0x14239354b: add esi, eax
    *(bytes<0>*)<sym> = t558;

    // 0x14239354d: lea edx, [rsi + rcx]
    *(bytes<0>*)<sym> = t559;

    // 0x142393561: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t560;

    // 0x14239356c: not edx
    *(bytes<0>*)<sym> = t561;

    // 0x14239356e: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = t562;

    // 0x14239357e: movzx eax, dl
    *(bytes<0>*)<sym> = t563;
    *(bytes<0>*)<sym> = t564;

    // 0x142393595: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t565;
    *(uint8_t*)0x7fff001fee1e = t566;
    *(uint8_t*)0x7fff001fee1d = t567;
    *(uint8_t*)0x7fff001fee1c = t568;
    *(uint8_t*)0x7fff001fee1b = t569;
    *(uint8_t*)0x7fff001fee1a = t570;
    *(uint8_t*)0x7fff001fee19 = t571;
    *(uint64_t*)0x7fff001fee18 = v9150;

    // 0x1423935a3: cmp r8, rax
    *(bytes<0>*)<sym> = 0xdc18e6beb124671f;

    // 0x1423935a6: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1423935b4: cmp r8, rax
    *(bytes<0>*)<sym> = 0xdc18e6beb1246720;

    // 0x1423935c9: cmp r8, rax
    *(bytes<0>*)<sym> = 0x2c5ffd5fdf115bfe;

    // 0x1423935d0: mov dword ptr [rbp - 0x20], esi
    *(uint32_t*)0x7fff001fee10 = 0x1;

    // 0x1423935dd: cmp r8, rax
    *(bytes<0>*)<sym> = 0x2c5ffd5fdf115bfd;

    // 0x1423935e0: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0xad;
    *(uint8_t*)0x7fff001fedae = 0xd9;
    *(uint8_t*)0x7fff001fedad = 0xe3;
    *(uint8_t*)0x7fff001fedac = 0xf2;
    *(uint8_t*)0x7fff001fedab = 0x80;
    *(uint8_t*)0x7fff001fedaa = 0xba;
    *(uint8_t*)0x7fff001feda9 = 0x3a;
    *(uint64_t*)0x7fff001feda8 = v8981;

    // 0x1423935ea: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x142393610: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v9271;

    // 0x142393622: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v9302;

    // 0x14239362e: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x73;
    *(uint8_t*)0x7fff001fecf6 = 0x3;
    *(uint8_t*)0x7fff001fecf5 = 0x73;
    *(uint8_t*)0x7fff001fecf4 = 0x48;
    *(uint8_t*)0x7fff001fecf3 = 0x1e;
    *(uint8_t*)0x7fff001fecf2 = 0x9c;
    *(uint8_t*)0x7fff001fecf1 = 0x10;
    *(uint64_t*)0x7fff001fecf0 = v9317;

    // 0x142393661: cmp r8d, edx
    *(bytes<0>*)<sym> = 0xf8;

    // 0x14239367c: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142393696: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v9460;

    // 0x1423936a4: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v9488;

    // 0x1423936b3: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x100;

    // 0x1423936c6: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423936ea: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v9608;

    // 0x1423936f8: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x108;

    // 0x14239370c: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14239372a: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v9722;

    // 0x14239373c: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v8931;

    // 0x142393743: cmp edi, esi
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x142393757: test r13d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x1fffc;

    // 0x142393791: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v9857;

    // 0x142393795: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xf0;
    *(uint64_t*)0x7fff001fecf8 = v9741;

    // 0x1423937a5: cmp esi, edx
    *(bytes<0>*)<sym> = 0x118;

    // 0x1423937bb: cmp r13d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423937e7: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v9986;

    // 0x1423937f5: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x120;

    // 0x142393806: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142393818: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xf1;
    *(uint64_t*)0x7fff001fed08 = v10085;

    // 0x142393826: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v10111;

    // 0x142393958: cmp r12, rax
    *(bytes<0>*)<sym> = 0x243d4234263ff856;

    // 0x142393969: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v10469;

    // 0x142393a59: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0xdd;
    *(uint8_t*)0x7fff001fedb6 = 0x25;
    *(uint8_t*)0x7fff001fedb5 = 0x96;
    *(uint8_t*)0x7fff001fedb4 = 0xd1;
    *(uint8_t*)0x7fff001fedb3 = 0x8d;
    *(uint8_t*)0x7fff001fedb2 = 0x58;
    *(uint8_t*)0x7fff001fedb1 = 0xc9;
    *(uint64_t*)0x7fff001fedb0 = v10740;

    // 0x142393a61: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t572;
    *(uint8_t*)0x7fff001fed56 = t573;
    *(uint8_t*)0x7fff001fed55 = t574;
    *(uint8_t*)0x7fff001fed54 = t575;
    *(uint8_t*)0x7fff001fed53 = t576;
    *(uint8_t*)0x7fff001fed52 = t577;
    *(uint8_t*)0x7fff001fed51 = t578;
    *(uint64_t*)0x7fff001fed50 = v10753;

    // 0x142393a6c: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t579;
    *(uint8_t*)0x7fff001fed4e = t580;
    *(uint8_t*)0x7fff001fed4d = t581;
    *(uint8_t*)0x7fff001fed4c = t582;
    *(uint8_t*)0x7fff001fed4b = t583;
    *(uint8_t*)0x7fff001fed4a = t584;
    *(uint8_t*)0x7fff001fed49 = t585;
    *(uint64_t*)0x7fff001fed48 = v10766;

    // 0x142393a7a: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t586;
    *(uint8_t*)0x7fff001fed46 = t587;
    *(uint8_t*)0x7fff001fed45 = t588;
    *(uint8_t*)0x7fff001fed44 = t589;
    *(uint8_t*)0x7fff001fed43 = t590;
    *(uint8_t*)0x7fff001fed42 = t591;
    *(uint8_t*)0x7fff001fed41 = t592;
    *(uint64_t*)0x7fff001fed40 = v10779;

    // 0x142393a88: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v10792;

    // 0x142393a96: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t593;
    *(uint8_t*)0x7fff001fed3e = t594;
    *(uint8_t*)0x7fff001fed3d = t595;
    *(uint8_t*)0x7fff001fed3c = t596;
    *(uint8_t*)0x7fff001fed3b = t597;
    *(uint8_t*)0x7fff001fed3a = t598;
    *(uint8_t*)0x7fff001fed39 = t599;
    *(uint64_t*)0x7fff001fed38 = v10805;

    // 0x142393aa4: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t600;
    *(uint8_t*)0x7fff001fed36 = t601;
    *(uint8_t*)0x7fff001fed35 = t602;
    *(uint8_t*)0x7fff001fed34 = t603;
    *(uint8_t*)0x7fff001fed33 = t604;
    *(uint8_t*)0x7fff001fed32 = t605;
    *(uint8_t*)0x7fff001fed31 = t606;
    *(uint64_t*)0x7fff001fed30 = v10818;

    // 0x142393ab2: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t607;
    *(uint8_t*)0x7fff001fed26 = t608;
    *(uint8_t*)0x7fff001fed25 = t609;
    *(uint8_t*)0x7fff001fed24 = t610;
    *(uint8_t*)0x7fff001fed23 = t611;
    *(uint8_t*)0x7fff001fed22 = t612;
    *(uint8_t*)0x7fff001fed21 = t613;
    *(uint64_t*)0x7fff001fed20 = v10831;

    // 0x142393ac0: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t614;
    *(uint8_t*)0x7fff001fed1e = t615;
    *(uint8_t*)0x7fff001fed1d = t616;
    *(uint8_t*)0x7fff001fed1c = t617;
    *(uint8_t*)0x7fff001fed1b = t618;
    *(uint8_t*)0x7fff001fed1a = t619;
    *(uint8_t*)0x7fff001fed19 = t620;
    *(uint64_t*)0x7fff001fed18 = v10844;

    // 0x142393ace: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x26;
    *(uint8_t*)0x7fff001fed5e = 0xf3;
    *(uint8_t*)0x7fff001fed5d = 0xe6;
    *(uint8_t*)0x7fff001fed5c = 0x89;
    *(uint8_t*)0x7fff001fed5b = 0xd7;
    *(uint8_t*)0x7fff001fed5a = 0x5f;
    *(uint8_t*)0x7fff001fed59 = 0x57;
    *(uint64_t*)0x7fff001fed58 = v10857;

    // 0x142393adc: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v10870;

    // 0x142393aec: mov qword ptr [r12 + r8], rcx
    *(uint8_t*)0xffffffffffffffff = 0x0;
    *(uint8_t*)0xfffffffffffffffe = 0x0;
    *(uint8_t*)0xfffffffffffffffd = 0x0;
    *(uint8_t*)0xfffffffffffffffc = 0x0;
    *(uint8_t*)0xfffffffffffffffb = 0x0;
    *(uint8_t*)0xfffffffffffffffa = 0x0;
    *(uint8_t*)0xfffffffffffffff9 = 0x0;
    *(uint64_t*)0xfffffffffffffff8 = v10883;

    // 0x142393b07: cmp r13, rax
    *(bytes<0>*)<sym> = 0x44f854a484f9d8af;

    // 0x142393b16: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v10939;

    // 0x142393b25: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10954;

    // 0x142393b31: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10969;

    // 0x142393b3d: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10984;

    // 0x142393b75: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11043;

    // 0x142393b83: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0xda;
    *(uint8_t*)0x7fff001fedc6 = 0x54;
    *(uint8_t*)0x7fff001fedc5 = 0xc8;
    *(uint8_t*)0x7fff001fedc4 = 0x75;
    *(uint8_t*)0x7fff001fedc3 = 0xce;
    *(uint8_t*)0x7fff001fedc2 = 0x4c;
    *(uint8_t*)0x7fff001fedc1 = 0xfe;
    *(uint64_t*)0x7fff001fedc0 = v11072;

    // 0x142393c37: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0xb3;
    *(uint8_t*)0x7fff001fed6e = 0xe4;
    *(uint8_t*)0x7fff001fed6d = 0x6;
    *(uint8_t*)0x7fff001fed6c = 0x7;
    *(uint8_t*)0x7fff001fed6b = 0x63;
    *(uint8_t*)0x7fff001fed6a = 0x14;
    *(uint8_t*)0x7fff001fed69 = 0xf9;
    *(uint64_t*)0x7fff001fed68 = v11279;

    // 0x142393c55: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x7f;
    *(uint8_t*)0x7fff001fed66 = 0x6c;
    *(uint8_t*)0x7fff001fed65 = 0x46;
    *(uint8_t*)0x7fff001fed64 = 0x4f;
    *(uint8_t*)0x7fff001fed63 = 0x5f;
    *(uint8_t*)0x7fff001fed62 = 0xf7;
    *(uint8_t*)0x7fff001fed61 = 0xa4;
    *(uint64_t*)0x7fff001fed60 = v11317;

    // 0x142393c70: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11348;

    // 0x142393c9e: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11239;

    // 0x142393cd6: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xdf;
    *(uint8_t*)0x7fff001fed76 = 0x14;
    *(uint8_t*)0x7fff001fed75 = 0x3c;
    *(uint8_t*)0x7fff001fed74 = 0xd7;
    *(uint8_t*)0x7fff001fed73 = 0xfe;
    *(uint8_t*)0x7fff001fed72 = 0x50;
    *(uint8_t*)0x7fff001fed71 = 0xc2;
    *(uint64_t*)0x7fff001fed70 = v11468;

    // 0x142393ced: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11492;

    // 0x142393d20: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x36;
    *(uint8_t*)0x7fff001fedce = 0x4;
    *(uint8_t*)0x7fff001fedcd = 0x63;
    *(uint8_t*)0x7fff001fedcc = 0xc2;
    *(uint8_t*)0x7fff001fedcb = 0x22;
    *(uint8_t*)0x7fff001fedca = 0x96;
    *(uint8_t*)0x7fff001fedc9 = 0x75;
    *(uint64_t*)0x7fff001fedc8 = v11563;

    // 0x142393d6a: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x18;
    *(uint8_t*)0x7fff001fed7e = 0x6f;
    *(uint8_t*)0x7fff001fed7d = 0xee;
    *(uint8_t*)0x7fff001fed7c = 0xaf;
    *(uint8_t*)0x7fff001fed7b = 0x2c;
    *(uint8_t*)0x7fff001fed7a = 0xbf;
    *(uint8_t*)0x7fff001fed79 = 0xbe;
    *(uint64_t*)0x7fff001fed78 = v11655;

    // 0x142393dca: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x7c;
    *(uint8_t*)0x7fff001fed8e = 0xe9;
    *(uint8_t*)0x7fff001fed8d = 0x13;
    *(uint8_t*)0x7fff001fed8c = 0x10;
    *(uint8_t*)0x7fff001fed8b = 0x16;
    *(uint8_t*)0x7fff001fed8a = 0xf1;
    *(uint8_t*)0x7fff001fed89 = 0x69;
    *(uint64_t*)0x7fff001fed88 = v11759;

    // 0x142393e0d: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xc4;
    *(uint8_t*)0x7fff001fed96 = 0x6b;
    *(uint8_t*)0x7fff001fed95 = 0x4c;
    *(uint8_t*)0x7fff001fed94 = 0x6e;
    *(uint8_t*)0x7fff001fed93 = 0x3c;
    *(uint8_t*)0x7fff001fed92 = 0x58;
    *(uint8_t*)0x7fff001fed91 = 0xb;
    *(uint64_t*)0x7fff001fed90 = v11839;

    // 0x142393e21: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v11868;

    // 0x142393e84: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11976;

    // 0x142393eb4: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x23;
    *(uint8_t*)0x7fff001fed9e = 0xbf;
    *(uint8_t*)0x7fff001fed9d = 0x79;
    *(uint8_t*)0x7fff001fed9c = 0xf1;
    *(uint8_t*)0x7fff001fed9b = 0xb6;
    *(uint8_t*)0x7fff001fed9a = 0x37;
    *(uint8_t*)0x7fff001fed99 = 0x69;
    *(uint64_t*)0x7fff001fed98 = v12045;

    // 0x142393fcb: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x3f588aeb53ccc2f6;

    // 0x14239404e: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x87;
    *(uint8_t*)0x7fff001fedfe = 0xb2;
    *(uint8_t*)0x7fff001fedfd = 0xf0;
    *(uint8_t*)0x7fff001fedfc = 0x2b;
    *(uint8_t*)0x7fff001fedfb = 0x61;
    *(uint8_t*)0x7fff001fedfa = 0x99;
    *(uint8_t*)0x7fff001fedf9 = 0x77;
    *(uint64_t*)0x7fff001fedf8 = v12558;

    // 0x14239408a: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12435;

    // 0x1423940de: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = 0x87;
    *(uint8_t*)0x7fff001fee46 = 0xb2;
    *(uint8_t*)0x7fff001fee45 = 0xf0;
    *(uint8_t*)0x7fff001fee44 = 0x2b;
    *(uint8_t*)0x7fff001fee43 = 0x61;
    *(uint8_t*)0x7fff001fee42 = 0x99;
    *(uint8_t*)0x7fff001fee41 = 0x77;
    *(uint64_t*)0x7fff001fee40 = v12566;

    // 0x1423940e2: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t621;
    *(uint8_t*)0x7fff001fee4e = t622;
    *(uint8_t*)0x7fff001fee4d = t623;
    *(uint8_t*)0x7fff001fee4c = t624;
    *(uint8_t*)0x7fff001fee4b = t625;
    *(uint8_t*)0x7fff001fee4a = t626;
    *(uint8_t*)0x7fff001fee49 = t627;
    *(uint64_t*)0x7fff001fee48 = v12649;

    // 0x14239410c: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v12777;

    // 0x142394126: mov qword ptr [r12 + 0x88], rcx
    *(uint64_t*)0x7fff001feec8 = v12812;

    // 0x14239414b: mov qword ptr [r12 + 0xa8], rsi
    *(uint64_t*)0x7fff001feee8 = v12841;

    // 0x142394176: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t628;
    *(uint8_t*)0x7fff001fef36 = t629;
    *(uint8_t*)0x7fff001fef35 = t630;
    *(uint8_t*)0x7fff001fef34 = t631;
    *(uint8_t*)0x7fff001fef33 = t632;
    *(uint8_t*)0x7fff001fef32 = t633;
    *(uint8_t*)0x7fff001fef31 = t634;
    *(uint64_t*)0x7fff001fef30 = v12876;

    // 0x142394193: mov qword ptr [r12 + 0x100], rcx
    *(uint64_t*)0x7fff001fef40 = v12907;

    // 0x1423941b8: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t635;
    *(uint8_t*)0x7fff001fef66 = t636;
    *(uint8_t*)0x7fff001fef65 = t637;
    *(uint8_t*)0x7fff001fef64 = t638;
    *(uint8_t*)0x7fff001fef63 = t639;
    *(uint8_t*)0x7fff001fef62 = t640;
    *(uint8_t*)0x7fff001fef61 = t641;
    *(uint64_t*)0x7fff001fef60 = v12938;

    // 0x1423941d8: mov qword ptr [r12 + 0x150], rcx
    *(uint64_t*)0x7fff001fef90 = v12973;

    // 0x142394219: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x1c8;

    // 0x14239421f: mov qword ptr [r12 + 0x158], r10
    *(uint64_t*)0x7fff001fef98 = v13016;

    // 0x14239426b: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v13143;

    // 0x1423942af: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v13255;

    // 0x14239437b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v13469;

    // 0x1423943c8: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v13562;

    // 0x142394406: mov qword ptr [r12 + 0x1b0], rsi
    *(uint64_t*)0x7fff001feff0 = v13627;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v13816;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint128_t*)0x7fff001ff0f8 = 0x0;
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint8_t*)0x7fff001ff0f0 = 0x0;
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint128_t*)0x7fff001ff0e8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t642;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0e7 = v2644;
    *(uint8_t*)0x7fff001ff0e6 = v2645;
    *(uint8_t*)0x7fff001ff0e5 = v2646;
    *(uint8_t*)0x7fff001ff0e4 = v2647;
    *(uint8_t*)0x7fff001ff0e3 = v2648;
    *(uint8_t*)0x7fff001ff0e2 = v2649;
    *(uint8_t*)0x7fff001ff0e1 = v2650;
    *(uint8_t*)0x7fff001ff0e0 = v2651;
    *(uint8_t*)0x7fff001ff0df = v8351;
    *(uint8_t*)0x7fff001ff0de = v8352;
    *(uint8_t*)0x7fff001ff0dd = v8353;
    *(uint8_t*)0x7fff001ff0dc = v8354;
    *(uint8_t*)0x7fff001ff0db = v8355;
    *(uint8_t*)0x7fff001ff0da = v8356;
    *(uint8_t*)0x7fff001ff0d9 = v8357;
    *(uint128_t*)0x7fff001ff0d8 = v13902;
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint8_t*)0x7fff001ff0d0 = 0x0;
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint128_t*)0x7fff001ff0c8 = 0x0;
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint8_t*)0x7fff001ff0c0 = 0x0;
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint128_t*)0x7fff001ff0b8 = 0x0;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint8_t*)0x7fff001ff0b0 = 0x0;
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint128_t*)0x7fff001ff0a8 = 0x0;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint8_t*)0x7fff001ff0a0 = 0x0;
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint128_t*)0x7fff001ff098 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t643;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff097 = v2535;
    *(uint8_t*)0x7fff001ff096 = v2536;
    *(uint8_t*)0x7fff001ff095 = v2537;
    *(uint8_t*)0x7fff001ff094 = v2538;
    *(uint8_t*)0x7fff001ff093 = v2539;
    *(uint8_t*)0x7fff001ff092 = v2540;
    *(uint8_t*)0x7fff001ff091 = v2541;
    *(uint8_t*)0x7fff001ff090 = v2542;
    *(uint8_t*)0x7fff001ff08f = v12947;
    *(uint8_t*)0x7fff001ff08e = v12948;
    *(uint8_t*)0x7fff001ff08d = v12949;
    *(uint8_t*)0x7fff001ff08c = v12950;
    *(uint8_t*)0x7fff001ff08b = v12951;
    *(uint8_t*)0x7fff001ff08a = v12952;
    *(uint8_t*)0x7fff001ff089 = v12953;
    *(uint128_t*)0x7fff001ff088 = v14053;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint8_t*)0x7fff001ff070 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t644;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff067 = v2472;
    *(uint8_t*)0x7fff001ff066 = v2473;
    *(uint8_t*)0x7fff001ff065 = v2474;
    *(uint8_t*)0x7fff001ff064 = v2475;
    *(uint8_t*)0x7fff001ff063 = v2476;
    *(uint8_t*)0x7fff001ff062 = v2477;
    *(uint8_t*)0x7fff001ff061 = v2478;
    *(uint8_t*)0x7fff001ff060 = v2479;
    *(uint8_t*)0x7fff001ff05f = v12881;
    *(uint8_t*)0x7fff001ff05e = v12882;
    *(uint8_t*)0x7fff001ff05d = v12883;
    *(uint8_t*)0x7fff001ff05c = v12884;
    *(uint8_t*)0x7fff001ff05b = v12885;
    *(uint8_t*)0x7fff001ff05a = v12886;
    *(uint8_t*)0x7fff001ff059 = v12887;
    *(uint128_t*)0x7fff001ff058 = v14144;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t645;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff057 = v8318;
    *(uint8_t*)0x7fff001ff056 = v8319;
    *(uint8_t*)0x7fff001ff055 = v8320;
    *(uint8_t*)0x7fff001ff054 = v8321;
    *(uint8_t*)0x7fff001ff053 = v8322;
    *(uint8_t*)0x7fff001ff052 = v8323;
    *(uint8_t*)0x7fff001ff051 = v8324;
    *(uint8_t*)0x7fff001ff050 = v8325;
    *(uint8_t*)0x7fff001ff04f = v2431;
    *(uint8_t*)0x7fff001ff04e = v2432;
    *(uint8_t*)0x7fff001ff04d = v2433;
    *(uint8_t*)0x7fff001ff04c = v2434;
    *(uint8_t*)0x7fff001ff04b = v2435;
    *(uint8_t*)0x7fff001ff04a = v2436;
    *(uint8_t*)0x7fff001ff049 = v2437;
    *(uint128_t*)0x7fff001ff048 = v14175;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x1;
    *(uint8_t*)0x7fff001ff02b = 0x40;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x3d;
    *(uint128_t*)0x7fff001ff028 = 0x140003dc3;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x7f;
    *(uint8_t*)0x7fff001ff014 = 0xff;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x1f;
    *(uint8_t*)0x7fff001ff011 = 0xf0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x2;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x60;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x4;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t646;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2143;
    *(uint8_t*)0x7fff001fefa6 = v2144;
    *(uint8_t*)0x7fff001fefa5 = v2145;
    *(uint8_t*)0x7fff001fefa4 = v2146;
    *(uint8_t*)0x7fff001fefa3 = v2147;
    *(uint8_t*)0x7fff001fefa2 = v2148;
    *(uint8_t*)0x7fff001fefa1 = v2149;
    *(uint8_t*)0x7fff001fef9f = v8294;
    *(uint8_t*)0x7fff001fef9e = v8295;
    *(uint8_t*)0x7fff001fef9d = v8296;
    *(uint8_t*)0x7fff001fef9c = v8297;
    *(uint8_t*)0x7fff001fef9b = v8298;
    *(uint8_t*)0x7fff001fef9a = v8299;
    *(uint8_t*)0x7fff001fef99 = v8300;
    *(uint128_t*)0x7fff001fef98 = v14506;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t647;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v12718;
    *(uint8_t*)0x7fff001fef76 = v12719;
    *(uint8_t*)0x7fff001fef75 = v12720;
    *(uint8_t*)0x7fff001fef74 = v12721;
    *(uint8_t*)0x7fff001fef73 = v12722;
    *(uint8_t*)0x7fff001fef72 = v12723;
    *(uint8_t*)0x7fff001fef71 = v12724;
    *(uint8_t*)0x7fff001fef6f = v12707;
    *(uint8_t*)0x7fff001fef6e = v12708;
    *(uint8_t*)0x7fff001fef6d = v12709;
    *(uint8_t*)0x7fff001fef6c = v12710;
    *(uint8_t*)0x7fff001fef6b = v12711;
    *(uint8_t*)0x7fff001fef6a = v12712;
    *(uint8_t*)0x7fff001fef69 = v12713;
    *(uint128_t*)0x7fff001fef68 = v14597;

    // 0x140f9758d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fef68 = v14652;

    // 0x140f9759b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff108 = v14671;

    // 0x140f975b0: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001ff110 = v14686;

    // 0x141232be2: push rbp
    *(uint8_t*)0x7fff001fef57 = t648;
    *(uint8_t*)0x7fff001fef56 = t649;
    *(uint8_t*)0x7fff001fef55 = t650;
    *(uint8_t*)0x7fff001fef54 = t651;
    *(uint8_t*)0x7fff001fef53 = t652;
    *(uint8_t*)0x7fff001fef52 = t653;
    *(uint8_t*)0x7fff001fef51 = t654;
    *(uint64_t*)0x7fff001fef50 = v13812;

    // 0x141232c6d: mov qword ptr [rsp + 0xb0], r8
    *(uint8_t*)0x7fff001fef4f = 0xb3;
    *(uint8_t*)0x7fff001fef4e = 0x9;
    *(uint8_t*)0x7fff001fef4d = 0xbc;
    *(uint8_t*)0x7fff001fef4c = 0x6f;
    *(uint8_t*)0x7fff001fef4b = 0x7d;
    *(uint8_t*)0x7fff001fef4a = 0xa5;
    *(uint8_t*)0x7fff001fef49 = 0xae;
    *(uint64_t*)0x7fff001fef48 = v14863;

    // 0x141232ccb: mov qword ptr [rsp + 0xa8], r10
    *(uint8_t*)0x7fff001fef47 = 0x4d;
    *(uint8_t*)0x7fff001fef46 = 0xa9;
    *(uint8_t*)0x7fff001fef45 = 0xdd;
    *(uint8_t*)0x7fff001fef44 = 0x65;
    *(uint8_t*)0x7fff001fef43 = 0xa;
    *(uint8_t*)0x7fff001fef42 = 0xa5;
    *(uint8_t*)0x7fff001fef41 = 0x63;
    *(uint64_t*)0x7fff001fef40 = v14810;

    // 0x141232d44: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x55cb06a60f58fdda;

    // 0x141232d51: mov qword ptr [rsp + 0x20], rcx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v15126;

    // 0x141232e03: mov qword ptr [rsp + 0xa0], rcx
    *(uint8_t*)0x7fff001fef3f = 0xfb;
    *(uint8_t*)0x7fff001fef3e = 0x7f;
    *(uint8_t*)0x7fff001fef3d = 0xaf;
    *(uint8_t*)0x7fff001fef3c = 0xcb;
    *(uint8_t*)0x7fff001fef3b = 0xad;
    *(uint8_t*)0x7fff001fef3a = 0xf8;
    *(uint8_t*)0x7fff001fef39 = 0xdf;
    *(uint64_t*)0x7fff001fef38 = v15340;

    // 0x141232e4b: mov qword ptr [rsp + 0x98], rcx
    *(uint8_t*)0x7fff001fef37 = 0xd8;
    *(uint8_t*)0x7fff001fef36 = 0x18;
    *(uint8_t*)0x7fff001fef35 = 0x78;
    *(uint8_t*)0x7fff001fef34 = 0xac;
    *(uint8_t*)0x7fff001fef33 = 0x41;
    *(uint8_t*)0x7fff001fef32 = 0xdc;
    *(uint8_t*)0x7fff001fef31 = 0x83;
    *(uint64_t*)0x7fff001fef30 = v15420;

    // 0x141232e60: mov qword ptr [rsp + 0x88], rcx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v15442;

    // 0x141232e97: mov qword ptr [rsp + 0x90], r9
    *(uint8_t*)0x7fff001fef2f = 0xb0;
    *(uint8_t*)0x7fff001fef2e = 0x5c;
    *(uint8_t*)0x7fff001fef2d = 0x3c;
    *(uint8_t*)0x7fff001fef2c = 0x7a;
    *(uint8_t*)0x7fff001fef2b = 0x4f;
    *(uint8_t*)0x7fff001fef2a = 0x72;
    *(uint8_t*)0x7fff001fef29 = 0x15;
    *(uint64_t*)0x7fff001fef28 = v15513;

    // 0x141232ec0: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7d881473356a1669;

    // 0x141232ed3: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7d881473356a166a;

    // 0x141232ed9: mov qword ptr [rsp + 0x18], rbx
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x7f;
    *(uint8_t*)0x7fff001feeb4 = 0xff;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x1f;
    *(uint8_t*)0x7fff001feeb1 = 0xef;
    *(uint64_t*)0x7fff001feeb0 = v14753;

    // 0x141232f9b: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v15802;

    // 0x141232fb7: mov qword ptr [rsp + 0x70], rdi
    *(uint8_t*)0x7fff001fef0f = t655;
    *(uint8_t*)0x7fff001fef0e = t656;
    *(uint8_t*)0x7fff001fef0d = t657;
    *(uint8_t*)0x7fff001fef0c = t658;
    *(uint8_t*)0x7fff001fef0b = t659;
    *(uint8_t*)0x7fff001fef0a = t660;
    *(uint8_t*)0x7fff001fef09 = t661;
    *(uint64_t*)0x7fff001fef08 = v15834;

    // 0x141232fcc: mov qword ptr [rsp + 0x10], r14
    *(uint8_t*)0x7fff001feeaf = t662;
    *(uint8_t*)0x7fff001feeae = t663;
    *(uint8_t*)0x7fff001feead = t664;
    *(uint8_t*)0x7fff001feeac = t665;
    *(uint8_t*)0x7fff001feeab = t666;
    *(uint8_t*)0x7fff001feeaa = t667;
    *(uint8_t*)0x7fff001feea9 = t668;
    *(uint64_t*)0x7fff001feea8 = v15735;

    // 0x141233003: mov qword ptr [rsp + 0x60], rcx
    *(uint8_t*)0x7fff001feeff = t669;
    *(uint8_t*)0x7fff001feefe = t670;
    *(uint8_t*)0x7fff001feefd = t671;
    *(uint8_t*)0x7fff001feefc = t672;
    *(uint8_t*)0x7fff001feefb = t673;
    *(uint8_t*)0x7fff001feefa = t674;
    *(uint8_t*)0x7fff001feef9 = t675;
    *(uint64_t*)0x7fff001feef8 = v15932;

    // 0x141233011: movzx ecx, bl
    *(bytes<0>*)<sym> = t676;
    *(bytes<0>*)<sym> = t677;

    // 0x141233014: and edi, ecx
    *(bytes<0>*)<sym> = t678;

    // 0x141233019: mov qword ptr [rsp + 0x58], rdi
    *(uint8_t*)0x7fff001feef7 = t679;
    *(uint8_t*)0x7fff001feef6 = t680;
    *(uint8_t*)0x7fff001feef5 = t681;
    *(uint8_t*)0x7fff001feef4 = t682;
    *(uint8_t*)0x7fff001feef3 = t683;
    *(uint8_t*)0x7fff001feef2 = t684;
    *(uint8_t*)0x7fff001feef1 = t685;
    *(uint64_t*)0x7fff001feef0 = v15959;

    // 0x14123304d: mov qword ptr [rsp + 0x78], r9
    *(uint8_t*)0x7fff001fef17 = t686;
    *(uint8_t*)0x7fff001fef16 = t687;
    *(uint8_t*)0x7fff001fef15 = t688;
    *(uint8_t*)0x7fff001fef14 = t689;
    *(uint8_t*)0x7fff001fef13 = t690;
    *(uint8_t*)0x7fff001fef12 = t691;
    *(uint8_t*)0x7fff001fef11 = t692;
    *(uint64_t*)0x7fff001fef10 = v16030;

    // 0x141233130: mov qword ptr [rsp + 0x50], rbp
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint64_t*)0x7fff001feee8 = v16202;

    // 0x141233166: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4c2e08b94ab01ac9;

    // 0x14123319b: mov qword ptr [rsp + 0x48], r14
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v16419;

    // 0x1412331aa: mov qword ptr [rsp + 0x68], r11
    *(uint8_t*)0x7fff001fef07 = 0x65;
    *(uint8_t*)0x7fff001fef06 = 0x53;
    *(uint8_t*)0x7fff001fef05 = 0x5c;
    *(uint8_t*)0x7fff001fef04 = 0xbf;
    *(uint8_t*)0x7fff001fef03 = 0xfd;
    *(uint8_t*)0x7fff001fef02 = 0xea;
    *(uint8_t*)0x7fff001fef01 = 0xa2;
    *(uint64_t*)0x7fff001fef00 = v16448;

    // 0x1412331d9: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001feecf = 0xfd;
    *(uint8_t*)0x7fff001feece = 0xbf;
    *(uint8_t*)0x7fff001feecd = 0xf3;
    *(uint8_t*)0x7fff001feecc = 0x58;
    *(uint8_t*)0x7fff001feecb = 0x7b;
    *(uint8_t*)0x7fff001feeca = 0xf1;
    *(uint8_t*)0x7fff001feec9 = 0xfb;
    *(uint64_t*)0x7fff001feec8 = v14751;

    // 0x1412331de: cmp r15, rax
    *(bytes<0>*)<sym> = 0x138386e010057232;

    // 0x1412332aa: mov qword ptr [rsp + 0x28], r11
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v16747;

    // 0x1412332f9: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x65c9774a65f05401;

    // 0x14123332c: mov qword ptr [rsp + 8], r14
    *(uint64_t*)0x7fff001feea0 = v16899;

    // 0x14123335f: mov qword ptr [rsp + 0x38], rdi
    *(uint8_t*)0x7fff001feed7 = 0x95;
    *(uint8_t*)0x7fff001feed6 = 0xda;
    *(uint8_t*)0x7fff001feed5 = 0x54;
    *(uint8_t*)0x7fff001feed4 = 0x2f;
    *(uint8_t*)0x7fff001feed3 = 0x46;
    *(uint8_t*)0x7fff001feed2 = 0x4a;
    *(uint8_t*)0x7fff001feed1 = 0x83;
    *(uint64_t*)0x7fff001feed0 = v16987;

    // 0x141233384: mov qword ptr [rsp + 0x40], rsi
    *(uint8_t*)0x7fff001feedf = t693;
    *(uint8_t*)0x7fff001feede = t694;
    *(uint8_t*)0x7fff001feedd = t695;
    *(uint8_t*)0x7fff001feedc = t696;
    *(uint8_t*)0x7fff001feedb = t697;
    *(uint8_t*)0x7fff001feeda = t698;
    *(uint8_t*)0x7fff001feed9 = t699;
    *(uint64_t*)0x7fff001feed8 = v17046;

    // 0x14123341c: cmp r12, rax
    *(bytes<0>*)<sym> = v17176;

    // 0x141233439: cmp rdx, rax
    *(bytes<0>*)<sym> = v17254;

    // 0x141233471: cmp r11, rbp
    *(bytes<0>*)<sym> = v17159;

    // 0x141233478: cmp r10, rbp
    *(bytes<0>*)<sym> = v17292;

    // 0x141233486: cmp rdi, rbx
    *(bytes<0>*)<sym> = v17344;

    // 0x141233491: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1412334be: cmp rcx, rdx
    *(bytes<0>*)<sym> = v17500;

    // 0x14123350c: cmp rax, rdx
    *(bytes<0>*)<sym> = v17581;

    // 0x141233524: cmp r10, rdx
    *(bytes<0>*)<sym> = v17684;

    // 0x141233529: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x141233530: cmp rcx, rbp
    *(bytes<0>*)<sym> = v17613;

    // 0x141233565: movzx eax, cl
    *(bytes<0>*)<sym> = t700;
    *(bytes<0>*)<sym> = t701;

    // 0x14123356e: mov qword ptr [rsp + 8], r8
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v17755;

    // 0x14123358a: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001feeaf = t702;
    *(uint8_t*)0x7fff001feeae = t703;
    *(uint8_t*)0x7fff001feead = t704;
    *(uint8_t*)0x7fff001feeac = t705;
    *(uint8_t*)0x7fff001feeab = t706;
    *(uint8_t*)0x7fff001feeaa = t707;
    *(uint8_t*)0x7fff001feea9 = t708;
    *(uint64_t*)0x7fff001feea8 = v17849;

    // 0x14123365c: mov qword ptr [rsp], rcx
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x1;
    *(uint8_t*)0x7fff001fee9b = 0x40;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x3d;
    *(uint64_t*)0x7fff001fee98 = v18087;

    // 0x141233725: mov qword ptr [r14], r11
    *(uint8_t*)0x7fff001fef6f = t709;
    *(uint8_t*)0x7fff001fef6e = t710;
    *(uint8_t*)0x7fff001fef6d = t711;
    *(uint8_t*)0x7fff001fef6c = t712;
    *(uint8_t*)0x7fff001fef6b = t713;
    *(uint8_t*)0x7fff001fef6a = t714;
    *(uint8_t*)0x7fff001fef69 = t715;
    *(uint64_t*)0x7fff001fef68 = v18324;

    // 0x14123372d: mov qword ptr [r14 + 0xf0], r8
    *(uint8_t*)0x7fff001ff05f = t716;
    *(uint8_t*)0x7fff001ff05e = t717;
    *(uint8_t*)0x7fff001ff05d = t718;
    *(uint8_t*)0x7fff001ff05c = t719;
    *(uint8_t*)0x7fff001ff05b = t720;
    *(uint8_t*)0x7fff001ff05a = t721;
    *(uint8_t*)0x7fff001ff059 = t722;
    *(uint64_t*)0x7fff001ff058 = v18337;

    // 0x141233734: mov qword ptr [r14 + 0x120], rdx
    *(uint8_t*)0x7fff001ff08f = t723;
    *(uint8_t*)0x7fff001ff08e = t724;
    *(uint8_t*)0x7fff001ff08d = t725;
    *(uint8_t*)0x7fff001ff08c = t726;
    *(uint8_t*)0x7fff001ff08b = t727;
    *(uint8_t*)0x7fff001ff08a = t728;
    *(uint8_t*)0x7fff001ff089 = t729;
    *(uint64_t*)0x7fff001ff088 = v17888;

    // 0x14123373b: mov qword ptr [r14 + 0x198], rsi
    *(uint8_t*)0x7fff001ff107 = t730;
    *(uint8_t*)0x7fff001ff106 = t731;
    *(uint8_t*)0x7fff001ff105 = t732;
    *(uint8_t*)0x7fff001ff104 = t733;
    *(uint8_t*)0x7fff001ff103 = t734;
    *(uint8_t*)0x7fff001ff102 = t735;
    *(uint8_t*)0x7fff001ff101 = t736;
    *(uint64_t*)0x7fff001ff100 = v18079;

    // 0x141233742: mov qword ptr [r14 + 0x1a0], r9
    *(uint8_t*)0x7fff001ff10f = t737;
    *(uint8_t*)0x7fff001ff10e = t738;
    *(uint8_t*)0x7fff001ff10d = t739;
    *(uint8_t*)0x7fff001ff10c = t740;
    *(uint8_t*)0x7fff001ff10b = t741;
    *(uint8_t*)0x7fff001ff10a = t742;
    *(uint8_t*)0x7fff001ff109 = t743;
    *(uint64_t*)0x7fff001ff108 = v18278;

    // 0x141233764: mov qword ptr [r14 + 0x1a8], rcx
    *(uint8_t*)0x7fff001ff117 = 0xa5;
    *(uint8_t*)0x7fff001ff116 = 0xae;
    *(uint8_t*)0x7fff001ff115 = 0xf7;
    *(uint8_t*)0x7fff001ff114 = 0x57;
    *(uint8_t*)0x7fff001ff113 = 0x23;
    *(uint8_t*)0x7fff001ff112 = 0xa4;
    *(uint8_t*)0x7fff001ff111 = 0xb9;
    *(uint64_t*)0x7fff001ff110 = v18406;

    // 0x1412337a2: mov qword ptr [r14 + 0x1b0], rdx
    *(uint8_t*)0x7fff001ff11f = 0x30;
    *(uint8_t*)0x7fff001ff11e = 0xaf;
    *(uint8_t*)0x7fff001ff11d = 0x24;
    *(uint8_t*)0x7fff001ff11c = 0x26;
    *(uint8_t*)0x7fff001ff11b = 0x19;
    *(uint8_t*)0x7fff001ff11a = 0x47;
    *(uint8_t*)0x7fff001ff119 = 0xb;
    *(uint64_t*)0x7fff001ff118 = v18471;

    // 0x14045e99b: call 0x14038d18e
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x1;
    *(uint8_t*)0x7fff001fef63 = 0x40;
    *(uint8_t*)0x7fff001fef62 = 0x45;
    *(uint8_t*)0x7fff001fef61 = 0xe9;
    *(uint64_t*)0x7fff001fef60 = 0x14045e9a0;
```
