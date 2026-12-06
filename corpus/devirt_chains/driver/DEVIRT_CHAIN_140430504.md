# Devirtualized pseudocode — chain driver_140430504

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140430504` |
| seed | `0xe324089656fe2838` |
| insns_emulated | `3942` |
| expected_insns | `1328` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xcac9d88e3044c0de` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1256 |
| raw mem_writes | 6518 |
| stmts after lifting | 2816 |
| constant-only writes before fold | 1578 |
| constant-only writes after fold  | 1578 |
| byte-stores coalesced | 146 |
| stmts killed by DCE | 863 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.66 |

## Final register state (meta.final_regs)

```
   rax = 0xcac9d88e3044ad30
   rcx = 0x5a77cc94aebd5141
   rdx = 0xef3f4d84aebe5072
   r12 = 0xef3f4d84aebe5072
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xcac9d88e3044c0e0
```

## CSE common sub-expressions

```
    t1 = (v4352 ^ v4348)
    t2 = (v4354 * v4348)
    t3 = (v4365 >> 0x3c)
    t4 = (v4374 >> 0x20)
    t5 = (v4376 >> (zext<64>(extract<7:0>(v4367)) & 0x3f))
    t6 = (v4383 ^ v4361)
    t7 = (v4413 * v4348)
    t8 = (v4426 ^ v4424)
    t9 = (v4428 * v4424)
   t10 = (v4439 >> 0x3c)
   t11 = (v4448 >> 0x20)
   t12 = (v4450 >> (zext<64>(extract<7:0>(v4441)) & 0x3f))
   t13 = (v4457 ^ v4435)
   t14 = (v4464 * v4424)
   t15 = (v4420 ^ v4471)
   t16 = (v4495 ^ v4482)
   t17 = (v4497 * v4482)
   t18 = (v4508 >> 0x3c)
   t19 = (v4517 >> 0x20)
   t20 = (v4519 >> (zext<64>(extract<7:0>(v4510)) & 0x3f))
   t21 = (v4533 + v4475)
   t22 = (v4526 ^ v4504)
   t23 = (v4543 * v4482)
   t24 = (v4550 ^ v4471)
   t25 = (v4563 ^ v4561)
   t26 = (v4565 * v4561)
   t27 = (v4576 >> 0x3c)
   t28 = (v4585 >> 0x20)
   t29 = (v4587 >> (zext<64>(extract<7:0>(v4578)) & 0x3f))
   t30 = (v4601 ^ v4554)
   t31 = (v4594 ^ v4572)
   t32 = (v4610 * v4561)
   t33 = (v4617 ^ v4471)
   t34 = (v4628 ^ v4621)
   t35 = (v4630 | v4603)
   t36 = concat(0x0, ((v4664 == 1) ? 0x1 : 0x0))
   t37 = (v4670 ^ v4668)
   t38 = (v4672 * v4668)
   t39 = (v4683 >> 0x3c)
   t40 = (v4692 >> 0x20)
   t41 = (v4694 >> (zext<64>(extract<7:0>(v4685)) & 0x3f))
   t42 = (v4701 ^ v4679)
   t43 = (v4708 * v4668)
   t44 = (v4715 ^ v4471)
   t45 = concat(0x0, ((v4741 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4745)
   t47 = (v4746 * v4535)
   t48 = (v4761 ^ v4757)
   t49 = (v4763 * v4757)
   t50 = (v4774 >> 0x3c)
   t51 = (v4783 >> 0x20)
   t52 = (v4785 >> (zext<64>(extract<7:0>(v4776)) & 0x3f))
   t53 = (v4801 ^ v4799)
   t54 = (v4805 * v4799)
   t55 = (v4816 >> 0x3c)
   t56 = (v4825 >> 0x20)
   t57 = (v4827 >> (zext<64>(extract<7:0>(v4818)) & 0x3f))
   t58 = (v4792 ^ v4770)
   t59 = (v4841 * v4757)
   t60 = (v4834 ^ v4812)
   t61 = (v4852 * v4799)
   t62 = (v4848 ^ v4859)
   t63 = (v4870 ^ v4863)
   t64 = (v4896 ^ v4892)
   t65 = (v4898 * v4892)
   t66 = (v4909 >> 0x3c)
   t67 = (v4918 >> 0x20)
   t68 = (v4920 >> (zext<64>(extract<7:0>(v4911)) & 0x3f))
   t69 = (v4927 ^ v4905)
   t70 = (v4934 * v4892)
   t71 = (v4941 ^ v4859)
   t72 = (v4952 ^ v4945)
   t73 = (v4976 ^ v4974)
   t74 = (v4980 * v4974)
   t75 = (v4991 >> 0x3c)
   t76 = (v5000 >> 0x20)
   t77 = (v5002 >> (zext<64>(extract<7:0>(v4993)) & 0x3f))
   t78 = (v5009 ^ v4987)
   t79 = (v5016 * v4974)
   t80 = (v5023 ^ v4859)
   t81 = (v5034 ^ v5027)
   t82 = (v5076 - v4753)
   t83 = (v5090 | v4879)
   t84 = (v5092 | v5043)
   t85 = concat(0x0, ((v5111 == 1) ? 0x1 : 0x0))
   t86 = (v5117 ^ v5115)
   t87 = (v5119 * v5115)
   t88 = (v5130 >> 0x3c)
   t89 = (v5139 >> 0x20)
   t90 = (v5141 >> (zext<64>(extract<7:0>(v5132)) & 0x3f))
   t91 = zext<?>(v5155)
   t92 = (v5148 ^ v5126)
   t93 = (v5163 * v5115)
   t94 = (v5170 ^ v4859)
   t95 = (v5086 + v4753)
   t96 = (v5174 - v5181)
   t97 = (v5197 + v5189)
   t98 = (v5199 * v5156)
   t99 = (v5207 + v5181)
  t100 = (v5343 - v5262)
  t101 = (v5370 - v5262)
  t102 = (v5388 + v5380)
  t103 = (v5610 - v5602)
  t104 = (v5801 - v5262)
  t105 = (v5840 + v5832)
  t106 = (v5602 + v3310)
  t107 = (v5866 + v5858)
  t108 = (v5901 >> 0x22)
  t109 = (v5156 | v5058)
  t110 = (v5991 & v5989)
  t111 = concat(v3553, v3554, v3555, v3556, v3752, v3753, v3754, v3755)
  t112 = (v6682 >> 0x14)
  t113 = (v6645 - v6691)
  t114 = (v6693 * v5937)
  t115 = (v6691 + v6701)
  t116 = (v6684 - v6705)
  t117 = -(v6747)
  t118 = (v7424 - v7444)
  t119 = (v7573 - v7575)
  t120 = (v7577 * v7585)
  t121 = (v7554 - v7575)
  t122 = (v7575 + v7587)
  t123 = (v7607 - v7599)
  t124 = (v7591 + v7514)
  t125 = (v7631 - v7587)
  t126 = -(v7647)
  t127 = zext<?>(v7720)
  t128 = zext<?>(v7723)
  t129 = zext<?>(v7731)
  t130 = zext<?>(v7740)
  t131 = zext<?>(v7745)
  t132 = zext<?>(v7753)
  t133 = zext<?>(v7762)
  t134 = zext<?>(v7765)
  t135 = zext<?>(v7774)
  t136 = (v7782 >> 0x19)
  t137 = (v7791 >> 0x18)
  t138 = zext<?>(v7800)
  t139 = concat(0x0, ((v7817 == 1) ? 0x1 : 0x0))
  t140 = concat(0x0, (((~(v7834) & ~(v7838)) == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v7842)
  t142 = zext<?>(v7853)
  t143 = zext<?>(v7858)
  t144 = zext<?>(v7867)
  t145 = (v7868 << 0x19)
  t146 = (v7775 | v7878)
  t147 = zext<?>(v7894)
  t148 = zext<?>(v7902)
  t149 = (v7910 >> 0x32)
  t150 = (v7718 >> 0x31)
  t151 = zext<?>(v7926)
  t152 = concat(0x0, ((v7946 == 1) ? 0x1 : 0x0))
  t153 = zext<?>(v7950)
  t154 = concat(0x0, ((v7967 == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v7975)
  t156 = zext<?>(v7983)
  t157 = zext<?>(v7991)
  t158 = concat(0x0, ((v8012 == 1) ? 0x1 : 0x0))
  t159 = zext<?>(v8016)
  t160 = concat(0x0, (((~(v8033) & ~(v8037)) == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v8041)
  t162 = zext<?>(v8049)
  t163 = zext<?>(v8058)
  t164 = zext<?>(v8067)
  t165 = zext<?>(v8076)
  t166 = (v8077 << 0x32)
  t167 = (v7885 & v8092)
  t168 = (v8094 | v8085)
  t169 = (v8101 - v8119)
  t170 = (v8121 * v7585)
  t171 = (v8144 - v8131)
  t172 = (v8160 + v8152)
  t173 = (v8119 + v8174)
  t174 = -(v8174)
  t175 = (v8479 - v8501)
  t176 = (v8521 | v8523)
  t177 = (v8519 + v8523)
  t178 = (v8532 - v8525)
  t179 = (v8511 * v8129)
  t180 = (v8550 & v8548)
  t181 = (v8534 & v8548)
  t182 = (v8519 >> 0x24)
  t183 = (v8523 >> 0x24)
  t184 = zext<?>(v8580)
  t185 = zext<?>(v8583)
  t186 = zext<?>(v8599)
  t187 = (v8536 & v8548)
  t188 = zext<?>(v8623)
  t189 = (v8624 << 0x24)
  t190 = (v8501 + v8544)
  t191 = (v8608 - v8639)
  t192 = (v8647 + v8632)
  t193 = -(v8731)
  t194 = (v8944 - v8639)
  t195 = (v9026 | v4954)
  t196 = (v9028 | v4872)
  t197 = concat(0x7fff001fee, ((v9055 == 0) ? 0x1 : 0x0))
  t198 = (v9133 - v9131)
  t199 = (v9135 * v9143)
  t200 = (v9124 - v9131)
  t201 = (v9160 - v9145)
  t202 = (v9176 + v9168)
  t203 = (v9202 * v5156)
  t204 = concat(0x7fff001fee, (((v9055 == 0) ? 0x1 : 0x0) & 0xac))
  t205 = (v9230 - v9228)
  t206 = (v9253 - v9251)
  t207 = (v9255 * v9143)
  t208 = (v9143 * v9232)
  t209 = (v9307 - v9280)
  t210 = (v9333 - v9251)
  t211 = (v9335 - v9267)
  t212 = (v9196 - v9210)
  t213 = (v9367 + v9359)
  t214 = concat(0x0, (((v9055 == 0) ? 0x1 : 0x0) & 0xac))
  t215 = zext<?>(v9389)
  t216 = (v9405 * v9394)
  t217 = (v9413 + v9403)
  t218 = (v9419 - v9413)
  t219 = (v9228 + v9464)
  t220 = (v9474 - v9464)
  t221 = (v9486 - v9280)
  t222 = (v9561 + v9553)
  t223 = -(v9553)
  t224 = (v9620 + v9604)
  t225 = -(v9604)
  t226 = (v9724 + v9716)
  t227 = (v9746 + v9738)
  t228 = (v9768 + v9760)
  t229 = (v9782 + v9210)
  t230 = (v9830 + v9822)
  t231 = (v9832 + v5880)
  t232 = (v10016 * v10014)
  t233 = (v10022 >> 0x20)
  t234 = (v10031 >> 0x3c)
  t235 = (v10024 >> (zext<64>(extract<7:0>(v10033)) & 0x3f))
  t236 = (v10040 ^ v10018)
  t237 = (v10049 * v10014)
  t238 = (v10056 ^ v9932)
  t239 = (v10012 << 0x1a)
  t240 = (v10067 | v9906)
  t241 = (v10094 * v10060)
  t242 = (v10100 ^ v9932)
  t243 = (v10102 ^ v10096)
  t244 = (v10060 * v10047)
  t245 = (v10120 - v10116)
  t246 = extract<63:56>(v2048)
  t247 = extract<55:48>(v2048)
  t248 = extract<47:40>(v2048)
  t249 = extract<39:32>(v2048)
  t250 = extract<31:24>(v2048)
  t251 = extract<23:16>(v2048)
  t252 = extract<15:8>(v2048)
  t253 = extract<63:56>(v2050)
  t254 = extract<55:48>(v2050)
  t255 = extract<47:40>(v2050)
  t256 = extract<39:32>(v2050)
  t257 = extract<31:24>(v2050)
  t258 = extract<23:16>(v2050)
  t259 = extract<15:8>(v2050)
  t260 = extract<63:56>(v2054)
  t261 = extract<55:48>(v2054)
  t262 = extract<47:40>(v2054)
  t263 = extract<39:32>(v2054)
  t264 = extract<31:24>(v2054)
  t265 = extract<23:16>(v2054)
  t266 = extract<15:8>(v2054)
  t267 = extract<63:56>(v2058)
  t268 = extract<55:48>(v2058)
  t269 = extract<47:40>(v2058)
  t270 = extract<39:32>(v2058)
  t271 = extract<31:24>(v2058)
  t272 = extract<23:16>(v2058)
  t273 = extract<15:8>(v2058)
  t274 = extract<63:56>(v2056)
  t275 = extract<55:48>(v2056)
  t276 = extract<47:40>(v2056)
  t277 = extract<39:32>(v2056)
  t278 = extract<31:24>(v2056)
  t279 = extract<23:16>(v2056)
  t280 = extract<15:8>(v2056)
  t281 = extract<63:56>(v2051)
  t282 = extract<55:48>(v2051)
  t283 = extract<47:40>(v2051)
  t284 = extract<39:32>(v2051)
  t285 = extract<31:24>(v2051)
  t286 = extract<23:16>(v2051)
  t287 = extract<15:8>(v2051)
  t288 = extract<63:56>(v2053)
  t289 = extract<55:48>(v2053)
  t290 = extract<47:40>(v2053)
  t291 = extract<39:32>(v2053)
  t292 = extract<31:24>(v2053)
  t293 = extract<23:16>(v2053)
  t294 = extract<15:8>(v2053)
  t295 = extract<63:56>(v2055)
  t296 = extract<55:48>(v2055)
  t297 = extract<47:40>(v2055)
  t298 = extract<39:32>(v2055)
  t299 = extract<31:24>(v2055)
  t300 = extract<23:16>(v2055)
  t301 = extract<15:8>(v2055)
  t302 = extract<63:56>(v2057)
  t303 = extract<55:48>(v2057)
  t304 = extract<47:40>(v2057)
  t305 = extract<39:32>(v2057)
  t306 = extract<31:24>(v2057)
  t307 = extract<23:16>(v2057)
  t308 = extract<15:8>(v2057)
  t309 = extract<63:56>(v2403)
  t310 = extract<55:48>(v2403)
  t311 = extract<47:40>(v2403)
  t312 = extract<39:32>(v2403)
  t313 = extract<31:24>(v2403)
  t314 = extract<23:16>(v2403)
  t315 = extract<15:8>(v2403)
  t316 = extract<63:56>(v2059)
  t317 = extract<55:48>(v2059)
  t318 = extract<47:40>(v2059)
  t319 = extract<39:32>(v2059)
  t320 = extract<31:24>(v2059)
  t321 = extract<23:16>(v2059)
  t322 = extract<15:8>(v2059)
  t323 = extract<63:56>(v2049)
  t324 = extract<55:48>(v2049)
  t325 = extract<47:40>(v2049)
  t326 = extract<39:32>(v2049)
  t327 = extract<31:24>(v2049)
  t328 = extract<23:16>(v2049)
  t329 = extract<15:8>(v2049)
  t330 = extract<63:56>(v3323)
  t331 = extract<55:48>(v3323)
  t332 = extract<47:40>(v3323)
  t333 = extract<39:32>(v3323)
  t334 = extract<31:24>(v3323)
  t335 = extract<23:16>(v3323)
  t336 = extract<15:8>(v3323)
  t337 = extract<63:56>(v3336)
  t338 = extract<55:48>(v3336)
  t339 = extract<47:40>(v3336)
  t340 = extract<39:32>(v3336)
  t341 = extract<31:24>(v3336)
  t342 = extract<23:16>(v3336)
  t343 = extract<15:8>(v3336)
  t344 = extract<63:56>(v3362)
  t345 = extract<55:48>(v3362)
  t346 = extract<47:40>(v3362)
  t347 = extract<39:32>(v3362)
  t348 = extract<31:24>(v3362)
  t349 = extract<23:16>(v3362)
  t350 = extract<15:8>(v3362)
  t351 = extract<63:56>(v3377)
  t352 = extract<55:48>(v3377)
  t353 = extract<47:40>(v3377)
  t354 = extract<39:32>(v3377)
  t355 = extract<31:24>(v3377)
  t356 = extract<23:16>(v3377)
  t357 = extract<15:8>(v3377)
  t358 = extract<63:56>(v3390)
  t359 = extract<55:48>(v3390)
  t360 = extract<47:40>(v3390)
  t361 = extract<39:32>(v3390)
  t362 = extract<31:24>(v3390)
  t363 = extract<23:16>(v3390)
  t364 = extract<15:8>(v3390)
  t365 = extract<63:56>(v3403)
  t366 = extract<55:48>(v3403)
  t367 = extract<47:40>(v3403)
  t368 = extract<39:32>(v3403)
  t369 = extract<31:24>(v3403)
  t370 = extract<23:16>(v3403)
  t371 = extract<15:8>(v3403)
  t372 = extract<63:56>(v3416)
  t373 = extract<55:48>(v3416)
  t374 = extract<47:40>(v3416)
  t375 = extract<39:32>(v3416)
  t376 = extract<31:24>(v3416)
  t377 = extract<23:16>(v3416)
  t378 = extract<15:8>(v3416)
  t379 = extract<63:56>(v3429)
  t380 = extract<55:48>(v3429)
  t381 = extract<47:40>(v3429)
  t382 = extract<39:32>(v3429)
  t383 = extract<31:24>(v3429)
  t384 = extract<23:16>(v3429)
  t385 = extract<15:8>(v3429)
  t386 = extract<63:56>(v3442)
  t387 = extract<55:48>(v3442)
  t388 = extract<47:40>(v3442)
  t389 = extract<39:32>(v3442)
  t390 = extract<31:24>(v3442)
  t391 = extract<23:16>(v3442)
  t392 = extract<15:8>(v3442)
  t393 = extract<31:0>(v3390)
  t394 = (v4719 - v4726)
  t395 = (extract<31:0>(v4743) & extract<31:0>(v4666))
  t396 = extract<63:56>(v4872)
  t397 = extract<55:48>(v4872)
  t398 = extract<47:40>(v4872)
  t399 = extract<39:32>(v4872)
  t400 = extract<31:24>(v4872)
  t401 = extract<23:16>(v4872)
  t402 = extract<15:8>(v4872)
  t403 = extract<63:56>(v4954)
  t404 = extract<55:48>(v4954)
  t405 = extract<47:40>(v4954)
  t406 = extract<39:32>(v4954)
  t407 = extract<31:24>(v4954)
  t408 = extract<23:16>(v4954)
  t409 = extract<15:8>(v4954)
  t410 = extract<63:56>(v5036)
  t411 = extract<55:48>(v5036)
  t412 = extract<47:40>(v5036)
  t413 = extract<39:32>(v5036)
  t414 = extract<31:24>(v5036)
  t415 = extract<23:16>(v5036)
  t416 = extract<15:8>(v5036)
  t417 = (extract<31:0>(v5113) & 0x1)
  t418 = extract<63:56>(v5156)
  t419 = extract<55:48>(v5156)
  t420 = extract<47:40>(v5156)
  t421 = extract<39:32>(v5156)
  t422 = extract<31:24>(v5155)
  t423 = extract<23:16>(v5155)
  t424 = extract<15:8>(v5155)
  t425 = extract<63:56>(v5880)
  t426 = extract<55:48>(v5880)
  t427 = extract<47:40>(v5880)
  t428 = extract<39:32>(v5880)
  t429 = extract<31:24>(v5880)
  t430 = extract<23:16>(v5880)
  t431 = extract<15:8>(v5880)
  t432 = extract<63:56>(v5937)
  t433 = extract<55:48>(v5937)
  t434 = extract<47:40>(v5937)
  t435 = extract<39:32>(v5937)
  t436 = extract<31:24>(v5937)
  t437 = extract<23:16>(v5937)
  t438 = extract<15:8>(v5937)
  t439 = extract<63:56>(v6705)
  t440 = extract<55:48>(v6705)
  t441 = extract<47:40>(v6705)
  t442 = extract<39:32>(v6705)
  t443 = extract<31:24>(v6705)
  t444 = extract<23:16>(v6705)
  t445 = extract<15:8>(v6705)
  t446 = extract<63:56>(v7482)
  t447 = extract<55:48>(v7482)
  t448 = extract<47:40>(v7482)
  t449 = extract<39:32>(v7482)
  t450 = extract<31:24>(v7482)
  t451 = extract<23:16>(v7482)
  t452 = extract<15:8>(v7482)
  t453 = extract<63:56>(v7697)
  t454 = extract<55:48>(v7697)
  t455 = extract<47:40>(v7697)
  t456 = extract<39:32>(v7697)
  t457 = extract<31:24>(v7697)
  t458 = extract<23:16>(v7697)
  t459 = extract<15:8>(v7697)
  t460 = extract<31:0>(v7718)
  t461 = (v7720 & 0xbe5072)
  t462 = (v7723 + v7723)
  t463 = extract<31:0>((v7718 + v7716))
  t464 = (v7740 & 0x1ffffff)
  t465 = -(v7731)
  t466 = extract<31:0>((v7718 + v7754))
  t467 = (v7762 + 0xbe5072)
  t468 = (v7765 & 0x1ffffff)
  t469 = (extract<31:0>(v7793) & 0x14d84ae)
  t470 = (v7745 - 0xbe5072)
  t471 = (v7774 - v7745)
  t472 = (extract<31:0>(v7784) + extract<31:0>(v7823))
  t473 = extract<31:0>((v7843 + v7851))
  t474 = (v7853 - v7800)
  t475 = (v7858 - extract<31:0>(v7840))
  t476 = (v7853 & 0x1ffffff)
  t477 = (v7867 & 0x1ffffff)
  t478 = (extract<31:0>(v7919) & 0x379f)
  t479 = (v7842 & 0x1ffffff)
  t480 = (extract<31:0>(v7948) & extract<31:0>(v7823))
  t481 = (v7894 - 0x1a6c257)
  t482 = (extract<31:0>(v7973) | v7950)
  t483 = (v7800 | extract<31:0>(v7840))
  t484 = -(v7983)
  t485 = (v7991 & 0x1ffffff)
  t486 = (extract<31:0>(v8014) & extract<31:0>(v7840))
  t487 = (v7902 - v7894)
  t488 = (extract<31:0>(v8039) | v8016)
  t489 = (v8041 + v7926)
  t490 = (v7975 + extract<31:0>(v7912))
  t491 = (v8058 - v8049)
  t492 = (v8067 + 0x3bcf)
  t493 = extract<63:56>(v8101)
  t494 = extract<55:48>(v8101)
  t495 = extract<47:40>(v8101)
  t496 = extract<39:32>(v8101)
  t497 = extract<31:24>(v8101)
  t498 = extract<23:16>(v8101)
  t499 = extract<15:8>(v8101)
  t500 = extract<31:0>(v8566)
  t501 = (v8580 | extract<31:0>(v8573))
  t502 = (v8559 - v8552)
  t503 = ((extract<31:0>(v8566) + extract<31:0>(v8573)) + zext<?>(v8593))
  t504 = (v8559 - v8608)
  t505 = (v8599 - (v8583 + zext<?>(v8617)))
  t506 = extract<63:56>(v9059)
  t507 = extract<55:48>(v9059)
  t508 = extract<47:40>(v9059)
  t509 = extract<39:32>(v9059)
  t510 = extract<31:24>(v9059)
  t511 = extract<23:16>(v9059)
  t512 = extract<15:8>(v9059)
  t513 = extract<63:56>(v9072)
  t514 = extract<55:48>(v9072)
  t515 = extract<47:40>(v9072)
  t516 = extract<39:32>(v9072)
  t517 = extract<31:24>(v9072)
  t518 = extract<23:16>(v9072)
  t519 = extract<15:8>(v9072)
  t520 = extract<63:56>(v9085)
  t521 = extract<55:48>(v9085)
  t522 = extract<47:40>(v9085)
  t523 = extract<39:32>(v9085)
  t524 = extract<31:24>(v9085)
  t525 = extract<23:16>(v9085)
  t526 = extract<15:8>(v9085)
  t527 = extract<63:56>(v8226)
  t528 = extract<55:48>(v8226)
  t529 = extract<47:40>(v8226)
  t530 = extract<39:32>(v8226)
  t531 = extract<31:24>(v8226)
  t532 = extract<23:16>(v8226)
  t533 = extract<15:8>(v8226)
  t534 = extract<63:56>(v9018)
  t535 = extract<55:48>(v9018)
  t536 = extract<47:40>(v9018)
  t537 = extract<39:32>(v9018)
  t538 = extract<31:24>(v9018)
  t539 = extract<23:16>(v9018)
  t540 = extract<15:8>(v9018)
  t541 = extract<63:56>(v9145)
  t542 = extract<55:48>(v9145)
  t543 = extract<47:40>(v9145)
  t544 = extract<39:32>(v9145)
  t545 = extract<31:24>(v9145)
  t546 = extract<23:16>(v9145)
  t547 = extract<15:8>(v9145)
  t548 = extract<63:56>(v9232)
  t549 = extract<55:48>(v9232)
  t550 = extract<47:40>(v9232)
  t551 = extract<39:32>(v9232)
  t552 = extract<31:24>(v9232)
  t553 = extract<23:16>(v9232)
  t554 = extract<15:8>(v9232)
  t555 = extract<63:56>(v9263)
  t556 = extract<55:48>(v9263)
  t557 = extract<47:40>(v9263)
  t558 = extract<39:32>(v9263)
  t559 = extract<31:24>(v9263)
  t560 = extract<23:16>(v9263)
  t561 = extract<15:8>(v9263)
  t562 = (((v9055 == 0) ? 0x1 : 0x0) & 0xac)
  t563 = zext<?>(v9388)
  t564 = extract<63:56>(v9443)
  t565 = extract<55:48>(v9443)
  t566 = extract<47:40>(v9443)
  t567 = extract<39:32>(v9443)
  t568 = extract<31:24>(v9443)
  t569 = extract<23:16>(v9443)
  t570 = extract<15:8>(v9443)
  t571 = extract<63:56>(v9534)
  t572 = extract<55:48>(v9534)
  t573 = extract<47:40>(v9534)
  t574 = extract<39:32>(v9534)
  t575 = extract<31:24>(v9534)
  t576 = extract<23:16>(v9534)
  t577 = extract<15:8>(v9534)
  t578 = extract<63:56>(v9583)
  t579 = extract<55:48>(v9583)
  t580 = extract<47:40>(v9583)
  t581 = extract<39:32>(v9583)
  t582 = extract<31:24>(v9583)
  t583 = extract<23:16>(v9583)
  t584 = extract<15:8>(v9583)
  t585 = extract<63:56>(v9662)
  t586 = extract<55:48>(v9662)
  t587 = extract<47:40>(v9662)
  t588 = extract<39:32>(v9662)
  t589 = extract<31:24>(v9662)
  t590 = extract<23:16>(v9662)
  t591 = extract<15:8>(v9662)
  t592 = extract<63:56>(v9888)
  t593 = extract<55:48>(v9888)
  t594 = extract<47:40>(v9888)
  t595 = extract<39:32>(v9888)
  t596 = extract<31:24>(v9888)
  t597 = extract<23:16>(v9888)
  t598 = extract<15:8>(v9888)
  t599 = extract<63:56>(v9896)
  t600 = extract<55:48>(v9896)
  t601 = extract<47:40>(v9896)
  t602 = extract<39:32>(v9896)
  t603 = extract<31:24>(v9896)
  t604 = extract<23:16>(v9896)
  t605 = extract<15:8>(v9896)
  t606 = extract<63:56>(v9928)
  t607 = extract<55:48>(v9928)
  t608 = extract<47:40>(v9928)
  t609 = extract<39:32>(v9928)
  t610 = extract<31:24>(v9928)
  t611 = extract<23:16>(v9928)
  t612 = extract<15:8>(v9928)
  t613 = extract<63:56>(v9926)
  t614 = extract<55:48>(v9926)
  t615 = extract<47:40>(v9926)
  t616 = extract<39:32>(v9926)
  t617 = extract<31:24>(v9926)
  t618 = extract<23:16>(v9926)
  t619 = extract<15:8>(v9926)
  t620 = extract<63:56>(v10074)
  t621 = extract<55:48>(v10074)
  t622 = extract<47:40>(v10074)
  t623 = extract<39:32>(v10074)
  t624 = extract<31:24>(v10074)
  t625 = extract<23:16>(v10074)
  t626 = extract<15:8>(v10074)
  t627 = extract<7:0>(v10122)
  t628 = (0x2 * extract<7:0>(v10122))
  t629 = (0x3 * extract<7:0>(v10122))
  t630 = (0x4 * extract<7:0>(v10122))
  t631 = (0x5 * extract<7:0>(v10122))
  t632 = (0x6 * extract<7:0>(v10122))
  t633 = (0x7 * extract<7:0>(v10122))
  t634 = (0x8 * extract<7:0>(v10122))
  t635 = (0x9 * extract<7:0>(v10122))
  t636 = (0xa * extract<7:0>(v10122))
  t637 = (0xb * extract<7:0>(v10122))
  t638 = (0xc * extract<7:0>(v10122))
  t639 = (0xd * extract<7:0>(v10122))
  t640 = (0xe * extract<7:0>(v10122))
  t641 = (0xf * extract<7:0>(v10122))
  t642 = (0x10 * extract<7:0>(v10122))
  t643 = (0x11 * extract<7:0>(v10122))
  t644 = (0x12 * extract<7:0>(v10122))
  t645 = (0x13 * extract<7:0>(v10122))
  t646 = (0x14 * extract<7:0>(v10122))
  t647 = (0x15 * extract<7:0>(v10122))
  t648 = (0x16 * extract<7:0>(v10122))
  t649 = (0x17 * extract<7:0>(v10122))
  t650 = (0x18 * extract<7:0>(v10122))
  t651 = (0x19 * extract<7:0>(v10122))
  t652 = (0x1a * extract<7:0>(v10122))
  t653 = (0x1b * extract<7:0>(v10122))
  t654 = (0x1c * extract<7:0>(v10122))
  t655 = (0x1d * extract<7:0>(v10122))
  t656 = (0x1e * extract<7:0>(v10122))
  t657 = (0x1f * extract<7:0>(v10122))
  t658 = (0x20 * extract<7:0>(v10122))
  t659 = (0x21 * extract<7:0>(v10122))
  t660 = (0x22 * extract<7:0>(v10122))
  t661 = (0x23 * extract<7:0>(v10122))
  t662 = (0x24 * extract<7:0>(v10122))
  t663 = (0x25 * extract<7:0>(v10122))
  t664 = (0x26 * extract<7:0>(v10122))
  t665 = (0x27 * extract<7:0>(v10122))
  t666 = (0x28 * extract<7:0>(v10122))
  t667 = (0x29 * extract<7:0>(v10122))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14221bf07: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14260487b: mov rbp, rsp
    rbp = v2783;

    // 0x142604885: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x14260488d: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x142604899: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x1426048bb: mov r9, rax
    r9 = v2831;

    // 0x1426048be: mov rdx, rax
    rdx = v2831;

    // 0x1426048c1: xor r9, rsi
    r9 = v2833;

    // 0x1426048c8: mov rcx, r9
    rcx = v2846;

    // 0x1426048cf: mov rax, r9
    rax = v2846;

    // 0x1426048f1: mov r9, rdx
    r9 = v2837;

    // 0x1426048f4: mov r8, rdx
    r8 = v2837;

    // 0x1426048f7: xor r9, rsi
    r9 = v2888;

    // 0x1426048fe: mov rcx, r9
    rcx = v2901;

    // 0x142604905: mov rdx, r9
    rdx = v2901;

    // 0x142604930: mov r10, r8
    r10 = v2892;

    // 0x142604937: xor r10, rax
    r10 = v2957;

    // 0x14260493e: mov rcx, r10
    rcx = v2979;

    // 0x142604945: mov rbx, r10
    rbx = v2979;

    // 0x14260494f: mov r9, r15
    r9 = v2875;

    // 0x14260497f: or rcx, rsi
    rcx = v2950;

    // 0x14260498f: mov r10, r8
    r10 = v2892;

    // 0x142604992: xor r10, rsi
    r10 = v3082;

    // 0x142604999: mov rcx, r10
    rcx = v3093;

    // 0x1426049a0: mov rbx, r10
    rbx = v3093;

    // 0x1426049d0: imul rcx, rsi
    rcx = v3150;

    // 0x1426049d4: mov rax, rsi
    rax = v3156;

    // 0x1426049e9: mov rsi, rdx
    rsi = v3186;

    // 0x142604a13: mov rdx, r13
    rdx = v2820;

    // 0x142604a2c: mov r13, r14
    r13 = v2805;

    // 0x142604a39: imul r11, r8
    r11 = v3263;

    // 0x142604a40: mov r11, qword ptr [r12]
    r11 = v2710;

    // 0x142604a4b: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x142604a54: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x142604a69: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x142604a75: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x142604a7d: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x142604a8c: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x142604a9b: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x142604aa7: mov r11, qword ptr [r12 + 0x150]
    r11 = v2403;

    // 0x142604ab6: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x142604ac5: mov r11, qword ptr [r12 + 0x170]
    r11 = v2049;

    // 0x142604ad4: mov r11, qword ptr [r12 + 0x198]
    r11 = v2729;

    // 0x142604b0f: imul rbx, rax
    rbx = v3500;

    // 0x142604b1f: imul r11, r8
    r11 = v3514;

    // 0x142604b52: imul rbx, rax
    rbx = v3582;

    // 0x142604b62: imul r11, r8
    r11 = v3596;

    // 0x142604bac: imul rbx, rax
    rbx = v3660;

    // 0x142604bbd: imul r11, r8
    r11 = v3695;

    // 0x142604bf4: imul r11, rax
    r11 = v3785;

    // 0x142604c08: imul r10, r8
    r10 = v3809;

    // 0x142604c36: mov r8, r14
    r8 = v3375;

    // 0x142604c40: mov r11, rdi
    r11 = v3791;

    // 0x142604c56: imul r10, rax
    r10 = v3875;

    // 0x142604c61: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3218;

    // 0x142604c69: mov rsi, rcx
    rsi = v3949;

    // 0x142604c79: mov rcx, r13
    rcx = v3279;

    // 0x142604c82: sub r8, rsi
    r8 = v3974;

    // 0x142604c92: add rsi, r11
    rsi = v3896;

    // 0x142604c95: mov r13, r11
    r13 = v3896;

    // 0x142604c9f: mov r15, qword ptr [rbp - 0x30]
    r15 = v3186;

    // 0x142604d0d: imul r10, r8
    r10 = v4090;

    // 0x142604d24: imul rbx, rax
    rbx = v4117;

    // 0x142604d3b: mov rcx, r13
    rcx = v4008;

    // 0x142604d48: add rcx, r9
    rcx = v4186;

    // 0x142604d52: sub r11, r9
    r11 = v4194;

    // 0x142604d62: mov rsi, rcx
    rsi = v4235;

    // 0x142604d6f: mov rax, rdx
    rax = v3241;

    // 0x142604da6: sub r11, r10
    r11 = v4296;

    // 0x142604db9: add rcx, r10
    rcx = v4322;

    // 0x142604dd3: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3323;

    // 0x142604dd7: mov rbx, rdi
    rbx = v4350;

    // 0x142604dda: xor rbx, r10
    rbx = t1;

    // 0x142604ddd: imul rbx, r10
    rbx = t2;

    // 0x142604de1: mov rcx, rbx
    rcx = v4361;

    // 0x142604de4: shr rcx, 0x3c
    rcx = t3;

    // 0x142604de8: mov r11, rbx
    r11 = v4361;

    // 0x142604deb: shr r11, 0x20
    r11 = t4;

    // 0x142604def: shr r11, cl
    r11 = t5;

    // 0x142604df6: add rdx, r9
    rdx = v4340;

    // 0x142604e00: xor r11, rbx
    r11 = t6;

    // 0x142604e03: imul r11, r10
    r11 = t7;

    // 0x142604e11: mov rbx, rdi
    rbx = v4350;

    // 0x142604e14: xor rbx, r10
    rbx = t8;

    // 0x142604e17: imul rbx, r10
    rbx = t9;

    // 0x142604e1b: mov rcx, rbx
    rcx = v4435;

    // 0x142604e1e: shr rcx, 0x3c
    rcx = t10;

    // 0x142604e22: mov r9, rbx
    r9 = v4435;

    // 0x142604e25: shr r9, 0x20
    r9 = t11;

    // 0x142604e29: shr r9, cl
    r9 = t12;

    // 0x142604e2c: xor r9, rbx
    r9 = t13;

    // 0x142604e2f: imul r9, r10
    r9 = t14;

    // 0x142604e33: xor r11, r9
    r11 = t15;

    // 0x142604e47: mov r12, rdi
    r12 = v4350;

    // 0x142604e4a: xor r12, r14
    r12 = t16;

    // 0x142604e4d: imul r12, r14
    r12 = t17;

    // 0x142604e51: mov rcx, r12
    rcx = v4504;

    // 0x142604e54: shr rcx, 0x3c
    rcx = t18;

    // 0x142604e58: mov rbx, r12
    rbx = v4504;

    // 0x142604e5b: shr rbx, 0x20
    rbx = t19;

    // 0x142604e5f: shr rbx, cl
    rbx = t20;

    // 0x142604e6c: add r10, r11
    r10 = t21;

    // 0x142604e6f: xor rbx, r12
    rbx = t22;

    // 0x142604e72: imul rbx, r14
    rbx = t23;

    // 0x142604e76: xor rbx, r9
    rbx = t24;

    // 0x142604e83: mov r14, rdi
    r14 = v4350;

    // 0x142604e86: xor r14, r11
    r14 = t25;

    // 0x142604e89: imul r14, r11
    r14 = t26;

    // 0x142604e8d: mov rcx, r14
    rcx = v4572;

    // 0x142604e90: shr rcx, 0x3c
    rcx = t27;

    // 0x142604e94: mov r12, r14
    r12 = v4572;

    // 0x142604e97: shr r12, 0x20
    r12 = t28;

    // 0x142604e9b: shr r12, cl
    r12 = t29;

    // 0x142604ea8: xor rcx, rbx
    rcx = t30;

    // 0x142604eab: xor r12, r14
    r12 = t31;

    // 0x142604eae: imul r12, r11
    r12 = t32;

    // 0x142604eb2: xor r12, r9
    r12 = t33;

    // 0x142604ebf: xor r11, r12
    r11 = t34;

    // 0x142604ecf: or r11, rcx
    r11 = t35;

    // 0x142604ed2: sete bl
    rbx = t36;

    // 0x142604edf: mov r14, rdi
    r14 = v4350;

    // 0x142604ee2: xor r14, r11
    r14 = t37;

    // 0x142604ee5: imul r14, r11
    r14 = t38;

    // 0x142604ee9: mov rcx, r14
    rcx = v4679;

    // 0x142604eec: shr rcx, 0x3c
    rcx = t39;

    // 0x142604ef0: mov r12, r14
    r12 = v4679;

    // 0x142604ef3: shr r12, 0x20
    r12 = t40;

    // 0x142604ef7: shr r12, cl
    r12 = t41;

    // 0x142604efa: xor r12, r14
    r12 = t42;

    // 0x142604efd: imul r12, r11
    r12 = t43;

    // 0x142604f01: xor r12, r9
    r12 = t44;

    // 0x142604f14: sete r9b
    r9 = t45;

    // 0x142604f18: and r9d, ebx
    r9 = t46;

    // 0x142604f1b: imul r9, r10
    r9 = t47;

    // 0x142604f29: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3362;

    // 0x142604f2d: mov r14, rdx
    r14 = v4759;

    // 0x142604f30: xor r14, rbx
    r14 = t48;

    // 0x142604f33: imul r14, rbx
    r14 = t49;

    // 0x142604f37: mov rcx, r14
    rcx = v4770;

    // 0x142604f3a: shr rcx, 0x3c
    rcx = t50;

    // 0x142604f3e: mov r11, r14
    r11 = v4770;

    // 0x142604f41: shr r11, 0x20
    r11 = t51;

    // 0x142604f45: shr r11, cl
    r11 = t52;

    // 0x142604f52: mov r13, rdx
    r13 = v4759;

    // 0x142604f55: mov rsi, rdx
    rsi = v4759;

    // 0x142604f58: xor r13, r12
    r13 = t53;

    // 0x142604f5b: imul r13, r12
    r13 = t54;

    // 0x142604f5f: mov rcx, r13
    rcx = v4812;

    // 0x142604f62: shr rcx, 0x3c
    rcx = t55;

    // 0x142604f66: mov r10, r13
    r10 = v4812;

    // 0x142604f69: shr r10, 0x20
    r10 = t56;

    // 0x142604f6d: shr r10, cl
    r10 = t57;

    // 0x142604f70: xor r11, r14
    r11 = t58;

    // 0x142604f73: imul r11, rbx
    r11 = t59;

    // 0x142604f77: xor r10, r13
    r10 = t60;

    // 0x142604f7a: imul r10, r12
    r10 = t61;

    // 0x142604f7e: xor r11, r10
    r11 = t62;

    // 0x142604f8b: xor rcx, r11
    rcx = t63;

    // 0x142604f8e: mov rdx, rcx
    rdx = v4872;

    // 0x142604fa2: mov rdi, rsi
    rdi = v4803;

    // 0x142604fa5: mov rbx, rsi
    rbx = v4803;

    // 0x142604fa8: xor rbx, r11
    rbx = t64;

    // 0x142604fab: imul rbx, r11
    rbx = t65;

    // 0x142604faf: mov rcx, rbx
    rcx = v4905;

    // 0x142604fb2: shr rcx, 0x3c
    rcx = t66;

    // 0x142604fb6: mov r14, rbx
    r14 = v4905;

    // 0x142604fb9: shr r14, 0x20
    r14 = t67;

    // 0x142604fbd: shr r14, cl
    r14 = t68;

    // 0x142604fc0: xor r14, rbx
    r14 = t69;

    // 0x142604fc3: imul r14, r11
    r14 = t70;

    // 0x142604fc7: xor r14, r10
    r14 = t71;

    // 0x142604fd4: xor rcx, r14
    rcx = t72;

    // 0x142604fd7: mov rsi, rcx
    rsi = v4954;

    // 0x142604feb: mov rbx, rdi
    rbx = v4894;

    // 0x142604fee: mov r12, rdi
    r12 = v4894;

    // 0x142604ff1: xor rbx, r11
    rbx = t73;

    // 0x142604ff4: imul rbx, r11
    rbx = t74;

    // 0x142604ff8: mov rcx, rbx
    rcx = v4987;

    // 0x142604ffb: shr rcx, 0x3c
    rcx = t75;

    // 0x142604fff: mov r14, rbx
    r14 = v4987;

    // 0x142605002: shr r14, 0x20
    r14 = t76;

    // 0x142605006: shr r14, cl
    r14 = t77;

    // 0x142605009: xor r14, rbx
    r14 = t78;

    // 0x14260500c: imul r14, r11
    r14 = t79;

    // 0x142605010: xor r14, r10
    r14 = t80;

    // 0x14260501d: xor rcx, r14
    rcx = t81;

    // 0x142605020: mov rdi, rcx
    rdi = v5036;

    // 0x14260502a: mov r15, rax
    r15 = v4247;

    // 0x142605041: sub r11, r9
    r11 = t82;

    // 0x142605044: imul r11, rax
    r11 = v5078;

    // 0x142605048: mov rcx, rsi
    rcx = v4961;

    // 0x14260504b: or rcx, rdx
    rcx = t83;

    // 0x142605051: or rcx, rdi
    rcx = t84;

    // 0x142605054: sete r13b
    r13 = t85;

    // 0x142605062: mov r14, r12
    r14 = v4978;

    // 0x142605065: xor r14, rbx
    r14 = t86;

    // 0x142605068: imul r14, rbx
    r14 = t87;

    // 0x14260506c: mov rcx, r14
    rcx = v5126;

    // 0x14260506f: shr rcx, 0x3c
    rcx = t88;

    // 0x142605073: mov r12, r14
    r12 = v5126;

    // 0x142605076: shr r12, 0x20
    r12 = t89;

    // 0x14260507a: shr r12, cl
    r12 = t90;

    // 0x14260507d: and r13d, r8d
    r13 = t91;

    // 0x142605080: xor r12, r14
    r12 = t92;

    // 0x142605083: imul r12, rbx
    r12 = t93;

    // 0x142605087: xor r12, r10
    r12 = t94;

    // 0x14260508a: add r11, r9
    r11 = t95;

    // 0x14260508d: sub r12, r11
    r12 = t96;

    // 0x14260509a: add r8, r12
    r8 = t97;

    // 0x14260509d: imul r8, r13
    r8 = t98;

    // 0x1426050b2: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2892;

    // 0x1426050b6: xor rsi, r9
    rsi = v5222;

    // 0x1426050bd: mov rcx, rsi
    rcx = v5233;

    // 0x1426050c4: mov rdx, rsi
    rdx = v5233;

    // 0x1426050ce: add r8, r11
    r8 = t99;

    // 0x1426050dc: mov rsi, rdx
    rsi = v5281;

    // 0x1426050e6: mov rax, qword ptr [rbp - 0x48]
    rax = v3167;

    // 0x1426050ea: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3218;

    // 0x1426050f4: mov rdx, r15
    rdx = v5056;

    // 0x142605107: sub rdi, r8
    rdi = t100;

    // 0x142605115: mov rcx, rsi
    rcx = v5288;

    // 0x142605118: sub rcx, r8
    rcx = t101;

    // 0x14260511b: sub rcx, rdi
    rcx = v5372;

    // 0x142605128: add rsi, rcx
    rsi = t102;

    // 0x142605135: mov r12, qword ptr [rbp - 0x60]
    r12 = v2807;

    // 0x142605139: mov r11, r12
    r11 = v5400;

    // 0x14260513c: xor r11, r10
    r11 = v5398;

    // 0x142605143: mov rcx, r11
    rcx = v5411;

    // 0x14260514a: mov r9, r11
    r9 = v5411;

    // 0x14260515e: mov r14, r12
    r14 = v5400;

    // 0x142605161: xor r14, rbx
    r14 = v5440;

    // 0x142605168: mov rcx, r14
    rcx = v5451;

    // 0x14260516f: mov r15, r14
    r15 = v5451;

    // 0x1426051a1: mov r11, r12
    r11 = v5400;

    // 0x1426051a4: xor r11, r10
    r11 = v5518;

    // 0x1426051ab: mov rcx, r11
    rcx = v5529;

    // 0x1426051b2: mov r14, r11
    r14 = v5529;

    // 0x1426051da: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3186;

    // 0x1426051e5: add r10, r8
    r10 = v5262;

    // 0x1426051f2: sub r11, r10
    r11 = t103;

    // 0x142605213: mov r14, r12
    r14 = v5400;

    // 0x142605216: xor r14, rax
    r14 = v5653;

    // 0x14260521d: mov rcx, r14
    rcx = v5664;

    // 0x142605224: mov r15, r14
    r15 = v5664;

    // 0x142605254: mov r14, r12
    r14 = v5400;

    // 0x142605257: xor r14, rax
    r14 = v5730;

    // 0x14260525e: mov rcx, r14
    rcx = v5741;

    // 0x142605265: mov r15, r14
    r15 = v5741;

    // 0x142605285: sub r15, r8
    r15 = t104;

    // 0x142605288: sub r15, rdi
    r15 = v5808;

    // 0x14260528b: sub r15, rsi
    r15 = v5816;

    // 0x14260528e: sub r15, r11
    r15 = v5824;

    // 0x14260529b: add rax, r15
    rax = t105;

    // 0x14260529e: add r10, qword ptr [rbp - 0xc8]
    r10 = t106;

    // 0x1426052a5: add r10, r11
    r10 = v5850;

    // 0x1426052b2: add rcx, r10
    rcx = t107;

    // 0x1426052b9: add rcx, rax
    rcx = v5868;

    // 0x1426052c3: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3403;

    // 0x1426052c7: mov rax, rdx
    rax = v5899;

    // 0x1426052ca: shr rax, 0x22
    rax = t108;

    // 0x1426052d2: mov rsi, r12
    rsi = v5400;

    // 0x1426052dd: mov rdi, rdx
    rdi = v5899;

    // 0x1426052e0: add rsi, rax
    rsi = v5910;

    // 0x1426052e3: or r13, qword ptr [rbp - 0x88]
    r13 = t109;

    // 0x1426052ee: mov rax, qword ptr [rbp - 0x40]
    rax = v5056;

    // 0x1426052fe: mov r9, qword ptr [rbp - 0x50]
    r9 = v3349;

    // 0x142605312: mov rax, rdi
    rax = v5927;

    // 0x142605315: and rax, rdx
    rax = t110;

    // 0x14260531e: mov r8, rsi
    r8 = v5929;

    // 0x142605329: add rsi, rax
    rsi = v6007;

    // 0x142605331: mov rax, r9
    rax = v5978;

    // 0x14260533c: mov r10, r9
    r10 = v5978;

    // 0x14260534c: mov rdx, r10
    rdx = v6065;

    // 0x142605353: mov r15, rsi
    r15 = v6028;

    // 0x142605369: mov r9, rdx
    r9 = v6122;

    // 0x14260536c: mov rbx, r10
    rbx = v6065;

    // 0x14260537e: mov rcx, rsi
    rcx = v6028;

    // 0x142605395: mov r11, r9
    r11 = v6129;

    // 0x1426053a7: mov rax, rsi
    rax = v6028;

    // 0x1426053e5: mov r8, r10
    r8 = v6065;

    // 0x142605429: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3837;

    // 0x14260542d: mov r9, qword ptr [r9 + rdi]
    r9 = t111;

    // 0x142605474: or r14, rax
    r14 = v6530;

    // 0x142605477: mov r12, r14
    r12 = v6537;

    // 0x14260547f: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2807;

    // 0x142605483: mov r11, rdi
    r11 = v6548;

    // 0x1426054a9: mov rsi, r14
    rsi = v6595;

    // 0x1426054bb: add rsi, rcx
    rsi = v6608;

    // 0x1426054be: mov r10, rsi
    r10 = v6623;

    // 0x1426054c1: add rsi, rax
    rsi = v6588;

    // 0x1426054c4: mov r8, rsi
    r8 = v6633;

    // 0x1426054d4: mov rax, qword ptr [rbp - 0x40]
    rax = v5056;

    // 0x1426054e0: mov rdx, r9
    rdx = v6423;

    // 0x1426054e3: shr rdx, cl
    rdx = t112;

    // 0x1426054e6: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3323;

    // 0x1426054ea: sub r12, rcx
    r12 = t113;

    // 0x1426054ed: imul r12, qword ptr [rbp - 0x30]
    r12 = t114;

    // 0x1426054f2: add rcx, r12
    rcx = t115;

    // 0x1426054f9: sub rdx, rcx
    rdx = t116;

    // 0x142605505: add r12, rdx
    r12 = v6701;

    // 0x142605508: neg r12
    r12 = t117;

    // 0x142605510: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5772;

    // 0x142605517: or rcx, qword ptr [rbp - 0x58]
    rcx = v5620;

    // 0x14260556a: mov r9, rcx
    r9 = v6894;

    // 0x14260556d: mov rax, r8
    rax = v6641;

    // 0x14260557b: mov rcx, r8
    rcx = v6641;

    // 0x1426055b4: mov rdx, r8
    rdx = v6974;

    // 0x1426055dd: mov r15, rax
    r15 = v7070;

    // 0x14260560d: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v6573;

    // 0x142605618: mov rax, qword ptr [rbp - 0x60]
    rax = v2807;

    // 0x142605631: mov rdx, rsi
    rdx = v6837;

    // 0x14260563a: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v6808;

    // 0x1426056b2: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6732;

    // 0x1426056b6: add rcx, qword ptr [rbp - 0x10]
    rcx = v6705;

    // 0x1426056ba: sub r15, rcx
    r15 = t118;

    // 0x1426056bd: sub r15, r12
    r15 = v7452;

    // 0x1426056c0: add rcx, r12
    rcx = v7444;

    // 0x1426056c3: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6769;

    // 0x1426056cb: add rcx, r15
    rcx = v7468;

    // 0x1426056dc: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5056;

    // 0x1426056ed: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3279;

    // 0x142605719: mov rax, rdx
    rax = v7524;

    // 0x14260571c: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3336;

    // 0x142605723: sub rax, rdx
    rax = t119;

    // 0x142605726: mov r13, qword ptr [rbp - 0x30]
    r13 = v5937;

    // 0x14260572a: imul rax, r13
    rax = t120;

    // 0x14260572e: sub rcx, rdx
    rcx = t121;

    // 0x142605731: add rdx, rax
    rdx = t122;

    // 0x142605734: mov r8, qword ptr [rbp - 0x90]
    r8 = v3416;

    // 0x14260573b: sub r8, rdx
    r8 = t123;

    // 0x14260573e: mov r15, qword ptr [rbp - 0x20]
    r15 = v5353;

    // 0x142605746: add rcx, rsi
    rcx = t124;

    // 0x142605749: sub rcx, r8
    rcx = v7623;

    // 0x14260574c: sub rcx, rax
    rcx = t125;

    // 0x14260574f: add rax, r8
    rax = v7587;

    // 0x142605752: add r8, rdx
    r8 = v7599;

    // 0x142605755: neg rax
    rax = t126;

    // 0x142605758: mov r12, qword ptr [rbp - 0x48]
    r12 = v5305;

    // 0x142605760: sub rcx, rax
    rcx = v7639;

    // 0x142605763: add r8, rax
    r8 = v7655;

    // 0x14260576a: add r8, rcx
    r8 = v7685;

    // 0x142605779: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3362;

    // 0x14260577d: mov eax, esi
    rax = t127;

    // 0x14260577f: and eax, ecx
    rax = t128;

    // 0x142605781: add eax, eax
    rax = t129;

    // 0x142605783: lea edx, [rsi + rcx]
    rdx = t130;

    // 0x14260578b: and edx, edi
    rdx = t131;

    // 0x14260578d: neg eax
    rax = t132;

    // 0x14260578f: lea r8d, [rsi + rax]
    r8 = t133;

    // 0x142605793: add r8d, 0xbe5072
    r8 = t134;

    // 0x14260579a: and r8d, edi
    r8 = t135;

    // 0x14260579d: mov rdi, rsi
    rdi = v7718;

    // 0x1426057a0: shr rdi, 0x19
    rdi = t136;

    // 0x1426057a4: mov rax, rsi
    rax = v7718;

    // 0x1426057a7: shr rax, 0x18
    rax = t137;

    // 0x1426057ab: and eax, 0x14d84ae
    rax = t138;

    // 0x1426057b4: setb bl
    rbx = t139;

    // 0x1426057bc: seta cl
    rcx = t140;

    // 0x1426057bf: add edi, ebx
    rdi = t141;

    // 0x1426057c7: lea r9d, [rdi + r14]
    r9 = t142;

    // 0x1426057cb: mov edx, r9d
    rdx = t142;

    // 0x1426057ce: sub r9d, eax
    r9 = t143;

    // 0x1426057d1: sub r9d, ecx
    r9 = t144;

    // 0x1426057d4: mov r11d, r9d
    r11 = t144;

    // 0x1426057d7: shl r9, 0x19
    r9 = t145;

    // 0x1426057db: or r8, r9
    r8 = t146;

    // 0x1426057e4: and edx, r9d
    rdx = t147;

    // 0x1426057e7: and r11d, r9d
    r11 = t148;

    // 0x1426057ea: mov r10, rsi
    r10 = v7718;

    // 0x1426057ed: shr r10, 0x32
    r10 = t149;

    // 0x1426057f1: shr rsi, 0x31
    rsi = t150;

    // 0x1426057f5: and esi, 0x379f
    rsi = t151;

    // 0x142605804: sete r9b
    r9 = t152;

    // 0x142605808: and r9d, ebx
    r9 = t153;

    // 0x142605810: setb dil
    rdi = t154;

    // 0x142605814: or edi, r9d
    rdi = t155;

    // 0x142605817: or eax, ecx
    rax = t156;

    // 0x142605819: neg eax
    rax = t157;

    // 0x142605822: sete bl
    rbx = t158;

    // 0x142605825: and ebx, ecx
    rbx = t159;

    // 0x14260582c: seta al
    rax = t160;

    // 0x14260582f: or eax, ebx
    rax = t161;

    // 0x142605831: add eax, esi
    rax = t162;

    // 0x142605833: add edi, r10d
    rdi = t163;

    // 0x142605836: sub edi, eax
    rdi = t164;

    // 0x142605838: add edi, 0x3bcf
    rdi = t165;

    // 0x14260583e: shl rdi, 0x32
    rdi = t166;

    // 0x14260584c: and r8, r14
    r8 = t167;

    // 0x14260584f: or r8, rdi
    r8 = t168;

    // 0x142605856: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3349;

    // 0x14260585a: sub r8, rsi
    r8 = t169;

    // 0x14260585d: mov r11, r13
    r11 = v7585;

    // 0x142605860: imul r8, r13
    r8 = t170;

    // 0x142605875: sub rdx, r8
    rdx = t171;

    // 0x142605882: add rcx, rdx
    rcx = t172;

    // 0x142605889: add rcx, r8
    rcx = v8131;

    // 0x14260588c: add rsi, rcx
    rsi = t173;

    // 0x14260588f: mov rax, r12
    rax = v7671;

    // 0x142605892: mov r13, r12
    r13 = v7671;

    // 0x142605895: mov r15, qword ptr [rbp - 0x18]
    r15 = v6769;

    // 0x142605899: or rax, r15
    rax = v8194;

    // 0x1426058a0: neg rcx
    rcx = t174;

    // 0x1426058a7: add rcx, rsi
    rcx = v8182;

    // 0x1426058aa: mov rax, qword ptr [rbp - 0x138]
    rax = v6133;

    // 0x1426058b4: mov rsi, qword ptr [rbp - 0x120]
    rsi = v6162;

    // 0x1426058e8: mov r9, rsi
    r9 = v8278;

    // 0x1426058f6: mov r10, qword ptr [rbp - 0x140]
    r10 = v6129;

    // 0x1426058fd: or rax, r10
    rax = v8334;

    // 0x142605958: mov r14, qword ptr [rbp - 0x1a8]
    r14 = v3377;

    // 0x14260595f: sub rax, r14
    rax = t175;

    // 0x142605962: add rax, r8
    rax = v8503;

    // 0x142605965: mov r10, qword ptr [rbp - 0xf0]
    r10 = v6423;

    // 0x14260596c: mov rdi, r10
    rdi = v8519;

    // 0x14260596f: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v3429;

    // 0x142605976: or rdi, rsi
    rdi = t176;

    // 0x142605979: lea rdx, [r10 + rsi]
    rdx = t177;

    // 0x14260597d: mov r8, rdx
    r8 = v8532;

    // 0x142605980: sub rdx, rdi
    rdx = t178;

    // 0x142605983: imul rax, r11
    rax = t179;

    // 0x142605991: mov r9, rsi
    r9 = v8523;

    // 0x142605994: and r9, rdi
    r9 = t180;

    // 0x142605997: and r8, rdi
    r8 = t181;

    // 0x14260599a: shr r10, 0x24
    r10 = t182;

    // 0x14260599e: shr rsi, 0x24
    rsi = t183;

    // 0x1426059a2: mov ebx, r10d
    rbx = t184;

    // 0x1426059a5: or ebx, esi
    rbx = t185;

    // 0x1426059aa: adc r10d, esi
    r10 = t186;

    // 0x1426059ad: and rdx, rdi
    rdx = t187;

    // 0x1426059b3: sbb r10d, ebx
    r10 = t188;

    // 0x1426059b6: shl r10, 0x24
    r10 = t189;

    // 0x1426059ba: add r14, rax
    r14 = t190;

    // 0x1426059bd: sub rdx, r14
    rdx = t191;

    // 0x1426059c0: add rdx, r10
    rdx = t192;

    // 0x1426059c3: mov r12, qword ptr [rbp - 0xe8]
    r12 = v6905;

    // 0x1426059d8: mov rsi, qword ptr [rbp - 0x100]
    rsi = v6925;

    // 0x1426059ef: mov rsi, qword ptr [rbp - 0x130]
    rsi = v6855;

    // 0x1426059f8: mov rdi, qword ptr [rbp - 0x128]
    rdi = v6641;

    // 0x142605a0f: add rax, rdx
    rax = v8544;

    // 0x142605a12: neg rax
    rax = t193;

    // 0x142605a42: mov r13, qword ptr [rbp - 0x108]
    r13 = v6901;

    // 0x142605a8e: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v4000;

    // 0x142605a95: mov r8, qword ptr [rbp - 0x198]
    r8 = v4023;

    // 0x142605a9c: mov r12, qword ptr [r8 + rsi]
    r12 = t111;

    // 0x142605aa4: mov r8, qword ptr [rbp - 0x190]
    r8 = v4206;

    // 0x142605aab: mov r9, qword ptr [rbp - 0x188]
    r9 = v4394;

    // 0x142605ab2: mov r10, qword ptr [rbp - 0x178]
    r10 = v4637;

    // 0x142605ad1: sub rdi, r14
    rdi = t194;

    // 0x142605ad4: add rdi, r13
    rdi = v8966;

    // 0x142605ad7: sub rdi, rdx
    rdi = v8974;

    // 0x142605ada: add rdx, r14
    rdx = v8639;

    // 0x142605add: sub rdi, rax
    rdi = v8982;

    // 0x142605ae0: add rdx, rax
    rdx = v8990;

    // 0x142605ae7: add rdx, rdi
    rdx = v9006;

    // 0x142605aea: mov rax, qword ptr [rbp - 0x158]
    rax = v5036;

    // 0x142605af1: or rax, qword ptr [rbp - 0x160]
    rax = t195;

    // 0x142605af8: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5056;

    // 0x142605b07: or rax, qword ptr [rbp - 0x168]
    rax = t196;

    // 0x142605b0e: mov rax, qword ptr [rbp - 0xb8]
    rax = v2673;

    // 0x142605b15: mov r8, qword ptr [rbp - 0xb0]
    r8 = v5880;

    // 0x142605b1f: mov r8, qword ptr [rbp - 0x38]
    r8 = v7482;

    // 0x142605b27: mov r8, qword ptr [rbp - 0x90]
    r8 = v7697;

    // 0x142605b3d: setne al
    rax = t197;

    // 0x142605b4d: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3403;

    // 0x142605b51: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7524;

    // 0x142605b55: sub rcx, rsi
    rcx = t198;

    // 0x142605b58: mov r11, qword ptr [rbp - 0x30]
    r11 = v5937;

    // 0x142605b5c: imul rcx, r11
    rcx = t199;

    // 0x142605b64: sub rdx, rsi
    rdx = t200;

    // 0x142605b67: sub rdx, rcx
    rdx = t201;

    // 0x142605b74: add rsi, rdx
    rsi = t202;

    // 0x142605b88: imul r15, qword ptr [rbp - 0x88]
    r15 = v9188;

    // 0x142605b9d: imul r10, qword ptr [rbp - 0x150]
    r10 = t203;

    // 0x142605ba5: or al, dil
    rax = t197;

    // 0x142605ba8: and al, bl
    rax = t204;

    // 0x142605baa: mov rdx, qword ptr [rbp - 0x1c8]
    rdx = v3455;

    // 0x142605bb1: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3390;

    // 0x142605bb8: sub rdi, rdx
    rdi = t205;

    // 0x142605bc2: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3442;

    // 0x142605bc9: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8101;

    // 0x142605bcd: sub rcx, r13
    rcx = t206;

    // 0x142605bd0: imul rcx, r11
    rcx = t207;

    // 0x142605bd4: mov r8, rcx
    r8 = v9263;

    // 0x142605bdb: imul r11, rdi
    r11 = t208;

    // 0x142605bdf: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3279;

    // 0x142605bea: mov r14, qword ptr [rbp - 0x1c0]
    r14 = v3672;

    // 0x142605bf4: sub r14, r11
    r14 = t209;

    // 0x142605bf7: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5353;

    // 0x142605c03: mov rcx, r12
    rcx = v8915;

    // 0x142605c06: sub rcx, r13
    rcx = t210;

    // 0x142605c09: sub rcx, r8
    rcx = t211;

    // 0x142605c0c: mov r8, rcx
    r8 = v9343;

    // 0x142605c0f: mov r13, rcx
    r13 = v9343;

    // 0x142605c16: sub r15, r10
    r15 = t212;

    // 0x142605c23: add r9, r15
    r9 = t213;

    // 0x142605c2a: or bl, al
    rbx = t214;

    // 0x142605c2c: movzx eax, bl
    rax = t215;

    // 0x142605c2f: mov r12, qword ptr [rbp - 0x48]
    r12 = v5305;

    // 0x142605c33: or rax, r12
    rax = v9390;

    // 0x142605c36: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2807;

    // 0x142605c3a: mov rcx, qword ptr [rbp - 0x148]
    rcx = v6645;

    // 0x142605c44: imul rbx, rax
    rbx = t216;

    // 0x142605c48: mov rax, qword ptr [rbp - 0x78]
    rax = v7424;

    // 0x142605c4f: lea rdi, [rbx + rcx]
    rdi = t217;

    // 0x142605c53: sub rax, rbx
    rax = t218;

    // 0x142605c56: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6769;

    // 0x142605c5e: add rax, rdi
    rax = v9427;

    // 0x142605c61: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2673;

    // 0x142605c6f: lea rax, [r11 + r14]
    rax = v9280;

    // 0x142605c73: add rdx, rax
    rdx = t219;

    // 0x142605c76: mov rbx, qword ptr [rbp - 0x98]
    rbx = v9232;

    // 0x142605c7d: sub rbx, rax
    rbx = t220;

    // 0x142605c80: mov rax, qword ptr [rbp - 0x68]
    rax = v9286;

    // 0x142605c88: sub rax, r11
    rax = t221;

    // 0x142605c8b: sub rax, r14
    rax = v9494;

    // 0x142605c92: add rdx, rbx
    rdx = v9466;

    // 0x142605c95: sub rax, rbx
    rax = v9502;

    // 0x142605c9c: add rax, rdx
    rax = v9514;

    // 0x142605ca6: add rsi, qword ptr [rbp - 0x10]
    rsi = v9145;

    // 0x142605caa: mov rax, qword ptr [rbp - 0x80]
    rax = v3403;

    // 0x142605cae: add rax, rsi
    rax = t222;

    // 0x142605cb1: neg rsi
    rsi = t223;

    // 0x142605cb9: add rsi, rax
    rsi = v9563;

    // 0x142605cc3: mov rdx, qword ptr [rbp - 0x28]
    rdx = v9263;

    // 0x142605cc7: add rdx, r8
    rdx = v9602;

    // 0x142605cca: sub r13, r8
    r13 = v9353;

    // 0x142605ccd: mov rax, qword ptr [rbp - 0xc0]
    rax = v3442;

    // 0x142605cd4: add rax, rdx
    rax = t224;

    // 0x142605cd7: neg rdx
    rdx = t225;

    // 0x142605cde: add rax, rdx
    rax = v9622;

    // 0x142605ce1: sub r13, rdx
    r13 = v9612;

    // 0x142605ce8: add r13, rax
    r13 = v9642;

    // 0x142605d1b: imul rax, qword ptr [rbp - 0x88]
    rax = v9710;

    // 0x142605d23: sub r15, r9
    r15 = v9359;

    // 0x142605d30: add rcx, r15
    rcx = t226;

    // 0x142605d37: sub r15, rcx
    r15 = v9716;

    // 0x142605d44: add rsi, r15
    rsi = t227;

    // 0x142605d4c: sub r15, rsi
    r15 = v9738;

    // 0x142605d59: add r8, r15
    r8 = t228;

    // 0x142605d6b: add rax, r10
    rax = t229;

    // 0x142605d6e: add rax, r9
    rax = v9790;

    // 0x142605d71: add rax, rcx
    rax = v9798;

    // 0x142605d74: add rax, rsi
    rax = v9806;

    // 0x142605d77: add rax, r8
    rax = v9814;

    // 0x142605d84: add rcx, rax
    rcx = t230;

    // 0x142605d87: add rcx, qword ptr [rbp - 0xb0]
    rcx = t231;

    // 0x142605d8e: mov r12, rdi
    r12 = v9451;

    // 0x142605d98: pop rbp
    rbp = v2057;

    // 0x1403f9c10: mov rsp, r12
    rsp = v9848;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9072;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9085;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8226;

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
    r9 = v9018;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9443;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9534;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9583;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9662;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000b5b3: mov rsi, r8
    rsi = v9882;

    // 0x14000b5b6: mov rax, rcx
    rax = v9876;

    // 0x14000b5b9: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000b5c3: mov r10, rdx
    r10 = v9932;

    // 0x14000b5c6: imul r10, r8
    r10 = t232;

    // 0x14000b5ca: mov rbx, r10
    rbx = v10018;

    // 0x14000b5cd: shr rbx, 0x20
    rbx = t233;

    // 0x14000b5d1: mov rcx, r10
    rcx = v10018;

    // 0x14000b5d4: shr rcx, 0x3c
    rcx = t234;

    // 0x14000b5d8: shr rbx, cl
    rbx = t235;

    // 0x14000b5e5: xor rbx, r10
    rbx = t236;

    // 0x14000b5e8: imul rbx, r8
    rbx = t237;

    // 0x14000b5ec: xor rbx, rdx
    rbx = t238;

    // 0x14000b5ef: shl rax, 0x1a
    rax = t239;

    // 0x14000b5f3: or rax, r9
    rax = t240;

    // 0x14000b5f9: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14000b60c: imul rax, rbx
    rax = t241;

    // 0x14000b61a: xor rdi, rdx
    rdi = t242;

    // 0x14000b61d: xor rdi, rax
    rdi = t243;

    // 0x14000b620: imul rbx, rcx
    rbx = t244;

    // 0x14000b62b: sub rax, rbx
    rax = t245;

    // 0x14000b62e: mov rcx, rdi
    rcx = v10109;

    // 0x14000b631: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t246;
    *(uint8_t*)0x7fff001fee4e = t247;
    *(uint8_t*)0x7fff001fee4d = t248;
    *(uint8_t*)0x7fff001fee4c = t249;
    *(uint8_t*)0x7fff001fee4b = t250;
    *(uint8_t*)0x7fff001fee4a = t251;
    *(uint8_t*)0x7fff001fee49 = t252;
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
    *(uint8_t*)0x7fff001fee77 = t253;
    *(uint8_t*)0x7fff001fee76 = t254;
    *(uint8_t*)0x7fff001fee75 = t255;
    *(uint8_t*)0x7fff001fee74 = t256;
    *(uint8_t*)0x7fff001fee73 = t257;
    *(uint8_t*)0x7fff001fee72 = t258;
    *(uint8_t*)0x7fff001fee71 = t259;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t260;
    *(uint8_t*)0x7fff001fee96 = t261;
    *(uint8_t*)0x7fff001fee95 = t262;
    *(uint8_t*)0x7fff001fee94 = t263;
    *(uint8_t*)0x7fff001fee93 = t264;
    *(uint8_t*)0x7fff001fee92 = t265;
    *(uint8_t*)0x7fff001fee91 = t266;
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
    *(uint8_t*)0x7fff001feecf = t267;
    *(uint8_t*)0x7fff001feece = t268;
    *(uint8_t*)0x7fff001feecd = t269;
    *(uint8_t*)0x7fff001feecc = t270;
    *(uint8_t*)0x7fff001feecb = t271;
    *(uint8_t*)0x7fff001feeca = t272;
    *(uint8_t*)0x7fff001feec9 = t273;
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
    *(uint8_t*)0x7fff001fee27 = t274;
    *(uint8_t*)0x7fff001fee26 = t275;
    *(uint8_t*)0x7fff001fee25 = t276;
    *(uint8_t*)0x7fff001fee24 = t277;
    *(uint8_t*)0x7fff001fee23 = t278;
    *(uint8_t*)0x7fff001fee22 = t279;
    *(uint8_t*)0x7fff001fee21 = t280;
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
    *(uint8_t*)0x7fff001fef2f = t281;
    *(uint8_t*)0x7fff001fef2e = t282;
    *(uint8_t*)0x7fff001fef2d = t283;
    *(uint8_t*)0x7fff001fef2c = t284;
    *(uint8_t*)0x7fff001fef2b = t285;
    *(uint8_t*)0x7fff001fef2a = t286;
    *(uint8_t*)0x7fff001fef29 = t287;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t288;
    *(uint8_t*)0x7fff001fef3e = t289;
    *(uint8_t*)0x7fff001fef3d = t290;
    *(uint8_t*)0x7fff001fef3c = t291;
    *(uint8_t*)0x7fff001fef3b = t292;
    *(uint8_t*)0x7fff001fef3a = t293;
    *(uint8_t*)0x7fff001fef39 = t294;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t295;
    *(uint8_t*)0x7fff001fef46 = t296;
    *(uint8_t*)0x7fff001fef45 = t297;
    *(uint8_t*)0x7fff001fef44 = t298;
    *(uint8_t*)0x7fff001fef43 = t299;
    *(uint8_t*)0x7fff001fef42 = t300;
    *(uint8_t*)0x7fff001fef41 = t301;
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
    *(uint8_t*)0x7fff001fef67 = t302;
    *(uint8_t*)0x7fff001fef66 = t303;
    *(uint8_t*)0x7fff001fef65 = t304;
    *(uint8_t*)0x7fff001fef64 = t305;
    *(uint8_t*)0x7fff001fef63 = t306;
    *(uint8_t*)0x7fff001fef62 = t307;
    *(uint8_t*)0x7fff001fef61 = t308;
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
    *(uint8_t*)0x7fff001fef97 = t309;
    *(uint8_t*)0x7fff001fef96 = t310;
    *(uint8_t*)0x7fff001fef95 = t311;
    *(uint8_t*)0x7fff001fef94 = t312;
    *(uint8_t*)0x7fff001fef93 = t313;
    *(uint8_t*)0x7fff001fef92 = t314;
    *(uint8_t*)0x7fff001fef91 = t315;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t316;
    *(uint8_t*)0x7fff001fef9e = t317;
    *(uint8_t*)0x7fff001fef9d = t318;
    *(uint8_t*)0x7fff001fef9c = t319;
    *(uint8_t*)0x7fff001fef9b = t320;
    *(uint8_t*)0x7fff001fef9a = t321;
    *(uint8_t*)0x7fff001fef99 = t322;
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
    *(uint8_t*)0x7fff001fefb7 = t323;
    *(uint8_t*)0x7fff001fefb6 = t324;
    *(uint8_t*)0x7fff001fefb5 = t325;
    *(uint8_t*)0x7fff001fefb4 = t326;
    *(uint8_t*)0x7fff001fefb3 = t327;
    *(uint8_t*)0x7fff001fefb2 = t328;
    *(uint8_t*)0x7fff001fefb1 = t329;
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

    // 0x14043051b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14221bf18: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14221bf26: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14221bf3b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14260487a: push rbp
    *(uint8_t*)0x7fff001fee37 = t302;
    *(uint8_t*)0x7fff001fee36 = t303;
    *(uint8_t*)0x7fff001fee35 = t304;
    *(uint8_t*)0x7fff001fee34 = t305;
    *(uint8_t*)0x7fff001fee33 = t306;
    *(uint8_t*)0x7fff001fee32 = t307;
    *(uint8_t*)0x7fff001fee31 = t308;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142604895: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2807;

    // 0x142604933: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v2892;

    // 0x14260496c: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2937;

    // 0x1426049be: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426049e3: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xdf311e47d24340a8;

    // 0x1426049ec: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3186;

    // 0x1426049fc: cmp r13, r10
    *(bytes<0>*)<sym> = 0xfe8e3adb49388ac4;

    // 0x142604a02: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3218;

    // 0x142604a10: cmp r13, r10
    *(bytes<0>*)<sym> = 0xfe8e3adb49388ac3;

    // 0x142604a44: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x13;
    *(uint8_t*)0x7fff001fed6e = 0xe1;
    *(uint8_t*)0x7fff001fed6d = 0x58;
    *(uint8_t*)0x7fff001fed6c = 0xac;
    *(uint8_t*)0x7fff001fed6b = 0x4c;
    *(uint8_t*)0x7fff001fed6a = 0xc6;
    *(uint8_t*)0x7fff001fed69 = 0xec;
    *(uint64_t*)0x7fff001fed68 = v3310;

    // 0x142604a50: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t330;
    *(uint8_t*)0x7fff001fee26 = t331;
    *(uint8_t*)0x7fff001fee25 = t332;
    *(uint8_t*)0x7fff001fee24 = t333;
    *(uint8_t*)0x7fff001fee23 = t334;
    *(uint8_t*)0x7fff001fee22 = t335;
    *(uint8_t*)0x7fff001fee21 = t336;
    *(uint64_t*)0x7fff001fee20 = v3323;

    // 0x142604a59: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t337;
    *(uint8_t*)0x7fff001fecc6 = t338;
    *(uint8_t*)0x7fff001fecc5 = t339;
    *(uint8_t*)0x7fff001fecc4 = t340;
    *(uint8_t*)0x7fff001fecc3 = t341;
    *(uint8_t*)0x7fff001fecc2 = t342;
    *(uint8_t*)0x7fff001fecc1 = t343;
    *(uint64_t*)0x7fff001fecc0 = v3336;

    // 0x142604a65: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v3349;

    // 0x142604a71: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t344;
    *(uint8_t*)0x7fff001fee0e = t345;
    *(uint8_t*)0x7fff001fee0d = t346;
    *(uint8_t*)0x7fff001fee0c = t347;
    *(uint8_t*)0x7fff001fee0b = t348;
    *(uint8_t*)0x7fff001fee0a = t349;
    *(uint8_t*)0x7fff001fee09 = t350;
    *(uint64_t*)0x7fff001fee08 = v3362;

    // 0x142604a85: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = t351;
    *(uint8_t*)0x7fff001fec8e = t352;
    *(uint8_t*)0x7fff001fec8d = t353;
    *(uint8_t*)0x7fff001fec8c = t354;
    *(uint8_t*)0x7fff001fec8b = t355;
    *(uint8_t*)0x7fff001fec8a = t356;
    *(uint8_t*)0x7fff001fec89 = t357;
    *(uint64_t*)0x7fff001fec88 = v3377;

    // 0x142604a94: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t358;
    *(uint8_t*)0x7fff001fed9e = t359;
    *(uint8_t*)0x7fff001fed9d = t360;
    *(uint8_t*)0x7fff001fed9c = t361;
    *(uint8_t*)0x7fff001fed9b = t362;
    *(uint8_t*)0x7fff001fed9a = t363;
    *(uint8_t*)0x7fff001fed99 = t364;
    *(uint64_t*)0x7fff001fed98 = v3390;

    // 0x142604aa3: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t365;
    *(uint8_t*)0x7fff001fedb6 = t366;
    *(uint8_t*)0x7fff001fedb5 = t367;
    *(uint8_t*)0x7fff001fedb4 = t368;
    *(uint8_t*)0x7fff001fedb3 = t369;
    *(uint8_t*)0x7fff001fedb2 = t370;
    *(uint8_t*)0x7fff001fedb1 = t371;
    *(uint64_t*)0x7fff001fedb0 = v3403;

    // 0x142604aaf: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t372;
    *(uint8_t*)0x7fff001feda6 = t373;
    *(uint8_t*)0x7fff001feda5 = t374;
    *(uint8_t*)0x7fff001feda4 = t375;
    *(uint8_t*)0x7fff001feda3 = t376;
    *(uint8_t*)0x7fff001feda2 = t377;
    *(uint8_t*)0x7fff001feda1 = t378;
    *(uint64_t*)0x7fff001feda0 = v3416;

    // 0x142604abe: mov qword ptr [rbp - 0x1b0], r11
    *(uint8_t*)0x7fff001fec87 = t379;
    *(uint8_t*)0x7fff001fec86 = t380;
    *(uint8_t*)0x7fff001fec85 = t381;
    *(uint8_t*)0x7fff001fec84 = t382;
    *(uint8_t*)0x7fff001fec83 = t383;
    *(uint8_t*)0x7fff001fec82 = t384;
    *(uint8_t*)0x7fff001fec81 = t385;
    *(uint64_t*)0x7fff001fec80 = v3429;

    // 0x142604acd: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t386;
    *(uint8_t*)0x7fff001fed76 = t387;
    *(uint8_t*)0x7fff001fed75 = t388;
    *(uint8_t*)0x7fff001fed74 = t389;
    *(uint8_t*)0x7fff001fed73 = t390;
    *(uint8_t*)0x7fff001fed72 = t391;
    *(uint8_t*)0x7fff001fed71 = t392;
    *(uint64_t*)0x7fff001fed70 = v3442;

    // 0x142604adc: mov qword ptr [rbp - 0x1c8], r11
    *(uint8_t*)0x7fff001fec6f = 0x99;
    *(uint8_t*)0x7fff001fec6e = 0x44;
    *(uint8_t*)0x7fff001fec6d = 0x48;
    *(uint8_t*)0x7fff001fec6c = 0x5f;
    *(uint8_t*)0x7fff001fec6b = 0x36;
    *(uint8_t*)0x7fff001fec6a = 0x2e;
    *(uint8_t*)0x7fff001fec69 = 0x48;
    *(uint64_t*)0x7fff001fec68 = v3455;

    // 0x142604aed: mov qword ptr [r11 + rdi], rbx
    *(uint64_t*)0x7fff001fec60 = v3349;

    // 0x142604b30: mov qword ptr [r11 + rdi], rcx
    *(uint8_t*)0x7fff001fec67 = t365;
    *(uint8_t*)0x7fff001fec66 = t366;
    *(uint8_t*)0x7fff001fec65 = t367;
    *(uint8_t*)0x7fff001fec64 = t368;
    *(uint8_t*)0x7fff001fec63 = t369;
    *(uint8_t*)0x7fff001fec62 = t370;
    *(uint8_t*)0x7fff001fec61 = t371;
    *(uint64_t*)0x7fff001fec60 = v3403;

    // 0x142604b73: mov dword ptr [r11 + rdi], esi
    *(uint8_t*)0x7fff001fec63 = t362;
    *(uint8_t*)0x7fff001fec62 = t363;
    *(uint8_t*)0x7fff001fec61 = t364;
    *(uint32_t*)0x7fff001fec60 = t393;

    // 0x142604ba5: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = 0x10;
    *(uint8_t*)0x7fff001fec76 = 0xfb;
    *(uint8_t*)0x7fff001fec75 = 0x40;
    *(uint8_t*)0x7fff001fec74 = 0x13;
    *(uint8_t*)0x7fff001fec73 = 0x9b;
    *(uint8_t*)0x7fff001fec72 = 0xb4;
    *(uint8_t*)0x7fff001fec71 = 0xa7;
    *(uint64_t*)0x7fff001fec70 = v3672;

    // 0x142604bb3: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v3279;

    // 0x142604bcf: mov dword ptr [r11 + rbx], edi
    *(uint8_t*)0x7fff001fec63 = 0xd3;
    *(uint8_t*)0x7fff001fec62 = 0xb4;
    *(uint8_t*)0x7fff001fec61 = 0x3a;
    *(uint32_t*)0x7fff001fec60 = 0xd3b43a1c;

    // 0x142604c15: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3837;

    // 0x142604c39: mov qword ptr [rbp - 0x1b8], r14
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x1;
    *(uint8_t*)0x7fff001fec7b = 0x40;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x3d;
    *(uint64_t*)0x7fff001fec78 = v3375;

    // 0x142604c5a: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3167;

    // 0x142604c98: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x7f;
    *(uint8_t*)0x7fff001fec94 = 0xff;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x1f;
    *(uint8_t*)0x7fff001fec91 = 0xec;
    *(uint64_t*)0x7fff001fec90 = v4000;

    // 0x142604ca7: mov qword ptr [rbp - 0x198], r10
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v4023;

    // 0x142604cb8: cmp rdx, r8
    *(bytes<0>*)<sym> = 0x2d19a6cbd72b7d1;

    // 0x142604cbb: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142604ccc: cmp rdx, r10
    *(bytes<0>*)<sym> = 0x2d19a6cbd72b7d2;

    // 0x142604d4b: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x7f;
    *(uint8_t*)0x7fff001feca4 = 0xff;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x1f;
    *(uint8_t*)0x7fff001feca1 = 0xf0;
    *(uint64_t*)0x7fff001feca0 = v4206;

    // 0x142604df9: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x40;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0xb5;
    *(uint64_t*)0x7fff001feca8 = v4394;

    // 0x142604e40: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x142604ec6: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4637;

    // 0x142604f11: cmp r12, rcx
    *(bytes<0>*)<sym> = t394;

    // 0x142604f18: and r9d, ebx
    *(bytes<0>*)<sym> = t395;

    // 0x142604f91: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t396;
    *(uint8_t*)0x7fff001fecce = t397;
    *(uint8_t*)0x7fff001feccd = t398;
    *(uint8_t*)0x7fff001feccc = t399;
    *(uint8_t*)0x7fff001feccb = t400;
    *(uint8_t*)0x7fff001fecca = t401;
    *(uint8_t*)0x7fff001fecc9 = t402;
    *(uint64_t*)0x7fff001fecc8 = v4872;

    // 0x142604fda: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t403;
    *(uint8_t*)0x7fff001fecd6 = t404;
    *(uint8_t*)0x7fff001fecd5 = t405;
    *(uint8_t*)0x7fff001fecd4 = t406;
    *(uint8_t*)0x7fff001fecd3 = t407;
    *(uint8_t*)0x7fff001fecd2 = t408;
    *(uint8_t*)0x7fff001fecd1 = t409;
    *(uint64_t*)0x7fff001fecd0 = v4954;

    // 0x142605023: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t410;
    *(uint8_t*)0x7fff001fecde = t411;
    *(uint8_t*)0x7fff001fecdd = t412;
    *(uint8_t*)0x7fff001fecdc = t413;
    *(uint8_t*)0x7fff001fecdb = t414;
    *(uint8_t*)0x7fff001fecda = t415;
    *(uint8_t*)0x7fff001fecd9 = t416;
    *(uint64_t*)0x7fff001fecd8 = v5036;

    // 0x142605030: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5058;

    // 0x14260507d: and r13d, r8d
    *(bytes<0>*)<sym> = t417;

    // 0x1426050a1: mov qword ptr [rbp - 0x150], r13
    *(uint8_t*)0x7fff001fece7 = t418;
    *(uint8_t*)0x7fff001fece6 = t419;
    *(uint8_t*)0x7fff001fece5 = t420;
    *(uint8_t*)0x7fff001fece4 = t421;
    *(uint8_t*)0x7fff001fece3 = t422;
    *(uint8_t*)0x7fff001fece2 = t423;
    *(uint8_t*)0x7fff001fece1 = t424;
    *(uint64_t*)0x7fff001fece0 = v5156;

    // 0x1426050df: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x6d;
    *(uint8_t*)0x7fff001fecb6 = 0x43;
    *(uint8_t*)0x7fff001fecb5 = 0x8;
    *(uint8_t*)0x7fff001fecb4 = 0xfd;
    *(uint8_t*)0x7fff001fecb3 = 0x4d;
    *(uint8_t*)0x7fff001fecb2 = 0xc0;
    *(uint8_t*)0x7fff001fecb1 = 0x4f;
    *(uint64_t*)0x7fff001fecb0 = v5281;

    // 0x1426050f0: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5305;

    // 0x1426050f7: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x99;
    *(uint8_t*)0x7fff001fedf6 = 0x5d;
    *(uint8_t*)0x7fff001fedf5 = 0x2d;
    *(uint8_t*)0x7fff001fedf4 = 0xad;
    *(uint8_t*)0x7fff001fedf3 = 0xf1;
    *(uint8_t*)0x7fff001fedf2 = 0x77;
    *(uint8_t*)0x7fff001fedf1 = 0x24;
    *(uint64_t*)0x7fff001fedf0 = v5056;

    // 0x14260510d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5353;

    // 0x1426051f9: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5620;

    // 0x142605244: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5e4e481691d1b09f;

    // 0x142605274: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5772;

    // 0x1426052bc: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t425;
    *(uint8_t*)0x7fff001fed86 = t426;
    *(uint8_t*)0x7fff001fed85 = t427;
    *(uint8_t*)0x7fff001fed84 = t428;
    *(uint8_t*)0x7fff001fed83 = t429;
    *(uint8_t*)0x7fff001fed82 = t430;
    *(uint8_t*)0x7fff001fed81 = t431;
    *(uint64_t*)0x7fff001fed80 = v5880;

    // 0x1426052ea: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t432;
    *(uint8_t*)0x7fff001fee06 = t433;
    *(uint8_t*)0x7fff001fee05 = t434;
    *(uint8_t*)0x7fff001fee04 = t435;
    *(uint8_t*)0x7fff001fee03 = t436;
    *(uint8_t*)0x7fff001fee02 = t437;
    *(uint8_t*)0x7fff001fee01 = t438;
    *(uint64_t*)0x7fff001fee00 = v5937;

    // 0x142605346: mov dword ptr [rbp - 0xa0], edi
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint8_t*)0x7fff001fed90 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x400;

    // 0x142605375: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x30;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6133;

    // 0x142605388: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142605392: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142605398: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x4;
    *(uint64_t*)0x7fff001fecf0 = v6129;

    // 0x1426053b5: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6162;

    // 0x1426053ce: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6104;

    // 0x1426053f6: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426053fc: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6184;

    // 0x142605409: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14260541c: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142605431: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = v3553;
    *(uint8_t*)0x7fff001fed46 = v3554;
    *(uint8_t*)0x7fff001fed45 = v3555;
    *(uint8_t*)0x7fff001fed44 = v3556;
    *(uint8_t*)0x7fff001fed43 = v3752;
    *(uint8_t*)0x7fff001fed42 = v3753;
    *(uint8_t*)0x7fff001fed41 = v3754;
    *(uint64_t*)0x7fff001fed40 = v6423;

    // 0x14260543c: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6214;

    // 0x14260544b: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142605497: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6573;

    // 0x1426054b7: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v6608;

    // 0x1426054cd: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x18;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v6645;

    // 0x1426054f5: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t439;
    *(uint8_t*)0x7fff001fee26 = t440;
    *(uint8_t*)0x7fff001fee25 = t441;
    *(uint8_t*)0x7fff001fee24 = t442;
    *(uint8_t*)0x7fff001fee23 = t443;
    *(uint8_t*)0x7fff001fee22 = t444;
    *(uint8_t*)0x7fff001fee21 = t445;
    *(uint64_t*)0x7fff001fee20 = v6705;

    // 0x142605501: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v6732;

    // 0x14260551b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6769;

    // 0x142605533: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6808;

    // 0x14260553a: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6641;

    // 0x142605552: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6855;

    // 0x142605574: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6905;

    // 0x142605582: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6925;

    // 0x142605599: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426055a2: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426055a5: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0xc;
    *(uint8_t*)0x7fff001fed29 = 0x87;
    *(uint64_t*)0x7fff001fed28 = v6901;

    // 0x1426055b7: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6974;

    // 0x1426055e2: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426055f4: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142605641: cmp qword ptr [rbp - 0x70], rdi
    *(bytes<0>*)<sym> = v6608;

    // 0x142605648: cmp rsi, rdi
    *(bytes<0>*)<sym> = v6837;

    // 0x142605662: mov dword ptr [rbp - 0x9c], r10d
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x142605670: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14260567e: cmp r13d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426056ae: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7;
    *(uint8_t*)0x7fff001fedbc = 0xe0;
    *(uint8_t*)0x7fff001fedbb = 0x1b;
    *(uint8_t*)0x7fff001fedba = 0xc8;
    *(uint8_t*)0x7fff001fedb9 = 0x39;
    *(uint64_t*)0x7fff001fedb8 = v7424;

    // 0x1426056ce: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t446;
    *(uint8_t*)0x7fff001fedfe = t447;
    *(uint8_t*)0x7fff001fedfd = t448;
    *(uint8_t*)0x7fff001fedfc = t449;
    *(uint8_t*)0x7fff001fedfb = t450;
    *(uint8_t*)0x7fff001fedfa = t451;
    *(uint8_t*)0x7fff001fedf9 = t452;
    *(uint64_t*)0x7fff001fedf8 = v7482;

    // 0x1426056f7: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7524;

    // 0x142605715: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xdb;
    *(uint8_t*)0x7fff001fedc6 = 0xe5;
    *(uint8_t*)0x7fff001fedc5 = 0xe;
    *(uint8_t*)0x7fff001fedc4 = 0x27;
    *(uint8_t*)0x7fff001fedc3 = 0x56;
    *(uint8_t*)0x7fff001fedc2 = 0xcb;
    *(uint8_t*)0x7fff001fedc1 = 0xf;
    *(uint64_t*)0x7fff001fedc0 = v7554;

    // 0x14260576d: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t453;
    *(uint8_t*)0x7fff001feda6 = t454;
    *(uint8_t*)0x7fff001feda5 = t455;
    *(uint8_t*)0x7fff001feda4 = t456;
    *(uint8_t*)0x7fff001feda3 = t457;
    *(uint8_t*)0x7fff001feda2 = t458;
    *(uint8_t*)0x7fff001feda1 = t459;
    *(uint64_t*)0x7fff001feda0 = v7697;

    // 0x14260577d: mov eax, esi
    *(bytes<0>*)<sym> = t460;

    // 0x14260577f: and eax, ecx
    *(bytes<0>*)<sym> = t461;

    // 0x142605781: add eax, eax
    *(bytes<0>*)<sym> = t462;

    // 0x142605783: lea edx, [rsi + rcx]
    *(bytes<0>*)<sym> = t463;

    // 0x14260578b: and edx, edi
    *(bytes<0>*)<sym> = t464;

    // 0x14260578d: neg eax
    *(bytes<0>*)<sym> = t465;

    // 0x14260578f: lea r8d, [rsi + rax]
    *(bytes<0>*)<sym> = t466;

    // 0x142605793: add r8d, 0xbe5072
    *(bytes<0>*)<sym> = t467;

    // 0x14260579a: and r8d, edi
    *(bytes<0>*)<sym> = t468;

    // 0x1426057ab: and eax, 0x14d84ae
    *(bytes<0>*)<sym> = t469;

    // 0x1426057b2: cmp edx, ecx
    *(bytes<0>*)<sym> = t470;

    // 0x1426057b9: cmp r8d, edx
    *(bytes<0>*)<sym> = t471;

    // 0x1426057bf: add edi, ebx
    *(bytes<0>*)<sym> = t472;

    // 0x1426057c7: lea r9d, [rdi + r14]
    *(bytes<0>*)<sym> = t473;

    // 0x1426057ce: sub r9d, eax
    *(bytes<0>*)<sym> = t474;

    // 0x1426057d1: sub r9d, ecx
    *(bytes<0>*)<sym> = t475;

    // 0x1426057e4: and edx, r9d
    *(bytes<0>*)<sym> = t476;

    // 0x1426057e7: and r11d, r9d
    *(bytes<0>*)<sym> = t477;

    // 0x1426057f5: and esi, 0x379f
    *(bytes<0>*)<sym> = t478;

    // 0x1426057fe: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = t479;

    // 0x142605808: and r9d, ebx
    *(bytes<0>*)<sym> = t480;

    // 0x14260580d: cmp edx, r14d
    *(bytes<0>*)<sym> = t481;

    // 0x142605814: or edi, r9d
    *(bytes<0>*)<sym> = t482;

    // 0x142605817: or eax, ecx
    *(bytes<0>*)<sym> = t483;

    // 0x142605819: neg eax
    *(bytes<0>*)<sym> = t484;

    // 0x14260581d: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = t485;

    // 0x142605825: and ebx, ecx
    *(bytes<0>*)<sym> = t486;

    // 0x142605829: cmp r11d, edx
    *(bytes<0>*)<sym> = t487;

    // 0x14260582f: or eax, ebx
    *(bytes<0>*)<sym> = t488;

    // 0x142605831: add eax, esi
    *(bytes<0>*)<sym> = t489;

    // 0x142605833: add edi, r10d
    *(bytes<0>*)<sym> = t490;

    // 0x142605836: sub edi, eax
    *(bytes<0>*)<sym> = t491;

    // 0x142605838: add edi, 0x3bcf
    *(bytes<0>*)<sym> = t492;

    // 0x142605852: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t493;
    *(uint8_t*)0x7fff001fee0e = t494;
    *(uint8_t*)0x7fff001fee0d = t495;
    *(uint8_t*)0x7fff001fee0c = t496;
    *(uint8_t*)0x7fff001fee0b = t497;
    *(uint8_t*)0x7fff001fee0a = t498;
    *(uint8_t*)0x7fff001fee09 = t499;
    *(uint64_t*)0x7fff001fee08 = v8101;

    // 0x14260589c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8196;

    // 0x142605914: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x1;

    // 0x14260592c: test ebx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x1fffffe;

    // 0x14260593c: cmp edi, r9d
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x142605946: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x2;

    // 0x1426059a2: mov ebx, r10d
    *(bytes<0>*)<sym> = t500;

    // 0x1426059a5: or ebx, esi
    *(bytes<0>*)<sym> = t501;

    // 0x1426059a7: cmp r8, r9
    *(bytes<0>*)<sym> = t502;

    // 0x1426059aa: adc r10d, esi
    *(bytes<0>*)<sym> = t503;

    // 0x1426059b0: cmp r8, rdx
    *(bytes<0>*)<sym> = t504;

    // 0x1426059b3: sbb r10d, ebx
    *(bytes<0>*)<sym> = t505;

    // 0x142605a52: cmp r13d, r9d
    *(bytes<0>*)<sym> = 0x1;

    // 0x142605a6a: cmp r10d, esi
    *(bytes<0>*)<sym> = 0xfffffed0;

    // 0x142605a7a: test r8d, 0x7ffff9
    *(bytes<0>*)<sym> = 0x7ffed0;

    // 0x142605a8b: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x8;

    // 0x142605ab9: mov qword ptr [r10 + r8], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xb5;
    *(uint64_t*)0x7fff001ff008 = v8927;

    // 0x142605b1c: mov qword ptr [rax], r8
    *(uint8_t*)0x7fff001fee47 = t506;
    *(uint8_t*)0x7fff001fee46 = t507;
    *(uint8_t*)0x7fff001fee45 = t508;
    *(uint8_t*)0x7fff001fee44 = t509;
    *(uint8_t*)0x7fff001fee43 = t510;
    *(uint8_t*)0x7fff001fee42 = t511;
    *(uint8_t*)0x7fff001fee41 = t512;
    *(uint64_t*)0x7fff001fee40 = v9059;

    // 0x142605b23: mov qword ptr [rax + 8], r8
    *(uint8_t*)0x7fff001fee4f = t513;
    *(uint8_t*)0x7fff001fee4e = t514;
    *(uint8_t*)0x7fff001fee4d = t515;
    *(uint8_t*)0x7fff001fee4c = t516;
    *(uint8_t*)0x7fff001fee4b = t517;
    *(uint8_t*)0x7fff001fee4a = t518;
    *(uint8_t*)0x7fff001fee49 = t519;
    *(uint64_t*)0x7fff001fee48 = v9072;

    // 0x142605b2e: mov qword ptr [rax + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t520;
    *(uint8_t*)0x7fff001fee76 = t521;
    *(uint8_t*)0x7fff001fee75 = t522;
    *(uint8_t*)0x7fff001fee74 = t523;
    *(uint8_t*)0x7fff001fee73 = t524;
    *(uint8_t*)0x7fff001fee72 = t525;
    *(uint8_t*)0x7fff001fee71 = t526;
    *(uint64_t*)0x7fff001fee70 = v9085;

    // 0x142605b32: mov qword ptr [rax + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t527;
    *(uint8_t*)0x7fff001fee8e = t528;
    *(uint8_t*)0x7fff001fee8d = t529;
    *(uint8_t*)0x7fff001fee8c = t530;
    *(uint8_t*)0x7fff001fee8b = t531;
    *(uint8_t*)0x7fff001fee8a = t532;
    *(uint8_t*)0x7fff001fee89 = t533;
    *(uint64_t*)0x7fff001fee88 = v8226;

    // 0x142605b36: mov qword ptr [rax + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t534;
    *(uint8_t*)0x7fff001fef2e = t535;
    *(uint8_t*)0x7fff001fef2d = t536;
    *(uint8_t*)0x7fff001fef2c = t537;
    *(uint8_t*)0x7fff001fef2b = t538;
    *(uint8_t*)0x7fff001fef2a = t539;
    *(uint8_t*)0x7fff001fef29 = t540;
    *(uint64_t*)0x7fff001fef28 = v9018;

    // 0x142605b60: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t541;
    *(uint8_t*)0x7fff001fee26 = t542;
    *(uint8_t*)0x7fff001fee25 = t543;
    *(uint8_t*)0x7fff001fee24 = t544;
    *(uint8_t*)0x7fff001fee23 = t545;
    *(uint8_t*)0x7fff001fee22 = t546;
    *(uint8_t*)0x7fff001fee21 = t547;
    *(uint64_t*)0x7fff001fee20 = v9145;

    // 0x142605bbb: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t548;
    *(uint8_t*)0x7fff001fed9e = t549;
    *(uint8_t*)0x7fff001fed9d = t550;
    *(uint8_t*)0x7fff001fed9c = t551;
    *(uint8_t*)0x7fff001fed9b = t552;
    *(uint8_t*)0x7fff001fed9a = t553;
    *(uint8_t*)0x7fff001fed99 = t554;
    *(uint64_t*)0x7fff001fed98 = v9232;

    // 0x142605bd7: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t555;
    *(uint8_t*)0x7fff001fee0e = t556;
    *(uint8_t*)0x7fff001fee0d = t557;
    *(uint8_t*)0x7fff001fee0c = t558;
    *(uint8_t*)0x7fff001fee0b = t559;
    *(uint8_t*)0x7fff001fee0a = t560;
    *(uint8_t*)0x7fff001fee09 = t561;
    *(uint64_t*)0x7fff001fee08 = v9263;

    // 0x142605be6: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x66;
    *(uint8_t*)0x7fff001fedce = 0xbc;
    *(uint8_t*)0x7fff001fedcd = 0x37;
    *(uint8_t*)0x7fff001fedcc = 0x9f;
    *(uint8_t*)0x7fff001fedcb = 0xc9;
    *(uint8_t*)0x7fff001fedca = 0xf1;
    *(uint8_t*)0x7fff001fedc9 = 0xa7;
    *(uint64_t*)0x7fff001fedc8 = v9286;

    // 0x142605c2c: movzx eax, bl
    *(bytes<0>*)<sym> = t562;
    *(bytes<0>*)<sym> = t563;

    // 0x142605c68: mov qword ptr [rdi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t564;
    *(uint8_t*)0x7fff001fef36 = t565;
    *(uint8_t*)0x7fff001fef35 = t566;
    *(uint8_t*)0x7fff001fef34 = t567;
    *(uint8_t*)0x7fff001fef33 = t568;
    *(uint8_t*)0x7fff001fef32 = t569;
    *(uint8_t*)0x7fff001fef31 = t570;
    *(uint64_t*)0x7fff001fef30 = v9443;

    // 0x142605c9f: mov qword ptr [rdi + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t571;
    *(uint8_t*)0x7fff001fef46 = t572;
    *(uint8_t*)0x7fff001fef45 = t573;
    *(uint8_t*)0x7fff001fef44 = t574;
    *(uint8_t*)0x7fff001fef43 = t575;
    *(uint8_t*)0x7fff001fef42 = t576;
    *(uint8_t*)0x7fff001fef41 = t577;
    *(uint64_t*)0x7fff001fef40 = v9534;

    // 0x142605cbc: mov qword ptr [rdi + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t578;
    *(uint8_t*)0x7fff001fef66 = t579;
    *(uint8_t*)0x7fff001fef65 = t580;
    *(uint8_t*)0x7fff001fef64 = t581;
    *(uint8_t*)0x7fff001fef63 = t582;
    *(uint8_t*)0x7fff001fef62 = t583;
    *(uint8_t*)0x7fff001fef61 = t584;
    *(uint64_t*)0x7fff001fef60 = v9583;

    // 0x142605ceb: mov qword ptr [rdi + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = t585;
    *(uint8_t*)0x7fff001fefb6 = t586;
    *(uint8_t*)0x7fff001fefb5 = t587;
    *(uint8_t*)0x7fff001fefb4 = t588;
    *(uint8_t*)0x7fff001fefb3 = t589;
    *(uint8_t*)0x7fff001fefb2 = t590;
    *(uint8_t*)0x7fff001fefb1 = t591;
    *(uint64_t*)0x7fff001fefb0 = v9662;

    // 0x142605d0a: mov qword ptr [rdi + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9691;

    // 0x1403f9c13: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x9c;
    *(uint64_t*)0x7fff001fee38 = 0x1403f9c18;

    // 0x1403f9c20: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x9c;
    *(uint64_t*)0x7fff001feff8 = 0x1403f9c24;

    // 0x14000b5aa: push r14
    *(uint8_t*)0x7fff001feff7 = t592;
    *(uint8_t*)0x7fff001feff6 = t593;
    *(uint8_t*)0x7fff001feff5 = t594;
    *(uint8_t*)0x7fff001feff4 = t595;
    *(uint8_t*)0x7fff001feff3 = t596;
    *(uint8_t*)0x7fff001feff2 = t597;
    *(uint8_t*)0x7fff001feff1 = t598;
    *(uint64_t*)0x7fff001feff0 = v9888;

    // 0x14000b5ac: push rsi
    *(uint8_t*)0x7fff001fefef = t599;
    *(uint8_t*)0x7fff001fefee = t600;
    *(uint8_t*)0x7fff001fefed = t601;
    *(uint8_t*)0x7fff001fefec = t602;
    *(uint8_t*)0x7fff001fefeb = t603;
    *(uint8_t*)0x7fff001fefea = t604;
    *(uint8_t*)0x7fff001fefe9 = t605;
    *(uint64_t*)0x7fff001fefe8 = v9896;

    // 0x14000b5ad: push rdi
    *(uint8_t*)0x7fff001fefe7 = t606;
    *(uint8_t*)0x7fff001fefe6 = t607;
    *(uint8_t*)0x7fff001fefe5 = t608;
    *(uint8_t*)0x7fff001fefe4 = t609;
    *(uint8_t*)0x7fff001fefe3 = t610;
    *(uint8_t*)0x7fff001fefe2 = t611;
    *(uint8_t*)0x7fff001fefe1 = t612;
    *(uint64_t*)0x7fff001fefe0 = v9928;

    // 0x14000b5ae: push rbx
    *(uint8_t*)0x7fff001fefdf = t613;
    *(uint8_t*)0x7fff001fefde = t614;
    *(uint8_t*)0x7fff001fefdd = t615;
    *(uint8_t*)0x7fff001fefdc = t616;
    *(uint8_t*)0x7fff001fefdb = t617;
    *(uint8_t*)0x7fff001fefda = t618;
    *(uint8_t*)0x7fff001fefd9 = t619;
    *(uint64_t*)0x7fff001fefd8 = v9926;

    // 0x14000b5f6: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001ff087 = t620;
    *(uint8_t*)0x7fff001ff086 = t621;
    *(uint8_t*)0x7fff001ff085 = t622;
    *(uint8_t*)0x7fff001ff084 = t623;
    *(uint8_t*)0x7fff001ff083 = t624;
    *(uint8_t*)0x7fff001ff082 = t625;
    *(uint8_t*)0x7fff001ff081 = t626;
    *(uint64_t*)0x7fff001ff080 = v10074;

    // 0x14000b631: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0xb6;
    *(uint64_t*)0x7fff001fefa8 = 0x14000b633;

    // 0xcac9d88e3044ad30: add byte ptr [rax], al
    *(uint8_t*)0xcac9d88e3044ad30 = t627;
    *(uint8_t*)0xcac9d88e3044ad30 = t627;

    // 0xcac9d88e3044ad32: add byte ptr [rax], al
    *(uint8_t*)0xcac9d88e3044ad30 = t628;
    *(uint8_t*)0xcac9d88e3044ad30 = t628;

    // 0xcac9d88e3044ad34: add byte ptr [rax], al
    *(uint8_t*)0xcac9d88e3044ad30 = t629;
    *(uint8_t*)0xcac9d88e3044ad30 = t629;

    // 0xcac9d88e3044ad36: add byte ptr [rax], al
    *(uint8_t*)0xcac9d88e3044ad30 = t630;
    *(uint8_t*)0xcac9d88e3044ad30 = t630;

    // 0xcac9d88e3044ad38: add byte ptr [rax], al
    *(uint8_t*)0xcac9d88e3044ad30 = t631;
    *(uint8_t*)0xcac9d88e3044ad30 = t631;

    // 0xcac9d88e3044ad3a: add byte ptr [rax], al
    *(uint8_t*)0xcac9d88e3044ad30 = t632;
    *(uint8_t*)0xcac9d88e3044ad30 = t632;

    // 0xcac9d88e3044ad3c: add byte ptr [rax], al
    *(uint8_t*)0xcac9d88e3044ad30 = t633;
    *(uint8_t*)0xcac9d88e3044ad30 = t633;

    // 0xcac9d88e3044ad3e: add byte ptr [rax], al
    *(uint8_t*)0xcac9d88e3044ad30 = t634;
    *(uint8_t*)0xcac9d88e3044ad30 = t634;

    // 0xcac9d88e3044ad40: add byte ptr [rax], al
    *(uint8_t*)0xcac9d88e3044ad30 = t635;
    *(uint8_t*)0xcac9d88e3044ad30 = t635;

    // 0xcac9d88e3044ad42: add byte ptr [rax], al
    *(uint8_t*)0xcac9d88e3044ad30 = t636;
    *(uint8_t*)0xcac9d88e3044ad30 = t636;

    // 0xcac9d88e3044ad44: add byte ptr [rax], al
    *(uint8_t*)0xcac9d88e3044ad30 = t637;
    *(uint8_t*)0xcac9d88e3044ad30 = t637;

    // 0xcac9d88e3044ad46: add byte ptr [rax], al
    *(uint8_t*)0xcac9d88e3044ad30 = t638;
    *(uint8_t*)0xcac9d88e3044ad30 = t638;

    // 0xcac9d88e3044ad48: add byte ptr [rax], al
    *(uint8_t*)0xcac9d88e3044ad30 = t639;
    *(uint8_t*)0xcac9d88e3044ad30 = t639;

    // 0xcac9d88e3044ad4a: add byte ptr [rax], al
    *(uint8_t*)0xcac9d88e3044ad30 = t640;
    *(uint8_t*)0xcac9d88e3044ad30 = t640;

    // 0xcac9d88e3044ad4c: add byte ptr [rax], al
    *(uint8_t*)0xcac9d88e3044ad30 = t641;
    *(uint8_t*)0xcac9d88e3044ad30 = t641;

    // 0xcac9d88e3044ad4e: add byte ptr [rax], al
    *(uint8_t*)0xcac9d88e3044ad30 = t642;
    *(uint8_t*)0xcac9d88e3044ad30 = t642;

    // 0xcac9d88e3044ad50: add byte ptr [rax], al
    *(uint8_t*)0xcac9d88e3044ad30 = t643;
    *(uint8_t*)0xcac9d88e3044ad30 = t643;

    // 0xcac9d88e3044ad52: add byte ptr [rax], al
    *(uint8_t*)0xcac9d88e3044ad30 = t644;
    *(uint8_t*)0xcac9d88e3044ad30 = t644;

    // 0xcac9d88e3044ad54: add byte ptr [rax], al
    *(uint8_t*)0xcac9d88e3044ad30 = t645;
    *(uint8_t*)0xcac9d88e3044ad30 = t645;

    // 0xcac9d88e3044ad56: add byte ptr [rax], al
    *(uint8_t*)0xcac9d88e3044ad30 = t646;
    *(uint8_t*)0xcac9d88e3044ad30 = t646;

    // 0xcac9d88e3044ad58: add byte ptr [rax], al
    *(uint8_t*)0xcac9d88e3044ad30 = t647;
    *(uint8_t*)0xcac9d88e3044ad30 = t647;

    // 0xcac9d88e3044ad5a: add byte ptr [rax], al
    *(uint8_t*)0xcac9d88e3044ad30 = t648;
    *(uint8_t*)0xcac9d88e3044ad30 = t648;

    // 0xcac9d88e3044ad5c: add byte ptr [rax], al
    *(uint8_t*)0xcac9d88e3044ad30 = t649;
    *(uint8_t*)0xcac9d88e3044ad30 = t649;

    // 0xcac9d88e3044ad5e: add byte ptr [rax], al
    *(uint8_t*)0xcac9d88e3044ad30 = t650;
    *(uint8_t*)0xcac9d88e3044ad30 = t650;

    // 0xcac9d88e3044ad60: add byte ptr [rax], al
    *(uint8_t*)0xcac9d88e3044ad30 = t651;
    *(uint8_t*)0xcac9d88e3044ad30 = t651;

    // 0xcac9d88e3044ad62: add byte ptr [rax], al
    *(uint8_t*)0xcac9d88e3044ad30 = t652;
    *(uint8_t*)0xcac9d88e3044ad30 = t652;

    // 0xcac9d88e3044ad64: add byte ptr [rax], al
    *(uint8_t*)0xcac9d88e3044ad30 = t653;
    *(uint8_t*)0xcac9d88e3044ad30 = t653;

    // 0xcac9d88e3044ad66: add byte ptr [rax], al
    *(uint8_t*)0xcac9d88e3044ad30 = t654;
    *(uint8_t*)0xcac9d88e3044ad30 = t654;

    // 0xcac9d88e3044ad68: add byte ptr [rax], al
    *(uint8_t*)0xcac9d88e3044ad30 = t655;
    *(uint8_t*)0xcac9d88e3044ad30 = t655;

    // 0xcac9d88e3044ad6a: add byte ptr [rax], al
    *(uint8_t*)0xcac9d88e3044ad30 = t656;
    *(uint8_t*)0xcac9d88e3044ad30 = t656;

    // 0xcac9d88e3044ad6c: add byte ptr [rax], al
    *(uint8_t*)0xcac9d88e3044ad30 = t657;
    *(uint8_t*)0xcac9d88e3044ad30 = t657;

    // 0xcac9d88e3044ad6e: add byte ptr [rax], al
    *(uint8_t*)0xcac9d88e3044ad30 = t658;
    *(uint8_t*)0xcac9d88e3044ad30 = t658;

    // 0xcac9d88e3044ad70: add byte ptr [rax], al
    *(uint8_t*)0xcac9d88e3044ad30 = t659;
    *(uint8_t*)0xcac9d88e3044ad30 = t659;

    // 0xcac9d88e3044ad72: add byte ptr [rax], al
    *(uint8_t*)0xcac9d88e3044ad30 = t660;
    *(uint8_t*)0xcac9d88e3044ad30 = t660;

    // 0xcac9d88e3044ad74: add byte ptr [rax], al
    *(uint8_t*)0xcac9d88e3044ad30 = t661;
    *(uint8_t*)0xcac9d88e3044ad30 = t661;

    // 0xcac9d88e3044ad76: add byte ptr [rax], al
    *(uint8_t*)0xcac9d88e3044ad30 = t662;
    *(uint8_t*)0xcac9d88e3044ad30 = t662;

    // 0xcac9d88e3044ad78: add byte ptr [rax], al
    *(uint8_t*)0xcac9d88e3044ad30 = t663;
    *(uint8_t*)0xcac9d88e3044ad30 = t663;

    // 0xcac9d88e3044ad7a: add byte ptr [rax], al
    *(uint8_t*)0xcac9d88e3044ad30 = t664;
    *(uint8_t*)0xcac9d88e3044ad30 = t664;

    // 0xcac9d88e3044ad7c: add byte ptr [rax], al
    *(uint8_t*)0xcac9d88e3044ad30 = t665;
    *(uint8_t*)0xcac9d88e3044ad30 = t665;

    // 0xcac9d88e3044ad7e: add byte ptr [rax], al
    *(uint8_t*)0xcac9d88e3044ad30 = t666;
    *(uint8_t*)0xcac9d88e3044ad30 = t666;

    // 0xcac9d88e3044ad80: add byte ptr [rax], al
    *(uint8_t*)0xcac9d88e3044ad30 = t667;
    *(uint8_t*)0xcac9d88e3044ad30 = t667;
```
