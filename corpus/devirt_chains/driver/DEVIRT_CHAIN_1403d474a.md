# Devirtualized pseudocode — chain driver_1403d474a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d474a` |
| seed | `0xbdd67b95174d943f` |
| insns_emulated | `3434` |
| expected_insns | `979` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x82d64af29ae0830e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 964 |
| raw mem_writes | 5837 |
| stmts after lifting | 2159 |
| constant-only writes before fold | 1114 |
| constant-only writes after fold  | 1114 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 570 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.85 |

## Final register state (meta.final_regs)

```
   rax = 0x82d64af29ae07098
   rcx = 0xf41b50660d318485
   rdx = 0x995ec93be2f725e9
   r12 = 0x600000000400
   r13 = 0x7fff001ff060
   rsp = 0x7fff001fefa8
   rip = 0x82d64af29ae08310
```

## CSE common sub-expressions

```
    t1 = (v2796 - v2792)
    t2 = (v2970 - v2792)
    t3 = (v3006 + v2985)
    t4 = (v3013 - v2932)
    t5 = (v3029 + v3021)
    t6 = (v2932 + v2792)
    t7 = (v3555 - v3557)
    t8 = zext<?>(v3582)
    t9 = zext<?>(v3585)
   t10 = concat(0x0, (0x1 | extract<7:0>(v3585)))
   t11 = zext<?>(v3881)
   t12 = (v3317 * v3882)
   t13 = (v3872 + v3884)
   t14 = (v3573 + v3898)
   t15 = (v3906 - v3913)
   t16 = (v3923 + v3915)
   t17 = (v3935 - v3913)
   t18 = (v3942 - v3952)
   t19 = (v3964 + v3956)
   t20 = (v3974 + v3898)
   t21 = (v3982 + v3952)
   t22 = (v4193 ^ v4189)
   t23 = (v4195 * v4189)
   t24 = (v4206 >> 0x3c)
   t25 = (v4215 >> 0x20)
   t26 = (v4217 >> (zext<64>(extract<7:0>(v4208)) & 0x3f))
   t27 = (v4233 ^ v4231)
   t28 = (v4237 * v4231)
   t29 = (v4248 >> 0x3c)
   t30 = (v4257 >> 0x20)
   t31 = (v4259 >> (zext<64>(extract<7:0>(v4250)) & 0x3f))
   t32 = (v4224 ^ v4202)
   t33 = (v4273 * v4189)
   t34 = (v4266 ^ v4244)
   t35 = (v4284 * v4231)
   t36 = (v4297 ^ v4295)
   t37 = (v4299 * v4295)
   t38 = (v4310 >> 0x3c)
   t39 = (v4319 >> 0x20)
   t40 = (v4321 >> (zext<64>(extract<7:0>(v4312)) & 0x3f))
   t41 = (v4328 ^ v4306)
   t42 = (v4335 * v4295)
   t43 = (v4342 ^ v4291)
   t44 = (v4355 ^ v4353)
   t45 = (v4357 * v4353)
   t46 = (v4368 >> 0x3c)
   t47 = (v4377 >> 0x20)
   t48 = (v4379 >> (zext<64>(extract<7:0>(v4370)) & 0x3f))
   t49 = (v4393 ^ v4346)
   t50 = (v4386 ^ v4364)
   t51 = (v4402 * v4353)
   t52 = (v4409 ^ v4291)
   t53 = (v4420 ^ v4413)
   t54 = (v4280 ^ v4291)
   t55 = (v4447 + v4429)
   t56 = (v4422 | v4395)
   t57 = concat(0x0, ((v4469 == 1) ? 0x1 : 0x0))
   t58 = (v4475 ^ v4473)
   t59 = (v4477 * v4473)
   t60 = (v4488 >> 0x3c)
   t61 = (v4497 >> 0x20)
   t62 = (v4499 >> (zext<64>(extract<7:0>(v4490)) & 0x3f))
   t63 = (v4506 ^ v4484)
   t64 = (v4513 * v4473)
   t65 = (v4520 ^ v4291)
   t66 = concat(0x0, ((v4539 == 1) ? 0x1 : 0x0))
   t67 = zext<?>(v4545)
   t68 = (v4449 * v4546)
   t69 = (v4590 - v4564)
   t70 = (v4600 + v4564)
   t71 = concat(extract<63:8>(v3882), (v3880 & 0x1))
   t72 = (v4880 - v4604)
   t73 = zext<?>(v4891)
   t74 = (v4882 * v4892)
   t75 = (v4604 + v4905)
   t76 = (v4920 - v4918)
   t77 = -(v4918)
   t78 = (v5044 - v4604)
   t79 = (v5051 - v4905)
   t80 = (v5059 - v4951)
   t81 = (v5075 + v5067)
   t82 = (v4930 - v5089)
   t83 = (v5099 + v5091)
   t84 = (v5492 - v4604)
   t85 = (v5499 - v4905)
   t86 = (v5507 - v4951)
   t87 = (v5539 + v5531)
   t88 = (v4604 + v3051)
   t89 = (v5549 + v4905)
   t90 = (v5557 + v5089)
   t91 = (v5573 + v5585)
   t92 = zext<?>(v5616)
   t93 = zext<?>(v5619)
   t94 = zext<?>(v5627)
   t95 = (0x1302d010 + v5614)
   t96 = (v5636 - v5628)
   t97 = (v5650 & v5648)
   t98 = (v5638 & v5648)
   t99 = (v5640 & v5648)
  t100 = (v5673 >> 0x23)
  t101 = (v5682 >> 0x22)
  t102 = zext<?>(v5691)
  t103 = concat(0x0, (((~(v5708) & ~(v5712)) == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v5716)
  t105 = zext<?>(v5732)
  t106 = zext<?>(v5741)
  t107 = zext<?>(v5750)
  t108 = (v5751 << 0x23)
  t109 = (v5759 | v5666)
  t110 = (v5773 - v5766)
  t111 = (v5783 * v4546)
  t112 = (v5785 + v5766)
  t113 = (v5791 - v5789)
  t114 = (v5785 + v5801)
  t115 = (v5775 - v5805)
  t116 = (v5821 * v5813)
  t117 = (v5853 - v5789)
  t118 = (v5872 - v5801)
  t119 = (v5880 - v5823)
  t120 = (v5888 + v5896)
  t121 = (v5789 + v5801)
  t122 = (v5823 + v5906)
  t123 = (v5910 + v5912)
  t124 = (v5827 - v5912)
  t125 = (v5939 - v5789)
  t126 = (v5946 - v5801)
  t127 = (v5954 - v5823)
  t128 = (v5962 - v5906)
  t129 = (v6000 + v5992)
  t130 = (v6044 - v6046)
  t131 = -(v6046)
  t132 = (v6131 >> 0x22)
  t133 = (v6159 & v6125)
  t134 = (v6125 - v6437)
  t135 = (v6456 - v6437)
  t136 = (v6507 - v5766)
  t137 = (v6519 | v4938)
  t138 = (v6521 | v6528)
  t139 = (v6544 | v6551)
  t140 = (v6553 * v6509)
  t141 = (v6560 + v5766)
  t142 = (v6606 - v6614)
  t143 = (v6676 * v6517)
  t144 = (v6649 + v6680)
  t145 = -(v6684)
  t146 = (v6694 + v6666)
  t147 = (v6680 + v6710)
  t148 = (v6678 - v6714)
  t149 = (v6739 * v6722)
  t150 = (v6732 - v6684)
  t151 = (v6745 - v6710)
  t152 = (v6753 - v6741)
  t153 = (v6769 + v6761)
  t154 = (v6710 + v6684)
  t155 = (v6722 - v6741)
  t156 = (v6779 + v6741)
  t157 = (v6787 - v6805)
  t158 = (v6795 + v6805)
  t159 = (v6825 + v6817)
  t160 = (v6873 - v2968)
  t161 = (v6875 - v5833)
  t162 = (v6893 + v6891)
  t163 = (v6596 + v2985)
  t164 = (v6991 * v6993)
  t165 = (v6999 * v6993)
  t166 = (v7005 * v7001)
  t167 = (v7007 + v6995)
  t168 = (v7019 * v7001)
  t169 = (v7025 * v6993)
  t170 = (v7031 * v6993)
  t171 = (v7027 + v7021)
  t172 = (v7033 + v7021)
  t173 = (v7011 + v7055)
  t174 = (v7045 - v7055)
  t175 = (v7037 - v7055)
  t176 = (v7067 * v6551)
  t177 = (v7059 + v7085)
  t178 = (v7075 - v7085)
  t179 = (v7116 + v7089)
  t180 = (v7297 - v7283)
  t181 = (v7323 | v7083)
  t182 = (v7330 * v7299)
  t183 = (v7337 + v7283)
  t184 = (v7360 - v7362)
  t185 = (v7372 * v7374)
  t186 = (v7380 * v7374)
  t187 = (v7374 * v7364)
  t188 = (v7362 + v7386)
  t189 = (v7283 - v7390)
  t190 = (v7386 + v7408)
  t191 = (v7364 - v7412)
  t192 = (v7428 + v7382)
  t193 = (v7442 - v7444)
  t194 = (v7446 * v7083)
  t195 = (v7382 - v7438)
  t196 = (v7466 + v7458)
  t197 = (v7468 + 0x45740)
  t198 = (v7476 * v7083)
  t199 = (v7083 * v7420)
  t200 = (v6437 - v7390)
  t201 = (v7494 - v7408)
  t202 = (v7502 - v7488)
  t203 = (v7390 + v7408)
  t204 = (v7488 + v7518)
  t205 = (v7522 + v7524)
  t206 = (v7420 - v7524)
  t207 = (v7546 - v7492)
  t208 = (v7548 - v7408)
  t209 = (v7556 - v7488)
  t210 = (v7564 - v7518)
  t211 = (v7444 + v3051)
  t212 = (v7629 + v7621)
  t213 = (v7631 + v7454)
  t214 = (v7458 - v7484)
  t215 = (v7668 + v7660)
  t216 = (v7660 - v7678)
  t217 = (v7690 + v7682)
  t218 = (v7376 + v3129)
  t219 = (v7704 + v7438)
  t220 = (v7712 + v7484)
  t221 = (v7720 + v7678)
  t222 = (v7744 + v7736)
  t223 = (v7746 + v5595)
  t224 = (v7930 * v7928)
  t225 = (v7936 >> 0x20)
  t226 = (v7945 >> 0x3c)
  t227 = (v7938 >> (zext<64>(extract<7:0>(v7947)) & 0x3f))
  t228 = (v7954 ^ v7932)
  t229 = (v7961 * v7928)
  t230 = (v7968 ^ v7796)
  t231 = (v7992 * v7972)
  t232 = (v7998 ^ v7796)
  t233 = (v8000 ^ v7994)
  t234 = (v7972 * v7926)
  t235 = (v8018 - v8014)
  t236 = extract<63:56>(v2048)
  t237 = extract<55:48>(v2048)
  t238 = extract<47:40>(v2048)
  t239 = extract<39:32>(v2048)
  t240 = extract<31:24>(v2048)
  t241 = extract<23:16>(v2048)
  t242 = extract<15:8>(v2048)
  t243 = extract<63:56>(v2050)
  t244 = extract<55:48>(v2050)
  t245 = extract<47:40>(v2050)
  t246 = extract<39:32>(v2050)
  t247 = extract<31:24>(v2050)
  t248 = extract<23:16>(v2050)
  t249 = extract<15:8>(v2050)
  t250 = extract<63:56>(v2054)
  t251 = extract<55:48>(v2054)
  t252 = extract<47:40>(v2054)
  t253 = extract<39:32>(v2054)
  t254 = extract<31:24>(v2054)
  t255 = extract<23:16>(v2054)
  t256 = extract<15:8>(v2054)
  t257 = extract<63:56>(v2058)
  t258 = extract<55:48>(v2058)
  t259 = extract<47:40>(v2058)
  t260 = extract<39:32>(v2058)
  t261 = extract<31:24>(v2058)
  t262 = extract<23:16>(v2058)
  t263 = extract<15:8>(v2058)
  t264 = extract<63:56>(v2056)
  t265 = extract<55:48>(v2056)
  t266 = extract<47:40>(v2056)
  t267 = extract<39:32>(v2056)
  t268 = extract<31:24>(v2056)
  t269 = extract<23:16>(v2056)
  t270 = extract<15:8>(v2056)
  t271 = extract<63:56>(v2051)
  t272 = extract<55:48>(v2051)
  t273 = extract<47:40>(v2051)
  t274 = extract<39:32>(v2051)
  t275 = extract<31:24>(v2051)
  t276 = extract<23:16>(v2051)
  t277 = extract<15:8>(v2051)
  t278 = extract<63:56>(v2053)
  t279 = extract<55:48>(v2053)
  t280 = extract<47:40>(v2053)
  t281 = extract<39:32>(v2053)
  t282 = extract<31:24>(v2053)
  t283 = extract<23:16>(v2053)
  t284 = extract<15:8>(v2053)
  t285 = extract<63:56>(v2055)
  t286 = extract<55:48>(v2055)
  t287 = extract<47:40>(v2055)
  t288 = extract<39:32>(v2055)
  t289 = extract<31:24>(v2055)
  t290 = extract<23:16>(v2055)
  t291 = extract<15:8>(v2055)
  t292 = extract<63:56>(v2057)
  t293 = extract<55:48>(v2057)
  t294 = extract<47:40>(v2057)
  t295 = extract<39:32>(v2057)
  t296 = extract<31:24>(v2057)
  t297 = extract<23:16>(v2057)
  t298 = extract<15:8>(v2057)
  t299 = extract<63:56>(v2403)
  t300 = extract<55:48>(v2403)
  t301 = extract<47:40>(v2403)
  t302 = extract<39:32>(v2403)
  t303 = extract<31:24>(v2403)
  t304 = extract<23:16>(v2403)
  t305 = extract<15:8>(v2403)
  t306 = extract<63:56>(v2059)
  t307 = extract<55:48>(v2059)
  t308 = extract<47:40>(v2059)
  t309 = extract<39:32>(v2059)
  t310 = extract<31:24>(v2059)
  t311 = extract<23:16>(v2059)
  t312 = extract<15:8>(v2059)
  t313 = extract<63:56>(v2049)
  t314 = extract<55:48>(v2049)
  t315 = extract<47:40>(v2049)
  t316 = extract<39:32>(v2049)
  t317 = extract<31:24>(v2049)
  t318 = extract<23:16>(v2049)
  t319 = extract<15:8>(v2049)
  t320 = extract<63:56>(v2792)
  t321 = extract<55:48>(v2792)
  t322 = extract<47:40>(v2792)
  t323 = extract<39:32>(v2792)
  t324 = extract<31:24>(v2792)
  t325 = extract<23:16>(v2792)
  t326 = extract<15:8>(v2792)
  t327 = extract<63:56>(v2985)
  t328 = extract<55:48>(v2985)
  t329 = extract<47:40>(v2985)
  t330 = extract<39:32>(v2985)
  t331 = extract<31:24>(v2985)
  t332 = extract<23:16>(v2985)
  t333 = extract<15:8>(v2985)
  t334 = extract<63:56>(v3064)
  t335 = extract<55:48>(v3064)
  t336 = extract<47:40>(v3064)
  t337 = extract<39:32>(v3064)
  t338 = extract<31:24>(v3064)
  t339 = extract<23:16>(v3064)
  t340 = extract<15:8>(v3064)
  t341 = extract<63:56>(v3077)
  t342 = extract<55:48>(v3077)
  t343 = extract<47:40>(v3077)
  t344 = extract<39:32>(v3077)
  t345 = extract<31:24>(v3077)
  t346 = extract<23:16>(v3077)
  t347 = extract<15:8>(v3077)
  t348 = extract<63:56>(v3103)
  t349 = extract<55:48>(v3103)
  t350 = extract<47:40>(v3103)
  t351 = extract<39:32>(v3103)
  t352 = extract<31:24>(v3103)
  t353 = extract<23:16>(v3103)
  t354 = extract<15:8>(v3103)
  t355 = extract<63:56>(v3116)
  t356 = extract<55:48>(v3116)
  t357 = extract<47:40>(v3116)
  t358 = extract<39:32>(v3116)
  t359 = extract<31:24>(v3116)
  t360 = extract<23:16>(v3116)
  t361 = extract<15:8>(v3116)
  t362 = extract<63:56>(v3142)
  t363 = extract<55:48>(v3142)
  t364 = extract<47:40>(v3142)
  t365 = extract<39:32>(v3142)
  t366 = extract<31:24>(v3142)
  t367 = extract<23:16>(v3142)
  t368 = extract<15:8>(v3142)
  t369 = extract<63:56>(v3168)
  t370 = extract<55:48>(v3168)
  t371 = extract<47:40>(v3168)
  t372 = extract<39:32>(v3168)
  t373 = extract<31:24>(v3168)
  t374 = extract<23:16>(v3168)
  t375 = extract<15:8>(v3168)
  t376 = extract<63:56>(v3181)
  t377 = extract<55:48>(v3181)
  t378 = extract<47:40>(v3181)
  t379 = extract<39:32>(v3181)
  t380 = extract<31:24>(v3181)
  t381 = extract<23:16>(v3181)
  t382 = extract<15:8>(v3181)
  t383 = extract<63:56>(v3194)
  t384 = extract<55:48>(v3194)
  t385 = extract<47:40>(v3194)
  t386 = extract<39:32>(v3194)
  t387 = extract<31:24>(v3194)
  t388 = extract<23:16>(v3194)
  t389 = extract<15:8>(v3194)
  t390 = extract<63:56>(v3207)
  t391 = extract<55:48>(v3207)
  t392 = extract<47:40>(v3207)
  t393 = extract<39:32>(v3207)
  t394 = extract<31:24>(v3207)
  t395 = extract<23:16>(v3207)
  t396 = extract<15:8>(v3207)
  t397 = extract<63:56>(v3220)
  t398 = extract<55:48>(v3220)
  t399 = extract<47:40>(v3220)
  t400 = extract<39:32>(v3220)
  t401 = extract<31:24>(v3220)
  t402 = extract<23:16>(v3220)
  t403 = extract<15:8>(v3220)
  t404 = extract<31:0>(v3580)
  t405 = (v3582 >> 0x1f)
  t406 = (0x1 | extract<7:0>(v3585))
  t407 = zext<?>(v3880)
  t408 = extract<63:56>(v4004)
  t409 = extract<55:48>(v4004)
  t410 = extract<47:40>(v4004)
  t411 = extract<39:32>(v4004)
  t412 = extract<31:24>(v4004)
  t413 = extract<23:16>(v4004)
  t414 = extract<15:8>(v4004)
  t415 = extract<63:56>(v4429)
  t416 = extract<55:48>(v4429)
  t417 = extract<47:40>(v4429)
  t418 = extract<39:32>(v4429)
  t419 = extract<31:24>(v4429)
  t420 = extract<23:16>(v4429)
  t421 = extract<15:8>(v4429)
  t422 = (v4524 - v4531)
  t423 = (extract<31:0>(v4543) & extract<31:0>(v4471))
  t424 = extract<63:56>(v4546)
  t425 = extract<55:48>(v4546)
  t426 = extract<47:40>(v4546)
  t427 = extract<39:32>(v4546)
  t428 = extract<31:24>(v4545)
  t429 = extract<23:16>(v4545)
  t430 = extract<15:8>(v4545)
  t431 = (v3880 & 0x1)
  t432 = zext<?>(v4890)
  t433 = extract<63:56>(v4892)
  t434 = extract<55:48>(v4892)
  t435 = extract<47:40>(v4892)
  t436 = extract<39:32>(v4892)
  t437 = extract<31:24>(v4891)
  t438 = extract<23:16>(v4891)
  t439 = extract<15:8>(v4891)
  t440 = extract<63:56>(v5595)
  t441 = extract<55:48>(v5595)
  t442 = extract<47:40>(v5595)
  t443 = extract<39:32>(v5595)
  t444 = extract<31:24>(v5595)
  t445 = extract<23:16>(v5595)
  t446 = extract<15:8>(v5595)
  t447 = extract<31:0>(v5614)
  t448 = (v5616 & 0x1302d010)
  t449 = (v5619 + v5619)
  t450 = (extract<31:0>(v5684) & 0x1d270c94)
  t451 = (v5666 - v5659)
  t452 = (extract<31:0>(v5714) | v5691)
  t453 = (v5659 - v5652)
  t454 = (extract<31:0>(v5675) + zext<?>(v5726))
  t455 = (v5732 - v5716)
  t456 = (v5741 + 0xe93864a)
  t457 = extract<63:56>(v6371)
  t458 = extract<55:48>(v6371)
  t459 = extract<47:40>(v6371)
  t460 = extract<39:32>(v6371)
  t461 = extract<31:24>(v6371)
  t462 = extract<23:16>(v6371)
  t463 = extract<15:8>(v6371)
  t464 = extract<63:56>(v6025)
  t465 = extract<55:48>(v6025)
  t466 = extract<47:40>(v6025)
  t467 = extract<39:32>(v6025)
  t468 = extract<31:24>(v6025)
  t469 = extract<23:16>(v6025)
  t470 = extract<15:8>(v6025)
  t471 = extract<63:56>(v6106)
  t472 = extract<55:48>(v6106)
  t473 = extract<47:40>(v6106)
  t474 = extract<39:32>(v6106)
  t475 = extract<31:24>(v6106)
  t476 = extract<23:16>(v6106)
  t477 = extract<15:8>(v6106)
  t478 = extract<63:56>(v6564)
  t479 = extract<55:48>(v6564)
  t480 = extract<47:40>(v6564)
  t481 = extract<39:32>(v6564)
  t482 = extract<31:24>(v6564)
  t483 = extract<23:16>(v6564)
  t484 = extract<15:8>(v6564)
  t485 = extract<63:56>(v6628)
  t486 = extract<55:48>(v6628)
  t487 = extract<47:40>(v6628)
  t488 = extract<39:32>(v6628)
  t489 = extract<31:24>(v6628)
  t490 = extract<23:16>(v6628)
  t491 = extract<15:8>(v6628)
  t492 = extract<63:56>(v6854)
  t493 = extract<55:48>(v6854)
  t494 = extract<47:40>(v6854)
  t495 = extract<39:32>(v6854)
  t496 = extract<31:24>(v6854)
  t497 = extract<23:16>(v6854)
  t498 = extract<15:8>(v6854)
  t499 = extract<63:56>(v6972)
  t500 = extract<55:48>(v6972)
  t501 = extract<47:40>(v6972)
  t502 = extract<39:32>(v6972)
  t503 = extract<31:24>(v6972)
  t504 = extract<23:16>(v6972)
  t505 = extract<15:8>(v6972)
  t506 = extract<63:56>(v7120)
  t507 = extract<55:48>(v7120)
  t508 = extract<47:40>(v7120)
  t509 = extract<39:32>(v7120)
  t510 = extract<31:24>(v7120)
  t511 = extract<23:16>(v7120)
  t512 = extract<15:8>(v7120)
  t513 = extract<63:56>(v7341)
  t514 = extract<55:48>(v7341)
  t515 = extract<47:40>(v7341)
  t516 = extract<39:32>(v7341)
  t517 = extract<31:24>(v7341)
  t518 = extract<23:16>(v7341)
  t519 = extract<15:8>(v7341)
  t520 = extract<63:56>(v7600)
  t521 = extract<55:48>(v7600)
  t522 = extract<47:40>(v7600)
  t523 = extract<39:32>(v7600)
  t524 = extract<31:24>(v7600)
  t525 = extract<23:16>(v7600)
  t526 = extract<15:8>(v7600)
  t527 = extract<63:56>(v7639)
  t528 = extract<55:48>(v7639)
  t529 = extract<47:40>(v7639)
  t530 = extract<39:32>(v7639)
  t531 = extract<31:24>(v7639)
  t532 = extract<23:16>(v7639)
  t533 = extract<15:8>(v7639)
  t534 = extract<63:56>(v7810)
  t535 = extract<55:48>(v7810)
  t536 = extract<47:40>(v7810)
  t537 = extract<39:32>(v7810)
  t538 = extract<31:24>(v7810)
  t539 = extract<23:16>(v7810)
  t540 = extract<15:8>(v7810)
  t541 = extract<63:56>(v7842)
  t542 = extract<55:48>(v7842)
  t543 = extract<47:40>(v7842)
  t544 = extract<39:32>(v7842)
  t545 = extract<31:24>(v7842)
  t546 = extract<23:16>(v7842)
  t547 = extract<15:8>(v7842)
  t548 = extract<63:56>(v7840)
  t549 = extract<55:48>(v7840)
  t550 = extract<47:40>(v7840)
  t551 = extract<39:32>(v7840)
  t552 = extract<31:24>(v7840)
  t553 = extract<23:16>(v7840)
  t554 = extract<15:8>(v7840)
  t555 = extract<63:56>(v7846)
  t556 = extract<55:48>(v7846)
  t557 = extract<47:40>(v7846)
  t558 = extract<39:32>(v7846)
  t559 = extract<31:24>(v7846)
  t560 = extract<23:16>(v7846)
  t561 = extract<15:8>(v7846)
  t562 = extract<7:0>(v8020)
  t563 = (0x2 * extract<7:0>(v8020))
  t564 = (0x3 * extract<7:0>(v8020))
  t565 = (0x4 * extract<7:0>(v8020))
  t566 = (0x5 * extract<7:0>(v8020))
  t567 = (0x6 * extract<7:0>(v8020))
  t568 = (0x7 * extract<7:0>(v8020))
  t569 = (0x8 * extract<7:0>(v8020))
  t570 = (0x9 * extract<7:0>(v8020))
  t571 = (0xa * extract<7:0>(v8020))
  t572 = (0xb * extract<7:0>(v8020))
  t573 = (0xc * extract<7:0>(v8020))
  t574 = (0xd * extract<7:0>(v8020))
  t575 = (0xe * extract<7:0>(v8020))
  t576 = (0xf * extract<7:0>(v8020))
  t577 = (0x10 * extract<7:0>(v8020))
  t578 = (0x11 * extract<7:0>(v8020))
  t579 = (0x12 * extract<7:0>(v8020))
  t580 = (0x13 * extract<7:0>(v8020))
  t581 = (0x14 * extract<7:0>(v8020))
  t582 = (0x15 * extract<7:0>(v8020))
  t583 = (0x16 * extract<7:0>(v8020))
  t584 = (0x17 * extract<7:0>(v8020))
  t585 = (0x18 * extract<7:0>(v8020))
  t586 = (0x19 * extract<7:0>(v8020))
  t587 = (0x1a * extract<7:0>(v8020))
  t588 = (0x1b * extract<7:0>(v8020))
  t589 = (0x1c * extract<7:0>(v8020))
  t590 = (0x1d * extract<7:0>(v8020))
  t591 = (0x1e * extract<7:0>(v8020))
  t592 = (0x1f * extract<7:0>(v8020))
  t593 = (0x20 * extract<7:0>(v8020))
  t594 = (0x21 * extract<7:0>(v8020))
  t595 = (0x22 * extract<7:0>(v8020))
  t596 = (0x23 * extract<7:0>(v8020))
  t597 = (0x24 * extract<7:0>(v8020))
  t598 = (0x25 * extract<7:0>(v8020))
  t599 = (0x26 * extract<7:0>(v8020))
  t600 = (0x27 * extract<7:0>(v8020))
  t601 = (0x28 * extract<7:0>(v8020))
  t602 = (0x29 * extract<7:0>(v8020))
  t603 = (0x2a * extract<7:0>(v8020))
  t604 = (0x2b * extract<7:0>(v8020))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140083454: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14129a5a7: mov rbp, rsp
    rbp = v2770;

    // 0x14129a5b1: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x14129a5b9: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x14129a5c8: sub rax, rsi
    rax = t1;

    // 0x14129a5f2: mov rdi, rdx
    rdi = v2848;

    // 0x14129a628: mov rcx, rdx
    rcx = v2910;

    // 0x14129a62b: or rcx, rdi
    rcx = v2850;

    // 0x14129a62e: imul rcx, rax
    rcx = v2798;

    // 0x14129a644: mov rdi, rdx
    rdi = v2953;

    // 0x14129a64b: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14129a653: mov rdx, rax
    rdx = v2968;

    // 0x14129a656: mov r8, rax
    r8 = v2968;

    // 0x14129a65d: sub rdx, rsi
    rdx = t2;

    // 0x14129a674: add rax, rdx
    rax = t3;

    // 0x14129a677: sub rax, rcx
    rax = t4;

    // 0x14129a684: add rdx, rax
    rdx = t5;

    // 0x14129a687: add rcx, rsi
    rcx = t6;

    // 0x14129a68e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14129a699: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14129a6a2: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14129a6b7: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14129a6c3: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14129a6cf: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14129a6de: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14129a6ed: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14129a6f9: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x14129a708: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x14129a717: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x14129a723: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14129a72f: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14129a74e: mov rdi, r10
    rdi = v2794;

    // 0x14129a76c: mov r14, rax
    r14 = v3233;

    // 0x14129a76f: xor r14, rbx
    r14 = v3275;

    // 0x14129a776: mov rcx, r14
    rcx = v3286;

    // 0x14129a77d: mov r10, r14
    r10 = v3286;

    // 0x14129a7a5: mov rbx, rax
    rbx = v3233;

    // 0x14129a7a8: xor rbx, r11
    rbx = v3336;

    // 0x14129a7af: mov rcx, rbx
    rcx = v3347;

    // 0x14129a7b6: mov r14, rbx
    r14 = v3347;

    // 0x14129a7e1: mov r15, rax
    r15 = v3233;

    // 0x14129a7e4: xor r15, r14
    r15 = v3403;

    // 0x14129a7eb: mov rcx, r15
    rcx = v3414;

    // 0x14129a7f2: mov rbx, r15
    rbx = v3414;

    // 0x14129a810: mov r15, rax
    r15 = v3233;

    // 0x14129a813: xor r15, r14
    r15 = v3461;

    // 0x14129a81a: mov rcx, r15
    rcx = v3472;

    // 0x14129a828: mov r12, r15
    r12 = v3472;

    // 0x14129a859: mov rcx, rsi
    rcx = v3168;

    // 0x14129a863: sub rcx, rsi
    rcx = t7;

    // 0x14129a878: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3207;

    // 0x14129a87c: mov ebx, esi
    rbx = t8;

    // 0x14129a87e: shr ebx, 0x1f
    rbx = t9;

    // 0x14129a888: mov r8, rax
    r8 = v3233;

    // 0x14129a898: mov rsi, rax
    rsi = v3233;

    // 0x14129a920: or al, bl
    rax = t10;

    // 0x14129a932: movzx r8d, al
    r8 = t11;

    // 0x14129a936: imul rdx, r8
    rdx = t12;

    // 0x14129a93a: add r10, rdx
    r10 = t13;

    // 0x14129a93d: mov r15, qword ptr [rbp - 0x20]
    r15 = v2880;

    // 0x14129a941: imul r10, r15
    r10 = v3888;

    // 0x14129a94f: mov r12, qword ptr [rbp - 0x60]
    r12 = v2794;

    // 0x14129a956: lea rdx, [r14 + r10]
    rdx = t14;

    // 0x14129a95a: sub rax, rdx
    rax = t15;

    // 0x14129a967: add r9, rax
    r9 = t16;

    // 0x14129a977: sub rax, rdx
    rax = t17;

    // 0x14129a97a: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2848;

    // 0x14129a97e: imul r9, rsi
    r9 = v3925;

    // 0x14129a982: sub rax, r9
    rax = t18;

    // 0x14129a98f: add rdx, rax
    rdx = t19;

    // 0x14129a996: add r14, r10
    r14 = t20;

    // 0x14129a999: add r14, r9
    r14 = t21;

    // 0x14129a99c: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2953;

    // 0x14129a9a4: add r14, rdx
    r14 = v3990;

    // 0x14129a9d8: imul rdx, r15
    rdx = v4051;

    // 0x14129a9fc: imul r9, rsi
    r9 = v4090;

    // 0x14129aa00: mov r14, rsi
    r14 = v3950;

    // 0x14129aa06: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3129;

    // 0x14129aa37: add rcx, rax
    rcx = v4158;

    // 0x14129aa4b: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3116;

    // 0x14129aa4f: mov r10, rdx
    r10 = v4191;

    // 0x14129aa52: xor r10, r9
    r10 = t22;

    // 0x14129aa55: imul r10, r9
    r10 = t23;

    // 0x14129aa59: mov rcx, r10
    rcx = v4202;

    // 0x14129aa5c: shr rcx, 0x3c
    rcx = t24;

    // 0x14129aa60: mov rsi, r10
    rsi = v4202;

    // 0x14129aa63: shr rsi, 0x20
    rsi = t25;

    // 0x14129aa67: shr rsi, cl
    rsi = t26;

    // 0x14129aa74: mov r11, rdx
    r11 = v4191;

    // 0x14129aa77: mov rdi, rdx
    rdi = v4191;

    // 0x14129aa7a: xor r11, rax
    r11 = t27;

    // 0x14129aa7d: imul r11, rax
    r11 = t28;

    // 0x14129aa81: mov rcx, r11
    rcx = v4244;

    // 0x14129aa84: shr rcx, 0x3c
    rcx = t29;

    // 0x14129aa88: mov rdx, r11
    rdx = v4244;

    // 0x14129aa8b: shr rdx, 0x20
    rdx = t30;

    // 0x14129aa8f: shr rdx, cl
    rdx = t31;

    // 0x14129aa92: xor rsi, r10
    rsi = t32;

    // 0x14129aa95: imul rsi, r9
    rsi = t33;

    // 0x14129aa99: xor rdx, r11
    rdx = t34;

    // 0x14129aa9c: imul rdx, rax
    rdx = t35;

    // 0x14129aaaa: mov r10, rdi
    r10 = v4235;

    // 0x14129aaad: xor r10, rax
    r10 = t36;

    // 0x14129aab0: imul r10, rax
    r10 = t37;

    // 0x14129aab4: mov rcx, r10
    rcx = v4306;

    // 0x14129aab7: shr rcx, 0x3c
    rcx = t38;

    // 0x14129aabb: mov r9, r10
    r9 = v4306;

    // 0x14129aabe: shr r9, 0x20
    r9 = t39;

    // 0x14129aac2: shr r9, cl
    r9 = t40;

    // 0x14129aac5: xor r9, r10
    r9 = t41;

    // 0x14129aac8: imul r9, rax
    r9 = t42;

    // 0x14129aacc: xor r9, rdx
    r9 = t43;

    // 0x14129aad9: mov r10, rdi
    r10 = v4235;

    // 0x14129aadc: xor r10, rax
    r10 = t44;

    // 0x14129aadf: imul r10, rax
    r10 = t45;

    // 0x14129aae3: mov rcx, r10
    rcx = v4364;

    // 0x14129aae6: shr rcx, 0x3c
    rcx = t46;

    // 0x14129aaea: mov r11, r10
    r11 = v4364;

    // 0x14129aaed: shr r11, 0x20
    r11 = t47;

    // 0x14129aaf1: shr r11, cl
    r11 = t48;

    // 0x14129aafe: xor rcx, r9
    rcx = t49;

    // 0x14129ab01: xor r11, r10
    r11 = t50;

    // 0x14129ab04: imul r11, rax
    r11 = t51;

    // 0x14129ab08: xor r11, rdx
    r11 = t52;

    // 0x14129ab15: xor rax, r11
    rax = t53;

    // 0x14129ab18: xor rsi, rdx
    rsi = t54;

    // 0x14129ab2c: add r9, rsi
    r9 = t55;

    // 0x14129ab31: or rax, rcx
    rax = t56;

    // 0x14129ab34: sete bl
    rbx = t57;

    // 0x14129ab41: mov r10, rdi
    r10 = v4235;

    // 0x14129ab44: xor r10, rax
    r10 = t58;

    // 0x14129ab47: imul r10, rax
    r10 = t59;

    // 0x14129ab4b: mov rcx, r10
    rcx = v4484;

    // 0x14129ab4e: shr rcx, 0x3c
    rcx = t60;

    // 0x14129ab52: mov r11, r10
    r11 = v4484;

    // 0x14129ab55: shr r11, 0x20
    r11 = t61;

    // 0x14129ab59: shr r11, cl
    r11 = t62;

    // 0x14129ab5c: xor r11, r10
    r11 = t63;

    // 0x14129ab5f: imul r11, rax
    r11 = t64;

    // 0x14129ab63: xor r11, rdx
    r11 = t65;

    // 0x14129ab78: sete al
    rax = t66;

    // 0x14129ab7b: and eax, ebx
    rax = t67;

    // 0x14129ab81: imul r9, rax
    r9 = t68;

    // 0x14129ab88: mov rcx, r15
    rcx = v3896;

    // 0x14129ab9b: sub rsi, r9
    rsi = t69;

    // 0x14129ab9e: imul rsi, rax
    rsi = v4592;

    // 0x14129aba2: add rsi, r9
    rsi = t70;

    // 0x14129aba5: and r8b, cl
    r8 = t71;

    // 0x14129abb2: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3090;

    // 0x14129abb6: mov r9, rbx
    r9 = v4621;

    // 0x14129abc0: mov rcx, r9
    rcx = v4632;

    // 0x14129abc7: mov rdx, r9
    rdx = v4632;

    // 0x14129abdb: mov r10, rbx
    r10 = v4621;

    // 0x14129abe5: mov rcx, r10
    rcx = v4672;

    // 0x14129abec: mov r11, r10
    r11 = v4672;

    // 0x14129ac1e: mov r9, rbx
    r9 = v4621;

    // 0x14129ac28: mov rcx, r9
    rcx = v4750;

    // 0x14129ac2f: mov r11, r9
    r11 = v4750;

    // 0x14129ac5a: mov r9, rbx
    r9 = v4621;

    // 0x14129ac64: mov rcx, r9
    rcx = v4817;

    // 0x14129ac6b: mov r11, r9
    r11 = v4817;

    // 0x14129ac99: sub rdi, rsi
    rdi = t72;

    // 0x14129ac9c: movzx ecx, r8b
    rcx = t73;

    // 0x14129aca7: imul rdi, rcx
    rdi = t74;

    // 0x14129acb1: lea r9, [rsi + rdi]
    r9 = t75;

    // 0x14129acbf: sub r8, r9
    r8 = t76;

    // 0x14129acc2: neg r9
    r9 = t77;

    // 0x14129accc: imul r8, rcx
    r8 = v4922;

    // 0x14129acd8: mov r11, rcx
    r11 = v4969;

    // 0x14129ace5: mov r10, rbx
    r10 = v4621;

    // 0x14129acef: mov rcx, r10
    rcx = v4984;

    // 0x14129acf2: mov rbx, r10
    rbx = v4984;

    // 0x14129ad00: mov rcx, r11
    rcx = v4971;

    // 0x14129ad14: sub r10, rsi
    r10 = t78;

    // 0x14129ad17: sub r10, rdi
    r10 = t79;

    // 0x14129ad1a: sub r10, r8
    r10 = t80;

    // 0x14129ad27: add r11, r10
    r11 = t81;

    // 0x14129ad2e: lea r14, [r8 + r11]
    r14 = v4951;

    // 0x14129ad32: sub r9, r14
    r9 = t82;

    // 0x14129ad3f: add r13, r9
    r13 = t83;

    // 0x14129ad4c: mov r15, qword ptr [rbp - 0x28]
    r15 = v3155;

    // 0x14129ad50: mov r9, r15
    r9 = v5111;

    // 0x14129ad53: xor r9, rdx
    r9 = v5109;

    // 0x14129ad5a: mov rcx, r9
    rcx = v5122;

    // 0x14129ad61: mov rax, r9
    rax = v5122;

    // 0x14129ad78: mov rbx, r15
    rbx = v5111;

    // 0x14129ad7b: xor rbx, r10
    rbx = v5158;

    // 0x14129ad82: mov rcx, rbx
    rcx = v5169;

    // 0x14129ad89: mov r9, rbx
    r9 = v5169;

    // 0x14129ad90: shr r9, cl
    r9 = v5184;

    // 0x14129adab: mov r10, r15
    r10 = v5111;

    // 0x14129adae: xor r10, rdx
    r10 = v5220;

    // 0x14129adb5: mov rcx, r10
    rcx = v5231;

    // 0x14129adbc: mov rbx, r10
    rbx = v5231;

    // 0x14129adea: mov rax, r12
    rax = v3904;

    // 0x14129adf7: mov rax, qword ptr [rbp - 0x10]
    rax = v2953;

    // 0x14129ae1d: mov rdx, r15
    rdx = v5111;

    // 0x14129ae20: xor r15, r10
    r15 = v5355;

    // 0x14129ae27: mov rcx, r15
    rcx = v5366;

    // 0x14129ae2e: mov r12, r15
    r12 = v5366;

    // 0x14129ae54: mov r15, rax
    r15 = v5430;

    // 0x14129ae61: xor rdx, r10
    rdx = v5434;

    // 0x14129ae68: mov rcx, rdx
    rcx = v5443;

    // 0x14129ae6f: mov r12, rdx
    r12 = v5443;

    // 0x14129ae89: sub r12, rsi
    r12 = t84;

    // 0x14129ae8c: sub r12, rdi
    r12 = t85;

    // 0x14129ae8f: sub r12, r8
    r12 = t86;

    // 0x14129ae92: sub r12, r11
    r12 = v5515;

    // 0x14129ae95: sub r12, r13
    r12 = v5523;

    // 0x14129aea2: add rax, r12
    rax = t87;

    // 0x14129aea5: add rsi, qword ptr [rbp - 0xa8]
    rsi = t88;

    // 0x14129aeac: add rsi, rdi
    rsi = t89;

    // 0x14129aeaf: add rsi, r14
    rsi = t90;

    // 0x14129aeb2: add rsi, r13
    rsi = v5565;

    // 0x14129aec3: add rsi, rcx
    rsi = t91;

    // 0x14129aec6: add rsi, rax
    rsi = v5587;

    // 0x14129aecd: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3116;

    // 0x14129aed1: mov eax, edx
    rax = t92;

    // 0x14129aed3: and eax, 0x1302d010
    rax = t93;

    // 0x14129aed8: add eax, eax
    rax = t94;

    // 0x14129aeda: lea rcx, [rdx + 0x1302d010]
    rcx = t95;

    // 0x14129aee1: mov rsi, rcx
    rsi = v5636;

    // 0x14129aee4: sub rcx, rax
    rcx = t96;

    // 0x14129aef1: mov r8, rdx
    r8 = v5614;

    // 0x14129aef4: and r8, rax
    r8 = t97;

    // 0x14129aef7: and rsi, rax
    rsi = t98;

    // 0x14129aefa: and rcx, rax
    rcx = t99;

    // 0x14129aefd: mov rdi, rdx
    rdi = v5614;

    // 0x14129af00: shr rdi, 0x23
    rdi = t100;

    // 0x14129af04: mov rax, rdx
    rax = v5614;

    // 0x14129af07: shr rax, 0x22
    rax = t101;

    // 0x14129af0b: and eax, 0x1d270c94
    rax = t102;

    // 0x14129af15: seta bl
    rbx = t103;

    // 0x14129af18: or ebx, eax
    rbx = t104;

    // 0x14129af1d: adc edi, 0
    rdi = t105;

    // 0x14129af20: sub edi, ebx
    rdi = t106;

    // 0x14129af22: add edi, 0xe93864a
    rdi = t107;

    // 0x14129af28: shl rdi, 0x23
    rdi = t108;

    // 0x14129af2c: or rdi, rcx
    rdi = t109;

    // 0x14129af2f: mov r8, qword ptr [rbp - 0x58]
    r8 = v3064;

    // 0x14129af33: sub r8, rdi
    r8 = t110;

    // 0x14129af36: mov rax, r8
    rax = v5775;

    // 0x14129af39: imul rax, qword ptr [rbp - 0x48]
    rax = t111;

    // 0x14129af3e: lea rcx, [rax + rdi]
    rcx = t112;

    // 0x14129af42: mov r11, qword ptr [rbp - 0x50]
    r11 = v3194;

    // 0x14129af46: sub r11, rcx
    r11 = t113;

    // 0x14129af49: imul r11, qword ptr [rbp - 0x40]
    r11 = v5793;

    // 0x14129af4e: add rax, r11
    rax = t114;

    // 0x14129af51: sub r8, rax
    r8 = t115;

    // 0x14129af54: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4892;

    // 0x14129af5b: imul rsi, r8
    rsi = t116;

    // 0x14129af5f: mov r9, r8
    r9 = v5813;

    // 0x14129af6c: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2794;

    // 0x14129af77: mov rax, qword ptr [rbp - 0x38]
    rax = v2968;

    // 0x14129af82: sub r8, rcx
    r8 = t117;

    // 0x14129af85: sub r8, r11
    r8 = t118;

    // 0x14129af88: sub r8, rsi
    r8 = t119;

    // 0x14129af95: add r8, rax
    r8 = t120;

    // 0x14129af98: imul r8, qword ptr [rbp - 0x20]
    r8 = v5898;

    // 0x14129af9d: lea r10, [rcx + r11]
    r10 = t121;

    // 0x14129afa1: lea rax, [rsi + r8]
    rax = t122;

    // 0x14129afa5: add r10, rax
    r10 = t123;

    // 0x14129afa8: sub r9, rax
    r9 = t124;

    // 0x14129afab: or r15, qword ptr [rbp - 0xb8]
    r15 = v5322;

    // 0x14129afbf: sub rax, rcx
    rax = t125;

    // 0x14129afc2: sub rax, r11
    rax = t126;

    // 0x14129afc5: sub rax, rsi
    rax = t127;

    // 0x14129afc8: sub rax, r8
    rax = t128;

    // 0x14129afcb: mov r14, qword ptr [rbp - 0x18]
    r14 = v5015;

    // 0x14129afd3: add r10, r9
    r10 = v5914;

    // 0x14129afd6: sub rax, r9
    rax = v5970;

    // 0x14129afe3: add r11, rax
    r11 = t129;

    // 0x14129afee: add r11, r10
    r11 = v5984;

    // 0x14129affa: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3077;

    // 0x14129b001: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3207;

    // 0x14129b005: sub rcx, rdx
    rcx = t130;

    // 0x14129b010: or r14, r13
    r14 = v6058;

    // 0x14129b017: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3622;

    // 0x14129b01b: sub rsi, rdx
    rsi = t131;

    // 0x14129b01e: sub rsi, rcx
    rsi = v6078;

    // 0x14129b021: add rcx, rdx
    rcx = v6046;

    // 0x14129b028: add rsi, rcx
    rsi = v6094;

    // 0x14129b02b: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3155;

    // 0x14129b02f: mov rax, rdx
    rax = v6114;

    // 0x14129b036: mov r15, qword ptr [rbp - 0x98]
    r15 = v3103;

    // 0x14129b041: mov r9, r15
    r9 = v6125;

    // 0x14129b044: shr r9, 0x22
    r9 = t132;

    // 0x14129b04c: add r9, rax
    r9 = v6127;

    // 0x14129b05c: mov rax, rdx
    rax = v6114;

    // 0x14129b062: and rcx, r15
    rcx = t133;

    // 0x14129b068: mov r8, r9
    r8 = v6144;

    // 0x14129b073: add r8, rax
    r8 = v6177;

    // 0x14129b083: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4004;

    // 0x14129b08a: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4170;

    // 0x14129b09f: mov rcx, r8
    rcx = v6198;

    // 0x14129b0a5: add rcx, rcx
    rcx = v6235;

    // 0x14129b0a8: add rax, r8
    rax = v6231;

    // 0x14129b0ab: mov rdx, rax
    rdx = v6250;

    // 0x14129b0ae: sub rax, rcx
    rax = v6250;

    // 0x14129b0b5: mov rcx, r8
    rcx = v6198;

    // 0x14129b0cd: mov rcx, r8
    rcx = v6198;

    // 0x14129b0f4: mov r12, qword ptr [rbp - 0x90]
    r12 = v2673;

    // 0x14129b0fb: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5595;

    // 0x14129b122: sub r15, r9
    r15 = t134;

    // 0x14129b129: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2792;

    // 0x14129b12d: sub rcx, r9
    rcx = t135;

    // 0x14129b130: sub rcx, r15
    rcx = v6458;

    // 0x14129b133: add r15, r9
    r15 = v6437;

    // 0x14129b136: mov r11, qword ptr [rbp - 0x10]
    r11 = v5930;

    // 0x14129b13e: add rcx, r15
    rcx = v6474;

    // 0x14129b146: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3116;

    // 0x14129b14a: sub rcx, rdi
    rcx = t136;

    // 0x14129b14d: mov r8, qword ptr [rbp - 0x48]
    r8 = v4546;

    // 0x14129b151: mov rax, r8
    rax = v6517;

    // 0x14129b154: or rax, qword ptr [rbp - 0x20]
    rax = t137;

    // 0x14129b158: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4572;

    // 0x14129b15c: or rax, rsi
    rax = t138;

    // 0x14129b15f: or rax, r11
    rax = v6530;

    // 0x14129b162: or rax, qword ptr [rbp - 0x18]
    rax = v6537;

    // 0x14129b166: mov r10, qword ptr [rbp - 0x88]
    r10 = v4892;

    // 0x14129b16d: or rax, r10
    rax = t139;

    // 0x14129b170: imul rax, rcx
    rax = t140;

    // 0x14129b174: add rax, rdi
    rax = t141;

    // 0x14129b189: mov r15, qword ptr [rbp - 0x60]
    r15 = v2794;

    // 0x14129b19d: mov rax, qword ptr [rbp - 0x38]
    rax = v2968;

    // 0x14129b1a4: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3142;

    // 0x14129b1ab: sub rax, rcx
    rax = t142;

    // 0x14129b1b2: add rax, rcx
    rax = v6614;

    // 0x14129b1ca: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3155;

    // 0x14129b1de: mov rdi, rcx
    rdi = v6668;

    // 0x14129b1e1: mov r11, rcx
    r11 = v6668;

    // 0x14129b1e4: imul rdi, r8
    rdi = t143;

    // 0x14129b1e8: add rax, rdi
    rax = t144;

    // 0x14129b1eb: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3622;

    // 0x14129b1ef: sub rcx, rax
    rcx = t145;

    // 0x14129b1f2: add rcx, r14
    rcx = t146;

    // 0x14129b1f5: imul rcx, rsi
    rcx = v6702;

    // 0x14129b1f9: add rdi, rcx
    rdi = t147;

    // 0x14129b1fc: sub r11, rdi
    r11 = t148;

    // 0x14129b20c: mov rdi, r10
    rdi = v6551;

    // 0x14129b20f: imul rdi, r11
    rdi = t149;

    // 0x14129b213: sub rsi, rax
    rsi = t150;

    // 0x14129b216: sub rsi, rcx
    rsi = t151;

    // 0x14129b219: sub rsi, rdi
    rsi = t152;

    // 0x14129b226: add r8, rsi
    r8 = t153;

    // 0x14129b229: add rcx, rax
    rcx = t154;

    // 0x14129b22c: sub r11, rdi
    r11 = t155;

    // 0x14129b22f: add rcx, rdi
    rcx = t156;

    // 0x14129b232: mov rax, qword ptr [rbp - 0x20]
    rax = v4938;

    // 0x14129b236: imul r8, rax
    r8 = v6771;

    // 0x14129b23a: sub r11, r8
    r11 = t157;

    // 0x14129b23d: add rcx, r8
    rcx = t158;

    // 0x14129b24a: add rsi, rcx
    rsi = t159;

    // 0x14129b24d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5930;

    // 0x14129b251: mov rcx, rdi
    rcx = v6835;

    // 0x14129b254: mov r14, qword ptr [rbp - 0x18]
    r14 = v5015;

    // 0x14129b258: or rcx, r14
    rcx = v6839;

    // 0x14129b25f: mov r8, rcx
    r8 = v6841;

    // 0x14129b262: add rsi, r11
    rsi = v6827;

    // 0x14129b26d: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3168;

    // 0x14129b274: sub rcx, qword ptr [rbp - 0x38]
    rcx = t160;

    // 0x14129b278: sub rcx, qword ptr [rbp - 0x50]
    rcx = t161;

    // 0x14129b27c: mov rsi, rcx
    rsi = v6883;

    // 0x14129b289: add rcx, rsi
    rcx = t162;

    // 0x14129b28c: or r13, r8
    r13 = v6852;

    // 0x14129b28f: mov r15, r8
    r15 = v6852;

    // 0x14129b29a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5853;

    // 0x14129b2ab: add rcx, r13
    rcx = v6931;

    // 0x14129b2b6: add rdx, qword ptr [rbp - 0xf8]
    rdx = t163;

    // 0x14129b2c1: mov r13, rdi
    r13 = v6835;

    // 0x14129b2c4: add rdx, qword ptr [rbp - 0x80]
    rdx = v2792;

    // 0x14129b2da: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3181;

    // 0x14129b2e1: imul rdx, r8
    rdx = t164;

    // 0x14129b2e5: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4546;

    // 0x14129b2e9: imul rsi, r8
    rsi = t165;

    // 0x14129b2f7: imul rcx, rsi
    rcx = t166;

    // 0x14129b2fb: add rcx, rdx
    rcx = t167;

    // 0x14129b308: imul rdi, rsi
    rdi = t168;

    // 0x14129b316: imul rdx, r8
    rdx = t169;

    // 0x14129b324: imul rsi, r8
    rsi = t170;

    // 0x14129b328: add rdx, rdi
    rdx = t171;

    // 0x14129b32b: add rsi, rdi
    rsi = t172;

    // 0x14129b32e: mov rdi, rdx
    rdi = v7037;

    // 0x14129b331: imul rdi, qword ptr [rbp - 0x40]
    rdi = v7053;

    // 0x14129b336: add rcx, rdi
    rcx = t173;

    // 0x14129b339: sub rsi, rdi
    rsi = t174;

    // 0x14129b33c: sub rdx, rdi
    rdx = t175;

    // 0x14129b33f: mov r11, r10
    r11 = v6551;

    // 0x14129b342: imul rsi, r10
    rsi = t176;

    // 0x14129b346: add rcx, rsi
    rcx = t177;

    // 0x14129b349: sub rdx, rsi
    rdx = t178;

    // 0x14129b34c: mov rsi, r15
    rsi = v6910;

    // 0x14129b34f: mov r15, rax
    r15 = v6803;

    // 0x14129b352: or rsi, rax
    rsi = v6803;

    // 0x14129b355: imul rdx, rsi
    rdx = v7097;

    // 0x14129b359: add rdx, rcx
    rdx = t179;

    // 0x14129b364: mov r10, r12
    r10 = v6369;

    // 0x14129b36c: mov r8, qword ptr [rbp - 0x78]
    r8 = v3622;

    // 0x14129b38d: mov rdx, rsi
    rdx = v7188;

    // 0x14129b3c7: or rbx, qword ptr [rbp - 0x108]
    rbx = v2910;

    // 0x14129b3ce: mov rax, qword ptr [rbp - 0x70]
    rax = v3207;

    // 0x14129b3d2: sub rax, rdx
    rax = t180;

    // 0x14129b3d5: or rbx, r15
    rbx = v7107;

    // 0x14129b3d8: mov r12, r15
    r12 = v7107;

    // 0x14129b3db: or rbx, r14
    rbx = v7307;

    // 0x14129b3de: or rbx, r13
    rbx = v7316;

    // 0x14129b3e1: or rbx, r11
    rbx = t181;

    // 0x14129b3e4: imul rbx, rax
    rbx = t182;

    // 0x14129b3e8: add rbx, rdx
    rbx = t183;

    // 0x14129b3f2: mov r13, qword ptr [rbp - 0x100]
    r13 = v3220;

    // 0x14129b3f9: mov r14, qword ptr [rbp - 0x98]
    r14 = v3103;

    // 0x14129b400: sub r13, r14
    r13 = t184;

    // 0x14129b40d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4546;

    // 0x14129b411: imul rsi, rcx
    rsi = t185;

    // 0x14129b41f: imul rdi, rcx
    rdi = t186;

    // 0x14129b423: imul rcx, r13
    rcx = t187;

    // 0x14129b427: add r14, rcx
    r14 = t188;

    // 0x14129b42a: sub rdx, r14
    rdx = t189;

    // 0x14129b42d: mov rax, qword ptr [rbp - 0x40]
    rax = v4572;

    // 0x14129b431: imul rdx, rax
    rdx = v7398;

    // 0x14129b435: add rcx, rdx
    rcx = t190;

    // 0x14129b438: sub r13, rcx
    r13 = t191;

    // 0x14129b445: add rcx, rdi
    rcx = t192;

    // 0x14129b448: imul rcx, rax
    rcx = v7430;

    // 0x14129b456: mov r15, qword ptr [rbp - 0xd8]
    r15 = v4429;

    // 0x14129b45d: sub r10, r15
    r10 = t193;

    // 0x14129b460: imul r10, r11
    r10 = t194;

    // 0x14129b464: sub rdi, rcx
    rdi = t195;

    // 0x14129b471: add r8, rdi
    r8 = t196;

    // 0x14129b474: add r8, 0x45740
    r8 = t197;

    // 0x14129b47b: imul r8, r11
    r8 = t198;

    // 0x14129b47f: imul r11, r13
    r11 = t199;

    // 0x14129b483: mov rax, r14
    rax = v7390;

    // 0x14129b486: sub r9, r14
    r9 = t200;

    // 0x14129b489: sub r9, rdx
    r9 = t201;

    // 0x14129b48c: sub r9, r11
    r9 = t202;

    // 0x14129b48f: imul r9, r12
    r9 = v7510;

    // 0x14129b493: lea rbx, [r14 + rdx]
    rbx = t203;

    // 0x14129b497: lea r14, [r11 + r9]
    r14 = t204;

    // 0x14129b49b: add rbx, r14
    rbx = t205;

    // 0x14129b49e: sub r13, r14
    r13 = t206;

    // 0x14129b4a6: mov r14, qword ptr [rbp - 0x80]
    r14 = v2792;

    // 0x14129b4aa: sub r14, rax
    r14 = t207;

    // 0x14129b4ad: sub r14, rdx
    r14 = t208;

    // 0x14129b4b0: sub r14, r11
    r14 = t209;

    // 0x14129b4b3: sub r14, r9
    r14 = t210;

    // 0x14129b4b6: add rbx, r13
    rbx = v7526;

    // 0x14129b4b9: sub r14, r13
    r14 = v7572;

    // 0x14129b4c1: add r14, rbx
    r14 = v7580;

    // 0x14129b4c4: mov rax, qword ptr [rbp - 0x90]
    rax = v2673;

    // 0x14129b4d2: add r15, qword ptr [rbp - 0xa8]
    r15 = t211;

    // 0x14129b4e3: add rdx, r15
    rdx = t212;

    // 0x14129b4e6: add rdx, r10
    rdx = t213;

    // 0x14129b4f0: mov r10, rax
    r10 = v7608;

    // 0x14129b4f3: sub rdi, r8
    rdi = t214;

    // 0x14129b500: add rdx, rdi
    rdx = t215;

    // 0x14129b503: imul rdx, r12
    rdx = v7670;

    // 0x14129b507: sub rdi, rdx
    rdi = t216;

    // 0x14129b514: add r9, rdi
    r9 = t217;

    // 0x14129b51c: add rsi, qword ptr [rbp - 0xa0]
    rsi = t218;

    // 0x14129b523: add rsi, rcx
    rsi = t219;

    // 0x14129b526: add rsi, r8
    rsi = t220;

    // 0x14129b529: add rsi, rdx
    rsi = t221;

    // 0x14129b52c: add rsi, r9
    rsi = v7728;

    // 0x14129b539: add rax, rsi
    rax = t222;

    // 0x14129b53c: add rax, qword ptr [rbp - 0x30]
    rax = t223;

    // 0x14129b540: mov r12, r10
    r12 = v7658;

    // 0x14129b54a: pop rbp
    rbp = v2057;

    // 0x140482edf: mov rsp, r12
    rsp = v7762;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6025;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6106;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6488;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6564;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6628;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6854;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6939;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6972;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7120;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7341;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7600;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000fb85: mov rsi, rcx
    rsi = v7790;

    // 0x14000fb92: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14000fb9c: mov r10, r8
    r10 = v7796;

    // 0x14000fb9f: imul r10, r9
    r10 = t224;

    // 0x14000fba3: mov rbx, r10
    rbx = v7932;

    // 0x14000fba6: shr rbx, 0x20
    rbx = t225;

    // 0x14000fbaa: mov rcx, r10
    rcx = v7932;

    // 0x14000fbad: shr rcx, 0x3c
    rcx = t226;

    // 0x14000fbb1: shr rbx, cl
    rbx = t227;

    // 0x14000fbb4: xor rbx, r10
    rbx = t228;

    // 0x14000fbb7: imul rbx, r9
    rbx = t229;

    // 0x14000fbbb: xor rbx, r8
    rbx = t230;

    // 0x14000fbc1: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14000fbd4: imul rcx, rbx
    rcx = t231;

    // 0x14000fbe2: xor rdi, r8
    rdi = t232;

    // 0x14000fbe5: xor rdi, rcx
    rdi = t233;

    // 0x14000fbe8: imul rbx, rax
    rbx = t234;

    // 0x14000fbf3: sub rax, rbx
    rax = t235;

    // 0x14000fbf6: mov rcx, rdi
    rcx = v8007;

    // 0x14000fbf9: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t236;
    *(uint8_t*)0x7fff001fee4e = t237;
    *(uint8_t*)0x7fff001fee4d = t238;
    *(uint8_t*)0x7fff001fee4c = t239;
    *(uint8_t*)0x7fff001fee4b = t240;
    *(uint8_t*)0x7fff001fee4a = t241;
    *(uint8_t*)0x7fff001fee49 = t242;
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
    *(uint8_t*)0x7fff001fee77 = t243;
    *(uint8_t*)0x7fff001fee76 = t244;
    *(uint8_t*)0x7fff001fee75 = t245;
    *(uint8_t*)0x7fff001fee74 = t246;
    *(uint8_t*)0x7fff001fee73 = t247;
    *(uint8_t*)0x7fff001fee72 = t248;
    *(uint8_t*)0x7fff001fee71 = t249;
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
    *(uint8_t*)0x7fff001fee97 = t250;
    *(uint8_t*)0x7fff001fee96 = t251;
    *(uint8_t*)0x7fff001fee95 = t252;
    *(uint8_t*)0x7fff001fee94 = t253;
    *(uint8_t*)0x7fff001fee93 = t254;
    *(uint8_t*)0x7fff001fee92 = t255;
    *(uint8_t*)0x7fff001fee91 = t256;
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
    *(uint8_t*)0x7fff001feecf = t257;
    *(uint8_t*)0x7fff001feece = t258;
    *(uint8_t*)0x7fff001feecd = t259;
    *(uint8_t*)0x7fff001feecc = t260;
    *(uint8_t*)0x7fff001feecb = t261;
    *(uint8_t*)0x7fff001feeca = t262;
    *(uint8_t*)0x7fff001feec9 = t263;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t264;
    *(uint8_t*)0x7fff001fee26 = t265;
    *(uint8_t*)0x7fff001fee25 = t266;
    *(uint8_t*)0x7fff001fee24 = t267;
    *(uint8_t*)0x7fff001fee23 = t268;
    *(uint8_t*)0x7fff001fee22 = t269;
    *(uint8_t*)0x7fff001fee21 = t270;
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
    *(uint8_t*)0x7fff001fef2f = t271;
    *(uint8_t*)0x7fff001fef2e = t272;
    *(uint8_t*)0x7fff001fef2d = t273;
    *(uint8_t*)0x7fff001fef2c = t274;
    *(uint8_t*)0x7fff001fef2b = t275;
    *(uint8_t*)0x7fff001fef2a = t276;
    *(uint8_t*)0x7fff001fef29 = t277;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t278;
    *(uint8_t*)0x7fff001fef3e = t279;
    *(uint8_t*)0x7fff001fef3d = t280;
    *(uint8_t*)0x7fff001fef3c = t281;
    *(uint8_t*)0x7fff001fef3b = t282;
    *(uint8_t*)0x7fff001fef3a = t283;
    *(uint8_t*)0x7fff001fef39 = t284;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t285;
    *(uint8_t*)0x7fff001fef46 = t286;
    *(uint8_t*)0x7fff001fef45 = t287;
    *(uint8_t*)0x7fff001fef44 = t288;
    *(uint8_t*)0x7fff001fef43 = t289;
    *(uint8_t*)0x7fff001fef42 = t290;
    *(uint8_t*)0x7fff001fef41 = t291;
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
    *(uint8_t*)0x7fff001fef67 = t292;
    *(uint8_t*)0x7fff001fef66 = t293;
    *(uint8_t*)0x7fff001fef65 = t294;
    *(uint8_t*)0x7fff001fef64 = t295;
    *(uint8_t*)0x7fff001fef63 = t296;
    *(uint8_t*)0x7fff001fef62 = t297;
    *(uint8_t*)0x7fff001fef61 = t298;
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
    *(uint8_t*)0x7fff001fef97 = t299;
    *(uint8_t*)0x7fff001fef96 = t300;
    *(uint8_t*)0x7fff001fef95 = t301;
    *(uint8_t*)0x7fff001fef94 = t302;
    *(uint8_t*)0x7fff001fef93 = t303;
    *(uint8_t*)0x7fff001fef92 = t304;
    *(uint8_t*)0x7fff001fef91 = t305;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t306;
    *(uint8_t*)0x7fff001fef9e = t307;
    *(uint8_t*)0x7fff001fef9d = t308;
    *(uint8_t*)0x7fff001fef9c = t309;
    *(uint8_t*)0x7fff001fef9b = t310;
    *(uint8_t*)0x7fff001fef9a = t311;
    *(uint8_t*)0x7fff001fef99 = t312;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t313;
    *(uint8_t*)0x7fff001fefb6 = t314;
    *(uint8_t*)0x7fff001fefb5 = t315;
    *(uint8_t*)0x7fff001fefb4 = t316;
    *(uint8_t*)0x7fff001fefb3 = t317;
    *(uint8_t*)0x7fff001fefb2 = t318;
    *(uint8_t*)0x7fff001fefb1 = t319;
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

    // 0x1403d4761: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140083465: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140083476: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14129a5a6: push rbp
    *(uint8_t*)0x7fff001fee37 = t292;
    *(uint8_t*)0x7fff001fee36 = t293;
    *(uint8_t*)0x7fff001fee35 = t294;
    *(uint8_t*)0x7fff001fee34 = t295;
    *(uint8_t*)0x7fff001fee33 = t296;
    *(uint8_t*)0x7fff001fee32 = t297;
    *(uint8_t*)0x7fff001fee31 = t298;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14129a5cb: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t320;
    *(uint8_t*)0x7fff001fedb6 = t321;
    *(uint8_t*)0x7fff001fedb5 = t322;
    *(uint8_t*)0x7fff001fedb4 = t323;
    *(uint8_t*)0x7fff001fedb3 = t324;
    *(uint8_t*)0x7fff001fedb2 = t325;
    *(uint8_t*)0x7fff001fedb1 = t326;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x14129a5d9: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x27e1d561b1d1613;

    // 0x14129a5dc: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14129a5ec: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x27e1d561b1d1614;

    // 0x14129a5f5: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2848;

    // 0x14129a605: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5a0d38c4c58de426;

    // 0x14129a60b: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2880;

    // 0x14129a61b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5a0d38c4c58de425;

    // 0x14129a621: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2910;

    // 0x14129a63e: cmp r10, rax
    *(bytes<0>*)<sym> = 0xcb3ae526a4151f68;

    // 0x14129a647: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2953;

    // 0x14129a659: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v2968;

    // 0x14129a660: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t327;
    *(uint8_t*)0x7fff001fed3e = t328;
    *(uint8_t*)0x7fff001fed3d = t329;
    *(uint8_t*)0x7fff001fed3c = t330;
    *(uint8_t*)0x7fff001fed3b = t331;
    *(uint8_t*)0x7fff001fed3a = t332;
    *(uint8_t*)0x7fff001fed39 = t333;
    *(uint64_t*)0x7fff001fed38 = v2985;

    // 0x14129a692: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x87;
    *(uint8_t*)0x7fff001fed8e = 0xe9;
    *(uint8_t*)0x7fff001fed8d = 0xa5;
    *(uint8_t*)0x7fff001fed8c = 0x4d;
    *(uint8_t*)0x7fff001fed8b = 0xc6;
    *(uint8_t*)0x7fff001fed8a = 0x23;
    *(uint8_t*)0x7fff001fed89 = 0xab;
    *(uint64_t*)0x7fff001fed88 = v3051;

    // 0x14129a69e: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t334;
    *(uint8_t*)0x7fff001fedde = t335;
    *(uint8_t*)0x7fff001feddd = t336;
    *(uint8_t*)0x7fff001feddc = t337;
    *(uint8_t*)0x7fff001feddb = t338;
    *(uint8_t*)0x7fff001fedda = t339;
    *(uint8_t*)0x7fff001fedd9 = t340;
    *(uint64_t*)0x7fff001fedd8 = v3064;

    // 0x14129a6a7: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t341;
    *(uint8_t*)0x7fff001fed66 = t342;
    *(uint8_t*)0x7fff001fed65 = t343;
    *(uint8_t*)0x7fff001fed64 = t344;
    *(uint8_t*)0x7fff001fed63 = t345;
    *(uint8_t*)0x7fff001fed62 = t346;
    *(uint8_t*)0x7fff001fed61 = t347;
    *(uint64_t*)0x7fff001fed60 = v3077;

    // 0x14129a6b3: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3090;

    // 0x14129a6bc: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t348;
    *(uint8_t*)0x7fff001fed9e = t349;
    *(uint8_t*)0x7fff001fed9d = t350;
    *(uint8_t*)0x7fff001fed9c = t351;
    *(uint8_t*)0x7fff001fed9b = t352;
    *(uint8_t*)0x7fff001fed9a = t353;
    *(uint8_t*)0x7fff001fed99 = t354;
    *(uint64_t*)0x7fff001fed98 = v3103;

    // 0x14129a6cb: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t355;
    *(uint8_t*)0x7fff001fedce = t356;
    *(uint8_t*)0x7fff001fedcd = t357;
    *(uint8_t*)0x7fff001fedcc = t358;
    *(uint8_t*)0x7fff001fedcb = t359;
    *(uint8_t*)0x7fff001fedca = t360;
    *(uint8_t*)0x7fff001fedc9 = t361;
    *(uint64_t*)0x7fff001fedc8 = v3116;

    // 0x14129a6d7: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v3129;

    // 0x14129a6e6: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t362;
    *(uint8_t*)0x7fff001fed4e = t363;
    *(uint8_t*)0x7fff001fed4d = t364;
    *(uint8_t*)0x7fff001fed4c = t365;
    *(uint8_t*)0x7fff001fed4b = t366;
    *(uint8_t*)0x7fff001fed4a = t367;
    *(uint8_t*)0x7fff001fed49 = t368;
    *(uint64_t*)0x7fff001fed48 = v3142;

    // 0x14129a6f5: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3155;

    // 0x14129a701: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t369;
    *(uint8_t*)0x7fff001fed56 = t370;
    *(uint8_t*)0x7fff001fed55 = t371;
    *(uint8_t*)0x7fff001fed54 = t372;
    *(uint8_t*)0x7fff001fed53 = t373;
    *(uint8_t*)0x7fff001fed52 = t374;
    *(uint8_t*)0x7fff001fed51 = t375;
    *(uint64_t*)0x7fff001fed50 = v3168;

    // 0x14129a710: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t376;
    *(uint8_t*)0x7fff001fed46 = t377;
    *(uint8_t*)0x7fff001fed45 = t378;
    *(uint8_t*)0x7fff001fed44 = t379;
    *(uint8_t*)0x7fff001fed43 = t380;
    *(uint8_t*)0x7fff001fed42 = t381;
    *(uint8_t*)0x7fff001fed41 = t382;
    *(uint64_t*)0x7fff001fed40 = v3181;

    // 0x14129a71f: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t383;
    *(uint8_t*)0x7fff001fede6 = t384;
    *(uint8_t*)0x7fff001fede5 = t385;
    *(uint8_t*)0x7fff001fede4 = t386;
    *(uint8_t*)0x7fff001fede3 = t387;
    *(uint8_t*)0x7fff001fede2 = t388;
    *(uint8_t*)0x7fff001fede1 = t389;
    *(uint64_t*)0x7fff001fede0 = v3194;

    // 0x14129a72b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t390;
    *(uint8_t*)0x7fff001fedc6 = t391;
    *(uint8_t*)0x7fff001fedc5 = t392;
    *(uint8_t*)0x7fff001fedc4 = t393;
    *(uint8_t*)0x7fff001fedc3 = t394;
    *(uint8_t*)0x7fff001fedc2 = t395;
    *(uint8_t*)0x7fff001fedc1 = t396;
    *(uint64_t*)0x7fff001fedc0 = v3207;

    // 0x14129a737: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t397;
    *(uint8_t*)0x7fff001fed36 = t398;
    *(uint8_t*)0x7fff001fed35 = t399;
    *(uint8_t*)0x7fff001fed34 = t400;
    *(uint8_t*)0x7fff001fed33 = t401;
    *(uint8_t*)0x7fff001fed32 = t402;
    *(uint8_t*)0x7fff001fed31 = t403;
    *(uint64_t*)0x7fff001fed30 = v3220;

    // 0x14129a751: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x7f;
    *(uint8_t*)0x7fff001fedd6 = 0x65;
    *(uint8_t*)0x7fff001fedd5 = 0xfa;
    *(uint8_t*)0x7fff001fedd4 = 0xe2;
    *(uint8_t*)0x7fff001fedd3 = 0xf;
    *(uint8_t*)0x7fff001fedd2 = 0xdc;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2794;

    // 0x14129a821: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x14129a87c: mov ebx, esi
    *(bytes<0>*)<sym> = t404;

    // 0x14129a87e: shr ebx, 0x1f
    *(bytes<0>*)<sym> = t405;

    // 0x14129a8c2: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3622;

    // 0x14129a8c9: cmp r8w, ax
    *(bytes<0>*)<sym> = 0x11;

    // 0x14129a8d8: test r12d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14129a8eb: cmp r15w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14129a932: movzx r8d, al
    *(bytes<0>*)<sym> = t406;
    *(bytes<0>*)<sym> = t407;

    // 0x14129a9a7: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t408;
    *(uint8_t*)0x7fff001fed6e = t409;
    *(uint8_t*)0x7fff001fed6d = t410;
    *(uint8_t*)0x7fff001fed6c = t411;
    *(uint8_t*)0x7fff001fed6b = t412;
    *(uint8_t*)0x7fff001fed6a = t413;
    *(uint8_t*)0x7fff001fed69 = t414;
    *(uint64_t*)0x7fff001fed68 = v4004;

    // 0x14129aa3a: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0xfb;
    *(uint64_t*)0x7fff001fed70 = v4170;

    // 0x14129ab1b: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t415;
    *(uint8_t*)0x7fff001fed5e = t416;
    *(uint8_t*)0x7fff001fed5d = t417;
    *(uint8_t*)0x7fff001fed5c = t418;
    *(uint8_t*)0x7fff001fed5b = t419;
    *(uint8_t*)0x7fff001fed5a = t420;
    *(uint8_t*)0x7fff001fed59 = t421;
    *(uint64_t*)0x7fff001fed58 = v4429;

    // 0x14129ab70: cmp r11, rax
    *(bytes<0>*)<sym> = t422;

    // 0x14129ab7b: and eax, ebx
    *(bytes<0>*)<sym> = t423;

    // 0x14129ab7d: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t424;
    *(uint8_t*)0x7fff001fedee = t425;
    *(uint8_t*)0x7fff001feded = t426;
    *(uint8_t*)0x7fff001fedec = t427;
    *(uint8_t*)0x7fff001fedeb = t428;
    *(uint8_t*)0x7fff001fedea = t429;
    *(uint8_t*)0x7fff001fede9 = t430;
    *(uint64_t*)0x7fff001fede8 = v4546;

    // 0x14129ab8d: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4572;

    // 0x14129ac9c: movzx ecx, r8b
    *(bytes<0>*)<sym> = t431;
    *(bytes<0>*)<sym> = t432;

    // 0x14129aca0: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t433;
    *(uint8_t*)0x7fff001fedae = t434;
    *(uint8_t*)0x7fff001fedad = t435;
    *(uint8_t*)0x7fff001fedac = t436;
    *(uint8_t*)0x7fff001fedab = t437;
    *(uint8_t*)0x7fff001fedaa = t438;
    *(uint8_t*)0x7fff001feda9 = t439;
    *(uint64_t*)0x7fff001feda8 = v4892;

    // 0x14129acc8: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4938;

    // 0x14129ad06: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5015;

    // 0x14129adf2: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x10;

    // 0x14129ae00: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5322;

    // 0x14129ae4e: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xf11d2def8d84e656;

    // 0x14129aec9: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t440;
    *(uint8_t*)0x7fff001fee06 = t441;
    *(uint8_t*)0x7fff001fee05 = t442;
    *(uint8_t*)0x7fff001fee04 = t443;
    *(uint8_t*)0x7fff001fee03 = t444;
    *(uint8_t*)0x7fff001fee02 = t445;
    *(uint8_t*)0x7fff001fee01 = t446;
    *(uint64_t*)0x7fff001fee00 = v5595;

    // 0x14129aed1: mov eax, edx
    *(bytes<0>*)<sym> = t447;

    // 0x14129aed3: and eax, 0x1302d010
    *(bytes<0>*)<sym> = t448;

    // 0x14129aed8: add eax, eax
    *(bytes<0>*)<sym> = t449;

    // 0x14129af0b: and eax, 0x1d270c94
    *(bytes<0>*)<sym> = t450;

    // 0x14129af12: cmp rcx, rsi
    *(bytes<0>*)<sym> = t451;

    // 0x14129af18: or ebx, eax
    *(bytes<0>*)<sym> = t452;

    // 0x14129af1a: cmp rsi, r8
    *(bytes<0>*)<sym> = t453;

    // 0x14129af1d: adc edi, 0
    *(bytes<0>*)<sym> = t454;

    // 0x14129af20: sub edi, ebx
    *(bytes<0>*)<sym> = t455;

    // 0x14129af22: add edi, 0xe93864a
    *(bytes<0>*)<sym> = t456;

    // 0x14129af73: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x13;
    *(uint8_t*)0x7fff001fede6 = 0xc4;
    *(uint8_t*)0x7fff001fede5 = 0x2c;
    *(uint8_t*)0x7fff001fede4 = 0x21;
    *(uint8_t*)0x7fff001fede3 = 0xa9;
    *(uint8_t*)0x7fff001fede2 = 0x1a;
    *(uint8_t*)0x7fff001fede1 = 0x3e;
    *(uint64_t*)0x7fff001fede0 = v5833;

    // 0x14129af7e: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x13;
    *(uint8_t*)0x7fff001fedde = 0xc4;
    *(uint8_t*)0x7fff001feddd = 0xac;
    *(uint8_t*)0x7fff001feddc = 0x20;
    *(uint8_t*)0x7fff001feddb = 0xa9;
    *(uint8_t*)0x7fff001fedda = 0x3a;
    *(uint8_t*)0x7fff001fedd9 = 0x2e;
    *(uint64_t*)0x7fff001fedd8 = v5853;

    // 0x14129afe6: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5930;

    // 0x14129b091: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xfb;
    *(uint64_t*)0x7fff001ff008 = v6218;

    // 0x14129b0e7: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14129b0f1: cmp rdx, rcx
    *(bytes<0>*)<sym> = v6309;

    // 0x14129b0ff: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t457;
    *(uint8_t*)0x7fff001fee46 = t458;
    *(uint8_t*)0x7fff001fee45 = t459;
    *(uint8_t*)0x7fff001fee44 = t460;
    *(uint8_t*)0x7fff001fee43 = t461;
    *(uint8_t*)0x7fff001fee42 = t462;
    *(uint8_t*)0x7fff001fee41 = t463;
    *(uint64_t*)0x7fff001fee40 = v6371;

    // 0x14129b103: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t464;
    *(uint8_t*)0x7fff001fee4e = t465;
    *(uint8_t*)0x7fff001fee4d = t466;
    *(uint8_t*)0x7fff001fee4c = t467;
    *(uint8_t*)0x7fff001fee4b = t468;
    *(uint8_t*)0x7fff001fee4a = t469;
    *(uint8_t*)0x7fff001fee49 = t470;
    *(uint64_t*)0x7fff001fee48 = v6025;

    // 0x14129b108: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t471;
    *(uint8_t*)0x7fff001fee76 = t472;
    *(uint8_t*)0x7fff001fee75 = t473;
    *(uint8_t*)0x7fff001fee74 = t474;
    *(uint8_t*)0x7fff001fee73 = t475;
    *(uint8_t*)0x7fff001fee72 = t476;
    *(uint8_t*)0x7fff001fee71 = t477;
    *(uint64_t*)0x7fff001fee70 = v6106;

    // 0x14129b141: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = 0x99;
    *(uint8_t*)0x7fff001fee96 = 0x5e;
    *(uint8_t*)0x7fff001fee95 = 0xc9;
    *(uint8_t*)0x7fff001fee94 = 0x3b;
    *(uint8_t*)0x7fff001fee93 = 0xe2;
    *(uint8_t*)0x7fff001fee92 = 0xf7;
    *(uint8_t*)0x7fff001fee91 = 0x25;
    *(uint64_t*)0x7fff001fee90 = v6488;

    // 0x14129b177: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t478;
    *(uint8_t*)0x7fff001feece = t479;
    *(uint8_t*)0x7fff001feecd = t480;
    *(uint8_t*)0x7fff001feecc = t481;
    *(uint8_t*)0x7fff001feecb = t482;
    *(uint8_t*)0x7fff001feeca = t483;
    *(uint8_t*)0x7fff001feec9 = t484;
    *(uint64_t*)0x7fff001feec8 = v6564;

    // 0x14129b1b5: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t485;
    *(uint8_t*)0x7fff001fef2e = t486;
    *(uint8_t*)0x7fff001fef2d = t487;
    *(uint8_t*)0x7fff001fef2c = t488;
    *(uint8_t*)0x7fff001fef2b = t489;
    *(uint8_t*)0x7fff001fef2a = t490;
    *(uint8_t*)0x7fff001fef29 = t491;
    *(uint64_t*)0x7fff001fef28 = v6628;

    // 0x14129b265: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t492;
    *(uint8_t*)0x7fff001fef36 = t493;
    *(uint8_t*)0x7fff001fef35 = t494;
    *(uint8_t*)0x7fff001fef34 = t495;
    *(uint8_t*)0x7fff001fef33 = t496;
    *(uint8_t*)0x7fff001fef32 = t497;
    *(uint8_t*)0x7fff001fef31 = t498;
    *(uint64_t*)0x7fff001fef30 = v6854;

    // 0x14129b292: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6852;

    // 0x14129b2ae: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x7f;
    *(uint8_t*)0x7fff001fef3c = 0xff;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x1f;
    *(uint8_t*)0x7fff001fef39 = 0xf0;
    *(uint64_t*)0x7fff001fef38 = v6939;

    // 0x14129b2c8: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t499;
    *(uint8_t*)0x7fff001fef46 = t500;
    *(uint8_t*)0x7fff001fef45 = t501;
    *(uint8_t*)0x7fff001fef44 = t502;
    *(uint8_t*)0x7fff001fef43 = t503;
    *(uint8_t*)0x7fff001fef42 = t504;
    *(uint8_t*)0x7fff001fef41 = t505;
    *(uint64_t*)0x7fff001fef40 = v6972;

    // 0x14129b35c: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t506;
    *(uint8_t*)0x7fff001fef66 = t507;
    *(uint8_t*)0x7fff001fef65 = t508;
    *(uint8_t*)0x7fff001fef64 = t509;
    *(uint8_t*)0x7fff001fef63 = t510;
    *(uint8_t*)0x7fff001fef62 = t511;
    *(uint8_t*)0x7fff001fef61 = t512;
    *(uint64_t*)0x7fff001fef60 = v7120;

    // 0x14129b381: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14129b39b: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14129b3a6: test r8d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14129b3eb: mov qword ptr [r10 + 0x158], rbx
    *(uint8_t*)0x7fff001fef9f = t513;
    *(uint8_t*)0x7fff001fef9e = t514;
    *(uint8_t*)0x7fff001fef9d = t515;
    *(uint8_t*)0x7fff001fef9c = t516;
    *(uint8_t*)0x7fff001fef9b = t517;
    *(uint8_t*)0x7fff001fef9a = t518;
    *(uint8_t*)0x7fff001fef99 = t519;
    *(uint64_t*)0x7fff001fef98 = v7341;

    // 0x14129b4cb: mov qword ptr [rax + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t520;
    *(uint8_t*)0x7fff001fefb6 = t521;
    *(uint8_t*)0x7fff001fefb5 = t522;
    *(uint8_t*)0x7fff001fefb4 = t523;
    *(uint8_t*)0x7fff001fefb3 = t524;
    *(uint8_t*)0x7fff001fefb2 = t525;
    *(uint8_t*)0x7fff001fefb1 = t526;
    *(uint64_t*)0x7fff001fefb0 = v7600;

    // 0x14129b4e9: mov qword ptr [rax + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t527;
    *(uint8_t*)0x7fff001fefde = t528;
    *(uint8_t*)0x7fff001fefdd = t529;
    *(uint8_t*)0x7fff001fefdc = t530;
    *(uint8_t*)0x7fff001fefdb = t531;
    *(uint8_t*)0x7fff001fefda = t532;
    *(uint8_t*)0x7fff001fefd9 = t533;
    *(uint64_t*)0x7fff001fefd8 = v7639;

    // 0x140482ee2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x2e;
    *(uint64_t*)0x7fff001fee38 = 0x140482ee7;

    // 0x140482eef: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x2e;
    *(uint64_t*)0x7fff001feff8 = 0x140482ef3;

    // 0x14000fb7c: push r14
    *(uint8_t*)0x7fff001feff7 = 0x99;
    *(uint8_t*)0x7fff001feff6 = 0x5e;
    *(uint8_t*)0x7fff001feff5 = 0xc9;
    *(uint8_t*)0x7fff001feff4 = 0x3b;
    *(uint8_t*)0x7fff001feff3 = 0xe2;
    *(uint8_t*)0x7fff001feff2 = 0xf7;
    *(uint8_t*)0x7fff001feff1 = 0x25;
    *(uint64_t*)0x7fff001feff0 = v7802;

    // 0x14000fb7e: push rsi
    *(uint8_t*)0x7fff001fefef = t534;
    *(uint8_t*)0x7fff001fefee = t535;
    *(uint8_t*)0x7fff001fefed = t536;
    *(uint8_t*)0x7fff001fefec = t537;
    *(uint8_t*)0x7fff001fefeb = t538;
    *(uint8_t*)0x7fff001fefea = t539;
    *(uint8_t*)0x7fff001fefe9 = t540;
    *(uint64_t*)0x7fff001fefe8 = v7810;

    // 0x14000fb7f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t541;
    *(uint8_t*)0x7fff001fefe6 = t542;
    *(uint8_t*)0x7fff001fefe5 = t543;
    *(uint8_t*)0x7fff001fefe4 = t544;
    *(uint8_t*)0x7fff001fefe3 = t545;
    *(uint8_t*)0x7fff001fefe2 = t546;
    *(uint8_t*)0x7fff001fefe1 = t547;
    *(uint64_t*)0x7fff001fefe0 = v7842;

    // 0x14000fb80: push rbx
    *(uint8_t*)0x7fff001fefdf = t548;
    *(uint8_t*)0x7fff001fefde = t549;
    *(uint8_t*)0x7fff001fefdd = t550;
    *(uint8_t*)0x7fff001fefdc = t551;
    *(uint8_t*)0x7fff001fefdb = t552;
    *(uint8_t*)0x7fff001fefda = t553;
    *(uint8_t*)0x7fff001fefd9 = t554;
    *(uint64_t*)0x7fff001fefd8 = v7840;

    // 0x14000fbbe: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001ff067 = t555;
    *(uint8_t*)0x7fff001ff066 = t556;
    *(uint8_t*)0x7fff001ff065 = t557;
    *(uint8_t*)0x7fff001ff064 = t558;
    *(uint8_t*)0x7fff001ff063 = t559;
    *(uint8_t*)0x7fff001ff062 = t560;
    *(uint8_t*)0x7fff001ff061 = t561;
    *(uint64_t*)0x7fff001ff060 = v7846;

    // 0x14000fbf9: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0xfb;
    *(uint64_t*)0x7fff001fefa8 = 0x14000fbfb;

    // 0x82d64af29ae07098: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t562;
    *(uint8_t*)0x82d64af29ae07098 = t562;

    // 0x82d64af29ae0709a: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t563;
    *(uint8_t*)0x82d64af29ae07098 = t563;

    // 0x82d64af29ae0709c: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t564;
    *(uint8_t*)0x82d64af29ae07098 = t564;

    // 0x82d64af29ae0709e: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t565;
    *(uint8_t*)0x82d64af29ae07098 = t565;

    // 0x82d64af29ae070a0: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t566;
    *(uint8_t*)0x82d64af29ae07098 = t566;

    // 0x82d64af29ae070a2: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t567;
    *(uint8_t*)0x82d64af29ae07098 = t567;

    // 0x82d64af29ae070a4: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t568;
    *(uint8_t*)0x82d64af29ae07098 = t568;

    // 0x82d64af29ae070a6: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t569;
    *(uint8_t*)0x82d64af29ae07098 = t569;

    // 0x82d64af29ae070a8: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t570;
    *(uint8_t*)0x82d64af29ae07098 = t570;

    // 0x82d64af29ae070aa: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t571;
    *(uint8_t*)0x82d64af29ae07098 = t571;

    // 0x82d64af29ae070ac: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t572;
    *(uint8_t*)0x82d64af29ae07098 = t572;

    // 0x82d64af29ae070ae: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t573;
    *(uint8_t*)0x82d64af29ae07098 = t573;

    // 0x82d64af29ae070b0: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t574;
    *(uint8_t*)0x82d64af29ae07098 = t574;

    // 0x82d64af29ae070b2: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t575;
    *(uint8_t*)0x82d64af29ae07098 = t575;

    // 0x82d64af29ae070b4: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t576;
    *(uint8_t*)0x82d64af29ae07098 = t576;

    // 0x82d64af29ae070b6: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t577;
    *(uint8_t*)0x82d64af29ae07098 = t577;

    // 0x82d64af29ae070b8: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t578;
    *(uint8_t*)0x82d64af29ae07098 = t578;

    // 0x82d64af29ae070ba: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t579;
    *(uint8_t*)0x82d64af29ae07098 = t579;

    // 0x82d64af29ae070bc: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t580;
    *(uint8_t*)0x82d64af29ae07098 = t580;

    // 0x82d64af29ae070be: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t581;
    *(uint8_t*)0x82d64af29ae07098 = t581;

    // 0x82d64af29ae070c0: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t582;
    *(uint8_t*)0x82d64af29ae07098 = t582;

    // 0x82d64af29ae070c2: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t583;
    *(uint8_t*)0x82d64af29ae07098 = t583;

    // 0x82d64af29ae070c4: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t584;
    *(uint8_t*)0x82d64af29ae07098 = t584;

    // 0x82d64af29ae070c6: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t585;
    *(uint8_t*)0x82d64af29ae07098 = t585;

    // 0x82d64af29ae070c8: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t586;
    *(uint8_t*)0x82d64af29ae07098 = t586;

    // 0x82d64af29ae070ca: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t587;
    *(uint8_t*)0x82d64af29ae07098 = t587;

    // 0x82d64af29ae070cc: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t588;
    *(uint8_t*)0x82d64af29ae07098 = t588;

    // 0x82d64af29ae070ce: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t589;
    *(uint8_t*)0x82d64af29ae07098 = t589;

    // 0x82d64af29ae070d0: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t590;
    *(uint8_t*)0x82d64af29ae07098 = t590;

    // 0x82d64af29ae070d2: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t591;
    *(uint8_t*)0x82d64af29ae07098 = t591;

    // 0x82d64af29ae070d4: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t592;
    *(uint8_t*)0x82d64af29ae07098 = t592;

    // 0x82d64af29ae070d6: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t593;
    *(uint8_t*)0x82d64af29ae07098 = t593;

    // 0x82d64af29ae070d8: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t594;
    *(uint8_t*)0x82d64af29ae07098 = t594;

    // 0x82d64af29ae070da: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t595;
    *(uint8_t*)0x82d64af29ae07098 = t595;

    // 0x82d64af29ae070dc: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t596;
    *(uint8_t*)0x82d64af29ae07098 = t596;

    // 0x82d64af29ae070de: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t597;
    *(uint8_t*)0x82d64af29ae07098 = t597;

    // 0x82d64af29ae070e0: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t598;
    *(uint8_t*)0x82d64af29ae07098 = t598;

    // 0x82d64af29ae070e2: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t599;
    *(uint8_t*)0x82d64af29ae07098 = t599;

    // 0x82d64af29ae070e4: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t600;
    *(uint8_t*)0x82d64af29ae07098 = t600;

    // 0x82d64af29ae070e6: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t601;
    *(uint8_t*)0x82d64af29ae07098 = t601;

    // 0x82d64af29ae070e8: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t602;
    *(uint8_t*)0x82d64af29ae07098 = t602;

    // 0x82d64af29ae070ea: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t603;
    *(uint8_t*)0x82d64af29ae07098 = t603;

    // 0x82d64af29ae070ec: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t604;
    *(uint8_t*)0x82d64af29ae07098 = t604;
```
