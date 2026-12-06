# Devirtualized pseudocode — chain driver_140399f66

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140399f66` |
| seed | `0xacc40b07649c2a4e` |
| insns_emulated | `3917` |
| expected_insns | `1484` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe019e6ad669d4782` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1372 |
| raw mem_writes | 6264 |
| stmts after lifting | 2974 |
| constant-only writes before fold | 1360 |
| constant-only writes after fold  | 1360 |
| byte-stores coalesced | 140 |
| stmts killed by DCE | 827 |
| CSE duplicate RHS avoided | 92 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0xe019e6ad669d34fc
   rcx = 0x7fff001ff030
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe019e6ad669d4784
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3711)
    t2 = zext<?>(v3714)
    t3 = zext<?>(v3722)
    t4 = zext<?>(v3725)
    t5 = (v3733 >> 0x1a)
    t6 = zext<?>(v3753)
    t7 = zext<?>(v3756)
    t8 = zext<?>(v3772)
    t9 = zext<?>(v3775)
   t10 = (v3776 << 0x1a)
   t11 = (v3726 | v3786)
   t12 = zext<?>(v3800)
   t13 = (v3808 >> 0x34)
   t14 = concat(extract<63:16>(v3810), (extract<15:0>(v3810) + zext<?>(v3830)))
   t15 = zext<?>(v3845)
   t16 = (v3846 << 0x34)
   t17 = (v3793 & v3855)
   t18 = (v3857 | v3848)
   t19 = (v2892 - v3864)
   t20 = zext<?>(v4289)
   t21 = zext<?>(v4294)
   t22 = zext<?>(v4304)
   t23 = zext<?>(v4307)
   t24 = zext<?>(v4315)
   t25 = zext<?>(v4324)
   t26 = zext<?>(v4333)
   t27 = zext<?>(v4341)
   t28 = zext<?>(v4361)
   t29 = zext<?>(v4364)
   t30 = zext<?>(v4373)
   t31 = (v4381 >> 0x1a)
   t32 = zext<?>(v4390)
   t33 = zext<?>(v4393)
   t34 = (v4401 >> 0x19)
   t35 = zext<?>(v4421)
   t36 = zext<?>(v4424)
   t37 = concat(0x0, (((~(v4441) & ~(v4445)) == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4457)
   t39 = zext<?>(v4473)
   t40 = zext<?>(v4484)
   t41 = zext<?>(v4493)
   t42 = (v4494 << 0x1a)
   t43 = (v4374 | v4504)
   t44 = zext<?>(v4520)
   t45 = (v4528 >> 0x34)
   t46 = (v4550 >> 0x33)
   t47 = zext<?>(v4570)
   t48 = zext<?>(v4578)
   t49 = concat(0x0, (((~(v4595) & ~(v4599)) == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v4603)
   t51 = zext<?>(v4611)
   t52 = concat(0x0, ((v4632 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v4636)
   t54 = zext<?>(v4644)
   t55 = zext<?>(v4652)
   t56 = zext<?>(v4669)
   t57 = concat(extract<63:16>(v4670), (extract<15:0>(v4537) + zext<?>(v4663)))
   t58 = zext<?>(v4680)
   t59 = zext<?>(v4689)
   t60 = (v4690 << 0x34)
   t61 = (v4511 & v4705)
   t62 = (v4707 | v4698)
   t63 = zext<?>(v4765)
   t64 = zext<?>(v4768)
   t65 = zext<?>(v4776)
   t66 = zext<?>(v4785)
   t67 = zext<?>(v4790)
   t68 = zext<?>(v4798)
   t69 = zext<?>(v4807)
   t70 = zext<?>(v4810)
   t71 = zext<?>(v4819)
   t72 = zext<?>(v4829)
   t73 = zext<?>(v4832)
   t74 = concat(0x0, ((v4849 == 1) ? 0x1 : 0x0))
   t75 = concat(0x0, (((~(v4866) & ~(v4870)) == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v4885)
   t77 = zext<?>(v4890)
   t78 = zext<?>(v4895)
   t79 = zext<?>(v4904)
   t80 = (v4905 << 0x1a)
   t81 = (v4820 | v4915)
   t82 = zext<?>(v4931)
   t83 = zext<?>(v4939)
   t84 = zext<?>(v4949)
   t85 = zext<?>(v4952)
   t86 = concat(0x0, ((v4972 == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v4976)
   t88 = concat(0x0, ((v4995 == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v5003)
   t90 = concat(0x0, (((~(v5020) & ~(v5024)) == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v5035)
   t92 = concat(0x0, ((v5041 == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v5045)
   t94 = zext<?>(v5053)
   t95 = zext<?>(v5061)
   t96 = zext<?>(v5070)
   t97 = zext<?>(v5079)
   t98 = zext<?>(v5088)
   t99 = (v5089 << 0x34)
  t100 = (v4922 & v5104)
  t101 = (v5106 | v5097)
  t102 = zext<?>(v5162)
  t103 = zext<?>(v5165)
  t104 = zext<?>(v5173)
  t105 = zext<?>(v5182)
  t106 = zext<?>(v5187)
  t107 = zext<?>(v5195)
  t108 = zext<?>(v5204)
  t109 = zext<?>(v5207)
  t110 = zext<?>(v5216)
  t111 = zext<?>(v5226)
  t112 = zext<?>(v5229)
  t113 = concat(0x0, ((v5246 == 1) ? 0x1 : 0x0))
  t114 = concat(0x0, (((~(v5263) & ~(v5267)) == 1) ? 0x1 : 0x0))
  t115 = zext<?>(v5284)
  t116 = zext<?>(v5289)
  t117 = zext<?>(v5294)
  t118 = zext<?>(v5303)
  t119 = (v5304 << 0x1a)
  t120 = (v5217 | v5314)
  t121 = zext<?>(v5330)
  t122 = zext<?>(v5338)
  t123 = zext<?>(v5346)
  t124 = zext<?>(v5349)
  t125 = concat(0x0, ((v5369 == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v5373)
  t127 = concat(0x0, ((v5390 == 1) ? 0x1 : 0x0))
  t128 = zext<?>(v5398)
  t129 = concat(0x0, (((~(v5415) & ~(v5419)) == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v5423)
  t131 = zext<?>(v5431)
  t132 = concat(0x0, ((v5452 == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v5456)
  t134 = zext<?>(v5464)
  t135 = zext<?>(v5472)
  t136 = zext<?>(v5483)
  t137 = zext<?>(v5492)
  t138 = zext<?>(v5501)
  t139 = (v5502 << 0x34)
  t140 = (v5321 & v5517)
  t141 = (v5519 | v5510)
  t142 = zext<?>(v5947)
  t143 = zext<?>(v5950)
  t144 = zext<?>(v5958)
  t145 = zext<?>(v5967)
  t146 = zext<?>(v5972)
  t147 = zext<?>(v5980)
  t148 = zext<?>(v5989)
  t149 = zext<?>(v5992)
  t150 = zext<?>(v6001)
  t151 = zext<?>(v6011)
  t152 = concat(0x0, ((v6028 == 1) ? 0x1 : 0x0))
  t153 = concat(0x0, (((~(v6045) & ~(v6049)) == 1) ? 0x1 : 0x0))
  t154 = zext<?>(v6055)
  t155 = zext<?>(v6066)
  t156 = zext<?>(v6071)
  t157 = zext<?>(v6080)
  t158 = (v6081 << 0x1a)
  t159 = (v6002 | v6091)
  t160 = zext<?>(v6107)
  t161 = zext<?>(v6115)
  t162 = zext<?>(v6125)
  t163 = concat(0x0, ((v6145 == 1) ? 0x1 : 0x0))
  t164 = zext<?>(v6149)
  t165 = concat(0x0, ((v6166 == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v6174)
  t167 = concat(0x0, (((~(v6191) & ~(v6195)) == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v6207)
  t169 = zext<?>(v6215)
  t170 = concat(0x0, ((v6238 == 1) ? 0x1 : 0x0))
  t171 = zext<?>(v6242)
  t172 = zext<?>(v6250)
  t173 = zext<?>(v6258)
  t174 = zext<?>(v6267)
  t175 = zext<?>(v6276)
  t176 = zext<?>(v6285)
  t177 = (v6286 << 0x34)
  t178 = (v6098 & v5517)
  t179 = (v6301 | v6294)
  t180 = (v6959 - v6961)
  t181 = (v6940 - v6961)
  t182 = (v6961 + v6973)
  t183 = (v6977 - v6973)
  t184 = (v7101 ^ v7097)
  t185 = (v7103 * v7097)
  t186 = (v7114 >> 0x3c)
  t187 = (v7123 >> 0x20)
  t188 = (v7125 >> (zext<64>(extract<7:0>(v7116)) & 0x3f))
  t189 = (v7141 ^ v7139)
  t190 = (v7143 * v7139)
  t191 = (v7154 >> 0x3c)
  t192 = (v7163 >> 0x20)
  t193 = (v7165 >> (zext<64>(extract<7:0>(v7156)) & 0x3f))
  t194 = (v7132 ^ v7110)
  t195 = (v7179 * v7097)
  t196 = (v7172 ^ v7150)
  t197 = (v7190 * v7139)
  t198 = (v7186 ^ v7197)
  t199 = (v7208 ^ v7201)
  t200 = (v7232 ^ v7230)
  t201 = (v7234 * v7230)
  t202 = (v7245 >> 0x3c)
  t203 = (v7254 >> 0x20)
  t204 = (v7256 >> (zext<64>(extract<7:0>(v7247)) & 0x3f))
  t205 = (v7263 ^ v7241)
  t206 = (v7270 * v7230)
  t207 = (v7277 ^ v7197)
  t208 = (v7288 ^ v7281)
  t209 = (v7312 ^ v7310)
  t210 = (v7314 * v7310)
  t211 = (v7325 >> 0x3c)
  t212 = (v7334 >> 0x20)
  t213 = (v7336 >> (zext<64>(extract<7:0>(v7327)) & 0x3f))
  t214 = (v7343 ^ v7321)
  t215 = (v7350 * v7310)
  t216 = (v7357 ^ v7197)
  t217 = (v7368 ^ v7361)
  t218 = (v7446 | v7217)
  t219 = (v7448 | v7377)
  t220 = concat(0x0, ((v7460 == 1) ? 0x1 : 0x0))
  t221 = zext<?>(v7466)
  t222 = (v7489 ^ v7487)
  t223 = (v7491 * v7487)
  t224 = (v7502 >> 0x3c)
  t225 = (v7511 >> 0x20)
  t226 = (v7513 >> (zext<64>(extract<7:0>(v7504)) & 0x3f))
  t227 = (v7520 ^ v7498)
  t228 = (v7527 * v7487)
  t229 = (v7534 ^ v7197)
  t230 = (v7564 - v7556)
  t231 = (v7574 + v7566)
  t232 = (v7588 ^ v7584)
  t233 = (v7590 * v7584)
  t234 = (v7601 >> 0x3c)
  t235 = (v7610 >> 0x20)
  t236 = (v7612 >> (zext<64>(extract<7:0>(v7603)) & 0x3f))
  t237 = (v7576 * v7474)
  t238 = (v7626 + v7556)
  t239 = (v7619 ^ v7597)
  t240 = (v7638 * v7584)
  t241 = (v7651 ^ v7649)
  t242 = (v7653 * v7649)
  t243 = (v7664 >> 0x3c)
  t244 = (v7673 >> 0x20)
  t245 = (v7675 >> (zext<64>(extract<7:0>(v7666)) & 0x3f))
  t246 = (v7682 ^ v7660)
  t247 = (v7689 * v7649)
  t248 = (v7696 ^ v7645)
  t249 = (v7709 ^ v7707)
  t250 = (v7713 * v7707)
  t251 = (v7724 >> 0x3c)
  t252 = (v7733 >> 0x20)
  t253 = (v7735 >> (zext<64>(extract<7:0>(v7726)) & 0x3f))
  t254 = (v7749 ^ v7700)
  t255 = (v7742 ^ v7720)
  t256 = (v7758 * v7707)
  t257 = (v7765 ^ v7645)
  t258 = (v7776 ^ v7769)
  t259 = -(v7796)
  t260 = (v7778 | v7751)
  t261 = concat(0xc65681e807a9ba, ((v7830 == 1) ? 0x1 : 0x0))
  t262 = (v7841 ^ v7487)
  t263 = (v7843 * v7487)
  t264 = (v7854 >> 0x3c)
  t265 = (v7863 >> 0x20)
  t266 = (v7865 >> (zext<64>(extract<7:0>(v7856)) & 0x3f))
  t267 = (v7872 ^ v7850)
  t268 = (v7879 * v7487)
  t269 = (v7886 ^ v7645)
  t270 = concat(0x0, ((v7905 == 1) ? 0x1 : 0x0))
  t271 = (v7935 ^ v7933)
  t272 = (v7937 * v7933)
  t273 = (v7948 >> 0x3c)
  t274 = (v7957 >> 0x20)
  t275 = (v7959 >> (zext<64>(extract<7:0>(v7950)) & 0x3f))
  t276 = (v7966 ^ v7944)
  t277 = (v7973 * v7933)
  t278 = (v7980 ^ v7645)
  t279 = (v8002 - v7630)
  t280 = (v8020 + v8012)
  t281 = (v8048 ^ v8044)
  t282 = (v8050 * v8044)
  t283 = (v8061 >> 0x3c)
  t284 = (v8070 >> 0x20)
  t285 = (v8072 >> (zext<64>(extract<7:0>(v8063)) & 0x3f))
  t286 = (v8086 + v8036)
  t287 = (v8079 ^ v8057)
  t288 = (v8096 * v8044)
  t289 = (v8109 ^ v8107)
  t290 = (v8111 * v8107)
  t291 = (v8122 >> 0x3c)
  t292 = (v8131 >> 0x20)
  t293 = (v8133 >> (zext<64>(extract<7:0>(v8124)) & 0x3f))
  t294 = (v8140 ^ v8118)
  t295 = (v8147 * v8107)
  t296 = (v8154 ^ v8103)
  t297 = (v8165 ^ v8158)
  t298 = (v8176 ^ v8174)
  t299 = (v8178 * v8174)
  t300 = (v8189 >> 0x3c)
  t301 = (v8198 >> 0x20)
  t302 = (v8200 >> (zext<64>(extract<7:0>(v8191)) & 0x3f))
  t303 = (v8207 ^ v8185)
  t304 = (v8214 * v8174)
  t305 = (v8221 ^ v8103)
  t306 = (v8234 ^ v8232)
  t307 = (v8236 * v8232)
  t308 = (v8247 >> 0x3c)
  t309 = (v8256 >> 0x20)
  t310 = (v8258 >> (zext<64>(extract<7:0>(v8249)) & 0x3f))
  t311 = (v8272 ^ v8225)
  t312 = (v8274 | v8167)
  t313 = (v8265 ^ v8243)
  t314 = (v8288 * v8232)
  t315 = (v8295 ^ v8103)
  t316 = (v8306 ^ v8299)
  t317 = (v8308 | v8281)
  t318 = concat(0x0, ((v8346 == 1) ? 0x1 : 0x0))
  t319 = (v8359 ^ v8357)
  t320 = (v8361 * v8357)
  t321 = (v8372 >> 0x3c)
  t322 = (v8381 >> 0x20)
  t323 = (v8383 >> (zext<64>(extract<7:0>(v8374)) & 0x3f))
  t324 = (v8390 ^ v8368)
  t325 = (v8397 * v8357)
  t326 = (v8404 ^ v8103)
  t327 = (v8408 - v7630)
  t328 = (v8447 + v8439)
  t329 = (v7630 + v2805)
  t330 = (v8481 + v8473)
  t331 = (v8527 - v8529)
  t332 = (v8531 + v8516)
  t333 = (v8547 + v8539)
  t334 = (v8565 - v8529)
  t335 = (v8569 - v8559)
  t336 = (v8585 + v8577)
  t337 = (v8587 * v8595)
  t338 = (v8597 + v8559)
  t339 = (v8601 + v8529)
  t340 = -(v8601)
  t341 = (v8046 - v8682)
  t342 = (v8697 + v8689)
  t343 = (v8707 | v7210)
  t344 = (v8709 | v7290)
  t345 = concat(extract<63:8>(v8729), ((v8734 == 0) ? 0x1 : 0x0))
  t346 = concat(extract<63:8>(v8729), (((v8734 == 0) ? 0x1 : 0x0) & 0x4))
  t347 = zext<?>(v8753)
  t348 = (v8699 * v8756)
  t349 = zext<?>(v8807)
  t350 = zext<?>(v8812)
  t351 = concat(0x0, ((v8829 == 1) ? 0x1 : 0x0))
  t352 = zext<?>(v8839)
  t353 = (v8848 << 0x1a)
  t354 = (v8813 | v8850)
  t355 = concat(0x0, ((v8876 == 1) ? 0x1 : 0x0))
  t356 = zext<?>(v8880)
  t357 = zext<?>(v8888)
  t358 = (v8889 << 0x34)
  t359 = (v8857 & v8904)
  t360 = (v8906 | v8897)
  t361 = (v8920 * v8913)
  t362 = (v8926 * v8913)
  t363 = (v8928 + v2924)
  t364 = (v8557 | v8595)
  t365 = (v8932 * v8963)
  t366 = (v8985 + v8922)
  t367 = (v8940 * v9460)
  t368 = (v9474 - v9468)
  t369 = (v9486 + v9417)
  t370 = (v9460 - v9468)
  t371 = (v9502 + v9468)
  t372 = (v9555 + v9547)
  t373 = (v9954 * v9982)
  t374 = (v9962 - v9984)
  t375 = (v9936 - v9984)
  t376 = (v9974 + v9984)
  t377 = (v10105 + v2998)
  t378 = (v10107 + v10101)
  t379 = (v10115 * v10133)
  t380 = (v10125 + v10135)
  t381 = (v10160 - v10158)
  t382 = (v10202 - v10195)
  t383 = (v10212 + v10204)
  t384 = (v10214 * v10133)
  t385 = (v10224 + v10232)
  t386 = (v10255 - v10257)
  t387 = (v10259 * v10133)
  t388 = (v10267 + v10257)
  t389 = (v10292 - v10290)
  t390 = (v10294 * v8756)
  t391 = (v10302 + v10290)
  t392 = (v10349 + v10341)
  t393 = (v10351 * v9982)
  t394 = (v10371 - v10363)
  t395 = (v10385 - v10363)
  t396 = (v10405 + v10403)
  t397 = (v10363 + v2805)
  t398 = (v10435 + v10427)
  t399 = (v10480 * v9982)
  t400 = (v10474 - v10488)
  t401 = (v10514 + v10512)
  t402 = (v10528 + v10488)
  t403 = (v10560 + v10552)
  t404 = (v10562 + v9756)
  t405 = extract<63:56>(v2048)
  t406 = extract<55:48>(v2048)
  t407 = extract<47:40>(v2048)
  t408 = extract<39:32>(v2048)
  t409 = extract<31:24>(v2048)
  t410 = extract<23:16>(v2048)
  t411 = extract<15:8>(v2048)
  t412 = extract<63:56>(v2050)
  t413 = extract<55:48>(v2050)
  t414 = extract<47:40>(v2050)
  t415 = extract<39:32>(v2050)
  t416 = extract<31:24>(v2050)
  t417 = extract<23:16>(v2050)
  t418 = extract<15:8>(v2050)
  t419 = extract<63:56>(v2054)
  t420 = extract<55:48>(v2054)
  t421 = extract<47:40>(v2054)
  t422 = extract<39:32>(v2054)
  t423 = extract<31:24>(v2054)
  t424 = extract<23:16>(v2054)
  t425 = extract<15:8>(v2054)
  t426 = extract<63:56>(v2058)
  t427 = extract<55:48>(v2058)
  t428 = extract<47:40>(v2058)
  t429 = extract<39:32>(v2058)
  t430 = extract<31:24>(v2058)
  t431 = extract<23:16>(v2058)
  t432 = extract<15:8>(v2058)
  t433 = extract<63:56>(v2056)
  t434 = extract<55:48>(v2056)
  t435 = extract<47:40>(v2056)
  t436 = extract<39:32>(v2056)
  t437 = extract<31:24>(v2056)
  t438 = extract<23:16>(v2056)
  t439 = extract<15:8>(v2056)
  t440 = extract<63:56>(v2051)
  t441 = extract<55:48>(v2051)
  t442 = extract<47:40>(v2051)
  t443 = extract<39:32>(v2051)
  t444 = extract<31:24>(v2051)
  t445 = extract<23:16>(v2051)
  t446 = extract<15:8>(v2051)
  t447 = extract<63:56>(v2053)
  t448 = extract<55:48>(v2053)
  t449 = extract<47:40>(v2053)
  t450 = extract<39:32>(v2053)
  t451 = extract<31:24>(v2053)
  t452 = extract<23:16>(v2053)
  t453 = extract<15:8>(v2053)
  t454 = extract<63:56>(v2055)
  t455 = extract<55:48>(v2055)
  t456 = extract<47:40>(v2055)
  t457 = extract<39:32>(v2055)
  t458 = extract<31:24>(v2055)
  t459 = extract<23:16>(v2055)
  t460 = extract<15:8>(v2055)
  t461 = extract<63:56>(v2057)
  t462 = extract<55:48>(v2057)
  t463 = extract<47:40>(v2057)
  t464 = extract<39:32>(v2057)
  t465 = extract<31:24>(v2057)
  t466 = extract<23:16>(v2057)
  t467 = extract<15:8>(v2057)
  t468 = extract<63:56>(v2403)
  t469 = extract<55:48>(v2403)
  t470 = extract<47:40>(v2403)
  t471 = extract<39:32>(v2403)
  t472 = extract<31:24>(v2403)
  t473 = extract<23:16>(v2403)
  t474 = extract<15:8>(v2403)
  t475 = extract<63:56>(v2059)
  t476 = extract<55:48>(v2059)
  t477 = extract<47:40>(v2059)
  t478 = extract<39:32>(v2059)
  t479 = extract<31:24>(v2059)
  t480 = extract<23:16>(v2059)
  t481 = extract<15:8>(v2059)
  t482 = extract<63:56>(v2049)
  t483 = extract<55:48>(v2049)
  t484 = extract<47:40>(v2049)
  t485 = extract<39:32>(v2049)
  t486 = extract<31:24>(v2049)
  t487 = extract<23:16>(v2049)
  t488 = extract<15:8>(v2049)
  t489 = extract<63:56>(v2818)
  t490 = extract<55:48>(v2818)
  t491 = extract<47:40>(v2818)
  t492 = extract<39:32>(v2818)
  t493 = extract<31:24>(v2818)
  t494 = extract<23:16>(v2818)
  t495 = extract<15:8>(v2818)
  t496 = extract<63:56>(v2831)
  t497 = extract<55:48>(v2831)
  t498 = extract<47:40>(v2831)
  t499 = extract<39:32>(v2831)
  t500 = extract<31:24>(v2831)
  t501 = extract<23:16>(v2831)
  t502 = extract<15:8>(v2831)
  t503 = extract<63:56>(v2959)
  t504 = extract<55:48>(v2959)
  t505 = extract<47:40>(v2959)
  t506 = extract<39:32>(v2959)
  t507 = extract<31:24>(v2959)
  t508 = extract<23:16>(v2959)
  t509 = extract<15:8>(v2959)
  t510 = extract<63:56>(v2998)
  t511 = extract<55:48>(v2998)
  t512 = extract<47:40>(v2998)
  t513 = extract<39:32>(v2998)
  t514 = extract<31:24>(v2998)
  t515 = extract<23:16>(v2998)
  t516 = extract<15:8>(v2998)
  t517 = extract<63:56>(v3011)
  t518 = extract<55:48>(v3011)
  t519 = extract<47:40>(v3011)
  t520 = extract<39:32>(v3011)
  t521 = extract<31:24>(v3011)
  t522 = extract<23:16>(v3011)
  t523 = extract<15:8>(v3011)
  t524 = extract<63:56>(v3024)
  t525 = extract<55:48>(v3024)
  t526 = extract<47:40>(v3024)
  t527 = extract<39:32>(v3024)
  t528 = extract<31:24>(v3024)
  t529 = extract<23:16>(v3024)
  t530 = extract<15:8>(v3024)
  t531 = extract<63:56>(v3037)
  t532 = extract<55:48>(v3037)
  t533 = extract<47:40>(v3037)
  t534 = extract<39:32>(v3037)
  t535 = extract<31:24>(v3037)
  t536 = extract<23:16>(v3037)
  t537 = extract<15:8>(v3037)
  t538 = extract<63:56>(v3050)
  t539 = extract<55:48>(v3050)
  t540 = extract<47:40>(v3050)
  t541 = extract<39:32>(v3050)
  t542 = extract<31:24>(v3050)
  t543 = extract<23:16>(v3050)
  t544 = extract<15:8>(v3050)
  t545 = extract<63:56>(v3063)
  t546 = extract<55:48>(v3063)
  t547 = extract<47:40>(v3063)
  t548 = extract<39:32>(v3063)
  t549 = extract<31:24>(v3063)
  t550 = extract<23:16>(v3063)
  t551 = extract<15:8>(v3063)
  t552 = extract<63:56>(v2957)
  t553 = extract<55:48>(v2957)
  t554 = extract<47:40>(v2957)
  t555 = extract<39:32>(v2957)
  t556 = extract<31:24>(v2957)
  t557 = extract<23:16>(v2957)
  t558 = extract<15:8>(v2957)
  t559 = extract<63:56>(v3463)
  t560 = extract<55:48>(v3463)
  t561 = extract<47:40>(v3463)
  t562 = extract<39:32>(v3463)
  t563 = extract<31:24>(v3463)
  t564 = extract<23:16>(v3463)
  t565 = extract<15:8>(v3463)
  t566 = extract<63:56>(v3527)
  t567 = extract<55:48>(v3527)
  t568 = extract<47:40>(v3527)
  t569 = extract<39:32>(v3527)
  t570 = extract<31:24>(v3527)
  t571 = extract<23:16>(v3527)
  t572 = extract<15:8>(v3527)
  t573 = extract<31:0>(v3709)
  t574 = (v3711 & 0x3ffffff)
  t575 = extract<31:0>((0x520 + v3709))
  t576 = (v3722 & 0x3ffffff)
  t577 = extract<63:56>(v3735)
  t578 = extract<55:48>(v3735)
  t579 = extract<47:40>(v3735)
  t580 = extract<39:32>(v3735)
  t581 = extract<31:24>(v3735)
  t582 = extract<23:16>(v3735)
  t583 = extract<15:8>(v3735)
  t584 = extract<31:0>(v3735)
  t585 = (v3753 & 0x3ffffff)
  t586 = (v3725 - v3714)
  t587 = (v3772 + zext<?>(v3766))
  t588 = (v3775 & 0x3ffffff)
  t589 = extract<63:56>(v3810)
  t590 = extract<55:48>(v3810)
  t591 = extract<47:40>(v3810)
  t592 = extract<39:32>(v3810)
  t593 = extract<31:24>(v3810)
  t594 = extract<23:16>(v3810)
  t595 = extract<15:8>(v3810)
  t596 = (v3800 - v3756)
  t597 = (extract<15:0>(v3810) + zext<?>(v3830))
  t598 = zext<?>(v3844)
  t599 = extract<31:0>(v4287)
  t600 = (v4289 & 0x3ffffff)
  t601 = (v4304 & 0x622f06)
  t602 = (v4307 + v4307)
  t603 = (0x622f06 + extract<31:0>(v4287))
  t604 = (v4324 & 0x3ffffff)
  t605 = -(v4315)
  t606 = extract<31:0>((v4287 + v4342))
  t607 = (v4361 + 0x622f06)
  t608 = (v4364 & 0x3ffffff)
  t609 = extract<31:0>(v4383)
  t610 = (v4390 & 0x3ffffff)
  t611 = extract<63:56>(v4403)
  t612 = extract<55:48>(v4403)
  t613 = extract<47:40>(v4403)
  t614 = extract<39:32>(v4403)
  t615 = extract<31:24>(v4403)
  t616 = extract<23:16>(v4403)
  t617 = extract<15:8>(v4403)
  t618 = extract<31:0>(v4403)
  t619 = (v4421 & 0x1b9d050)
  t620 = (v4373 - v4333)
  t621 = (v4333 - v4294)
  t622 = extract<63:56>(v4383)
  t623 = extract<55:48>(v4383)
  t624 = extract<47:40>(v4383)
  t625 = extract<39:32>(v4383)
  t626 = extract<31:24>(v4383)
  t627 = extract<23:16>(v4383)
  t628 = extract<15:8>(v4383)
  t629 = ((v4457 + 0x2dce828) + zext<?>(v4451))
  t630 = (v4473 - v4424)
  t631 = (v4484 - extract<31:0>(v4447))
  t632 = (v4493 & 0x3ffffff)
  t633 = extract<63:56>(v4530)
  t634 = extract<55:48>(v4530)
  t635 = extract<47:40>(v4530)
  t636 = extract<39:32>(v4530)
  t637 = extract<31:24>(v4530)
  t638 = extract<23:16>(v4530)
  t639 = extract<15:8>(v4530)
  t640 = extract<63:56>(v4552)
  t641 = extract<55:48>(v4552)
  t642 = extract<47:40>(v4552)
  t643 = extract<39:32>(v4552)
  t644 = extract<31:24>(v4552)
  t645 = extract<23:16>(v4552)
  t646 = extract<15:8>(v4552)
  t647 = (extract<31:0>(v4552) & 0x46d)
  t648 = (v4473 & 0x3ffffff)
  t649 = (v4520 - v4578)
  t650 = (v4424 | extract<31:0>(v4447))
  t651 = -(v4603)
  t652 = (v4611 & 0x3ffffff)
  t653 = (extract<31:0>(v4634) & extract<31:0>(v4447))
  t654 = (v4636 | extract<31:0>(v4601))
  t655 = (v4644 + v4570)
  t656 = (v4578 - v4393)
  t657 = extract<31:0>(v4537)
  t658 = (extract<31:0>(v4672) - v4652)
  t659 = (v4680 + 0xa36)
  t660 = (v4765 & 0xfab101)
  t661 = (v4768 + v4768)
  t662 = extract<31:0>((v4287 + v4763))
  t663 = (v4785 & 0x3ffffff)
  t664 = -(v4776)
  t665 = extract<31:0>((v4287 + v4799))
  t666 = (v4807 + 0xfab101)
  t667 = (v4810 & 0x3ffffff)
  t668 = extract<31:0>(v4827)
  t669 = (v4829 & 0x136ad2)
  t670 = (v4790 - 0xfab101)
  t671 = (v4819 - v4790)
  t672 = extract<63:56>(v4714)
  t673 = extract<55:48>(v4714)
  t674 = extract<47:40>(v4714)
  t675 = extract<39:32>(v4714)
  t676 = extract<31:24>(v4714)
  t677 = extract<23:16>(v4714)
  t678 = extract<15:8>(v4714)
  t679 = extract<31:0>((v4855 + v4460))
  t680 = extract<31:0>((v4886 + v4888))
  t681 = (v4890 - v4832)
  t682 = (v4895 - extract<31:0>(v4872))
  t683 = (v4890 & 0x3ffffff)
  t684 = (v4904 & 0x3ffffff)
  t685 = extract<31:0>(v4947)
  t686 = (v4949 & 0x8f3)
  t687 = (v4885 & 0x3ffffff)
  t688 = (extract<31:0>(v4974) & extract<31:0>(v4855))
  t689 = (v4931 - 0x209b569)
  t690 = (extract<31:0>(v5001) | v4976)
  t691 = (v4939 - v4931)
  t692 = (v4832 | extract<31:0>(v4872))
  t693 = (extract<31:0>(v5043) & extract<31:0>(v4872))
  t694 = (v5045 | extract<31:0>(v5026))
  t695 = (v5053 + v4952)
  t696 = (v5003 + extract<31:0>(v4530))
  t697 = (v5070 - v5061)
  t698 = (v5079 + 0xc79)
  t699 = (v5162 & 0x188cf30)
  t700 = (v5165 + v5165)
  t701 = extract<31:0>((v4287 + v5160))
  t702 = (v5182 & 0x3ffffff)
  t703 = -(v5173)
  t704 = extract<31:0>((v4287 + v5196))
  t705 = (v5204 + 0x188cf30)
  t706 = (v5207 & 0x3ffffff)
  t707 = extract<31:0>(v5224)
  t708 = (v5226 & 0x2c155e0)
  t709 = (v5187 - 0x188cf30)
  t710 = (v5216 - v5187)
  t711 = extract<63:56>(v5113)
  t712 = extract<55:48>(v5113)
  t713 = extract<47:40>(v5113)
  t714 = extract<39:32>(v5113)
  t715 = extract<31:24>(v5113)
  t716 = extract<23:16>(v5113)
  t717 = extract<15:8>(v5113)
  t718 = extract<31:0>((v5252 + v5282))
  t719 = extract<31:0>((v5285 + v5287))
  t720 = (v5289 - v5229)
  t721 = (v5294 - extract<31:0>(v5269))
  t722 = (v5289 & 0x3ffffff)
  t723 = (v5303 & 0x3ffffff)
  t724 = (v5346 & 0x3ed)
  t725 = (v5284 & 0x3ffffff)
  t726 = (extract<31:0>(v5371) & extract<31:0>(v5252))
  t727 = (v5330 - 0x360aaf0)
  t728 = (extract<31:0>(v5396) | v5373)
  t729 = (v5338 - v5330)
  t730 = (v5229 | extract<31:0>(v5269))
  t731 = -(v5423)
  t732 = (v5431 & 0x3ffffff)
  t733 = (extract<31:0>(v5454) & extract<31:0>(v5269))
  t734 = (v5456 | extract<31:0>(v5421))
  t735 = (v5464 + v5349)
  t736 = (v5398 + extract<31:0>(v5481))
  t737 = (v5483 - v5472)
  t738 = (v5492 + 0x9f6)
  t739 = extract<63:56>(v5526)
  t740 = extract<55:48>(v5526)
  t741 = extract<47:40>(v5526)
  t742 = extract<39:32>(v5526)
  t743 = extract<31:24>(v5526)
  t744 = extract<23:16>(v5526)
  t745 = extract<15:8>(v5526)
  t746 = extract<31:0>(v5945)
  t747 = (v5947 & 0xf2fd89)
  t748 = (v5950 + v5950)
  t749 = extract<31:0>((v5945 + v5943))
  t750 = (v5967 & 0x3ffffff)
  t751 = -(v5958)
  t752 = extract<31:0>((v5945 + v5981))
  t753 = (v5989 + 0xf2fd89)
  t754 = (v5992 & 0x3ffffff)
  t755 = (extract<31:0>(v6009) & 0x311318a)
  t756 = (v5972 - 0xf2fd89)
  t757 = (v6001 - v5972)
  t758 = (extract<31:0>(v6053) + extract<31:0>(v6034))
  t759 = extract<31:0>((v6056 + v6064))
  t760 = (v6066 - v6011)
  t761 = (v6071 - extract<31:0>(v6051))
  t762 = (v6066 & 0x3ffffff)
  t763 = (v6080 & 0x3ffffff)
  t764 = (extract<31:0>(v6123) & 0x847)
  t765 = (v6055 & 0x3ffffff)
  t766 = (extract<31:0>(v6147) & extract<31:0>(v6034))
  t767 = (v6107 - 0x38898c5)
  t768 = (extract<31:0>(v6172) | v6149)
  t769 = (v6115 - v6107)
  t770 = (v6011 | extract<31:0>(v6051))
  t771 = -(v6207)
  t772 = (v6215 & 0x3ffffff)
  t773 = (extract<31:0>(v6240) & extract<31:0>(v6051))
  t774 = (v6242 | extract<31:0>(v6197))
  t775 = (v6250 + v6125)
  t776 = (v6174 + extract<31:0>(v5481))
  t777 = (v6267 - v6258)
  t778 = (v6276 + 0xc23)
  t779 = extract<63:56>(v6308)
  t780 = extract<55:48>(v6308)
  t781 = extract<47:40>(v6308)
  t782 = extract<39:32>(v6308)
  t783 = extract<31:24>(v6308)
  t784 = extract<23:16>(v6308)
  t785 = extract<15:8>(v6308)
  t786 = extract<63:56>(v7047)
  t787 = extract<55:48>(v7047)
  t788 = extract<47:40>(v7047)
  t789 = extract<39:32>(v7047)
  t790 = extract<31:24>(v7047)
  t791 = extract<23:16>(v7047)
  t792 = extract<15:8>(v7047)
  t793 = extract<63:56>(v7210)
  t794 = extract<55:48>(v7210)
  t795 = extract<47:40>(v7210)
  t796 = extract<39:32>(v7210)
  t797 = extract<31:24>(v7210)
  t798 = extract<23:16>(v7210)
  t799 = extract<15:8>(v7210)
  t800 = extract<63:56>(v7290)
  t801 = extract<55:48>(v7290)
  t802 = extract<47:40>(v7290)
  t803 = extract<39:32>(v7290)
  t804 = extract<31:24>(v7290)
  t805 = extract<23:16>(v7290)
  t806 = extract<15:8>(v7290)
  t807 = extract<63:56>(v7370)
  t808 = extract<55:48>(v7370)
  t809 = extract<47:40>(v7370)
  t810 = extract<39:32>(v7370)
  t811 = extract<31:24>(v7370)
  t812 = extract<23:16>(v7370)
  t813 = extract<15:8>(v7370)
  t814 = (extract<31:0>(v7464) & 0x1)
  t815 = extract<63:56>(v7467)
  t816 = extract<55:48>(v7467)
  t817 = extract<47:40>(v7467)
  t818 = extract<39:32>(v7467)
  t819 = extract<31:24>(v7466)
  t820 = extract<23:16>(v7466)
  t821 = extract<15:8>(v7466)
  t822 = extract<63:56>(v7538)
  t823 = extract<55:48>(v7538)
  t824 = extract<47:40>(v7538)
  t825 = extract<39:32>(v7538)
  t826 = extract<31:24>(v7538)
  t827 = extract<23:16>(v7538)
  t828 = extract<15:8>(v7538)
  t829 = (v7890 - v7897)
  t830 = extract<63:56>(v7984)
  t831 = extract<55:48>(v7984)
  t832 = extract<47:40>(v7984)
  t833 = extract<39:32>(v7984)
  t834 = extract<31:24>(v7984)
  t835 = extract<23:16>(v7984)
  t836 = extract<15:8>(v7984)
  t837 = extract<63:56>(v8495)
  t838 = extract<55:48>(v8495)
  t839 = extract<47:40>(v8495)
  t840 = extract<39:32>(v8495)
  t841 = extract<31:24>(v8495)
  t842 = extract<23:16>(v8495)
  t843 = extract<15:8>(v8495)
  t844 = extract<63:56>(v8661)
  t845 = extract<55:48>(v8661)
  t846 = extract<47:40>(v8661)
  t847 = extract<39:32>(v8661)
  t848 = extract<31:24>(v8661)
  t849 = extract<23:16>(v8661)
  t850 = extract<15:8>(v8661)
  t851 = (((v8734 == 0) ? 0x1 : 0x0) & 0x4)
  t852 = zext<?>(v8752)
  t853 = extract<63:56>(v8756)
  t854 = extract<55:48>(v8756)
  t855 = extract<47:40>(v8756)
  t856 = extract<39:32>(v8756)
  t857 = extract<31:24>(v8753)
  t858 = extract<23:16>(v8753)
  t859 = extract<15:8>(v8753)
  t860 = extract<63:56>(v8788)
  t861 = extract<55:48>(v8788)
  t862 = extract<47:40>(v8788)
  t863 = extract<39:32>(v8788)
  t864 = extract<31:24>(v8788)
  t865 = extract<23:16>(v8788)
  t866 = extract<15:8>(v8788)
  t867 = extract<31:0>((0x20 + v8529))
  t868 = (v8807 & 0x3ffffff)
  t869 = (v8812 - 0x20)
  t870 = (extract<31:0>(v8837) + extract<31:0>(v8835))
  t871 = (v8839 & 0x3ffffff)
  t872 = (extract<31:0>(v8878) & extract<31:0>(v8835))
  t873 = (v8880 + extract<31:0>(v3810))
  t874 = extract<63:56>(v8963)
  t875 = extract<55:48>(v8963)
  t876 = extract<47:40>(v8963)
  t877 = extract<39:32>(v8963)
  t878 = extract<31:24>(v8963)
  t879 = extract<23:16>(v8963)
  t880 = extract<15:8>(v8963)
  t881 = extract<63:56>(v9029)
  t882 = extract<55:48>(v9029)
  t883 = extract<47:40>(v9029)
  t884 = extract<39:32>(v9029)
  t885 = extract<31:24>(v9029)
  t886 = extract<23:16>(v9029)
  t887 = extract<15:8>(v9029)
  t888 = extract<63:56>(v9261)
  t889 = extract<55:48>(v9261)
  t890 = extract<47:40>(v9261)
  t891 = extract<39:32>(v9261)
  t892 = extract<31:24>(v9261)
  t893 = extract<23:16>(v9261)
  t894 = extract<15:8>(v9261)
  t895 = extract<63:56>(v9756)
  t896 = extract<55:48>(v9756)
  t897 = extract<47:40>(v9756)
  t898 = extract<39:32>(v9756)
  t899 = extract<31:24>(v9756)
  t900 = extract<23:16>(v9756)
  t901 = extract<15:8>(v9756)
  t902 = extract<63:56>(v9769)
  t903 = extract<55:48>(v9769)
  t904 = extract<47:40>(v9769)
  t905 = extract<39:32>(v9769)
  t906 = extract<31:24>(v9769)
  t907 = extract<23:16>(v9769)
  t908 = extract<15:8>(v9769)
  t909 = extract<63:56>(v9782)
  t910 = extract<55:48>(v9782)
  t911 = extract<47:40>(v9782)
  t912 = extract<39:32>(v9782)
  t913 = extract<31:24>(v9782)
  t914 = extract<23:16>(v9782)
  t915 = extract<15:8>(v9782)
  t916 = extract<63:56>(v9795)
  t917 = extract<55:48>(v9795)
  t918 = extract<47:40>(v9795)
  t919 = extract<39:32>(v9795)
  t920 = extract<31:24>(v9795)
  t921 = extract<23:16>(v9795)
  t922 = extract<15:8>(v9795)
  t923 = extract<63:56>(v9569)
  t924 = extract<55:48>(v9569)
  t925 = extract<47:40>(v9569)
  t926 = extract<39:32>(v9569)
  t927 = extract<31:24>(v9569)
  t928 = extract<23:16>(v9569)
  t929 = extract<15:8>(v9569)
  t930 = extract<63:56>(v10072)
  t931 = extract<55:48>(v10072)
  t932 = extract<47:40>(v10072)
  t933 = extract<39:32>(v10072)
  t934 = extract<31:24>(v10072)
  t935 = extract<23:16>(v10072)
  t936 = extract<15:8>(v10072)
  t937 = extract<63:56>(v10139)
  t938 = extract<55:48>(v10139)
  t939 = extract<47:40>(v10139)
  t940 = extract<39:32>(v10139)
  t941 = extract<31:24>(v10139)
  t942 = extract<23:16>(v10139)
  t943 = extract<15:8>(v10139)
  t944 = extract<63:56>(v10174)
  t945 = extract<55:48>(v10174)
  t946 = extract<47:40>(v10174)
  t947 = extract<39:32>(v10174)
  t948 = extract<31:24>(v10174)
  t949 = extract<23:16>(v10174)
  t950 = extract<15:8>(v10174)
  t951 = extract<63:56>(v10236)
  t952 = extract<55:48>(v10236)
  t953 = extract<47:40>(v10236)
  t954 = extract<39:32>(v10236)
  t955 = extract<31:24>(v10236)
  t956 = extract<23:16>(v10236)
  t957 = extract<15:8>(v10236)
  t958 = extract<63:56>(v10271)
  t959 = extract<55:48>(v10271)
  t960 = extract<47:40>(v10271)
  t961 = extract<39:32>(v10271)
  t962 = extract<31:24>(v10271)
  t963 = extract<23:16>(v10271)
  t964 = extract<15:8>(v10271)
  t965 = extract<63:56>(v10306)
  t966 = extract<55:48>(v10306)
  t967 = extract<47:40>(v10306)
  t968 = extract<39:32>(v10306)
  t969 = extract<31:24>(v10306)
  t970 = extract<23:16>(v10306)
  t971 = extract<15:8>(v10306)
  t972 = extract<63:56>(v10445)
  t973 = extract<55:48>(v10445)
  t974 = extract<47:40>(v10445)
  t975 = extract<39:32>(v10445)
  t976 = extract<31:24>(v10445)
  t977 = extract<23:16>(v10445)
  t978 = extract<15:8>(v10445)
  t979 = extract<7:0>(v10636)
  t980 = (0x2 * extract<7:0>(v10636))
  t981 = (0x3 * extract<7:0>(v10636))
  t982 = (0x4 * extract<7:0>(v10636))
  t983 = (0x5 * extract<7:0>(v10636))
  t984 = (0x6 * extract<7:0>(v10636))
  t985 = (0x7 * extract<7:0>(v10636))
  t986 = (0x8 * extract<7:0>(v10636))
  t987 = (0x9 * extract<7:0>(v10636))
  t988 = (0xa * extract<7:0>(v10636))
  t989 = (0xb * extract<7:0>(v10636))
  t990 = (0xc * extract<7:0>(v10636))
  t991 = (0xd * extract<7:0>(v10636))
  t992 = (0xe * extract<7:0>(v10636))
  t993 = (0xf * extract<7:0>(v10636))
  t994 = (0x10 * extract<7:0>(v10636))
  t995 = (0x11 * extract<7:0>(v10636))
  t996 = (0x12 * extract<7:0>(v10636))
  t997 = (0x13 * extract<7:0>(v10636))
  t998 = (0x14 * extract<7:0>(v10636))
  t999 = (0x15 * extract<7:0>(v10636))
  t1000 = (0x16 * extract<7:0>(v10636))
  t1001 = (0x17 * extract<7:0>(v10636))
  t1002 = (0x18 * extract<7:0>(v10636))
  t1003 = (0x19 * extract<7:0>(v10636))
  t1004 = (0x1a * extract<7:0>(v10636))
  t1005 = (0x1b * extract<7:0>(v10636))
  t1006 = (0x1c * extract<7:0>(v10636))
  t1007 = (0x1d * extract<7:0>(v10636))
  t1008 = (0x1e * extract<7:0>(v10636))
  t1009 = (0x1f * extract<7:0>(v10636))
  t1010 = (0x20 * extract<7:0>(v10636))
  t1011 = (0x21 * extract<7:0>(v10636))
  t1012 = (0x22 * extract<7:0>(v10636))
  t1013 = (0x23 * extract<7:0>(v10636))
  t1014 = (0x24 * extract<7:0>(v10636))
  t1015 = (0x25 * extract<7:0>(v10636))
  t1016 = (0x26 * extract<7:0>(v10636))
  t1017 = (0x27 * extract<7:0>(v10636))
  t1018 = (0x28 * extract<7:0>(v10636))
  t1019 = (0x29 * extract<7:0>(v10636))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141272385: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14268c81e: mov rbp, rsp
    rbp = v2783;

    // 0x14268c828: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14268c833: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14268c83f: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14268c84b: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x14268c853: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2744;

    // 0x14268c88e: mov rcx, rdx
    rcx = v2888;

    // 0x14268c898: mov r8, r10
    r8 = v2892;

    // 0x14268c89e: mov rdx, r8
    rdx = v2896;

    // 0x14268c8bd: imul rsi, rcx
    rsi = v2916;

    // 0x14268c8c7: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x14268c8cc: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x14268c8db: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x14268c8ea: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14268c8f9: mov r14, qword ptr [r12 + 0xf8]
    r14 = v2053;

    // 0x14268c908: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x14268c917: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x14268c926: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x14268c935: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x14268c944: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x14268c953: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2729;

    // 0x14268c97d: mov rsi, r8
    rsi = v2896;

    // 0x14268c990: imul rdi, rcx
    rdi = v3123;

    // 0x14268c9b5: mov rdx, r8
    rdx = v2896;

    // 0x14268c9c8: imul rsi, rcx
    rsi = v3185;

    // 0x14268c9ed: mov rdx, r8
    rdx = v2896;

    // 0x14268ca00: imul rsi, rcx
    rsi = v3247;

    // 0x14268ca25: mov rdx, r8
    rdx = v2896;

    // 0x14268ca38: imul rsi, rcx
    rsi = v3309;

    // 0x14268ca5d: mov rdx, r8
    rdx = v2896;

    // 0x14268ca70: imul rsi, rcx
    rsi = v3371;

    // 0x14268ca95: mov rdx, r8
    rdx = v2896;

    // 0x14268caa8: imul rsi, rcx
    rsi = v3433;

    // 0x14268cabc: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3024;

    // 0x14268cad4: mov rdx, r8
    rdx = v2896;

    // 0x14268cae7: imul rsi, rcx
    rsi = v3497;

    // 0x14268cafb: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3037;

    // 0x14268cb13: mov rdx, r8
    rdx = v2896;

    // 0x14268cb16: mov rbx, r8
    rbx = v2896;

    // 0x14268cb5b: imul rsi, rcx
    rsi = v3574;

    // 0x14268cb77: mov rsi, r10
    rsi = v2892;

    // 0x14268cb8a: imul rdi, rcx
    rdi = v3674;

    // 0x14268cba5: mov r9, qword ptr [rbp - 0xc8]
    r9 = v2818;

    // 0x14268cbac: mov edx, r9d
    rdx = t1;

    // 0x14268cbaf: and edx, r8d
    rdx = t2;

    // 0x14268cbb2: lea eax, [r9 + 0x520]
    rax = t3;

    // 0x14268cbb9: and eax, r8d
    rax = t4;

    // 0x14268cbbc: mov rdi, r9
    rdi = v3709;

    // 0x14268cbbf: shr rdi, 0x1a
    rdi = t5;

    // 0x14268cbca: mov esi, edi
    rsi = t6;

    // 0x14268cbcc: and esi, r8d
    rsi = t7;

    // 0x14268cbd1: mov edx, edi
    rdx = t8;

    // 0x14268cbd3: adc edx, 0
    rdx = t9;

    // 0x14268cbd6: mov edi, edx
    rdi = t9;

    // 0x14268cbd8: shl rdx, 0x1a
    rdx = t10;

    // 0x14268cbdc: or rax, rdx
    rax = t11;

    // 0x14268cbdf: and edi, r8d
    rdi = t12;

    // 0x14268cbe2: mov rdx, r9
    rdx = v3709;

    // 0x14268cbe5: shr rdx, 0x34
    rdx = t13;

    // 0x14268cbf2: adc dx, 0
    rdx = t14;

    // 0x14268cbf6: movzx edx, dx
    rdx = t15;

    // 0x14268cbf9: shl rdx, 0x34
    rdx = t16;

    // 0x14268cc07: and rax, rsi
    rax = t17;

    // 0x14268cc0a: or rax, rdx
    rax = t18;

    // 0x14268cc0d: sub r10, rax
    r10 = t19;

    // 0x14268cc10: imul r10, rcx
    r10 = v3871;

    // 0x14268cc14: mov r11, rcx
    r11 = v2890;

    // 0x14268cc29: mov rdx, rcx
    rdx = v3896;

    // 0x14268cc2c: mov rdi, rcx
    rdi = v3896;

    // 0x14268cc36: mov rcx, rdx
    rcx = v3911;

    // 0x14268cc3d: mov rsi, rdx
    rsi = v3911;

    // 0x14268cc4e: mov r9, rsi
    r9 = v3947;

    // 0x14268cc5b: mov rsi, rdi
    rsi = v3902;

    // 0x14268cc65: mov rcx, rsi
    rcx = v3964;

    // 0x14268cc6c: mov rax, rsi
    rax = v3964;

    // 0x14268cc8a: mov rsi, rdi
    rsi = v3902;

    // 0x14268cc8d: mov r8, rdi
    r8 = v3902;

    // 0x14268cc9b: mov rcx, rsi
    rcx = v4035;

    // 0x14268cca2: mov rdi, rsi
    rdi = v4035;

    // 0x14268cce2: mov rsi, rdx
    rsi = v4124;

    // 0x14268ccfb: mov rdi, r8
    rdi = v4015;

    // 0x14268cd05: mov rcx, rdi
    rcx = v4172;

    // 0x14268cd0c: mov r8, rdi
    r8 = v4172;

    // 0x14268cd48: sub rbx, r10
    rbx = v3551;

    // 0x14268cd4e: imul rbx, r11
    rbx = v4267;

    // 0x14268cd52: add r10, r13
    r10 = v2844;

    // 0x14268cd55: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3063;

    // 0x14268cd5c: mov edx, r9d
    rdx = t20;

    // 0x14268cd64: and edx, esi
    rdx = t21;

    // 0x14268cd6b: mov ecx, r9d
    rcx = t22;

    // 0x14268cd6e: and ecx, eax
    rcx = t23;

    // 0x14268cd70: add ecx, ecx
    rcx = t24;

    // 0x14268cd72: add eax, r9d
    rax = t25;

    // 0x14268cd75: and eax, esi
    rax = t26;

    // 0x14268cd77: neg ecx
    rcx = t27;

    // 0x14268cd80: lea r12d, [r9 + rcx]
    r12 = t28;

    // 0x14268cd84: add r12d, 0x622f06
    r12 = t29;

    // 0x14268cd8b: and r12d, esi
    r12 = t30;

    // 0x14268cd8e: mov rcx, r9
    rcx = v4287;

    // 0x14268cd91: shr rcx, 0x1a
    rcx = t31;

    // 0x14268cd95: mov edi, ecx
    rdi = t32;

    // 0x14268cd97: and edi, esi
    rdi = t33;

    // 0x14268cd99: mov rsi, r9
    rsi = v4287;

    // 0x14268cd9c: shr rsi, 0x19
    rsi = t34;

    // 0x14268cda4: mov r14d, esi
    r14 = t35;

    // 0x14268cda7: and r14d, 0x1b9d050
    r14 = t36;

    // 0x14268cdb4: seta r8b
    r8 = t37;

    // 0x14268cdba: mov r11d, ecx
    r11 = t38;

    // 0x14268cdbd: mov rsi, rcx
    rsi = v4383;

    // 0x14268cdc4: adc r11d, 0x2dce828
    r11 = t39;

    // 0x14268cdcb: mov eax, r11d
    rax = t39;

    // 0x14268cdce: sub eax, r14d
    rax = t40;

    // 0x14268cdd1: sub eax, r8d
    rax = t41;

    // 0x14268cdd4: mov r15d, eax
    r15 = t41;

    // 0x14268cdd7: shl rax, 0x1a
    rax = t42;

    // 0x14268cddb: or r12, rax
    r12 = t43;

    // 0x14268cde3: and r15d, edx
    r15 = t44;

    // 0x14268cde6: mov rax, r9
    rax = v4287;

    // 0x14268cde9: shr rax, 0x34
    rax = t45;

    // 0x14268cded: mov rcx, rax
    rcx = v4530;

    // 0x14268cdf4: mov rax, r9
    rax = v4287;

    // 0x14268cdf7: shr rax, 0x33
    rax = t46;

    // 0x14268cdff: and eax, 0x46d
    rax = t47;

    // 0x14268ce04: and r11d, edx
    r11 = t48;

    // 0x14268ce0d: seta r13b
    r13 = t49;

    // 0x14268ce11: or r14d, r8d
    r14 = t50;

    // 0x14268ce14: neg r14d
    r14 = t51;

    // 0x14268ce21: sete r15b
    r15 = t52;

    // 0x14268ce25: and r15d, r8d
    r15 = t53;

    // 0x14268ce28: or r15d, r13d
    r15 = t54;

    // 0x14268ce2b: add r15d, eax
    r15 = t55;

    // 0x14268ce31: mov eax, ecx
    rax = t56;

    // 0x14268ce33: adc ax, 0
    rax = t57;

    // 0x14268ce37: sub eax, r15d
    rax = t58;

    // 0x14268ce3a: add eax, 0xa36
    rax = t59;

    // 0x14268ce3f: shl rax, 0x34
    rax = t60;

    // 0x14268ce4d: and r12, rcx
    r12 = t61;

    // 0x14268ce50: or r12, rax
    r12 = t62;

    // 0x14268ce58: mov rcx, qword ptr [rbp - 8]
    rcx = v4124;

    // 0x14268ce65: mov r11, qword ptr [rbp - 0x48]
    r11 = v2896;

    // 0x14268ce69: sub r11, r8
    r11 = v4731;

    // 0x14268ce6f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2890;

    // 0x14268ce73: imul r11, rdx
    r11 = v4741;

    // 0x14268ce77: add r8, qword ptr [rbp - 0x40]
    r8 = v2844;

    // 0x14268ce81: mov edi, r9d
    rdi = t63;

    // 0x14268ce84: and edi, r15d
    rdi = t64;

    // 0x14268ce87: add edi, edi
    rdi = t65;

    // 0x14268ce89: lea eax, [r9 + r15]
    rax = t66;

    // 0x14268ce92: and eax, ecx
    rax = t67;

    // 0x14268ce94: neg edi
    rdi = t68;

    // 0x14268ce96: lea r14d, [r9 + rdi]
    r14 = t69;

    // 0x14268ce9a: add r14d, 0xfab101
    r14 = t70;

    // 0x14268cea1: and r14d, ecx
    r14 = t71;

    // 0x14268cea4: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4403;

    // 0x14268cea8: mov edi, ecx
    rdi = t72;

    // 0x14268ceaa: and edi, 0x136ad2
    rdi = t73;

    // 0x14268ceb6: setb r13b
    r13 = t74;

    // 0x14268cec0: seta r15b
    r15 = t75;

    // 0x14268cecc: lea r10d, [r13 + rsi]
    r10 = t76;

    // 0x14268ced6: lea r12d, [r10 + rax]
    r12 = t77;

    // 0x14268ceda: mov ebx, r12d
    rbx = t77;

    // 0x14268cedd: sub r12d, edi
    r12 = t78;

    // 0x14268cee0: sub r12d, r15d
    r12 = t79;

    // 0x14268cee3: mov ecx, r12d
    rcx = t79;

    // 0x14268cee6: shl r12, 0x1a
    r12 = t80;

    // 0x14268ceea: or r14, r12
    r14 = t81;

    // 0x14268cef2: and ebx, eax
    rbx = t82;

    // 0x14268cef4: and ecx, eax
    rcx = t83;

    // 0x14268cef6: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4552;

    // 0x14268cefa: mov r12d, esi
    r12 = t84;

    // 0x14268cefd: and r12d, 0x8f3
    r12 = t85;

    // 0x14268cf0d: sete al
    rax = t86;

    // 0x14268cf10: and eax, r13d
    rax = t87;

    // 0x14268cf1f: setb r10b
    r10 = t88;

    // 0x14268cf23: or r10d, eax
    r10 = t89;

    // 0x14268cf2a: seta al
    rax = t90;

    // 0x14268cf2f: or edi, r15d
    rdi = t91;

    // 0x14268cf32: sete cl
    rcx = t92;

    // 0x14268cf35: and ecx, r15d
    rcx = t93;

    // 0x14268cf38: or ecx, eax
    rcx = t94;

    // 0x14268cf3a: add ecx, r12d
    rcx = t95;

    // 0x14268cf3d: add r10d, dword ptr [rbp - 0x18]
    r10 = t96;

    // 0x14268cf41: sub r10d, ecx
    r10 = t97;

    // 0x14268cf44: add r10d, 0xc79
    r10 = t98;

    // 0x14268cf4b: shl r10, 0x34
    r10 = t99;

    // 0x14268cf59: and r14, rax
    r14 = t100;

    // 0x14268cf5c: or r14, r10
    r14 = t101;

    // 0x14268cf64: mov rcx, qword ptr [rbp - 8]
    rcx = v4124;

    // 0x14268cf71: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2896;

    // 0x14268cf75: sub rbx, r10
    rbx = v5130;

    // 0x14268cf7b: imul rbx, rdx
    rbx = v5140;

    // 0x14268cf7f: add r10, qword ptr [rbp - 0x40]
    r10 = v2844;

    // 0x14268cf88: mov ecx, r9d
    rcx = t102;

    // 0x14268cf8b: and ecx, eax
    rcx = t103;

    // 0x14268cf8d: add ecx, ecx
    rcx = t104;

    // 0x14268cf8f: lea edx, [r9 + rax]
    rdx = t105;

    // 0x14268cf98: and edx, edi
    rdx = t106;

    // 0x14268cf9a: neg ecx
    rcx = t107;

    // 0x14268cf9c: lea r12d, [r9 + rcx]
    r12 = t108;

    // 0x14268cfa0: add r12d, 0x188cf30
    r12 = t109;

    // 0x14268cfa7: and r12d, edi
    r12 = t110;

    // 0x14268cfaa: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4403;

    // 0x14268cfae: mov edi, ecx
    rdi = t111;

    // 0x14268cfb0: and edi, 0x2c155e0
    rdi = t112;

    // 0x14268cfbb: setb r13b
    r13 = t113;

    // 0x14268cfc5: seta r15b
    r15 = t114;

    // 0x14268cfd1: mov rax, qword ptr [rbp - 0x20]
    rax = v4383;

    // 0x14268cfd5: lea ecx, [r13 + rax]
    rcx = t115;

    // 0x14268cfe0: lea edx, [rcx + r9]
    rdx = t116;

    // 0x14268cfe4: mov r14d, edx
    r14 = t116;

    // 0x14268cfe7: sub edx, edi
    rdx = t117;

    // 0x14268cfe9: sub edx, r15d
    rdx = t118;

    // 0x14268cfec: mov eax, edx
    rax = t118;

    // 0x14268cfee: shl rdx, 0x1a
    rdx = t119;

    // 0x14268cff2: or r12, rdx
    r12 = t120;

    // 0x14268cffa: and r14d, edx
    r14 = t121;

    // 0x14268cffd: and eax, edx
    rax = t122;

    // 0x14268cfff: mov r11d, esi
    r11 = t123;

    // 0x14268d002: and r11d, 0x3ed
    r11 = t124;

    // 0x14268d011: sete dl
    rdx = t125;

    // 0x14268d014: and edx, r13d
    rdx = t126;

    // 0x14268d01d: setb r8b
    r8 = t127;

    // 0x14268d021: or r8d, edx
    r8 = t128;

    // 0x14268d029: seta cl
    rcx = t129;

    // 0x14268d02c: or edi, r15d
    rdi = t130;

    // 0x14268d02f: neg edi
    rdi = t131;

    // 0x14268d039: sete al
    rax = t132;

    // 0x14268d03c: and eax, r15d
    rax = t133;

    // 0x14268d03f: or eax, ecx
    rax = t134;

    // 0x14268d041: add eax, r11d
    rax = t135;

    // 0x14268d044: mov r13, qword ptr [rbp - 0x18]
    r13 = v4530;

    // 0x14268d048: add r8d, r13d
    r8 = t136;

    // 0x14268d04b: sub r8d, eax
    r8 = t137;

    // 0x14268d04e: add r8d, 0x9f6
    r8 = t138;

    // 0x14268d055: shl r8, 0x34
    r8 = t139;

    // 0x14268d063: and r12, r14
    r12 = t140;

    // 0x14268d066: or r12, r8
    r12 = t141;

    // 0x14268d073: mov r8, qword ptr [rbp - 0x38]
    r8 = v2846;

    // 0x14268d08c: mov rdi, rdx
    rdi = v5561;

    // 0x14268d0a1: mov rsi, rdx
    rsi = v5582;

    // 0x14268d0c0: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2896;

    // 0x14268d0c4: mov rcx, rbx
    rcx = v5620;

    // 0x14268d0da: mov r10, rdi
    r10 = v5563;

    // 0x14268d0e4: imul rdx, rax
    rdx = v5634;

    // 0x14268d0e8: mov r9, qword ptr [rbp - 0x40]
    r9 = v2844;

    // 0x14268d0ff: mov rcx, rbx
    rcx = v5620;

    // 0x14268d112: imul rdx, rax
    rdx = v5707;

    // 0x14268d125: mov rcx, qword ptr [rbp - 8]
    rcx = v4124;

    // 0x14268d13e: sub rax, rcx
    rax = v5764;

    // 0x14268d14e: imul rdx, qword ptr [rbp - 0x28]
    rdx = v5781;

    // 0x14268d153: add rdx, rcx
    rdx = v5789;

    // 0x14268d177: mov rax, rbx
    rax = v5620;

    // 0x14268d17d: sub rax, rcx
    rax = v5834;

    // 0x14268d183: mov rdi, rax
    rdi = v5850;

    // 0x14268d189: add rdx, rcx
    rdx = v5860;

    // 0x14268d1b9: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3063;

    // 0x14268d1c0: mov edx, edi
    rdx = t142;

    // 0x14268d1c2: and edx, ecx
    rdx = t143;

    // 0x14268d1c4: add edx, edx
    rdx = t144;

    // 0x14268d1c6: lea r8d, [rdi + rcx]
    r8 = t145;

    // 0x14268d1cf: and r8d, esi
    r8 = t146;

    // 0x14268d1d2: neg edx
    rdx = t147;

    // 0x14268d1d4: lea r12d, [rdi + rdx]
    r12 = t148;

    // 0x14268d1d8: add r12d, 0xf2fd89
    r12 = t149;

    // 0x14268d1df: and r12d, esi
    r12 = t150;

    // 0x14268d1e2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4403;

    // 0x14268d1e6: and esi, 0x311318a
    rsi = t151;

    // 0x14268d1f1: setb bl
    rbx = t152;

    // 0x14268d1f9: seta dil
    rdi = t153;

    // 0x14268d1fd: mov r8, qword ptr [rbp - 0x20]
    r8 = v4383;

    // 0x14268d201: add r8d, ebx
    r8 = t154;

    // 0x14268d209: lea edx, [r8 + rcx]
    rdx = t155;

    // 0x14268d20d: mov r10d, edx
    r10 = t155;

    // 0x14268d210: sub edx, esi
    rdx = t156;

    // 0x14268d212: sub edx, edi
    rdx = t157;

    // 0x14268d214: mov r9d, edx
    r9 = t157;

    // 0x14268d217: shl rdx, 0x1a
    rdx = t158;

    // 0x14268d21b: or r12, rdx
    r12 = t159;

    // 0x14268d223: and r10d, edx
    r10 = t160;

    // 0x14268d226: and r9d, edx
    r9 = t161;

    // 0x14268d229: mov r15, qword ptr [rbp - 0x50]
    r15 = v4552;

    // 0x14268d22d: and r15d, 0x847
    r15 = t162;

    // 0x14268d23d: sete dl
    rdx = t163;

    // 0x14268d240: and edx, ebx
    rdx = t164;

    // 0x14268d248: setb r8b
    r8 = t165;

    // 0x14268d24c: or r8d, edx
    r8 = t166;

    // 0x14268d254: seta cl
    rcx = t167;

    // 0x14268d265: mov rax, rsi
    rax = v6012;

    // 0x14268d268: or eax, edi
    rax = t168;

    // 0x14268d26a: neg eax
    rax = t169;

    // 0x14268d26c: mov rdx, rax
    rdx = v6216;

    // 0x14268d277: sete al
    rax = t170;

    // 0x14268d27a: and eax, edi
    rax = t171;

    // 0x14268d27c: or eax, ecx
    rax = t172;

    // 0x14268d27e: add eax, r15d
    rax = t173;

    // 0x14268d281: add r8d, r13d
    r8 = t174;

    // 0x14268d284: sub r8d, eax
    r8 = t175;

    // 0x14268d287: add r8d, 0xc23
    r8 = t176;

    // 0x14268d28e: shl r8, 0x34
    r8 = t177;

    // 0x14268d292: and r12, r14
    r12 = t178;

    // 0x14268d295: or r12, r8
    r12 = t179;

    // 0x14268d2a1: mov r13, qword ptr [rbp - 0xb8]
    r13 = v2985;

    // 0x14268d2a8: mov rdi, r13
    rdi = v6328;

    // 0x14268d2bc: mov r14, r11
    r14 = v6353;

    // 0x14268d2ca: add r14, r15
    r14 = v6366;

    // 0x14268d2d4: mov rdx, rsi
    rdx = v6378;

    // 0x14268d2db: add rdx, r14
    rdx = v6370;

    // 0x14268d317: mov r10, r9
    r10 = v6419;

    // 0x14268d33a: mov r8, rax
    r8 = v6472;

    // 0x14268d368: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2985;

    // 0x14268d391: mov r8, r9
    r8 = v6419;

    // 0x14268d39a: mov rax, qword ptr [rbp - 0x18]
    rax = v6401;

    // 0x14268d3af: mov r13, qword ptr [rbp - 0x80]
    r13 = v5727;

    // 0x14268d436: mov rdx, rcx
    rdx = v6907;

    // 0x14268d447: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2846;

    // 0x14268d45f: mov rax, rdx
    rax = v6914;

    // 0x14268d462: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6308;

    // 0x14268d466: sub rax, rdx
    rax = t180;

    // 0x14268d469: mov r15, qword ptr [rbp - 0x28]
    r15 = v2890;

    // 0x14268d46d: imul rax, r15
    rax = v6963;

    // 0x14268d471: sub rcx, rdx
    rcx = t181;

    // 0x14268d474: add rdx, rax
    rdx = t182;

    // 0x14268d477: sub rcx, rax
    rcx = t183;

    // 0x14268d47f: mov r8, rcx
    r8 = v7001;

    // 0x14268d48c: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3902;

    // 0x14268d497: mov rcx, rsi
    rcx = v7018;

    // 0x14268d49e: mov rdi, rsi
    rdi = v7018;

    // 0x14268d4a8: add r8, rdx
    r8 = v6985;

    // 0x14268d4bd: mov r11, rdi
    r11 = v7077;

    // 0x14268d4ce: mov r10, qword ptr [rbp - 0x88]
    r10 = v2959;

    // 0x14268d4d5: mov rdi, r10
    rdi = v7099;

    // 0x14268d4d8: xor rdi, rsi
    rdi = t184;

    // 0x14268d4db: imul rdi, rsi
    rdi = t185;

    // 0x14268d4df: mov rcx, rdi
    rcx = v7110;

    // 0x14268d4e2: shr rcx, 0x3c
    rcx = t186;

    // 0x14268d4e6: mov rax, rdi
    rax = v7110;

    // 0x14268d4e9: shr rax, 0x20
    rax = t187;

    // 0x14268d4ed: shr rax, cl
    rax = t188;

    // 0x14268d4fa: mov r9, r10
    r9 = v7099;

    // 0x14268d4fd: xor r9, r8
    r9 = t189;

    // 0x14268d500: imul r9, r8
    r9 = t190;

    // 0x14268d504: mov rcx, r9
    rcx = v7150;

    // 0x14268d507: shr rcx, 0x3c
    rcx = t191;

    // 0x14268d50b: mov rdx, r9
    rdx = v7150;

    // 0x14268d50e: shr rdx, 0x20
    rdx = t192;

    // 0x14268d512: shr rdx, cl
    rdx = t193;

    // 0x14268d515: xor rax, rdi
    rax = t194;

    // 0x14268d518: imul rax, rsi
    rax = t195;

    // 0x14268d51c: xor rdx, r9
    rdx = t196;

    // 0x14268d51f: imul rdx, r8
    rdx = t197;

    // 0x14268d523: xor rax, rdx
    rax = t198;

    // 0x14268d530: xor rcx, rax
    rcx = t199;

    // 0x14268d533: mov r12, rcx
    r12 = v7210;

    // 0x14268d547: mov rsi, r10
    rsi = v7099;

    // 0x14268d54a: xor rsi, rax
    rsi = t200;

    // 0x14268d54d: imul rsi, rax
    rsi = t201;

    // 0x14268d551: mov rcx, rsi
    rcx = v7241;

    // 0x14268d554: shr rcx, 0x3c
    rcx = t202;

    // 0x14268d558: mov rdi, rsi
    rdi = v7241;

    // 0x14268d55b: shr rdi, 0x20
    rdi = t203;

    // 0x14268d55f: shr rdi, cl
    rdi = t204;

    // 0x14268d562: xor rdi, rsi
    rdi = t205;

    // 0x14268d565: imul rdi, rax
    rdi = t206;

    // 0x14268d569: xor rdi, rdx
    rdi = t207;

    // 0x14268d576: xor rax, rdi
    rax = t208;

    // 0x14268d579: mov rdi, rax
    rdi = v7290;

    // 0x14268d58a: mov rsi, r10
    rsi = v7099;

    // 0x14268d58d: xor rsi, rax
    rsi = t209;

    // 0x14268d590: imul rsi, rax
    rsi = t210;

    // 0x14268d594: mov rcx, rsi
    rcx = v7321;

    // 0x14268d597: shr rcx, 0x3c
    rcx = t211;

    // 0x14268d59b: mov r8, rsi
    r8 = v7321;

    // 0x14268d59e: shr r8, 0x20
    r8 = t212;

    // 0x14268d5a2: shr r8, cl
    r8 = t213;

    // 0x14268d5a5: xor r8, rsi
    r8 = t214;

    // 0x14268d5a8: imul r8, rax
    r8 = t215;

    // 0x14268d5ac: xor r8, rdx
    r8 = t216;

    // 0x14268d5b9: xor rax, r8
    rax = t217;

    // 0x14268d5bc: mov r13, rax
    r13 = v7370;

    // 0x14268d5eb: sub r9, rax
    r9 = v7424;

    // 0x14268d5f5: imul r9, rcx
    r9 = v7434;

    // 0x14268d5f9: mov rcx, rdi
    rcx = v7297;

    // 0x14268d5fc: or rcx, r12
    rcx = t218;

    // 0x14268d5ff: or rcx, r13
    rcx = t219;

    // 0x14268d607: sete cl
    rcx = t220;

    // 0x14268d60a: and ecx, r15d
    rcx = t221;

    // 0x14268d60d: mov rdi, rcx
    rdi = v7467;

    // 0x14268d61e: mov r8, r10
    r8 = v7099;

    // 0x14268d621: xor r8, rsi
    r8 = t222;

    // 0x14268d624: imul r8, rsi
    r8 = t223;

    // 0x14268d628: mov rcx, r8
    rcx = v7498;

    // 0x14268d62b: shr rcx, 0x3c
    rcx = t224;

    // 0x14268d62f: mov r10, r8
    r10 = v7498;

    // 0x14268d632: shr r10, 0x20
    r10 = t225;

    // 0x14268d636: shr r10, cl
    r10 = t226;

    // 0x14268d639: xor r10, r8
    r10 = t227;

    // 0x14268d63c: imul r10, rsi
    r10 = t228;

    // 0x14268d640: xor r10, rdx
    r10 = t229;

    // 0x14268d64a: add r9, rax
    r9 = v7442;

    // 0x14268d64d: mov rcx, r10
    rcx = v7538;

    // 0x14268d650: sub rcx, r9
    rcx = t230;

    // 0x14268d65d: add rax, rcx
    rax = t231;

    // 0x14268d66a: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3050;

    // 0x14268d671: mov r10, r11
    r10 = v7586;

    // 0x14268d674: xor r10, rdx
    r10 = t232;

    // 0x14268d677: imul r10, rdx
    r10 = t233;

    // 0x14268d67b: mov rcx, r10
    rcx = v7597;

    // 0x14268d67e: shr rcx, 0x3c
    rcx = t234;

    // 0x14268d682: mov r8, r10
    r8 = v7597;

    // 0x14268d685: shr r8, 0x20
    r8 = t235;

    // 0x14268d689: shr r8, cl
    r8 = t236;

    // 0x14268d68c: imul rax, rdi
    rax = t237;

    // 0x14268d690: add rax, r9
    rax = t238;

    // 0x14268d693: xor r8, r10
    r8 = t239;

    // 0x14268d696: imul r8, rdx
    r8 = t240;

    // 0x14268d6a4: mov r10, r11
    r10 = v7586;

    // 0x14268d6a7: xor r10, r9
    r10 = t241;

    // 0x14268d6aa: imul r10, r9
    r10 = t242;

    // 0x14268d6ae: mov rcx, r10
    rcx = v7660;

    // 0x14268d6b1: shr rcx, 0x3c
    rcx = t243;

    // 0x14268d6b5: mov rdx, r10
    rdx = v7660;

    // 0x14268d6b8: shr rdx, 0x20
    rdx = t244;

    // 0x14268d6bc: shr rdx, cl
    rdx = t245;

    // 0x14268d6bf: xor rdx, r10
    rdx = t246;

    // 0x14268d6c2: imul rdx, r9
    rdx = t247;

    // 0x14268d6c6: xor rdx, r8
    rdx = t248;

    // 0x14268d6d3: mov r10, r11
    r10 = v7586;

    // 0x14268d6d6: mov r14, r11
    r14 = v7586;

    // 0x14268d6d9: xor r10, r9
    r10 = t249;

    // 0x14268d6dc: imul r10, r9
    r10 = t250;

    // 0x14268d6e0: mov rcx, r10
    rcx = v7720;

    // 0x14268d6e3: shr rcx, 0x3c
    rcx = t251;

    // 0x14268d6e7: mov r11, r10
    r11 = v7720;

    // 0x14268d6ea: shr r11, 0x20
    r11 = t252;

    // 0x14268d6ee: shr r11, cl
    r11 = t253;

    // 0x14268d6fb: xor rcx, rdx
    rcx = t254;

    // 0x14268d6fe: xor r11, r10
    r11 = t255;

    // 0x14268d701: imul r11, r9
    r11 = t256;

    // 0x14268d705: xor r11, r8
    r11 = t257;

    // 0x14268d712: xor r9, r11
    r9 = t258;

    // 0x14268d717: mov r15, qword ptr [rbp - 0x58]
    r15 = v5582;

    // 0x14268d71e: mov r11, rax
    r11 = v7630;

    // 0x14268d721: neg r11
    r11 = t259;

    // 0x14268d72c: mov rdx, r11
    rdx = v7798;

    // 0x14268d733: or r9, rcx
    r9 = t260;

    // 0x14268d736: sete bl
    rbx = t261;

    // 0x14268d73c: mov r9, r14
    r9 = v7711;

    // 0x14268d73f: xor r9, rsi
    r9 = t262;

    // 0x14268d742: imul r9, rsi
    r9 = t263;

    // 0x14268d746: mov rcx, r9
    rcx = v7850;

    // 0x14268d749: shr rcx, 0x3c
    rcx = t264;

    // 0x14268d74d: mov r10, r9
    r10 = v7850;

    // 0x14268d750: shr r10, 0x20
    r10 = t265;

    // 0x14268d754: shr r10, cl
    r10 = t266;

    // 0x14268d757: xor r10, r9
    r10 = t267;

    // 0x14268d75a: imul r10, rsi
    r10 = t268;

    // 0x14268d75e: xor r10, r8
    r10 = t269;

    // 0x14268d773: sete sil
    rsi = t270;

    // 0x14268d77c: mov rdi, rsi
    rdi = v7913;

    // 0x14268d78d: mov r9, r14
    r9 = v7711;

    // 0x14268d790: xor r9, rsi
    r9 = t271;

    // 0x14268d793: imul r9, rsi
    r9 = t272;

    // 0x14268d797: mov rcx, r9
    rcx = v7944;

    // 0x14268d79a: shr rcx, 0x3c
    rcx = t273;

    // 0x14268d79e: mov rbx, r9
    rbx = v7944;

    // 0x14268d7a1: shr rbx, 0x20
    rbx = t274;

    // 0x14268d7a5: shr rbx, cl
    rbx = t275;

    // 0x14268d7a8: xor rbx, r9
    rbx = t276;

    // 0x14268d7ab: imul rbx, rsi
    rbx = t277;

    // 0x14268d7af: xor rbx, r8
    rbx = t278;

    // 0x14268d7b6: mov rcx, rbx
    rcx = v7984;

    // 0x14268d7b9: sub rcx, rax
    rcx = t279;

    // 0x14268d7bc: sub rcx, rdx
    rcx = v8004;

    // 0x14268d7c9: add r8, rcx
    r8 = t280;

    // 0x14268d7d4: sub r11, r13
    r11 = v7798;

    // 0x14268d7e1: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2831;

    // 0x14268d7e8: mov r14, rdi
    r14 = v8046;

    // 0x14268d7eb: xor r14, rbx
    r14 = t281;

    // 0x14268d7ee: imul r14, rbx
    r14 = t282;

    // 0x14268d7f2: mov rcx, r14
    rcx = v8057;

    // 0x14268d7f5: shr rcx, 0x3c
    rcx = t283;

    // 0x14268d7f9: mov r10, r14
    r10 = v8057;

    // 0x14268d7fc: shr r10, 0x20
    r10 = t284;

    // 0x14268d800: shr r10, cl
    r10 = t285;

    // 0x14268d80d: add r9, r11
    r9 = t286;

    // 0x14268d810: xor r10, r14
    r10 = t287;

    // 0x14268d813: imul r10, rbx
    r10 = t288;

    // 0x14268d821: mov rbx, rdi
    rbx = v8046;

    // 0x14268d824: xor rbx, r11
    rbx = t289;

    // 0x14268d827: imul rbx, r11
    rbx = t290;

    // 0x14268d82b: mov rcx, rbx
    rcx = v8118;

    // 0x14268d82e: shr rcx, 0x3c
    rcx = t291;

    // 0x14268d832: mov r14, rbx
    r14 = v8118;

    // 0x14268d835: shr r14, 0x20
    r14 = t292;

    // 0x14268d839: shr r14, cl
    r14 = t293;

    // 0x14268d83c: xor r14, rbx
    r14 = t294;

    // 0x14268d83f: imul r14, r11
    r14 = t295;

    // 0x14268d843: xor r14, r10
    r14 = t296;

    // 0x14268d850: xor r11, r14
    r11 = t297;

    // 0x14268d85d: mov r15, rdi
    r15 = v8046;

    // 0x14268d860: xor r15, r14
    r15 = t298;

    // 0x14268d863: imul r15, r14
    r15 = t299;

    // 0x14268d867: mov rcx, r15
    rcx = v8185;

    // 0x14268d86a: shr rcx, 0x3c
    rcx = t300;

    // 0x14268d86e: mov rbx, r15
    rbx = v8185;

    // 0x14268d871: shr rbx, 0x20
    rbx = t301;

    // 0x14268d875: shr rbx, cl
    rbx = t302;

    // 0x14268d878: xor rbx, r15
    rbx = t303;

    // 0x14268d87b: imul rbx, r14
    rbx = t304;

    // 0x14268d87f: xor rbx, r10
    rbx = t305;

    // 0x14268d88c: mov r15, rdi
    r15 = v8046;

    // 0x14268d88f: xor r15, r14
    r15 = t306;

    // 0x14268d892: imul r15, r14
    r15 = t307;

    // 0x14268d896: mov rcx, r15
    rcx = v8243;

    // 0x14268d899: shr rcx, 0x3c
    rcx = t308;

    // 0x14268d89d: mov r12, r15
    r12 = v8243;

    // 0x14268d8a0: shr r12, 0x20
    r12 = t309;

    // 0x14268d8a4: shr r12, cl
    r12 = t310;

    // 0x14268d8b1: xor rcx, rbx
    rcx = t311;

    // 0x14268d8b4: or rcx, r11
    rcx = t312;

    // 0x14268d8b7: xor r12, r15
    r12 = t313;

    // 0x14268d8ba: imul r12, r14
    r12 = t314;

    // 0x14268d8be: xor r12, r10
    r12 = t315;

    // 0x14268d8cb: xor rbx, r12
    rbx = t316;

    // 0x14268d8ce: mov r12, qword ptr [rbp - 0x38]
    r12 = v2846;

    // 0x14268d8d5: mov r14, qword ptr [rbp - 0x70]
    r14 = v5563;

    // 0x14268d8e6: or rbx, rcx
    rbx = t317;

    // 0x14268d8e9: sete sil
    rsi = t318;

    // 0x14268d8fa: mov r14, rdi
    r14 = v8046;

    // 0x14268d8fd: xor r14, rbx
    r14 = t319;

    // 0x14268d900: imul r14, rbx
    r14 = t320;

    // 0x14268d904: mov rcx, r14
    rcx = v8368;

    // 0x14268d907: shr rcx, 0x3c
    rcx = t321;

    // 0x14268d90b: mov r15, r14
    r15 = v8368;

    // 0x14268d90e: shr r15, 0x20
    r15 = t322;

    // 0x14268d912: shr r15, cl
    r15 = t323;

    // 0x14268d915: xor r15, r14
    r15 = t324;

    // 0x14268d918: imul r15, rbx
    r15 = t325;

    // 0x14268d91c: xor r15, r10
    r15 = t326;

    // 0x14268d91f: sub r15, rax
    r15 = t327;

    // 0x14268d922: sub r15, rdx
    r15 = v8415;

    // 0x14268d925: sub r15, r8
    r15 = v8423;

    // 0x14268d928: sub r15, r9
    r15 = v8431;

    // 0x14268d935: add rcx, r15
    rcx = t328;

    // 0x14268d938: add rax, qword ptr [rbp - 0xf0]
    rax = t329;

    // 0x14268d93f: add rax, r13
    rax = v8457;

    // 0x14268d942: add rax, r9
    rax = v8465;

    // 0x14268d94f: add rdx, rax
    rdx = t330;

    // 0x14268d956: add rdx, rcx
    rdx = v8483;

    // 0x14268d96a: mov r10, r12
    r10 = v8315;

    // 0x14268d96d: mov r8, qword ptr [rbp - 0x40]
    r8 = v2844;

    // 0x14268d971: mov rcx, r8
    rcx = v8525;

    // 0x14268d974: mov r12, qword ptr [rbp - 0xc8]
    r12 = v2818;

    // 0x14268d97b: sub rcx, r12
    rcx = t331;

    // 0x14268d97e: add rcx, rax
    rcx = t332;

    // 0x14268d98b: add rax, rcx
    rax = t333;

    // 0x14268d98e: mov r13, qword ptr [rbp - 0x20]
    r13 = v7406;

    // 0x14268d992: imul rax, r13
    rax = v8549;

    // 0x14268d9a4: sub rcx, r12
    rcx = t334;

    // 0x14268d9a7: sub rcx, rax
    rcx = t335;

    // 0x14268d9b4: add rbx, rcx
    rbx = t336;

    // 0x14268d9b7: mov r15, qword ptr [rbp - 0x18]
    r15 = v7467;

    // 0x14268d9bb: imul rbx, r15
    rbx = t337;

    // 0x14268d9bf: add rbx, rax
    rbx = t338;

    // 0x14268d9c2: or rsi, r11
    rsi = v8328;

    // 0x14268d9c9: mov rax, rsi
    rax = v8609;

    // 0x14268d9cc: or rax, qword ptr [rbp - 0x28]
    rax = v7806;

    // 0x14268d9d0: mov rcx, rax
    rcx = v8629;

    // 0x14268d9d3: mov r11, qword ptr [rbp - 8]
    r11 = v7913;

    // 0x14268d9d7: or rcx, r11
    rcx = v8638;

    // 0x14268d9da: lea rdx, [rbx + r12]
    rdx = t339;

    // 0x14268d9de: neg rbx
    rbx = t340;

    // 0x14268d9e5: add rbx, rdx
    rbx = v8647;

    // 0x14268d9fc: sub rdi, rdx
    rdi = t341;

    // 0x14268da09: add rsi, rdi
    rsi = t342;

    // 0x14268da0c: mov rdi, qword ptr [rbp - 0x100]
    rdi = v7370;

    // 0x14268da13: or rdi, qword ptr [rbp - 0x108]
    rdi = t343;

    // 0x14268da29: or rdi, qword ptr [rbp - 0x68]
    rdi = t344;

    // 0x14268da2d: setne dil
    rdi = t345;

    // 0x14268da31: or dil, r9b
    rdi = t345;

    // 0x14268da34: and dil, bl
    rdi = t346;

    // 0x14268da37: movzx edi, dil
    rdi = t347;

    // 0x14268da3b: or rdi, rcx
    rdi = v8754;

    // 0x14268da52: imul rsi, rdi
    rsi = t348;

    // 0x14268da56: add rcx, rsi
    rcx = v8784;

    // 0x14268da60: lea ecx, [r12 + 0x20]
    rcx = t349;

    // 0x14268da6a: and ecx, edx
    rcx = t350;

    // 0x14268da71: setb dl
    rdx = t351;

    // 0x14268da74: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3735;

    // 0x14268da7b: add edi, edx
    rdi = t352;

    // 0x14268da7d: mov rsi, rdi
    rsi = v8840;

    // 0x14268da80: shl rsi, 0x1a
    rsi = t353;

    // 0x14268da84: or rcx, rsi
    rcx = t354;

    // 0x14268da8f: sete sil
    rsi = t355;

    // 0x14268da93: and esi, edx
    rsi = t356;

    // 0x14268da95: add esi, dword ptr [rbp - 0x98]
    rsi = t357;

    // 0x14268da9b: shl rsi, 0x34
    rsi = t358;

    // 0x14268daa9: and rcx, rdx
    rcx = t359;

    // 0x14268daac: or rcx, rsi
    rcx = t360;

    // 0x14268dab9: imul rdx, rcx
    rdx = t361;

    // 0x14268dac7: imul rsi, rcx
    rsi = t362;

    // 0x14268dacb: add rsi, qword ptr [rbp - 0xa8]
    rsi = t363;

    // 0x14268dad2: or r13, r15
    r13 = t364;

    // 0x14268dad5: mov rcx, r13
    rcx = v8940;

    // 0x14268dad8: or rcx, r11
    rcx = v8947;

    // 0x14268dadb: or rcx, rax
    rcx = v8949;

    // 0x14268dade: or rcx, qword ptr [rbp - 0x30]
    rcx = v8956;

    // 0x14268dae9: imul rsi, rcx
    rsi = t365;

    // 0x14268daed: mov r9, rsi
    r9 = v8981;

    // 0x14268dafa: mov r10, qword ptr [rbp - 0x60]
    r10 = v3902;

    // 0x14268dafe: mov rdi, r10
    rdi = v8989;

    // 0x14268db08: mov rcx, rdi
    rcx = v9000;

    // 0x14268db0f: mov rsi, rdi
    rsi = v9000;

    // 0x14268db19: add r9, rdx
    r9 = t366;

    // 0x14268db34: mov rcx, r10
    rcx = v9057;

    // 0x14268db3b: mov r9, r10
    r9 = v9057;

    // 0x14268db7a: mov r12, r8
    r12 = v8525;

    // 0x14268db8f: mov rax, r8
    rax = v8525;

    // 0x14268dbb2: mov r14, r8
    r14 = v8525;

    // 0x14268dbc1: mov rsi, rdi
    rsi = v9126;

    // 0x14268dbd8: mov r11, qword ptr [rbp - 0x118]
    r11 = v5868;

    // 0x14268dbdf: mov rbx, qword ptr [rbp - 0x48]
    rbx = v5928;

    // 0x14268dbe3: mov r15, qword ptr [rbp - 0x110]
    r15 = v7047;

    // 0x14268dc09: mov r15, r12
    r15 = v9136;

    // 0x14268dc69: mov r10, qword ptr [rbp - 0x30]
    r10 = v4233;

    // 0x14268dc78: sub rdx, rax
    rdx = v9448;

    // 0x14268dc7e: imul r13, rdx
    r13 = t367;

    // 0x14268dc90: sub rsi, r13
    rsi = t368;

    // 0x14268dc93: sub rsi, rax
    rsi = v9478;

    // 0x14268dc96: add rsi, rcx
    rsi = t369;

    // 0x14268dc99: add rax, qword ptr [rbp - 0x68]
    rax = v9138;

    // 0x14268dc9d: sub rdx, r13
    rdx = t370;

    // 0x14268dca0: add rax, r13
    rax = t371;

    // 0x14268dca3: mov rcx, qword ptr [rbp - 8]
    rcx = v7913;

    // 0x14268dca7: or rcx, qword ptr [rbp - 0x28]
    rcx = v7806;

    // 0x14268dcaf: sub rdx, rsi
    rdx = v9510;

    // 0x14268dcb2: add rax, rsi
    rax = v9518;

    // 0x14268dcbf: add r11, rax
    r11 = t372;

    // 0x14268dcc7: add r11, rdx
    r11 = v9557;

    // 0x14268dce7: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2846;

    // 0x14268dd12: mov rdi, rax
    rdi = v9588;

    // 0x14268dd41: mov r12, qword ptr [rbp - 0x120]
    r12 = v2673;

    // 0x14268dd48: mov r14, qword ptr [rbp - 0x70]
    r14 = v8495;

    // 0x14268dd50: mov r8, qword ptr [rbp - 0xf8]
    r8 = v8661;

    // 0x14268dd5c: mov r8, qword ptr [rbp - 0x90]
    r8 = v8788;

    // 0x14268dd68: mov r8, qword ptr [rbp - 0xa0]
    r8 = v9029;

    // 0x14268ddbb: mov r11, qword ptr [rbp - 0xb8]
    r11 = v2985;

    // 0x14268ddc2: sub rax, r11
    rax = v9886;

    // 0x14268ddd3: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6907;

    // 0x14268dddf: sub rdx, r9
    rdx = v9906;

    // 0x14268dde2: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7406;

    // 0x14268dde6: imul rdx, rbx
    rdx = v9914;

    // 0x14268ddea: add rax, rdx
    rax = v9924;

    // 0x14268ddf0: mov r8, rax
    r8 = v9936;

    // 0x14268ddf3: sub r8, r11
    r8 = v9944;

    // 0x14268de01: add rdx, r9
    rdx = v9924;

    // 0x14268de04: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7467;

    // 0x14268de08: imul rsi, rdi
    rsi = t373;

    // 0x14268de0c: sub r8, rsi
    r8 = t374;

    // 0x14268de0f: sub rax, rsi
    rax = t375;

    // 0x14268de12: add rdx, rsi
    rdx = t376;

    // 0x14268de15: mov r9, qword ptr [rbp - 0x28]
    r9 = v7806;

    // 0x14268de1d: sub rax, r8
    rax = v9996;

    // 0x14268de20: add rdx, r8
    rdx = v10004;

    // 0x14268de23: mov rsi, r11
    rsi = v9970;

    // 0x14268de26: add rsi, rax
    rsi = v10018;

    // 0x14268de29: mov r15, qword ptr [rbp - 8]
    r15 = v7913;

    // 0x14268de31: sub rax, rsi
    rax = v10018;

    // 0x14268de34: add rdx, rsi
    rdx = v10026;

    // 0x14268de37: mov r11, qword ptr [rbp - 0x10]
    r11 = v8609;

    // 0x14268de3f: add rdx, rax
    rdx = v10058;

    // 0x14268de54: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2844;

    // 0x14268de74: add rsi, qword ptr [rbp - 0x128]
    rsi = t377;

    // 0x14268de7b: add rsi, rdx
    rsi = t378;

    // 0x14268de8b: mov r8, qword ptr [rbp - 0xa8]
    r8 = v8963;

    // 0x14268de92: imul rsi, r8
    rsi = t379;

    // 0x14268de96: add rdx, rsi
    rdx = t380;

    // 0x14268dea1: mov rax, qword ptr [rbp - 0x130]
    rax = v3011;

    // 0x14268dea8: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3076;

    // 0x14268deaf: sub rdx, rax
    rdx = t381;

    // 0x14268deb6: add rdx, rax
    rdx = v10158;

    // 0x14268decf: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3024;

    // 0x14268ded6: sub rsi, rax
    rsi = t382;

    // 0x14268dee3: add rdx, rsi
    rdx = t383;

    // 0x14268def3: imul rdx, r8
    rdx = t384;

    // 0x14268def7: add rsi, rdx
    rsi = t385;

    // 0x14268df02: mov rax, qword ptr [rbp - 0xd0]
    rax = v3050;

    // 0x14268df09: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2818;

    // 0x14268df10: sub rax, rdx
    rax = t386;

    // 0x14268df13: imul rax, r8
    rax = t387;

    // 0x14268df17: add rax, rdx
    rax = t388;

    // 0x14268df22: mov rax, qword ptr [rbp - 0xe0]
    rax = v3037;

    // 0x14268df29: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3063;

    // 0x14268df30: sub rdx, rax
    rdx = t389;

    // 0x14268df33: imul rdx, qword ptr [rbp - 0xb0]
    rdx = t390;

    // 0x14268df3b: add rdx, rax
    rdx = t391;

    // 0x14268df58: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7538;

    // 0x14268df5f: sub rsi, rax
    rsi = v10339;

    // 0x14268df6c: add rdx, rsi
    rdx = t392;

    // 0x14268df6f: imul rdx, rdi
    rdx = t393;

    // 0x14268df73: add rdx, rax
    rdx = v10359;

    // 0x14268df80: sub rax, rdx
    rax = t394;

    // 0x14268df87: mov rsi, qword ptr [rbp - 0x58]
    rsi = v7984;

    // 0x14268df8b: sub rsi, rdx
    rsi = t395;

    // 0x14268df8e: sub rsi, rax
    rsi = v10387;

    // 0x14268df91: mov r8, rsi
    r8 = v10395;

    // 0x14268df9e: add rsi, r8
    rsi = t396;

    // 0x14268dfa5: add rdx, qword ptr [rbp - 0xf0]
    rdx = t397;

    // 0x14268dfac: add rdx, rax
    rdx = v10419;

    // 0x14268dfb9: add rax, rdx
    rax = t398;

    // 0x14268dfbc: add rax, rsi
    rax = v10437;

    // 0x14268dfd1: mov rsi, rbx
    rsi = v9922;

    // 0x14268dfd4: imul rax, rbx
    rax = v10464;

    // 0x14268dfe2: imul rsi, rdx
    rsi = v10472;

    // 0x14268dff3: imul rdx, rdi
    rdx = t399;

    // 0x14268dff7: sub rsi, rdx
    rsi = t400;

    // 0x14268dffe: sub rsi, rcx
    rsi = v10492;

    // 0x14268e001: mov rdi, rsi
    rdi = v10504;

    // 0x14268e00e: add rsi, rdi
    rsi = t401;

    // 0x14268e01c: add rax, rdx
    rax = t402;

    // 0x14268e01f: add rax, rcx
    rax = v10536;

    // 0x14268e022: add rax, rsi
    rax = v10544;

    // 0x14268e02f: add rcx, rax
    rcx = t403;

    // 0x14268e032: add rcx, r14
    rcx = t404;

    // 0x14268e03c: pop rbp
    rbp = v2057;

    // 0x140499adf: mov rsp, r12
    rsp = v9754;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9769;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9782;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9795;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10072;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v10139;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10174;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10236;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10271;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10306;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140499aef: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t405;
    *(uint8_t*)0x7fff001fee4e = t406;
    *(uint8_t*)0x7fff001fee4d = t407;
    *(uint8_t*)0x7fff001fee4c = t408;
    *(uint8_t*)0x7fff001fee4b = t409;
    *(uint8_t*)0x7fff001fee4a = t410;
    *(uint8_t*)0x7fff001fee49 = t411;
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
    *(uint8_t*)0x7fff001fee77 = t412;
    *(uint8_t*)0x7fff001fee76 = t413;
    *(uint8_t*)0x7fff001fee75 = t414;
    *(uint8_t*)0x7fff001fee74 = t415;
    *(uint8_t*)0x7fff001fee73 = t416;
    *(uint8_t*)0x7fff001fee72 = t417;
    *(uint8_t*)0x7fff001fee71 = t418;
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
    *(uint8_t*)0x7fff001fee97 = t419;
    *(uint8_t*)0x7fff001fee96 = t420;
    *(uint8_t*)0x7fff001fee95 = t421;
    *(uint8_t*)0x7fff001fee94 = t422;
    *(uint8_t*)0x7fff001fee93 = t423;
    *(uint8_t*)0x7fff001fee92 = t424;
    *(uint8_t*)0x7fff001fee91 = t425;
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
    *(uint8_t*)0x7fff001feecf = t426;
    *(uint8_t*)0x7fff001feece = t427;
    *(uint8_t*)0x7fff001feecd = t428;
    *(uint8_t*)0x7fff001feecc = t429;
    *(uint8_t*)0x7fff001feecb = t430;
    *(uint8_t*)0x7fff001feeca = t431;
    *(uint8_t*)0x7fff001feec9 = t432;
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
    *(uint8_t*)0x7fff001fee27 = t433;
    *(uint8_t*)0x7fff001fee26 = t434;
    *(uint8_t*)0x7fff001fee25 = t435;
    *(uint8_t*)0x7fff001fee24 = t436;
    *(uint8_t*)0x7fff001fee23 = t437;
    *(uint8_t*)0x7fff001fee22 = t438;
    *(uint8_t*)0x7fff001fee21 = t439;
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
    *(uint8_t*)0x7fff001fef2f = t440;
    *(uint8_t*)0x7fff001fef2e = t441;
    *(uint8_t*)0x7fff001fef2d = t442;
    *(uint8_t*)0x7fff001fef2c = t443;
    *(uint8_t*)0x7fff001fef2b = t444;
    *(uint8_t*)0x7fff001fef2a = t445;
    *(uint8_t*)0x7fff001fef29 = t446;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t447;
    *(uint8_t*)0x7fff001fef3e = t448;
    *(uint8_t*)0x7fff001fef3d = t449;
    *(uint8_t*)0x7fff001fef3c = t450;
    *(uint8_t*)0x7fff001fef3b = t451;
    *(uint8_t*)0x7fff001fef3a = t452;
    *(uint8_t*)0x7fff001fef39 = t453;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t454;
    *(uint8_t*)0x7fff001fef46 = t455;
    *(uint8_t*)0x7fff001fef45 = t456;
    *(uint8_t*)0x7fff001fef44 = t457;
    *(uint8_t*)0x7fff001fef43 = t458;
    *(uint8_t*)0x7fff001fef42 = t459;
    *(uint8_t*)0x7fff001fef41 = t460;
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
    *(uint8_t*)0x7fff001fef67 = t461;
    *(uint8_t*)0x7fff001fef66 = t462;
    *(uint8_t*)0x7fff001fef65 = t463;
    *(uint8_t*)0x7fff001fef64 = t464;
    *(uint8_t*)0x7fff001fef63 = t465;
    *(uint8_t*)0x7fff001fef62 = t466;
    *(uint8_t*)0x7fff001fef61 = t467;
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
    *(uint8_t*)0x7fff001fef97 = t468;
    *(uint8_t*)0x7fff001fef96 = t469;
    *(uint8_t*)0x7fff001fef95 = t470;
    *(uint8_t*)0x7fff001fef94 = t471;
    *(uint8_t*)0x7fff001fef93 = t472;
    *(uint8_t*)0x7fff001fef92 = t473;
    *(uint8_t*)0x7fff001fef91 = t474;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t475;
    *(uint8_t*)0x7fff001fef9e = t476;
    *(uint8_t*)0x7fff001fef9d = t477;
    *(uint8_t*)0x7fff001fef9c = t478;
    *(uint8_t*)0x7fff001fef9b = t479;
    *(uint8_t*)0x7fff001fef9a = t480;
    *(uint8_t*)0x7fff001fef99 = t481;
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
    *(uint8_t*)0x7fff001fefb7 = t482;
    *(uint8_t*)0x7fff001fefb6 = t483;
    *(uint8_t*)0x7fff001fefb5 = t484;
    *(uint8_t*)0x7fff001fefb4 = t485;
    *(uint8_t*)0x7fff001fefb3 = t486;
    *(uint8_t*)0x7fff001fefb2 = t487;
    *(uint8_t*)0x7fff001fefb1 = t488;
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

    // 0x140399f7d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141272396: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1412723a4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1412723b9: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xc6;
    *(uint8_t*)0x7fff001fefe6 = 0x56;
    *(uint8_t*)0x7fff001fefe5 = 0x81;
    *(uint8_t*)0x7fff001fefe4 = 0xe8;
    *(uint8_t*)0x7fff001fefe3 = 0x7;
    *(uint8_t*)0x7fff001fefe2 = 0xa9;
    *(uint8_t*)0x7fff001fefe1 = 0xba;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14268c81d: push rbp
    *(uint8_t*)0x7fff001fee37 = t461;
    *(uint8_t*)0x7fff001fee36 = t462;
    *(uint8_t*)0x7fff001fee35 = t463;
    *(uint8_t*)0x7fff001fee34 = t464;
    *(uint8_t*)0x7fff001fee33 = t465;
    *(uint8_t*)0x7fff001fee32 = t466;
    *(uint8_t*)0x7fff001fee31 = t467;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14268c82c: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xab;
    *(uint8_t*)0x7fff001fed46 = 0xde;
    *(uint8_t*)0x7fff001fed45 = 0x6c;
    *(uint8_t*)0x7fff001fed44 = 0x9e;
    *(uint8_t*)0x7fff001fed43 = 0xbf;
    *(uint8_t*)0x7fff001fed42 = 0xcb;
    *(uint8_t*)0x7fff001fed41 = 0xc;
    *(uint64_t*)0x7fff001fed40 = v2805;

    // 0x14268c838: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t489;
    *(uint8_t*)0x7fff001fed6e = t490;
    *(uint8_t*)0x7fff001fed6d = t491;
    *(uint8_t*)0x7fff001fed6c = t492;
    *(uint8_t*)0x7fff001fed6b = t493;
    *(uint8_t*)0x7fff001fed6a = t494;
    *(uint8_t*)0x7fff001fed69 = t495;
    *(uint64_t*)0x7fff001fed68 = v2818;

    // 0x14268c844: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t496;
    *(uint8_t*)0x7fff001feda6 = t497;
    *(uint8_t*)0x7fff001feda5 = t498;
    *(uint8_t*)0x7fff001feda4 = t499;
    *(uint8_t*)0x7fff001feda3 = t500;
    *(uint8_t*)0x7fff001feda2 = t501;
    *(uint8_t*)0x7fff001feda1 = t502;
    *(uint64_t*)0x7fff001feda0 = v2831;

    // 0x14268c872: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x134093780c0169a9;

    // 0x14268c888: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x134093780c0169aa;

    // 0x14268c8b6: mov qword ptr [rbp - 0xa8], r15
    *(uint64_t*)0x7fff001fed88 = v2924;

    // 0x14268c8d4: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t503;
    *(uint8_t*)0x7fff001fedae = t504;
    *(uint8_t*)0x7fff001fedad = t505;
    *(uint8_t*)0x7fff001fedac = t506;
    *(uint8_t*)0x7fff001fedab = t507;
    *(uint8_t*)0x7fff001fedaa = t508;
    *(uint8_t*)0x7fff001feda9 = t509;
    *(uint64_t*)0x7fff001feda8 = v2959;

    // 0x14268c8e3: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v2972;

    // 0x14268c8f2: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2985;

    // 0x14268c901: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = t510;
    *(uint8_t*)0x7fff001fed0e = t511;
    *(uint8_t*)0x7fff001fed0d = t512;
    *(uint8_t*)0x7fff001fed0c = t513;
    *(uint8_t*)0x7fff001fed0b = t514;
    *(uint8_t*)0x7fff001fed0a = t515;
    *(uint8_t*)0x7fff001fed09 = t516;
    *(uint64_t*)0x7fff001fed08 = v2998;

    // 0x14268c910: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t517;
    *(uint8_t*)0x7fff001fed06 = t518;
    *(uint8_t*)0x7fff001fed05 = t519;
    *(uint8_t*)0x7fff001fed04 = t520;
    *(uint8_t*)0x7fff001fed03 = t521;
    *(uint8_t*)0x7fff001fed02 = t522;
    *(uint8_t*)0x7fff001fed01 = t523;
    *(uint64_t*)0x7fff001fed00 = v3011;

    // 0x14268c91f: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t524;
    *(uint8_t*)0x7fff001fed5e = t525;
    *(uint8_t*)0x7fff001fed5d = t526;
    *(uint8_t*)0x7fff001fed5c = t527;
    *(uint8_t*)0x7fff001fed5b = t528;
    *(uint8_t*)0x7fff001fed5a = t529;
    *(uint8_t*)0x7fff001fed59 = t530;
    *(uint64_t*)0x7fff001fed58 = v3024;

    // 0x14268c92e: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t531;
    *(uint8_t*)0x7fff001fed56 = t532;
    *(uint8_t*)0x7fff001fed55 = t533;
    *(uint8_t*)0x7fff001fed54 = t534;
    *(uint8_t*)0x7fff001fed53 = t535;
    *(uint8_t*)0x7fff001fed52 = t536;
    *(uint8_t*)0x7fff001fed51 = t537;
    *(uint64_t*)0x7fff001fed50 = v3037;

    // 0x14268c93d: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t538;
    *(uint8_t*)0x7fff001fed66 = t539;
    *(uint8_t*)0x7fff001fed65 = t540;
    *(uint8_t*)0x7fff001fed64 = t541;
    *(uint8_t*)0x7fff001fed63 = t542;
    *(uint8_t*)0x7fff001fed62 = t543;
    *(uint8_t*)0x7fff001fed61 = t544;
    *(uint64_t*)0x7fff001fed60 = v3050;

    // 0x14268c94c: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t545;
    *(uint8_t*)0x7fff001fed76 = t546;
    *(uint8_t*)0x7fff001fed75 = t547;
    *(uint8_t*)0x7fff001fed74 = t548;
    *(uint8_t*)0x7fff001fed73 = t549;
    *(uint8_t*)0x7fff001fed72 = t550;
    *(uint8_t*)0x7fff001fed71 = t551;
    *(uint64_t*)0x7fff001fed70 = v3063;

    // 0x14268c95b: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x76;
    *(uint8_t*)0x7fff001fecfe = 0xd8;
    *(uint8_t*)0x7fff001fecfd = 0xe8;
    *(uint8_t*)0x7fff001fecfc = 0xb7;
    *(uint8_t*)0x7fff001fecfb = 0x6c;
    *(uint8_t*)0x7fff001fecfa = 0x99;
    *(uint8_t*)0x7fff001fecf9 = 0x20;
    *(uint64_t*)0x7fff001fecf8 = v3076;

    // 0x14268c96c: mov qword ptr [rsi + rax], rdi
    *(uint8_t*)0x7fff001fecef = t517;
    *(uint8_t*)0x7fff001fecee = t518;
    *(uint8_t*)0x7fff001feced = t519;
    *(uint8_t*)0x7fff001fecec = t520;
    *(uint8_t*)0x7fff001feceb = t521;
    *(uint8_t*)0x7fff001fecea = t522;
    *(uint8_t*)0x7fff001fece9 = t523;
    *(uint64_t*)0x7fff001fece8 = v3011;

    // 0x14268c9a4: mov qword ptr [rsi + rax], rdx
    *(uint8_t*)0x7fff001fecef = t552;
    *(uint8_t*)0x7fff001fecee = t553;
    *(uint8_t*)0x7fff001feced = t554;
    *(uint8_t*)0x7fff001fecec = t555;
    *(uint8_t*)0x7fff001feceb = t556;
    *(uint8_t*)0x7fff001fecea = t557;
    *(uint8_t*)0x7fff001fece9 = t558;
    *(uint64_t*)0x7fff001fece8 = v2957;

    // 0x14268c9dc: mov qword ptr [rdx + rax], r14
    *(uint8_t*)0x7fff001fecef = t510;
    *(uint8_t*)0x7fff001fecee = t511;
    *(uint8_t*)0x7fff001feced = t512;
    *(uint8_t*)0x7fff001fecec = t513;
    *(uint8_t*)0x7fff001feceb = t514;
    *(uint8_t*)0x7fff001fecea = t515;
    *(uint8_t*)0x7fff001fece9 = t516;
    *(uint64_t*)0x7fff001fece8 = v2998;

    // 0x14268ca14: mov qword ptr [rdx + rax], r15
    *(uint64_t*)0x7fff001fece8 = v2924;

    // 0x14268ca4c: mov qword ptr [rdx + rax], r11
    *(uint8_t*)0x7fff001fecef = t503;
    *(uint8_t*)0x7fff001fecee = t504;
    *(uint8_t*)0x7fff001feced = t505;
    *(uint8_t*)0x7fff001fecec = t506;
    *(uint8_t*)0x7fff001feceb = t507;
    *(uint8_t*)0x7fff001fecea = t508;
    *(uint8_t*)0x7fff001fece9 = t509;
    *(uint64_t*)0x7fff001fece8 = v2959;

    // 0x14268ca84: mov qword ptr [rdx + rax], rbx
    *(uint8_t*)0x7fff001fecef = t538;
    *(uint8_t*)0x7fff001fecee = t539;
    *(uint8_t*)0x7fff001feced = t540;
    *(uint8_t*)0x7fff001fecec = t541;
    *(uint8_t*)0x7fff001feceb = t542;
    *(uint8_t*)0x7fff001fecea = t543;
    *(uint8_t*)0x7fff001fece9 = t544;
    *(uint64_t*)0x7fff001fece8 = v3050;

    // 0x14268cac3: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001fecef = t559;
    *(uint8_t*)0x7fff001fecee = t560;
    *(uint8_t*)0x7fff001feced = t561;
    *(uint8_t*)0x7fff001fecec = t562;
    *(uint8_t*)0x7fff001feceb = t563;
    *(uint8_t*)0x7fff001fecea = t564;
    *(uint8_t*)0x7fff001fece9 = t565;
    *(uint64_t*)0x7fff001fece8 = v3463;

    // 0x14268cb02: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001fecef = t566;
    *(uint8_t*)0x7fff001fecee = t567;
    *(uint8_t*)0x7fff001feced = t568;
    *(uint8_t*)0x7fff001fecec = t569;
    *(uint8_t*)0x7fff001feceb = t570;
    *(uint8_t*)0x7fff001fecea = t571;
    *(uint8_t*)0x7fff001fece9 = t572;
    *(uint64_t*)0x7fff001fece8 = v3527;

    // 0x14268cb19: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v2896;

    // 0x14268cb47: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0xc6;
    *(uint8_t*)0x7fff001fedfe = 0x56;
    *(uint8_t*)0x7fff001fedfd = 0x81;
    *(uint8_t*)0x7fff001fedfc = 0xe8;
    *(uint8_t*)0x7fff001fedfb = 0x7;
    *(uint8_t*)0x7fff001fedfa = 0xa9;
    *(uint8_t*)0x7fff001fedf9 = 0xba;
    *(uint64_t*)0x7fff001fedf8 = v2846;

    // 0x14268cb5f: mov qword ptr [rsi + rdx], rdi
    *(uint64_t*)0x7fff001fece8 = v3622;

    // 0x14268cb9b: mov qword ptr [rax + rdi], rdx
    *(uint64_t*)0x7fff001fece8 = v3592;

    // 0x14268cbac: mov edx, r9d
    *(bytes<0>*)<sym> = t573;

    // 0x14268cbaf: and edx, r8d
    *(bytes<0>*)<sym> = t574;

    // 0x14268cbb2: lea eax, [r9 + 0x520]
    *(bytes<0>*)<sym> = t575;

    // 0x14268cbb9: and eax, r8d
    *(bytes<0>*)<sym> = t576;

    // 0x14268cbc3: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t577;
    *(uint8_t*)0x7fff001fed96 = t578;
    *(uint8_t*)0x7fff001fed95 = t579;
    *(uint8_t*)0x7fff001fed94 = t580;
    *(uint8_t*)0x7fff001fed93 = t581;
    *(uint8_t*)0x7fff001fed92 = t582;
    *(uint8_t*)0x7fff001fed91 = t583;
    *(uint64_t*)0x7fff001fed90 = v3735;

    // 0x14268cbca: mov esi, edi
    *(bytes<0>*)<sym> = t584;

    // 0x14268cbcc: and esi, r8d
    *(bytes<0>*)<sym> = t585;

    // 0x14268cbcf: cmp eax, edx
    *(bytes<0>*)<sym> = t586;

    // 0x14268cbd1: mov edx, edi
    *(bytes<0>*)<sym> = t584;

    // 0x14268cbd3: adc edx, 0
    *(bytes<0>*)<sym> = t587;

    // 0x14268cbdf: and edi, r8d
    *(bytes<0>*)<sym> = t588;

    // 0x14268cbe9: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t589;
    *(uint8_t*)0x7fff001fed9e = t590;
    *(uint8_t*)0x7fff001fed9d = t591;
    *(uint8_t*)0x7fff001fed9c = t592;
    *(uint8_t*)0x7fff001fed9b = t593;
    *(uint8_t*)0x7fff001fed9a = t594;
    *(uint8_t*)0x7fff001fed99 = t595;
    *(uint64_t*)0x7fff001fed98 = v3810;

    // 0x14268cbf0: cmp edi, esi
    *(bytes<0>*)<sym> = t596;

    // 0x14268cbf6: movzx edx, dx
    *(bytes<0>*)<sym> = t597;
    *(bytes<0>*)<sym> = t598;

    // 0x14268cc17: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2890;

    // 0x14268cc90: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3902;

    // 0x14268ccc0: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v3951;

    // 0x14268ccdb: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v2844;

    // 0x14268cce5: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v4124;

    // 0x14268cd2a: cmp r8, rax
    *(bytes<0>*)<sym> = 0x7a71ac484e6a13e2;

    // 0x14268cd37: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4233;

    // 0x14268cd5c: mov edx, r9d
    *(bytes<0>*)<sym> = t599;

    // 0x14268cd64: and edx, esi
    *(bytes<0>*)<sym> = t600;

    // 0x14268cd6b: mov ecx, r9d
    *(bytes<0>*)<sym> = t599;

    // 0x14268cd6e: and ecx, eax
    *(bytes<0>*)<sym> = t601;

    // 0x14268cd70: add ecx, ecx
    *(bytes<0>*)<sym> = t602;

    // 0x14268cd72: add eax, r9d
    *(bytes<0>*)<sym> = t603;

    // 0x14268cd75: and eax, esi
    *(bytes<0>*)<sym> = t604;

    // 0x14268cd77: neg ecx
    *(bytes<0>*)<sym> = t605;

    // 0x14268cd79: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x14268cd80: lea r12d, [r9 + rcx]
    *(bytes<0>*)<sym> = t606;

    // 0x14268cd84: add r12d, 0x622f06
    *(bytes<0>*)<sym> = t607;

    // 0x14268cd8b: and r12d, esi
    *(bytes<0>*)<sym> = t608;

    // 0x14268cd95: mov edi, ecx
    *(bytes<0>*)<sym> = t609;

    // 0x14268cd97: and edi, esi
    *(bytes<0>*)<sym> = t610;

    // 0x14268cda0: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t611;
    *(uint8_t*)0x7fff001fee26 = t612;
    *(uint8_t*)0x7fff001fee25 = t613;
    *(uint8_t*)0x7fff001fee24 = t614;
    *(uint8_t*)0x7fff001fee23 = t615;
    *(uint8_t*)0x7fff001fee22 = t616;
    *(uint8_t*)0x7fff001fee21 = t617;
    *(uint64_t*)0x7fff001fee20 = v4403;

    // 0x14268cda4: mov r14d, esi
    *(bytes<0>*)<sym> = t618;

    // 0x14268cda7: and r14d, 0x1b9d050
    *(bytes<0>*)<sym> = t619;

    // 0x14268cdb1: cmp r12d, eax
    *(bytes<0>*)<sym> = t620;

    // 0x14268cdb8: cmp eax, edx
    *(bytes<0>*)<sym> = t621;

    // 0x14268cdba: mov r11d, ecx
    *(bytes<0>*)<sym> = t609;

    // 0x14268cdc0: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t622;
    *(uint8_t*)0x7fff001fee16 = t623;
    *(uint8_t*)0x7fff001fee15 = t624;
    *(uint8_t*)0x7fff001fee14 = t625;
    *(uint8_t*)0x7fff001fee13 = t626;
    *(uint8_t*)0x7fff001fee12 = t627;
    *(uint8_t*)0x7fff001fee11 = t628;
    *(uint64_t*)0x7fff001fee10 = v4383;

    // 0x14268cdc4: adc r11d, 0x2dce828
    *(bytes<0>*)<sym> = t629;

    // 0x14268cdce: sub eax, r14d
    *(bytes<0>*)<sym> = t630;

    // 0x14268cdd1: sub eax, r8d
    *(bytes<0>*)<sym> = t631;

    // 0x14268cde3: and r15d, edx
    *(bytes<0>*)<sym> = t632;

    // 0x14268cdf0: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t633;
    *(uint8_t*)0x7fff001fee1e = t634;
    *(uint8_t*)0x7fff001fee1d = t635;
    *(uint8_t*)0x7fff001fee1c = t636;
    *(uint8_t*)0x7fff001fee1b = t637;
    *(uint8_t*)0x7fff001fee1a = t638;
    *(uint8_t*)0x7fff001fee19 = t639;
    *(uint64_t*)0x7fff001fee18 = v4530;

    // 0x14268cdfb: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t640;
    *(uint8_t*)0x7fff001fede6 = t641;
    *(uint8_t*)0x7fff001fede5 = t642;
    *(uint8_t*)0x7fff001fede4 = t643;
    *(uint8_t*)0x7fff001fede3 = t644;
    *(uint8_t*)0x7fff001fede2 = t645;
    *(uint8_t*)0x7fff001fede1 = t646;
    *(uint64_t*)0x7fff001fede0 = v4552;

    // 0x14268cdff: and eax, 0x46d
    *(bytes<0>*)<sym> = t647;

    // 0x14268ce04: and r11d, edx
    *(bytes<0>*)<sym> = t648;

    // 0x14268ce0a: cmp r15d, r11d
    *(bytes<0>*)<sym> = t649;

    // 0x14268ce11: or r14d, r8d
    *(bytes<0>*)<sym> = t650;

    // 0x14268ce14: neg r14d
    *(bytes<0>*)<sym> = t651;

    // 0x14268ce1a: test r14d, 0x3ffffff
    *(bytes<0>*)<sym> = t652;

    // 0x14268ce25: and r15d, r8d
    *(bytes<0>*)<sym> = t653;

    // 0x14268ce28: or r15d, r13d
    *(bytes<0>*)<sym> = t654;

    // 0x14268ce2b: add r15d, eax
    *(bytes<0>*)<sym> = t655;

    // 0x14268ce2e: cmp r11d, edi
    *(bytes<0>*)<sym> = t656;

    // 0x14268ce31: mov eax, ecx
    *(bytes<0>*)<sym> = t657;

    // 0x14268ce37: sub eax, r15d
    *(bytes<0>*)<sym> = t658;

    // 0x14268ce3a: add eax, 0xa36
    *(bytes<0>*)<sym> = t659;

    // 0x14268ce81: mov edi, r9d
    *(bytes<0>*)<sym> = t599;

    // 0x14268ce84: and edi, r15d
    *(bytes<0>*)<sym> = t660;

    // 0x14268ce87: add edi, edi
    *(bytes<0>*)<sym> = t661;

    // 0x14268ce89: lea eax, [r9 + r15]
    *(bytes<0>*)<sym> = t662;

    // 0x14268ce92: and eax, ecx
    *(bytes<0>*)<sym> = t663;

    // 0x14268ce94: neg edi
    *(bytes<0>*)<sym> = t664;

    // 0x14268ce96: lea r14d, [r9 + rdi]
    *(bytes<0>*)<sym> = t665;

    // 0x14268ce9a: add r14d, 0xfab101
    *(bytes<0>*)<sym> = t666;

    // 0x14268cea1: and r14d, ecx
    *(bytes<0>*)<sym> = t667;

    // 0x14268cea8: mov edi, ecx
    *(bytes<0>*)<sym> = t668;

    // 0x14268ceaa: and edi, 0x136ad2
    *(bytes<0>*)<sym> = t669;

    // 0x14268ceb3: cmp eax, r15d
    *(bytes<0>*)<sym> = t670;

    // 0x14268cebd: cmp r14d, eax
    *(bytes<0>*)<sym> = t671;

    // 0x14268cec4: mov qword ptr [rbx + r10 - 0x1a0], r12
    *(uint8_t*)0x7fff001fecef = t672;
    *(uint8_t*)0x7fff001fecee = t673;
    *(uint8_t*)0x7fff001feced = t674;
    *(uint8_t*)0x7fff001fecec = t675;
    *(uint8_t*)0x7fff001feceb = t676;
    *(uint8_t*)0x7fff001fecea = t677;
    *(uint8_t*)0x7fff001fece9 = t678;
    *(uint64_t*)0x7fff001fece8 = v4714;

    // 0x14268cecc: lea r10d, [r13 + rsi]
    *(bytes<0>*)<sym> = t679;

    // 0x14268ced6: lea r12d, [r10 + rax]
    *(bytes<0>*)<sym> = t680;

    // 0x14268cedd: sub r12d, edi
    *(bytes<0>*)<sym> = t681;

    // 0x14268cee0: sub r12d, r15d
    *(bytes<0>*)<sym> = t682;

    // 0x14268cef2: and ebx, eax
    *(bytes<0>*)<sym> = t683;

    // 0x14268cef4: and ecx, eax
    *(bytes<0>*)<sym> = t684;

    // 0x14268cefa: mov r12d, esi
    *(bytes<0>*)<sym> = t685;

    // 0x14268cefd: and r12d, 0x8f3
    *(bytes<0>*)<sym> = t686;

    // 0x14268cf06: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = t687;

    // 0x14268cf10: and eax, r13d
    *(bytes<0>*)<sym> = t688;

    // 0x14268cf1c: cmp ebx, r13d
    *(bytes<0>*)<sym> = t689;

    // 0x14268cf23: or r10d, eax
    *(bytes<0>*)<sym> = t690;

    // 0x14268cf28: cmp ecx, ebx
    *(bytes<0>*)<sym> = t691;

    // 0x14268cf2f: or edi, r15d
    *(bytes<0>*)<sym> = t692;

    // 0x14268cf35: and ecx, r15d
    *(bytes<0>*)<sym> = t693;

    // 0x14268cf38: or ecx, eax
    *(bytes<0>*)<sym> = t694;

    // 0x14268cf3a: add ecx, r12d
    *(bytes<0>*)<sym> = t695;

    // 0x14268cf3d: add r10d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t696;

    // 0x14268cf41: sub r10d, ecx
    *(bytes<0>*)<sym> = t697;

    // 0x14268cf44: add r10d, 0xc79
    *(bytes<0>*)<sym> = t698;

    // 0x14268cf88: mov ecx, r9d
    *(bytes<0>*)<sym> = t599;

    // 0x14268cf8b: and ecx, eax
    *(bytes<0>*)<sym> = t699;

    // 0x14268cf8d: add ecx, ecx
    *(bytes<0>*)<sym> = t700;

    // 0x14268cf8f: lea edx, [r9 + rax]
    *(bytes<0>*)<sym> = t701;

    // 0x14268cf98: and edx, edi
    *(bytes<0>*)<sym> = t702;

    // 0x14268cf9a: neg ecx
    *(bytes<0>*)<sym> = t703;

    // 0x14268cf9c: lea r12d, [r9 + rcx]
    *(bytes<0>*)<sym> = t704;

    // 0x14268cfa0: add r12d, 0x188cf30
    *(bytes<0>*)<sym> = t705;

    // 0x14268cfa7: and r12d, edi
    *(bytes<0>*)<sym> = t706;

    // 0x14268cfae: mov edi, ecx
    *(bytes<0>*)<sym> = t707;

    // 0x14268cfb0: and edi, 0x2c155e0
    *(bytes<0>*)<sym> = t708;

    // 0x14268cfb9: cmp edx, eax
    *(bytes<0>*)<sym> = t709;

    // 0x14268cfc2: cmp r12d, edx
    *(bytes<0>*)<sym> = t710;

    // 0x14268cfc9: mov qword ptr [r11 + r8 - 0x1b0], r14
    *(uint8_t*)0x7fff001fecef = t711;
    *(uint8_t*)0x7fff001fecee = t712;
    *(uint8_t*)0x7fff001feced = t713;
    *(uint8_t*)0x7fff001fecec = t714;
    *(uint8_t*)0x7fff001feceb = t715;
    *(uint8_t*)0x7fff001fecea = t716;
    *(uint8_t*)0x7fff001fece9 = t717;
    *(uint64_t*)0x7fff001fece8 = v5113;

    // 0x14268cfd5: lea ecx, [r13 + rax]
    *(bytes<0>*)<sym> = t718;

    // 0x14268cfe0: lea edx, [rcx + r9]
    *(bytes<0>*)<sym> = t719;

    // 0x14268cfe7: sub edx, edi
    *(bytes<0>*)<sym> = t720;

    // 0x14268cfe9: sub edx, r15d
    *(bytes<0>*)<sym> = t721;

    // 0x14268cffa: and r14d, edx
    *(bytes<0>*)<sym> = t722;

    // 0x14268cffd: and eax, edx
    *(bytes<0>*)<sym> = t723;

    // 0x14268cfff: mov r11d, esi
    *(bytes<0>*)<sym> = t685;

    // 0x14268d002: and r11d, 0x3ed
    *(bytes<0>*)<sym> = t724;

    // 0x14268d00b: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = t725;

    // 0x14268d014: and edx, r13d
    *(bytes<0>*)<sym> = t726;

    // 0x14268d01a: cmp r14d, r9d
    *(bytes<0>*)<sym> = t727;

    // 0x14268d021: or r8d, edx
    *(bytes<0>*)<sym> = t728;

    // 0x14268d026: cmp eax, r14d
    *(bytes<0>*)<sym> = t729;

    // 0x14268d02c: or edi, r15d
    *(bytes<0>*)<sym> = t730;

    // 0x14268d02f: neg edi
    *(bytes<0>*)<sym> = t731;

    // 0x14268d033: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = t732;

    // 0x14268d03c: and eax, r15d
    *(bytes<0>*)<sym> = t733;

    // 0x14268d03f: or eax, ecx
    *(bytes<0>*)<sym> = t734;

    // 0x14268d041: add eax, r11d
    *(bytes<0>*)<sym> = t735;

    // 0x14268d048: add r8d, r13d
    *(bytes<0>*)<sym> = t736;

    // 0x14268d04b: sub r8d, eax
    *(bytes<0>*)<sym> = t737;

    // 0x14268d04e: add r8d, 0x9f6
    *(bytes<0>*)<sym> = t738;

    // 0x14268d086: cmp r8, rax
    *(bytes<0>*)<sym> = 0xce4dd1340bc302bc;

    // 0x14268d09b: cmp r8, rax
    *(bytes<0>*)<sym> = 0xeecddb530009648e;

    // 0x14268d0a4: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v5582;

    // 0x14268d0a8: mov qword ptr [rbx + r10 - 0x1a8], r12
    *(uint8_t*)0x7fff001fecef = t739;
    *(uint8_t*)0x7fff001fecee = t740;
    *(uint8_t*)0x7fff001feced = t741;
    *(uint8_t*)0x7fff001fecec = t742;
    *(uint8_t*)0x7fff001feceb = t743;
    *(uint8_t*)0x7fff001fecea = t744;
    *(uint8_t*)0x7fff001fece9 = t745;
    *(uint64_t*)0x7fff001fece8 = v5526;

    // 0x14268d0ba: cmp r8, rax
    *(bytes<0>*)<sym> = 0xeecddb530009648d;

    // 0x14268d0dd: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v5563;

    // 0x14268d11c: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v5727;

    // 0x14268d18c: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xf1;
    *(uint64_t*)0x7fff001fed18 = v5868;

    // 0x14268d1a9: mov dword ptr [rbp - 8], ecx
    *(uint32_t*)0x7fff001fee28 = 0x4194b4f4;

    // 0x14268d1b0: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5928;

    // 0x14268d1c0: mov edx, edi
    *(bytes<0>*)<sym> = t746;

    // 0x14268d1c2: and edx, ecx
    *(bytes<0>*)<sym> = t747;

    // 0x14268d1c4: add edx, edx
    *(bytes<0>*)<sym> = t748;

    // 0x14268d1c6: lea r8d, [rdi + rcx]
    *(bytes<0>*)<sym> = t749;

    // 0x14268d1cf: and r8d, esi
    *(bytes<0>*)<sym> = t750;

    // 0x14268d1d2: neg edx
    *(bytes<0>*)<sym> = t751;

    // 0x14268d1d4: lea r12d, [rdi + rdx]
    *(bytes<0>*)<sym> = t752;

    // 0x14268d1d8: add r12d, 0xf2fd89
    *(bytes<0>*)<sym> = t753;

    // 0x14268d1df: and r12d, esi
    *(bytes<0>*)<sym> = t754;

    // 0x14268d1e6: and esi, 0x311318a
    *(bytes<0>*)<sym> = t755;

    // 0x14268d1ee: cmp r8d, ecx
    *(bytes<0>*)<sym> = t756;

    // 0x14268d1f6: cmp r12d, r8d
    *(bytes<0>*)<sym> = t757;

    // 0x14268d201: add r8d, ebx
    *(bytes<0>*)<sym> = t758;

    // 0x14268d209: lea edx, [r8 + rcx]
    *(bytes<0>*)<sym> = t759;

    // 0x14268d210: sub edx, esi
    *(bytes<0>*)<sym> = t760;

    // 0x14268d212: sub edx, edi
    *(bytes<0>*)<sym> = t761;

    // 0x14268d223: and r10d, edx
    *(bytes<0>*)<sym> = t762;

    // 0x14268d226: and r9d, edx
    *(bytes<0>*)<sym> = t763;

    // 0x14268d22d: and r15d, 0x847
    *(bytes<0>*)<sym> = t764;

    // 0x14268d236: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t765;

    // 0x14268d240: and edx, ebx
    *(bytes<0>*)<sym> = t766;

    // 0x14268d245: cmp r10d, ecx
    *(bytes<0>*)<sym> = t767;

    // 0x14268d24c: or r8d, edx
    *(bytes<0>*)<sym> = t768;

    // 0x14268d251: cmp r9d, r10d
    *(bytes<0>*)<sym> = t769;

    // 0x14268d268: or eax, edi
    *(bytes<0>*)<sym> = t770;

    // 0x14268d26a: neg eax
    *(bytes<0>*)<sym> = t771;

    // 0x14268d271: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = t772;

    // 0x14268d27a: and eax, edi
    *(bytes<0>*)<sym> = t773;

    // 0x14268d27c: or eax, ecx
    *(bytes<0>*)<sym> = t774;

    // 0x14268d27e: add eax, r15d
    *(bytes<0>*)<sym> = t775;

    // 0x14268d281: add r8d, r13d
    *(bytes<0>*)<sym> = t776;

    // 0x14268d284: sub r8d, eax
    *(bytes<0>*)<sym> = t777;

    // 0x14268d287: add r8d, 0xc23
    *(bytes<0>*)<sym> = t778;

    // 0x14268d298: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = t779;
    *(uint8_t*)0x7fff001fee26 = t780;
    *(uint8_t*)0x7fff001fee25 = t781;
    *(uint8_t*)0x7fff001fee24 = t782;
    *(uint8_t*)0x7fff001fee23 = t783;
    *(uint8_t*)0x7fff001fee22 = t784;
    *(uint8_t*)0x7fff001fee21 = t785;
    *(uint64_t*)0x7fff001fee20 = v6308;

    // 0x14268d2eb: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v6401;

    // 0x14268d32a: cmp r8d, 0x9d34fc
    *(bytes<0>*)<sym> = 0x0;

    // 0x14268d337: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14268d35e: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v6587;

    // 0x14268d39e: cmp r15, rax
    *(bytes<0>*)<sym> = v6366;

    // 0x14268d3b7: mov dword ptr [rdi + r13], r15d
    *(uint8_t*)0x7fff001feceb = 0x41;
    *(uint8_t*)0x7fff001fecea = 0x94;
    *(uint8_t*)0x7fff001fece9 = 0xb4;
    *(uint32_t*)0x7fff001fece8 = 0x4194b4f4;

    // 0x14268d3bb: cmp r9, rax
    *(bytes<0>*)<sym> = v6419;

    // 0x14268d3c8: test edi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14268d3d7: cmp r14d, 0xe6ad66
    *(bytes<0>*)<sym> = 0x0;

    // 0x14268d3fa: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14268d409: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14268d439: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xe0;
    *(uint8_t*)0x7fff001fedb6 = 0x19;
    *(uint8_t*)0x7fff001fedb5 = 0xe6;
    *(uint8_t*)0x7fff001fedb4 = 0xad;
    *(uint8_t*)0x7fff001fedb3 = 0x66;
    *(uint8_t*)0x7fff001fedb2 = 0x9d;
    *(uint8_t*)0x7fff001fedb1 = 0x34;
    *(uint64_t*)0x7fff001fedb0 = v6907;

    // 0x14268d45b: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0xf7;
    *(uint8_t*)0x7fff001fede6 = 0x93;
    *(uint8_t*)0x7fff001fede5 = 0x73;
    *(uint8_t*)0x7fff001fede4 = 0x14;
    *(uint8_t*)0x7fff001fede3 = 0x4b;
    *(uint8_t*)0x7fff001fede2 = 0x93;
    *(uint8_t*)0x7fff001fede1 = 0xcc;
    *(uint64_t*)0x7fff001fede0 = v6940;

    // 0x14268d4ab: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t786;
    *(uint8_t*)0x7fff001fed26 = t787;
    *(uint8_t*)0x7fff001fed25 = t788;
    *(uint8_t*)0x7fff001fed24 = t789;
    *(uint8_t*)0x7fff001fed23 = t790;
    *(uint8_t*)0x7fff001fed22 = t791;
    *(uint8_t*)0x7fff001fed21 = t792;
    *(uint64_t*)0x7fff001fed20 = v7047;

    // 0x14268d4c0: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x61;
    *(uint8_t*)0x7fff001fedbe = 0xb4;
    *(uint8_t*)0x7fff001fedbd = 0x22;
    *(uint8_t*)0x7fff001fedbc = 0x3;
    *(uint8_t*)0x7fff001fedbb = 0x99;
    *(uint8_t*)0x7fff001fedba = 0x59;
    *(uint8_t*)0x7fff001fedb9 = 0xf;
    *(uint64_t*)0x7fff001fedb8 = v7077;

    // 0x14268d536: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t793;
    *(uint8_t*)0x7fff001fed2e = t794;
    *(uint8_t*)0x7fff001fed2d = t795;
    *(uint8_t*)0x7fff001fed2c = t796;
    *(uint8_t*)0x7fff001fed2b = t797;
    *(uint8_t*)0x7fff001fed2a = t798;
    *(uint8_t*)0x7fff001fed29 = t799;
    *(uint64_t*)0x7fff001fed28 = v7210;

    // 0x14268d57c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t800;
    *(uint8_t*)0x7fff001fedce = t801;
    *(uint8_t*)0x7fff001fedcd = t802;
    *(uint8_t*)0x7fff001fedcc = t803;
    *(uint8_t*)0x7fff001fedcb = t804;
    *(uint8_t*)0x7fff001fedca = t805;
    *(uint8_t*)0x7fff001fedc9 = t806;
    *(uint64_t*)0x7fff001fedc8 = v7290;

    // 0x14268d5bf: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t807;
    *(uint8_t*)0x7fff001fed36 = t808;
    *(uint8_t*)0x7fff001fed35 = t809;
    *(uint8_t*)0x7fff001fed34 = t810;
    *(uint8_t*)0x7fff001fed33 = t811;
    *(uint8_t*)0x7fff001fed32 = t812;
    *(uint8_t*)0x7fff001fed31 = t813;
    *(uint64_t*)0x7fff001fed30 = v7370;

    // 0x14268d5dd: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7406;

    // 0x14268d60a: and ecx, r15d
    *(bytes<0>*)<sym> = t814;

    // 0x14268d610: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t815;
    *(uint8_t*)0x7fff001fee1e = t816;
    *(uint8_t*)0x7fff001fee1d = t817;
    *(uint8_t*)0x7fff001fee1c = t818;
    *(uint8_t*)0x7fff001fee1b = t819;
    *(uint8_t*)0x7fff001fee1a = t820;
    *(uint8_t*)0x7fff001fee19 = t821;
    *(uint64_t*)0x7fff001fee18 = v7467;

    // 0x14268d643: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t822;
    *(uint8_t*)0x7fff001fedae = t823;
    *(uint8_t*)0x7fff001fedad = t824;
    *(uint8_t*)0x7fff001fedac = t825;
    *(uint8_t*)0x7fff001fedab = t826;
    *(uint8_t*)0x7fff001fedaa = t827;
    *(uint8_t*)0x7fff001feda9 = t828;
    *(uint64_t*)0x7fff001feda8 = v7538;

    // 0x14268d728: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7806;

    // 0x14268d76b: cmp r10, rcx
    *(bytes<0>*)<sym> = t829;

    // 0x14268d77f: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7913;

    // 0x14268d7b2: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t830;
    *(uint8_t*)0x7fff001fedde = t831;
    *(uint8_t*)0x7fff001feddd = t832;
    *(uint8_t*)0x7fff001feddc = t833;
    *(uint8_t*)0x7fff001feddb = t834;
    *(uint8_t*)0x7fff001fedda = t835;
    *(uint8_t*)0x7fff001fedd9 = t836;
    *(uint64_t*)0x7fff001fedd8 = v7984;

    // 0x14268d959: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t837;
    *(uint8_t*)0x7fff001fedc6 = t838;
    *(uint8_t*)0x7fff001fedc5 = t839;
    *(uint8_t*)0x7fff001fedc4 = t840;
    *(uint8_t*)0x7fff001fedc3 = t841;
    *(uint8_t*)0x7fff001fedc2 = t842;
    *(uint8_t*)0x7fff001fedc1 = t843;
    *(uint64_t*)0x7fff001fedc0 = v8495;

    // 0x14268d9c5: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8609;

    // 0x14268d9e8: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t844;
    *(uint8_t*)0x7fff001fed3e = t845;
    *(uint8_t*)0x7fff001fed3d = t846;
    *(uint8_t*)0x7fff001fed3c = t847;
    *(uint8_t*)0x7fff001fed3b = t848;
    *(uint8_t*)0x7fff001fed3a = t849;
    *(uint8_t*)0x7fff001fed39 = t850;
    *(uint64_t*)0x7fff001fed38 = v8661;

    // 0x14268da37: movzx edi, dil
    *(bytes<0>*)<sym> = t851;
    *(bytes<0>*)<sym> = t852;

    // 0x14268da3e: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t853;
    *(uint8_t*)0x7fff001fed86 = t854;
    *(uint8_t*)0x7fff001fed85 = t855;
    *(uint8_t*)0x7fff001fed84 = t856;
    *(uint8_t*)0x7fff001fed83 = t857;
    *(uint8_t*)0x7fff001fed82 = t858;
    *(uint8_t*)0x7fff001fed81 = t859;
    *(uint64_t*)0x7fff001fed80 = v8756;

    // 0x14268da59: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t860;
    *(uint8_t*)0x7fff001feda6 = t861;
    *(uint8_t*)0x7fff001feda5 = t862;
    *(uint8_t*)0x7fff001feda4 = t863;
    *(uint8_t*)0x7fff001feda3 = t864;
    *(uint8_t*)0x7fff001feda2 = t865;
    *(uint8_t*)0x7fff001feda1 = t866;
    *(uint64_t*)0x7fff001feda0 = v8788;

    // 0x14268da60: lea ecx, [r12 + 0x20]
    *(bytes<0>*)<sym> = t867;

    // 0x14268da6a: and ecx, edx
    *(bytes<0>*)<sym> = t868;

    // 0x14268da6e: cmp ecx, 0x20
    *(bytes<0>*)<sym> = t869;

    // 0x14268da7b: add edi, edx
    *(bytes<0>*)<sym> = t870;

    // 0x14268da89: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = t871;

    // 0x14268da93: and esi, edx
    *(bytes<0>*)<sym> = t872;

    // 0x14268da95: add esi, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t873;

    // 0x14268dae2: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t874;
    *(uint8_t*)0x7fff001fed8e = t875;
    *(uint8_t*)0x7fff001fed8d = t876;
    *(uint8_t*)0x7fff001fed8c = t877;
    *(uint8_t*)0x7fff001fed8b = t878;
    *(uint8_t*)0x7fff001fed8a = t879;
    *(uint8_t*)0x7fff001fed89 = t880;
    *(uint64_t*)0x7fff001fed88 = v8963;

    // 0x14268db1c: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t881;
    *(uint8_t*)0x7fff001fed96 = t882;
    *(uint8_t*)0x7fff001fed95 = t883;
    *(uint8_t*)0x7fff001fed94 = t884;
    *(uint8_t*)0x7fff001fed93 = t885;
    *(uint8_t*)0x7fff001fed92 = t886;
    *(uint8_t*)0x7fff001fed91 = t887;
    *(uint64_t*)0x7fff001fed90 = v9029;

    // 0x14268db81: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x56;
    *(uint8_t*)0x7fff001fedce = 0x9c;
    *(uint8_t*)0x7fff001fedcd = 0xc5;
    *(uint8_t*)0x7fff001fedcc = 0x8e;
    *(uint8_t*)0x7fff001fedcb = 0xd;
    *(uint8_t*)0x7fff001fedca = 0xbe;
    *(uint8_t*)0x7fff001fedc9 = 0x90;
    *(uint64_t*)0x7fff001fedc8 = v9138;

    // 0x14268dba0: mov dword ptr [rbp - 0x98], ecx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint32_t*)0x7fff001fed98 = 0x1ff000;

    // 0x14268dbbe: mov dword ptr [rbp - 0x60], esi
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xff;
    *(uint32_t*)0x7fff001fedd0 = 0x1fffc0;

    // 0x14268dbd1: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x14268dbea: mov qword ptr [rbx + r11 - 0x1b8], r15
    *(uint8_t*)0x7fff001ff00f = t888;
    *(uint8_t*)0x7fff001ff00e = t889;
    *(uint8_t*)0x7fff001ff00d = t890;
    *(uint8_t*)0x7fff001ff00c = t891;
    *(uint8_t*)0x7fff001ff00b = t892;
    *(uint8_t*)0x7fff001ff00a = t893;
    *(uint8_t*)0x7fff001ff009 = t894;
    *(uint64_t*)0x7fff001ff008 = v9261;

    // 0x14268dc19: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0xffe00040;

    // 0x14268dc23: test r11d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x1fffc0;

    // 0x14268dd1b: cmp dword ptr [rbp - 0x98], ebx
    *(bytes<0>*)<sym> = 0xfc6a5b0e;

    // 0x14268dd3d: cmp dword ptr [rbp - 0x60], r8d
    *(bytes<0>*)<sym> = 0xfcea8006;

    // 0x14268dd4c: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t895;
    *(uint8_t*)0x7fff001fee46 = t896;
    *(uint8_t*)0x7fff001fee45 = t897;
    *(uint8_t*)0x7fff001fee44 = t898;
    *(uint8_t*)0x7fff001fee43 = t899;
    *(uint8_t*)0x7fff001fee42 = t900;
    *(uint8_t*)0x7fff001fee41 = t901;
    *(uint64_t*)0x7fff001fee40 = v9756;

    // 0x14268dd57: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t902;
    *(uint8_t*)0x7fff001fee4e = t903;
    *(uint8_t*)0x7fff001fee4d = t904;
    *(uint8_t*)0x7fff001fee4c = t905;
    *(uint8_t*)0x7fff001fee4b = t906;
    *(uint8_t*)0x7fff001fee4a = t907;
    *(uint8_t*)0x7fff001fee49 = t908;
    *(uint64_t*)0x7fff001fee48 = v9769;

    // 0x14268dd63: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t909;
    *(uint8_t*)0x7fff001fee76 = t910;
    *(uint8_t*)0x7fff001fee75 = t911;
    *(uint8_t*)0x7fff001fee74 = t912;
    *(uint8_t*)0x7fff001fee73 = t913;
    *(uint8_t*)0x7fff001fee72 = t914;
    *(uint8_t*)0x7fff001fee71 = t915;
    *(uint64_t*)0x7fff001fee70 = v9782;

    // 0x14268dd6f: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = t916;
    *(uint8_t*)0x7fff001fee8e = t917;
    *(uint8_t*)0x7fff001fee8d = t918;
    *(uint8_t*)0x7fff001fee8c = t919;
    *(uint8_t*)0x7fff001fee8b = t920;
    *(uint8_t*)0x7fff001fee8a = t921;
    *(uint8_t*)0x7fff001fee89 = t922;
    *(uint64_t*)0x7fff001fee88 = v9795;

    // 0x14268dd74: mov qword ptr [r12 + 0xa8], r11
    *(uint8_t*)0x7fff001feeef = t923;
    *(uint8_t*)0x7fff001feeee = t924;
    *(uint8_t*)0x7fff001feeed = t925;
    *(uint8_t*)0x7fff001feeec = t926;
    *(uint8_t*)0x7fff001feeeb = t927;
    *(uint8_t*)0x7fff001feeea = t928;
    *(uint8_t*)0x7fff001feee9 = t929;
    *(uint64_t*)0x7fff001feee8 = v9569;

    // 0x14268dd82: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x3157ffa;

    // 0x14268de42: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t930;
    *(uint8_t*)0x7fff001fef36 = t931;
    *(uint8_t*)0x7fff001fef35 = t932;
    *(uint8_t*)0x7fff001fef34 = t933;
    *(uint8_t*)0x7fff001fef33 = t934;
    *(uint8_t*)0x7fff001fef32 = t935;
    *(uint8_t*)0x7fff001fef31 = t936;
    *(uint64_t*)0x7fff001fef30 = v10072;

    // 0x14268de99: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t937;
    *(uint8_t*)0x7fff001fef3e = t938;
    *(uint8_t*)0x7fff001fef3d = t939;
    *(uint8_t*)0x7fff001fef3c = t940;
    *(uint8_t*)0x7fff001fef3b = t941;
    *(uint8_t*)0x7fff001fef3a = t942;
    *(uint8_t*)0x7fff001fef39 = t943;
    *(uint64_t*)0x7fff001fef38 = v10139;

    // 0x14268deb9: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t944;
    *(uint8_t*)0x7fff001fef46 = t945;
    *(uint8_t*)0x7fff001fef45 = t946;
    *(uint8_t*)0x7fff001fef44 = t947;
    *(uint8_t*)0x7fff001fef43 = t948;
    *(uint8_t*)0x7fff001fef42 = t949;
    *(uint8_t*)0x7fff001fef41 = t950;
    *(uint64_t*)0x7fff001fef40 = v10174;

    // 0x14268defa: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t951;
    *(uint8_t*)0x7fff001fef66 = t952;
    *(uint8_t*)0x7fff001fef65 = t953;
    *(uint8_t*)0x7fff001fef64 = t954;
    *(uint8_t*)0x7fff001fef63 = t955;
    *(uint8_t*)0x7fff001fef62 = t956;
    *(uint8_t*)0x7fff001fef61 = t957;
    *(uint64_t*)0x7fff001fef60 = v10236;

    // 0x14268df1a: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t958;
    *(uint8_t*)0x7fff001fef9e = t959;
    *(uint8_t*)0x7fff001fef9d = t960;
    *(uint8_t*)0x7fff001fef9c = t961;
    *(uint8_t*)0x7fff001fef9b = t962;
    *(uint8_t*)0x7fff001fef9a = t963;
    *(uint8_t*)0x7fff001fef99 = t964;
    *(uint64_t*)0x7fff001fef98 = v10271;

    // 0x14268df3e: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t965;
    *(uint8_t*)0x7fff001fefb6 = t966;
    *(uint8_t*)0x7fff001fefb5 = t967;
    *(uint8_t*)0x7fff001fefb4 = t968;
    *(uint8_t*)0x7fff001fefb3 = t969;
    *(uint8_t*)0x7fff001fefb2 = t970;
    *(uint8_t*)0x7fff001fefb1 = t971;
    *(uint64_t*)0x7fff001fefb0 = v10306;

    // 0x14268dfbf: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t972;
    *(uint8_t*)0x7fff001fefde = t973;
    *(uint8_t*)0x7fff001fefdd = t974;
    *(uint8_t*)0x7fff001fefdc = t975;
    *(uint8_t*)0x7fff001fefdb = t976;
    *(uint8_t*)0x7fff001fefda = t977;
    *(uint8_t*)0x7fff001fefd9 = t978;
    *(uint64_t*)0x7fff001fefd8 = v10445;

    // 0x140499ae2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x9a;
    *(uint64_t*)0x7fff001fee38 = 0x140499ae7;

    // 0x140499aef: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x9a;
    *(uint64_t*)0x7fff001feff8 = 0x140499af3;

    // 0xe019e6ad669d34fc: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t979;
    *(uint8_t*)0xe019e6ad669d34fc = t979;

    // 0xe019e6ad669d34fe: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t980;
    *(uint8_t*)0xe019e6ad669d34fc = t980;

    // 0xe019e6ad669d3500: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t981;
    *(uint8_t*)0xe019e6ad669d34fc = t981;

    // 0xe019e6ad669d3502: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t982;
    *(uint8_t*)0xe019e6ad669d34fc = t982;

    // 0xe019e6ad669d3504: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t983;
    *(uint8_t*)0xe019e6ad669d34fc = t983;

    // 0xe019e6ad669d3506: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t984;
    *(uint8_t*)0xe019e6ad669d34fc = t984;

    // 0xe019e6ad669d3508: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t985;
    *(uint8_t*)0xe019e6ad669d34fc = t985;

    // 0xe019e6ad669d350a: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t986;
    *(uint8_t*)0xe019e6ad669d34fc = t986;

    // 0xe019e6ad669d350c: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t987;
    *(uint8_t*)0xe019e6ad669d34fc = t987;

    // 0xe019e6ad669d350e: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t988;
    *(uint8_t*)0xe019e6ad669d34fc = t988;

    // 0xe019e6ad669d3510: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t989;
    *(uint8_t*)0xe019e6ad669d34fc = t989;

    // 0xe019e6ad669d3512: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t990;
    *(uint8_t*)0xe019e6ad669d34fc = t990;

    // 0xe019e6ad669d3514: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t991;
    *(uint8_t*)0xe019e6ad669d34fc = t991;

    // 0xe019e6ad669d3516: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t992;
    *(uint8_t*)0xe019e6ad669d34fc = t992;

    // 0xe019e6ad669d3518: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t993;
    *(uint8_t*)0xe019e6ad669d34fc = t993;

    // 0xe019e6ad669d351a: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t994;
    *(uint8_t*)0xe019e6ad669d34fc = t994;

    // 0xe019e6ad669d351c: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t995;
    *(uint8_t*)0xe019e6ad669d34fc = t995;

    // 0xe019e6ad669d351e: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t996;
    *(uint8_t*)0xe019e6ad669d34fc = t996;

    // 0xe019e6ad669d3520: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t997;
    *(uint8_t*)0xe019e6ad669d34fc = t997;

    // 0xe019e6ad669d3522: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t998;
    *(uint8_t*)0xe019e6ad669d34fc = t998;

    // 0xe019e6ad669d3524: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t999;
    *(uint8_t*)0xe019e6ad669d34fc = t999;

    // 0xe019e6ad669d3526: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t1000;
    *(uint8_t*)0xe019e6ad669d34fc = t1000;

    // 0xe019e6ad669d3528: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t1001;
    *(uint8_t*)0xe019e6ad669d34fc = t1001;

    // 0xe019e6ad669d352a: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t1002;
    *(uint8_t*)0xe019e6ad669d34fc = t1002;

    // 0xe019e6ad669d352c: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t1003;
    *(uint8_t*)0xe019e6ad669d34fc = t1003;

    // 0xe019e6ad669d352e: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t1004;
    *(uint8_t*)0xe019e6ad669d34fc = t1004;

    // 0xe019e6ad669d3530: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t1005;
    *(uint8_t*)0xe019e6ad669d34fc = t1005;

    // 0xe019e6ad669d3532: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t1006;
    *(uint8_t*)0xe019e6ad669d34fc = t1006;

    // 0xe019e6ad669d3534: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t1007;
    *(uint8_t*)0xe019e6ad669d34fc = t1007;

    // 0xe019e6ad669d3536: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t1008;
    *(uint8_t*)0xe019e6ad669d34fc = t1008;

    // 0xe019e6ad669d3538: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t1009;
    *(uint8_t*)0xe019e6ad669d34fc = t1009;

    // 0xe019e6ad669d353a: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t1010;
    *(uint8_t*)0xe019e6ad669d34fc = t1010;

    // 0xe019e6ad669d353c: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t1011;
    *(uint8_t*)0xe019e6ad669d34fc = t1011;

    // 0xe019e6ad669d353e: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t1012;
    *(uint8_t*)0xe019e6ad669d34fc = t1012;

    // 0xe019e6ad669d3540: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t1013;
    *(uint8_t*)0xe019e6ad669d34fc = t1013;

    // 0xe019e6ad669d3542: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t1014;
    *(uint8_t*)0xe019e6ad669d34fc = t1014;

    // 0xe019e6ad669d3544: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t1015;
    *(uint8_t*)0xe019e6ad669d34fc = t1015;

    // 0xe019e6ad669d3546: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t1016;
    *(uint8_t*)0xe019e6ad669d34fc = t1016;

    // 0xe019e6ad669d3548: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t1017;
    *(uint8_t*)0xe019e6ad669d34fc = t1017;

    // 0xe019e6ad669d354a: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t1018;
    *(uint8_t*)0xe019e6ad669d34fc = t1018;

    // 0xe019e6ad669d354c: add byte ptr [rax], al
    *(uint8_t*)0xe019e6ad669d34fc = t1019;
    *(uint8_t*)0xe019e6ad669d34fc = t1019;
```
