# Devirtualized pseudocode — chain driver_1403ffec9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ffec9` |
| seed | `0xb481b982fa3e8d86` |
| insns_emulated | `3447` |
| expected_insns | `849` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x13d0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 808 |
| raw mem_writes | 6134 |
| stmts after lifting | 1954 |
| constant-only writes before fold | 959 |
| constant-only writes after fold  | 959 |
| byte-stores coalesced | 103 |
| stmts killed by DCE | 454 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.27 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x13d2
```

## CSE common sub-expressions

```
    t1 = (v3090 >> 0x21)
    t2 = (v3135 & v3092)
    t3 = (v3545 & v3620)
    t4 = (v3636 >> 0x23)
    t5 = (v3524 >> 0x22)
    t6 = zext<?>(v3739)
    t7 = (v3547 & v3620)
    t8 = (v3771 << 0x23)
    t9 = (v3779 | v3756)
   t10 = (v3786 - v3804)
   t11 = (v3806 - v3616)
   t12 = (v3832 + v3822)
   t13 = (v3861 ^ v3859)
   t14 = (v3863 * v3859)
   t15 = (v3874 >> 0x3c)
   t16 = (v3883 >> 0x20)
   t17 = (v3885 >> (zext<64>(extract<7:0>(v3876)) & 0x3f))
   t18 = (v3892 ^ v3870)
   t19 = (v3910 ^ v3908)
   t20 = (v3912 * v3908)
   t21 = (v3923 >> 0x3c)
   t22 = (v3932 >> 0x20)
   t23 = (v3934 >> (zext<64>(extract<7:0>(v3925)) & 0x3f))
   t24 = (v3906 * v3859)
   t25 = (v3941 ^ v3919)
   t26 = (v3952 * v3908)
   t27 = (v3959 ^ v3948)
   t28 = (v3972 ^ v3963)
   t29 = concat(0x0, ((v3986 == 0) ? 0x1 : 0x0))
   t30 = (v4003 ^ v4001)
   t31 = (v4005 * v4001)
   t32 = (v4016 >> 0x3c)
   t33 = (v4025 >> 0x20)
   t34 = (v4027 >> (zext<64>(extract<7:0>(v4018)) & 0x3f))
   t35 = (v4034 ^ v4012)
   t36 = (v4041 * v4001)
   t37 = (v4048 ^ v3970)
   t38 = (v4070 ^ v4052)
   t39 = concat(0x0, ((v4084 == 0) ? 0x1 : 0x0))
   t40 = (v4079 | v3981)
   t41 = concat(0x0, ((v4100 == 1) ? 0x1 : 0x0))
   t42 = (v4106 ^ v4104)
   t43 = (v4108 * v4104)
   t44 = (v4119 >> 0x3c)
   t45 = (v4128 >> 0x20)
   t46 = (v4130 >> (zext<64>(extract<7:0>(v4121)) & 0x3f))
   t47 = (v4137 ^ v4115)
   t48 = (v4144 * v4104)
   t49 = (v4151 ^ v3970)
   t50 = concat(0x0, ((v4177 == 0) ? 0x1 : 0x0))
   t51 = concat(0x0, ((v4177 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v4185)
   t53 = (v4208 ^ v4206)
   t54 = (v4212 * v4206)
   t55 = (v4223 >> 0x3c)
   t56 = (v4232 >> 0x20)
   t57 = (v4234 >> (zext<64>(extract<7:0>(v4225)) & 0x3f))
   t58 = (v4250 ^ v4248)
   t59 = (v4252 * v4248)
   t60 = (v4263 >> 0x3c)
   t61 = (v4272 >> 0x20)
   t62 = (v4274 >> (zext<64>(extract<7:0>(v4265)) & 0x3f))
   t63 = (v4241 ^ v4219)
   t64 = (v4288 * v4206)
   t65 = (v4281 ^ v4259)
   t66 = (v4299 * v4248)
   t67 = (v4295 ^ v4306)
   t68 = (v4317 ^ v4310)
   t69 = (v4339 ^ v4326)
   t70 = (v4341 * v4326)
   t71 = (v4352 >> 0x3c)
   t72 = (v4361 >> 0x20)
   t73 = (v4363 >> (zext<64>(extract<7:0>(v4354)) & 0x3f))
   t74 = (v4370 ^ v4348)
   t75 = (v4377 * v4326)
   t76 = (v4384 ^ v4306)
   t77 = (v4406 ^ v4388)
   t78 = (v4408 | v4319)
   t79 = concat(extract<63:8>(v4348), ((v4437 == 1) ? 0x1 : 0x0))
   t80 = (v4454 ^ v4452)
   t81 = (v4456 * v4452)
   t82 = (v4467 >> 0x3c)
   t83 = (v4476 >> 0x20)
   t84 = (v4478 >> (zext<64>(extract<7:0>(v4469)) & 0x3f))
   t85 = concat(extract<63:8>(v4348), (((v4437 == 1) ? 0x1 : 0x0) & 0x1))
   t86 = (v4485 ^ v4463)
   t87 = (v4499 * v4452)
   t88 = (v4506 ^ v4306)
   t89 = (v4517 ^ v4510)
   t90 = concat(0x0, ((v4531 == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v4591)
   t92 = zext<?>(v4594)
   t93 = (v5204 | v4179)
   t94 = (v4086 | v5206)
   t95 = (v5213 | v5253)
   t96 = (v5255 | v5222)
   t97 = (v5315 | v5275)
   t98 = (v5329 * v5322)
   t99 = (v5335 + v5331)
  t100 = (v5345 * v5322)
  t101 = (v5351 + v5347)
  t102 = (v5337 * v2050)
  t103 = (v5353 * v2051)
  t104 = (v5393 * v5406)
  t105 = (v5408 + v2049)
  t106 = (v3857 ^ v5431)
  t107 = (v5433 * v5431)
  t108 = (v5444 >> 0x3c)
  t109 = (v5453 >> 0x20)
  t110 = (v5455 >> (zext<64>(extract<7:0>(v5446)) & 0x3f))
  t111 = (v5462 ^ v5440)
  t112 = (v5536 * v5538)
  t113 = (v5275 | v5313)
  t114 = (v5555 * v5538)
  t115 = (v5577 * v5538)
  t116 = (v5594 * v5538)
  t117 = (v5538 ^ v5600)
  t118 = (v5602 * v5600)
  t119 = (v5613 >> 0x3c)
  t120 = (v5622 >> 0x20)
  t121 = (v5624 >> (zext<64>(extract<7:0>(v5615)) & 0x3f))
  t122 = (v5527 * v5431)
  t123 = (v5638 ^ v3970)
  t124 = (v5631 ^ v5609)
  t125 = (v5660 * v5600)
  t126 = (v5667 ^ v4306)
  t127 = (v5678 + v5642)
  t128 = (v5680 * v5688)
  t129 = (v5694 - v5690)
  t130 = (v5704 + v5690)
  t131 = (v5716 - v5708)
  t132 = (v5726 + v5718)
  t133 = (v5728 * v5313)
  t134 = (v5736 + v5708)
  t135 = (v5750 * v5688)
  t136 = (v5775 * v5752)
  t137 = (v5777 - v5748)
  t138 = (v5878 - v5740)
  t139 = (v5892 - v5740)
  t140 = (v5894 - v5888)
  t141 = (v5950 + v5902)
  t142 = (v5982 + v5740)
  t143 = (v5992 - v5740)
  t144 = (v5994 - v5888)
  t145 = (v6018 - v5984)
  t146 = (v6020 + 0x6d67e)
  t147 = (v6048 + v6040)
  t148 = (v5984 + v5471)
  t149 = (v6066 + v6078)
  t150 = (v5688 * v6096)
  t151 = (v6102 * v6098)
  t152 = (v6108 * v6098)
  t153 = (v6104 - v6096)
  t154 = (v6122 + v6114)
  t155 = (v6132 + v6114)
  t156 = (v6114 + v3032)
  t157 = (v6110 + v6096)
  t158 = (v6150 + v6160)
  t159 = (v6124 - v6160)
  t160 = (v6134 - v6160)
  t161 = (v6172 * v6190)
  t162 = (v6164 + v6192)
  t163 = (v6180 - v6192)
  t164 = (v6188 - v6192)
  t165 = (v6196 + v6222)
  t166 = (v6212 - v6222)
  t167 = (v6267 * v5752)
  t168 = (v6269 + v3358)
  t169 = (v6281 | v6158)
  t170 = (v5789 * v6283)
  t171 = (v6273 + v6290)
  t172 = (v3786 + v5781)
  t173 = (v6302 - v6290)
  t174 = (v5814 - v6290)
  t175 = (v6294 + v6320)
  t176 = (v6312 - v6320)
  t177 = (v6354 * v6356)
  t178 = (v6358 + v5540)
  t179 = (v6356 * v6370)
  t180 = (v6376 + v6372)
  t181 = (v5596 + v6372)
  t182 = (v6432 * v6434)
  t183 = (v6451 | v4432)
  t184 = concat(extract<63:8>(v6499), ((v6458 == 0) ? 0x1 : 0x0))
  t185 = concat(extract<63:8>(v6499), (((v6458 == 0) ? 0x1 : 0x0) & 0x40))
  t186 = zext<?>(v6558)
  t187 = (v6550 | v6559)
  t188 = (v6570 * v6434)
  t189 = (v6577 * v6561)
  t190 = (v6581 + v6436)
  t191 = (v6561 * v5412)
  t192 = (v6604 + v6436)
  t193 = (v5671 - v6627)
  t194 = (v6637 + v6629)
  t195 = (v6639 * v6647)
  t196 = (v6627 + v6649)
  t197 = (v5871 - v6653)
  t198 = (v6663 + v6655)
  t199 = (v6679 - v6653)
  t200 = (v5971 - v6653)
  t201 = (v6727 + v6719)
  t202 = (v6737 + v5471)
  t203 = (v6739 + v6649)
  t204 = (v6771 + v6763)
  t205 = (v6806 * v6810)
  t206 = (v6816 + v6812)
  t207 = (v6812 - v6826)
  t208 = (v6830 + v6838)
  t209 = (v6840 + 0x56f51)
  t210 = (v6842 * v6647)
  t211 = (v6830 - v6850)
  t212 = (v6862 + v6854)
  t213 = (v6854 - v6872)
  t214 = (v6884 + v6876)
  t215 = (v6808 * v6898)
  t216 = (v6898 + v6904)
  t217 = (v6934 + v6932)
  t218 = (v6900 + v3338)
  t219 = (v6948 + v6826)
  t220 = (v6956 + v6850)
  t221 = (v6964 + v6872)
  t222 = (v7004 + v6996)
  t223 = (v7006 + v6088)
  t224 = extract<63:56>(v2048)
  t225 = extract<55:48>(v2048)
  t226 = extract<47:40>(v2048)
  t227 = extract<39:32>(v2048)
  t228 = extract<31:24>(v2048)
  t229 = extract<23:16>(v2048)
  t230 = extract<15:8>(v2048)
  t231 = extract<63:56>(v2050)
  t232 = extract<55:48>(v2050)
  t233 = extract<47:40>(v2050)
  t234 = extract<39:32>(v2050)
  t235 = extract<31:24>(v2050)
  t236 = extract<23:16>(v2050)
  t237 = extract<15:8>(v2050)
  t238 = extract<63:56>(v2054)
  t239 = extract<55:48>(v2054)
  t240 = extract<47:40>(v2054)
  t241 = extract<39:32>(v2054)
  t242 = extract<31:24>(v2054)
  t243 = extract<23:16>(v2054)
  t244 = extract<15:8>(v2054)
  t245 = extract<63:56>(v2058)
  t246 = extract<55:48>(v2058)
  t247 = extract<47:40>(v2058)
  t248 = extract<39:32>(v2058)
  t249 = extract<31:24>(v2058)
  t250 = extract<23:16>(v2058)
  t251 = extract<15:8>(v2058)
  t252 = extract<63:56>(v2056)
  t253 = extract<55:48>(v2056)
  t254 = extract<47:40>(v2056)
  t255 = extract<39:32>(v2056)
  t256 = extract<31:24>(v2056)
  t257 = extract<23:16>(v2056)
  t258 = extract<15:8>(v2056)
  t259 = extract<63:56>(v2051)
  t260 = extract<55:48>(v2051)
  t261 = extract<47:40>(v2051)
  t262 = extract<39:32>(v2051)
  t263 = extract<31:24>(v2051)
  t264 = extract<23:16>(v2051)
  t265 = extract<15:8>(v2051)
  t266 = extract<63:56>(v2053)
  t267 = extract<55:48>(v2053)
  t268 = extract<47:40>(v2053)
  t269 = extract<39:32>(v2053)
  t270 = extract<31:24>(v2053)
  t271 = extract<23:16>(v2053)
  t272 = extract<15:8>(v2053)
  t273 = extract<63:56>(v2055)
  t274 = extract<55:48>(v2055)
  t275 = extract<47:40>(v2055)
  t276 = extract<39:32>(v2055)
  t277 = extract<31:24>(v2055)
  t278 = extract<23:16>(v2055)
  t279 = extract<15:8>(v2055)
  t280 = extract<63:56>(v2057)
  t281 = extract<55:48>(v2057)
  t282 = extract<47:40>(v2057)
  t283 = extract<39:32>(v2057)
  t284 = extract<31:24>(v2057)
  t285 = extract<23:16>(v2057)
  t286 = extract<15:8>(v2057)
  t287 = extract<63:56>(v2403)
  t288 = extract<55:48>(v2403)
  t289 = extract<47:40>(v2403)
  t290 = extract<39:32>(v2403)
  t291 = extract<31:24>(v2403)
  t292 = extract<23:16>(v2403)
  t293 = extract<15:8>(v2403)
  t294 = extract<63:56>(v2059)
  t295 = extract<55:48>(v2059)
  t296 = extract<47:40>(v2059)
  t297 = extract<39:32>(v2059)
  t298 = extract<31:24>(v2059)
  t299 = extract<23:16>(v2059)
  t300 = extract<15:8>(v2059)
  t301 = extract<63:56>(v2049)
  t302 = extract<55:48>(v2049)
  t303 = extract<47:40>(v2049)
  t304 = extract<39:32>(v2049)
  t305 = extract<31:24>(v2049)
  t306 = extract<23:16>(v2049)
  t307 = extract<15:8>(v2049)
  t308 = extract<63:56>(v3032)
  t309 = extract<55:48>(v3032)
  t310 = extract<47:40>(v3032)
  t311 = extract<39:32>(v3032)
  t312 = extract<31:24>(v3032)
  t313 = extract<23:16>(v3032)
  t314 = extract<15:8>(v3032)
  t315 = (extract<31:0>(v3638) + zext<?>(v3733))
  t316 = extract<63:56>(v3786)
  t317 = extract<55:48>(v3786)
  t318 = extract<47:40>(v3786)
  t319 = extract<39:32>(v3786)
  t320 = extract<31:24>(v3786)
  t321 = extract<23:16>(v3786)
  t322 = extract<15:8>(v3786)
  t323 = extract<63:56>(v3836)
  t324 = extract<55:48>(v3836)
  t325 = extract<47:40>(v3836)
  t326 = extract<39:32>(v3836)
  t327 = extract<31:24>(v3836)
  t328 = extract<23:16>(v3836)
  t329 = extract<15:8>(v3836)
  t330 = extract<63:56>(v3970)
  t331 = extract<55:48>(v3970)
  t332 = extract<47:40>(v3970)
  t333 = extract<39:32>(v3970)
  t334 = extract<31:24>(v3970)
  t335 = extract<23:16>(v3970)
  t336 = extract<15:8>(v3970)
  t337 = (v4155 - v4162)
  t338 = (extract<31:0>(v4183) & extract<31:0>(v4102))
  t339 = extract<63:56>(v4186)
  t340 = extract<55:48>(v4186)
  t341 = extract<47:40>(v4186)
  t342 = extract<39:32>(v4186)
  t343 = extract<31:24>(v4185)
  t344 = extract<23:16>(v4185)
  t345 = extract<15:8>(v4185)
  t346 = extract<63:56>(v4210)
  t347 = extract<55:48>(v4210)
  t348 = extract<47:40>(v4210)
  t349 = extract<39:32>(v4210)
  t350 = extract<31:24>(v4210)
  t351 = extract<23:16>(v4210)
  t352 = extract<15:8>(v4210)
  t353 = extract<63:56>(v4306)
  t354 = extract<55:48>(v4306)
  t355 = extract<47:40>(v4306)
  t356 = extract<39:32>(v4306)
  t357 = extract<31:24>(v4306)
  t358 = extract<23:16>(v4306)
  t359 = extract<15:8>(v4306)
  t360 = extract<63:56>(v4432)
  t361 = extract<55:48>(v4432)
  t362 = extract<47:40>(v4432)
  t363 = extract<39:32>(v4432)
  t364 = extract<31:24>(v4432)
  t365 = extract<23:16>(v4432)
  t366 = extract<15:8>(v4432)
  t367 = extract<63:56>(v4526)
  t368 = extract<55:48>(v4526)
  t369 = extract<47:40>(v4526)
  t370 = extract<39:32>(v4526)
  t371 = extract<31:24>(v4526)
  t372 = extract<23:16>(v4526)
  t373 = extract<15:8>(v4526)
  t374 = (((v4437 == 1) ? 0x1 : 0x0) & 0x1)
  t375 = zext<?>(v4590)
  t376 = (extract<31:0>(v4546) & v4591)
  t377 = extract<63:56>(v4595)
  t378 = extract<55:48>(v4595)
  t379 = extract<47:40>(v4595)
  t380 = extract<39:32>(v4595)
  t381 = extract<31:24>(v4594)
  t382 = extract<23:16>(v4594)
  t383 = extract<15:8>(v4594)
  t384 = extract<63:56>(v5363)
  t385 = extract<55:48>(v5363)
  t386 = extract<47:40>(v5363)
  t387 = extract<39:32>(v5363)
  t388 = extract<31:24>(v5363)
  t389 = extract<23:16>(v5363)
  t390 = extract<15:8>(v5363)
  t391 = extract<63:56>(v5378)
  t392 = extract<55:48>(v5378)
  t393 = extract<47:40>(v5378)
  t394 = extract<39:32>(v5378)
  t395 = extract<31:24>(v5378)
  t396 = extract<23:16>(v5378)
  t397 = extract<15:8>(v5378)
  t398 = extract<63:56>(v5393)
  t399 = extract<55:48>(v5393)
  t400 = extract<47:40>(v5393)
  t401 = extract<39:32>(v5393)
  t402 = extract<31:24>(v5393)
  t403 = extract<23:16>(v5393)
  t404 = extract<15:8>(v5393)
  t405 = extract<63:56>(v5412)
  t406 = extract<55:48>(v5412)
  t407 = extract<47:40>(v5412)
  t408 = extract<39:32>(v5412)
  t409 = extract<31:24>(v5412)
  t410 = extract<23:16>(v5412)
  t411 = extract<15:8>(v5412)
  t412 = extract<63:56>(v5484)
  t413 = extract<55:48>(v5484)
  t414 = extract<47:40>(v5484)
  t415 = extract<39:32>(v5484)
  t416 = extract<31:24>(v5484)
  t417 = extract<23:16>(v5484)
  t418 = extract<15:8>(v5484)
  t419 = extract<63:56>(v5497)
  t420 = extract<55:48>(v5497)
  t421 = extract<47:40>(v5497)
  t422 = extract<39:32>(v5497)
  t423 = extract<31:24>(v5497)
  t424 = extract<23:16>(v5497)
  t425 = extract<15:8>(v5497)
  t426 = extract<63:56>(v5514)
  t427 = extract<55:48>(v5514)
  t428 = extract<47:40>(v5514)
  t429 = extract<39:32>(v5514)
  t430 = extract<31:24>(v5514)
  t431 = extract<23:16>(v5514)
  t432 = extract<15:8>(v5514)
  t433 = extract<63:56>(v5540)
  t434 = extract<55:48>(v5540)
  t435 = extract<47:40>(v5540)
  t436 = extract<39:32>(v5540)
  t437 = extract<31:24>(v5540)
  t438 = extract<23:16>(v5540)
  t439 = extract<15:8>(v5540)
  t440 = extract<63:56>(v5562)
  t441 = extract<55:48>(v5562)
  t442 = extract<47:40>(v5562)
  t443 = extract<39:32>(v5562)
  t444 = extract<31:24>(v5562)
  t445 = extract<23:16>(v5562)
  t446 = extract<15:8>(v5562)
  t447 = extract<63:56>(v5579)
  t448 = extract<55:48>(v5579)
  t449 = extract<47:40>(v5579)
  t450 = extract<39:32>(v5579)
  t451 = extract<31:24>(v5579)
  t452 = extract<23:16>(v5579)
  t453 = extract<15:8>(v5579)
  t454 = extract<63:56>(v5642)
  t455 = extract<55:48>(v5642)
  t456 = extract<47:40>(v5642)
  t457 = extract<39:32>(v5642)
  t458 = extract<31:24>(v5642)
  t459 = extract<23:16>(v5642)
  t460 = extract<15:8>(v5642)
  t461 = extract<63:56>(v5752)
  t462 = extract<55:48>(v5752)
  t463 = extract<47:40>(v5752)
  t464 = extract<39:32>(v5752)
  t465 = extract<31:24>(v5752)
  t466 = extract<23:16>(v5752)
  t467 = extract<15:8>(v5752)
  t468 = extract<63:56>((v3786 + v5781))
  t469 = extract<55:48>((v3786 + v5781))
  t470 = extract<47:40>((v3786 + v5781))
  t471 = extract<39:32>((v3786 + v5781))
  t472 = extract<31:24>((v3786 + v5781))
  t473 = extract<23:16>((v3786 + v5781))
  t474 = extract<15:8>((v3786 + v5781))
  t475 = extract<63:56>(v6248)
  t476 = extract<55:48>(v6248)
  t477 = extract<47:40>(v6248)
  t478 = extract<39:32>(v6248)
  t479 = extract<31:24>(v6248)
  t480 = extract<23:16>(v6248)
  t481 = extract<15:8>(v6248)
  t482 = extract<63:56>(v6088)
  t483 = extract<55:48>(v6088)
  t484 = extract<47:40>(v6088)
  t485 = extract<39:32>(v6088)
  t486 = extract<31:24>(v6088)
  t487 = extract<23:16>(v6088)
  t488 = extract<15:8>(v6088)
  t489 = extract<63:56>(v6473)
  t490 = extract<55:48>(v6473)
  t491 = extract<47:40>(v6473)
  t492 = extract<39:32>(v6473)
  t493 = extract<31:24>(v6473)
  t494 = extract<23:16>(v6473)
  t495 = extract<15:8>(v6473)
  t496 = extract<63:56>(v6486)
  t497 = extract<55:48>(v6486)
  t498 = extract<47:40>(v6486)
  t499 = extract<39:32>(v6486)
  t500 = extract<31:24>(v6486)
  t501 = extract<23:16>(v6486)
  t502 = extract<15:8>(v6486)
  t503 = extract<63:56>(v6499)
  t504 = extract<55:48>(v6499)
  t505 = extract<47:40>(v6499)
  t506 = extract<39:32>(v6499)
  t507 = extract<31:24>(v6499)
  t508 = extract<23:16>(v6499)
  t509 = extract<15:8>(v6499)
  t510 = extract<63:56>(v6346)
  t511 = extract<55:48>(v6346)
  t512 = extract<47:40>(v6346)
  t513 = extract<39:32>(v6346)
  t514 = extract<31:24>(v6346)
  t515 = extract<23:16>(v6346)
  t516 = extract<15:8>(v6346)
  t517 = extract<63:56>(v6420)
  t518 = extract<55:48>(v6420)
  t519 = extract<47:40>(v6420)
  t520 = extract<39:32>(v6420)
  t521 = extract<31:24>(v6420)
  t522 = extract<23:16>(v6420)
  t523 = extract<15:8>(v6420)
  t524 = (((v6458 == 0) ? 0x1 : 0x0) & 0x40)
  t525 = zext<?>(v6557)
  t526 = extract<63:56>(v6585)
  t527 = extract<55:48>(v6585)
  t528 = extract<47:40>(v6585)
  t529 = extract<39:32>(v6585)
  t530 = extract<31:24>(v6585)
  t531 = extract<23:16>(v6585)
  t532 = extract<15:8>(v6585)
  t533 = extract<63:56>(v6608)
  t534 = extract<55:48>(v6608)
  t535 = extract<47:40>(v6608)
  t536 = extract<39:32>(v6608)
  t537 = extract<31:24>(v6608)
  t538 = extract<23:16>(v6608)
  t539 = extract<15:8>(v6608)
  t540 = extract<63:56>(v6787)
  t541 = extract<55:48>(v6787)
  t542 = extract<47:40>(v6787)
  t543 = extract<39:32>(v6787)
  t544 = extract<31:24>(v6787)
  t545 = extract<23:16>(v6787)
  t546 = extract<15:8>(v6787)
  t547 = extract<7:0>(v7082)
  t548 = (0x2 * extract<7:0>(v7082))
  t549 = (0x3 * extract<7:0>(v7082))
  t550 = (0x4 * extract<7:0>(v7082))
  t551 = (0x5 * extract<7:0>(v7082))
  t552 = (0x6 * extract<7:0>(v7082))
  t553 = (0x7 * extract<7:0>(v7082))
  t554 = (0x8 * extract<7:0>(v7082))
  t555 = (0x9 * extract<7:0>(v7082))
  t556 = (0xa * extract<7:0>(v7082))
  t557 = (0xb * extract<7:0>(v7082))
  t558 = (0xc * extract<7:0>(v7082))
  t559 = (0xd * extract<7:0>(v7082))
  t560 = (0xe * extract<7:0>(v7082))
  t561 = (0xf * extract<7:0>(v7082))
  t562 = (0x10 * extract<7:0>(v7082))
  t563 = (0x11 * extract<7:0>(v7082))
  t564 = (0x12 * extract<7:0>(v7082))
  t565 = (0x13 * extract<7:0>(v7082))
  t566 = (0x14 * extract<7:0>(v7082))
  t567 = (0x15 * extract<7:0>(v7082))
  t568 = (0x16 * extract<7:0>(v7082))
  t569 = (0x17 * extract<7:0>(v7082))
  t570 = (0x18 * extract<7:0>(v7082))
  t571 = (0x19 * extract<7:0>(v7082))
  t572 = (0x1a * extract<7:0>(v7082))
  t573 = (0x1b * extract<7:0>(v7082))
  t574 = (0x1c * extract<7:0>(v7082))
  t575 = (0x1d * extract<7:0>(v7082))
  t576 = (0x1e * extract<7:0>(v7082))
  t577 = (0x1f * extract<7:0>(v7082))
  t578 = (0x20 * extract<7:0>(v7082))
  t579 = (0x21 * extract<7:0>(v7082))
  t580 = (0x22 * extract<7:0>(v7082))
  t581 = (0x23 * extract<7:0>(v7082))
  t582 = (0x24 * extract<7:0>(v7082))
  t583 = (0x25 * extract<7:0>(v7082))
  t584 = (0x26 * extract<7:0>(v7082))
  t585 = (0x27 * extract<7:0>(v7082))
  t586 = (0x28 * extract<7:0>(v7082))
  t587 = (0x29 * extract<7:0>(v7082))
  t588 = (0x2a * extract<7:0>(v7082))
  t589 = (0x2b * extract<7:0>(v7082))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141d009a6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141afc3f2: mov rbp, rsp
    rbp = v2770;

    // 0x141afc401: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141afc409: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141afc446: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x141afc46b: imul r9, rdi
    r9 = v2872;

    // 0x141afc4a6: imul rcx, rdi
    rcx = v2941;

    // 0x141afc4c1: mov r11, rdi
    r11 = v2981;

    // 0x141afc4e5: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x141afc4f7: add r9, rdx
    r9 = v3046;

    // 0x141afc508: mov r11, r8
    r11 = v2851;

    // 0x141afc50b: mov rax, r8
    rax = v2851;

    // 0x141afc516: mov rdx, rsi
    rdx = v3032;

    // 0x141afc519: mov r8, rsi
    r8 = v3032;

    // 0x141afc523: shr rdx, 0x21
    rdx = t1;

    // 0x141afc52b: add rdx, rax
    rdx = v3086;

    // 0x141afc52e: mov rsi, rdx
    rsi = v3116;

    // 0x141afc531: mov rdi, r10
    rdi = v2792;

    // 0x141afc541: mov rdx, r11
    rdx = v3075;

    // 0x141afc547: and rax, r8
    rax = t2;

    // 0x141afc54d: mov r8, rsi
    r8 = v3124;

    // 0x141afc558: add r8, rax
    r8 = v3153;

    // 0x141afc55d: mov r9, r8
    r9 = v3174;

    // 0x141afc563: add r9, r9
    r9 = v3192;

    // 0x141afc566: lea rax, [r8 + r10]
    rax = v2792;

    // 0x141afc571: mov rdx, rax
    rdx = v3207;

    // 0x141afc574: sub rax, r9
    rax = v3207;

    // 0x141afc57a: mov r9, r8
    r9 = v3174;

    // 0x141afc587: mov r9, r10
    r9 = v2792;

    // 0x141afc598: mov r9, r10
    r9 = v2792;

    // 0x141afc5ae: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141afc5ed: mov r14, r11
    r14 = v3075;

    // 0x141afc5f3: mov rdx, r12
    rdx = v2673;

    // 0x141afc5fa: mov r12, r11
    r12 = v3075;

    // 0x141afc612: mov rbx, r10
    rbx = v3462;

    // 0x141afc620: add rbx, r13
    rbx = v3475;

    // 0x141afc62a: mov rdi, r15
    rdi = v3487;

    // 0x141afc631: add rdi, rbx
    rdi = v3479;

    // 0x141afc644: mov r8, qword ptr [rdx + 0x120]
    r8 = v2057;

    // 0x141afc64b: mov rsi, rdi
    rsi = v3500;

    // 0x141afc64e: lea rdx, [rdi + r8]
    rdx = v3524;

    // 0x141afc655: add rdi, rdi
    rdi = v3530;

    // 0x141afc658: mov r9, rdx
    r9 = v3528;

    // 0x141afc65b: sub rdx, rdi
    rdx = v3528;

    // 0x141afc684: imul rax, qword ptr [rbp - 0x10]
    rax = v3403;

    // 0x141afc696: and r9, r14
    r9 = t3;

    // 0x141afc699: mov r15, r8
    r15 = v3524;

    // 0x141afc69c: shr r15, 0x23
    r15 = t4;

    // 0x141afc6a0: mov r12, rcx
    r12 = v3517;

    // 0x141afc6c1: shr r8, 0x22
    r8 = t5;

    // 0x141afc6ce: adc r12d, r15d
    r12 = t6;

    // 0x141afc6d1: add r12d, ebx
    r12 = t6;

    // 0x141afc6d4: and rdx, r14
    rdx = t7;

    // 0x141afc6da: sbb r12d, ecx
    r12 = t6;

    // 0x141afc6dd: shl r12, 0x23
    r12 = t8;

    // 0x141afc6e1: or r12, rdx
    r12 = t9;

    // 0x141afc6eb: mov r13, qword ptr [rbp - 0x60]
    r13 = v3358;

    // 0x141afc6ef: sub r12, r13
    r12 = t10;

    // 0x141afc6f2: sub r12, rax
    r12 = t11;

    // 0x141afc6f8: mov r14, qword ptr [rbp - 0x30]
    r14 = v2901;

    // 0x141afc6fc: imul r12, r14
    r12 = v3814;

    // 0x141afc700: add r12, rax
    r12 = t12;

    // 0x141afc707: mov r10, qword ptr [rbp - 0x58]
    r10 = v2673;

    // 0x141afc70b: mov rbx, qword ptr [r10 + 0x88]
    rbx = v2058;

    // 0x141afc71c: mov rdx, rbx
    rdx = v3857;

    // 0x141afc71f: xor rdx, rax
    rdx = t13;

    // 0x141afc722: imul rdx, rax
    rdx = t14;

    // 0x141afc726: mov rcx, rdx
    rcx = v3870;

    // 0x141afc729: shr rcx, 0x3c
    rcx = t15;

    // 0x141afc72d: mov rsi, rdx
    rsi = v3870;

    // 0x141afc730: shr rsi, 0x20
    rsi = t16;

    // 0x141afc734: shr rsi, cl
    rsi = t17;

    // 0x141afc737: xor rsi, rdx
    rsi = t18;

    // 0x141afc73a: mov r8, rsi
    r8 = v3899;

    // 0x141afc747: mov rsi, rbx
    rsi = v3857;

    // 0x141afc74a: xor rsi, rdx
    rsi = t19;

    // 0x141afc74d: imul rsi, rdx
    rsi = t20;

    // 0x141afc751: mov rcx, rsi
    rcx = v3919;

    // 0x141afc754: shr rcx, 0x3c
    rcx = t21;

    // 0x141afc758: mov rdi, rsi
    rdi = v3919;

    // 0x141afc75b: shr rdi, 0x20
    rdi = t22;

    // 0x141afc75f: shr rdi, cl
    rdi = t23;

    // 0x141afc762: imul r8, rax
    r8 = t24;

    // 0x141afc766: xor rdi, rsi
    rdi = t25;

    // 0x141afc769: imul rdi, rdx
    rdi = t26;

    // 0x141afc76d: xor rdi, r8
    rdi = t27;

    // 0x141afc770: mov r9, r8
    r9 = v3948;

    // 0x141afc77f: xor rdx, rdi
    rdx = t28;

    // 0x141afc782: setne al
    rax = t29;

    // 0x141afc793: mov rdi, rbx
    rdi = v3857;

    // 0x141afc796: xor rdi, rsi
    rdi = t30;

    // 0x141afc799: imul rdi, rsi
    rdi = t31;

    // 0x141afc79d: mov rcx, rdi
    rcx = v4012;

    // 0x141afc7a0: shr rcx, 0x3c
    rcx = t32;

    // 0x141afc7a4: mov r8, rdi
    r8 = v4012;

    // 0x141afc7a7: shr r8, 0x20
    r8 = t33;

    // 0x141afc7ab: shr r8, cl
    r8 = t34;

    // 0x141afc7ae: xor r8, rdi
    r8 = t35;

    // 0x141afc7b1: imul r8, rsi
    r8 = t36;

    // 0x141afc7b5: xor r8, r9
    r8 = t37;

    // 0x141afc7c9: xor rcx, r8
    rcx = t38;

    // 0x141afc7cc: setne r12b
    r12 = t39;

    // 0x141afc7d2: or rcx, rdx
    rcx = t40;

    // 0x141afc7d5: sete dil
    rdi = t41;

    // 0x141afc7e3: mov rsi, rbx
    rsi = v3857;

    // 0x141afc7e6: xor rsi, rdx
    rsi = t42;

    // 0x141afc7e9: imul rsi, rdx
    rsi = t43;

    // 0x141afc7ed: mov rcx, rsi
    rcx = v4115;

    // 0x141afc7f0: shr rcx, 0x3c
    rcx = t44;

    // 0x141afc7f4: mov r8, rsi
    r8 = v4115;

    // 0x141afc7f7: shr r8, 0x20
    r8 = t45;

    // 0x141afc7fb: shr r8, cl
    r8 = t46;

    // 0x141afc7fe: xor r8, rsi
    r8 = t47;

    // 0x141afc801: imul r8, rdx
    r8 = t48;

    // 0x141afc805: xor r8, r9
    r8 = t49;

    // 0x141afc817: setne dl
    rdx = t50;

    // 0x141afc81f: sete cl
    rcx = t51;

    // 0x141afc822: and ecx, edi
    rcx = t52;

    // 0x141afc82b: mov rcx, qword ptr [r10 + 0xf8]
    rcx = v2053;

    // 0x141afc83c: mov r9, rcx
    r9 = v4204;

    // 0x141afc83f: mov rax, rcx
    rax = v4204;

    // 0x141afc842: xor r9, r8
    r9 = t53;

    // 0x141afc845: imul r9, r8
    r9 = t54;

    // 0x141afc849: mov rcx, r9
    rcx = v4219;

    // 0x141afc84c: shr rcx, 0x3c
    rcx = t55;

    // 0x141afc850: mov rdi, r9
    rdi = v4219;

    // 0x141afc853: shr rdi, 0x20
    rdi = t56;

    // 0x141afc857: shr rdi, cl
    rdi = t57;

    // 0x141afc864: mov r10, rax
    r10 = v4210;

    // 0x141afc867: xor r10, rsi
    r10 = t58;

    // 0x141afc86a: imul r10, rsi
    r10 = t59;

    // 0x141afc86e: mov rcx, r10
    rcx = v4259;

    // 0x141afc871: shr rcx, 0x3c
    rcx = t60;

    // 0x141afc875: mov r11, r10
    r11 = v4259;

    // 0x141afc878: shr r11, 0x20
    r11 = t61;

    // 0x141afc87c: shr r11, cl
    r11 = t62;

    // 0x141afc87f: xor rdi, r9
    rdi = t63;

    // 0x141afc882: imul rdi, r8
    rdi = t64;

    // 0x141afc886: xor r11, r10
    r11 = t65;

    // 0x141afc889: imul r11, rsi
    r11 = t66;

    // 0x141afc88d: xor rdi, r11
    rdi = t67;

    // 0x141afc89a: xor rsi, rdi
    rsi = t68;

    // 0x141afc8ae: mov r8, rax
    r8 = v4210;

    // 0x141afc8b1: xor r8, rdi
    r8 = t69;

    // 0x141afc8b4: imul r8, rdi
    r8 = t70;

    // 0x141afc8b8: mov rcx, r8
    rcx = v4348;

    // 0x141afc8bb: shr rcx, 0x3c
    rcx = t71;

    // 0x141afc8bf: mov r9, r8
    r9 = v4348;

    // 0x141afc8c2: shr r9, 0x20
    r9 = t72;

    // 0x141afc8c6: shr r9, cl
    r9 = t73;

    // 0x141afc8c9: xor r9, r8
    r9 = t74;

    // 0x141afc8cc: imul r9, rdi
    r9 = t75;

    // 0x141afc8d0: xor r9, r11
    r9 = t76;

    // 0x141afc8e4: xor rcx, r9
    rcx = t77;

    // 0x141afc8e7: mov r15, qword ptr [rbp - 0x10]
    r15 = v2838;

    // 0x141afc8ee: mov r13, qword ptr [rbp - 0x80]
    r13 = v2796;

    // 0x141afc8f9: or rcx, rsi
    rcx = t78;

    // 0x141afc903: sete r8b
    r8 = t79;

    // 0x141afc911: mov r9, rax
    r9 = v4210;

    // 0x141afc914: xor r9, rsi
    r9 = t80;

    // 0x141afc917: imul r9, rsi
    r9 = t81;

    // 0x141afc91b: mov rcx, r9
    rcx = v4463;

    // 0x141afc91e: shr rcx, 0x3c
    rcx = t82;

    // 0x141afc922: mov r10, r9
    r10 = v4463;

    // 0x141afc925: shr r10, 0x20
    r10 = t83;

    // 0x141afc929: shr r10, cl
    r10 = t84;

    // 0x141afc92c: and r8b, r15b
    r8 = t85;

    // 0x141afc92f: xor r10, r9
    r10 = t86;

    // 0x141afc932: imul r10, rsi
    r10 = t87;

    // 0x141afc936: xor r10, r11
    r10 = t88;

    // 0x141afc945: xor rsi, r10
    rsi = t89;

    // 0x141afc94f: sete cl
    rcx = t90;

    // 0x141afc952: mov rdi, rcx
    rdi = v4544;

    // 0x141afc95f: mov r10, qword ptr [rbp - 0x90]
    r10 = v3075;

    // 0x141afc966: mov r9, r10
    r9 = v4550;

    // 0x141afc969: xor r9, rsi
    r9 = v4548;

    // 0x141afc970: mov rcx, r9
    rcx = v4561;

    // 0x141afc977: mov rax, r9
    rax = v4561;

    // 0x141afc981: movzx ecx, r8b
    rcx = t91;

    // 0x141afc985: and edi, ecx
    rdi = t92;

    // 0x141afc99c: mov r9, r10
    r9 = v4550;

    // 0x141afc99f: xor r9, r8
    r9 = v4624;

    // 0x141afc9a6: mov rcx, r9
    rcx = v4635;

    // 0x141afc9ad: mov rsi, r9
    rsi = v4635;

    // 0x141afc9cb: mov r9, r10
    r9 = v4550;

    // 0x141afc9ce: mov r11, r10
    r11 = v4550;

    // 0x141afc9d1: xor r9, r8
    r9 = v4682;

    // 0x141afc9d8: mov rcx, r9
    rcx = v4695;

    // 0x141afc9df: mov r10, r9
    r10 = v4695;

    // 0x141afca00: mov r15, rax
    r15 = v4620;

    // 0x141afca1a: mov rax, r14
    rax = v3830;

    // 0x141afca34: mov r10, r11
    r10 = v4686;

    // 0x141afca37: xor r10, r9
    r10 = v4800;

    // 0x141afca3e: mov rcx, r10
    rcx = v4811;

    // 0x141afca45: mov r11, r10
    r11 = v4811;

    // 0x141afca83: mov rax, qword ptr [rbp - 0x88]
    rax = v2792;

    // 0x141afca8a: mov r10, rax
    r10 = v4894;

    // 0x141afca94: mov rcx, r10
    rcx = v4905;

    // 0x141afca9b: mov r9, r10
    r9 = v4905;

    // 0x141afcaaf: mov r14, rax
    r14 = v4894;

    // 0x141afcab9: mov rcx, r14
    rcx = v4945;

    // 0x141afcac0: mov r15, r14
    r15 = v4945;

    // 0x141afcaf2: mov r10, rax
    r10 = v4894;

    // 0x141afcafc: mov rcx, r10
    rcx = v5023;

    // 0x141afcb03: mov r11, r10
    r11 = v5023;

    // 0x141afcb3c: mov rcx, rax
    rcx = v5099;

    // 0x141afcb43: mov r14, rax
    r14 = v5099;

    // 0x141afcb67: mov r10, qword ptr [rbp - 0x18]
    r10 = v2981;

    // 0x141afcb81: mov r9, r8
    r9 = v5184;

    // 0x141afcb88: mov rax, qword ptr [rbp - 0x28]
    rax = v3988;

    // 0x141afcb8c: or rax, rdx
    rax = t93;

    // 0x141afcb8f: or r12, rax
    r12 = t94;

    // 0x141afcb96: or rdi, rdx
    rdi = v5220;

    // 0x141afcb9d: mov r8, rdx
    r8 = v5220;

    // 0x141afcbab: or r12, rax
    r12 = t95;

    // 0x141afcbae: mov r10, rax
    r10 = v5253;

    // 0x141afcbb5: or r12, rdi
    r12 = t96;

    // 0x141afcbbf: or rax, r9
    rax = v5191;

    // 0x141afcbc9: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4595;

    // 0x141afcbcd: or rax, rdi
    rax = v5313;

    // 0x141afcbd0: or rax, r12
    rax = t97;

    // 0x141afcbdd: imul rcx, rax
    rcx = t98;

    // 0x141afcbeb: add rdx, rcx
    rdx = t99;

    // 0x141afcbf8: imul rcx, rax
    rcx = t100;

    // 0x141afcc06: add rsi, rcx
    rsi = t101;

    // 0x141afcc09: mov rax, qword ptr [rbp - 0x58]
    rax = v2673;

    // 0x141afcc0d: imul rdx, qword ptr [rax + 0x30]
    rdx = t102;

    // 0x141afcc19: imul rsi, qword ptr [rax + 0xe8]
    rsi = t103;

    // 0x141afcc28: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x141afcc3d: imul rcx, rdx
    rcx = t104;

    // 0x141afcc41: add rcx, qword ptr [rax + 0x170]
    rcx = t105;

    // 0x141afcc59: xor rbx, r9
    rbx = t106;

    // 0x141afcc5c: imul rbx, r9
    rbx = t107;

    // 0x141afcc60: mov rcx, rbx
    rcx = v5440;

    // 0x141afcc63: shr rcx, 0x3c
    rcx = t108;

    // 0x141afcc67: mov rsi, rbx
    rsi = v5440;

    // 0x141afcc6a: shr rsi, 0x20
    rsi = t109;

    // 0x141afcc6e: shr rsi, cl
    rsi = t110;

    // 0x141afcc71: mov rcx, rax
    rcx = v5361;

    // 0x141afcc74: mov rax, qword ptr [rax]
    rax = v2710;

    // 0x141afcc7b: mov rax, qword ptr [rcx + 8]
    rax = v2048;

    // 0x141afcc83: mov rax, qword ptr [rcx + 0x158]
    rax = v2059;

    // 0x141afcc9b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3054;

    // 0x141afcc9f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3836;

    // 0x141afcca7: xor rsi, rbx
    rsi = t111;

    // 0x141afccb8: mov rax, qword ptr [rbp - 0xf8]
    rax = v4210;

    // 0x141afccbf: imul rcx, rax
    rcx = t112;

    // 0x141afccc7: or r12, rdi
    r12 = t113;

    // 0x141afccca: imul r12, rax
    r12 = t114;

    // 0x141afccdf: imul rcx, rax
    rcx = t115;

    // 0x141afccf4: imul r12, rax
    r12 = t116;

    // 0x141afcd02: xor rax, rdx
    rax = t117;

    // 0x141afcd05: imul rax, rdx
    rax = t118;

    // 0x141afcd09: mov rcx, rax
    rcx = v5609;

    // 0x141afcd0c: shr rcx, 0x3c
    rcx = t119;

    // 0x141afcd10: mov r15, rax
    r15 = v5609;

    // 0x141afcd13: shr r15, 0x20
    r15 = t120;

    // 0x141afcd17: shr r15, cl
    r15 = t121;

    // 0x141afcd1a: imul rsi, r9
    rsi = t122;

    // 0x141afcd1e: xor rsi, qword ptr [rbp - 0x40]
    rsi = t123;

    // 0x141afcd26: xor r15, rax
    r15 = t124;

    // 0x141afcd29: imul r15, rdx
    r15 = t125;

    // 0x141afcd2d: xor r15, qword ptr [rbp - 0x100]
    r15 = t126;

    // 0x141afcd3e: add rax, rsi
    rax = t127;

    // 0x141afcd41: mov r11, qword ptr [rbp - 0x98]
    r11 = v4186;

    // 0x141afcd48: imul rax, r11
    rax = t128;

    // 0x141afcd56: sub rcx, rax
    rcx = t129;

    // 0x141afcd59: imul rcx, r10
    rcx = v5696;

    // 0x141afcd5d: add rcx, rax
    rcx = t130;

    // 0x141afcd60: mov rdx, r15
    rdx = v5671;

    // 0x141afcd63: sub rdx, rcx
    rdx = t131;

    // 0x141afcd70: add rax, rdx
    rax = t132;

    // 0x141afcd73: imul rax, rdi
    rax = t133;

    // 0x141afcd77: add rax, rcx
    rax = t134;

    // 0x141afcd7a: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3358;

    // 0x141afcd7e: mov rdi, rcx
    rdi = v5748;

    // 0x141afcd81: imul rdi, r11
    rdi = t135;

    // 0x141afcd93: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3075;

    // 0x141afcda8: imul rdx, rdi
    rdx = t136;

    // 0x141afcdac: sub rdx, rcx
    rdx = t137;

    // 0x141afcdaf: add r14, rdx
    r14 = v5781;

    // 0x141afcdb9: add rdx, rsi
    rdx = v5781;

    // 0x141afcdc6: xor rsi, r10
    rsi = v5822;

    // 0x141afcdcd: mov rcx, rsi
    rcx = v5831;

    // 0x141afcdd4: mov rbx, rsi
    rbx = v5831;

    // 0x141afcdf6: sub r10, rax
    r10 = t138;

    // 0x141afcdf9: imul r10, r8
    r10 = v5880;

    // 0x141afcdfd: mov rdi, rbx
    rdi = v5871;

    // 0x141afce00: sub rdi, rax
    rdi = t139;

    // 0x141afce03: sub rdi, r10
    rdi = t140;

    // 0x141afce10: mov r8, qword ptr [rbp - 0x88]
    r8 = v2792;

    // 0x141afce1e: mov rcx, r8
    rcx = v5921;

    // 0x141afce25: mov rsi, r8
    rsi = v5921;

    // 0x141afce39: add rcx, rdi
    rcx = t141;

    // 0x141afce4f: lea r13, [r10 + rcx]
    r13 = v5888;

    // 0x141afce53: add r13, rax
    r13 = t142;

    // 0x141afce56: mov rdi, rsi
    rdi = v5971;

    // 0x141afce59: sub rdi, rax
    rdi = t143;

    // 0x141afce5c: sub rdi, r10
    rdi = t144;

    // 0x141afce5f: sub rdi, rcx
    rdi = v6002;

    // 0x141afce6c: sub rax, r13
    rax = t145;

    // 0x141afce6f: add rax, 0x6d67e
    rax = t146;

    // 0x141afce7a: sub rdi, rax
    rdi = v6010;

    // 0x141afce87: add rcx, rdi
    rcx = t147;

    // 0x141afce8a: add r13, qword ptr [rbp - 0x28]
    r13 = t148;

    // 0x141afce8e: add r13, rax
    r13 = v6058;

    // 0x141afcea0: add r13, rax
    r13 = t149;

    // 0x141afcea3: add r13, rcx
    r13 = v6080;

    // 0x141afcea6: mov r8, qword ptr [rbp - 0x70]
    r8 = v5393;

    // 0x141afceaa: imul r11, r8
    r11 = t150;

    // 0x141afceb8: imul rcx, r11
    rcx = t151;

    // 0x141afcec6: imul rdi, r11
    rdi = t152;

    // 0x141afceca: sub rcx, r8
    rcx = t153;

    // 0x141afcecd: mov rax, qword ptr [rbp - 0x18]
    rax = v5484;

    // 0x141afced1: add rax, rcx
    rax = t154;

    // 0x141afced4: mov r10, qword ptr [rbp - 0xc0]
    r10 = v5497;

    // 0x141afcedb: add r10, rcx
    r10 = t155;

    // 0x141afcede: add rcx, qword ptr [rbp - 0x118]
    rcx = t156;

    // 0x141afcee5: add rdi, r8
    rdi = t157;

    // 0x141afcee8: mov r11, qword ptr [rbp - 0x68]
    r11 = v5253;

    // 0x141afceec: imul rcx, r11
    rcx = v6142;

    // 0x141afcef0: add rdi, rcx
    rdi = t158;

    // 0x141afcef3: sub rax, rcx
    rax = t159;

    // 0x141afcef6: sub r10, rcx
    r10 = t160;

    // 0x141afcef9: mov rcx, rax
    rcx = v6172;

    // 0x141afcefc: mov r8, qword ptr [rbp - 0x50]
    r8 = v4595;

    // 0x141afcf00: imul rax, r8
    rax = t161;

    // 0x141afcf04: add rdi, rax
    rdi = t162;

    // 0x141afcf07: sub r10, rax
    r10 = t163;

    // 0x141afcf0a: sub rcx, rax
    rcx = t164;

    // 0x141afcf0d: mov r9, qword ptr [rbp - 0x78]
    r9 = v5222;

    // 0x141afcf11: imul r10, r9
    r10 = v6204;

    // 0x141afcf15: add rdi, r10
    rdi = t165;

    // 0x141afcf18: sub rcx, r10
    rcx = t166;

    // 0x141afcf1b: mov r10, qword ptr [rbp - 0xc8]
    r10 = v5295;

    // 0x141afcf26: add rcx, rdi
    rcx = v6226;

    // 0x141afcf37: imul rax, qword ptr [rbp - 0x40]
    rax = t167;

    // 0x141afcf3c: add rax, qword ptr [rbp - 0x60]
    rax = t168;

    // 0x141afcf40: mov rcx, r8
    rcx = v6190;

    // 0x141afcf43: or rcx, r11
    rcx = t169;

    // 0x141afcf46: imul r14, rcx
    r14 = t170;

    // 0x141afcf4a: add rax, r14
    rax = t171;

    // 0x141afcf4d: mov rcx, qword ptr [rbp - 0xa0]
    rcx = t172;

    // 0x141afcf54: sub rcx, r14
    rcx = t173;

    // 0x141afcf57: sub rdx, r14
    rdx = t174;

    // 0x141afcf5a: imul rcx, r9
    rcx = v6304;

    // 0x141afcf5e: add rax, rcx
    rax = t175;

    // 0x141afcf61: sub rdx, rcx
    rdx = t176;

    // 0x141afcf68: mov r9, r10
    r9 = v6242;

    // 0x141afcf6b: add rdx, rax
    rdx = v6324;

    // 0x141afcf78: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5562;

    // 0x141afcf7f: imul rax, rcx
    rax = t177;

    // 0x141afcf83: add rax, qword ptr [rbp - 0x38]
    rax = t178;

    // 0x141afcf91: imul rcx, rdi
    rcx = t179;

    // 0x141afcf95: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v5579;

    // 0x141afcf9c: add rdi, rcx
    rdi = t180;

    // 0x141afcf9f: add r12, rcx
    r12 = t181;

    // 0x141afcfa2: mov r14, qword ptr [rbp - 0x20]
    r14 = v5282;

    // 0x141afcfaa: add rax, rdi
    rax = v6362;

    // 0x141afcfad: sub r12, rdi
    r12 = v6386;

    // 0x141afcfb5: add r12, rax
    r12 = v6400;

    // 0x141afcfb8: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2796;

    // 0x141afcfc8: mov r11, qword ptr [rbp - 0x70]
    r11 = v5393;

    // 0x141afcfcc: imul rax, r11
    rax = t182;

    // 0x141afcfd7: mov r8, rcx
    r8 = v6442;

    // 0x141afcfda: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4526;

    // 0x141afcfe1: or rcx, qword ptr [rbp - 0x110]
    rcx = t183;

    // 0x141afcfe8: mov r10, qword ptr [rbp - 0x58]
    r10 = v2673;

    // 0x141afcfef: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6248;

    // 0x141afcff7: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5363;

    // 0x141afd002: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5378;

    // 0x141afd01e: setne cl
    rcx = t184;

    // 0x141afd021: or cl, dil
    rcx = t184;

    // 0x141afd024: and cl, r8b
    rcx = t185;

    // 0x141afd027: or r9, qword ptr [rbp - 0x78]
    r9 = v5222;

    // 0x141afd02b: movzx ecx, cl
    rcx = t186;

    // 0x141afd02e: or r9, rcx
    r9 = t187;

    // 0x141afd03e: imul rcx, r11
    rcx = t188;

    // 0x141afd042: imul rcx, r9
    rcx = t189;

    // 0x141afd046: add rcx, rax
    rcx = t190;

    // 0x141afd050: imul r9, qword ptr [rbp - 0xe8]
    r9 = t191;

    // 0x141afd058: add r9, rax
    r9 = t192;

    // 0x141afd062: mov r9, qword ptr [rbp - 0x48]
    r9 = v5642;

    // 0x141afd066: sub r15, r9
    r15 = t193;

    // 0x141afd073: add rax, r15
    rax = t194;

    // 0x141afd076: mov r15, qword ptr [rbp - 0x50]
    r15 = v4595;

    // 0x141afd07a: imul rax, r15
    rax = t195;

    // 0x141afd07e: lea rcx, [r9 + rax]
    rcx = t196;

    // 0x141afd082: sub rbx, rcx
    rbx = t197;

    // 0x141afd08f: add rdx, rbx
    rdx = t198;

    // 0x141afd092: mov r11, qword ptr [rbp - 0x30]
    r11 = v4874;

    // 0x141afd0a4: sub r8, rcx
    r8 = t199;

    // 0x141afd0a7: sub r8, rdx
    r8 = v6681;

    // 0x141afd0aa: sub rsi, rcx
    rsi = t200;

    // 0x141afd0ad: mov rbx, r14
    rbx = v6394;

    // 0x141afd0b4: sub rsi, rdx
    rsi = v6697;

    // 0x141afd0b7: sub rsi, r8
    rsi = v6711;

    // 0x141afd0c4: add rcx, rsi
    rcx = t201;

    // 0x141afd0c7: mov rsi, r9
    rsi = v6627;

    // 0x141afd0ca: add rsi, qword ptr [rbp - 0x28]
    rsi = t202;

    // 0x141afd0ce: add rsi, rax
    rsi = t203;

    // 0x141afd0d1: add rsi, rdx
    rsi = v6747;

    // 0x141afd0d4: add rsi, r8
    rsi = v6755;

    // 0x141afd0e1: add rax, rsi
    rax = t204;

    // 0x141afd0e4: mov r14, qword ptr [rbp - 0x10]
    r14 = v5184;

    // 0x141afd0ec: add rax, rcx
    rax = v6773;

    // 0x141afd0f6: mov r9, qword ptr [rbp - 0x98]
    r9 = v4186;

    // 0x141afd0fd: mov rax, r9
    rax = v6806;

    // 0x141afd10a: imul r9, rcx
    r9 = t205;

    // 0x141afd118: add rdx, r9
    rdx = t206;

    // 0x141afd11b: imul rdx, qword ptr [rbp - 0x68]
    rdx = v6818;

    // 0x141afd120: sub r9, rdx
    r9 = t207;

    // 0x141afd12d: lea rsi, [r9 + rcx]
    rsi = t208;

    // 0x141afd131: add rsi, 0x56f51
    rsi = t209;

    // 0x141afd138: imul rsi, r15
    rsi = t210;

    // 0x141afd13c: sub r9, rsi
    r9 = t211;

    // 0x141afd149: add rdi, r9
    rdi = t212;

    // 0x141afd14c: imul rdi, qword ptr [rbp - 0xb8]
    rdi = v6864;

    // 0x141afd154: sub r9, rdi
    r9 = t213;

    // 0x141afd161: add r8, r9
    r8 = t214;

    // 0x141afd172: imul rax, rcx
    rax = t215;

    // 0x141afd176: sub r9, r8
    r9 = v6876;

    // 0x141afd179: add rcx, r9
    rcx = t216;

    // 0x141afd180: sub r9, rcx
    r9 = v6904;

    // 0x141afd183: mov r11, r9
    r11 = v6924;

    // 0x141afd190: add r9, r11
    r9 = t217;

    // 0x141afd197: add rax, qword ptr [rbp - 0x120]
    rax = t218;

    // 0x141afd19e: add rax, rdx
    rax = t219;

    // 0x141afd1a1: add rax, rsi
    rax = t220;

    // 0x141afd1a4: add rax, rdi
    rax = t221;

    // 0x141afd1a7: add rax, r8
    rax = v6972;

    // 0x141afd1aa: add rax, rcx
    rax = v6980;

    // 0x141afd1ad: add rax, r9
    rax = v6988;

    // 0x141afd1ba: add rcx, rax
    rcx = t222;

    // 0x141afd1bd: add rcx, r13
    rcx = t223;

    // 0x141afd1c0: mov r12, r10
    r12 = v6460;

    // 0x141afd1ca: pop rbp
    rbp = v2057;

    // 0x140406c36: mov rsp, r12
    rsp = v7022;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6473;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6486;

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
    r9 = v6499;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6346;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6420;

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
    rbx = v6585;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6608;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140406c46: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t224;
    *(uint8_t*)0x7fff001fee4e = t225;
    *(uint8_t*)0x7fff001fee4d = t226;
    *(uint8_t*)0x7fff001fee4c = t227;
    *(uint8_t*)0x7fff001fee4b = t228;
    *(uint8_t*)0x7fff001fee4a = t229;
    *(uint8_t*)0x7fff001fee49 = t230;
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
    *(uint8_t*)0x7fff001fee77 = t231;
    *(uint8_t*)0x7fff001fee76 = t232;
    *(uint8_t*)0x7fff001fee75 = t233;
    *(uint8_t*)0x7fff001fee74 = t234;
    *(uint8_t*)0x7fff001fee73 = t235;
    *(uint8_t*)0x7fff001fee72 = t236;
    *(uint8_t*)0x7fff001fee71 = t237;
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
    *(uint8_t*)0x7fff001fee97 = t238;
    *(uint8_t*)0x7fff001fee96 = t239;
    *(uint8_t*)0x7fff001fee95 = t240;
    *(uint8_t*)0x7fff001fee94 = t241;
    *(uint8_t*)0x7fff001fee93 = t242;
    *(uint8_t*)0x7fff001fee92 = t243;
    *(uint8_t*)0x7fff001fee91 = t244;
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
    *(uint8_t*)0x7fff001feecf = t245;
    *(uint8_t*)0x7fff001feece = t246;
    *(uint8_t*)0x7fff001feecd = t247;
    *(uint8_t*)0x7fff001feecc = t248;
    *(uint8_t*)0x7fff001feecb = t249;
    *(uint8_t*)0x7fff001feeca = t250;
    *(uint8_t*)0x7fff001feec9 = t251;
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
    *(uint8_t*)0x7fff001fee27 = t252;
    *(uint8_t*)0x7fff001fee26 = t253;
    *(uint8_t*)0x7fff001fee25 = t254;
    *(uint8_t*)0x7fff001fee24 = t255;
    *(uint8_t*)0x7fff001fee23 = t256;
    *(uint8_t*)0x7fff001fee22 = t257;
    *(uint8_t*)0x7fff001fee21 = t258;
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
    *(uint8_t*)0x7fff001fef2f = t259;
    *(uint8_t*)0x7fff001fef2e = t260;
    *(uint8_t*)0x7fff001fef2d = t261;
    *(uint8_t*)0x7fff001fef2c = t262;
    *(uint8_t*)0x7fff001fef2b = t263;
    *(uint8_t*)0x7fff001fef2a = t264;
    *(uint8_t*)0x7fff001fef29 = t265;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t266;
    *(uint8_t*)0x7fff001fef3e = t267;
    *(uint8_t*)0x7fff001fef3d = t268;
    *(uint8_t*)0x7fff001fef3c = t269;
    *(uint8_t*)0x7fff001fef3b = t270;
    *(uint8_t*)0x7fff001fef3a = t271;
    *(uint8_t*)0x7fff001fef39 = t272;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t273;
    *(uint8_t*)0x7fff001fef46 = t274;
    *(uint8_t*)0x7fff001fef45 = t275;
    *(uint8_t*)0x7fff001fef44 = t276;
    *(uint8_t*)0x7fff001fef43 = t277;
    *(uint8_t*)0x7fff001fef42 = t278;
    *(uint8_t*)0x7fff001fef41 = t279;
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
    *(uint8_t*)0x7fff001fef67 = t280;
    *(uint8_t*)0x7fff001fef66 = t281;
    *(uint8_t*)0x7fff001fef65 = t282;
    *(uint8_t*)0x7fff001fef64 = t283;
    *(uint8_t*)0x7fff001fef63 = t284;
    *(uint8_t*)0x7fff001fef62 = t285;
    *(uint8_t*)0x7fff001fef61 = t286;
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
    *(uint8_t*)0x7fff001fef97 = t287;
    *(uint8_t*)0x7fff001fef96 = t288;
    *(uint8_t*)0x7fff001fef95 = t289;
    *(uint8_t*)0x7fff001fef94 = t290;
    *(uint8_t*)0x7fff001fef93 = t291;
    *(uint8_t*)0x7fff001fef92 = t292;
    *(uint8_t*)0x7fff001fef91 = t293;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t294;
    *(uint8_t*)0x7fff001fef9e = t295;
    *(uint8_t*)0x7fff001fef9d = t296;
    *(uint8_t*)0x7fff001fef9c = t297;
    *(uint8_t*)0x7fff001fef9b = t298;
    *(uint8_t*)0x7fff001fef9a = t299;
    *(uint8_t*)0x7fff001fef99 = t300;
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
    *(uint8_t*)0x7fff001fefb7 = t301;
    *(uint8_t*)0x7fff001fefb6 = t302;
    *(uint8_t*)0x7fff001fefb5 = t303;
    *(uint8_t*)0x7fff001fefb4 = t304;
    *(uint8_t*)0x7fff001fefb3 = t305;
    *(uint8_t*)0x7fff001fefb2 = t306;
    *(uint8_t*)0x7fff001fefb1 = t307;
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

    // 0x1403ffee0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141d009b7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141d009c8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141afc3f1: push rbp
    *(uint8_t*)0x7fff001fee37 = t280;
    *(uint8_t*)0x7fff001fee36 = t281;
    *(uint8_t*)0x7fff001fee35 = t282;
    *(uint8_t*)0x7fff001fee34 = t283;
    *(uint8_t*)0x7fff001fee33 = t284;
    *(uint8_t*)0x7fff001fee32 = t285;
    *(uint8_t*)0x7fff001fee31 = t286;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141afc428: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x5fe88aa6f50eb67f;

    // 0x141afc42b: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141afc43b: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x5fe88aa6f50eb680;

    // 0x141afc442: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2838;

    // 0x141afc47b: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x2fbeb79b02d72960;

    // 0x141afc482: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2901;

    // 0x141afc4b6: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xcbdd72b4603646e0;

    // 0x141afc4b9: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0xbe;
    *(uint8_t*)0x7fff001fedb6 = 0xe6;
    *(uint8_t*)0x7fff001fedb5 = 0x1;
    *(uint8_t*)0x7fff001fedb4 = 0x1e;
    *(uint8_t*)0x7fff001fedb3 = 0x7d;
    *(uint8_t*)0x7fff001fedb2 = 0x87;
    *(uint8_t*)0x7fff001fedb1 = 0x78;
    *(uint64_t*)0x7fff001fedb0 = v2796;

    // 0x141afc4c4: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2981;

    // 0x141afc4fa: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3054;

    // 0x141afc51c: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t308;
    *(uint8_t*)0x7fff001fed1e = t309;
    *(uint8_t*)0x7fff001fed1d = t310;
    *(uint8_t*)0x7fff001fed1c = t311;
    *(uint8_t*)0x7fff001fed1b = t312;
    *(uint8_t*)0x7fff001fed1a = t313;
    *(uint8_t*)0x7fff001fed19 = t314;
    *(uint64_t*)0x7fff001fed18 = v3032;

    // 0x141afc56a: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x60;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x4;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x141afc59f: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141afc5a8: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141afc5b6: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v3338;

    // 0x141afc5c4: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x60;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x4;
    *(uint64_t*)0x7fff001fedd0 = v3358;

    // 0x141afc5f6: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x141afc5fd: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3075;

    // 0x141afc6a9: cmp r13, rbx
    *(bytes<0>*)<sym> = v3475;

    // 0x141afc6b0: cmp rcx, rbx
    *(bytes<0>*)<sym> = v3517;

    // 0x141afc6cb: cmp r9, rsi
    *(bytes<0>*)<sym> = v3629;

    // 0x141afc6ce: adc r12d, r15d
    *(bytes<0>*)<sym> = t315;

    // 0x141afc6d7: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141afc6e4: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = t316;
    *(uint8_t*)0x7fff001fed96 = t317;
    *(uint8_t*)0x7fff001fed95 = t318;
    *(uint8_t*)0x7fff001fed94 = t319;
    *(uint8_t*)0x7fff001fed93 = t320;
    *(uint8_t*)0x7fff001fed92 = t321;
    *(uint8_t*)0x7fff001fed91 = t322;
    *(uint64_t*)0x7fff001fed90 = v3786;

    // 0x141afc703: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = t323;
    *(uint8_t*)0x7fff001fedfe = t324;
    *(uint8_t*)0x7fff001fedfd = t325;
    *(uint8_t*)0x7fff001fedfc = t326;
    *(uint8_t*)0x7fff001fedfb = t327;
    *(uint8_t*)0x7fff001fedfa = t328;
    *(uint8_t*)0x7fff001fedf9 = t329;
    *(uint64_t*)0x7fff001fedf8 = v3836;

    // 0x141afc785: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3988;

    // 0x141afc7b8: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t330;
    *(uint8_t*)0x7fff001fedf6 = t331;
    *(uint8_t*)0x7fff001fedf5 = t332;
    *(uint8_t*)0x7fff001fedf4 = t333;
    *(uint8_t*)0x7fff001fedf3 = t334;
    *(uint8_t*)0x7fff001fedf2 = t335;
    *(uint8_t*)0x7fff001fedf1 = t336;
    *(uint64_t*)0x7fff001fedf0 = v3970;

    // 0x141afc814: cmp r8, rcx
    *(bytes<0>*)<sym> = t337;

    // 0x141afc822: and ecx, edi
    *(bytes<0>*)<sym> = t338;

    // 0x141afc824: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t339;
    *(uint8_t*)0x7fff001fed9e = t340;
    *(uint8_t*)0x7fff001fed9d = t341;
    *(uint8_t*)0x7fff001fed9c = t342;
    *(uint8_t*)0x7fff001fed9b = t343;
    *(uint8_t*)0x7fff001fed9a = t344;
    *(uint8_t*)0x7fff001fed99 = t345;
    *(uint64_t*)0x7fff001fed98 = v4186;

    // 0x141afc8a7: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t346;
    *(uint8_t*)0x7fff001fed3e = t347;
    *(uint8_t*)0x7fff001fed3d = t348;
    *(uint8_t*)0x7fff001fed3c = t349;
    *(uint8_t*)0x7fff001fed3b = t350;
    *(uint8_t*)0x7fff001fed3a = t351;
    *(uint8_t*)0x7fff001fed39 = t352;
    *(uint64_t*)0x7fff001fed38 = v4210;

    // 0x141afc8d3: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t353;
    *(uint8_t*)0x7fff001fed36 = t354;
    *(uint8_t*)0x7fff001fed35 = t355;
    *(uint8_t*)0x7fff001fed34 = t356;
    *(uint8_t*)0x7fff001fed33 = t357;
    *(uint8_t*)0x7fff001fed32 = t358;
    *(uint8_t*)0x7fff001fed31 = t359;
    *(uint64_t*)0x7fff001fed30 = v4306;

    // 0x141afc8fc: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t360;
    *(uint8_t*)0x7fff001fed26 = t361;
    *(uint8_t*)0x7fff001fed25 = t362;
    *(uint8_t*)0x7fff001fed24 = t363;
    *(uint8_t*)0x7fff001fed23 = t364;
    *(uint8_t*)0x7fff001fed22 = t365;
    *(uint8_t*)0x7fff001fed21 = t366;
    *(uint64_t*)0x7fff001fed20 = v4432;

    // 0x141afc948: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t367;
    *(uint8_t*)0x7fff001fed2e = t368;
    *(uint8_t*)0x7fff001fed2d = t369;
    *(uint8_t*)0x7fff001fed2c = t370;
    *(uint8_t*)0x7fff001fed2b = t371;
    *(uint8_t*)0x7fff001fed2a = t372;
    *(uint8_t*)0x7fff001fed29 = t373;
    *(uint64_t*)0x7fff001fed28 = v4526;

    // 0x141afc981: movzx ecx, r8b
    *(bytes<0>*)<sym> = t374;
    *(bytes<0>*)<sym> = t375;

    // 0x141afc985: and edi, ecx
    *(bytes<0>*)<sym> = t376;

    // 0x141afc987: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t377;
    *(uint8_t*)0x7fff001fede6 = t378;
    *(uint8_t*)0x7fff001fede5 = t379;
    *(uint8_t*)0x7fff001fede4 = t380;
    *(uint8_t*)0x7fff001fede3 = t381;
    *(uint8_t*)0x7fff001fede2 = t382;
    *(uint8_t*)0x7fff001fede1 = t383;
    *(uint64_t*)0x7fff001fede0 = v4595;

    // 0x141afca03: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x85;
    *(uint8_t*)0x7fff001fed46 = 0xd1;
    *(uint8_t*)0x7fff001fed45 = 0xa3;
    *(uint8_t*)0x7fff001fed44 = 0x31;
    *(uint8_t*)0x7fff001fed43 = 0xb2;
    *(uint8_t*)0x7fff001fed42 = 0x28;
    *(uint8_t*)0x7fff001fed41 = 0xb5;
    *(uint64_t*)0x7fff001fed40 = v4620;

    // 0x141afca63: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf557dc30aa2f6ca1;

    // 0x141afca75: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4874;

    // 0x141afcb17: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x16;
    *(uint8_t*)0x7fff001fed66 = 0xfe;
    *(uint8_t*)0x7fff001fed65 = 0x7d;
    *(uint8_t*)0x7fff001fed64 = 0x8d;
    *(uint8_t*)0x7fff001fed63 = 0x6f;
    *(uint8_t*)0x7fff001fed62 = 0x9f;
    *(uint8_t*)0x7fff001fed61 = 0x3f;
    *(uint64_t*)0x7fff001fed60 = v4992;

    // 0x141afcb84: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5184;

    // 0x141afcb99: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5222;

    // 0x141afcba0: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5220;

    // 0x141afcbb1: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5253;

    // 0x141afcbbb: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5282;

    // 0x141afcbc2: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5295;

    // 0x141afcc12: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t384;
    *(uint8_t*)0x7fff001fed56 = t385;
    *(uint8_t*)0x7fff001fed55 = t386;
    *(uint8_t*)0x7fff001fed54 = t387;
    *(uint8_t*)0x7fff001fed53 = t388;
    *(uint8_t*)0x7fff001fed52 = t389;
    *(uint8_t*)0x7fff001fed51 = t390;
    *(uint64_t*)0x7fff001fed50 = v5363;

    // 0x141afcc21: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t391;
    *(uint8_t*)0x7fff001fed5e = t392;
    *(uint8_t*)0x7fff001fed5d = t393;
    *(uint8_t*)0x7fff001fed5c = t394;
    *(uint8_t*)0x7fff001fed5b = t395;
    *(uint8_t*)0x7fff001fed5a = t396;
    *(uint8_t*)0x7fff001fed59 = t397;
    *(uint64_t*)0x7fff001fed58 = v5378;

    // 0x141afcc2f: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t398;
    *(uint8_t*)0x7fff001fedc6 = t399;
    *(uint8_t*)0x7fff001fedc5 = t400;
    *(uint8_t*)0x7fff001fedc4 = t401;
    *(uint8_t*)0x7fff001fedc3 = t402;
    *(uint8_t*)0x7fff001fedc2 = t403;
    *(uint8_t*)0x7fff001fedc1 = t404;
    *(uint64_t*)0x7fff001fedc0 = v5393;

    // 0x141afcc48: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t405;
    *(uint8_t*)0x7fff001fed4e = t406;
    *(uint8_t*)0x7fff001fed4d = t407;
    *(uint8_t*)0x7fff001fed4c = t408;
    *(uint8_t*)0x7fff001fed4b = t409;
    *(uint8_t*)0x7fff001fed4a = t410;
    *(uint8_t*)0x7fff001fed49 = t411;
    *(uint64_t*)0x7fff001fed48 = v5412;

    // 0x141afcc77: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x5d;
    *(uint8_t*)0x7fff001fee0e = 0xef;
    *(uint8_t*)0x7fff001fee0d = 0x6e;
    *(uint8_t*)0x7fff001fee0c = 0xc6;
    *(uint8_t*)0x7fff001fee0b = 0xce;
    *(uint8_t*)0x7fff001fee0a = 0x5c;
    *(uint8_t*)0x7fff001fee09 = 0xd3;
    *(uint64_t*)0x7fff001fee08 = v5471;

    // 0x141afcc7f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t412;
    *(uint8_t*)0x7fff001fee1e = t413;
    *(uint8_t*)0x7fff001fee1d = t414;
    *(uint8_t*)0x7fff001fee1c = t415;
    *(uint8_t*)0x7fff001fee1b = t416;
    *(uint8_t*)0x7fff001fee1a = t417;
    *(uint8_t*)0x7fff001fee19 = t418;
    *(uint64_t*)0x7fff001fee18 = v5484;

    // 0x141afcc8a: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t419;
    *(uint8_t*)0x7fff001fed76 = t420;
    *(uint8_t*)0x7fff001fed75 = t421;
    *(uint8_t*)0x7fff001fed74 = t422;
    *(uint8_t*)0x7fff001fed73 = t423;
    *(uint8_t*)0x7fff001fed72 = t424;
    *(uint8_t*)0x7fff001fed71 = t425;
    *(uint64_t*)0x7fff001fed70 = v5497;

    // 0x141afcca3: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = t426;
    *(uint8_t*)0x7fff001ff00e = t427;
    *(uint8_t*)0x7fff001ff00d = t428;
    *(uint8_t*)0x7fff001ff00c = t429;
    *(uint8_t*)0x7fff001ff00b = t430;
    *(uint8_t*)0x7fff001ff00a = t431;
    *(uint8_t*)0x7fff001ff009 = t432;
    *(uint64_t*)0x7fff001ff008 = v5514;

    // 0x141afccc3: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t433;
    *(uint8_t*)0x7fff001fedfe = t434;
    *(uint8_t*)0x7fff001fedfd = t435;
    *(uint8_t*)0x7fff001fedfc = t436;
    *(uint8_t*)0x7fff001fedfb = t437;
    *(uint8_t*)0x7fff001fedfa = t438;
    *(uint8_t*)0x7fff001fedf9 = t439;
    *(uint64_t*)0x7fff001fedf8 = v5540;

    // 0x141afccce: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = t440;
    *(uint8_t*)0x7fff001fed86 = t441;
    *(uint8_t*)0x7fff001fed85 = t442;
    *(uint8_t*)0x7fff001fed84 = t443;
    *(uint8_t*)0x7fff001fed83 = t444;
    *(uint8_t*)0x7fff001fed82 = t445;
    *(uint8_t*)0x7fff001fed81 = t446;
    *(uint64_t*)0x7fff001fed80 = v5562;

    // 0x141afcce3: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t447;
    *(uint8_t*)0x7fff001fed8e = t448;
    *(uint8_t*)0x7fff001fed8d = t449;
    *(uint8_t*)0x7fff001fed8c = t450;
    *(uint8_t*)0x7fff001fed8b = t451;
    *(uint8_t*)0x7fff001fed8a = t452;
    *(uint8_t*)0x7fff001fed89 = t453;
    *(uint64_t*)0x7fff001fed88 = v5579;

    // 0x141afcd22: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t454;
    *(uint8_t*)0x7fff001fedee = t455;
    *(uint8_t*)0x7fff001feded = t456;
    *(uint8_t*)0x7fff001fedec = t457;
    *(uint8_t*)0x7fff001fedeb = t458;
    *(uint8_t*)0x7fff001fedea = t459;
    *(uint8_t*)0x7fff001fede9 = t460;
    *(uint64_t*)0x7fff001fede8 = v5642;

    // 0x141afcd85: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t461;
    *(uint8_t*)0x7fff001fedf6 = t462;
    *(uint8_t*)0x7fff001fedf5 = t463;
    *(uint8_t*)0x7fff001fedf4 = t464;
    *(uint8_t*)0x7fff001fedf3 = t465;
    *(uint8_t*)0x7fff001fedf2 = t466;
    *(uint8_t*)0x7fff001fedf1 = t467;
    *(uint64_t*)0x7fff001fedf0 = v5752;

    // 0x141afcdb2: add qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t468;
    *(uint8_t*)0x7fff001fed96 = t469;
    *(uint8_t*)0x7fff001fed95 = t470;
    *(uint8_t*)0x7fff001fed94 = t471;
    *(uint8_t*)0x7fff001fed93 = t472;
    *(uint8_t*)0x7fff001fed92 = t473;
    *(uint8_t*)0x7fff001fed91 = t474;
    *(uint64_t*)0x7fff001fed90 = t172;

    // 0x141afcf29: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t475;
    *(uint8_t*)0x7fff001fee1e = t476;
    *(uint8_t*)0x7fff001fee1d = t477;
    *(uint8_t*)0x7fff001fee1c = t478;
    *(uint8_t*)0x7fff001fee1b = t479;
    *(uint8_t*)0x7fff001fee1a = t480;
    *(uint8_t*)0x7fff001fee19 = t481;
    *(uint64_t*)0x7fff001fee18 = v6248;

    // 0x141afcfec: mov qword ptr [r10], r13
    *(uint8_t*)0x7fff001fee47 = t482;
    *(uint8_t*)0x7fff001fee46 = t483;
    *(uint8_t*)0x7fff001fee45 = t484;
    *(uint8_t*)0x7fff001fee44 = t485;
    *(uint8_t*)0x7fff001fee43 = t486;
    *(uint8_t*)0x7fff001fee42 = t487;
    *(uint8_t*)0x7fff001fee41 = t488;
    *(uint64_t*)0x7fff001fee40 = v6088;

    // 0x141afcff3: mov qword ptr [r10 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t489;
    *(uint8_t*)0x7fff001fee4e = t490;
    *(uint8_t*)0x7fff001fee4d = t491;
    *(uint8_t*)0x7fff001fee4c = t492;
    *(uint8_t*)0x7fff001fee4b = t493;
    *(uint8_t*)0x7fff001fee4a = t494;
    *(uint8_t*)0x7fff001fee49 = t495;
    *(uint64_t*)0x7fff001fee48 = v6473;

    // 0x141afcffe: mov qword ptr [r10 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t496;
    *(uint8_t*)0x7fff001fee76 = t497;
    *(uint8_t*)0x7fff001fee75 = t498;
    *(uint8_t*)0x7fff001fee74 = t499;
    *(uint8_t*)0x7fff001fee73 = t500;
    *(uint8_t*)0x7fff001fee72 = t501;
    *(uint8_t*)0x7fff001fee71 = t502;
    *(uint64_t*)0x7fff001fee70 = v6486;

    // 0x141afd009: mov qword ptr [r10 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t503;
    *(uint8_t*)0x7fff001fef2e = t504;
    *(uint8_t*)0x7fff001fef2d = t505;
    *(uint8_t*)0x7fff001fef2c = t506;
    *(uint8_t*)0x7fff001fef2b = t507;
    *(uint8_t*)0x7fff001fef2a = t508;
    *(uint8_t*)0x7fff001fef29 = t509;
    *(uint64_t*)0x7fff001fef28 = v6499;

    // 0x141afd010: mov qword ptr [r10 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t510;
    *(uint8_t*)0x7fff001fef36 = t511;
    *(uint8_t*)0x7fff001fef35 = t512;
    *(uint8_t*)0x7fff001fef34 = t513;
    *(uint8_t*)0x7fff001fef33 = t514;
    *(uint8_t*)0x7fff001fef32 = t515;
    *(uint8_t*)0x7fff001fef31 = t516;
    *(uint64_t*)0x7fff001fef30 = v6346;

    // 0x141afd017: mov qword ptr [r10 + 0xf8], r12
    *(uint8_t*)0x7fff001fef3f = t517;
    *(uint8_t*)0x7fff001fef3e = t518;
    *(uint8_t*)0x7fff001fef3d = t519;
    *(uint8_t*)0x7fff001fef3c = t520;
    *(uint8_t*)0x7fff001fef3b = t521;
    *(uint8_t*)0x7fff001fef3a = t522;
    *(uint8_t*)0x7fff001fef39 = t523;
    *(uint64_t*)0x7fff001fef38 = v6420;

    // 0x141afd02b: movzx ecx, cl
    *(bytes<0>*)<sym> = t524;
    *(bytes<0>*)<sym> = t525;

    // 0x141afd049: mov qword ptr [r10 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t526;
    *(uint8_t*)0x7fff001fef96 = t527;
    *(uint8_t*)0x7fff001fef95 = t528;
    *(uint8_t*)0x7fff001fef94 = t529;
    *(uint8_t*)0x7fff001fef93 = t530;
    *(uint8_t*)0x7fff001fef92 = t531;
    *(uint8_t*)0x7fff001fef91 = t532;
    *(uint64_t*)0x7fff001fef90 = v6585;

    // 0x141afd05b: mov qword ptr [r10 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t533;
    *(uint8_t*)0x7fff001fefb6 = t534;
    *(uint8_t*)0x7fff001fefb5 = t535;
    *(uint8_t*)0x7fff001fefb4 = t536;
    *(uint8_t*)0x7fff001fefb3 = t537;
    *(uint8_t*)0x7fff001fefb2 = t538;
    *(uint8_t*)0x7fff001fefb1 = t539;
    *(uint64_t*)0x7fff001fefb0 = v6608;

    // 0x141afd0ef: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t540;
    *(uint8_t*)0x7fff001fefde = t541;
    *(uint8_t*)0x7fff001fefdd = t542;
    *(uint8_t*)0x7fff001fefdc = t543;
    *(uint8_t*)0x7fff001fefdb = t544;
    *(uint8_t*)0x7fff001fefda = t545;
    *(uint8_t*)0x7fff001fefd9 = t546;
    *(uint64_t*)0x7fff001fefd8 = v6787;

    // 0x140406c39: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x6c;
    *(uint64_t*)0x7fff001fee38 = 0x140406c3e;

    // 0x140406c46: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x6c;
    *(uint64_t*)0x7fff001feff8 = 0x140406c4a;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;
```
