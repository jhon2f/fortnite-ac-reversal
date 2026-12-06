# Devirtualized pseudocode — chain bdll_1803c7f27

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c7f27` |
| seed | `0xa2ae240681b286d3` |
| insns_emulated | `3504` |
| expected_insns | `760` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x558cd043756a6fda` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 787 |
| raw mem_writes | 6346 |
| stmts after lifting | 1995 |
| constant-only writes before fold | 997 |
| constant-only writes after fold  | 997 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 536 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.62 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0xcc6fbd9484ee1d64
   r13 = 0x0
   rsp = 0x7fff001fef68
   rip = 0x558cd043756a6fdc
```

## CSE common sub-expressions

```
    t1 = (v2850 - v2844)
    t2 = (v4141 ^ v4137)
    t3 = (v4143 * v4137)
    t4 = (v4154 >> 0x3c)
    t5 = (v4163 >> 0x20)
    t6 = (v4165 >> (zext<64>(extract<7:0>(v4156)) & 0x3f))
    t7 = (v4172 ^ v4150)
    t8 = (v4188 ^ v4186)
    t9 = (v4190 * v4186)
   t10 = (v4201 >> 0x3c)
   t11 = (v4210 >> 0x20)
   t12 = (v4212 >> (zext<64>(extract<7:0>(v4203)) & 0x3f))
   t13 = (v4179 * v4137)
   t14 = (v4219 ^ v4197)
   t15 = (v4230 * v4186)
   t16 = (v4226 ^ v4237)
   t17 = (v4250 ^ v4248)
   t18 = (v4252 * v4248)
   t19 = (v4263 >> 0x3c)
   t20 = (v4272 >> 0x20)
   t21 = (v4274 >> (zext<64>(extract<7:0>(v4265)) & 0x3f))
   t22 = (v4288 ^ v4241)
   t23 = (v4281 ^ v4259)
   t24 = (v4310 * v4248)
   t25 = (v4317 ^ v4237)
   t26 = (v4328 ^ v4321)
   t27 = (v4352 ^ v4350)
   t28 = (v4354 * v4350)
   t29 = (v4365 >> 0x3c)
   t30 = (v4374 >> 0x20)
   t31 = (v4376 >> (zext<64>(extract<7:0>(v4367)) & 0x3f))
   t32 = (v4383 ^ v4361)
   t33 = (v4390 * v4350)
   t34 = (v4397 ^ v4237)
   t35 = (v4408 ^ v4401)
   t36 = (v4470 | v4297)
   t37 = (v4472 | v4417)
   t38 = concat(0x0, ((v4484 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v4490)
   t40 = (v4139 ^ v4511)
   t41 = (v4513 * v4511)
   t42 = (v4524 >> 0x3c)
   t43 = (v4533 >> 0x20)
   t44 = (v4535 >> (zext<64>(extract<7:0>(v4526)) & 0x3f))
   t45 = (v4542 ^ v4520)
   t46 = (v4549 * v4511)
   t47 = (v4556 ^ v4237)
   t48 = (v4586 - v4578)
   t49 = (v4607 + v4588)
   t50 = (v4609 * v4498)
   t51 = (v4625 ^ v4621)
   t52 = (v4627 * v4621)
   t53 = (v4638 >> 0x3c)
   t54 = (v4647 >> 0x20)
   t55 = (v4649 >> (zext<64>(extract<7:0>(v4640)) & 0x3f))
   t56 = (v4617 + v4578)
   t57 = (v4656 ^ v4634)
   t58 = (v4671 * v4621)
   t59 = (v4684 ^ v4682)
   t60 = (v4688 * v4682)
   t61 = (v4699 >> 0x3c)
   t62 = (v4708 >> 0x20)
   t63 = (v4710 >> (zext<64>(extract<7:0>(v4701)) & 0x3f))
   t64 = (v4717 ^ v4695)
   t65 = (v4724 * v4682)
   t66 = (v4731 ^ v4678)
   t67 = (v4742 ^ v4735)
   t68 = (v4623 ^ v4751)
   t69 = (v4753 * v4751)
   t70 = (v4764 >> 0x3c)
   t71 = (v4773 >> 0x20)
   t72 = (v4775 >> (zext<64>(extract<7:0>(v4766)) & 0x3f))
   t73 = (v4782 ^ v4760)
   t74 = (v4789 * v4751)
   t75 = (v4796 ^ v4678)
   t76 = (v4809 ^ v4807)
   t77 = (v4813 * v4807)
   t78 = (v4824 >> 0x3c)
   t79 = (v4833 >> 0x20)
   t80 = (v4835 >> (zext<64>(extract<7:0>(v4826)) & 0x3f))
   t81 = (v4849 ^ v4800)
   t82 = (v4851 | v4744)
   t83 = (v4842 ^ v4820)
   t84 = (v4865 * v4807)
   t85 = (v4872 ^ v4678)
   t86 = (v4883 ^ v4876)
   t87 = (v4916 - v4663)
   t88 = (v4885 | v4858)
   t89 = concat(0x0, ((v4955 == 1) ? 0x1 : 0x0))
   t90 = (v4961 ^ v4959)
   t91 = (v4963 * v4959)
   t92 = (v4974 >> 0x3c)
   t93 = (v4983 >> 0x20)
   t94 = (v4985 >> (zext<64>(extract<7:0>(v4976)) & 0x3f))
   t95 = (v4992 ^ v4970)
   t96 = (v5017 * v4959)
   t97 = (v5024 ^ v4678)
   t98 = (v5046 - v4663)
   t99 = (v5106 + v5056)
  t100 = (v5286 - v5278)
  t101 = (v5472 - v4663)
  t102 = (v5506 + v5498)
  t103 = (v5278 + v2792)
  t104 = (v5532 + v5524)
  t105 = zext<?>(v5586)
  t106 = (v5587 - v5594)
  t107 = (v5638 | v4330)
  t108 = (v5640 | v4290)
  t109 = concat(extract<63:8>(v5630), ((v5691 == 0) ? 0x1 : 0x0))
  t110 = concat(extract<63:8>(v5630), (((v5691 == 0) ? 0x1 : 0x0) & 0x78))
  t111 = zext<?>(v5762)
  t112 = (v5779 * v5772)
  t113 = (v5730 ^ v5785)
  t114 = (v5794 - v5781)
  t115 = (v5841 - v5843)
  t116 = (v5845 * v5772)
  t117 = (v5859 - v5843)
  t118 = (v5843 + v5853)
  t119 = (v5866 - v5853)
  t120 = (v5890 + v5882)
  t121 = -(v5927)
  t122 = (v5927 - v5785)
  t123 = (v6008 >> 0x7)
  t124 = (v6010 - v6017)
  t125 = (v6073 * v6065)
  t126 = (v6105 * v5772)
  t127 = -(v6113)
  t128 = (v6164 + v4560)
  t129 = (v6166 * v6174)
  t130 = (v6182 - v6176)
  t131 = (v6198 + v6190)
  t132 = (v5465 - v6212)
  t133 = (v6228 + v6220)
  t134 = (v6212 + v6180)
  t135 = (v6246 + v6238)
  t136 = (v6279 + v5028)
  t137 = (v6372 * v6174)
  t138 = (v6362 - v6380)
  t139 = (v6392 + v6384)
  t140 = (v6414 + v6406)
  t141 = (v6436 + v6428)
  t142 = (v6458 + v6380)
  t143 = (v6490 + v5546)
  t144 = (v6506 + v6498)
  t145 = (v6739 * v6726)
  t146 = (v6745 >> 0x20)
  t147 = (v6754 >> 0x3c)
  t148 = (v6763 >> (zext<64>(extract<7:0>(v6756)) & 0x3f))
  t149 = (v6765 ^ v6741)
  t150 = (v6747 >> (zext<64>(extract<7:0>(v6756)) & 0x3f))
  t151 = (v6781 * v6726)
  t152 = (v6795 ^ v6799)
  t153 = (v6788 ^ v6741)
  t154 = (v6808 * v6726)
  t155 = (v6815 ^ v6799)
  t156 = (v6826 * v6819)
  t157 = (v6832 ^ v6799)
  t158 = (v6834 ^ v6828)
  t159 = (v6859 * v6819)
  t160 = (v6865 ^ v6799)
  t161 = (v6867 ^ v6861)
  t162 = (v6892 * v6819)
  t163 = (v6898 ^ v6799)
  t164 = (v6900 ^ v6894)
  t165 = (v6925 * v6819)
  t166 = (v6931 ^ v6927)
  t167 = (v6940 * v6801)
  t168 = (v6946 - v6942)
  t169 = (v6956 * v6801)
  t170 = (v6962 - v6958)
  t171 = (v6972 * v6801)
  t172 = (v6978 - v6974)
  t173 = (v6988 * v6801)
  t174 = (v6994 - v6990)
  t175 = extract<63:56>(v2059)
  t176 = extract<55:48>(v2059)
  t177 = extract<47:40>(v2059)
  t178 = extract<39:32>(v2059)
  t179 = extract<31:24>(v2059)
  t180 = extract<23:16>(v2059)
  t181 = extract<15:8>(v2059)
  t182 = extract<63:56>(v2050)
  t183 = extract<55:48>(v2050)
  t184 = extract<47:40>(v2050)
  t185 = extract<39:32>(v2050)
  t186 = extract<31:24>(v2050)
  t187 = extract<23:16>(v2050)
  t188 = extract<15:8>(v2050)
  t189 = extract<63:56>(v2056)
  t190 = extract<55:48>(v2056)
  t191 = extract<47:40>(v2056)
  t192 = extract<39:32>(v2056)
  t193 = extract<31:24>(v2056)
  t194 = extract<23:16>(v2056)
  t195 = extract<15:8>(v2056)
  t196 = extract<63:56>(v2048)
  t197 = extract<55:48>(v2048)
  t198 = extract<47:40>(v2048)
  t199 = extract<39:32>(v2048)
  t200 = extract<31:24>(v2048)
  t201 = extract<23:16>(v2048)
  t202 = extract<15:8>(v2048)
  t203 = extract<63:56>(v2049)
  t204 = extract<55:48>(v2049)
  t205 = extract<47:40>(v2049)
  t206 = extract<39:32>(v2049)
  t207 = extract<31:24>(v2049)
  t208 = extract<23:16>(v2049)
  t209 = extract<15:8>(v2049)
  t210 = extract<63:56>(v2055)
  t211 = extract<55:48>(v2055)
  t212 = extract<47:40>(v2055)
  t213 = extract<39:32>(v2055)
  t214 = extract<31:24>(v2055)
  t215 = extract<23:16>(v2055)
  t216 = extract<15:8>(v2055)
  t217 = extract<63:56>(v2054)
  t218 = extract<55:48>(v2054)
  t219 = extract<47:40>(v2054)
  t220 = extract<39:32>(v2054)
  t221 = extract<31:24>(v2054)
  t222 = extract<23:16>(v2054)
  t223 = extract<15:8>(v2054)
  t224 = extract<63:56>(v2051)
  t225 = extract<55:48>(v2051)
  t226 = extract<47:40>(v2051)
  t227 = extract<39:32>(v2051)
  t228 = extract<31:24>(v2051)
  t229 = extract<23:16>(v2051)
  t230 = extract<15:8>(v2051)
  t231 = extract<63:56>(v2247)
  t232 = extract<55:48>(v2247)
  t233 = extract<47:40>(v2247)
  t234 = extract<39:32>(v2247)
  t235 = extract<31:24>(v2247)
  t236 = extract<23:16>(v2247)
  t237 = extract<15:8>(v2247)
  t238 = extract<63:56>(v2058)
  t239 = extract<55:48>(v2058)
  t240 = extract<47:40>(v2058)
  t241 = extract<39:32>(v2058)
  t242 = extract<31:24>(v2058)
  t243 = extract<23:16>(v2058)
  t244 = extract<15:8>(v2058)
  t245 = extract<63:56>(v2053)
  t246 = extract<55:48>(v2053)
  t247 = extract<47:40>(v2053)
  t248 = extract<39:32>(v2053)
  t249 = extract<31:24>(v2053)
  t250 = extract<23:16>(v2053)
  t251 = extract<15:8>(v2053)
  t252 = extract<63:56>(v2057)
  t253 = extract<55:48>(v2057)
  t254 = extract<47:40>(v2057)
  t255 = extract<39:32>(v2057)
  t256 = extract<31:24>(v2057)
  t257 = extract<23:16>(v2057)
  t258 = extract<15:8>(v2057)
  t259 = extract<63:56>(v2805)
  t260 = extract<55:48>(v2805)
  t261 = extract<47:40>(v2805)
  t262 = extract<39:32>(v2805)
  t263 = extract<31:24>(v2805)
  t264 = extract<23:16>(v2805)
  t265 = extract<15:8>(v2805)
  t266 = extract<63:56>(v2818)
  t267 = extract<55:48>(v2818)
  t268 = extract<47:40>(v2818)
  t269 = extract<39:32>(v2818)
  t270 = extract<31:24>(v2818)
  t271 = extract<23:16>(v2818)
  t272 = extract<15:8>(v2818)
  t273 = extract<63:56>(v2844)
  t274 = extract<55:48>(v2844)
  t275 = extract<47:40>(v2844)
  t276 = extract<39:32>(v2844)
  t277 = extract<31:24>(v2844)
  t278 = extract<23:16>(v2844)
  t279 = extract<15:8>(v2844)
  t280 = extract<63:56>(v2956)
  t281 = extract<55:48>(v2956)
  t282 = extract<47:40>(v2956)
  t283 = extract<39:32>(v2956)
  t284 = extract<31:24>(v2956)
  t285 = extract<23:16>(v2956)
  t286 = extract<15:8>(v2956)
  t287 = extract<63:56>(v2969)
  t288 = extract<55:48>(v2969)
  t289 = extract<47:40>(v2969)
  t290 = extract<39:32>(v2969)
  t291 = extract<31:24>(v2969)
  t292 = extract<23:16>(v2969)
  t293 = extract<15:8>(v2969)
  t294 = extract<63:56>(v2982)
  t295 = extract<55:48>(v2982)
  t296 = extract<47:40>(v2982)
  t297 = extract<39:32>(v2982)
  t298 = extract<31:24>(v2982)
  t299 = extract<23:16>(v2982)
  t300 = extract<15:8>(v2982)
  t301 = extract<63:56>(v3008)
  t302 = extract<55:48>(v3008)
  t303 = extract<47:40>(v3008)
  t304 = extract<39:32>(v3008)
  t305 = extract<31:24>(v3008)
  t306 = extract<23:16>(v3008)
  t307 = extract<15:8>(v3008)
  t308 = extract<63:56>(v3021)
  t309 = extract<55:48>(v3021)
  t310 = extract<47:40>(v3021)
  t311 = extract<39:32>(v3021)
  t312 = extract<31:24>(v3021)
  t313 = extract<23:16>(v3021)
  t314 = extract<15:8>(v3021)
  t315 = extract<63:56>(v3034)
  t316 = extract<55:48>(v3034)
  t317 = extract<47:40>(v3034)
  t318 = extract<39:32>(v3034)
  t319 = extract<31:24>(v3034)
  t320 = extract<23:16>(v3034)
  t321 = extract<15:8>(v3034)
  t322 = extract<63:56>(v3049)
  t323 = extract<55:48>(v3049)
  t324 = extract<47:40>(v3049)
  t325 = extract<39:32>(v3049)
  t326 = extract<31:24>(v3049)
  t327 = extract<23:16>(v3049)
  t328 = extract<15:8>(v3049)
  t329 = extract<63:56>(v3465)
  t330 = extract<55:48>(v3465)
  t331 = extract<47:40>(v3465)
  t332 = extract<39:32>(v3465)
  t333 = extract<31:24>(v3465)
  t334 = extract<23:16>(v3465)
  t335 = extract<15:8>(v3465)
  t336 = extract<63:56>(v4290)
  t337 = extract<55:48>(v4290)
  t338 = extract<47:40>(v4290)
  t339 = extract<39:32>(v4290)
  t340 = extract<31:24>(v4290)
  t341 = extract<23:16>(v4290)
  t342 = extract<15:8>(v4290)
  t343 = extract<63:56>(v4330)
  t344 = extract<55:48>(v4330)
  t345 = extract<47:40>(v4330)
  t346 = extract<39:32>(v4330)
  t347 = extract<31:24>(v4330)
  t348 = extract<23:16>(v4330)
  t349 = extract<15:8>(v4330)
  t350 = extract<63:56>(v4410)
  t351 = extract<55:48>(v4410)
  t352 = extract<47:40>(v4410)
  t353 = extract<39:32>(v4410)
  t354 = extract<31:24>(v4410)
  t355 = extract<23:16>(v4410)
  t356 = extract<15:8>(v4410)
  t357 = (extract<31:0>(v4488) & 0x1)
  t358 = extract<63:56>(v4491)
  t359 = extract<55:48>(v4491)
  t360 = extract<47:40>(v4491)
  t361 = extract<39:32>(v4491)
  t362 = extract<31:24>(v4490)
  t363 = extract<23:16>(v4490)
  t364 = extract<15:8>(v4490)
  t365 = extract<63:56>(v4560)
  t366 = extract<55:48>(v4560)
  t367 = extract<47:40>(v4560)
  t368 = extract<39:32>(v4560)
  t369 = extract<31:24>(v4560)
  t370 = extract<23:16>(v4560)
  t371 = extract<15:8>(v4560)
  t372 = extract<63:56>(v5028)
  t373 = extract<55:48>(v5028)
  t374 = extract<47:40>(v5028)
  t375 = extract<39:32>(v5028)
  t376 = extract<31:24>(v5028)
  t377 = extract<23:16>(v5028)
  t378 = extract<15:8>(v5028)
  t379 = extract<63:56>(v5546)
  t380 = extract<55:48>(v5546)
  t381 = extract<47:40>(v5546)
  t382 = extract<39:32>(v5546)
  t383 = extract<31:24>(v5546)
  t384 = extract<23:16>(v5546)
  t385 = extract<15:8>(v5546)
  t386 = (0x460cf01 & extract<31:0>(v3049))
  t387 = extract<63:56>(v5554)
  t388 = extract<55:48>(v5554)
  t389 = extract<47:40>(v5554)
  t390 = extract<39:32>(v5554)
  t391 = extract<31:24>(v5554)
  t392 = extract<23:16>(v5554)
  t393 = extract<15:8>(v5554)
  t394 = extract<63:56>(v5630)
  t395 = extract<55:48>(v5630)
  t396 = extract<47:40>(v5630)
  t397 = extract<39:32>(v5630)
  t398 = extract<31:24>(v5630)
  t399 = extract<23:16>(v5630)
  t400 = extract<15:8>(v5630)
  t401 = (((v5691 == 0) ? 0x1 : 0x0) & 0x78)
  t402 = zext<?>(v5761)
  t403 = extract<63:56>(v5822)
  t404 = extract<55:48>(v5822)
  t405 = extract<47:40>(v5822)
  t406 = extract<39:32>(v5822)
  t407 = extract<31:24>(v5822)
  t408 = extract<23:16>(v5822)
  t409 = extract<15:8>(v5822)
  t410 = extract<63:56>(v5904)
  t411 = extract<55:48>(v5904)
  t412 = extract<47:40>(v5904)
  t413 = extract<39:32>(v5904)
  t414 = extract<31:24>(v5904)
  t415 = extract<23:16>(v5904)
  t416 = extract<15:8>(v5904)
  t417 = extract<63:56>(v5961)
  t418 = extract<55:48>(v5961)
  t419 = extract<47:40>(v5961)
  t420 = extract<39:32>(v5961)
  t421 = extract<31:24>(v5961)
  t422 = extract<23:16>(v5961)
  t423 = extract<15:8>(v5961)
  t424 = extract<63:56>(v6031)
  t425 = extract<55:48>(v6031)
  t426 = extract<47:40>(v6031)
  t427 = extract<39:32>(v6031)
  t428 = extract<31:24>(v6031)
  t429 = extract<23:16>(v6031)
  t430 = extract<15:8>(v6031)
  t431 = extract<63:56>(v5941)
  t432 = extract<55:48>(v5941)
  t433 = extract<47:40>(v5941)
  t434 = extract<39:32>(v5941)
  t435 = extract<31:24>(v5941)
  t436 = extract<23:16>(v5941)
  t437 = extract<15:8>(v5941)
  t438 = extract<63:56>(v6084)
  t439 = extract<55:48>(v6084)
  t440 = extract<47:40>(v6084)
  t441 = extract<39:32>(v6084)
  t442 = extract<31:24>(v6084)
  t443 = extract<23:16>(v6084)
  t444 = extract<15:8>(v6084)
  t445 = extract<63:56>(v6145)
  t446 = extract<55:48>(v6145)
  t447 = extract<47:40>(v6145)
  t448 = extract<39:32>(v6145)
  t449 = extract<31:24>(v6145)
  t450 = extract<23:16>(v6145)
  t451 = extract<15:8>(v6145)
  t452 = extract<63:56>(v6260)
  t453 = extract<55:48>(v6260)
  t454 = extract<47:40>(v6260)
  t455 = extract<39:32>(v6260)
  t456 = extract<31:24>(v6260)
  t457 = extract<23:16>(v6260)
  t458 = extract<15:8>(v6260)
  t459 = extract<63:56>(v6564)
  t460 = extract<55:48>(v6564)
  t461 = extract<47:40>(v6564)
  t462 = extract<39:32>(v6564)
  t463 = extract<31:24>(v6564)
  t464 = extract<23:16>(v6564)
  t465 = extract<15:8>(v6564)
  t466 = extract<63:56>(v6568)
  t467 = extract<55:48>(v6568)
  t468 = extract<47:40>(v6568)
  t469 = extract<39:32>(v6568)
  t470 = extract<31:24>(v6568)
  t471 = extract<23:16>(v6568)
  t472 = extract<15:8>(v6568)
  t473 = extract<63:56>(v6588)
  t474 = extract<55:48>(v6588)
  t475 = extract<47:40>(v6588)
  t476 = extract<39:32>(v6588)
  t477 = extract<31:24>(v6588)
  t478 = extract<23:16>(v6588)
  t479 = extract<15:8>(v6588)
  t480 = extract<63:56>(v6584)
  t481 = extract<55:48>(v6584)
  t482 = extract<47:40>(v6584)
  t483 = extract<39:32>(v6584)
  t484 = extract<31:24>(v6584)
  t485 = extract<23:16>(v6584)
  t486 = extract<15:8>(v6584)
  t487 = extract<63:56>(v6542)
  t488 = extract<55:48>(v6542)
  t489 = extract<47:40>(v6542)
  t490 = extract<39:32>(v6542)
  t491 = extract<31:24>(v6542)
  t492 = extract<23:16>(v6542)
  t493 = extract<15:8>(v6542)
  t494 = extract<63:56>(v6598)
  t495 = extract<55:48>(v6598)
  t496 = extract<47:40>(v6598)
  t497 = extract<39:32>(v6598)
  t498 = extract<31:24>(v6598)
  t499 = extract<23:16>(v6598)
  t500 = extract<15:8>(v6598)
  t501 = extract<63:56>(v6576)
  t502 = extract<55:48>(v6576)
  t503 = extract<47:40>(v6576)
  t504 = extract<39:32>(v6576)
  t505 = extract<31:24>(v6576)
  t506 = extract<23:16>(v6576)
  t507 = extract<15:8>(v6576)
  t508 = extract<63:56>(v6558)
  t509 = extract<55:48>(v6558)
  t510 = extract<47:40>(v6558)
  t511 = extract<39:32>(v6558)
  t512 = extract<31:24>(v6558)
  t513 = extract<23:16>(v6558)
  t514 = extract<15:8>(v6558)
  t515 = extract<63:56>(v6841)
  t516 = extract<55:48>(v6841)
  t517 = extract<47:40>(v6841)
  t518 = extract<39:32>(v6841)
  t519 = extract<31:24>(v6841)
  t520 = extract<23:16>(v6841)
  t521 = extract<15:8>(v6841)
  t522 = extract<63:56>(v6874)
  t523 = extract<55:48>(v6874)
  t524 = extract<47:40>(v6874)
  t525 = extract<39:32>(v6874)
  t526 = extract<31:24>(v6874)
  t527 = extract<23:16>(v6874)
  t528 = extract<15:8>(v6874)
  t529 = extract<63:56>(v6907)
  t530 = extract<55:48>(v6907)
  t531 = extract<47:40>(v6907)
  t532 = extract<39:32>(v6907)
  t533 = extract<31:24>(v6907)
  t534 = extract<23:16>(v6907)
  t535 = extract<15:8>(v6907)
  t536 = extract<7:0>(v6801)
  t537 = (0x2 * extract<7:0>(v6801))
  t538 = (0x3 * extract<7:0>(v6801))
  t539 = (0x4 * extract<7:0>(v6801))
  t540 = (0x5 * extract<7:0>(v6801))
  t541 = (0x6 * extract<7:0>(v6801))
  t542 = (0x7 * extract<7:0>(v6801))
  t543 = (0x8 * extract<7:0>(v6801))
  t544 = (0x9 * extract<7:0>(v6801))
  t545 = (0xa * extract<7:0>(v6801))
  t546 = (0xb * extract<7:0>(v6801))
  t547 = (0xc * extract<7:0>(v6801))
  t548 = (0xd * extract<7:0>(v6801))
  t549 = (0xe * extract<7:0>(v6801))
  t550 = (0xf * extract<7:0>(v6801))
  t551 = (0x10 * extract<7:0>(v6801))
  t552 = (0x11 * extract<7:0>(v6801))
  t553 = (0x12 * extract<7:0>(v6801))
  t554 = (0x13 * extract<7:0>(v6801))
  t555 = (0x14 * extract<7:0>(v6801))
  t556 = (0x15 * extract<7:0>(v6801))
  t557 = (0x16 * extract<7:0>(v6801))
  t558 = (0x17 * extract<7:0>(v6801))
  t559 = (0x18 * extract<7:0>(v6801))
  t560 = (0x19 * extract<7:0>(v6801))
  t561 = (0x1a * extract<7:0>(v6801))
  t562 = (0x1b * extract<7:0>(v6801))
  t563 = (0x1c * extract<7:0>(v6801))
  t564 = (0x1d * extract<7:0>(v6801))
  t565 = (0x1e * extract<7:0>(v6801))
  t566 = (0x1f * extract<7:0>(v6801))
  t567 = (0x20 * extract<7:0>(v6801))
  t568 = (0x21 * extract<7:0>(v6801))
  t569 = (0x22 * extract<7:0>(v6801))
  t570 = (0x23 * extract<7:0>(v6801))
  t571 = (0x24 * extract<7:0>(v6801))
  t572 = (0x25 * extract<7:0>(v6801))
  t573 = (0x26 * extract<7:0>(v6801))
  t574 = (0x27 * extract<7:0>(v6801))
  t575 = (0x28 * extract<7:0>(v6801))
  t576 = (0x29 * extract<7:0>(v6801))
  t577 = (0x2a * extract<7:0>(v6801))
  t578 = (0x2b * extract<7:0>(v6801))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18017ac2a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1813b709f: mov rbp, rsp
    rbp = v2770;

    // 0x1813b70a9: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1813b70b1: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1813b70ba: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1813b70c6: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1813b70d2: mov r9, qword ptr [r12 + 0x120]
    r9 = v2058;

    // 0x1813b70da: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1813b70e9: mov r8, rdx
    r8 = v2848;

    // 0x1813b70ec: sub r8, r9
    r8 = t1;

    // 0x1813b713f: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1813b7148: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1813b7157: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1813b7166: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x1813b7172: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1813b7181: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x1813b7190: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x1813b719f: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x1813b71a7: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x1813b71c3: mov rcx, rax
    rcx = v3062;

    // 0x1813b71d9: mov r10, r14
    r10 = v3101;

    // 0x1813b71e0: or r11, r10
    r11 = v3068;

    // 0x1813b71e3: mov r10, rax
    r10 = v3062;

    // 0x1813b7210: or r11, r14
    r11 = v3163;

    // 0x1813b7213: mov r14, rdx
    r14 = v2848;

    // 0x1813b7236: mov r8, rax
    r8 = v3062;

    // 0x1813b7252: mov r13, rax
    r13 = v3254;

    // 0x1813b7259: or r11, r13
    r11 = v3230;

    // 0x1813b7275: or r11, rax
    r11 = v3305;

    // 0x1813b7278: mov r13, rdx
    r13 = v2848;

    // 0x1813b7294: mov r8, rcx
    r8 = v3359;

    // 0x1813b729b: or r14, r8
    r14 = v3335;

    // 0x1813b72b6: or r14, rax
    r14 = v3416;

    // 0x1813b72b9: mov rax, rdx
    rax = v2848;

    // 0x1813b72d7: mov r10, r8
    r10 = v3461;

    // 0x1813b72da: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3049;

    // 0x1813b72f0: mov r11, rdi
    r11 = v2846;

    // 0x1813b72f3: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2995;

    // 0x1813b72fd: lea r8, [rax + r14]
    r8 = v3423;

    // 0x1813b7301: sub rcx, rax
    rcx = v3499;

    // 0x1813b7315: mov r14, r10
    r14 = v3463;

    // 0x1813b732e: mov rcx, rdi
    rcx = v3544;

    // 0x1813b734b: or r8, rcx
    r8 = v3557;

    // 0x1813b734e: mov rax, rdi
    rax = v3544;

    // 0x1813b7364: or r8, rax
    r8 = v3655;

    // 0x1813b7379: mov rcx, rax
    rcx = v3699;

    // 0x1813b738d: mov r15, r11
    r15 = v3487;

    // 0x1813b7396: sub rax, rcx
    rax = v3735;

    // 0x1813b73a6: mov r11, rcx
    r11 = v3753;

    // 0x1813b73b3: mov rax, rsi
    rax = v3047;

    // 0x1813b73b6: xor rax, r10
    rax = v3763;

    // 0x1813b73bd: mov rcx, rax
    rcx = v3774;

    // 0x1813b73c4: mov r9, rax
    r9 = v3774;

    // 0x1813b73db: mov rdx, rsi
    rdx = v3047;

    // 0x1813b73de: xor rdx, rax
    rdx = v3810;

    // 0x1813b73e5: mov rcx, rdx
    rcx = v3821;

    // 0x1813b73ec: mov rdi, rdx
    rdi = v3821;

    // 0x1813b740e: mov rdx, rsi
    rdx = v3047;

    // 0x1813b7411: xor rdx, rax
    rdx = v3872;

    // 0x1813b7418: mov rcx, rdx
    rcx = v3883;

    // 0x1813b741f: mov r10, rdx
    r10 = v3883;

    // 0x1813b7457: mov r9, rsi
    r9 = v3047;

    // 0x1813b745a: xor r9, rdx
    r9 = v3949;

    // 0x1813b7461: mov rcx, r9
    rcx = v3960;

    // 0x1813b7468: mov r10, r9
    r10 = v3960;

    // 0x1813b74a8: xor rsi, rax
    rsi = v4047;

    // 0x1813b74af: mov rcx, rsi
    rcx = v4056;

    // 0x1813b74b6: mov rdx, rsi
    rdx = v4056;

    // 0x1813b74e2: mov r10, rax
    r10 = v4117;

    // 0x1813b74f6: mov r8, qword ptr [rbp - 0x18]
    r8 = v2805;

    // 0x1813b74fa: mov rax, r8
    rax = v4139;

    // 0x1813b74fd: xor rax, r9
    rax = t2;

    // 0x1813b7500: imul rax, r9
    rax = t3;

    // 0x1813b7504: mov rcx, rax
    rcx = v4150;

    // 0x1813b7507: shr rcx, 0x3c
    rcx = t4;

    // 0x1813b750b: mov rdi, rax
    rdi = v4150;

    // 0x1813b750e: shr rdi, 0x20
    rdi = t5;

    // 0x1813b7512: shr rdi, cl
    rdi = t6;

    // 0x1813b7515: xor rdi, rax
    rdi = t7;

    // 0x1813b7522: mov rdx, r8
    rdx = v4139;

    // 0x1813b7525: xor rdx, rax
    rdx = t8;

    // 0x1813b7528: imul rdx, rax
    rdx = t9;

    // 0x1813b752c: mov rcx, rdx
    rcx = v4197;

    // 0x1813b752f: shr rcx, 0x3c
    rcx = t10;

    // 0x1813b7533: mov rsi, rdx
    rsi = v4197;

    // 0x1813b7536: shr rsi, 0x20
    rsi = t11;

    // 0x1813b753a: shr rsi, cl
    rsi = t12;

    // 0x1813b753d: imul rdi, r9
    rdi = t13;

    // 0x1813b7541: xor rsi, rdx
    rsi = t14;

    // 0x1813b7544: imul rsi, rax
    rsi = t15;

    // 0x1813b7548: xor rdi, rsi
    rdi = t16;

    // 0x1813b7555: mov rdx, r8
    rdx = v4139;

    // 0x1813b7558: xor rdx, rax
    rdx = t17;

    // 0x1813b755b: imul rdx, rax
    rdx = t18;

    // 0x1813b755f: mov rcx, rdx
    rcx = v4259;

    // 0x1813b7562: shr rcx, 0x3c
    rcx = t19;

    // 0x1813b7566: mov r9, rdx
    r9 = v4259;

    // 0x1813b7569: shr r9, 0x20
    r9 = t20;

    // 0x1813b756d: shr r9, cl
    r9 = t21;

    // 0x1813b757a: xor rcx, rdi
    rcx = t22;

    // 0x1813b757d: mov r11, rcx
    r11 = v4290;

    // 0x1813b7587: xor r9, rdx
    r9 = t23;

    // 0x1813b758a: imul r9, rax
    r9 = t24;

    // 0x1813b758e: xor r9, rsi
    r9 = t25;

    // 0x1813b759b: xor rax, r9
    rax = t26;

    // 0x1813b759e: mov r9, rax
    r9 = v4330;

    // 0x1813b75b2: mov rdx, r8
    rdx = v4139;

    // 0x1813b75b5: xor rdx, rax
    rdx = t27;

    // 0x1813b75b8: imul rdx, rax
    rdx = t28;

    // 0x1813b75bc: mov rcx, rdx
    rcx = v4361;

    // 0x1813b75bf: shr rcx, 0x3c
    rcx = t29;

    // 0x1813b75c3: mov rdi, rdx
    rdi = v4361;

    // 0x1813b75c6: shr rdi, 0x20
    rdi = t30;

    // 0x1813b75ca: shr rdi, cl
    rdi = t31;

    // 0x1813b75cd: xor rdi, rdx
    rdi = t32;

    // 0x1813b75d0: imul rdi, rax
    rdi = t33;

    // 0x1813b75d4: xor rdi, rsi
    rdi = t34;

    // 0x1813b75e1: xor rax, rdi
    rax = t35;

    // 0x1813b75e4: mov rdx, rax
    rdx = v4410;

    // 0x1813b7605: sub rdi, rbx
    rdi = v4456;

    // 0x1813b7608: imul rdi, rax
    rdi = v4458;

    // 0x1813b760c: mov rax, r9
    rax = v4337;

    // 0x1813b760f: or rax, r11
    rax = t36;

    // 0x1813b7612: or rax, rdx
    rax = t37;

    // 0x1813b761a: sete al
    rax = t38;

    // 0x1813b761d: and eax, ecx
    rax = t39;

    // 0x1813b761f: mov rdx, rax
    rdx = v4491;

    // 0x1813b7633: xor r8, rax
    r8 = t40;

    // 0x1813b7636: imul r8, rax
    r8 = t41;

    // 0x1813b763a: mov rcx, r8
    rcx = v4520;

    // 0x1813b763d: shr rcx, 0x3c
    rcx = t42;

    // 0x1813b7641: mov r9, r8
    r9 = v4520;

    // 0x1813b7644: shr r9, 0x20
    r9 = t43;

    // 0x1813b7648: shr r9, cl
    r9 = t44;

    // 0x1813b764b: xor r9, r8
    r9 = t45;

    // 0x1813b764e: imul r9, rax
    r9 = t46;

    // 0x1813b7652: xor r9, rsi
    r9 = t47;

    // 0x1813b7659: add rdi, rbx
    rdi = v4466;

    // 0x1813b765c: mov rax, r9
    rax = v4560;

    // 0x1813b765f: sub rax, rdi
    rax = t48;

    // 0x1813b7670: add r13, rax
    r13 = t49;

    // 0x1813b7673: imul r13, rdx
    r13 = t50;

    // 0x1813b7681: mov r9, qword ptr [rbp - 0x38]
    r9 = v2956;

    // 0x1813b7685: mov rsi, r9
    rsi = v4623;

    // 0x1813b7688: xor rsi, rdx
    rsi = t51;

    // 0x1813b768b: imul rsi, rdx
    rsi = t52;

    // 0x1813b768f: mov rcx, rsi
    rcx = v4634;

    // 0x1813b7692: shr rcx, 0x3c
    rcx = t53;

    // 0x1813b7696: mov rax, rsi
    rax = v4634;

    // 0x1813b7699: shr rax, 0x20
    rax = t54;

    // 0x1813b769d: shr rax, cl
    rax = t55;

    // 0x1813b76a0: add r13, rdi
    r13 = t56;

    // 0x1813b76a3: xor rax, rsi
    rax = t57;

    // 0x1813b76a6: imul rax, rdx
    rax = t58;

    // 0x1813b76b4: mov rsi, r9
    rsi = v4623;

    // 0x1813b76b7: mov r10, r9
    r10 = v4623;

    // 0x1813b76ba: xor rsi, rdx
    rsi = t59;

    // 0x1813b76bd: imul rsi, rdx
    rsi = t60;

    // 0x1813b76c1: mov rcx, rsi
    rcx = v4695;

    // 0x1813b76c4: shr rcx, 0x3c
    rcx = t61;

    // 0x1813b76c8: mov rdi, rsi
    rdi = v4695;

    // 0x1813b76cb: shr rdi, 0x20
    rdi = t62;

    // 0x1813b76cf: shr rdi, cl
    rdi = t63;

    // 0x1813b76d2: xor rdi, rsi
    rdi = t64;

    // 0x1813b76d5: imul rdi, rdx
    rdi = t65;

    // 0x1813b76d9: xor rdi, rax
    rdi = t66;

    // 0x1813b76e6: xor rdx, rdi
    rdx = t67;

    // 0x1813b76f3: xor r9, rdi
    r9 = t68;

    // 0x1813b76f6: imul r9, rdi
    r9 = t69;

    // 0x1813b76fa: mov rcx, r9
    rcx = v4760;

    // 0x1813b76fd: shr rcx, 0x3c
    rcx = t70;

    // 0x1813b7701: mov rsi, r9
    rsi = v4760;

    // 0x1813b7704: shr rsi, 0x20
    rsi = t71;

    // 0x1813b7708: shr rsi, cl
    rsi = t72;

    // 0x1813b770b: xor rsi, r9
    rsi = t73;

    // 0x1813b770e: imul rsi, rdi
    rsi = t74;

    // 0x1813b7712: xor rsi, rax
    rsi = t75;

    // 0x1813b771f: mov r9, r10
    r9 = v4686;

    // 0x1813b7722: mov r14, r10
    r14 = v4686;

    // 0x1813b7725: xor r9, rdi
    r9 = t76;

    // 0x1813b7728: imul r9, rdi
    r9 = t77;

    // 0x1813b772c: mov rcx, r9
    rcx = v4820;

    // 0x1813b772f: shr rcx, 0x3c
    rcx = t78;

    // 0x1813b7733: mov r11, r9
    r11 = v4820;

    // 0x1813b7736: shr r11, 0x20
    r11 = t79;

    // 0x1813b773a: shr r11, cl
    r11 = t80;

    // 0x1813b7747: xor rcx, rsi
    rcx = t81;

    // 0x1813b774a: or rcx, rdx
    rcx = t82;

    // 0x1813b774d: xor r11, r9
    r11 = t83;

    // 0x1813b7750: imul r11, rdi
    r11 = t84;

    // 0x1813b7754: xor r11, rax
    r11 = t85;

    // 0x1813b7761: xor rdx, r11
    rdx = t86;

    // 0x1813b7764: mov r10, r15
    r10 = v3725;

    // 0x1813b776e: mov r9, qword ptr [rbp - 0x10]
    r9 = v2888;

    // 0x1813b777f: sub r12, r13
    r12 = t87;

    // 0x1813b778f: or rdx, rcx
    rdx = t88;

    // 0x1813b7792: sete sil
    rsi = t89;

    // 0x1813b77a0: mov rdi, r14
    rdi = v4811;

    // 0x1813b77a3: xor rdi, rdx
    rdi = t90;

    // 0x1813b77a6: imul rdi, rdx
    rdi = t91;

    // 0x1813b77aa: mov rcx, rdi
    rcx = v4970;

    // 0x1813b77ad: shr rcx, 0x3c
    rcx = t92;

    // 0x1813b77b1: mov r8, rdi
    r8 = v4970;

    // 0x1813b77b4: shr r8, 0x20
    r8 = t93;

    // 0x1813b77b8: shr r8, cl
    r8 = t94;

    // 0x1813b77c2: xor r8, rdi
    r8 = t95;

    // 0x1813b77c5: imul r8, rdx
    r8 = t96;

    // 0x1813b77c9: xor r8, rax
    r8 = t97;

    // 0x1813b77d0: mov rax, r8
    rax = v5028;

    // 0x1813b77d3: sub rax, r13
    rax = t98;

    // 0x1813b77d6: sub rax, r12
    rax = v5048;

    // 0x1813b77e3: mov r8, qword ptr [rbp - 0x48]
    r8 = v3544;

    // 0x1813b77e7: mov rbx, r8
    rbx = v5066;

    // 0x1813b77ea: xor rbx, rsi
    rbx = v5064;

    // 0x1813b77f1: mov rcx, rbx
    rcx = v5077;

    // 0x1813b77f8: mov rdx, rbx
    rdx = v5077;

    // 0x1813b780c: add r11, rax
    r11 = t99;

    // 0x1813b7820: mov rbx, r8
    rbx = v5066;

    // 0x1813b7823: xor rbx, rsi
    rbx = v5127;

    // 0x1813b782a: mov rcx, rbx
    rcx = v5138;

    // 0x1813b7831: mov rdi, rbx
    rdi = v5138;

    // 0x1813b785c: mov rsi, r8
    rsi = v5066;

    // 0x1813b785f: xor rsi, rdx
    rsi = v5194;

    // 0x1813b7866: mov rcx, rsi
    rcx = v5205;

    // 0x1813b786d: mov r14, rsi
    r14 = v5205;

    // 0x1813b7895: mov r10, qword ptr [rbp - 0x98]
    r10 = v3463;

    // 0x1813b78a3: add rdx, r13
    rdx = v4663;

    // 0x1813b78b0: sub rsi, rdx
    rsi = t100;

    // 0x1813b78bb: mov r9, rax
    r9 = v5296;

    // 0x1813b78ce: mov rax, r8
    rax = v5066;

    // 0x1813b78d1: xor rax, r14
    rax = v5313;

    // 0x1813b78d8: mov rcx, rax
    rcx = v5324;

    // 0x1813b78df: mov r15, rax
    r15 = v5324;

    // 0x1813b7906: mov rax, qword ptr [rbp - 0x28]
    rax = v3699;

    // 0x1813b790a: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3671;

    // 0x1813b790e: lea rax, [rax + rcx]
    rax = v5397;

    // 0x1813b7912: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4016;

    // 0x1813b792b: xor r8, r10
    r8 = v5407;

    // 0x1813b7932: mov rcx, r8
    rcx = v5416;

    // 0x1813b7939: mov rax, r8
    rax = v5416;

    // 0x1813b7953: mov rcx, rax
    rcx = v5465;

    // 0x1813b7956: sub rcx, r13
    rcx = t101;

    // 0x1813b7959: sub rcx, r12
    rcx = v5474;

    // 0x1813b795c: sub rcx, r11
    rcx = v5482;

    // 0x1813b795f: sub rcx, rsi
    rcx = v5490;

    // 0x1813b796c: add rdi, rcx
    rdi = t102;

    // 0x1813b796f: add rdx, qword ptr [rbp - 0x50]
    rdx = t103;

    // 0x1813b7973: add rdx, rsi
    rdx = v5516;

    // 0x1813b7980: add rcx, rdx
    rcx = t104;

    // 0x1813b7987: add rcx, rdi
    rcx = v5534;

    // 0x1813b798a: mov rdi, rcx
    rdi = v5546;

    // 0x1813b7991: mov r11, qword ptr [rbp - 0x58]
    r11 = v3725;

    // 0x1813b79a4: and ecx, dword ptr [rbp - 0x40]
    rcx = t105;

    // 0x1813b79a7: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2818;

    // 0x1813b79ae: sub rcx, rdx
    rcx = t106;

    // 0x1813b79b1: mov rsi, r14
    rsi = v5447;

    // 0x1813b79b4: mov r8, r9
    r8 = v5302;

    // 0x1813b79bb: or rsi, r9
    rsi = v5302;

    // 0x1813b79c2: add rcx, rdx
    rcx = v5594;

    // 0x1813b79c5: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4410;

    // 0x1813b79c9: or rdx, qword ptr [rbp - 0x88]
    rdx = t107;

    // 0x1813b79d9: mov r13, qword ptr [rbp - 0x70]
    r13 = v4926;

    // 0x1813b79dd: or r13, qword ptr [rbp - 0x10]
    r13 = v4999;

    // 0x1813b79e8: or rdx, qword ptr [rbp - 0x90]
    rdx = t108;

    // 0x1813b79ef: mov r12, qword ptr [rbp - 0x18]
    r12 = v2673;

    // 0x1813b79fc: setne cl
    rcx = t109;

    // 0x1813b7a19: or cl, r9b
    rcx = t109;

    // 0x1813b7a1c: and cl, bl
    rcx = t110;

    // 0x1813b7a1e: mov rdi, r13
    rdi = v5670;

    // 0x1813b7a21: or rdi, r8
    rdi = v5606;

    // 0x1813b7a24: movzx r9d, cl
    r9 = t111;

    // 0x1813b7a28: or rdi, r9
    rdi = v5763;

    // 0x1813b7a2b: or r9, r13
    r9 = v5763;

    // 0x1813b7a2e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2956;

    // 0x1813b7a32: imul rcx, r9
    rcx = t112;

    // 0x1813b7a36: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v2982;

    // 0x1813b7a3d: xor rdx, rbx
    rdx = t113;

    // 0x1813b7a40: sub rdx, r15
    rdx = v5787;

    // 0x1813b7a43: sub rdx, rcx
    rdx = t114;

    // 0x1813b7a46: add rcx, r15
    rcx = v5781;

    // 0x1813b7a4d: add rdx, rcx
    rdx = v5810;

    // 0x1813b7a55: mov r10, qword ptr [rbp - 0xd8]
    r10 = v2969;

    // 0x1813b7a5c: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3034;

    // 0x1813b7a63: sub r10, rdx
    r10 = t115;

    // 0x1813b7a66: imul r10, r9
    r10 = t116;

    // 0x1813b7a77: sub rcx, rdx
    rcx = t117;

    // 0x1813b7a7a: add rdx, r10
    rdx = t118;

    // 0x1813b7a7d: sub rcx, r10
    rcx = t119;

    // 0x1813b7a8a: add r10, rcx
    r10 = t120;

    // 0x1813b7a91: add r10, rdx
    r10 = v5874;

    // 0x1813b7a9c: mov r8, qword ptr [rbp - 0x48]
    r8 = v3544;

    // 0x1813b7aa0: mov rdx, r8
    rdx = v5923;

    // 0x1813b7aa3: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3021;

    // 0x1813b7aaa: sub rdx, rcx
    rdx = t121;

    // 0x1813b7ab1: add rdx, rcx
    rdx = v5927;

    // 0x1813b7ab4: sub rcx, rbx
    rcx = t122;

    // 0x1813b7abb: add rcx, rbx
    rcx = v5785;

    // 0x1813b7adc: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3049;

    // 0x1813b7ae0: mov r11, rbx
    r11 = v6006;

    // 0x1813b7ae3: shr r11, cl
    r11 = t123;

    // 0x1813b7ae6: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3008;

    // 0x1813b7aed: sub r11, rcx
    r11 = t124;

    // 0x1813b7af4: add r11, rcx
    r11 = v6017;

    // 0x1813b7b07: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2844;

    // 0x1813b7b0e: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3062;

    // 0x1813b7b15: sub rcx, rdx
    rcx = v6061;

    // 0x1813b7b18: or rdi, r14
    rdi = v5765;

    // 0x1813b7b1b: imul rdi, rcx
    rdi = t125;

    // 0x1813b7b1f: add rdi, rdx
    rdi = v6080;

    // 0x1813b7b2a: mov rdx, rbx
    rdx = v6006;

    // 0x1813b7b2d: sub rdx, r8
    rdx = v6103;

    // 0x1813b7b30: imul rdx, r9
    rdx = t126;

    // 0x1813b7b34: sub r15, r8
    r15 = v5403;

    // 0x1813b7b37: sub r15, rdx
    r15 = t127;

    // 0x1813b7b3e: add r15, rdx
    r15 = v6113;

    // 0x1813b7b41: add r15, r8
    r15 = v6137;

    // 0x1813b7b56: add rcx, qword ptr [rbp - 0x20]
    rcx = t128;

    // 0x1813b7b5a: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4491;

    // 0x1813b7b61: imul rcx, r9
    rcx = t129;

    // 0x1813b7b65: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2792;

    // 0x1813b7b6c: sub r10, rcx
    r10 = t130;

    // 0x1813b7b79: add rdx, r10
    rdx = t131;

    // 0x1813b7b80: add rdx, rcx
    rdx = v6176;

    // 0x1813b7b83: sub rax, rdx
    rax = t132;

    // 0x1813b7b90: add rcx, rax
    rcx = t133;

    // 0x1813b7b93: add rdx, rsi
    rdx = t134;

    // 0x1813b7ba0: add rax, rdx
    rax = t135;

    // 0x1813b7ba7: add rax, rcx
    rax = v6248;

    // 0x1813b7bbc: add rax, qword ptr [rbp - 0x68]
    rax = t136;

    // 0x1813b7bc5: mov r11, qword ptr [rbp - 0xf8]
    r11 = v2831;

    // 0x1813b7bcc: mov rdx, rsi
    rdx = v6180;

    // 0x1813b7bdf: add rcx, rax
    rcx = v6307;

    // 0x1813b7bf4: mov rax, qword ptr [rbp - 0xb0]
    rax = v4117;

    // 0x1813b7c17: add rdx, rsi
    rdx = v6348;

    // 0x1813b7c1a: imul rdx, qword ptr [rbp - 0x30]
    rdx = v6350;

    // 0x1813b7c2f: imul rdi, r9
    rdi = t137;

    // 0x1813b7c33: sub rsi, rdi
    rsi = t138;

    // 0x1813b7c40: add rax, rsi
    rax = t139;

    // 0x1813b7c47: sub rsi, rax
    rsi = v6384;

    // 0x1813b7c54: add r9, rsi
    r9 = t140;

    // 0x1813b7c5c: sub rsi, r9
    rsi = v6406;

    // 0x1813b7c69: add r10, rsi
    r10 = t141;

    // 0x1813b7c70: add rcx, r11
    rcx = v6293;

    // 0x1813b7c76: add rcx, rdi
    rcx = t142;

    // 0x1813b7c79: add rcx, rax
    rcx = v6466;

    // 0x1813b7c7c: add rcx, r9
    rcx = v6474;

    // 0x1813b7c7f: add rcx, r10
    rcx = v6482;

    // 0x1813b7c82: add rcx, qword ptr [rbp - 0x28]
    rcx = t143;

    // 0x1813b7c90: add rax, rcx
    rax = t144;

    // 0x1813b7c9a: pop rbp
    rbp = v2057;

    // 0x1803c3a9b: mov rsp, r12
    rsp = v5693;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5630;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5822;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5904;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5961;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6031;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v5941;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6084;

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
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6145;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180059ef0: mov rdi, rcx
    rdi = v6556;

    // 0x180059f02: mov r9, rdx
    r9 = v6558;

    // 0x180059f05: imul r9, r8
    r9 = t145;

    // 0x180059f09: mov rdx, r9
    rdx = v6741;

    // 0x180059f0c: shr rdx, 0x20
    rdx = t146;

    // 0x180059f10: mov rcx, r9
    rcx = v6741;

    // 0x180059f13: shr rcx, 0x3c
    rcx = t147;

    // 0x180059f17: mov rax, rdx
    rax = v6747;

    // 0x180059f1a: shr rax, cl
    rax = t148;

    // 0x180059f27: xor rax, r9
    rax = t149;

    // 0x180059f2a: shr rdx, cl
    rdx = t150;

    // 0x180059f2d: imul rax, r8
    rax = t151;

    // 0x180059f31: mov r10, qword ptr [rsp + 0x28]
    r10 = v6558;

    // 0x180059f36: xor rax, r10
    rax = t152;

    // 0x180059f39: xor rdx, r9
    rdx = t153;

    // 0x180059f3c: imul rdx, r8
    rdx = t154;

    // 0x180059f40: xor rdx, r10
    rdx = t155;

    // 0x180059f4d: imul rcx, rdx
    rcx = t156;

    // 0x180059f5b: xor r8, r10
    r8 = t157;

    // 0x180059f5e: xor r8, rcx
    r8 = t158;

    // 0x180059f70: imul rcx, rdx
    rcx = t159;

    // 0x180059f7e: xor r8, r10
    r8 = t160;

    // 0x180059f81: xor r8, rcx
    r8 = t161;

    // 0x180059f93: imul rcx, rdx
    rcx = t162;

    // 0x180059fa1: xor r8, r10
    r8 = t163;

    // 0x180059fa4: xor r8, rcx
    r8 = t164;

    // 0x180059fb6: imul rcx, rdx
    rcx = t165;

    // 0x180059fc4: xor r12, rcx
    r12 = t166;

    // 0x180059fd1: imul rcx, rax
    rcx = t167;

    // 0x180059fdc: sub rbp, rcx
    rbp = t168;

    // 0x180059fe9: imul rcx, rax
    rcx = t169;

    // 0x180059ff4: sub rsi, rcx
    rsi = t170;

    // 0x18005a001: imul rcx, rax
    rcx = t171;

    // 0x18005a00c: sub rbx, rcx
    rbx = t172;

    // 0x18005a019: imul rcx, rax
    rcx = t173;

    // 0x18005a024: sub r14, rcx
    r14 = t174;

    // 0x18005a027: mov rcx, qword ptr [rdi + 0x10]
    rcx = 0x0;

    // 0x18005a02b: mov rdx, qword ptr [rsp + 0x28]
    rdx = v6558;

    // 0x18005a030: call rbp
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t175;
    *(uint8_t*)0x7fff001fee4e = t176;
    *(uint8_t*)0x7fff001fee4d = t177;
    *(uint8_t*)0x7fff001fee4c = t178;
    *(uint8_t*)0x7fff001fee4b = t179;
    *(uint8_t*)0x7fff001fee4a = t180;
    *(uint8_t*)0x7fff001fee49 = t181;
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
    *(uint8_t*)0x7fff001fee7f = t182;
    *(uint8_t*)0x7fff001fee7e = t183;
    *(uint8_t*)0x7fff001fee7d = t184;
    *(uint8_t*)0x7fff001fee7c = t185;
    *(uint8_t*)0x7fff001fee7b = t186;
    *(uint8_t*)0x7fff001fee7a = t187;
    *(uint8_t*)0x7fff001fee79 = t188;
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
    *(uint8_t*)0x7fff001fee27 = t189;
    *(uint8_t*)0x7fff001fee26 = t190;
    *(uint8_t*)0x7fff001fee25 = t191;
    *(uint8_t*)0x7fff001fee24 = t192;
    *(uint8_t*)0x7fff001fee23 = t193;
    *(uint8_t*)0x7fff001fee22 = t194;
    *(uint8_t*)0x7fff001fee21 = t195;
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
    *(uint8_t*)0x7fff001feebf = t196;
    *(uint8_t*)0x7fff001feebe = t197;
    *(uint8_t*)0x7fff001feebd = t198;
    *(uint8_t*)0x7fff001feebc = t199;
    *(uint8_t*)0x7fff001feebb = t200;
    *(uint8_t*)0x7fff001feeba = t201;
    *(uint8_t*)0x7fff001feeb9 = t202;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t203;
    *(uint8_t*)0x7fff001feec6 = t204;
    *(uint8_t*)0x7fff001feec5 = t205;
    *(uint8_t*)0x7fff001feec4 = t206;
    *(uint8_t*)0x7fff001feec3 = t207;
    *(uint8_t*)0x7fff001feec2 = t208;
    *(uint8_t*)0x7fff001feec1 = t209;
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
    *(uint8_t*)0x7fff001feee7 = t210;
    *(uint8_t*)0x7fff001feee6 = t211;
    *(uint8_t*)0x7fff001feee5 = t212;
    *(uint8_t*)0x7fff001feee4 = t213;
    *(uint8_t*)0x7fff001feee3 = t214;
    *(uint8_t*)0x7fff001feee2 = t215;
    *(uint8_t*)0x7fff001feee1 = t216;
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
    *(uint8_t*)0x7fff001feeff = t217;
    *(uint8_t*)0x7fff001feefe = t218;
    *(uint8_t*)0x7fff001feefd = t219;
    *(uint8_t*)0x7fff001feefc = t220;
    *(uint8_t*)0x7fff001feefb = t221;
    *(uint8_t*)0x7fff001feefa = t222;
    *(uint8_t*)0x7fff001feef9 = t223;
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
    *(uint8_t*)0x7fff001fef0f = t224;
    *(uint8_t*)0x7fff001fef0e = t225;
    *(uint8_t*)0x7fff001fef0d = t226;
    *(uint8_t*)0x7fff001fef0c = t227;
    *(uint8_t*)0x7fff001fef0b = t228;
    *(uint8_t*)0x7fff001fef0a = t229;
    *(uint8_t*)0x7fff001fef09 = t230;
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
    *(uint8_t*)0x7fff001fef37 = t231;
    *(uint8_t*)0x7fff001fef36 = t232;
    *(uint8_t*)0x7fff001fef35 = t233;
    *(uint8_t*)0x7fff001fef34 = t234;
    *(uint8_t*)0x7fff001fef33 = t235;
    *(uint8_t*)0x7fff001fef32 = t236;
    *(uint8_t*)0x7fff001fef31 = t237;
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
    *(uint8_t*)0x7fff001fef67 = t238;
    *(uint8_t*)0x7fff001fef66 = t239;
    *(uint8_t*)0x7fff001fef65 = t240;
    *(uint8_t*)0x7fff001fef64 = t241;
    *(uint8_t*)0x7fff001fef63 = t242;
    *(uint8_t*)0x7fff001fef62 = t243;
    *(uint8_t*)0x7fff001fef61 = t244;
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
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t245;
    *(uint8_t*)0x7fff001fef7e = t246;
    *(uint8_t*)0x7fff001fef7d = t247;
    *(uint8_t*)0x7fff001fef7c = t248;
    *(uint8_t*)0x7fff001fef7b = t249;
    *(uint8_t*)0x7fff001fef7a = t250;
    *(uint8_t*)0x7fff001fef79 = t251;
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
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t252;
    *(uint8_t*)0x7fff001fefbe = t253;
    *(uint8_t*)0x7fff001fefbd = t254;
    *(uint8_t*)0x7fff001fefbc = t255;
    *(uint8_t*)0x7fff001fefbb = t256;
    *(uint8_t*)0x7fff001fefba = t257;
    *(uint8_t*)0x7fff001fefb9 = t258;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c7f3e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18017ac3b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18017ac4c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1813b709e: push rbp
    *(uint8_t*)0x7fff001fee37 = t252;
    *(uint8_t*)0x7fff001fee36 = t253;
    *(uint8_t*)0x7fff001fee35 = t254;
    *(uint8_t*)0x7fff001fee34 = t255;
    *(uint8_t*)0x7fff001fee33 = t256;
    *(uint8_t*)0x7fff001fee32 = t257;
    *(uint8_t*)0x7fff001fee31 = t258;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1813b70ad: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x3c;
    *(uint8_t*)0x7fff001fede6 = 0x7c;
    *(uint8_t*)0x7fff001fede5 = 0xe0;
    *(uint8_t*)0x7fff001fede4 = 0xe7;
    *(uint8_t*)0x7fff001fede3 = 0x8;
    *(uint8_t*)0x7fff001fede2 = 0x43;
    *(uint8_t*)0x7fff001fede1 = 0xa9;
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x1813b70b6: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t259;
    *(uint8_t*)0x7fff001fee1e = t260;
    *(uint8_t*)0x7fff001fee1d = t261;
    *(uint8_t*)0x7fff001fee1c = t262;
    *(uint8_t*)0x7fff001fee1b = t263;
    *(uint8_t*)0x7fff001fee1a = t264;
    *(uint8_t*)0x7fff001fee19 = t265;
    *(uint64_t*)0x7fff001fee18 = v2805;

    // 0x1813b70bf: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t266;
    *(uint8_t*)0x7fff001fed7e = t267;
    *(uint8_t*)0x7fff001fed7d = t268;
    *(uint8_t*)0x7fff001fed7c = t269;
    *(uint8_t*)0x7fff001fed7b = t270;
    *(uint8_t*)0x7fff001fed7a = t271;
    *(uint8_t*)0x7fff001fed79 = t272;
    *(uint64_t*)0x7fff001fed78 = v2818;

    // 0x1813b70cb: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x7f;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xb6;
    *(uint64_t*)0x7fff001fed38 = v2831;

    // 0x1813b70ef: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t273;
    *(uint8_t*)0x7fff001fed4e = t274;
    *(uint8_t*)0x7fff001fed4d = t275;
    *(uint8_t*)0x7fff001fed4c = t276;
    *(uint8_t*)0x7fff001fed4b = t277;
    *(uint8_t*)0x7fff001fed4a = t278;
    *(uint8_t*)0x7fff001fed49 = t279;
    *(uint64_t*)0x7fff001fed48 = v2844;

    // 0x1813b7102: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xd3767dc4811cae62;

    // 0x1813b7108: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2888;

    // 0x1813b7118: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x46b754a85f1c362;

    // 0x1813b711f: mov dword ptr [rbp - 0x20], esi
    *(uint32_t*)0x7fff001fee10 = 0x1;

    // 0x1813b712c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x46b754a85f1c361;

    // 0x1813b7132: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1813b7144: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t280;
    *(uint8_t*)0x7fff001fedfe = t281;
    *(uint8_t*)0x7fff001fedfd = t282;
    *(uint8_t*)0x7fff001fedfc = t283;
    *(uint8_t*)0x7fff001fedfb = t284;
    *(uint8_t*)0x7fff001fedfa = t285;
    *(uint8_t*)0x7fff001fedf9 = t286;
    *(uint64_t*)0x7fff001fedf8 = v2956;

    // 0x1813b7150: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t287;
    *(uint8_t*)0x7fff001fed5e = t288;
    *(uint8_t*)0x7fff001fed5d = t289;
    *(uint8_t*)0x7fff001fed5c = t290;
    *(uint8_t*)0x7fff001fed5b = t291;
    *(uint8_t*)0x7fff001fed5a = t292;
    *(uint8_t*)0x7fff001fed59 = t293;
    *(uint64_t*)0x7fff001fed58 = v2969;

    // 0x1813b715f: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t294;
    *(uint8_t*)0x7fff001fed6e = t295;
    *(uint8_t*)0x7fff001fed6d = t296;
    *(uint8_t*)0x7fff001fed6c = t297;
    *(uint8_t*)0x7fff001fed6b = t298;
    *(uint8_t*)0x7fff001fed6a = t299;
    *(uint8_t*)0x7fff001fed69 = t300;
    *(uint64_t*)0x7fff001fed68 = v2982;

    // 0x1813b716e: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2995;

    // 0x1813b717a: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t301;
    *(uint8_t*)0x7fff001fed46 = t302;
    *(uint8_t*)0x7fff001fed45 = t303;
    *(uint8_t*)0x7fff001fed44 = t304;
    *(uint8_t*)0x7fff001fed43 = t305;
    *(uint8_t*)0x7fff001fed42 = t306;
    *(uint8_t*)0x7fff001fed41 = t307;
    *(uint64_t*)0x7fff001fed40 = v3008;

    // 0x1813b7189: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t308;
    *(uint8_t*)0x7fff001fed56 = t309;
    *(uint8_t*)0x7fff001fed55 = t310;
    *(uint8_t*)0x7fff001fed54 = t311;
    *(uint8_t*)0x7fff001fed53 = t312;
    *(uint8_t*)0x7fff001fed52 = t313;
    *(uint8_t*)0x7fff001fed51 = t314;
    *(uint64_t*)0x7fff001fed50 = v3021;

    // 0x1813b7198: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t315;
    *(uint8_t*)0x7fff001fed66 = t316;
    *(uint8_t*)0x7fff001fed65 = t317;
    *(uint8_t*)0x7fff001fed64 = t318;
    *(uint8_t*)0x7fff001fed63 = t319;
    *(uint8_t*)0x7fff001fed62 = t320;
    *(uint8_t*)0x7fff001fed61 = t321;
    *(uint64_t*)0x7fff001fed60 = v3034;

    // 0x1813b71af: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t322;
    *(uint8_t*)0x7fff001fedf6 = t323;
    *(uint8_t*)0x7fff001fedf5 = t324;
    *(uint8_t*)0x7fff001fedf4 = t325;
    *(uint8_t*)0x7fff001fedf3 = t326;
    *(uint8_t*)0x7fff001fedf2 = t327;
    *(uint8_t*)0x7fff001fedf1 = t328;
    *(uint64_t*)0x7fff001fedf0 = v3049;

    // 0x1813b71cd: cmp r11d, 0x40
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b71ea: test r14d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b722e: mov dword ptr [r14 + r11], r13d
    *(uint8_t*)0x43 = 0x0;
    *(uint8_t*)0x42 = 0x0;
    *(uint8_t*)0x41 = 0x0;
    *(uint8_t*)0x40 = 0x1;
    *(uint32_t*)0x40 = 0x1;

    // 0x1813b7239: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3062;

    // 0x1813b7246: cmp r11d, 0x48
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b725c: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b728b: cmp r14d, 0x50
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b729e: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b72d0: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb033f627606d0052;

    // 0x1813b72de: mov qword ptr [r13 + r11], rcx
    *(uint8_t*)0x4f = t329;
    *(uint8_t*)0x4e = t330;
    *(uint8_t*)0x4d = t331;
    *(uint8_t*)0x4c = t332;
    *(uint8_t*)0x4b = t333;
    *(uint8_t*)0x4a = t334;
    *(uint8_t*)0x49 = t335;
    *(uint64_t*)0x48 = v3465;

    // 0x1813b7318: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3463;

    // 0x1813b7331: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3544;

    // 0x1813b733f: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x8;

    // 0x1813b7355: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1813b7371: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3671;

    // 0x1813b737c: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3699;

    // 0x1813b748d: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4016;

    // 0x1813b74d4: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x8db795d9fab4c2f;

    // 0x1813b74e5: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4117;

    // 0x1813b7580: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t336;
    *(uint8_t*)0x7fff001feda6 = t337;
    *(uint8_t*)0x7fff001feda5 = t338;
    *(uint8_t*)0x7fff001feda4 = t339;
    *(uint8_t*)0x7fff001feda3 = t340;
    *(uint8_t*)0x7fff001feda2 = t341;
    *(uint8_t*)0x7fff001feda1 = t342;
    *(uint64_t*)0x7fff001feda0 = v4290;

    // 0x1813b75a1: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t343;
    *(uint8_t*)0x7fff001fedae = t344;
    *(uint8_t*)0x7fff001fedad = t345;
    *(uint8_t*)0x7fff001fedac = t346;
    *(uint8_t*)0x7fff001fedab = t347;
    *(uint8_t*)0x7fff001fedaa = t348;
    *(uint8_t*)0x7fff001feda9 = t349;
    *(uint64_t*)0x7fff001feda8 = v4330;

    // 0x1813b75e7: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t350;
    *(uint8_t*)0x7fff001fedb6 = t351;
    *(uint8_t*)0x7fff001fedb5 = t352;
    *(uint8_t*)0x7fff001fedb4 = t353;
    *(uint8_t*)0x7fff001fedb3 = t354;
    *(uint8_t*)0x7fff001fedb2 = t355;
    *(uint8_t*)0x7fff001fedb1 = t356;
    *(uint64_t*)0x7fff001fedb0 = v4410;

    // 0x1813b75f7: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4438;

    // 0x1813b761d: and eax, ecx
    *(bytes<0>*)<sym> = t357;

    // 0x1813b7622: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t358;
    *(uint8_t*)0x7fff001fed8e = t359;
    *(uint8_t*)0x7fff001fed8d = t360;
    *(uint8_t*)0x7fff001fed8c = t361;
    *(uint8_t*)0x7fff001fed8b = t362;
    *(uint8_t*)0x7fff001fed8a = t363;
    *(uint8_t*)0x7fff001fed89 = t364;
    *(uint64_t*)0x7fff001fed88 = v4491;

    // 0x1813b7655: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t365;
    *(uint8_t*)0x7fff001fee16 = t366;
    *(uint8_t*)0x7fff001fee15 = t367;
    *(uint8_t*)0x7fff001fee14 = t368;
    *(uint8_t*)0x7fff001fee13 = t369;
    *(uint8_t*)0x7fff001fee12 = t370;
    *(uint8_t*)0x7fff001fee11 = t371;
    *(uint64_t*)0x7fff001fee10 = v4560;

    // 0x1813b7662: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x7f;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x1f;
    *(uint8_t*)0x7fff001fee19 = 0xee;
    *(uint64_t*)0x7fff001fee18 = v2673;

    // 0x1813b7767: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x67;
    *(uint8_t*)0x7fff001fedde = 0x17;
    *(uint8_t*)0x7fff001feddd = 0x1;
    *(uint8_t*)0x7fff001feddc = 0xf9;
    *(uint8_t*)0x7fff001feddb = 0xb;
    *(uint8_t*)0x7fff001fedda = 0x50;
    *(uint8_t*)0x7fff001fedd9 = 0x6c;
    *(uint64_t*)0x7fff001fedd8 = v3725;

    // 0x1813b7785: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4926;

    // 0x1813b77be: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4999;

    // 0x1813b77cc: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t372;
    *(uint8_t*)0x7fff001fedce = t373;
    *(uint8_t*)0x7fff001fedcd = t374;
    *(uint8_t*)0x7fff001fedcc = t375;
    *(uint8_t*)0x7fff001fedcb = t376;
    *(uint8_t*)0x7fff001fedca = t377;
    *(uint8_t*)0x7fff001fedc9 = t378;
    *(uint64_t*)0x7fff001fedc8 = v5028;

    // 0x1813b7903: cmp r15, rax
    *(bytes<0>*)<sym> = 0x874b4e8cf814e1b6;

    // 0x1813b798d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t379;
    *(uint8_t*)0x7fff001fee0e = t380;
    *(uint8_t*)0x7fff001fee0d = t381;
    *(uint8_t*)0x7fff001fee0c = t382;
    *(uint8_t*)0x7fff001fee0b = t383;
    *(uint8_t*)0x7fff001fee0a = t384;
    *(uint8_t*)0x7fff001fee09 = t385;
    *(uint64_t*)0x7fff001fee08 = v5546;

    // 0x1813b79a4: and ecx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t386;

    // 0x1813b79b7: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5302;

    // 0x1813b79d5: sub qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t280;
    *(uint8_t*)0x7fff001fedfe = t281;
    *(uint8_t*)0x7fff001fedfd = t282;
    *(uint8_t*)0x7fff001fedfc = t283;
    *(uint8_t*)0x7fff001fedfb = t284;
    *(uint8_t*)0x7fff001fedfa = t285;
    *(uint8_t*)0x7fff001fedf9 = t286;
    *(uint64_t*)0x7fff001fedf8 = v2956;

    // 0x1813b79f3: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t387;
    *(uint8_t*)0x7fff001fee46 = t388;
    *(uint8_t*)0x7fff001fee45 = t389;
    *(uint8_t*)0x7fff001fee44 = t390;
    *(uint8_t*)0x7fff001fee43 = t391;
    *(uint8_t*)0x7fff001fee42 = t392;
    *(uint8_t*)0x7fff001fee41 = t393;
    *(uint64_t*)0x7fff001fee40 = v5554;

    // 0x1813b79f7: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t394;
    *(uint8_t*)0x7fff001fee7e = t395;
    *(uint8_t*)0x7fff001fee7d = t396;
    *(uint8_t*)0x7fff001fee7c = t397;
    *(uint8_t*)0x7fff001fee7b = t398;
    *(uint8_t*)0x7fff001fee7a = t399;
    *(uint8_t*)0x7fff001fee79 = t400;
    *(uint64_t*)0x7fff001fee78 = v5630;

    // 0x1813b7a24: movzx r9d, cl
    *(bytes<0>*)<sym> = t401;
    *(bytes<0>*)<sym> = t402;

    // 0x1813b7a50: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t403;
    *(uint8_t*)0x7fff001feebe = t404;
    *(uint8_t*)0x7fff001feebd = t405;
    *(uint8_t*)0x7fff001feebc = t406;
    *(uint8_t*)0x7fff001feebb = t407;
    *(uint8_t*)0x7fff001feeba = t408;
    *(uint8_t*)0x7fff001feeb9 = t409;
    *(uint64_t*)0x7fff001feeb8 = v5822;

    // 0x1813b7a94: mov qword ptr [r12 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t410;
    *(uint8_t*)0x7fff001feec6 = t411;
    *(uint8_t*)0x7fff001feec5 = t412;
    *(uint8_t*)0x7fff001feec4 = t413;
    *(uint8_t*)0x7fff001feec3 = t414;
    *(uint8_t*)0x7fff001feec2 = t415;
    *(uint8_t*)0x7fff001feec1 = t416;
    *(uint64_t*)0x7fff001feec0 = v5904;

    // 0x1813b7abe: mov qword ptr [r12 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t417;
    *(uint8_t*)0x7fff001feee6 = t418;
    *(uint8_t*)0x7fff001feee5 = t419;
    *(uint8_t*)0x7fff001feee4 = t420;
    *(uint8_t*)0x7fff001feee3 = t421;
    *(uint8_t*)0x7fff001feee2 = t422;
    *(uint8_t*)0x7fff001feee1 = t423;
    *(uint64_t*)0x7fff001feee0 = v5961;

    // 0x1813b7af7: mov qword ptr [r12 + 0xc8], r11
    *(uint8_t*)0x7fff001fef0f = t424;
    *(uint8_t*)0x7fff001fef0e = t425;
    *(uint8_t*)0x7fff001fef0d = t426;
    *(uint8_t*)0x7fff001fef0c = t427;
    *(uint8_t*)0x7fff001fef0b = t428;
    *(uint8_t*)0x7fff001fef0a = t429;
    *(uint8_t*)0x7fff001fef09 = t430;
    *(uint64_t*)0x7fff001fef08 = v6031;

    // 0x1813b7aff: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t431;
    *(uint8_t*)0x7fff001fef36 = t432;
    *(uint8_t*)0x7fff001fef35 = t433;
    *(uint8_t*)0x7fff001fef34 = t434;
    *(uint8_t*)0x7fff001fef33 = t435;
    *(uint8_t*)0x7fff001fef32 = t436;
    *(uint8_t*)0x7fff001fef31 = t437;
    *(uint64_t*)0x7fff001fef30 = v5941;

    // 0x1813b7b22: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t438;
    *(uint8_t*)0x7fff001fef66 = t439;
    *(uint8_t*)0x7fff001fef65 = t440;
    *(uint8_t*)0x7fff001fef64 = t441;
    *(uint8_t*)0x7fff001fef63 = t442;
    *(uint8_t*)0x7fff001fef62 = t443;
    *(uint8_t*)0x7fff001fef61 = t444;
    *(uint64_t*)0x7fff001fef60 = v6084;

    // 0x1813b7b44: mov qword ptr [r12 + 0x178], r15
    *(uint8_t*)0x7fff001fefbf = t445;
    *(uint8_t*)0x7fff001fefbe = t446;
    *(uint8_t*)0x7fff001fefbd = t447;
    *(uint8_t*)0x7fff001fefbc = t448;
    *(uint8_t*)0x7fff001fefbb = t449;
    *(uint8_t*)0x7fff001fefba = t450;
    *(uint8_t*)0x7fff001fefb9 = t451;
    *(uint64_t*)0x7fff001fefb8 = v6145;

    // 0x1813b7baa: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t452;
    *(uint8_t*)0x7fff001fefde = t453;
    *(uint8_t*)0x7fff001fefdd = t454;
    *(uint8_t*)0x7fff001fefdc = t455;
    *(uint8_t*)0x7fff001fefdb = t456;
    *(uint8_t*)0x7fff001fefda = t457;
    *(uint8_t*)0x7fff001fefd9 = t458;
    *(uint64_t*)0x7fff001fefd8 = v6260;

    // 0x1813b7be2: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6315;

    // 0x1803c3a9e: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x3a;
    *(uint64_t*)0x7fff001fee38 = 0x1803c3aa3;

    // 0x1803c3aab: call 0x180059ee0
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x3a;
    *(uint64_t*)0x7fff001feff8 = 0x1803c3ab0;

    // 0x180059ee0: push r15
    *(uint8_t*)0x7fff001feff7 = t459;
    *(uint8_t*)0x7fff001feff6 = t460;
    *(uint8_t*)0x7fff001feff5 = t461;
    *(uint8_t*)0x7fff001feff4 = t462;
    *(uint8_t*)0x7fff001feff3 = t463;
    *(uint8_t*)0x7fff001feff2 = t464;
    *(uint8_t*)0x7fff001feff1 = t465;
    *(uint64_t*)0x7fff001feff0 = v6564;

    // 0x180059ee2: push r14
    *(uint8_t*)0x7fff001fefef = t466;
    *(uint8_t*)0x7fff001fefee = t467;
    *(uint8_t*)0x7fff001fefed = t468;
    *(uint8_t*)0x7fff001fefec = t469;
    *(uint8_t*)0x7fff001fefeb = t470;
    *(uint8_t*)0x7fff001fefea = t471;
    *(uint8_t*)0x7fff001fefe9 = t472;
    *(uint64_t*)0x7fff001fefe8 = v6568;

    // 0x180059ee4: push r13
    *(uint8_t*)0x7fff001fefe7 = t473;
    *(uint8_t*)0x7fff001fefe6 = t474;
    *(uint8_t*)0x7fff001fefe5 = t475;
    *(uint8_t*)0x7fff001fefe4 = t476;
    *(uint8_t*)0x7fff001fefe3 = t477;
    *(uint8_t*)0x7fff001fefe2 = t478;
    *(uint8_t*)0x7fff001fefe1 = t479;
    *(uint64_t*)0x7fff001fefe0 = v6588;

    // 0x180059ee6: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6578;

    // 0x180059ee8: push rsi
    *(uint8_t*)0x7fff001fefd7 = t480;
    *(uint8_t*)0x7fff001fefd6 = t481;
    *(uint8_t*)0x7fff001fefd5 = t482;
    *(uint8_t*)0x7fff001fefd4 = t483;
    *(uint8_t*)0x7fff001fefd3 = t484;
    *(uint8_t*)0x7fff001fefd2 = t485;
    *(uint8_t*)0x7fff001fefd1 = t486;
    *(uint64_t*)0x7fff001fefd0 = v6584;

    // 0x180059ee9: push rdi
    *(uint8_t*)0x7fff001fefcf = t487;
    *(uint8_t*)0x7fff001fefce = t488;
    *(uint8_t*)0x7fff001fefcd = t489;
    *(uint8_t*)0x7fff001fefcc = t490;
    *(uint8_t*)0x7fff001fefcb = t491;
    *(uint8_t*)0x7fff001fefca = t492;
    *(uint8_t*)0x7fff001fefc9 = t493;
    *(uint64_t*)0x7fff001fefc8 = v6542;

    // 0x180059eea: push rbp
    *(uint8_t*)0x7fff001fefc7 = t494;
    *(uint8_t*)0x7fff001fefc6 = t495;
    *(uint8_t*)0x7fff001fefc5 = t496;
    *(uint8_t*)0x7fff001fefc4 = t497;
    *(uint8_t*)0x7fff001fefc3 = t498;
    *(uint8_t*)0x7fff001fefc2 = t499;
    *(uint8_t*)0x7fff001fefc1 = t500;
    *(uint64_t*)0x7fff001fefc0 = v6598;

    // 0x180059eeb: push rbx
    *(uint8_t*)0x7fff001fefbf = t501;
    *(uint8_t*)0x7fff001fefbe = t502;
    *(uint8_t*)0x7fff001fefbd = t503;
    *(uint8_t*)0x7fff001fefbc = t504;
    *(uint8_t*)0x7fff001fefbb = t505;
    *(uint8_t*)0x7fff001fefba = t506;
    *(uint8_t*)0x7fff001fefb9 = t507;
    *(uint64_t*)0x7fff001fefb8 = v6576;

    // 0x180059efd: mov qword ptr [rsp + 0x28], rdx
    *(uint8_t*)0x7fff001fef9f = t508;
    *(uint8_t*)0x7fff001fef9e = t509;
    *(uint8_t*)0x7fff001fef9d = t510;
    *(uint8_t*)0x7fff001fef9c = t511;
    *(uint8_t*)0x7fff001fef9b = t512;
    *(uint8_t*)0x7fff001fef9a = t513;
    *(uint8_t*)0x7fff001fef99 = t514;
    *(uint64_t*)0x7fff001fef98 = v6558;

    // 0x180059f1d: cmp byte ptr [rdi + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180059f61: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fefb7 = t515;
    *(uint8_t*)0x7fff001fefb6 = t516;
    *(uint8_t*)0x7fff001fefb5 = t517;
    *(uint8_t*)0x7fff001fefb4 = t518;
    *(uint8_t*)0x7fff001fefb3 = t519;
    *(uint8_t*)0x7fff001fefb2 = t520;
    *(uint8_t*)0x7fff001fefb1 = t521;
    *(uint64_t*)0x7fff001fefb0 = v6841;

    // 0x180059f84: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fefaf = t522;
    *(uint8_t*)0x7fff001fefae = t523;
    *(uint8_t*)0x7fff001fefad = t524;
    *(uint8_t*)0x7fff001fefac = t525;
    *(uint8_t*)0x7fff001fefab = t526;
    *(uint8_t*)0x7fff001fefaa = t527;
    *(uint8_t*)0x7fff001fefa9 = t528;
    *(uint64_t*)0x7fff001fefa8 = v6874;

    // 0x180059fa7: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fefa7 = t529;
    *(uint8_t*)0x7fff001fefa6 = t530;
    *(uint8_t*)0x7fff001fefa5 = t531;
    *(uint8_t*)0x7fff001fefa4 = t532;
    *(uint8_t*)0x7fff001fefa3 = t533;
    *(uint8_t*)0x7fff001fefa2 = t534;
    *(uint8_t*)0x7fff001fefa1 = t535;
    *(uint64_t*)0x7fff001fefa0 = v6907;

    // 0x18005a030: call rbp
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x5;
    *(uint8_t*)0x7fff001fef69 = 0xa0;
    *(uint64_t*)0x7fff001fef68 = 0x18005a032;

    // 0x558cd043756a5b74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x558cd043756a5b76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x558cd043756a5b78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x558cd043756a5b7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x558cd043756a5b7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x558cd043756a5b7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x558cd043756a5b80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x558cd043756a5b82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x558cd043756a5b84: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x558cd043756a5b86: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x558cd043756a5b88: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x558cd043756a5b8a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x558cd043756a5b8c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x558cd043756a5b8e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x558cd043756a5b90: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x558cd043756a5b92: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x558cd043756a5b94: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x558cd043756a5b96: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x558cd043756a5b98: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x558cd043756a5b9a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x558cd043756a5b9c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x558cd043756a5b9e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x558cd043756a5ba0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x558cd043756a5ba2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x558cd043756a5ba4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x558cd043756a5ba6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x558cd043756a5ba8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x558cd043756a5baa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x558cd043756a5bac: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x558cd043756a5bae: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x558cd043756a5bb0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x558cd043756a5bb2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x558cd043756a5bb4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x558cd043756a5bb6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x558cd043756a5bb8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x558cd043756a5bba: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x558cd043756a5bbc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x558cd043756a5bbe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x558cd043756a5bc0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x558cd043756a5bc2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x558cd043756a5bc4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x558cd043756a5bc6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x558cd043756a5bc8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;
```
