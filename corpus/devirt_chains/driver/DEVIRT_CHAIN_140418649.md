# Devirtualized pseudocode — chain driver_140418649

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140418649` |
| seed | `0x80c6b32492cc9f04` |
| insns_emulated | `1333` |
| expected_insns | `1188` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1169 |
| raw mem_writes | 1678 |
| stmts after lifting | 2847 |
| constant-only writes before fold | 1683 |
| constant-only writes after fold  | 1683 |
| byte-stores coalesced | 164 |
| stmts killed by DCE | 947 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x284e605932263a14
   r13 = 0x0
   rsp = 0x7fff001fee00
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v3000 - v2934)
    t2 = (v2934 - v2978)
    t3 = (v3257 + v3010)
    t4 = (v3284 - v3282)
    t5 = (v3282 - v2978)
    t6 = (v3302 + v3294)
    t7 = (v3314 - v2978)
    t8 = (v3339 + v3327)
    t9 = (v3354 + v3346)
   t10 = (v3769 - v3771)
   t11 = (v3773 - v3762)
   t12 = (v3789 + v3781)
   t13 = (v3762 + v3327)
   t14 = (v3807 + v3799)
   t15 = (v3809 + v3817)
   t16 = (v3858 + v3771)
   t17 = (v3889 - v3876)
   t18 = (v4228 ^ v4226)
   t19 = (v4230 * v4226)
   t20 = (v4241 >> 0x3c)
   t21 = (v4250 >> 0x20)
   t22 = (v4252 >> (zext<64>(extract<7:0>(v4243)) & 0x3f))
   t23 = (v4268 ^ v4266)
   t24 = (v4270 * v4266)
   t25 = (v4281 >> 0x3c)
   t26 = (v4290 >> 0x20)
   t27 = (v4292 >> (zext<64>(extract<7:0>(v4283)) & 0x3f))
   t28 = (v4259 ^ v4237)
   t29 = (v4306 * v4226)
   t30 = (v4299 ^ v4277)
   t31 = (v4317 * v4266)
   t32 = (v4330 ^ v4328)
   t33 = (v4332 * v4328)
   t34 = (v4343 >> 0x3c)
   t35 = (v4352 >> 0x20)
   t36 = (v4354 >> (zext<64>(extract<7:0>(v4345)) & 0x3f))
   t37 = (v4361 ^ v4339)
   t38 = (v4368 * v4328)
   t39 = (v4375 ^ v4313)
   t40 = (v4388 ^ v4386)
   t41 = (v4390 * v4386)
   t42 = (v4401 >> 0x3c)
   t43 = (v4410 >> 0x20)
   t44 = (v4412 >> (zext<64>(extract<7:0>(v4403)) & 0x3f))
   t45 = (v4426 ^ v4379)
   t46 = (v4419 ^ v4397)
   t47 = (v4435 * v4386)
   t48 = (v4442 ^ v4313)
   t49 = (v4453 ^ v4446)
   t50 = (v4324 ^ v4313)
   t51 = (v4480 + v4462)
   t52 = (v4455 | v4428)
   t53 = concat(0x0, ((v4502 == 1) ? 0x1 : 0x0))
   t54 = (v4508 ^ v4506)
   t55 = (v4510 * v4506)
   t56 = (v4521 >> 0x3c)
   t57 = (v4530 >> 0x20)
   t58 = (v4532 >> (zext<64>(extract<7:0>(v4523)) & 0x3f))
   t59 = (v4539 ^ v4517)
   t60 = (v4546 * v4506)
   t61 = (v4553 ^ v4313)
   t62 = concat(0x0, ((v4572 == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v4578)
   t64 = (v4599 ^ v4597)
   t65 = (v4601 * v4597)
   t66 = (v4612 >> 0x3c)
   t67 = (v4621 >> 0x20)
   t68 = (v4623 >> (zext<64>(extract<7:0>(v4614)) & 0x3f))
   t69 = (v4650 ^ v4637)
   t70 = (v4652 * v4637)
   t71 = (v4663 >> 0x3c)
   t72 = (v4672 >> 0x20)
   t73 = (v4674 >> (zext<64>(extract<7:0>(v4665)) & 0x3f))
   t74 = (v4630 ^ v4608)
   t75 = (v4688 * v4597)
   t76 = (v4681 ^ v4659)
   t77 = (v4699 * v4637)
   t78 = (v4482 * v4579)
   t79 = (v4725 - v4710)
   t80 = (v4695 ^ v4706)
   t81 = (v4759 ^ v4752)
   t82 = concat(0x0, ((v4773 == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v4788)
   t84 = (v4800 ^ v4798)
   t85 = (v4802 * v4798)
   t86 = (v4813 >> 0x3c)
   t87 = (v4822 >> 0x20)
   t88 = (v4824 >> (zext<64>(extract<7:0>(v4815)) & 0x3f))
   t89 = (v4831 ^ v4809)
   t90 = (v4838 * v4798)
   t91 = (v4845 ^ v4706)
   t92 = (v4856 ^ v4849)
   t93 = concat(0x0, ((v4870 == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v4885)
   t95 = (v4897 ^ v4895)
   t96 = (v4899 * v4895)
   t97 = (v4910 >> 0x3c)
   t98 = (v4919 >> 0x20)
   t99 = (v4921 >> (zext<64>(extract<7:0>(v4912)) & 0x3f))
  t100 = (v4928 ^ v4906)
  t101 = (v4935 * v4895)
  t102 = (v4942 ^ v4706)
  t103 = (v4953 ^ v4946)
  t104 = concat(0x0, ((v4960 == 1) ? 0x1 : 0x0))
  t105 = concat(extract<63:8>(v4984), (((v4870 == 1) ? 0x1 : 0x0) & ((v4773 == 1) ? 0x1 : 0x0)))
  t106 = (v3460 ^ v5002)
  t107 = (v5004 * v5002)
  t108 = (v5015 >> 0x3c)
  t109 = (v5024 >> 0x20)
  t110 = (v5026 >> (zext<64>(extract<7:0>(v5017)) & 0x3f))
  t111 = zext<?>(v5041)
  t112 = (v5033 ^ v5011)
  t113 = (v5062 * v5002)
  t114 = (v5069 ^ v4706)
  t115 = (v5099 - v5091)
  t116 = (v5151 + v5101)
  t117 = (v5548 - v5540)
  t118 = (v5558 + v5550)
  t119 = (v5572 - v5540)
  t120 = (v6065 - v5540)
  t121 = (v6091 + v6083)
  t122 = (v6176 - v5540)
  t123 = (v6210 + v6202)
  t124 = (v5540 + v3408)
  t125 = (v6244 + v6265)
  t126 = (v6320 - v6312)
  t127 = (v6476 - v6478)
  t128 = -(v6478)
  t129 = (v6880 * v6478)
  t130 = (v6886 + v6882)
  t131 = (v6923 * v6919)
  t132 = (v6925 - v3858)
  t133 = (v6937 + v6929)
  t134 = (v6939 * v6947)
  t135 = (v6953 * v6960)
  t136 = (v6966 * v6960)
  t137 = (v6960 - v6972)
  t138 = (v6974 - v6949)
  t139 = (v6982 + v6990)
  t140 = (v6962 + v7006)
  t141 = (v7008 - v6949)
  t142 = (v6968 + v7006)
  t143 = (v7040 - v6949)
  t144 = (v7064 + v6972)
  t145 = (v6949 + v7066)
  t146 = (v7167 * v7169)
  t147 = (v7200 * v7198)
  t148 = (v7202 - v3858)
  t149 = (v7214 + v7206)
  t150 = (v7224 * v7231)
  t151 = (v7231 - v6972)
  t152 = (v7216 * v4579)
  t153 = (v7237 - v7245)
  t154 = (v7249 + v7257)
  t155 = (v7233 + v7006)
  t156 = (v7267 - v7245)
  t157 = (v7299 - v7245)
  t158 = (v7245 + v7066)
  t159 = zext<?>(v7401)
  t160 = zext<?>(v7404)
  t161 = zext<?>(v7414)
  t162 = zext<?>(v7417)
  t163 = zext<?>(v7425)
  t164 = zext<?>(v7428)
  t165 = zext<?>(v7437)
  t166 = (v7452 >> 0x18)
  t167 = zext<?>(v7461)
  t168 = zext<?>(v7464)
  t169 = concat(0x0, (((~(v7481) & ~(v7485)) == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v7489)
  t171 = zext<?>(v7498)
  t172 = zext<?>(v7501)
  t173 = zext<?>(v7517)
  t174 = zext<?>(v7526)
  t175 = zext<?>(v7534)
  t176 = zext<?>(v7542)
  t177 = zext<?>(v7550)
  t178 = zext<?>(v7553)
  t179 = zext<?>(v7563)
  t180 = zext<?>(v7589)
  t181 = zext<?>(v7794)
  t182 = (v7399 >> 0x30)
  t183 = concat(extract<63:16>(v7811), (extract<15:0>(v7811) + zext<?>(v7820)))
  t184 = concat(0x0, (((~(v7843) & ~(v7847)) == 1) ? 0x1 : 0x0))
  t185 = concat(0x0, ((v7863 == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v7867)
  t187 = zext<?>(v7875)
  t188 = zext<?>(v7883)
  t189 = zext<?>(v7892)
  t190 = zext<?>(v7900)
  t191 = zext<?>(v7910)
  t192 = (v8197 | v4768)
  t193 = (v8199 | v4955)
  t194 = concat(0xa5f82e, ((v8223 == 0) ? 0x1 : 0x0))
  t195 = concat(0xa5f82e, (((v8223 == 0) ? 0x1 : 0x0) | 0x1))
  t196 = zext<?>(v8396)
  t197 = (v8210 * v8399)
  t198 = (v8406 + v8208)
  t199 = (v8420 - v8410)
  t200 = (v8430 + v8422)
  t201 = (v8432 + v6047)
  t202 = (v8462 - v8454)
  t203 = (v8497 - v8495)
  t204 = (v8495 + v8418)
  t205 = (v8507 + v8519)
  t206 = (v8529 - v8521)
  t207 = (v8531 * v8399)
  t208 = (v8543 - v8519)
  t209 = (v8545 - v8539)
  t210 = (v8563 + v8561)
  t211 = (v8539 + v8521)
  t212 = (v8581 + v8573)
  t213 = (v8614 + v8499)
  t214 = (v8624 + v8517)
  t215 = (v8657 * v8659)
  t216 = (v8665 + v8661)
  t217 = (v8687 + v8679)
  t218 = (v8689 + 0xab695)
  t219 = (v8659 * v8709)
  t220 = (v8709 + v8715)
  t221 = (v8743 + v8735)
  t222 = (v8765 + v8757)
  t223 = (v8787 + v8779)
  t224 = (v8711 + v3475)
  t225 = (v8849 + v8227)
  t226 = (v8865 + v8857)
  t227 = extract<63:56>(v2048)
  t228 = extract<55:48>(v2048)
  t229 = extract<47:40>(v2048)
  t230 = extract<39:32>(v2048)
  t231 = extract<31:24>(v2048)
  t232 = extract<23:16>(v2048)
  t233 = extract<15:8>(v2048)
  t234 = extract<63:56>(v2050)
  t235 = extract<55:48>(v2050)
  t236 = extract<47:40>(v2050)
  t237 = extract<39:32>(v2050)
  t238 = extract<31:24>(v2050)
  t239 = extract<23:16>(v2050)
  t240 = extract<15:8>(v2050)
  t241 = extract<63:56>(v2054)
  t242 = extract<55:48>(v2054)
  t243 = extract<47:40>(v2054)
  t244 = extract<39:32>(v2054)
  t245 = extract<31:24>(v2054)
  t246 = extract<23:16>(v2054)
  t247 = extract<15:8>(v2054)
  t248 = extract<63:56>(v2058)
  t249 = extract<55:48>(v2058)
  t250 = extract<47:40>(v2058)
  t251 = extract<39:32>(v2058)
  t252 = extract<31:24>(v2058)
  t253 = extract<23:16>(v2058)
  t254 = extract<15:8>(v2058)
  t255 = extract<63:56>(v2056)
  t256 = extract<55:48>(v2056)
  t257 = extract<47:40>(v2056)
  t258 = extract<39:32>(v2056)
  t259 = extract<31:24>(v2056)
  t260 = extract<23:16>(v2056)
  t261 = extract<15:8>(v2056)
  t262 = extract<63:56>(v2051)
  t263 = extract<55:48>(v2051)
  t264 = extract<47:40>(v2051)
  t265 = extract<39:32>(v2051)
  t266 = extract<31:24>(v2051)
  t267 = extract<23:16>(v2051)
  t268 = extract<15:8>(v2051)
  t269 = extract<63:56>(v2053)
  t270 = extract<55:48>(v2053)
  t271 = extract<47:40>(v2053)
  t272 = extract<39:32>(v2053)
  t273 = extract<31:24>(v2053)
  t274 = extract<23:16>(v2053)
  t275 = extract<15:8>(v2053)
  t276 = extract<63:56>(v2055)
  t277 = extract<55:48>(v2055)
  t278 = extract<47:40>(v2055)
  t279 = extract<39:32>(v2055)
  t280 = extract<31:24>(v2055)
  t281 = extract<23:16>(v2055)
  t282 = extract<15:8>(v2055)
  t283 = extract<63:56>(v2057)
  t284 = extract<55:48>(v2057)
  t285 = extract<47:40>(v2057)
  t286 = extract<39:32>(v2057)
  t287 = extract<31:24>(v2057)
  t288 = extract<23:16>(v2057)
  t289 = extract<15:8>(v2057)
  t290 = extract<63:56>(v2403)
  t291 = extract<55:48>(v2403)
  t292 = extract<47:40>(v2403)
  t293 = extract<39:32>(v2403)
  t294 = extract<31:24>(v2403)
  t295 = extract<23:16>(v2403)
  t296 = extract<15:8>(v2403)
  t297 = extract<63:56>(v2059)
  t298 = extract<55:48>(v2059)
  t299 = extract<47:40>(v2059)
  t300 = extract<39:32>(v2059)
  t301 = extract<31:24>(v2059)
  t302 = extract<23:16>(v2059)
  t303 = extract<15:8>(v2059)
  t304 = extract<63:56>(v2049)
  t305 = extract<55:48>(v2049)
  t306 = extract<47:40>(v2049)
  t307 = extract<39:32>(v2049)
  t308 = extract<31:24>(v2049)
  t309 = extract<23:16>(v2049)
  t310 = extract<15:8>(v2049)
  t311 = extract<63:56>(v3314)
  t312 = extract<55:48>(v3314)
  t313 = extract<47:40>(v3314)
  t314 = extract<39:32>(v3314)
  t315 = extract<31:24>(v3314)
  t316 = extract<23:16>(v3314)
  t317 = extract<15:8>(v3314)
  t318 = extract<63:56>(v3421)
  t319 = extract<55:48>(v3421)
  t320 = extract<47:40>(v3421)
  t321 = extract<39:32>(v3421)
  t322 = extract<31:24>(v3421)
  t323 = extract<23:16>(v3421)
  t324 = extract<15:8>(v3421)
  t325 = extract<63:56>(v3434)
  t326 = extract<55:48>(v3434)
  t327 = extract<47:40>(v3434)
  t328 = extract<39:32>(v3434)
  t329 = extract<31:24>(v3434)
  t330 = extract<23:16>(v3434)
  t331 = extract<15:8>(v3434)
  t332 = extract<63:56>(v3477)
  t333 = extract<55:48>(v3477)
  t334 = extract<47:40>(v3477)
  t335 = extract<39:32>(v3477)
  t336 = extract<31:24>(v3477)
  t337 = extract<23:16>(v3477)
  t338 = extract<15:8>(v3477)
  t339 = extract<63:56>(v3490)
  t340 = extract<55:48>(v3490)
  t341 = extract<47:40>(v3490)
  t342 = extract<39:32>(v3490)
  t343 = extract<31:24>(v3490)
  t344 = extract<23:16>(v3490)
  t345 = extract<15:8>(v3490)
  t346 = extract<63:56>(v3503)
  t347 = extract<55:48>(v3503)
  t348 = extract<47:40>(v3503)
  t349 = extract<39:32>(v3503)
  t350 = extract<31:24>(v3503)
  t351 = extract<23:16>(v3503)
  t352 = extract<15:8>(v3503)
  t353 = extract<63:56>(v3516)
  t354 = extract<55:48>(v3516)
  t355 = extract<47:40>(v3516)
  t356 = extract<39:32>(v3516)
  t357 = extract<31:24>(v3516)
  t358 = extract<23:16>(v3516)
  t359 = extract<15:8>(v3516)
  t360 = extract<63:56>(v3529)
  t361 = extract<55:48>(v3529)
  t362 = extract<47:40>(v3529)
  t363 = extract<39:32>(v3529)
  t364 = extract<31:24>(v3529)
  t365 = extract<23:16>(v3529)
  t366 = extract<15:8>(v3529)
  t367 = extract<63:56>(v3876)
  t368 = extract<55:48>(v3876)
  t369 = extract<47:40>(v3876)
  t370 = extract<39:32>(v3876)
  t371 = extract<31:24>(v3876)
  t372 = extract<23:16>(v3876)
  t373 = extract<15:8>(v3876)
  t374 = extract<63:56>(v3891)
  t375 = extract<55:48>(v3891)
  t376 = extract<47:40>(v3891)
  t377 = extract<39:32>(v3891)
  t378 = extract<31:24>(v3891)
  t379 = extract<23:16>(v3891)
  t380 = extract<15:8>(v3891)
  t381 = extract<63:56>(v3912)
  t382 = extract<55:48>(v3912)
  t383 = extract<47:40>(v3912)
  t384 = extract<39:32>(v3912)
  t385 = extract<31:24>(v3912)
  t386 = extract<23:16>(v3912)
  t387 = extract<15:8>(v3912)
  t388 = extract<63:56>(v4462)
  t389 = extract<55:48>(v4462)
  t390 = extract<47:40>(v4462)
  t391 = extract<39:32>(v4462)
  t392 = extract<31:24>(v4462)
  t393 = extract<23:16>(v4462)
  t394 = extract<15:8>(v4462)
  t395 = (v4557 - v4564)
  t396 = (extract<31:0>(v4576) & extract<31:0>(v4504))
  t397 = extract<63:56>(v4579)
  t398 = extract<55:48>(v4579)
  t399 = extract<47:40>(v4579)
  t400 = extract<39:32>(v4579)
  t401 = extract<31:24>(v4578)
  t402 = extract<23:16>(v4578)
  t403 = extract<15:8>(v4578)
  t404 = extract<63:56>(v4768)
  t405 = extract<55:48>(v4768)
  t406 = extract<47:40>(v4768)
  t407 = extract<39:32>(v4768)
  t408 = extract<31:24>(v4768)
  t409 = extract<23:16>(v4768)
  t410 = extract<15:8>(v4768)
  t411 = extract<31:0>(v4786)
  t412 = ((v4773 == 1) ? 0x1 : 0x0)
  t413 = extract<63:56>(v4865)
  t414 = extract<55:48>(v4865)
  t415 = extract<47:40>(v4865)
  t416 = extract<39:32>(v4865)
  t417 = extract<31:24>(v4865)
  t418 = extract<23:16>(v4865)
  t419 = extract<15:8>(v4865)
  t420 = extract<31:0>(v4883)
  t421 = ((v4870 == 1) ? 0x1 : 0x0)
  t422 = extract<63:56>(v4955)
  t423 = extract<55:48>(v4955)
  t424 = extract<47:40>(v4955)
  t425 = extract<39:32>(v4955)
  t426 = extract<31:24>(v4955)
  t427 = extract<23:16>(v4955)
  t428 = extract<15:8>(v4955)
  t429 = ((v4960 == 1) ? 0x1 : 0x0)
  t430 = extract<31:0>(v4975)
  t431 = (((v4870 == 1) ? 0x1 : 0x0) & ((v4773 == 1) ? 0x1 : 0x0))
  t432 = zext<?>(v5040)
  t433 = extract<63:56>(v5073)
  t434 = extract<55:48>(v5073)
  t435 = extract<47:40>(v5073)
  t436 = extract<39:32>(v5073)
  t437 = extract<31:24>(v5073)
  t438 = extract<23:16>(v5073)
  t439 = extract<15:8>(v5073)
  t440 = extract<63:56>(v6275)
  t441 = extract<55:48>(v6275)
  t442 = extract<47:40>(v6275)
  t443 = extract<39:32>(v6275)
  t444 = extract<31:24>(v6275)
  t445 = extract<23:16>(v6275)
  t446 = extract<15:8>(v6275)
  t447 = extract<63:56>(v6573)
  t448 = extract<55:48>(v6573)
  t449 = extract<47:40>(v6573)
  t450 = extract<39:32>(v6573)
  t451 = extract<31:24>(v6573)
  t452 = extract<23:16>(v6573)
  t453 = extract<15:8>(v6573)
  t454 = extract<63:56>(v6752)
  t455 = extract<55:48>(v6752)
  t456 = extract<47:40>(v6752)
  t457 = extract<39:32>(v6752)
  t458 = extract<31:24>(v6752)
  t459 = extract<23:16>(v6752)
  t460 = extract<15:8>(v6752)
  t461 = extract<63:56>(v6900)
  t462 = extract<55:48>(v6900)
  t463 = extract<47:40>(v6900)
  t464 = extract<39:32>(v6900)
  t465 = extract<31:24>(v6900)
  t466 = extract<23:16>(v6900)
  t467 = extract<15:8>(v6900)
  t468 = extract<63:56>(v7148)
  t469 = extract<55:48>(v7148)
  t470 = extract<47:40>(v7148)
  t471 = extract<39:32>(v7148)
  t472 = extract<31:24>(v7148)
  t473 = extract<23:16>(v7148)
  t474 = extract<15:8>(v7148)
  t475 = extract<63:56>(v7179)
  t476 = extract<55:48>(v7179)
  t477 = extract<47:40>(v7179)
  t478 = extract<39:32>(v7179)
  t479 = extract<31:24>(v7179)
  t480 = extract<23:16>(v7179)
  t481 = extract<15:8>(v7179)
  t482 = extract<31:0>(v7399)
  t483 = (v7401 & 0xffffff)
  t484 = extract<31:0>(v6921)
  t485 = (v7414 & 0xffffff)
  t486 = (v7425 + 0x20)
  t487 = (v7428 & 0xffffff)
  t488 = extract<31:0>(v7454)
  t489 = (v7461 & 0xffffff)
  t490 = (v7404 - v7417)
  t491 = extract<31:0>(v7487)
  t492 = extract<31:0>((v7490 + v7454))
  t493 = (v7498 & 0xffffff)
  t494 = (v7437 - v7417)
  t495 = ((extract<31:0>(v7454) + v7489) + zext<?>(v7511))
  t496 = (0xffffff & v7517)
  t497 = (v7517 << 0x18)
  t498 = (v7534 | v7437)
  t499 = (v7550 & extract<31:0>(v4975))
  t500 = (v7542 + 0xd38cff3b)
  t501 = (v7526 >> 0x8)
  t502 = (v7526 - v7501)
  t503 = (v7464 - v7501)
  t504 = (v7489 & 0xffffff)
  t505 = (extract<31:0>(v7865) & extract<31:0>(v7487))
  t506 = (v7867 | extract<31:0>(v7849))
  t507 = (v7875 + extract<31:0>(v7826))
  t508 = (v7883 << 0x10)
  t509 = (v7892 | v7794)
  t510 = (v7900 + 0x5a07d1e1)
  t511 = extract<63:56>(v8227)
  t512 = extract<55:48>(v8227)
  t513 = extract<47:40>(v8227)
  t514 = extract<39:32>(v8227)
  t515 = extract<31:24>(v8227)
  t516 = extract<23:16>(v8227)
  t517 = extract<15:8>(v8227)
  t518 = extract<63:56>(v8253)
  t519 = extract<55:48>(v8253)
  t520 = extract<47:40>(v8253)
  t521 = extract<39:32>(v8253)
  t522 = extract<31:24>(v8253)
  t523 = extract<23:16>(v8253)
  t524 = extract<15:8>(v8253)
  t525 = extract<63:56>(v8279)
  t526 = extract<55:48>(v8279)
  t527 = extract<47:40>(v8279)
  t528 = extract<39:32>(v8279)
  t529 = extract<31:24>(v8279)
  t530 = extract<23:16>(v8279)
  t531 = extract<15:8>(v8279)
  t532 = extract<63:56>(v8305)
  t533 = extract<55:48>(v8305)
  t534 = extract<47:40>(v8305)
  t535 = extract<39:32>(v8305)
  t536 = extract<31:24>(v8305)
  t537 = extract<23:16>(v8305)
  t538 = extract<15:8>(v8305)
  t539 = extract<63:56>(v8318)
  t540 = extract<55:48>(v8318)
  t541 = extract<47:40>(v8318)
  t542 = extract<39:32>(v8318)
  t543 = extract<31:24>(v8318)
  t544 = extract<23:16>(v8318)
  t545 = extract<15:8>(v8318)
  t546 = extract<63:56>(v8331)
  t547 = extract<55:48>(v8331)
  t548 = extract<47:40>(v8331)
  t549 = extract<39:32>(v8331)
  t550 = extract<31:24>(v8331)
  t551 = extract<23:16>(v8331)
  t552 = extract<15:8>(v8331)
  t553 = extract<63:56>(v7389)
  t554 = extract<55:48>(v7389)
  t555 = extract<47:40>(v7389)
  t556 = extract<39:32>(v7389)
  t557 = extract<31:24>(v7389)
  t558 = extract<23:16>(v7389)
  t559 = extract<15:8>(v7389)
  t560 = (((v8223 == 0) ? 0x1 : 0x0) | 0x1)
  t561 = zext<?>(v8395)
  t562 = extract<63:56>(v8476)
  t563 = extract<55:48>(v8476)
  t564 = extract<47:40>(v8476)
  t565 = extract<39:32>(v8476)
  t566 = extract<31:24>(v8476)
  t567 = extract<23:16>(v8476)
  t568 = extract<15:8>(v8476)
  t569 = extract<63:56>(v8595)
  t570 = extract<55:48>(v8595)
  t571 = extract<47:40>(v8595)
  t572 = extract<39:32>(v8595)
  t573 = extract<31:24>(v8595)
  t574 = extract<23:16>(v8595)
  t575 = extract<15:8>(v8595)
  t576 = extract<63:56>(v8638)
  t577 = extract<55:48>(v8638)
  t578 = extract<47:40>(v8638)
  t579 = extract<39:32>(v8638)
  t580 = extract<31:24>(v8638)
  t581 = extract<23:16>(v8638)
  t582 = extract<15:8>(v8638)
  t583 = extract<63:56>(v8937)
  t584 = extract<55:48>(v8937)
  t585 = extract<47:40>(v8937)
  t586 = extract<39:32>(v8937)
  t587 = extract<31:24>(v8937)
  t588 = extract<23:16>(v8937)
  t589 = extract<15:8>(v8937)
  t590 = extract<63:56>(v8913)
  t591 = extract<55:48>(v8913)
  t592 = extract<47:40>(v8913)
  t593 = extract<39:32>(v8913)
  t594 = extract<31:24>(v8913)
  t595 = extract<23:16>(v8913)
  t596 = extract<15:8>(v8913)
  t597 = extract<63:56>(v8935)
  t598 = extract<55:48>(v8935)
  t599 = extract<47:40>(v8935)
  t600 = extract<39:32>(v8935)
  t601 = extract<31:24>(v8935)
  t602 = extract<23:16>(v8935)
  t603 = extract<15:8>(v8935)
  t604 = extract<63:56>(v8921)
  t605 = extract<55:48>(v8921)
  t606 = extract<47:40>(v8921)
  t607 = extract<39:32>(v8921)
  t608 = extract<31:24>(v8921)
  t609 = extract<23:16>(v8921)
  t610 = extract<15:8>(v8921)
  t611 = extract<63:56>(v8953)
  t612 = extract<55:48>(v8953)
  t613 = extract<47:40>(v8953)
  t614 = extract<39:32>(v8953)
  t615 = extract<31:24>(v8953)
  t616 = extract<23:16>(v8953)
  t617 = extract<15:8>(v8953)
  t618 = extract<63:56>(v8951)
  t619 = extract<55:48>(v8951)
  t620 = extract<47:40>(v8951)
  t621 = extract<39:32>(v8951)
  t622 = extract<31:24>(v8951)
  t623 = extract<23:16>(v8951)
  t624 = extract<15:8>(v8951)
  t625 = extract<63:56>(v9168)
  t626 = extract<55:48>(v9168)
  t627 = extract<47:40>(v9168)
  t628 = extract<39:32>(v9168)
  t629 = extract<31:24>(v9168)
  t630 = extract<23:16>(v9168)
  t631 = extract<15:8>(v9168)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400df722: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142bf7200: mov rbp, rsp
    rbp = v2809;

    // 0x142bf720a: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x142bf7219: mov rdx, qword ptr [r12 + 0x1b0]
    rdx = v2770;

    // 0x142bf7256: mov rsi, rax
    rsi = v2890;

    // 0x142bf7259: mov rdi, rax
    rdi = v2890;

    // 0x142bf725c: xor rsi, rdx
    rsi = v2892;

    // 0x142bf7263: mov rcx, rsi
    rcx = v2905;

    // 0x142bf726a: mov rax, rsi
    rax = v2905;

    // 0x142bf7274: mov r10, qword ptr [r12 + 0x50]
    r10 = v2054;

    // 0x142bf7286: mov rsi, rdi
    rsi = v2896;

    // 0x142bf7289: mov r14, rdi
    r14 = v2896;

    // 0x142bf728c: xor rsi, r11
    rsi = v2943;

    // 0x142bf7293: mov rcx, rsi
    rcx = v2956;

    // 0x142bf729a: mov rbx, rsi
    rbx = v2956;

    // 0x142bf72b9: mov rsi, rcx
    rsi = v2991;

    // 0x142bf72bc: sub rsi, r10
    rsi = t1;

    // 0x142bf72bf: sub r10, r9
    r10 = t2;

    // 0x142bf72c9: mov rdx, rax
    rdx = v2987;

    // 0x142bf72ef: mov rbx, r14
    rbx = v2947;

    // 0x142bf72f2: mov r15, r14
    r15 = v2947;

    // 0x142bf72f9: xor rbx, r11
    rbx = v3056;

    // 0x142bf7300: mov rcx, rbx
    rcx = v3080;

    // 0x142bf7307: mov r14, rbx
    r14 = v3080;

    // 0x142bf7341: mov r14, r15
    r14 = v3060;

    // 0x142bf7344: xor r14, rbx
    r14 = v3163;

    // 0x142bf734b: mov rcx, r14
    rcx = v3174;

    // 0x142bf7352: mov r15, r14
    r15 = v3174;

    // 0x142bf7387: imul rsi, rbx
    rsi = v3002;

    // 0x142bf738b: mov rax, rbx
    rax = v3250;

    // 0x142bf7392: add rsi, r10
    rsi = t3;

    // 0x142bf7395: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x142bf73a4: sub rbx, r10
    rbx = t4;

    // 0x142bf73a7: sub r10, r9
    r10 = t5;

    // 0x142bf73aa: imul rbx, rax
    rbx = v3286;

    // 0x142bf73ae: add rbx, r10
    rbx = t6;

    // 0x142bf73b1: mov r10, qword ptr [r12 + 0x120]
    r10 = v2057;

    // 0x142bf73c0: sub r10, r9
    r10 = t7;

    // 0x142bf73cd: mov rax, qword ptr [rbp - 0x20]
    rax = v2844;

    // 0x142bf73d4: add r15, r10
    r15 = t8;

    // 0x142bf73e1: add r14, r15
    r14 = t9;

    // 0x142bf73e4: or rcx, r11
    rcx = v3147;

    // 0x142bf73fd: or rcx, r8
    rcx = v3040;

    // 0x142bf7400: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x142bf740b: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x142bf7417: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x142bf742f: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x142bf7437: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142bf7443: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x142bf744b: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x142bf7457: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x142bf7466: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x142bf7475: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x142bf7481: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x142bf7490: mov r8, qword ptr [r12 + 0x198]
    r8 = v2729;

    // 0x142bf749f: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2742;

    // 0x142bf74ae: mov rdi, qword ptr [r12 + 0x1a8]
    rdi = v2755;

    // 0x142bf74dc: mov rcx, rax
    rcx = v3337;

    // 0x142bf74e9: mov r11, rax
    r11 = v3618;

    // 0x142bf74ef: mov rsi, r11
    rsi = v3622;

    // 0x142bf7502: mov r15, r13
    r15 = v3475;

    // 0x142bf751f: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3250;

    // 0x142bf7523: imul r14, rdi
    r14 = v3642;

    // 0x142bf7557: imul r14, rdi
    r14 = v3722;

    // 0x142bf756b: mov r14, rax
    r14 = v3618;

    // 0x142bf756e: mov r8, qword ptr [rbp - 0x108]
    r8 = v3314;

    // 0x142bf7575: sub r14, r8
    r14 = t10;

    // 0x142bf7578: sub r14, rbx
    r14 = t11;

    // 0x142bf7585: add r15, r14
    r15 = t12;

    // 0x142bf7588: add rbx, r10
    rbx = t13;

    // 0x142bf7595: add r10, rbx
    r10 = t14;

    // 0x142bf7598: imul r15, rdi
    r15 = v3791;

    // 0x142bf759c: add r10, r15
    r10 = t15;

    // 0x142bf759f: mov rax, qword ptr [rbp - 0xe8]
    rax = v2888;

    // 0x142bf75ce: lea rbx, [rsi + r8]
    rbx = t16;

    // 0x142bf75e3: sub r8, rbx
    r8 = t17;

    // 0x142bf75f1: add rsi, r8
    rsi = v3891;

    // 0x142bf7629: mov r11, rcx
    r11 = v3609;

    // 0x142bf7642: mov r14, qword ptr [rbp - 0x10]
    r14 = v3462;

    // 0x142bf7680: imul r10, rdi
    r10 = v4056;

    // 0x142bf768e: sub r9, rsi
    r9 = v4076;

    // 0x142bf76a1: add rbx, rsi
    rbx = v4106;

    // 0x142bf76a8: add rbx, rdi
    rbx = v4114;

    // 0x142bf76c9: mov r14, r11
    r14 = v3971;

    // 0x142bf76f0: mov r13, rax
    r13 = v3829;

    // 0x142bf76f3: add rsi, rdi
    rsi = v4193;

    // 0x142bf7704: mov r9, rdx
    r9 = v3460;

    // 0x142bf7707: xor r9, rsi
    r9 = t18;

    // 0x142bf770a: imul r9, rsi
    r9 = t19;

    // 0x142bf770e: mov rcx, r9
    rcx = v4237;

    // 0x142bf7711: shr rcx, 0x3c
    rcx = t20;

    // 0x142bf7715: mov rdi, r9
    rdi = v4237;

    // 0x142bf7718: shr rdi, 0x20
    rdi = t21;

    // 0x142bf771c: shr rdi, cl
    rdi = t22;

    // 0x142bf7729: mov r11, rdx
    r11 = v3460;

    // 0x142bf772c: xor r11, r10
    r11 = t23;

    // 0x142bf772f: imul r11, r10
    r11 = t24;

    // 0x142bf7733: mov rcx, r11
    rcx = v4277;

    // 0x142bf7736: shr rcx, 0x3c
    rcx = t25;

    // 0x142bf773a: mov r8, r11
    r8 = v4277;

    // 0x142bf773d: shr r8, 0x20
    r8 = t26;

    // 0x142bf7741: shr r8, cl
    r8 = t27;

    // 0x142bf7744: xor rdi, r9
    rdi = t28;

    // 0x142bf7747: imul rdi, rsi
    rdi = t29;

    // 0x142bf774b: xor r8, r11
    r8 = t30;

    // 0x142bf774e: imul r8, r10
    r8 = t31;

    // 0x142bf775c: mov r10, rdx
    r10 = v3460;

    // 0x142bf775f: xor r10, r9
    r10 = t32;

    // 0x142bf7762: imul r10, r9
    r10 = t33;

    // 0x142bf7766: mov rcx, r10
    rcx = v4339;

    // 0x142bf7769: shr rcx, 0x3c
    rcx = t34;

    // 0x142bf776d: mov rsi, r10
    rsi = v4339;

    // 0x142bf7770: shr rsi, 0x20
    rsi = t35;

    // 0x142bf7774: shr rsi, cl
    rsi = t36;

    // 0x142bf7777: xor rsi, r10
    rsi = t37;

    // 0x142bf777a: imul rsi, r9
    rsi = t38;

    // 0x142bf777e: xor rsi, rdi
    rsi = t39;

    // 0x142bf778b: mov r10, rdx
    r10 = v3460;

    // 0x142bf778e: xor r10, r9
    r10 = t40;

    // 0x142bf7791: imul r10, r9
    r10 = t41;

    // 0x142bf7795: mov rcx, r10
    rcx = v4397;

    // 0x142bf7798: shr rcx, 0x3c
    rcx = t42;

    // 0x142bf779c: mov r11, r10
    r11 = v4397;

    // 0x142bf779f: shr r11, 0x20
    r11 = t43;

    // 0x142bf77a3: shr r11, cl
    r11 = t44;

    // 0x142bf77b0: xor rcx, rsi
    rcx = t45;

    // 0x142bf77b3: xor r11, r10
    r11 = t46;

    // 0x142bf77b6: imul r11, r9
    r11 = t47;

    // 0x142bf77ba: xor r11, rdi
    r11 = t48;

    // 0x142bf77c7: xor r10, r11
    r10 = t49;

    // 0x142bf77ca: xor r8, rdi
    r8 = t50;

    // 0x142bf77de: add rsi, r8
    rsi = t51;

    // 0x142bf77e4: or r10, rcx
    r10 = t52;

    // 0x142bf77e7: sete r9b
    r9 = t53;

    // 0x142bf77f5: mov r11, rdx
    r11 = v3460;

    // 0x142bf77f8: xor r11, r10
    r11 = t54;

    // 0x142bf77fb: imul r11, r10
    r11 = t55;

    // 0x142bf77ff: mov rcx, r11
    rcx = v4517;

    // 0x142bf7802: shr rcx, 0x3c
    rcx = t56;

    // 0x142bf7806: mov r15, r11
    r15 = v4517;

    // 0x142bf7809: shr r15, 0x20
    r15 = t57;

    // 0x142bf780d: shr r15, cl
    r15 = t58;

    // 0x142bf7810: xor r15, r11
    r15 = t59;

    // 0x142bf7813: imul r15, r10
    r15 = t60;

    // 0x142bf7817: xor r15, rdi
    r15 = t61;

    // 0x142bf782c: sete al
    rax = t62;

    // 0x142bf782f: and eax, r9d
    rax = t63;

    // 0x142bf7840: mov r11, rdx
    r11 = v3460;

    // 0x142bf7843: xor r11, rdi
    r11 = t64;

    // 0x142bf7846: imul r11, rdi
    r11 = t65;

    // 0x142bf784a: mov rcx, r11
    rcx = v4608;

    // 0x142bf784d: shr rcx, 0x3c
    rcx = t66;

    // 0x142bf7851: mov r10, r11
    r10 = v4608;

    // 0x142bf7854: shr r10, 0x20
    r10 = t67;

    // 0x142bf7858: shr r10, cl
    r10 = t68;

    // 0x142bf786c: mov r12, rdx
    r12 = v3460;

    // 0x142bf786f: xor r12, r15
    r12 = t69;

    // 0x142bf7872: imul r12, r15
    r12 = t70;

    // 0x142bf7876: mov rcx, r12
    rcx = v4659;

    // 0x142bf7879: shr rcx, 0x3c
    rcx = t71;

    // 0x142bf787d: mov r9, r12
    r9 = v4659;

    // 0x142bf7880: shr r9, 0x20
    r9 = t72;

    // 0x142bf7884: shr r9, cl
    r9 = t73;

    // 0x142bf7887: xor r10, r11
    r10 = t74;

    // 0x142bf788a: imul r10, rdi
    r10 = t75;

    // 0x142bf788e: xor r9, r12
    r9 = t76;

    // 0x142bf7891: imul r9, r15
    r9 = t77;

    // 0x142bf7895: imul rsi, rax
    rsi = t78;

    // 0x142bf7899: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3986;

    // 0x142bf78b0: sub rdi, rsi
    rdi = t79;

    // 0x142bf78be: xor r10, r9
    r10 = t80;

    // 0x142bf78cd: xor rax, r10
    rax = t81;

    // 0x142bf78d7: sete cl
    rcx = t82;

    // 0x142bf78da: mov r14d, ecx
    r14 = t83;

    // 0x142bf78ea: mov r11, rdx
    r11 = v3460;

    // 0x142bf78ed: xor r11, r10
    r11 = t84;

    // 0x142bf78f0: imul r11, r10
    r11 = t85;

    // 0x142bf78f4: mov rcx, r11
    rcx = v4809;

    // 0x142bf78f7: shr rcx, 0x3c
    rcx = t86;

    // 0x142bf78fb: mov r15, r11
    r15 = v4809;

    // 0x142bf78fe: shr r15, 0x20
    r15 = t87;

    // 0x142bf7902: shr r15, cl
    r15 = t88;

    // 0x142bf7905: xor r15, r11
    r15 = t89;

    // 0x142bf7908: imul r15, r10
    r15 = t90;

    // 0x142bf790c: xor r15, r9
    r15 = t91;

    // 0x142bf791b: xor rax, r15
    rax = t92;

    // 0x142bf7925: sete cl
    rcx = t93;

    // 0x142bf7928: mov r12d, ecx
    r12 = t94;

    // 0x142bf793b: mov r11, rdx
    r11 = v3460;

    // 0x142bf793e: xor r11, r10
    r11 = t95;

    // 0x142bf7941: imul r11, r10
    r11 = t96;

    // 0x142bf7945: mov rcx, r11
    rcx = v4906;

    // 0x142bf7948: shr rcx, 0x3c
    rcx = t97;

    // 0x142bf794c: mov r15, r11
    r15 = v4906;

    // 0x142bf794f: shr r15, 0x20
    r15 = t98;

    // 0x142bf7953: shr r15, cl
    r15 = t99;

    // 0x142bf7956: xor r15, r11
    r15 = t100;

    // 0x142bf7959: imul r15, r10
    r15 = t101;

    // 0x142bf795d: xor r15, r9
    r15 = t102;

    // 0x142bf796a: xor rax, r15
    rax = t103;

    // 0x142bf7979: sete al
    rax = t104;

    // 0x142bf7982: mov r10d, r12d
    r10 = t94;

    // 0x142bf7985: and r10b, r14b
    r10 = t105;

    // 0x142bf798b: mov r14, r8
    r14 = v4714;

    // 0x142bf7998: xor rdx, r11
    rdx = t106;

    // 0x142bf799b: imul rdx, r11
    rdx = t107;

    // 0x142bf799f: mov rcx, rdx
    rcx = v5011;

    // 0x142bf79a2: shr rcx, 0x3c
    rcx = t108;

    // 0x142bf79a6: mov r8, rdx
    r8 = v5011;

    // 0x142bf79a9: shr r8, 0x20
    r8 = t109;

    // 0x142bf79ad: shr r8, cl
    r8 = t110;

    // 0x142bf79b0: movzx ecx, r10b
    rcx = t111;

    // 0x142bf79bd: xor r8, rdx
    r8 = t112;

    // 0x142bf79c0: imul r8, r11
    r8 = t113;

    // 0x142bf79c4: xor r8, r9
    r8 = t114;

    // 0x142bf79ce: add rdi, rsi
    rdi = v4710;

    // 0x142bf79d1: mov rsi, r8
    rsi = v5073;

    // 0x142bf79d4: sub rsi, rdi
    rsi = t115;

    // 0x142bf79e1: mov r11, qword ptr [rbp - 0x100]
    r11 = v3568;

    // 0x142bf79e8: mov r10, r11
    r10 = v5111;

    // 0x142bf79f2: mov rcx, r10
    rcx = v5122;

    // 0x142bf79f9: mov rdx, r10
    rdx = v5122;

    // 0x142bf7a0d: add rbx, rsi
    rbx = t116;

    // 0x142bf7a21: mov r9, r11
    r9 = v5111;

    // 0x142bf7a2b: mov rcx, r9
    rcx = v5183;

    // 0x142bf7a32: mov r10, r9
    r10 = v5183;

    // 0x142bf7a70: mov r9, r11
    r9 = v5111;

    // 0x142bf7a7a: mov rcx, r9
    rcx = v5273;

    // 0x142bf7a81: mov r10, r9
    r10 = v5273;

    // 0x142bf7ac3: mov r10, r11
    r10 = v5111;

    // 0x142bf7ac6: mov r8, r11
    r8 = v5111;

    // 0x142bf7ad0: mov rcx, r10
    rcx = v5370;

    // 0x142bf7ad7: mov r11, r10
    r11 = v5370;

    // 0x142bf7b0e: mov rax, rcx
    rax = v5451;

    // 0x142bf7b22: mov r9, r8
    r9 = v5361;

    // 0x142bf7b2c: mov rcx, r9
    rcx = v5482;

    // 0x142bf7b33: mov r8, r9
    r8 = v5482;

    // 0x142bf7b4e: add rbx, rdi
    rbx = v5091;

    // 0x142bf7b51: mov rcx, r8
    rcx = v5522;

    // 0x142bf7b54: sub rcx, rbx
    rcx = t117;

    // 0x142bf7b61: add rdi, rcx
    rdi = t118;

    // 0x142bf7b72: sub rsi, rbx
    rsi = t119;

    // 0x142bf7b75: sub rsi, rdi
    rsi = v5574;

    // 0x142bf7b82: mov r14, qword ptr [rbp - 0x30]
    r14 = v3581;

    // 0x142bf7b86: mov r9, r14
    r9 = v5592;

    // 0x142bf7b89: xor r9, r10
    r9 = v5590;

    // 0x142bf7b90: mov rcx, r9
    rcx = v5603;

    // 0x142bf7b97: mov rdx, r9
    rdx = v5603;

    // 0x142bf7bae: mov r12, r14
    r12 = v5592;

    // 0x142bf7bb1: xor r12, r11
    r12 = v5639;

    // 0x142bf7bb8: mov rcx, r12
    rcx = v5650;

    // 0x142bf7bbf: mov r9, r12
    r9 = v5650;

    // 0x142bf7bd4: mov r15, r13
    r15 = v4205;

    // 0x142bf7c1a: mov r10, r14
    r10 = v5592;

    // 0x142bf7c1d: xor r10, rdx
    r10 = v5767;

    // 0x142bf7c24: mov rcx, r10
    rcx = v5778;

    // 0x142bf7c2b: mov r11, r10
    r11 = v5778;

    // 0x142bf7c70: mov r12, r14
    r12 = v5592;

    // 0x142bf7c73: mov rax, r14
    rax = v5592;

    // 0x142bf7c76: xor r12, r11
    r12 = v5872;

    // 0x142bf7c7d: mov rcx, r12
    rcx = v5885;

    // 0x142bf7c84: mov r13, r12
    r13 = v5885;

    // 0x142bf7c98: mov r8, qword ptr [rbp - 0x50]
    r8 = v4207;

    // 0x142bf7c9c: mov r14, qword ptr [rbp - 0x48]
    r14 = v4126;

    // 0x142bf7cd8: mov r14, rcx
    r14 = v5989;

    // 0x142bf7ce5: xor rax, r10
    rax = v5998;

    // 0x142bf7cec: mov rcx, rax
    rcx = v6007;

    // 0x142bf7cf3: mov rdx, rax
    rdx = v6007;

    // 0x142bf7d0b: mov rcx, rdx
    rcx = v6047;

    // 0x142bf7d0e: sub rcx, rbx
    rcx = t120;

    // 0x142bf7d11: sub rcx, rdi
    rcx = v6067;

    // 0x142bf7d14: sub rcx, rsi
    rcx = v6075;

    // 0x142bf7d21: add r9, rcx
    r9 = t121;

    // 0x142bf7d2e: mov r8, qword ptr [rbp - 0x60]
    r8 = v2947;

    // 0x142bf7d32: xor r8, r10
    r8 = v6101;

    // 0x142bf7d39: mov rcx, r8
    rcx = v6112;

    // 0x142bf7d40: mov rdx, r8
    rdx = v6112;

    // 0x142bf7d5d: mov r10, r14
    r10 = v5996;

    // 0x142bf7d60: mov rcx, rdx
    rcx = v6152;

    // 0x142bf7d63: sub rcx, rbx
    rcx = t122;

    // 0x142bf7d66: sub rcx, rdi
    rcx = v6178;

    // 0x142bf7d69: sub rcx, rsi
    rcx = v6186;

    // 0x142bf7d6c: sub rcx, r9
    rcx = v6194;

    // 0x142bf7d79: add r8, rcx
    r8 = t123;

    // 0x142bf7d7c: add rbx, qword ptr [rbp - 0x120]
    rbx = t124;

    // 0x142bf7d83: add rbx, rdi
    rbx = v6220;

    // 0x142bf7d86: add rbx, rsi
    rbx = v6228;

    // 0x142bf7d89: add rbx, r9
    rbx = v6236;

    // 0x142bf7d8c: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3250;

    // 0x142bf7da1: add rbx, rcx
    rbx = t125;

    // 0x142bf7da4: add rbx, r8
    rbx = v6267;

    // 0x142bf7dab: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3542;

    // 0x142bf7db2: mov r12, qword ptr [rbp - 0x158]
    r12 = v3447;

    // 0x142bf7dbc: mov r11, qword ptr [rbp - 0x40]
    r11 = v4735;

    // 0x142bf7dc4: add rsi, r12
    rsi = v6296;

    // 0x142bf7dc7: mov rax, qword ptr [rbp - 0x90]
    rax = v3421;

    // 0x142bf7dce: sub rax, rsi
    rax = t126;

    // 0x142bf7dd1: mov r14, qword ptr [rbp - 0xe0]
    r14 = v5451;

    // 0x142bf7dd8: mov rdi, r14
    rdi = v6330;

    // 0x142bf7ddb: mov rbx, qword ptr [rbp - 0x88]
    rbx = v5044;

    // 0x142bf7de2: or rdi, rbx
    rdi = v6334;

    // 0x142bf7de9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2844;

    // 0x142bf7df6: mov r9, qword ptr [rbp - 0x38]
    r9 = v3835;

    // 0x142bf7e00: add rsi, rdi
    rsi = v6312;

    // 0x142bf7e03: sub r9, rdi
    r9 = v6375;

    // 0x142bf7e06: mov rcx, rax
    rcx = v6322;

    // 0x142bf7e09: sub rcx, rdi
    rcx = v6399;

    // 0x142bf7e0c: mov r13, qword ptr [rbp - 0xf0]
    r13 = v5705;

    // 0x142bf7e17: add rsi, r9
    rsi = v6383;

    // 0x142bf7e1a: sub rcx, r9
    rcx = v6401;

    // 0x142bf7e1d: mov rdi, r10
    rdi = v6174;

    // 0x142bf7e27: mov rax, r10
    rax = v6174;

    // 0x142bf7e2a: or rax, rdx
    rax = v6254;

    // 0x142bf7e31: add rcx, rsi
    rcx = v6415;

    // 0x142bf7e3b: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3434;

    // 0x142bf7e42: mov r10, qword ptr [rbp - 0x160]
    r10 = v3490;

    // 0x142bf7e49: sub rcx, r10
    rcx = t127;

    // 0x142bf7e4c: or rbx, r11
    rbx = v6306;

    // 0x142bf7e4f: mov rax, rbx
    rax = v6488;

    // 0x142bf7e52: or rax, r14
    rax = v6330;

    // 0x142bf7e59: mov r11, qword ptr [rbp - 0x150]
    r11 = v3973;

    // 0x142bf7e60: sub r11, r10
    r11 = t128;

    // 0x142bf7e63: sub r11, rax
    r11 = v6510;

    // 0x142bf7e66: sub rcx, rax
    rcx = v6480;

    // 0x142bf7e69: add rax, r10
    rax = v6478;

    // 0x142bf7e6c: or rdi, r13
    rdi = v6409;

    // 0x142bf7e73: add rax, r11
    rax = v6534;

    // 0x142bf7e76: sub rcx, r11
    rcx = v6526;

    // 0x142bf7e7d: add rcx, rax
    rcx = v6553;

    // 0x142bf7e99: add rax, r12
    rax = v6296;

    // 0x142bf7eaa: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3835;

    // 0x142bf7ec9: or rax, rcx
    rax = v6672;

    // 0x142bf7ecc: mov rcx, qword ptr [rbp - 0x130]
    rcx = v5951;

    // 0x142bf7edd: mov r11, qword ptr [rbp - 0x68]
    r11 = v3477;

    // 0x142bf7ee1: sub r11, rax
    r11 = v6697;

    // 0x142bf7f00: imul rcx, r11
    rcx = v6699;

    // 0x142bf7f04: add rcx, rax
    rcx = v6748;

    // 0x142bf7f0b: mov r15, qword ptr [rbp - 0xa0]
    r15 = v2831;

    // 0x142bf7f12: mov rcx, r15
    rcx = v6771;

    // 0x142bf7f1c: sub rcx, r15
    rcx = v6775;

    // 0x142bf7f1f: add rcx, qword ptr [rbp - 0x30]
    rcx = v3581;

    // 0x142bf7f23: mov rax, qword ptr [rbp - 0x128]
    rax = v3555;

    // 0x142bf7f2a: sub rax, r15
    rax = v6798;

    // 0x142bf7f2d: mov r9, r14
    r9 = v6330;

    // 0x142bf7f34: sub rcx, rax
    rcx = v6790;

    // 0x142bf7f3b: mov r14, rdi
    r14 = v6542;

    // 0x142bf7f3e: add rcx, rax
    rcx = v6810;

    // 0x142bf7f50: add rcx, rax
    rcx = v6836;

    // 0x142bf7f61: imul rax, r10
    rax = t129;

    // 0x142bf7f6f: add rcx, rax
    rcx = t130;

    // 0x142bf7f76: add rcx, r10
    rcx = v6478;

    // 0x142bf7f87: mov r8, qword ptr [rbp - 0x108]
    r8 = v3314;

    // 0x142bf7f8e: mov rax, r8
    rax = v6921;

    // 0x142bf7f91: imul rax, rcx
    rax = t131;

    // 0x142bf7f95: sub rax, qword ptr [rbp - 0x110]
    rax = t132;

    // 0x142bf7fa6: add rsi, rax
    rsi = t133;

    // 0x142bf7fa9: mov rax, qword ptr [rbp - 0x80]
    rax = v4579;

    // 0x142bf7fad: imul rsi, rax
    rsi = t134;

    // 0x142bf7fb4: mov r10, qword ptr [rbp - 0x190]
    r10 = v3503;

    // 0x142bf7fbb: imul rcx, r10
    rcx = t135;

    // 0x142bf7fc9: imul rdx, r10
    rdx = t136;

    // 0x142bf7fcd: mov r13, qword ptr [rbp - 0x170]
    r13 = v3876;

    // 0x142bf7fd4: sub r10, r13
    r10 = t137;

    // 0x142bf7fd7: sub r10, rsi
    r10 = t138;

    // 0x142bf7fe4: add r10, rax
    r10 = t139;

    // 0x142bf7fe7: mov r11, r10
    r11 = v6992;

    // 0x142bf7fee: mov r12, qword ptr [rbp - 0x178]
    r12 = v3891;

    // 0x142bf7ff5: add rcx, r12
    rcx = t140;

    // 0x142bf7ff8: sub rcx, rsi
    rcx = t141;

    // 0x142bf7ffb: sub rcx, r11
    rcx = v7016;

    // 0x142bf7ffe: sub r10, r11
    r10 = v6992;

    // 0x142bf8001: add rdx, r12
    rdx = t142;

    // 0x142bf8004: sub rdx, rsi
    rdx = t143;

    // 0x142bf8007: sub rdx, r11
    rdx = v7048;

    // 0x142bf8014: add rax, r13
    rax = t144;

    // 0x142bf8017: add rsi, rax
    rsi = t145;

    // 0x142bf801a: add rsi, r11
    rsi = v7074;

    // 0x142bf8021: mov rdi, r9
    rdi = v6808;

    // 0x142bf8024: sub r10, rcx
    r10 = v7032;

    // 0x142bf8027: sub rdx, rcx
    rdx = v7056;

    // 0x142bf802a: add rsi, rcx
    rsi = v7082;

    // 0x142bf802d: mov r15, r14
    r15 = v6826;

    // 0x142bf8034: sub rdx, r10
    rdx = v7104;

    // 0x142bf8037: add rsi, r10
    rsi = v7112;

    // 0x142bf803a: mov r9, qword ptr [rbp - 0x28]
    r9 = v6254;

    // 0x142bf8042: add rsi, rdx
    rsi = v7134;

    // 0x142bf8053: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3516;

    // 0x142bf8057: imul rdx, rcx
    rdx = t146;

    // 0x142bf805f: add rdx, rcx
    rdx = v7169;

    // 0x142bf8070: mov r10, r8
    r10 = v6921;

    // 0x142bf8073: imul r10, rdx
    r10 = t147;

    // 0x142bf8077: sub r10, qword ptr [rbp - 0x110]
    r10 = t148;

    // 0x142bf8088: add r14, r10
    r14 = t149;

    // 0x142bf808e: mov r10, qword ptr [rbp - 0x1b8]
    r10 = v3529;

    // 0x142bf8095: imul rdx, r10
    rdx = t150;

    // 0x142bf8099: sub r10, r13
    r10 = t151;

    // 0x142bf809c: imul r14, qword ptr [rbp - 0x80]
    r14 = t152;

    // 0x142bf80a1: sub r10, r14
    r10 = t153;

    // 0x142bf80ae: add r10, r11
    r10 = t154;

    // 0x142bf80b1: add rdx, r12
    rdx = t155;

    // 0x142bf80b8: sub rdx, r14
    rdx = t156;

    // 0x142bf80bb: sub rdx, rbx
    rdx = v7279;

    // 0x142bf80c2: mov r11, qword ptr [rbp - 0x198]
    r11 = v3912;

    // 0x142bf80c9: sub r11, r14
    r11 = t157;

    // 0x142bf80cc: sub r11, rbx
    r11 = v7301;

    // 0x142bf80cf: sub r11, rdx
    r11 = v7309;

    // 0x142bf80d6: add r14, rax
    r14 = t158;

    // 0x142bf80d9: sub r10, rbx
    r10 = v7259;

    // 0x142bf80dc: add r14, rbx
    r14 = v7329;

    // 0x142bf80df: sub r10, rdx
    r10 = v7337;

    // 0x142bf80e2: add r14, rdx
    r14 = v7345;

    // 0x142bf80e5: sub r10, r11
    r10 = v7353;

    // 0x142bf80e8: add r14, r11
    r14 = v7361;

    // 0x142bf80ef: add r14, r10
    r14 = v7377;

    // 0x142bf80f7: mov r10, r8
    r10 = v6921;

    // 0x142bf80fa: mov ebx, r10d
    rbx = t159;

    // 0x142bf80fd: and ebx, edx
    rbx = t160;

    // 0x142bf80ff: mov r9, qword ptr [rbp - 0xa0]
    r9 = v2831;

    // 0x142bf8106: lea r13d, [r8 + r9]
    r13 = t161;

    // 0x142bf810a: and r13d, edx
    r13 = t162;

    // 0x142bf810d: lea edi, [r8 + r9]
    rdi = t163;

    // 0x142bf8111: add edi, 0x20
    rdi = t164;

    // 0x142bf8114: and edi, edx
    rdi = t165;

    // 0x142bf811a: mov rsi, r8
    rsi = v6921;

    // 0x142bf811d: shr rsi, 0x18
    rsi = t166;

    // 0x142bf8121: mov r12d, esi
    r12 = t167;

    // 0x142bf8124: and r12d, edx
    r12 = t168;

    // 0x142bf812d: seta r11b
    r11 = t169;

    // 0x142bf8131: add r9d, r11d
    r9 = t170;

    // 0x142bf8134: lea ebx, [r9 + rsi]
    rbx = t171;

    // 0x142bf8138: and ebx, edx
    rbx = t172;

    // 0x142bf813d: adc esi, r9d
    rsi = t173;

    // 0x142bf8140: and edx, esi
    rdx = t174;

    // 0x142bf8142: shl esi, 0x18
    rsi = t175;

    // 0x142bf8145: or esi, edi
    rsi = t176;

    // 0x142bf8147: mov edi, dword ptr [rbp - 0xc8]
    rdi = t177;

    // 0x142bf814d: and edi, dword ptr [rbp - 0xc4]
    rdi = t178;

    // 0x142bf8153: mov r15, qword ptr [rbp - 0xf8]
    r15 = v3986;

    // 0x142bf815a: mov eax, dword ptr [rbp - 0x14]
    rax = t179;

    // 0x142bf816a: add esi, edi
    rsi = t180;

    // 0x142bf8170: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3542;

    // 0x142bf8189: mov r8, qword ptr [rbp - 0x10]
    r8 = v5429;

    // 0x142bf81ab: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2888;

    // 0x142bf8205: mov r13d, edx
    r13 = t174;

    // 0x142bf8208: shr r13d, 8
    r13 = t181;

    // 0x142bf820c: mov rax, qword ptr [rbp - 0xa0]
    rax = v2831;

    // 0x142bf8217: shr r10, 0x30
    r10 = t182;

    // 0x142bf821d: adc r10w, ax
    r10 = t183;

    // 0x142bf8226: seta cl
    rcx = t184;

    // 0x142bf8232: sete al
    rax = t185;

    // 0x142bf8235: and eax, r11d
    rax = t186;

    // 0x142bf8238: or eax, ecx
    rax = t187;

    // 0x142bf823a: add eax, r10d
    rax = t188;

    // 0x142bf823d: shl eax, 0x10
    rax = t189;

    // 0x142bf8240: or eax, r13d
    rax = t190;

    // 0x142bf8248: add eax, ecx
    rax = t191;

    // 0x142bf824a: mov r9, qword ptr [rbp - 0x40]
    r9 = v4735;

    // 0x142bf8252: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3542;

    // 0x142bf826b: mov r10, qword ptr [rbp - 0x10]
    r10 = v7640;

    // 0x142bf8295: mov r8, qword ptr [rbp - 0x120]
    r8 = v3408;

    // 0x142bf829c: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3475;

    // 0x142bf82b7: mov r10, qword ptr [rbp - 0x128]
    r10 = v3555;

    // 0x142bf82be: sub r10, rdx
    r10 = v8065;

    // 0x142bf82d6: add rcx, rdx
    rcx = v8061;

    // 0x142bf82d9: mov rdx, rcx
    rdx = v8089;

    // 0x142bf82df: mov r13, qword ptr [rbp - 0xe0]
    r13 = v5451;

    // 0x142bf82e6: mov r11, r13
    r11 = v8107;

    // 0x142bf82ed: sub rdx, r11
    rdx = v8099;

    // 0x142bf82fa: add r10, rdx
    r10 = v8123;

    // 0x142bf82fd: mov r9, qword ptr [rbp - 0x148]
    r9 = v6174;

    // 0x142bf8308: sub rdx, r10
    rdx = v8115;

    // 0x142bf8315: add rbx, rdx
    rbx = v8147;

    // 0x142bf8318: add r11, rcx
    r11 = v8089;

    // 0x142bf831b: add r11, r10
    r11 = v8135;

    // 0x142bf8328: add r10, r11
    r10 = v8173;

    // 0x142bf832b: mov r15, qword ptr [rbp - 0x28]
    r15 = v6254;

    // 0x142bf8333: add r10, rbx
    r10 = v8175;

    // 0x142bf8336: mov rcx, qword ptr [rbp - 0x188]
    rcx = v4865;

    // 0x142bf833d: or rcx, qword ptr [rbp - 0x1a8]
    rcx = t192;

    // 0x142bf834e: mov r11, qword ptr [rbp - 0x100]
    r11 = v3568;

    // 0x142bf8358: or rcx, qword ptr [rbp - 0x180]
    rcx = t193;

    // 0x142bf835f: mov r12, qword ptr [rbp - 0x1b0]
    r12 = v2673;

    // 0x142bf8366: mov rbx, qword ptr [rbp - 0x58]
    rbx = v6275;

    // 0x142bf836e: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6457;

    // 0x142bf837a: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6573;

    // 0x142bf8386: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6602;

    // 0x142bf838f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6752;

    // 0x142bf839b: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6861;

    // 0x142bf83a7: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6900;

    // 0x142bf83b3: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7148;

    // 0x142bf83bf: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7179;

    // 0x142bf83e2: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8020;

    // 0x142bf83fd: setne al
    rax = t194;

    // 0x142bf8400: or al, byte ptr [rbp - 1]
    rax = t195;

    // 0x142bf8403: movzx eax, al
    rax = t196;

    // 0x142bf8406: or rax, r13
    rax = v8397;

    // 0x142bf8409: imul rdx, rax
    rdx = t197;

    // 0x142bf840d: add rdx, r11
    rdx = t198;

    // 0x142bf8410: mov rdi, r8
    rdi = v8039;

    // 0x142bf8413: mov rcx, r8
    rcx = v8039;

    // 0x142bf8416: sub rcx, rdx
    rcx = t199;

    // 0x142bf8423: add rsi, rcx
    rsi = t200;

    // 0x142bf8426: add rsi, qword ptr [rbp - 0x50]
    rsi = t201;

    // 0x142bf842e: mov r10, r9
    r10 = v8133;

    // 0x142bf8431: add rsi, rdx
    rsi = v8410;

    // 0x142bf843e: sub rcx, rsi
    rcx = t202;

    // 0x142bf8445: add rcx, rsi
    rcx = v8454;

    // 0x142bf8450: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v4462;

    // 0x142bf8457: mov r8, qword ptr [rbp - 0x168]
    r8 = v5522;

    // 0x142bf845e: sub r8, rdx
    r8 = t203;

    // 0x142bf8461: mov rcx, rdi
    rcx = v8418;

    // 0x142bf8464: add rdx, rdi
    rdx = t204;

    // 0x142bf8467: mov rsi, rdx
    rsi = v8509;

    // 0x142bf846a: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v5073;

    // 0x142bf8471: add rcx, rdi
    rcx = t205;

    // 0x142bf847e: sub rdx, rcx
    rdx = t206;

    // 0x142bf8481: imul rdx, rax
    rdx = t207;

    // 0x142bf8485: mov rax, qword ptr [rbp - 0x60]
    rax = v6152;

    // 0x142bf8489: sub rax, rdi
    rax = t208;

    // 0x142bf848c: sub rax, rdx
    rax = t209;

    // 0x142bf848f: mov rdi, rax
    rdi = v8553;

    // 0x142bf849c: add rax, rdi
    rax = t210;

    // 0x142bf849f: add rdx, rcx
    rdx = t211;

    // 0x142bf84ac: add rcx, rdx
    rcx = t212;

    // 0x142bf84b3: add rcx, rax
    rcx = v8583;

    // 0x142bf84c8: add rax, r8
    rax = t213;

    // 0x142bf84d5: add rcx, rsi
    rcx = t214;

    // 0x142bf84dc: add rcx, rax
    rcx = v8626;

    // 0x142bf84f1: mov rax, qword ptr [rbp - 0x80]
    rax = v4579;

    // 0x142bf84f5: imul rdx, rax
    rdx = t215;

    // 0x142bf8503: add rcx, rdx
    rcx = t216;

    // 0x142bf850b: sub rdx, rcx
    rdx = v8661;

    // 0x142bf8518: add rsi, rdx
    rsi = t217;

    // 0x142bf851b: add rsi, 0xab695
    rsi = t218;

    // 0x142bf8534: imul rax, rdi
    rax = t219;

    // 0x142bf8538: sub rdx, rsi
    rdx = v8679;

    // 0x142bf853b: add rdi, rdx
    rdi = t220;

    // 0x142bf8542: sub rdx, rdi
    rdx = v8715;

    // 0x142bf854f: add r8, rdx
    r8 = t221;

    // 0x142bf855a: sub rdx, r8
    rdx = v8735;

    // 0x142bf8567: add r9, rdx
    r9 = t222;

    // 0x142bf856e: sub rdx, r9
    rdx = v8757;

    // 0x142bf857b: add r10, rdx
    r10 = t223;

    // 0x142bf8582: add rax, qword ptr [rbp - 0x118]
    rax = t224;

    // 0x142bf8589: add rax, rcx
    rax = v8801;

    // 0x142bf858c: add rax, rsi
    rax = v8809;

    // 0x142bf858f: add rax, rdi
    rax = v8817;

    // 0x142bf8592: add rax, r8
    rax = v8825;

    // 0x142bf8595: add rax, r9
    rax = v8833;

    // 0x142bf8598: add rax, r10
    rax = v8841;

    // 0x142bf859b: add rax, rbx
    rax = t225;

    // 0x142bf85a8: add rcx, rax
    rcx = t226;

    // 0x142bf85b2: pop rbp
    rbp = v2057;

    // 0x1403f2ffd: mov rsp, r12
    rsp = v8225;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8240;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8253;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8266;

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
    r9 = v8279;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8292;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8305;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8318;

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
    rbx = v8331;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7389;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140043b58: mov rsi, r8
    rsi = v8907;

    // 0x140043b5b: mov rdi, rdx
    rdi = v8957;

    // 0x140043b5e: mov rbx, rcx
    rbx = v8901;

    // 0x140043b6b: mov rdx, rcx
    rdx = v8901;

    // 0x140043b72: mov r15, rdx
    r15 = v9176;

    // 0x140043b79: mov rcx, rdx
    rcx = v9176;

    // 0x140043b83: movabs r12, 0x284e605932263a14
    r12 = 0x284e605932263a14;

    // 0x140043b94: xor r15, rbx
    r15 = 0x31d37f35acaf3399;

    // 0x140043bb2: xor r13d, r13d
    r13 = 0x0;

    // 0x140043bb5: lea r14, [rsp + 0x30]
    r14 = 0x7fff001feec0;

    // 0x140043bba: mov rcx, r14
    rcx = v9247;

    // 0x14027c200: mov rax, rcx
    rax = v9249;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee00;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = 0x24299f09b30a8508;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t227;
    *(uint8_t*)0x7fff001fee4e = t228;
    *(uint8_t*)0x7fff001fee4d = t229;
    *(uint8_t*)0x7fff001fee4c = t230;
    *(uint8_t*)0x7fff001fee4b = t231;
    *(uint8_t*)0x7fff001fee4a = t232;
    *(uint8_t*)0x7fff001fee49 = t233;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t234;
    *(uint8_t*)0x7fff001fee76 = t235;
    *(uint8_t*)0x7fff001fee75 = t236;
    *(uint8_t*)0x7fff001fee74 = t237;
    *(uint8_t*)0x7fff001fee73 = t238;
    *(uint8_t*)0x7fff001fee72 = t239;
    *(uint8_t*)0x7fff001fee71 = t240;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t241;
    *(uint8_t*)0x7fff001fee96 = t242;
    *(uint8_t*)0x7fff001fee95 = t243;
    *(uint8_t*)0x7fff001fee94 = t244;
    *(uint8_t*)0x7fff001fee93 = t245;
    *(uint8_t*)0x7fff001fee92 = t246;
    *(uint8_t*)0x7fff001fee91 = t247;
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
    *(uint8_t*)0x7fff001feecf = t248;
    *(uint8_t*)0x7fff001feece = t249;
    *(uint8_t*)0x7fff001feecd = t250;
    *(uint8_t*)0x7fff001feecc = t251;
    *(uint8_t*)0x7fff001feecb = t252;
    *(uint8_t*)0x7fff001feeca = t253;
    *(uint8_t*)0x7fff001feec9 = t254;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t255;
    *(uint8_t*)0x7fff001fee26 = t256;
    *(uint8_t*)0x7fff001fee25 = t257;
    *(uint8_t*)0x7fff001fee24 = t258;
    *(uint8_t*)0x7fff001fee23 = t259;
    *(uint8_t*)0x7fff001fee22 = t260;
    *(uint8_t*)0x7fff001fee21 = t261;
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
    *(uint8_t*)0x7fff001fef2f = t262;
    *(uint8_t*)0x7fff001fef2e = t263;
    *(uint8_t*)0x7fff001fef2d = t264;
    *(uint8_t*)0x7fff001fef2c = t265;
    *(uint8_t*)0x7fff001fef2b = t266;
    *(uint8_t*)0x7fff001fef2a = t267;
    *(uint8_t*)0x7fff001fef29 = t268;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t269;
    *(uint8_t*)0x7fff001fef3e = t270;
    *(uint8_t*)0x7fff001fef3d = t271;
    *(uint8_t*)0x7fff001fef3c = t272;
    *(uint8_t*)0x7fff001fef3b = t273;
    *(uint8_t*)0x7fff001fef3a = t274;
    *(uint8_t*)0x7fff001fef39 = t275;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t276;
    *(uint8_t*)0x7fff001fef46 = t277;
    *(uint8_t*)0x7fff001fef45 = t278;
    *(uint8_t*)0x7fff001fef44 = t279;
    *(uint8_t*)0x7fff001fef43 = t280;
    *(uint8_t*)0x7fff001fef42 = t281;
    *(uint8_t*)0x7fff001fef41 = t282;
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
    *(uint8_t*)0x7fff001fef67 = t283;
    *(uint8_t*)0x7fff001fef66 = t284;
    *(uint8_t*)0x7fff001fef65 = t285;
    *(uint8_t*)0x7fff001fef64 = t286;
    *(uint8_t*)0x7fff001fef63 = t287;
    *(uint8_t*)0x7fff001fef62 = t288;
    *(uint8_t*)0x7fff001fef61 = t289;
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t290;
    *(uint8_t*)0x7fff001fef96 = t291;
    *(uint8_t*)0x7fff001fef95 = t292;
    *(uint8_t*)0x7fff001fef94 = t293;
    *(uint8_t*)0x7fff001fef93 = t294;
    *(uint8_t*)0x7fff001fef92 = t295;
    *(uint8_t*)0x7fff001fef91 = t296;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t297;
    *(uint8_t*)0x7fff001fef9e = t298;
    *(uint8_t*)0x7fff001fef9d = t299;
    *(uint8_t*)0x7fff001fef9c = t300;
    *(uint8_t*)0x7fff001fef9b = t301;
    *(uint8_t*)0x7fff001fef9a = t302;
    *(uint8_t*)0x7fff001fef99 = t303;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t304;
    *(uint8_t*)0x7fff001fefb6 = t305;
    *(uint8_t*)0x7fff001fefb5 = t306;
    *(uint8_t*)0x7fff001fefb4 = t307;
    *(uint8_t*)0x7fff001fefb3 = t308;
    *(uint8_t*)0x7fff001fefb2 = t309;
    *(uint8_t*)0x7fff001fefb1 = t310;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140418660: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400df733: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400df741: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1400df753: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1400df765: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1400df77a: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x142bf71ff: push rbp
    *(uint8_t*)0x7fff001fee37 = t283;
    *(uint8_t*)0x7fff001fee36 = t284;
    *(uint8_t*)0x7fff001fee35 = t285;
    *(uint8_t*)0x7fff001fee34 = t286;
    *(uint8_t*)0x7fff001fee33 = t287;
    *(uint8_t*)0x7fff001fee32 = t288;
    *(uint8_t*)0x7fff001fee31 = t289;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142bf7212: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2831;

    // 0x142bf7221: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2844;

    // 0x142bf722f: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x59a87ed78f700885;

    // 0x142bf7243: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x59a87ed78f700886;

    // 0x142bf72df: mov dword ptr [rbp - 0xd0], edi
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint8_t*)0x7fff001fed60 = 0x1;
    *(uint32_t*)0x7fff001fed60 = 0x1;

    // 0x142bf72f5: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v2947;

    // 0x142bf731b: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2987;

    // 0x142bf7331: mov dword ptr [rbp - 0xd4], eax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint32_t*)0x7fff001fed5c = 0x1;

    // 0x142bf737f: mov dword ptr [rbp - 0xcc], eax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint32_t*)0x7fff001fed64 = 0x1;

    // 0x142bf738e: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v3250;

    // 0x142bf73b9: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t311;
    *(uint8_t*)0x7fff001fed2e = t312;
    *(uint8_t*)0x7fff001fed2d = t313;
    *(uint8_t*)0x7fff001fed2c = t314;
    *(uint8_t*)0x7fff001fed2b = t315;
    *(uint8_t*)0x7fff001fed2a = t316;
    *(uint8_t*)0x7fff001fed29 = t317;
    *(uint64_t*)0x7fff001fed28 = v3314;

    // 0x142bf73e7: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2888;

    // 0x142bf7404: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x64;
    *(uint8_t*)0x7fff001fed16 = 0xb8;
    *(uint8_t*)0x7fff001fed15 = 0x94;
    *(uint8_t*)0x7fff001fed14 = 0x36;
    *(uint8_t*)0x7fff001fed13 = 0x69;
    *(uint8_t*)0x7fff001fed12 = 0xe1;
    *(uint8_t*)0x7fff001fed11 = 0xc4;
    *(uint64_t*)0x7fff001fed10 = v3408;

    // 0x142bf7410: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t318;
    *(uint8_t*)0x7fff001feda6 = t319;
    *(uint8_t*)0x7fff001feda5 = t320;
    *(uint8_t*)0x7fff001feda4 = t321;
    *(uint8_t*)0x7fff001feda3 = t322;
    *(uint8_t*)0x7fff001feda2 = t323;
    *(uint8_t*)0x7fff001feda1 = t324;
    *(uint64_t*)0x7fff001feda0 = v3421;

    // 0x142bf741c: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t325;
    *(uint8_t*)0x7fff001fed9e = t326;
    *(uint8_t*)0x7fff001fed9d = t327;
    *(uint8_t*)0x7fff001fed9c = t328;
    *(uint8_t*)0x7fff001fed9b = t329;
    *(uint8_t*)0x7fff001fed9a = t330;
    *(uint8_t*)0x7fff001fed99 = t331;
    *(uint64_t*)0x7fff001fed98 = v3434;

    // 0x142bf7428: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x60;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x4;
    *(uint64_t*)0x7fff001fecd8 = v3447;

    // 0x142bf743f: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3462;

    // 0x142bf7453: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t332;
    *(uint8_t*)0x7fff001fedce = t333;
    *(uint8_t*)0x7fff001fedcd = t334;
    *(uint8_t*)0x7fff001fedcc = t335;
    *(uint8_t*)0x7fff001fedcb = t336;
    *(uint8_t*)0x7fff001fedca = t337;
    *(uint8_t*)0x7fff001fedc9 = t338;
    *(uint64_t*)0x7fff001fedc8 = v3477;

    // 0x142bf745f: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t339;
    *(uint8_t*)0x7fff001fecd6 = t340;
    *(uint8_t*)0x7fff001fecd5 = t341;
    *(uint8_t*)0x7fff001fecd4 = t342;
    *(uint8_t*)0x7fff001fecd3 = t343;
    *(uint8_t*)0x7fff001fecd2 = t344;
    *(uint8_t*)0x7fff001fecd1 = t345;
    *(uint64_t*)0x7fff001fecd0 = v3490;

    // 0x142bf746e: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = t346;
    *(uint8_t*)0x7fff001feca6 = t347;
    *(uint8_t*)0x7fff001feca5 = t348;
    *(uint8_t*)0x7fff001feca4 = t349;
    *(uint8_t*)0x7fff001feca3 = t350;
    *(uint8_t*)0x7fff001feca2 = t351;
    *(uint8_t*)0x7fff001feca1 = t352;
    *(uint64_t*)0x7fff001feca0 = v3503;

    // 0x142bf747d: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t353;
    *(uint8_t*)0x7fff001fedc6 = t354;
    *(uint8_t*)0x7fff001fedc5 = t355;
    *(uint8_t*)0x7fff001fedc4 = t356;
    *(uint8_t*)0x7fff001fedc3 = t357;
    *(uint8_t*)0x7fff001fedc2 = t358;
    *(uint8_t*)0x7fff001fedc1 = t359;
    *(uint64_t*)0x7fff001fedc0 = v3516;

    // 0x142bf7489: mov qword ptr [rbp - 0x1b8], r8
    *(uint8_t*)0x7fff001fec7f = t360;
    *(uint8_t*)0x7fff001fec7e = t361;
    *(uint8_t*)0x7fff001fec7d = t362;
    *(uint8_t*)0x7fff001fec7c = t363;
    *(uint8_t*)0x7fff001fec7b = t364;
    *(uint8_t*)0x7fff001fec7a = t365;
    *(uint8_t*)0x7fff001fec79 = t366;
    *(uint64_t*)0x7fff001fec78 = v3529;

    // 0x142bf7498: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0xe7;
    *(uint8_t*)0x7fff001fed8e = 0x3d;
    *(uint8_t*)0x7fff001fed8d = 0xbe;
    *(uint8_t*)0x7fff001fed8c = 0x9d;
    *(uint8_t*)0x7fff001fed8b = 0x20;
    *(uint8_t*)0x7fff001fed8a = 0x55;
    *(uint8_t*)0x7fff001fed89 = 0x1e;
    *(uint64_t*)0x7fff001fed88 = v3542;

    // 0x142bf74a7: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = 0xc7;
    *(uint8_t*)0x7fff001fed0e = 0x71;
    *(uint8_t*)0x7fff001fed0d = 0xaa;
    *(uint8_t*)0x7fff001fed0c = 0x53;
    *(uint8_t*)0x7fff001fed0b = 0xe;
    *(uint8_t*)0x7fff001fed0a = 0xc7;
    *(uint8_t*)0x7fff001fed09 = 0x66;
    *(uint64_t*)0x7fff001fed08 = v3555;

    // 0x142bf74b6: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x25;
    *(uint8_t*)0x7fff001fed36 = 0x28;
    *(uint8_t*)0x7fff001fed35 = 0xf0;
    *(uint8_t*)0x7fff001fed34 = 0x96;
    *(uint8_t*)0x7fff001fed33 = 0xf;
    *(uint8_t*)0x7fff001fed32 = 0xd7;
    *(uint8_t*)0x7fff001fed31 = 0x81;
    *(uint64_t*)0x7fff001fed30 = v3568;

    // 0x142bf74c2: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3581;

    // 0x142bf74ce: mov dword ptr [r14 + r9], r11d
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x142bf7505: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v3475;

    // 0x142bf75ae: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3835;

    // 0x142bf75c7: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x3b;
    *(uint8_t*)0x7fff001fed26 = 0x56;
    *(uint8_t*)0x7fff001fed25 = 0x1c;
    *(uint8_t*)0x7fff001fed24 = 0x6c;
    *(uint8_t*)0x7fff001fed23 = 0x30;
    *(uint8_t*)0x7fff001fed22 = 0xc8;
    *(uint8_t*)0x7fff001fed21 = 0x1e;
    *(uint64_t*)0x7fff001fed20 = v3858;

    // 0x142bf75d2: mov qword ptr [rbp - 0x170], rbx
    *(uint8_t*)0x7fff001fecc7 = t367;
    *(uint8_t*)0x7fff001fecc6 = t368;
    *(uint8_t*)0x7fff001fecc5 = t369;
    *(uint8_t*)0x7fff001fecc4 = t370;
    *(uint8_t*)0x7fff001fecc3 = t371;
    *(uint8_t*)0x7fff001fecc2 = t372;
    *(uint8_t*)0x7fff001fecc1 = t373;
    *(uint64_t*)0x7fff001fecc0 = v3876;

    // 0x142bf75e6: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = t374;
    *(uint8_t*)0x7fff001fecbe = t375;
    *(uint8_t*)0x7fff001fecbd = t376;
    *(uint8_t*)0x7fff001fecbc = t377;
    *(uint8_t*)0x7fff001fecbb = t378;
    *(uint8_t*)0x7fff001fecba = t379;
    *(uint8_t*)0x7fff001fecb9 = t380;
    *(uint64_t*)0x7fff001fecb8 = v3891;

    // 0x142bf75f4: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = t381;
    *(uint8_t*)0x7fff001fec9e = t382;
    *(uint8_t*)0x7fff001fec9d = t383;
    *(uint8_t*)0x7fff001fec9c = t384;
    *(uint8_t*)0x7fff001fec9b = t385;
    *(uint8_t*)0x7fff001fec9a = t386;
    *(uint8_t*)0x7fff001fec99 = t387;
    *(uint64_t*)0x7fff001fec98 = v3912;

    // 0x142bf7612: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0xa4f4008d12fdecf7;

    // 0x142bf7615: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x142bf7626: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0xa4f4008d12fdecf8;

    // 0x142bf7630: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3973;

    // 0x142bf763b: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3986;

    // 0x142bf76ab: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x81;
    *(uint8_t*)0x7fff001fedee = 0x2f;
    *(uint8_t*)0x7fff001feded = 0xce;
    *(uint8_t*)0x7fff001fedec = 0xba;
    *(uint64_t*)0x7fff001fede8 = v4126;

    // 0x142bf76f6: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v4207;

    // 0x142bf77cd: mov qword ptr [rbp - 0x1c0], r8
    *(uint8_t*)0x7fff001fec77 = t388;
    *(uint8_t*)0x7fff001fec76 = t389;
    *(uint8_t*)0x7fff001fec75 = t390;
    *(uint8_t*)0x7fff001fec74 = t391;
    *(uint8_t*)0x7fff001fec73 = t392;
    *(uint8_t*)0x7fff001fec72 = t393;
    *(uint8_t*)0x7fff001fec71 = t394;
    *(uint64_t*)0x7fff001fec70 = v4462;

    // 0x142bf7824: cmp r15, rcx
    *(bytes<0>*)<sym> = t395;

    // 0x142bf782f: and eax, r9d
    *(bytes<0>*)<sym> = t396;

    // 0x142bf7832: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t397;
    *(uint8_t*)0x7fff001fedb6 = t398;
    *(uint8_t*)0x7fff001fedb5 = t399;
    *(uint8_t*)0x7fff001fedb4 = t400;
    *(uint8_t*)0x7fff001fedb3 = t401;
    *(uint8_t*)0x7fff001fedb2 = t402;
    *(uint8_t*)0x7fff001fedb1 = t403;
    *(uint64_t*)0x7fff001fedb0 = v4579;

    // 0x142bf7865: mov qword ptr [rbp - 0x1b0], r12
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x7f;
    *(uint8_t*)0x7fff001fec84 = 0xff;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x1f;
    *(uint8_t*)0x7fff001fec81 = 0xee;
    *(uint64_t*)0x7fff001fec80 = v2673;

    // 0x142bf78b6: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4735;

    // 0x142bf78d0: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t404;
    *(uint8_t*)0x7fff001fec8e = t405;
    *(uint8_t*)0x7fff001fec8d = t406;
    *(uint8_t*)0x7fff001fec8c = t407;
    *(uint8_t*)0x7fff001fec8b = t408;
    *(uint8_t*)0x7fff001fec8a = t409;
    *(uint8_t*)0x7fff001fec89 = t410;
    *(uint64_t*)0x7fff001fec88 = v4768;

    // 0x142bf78da: mov r14d, ecx
    *(bytes<0>*)<sym> = t411;

    // 0x142bf78dd: mov dword ptr [rbp - 0x14], ecx
    *(uint8_t*)0x7fff001fee1c = t412;
    *(uint32_t*)0x7fff001fee1c = t411;

    // 0x142bf791e: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t413;
    *(uint8_t*)0x7fff001fecae = t414;
    *(uint8_t*)0x7fff001fecad = t415;
    *(uint8_t*)0x7fff001fecac = t416;
    *(uint8_t*)0x7fff001fecab = t417;
    *(uint8_t*)0x7fff001fecaa = t418;
    *(uint8_t*)0x7fff001feca9 = t419;
    *(uint64_t*)0x7fff001feca8 = v4865;

    // 0x142bf7928: mov r12d, ecx
    *(bytes<0>*)<sym> = t420;

    // 0x142bf792b: mov dword ptr [rbp - 0xc8], ecx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = t421;
    *(uint32_t*)0x7fff001fed68 = t420;

    // 0x142bf796d: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t422;
    *(uint8_t*)0x7fff001fecb6 = t423;
    *(uint8_t*)0x7fff001fecb5 = t424;
    *(uint8_t*)0x7fff001fecb4 = t425;
    *(uint8_t*)0x7fff001fecb3 = t426;
    *(uint8_t*)0x7fff001fecb2 = t427;
    *(uint8_t*)0x7fff001fecb1 = t428;
    *(uint64_t*)0x7fff001fecb0 = v4955;

    // 0x142bf797c: mov dword ptr [rbp - 0xc4], eax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = t429;
    *(uint32_t*)0x7fff001fed6c = t430;

    // 0x142bf79b0: movzx ecx, r10b
    *(bytes<0>*)<sym> = t431;
    *(bytes<0>*)<sym> = t432;

    // 0x142bf79b6: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5044;

    // 0x142bf79c7: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = t433;
    *(uint8_t*)0x7fff001fec96 = t434;
    *(uint8_t*)0x7fff001fec95 = t435;
    *(uint8_t*)0x7fff001fec94 = t436;
    *(uint8_t*)0x7fff001fec93 = t437;
    *(uint8_t*)0x7fff001fec92 = t438;
    *(uint8_t*)0x7fff001fec91 = t439;
    *(uint64_t*)0x7fff001fec90 = v5073;

    // 0x142bf7a56: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd417ef34e8e523fb;

    // 0x142bf7a60: mov dword ptr [rbp - 0xc0], esi
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed70 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x142bf7aa8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x458e3aa5dd442926;

    // 0x142bf7ab2: mov dword ptr [rbp - 0xbc], r8d
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x142bf7af5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x41fbbd074a7d9b84;

    // 0x142bf7b02: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v5429;

    // 0x142bf7b11: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5451;

    // 0x142bf7b47: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0x31;
    *(uint8_t*)0x7fff001fecce = 0xed;
    *(uint8_t*)0x7fff001feccd = 0x98;
    *(uint8_t*)0x7fff001feccc = 0xea;
    *(uint8_t*)0x7fff001feccb = 0x7c;
    *(uint8_t*)0x7fff001fecca = 0x61;
    *(uint8_t*)0x7fff001fecc9 = 0xfb;
    *(uint64_t*)0x7fff001fecc8 = v5522;

    // 0x142bf7be0: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5705;

    // 0x142bf7bfd: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0xb1;
    *(uint8_t*)0x7fff001fecf6 = 0x1d;
    *(uint8_t*)0x7fff001fecf5 = 0xa8;
    *(uint8_t*)0x7fff001fecf4 = 0x20;
    *(uint8_t*)0x7fff001fecf3 = 0x5;
    *(uint8_t*)0x7fff001fecf2 = 0x27;
    *(uint8_t*)0x7fff001fecf1 = 0xb0;
    *(uint64_t*)0x7fff001fecf0 = v5738;

    // 0x142bf7c0a: mov dword ptr [rbp - 0xb8], ecx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x142bf7c54: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x99;
    *(uint8_t*)0x7fff001fecfe = 0xde;
    *(uint8_t*)0x7fff001fecfd = 0xee;
    *(uint8_t*)0x7fff001fecfc = 0x15;
    *(uint8_t*)0x7fff001fecfb = 0x7;
    *(uint8_t*)0x7fff001fecfa = 0x64;
    *(uint8_t*)0x7fff001fecf9 = 0x2b;
    *(uint64_t*)0x7fff001fecf8 = v5843;

    // 0x142bf7c60: mov dword ptr [rbp - 0xb4], ecx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x142bf7ca0: mov qword ptr [rcx + r14], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x4;
    *(uint8_t*)0x7fff001ff009 = 0x3b;
    *(uint64_t*)0x7fff001ff008 = v5916;

    // 0x142bf7cbb: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x36;
    *(uint8_t*)0x7fff001fed06 = 0xf7;
    *(uint8_t*)0x7fff001fed05 = 0x35;
    *(uint8_t*)0x7fff001fed04 = 0x79;
    *(uint8_t*)0x7fff001fed03 = 0xba;
    *(uint8_t*)0x7fff001fed02 = 0xbe;
    *(uint8_t*)0x7fff001fed01 = 0xa1;
    *(uint64_t*)0x7fff001fed00 = v5951;

    // 0x142bf7ccc: mov dword ptr [rbp - 0x48], r8d
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x142bf7d07: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x87;
    *(uint8_t*)0x7fff001fede6 = 0x46;
    *(uint8_t*)0x7fff001fede5 = 0x71;
    *(uint8_t*)0x7fff001fede4 = 0xce;
    *(uint8_t*)0x7fff001fede3 = 0x1b;
    *(uint8_t*)0x7fff001fede2 = 0xaa;
    *(uint8_t*)0x7fff001fede1 = 0x9a;
    *(uint64_t*)0x7fff001fede0 = v6047;

    // 0x142bf7d55: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0xd6;
    *(uint8_t*)0x7fff001fedd6 = 0xf5;
    *(uint8_t*)0x7fff001fedd5 = 0x9;
    *(uint8_t*)0x7fff001fedd4 = 0x56;
    *(uint8_t*)0x7fff001fedd3 = 0x93;
    *(uint8_t*)0x7fff001fedd2 = 0xc;
    *(uint8_t*)0x7fff001fedd1 = 0x46;
    *(uint64_t*)0x7fff001fedd0 = v6152;

    // 0x142bf7da7: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t440;
    *(uint8_t*)0x7fff001fedde = t441;
    *(uint8_t*)0x7fff001feddd = t442;
    *(uint8_t*)0x7fff001feddc = t443;
    *(uint8_t*)0x7fff001feddb = t444;
    *(uint8_t*)0x7fff001fedda = t445;
    *(uint8_t*)0x7fff001fedd9 = t446;
    *(uint64_t*)0x7fff001fedd8 = v6275;

    // 0x142bf7e20: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v6174;

    // 0x142bf7e34: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x60;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x4;
    *(uint64_t*)0x7fff001feda0 = v6457;

    // 0x142bf7e80: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t447;
    *(uint8_t*)0x7fff001fed9e = t448;
    *(uint8_t*)0x7fff001fed9d = t449;
    *(uint8_t*)0x7fff001fed9c = t450;
    *(uint8_t*)0x7fff001fed9b = t451;
    *(uint8_t*)0x7fff001fed9a = t452;
    *(uint8_t*)0x7fff001fed99 = t453;
    *(uint64_t*)0x7fff001fed98 = v6573;

    // 0x142bf7e9c: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6602;

    // 0x142bf7f07: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t454;
    *(uint8_t*)0x7fff001fedfe = t455;
    *(uint8_t*)0x7fff001fedfd = t456;
    *(uint8_t*)0x7fff001fedfc = t457;
    *(uint8_t*)0x7fff001fedfb = t458;
    *(uint8_t*)0x7fff001fedfa = t459;
    *(uint8_t*)0x7fff001fedf9 = t460;
    *(uint64_t*)0x7fff001fedf8 = v6752;

    // 0x142bf7f48: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v6254;

    // 0x142bf7f53: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6861;

    // 0x142bf7f79: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t461;
    *(uint8_t*)0x7fff001fee06 = t462;
    *(uint8_t*)0x7fff001fee05 = t463;
    *(uint8_t*)0x7fff001fee04 = t464;
    *(uint8_t*)0x7fff001fee03 = t465;
    *(uint8_t*)0x7fff001fee02 = t466;
    *(uint8_t*)0x7fff001fee01 = t467;
    *(uint64_t*)0x7fff001fee00 = v6900;

    // 0x142bf8045: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t468;
    *(uint8_t*)0x7fff001fedbe = t469;
    *(uint8_t*)0x7fff001fedbd = t470;
    *(uint8_t*)0x7fff001fedbc = t471;
    *(uint8_t*)0x7fff001fedbb = t472;
    *(uint8_t*)0x7fff001fedba = t473;
    *(uint8_t*)0x7fff001fedb9 = t474;
    *(uint64_t*)0x7fff001fedb8 = v7148;

    // 0x142bf8062: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t475;
    *(uint8_t*)0x7fff001fedc6 = t476;
    *(uint8_t*)0x7fff001fedc5 = t477;
    *(uint8_t*)0x7fff001fedc4 = t478;
    *(uint8_t*)0x7fff001fedc3 = t479;
    *(uint8_t*)0x7fff001fedc2 = t480;
    *(uint8_t*)0x7fff001fedc1 = t481;
    *(uint64_t*)0x7fff001fedc0 = v7179;

    // 0x142bf80fa: mov ebx, r10d
    *(bytes<0>*)<sym> = t482;

    // 0x142bf80fd: and ebx, edx
    *(bytes<0>*)<sym> = t483;

    // 0x142bf8106: lea r13d, [r8 + r9]
    *(bytes<0>*)<sym> = t484;

    // 0x142bf810a: and r13d, edx
    *(bytes<0>*)<sym> = t485;

    // 0x142bf810d: lea edi, [r8 + r9]
    *(bytes<0>*)<sym> = t484;

    // 0x142bf8111: add edi, 0x20
    *(bytes<0>*)<sym> = t486;

    // 0x142bf8114: and edi, edx
    *(bytes<0>*)<sym> = t487;

    // 0x142bf8121: mov r12d, esi
    *(bytes<0>*)<sym> = t488;

    // 0x142bf8124: and r12d, edx
    *(bytes<0>*)<sym> = t489;

    // 0x142bf812a: cmp ebx, r13d
    *(bytes<0>*)<sym> = t490;

    // 0x142bf8131: add r9d, r11d
    *(bytes<0>*)<sym> = t491;

    // 0x142bf8134: lea ebx, [r9 + rsi]
    *(bytes<0>*)<sym> = t492;

    // 0x142bf8138: and ebx, edx
    *(bytes<0>*)<sym> = t493;

    // 0x142bf813a: cmp edi, r13d
    *(bytes<0>*)<sym> = t494;

    // 0x142bf813d: adc esi, r9d
    *(bytes<0>*)<sym> = t495;

    // 0x142bf8140: and edx, esi
    *(bytes<0>*)<sym> = t496;

    // 0x142bf8142: shl esi, 0x18
    *(bytes<0>*)<sym> = t497;

    // 0x142bf8145: or esi, edi
    *(bytes<0>*)<sym> = t498;

    // 0x142bf8147: mov edi, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t420;

    // 0x142bf814d: and edi, dword ptr [rbp - 0xc4]
    *(bytes<0>*)<sym> = t499;

    // 0x142bf815a: mov eax, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = t411;

    // 0x142bf8162: mov dword ptr [rbp - 0x14], eax
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x142bf816a: add esi, edi
    *(bytes<0>*)<sym> = t500;

    // 0x142bf8197: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v7640;

    // 0x142bf8208: shr r13d, 8
    *(bytes<0>*)<sym> = t501;

    // 0x142bf821b: cmp edx, ebx
    *(bytes<0>*)<sym> = t502;

    // 0x142bf8223: cmp r12d, ebx
    *(bytes<0>*)<sym> = t503;

    // 0x142bf822b: test r9d, 0xffffff
    *(bytes<0>*)<sym> = t504;

    // 0x142bf8235: and eax, r11d
    *(bytes<0>*)<sym> = t505;

    // 0x142bf8238: or eax, ecx
    *(bytes<0>*)<sym> = t506;

    // 0x142bf823a: add eax, r10d
    *(bytes<0>*)<sym> = t507;

    // 0x142bf823d: shl eax, 0x10
    *(bytes<0>*)<sym> = t508;

    // 0x142bf8240: or eax, r13d
    *(bytes<0>*)<sym> = t509;

    // 0x142bf8248: add eax, ecx
    *(bytes<0>*)<sym> = t510;

    // 0x142bf8291: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8020;

    // 0x142bf836a: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t511;
    *(uint8_t*)0x7fff001fee46 = t512;
    *(uint8_t*)0x7fff001fee45 = t513;
    *(uint8_t*)0x7fff001fee44 = t514;
    *(uint8_t*)0x7fff001fee43 = t515;
    *(uint8_t*)0x7fff001fee42 = t516;
    *(uint8_t*)0x7fff001fee41 = t517;
    *(uint64_t*)0x7fff001fee40 = v8227;

    // 0x142bf8375: mov qword ptr [r12 + 8], rcx
    *(uint64_t*)0x7fff001fee48 = v8240;

    // 0x142bf8381: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t518;
    *(uint8_t*)0x7fff001fee76 = t519;
    *(uint8_t*)0x7fff001fee75 = t520;
    *(uint8_t*)0x7fff001fee74 = t521;
    *(uint8_t*)0x7fff001fee73 = t522;
    *(uint8_t*)0x7fff001fee72 = t523;
    *(uint8_t*)0x7fff001fee71 = t524;
    *(uint64_t*)0x7fff001fee70 = v8253;

    // 0x142bf838a: mov qword ptr [r12 + 0x48], rcx
    *(uint64_t*)0x7fff001fee88 = v8266;

    // 0x142bf8393: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t525;
    *(uint8_t*)0x7fff001fef2e = t526;
    *(uint8_t*)0x7fff001fef2d = t527;
    *(uint8_t*)0x7fff001fef2c = t528;
    *(uint8_t*)0x7fff001fef2b = t529;
    *(uint8_t*)0x7fff001fef2a = t530;
    *(uint8_t*)0x7fff001fef29 = t531;
    *(uint64_t*)0x7fff001fef28 = v8279;

    // 0x142bf839f: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8292;

    // 0x142bf83ab: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t532;
    *(uint8_t*)0x7fff001fef3e = t533;
    *(uint8_t*)0x7fff001fef3d = t534;
    *(uint8_t*)0x7fff001fef3c = t535;
    *(uint8_t*)0x7fff001fef3b = t536;
    *(uint8_t*)0x7fff001fef3a = t537;
    *(uint8_t*)0x7fff001fef39 = t538;
    *(uint64_t*)0x7fff001fef38 = v8305;

    // 0x142bf83b7: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t539;
    *(uint8_t*)0x7fff001fef46 = t540;
    *(uint8_t*)0x7fff001fef45 = t541;
    *(uint8_t*)0x7fff001fef44 = t542;
    *(uint8_t*)0x7fff001fef43 = t543;
    *(uint8_t*)0x7fff001fef42 = t544;
    *(uint8_t*)0x7fff001fef41 = t545;
    *(uint64_t*)0x7fff001fef40 = v8318;

    // 0x142bf83c3: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t546;
    *(uint8_t*)0x7fff001fef96 = t547;
    *(uint8_t*)0x7fff001fef95 = t548;
    *(uint8_t*)0x7fff001fef94 = t549;
    *(uint8_t*)0x7fff001fef93 = t550;
    *(uint8_t*)0x7fff001fef92 = t551;
    *(uint8_t*)0x7fff001fef91 = t552;
    *(uint64_t*)0x7fff001fef90 = v8331;

    // 0x142bf83cb: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t553;
    *(uint8_t*)0x7fff001fefb6 = t554;
    *(uint8_t*)0x7fff001fefb5 = t555;
    *(uint8_t*)0x7fff001fefb4 = t556;
    *(uint8_t*)0x7fff001fefb3 = t557;
    *(uint8_t*)0x7fff001fefb2 = t558;
    *(uint8_t*)0x7fff001fefb1 = t559;
    *(uint64_t*)0x7fff001fefb0 = v7389;

    // 0x142bf83da: mov dword ptr [r12 + 0x198], ecx
    *(uint32_t*)0x7fff001fefd8 = 0x2c7300c5;

    // 0x142bf83ed: mov dword ptr [r12 + 0x19c], eax
    *(uint32_t*)0x7fff001fefdc = 0xa5f82e1f;

    // 0x142bf83f5: mov qword ptr [r12 + 0x1a0], r10
    *(uint64_t*)0x7fff001fefe0 = v8189;

    // 0x142bf8403: movzx eax, al
    *(bytes<0>*)<sym> = t560;
    *(bytes<0>*)<sym> = t561;

    // 0x142bf8448: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t562;
    *(uint8_t*)0x7fff001fefee = t563;
    *(uint8_t*)0x7fff001fefed = t564;
    *(uint8_t*)0x7fff001fefec = t565;
    *(uint8_t*)0x7fff001fefeb = t566;
    *(uint8_t*)0x7fff001fefea = t567;
    *(uint8_t*)0x7fff001fefe9 = t568;
    *(uint64_t*)0x7fff001fefe8 = v8476;

    // 0x142bf84b6: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t569;
    *(uint8_t*)0x7fff001feff6 = t570;
    *(uint8_t*)0x7fff001feff5 = t571;
    *(uint8_t*)0x7fff001feff4 = t572;
    *(uint8_t*)0x7fff001feff3 = t573;
    *(uint8_t*)0x7fff001feff2 = t574;
    *(uint8_t*)0x7fff001feff1 = t575;
    *(uint64_t*)0x7fff001feff0 = v8595;

    // 0x142bf84df: mov qword ptr [r12 + 0x1b8], rcx
    *(uint8_t*)0x7fff001fefff = t576;
    *(uint8_t*)0x7fff001feffe = t577;
    *(uint8_t*)0x7fff001feffd = t578;
    *(uint8_t*)0x7fff001feffc = t579;
    *(uint8_t*)0x7fff001feffb = t580;
    *(uint8_t*)0x7fff001feffa = t581;
    *(uint8_t*)0x7fff001feff9 = t582;
    *(uint64_t*)0x7fff001feff8 = v8638;

    // 0x1403f3000: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x30;
    *(uint64_t*)0x7fff001fee38 = 0x1403f3005;

    // 0x1403f300d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x30;
    *(uint64_t*)0x7fff001feff8 = 0x1403f3011;

    // 0x140043b16: push r15
    *(uint8_t*)0x7fff001feff7 = t583;
    *(uint8_t*)0x7fff001feff6 = t584;
    *(uint8_t*)0x7fff001feff5 = t585;
    *(uint8_t*)0x7fff001feff4 = t586;
    *(uint8_t*)0x7fff001feff3 = t587;
    *(uint8_t*)0x7fff001feff2 = t588;
    *(uint8_t*)0x7fff001feff1 = t589;
    *(uint64_t*)0x7fff001feff0 = v8937;

    // 0x140043b18: push r14
    *(uint8_t*)0x7fff001fefef = t590;
    *(uint8_t*)0x7fff001fefee = t591;
    *(uint8_t*)0x7fff001fefed = t592;
    *(uint8_t*)0x7fff001fefec = t593;
    *(uint8_t*)0x7fff001fefeb = t594;
    *(uint8_t*)0x7fff001fefea = t595;
    *(uint8_t*)0x7fff001fefe9 = t596;
    *(uint64_t*)0x7fff001fefe8 = v8913;

    // 0x140043b1a: push r13
    *(uint8_t*)0x7fff001fefe7 = t597;
    *(uint8_t*)0x7fff001fefe6 = t598;
    *(uint8_t*)0x7fff001fefe5 = t599;
    *(uint8_t*)0x7fff001fefe4 = t600;
    *(uint8_t*)0x7fff001fefe3 = t601;
    *(uint8_t*)0x7fff001fefe2 = t602;
    *(uint8_t*)0x7fff001fefe1 = t603;
    *(uint64_t*)0x7fff001fefe0 = v8935;

    // 0x140043b1c: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8911;

    // 0x140043b1e: push rsi
    *(uint8_t*)0x7fff001fefd7 = t604;
    *(uint8_t*)0x7fff001fefd6 = t605;
    *(uint8_t*)0x7fff001fefd5 = t606;
    *(uint8_t*)0x7fff001fefd4 = t607;
    *(uint8_t*)0x7fff001fefd3 = t608;
    *(uint8_t*)0x7fff001fefd2 = t609;
    *(uint8_t*)0x7fff001fefd1 = t610;
    *(uint64_t*)0x7fff001fefd0 = v8921;

    // 0x140043b1f: push rdi
    *(uint8_t*)0x7fff001fefcf = t611;
    *(uint8_t*)0x7fff001fefce = t612;
    *(uint8_t*)0x7fff001fefcd = t613;
    *(uint8_t*)0x7fff001fefcc = t614;
    *(uint8_t*)0x7fff001fefcb = t615;
    *(uint8_t*)0x7fff001fefca = t616;
    *(uint8_t*)0x7fff001fefc9 = t617;
    *(uint64_t*)0x7fff001fefc8 = v8953;

    // 0x140043b20: push rbx
    *(uint8_t*)0x7fff001fefc7 = t618;
    *(uint8_t*)0x7fff001fefc6 = t619;
    *(uint8_t*)0x7fff001fefc5 = t620;
    *(uint8_t*)0x7fff001fefc4 = t621;
    *(uint8_t*)0x7fff001fefc3 = t622;
    *(uint8_t*)0x7fff001fefc2 = t623;
    *(uint8_t*)0x7fff001fefc1 = t624;
    *(uint64_t*)0x7fff001fefc0 = v8951;

    // 0x140043b28: movdqa xmmword ptr [rsp + 0x120], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x140043b32: movdqa xmmword ptr [rsp + 0x110], xmm9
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

    // 0x140043b3c: movdqa xmmword ptr [rsp + 0x100], xmm8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x140043b46: movdqa xmmword ptr [rsp + 0xf0], xmm7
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

    // 0x140043b4f: movdqa xmmword ptr [rsp + 0xe0], xmm6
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

    // 0x140043bbf: call 0x14027c200
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x4;
    *(uint8_t*)0x7fff001fee89 = 0x3b;
    *(uint64_t*)0x7fff001fee88 = 0x140043bc4;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = 0x24299f09b30a852c;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = 0x24299f09b30a824c;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee87 = t625;
    *(uint8_t*)0x7fff001fee86 = t626;
    *(uint8_t*)0x7fff001fee85 = t627;
    *(uint8_t*)0x7fff001fee84 = t628;
    *(uint8_t*)0x7fff001fee83 = t629;
    *(uint8_t*)0x7fff001fee82 = t630;
    *(uint8_t*)0x7fff001fee81 = t631;
    *(uint64_t*)0x7fff001fee80 = v9168;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x1;
    *(uint8_t*)0x7fff001fee7b = 0x40;
    *(uint8_t*)0x7fff001fee7a = 0x27;
    *(uint8_t*)0x7fff001fee79 = 0xc3;
    *(uint64_t*)0x7fff001fee78 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee77 = 0x1;
    *(uint8_t*)0x7fff001fee76 = 0x1;
    *(uint8_t*)0x7fff001fee75 = 0x1;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x1;
    *(uint8_t*)0x7fff001fee72 = 0x1;
    *(uint8_t*)0x7fff001fee71 = 0x1;
    *(uint64_t*)0x7fff001fee70 = v9274;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee6f = 0x24;
    *(uint8_t*)0x7fff001fee6e = 0x29;
    *(uint8_t*)0x7fff001fee6d = 0x9f;
    *(uint8_t*)0x7fff001fee6c = 0x9;
    *(uint8_t*)0x7fff001fee6b = 0xb3;
    *(uint8_t*)0x7fff001fee6a = 0xa;
    *(uint8_t*)0x7fff001fee69 = 0x85;
    *(uint64_t*)0x7fff001fee68 = v9233;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v9276;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x7f;
    *(uint8_t*)0x7fff001fee5c = 0xff;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x1f;
    *(uint8_t*)0x7fff001fee59 = 0xee;
    *(uint64_t*)0x7fff001fee58 = v9249;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x7f;
    *(uint8_t*)0x7fff001fee54 = 0xff;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x1f;
    *(uint8_t*)0x7fff001fee51 = 0xee;
    *(uint64_t*)0x7fff001fee50 = v9270;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0x40;
    *(uint8_t*)0x7fff001fee1a = 0x27;
    *(uint8_t*)0x7fff001fee19 = 0xc3;
    *(uint64_t*)0x7fff001fee18 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x60;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x4;
    *(uint64_t*)0x7fff001fee10 = v9170;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x3;
    *(uint8_t*)0x7fff001fee01 = 0x6;
    *(uint32_t*)0x7fff001fee00 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee07 = 0x2;
    *(uint8_t*)0x7fff001fee06 = 0x10;
    *(uint8_t*)0x7fff001fee05 = 0x8;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee0b = 0x7f;
    *(uint8_t*)0x7fff001fee0a = 0xba;
    *(uint8_t*)0x7fff001fee09 = 0xe3;
    *(uint32_t*)0x7fff001fee08 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee0f = 0xbf;
    *(uint8_t*)0x7fff001fee0e = 0xeb;
    *(uint8_t*)0x7fff001fee0d = 0xfb;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint32_t*)0x7fff001fee0c = 0xbfebfbff;
```
