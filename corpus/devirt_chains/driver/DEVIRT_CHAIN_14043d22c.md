# Devirtualized pseudocode — chain driver_14043d22c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043d22c` |
| seed | `0xccb999405f4a828f` |
| insns_emulated | `3620` |
| expected_insns | `977` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x95376691a760ee0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 925 |
| raw mem_writes | 6328 |
| stmts after lifting | 2175 |
| constant-only writes before fold | 1078 |
| constant-only writes after fold  | 1078 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 543 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.42 |

## Final register state (meta.final_regs)

```
   rax = 0x95376691a760d9e0
   rcx = 0x14032bb38
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x95376691a760ee0c
```

## CSE common sub-expressions

```
    t1 = (v4084 ^ v4082)
    t2 = (v4086 * v4082)
    t3 = (v4097 >> 0x3c)
    t4 = (v4106 >> 0x20)
    t5 = (v4108 >> (zext<64>(extract<7:0>(v4099)) & 0x3f))
    t6 = (v4115 ^ v4093)
    t7 = (v4140 * v4082)
    t8 = (v4153 ^ v4151)
    t9 = (v4155 * v4151)
   t10 = (v4166 >> 0x3c)
   t11 = (v4175 >> 0x20)
   t12 = (v4177 >> (zext<64>(extract<7:0>(v4168)) & 0x3f))
   t13 = (v4184 ^ v4162)
   t14 = (v4191 * v4151)
   t15 = (v4198 ^ v4147)
   t16 = (v4209 ^ v4202)
   t17 = (v4220 ^ v4218)
   t18 = (v4222 * v4218)
   t19 = (v4233 >> 0x3c)
   t20 = (v4242 >> 0x20)
   t21 = (v4244 >> (zext<64>(extract<7:0>(v4235)) & 0x3f))
   t22 = (v4251 ^ v4229)
   t23 = (v4258 * v4218)
   t24 = (v4265 ^ v4147)
   t25 = (v4276 ^ v4269)
   t26 = (v4278 | v4211)
   t27 = concat(0xf00bda0b30490f, ((v4334 == 1) ? 0x1 : 0x0))
   t28 = (v4351 ^ v4349)
   t29 = (v4353 * v4349)
   t30 = (v4364 >> 0x3c)
   t31 = (v4373 >> 0x20)
   t32 = (v4375 >> (zext<64>(extract<7:0>(v4366)) & 0x3f))
   t33 = (v4382 ^ v4360)
   t34 = (v4395 * v4349)
   t35 = concat(0x0, (0x1 & ((v4334 == 1) ? 0x1 : 0x0)))
   t36 = (v4402 ^ v4147)
   t37 = concat(0x0, ((v4430 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4437)
   t39 = zext<?>(v4440)
   t40 = (v4461 ^ v4459)
   t41 = (v4463 * v4459)
   t42 = (v4474 >> 0x3c)
   t43 = (v4483 >> 0x20)
   t44 = (v4485 >> (zext<64>(extract<7:0>(v4476)) & 0x3f))
   t45 = (v4492 ^ v4470)
   t46 = (v4499 * v4459)
   t47 = (v4506 ^ v4147)
   t48 = (v4536 - v4528)
   t49 = (v4546 + v4538)
   t50 = (v4548 * v4441)
   t51 = (v4556 + v4528)
   t52 = (v4568 * v3977)
   t53 = (v4576 ^ v4574)
   t54 = (v4578 * v4574)
   t55 = (v4589 >> 0x3c)
   t56 = (v4598 >> 0x20)
   t57 = (v4600 >> (zext<64>(extract<7:0>(v4591)) & 0x3f))
   t58 = (v4607 ^ v4585)
   t59 = (v4623 ^ v4621)
   t60 = (v4625 * v4621)
   t61 = (v4636 >> 0x3c)
   t62 = (v4645 >> 0x20)
   t63 = (v4647 >> (zext<64>(extract<7:0>(v4638)) & 0x3f))
   t64 = (v4614 * v4574)
   t65 = (v4654 ^ v4632)
   t66 = (v4665 * v4621)
   t67 = (v4672 ^ v4661)
   t68 = (v4685 ^ v4683)
   t69 = (v4687 * v4683)
   t70 = (v4698 >> 0x3c)
   t71 = (v4707 >> 0x20)
   t72 = (v4709 >> (zext<64>(extract<7:0>(v4700)) & 0x3f))
   t73 = (v4723 ^ v4676)
   t74 = (v4716 ^ v4694)
   t75 = (v4732 * v4683)
   t76 = (v4739 ^ v4661)
   t77 = (v4750 ^ v4743)
   t78 = concat(extract<63:8>(v4415), 0x1)
   t79 = zext<?>(v4761)
   t80 = concat(extract<63:8>(v4762), 0x1)
   t81 = (v4773 - v4560)
   t82 = (v4752 | v4725)
   t83 = concat(extract<63:8>(v4800), ((v4805 == 1) ? 0x1 : 0x0))
   t84 = (v4811 ^ v4809)
   t85 = (v4813 * v4809)
   t86 = (v4824 >> 0x3c)
   t87 = (v4833 >> 0x20)
   t88 = (v4835 >> (zext<64>(extract<7:0>(v4826)) & 0x3f))
   t89 = (v4842 ^ v4820)
   t90 = (v4859 * v4809)
   t91 = concat(extract<63:8>(v4800), (((v4805 == 1) ? 0x1 : 0x0) & 0x1))
   t92 = (v4866 ^ v4661)
   t93 = concat(0x0, ((v4899 == 1) ? 0x1 : 0x0))
   t94 = (v4570 ^ v4905)
   t95 = (v4907 * v4905)
   t96 = (v4918 >> 0x3c)
   t97 = (v4927 >> 0x20)
   t98 = (v4929 >> (zext<64>(extract<7:0>(v4920)) & 0x3f))
   t99 = zext<?>(v4944)
  t100 = zext<?>(v4947)
  t101 = (v4936 ^ v4914)
  t102 = (v4966 * v4905)
  t103 = (v4973 ^ v4661)
  t104 = (v4995 - v4560)
  t105 = (v4997 - v4796)
  t106 = (v5028 ^ v5026)
  t107 = (v5030 * v5026)
  t108 = (v5041 >> 0x3c)
  t109 = (v5050 >> 0x20)
  t110 = (v5052 >> (zext<64>(extract<7:0>(v5043)) & 0x3f))
  t111 = (v5066 + v5018)
  t112 = (v5059 ^ v5037)
  t113 = (v5076 * v5026)
  t114 = (v5089 ^ v5087)
  t115 = (v5091 * v5087)
  t116 = (v5102 >> 0x3c)
  t117 = (v5111 >> 0x20)
  t118 = (v5113 >> (zext<64>(extract<7:0>(v5104)) & 0x3f))
  t119 = (v5120 ^ v5098)
  t120 = (v5127 * v5087)
  t121 = (v5083 ^ v5134)
  t122 = (v5147 ^ v5145)
  t123 = (v5149 * v5145)
  t124 = (v5160 >> 0x3c)
  t125 = (v5169 >> 0x20)
  t126 = (v5171 >> (zext<64>(extract<7:0>(v5162)) & 0x3f))
  t127 = (v5185 ^ v5138)
  t128 = (v5178 ^ v5156)
  t129 = (v5194 * v5145)
  t130 = (v5201 ^ v5134)
  t131 = (v5212 ^ v5205)
  t132 = (v5068 * v4948)
  t133 = (v5005 + v5221)
  t134 = (v5236 + v4560)
  t135 = (v5246 - v5238)
  t136 = (v5214 | v5187)
  t137 = concat(0x0, ((v5278 == 1) ? 0x1 : 0x0))
  t138 = (v5318 ^ v5316)
  t139 = (v5320 * v5316)
  t140 = (v5331 >> 0x3c)
  t141 = (v5340 >> 0x20)
  t142 = (v5342 >> (zext<64>(extract<7:0>(v5333)) & 0x3f))
  t143 = concat(0x0, (((v5278 == 1) ? 0x1 : 0x0) & 0x1))
  t144 = (v5349 ^ v5327)
  t145 = (v5378 * v5316)
  t146 = (v5385 ^ v5134)
  t147 = concat(0x0, ((v5411 == 1) ? 0x1 : 0x0))
  t148 = (v3975 ^ v5415)
  t149 = (v5417 * v5415)
  t150 = (v5428 >> 0x3c)
  t151 = (v5437 >> 0x20)
  t152 = (v5439 >> (zext<64>(extract<7:0>(v5430)) & 0x3f))
  t153 = zext<?>(v5454)
  t154 = zext<?>(v5459)
  t155 = (v5446 ^ v5424)
  t156 = (v5467 * v5415)
  t157 = (v5474 ^ v5134)
  t158 = (v5496 - v4560)
  t159 = (v5498 - v4796)
  t160 = (v5506 - v5221)
  t161 = (v5514 - v5269)
  t162 = (v5530 + v5522)
  t163 = (v5238 + v5540)
  t164 = (v5542 + v5269)
  t165 = (v5558 + v5550)
  t166 = (v5532 * v5460)
  t167 = (v5560 + v5568)
  t168 = (v5460 | v5256)
  t169 = (v5714 | v5683)
  t170 = (v5721 | v5728)
  t171 = (v5772 | v5728)
  t172 = (v5681 * v5728)
  t173 = (v5855 * v5728)
  t174 = (v5728 | v5628)
  t175 = (v5887 * v5889)
  t176 = (v5947 | v5779)
  t177 = (v5956 * v5889)
  t178 = (v5964 * v5962)
  t179 = (v5966 + v5891)
  t180 = (v5958 * v5885)
  t181 = (v5991 * v5889)
  t182 = (v5993 + v3910)
  t183 = (v5997 + v5984)
  t184 = (v6013 + v6005)
  t185 = (v6023 * v5889)
  t186 = (v5889 * v5962)
  t187 = (v6025 + v5978)
  t188 = (v6033 * v6041)
  t189 = (v5978 - v6043)
  t190 = (v6015 + v6047)
  t191 = (v6029 + v6047)
  t192 = (v6043 + v5970)
  t193 = (v6063 - v6079)
  t194 = (v6071 + v6079)
  t195 = (v6083 * v5460)
  t196 = (v6091 + v6099)
  t197 = (v6198 & v6194)
  t198 = (v6207 | v6200)
  t199 = (v6216 * v6209)
  t200 = (v6218 - v6196)
  t201 = (v6234 * v6196)
  t202 = (v6236 - v6230)
  t203 = (v6240 * v6041)
  t204 = (v6250 + v6230)
  t205 = (v6196 + v6254)
  t206 = -(v6254)
  t207 = (v6270 * v5683)
  t208 = (v6278 + v6262)
  t209 = (v6303 - v6141)
  t210 = (v6313 + v6305)
  t211 = (v5730 | v6248)
  t212 = (v6323 * v6315)
  t213 = (v6336 + v6330)
  t214 = (v6371 * v6373)
  t215 = (v6373 - v6150)
  t216 = (v6379 + v6387)
  t217 = (v5940 * v6389)
  t218 = (v6150 + v6397)
  t219 = (v6367 - v6401)
  t220 = (v6417 + v6409)
  t221 = (v6375 - v6401)
  t222 = (v6433 - v6429)
  t223 = (v6441 + v6387)
  t224 = (v6389 - v6397)
  t225 = (v6457 - v6429)
  t226 = (v6429 + v6401)
  t227 = (v6449 * v6481)
  t228 = (v6465 - v6483)
  t229 = (v6473 + v6483)
  t230 = (v6503 + v6495)
  t231 = (v6487 * v6513)
  t232 = (v6505 + v6515)
  t233 = (v6621 * v6481)
  t234 = (v6635 - v6629)
  t235 = (v6643 + v3589)
  t236 = (v6683 - v6699)
  t237 = (v6703 - v6629)
  t238 = (v6691 + v6629)
  t239 = (v6719 + v6699)
  t240 = (v6711 * v5460)
  t241 = (v6727 + v6735)
  t242 = (v6772 | v6513)
  t243 = (v6776 | v6633)
  t244 = (v6785 * v6764)
  t245 = (v5949 * v6929)
  t246 = -(v6937)
  t247 = (v6941 - v6917)
  t248 = (v6949 + v6927)
  t249 = (v6929 - v6937)
  t250 = (v6937 + v6917)
  t251 = (v6957 * v6633)
  t252 = (v6965 - v6981)
  t253 = (v6973 + v6981)
  t254 = (v7001 + v6993)
  t255 = (v6985 * v6774)
  t256 = (v7003 + v7011)
  t257 = (v7065 | v6633)
  t258 = (v7072 * v7048)
  t259 = (v7104 - v7102)
  t260 = (v7114 + v7106)
  t261 = (v5845 - v7130)
  t262 = (v7140 + v7132)
  t263 = (v7160 * v7156)
  t264 = (v7166 * v7156)
  t265 = (v7172 & v7154)
  t266 = (v7162 + v7154)
  t267 = (v7197 * v7154)
  t268 = (v7199 + v7168)
  t269 = (v7203 * v6783)
  t270 = (v7168 - v7211)
  t271 = (v7223 - v7154)
  t272 = (v7225 + v7181)
  t273 = (v7211 + v7189)
  t274 = (v7215 - v7251)
  t275 = (v7241 + v7251)
  t276 = (v7255 * v7271)
  t277 = (v7263 + v7273)
  t278 = (v7296 - v5634)
  t279 = (v7298 - v7102)
  t280 = (v7306 - v7126)
  t281 = (v7324 + v7322)
  t282 = (v7326 * v6783)
  t283 = (v7338 - v5634)
  t284 = (v7340 - v7102)
  t285 = (v7348 - v7126)
  t286 = (v7356 - v7334)
  t287 = (v7374 + v7372)
  t288 = (v7386 + v7102)
  t289 = (v7394 + v7126)
  t290 = (v7402 + v7334)
  t291 = (v7418 + v7410)
  t292 = (v7376 * v7271)
  t293 = (v7420 + v7428)
  t294 = (v7453 + v4510)
  t295 = (v7132 - v7150)
  t296 = (v7494 + v7486)
  t297 = (v7496 * v6783)
  t298 = (v7486 - v7504)
  t299 = (v7516 + v7508)
  t300 = (v7508 - v7526)
  t301 = (v7538 + v7530)
  t302 = (v7540 * v7271)
  t303 = (v7560 + v7130)
  t304 = (v7568 + v7150)
  t305 = (v7576 + v7504)
  t306 = (v7584 + v7526)
  t307 = (v7592 + v7548)
  t308 = (v7608 + v7600)
  t309 = (v7610 + v5583)
  t310 = extract<63:56>(v2048)
  t311 = extract<55:48>(v2048)
  t312 = extract<47:40>(v2048)
  t313 = extract<39:32>(v2048)
  t314 = extract<31:24>(v2048)
  t315 = extract<23:16>(v2048)
  t316 = extract<15:8>(v2048)
  t317 = extract<63:56>(v2050)
  t318 = extract<55:48>(v2050)
  t319 = extract<47:40>(v2050)
  t320 = extract<39:32>(v2050)
  t321 = extract<31:24>(v2050)
  t322 = extract<23:16>(v2050)
  t323 = extract<15:8>(v2050)
  t324 = extract<63:56>(v2054)
  t325 = extract<55:48>(v2054)
  t326 = extract<47:40>(v2054)
  t327 = extract<39:32>(v2054)
  t328 = extract<31:24>(v2054)
  t329 = extract<23:16>(v2054)
  t330 = extract<15:8>(v2054)
  t331 = extract<63:56>(v2058)
  t332 = extract<55:48>(v2058)
  t333 = extract<47:40>(v2058)
  t334 = extract<39:32>(v2058)
  t335 = extract<31:24>(v2058)
  t336 = extract<23:16>(v2058)
  t337 = extract<15:8>(v2058)
  t338 = extract<63:56>(v2056)
  t339 = extract<55:48>(v2056)
  t340 = extract<47:40>(v2056)
  t341 = extract<39:32>(v2056)
  t342 = extract<31:24>(v2056)
  t343 = extract<23:16>(v2056)
  t344 = extract<15:8>(v2056)
  t345 = extract<63:56>(v2051)
  t346 = extract<55:48>(v2051)
  t347 = extract<47:40>(v2051)
  t348 = extract<39:32>(v2051)
  t349 = extract<31:24>(v2051)
  t350 = extract<23:16>(v2051)
  t351 = extract<15:8>(v2051)
  t352 = extract<63:56>(v2053)
  t353 = extract<55:48>(v2053)
  t354 = extract<47:40>(v2053)
  t355 = extract<39:32>(v2053)
  t356 = extract<31:24>(v2053)
  t357 = extract<23:16>(v2053)
  t358 = extract<15:8>(v2053)
  t359 = extract<63:56>(v2055)
  t360 = extract<55:48>(v2055)
  t361 = extract<47:40>(v2055)
  t362 = extract<39:32>(v2055)
  t363 = extract<31:24>(v2055)
  t364 = extract<23:16>(v2055)
  t365 = extract<15:8>(v2055)
  t366 = extract<63:56>(v2057)
  t367 = extract<55:48>(v2057)
  t368 = extract<47:40>(v2057)
  t369 = extract<39:32>(v2057)
  t370 = extract<31:24>(v2057)
  t371 = extract<23:16>(v2057)
  t372 = extract<15:8>(v2057)
  t373 = extract<63:56>(v2403)
  t374 = extract<55:48>(v2403)
  t375 = extract<47:40>(v2403)
  t376 = extract<39:32>(v2403)
  t377 = extract<31:24>(v2403)
  t378 = extract<23:16>(v2403)
  t379 = extract<15:8>(v2403)
  t380 = extract<63:56>(v2059)
  t381 = extract<55:48>(v2059)
  t382 = extract<47:40>(v2059)
  t383 = extract<39:32>(v2059)
  t384 = extract<31:24>(v2059)
  t385 = extract<23:16>(v2059)
  t386 = extract<15:8>(v2059)
  t387 = extract<63:56>(v2049)
  t388 = extract<55:48>(v2049)
  t389 = extract<47:40>(v2049)
  t390 = extract<39:32>(v2049)
  t391 = extract<31:24>(v2049)
  t392 = extract<23:16>(v2049)
  t393 = extract<15:8>(v2049)
  t394 = extract<63:56>(v3871)
  t395 = extract<55:48>(v3871)
  t396 = extract<47:40>(v3871)
  t397 = extract<39:32>(v3871)
  t398 = extract<31:24>(v3871)
  t399 = extract<23:16>(v3871)
  t400 = extract<15:8>(v3871)
  t401 = extract<63:56>(v3884)
  t402 = extract<55:48>(v3884)
  t403 = extract<47:40>(v3884)
  t404 = extract<39:32>(v3884)
  t405 = extract<31:24>(v3884)
  t406 = extract<23:16>(v3884)
  t407 = extract<15:8>(v3884)
  t408 = extract<63:56>(v3897)
  t409 = extract<55:48>(v3897)
  t410 = extract<47:40>(v3897)
  t411 = extract<39:32>(v3897)
  t412 = extract<31:24>(v3897)
  t413 = extract<23:16>(v3897)
  t414 = extract<15:8>(v3897)
  t415 = extract<63:56>(v3923)
  t416 = extract<55:48>(v3923)
  t417 = extract<47:40>(v3923)
  t418 = extract<39:32>(v3923)
  t419 = extract<31:24>(v3923)
  t420 = extract<23:16>(v3923)
  t421 = extract<15:8>(v3923)
  t422 = extract<63:56>(v3936)
  t423 = extract<55:48>(v3936)
  t424 = extract<47:40>(v3936)
  t425 = extract<39:32>(v3936)
  t426 = extract<31:24>(v3936)
  t427 = extract<23:16>(v3936)
  t428 = extract<15:8>(v3936)
  t429 = extract<63:56>(v3962)
  t430 = extract<55:48>(v3962)
  t431 = extract<47:40>(v3962)
  t432 = extract<39:32>(v3962)
  t433 = extract<31:24>(v3962)
  t434 = extract<23:16>(v3962)
  t435 = extract<15:8>(v3962)
  t436 = extract<63:56>(v3977)
  t437 = extract<55:48>(v3977)
  t438 = extract<47:40>(v3977)
  t439 = extract<39:32>(v3977)
  t440 = extract<31:24>(v3977)
  t441 = extract<23:16>(v3977)
  t442 = extract<15:8>(v3977)
  t443 = (v4415 - v4422)
  t444 = (0x1 & ((v4334 == 1) ? 0x1 : 0x0))
  t445 = zext<?>(v4436)
  t446 = (extract<31:0>(v4434) & v4437)
  t447 = extract<63:56>(v4441)
  t448 = extract<55:48>(v4441)
  t449 = extract<47:40>(v4441)
  t450 = extract<39:32>(v4441)
  t451 = extract<31:24>(v4440)
  t452 = extract<23:16>(v4440)
  t453 = extract<15:8>(v4440)
  t454 = extract<63:56>(v4510)
  t455 = extract<55:48>(v4510)
  t456 = extract<47:40>(v4510)
  t457 = extract<39:32>(v4510)
  t458 = extract<31:24>(v4510)
  t459 = extract<23:16>(v4510)
  t460 = extract<15:8>(v4510)
  t461 = extract<31:0>(v4759)
  t462 = (v4877 - v4884)
  t463 = (((v4805 == 1) ? 0x1 : 0x0) & 0x1)
  t464 = zext<?>(v4943)
  t465 = (extract<31:0>(v4903) & v4944)
  t466 = extract<63:56>(v4948)
  t467 = extract<55:48>(v4948)
  t468 = extract<47:40>(v4948)
  t469 = extract<39:32>(v4948)
  t470 = extract<31:24>(v4947)
  t471 = extract<23:16>(v4947)
  t472 = extract<15:8>(v4947)
  t473 = extract<63:56>(v4977)
  t474 = extract<55:48>(v4977)
  t475 = extract<47:40>(v4977)
  t476 = extract<39:32>(v4977)
  t477 = extract<31:24>(v4977)
  t478 = extract<23:16>(v4977)
  t479 = extract<15:8>(v4977)
  t480 = extract<63:56>(v4796)
  t481 = extract<55:48>(v4796)
  t482 = extract<47:40>(v4796)
  t483 = extract<39:32>(v4796)
  t484 = extract<31:24>(v4796)
  t485 = extract<23:16>(v4796)
  t486 = extract<15:8>(v4796)
  t487 = (v5389 - v5396)
  t488 = (((v5278 == 1) ? 0x1 : 0x0) & 0x1)
  t489 = zext<?>(v5453)
  t490 = (extract<31:0>(v5457) & v5454)
  t491 = extract<63:56>(v5478)
  t492 = extract<55:48>(v5478)
  t493 = extract<47:40>(v5478)
  t494 = extract<39:32>(v5478)
  t495 = extract<31:24>(v5478)
  t496 = extract<23:16>(v5478)
  t497 = extract<15:8>(v5478)
  t498 = extract<63:56>(v5460)
  t499 = extract<55:48>(v5460)
  t500 = extract<47:40>(v5460)
  t501 = extract<39:32>(v5460)
  t502 = extract<31:24>(v5459)
  t503 = extract<23:16>(v5459)
  t504 = extract<15:8>(v5459)
  t505 = extract<63:56>(v5583)
  t506 = extract<55:48>(v5583)
  t507 = extract<47:40>(v5583)
  t508 = extract<39:32>(v5583)
  t509 = extract<31:24>(v5583)
  t510 = extract<23:16>(v5583)
  t511 = extract<15:8>(v5583)
  t512 = extract<63:56>(v5683)
  t513 = extract<55:48>(v5683)
  t514 = extract<47:40>(v5683)
  t515 = extract<39:32>(v5683)
  t516 = extract<31:24>(v5683)
  t517 = extract<23:16>(v5683)
  t518 = extract<15:8>(v5683)
  t519 = extract<63:56>(v5781)
  t520 = extract<55:48>(v5781)
  t521 = extract<47:40>(v5781)
  t522 = extract<39:32>(v5781)
  t523 = extract<31:24>(v5781)
  t524 = extract<23:16>(v5781)
  t525 = extract<15:8>(v5781)
  t526 = extract<63:56>(v5799)
  t527 = extract<55:48>(v5799)
  t528 = extract<47:40>(v5799)
  t529 = extract<39:32>(v5799)
  t530 = extract<31:24>(v5799)
  t531 = extract<23:16>(v5799)
  t532 = extract<15:8>(v5799)
  t533 = extract<63:56>(v5863)
  t534 = extract<55:48>(v5863)
  t535 = extract<47:40>(v5863)
  t536 = extract<39:32>(v5863)
  t537 = extract<31:24>(v5863)
  t538 = extract<23:16>(v5863)
  t539 = extract<15:8>(v5863)
  t540 = extract<63:56>(v6111)
  t541 = extract<55:48>(v6111)
  t542 = extract<47:40>(v6111)
  t543 = extract<39:32>(v6111)
  t544 = extract<31:24>(v6111)
  t545 = extract<23:16>(v6111)
  t546 = extract<15:8>(v6111)
  t547 = extract<63:56>(v6103)
  t548 = extract<55:48>(v6103)
  t549 = extract<47:40>(v6103)
  t550 = extract<39:32>(v6103)
  t551 = extract<31:24>(v6103)
  t552 = extract<23:16>(v6103)
  t553 = extract<15:8>(v6103)
  t554 = extract<63:56>(v6282)
  t555 = extract<55:48>(v6282)
  t556 = extract<47:40>(v6282)
  t557 = extract<39:32>(v6282)
  t558 = extract<31:24>(v6282)
  t559 = extract<23:16>(v6282)
  t560 = extract<15:8>(v6282)
  t561 = extract<63:56>(v6344)
  t562 = extract<55:48>(v6344)
  t563 = extract<47:40>(v6344)
  t564 = extract<39:32>(v6344)
  t565 = extract<31:24>(v6344)
  t566 = extract<23:16>(v6344)
  t567 = extract<15:8>(v6344)
  t568 = extract<63:56>(v6519)
  t569 = extract<55:48>(v6519)
  t570 = extract<47:40>(v6519)
  t571 = extract<39:32>(v6519)
  t572 = extract<31:24>(v6519)
  t573 = extract<23:16>(v6519)
  t574 = extract<15:8>(v6519)
  t575 = extract<63:56>(v6739)
  t576 = extract<55:48>(v6739)
  t577 = extract<47:40>(v6739)
  t578 = extract<39:32>(v6739)
  t579 = extract<31:24>(v6739)
  t580 = extract<23:16>(v6739)
  t581 = extract<15:8>(v6739)
  t582 = extract<63:56>(v6796)
  t583 = extract<55:48>(v6796)
  t584 = extract<47:40>(v6796)
  t585 = extract<39:32>(v6796)
  t586 = extract<31:24>(v6796)
  t587 = extract<23:16>(v6796)
  t588 = extract<15:8>(v6796)
  t589 = extract<63:56>(v7015)
  t590 = extract<55:48>(v7015)
  t591 = extract<47:40>(v7015)
  t592 = extract<39:32>(v7015)
  t593 = extract<31:24>(v7015)
  t594 = extract<23:16>(v7015)
  t595 = extract<15:8>(v7015)
  t596 = extract<63:56>(v7083)
  t597 = extract<55:48>(v7083)
  t598 = extract<47:40>(v7083)
  t599 = extract<39:32>(v7083)
  t600 = extract<31:24>(v7083)
  t601 = extract<23:16>(v7083)
  t602 = extract<15:8>(v7083)
  t603 = extract<63:56>(v7277)
  t604 = extract<55:48>(v7277)
  t605 = extract<47:40>(v7277)
  t606 = extract<39:32>(v7277)
  t607 = extract<31:24>(v7277)
  t608 = extract<23:16>(v7277)
  t609 = extract<15:8>(v7277)
  t610 = extract<63:56>(v7432)
  t611 = extract<55:48>(v7432)
  t612 = extract<47:40>(v7432)
  t613 = extract<39:32>(v7432)
  t614 = extract<31:24>(v7432)
  t615 = extract<23:16>(v7432)
  t616 = extract<15:8>(v7432)
  t617 = extract<63:56>(v7461)
  t618 = extract<55:48>(v7461)
  t619 = extract<47:40>(v7461)
  t620 = extract<39:32>(v7461)
  t621 = extract<31:24>(v7461)
  t622 = extract<23:16>(v7461)
  t623 = extract<15:8>(v7461)
  t624 = extract<7:0>(v7684)
  t625 = (0x2 * extract<7:0>(v7684))
  t626 = (0x3 * extract<7:0>(v7684))
  t627 = (0x4 * extract<7:0>(v7684))
  t628 = (0x5 * extract<7:0>(v7684))
  t629 = (0x6 * extract<7:0>(v7684))
  t630 = (0x7 * extract<7:0>(v7684))
  t631 = (0x8 * extract<7:0>(v7684))
  t632 = (0x9 * extract<7:0>(v7684))
  t633 = (0xa * extract<7:0>(v7684))
  t634 = (0xb * extract<7:0>(v7684))
  t635 = (0xc * extract<7:0>(v7684))
  t636 = (0xd * extract<7:0>(v7684))
  t637 = (0xe * extract<7:0>(v7684))
  t638 = (0xf * extract<7:0>(v7684))
  t639 = (0x10 * extract<7:0>(v7684))
  t640 = (0x11 * extract<7:0>(v7684))
  t641 = (0x12 * extract<7:0>(v7684))
  t642 = (0x13 * extract<7:0>(v7684))
  t643 = (0x14 * extract<7:0>(v7684))
  t644 = (0x15 * extract<7:0>(v7684))
  t645 = (0x16 * extract<7:0>(v7684))
  t646 = (0x17 * extract<7:0>(v7684))
  t647 = (0x18 * extract<7:0>(v7684))
  t648 = (0x19 * extract<7:0>(v7684))
  t649 = (0x1a * extract<7:0>(v7684))
  t650 = (0x1b * extract<7:0>(v7684))
  t651 = (0x1c * extract<7:0>(v7684))
  t652 = (0x1d * extract<7:0>(v7684))
  t653 = (0x1e * extract<7:0>(v7684))
  t654 = (0x1f * extract<7:0>(v7684))
  t655 = (0x20 * extract<7:0>(v7684))
  t656 = (0x21 * extract<7:0>(v7684))
  t657 = (0x22 * extract<7:0>(v7684))
  t658 = (0x23 * extract<7:0>(v7684))
  t659 = (0x24 * extract<7:0>(v7684))
  t660 = (0x25 * extract<7:0>(v7684))
  t661 = (0x26 * extract<7:0>(v7684))
  t662 = (0x27 * extract<7:0>(v7684))
  t663 = (0x28 * extract<7:0>(v7684))
  t664 = (0x29 * extract<7:0>(v7684))
  t665 = (0x2a * extract<7:0>(v7684))
  t666 = (0x2b * extract<7:0>(v7684))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141940e22: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140610c28: mov rbp, rsp
    rbp = v2770;

    // 0x140610c37: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x140610c46: mov rax, rcx
    rax = v2796;

    // 0x140610c49: mov r13, rcx
    r13 = v2796;

    // 0x140610c61: mov rsi, rdx
    rsi = v2827;

    // 0x140610c94: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x140610cbd: imul rcx, rax
    rcx = v2802;

    // 0x140610cd2: mov rax, r13
    rax = v2800;

    // 0x140610cd8: mov rcx, rax
    rcx = v2946;

    // 0x140610cff: mov rcx, rsi
    rcx = v2829;

    // 0x140610d02: or rcx, r8
    rcx = v2991;

    // 0x140610d05: imul rdx, rcx
    rdx = v2966;

    // 0x140610d1c: mov rdx, rax
    rdx = v2946;

    // 0x140610d2f: imul rsi, rcx
    rsi = v3043;

    // 0x140610d6c: mov r10, rsi
    r10 = v3109;

    // 0x140610d6f: mov r14, rsi
    r14 = v3109;

    // 0x140610d7d: add r10, r13
    r10 = v2800;

    // 0x140610d80: imul r10, rcx
    r10 = v3132;

    // 0x140610d84: imul rdx, rcx
    rdx = v3101;

    // 0x140610d88: mov rax, r11
    rax = v2884;

    // 0x140610dc0: mov r13, rdx
    r13 = v3226;

    // 0x140610de0: mov rdi, rax
    rdi = v3255;

    // 0x140610de3: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140610deb: mov rax, rcx
    rax = v3265;

    // 0x140610dee: mov r15, rcx
    r15 = v3265;

    // 0x140610e11: mov rcx, rax
    rcx = v3295;

    // 0x140610e14: mov rsi, rdx
    rsi = v3296;

    // 0x140610e33: imul r13, r8
    r13 = v3234;

    // 0x140610e55: imul rdi, r8
    rdi = v3263;

    // 0x140610e5d: add rax, rcx
    rax = v3300;

    // 0x140610e6c: lea rsi, [rax + rcx]
    rsi = v3409;

    // 0x140610e7d: add rcx, rcx
    rcx = v3415;

    // 0x140610e80: mov r11, rsi
    r11 = v3411;

    // 0x140610e83: sub rsi, rcx
    rsi = v3411;

    // 0x140610e89: mov r14, rax
    r14 = v3393;

    // 0x140610e9d: mov rdx, rax
    rdx = v3393;

    // 0x140610ed4: mov rdx, r9
    rdx = v2792;

    // 0x140610ede: mov rcx, rdx
    rcx = v3560;

    // 0x140610ee5: mov r11, rdx
    r11 = v3560;

    // 0x140610f00: mov r15, r11
    r15 = v3614;

    // 0x140610f0d: mov rdx, r9
    rdx = v2792;

    // 0x140610f17: mov rcx, rdx
    rcx = v3631;

    // 0x140610f1e: mov rsi, rdx
    rsi = v3631;

    // 0x140610f35: mov r14, r9
    r14 = v2792;

    // 0x140610f3f: mov rcx, r14
    rcx = v3678;

    // 0x140610f46: mov rdx, r14
    rdx = v3678;

    // 0x140610f68: mov r11, r9
    r11 = v2792;

    // 0x140610f72: mov rcx, r11
    rcx = v3740;

    // 0x140610f79: mov r14, r11
    r14 = v3740;

    // 0x140610fc5: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140610fd0: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140610fd9: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140610fe5: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140610ff4: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140611003: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140611012: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x140611030: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x14061103f: mov r13, qword ptr [r12 + 0x158]
    r13 = v2059;

    // 0x140611047: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140611056: mov rax, qword ptr [rbp - 0x30]
    rax = v2920;

    // 0x14061107a: mov rcx, r9
    rcx = v4016;

    // 0x140611081: mov r15, r9
    r15 = v4016;

    // 0x1406110b1: mov r14, r13
    r14 = v3975;

    // 0x1406110b4: xor r14, rdi
    r14 = t1;

    // 0x1406110b7: imul r14, rdi
    r14 = t2;

    // 0x1406110bb: mov rcx, r14
    rcx = v4093;

    // 0x1406110be: shr rcx, 0x3c
    rcx = t3;

    // 0x1406110c2: mov rsi, r14
    rsi = v4093;

    // 0x1406110c5: shr rsi, 0x20
    rsi = t4;

    // 0x1406110c9: shr rsi, cl
    rsi = t5;

    // 0x1406110d3: xor rsi, r14
    rsi = t6;

    // 0x1406110d6: imul rsi, rdi
    rsi = t7;

    // 0x1406110e4: mov r11, r13
    r11 = v3975;

    // 0x1406110e7: xor r11, rdi
    r11 = t8;

    // 0x1406110ea: imul r11, rdi
    r11 = t9;

    // 0x1406110ee: mov rcx, r11
    rcx = v4162;

    // 0x1406110f1: shr rcx, 0x3c
    rcx = t10;

    // 0x1406110f5: mov r14, r11
    r14 = v4162;

    // 0x1406110f8: shr r14, 0x20
    r14 = t11;

    // 0x1406110fc: shr r14, cl
    r14 = t12;

    // 0x1406110ff: xor r14, r11
    r14 = t13;

    // 0x140611102: imul r14, rdi
    r14 = t14;

    // 0x140611106: xor r14, rsi
    r14 = t15;

    // 0x140611113: xor r11, r14
    r11 = t16;

    // 0x140611120: mov r14, r13
    r14 = v3975;

    // 0x140611123: xor r14, rdi
    r14 = t17;

    // 0x140611126: imul r14, rdi
    r14 = t18;

    // 0x14061112a: mov rcx, r14
    rcx = v4229;

    // 0x14061112d: shr rcx, 0x3c
    rcx = t19;

    // 0x140611131: mov r15, r14
    r15 = v4229;

    // 0x140611134: shr r15, 0x20
    r15 = t20;

    // 0x140611138: shr r15, cl
    r15 = t21;

    // 0x14061113b: xor r15, r14
    r15 = t22;

    // 0x14061113e: imul r15, rdi
    r15 = t23;

    // 0x140611142: xor r15, rsi
    r15 = t24;

    // 0x14061114f: xor rcx, r15
    rcx = t25;

    // 0x140611156: mov rax, qword ptr [rbp - 0x78]
    rax = v2794;

    // 0x140611175: sub rdi, rdx
    rdi = v4315;

    // 0x140611178: imul rdi, rax
    rdi = v4317;

    // 0x14061117c: or rcx, r11
    rcx = t26;

    // 0x14061118f: sete r9b
    r9 = t27;

    // 0x14061119d: mov r14, r13
    r14 = v3975;

    // 0x1406111a0: xor r14, r11
    r14 = t28;

    // 0x1406111a3: imul r14, r11
    r14 = t29;

    // 0x1406111a7: mov rcx, r14
    rcx = v4360;

    // 0x1406111aa: shr rcx, 0x3c
    rcx = t30;

    // 0x1406111ae: mov r15, r14
    r15 = v4360;

    // 0x1406111b1: shr r15, 0x20
    r15 = t31;

    // 0x1406111b5: shr r15, cl
    r15 = t32;

    // 0x1406111b8: mov rax, qword ptr [rbp - 0x70]
    rax = v3321;

    // 0x1406111c0: xor r15, r14
    r15 = t33;

    // 0x1406111c3: imul r15, r11
    r15 = t34;

    // 0x1406111ca: and bl, r9b
    rbx = t35;

    // 0x1406111cd: xor r15, rsi
    r15 = t36;

    // 0x1406111e2: sete al
    rax = t37;

    // 0x1406111e5: movzx ecx, bl
    rcx = t38;

    // 0x1406111e8: and eax, ecx
    rax = t39;

    // 0x1406111fb: mov r9, r13
    r9 = v3975;

    // 0x1406111fe: xor r9, r8
    r9 = t40;

    // 0x140611201: imul r9, r8
    r9 = t41;

    // 0x140611205: mov rcx, r9
    rcx = v4470;

    // 0x140611208: shr rcx, 0x3c
    rcx = t42;

    // 0x14061120c: mov r10, r9
    r10 = v4470;

    // 0x14061120f: shr r10, 0x20
    r10 = t43;

    // 0x140611213: shr r10, cl
    r10 = t44;

    // 0x140611216: xor r10, r9
    r10 = t45;

    // 0x140611219: imul r10, r8
    r10 = t46;

    // 0x14061121d: xor r10, rsi
    r10 = t47;

    // 0x140611224: add rdi, rdx
    rdi = v4325;

    // 0x140611227: mov rcx, r10
    rcx = v4510;

    // 0x14061122a: sub rcx, rdi
    rcx = t48;

    // 0x140611237: add r12, rcx
    r12 = t49;

    // 0x14061123a: imul r12, rax
    r12 = t50;

    // 0x14061123e: add r12, rdi
    r12 = t51;

    // 0x14061124b: imul rdx, qword ptr [rbp - 0x98]
    rdx = t52;

    // 0x14061125d: mov r9, rdx
    r9 = v4570;

    // 0x140611260: xor r9, rdi
    r9 = t53;

    // 0x140611263: imul r9, rdi
    r9 = t54;

    // 0x140611267: mov rcx, r9
    rcx = v4585;

    // 0x14061126a: shr rcx, 0x3c
    rcx = t55;

    // 0x14061126e: mov rsi, r9
    rsi = v4585;

    // 0x140611271: shr rsi, 0x20
    rsi = t56;

    // 0x140611275: shr rsi, cl
    rsi = t57;

    // 0x140611278: xor rsi, r9
    rsi = t58;

    // 0x140611285: mov r11, rdx
    r11 = v4570;

    // 0x140611288: xor r11, r10
    r11 = t59;

    // 0x14061128b: imul r11, r10
    r11 = t60;

    // 0x14061128f: mov rcx, r11
    rcx = v4632;

    // 0x140611292: shr rcx, 0x3c
    rcx = t61;

    // 0x140611296: mov r9, r11
    r9 = v4632;

    // 0x140611299: shr r9, 0x20
    r9 = t62;

    // 0x14061129d: shr r9, cl
    r9 = t63;

    // 0x1406112a0: imul rsi, rdi
    rsi = t64;

    // 0x1406112a4: xor r9, r11
    r9 = t65;

    // 0x1406112a7: imul r9, r10
    r9 = t66;

    // 0x1406112ab: xor r9, rsi
    r9 = t67;

    // 0x1406112b8: mov r10, rdx
    r10 = v4570;

    // 0x1406112bb: xor r10, rdi
    r10 = t68;

    // 0x1406112be: imul r10, rdi
    r10 = t69;

    // 0x1406112c2: mov rcx, r10
    rcx = v4694;

    // 0x1406112c5: shr rcx, 0x3c
    rcx = t70;

    // 0x1406112c9: mov r11, r10
    r11 = v4694;

    // 0x1406112cc: shr r11, 0x20
    r11 = t71;

    // 0x1406112d0: shr r11, cl
    r11 = t72;

    // 0x1406112dd: xor rcx, r9
    rcx = t73;

    // 0x1406112e0: xor r11, r10
    r11 = t74;

    // 0x1406112e3: imul r11, rdi
    r11 = t75;

    // 0x1406112e7: xor r11, rsi
    r11 = t76;

    // 0x1406112f4: xor r9, r11
    r9 = t77;

    // 0x1406112f7: mov r15b, byte ptr [rbp - 8]
    r15 = t78;

    // 0x1406112fb: mov r10d, r15d
    r10 = t79;

    // 0x1406112fe: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2794;

    // 0x140611302: and r10b, dil
    r10 = t80;

    // 0x14061130f: sub r8, r12
    r8 = t81;

    // 0x14061131a: imul r8, rax
    r8 = v4775;

    // 0x14061131e: or r9, rcx
    r9 = t82;

    // 0x140611321: sete r9b
    r9 = t83;

    // 0x14061132f: mov r11, rdx
    r11 = v4570;

    // 0x140611332: xor r11, r10
    r11 = t84;

    // 0x140611335: imul r11, r10
    r11 = t85;

    // 0x140611339: mov rcx, r11
    rcx = v4820;

    // 0x14061133c: shr rcx, 0x3c
    rcx = t86;

    // 0x140611340: mov r14, r11
    r14 = v4820;

    // 0x140611343: shr r14, 0x20
    r14 = t87;

    // 0x140611347: shr r14, cl
    r14 = t88;

    // 0x140611354: mov rax, qword ptr [rbp - 0x28]
    rax = v3063;

    // 0x14061135e: xor r14, r11
    r14 = t89;

    // 0x140611361: imul r14, r10
    r14 = t90;

    // 0x140611365: and r9b, r15b
    r9 = t91;

    // 0x140611368: xor r14, rsi
    r14 = t92;

    // 0x14061137b: sete r10b
    r10 = t93;

    // 0x14061137f: mov rax, r10
    rax = v4901;

    // 0x14061138c: xor rdx, r10
    rdx = t94;

    // 0x14061138f: imul rdx, r10
    rdx = t95;

    // 0x140611393: mov rcx, rdx
    rcx = v4914;

    // 0x140611396: shr rcx, 0x3c
    rcx = t96;

    // 0x14061139a: mov r11, rdx
    r11 = v4914;

    // 0x14061139d: shr r11, 0x20
    r11 = t97;

    // 0x1406113a1: shr r11, cl
    r11 = t98;

    // 0x1406113a4: movzx ecx, r9b
    rcx = t99;

    // 0x1406113a8: and eax, ecx
    rax = t100;

    // 0x1406113ae: xor r11, rdx
    r11 = t101;

    // 0x1406113b1: imul r11, r10
    r11 = t102;

    // 0x1406113b5: xor r11, rsi
    r11 = t103;

    // 0x1406113bc: mov rsi, r11
    rsi = v4977;

    // 0x1406113bf: sub rsi, r12
    rsi = t104;

    // 0x1406113c2: mov r14, r8
    r14 = v4796;

    // 0x1406113c9: sub rsi, r8
    rsi = t105;

    // 0x1406113d6: mov r11, r13
    r11 = v3975;

    // 0x1406113d9: xor r11, r10
    r11 = t106;

    // 0x1406113dc: imul r11, r10
    r11 = t107;

    // 0x1406113e0: mov rcx, r11
    rcx = v5037;

    // 0x1406113e3: shr rcx, 0x3c
    rcx = t108;

    // 0x1406113e7: mov r9, r11
    r9 = v5037;

    // 0x1406113ea: shr r9, 0x20
    r9 = t109;

    // 0x1406113ee: shr r9, cl
    r9 = t110;

    // 0x1406113fb: add r8, rsi
    r8 = t111;

    // 0x1406113fe: xor r9, r11
    r9 = t112;

    // 0x140611401: imul r9, r10
    r9 = t113;

    // 0x14061140f: mov r11, r13
    r11 = v3975;

    // 0x140611412: xor r11, r10
    r11 = t114;

    // 0x140611415: imul r11, r10
    r11 = t115;

    // 0x140611419: mov rcx, r11
    rcx = v5098;

    // 0x14061141c: shr rcx, 0x3c
    rcx = t116;

    // 0x140611420: mov rsi, r11
    rsi = v5098;

    // 0x140611423: shr rsi, 0x20
    rsi = t117;

    // 0x140611427: shr rsi, cl
    rsi = t118;

    // 0x14061142a: xor rsi, r11
    rsi = t119;

    // 0x14061142d: imul rsi, r10
    rsi = t120;

    // 0x140611431: xor r9, rsi
    r9 = t121;

    // 0x14061143e: mov r11, r13
    r11 = v3975;

    // 0x140611441: xor r11, r10
    r11 = t122;

    // 0x140611444: imul r11, r10
    r11 = t123;

    // 0x140611448: mov rcx, r11
    rcx = v5156;

    // 0x14061144b: shr rcx, 0x3c
    rcx = t124;

    // 0x14061144f: mov rbx, r11
    rbx = v5156;

    // 0x140611452: shr rbx, 0x20
    rbx = t125;

    // 0x140611456: shr rbx, cl
    rbx = t126;

    // 0x140611463: xor rcx, r9
    rcx = t127;

    // 0x140611466: xor rbx, r11
    rbx = t128;

    // 0x140611469: imul rbx, r10
    rbx = t129;

    // 0x14061146d: xor rbx, rsi
    rbx = t130;

    // 0x14061147a: xor r11, rbx
    r11 = t131;

    // 0x14061147d: imul r8, rax
    r8 = t132;

    // 0x140611481: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2991;

    // 0x14061148a: lea r9, [r14 + r8]
    r9 = t133;

    // 0x14061148e: add r9, r12
    r9 = t134;

    // 0x14061149b: sub r10, r9
    r10 = t135;

    // 0x1406114a5: imul r10, rax
    r10 = v5248;

    // 0x1406114a9: or r11, rcx
    r11 = t136;

    // 0x1406114b6: mov rax, qword ptr [rbp - 0x10]
    rax = v3169;

    // 0x1406114cb: mov rax, qword ptr [rbp - 0x58]
    rax = v3347;

    // 0x1406114d7: sete bl
    rbx = t137;

    // 0x1406114e4: mov r14, r13
    r14 = v3975;

    // 0x1406114e7: xor r14, r11
    r14 = t138;

    // 0x1406114ea: imul r14, r11
    r14 = t139;

    // 0x1406114ee: mov rcx, r14
    rcx = v5327;

    // 0x1406114f1: shr rcx, 0x3c
    rcx = t140;

    // 0x1406114f5: mov r15, r14
    r15 = v5327;

    // 0x1406114f8: shr r15, 0x20
    r15 = t141;

    // 0x1406114fc: shr r15, cl
    r15 = t142;

    // 0x1406114ff: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3589;

    // 0x140611506: mov rax, qword ptr [rbp - 0x38]
    rax = v3378;

    // 0x14061150e: and bl, dl
    rbx = t143;

    // 0x140611510: xor r15, r14
    r15 = t144;

    // 0x140611513: imul r15, r11
    r15 = t145;

    // 0x140611517: xor r15, rsi
    r15 = t146;

    // 0x140611529: sete al
    rax = t147;

    // 0x140611536: xor r13, r11
    r13 = t148;

    // 0x140611539: imul r13, r11
    r13 = t149;

    // 0x14061153d: mov rcx, r13
    rcx = v5424;

    // 0x140611540: shr rcx, 0x3c
    rcx = t150;

    // 0x140611544: mov r14, r13
    r14 = v5424;

    // 0x140611547: shr r14, 0x20
    r14 = t151;

    // 0x14061154b: shr r14, cl
    r14 = t152;

    // 0x14061154e: movzx ecx, bl
    rcx = t153;

    // 0x140611551: mov rbx, rax
    rbx = v5413;

    // 0x140611554: and ebx, ecx
    rbx = t154;

    // 0x140611556: xor r14, r13
    r14 = t155;

    // 0x140611559: imul r14, r11
    r14 = t156;

    // 0x14061155d: xor r14, rsi
    r14 = t157;

    // 0x140611564: mov rax, r14
    rax = v5478;

    // 0x140611567: sub rax, r12
    rax = t158;

    // 0x14061156a: sub rax, qword ptr [rbp - 0x40]
    rax = t159;

    // 0x14061156e: sub rax, r8
    rax = t160;

    // 0x140611571: sub rax, r10
    rax = t161;

    // 0x14061157e: add rcx, rax
    rcx = t162;

    // 0x140611581: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3858;

    // 0x140611588: add r9, rdx
    r9 = t163;

    // 0x14061158b: add r9, r10
    r9 = t164;

    // 0x140611598: add rax, r9
    rax = t165;

    // 0x14061159b: imul rcx, rbx
    rcx = t166;

    // 0x1406115a3: add rax, rcx
    rax = t167;

    // 0x1406115b8: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4122;

    // 0x1406115ca: sub r13, rax
    r13 = v5618;

    // 0x1406115cd: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4302;

    // 0x1406115d1: imul r13, rsi
    r13 = v5620;

    // 0x1406115d5: add r13, rax
    r13 = v5630;

    // 0x1406115d8: mov rax, r13
    rax = v5634;

    // 0x1406115f5: mov r10, rdx
    r10 = v5673;

    // 0x1406115f8: or rbx, qword ptr [rbp - 8]
    rbx = t168;

    // 0x140611600: mov r9, rcx
    r9 = v5612;

    // 0x140611603: mov r8, rcx
    r8 = v5612;

    // 0x140611606: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4783;

    // 0x14061160a: or r9, rdx
    r9 = v5705;

    // 0x140611610: or r9, rbx
    r9 = t169;

    // 0x140611613: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4441;

    // 0x14061161a: or r9, rdi
    r9 = t170;

    // 0x14061161d: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2794;

    // 0x140611634: mov rax, qword ptr [rbp - 0x88]
    rax = v2898;

    // 0x14061163b: or rax, r11
    rax = v5745;

    // 0x14061163e: or rax, rdx
    rax = v5705;

    // 0x140611641: mov r11, rdx
    r11 = v5705;

    // 0x140611644: or rax, rdi
    rax = t171;

    // 0x14061164e: imul r10, rdi
    r10 = t172;

    // 0x140611671: add rax, rbx
    rax = v5820;

    // 0x140611674: imul rax, rsi
    rax = v5822;

    // 0x14061168c: imul rax, rdi
    rax = t173;

    // 0x140611697: or rdi, rsi
    rdi = t174;

    // 0x1406116a9: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3871;

    // 0x1406116ad: imul rdx, rsi
    rdx = t175;

    // 0x1406116b1: mov r15, r8
    r15 = v5703;

    // 0x1406116b4: mov r10, r8
    r10 = v5703;

    // 0x1406116b7: mov rax, qword ptr [rbp - 0xa0]
    rax = v3265;

    // 0x1406116e2: add r8, r15
    r8 = v5924;

    // 0x1406116e9: or rdi, r10
    rdi = v5878;

    // 0x1406116ec: mov r10, rdi
    r10 = v5940;

    // 0x1406116ef: or r10, r11
    r10 = t176;

    // 0x1406116f2: mov r11, r10
    r11 = v5949;

    // 0x1406116f5: imul r11, rsi
    r11 = t177;

    // 0x140611703: mov rax, r11
    rax = v5958;

    // 0x140611706: imul rax, r14
    rax = t178;

    // 0x14061170a: add rax, rdx
    rax = t179;

    // 0x14061170d: imul r11, r12
    r11 = t180;

    // 0x140611722: imul r12, rsi
    r12 = t181;

    // 0x140611726: add r12, qword ptr [rbp - 0xb0]
    r12 = t182;

    // 0x14061172d: add r12, rdx
    r12 = t183;

    // 0x14061173a: add rdx, r12
    rdx = t184;

    // 0x140611747: imul r12, rsi
    r12 = t185;

    // 0x14061174b: imul rsi, r14
    rsi = t186;

    // 0x14061174f: add r12, r11
    r12 = t187;

    // 0x140611752: mov r14, qword ptr [rbp - 0x28]
    r14 = v4948;

    // 0x140611756: imul r12, r14
    r12 = t188;

    // 0x14061175a: sub r11, r12
    r11 = t189;

    // 0x14061175d: add rdx, r11
    rdx = t190;

    // 0x140611760: add rsi, r11
    rsi = t191;

    // 0x140611763: add r12, rax
    r12 = t192;

    // 0x140611766: imul rdx, qword ptr [rbp - 8]
    rdx = v6055;

    // 0x14061176b: sub rsi, rdx
    rsi = t193;

    // 0x14061176e: add r12, rdx
    r12 = t194;

    // 0x140611771: imul rsi, qword ptr [rbp - 0x10]
    rsi = t195;

    // 0x140611776: add r12, rsi
    r12 = t196;

    // 0x140611779: mov rax, qword ptr [rbp - 0x38]
    rax = v5583;

    // 0x14061177d: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2673;

    // 0x140611792: mov rax, rcx
    rax = v5737;

    // 0x1406117c8: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3884;

    // 0x1406117cf: mov rax, rcx
    rax = v6196;

    // 0x1406117d2: and rax, r11
    rax = t197;

    // 0x1406117d9: or r12, rax
    r12 = t198;

    // 0x1406117e6: imul rax, r12
    rax = t199;

    // 0x1406117ea: sub rax, rcx
    rax = t200;

    // 0x1406117ed: imul rax, qword ptr [rbp - 0x18]
    rax = v6222;

    // 0x1406117fc: imul r12, rcx
    r12 = t201;

    // 0x140611800: sub r12, rax
    r12 = t202;

    // 0x140611803: mov r11, r14
    r11 = v6041;

    // 0x140611806: imul r12, r14
    r12 = t203;

    // 0x14061180a: add r12, rax
    r12 = t204;

    // 0x14061180d: add rcx, r12
    rcx = t205;

    // 0x140611810: neg r12
    r12 = t206;

    // 0x140611813: imul r12, qword ptr [rbp - 0x20]
    r12 = t207;

    // 0x140611818: add r12, rcx
    r12 = t208;

    // 0x14061181b: mov r14, qword ptr [rbp - 0x80]
    r14 = v2673;

    // 0x140611823: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3897;

    // 0x14061182a: sub rcx, rsi
    rcx = t209;

    // 0x140611837: add rax, rcx
    rax = t210;

    // 0x14061183a: or r9, r11
    r9 = t211;

    // 0x14061183d: imul r9, rax
    r9 = t212;

    // 0x14061184e: add rax, r9
    rax = t213;

    // 0x140611858: mov r11, r14
    r11 = v6290;

    // 0x140611877: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3923;

    // 0x14061187e: imul rsi, r9
    rsi = t214;

    // 0x140611882: sub r9, rdx
    r9 = t215;

    // 0x14061188f: add r9, r12
    r9 = t216;

    // 0x140611892: imul rdi, r9
    rdi = t217;

    // 0x140611896: add rdx, rdi
    rdx = t218;

    // 0x140611899: sub rcx, rdx
    rcx = t219;

    // 0x1406118a6: add rax, rcx
    rax = t220;

    // 0x1406118a9: mov r14, qword ptr [rbp - 0x18]
    r14 = v4783;

    // 0x1406118ad: imul rax, r14
    rax = v6419;

    // 0x1406118b1: sub rsi, rdx
    rsi = t221;

    // 0x1406118b4: sub rsi, rax
    rsi = t222;

    // 0x1406118b7: add rsi, r12
    rsi = t223;

    // 0x1406118ba: sub r9, rdi
    r9 = t224;

    // 0x1406118bd: sub r9, rax
    r9 = t225;

    // 0x1406118c0: add rax, rdx
    rax = t226;

    // 0x1406118c3: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4948;

    // 0x1406118c7: imul rsi, rdi
    rsi = t227;

    // 0x1406118cb: sub r9, rsi
    r9 = t228;

    // 0x1406118ce: add rax, rsi
    rax = t229;

    // 0x1406118db: add rcx, rax
    rcx = t230;

    // 0x1406118de: mov r12, qword ptr [rbp - 0x20]
    r12 = v5683;

    // 0x1406118e2: imul r9, r12
    r9 = t231;

    // 0x1406118e6: add rcx, r9
    rcx = t232;

    // 0x1406118fd: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3265;

    // 0x140611912: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5901;

    // 0x14061191a: add rdx, rax
    rdx = v6549;

    // 0x14061191d: mov r11, rdx
    r11 = v6561;

    // 0x140611928: sub r15, r8
    r15 = v5924;

    // 0x14061192b: add rax, r15
    rax = v6577;

    // 0x140611938: add rdx, rax
    rdx = v6593;

    // 0x14061193b: imul rdx, r14
    rdx = v6595;

    // 0x14061194d: add rsi, r15
    rsi = v6577;

    // 0x140611953: imul rsi, rdi
    rsi = t233;

    // 0x140611957: mov r9, rdi
    r9 = v6481;

    // 0x14061195d: sub rax, rsi
    rax = t234;

    // 0x140611960: add rax, qword ptr [rbp - 0xa8]
    rax = t235;

    // 0x140611967: mov rdi, rcx
    rdi = v6547;

    // 0x140611978: add rdi, r15
    rdi = v6577;

    // 0x14061197b: add r8, r11
    r8 = v6569;

    // 0x140611981: add r8, rdx
    r8 = v6603;

    // 0x140611984: imul rax, qword ptr [rbp - 8]
    rax = v6651;

    // 0x140611989: sub rdi, rax
    rdi = t236;

    // 0x14061198c: sub rdi, rsi
    rdi = t237;

    // 0x14061198f: add r8, rsi
    r8 = t238;

    // 0x140611992: add r8, rax
    r8 = t239;

    // 0x140611995: imul rdi, qword ptr [rbp - 0x10]
    rdi = t240;

    // 0x14061199a: add r8, rdi
    r8 = t241;

    // 0x14061199d: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2673;

    // 0x1406119a8: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3936;

    // 0x1406119af: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3992;

    // 0x1406119b6: sub rcx, rdx
    rcx = v6760;

    // 0x1406119b9: mov rax, qword ptr [rbp - 0x88]
    rax = v5781;

    // 0x1406119c0: mov rdi, r12
    rdi = v6513;

    // 0x1406119c3: or rax, r12
    rax = t242;

    // 0x1406119c6: mov r15, r9
    r15 = v6633;

    // 0x1406119c9: or rax, r9
    rax = t243;

    // 0x1406119cc: imul rax, rcx
    rax = t244;

    // 0x1406119d0: add rax, rdx
    rax = v6792;

    // 0x1406119da: mov r12, rsi
    r12 = v6747;

    // 0x1406119dd: mov rax, r14
    rax = v6427;

    // 0x1406119e0: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3109;

    // 0x1406119f9: add rsi, rdx
    rsi = v6819;

    // 0x140611a1b: add rcx, rdx
    rcx = v6854;

    // 0x140611a22: add rsi, rcx
    rsi = v6866;

    // 0x140611a25: sub rdx, rcx
    rdx = v6854;

    // 0x140611a2c: add rdx, rsi
    rdx = v6870;

    // 0x140611a41: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3949;

    // 0x140611a4c: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6159;

    // 0x140611a60: imul r10, rcx
    r10 = t245;

    // 0x140611a64: sub rax, r10
    rax = t246;

    // 0x140611a67: sub rax, rsi
    rax = t247;

    // 0x140611a6a: add rax, rdx
    rax = t248;

    // 0x140611a6d: sub rcx, r10
    rcx = t249;

    // 0x140611a70: add r10, rsi
    r10 = t250;

    // 0x140611a73: imul rax, r9
    rax = t251;

    // 0x140611a77: sub rcx, rax
    rcx = t252;

    // 0x140611a7a: add r10, rax
    r10 = t253;

    // 0x140611a87: add rax, r10
    rax = t254;

    // 0x140611a8a: imul rcx, rdi
    rcx = t255;

    // 0x140611a8e: add rax, rcx
    rax = t256;

    // 0x140611aa3: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5284;

    // 0x140611abc: add rcx, qword ptr [rbp - 0x118]
    rcx = v3962;

    // 0x140611ac3: mov rdx, qword ptr [rbp - 0x130]
    rdx = v2827;

    // 0x140611aca: or rdx, qword ptr [rbp - 0xc0]
    rdx = v5745;

    // 0x140611ad1: or rdx, rdi
    rdx = v6774;

    // 0x140611ad4: or rdx, r9
    rdx = t257;

    // 0x140611ad7: imul rdx, rcx
    rdx = t258;

    // 0x140611adb: add rdx, rax
    rdx = v7079;

    // 0x140611ae6: mov r11, qword ptr [rbp - 0xc8]
    r11 = v5799;

    // 0x140611aed: mov rax, qword ptr [rbp - 0xd0]
    rax = v5644;

    // 0x140611af4: sub rax, r11
    rax = t259;

    // 0x140611b01: add rcx, rax
    rcx = t260;

    // 0x140611b04: mov rdx, r14
    rdx = v6427;

    // 0x140611b07: imul rcx, r14
    rcx = v7116;

    // 0x140611b0b: mov r14, qword ptr [rbp - 0xb8]
    r14 = v5863;

    // 0x140611b12: sub rbx, r14
    rbx = t261;

    // 0x140611b1f: add rax, rbx
    rax = t262;

    // 0x140611b22: imul rax, rdx
    rax = v7142;

    // 0x140611b26: mov r9, qword ptr [rbp - 0x98]
    r9 = v3977;

    // 0x140611b2d: imul rdx, r9
    rdx = v7154;

    // 0x140611b3b: imul rsi, rdx
    rsi = t263;

    // 0x140611b49: imul rdi, rdx
    rdi = t264;

    // 0x140611b54: and r10, r9
    r10 = t265;

    // 0x140611b57: add r10, qword ptr [rbp - 0x58]
    r10 = v7174;

    // 0x140611b5b: add rsi, r9
    rsi = t266;

    // 0x140611b68: imul rdx, r9
    rdx = t267;

    // 0x140611b6c: add rdx, rdi
    rdx = t268;

    // 0x140611b6f: imul rdx, r15
    rdx = t269;

    // 0x140611b73: sub rdi, rdx
    rdi = t270;

    // 0x140611b76: mov r8, rdi
    r8 = v7215;

    // 0x140611b79: sub r8, r9
    r8 = t271;

    // 0x140611b7c: add r8, r10
    r8 = t272;

    // 0x140611b7f: add rdx, rsi
    rdx = t273;

    // 0x140611b82: mov r9, qword ptr [rbp - 8]
    r9 = v5256;

    // 0x140611b86: imul r8, r9
    r8 = v7233;

    // 0x140611b8a: sub rdi, r8
    rdi = t274;

    // 0x140611b8d: add rdx, r8
    rdx = t275;

    // 0x140611b90: mov r8, qword ptr [rbp - 0x10]
    r8 = v5460;

    // 0x140611b94: imul rdi, r8
    rdi = t276;

    // 0x140611b98: add rdx, rdi
    rdx = t277;

    // 0x140611ba3: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4977;

    // 0x140611ba7: sub rdx, r13
    rdx = t278;

    // 0x140611baa: sub rdx, r11
    rdx = t279;

    // 0x140611bad: sub rdx, rcx
    rdx = t280;

    // 0x140611bb0: mov rsi, rdx
    rsi = v7314;

    // 0x140611bbd: add rdx, rsi
    rdx = t281;

    // 0x140611bc0: imul rdx, r15
    rdx = t282;

    // 0x140611bc4: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5478;

    // 0x140611bc8: sub rsi, r13
    rsi = t283;

    // 0x140611bcb: sub rsi, r11
    rsi = t284;

    // 0x140611bce: sub rsi, rcx
    rsi = t285;

    // 0x140611bd1: sub rsi, rdx
    rsi = t286;

    // 0x140611bd4: mov rdi, rsi
    rdi = v7364;

    // 0x140611be1: add rsi, rdi
    rsi = t287;

    // 0x140611be4: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3858;

    // 0x140611bee: add r13, r11
    r13 = t288;

    // 0x140611bf1: add r13, rcx
    r13 = t289;

    // 0x140611bf4: add r13, rdx
    r13 = t290;

    // 0x140611c01: add rcx, r13
    rcx = t291;

    // 0x140611c04: imul rsi, r8
    rsi = t292;

    // 0x140611c08: add rcx, rsi
    rcx = t293;

    // 0x140611c20: add rcx, qword ptr [rbp - 0x70]
    rcx = t294;

    // 0x140611c3b: sub rbx, rax
    rbx = t295;

    // 0x140611c48: add rdx, rbx
    rdx = t296;

    // 0x140611c4b: imul rdx, r15
    rdx = t297;

    // 0x140611c4f: sub rbx, rdx
    rbx = t298;

    // 0x140611c5c: add rsi, rbx
    rsi = t299;

    // 0x140611c5f: imul rsi, r9
    rsi = v7518;

    // 0x140611c63: sub rbx, rsi
    rbx = t300;

    // 0x140611c70: add rdi, rbx
    rdi = t301;

    // 0x140611c73: imul rdi, r8
    rdi = t302;

    // 0x140611c77: add rcx, qword ptr [rbp - 0xb0]
    rcx = v3910;

    // 0x140611c82: add rcx, r14
    rcx = t303;

    // 0x140611c85: add rcx, rax
    rcx = t304;

    // 0x140611c88: add rcx, rdx
    rcx = t305;

    // 0x140611c8b: add rcx, rsi
    rcx = t306;

    // 0x140611c8e: add rcx, rdi
    rcx = t307;

    // 0x140611c9b: add rax, rcx
    rax = t308;

    // 0x140611c9e: add rax, qword ptr [rbp - 0x38]
    rax = t309;

    // 0x140611ca9: pop rbp
    rbp = v2057;

    // 0x1404304b4: mov rsp, r12
    rsp = v6815;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6103;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6282;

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
    rsi = v6344;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6519;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6739;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6796;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v6890;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7015;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7083;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7277;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404304c4: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t310;
    *(uint8_t*)0x7fff001fee4e = t311;
    *(uint8_t*)0x7fff001fee4d = t312;
    *(uint8_t*)0x7fff001fee4c = t313;
    *(uint8_t*)0x7fff001fee4b = t314;
    *(uint8_t*)0x7fff001fee4a = t315;
    *(uint8_t*)0x7fff001fee49 = t316;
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
    *(uint8_t*)0x7fff001fee77 = t317;
    *(uint8_t*)0x7fff001fee76 = t318;
    *(uint8_t*)0x7fff001fee75 = t319;
    *(uint8_t*)0x7fff001fee74 = t320;
    *(uint8_t*)0x7fff001fee73 = t321;
    *(uint8_t*)0x7fff001fee72 = t322;
    *(uint8_t*)0x7fff001fee71 = t323;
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
    *(uint8_t*)0x7fff001fee97 = t324;
    *(uint8_t*)0x7fff001fee96 = t325;
    *(uint8_t*)0x7fff001fee95 = t326;
    *(uint8_t*)0x7fff001fee94 = t327;
    *(uint8_t*)0x7fff001fee93 = t328;
    *(uint8_t*)0x7fff001fee92 = t329;
    *(uint8_t*)0x7fff001fee91 = t330;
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
    *(uint8_t*)0x7fff001feecf = t331;
    *(uint8_t*)0x7fff001feece = t332;
    *(uint8_t*)0x7fff001feecd = t333;
    *(uint8_t*)0x7fff001feecc = t334;
    *(uint8_t*)0x7fff001feecb = t335;
    *(uint8_t*)0x7fff001feeca = t336;
    *(uint8_t*)0x7fff001feec9 = t337;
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
    *(uint8_t*)0x7fff001fee27 = t338;
    *(uint8_t*)0x7fff001fee26 = t339;
    *(uint8_t*)0x7fff001fee25 = t340;
    *(uint8_t*)0x7fff001fee24 = t341;
    *(uint8_t*)0x7fff001fee23 = t342;
    *(uint8_t*)0x7fff001fee22 = t343;
    *(uint8_t*)0x7fff001fee21 = t344;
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
    *(uint8_t*)0x7fff001fef2f = t345;
    *(uint8_t*)0x7fff001fef2e = t346;
    *(uint8_t*)0x7fff001fef2d = t347;
    *(uint8_t*)0x7fff001fef2c = t348;
    *(uint8_t*)0x7fff001fef2b = t349;
    *(uint8_t*)0x7fff001fef2a = t350;
    *(uint8_t*)0x7fff001fef29 = t351;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t352;
    *(uint8_t*)0x7fff001fef3e = t353;
    *(uint8_t*)0x7fff001fef3d = t354;
    *(uint8_t*)0x7fff001fef3c = t355;
    *(uint8_t*)0x7fff001fef3b = t356;
    *(uint8_t*)0x7fff001fef3a = t357;
    *(uint8_t*)0x7fff001fef39 = t358;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t359;
    *(uint8_t*)0x7fff001fef46 = t360;
    *(uint8_t*)0x7fff001fef45 = t361;
    *(uint8_t*)0x7fff001fef44 = t362;
    *(uint8_t*)0x7fff001fef43 = t363;
    *(uint8_t*)0x7fff001fef42 = t364;
    *(uint8_t*)0x7fff001fef41 = t365;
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
    *(uint8_t*)0x7fff001fef67 = t366;
    *(uint8_t*)0x7fff001fef66 = t367;
    *(uint8_t*)0x7fff001fef65 = t368;
    *(uint8_t*)0x7fff001fef64 = t369;
    *(uint8_t*)0x7fff001fef63 = t370;
    *(uint8_t*)0x7fff001fef62 = t371;
    *(uint8_t*)0x7fff001fef61 = t372;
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
    *(uint8_t*)0x7fff001fef97 = t373;
    *(uint8_t*)0x7fff001fef96 = t374;
    *(uint8_t*)0x7fff001fef95 = t375;
    *(uint8_t*)0x7fff001fef94 = t376;
    *(uint8_t*)0x7fff001fef93 = t377;
    *(uint8_t*)0x7fff001fef92 = t378;
    *(uint8_t*)0x7fff001fef91 = t379;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t380;
    *(uint8_t*)0x7fff001fef9e = t381;
    *(uint8_t*)0x7fff001fef9d = t382;
    *(uint8_t*)0x7fff001fef9c = t383;
    *(uint8_t*)0x7fff001fef9b = t384;
    *(uint8_t*)0x7fff001fef9a = t385;
    *(uint8_t*)0x7fff001fef99 = t386;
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
    *(uint8_t*)0x7fff001fefb7 = t387;
    *(uint8_t*)0x7fff001fefb6 = t388;
    *(uint8_t*)0x7fff001fefb5 = t389;
    *(uint8_t*)0x7fff001fefb4 = t390;
    *(uint8_t*)0x7fff001fefb3 = t391;
    *(uint8_t*)0x7fff001fefb2 = t392;
    *(uint8_t*)0x7fff001fefb1 = t393;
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

    // 0x14043d243: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141940e33: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141940e44: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140610c27: push rbp
    *(uint8_t*)0x7fff001fee37 = t366;
    *(uint8_t*)0x7fff001fee36 = t367;
    *(uint8_t*)0x7fff001fee35 = t368;
    *(uint8_t*)0x7fff001fee34 = t369;
    *(uint8_t*)0x7fff001fee33 = t370;
    *(uint8_t*)0x7fff001fee32 = t371;
    *(uint8_t*)0x7fff001fee31 = t372;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140610c5b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x416617a709761287;

    // 0x140610c64: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v2827;

    // 0x140610c75: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x416617a709761288;

    // 0x140610c8a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8b1f9f27e4983136;

    // 0x140610c91: mov dword ptr [rbp - 0x18], edi
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x140610ca6: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8b1f9f27e4983135;

    // 0x140610cb1: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v2898;

    // 0x140610cc1: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2920;

    // 0x140610cf8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x2e3210e0543c67c;

    // 0x140610d39: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3063;

    // 0x140610d72: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3109;

    // 0x140610d8b: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v2884;

    // 0x140610d98: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3169;

    // 0x140610da9: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0xf2;
    *(uint8_t*)0x7fff001fedbe = 0xb5;
    *(uint8_t*)0x7fff001fedbd = 0x93;
    *(uint8_t*)0x7fff001fedbc = 0x61;
    *(uint8_t*)0x7fff001fedbb = 0xa6;
    *(uint8_t*)0x7fff001fedba = 0x78;
    *(uint8_t*)0x7fff001fedb9 = 0x94;
    *(uint64_t*)0x7fff001fedb8 = v2794;

    // 0x140610df1: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3265;

    // 0x140610e2b: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3321;

    // 0x140610e2f: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v2991;

    // 0x140610e37: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v3347;

    // 0x140610e59: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3378;

    // 0x140610eaf: cmp r11, rdx
    *(bytes<0>*)<sym> = v3474;

    // 0x140610eb9: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140610ef2: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x95;
    *(uint8_t*)0x7fff001fed8e = 0x37;
    *(uint8_t*)0x7fff001fed8d = 0x66;
    *(uint8_t*)0x7fff001fed8c = 0x91;
    *(uint8_t*)0x7fff001fed8b = 0xa7;
    *(uint8_t*)0x7fff001fed8a = 0x60;
    *(uint8_t*)0x7fff001fed89 = 0xd9;
    *(uint64_t*)0x7fff001fed88 = v3589;

    // 0x140610faa: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3805;

    // 0x140610fc1: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x140610fc9: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x67;
    *(uint8_t*)0x7fff001feda6 = 0x35;
    *(uint8_t*)0x7fff001feda5 = 0x43;
    *(uint8_t*)0x7fff001feda4 = 0x66;
    *(uint8_t*)0x7fff001feda3 = 0x96;
    *(uint8_t*)0x7fff001feda2 = 0xa5;
    *(uint8_t*)0x7fff001feda1 = 0x5b;
    *(uint64_t*)0x7fff001feda0 = v3858;

    // 0x140610fd5: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t394;
    *(uint8_t*)0x7fff001fedce = t395;
    *(uint8_t*)0x7fff001fedcd = t396;
    *(uint8_t*)0x7fff001fedcc = t397;
    *(uint8_t*)0x7fff001fedcb = t398;
    *(uint8_t*)0x7fff001fedca = t399;
    *(uint8_t*)0x7fff001fedc9 = t400;
    *(uint64_t*)0x7fff001fedc8 = v3871;

    // 0x140610fde: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t401;
    *(uint8_t*)0x7fff001fed4e = t402;
    *(uint8_t*)0x7fff001fed4d = t403;
    *(uint8_t*)0x7fff001fed4c = t404;
    *(uint8_t*)0x7fff001fed4b = t405;
    *(uint8_t*)0x7fff001fed4a = t406;
    *(uint8_t*)0x7fff001fed49 = t407;
    *(uint64_t*)0x7fff001fed48 = v3884;

    // 0x140610fed: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t408;
    *(uint8_t*)0x7fff001fed46 = t409;
    *(uint8_t*)0x7fff001fed45 = t410;
    *(uint8_t*)0x7fff001fed44 = t411;
    *(uint8_t*)0x7fff001fed43 = t412;
    *(uint8_t*)0x7fff001fed42 = t413;
    *(uint8_t*)0x7fff001fed41 = t414;
    *(uint64_t*)0x7fff001fed40 = v3897;

    // 0x140610ffc: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3910;

    // 0x14061100b: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t415;
    *(uint8_t*)0x7fff001fed3e = t416;
    *(uint8_t*)0x7fff001fed3d = t417;
    *(uint8_t*)0x7fff001fed3c = t418;
    *(uint8_t*)0x7fff001fed3b = t419;
    *(uint8_t*)0x7fff001fed3a = t420;
    *(uint8_t*)0x7fff001fed39 = t421;
    *(uint64_t*)0x7fff001fed38 = v3923;

    // 0x14061101a: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t422;
    *(uint8_t*)0x7fff001fed2e = t423;
    *(uint8_t*)0x7fff001fed2d = t424;
    *(uint8_t*)0x7fff001fed2c = t425;
    *(uint8_t*)0x7fff001fed2b = t426;
    *(uint8_t*)0x7fff001fed2a = t427;
    *(uint8_t*)0x7fff001fed29 = t428;
    *(uint64_t*)0x7fff001fed28 = v3936;

    // 0x140611029: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3949;

    // 0x140611038: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t429;
    *(uint8_t*)0x7fff001fed1e = t430;
    *(uint8_t*)0x7fff001fed1d = t431;
    *(uint8_t*)0x7fff001fed1c = t432;
    *(uint8_t*)0x7fff001fed1b = t433;
    *(uint8_t*)0x7fff001fed1a = t434;
    *(uint8_t*)0x7fff001fed19 = t435;
    *(uint64_t*)0x7fff001fed18 = v3962;

    // 0x14061104f: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t436;
    *(uint8_t*)0x7fff001fed9e = t437;
    *(uint8_t*)0x7fff001fed9d = t438;
    *(uint8_t*)0x7fff001fed9c = t439;
    *(uint8_t*)0x7fff001fed9b = t440;
    *(uint8_t*)0x7fff001fed9a = t441;
    *(uint8_t*)0x7fff001fed99 = t442;
    *(uint64_t*)0x7fff001fed98 = v3977;

    // 0x14061105e: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3992;

    // 0x1406110a1: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb2d0f3cfc21d999a;

    // 0x1406110cf: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4122;

    // 0x140611167: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4302;

    // 0x14061118c: mov dword ptr [rbp - 0x60], ebx
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1406111da: cmp r15, rcx
    *(bytes<0>*)<sym> = t443;

    // 0x1406111e5: movzx ecx, bl
    *(bytes<0>*)<sym> = t444;
    *(bytes<0>*)<sym> = t445;

    // 0x1406111e8: and eax, ecx
    *(bytes<0>*)<sym> = t446;

    // 0x1406111ea: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t447;
    *(uint8_t*)0x7fff001fed5e = t448;
    *(uint8_t*)0x7fff001fed5d = t449;
    *(uint8_t*)0x7fff001fed5c = t450;
    *(uint8_t*)0x7fff001fed5b = t451;
    *(uint8_t*)0x7fff001fed5a = t452;
    *(uint8_t*)0x7fff001fed59 = t453;
    *(uint64_t*)0x7fff001fed58 = v4441;

    // 0x140611220: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t454;
    *(uint8_t*)0x7fff001fedc6 = t455;
    *(uint8_t*)0x7fff001fedc5 = t456;
    *(uint8_t*)0x7fff001fedc4 = t457;
    *(uint8_t*)0x7fff001fedc3 = t458;
    *(uint8_t*)0x7fff001fedc2 = t459;
    *(uint8_t*)0x7fff001fedc1 = t460;
    *(uint64_t*)0x7fff001fedc0 = v4510;

    // 0x1406112fb: mov r10d, r15d
    *(bytes<0>*)<sym> = t461;

    // 0x140611316: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4783;

    // 0x14061135b: mov byte ptr [rcx + rax], bh
    *(uint8_t*)0x7fff001fecf8 = 0x0;

    // 0x140611378: cmp r14, rcx
    *(bytes<0>*)<sym> = t462;

    // 0x1406113a4: movzx ecx, r9b
    *(bytes<0>*)<sym> = t463;
    *(bytes<0>*)<sym> = t464;

    // 0x1406113a8: and eax, ecx
    *(bytes<0>*)<sym> = t465;

    // 0x1406113aa: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t466;
    *(uint8_t*)0x7fff001fee0e = t467;
    *(uint8_t*)0x7fff001fee0d = t468;
    *(uint8_t*)0x7fff001fee0c = t469;
    *(uint8_t*)0x7fff001fee0b = t470;
    *(uint8_t*)0x7fff001fee0a = t471;
    *(uint8_t*)0x7fff001fee09 = t472;
    *(uint64_t*)0x7fff001fee08 = v4948;

    // 0x1406113b8: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t473;
    *(uint8_t*)0x7fff001fedd6 = t474;
    *(uint8_t*)0x7fff001fedd5 = t475;
    *(uint8_t*)0x7fff001fedd4 = t476;
    *(uint8_t*)0x7fff001fedd3 = t477;
    *(uint8_t*)0x7fff001fedd2 = t478;
    *(uint8_t*)0x7fff001fedd1 = t479;
    *(uint64_t*)0x7fff001fedd0 = v4977;

    // 0x1406113c5: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t480;
    *(uint8_t*)0x7fff001fedf6 = t481;
    *(uint8_t*)0x7fff001fedf5 = t482;
    *(uint8_t*)0x7fff001fedf4 = t483;
    *(uint8_t*)0x7fff001fedf3 = t484;
    *(uint8_t*)0x7fff001fedf2 = t485;
    *(uint8_t*)0x7fff001fedf1 = t486;
    *(uint64_t*)0x7fff001fedf0 = v4796;

    // 0x1406114a1: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5256;

    // 0x1406114bd: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5284;

    // 0x1406114d3: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5301;

    // 0x14061150a: mov qword ptr [rax + rdi], rcx
    *(uint8_t*)0x7fff001ff00f = 0x95;
    *(uint8_t*)0x7fff001ff00e = 0x37;
    *(uint8_t*)0x7fff001ff00d = 0x66;
    *(uint8_t*)0x7fff001ff00c = 0x91;
    *(uint8_t*)0x7fff001ff00b = 0xa7;
    *(uint8_t*)0x7fff001ff00a = 0x60;
    *(uint8_t*)0x7fff001ff009 = 0xd9;
    *(uint64_t*)0x7fff001ff008 = v5356;

    // 0x140611526: cmp r15, rcx
    *(bytes<0>*)<sym> = t487;

    // 0x14061154e: movzx ecx, bl
    *(bytes<0>*)<sym> = t488;
    *(bytes<0>*)<sym> = t489;

    // 0x140611554: and ebx, ecx
    *(bytes<0>*)<sym> = t490;

    // 0x140611560: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t491;
    *(uint8_t*)0x7fff001fedee = t492;
    *(uint8_t*)0x7fff001feded = t493;
    *(uint8_t*)0x7fff001fedec = t494;
    *(uint8_t*)0x7fff001fedeb = t495;
    *(uint8_t*)0x7fff001fedea = t496;
    *(uint8_t*)0x7fff001fede9 = t497;
    *(uint64_t*)0x7fff001fede8 = v5478;

    // 0x14061159f: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t498;
    *(uint8_t*)0x7fff001fee26 = t499;
    *(uint8_t*)0x7fff001fee25 = t500;
    *(uint8_t*)0x7fff001fee24 = t501;
    *(uint8_t*)0x7fff001fee23 = t502;
    *(uint8_t*)0x7fff001fee22 = t503;
    *(uint8_t*)0x7fff001fee21 = t504;
    *(uint64_t*)0x7fff001fee20 = v5460;

    // 0x1406115a6: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t505;
    *(uint8_t*)0x7fff001fedfe = t506;
    *(uint8_t*)0x7fff001fedfd = t507;
    *(uint8_t*)0x7fff001fedfc = t508;
    *(uint8_t*)0x7fff001fedfb = t509;
    *(uint8_t*)0x7fff001fedfa = t510;
    *(uint8_t*)0x7fff001fedf9 = t511;
    *(uint64_t*)0x7fff001fedf8 = v5583;

    // 0x1406115de: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x98;
    *(uint8_t*)0x7fff001fed66 = 0x67;
    *(uint8_t*)0x7fff001fed65 = 0x2d;
    *(uint8_t*)0x7fff001fed64 = 0x15;
    *(uint8_t*)0x7fff001fed63 = 0x1c;
    *(uint8_t*)0x7fff001fed62 = 0x73;
    *(uint8_t*)0x7fff001fed61 = 0xf;
    *(uint64_t*)0x7fff001fed60 = v5644;

    // 0x1406115fc: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t512;
    *(uint8_t*)0x7fff001fee16 = t513;
    *(uint8_t*)0x7fff001fee15 = t514;
    *(uint8_t*)0x7fff001fee14 = t515;
    *(uint8_t*)0x7fff001fee13 = t516;
    *(uint8_t*)0x7fff001fee12 = t517;
    *(uint8_t*)0x7fff001fee11 = t518;
    *(uint64_t*)0x7fff001fee10 = v5683;

    // 0x14061162d: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5745;

    // 0x140611647: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t519;
    *(uint8_t*)0x7fff001fedae = t520;
    *(uint8_t*)0x7fff001fedad = t521;
    *(uint8_t*)0x7fff001fedac = t522;
    *(uint8_t*)0x7fff001fedab = t523;
    *(uint8_t*)0x7fff001fedaa = t524;
    *(uint8_t*)0x7fff001feda9 = t525;
    *(uint64_t*)0x7fff001feda8 = v5781;

    // 0x140611652: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t526;
    *(uint8_t*)0x7fff001fed6e = t527;
    *(uint8_t*)0x7fff001fed6d = t528;
    *(uint8_t*)0x7fff001fed6c = t529;
    *(uint8_t*)0x7fff001fed6b = t530;
    *(uint8_t*)0x7fff001fed6a = t531;
    *(uint8_t*)0x7fff001fed69 = t532;
    *(uint64_t*)0x7fff001fed68 = v5799;

    // 0x140611678: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x27;
    *(uint8_t*)0x7fff001fedf6 = 0xb2;
    *(uint8_t*)0x7fff001fedf5 = 0x54;
    *(uint8_t*)0x7fff001fedf4 = 0x59;
    *(uint8_t*)0x7fff001fedf3 = 0x98;
    *(uint8_t*)0x7fff001fedf2 = 0xcc;
    *(uint8_t*)0x7fff001fedf1 = 0x83;
    *(uint64_t*)0x7fff001fedf0 = v5830;

    // 0x140611690: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t533;
    *(uint8_t*)0x7fff001fed7e = t534;
    *(uint8_t*)0x7fff001fed7d = t535;
    *(uint8_t*)0x7fff001fed7c = t536;
    *(uint8_t*)0x7fff001fed7b = t537;
    *(uint8_t*)0x7fff001fed7a = t538;
    *(uint8_t*)0x7fff001fed79 = t539;
    *(uint64_t*)0x7fff001fed78 = v5863;

    // 0x1406116da: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5901;

    // 0x140611781: mov qword ptr [rdx], rax
    *(uint8_t*)0x7fff001fee47 = t540;
    *(uint8_t*)0x7fff001fee46 = t541;
    *(uint8_t*)0x7fff001fee45 = t542;
    *(uint8_t*)0x7fff001fee44 = t543;
    *(uint8_t*)0x7fff001fee43 = t544;
    *(uint8_t*)0x7fff001fee42 = t545;
    *(uint8_t*)0x7fff001fee41 = t546;
    *(uint64_t*)0x7fff001fee40 = v6111;

    // 0x140611784: mov qword ptr [rdx + 8], r12
    *(uint8_t*)0x7fff001fee4f = t547;
    *(uint8_t*)0x7fff001fee4e = t548;
    *(uint8_t*)0x7fff001fee4d = t549;
    *(uint8_t*)0x7fff001fee4c = t550;
    *(uint8_t*)0x7fff001fee4b = t551;
    *(uint8_t*)0x7fff001fee4a = t552;
    *(uint8_t*)0x7fff001fee49 = t553;
    *(uint64_t*)0x7fff001fee48 = v6103;

    // 0x1406117b2: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x4b;
    *(uint8_t*)0x7fff001fedce = 0xca;
    *(uint8_t*)0x7fff001fedcd = 0x23;
    *(uint8_t*)0x7fff001fedcc = 0xd4;
    *(uint8_t*)0x7fff001fedcb = 0x3b;
    *(uint8_t*)0x7fff001fedca = 0x36;
    *(uint8_t*)0x7fff001fedc9 = 0xd3;
    *(uint64_t*)0x7fff001fedc8 = v6159;

    // 0x14061181f: mov qword ptr [r14 + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t554;
    *(uint8_t*)0x7fff001fee76 = t555;
    *(uint8_t*)0x7fff001fee75 = t556;
    *(uint8_t*)0x7fff001fee74 = t557;
    *(uint8_t*)0x7fff001fee73 = t558;
    *(uint8_t*)0x7fff001fee72 = t559;
    *(uint8_t*)0x7fff001fee71 = t560;
    *(uint64_t*)0x7fff001fee70 = v6282;

    // 0x140611851: mov qword ptr [r14 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t561;
    *(uint8_t*)0x7fff001feece = t562;
    *(uint8_t*)0x7fff001feecd = t563;
    *(uint8_t*)0x7fff001feecc = t564;
    *(uint8_t*)0x7fff001feecb = t565;
    *(uint8_t*)0x7fff001feeca = t566;
    *(uint8_t*)0x7fff001feec9 = t567;
    *(uint64_t*)0x7fff001feec8 = v6344;

    // 0x1406118e9: mov qword ptr [r11 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t568;
    *(uint8_t*)0x7fff001fef2e = t569;
    *(uint8_t*)0x7fff001fef2d = t570;
    *(uint8_t*)0x7fff001fef2c = t571;
    *(uint8_t*)0x7fff001fef2b = t572;
    *(uint8_t*)0x7fff001fef2a = t573;
    *(uint8_t*)0x7fff001fef29 = t574;
    *(uint64_t*)0x7fff001fef28 = v6519;

    // 0x1406119a1: mov qword ptr [rsi + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t575;
    *(uint8_t*)0x7fff001fef36 = t576;
    *(uint8_t*)0x7fff001fef35 = t577;
    *(uint8_t*)0x7fff001fef34 = t578;
    *(uint8_t*)0x7fff001fef33 = t579;
    *(uint8_t*)0x7fff001fef32 = t580;
    *(uint8_t*)0x7fff001fef31 = t581;
    *(uint64_t*)0x7fff001fef30 = v6739;

    // 0x1406119d3: mov qword ptr [rsi + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t582;
    *(uint8_t*)0x7fff001fef3e = t583;
    *(uint8_t*)0x7fff001fef3d = t584;
    *(uint8_t*)0x7fff001fef3c = t585;
    *(uint8_t*)0x7fff001fef3b = t586;
    *(uint8_t*)0x7fff001fef3a = t587;
    *(uint8_t*)0x7fff001fef39 = t588;
    *(uint64_t*)0x7fff001fef38 = v6796;

    // 0x140611a2f: mov qword ptr [r12 + 0x108], rdx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v6890;

    // 0x140611a91: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = t589;
    *(uint8_t*)0x7fff001fef6e = t590;
    *(uint8_t*)0x7fff001fef6d = t591;
    *(uint8_t*)0x7fff001fef6c = t592;
    *(uint8_t*)0x7fff001fef6b = t593;
    *(uint8_t*)0x7fff001fef6a = t594;
    *(uint8_t*)0x7fff001fef69 = t595;
    *(uint64_t*)0x7fff001fef68 = v7015;

    // 0x140611ade: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t596;
    *(uint8_t*)0x7fff001fef96 = t597;
    *(uint8_t*)0x7fff001fef95 = t598;
    *(uint8_t*)0x7fff001fef94 = t599;
    *(uint8_t*)0x7fff001fef93 = t600;
    *(uint8_t*)0x7fff001fef92 = t601;
    *(uint8_t*)0x7fff001fef91 = t602;
    *(uint64_t*)0x7fff001fef90 = v7083;

    // 0x140611b9b: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t603;
    *(uint8_t*)0x7fff001fefb6 = t604;
    *(uint8_t*)0x7fff001fefb5 = t605;
    *(uint8_t*)0x7fff001fefb4 = t606;
    *(uint8_t*)0x7fff001fefb3 = t607;
    *(uint8_t*)0x7fff001fefb2 = t608;
    *(uint8_t*)0x7fff001fefb1 = t609;
    *(uint64_t*)0x7fff001fefb0 = v7277;

    // 0x140611c0b: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t610;
    *(uint8_t*)0x7fff001fefde = t611;
    *(uint8_t*)0x7fff001fefdd = t612;
    *(uint8_t*)0x7fff001fefdc = t613;
    *(uint8_t*)0x7fff001fefdb = t614;
    *(uint8_t*)0x7fff001fefda = t615;
    *(uint8_t*)0x7fff001fefd9 = t616;
    *(uint64_t*)0x7fff001fefd8 = v7432;

    // 0x140611c24: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t617;
    *(uint8_t*)0x7fff001fefe6 = t618;
    *(uint8_t*)0x7fff001fefe5 = t619;
    *(uint8_t*)0x7fff001fefe4 = t620;
    *(uint8_t*)0x7fff001fefe3 = t621;
    *(uint8_t*)0x7fff001fefe2 = t622;
    *(uint8_t*)0x7fff001fefe1 = t623;
    *(uint64_t*)0x7fff001fefe0 = v7461;

    // 0x1404304b7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x4;
    *(uint64_t*)0x7fff001fee38 = 0x1404304bc;

    // 0x1404304c4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x4;
    *(uint64_t*)0x7fff001feff8 = 0x1404304c8;

    // 0x95376691a760d9e0: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t624;
    *(uint8_t*)0x95376691a760d9e0 = t624;

    // 0x95376691a760d9e2: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t625;
    *(uint8_t*)0x95376691a760d9e0 = t625;

    // 0x95376691a760d9e4: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t626;
    *(uint8_t*)0x95376691a760d9e0 = t626;

    // 0x95376691a760d9e6: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t627;
    *(uint8_t*)0x95376691a760d9e0 = t627;

    // 0x95376691a760d9e8: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t628;
    *(uint8_t*)0x95376691a760d9e0 = t628;

    // 0x95376691a760d9ea: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t629;
    *(uint8_t*)0x95376691a760d9e0 = t629;

    // 0x95376691a760d9ec: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t630;
    *(uint8_t*)0x95376691a760d9e0 = t630;

    // 0x95376691a760d9ee: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t631;
    *(uint8_t*)0x95376691a760d9e0 = t631;

    // 0x95376691a760d9f0: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t632;
    *(uint8_t*)0x95376691a760d9e0 = t632;

    // 0x95376691a760d9f2: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t633;
    *(uint8_t*)0x95376691a760d9e0 = t633;

    // 0x95376691a760d9f4: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t634;
    *(uint8_t*)0x95376691a760d9e0 = t634;

    // 0x95376691a760d9f6: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t635;
    *(uint8_t*)0x95376691a760d9e0 = t635;

    // 0x95376691a760d9f8: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t636;
    *(uint8_t*)0x95376691a760d9e0 = t636;

    // 0x95376691a760d9fa: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t637;
    *(uint8_t*)0x95376691a760d9e0 = t637;

    // 0x95376691a760d9fc: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t638;
    *(uint8_t*)0x95376691a760d9e0 = t638;

    // 0x95376691a760d9fe: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t639;
    *(uint8_t*)0x95376691a760d9e0 = t639;

    // 0x95376691a760da00: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t640;
    *(uint8_t*)0x95376691a760d9e0 = t640;

    // 0x95376691a760da02: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t641;
    *(uint8_t*)0x95376691a760d9e0 = t641;

    // 0x95376691a760da04: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t642;
    *(uint8_t*)0x95376691a760d9e0 = t642;

    // 0x95376691a760da06: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t643;
    *(uint8_t*)0x95376691a760d9e0 = t643;

    // 0x95376691a760da08: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t644;
    *(uint8_t*)0x95376691a760d9e0 = t644;

    // 0x95376691a760da0a: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t645;
    *(uint8_t*)0x95376691a760d9e0 = t645;

    // 0x95376691a760da0c: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t646;
    *(uint8_t*)0x95376691a760d9e0 = t646;

    // 0x95376691a760da0e: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t647;
    *(uint8_t*)0x95376691a760d9e0 = t647;

    // 0x95376691a760da10: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t648;
    *(uint8_t*)0x95376691a760d9e0 = t648;

    // 0x95376691a760da12: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t649;
    *(uint8_t*)0x95376691a760d9e0 = t649;

    // 0x95376691a760da14: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t650;
    *(uint8_t*)0x95376691a760d9e0 = t650;

    // 0x95376691a760da16: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t651;
    *(uint8_t*)0x95376691a760d9e0 = t651;

    // 0x95376691a760da18: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t652;
    *(uint8_t*)0x95376691a760d9e0 = t652;

    // 0x95376691a760da1a: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t653;
    *(uint8_t*)0x95376691a760d9e0 = t653;

    // 0x95376691a760da1c: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t654;
    *(uint8_t*)0x95376691a760d9e0 = t654;

    // 0x95376691a760da1e: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t655;
    *(uint8_t*)0x95376691a760d9e0 = t655;

    // 0x95376691a760da20: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t656;
    *(uint8_t*)0x95376691a760d9e0 = t656;

    // 0x95376691a760da22: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t657;
    *(uint8_t*)0x95376691a760d9e0 = t657;

    // 0x95376691a760da24: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t658;
    *(uint8_t*)0x95376691a760d9e0 = t658;

    // 0x95376691a760da26: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t659;
    *(uint8_t*)0x95376691a760d9e0 = t659;

    // 0x95376691a760da28: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t660;
    *(uint8_t*)0x95376691a760d9e0 = t660;

    // 0x95376691a760da2a: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t661;
    *(uint8_t*)0x95376691a760d9e0 = t661;

    // 0x95376691a760da2c: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t662;
    *(uint8_t*)0x95376691a760d9e0 = t662;

    // 0x95376691a760da2e: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t663;
    *(uint8_t*)0x95376691a760d9e0 = t663;

    // 0x95376691a760da30: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t664;
    *(uint8_t*)0x95376691a760d9e0 = t664;

    // 0x95376691a760da32: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t665;
    *(uint8_t*)0x95376691a760d9e0 = t665;

    // 0x95376691a760da34: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t666;
    *(uint8_t*)0x95376691a760d9e0 = t666;
```
