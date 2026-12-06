# Devirtualized pseudocode — chain driver_1403eb346

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403eb346` |
| seed | `0x225a6d84f6d94f3a` |
| insns_emulated | `4000` |
| expected_insns | `2625` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2500a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2481 |
| raw mem_writes | 4965 |
| stmts after lifting | 4974 |
| constant-only writes before fold | 2610 |
| constant-only writes after fold  | 2610 |
| byte-stores coalesced | 251 |
| stmts killed by DCE | 1944 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.91 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2500c
```

## CSE common sub-expressions

```
    t1 = (v3336 + v3200)
    t2 = (v3351 + v3343)
    t3 = (v3370 - v3045)
    t4 = (v3386 + v3378)
    t5 = (v3425 - v3413)
    t6 = (v3441 + v3433)
    t7 = (v3459 + v3413)
    t8 = (v3512 + v3200)
    t9 = (v3521 - v3547)
   t10 = (v3502 + v3555)
   t11 = (v3547 + v3670)
   t12 = (v3652 - v3697)
   t13 = (v3707 + v3699)
   t14 = (v3709 + v3717)
   t15 = (v3732 - v3547)
   t16 = (v3734 + v3744)
   t17 = (v3751 - v3670)
   t18 = (v3759 - v3778)
   t19 = (v3790 + v3782)
   t20 = (v3778 + v3697)
   t21 = (v5324 * v3133)
   t22 = (v5332 ^ v5330)
   t23 = (v5334 * v5330)
   t24 = (v5345 >> 0x3c)
   t25 = (v5354 >> 0x20)
   t26 = (v5356 >> (zext<64>(extract<7:0>(v5347)) & 0x3f))
   t27 = (v5363 ^ v5341)
   t28 = (v5380 * v5330)
   t29 = (v5393 ^ v5391)
   t30 = (v5395 * v5391)
   t31 = (v5406 >> 0x3c)
   t32 = (v5415 >> 0x20)
   t33 = (v5417 >> (zext<64>(extract<7:0>(v5408)) & 0x3f))
   t34 = (v5424 ^ v5402)
   t35 = (v5431 * v5391)
   t36 = (v5438 ^ v5387)
   t37 = (v5451 ^ v5449)
   t38 = (v5453 * v5449)
   t39 = (v5464 >> 0x3c)
   t40 = (v5473 >> 0x20)
   t41 = (v5475 >> (zext<64>(extract<7:0>(v5466)) & 0x3f))
   t42 = (v5489 ^ v5442)
   t43 = (v5482 ^ v5460)
   t44 = (v5498 * v5449)
   t45 = (v5505 ^ v5387)
   t46 = (v5516 ^ v5509)
   t47 = (v5518 | v5491)
   t48 = (v5534 ^ v5532)
   t49 = (v5536 * v5532)
   t50 = (v5547 >> 0x3c)
   t51 = (v5556 >> 0x20)
   t52 = (v5558 >> (zext<64>(extract<7:0>(v5549)) & 0x3f))
   t53 = (v5565 ^ v5543)
   t54 = (v5572 * v5532)
   t55 = (v5579 ^ v5387)
   t56 = (v5590 ^ v5583)
   t57 = (v5592 | v5525)
   t58 = concat(0x0, ((v5699 == 1) ? 0x1 : 0x0))
   t59 = (v5326 ^ v5703)
   t60 = (v5705 * v5703)
   t61 = (v5716 >> 0x3c)
   t62 = (v5725 >> 0x20)
   t63 = (v5727 >> (zext<64>(extract<7:0>(v5718)) & 0x3f))
   t64 = (v5734 ^ v5712)
   t65 = (v5741 * v5703)
   t66 = (v5748 ^ v5387)
   t67 = (v5752 - v4936)
   t68 = (v5770 - v5040)
   t69 = (v5802 + v5794)
   t70 = (v5900 >> 0x6)
   t71 = (v5913 - v5902)
   t72 = concat(extract<63:8>(v5898), 0x1)
   t73 = concat(extract<63:8>(v5898), 0x0)
   t74 = -(v5902)
   t75 = (v5902 + v5993)
   t76 = (v6023 - v5993)
   t77 = (v5915 - v5993)
   t78 = (v6470 & v6472)
   t79 = (v6474 + v6474)
   t80 = (v6472 + v6489)
   t81 = (v6491 - v6481)
   t82 = (v6493 & v6534)
   t83 = (v6472 >> 0x24)
   t84 = (v6543 >> 0x23)
   t85 = zext<?>(v6559)
   t86 = zext<?>(v6575)
   t87 = (v6495 & v6534)
   t88 = zext<?>(v6599)
   t89 = zext<?>(v6625)
   t90 = (v6626 << 0x24)
   t91 = (v6634 | v6584)
   t92 = (v6700 - v6686)
   t93 = (v6716 - v6686)
   t94 = (v6690 + v6736)
   t95 = (v6724 - v6736)
   t96 = (v6708 - v6736)
   t97 = (v6822 - v6829)
   t98 = (v6839 + v6831)
   t99 = (v6853 * v6829)
  t100 = (v6849 + v6829)
  t101 = (v6829 * v6861)
  t102 = (v6855 - v6849)
  t103 = (v6863 - v6849)
  t104 = (v6859 + v6883)
  t105 = (v6875 - v6883)
  t106 = (v7164 >> 0x24)
  t107 = zext<?>(v7175)
  t108 = zext<?>(v7178)
  t109 = (0xffffffffffffffff + v7162)
  t110 = (v7186 & v7190)
  t111 = concat(0x0, ((v7212 == 0) ? 0x1 : 0x0))
  t112 = zext<?>(v7216)
  t113 = (v7225 & v7190)
  t114 = zext<?>(v7242)
  t115 = zext<?>(v7251)
  t116 = -(v7142)
  t117 = (v7252 << 0x24)
  t118 = (v7276 + v7227)
  t119 = (v7293 * v3200)
  t120 = zext<?>(v7303)
  t121 = zext<?>(v7311)
  t122 = (v7283 + v7268)
  t123 = (v7154 + v7334)
  t124 = -(v7334)
  t125 = (v7338 + v7356)
  t126 = zext<?>(v7401)
  t127 = (v7434 >> 0x1b)
  t128 = zext<?>(v7443)
  t129 = zext<?>(v7446)
  t130 = concat(0x0, (((~(v7463) & ~(v7467)) == 1) ? 0x1 : 0x0))
  t131 = concat(0x0, (((~(v7480) & ~(v7484)) == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v7488)
  t133 = zext<?>(v7498)
  t134 = zext<?>(v7509)
  t135 = zext<?>(v7517)
  t136 = zext<?>(v7526)
  t137 = zext<?>(v7535)
  t138 = (v7527 << 0x1b)
  t139 = (v7295 >> 0x36)
  t140 = zext<?>(v7575)
  t141 = concat(0x0, (((~(v7592) & ~(v7596)) == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v7600)
  t143 = concat(0x0, ((v7621 == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v7625)
  t145 = zext<?>(v7633)
  t146 = concat(0x0, (((~(v7650) & ~(v7654)) == 1) ? 0x1 : 0x0))
  t147 = zext<?>(v7792)
  t148 = zext<?>(v7795)
  t149 = zext<?>(v7804)
  t150 = concat(0x0, ((v7825 == 1) ? 0x1 : 0x0))
  t151 = zext<?>(v7829)
  t152 = zext<?>(v7837)
  t153 = zext<?>(v7845)
  t154 = zext<?>(v7854)
  t155 = zext<?>(v7863)
  t156 = zext<?>(v7872)
  t157 = (v7881 & v7550)
  t158 = (v7873 << 0x36)
  t159 = (v7883 | v7890)
  t160 = (v7268 - v7334)
  t161 = (v7904 + v7897)
  t162 = (v7912 - v7920)
  t163 = (v7346 - v7920)
  t164 = (v8191 * v3241)
  t165 = -(v8152)
  t166 = (v8183 + v8199)
  t167 = (v8199 - v8215)
  t168 = (v8193 + v8219)
  t169 = (v8219 + v7897)
  t170 = (v8152 * v8251)
  t171 = (v8243 + v8215)
  t172 = -(v8215)
  t173 = (v8265 + v8253)
  t174 = (v8257 + v8281)
  t175 = (v8235 - v8281)
  t176 = (v8273 - v8281)
  t177 = (v8360 * v8356)
  t178 = (v8362 + v8354)
  t179 = (v8374 * v8354)
  t180 = (v8380 * v8356)
  t181 = (v8382 + v8376)
  t182 = (v8419 - v8426)
  t183 = (v8436 + v8428)
  t184 = (v8450 * v8426)
  t185 = (v8456 * v8426)
  t186 = (v8426 + v8446)
  t187 = (v8452 - v8446)
  t188 = (v8458 - v8446)
  t189 = (v8462 + v8486)
  t190 = (v8478 - v8486)
  t191 = (v8518 - v8520)
  t192 = (v8530 + v8520)
  t193 = -(v8879)
  t194 = (v8861 - v8879)
  t195 = (v9309 - v9269)
  t196 = (v9335 + v9333)
  t197 = (v10165 + v10029)
  t198 = (v10180 + v10172)
  t199 = (v10199 - v9874)
  t200 = (v10215 + v10207)
  t201 = (v10254 - v10242)
  t202 = (v10270 + v10262)
  t203 = (v10288 + v10242)
  t204 = (v10296 + v10304)
  t205 = (v10341 + v10029)
  t206 = (v10350 - v10376)
  t207 = (v10331 + v10384)
  t208 = (v10376 + v10499)
  t209 = (v10481 - v10526)
  t210 = (v10536 + v10528)
  t211 = (v10538 + v10546)
  t212 = (v10561 - v10376)
  t213 = (v10563 + v10573)
  t214 = (v10580 - v10499)
  t215 = (v10588 - v10607)
  t216 = (v10619 + v10611)
  t217 = (v10607 + v10526)
  t218 = (v10629 + v10648)
  t219 = (v12153 * v9962)
  t220 = (v12161 ^ v12159)
  t221 = (v12163 * v12159)
  t222 = (v12174 >> 0x3c)
  t223 = (v12183 >> 0x20)
  t224 = (v12185 >> (zext<64>(extract<7:0>(v12176)) & 0x3f))
  t225 = (v12192 ^ v12170)
  t226 = (v12209 * v12159)
  t227 = (v12222 ^ v12220)
  t228 = (v12224 * v12220)
  t229 = (v12235 >> 0x3c)
  t230 = (v12244 >> 0x20)
  t231 = (v12246 >> (zext<64>(extract<7:0>(v12237)) & 0x3f))
  t232 = (v12253 ^ v12231)
  t233 = (v12260 * v12220)
  t234 = (v12267 ^ v12216)
  t235 = (v12280 ^ v12278)
  t236 = (v12282 * v12278)
  t237 = (v12293 >> 0x3c)
  t238 = (v12302 >> 0x20)
  t239 = (v12304 >> (zext<64>(extract<7:0>(v12295)) & 0x3f))
  t240 = (v12318 ^ v12271)
  t241 = (v12311 ^ v12289)
  t242 = (v12327 * v12278)
  t243 = (v12334 ^ v12216)
  t244 = (v12345 ^ v12338)
  t245 = (v12347 | v12320)
  t246 = (v12363 ^ v12361)
  t247 = (v12365 * v12361)
  t248 = (v12376 >> 0x3c)
  t249 = (v12385 >> 0x20)
  t250 = (v12387 >> (zext<64>(extract<7:0>(v12378)) & 0x3f))
  t251 = (v12394 ^ v12372)
  t252 = (v12401 * v12361)
  t253 = (v12408 ^ v12216)
  t254 = (v12419 ^ v12412)
  t255 = (v12421 | v12354)
  t256 = concat(0x0, ((v12528 == 1) ? 0x1 : 0x0))
  t257 = (v12155 ^ v12532)
  t258 = (v12534 * v12532)
  t259 = (v12545 >> 0x3c)
  t260 = (v12554 >> 0x20)
  t261 = (v12556 >> (zext<64>(extract<7:0>(v12547)) & 0x3f))
  t262 = (v12563 ^ v12541)
  t263 = (v12570 * v12532)
  t264 = (v12577 ^ v12216)
  t265 = (v12581 - v11765)
  t266 = (v12599 - v11869)
  t267 = (v12615 - v12512)
  t268 = (v12631 + v12623)
  t269 = zext<?>(v12657)
  t270 = (v12633 * v12658)
  t271 = (v12673 + v12665)
  t272 = (v12730 >> 0xc)
  t273 = (v12743 - v12732)
  t274 = concat(extract<63:8>(v12728), 0x1)
  t275 = concat(extract<63:8>(v12728), 0x0)
  t276 = -(v12732)
  t277 = (v12732 + v12823)
  t278 = (v12853 - v12823)
  t279 = (v12745 - v12823)
  t280 = (v12861 + v12885)
  t281 = (v12877 - v12885)
  t282 = (v12897 * v12669)
  t283 = (v12905 + v12889)
  t284 = zext<?>(v13216)
  t285 = (v13301 & v13303)
  t286 = (v13305 + v13305)
  t287 = (v13303 + v13320)
  t288 = (v13322 - v13312)
  t289 = (v13324 & v13365)
  t290 = (v13303 >> 0x24)
  t291 = (v13374 >> 0x23)
  t292 = zext<?>(v13390)
  t293 = zext<?>(v13406)
  t294 = (v13326 & v13365)
  t295 = zext<?>(v13430)
  t296 = zext<?>(v13456)
  t297 = (v13457 << 0x24)
  t298 = (v13465 | v13415)
  t299 = (v13531 - v13517)
  t300 = (v13547 - v13517)
  t301 = (v13521 + v13567)
  t302 = (v13555 - v13567)
  t303 = (v13539 - v13567)
  t304 = (v13571 + v13597)
  t305 = (v13587 - v13597)
  t306 = (v13609 * v12909)
  t307 = (v13628 + v13601)
  t308 = (v13653 - v13660)
  t309 = (v13670 + v13662)
  t310 = (v13684 * v13660)
  t311 = (v13680 + v13660)
  t312 = (v13660 * v13692)
  t313 = (v13686 - v13680)
  t314 = (v13694 - v13680)
  t315 = (v13690 + v13714)
  t316 = (v13706 - v13714)
  t317 = (v13734 | v13595)
  t318 = (v13726 * v13736)
  t319 = (v13754 + v13718)
  t320 = (v13777 | v13565)
  t321 = (v13795 * v13788)
  t322 = (v13812 + v13797)
  t323 = (v13814 * v9975)
  t324 = (v13839 * v13788)
  t325 = (v13843 + v10350)
  t326 = (v13873 * v13866)
  t327 = (v13881 * v13879)
  t328 = extract<127:64>((zext<?>(v13881) * 0xae219f34c1f0e530))
  t329 = (v13884 + v13875)
  t330 = (v13883 + v13896)
  t331 = ((v13906 + v13888) + zext<?>(v13900))
  t332 = (v13995 >> 0x24)
  t333 = zext<?>(v14006)
  t334 = zext<?>(v14009)
  t335 = (0xffffffffffffffff + v13993)
  t336 = (v14017 & v14021)
  t337 = concat(0x0, ((v14043 == 0) ? 0x1 : 0x0))
  t338 = zext<?>(v14047)
  t339 = (v14056 & v14021)
  t340 = zext<?>(v14073)
  t341 = zext<?>(v14082)
  t342 = -(v13973)
  t343 = (v14083 << 0x24)
  t344 = (v14107 + v14058)
  t345 = (v14124 * v10029)
  t346 = zext<?>(v14134)
  t347 = zext<?>(v14142)
  t348 = (v14114 + v14099)
  t349 = (v13985 + v14165)
  t350 = -(v14165)
  t351 = (v14169 + v14187)
  t352 = zext<?>(v14232)
  t353 = (v14265 >> 0x1b)
  t354 = zext<?>(v14274)
  t355 = zext<?>(v14277)
  t356 = concat(0x0, (((~(v14294) & ~(v14298)) == 1) ? 0x1 : 0x0))
  t357 = concat(0x0, (((~(v14311) & ~(v14315)) == 1) ? 0x1 : 0x0))
  t358 = zext<?>(v14319)
  t359 = zext<?>(v14329)
  t360 = zext<?>(v14340)
  t361 = zext<?>(v14348)
  t362 = zext<?>(v14357)
  t363 = zext<?>(v14366)
  t364 = (v14358 << 0x1b)
  t365 = (v14126 >> 0x36)
  t366 = zext<?>(v14406)
  t367 = concat(0x0, (((~(v14423) & ~(v14427)) == 1) ? 0x1 : 0x0))
  t368 = zext<?>(v14431)
  t369 = concat(0x0, ((v14452 == 1) ? 0x1 : 0x0))
  t370 = zext<?>(v14456)
  t371 = zext<?>(v14464)
  t372 = concat(0x0, (((~(v14481) & ~(v14485)) == 1) ? 0x1 : 0x0))
  t373 = zext<?>(v14623)
  t374 = zext<?>(v14626)
  t375 = zext<?>(v14635)
  t376 = concat(0x0, ((v14656 == 1) ? 0x1 : 0x0))
  t377 = zext<?>(v14660)
  t378 = zext<?>(v14668)
  t379 = zext<?>(v14676)
  t380 = zext<?>(v14685)
  t381 = zext<?>(v14694)
  t382 = zext<?>(v14703)
  t383 = (v14712 & v14381)
  t384 = (v14704 << 0x36)
  t385 = (v14714 | v14721)
  t386 = (v14099 - v14165)
  t387 = (v14735 + v14728)
  t388 = (v14743 - v14751)
  t389 = (v14177 - v14751)
  t390 = (v14775 + v14771)
  t391 = (v14761 - v14771)
  t392 = (v14785 * v14793)
  t393 = (v14795 + v14777)
  t394 = (v15022 * v10070)
  t395 = -(v14983)
  t396 = (v15014 + v15030)
  t397 = (v15030 - v15046)
  t398 = (v15024 + v15050)
  t399 = (v15050 + v14728)
  t400 = (v14983 * v15082)
  t401 = (v15074 + v15046)
  t402 = -(v15046)
  t403 = (v15096 + v15084)
  t404 = (v15088 + v15112)
  t405 = (v15066 - v15112)
  t406 = (v15104 - v15112)
  t407 = (v15116 + v15140)
  t408 = (v15132 - v15140)
  t409 = (v15152 * v14793)
  t410 = (v15160 + v15144)
  t411 = (v15191 * v15187)
  t412 = (v15193 + v15185)
  t413 = (v15205 * v15185)
  t414 = (v15211 * v15187)
  t415 = (v15213 + v15207)
  t416 = (v15217 * v14956)
  t417 = (v15225 + v15197)
  t418 = (v15250 - v15257)
  t419 = (v15267 + v15259)
  t420 = (v15281 * v15257)
  t421 = (v15287 * v15257)
  t422 = (v15257 + v15277)
  t423 = (v15283 - v15277)
  t424 = (v15289 - v15277)
  t425 = (v15293 + v15317)
  t426 = (v15309 - v15317)
  t427 = (v15329 * v14956)
  t428 = (v15337 + v15321)
  t429 = (v15349 - v15351)
  t430 = (v15353 * v13788)
  t431 = (v15361 + v15351)
  t432 = -(v15710)
  t433 = (v15692 - v15710)
  t434 = (v15714 + v15738)
  t435 = (v15730 - v15738)
  t436 = (v15750 * v12909)
  t437 = (v15758 + v15742)
  t438 = (v16140 - v16100)
  t439 = (v16166 + v16164)
  t440 = (v16168 * v16210)
  t441 = (v16202 + v16212)
  t442 = (v16339 * v16210)
  t443 = (v16383 + v16347)
  t444 = (v16399 + v16391)
  t445 = (v16401 + v12681)
  t446 = (v16583 * v16581)
  t447 = (v16589 >> 0x20)
  t448 = (v16598 >> 0x3c)
  t449 = (v16591 >> (zext<64>(extract<7:0>(v16600)) & 0x3f))
  t450 = (v16607 ^ v16585)
  t451 = (v16616 * v16581)
  t452 = (v16623 ^ v16577)
  t453 = (v16579 << 0x30)
  t454 = (v16634 | v16473)
  t455 = (v16648 * v16627)
  t456 = -(v16650)
  t457 = (v16666 * v16627)
  t458 = (v16672 ^ v16577)
  t459 = (v16674 ^ v16668)
  t460 = (v16688 * v16627)
  t461 = (v16694 - v16690)
  t462 = extract<63:56>(v2048)
  t463 = extract<55:48>(v2048)
  t464 = extract<47:40>(v2048)
  t465 = extract<39:32>(v2048)
  t466 = extract<31:24>(v2048)
  t467 = extract<23:16>(v2048)
  t468 = extract<15:8>(v2048)
  t469 = extract<63:56>(v2050)
  t470 = extract<55:48>(v2050)
  t471 = extract<47:40>(v2050)
  t472 = extract<39:32>(v2050)
  t473 = extract<31:24>(v2050)
  t474 = extract<23:16>(v2050)
  t475 = extract<15:8>(v2050)
  t476 = extract<63:56>(v2054)
  t477 = extract<55:48>(v2054)
  t478 = extract<47:40>(v2054)
  t479 = extract<39:32>(v2054)
  t480 = extract<31:24>(v2054)
  t481 = extract<23:16>(v2054)
  t482 = extract<15:8>(v2054)
  t483 = extract<63:56>(v2058)
  t484 = extract<55:48>(v2058)
  t485 = extract<47:40>(v2058)
  t486 = extract<39:32>(v2058)
  t487 = extract<31:24>(v2058)
  t488 = extract<23:16>(v2058)
  t489 = extract<15:8>(v2058)
  t490 = extract<63:56>(v2056)
  t491 = extract<55:48>(v2056)
  t492 = extract<47:40>(v2056)
  t493 = extract<39:32>(v2056)
  t494 = extract<31:24>(v2056)
  t495 = extract<23:16>(v2056)
  t496 = extract<15:8>(v2056)
  t497 = extract<63:56>(v2051)
  t498 = extract<55:48>(v2051)
  t499 = extract<47:40>(v2051)
  t500 = extract<39:32>(v2051)
  t501 = extract<31:24>(v2051)
  t502 = extract<23:16>(v2051)
  t503 = extract<15:8>(v2051)
  t504 = extract<63:56>(v2053)
  t505 = extract<55:48>(v2053)
  t506 = extract<47:40>(v2053)
  t507 = extract<39:32>(v2053)
  t508 = extract<31:24>(v2053)
  t509 = extract<23:16>(v2053)
  t510 = extract<15:8>(v2053)
  t511 = extract<63:56>(v2055)
  t512 = extract<55:48>(v2055)
  t513 = extract<47:40>(v2055)
  t514 = extract<39:32>(v2055)
  t515 = extract<31:24>(v2055)
  t516 = extract<23:16>(v2055)
  t517 = extract<15:8>(v2055)
  t518 = extract<63:56>(v2057)
  t519 = extract<55:48>(v2057)
  t520 = extract<47:40>(v2057)
  t521 = extract<39:32>(v2057)
  t522 = extract<31:24>(v2057)
  t523 = extract<23:16>(v2057)
  t524 = extract<15:8>(v2057)
  t525 = extract<63:56>(v2403)
  t526 = extract<55:48>(v2403)
  t527 = extract<47:40>(v2403)
  t528 = extract<39:32>(v2403)
  t529 = extract<31:24>(v2403)
  t530 = extract<23:16>(v2403)
  t531 = extract<15:8>(v2403)
  t532 = extract<63:56>(v2059)
  t533 = extract<55:48>(v2059)
  t534 = extract<47:40>(v2059)
  t535 = extract<39:32>(v2059)
  t536 = extract<31:24>(v2059)
  t537 = extract<23:16>(v2059)
  t538 = extract<15:8>(v2059)
  t539 = extract<63:56>(v2049)
  t540 = extract<55:48>(v2049)
  t541 = extract<47:40>(v2049)
  t542 = extract<39:32>(v2049)
  t543 = extract<31:24>(v2049)
  t544 = extract<23:16>(v2049)
  t545 = extract<15:8>(v2049)
  t546 = extract<63:56>(v3081)
  t547 = extract<55:48>(v3081)
  t548 = extract<47:40>(v3081)
  t549 = extract<39:32>(v3081)
  t550 = extract<31:24>(v3081)
  t551 = extract<23:16>(v3081)
  t552 = extract<15:8>(v3081)
  t553 = extract<63:56>(v3120)
  t554 = extract<55:48>(v3120)
  t555 = extract<47:40>(v3120)
  t556 = extract<39:32>(v3120)
  t557 = extract<31:24>(v3120)
  t558 = extract<23:16>(v3120)
  t559 = extract<15:8>(v3120)
  t560 = extract<63:56>(v3133)
  t561 = extract<55:48>(v3133)
  t562 = extract<47:40>(v3133)
  t563 = extract<39:32>(v3133)
  t564 = extract<31:24>(v3133)
  t565 = extract<23:16>(v3133)
  t566 = extract<15:8>(v3133)
  t567 = extract<63:56>(v3146)
  t568 = extract<55:48>(v3146)
  t569 = extract<47:40>(v3146)
  t570 = extract<39:32>(v3146)
  t571 = extract<31:24>(v3146)
  t572 = extract<23:16>(v3146)
  t573 = extract<15:8>(v3146)
  t574 = extract<63:56>(v3185)
  t575 = extract<55:48>(v3185)
  t576 = extract<47:40>(v3185)
  t577 = extract<39:32>(v3185)
  t578 = extract<31:24>(v3185)
  t579 = extract<23:16>(v3185)
  t580 = extract<15:8>(v3185)
  t581 = extract<63:56>(v3202)
  t582 = extract<55:48>(v3202)
  t583 = extract<47:40>(v3202)
  t584 = extract<39:32>(v3202)
  t585 = extract<31:24>(v3202)
  t586 = extract<23:16>(v3202)
  t587 = extract<15:8>(v3202)
  t588 = extract<63:56>(v3215)
  t589 = extract<55:48>(v3215)
  t590 = extract<47:40>(v3215)
  t591 = extract<39:32>(v3215)
  t592 = extract<31:24>(v3215)
  t593 = extract<23:16>(v3215)
  t594 = extract<15:8>(v3215)
  t595 = extract<63:56>(v3228)
  t596 = extract<55:48>(v3228)
  t597 = extract<47:40>(v3228)
  t598 = extract<39:32>(v3228)
  t599 = extract<31:24>(v3228)
  t600 = extract<23:16>(v3228)
  t601 = extract<15:8>(v3228)
  t602 = extract<63:56>(v3241)
  t603 = extract<55:48>(v3241)
  t604 = extract<47:40>(v3241)
  t605 = extract<39:32>(v3241)
  t606 = extract<31:24>(v3241)
  t607 = extract<23:16>(v3241)
  t608 = extract<15:8>(v3241)
  t609 = extract<63:56>(v3280)
  t610 = extract<55:48>(v3280)
  t611 = extract<47:40>(v3280)
  t612 = extract<39:32>(v3280)
  t613 = extract<31:24>(v3280)
  t614 = extract<23:16>(v3280)
  t615 = extract<15:8>(v3280)
  t616 = extract<63:56>(v3200)
  t617 = extract<55:48>(v3200)
  t618 = extract<47:40>(v3200)
  t619 = extract<39:32>(v3200)
  t620 = extract<31:24>(v3200)
  t621 = extract<23:16>(v3200)
  t622 = extract<15:8>(v3200)
  t623 = extract<63:56>(v3823)
  t624 = extract<55:48>(v3823)
  t625 = extract<47:40>(v3823)
  t626 = extract<39:32>(v3823)
  t627 = extract<31:24>(v3823)
  t628 = extract<23:16>(v3823)
  t629 = extract<15:8>(v3823)
  t630 = extract<63:56>(v5752)
  t631 = extract<55:48>(v5752)
  t632 = extract<47:40>(v5752)
  t633 = extract<39:32>(v5752)
  t634 = extract<31:24>(v5752)
  t635 = extract<23:16>(v5752)
  t636 = extract<15:8>(v5752)
  t637 = extract<63:56>(v6081)
  t638 = extract<55:48>(v6081)
  t639 = extract<47:40>(v6081)
  t640 = extract<39:32>(v6081)
  t641 = extract<31:24>(v6081)
  t642 = extract<23:16>(v6081)
  t643 = extract<15:8>(v6081)
  t644 = (extract<31:0>(v6552) & 0x9bcce8d)
  t645 = (v6536 - v6489)
  t646 = (extract<31:0>(v6545) + zext<?>(v6569))
  t647 = (v6536 - v6584)
  t648 = (v6575 - (v6559 + zext<?>(v6593)))
  t649 = (v6599 + 0x4de6746)
  t650 = extract<63:56>(v6641)
  t651 = extract<55:48>(v6641)
  t652 = extract<47:40>(v6641)
  t653 = extract<39:32>(v6641)
  t654 = extract<31:24>(v6641)
  t655 = extract<23:16>(v6641)
  t656 = extract<15:8>(v6641)
  t657 = extract<63:56>(v6801)
  t658 = extract<55:48>(v6801)
  t659 = extract<47:40>(v6801)
  t660 = extract<39:32>(v6801)
  t661 = extract<31:24>(v6801)
  t662 = extract<23:16>(v6801)
  t663 = extract<15:8>(v6801)
  t664 = extract<63:56>(v6927)
  t665 = extract<55:48>(v6927)
  t666 = extract<47:40>(v6927)
  t667 = extract<39:32>(v6927)
  t668 = extract<31:24>(v6927)
  t669 = extract<23:16>(v6927)
  t670 = extract<15:8>(v6927)
  t671 = extract<63:56>(v6991)
  t672 = extract<55:48>(v6991)
  t673 = extract<47:40>(v6991)
  t674 = extract<39:32>(v6991)
  t675 = extract<31:24>(v6991)
  t676 = extract<23:16>(v6991)
  t677 = extract<15:8>(v6991)
  t678 = extract<31:0>(v7166)
  t679 = (v7175 | 0xfff)
  t680 = (v7192 - v7190)
  t681 = (extract<31:0>(v7214) + extract<31:0>(v7166))
  t682 = (v7192 - v7227)
  t683 = (v7216 - (v7178 + zext<?>(v7236)))
  t684 = (v7242 + 0xfff)
  t685 = extract<31:0>(v7295)
  t686 = extract<63:56>(v7356)
  t687 = extract<55:48>(v7356)
  t688 = extract<47:40>(v7356)
  t689 = extract<39:32>(v7356)
  t690 = extract<31:24>(v7356)
  t691 = extract<23:16>(v7356)
  t692 = extract<15:8>(v7356)
  t693 = extract<63:56>(v7371)
  t694 = extract<55:48>(v7371)
  t695 = extract<47:40>(v7371)
  t696 = extract<39:32>(v7371)
  t697 = extract<31:24>(v7371)
  t698 = extract<23:16>(v7371)
  t699 = extract<15:8>(v7371)
  t700 = (v7311 & 0x7ffffff)
  t701 = extract<31:0>(v7436)
  t702 = -(v7401)
  t703 = extract<31:0>(v7486)
  t704 = (v7443 + extract<31:0>(v7469))
  t705 = (v7498 & 0x7ffffff)
  t706 = (v7498 - v7446)
  t707 = (v7517 - v7488)
  t708 = (0x7ffffff & v7526)
  t709 = extract<31:0>(v7566)
  t710 = -(v7509)
  t711 = (extract<31:0>(v7436) + extract<31:0>(v7469))
  t712 = (v7600 & 0x7ffffff)
  t713 = (extract<31:0>(v7623) & extract<31:0>(v7469))
  t714 = (v7625 | extract<31:0>(v7598))
  t715 = (v7535 - v7509)
  t716 = extract<63:56>(v7671)
  t717 = extract<55:48>(v7671)
  t718 = extract<47:40>(v7671)
  t719 = extract<39:32>(v7671)
  t720 = extract<31:24>(v7671)
  t721 = extract<23:16>(v7671)
  t722 = extract<15:8>(v7671)
  t723 = extract<63:56>(v7710)
  t724 = extract<55:48>(v7710)
  t725 = extract<47:40>(v7710)
  t726 = extract<39:32>(v7710)
  t727 = extract<31:24>(v7710)
  t728 = extract<23:16>(v7710)
  t729 = extract<15:8>(v7710)
  t730 = extract<63:56>(v7723)
  t731 = extract<55:48>(v7723)
  t732 = extract<47:40>(v7723)
  t733 = extract<39:32>(v7723)
  t734 = extract<31:24>(v7723)
  t735 = extract<23:16>(v7723)
  t736 = extract<15:8>(v7723)
  t737 = extract<63:56>(v7736)
  t738 = extract<55:48>(v7736)
  t739 = extract<47:40>(v7736)
  t740 = extract<39:32>(v7736)
  t741 = extract<31:24>(v7736)
  t742 = extract<23:16>(v7736)
  t743 = extract<15:8>(v7736)
  t744 = (v7446 + v7792)
  t745 = -(v7795)
  t746 = (v7804 & 0x7ffffff)
  t747 = (extract<31:0>(v7827) & v7792)
  t748 = (v7829 | extract<31:0>(v7790))
  t749 = (v7837 + v7575)
  t750 = (v7854 + v7633)
  t751 = (v7863 - v7845)
  t752 = extract<63:56>(v7968)
  t753 = extract<55:48>(v7968)
  t754 = extract<47:40>(v7968)
  t755 = extract<39:32>(v7968)
  t756 = extract<31:24>(v7968)
  t757 = extract<23:16>(v7968)
  t758 = extract<15:8>(v7968)
  t759 = extract<63:56>(v8333)
  t760 = extract<55:48>(v8333)
  t761 = extract<47:40>(v8333)
  t762 = extract<39:32>(v8333)
  t763 = extract<31:24>(v8333)
  t764 = extract<23:16>(v8333)
  t765 = extract<15:8>(v8333)
  t766 = extract<63:56>(v8398)
  t767 = extract<55:48>(v8398)
  t768 = extract<47:40>(v8398)
  t769 = extract<39:32>(v8398)
  t770 = extract<31:24>(v8398)
  t771 = extract<23:16>(v8398)
  t772 = extract<15:8>(v8398)
  t773 = extract<63:56>(v8510)
  t774 = extract<55:48>(v8510)
  t775 = extract<47:40>(v8510)
  t776 = extract<39:32>(v8510)
  t777 = extract<31:24>(v8510)
  t778 = extract<23:16>(v8510)
  t779 = extract<15:8>(v8510)
  t780 = extract<63:56>(v8534)
  t781 = extract<55:48>(v8534)
  t782 = extract<47:40>(v8534)
  t783 = extract<39:32>(v8534)
  t784 = extract<31:24>(v8534)
  t785 = extract<23:16>(v8534)
  t786 = extract<15:8>(v8534)
  t787 = extract<63:56>(v8939)
  t788 = extract<55:48>(v8939)
  t789 = extract<47:40>(v8939)
  t790 = extract<39:32>(v8939)
  t791 = extract<31:24>(v8939)
  t792 = extract<23:16>(v8939)
  t793 = extract<15:8>(v8939)
  t794 = extract<63:56>(v9594)
  t795 = extract<55:48>(v9594)
  t796 = extract<47:40>(v9594)
  t797 = extract<39:32>(v9594)
  t798 = extract<31:24>(v9594)
  t799 = extract<23:16>(v9594)
  t800 = extract<15:8>(v9594)
  t801 = extract<63:56>(v9910)
  t802 = extract<55:48>(v9910)
  t803 = extract<47:40>(v9910)
  t804 = extract<39:32>(v9910)
  t805 = extract<31:24>(v9910)
  t806 = extract<23:16>(v9910)
  t807 = extract<15:8>(v9910)
  t808 = extract<63:56>(v9949)
  t809 = extract<55:48>(v9949)
  t810 = extract<47:40>(v9949)
  t811 = extract<39:32>(v9949)
  t812 = extract<31:24>(v9949)
  t813 = extract<23:16>(v9949)
  t814 = extract<15:8>(v9949)
  t815 = extract<63:56>(v9962)
  t816 = extract<55:48>(v9962)
  t817 = extract<47:40>(v9962)
  t818 = extract<39:32>(v9962)
  t819 = extract<31:24>(v9962)
  t820 = extract<23:16>(v9962)
  t821 = extract<15:8>(v9962)
  t822 = extract<63:56>(v9975)
  t823 = extract<55:48>(v9975)
  t824 = extract<47:40>(v9975)
  t825 = extract<39:32>(v9975)
  t826 = extract<31:24>(v9975)
  t827 = extract<23:16>(v9975)
  t828 = extract<15:8>(v9975)
  t829 = extract<63:56>(v10014)
  t830 = extract<55:48>(v10014)
  t831 = extract<47:40>(v10014)
  t832 = extract<39:32>(v10014)
  t833 = extract<31:24>(v10014)
  t834 = extract<23:16>(v10014)
  t835 = extract<15:8>(v10014)
  t836 = extract<63:56>(v10031)
  t837 = extract<55:48>(v10031)
  t838 = extract<47:40>(v10031)
  t839 = extract<39:32>(v10031)
  t840 = extract<31:24>(v10031)
  t841 = extract<23:16>(v10031)
  t842 = extract<15:8>(v10031)
  t843 = extract<63:56>(v10044)
  t844 = extract<55:48>(v10044)
  t845 = extract<47:40>(v10044)
  t846 = extract<39:32>(v10044)
  t847 = extract<31:24>(v10044)
  t848 = extract<23:16>(v10044)
  t849 = extract<15:8>(v10044)
  t850 = extract<63:56>(v10057)
  t851 = extract<55:48>(v10057)
  t852 = extract<47:40>(v10057)
  t853 = extract<39:32>(v10057)
  t854 = extract<31:24>(v10057)
  t855 = extract<23:16>(v10057)
  t856 = extract<15:8>(v10057)
  t857 = extract<63:56>(v10070)
  t858 = extract<55:48>(v10070)
  t859 = extract<47:40>(v10070)
  t860 = extract<39:32>(v10070)
  t861 = extract<31:24>(v10070)
  t862 = extract<23:16>(v10070)
  t863 = extract<15:8>(v10070)
  t864 = extract<63:56>(v10109)
  t865 = extract<55:48>(v10109)
  t866 = extract<47:40>(v10109)
  t867 = extract<39:32>(v10109)
  t868 = extract<31:24>(v10109)
  t869 = extract<23:16>(v10109)
  t870 = extract<15:8>(v10109)
  t871 = extract<63:56>(v10029)
  t872 = extract<55:48>(v10029)
  t873 = extract<47:40>(v10029)
  t874 = extract<39:32>(v10029)
  t875 = extract<31:24>(v10029)
  t876 = extract<23:16>(v10029)
  t877 = extract<15:8>(v10029)
  t878 = extract<63:56>(v10652)
  t879 = extract<55:48>(v10652)
  t880 = extract<47:40>(v10652)
  t881 = extract<39:32>(v10652)
  t882 = extract<31:24>(v10652)
  t883 = extract<23:16>(v10652)
  t884 = extract<15:8>(v10652)
  t885 = extract<63:56>(v12581)
  t886 = extract<55:48>(v12581)
  t887 = extract<47:40>(v12581)
  t888 = extract<39:32>(v12581)
  t889 = extract<31:24>(v12581)
  t890 = extract<23:16>(v12581)
  t891 = extract<15:8>(v12581)
  t892 = (extract<31:0>(v12530) & 0x1)
  t893 = extract<63:56>(v12681)
  t894 = extract<55:48>(v12681)
  t895 = extract<47:40>(v12681)
  t896 = extract<39:32>(v12681)
  t897 = extract<31:24>(v12681)
  t898 = extract<23:16>(v12681)
  t899 = extract<15:8>(v12681)
  t900 = extract<63:56>(v12911)
  t901 = extract<55:48>(v12911)
  t902 = extract<47:40>(v12911)
  t903 = extract<39:32>(v12911)
  t904 = extract<31:24>(v12911)
  t905 = extract<23:16>(v12911)
  t906 = extract<15:8>(v12911)
  t907 = (0x1 | v12657)
  t908 = extract<63:56>(v13226)
  t909 = extract<55:48>(v13226)
  t910 = extract<47:40>(v13226)
  t911 = extract<39:32>(v13226)
  t912 = extract<31:24>(v13216)
  t913 = extract<23:16>(v13216)
  t914 = extract<15:8>(v13216)
  t915 = (extract<31:0>(v13383) & 0x9bcce8d)
  t916 = (v13367 - v13320)
  t917 = (extract<31:0>(v13376) + zext<?>(v13400))
  t918 = (v13367 - v13415)
  t919 = (v13406 - (v13390 + zext<?>(v13424)))
  t920 = (v13430 + 0x4de6746)
  t921 = extract<63:56>(v13472)
  t922 = extract<55:48>(v13472)
  t923 = extract<47:40>(v13472)
  t924 = extract<39:32>(v13472)
  t925 = extract<31:24>(v13472)
  t926 = extract<23:16>(v13472)
  t927 = extract<15:8>(v13472)
  t928 = extract<63:56>(v12909)
  t929 = extract<55:48>(v12909)
  t930 = extract<47:40>(v12909)
  t931 = extract<39:32>(v12909)
  t932 = extract<31:24>(v12657)
  t933 = extract<23:16>(v12657)
  t934 = extract<15:8>(v12657)
  t935 = extract<63:56>(v13632)
  t936 = extract<55:48>(v13632)
  t937 = extract<47:40>(v13632)
  t938 = extract<39:32>(v13632)
  t939 = extract<31:24>(v13632)
  t940 = extract<23:16>(v13632)
  t941 = extract<15:8>(v13632)
  t942 = extract<63:56>(v13736)
  t943 = extract<55:48>(v13736)
  t944 = extract<47:40>(v13736)
  t945 = extract<39:32>(v13736)
  t946 = extract<31:24>(v13736)
  t947 = extract<23:16>(v13736)
  t948 = extract<15:8>(v13736)
  t949 = extract<63:56>(v13758)
  t950 = extract<55:48>(v13758)
  t951 = extract<47:40>(v13758)
  t952 = extract<39:32>(v13758)
  t953 = extract<31:24>(v13758)
  t954 = extract<23:16>(v13758)
  t955 = extract<15:8>(v13758)
  t956 = extract<63:56>(v13788)
  t957 = extract<55:48>(v13788)
  t958 = extract<47:40>(v13788)
  t959 = extract<39:32>(v13788)
  t960 = extract<31:24>(v13788)
  t961 = extract<23:16>(v13788)
  t962 = extract<15:8>(v13788)
  t963 = extract<63:56>(v13822)
  t964 = extract<55:48>(v13822)
  t965 = extract<47:40>(v13822)
  t966 = extract<39:32>(v13822)
  t967 = extract<31:24>(v13822)
  t968 = extract<23:16>(v13822)
  t969 = extract<15:8>(v13822)
  t970 = extract<63:56>(v13847)
  t971 = extract<55:48>(v13847)
  t972 = extract<47:40>(v13847)
  t973 = extract<39:32>(v13847)
  t974 = extract<31:24>(v13847)
  t975 = extract<23:16>(v13847)
  t976 = extract<15:8>(v13847)
  t977 = extract<31:0>(v13997)
  t978 = (v14006 | 0xfff)
  t979 = (v14023 - v14021)
  t980 = (extract<31:0>(v14045) + extract<31:0>(v13997))
  t981 = (v14023 - v14058)
  t982 = (v14047 - (v14009 + zext<?>(v14067)))
  t983 = (v14073 + 0xfff)
  t984 = extract<31:0>(v14126)
  t985 = extract<63:56>(v14187)
  t986 = extract<55:48>(v14187)
  t987 = extract<47:40>(v14187)
  t988 = extract<39:32>(v14187)
  t989 = extract<31:24>(v14187)
  t990 = extract<23:16>(v14187)
  t991 = extract<15:8>(v14187)
  t992 = extract<63:56>(v14202)
  t993 = extract<55:48>(v14202)
  t994 = extract<47:40>(v14202)
  t995 = extract<39:32>(v14202)
  t996 = extract<31:24>(v14202)
  t997 = extract<23:16>(v14202)
  t998 = extract<15:8>(v14202)
  t999 = (v14142 & 0x7ffffff)
  t1000 = extract<31:0>(v14267)
  t1001 = -(v14232)
  t1002 = extract<31:0>(v14317)
  t1003 = (v14274 + extract<31:0>(v14300))
  t1004 = (v14329 & 0x7ffffff)
  t1005 = (v14329 - v14277)
  t1006 = (v14348 - v14319)
  t1007 = (0x7ffffff & v14357)
  t1008 = extract<31:0>(v14397)
  t1009 = -(v14340)
  t1010 = (extract<31:0>(v14267) + extract<31:0>(v14300))
  t1011 = (v14431 & 0x7ffffff)
  t1012 = (extract<31:0>(v14454) & extract<31:0>(v14300))
  t1013 = (v14456 | extract<31:0>(v14429))
  t1014 = (v14366 - v14340)
  t1015 = extract<63:56>(v14489)
  t1016 = extract<55:48>(v14489)
  t1017 = extract<47:40>(v14489)
  t1018 = extract<39:32>(v14489)
  t1019 = extract<31:24>(v14489)
  t1020 = extract<23:16>(v14489)
  t1021 = extract<15:8>(v14489)
  t1022 = extract<63:56>(v14502)
  t1023 = extract<55:48>(v14502)
  t1024 = extract<47:40>(v14502)
  t1025 = extract<39:32>(v14502)
  t1026 = extract<31:24>(v14502)
  t1027 = extract<23:16>(v14502)
  t1028 = extract<15:8>(v14502)
  t1029 = extract<63:56>(v14541)
  t1030 = extract<55:48>(v14541)
  t1031 = extract<47:40>(v14541)
  t1032 = extract<39:32>(v14541)
  t1033 = extract<31:24>(v14541)
  t1034 = extract<23:16>(v14541)
  t1035 = extract<15:8>(v14541)
  t1036 = extract<63:56>(v14554)
  t1037 = extract<55:48>(v14554)
  t1038 = extract<47:40>(v14554)
  t1039 = extract<39:32>(v14554)
  t1040 = extract<31:24>(v14554)
  t1041 = extract<23:16>(v14554)
  t1042 = extract<15:8>(v14554)
  t1043 = extract<63:56>(v14567)
  t1044 = extract<55:48>(v14567)
  t1045 = extract<47:40>(v14567)
  t1046 = extract<39:32>(v14567)
  t1047 = extract<31:24>(v14567)
  t1048 = extract<23:16>(v14567)
  t1049 = extract<15:8>(v14567)
  t1050 = extract<63:56>(v14580)
  t1051 = extract<55:48>(v14580)
  t1052 = extract<47:40>(v14580)
  t1053 = extract<39:32>(v14580)
  t1054 = extract<31:24>(v14580)
  t1055 = extract<23:16>(v14580)
  t1056 = extract<15:8>(v14580)
  t1057 = (v14277 + v14623)
  t1058 = -(v14626)
  t1059 = (v14635 & 0x7ffffff)
  t1060 = (extract<31:0>(v14658) & v14623)
  t1061 = (v14660 | extract<31:0>(v14621))
  t1062 = (v14668 + v14406)
  t1063 = (v14685 + v14464)
  t1064 = (v14694 - v14676)
  t1065 = extract<63:56>(v14799)
  t1066 = extract<55:48>(v14799)
  t1067 = extract<47:40>(v14799)
  t1068 = extract<39:32>(v14799)
  t1069 = extract<31:24>(v14799)
  t1070 = extract<23:16>(v14799)
  t1071 = extract<15:8>(v14799)
  t1072 = extract<63:56>(v15164)
  t1073 = extract<55:48>(v15164)
  t1074 = extract<47:40>(v15164)
  t1075 = extract<39:32>(v15164)
  t1076 = extract<31:24>(v15164)
  t1077 = extract<23:16>(v15164)
  t1078 = extract<15:8>(v15164)
  t1079 = extract<63:56>(v15229)
  t1080 = extract<55:48>(v15229)
  t1081 = extract<47:40>(v15229)
  t1082 = extract<39:32>(v15229)
  t1083 = extract<31:24>(v15229)
  t1084 = extract<23:16>(v15229)
  t1085 = extract<15:8>(v15229)
  t1086 = extract<63:56>(v15341)
  t1087 = extract<55:48>(v15341)
  t1088 = extract<47:40>(v15341)
  t1089 = extract<39:32>(v15341)
  t1090 = extract<31:24>(v15341)
  t1091 = extract<23:16>(v15341)
  t1092 = extract<15:8>(v15341)
  t1093 = extract<63:56>(v15365)
  t1094 = extract<55:48>(v15365)
  t1095 = extract<47:40>(v15365)
  t1096 = extract<39:32>(v15365)
  t1097 = extract<31:24>(v15365)
  t1098 = extract<23:16>(v15365)
  t1099 = extract<15:8>(v15365)
  t1100 = extract<63:56>(v15770)
  t1101 = extract<55:48>(v15770)
  t1102 = extract<47:40>(v15770)
  t1103 = extract<39:32>(v15770)
  t1104 = extract<31:24>(v15770)
  t1105 = extract<23:16>(v15770)
  t1106 = extract<15:8>(v15770)
  t1107 = extract<63:56>(v16216)
  t1108 = extract<55:48>(v16216)
  t1109 = extract<47:40>(v16216)
  t1110 = extract<39:32>(v16216)
  t1111 = extract<31:24>(v16216)
  t1112 = extract<23:16>(v16216)
  t1113 = extract<15:8>(v16216)
  t1114 = extract<63:56>(v16455)
  t1115 = extract<55:48>(v16455)
  t1116 = extract<47:40>(v16455)
  t1117 = extract<39:32>(v16455)
  t1118 = extract<31:24>(v16455)
  t1119 = extract<23:16>(v16455)
  t1120 = extract<15:8>(v16455)
  t1121 = extract<63:56>(v16463)
  t1122 = extract<55:48>(v16463)
  t1123 = extract<47:40>(v16463)
  t1124 = extract<39:32>(v16463)
  t1125 = extract<31:24>(v16463)
  t1126 = extract<23:16>(v16463)
  t1127 = extract<15:8>(v16463)
  t1128 = extract<63:56>(v16495)
  t1129 = extract<55:48>(v16495)
  t1130 = extract<47:40>(v16495)
  t1131 = extract<39:32>(v16495)
  t1132 = extract<31:24>(v16495)
  t1133 = extract<23:16>(v16495)
  t1134 = extract<15:8>(v16495)
  t1135 = extract<63:56>(v16493)
  t1136 = extract<55:48>(v16493)
  t1137 = extract<47:40>(v16493)
  t1138 = extract<39:32>(v16493)
  t1139 = extract<31:24>(v16493)
  t1140 = extract<23:16>(v16493)
  t1141 = extract<15:8>(v16493)
  t1142 = extract<7:0>(v16641)
  t1143 = (0x2 * extract<7:0>(v16641))
  t1144 = (0x3 * extract<7:0>(v16641))
  t1145 = (0x4 * extract<7:0>(v16641))
  t1146 = (0x5 * extract<7:0>(v16641))
  t1147 = (0x6 * extract<7:0>(v16641))
  t1148 = (0x7 * extract<7:0>(v16641))
  t1149 = (0x8 * extract<7:0>(v16641))
  t1150 = (0x9 * extract<7:0>(v16641))
  t1151 = (0xa * extract<7:0>(v16641))
  t1152 = (0xb * extract<7:0>(v16641))
  t1153 = (0xc * extract<7:0>(v16641))
  t1154 = (0xd * extract<7:0>(v16641))
  t1155 = (0xe * extract<7:0>(v16641))
  t1156 = (0xf * extract<7:0>(v16641))
  t1157 = (0x10 * extract<7:0>(v16641))
  t1158 = (0x11 * extract<7:0>(v16641))
  t1159 = (0x12 * extract<7:0>(v16641))
  t1160 = (0x13 * extract<7:0>(v16641))
  t1161 = (0x14 * extract<7:0>(v16641))
  t1162 = (0x15 * extract<7:0>(v16641))
  t1163 = (0x16 * extract<7:0>(v16641))
  t1164 = (0x17 * extract<7:0>(v16641))
  t1165 = (0x18 * extract<7:0>(v16641))
  t1166 = (0x19 * extract<7:0>(v16641))
  t1167 = (0x1a * extract<7:0>(v16641))
  t1168 = (0x1b * extract<7:0>(v16641))
  t1169 = (0x1c * extract<7:0>(v16641))
  t1170 = (0x1d * extract<7:0>(v16641))
  t1171 = (0x1e * extract<7:0>(v16641))
  t1172 = (0x1f * extract<7:0>(v16641))
  t1173 = (0x20 * extract<7:0>(v16641))
  t1174 = (0x21 * extract<7:0>(v16641))
  t1175 = (0x22 * extract<7:0>(v16641))
  t1176 = (0x23 * extract<7:0>(v16641))
  t1177 = (0x24 * extract<7:0>(v16641))
  t1178 = (0x25 * extract<7:0>(v16641))
  t1179 = (0x26 * extract<7:0>(v16641))
  t1180 = (0x27 * extract<7:0>(v16641))
  t1181 = (0x28 * extract<7:0>(v16641))
  t1182 = (0x29 * extract<7:0>(v16641))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142419710: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1420cfed0: mov rbp, rsp
    rbp = v2770;

    // 0x1420cfeda: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x1420cfee2: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1420cff1c: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1420cff2b: mov rcx, r11
    rcx = v2792;

    // 0x1420cff31: mov rsi, rcx
    rsi = v2853;

    // 0x1420cff4e: imul rdx, r15
    rdx = v2883;

    // 0x1420cff65: mov rbx, rdi
    rbx = v2912;

    // 0x1420cff75: mov rsi, r8
    rsi = v2838;

    // 0x1420cff95: mov r14, rbx
    r14 = v2914;

    // 0x1420cff9e: add rax, r8
    rax = v2983;

    // 0x1420cffbb: mov rbx, r9
    rbx = v2794;

    // 0x1420cffd1: imul rdi, r15
    rdi = v3037;

    // 0x1420cffe9: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x1420cfff4: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x1420d000f: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x1420d001b: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x1420d0024: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x1420d0051: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x1420d0060: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x1420d0068: mov r9, qword ptr [r12 + 0xf8]
    r9 = v2053;

    // 0x1420d0070: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x1420d007f: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x1420d008e: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x1420d009d: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x1420d00ca: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x1420d011c: add rax, r9
    rax = t1;

    // 0x1420d0126: add rax, rcx
    rax = t2;

    // 0x1420d0129: sub rax, rdi
    rax = t3;

    // 0x1420d0136: add rcx, rax
    rcx = t4;

    // 0x1420d0149: imul rcx, r10
    rcx = v3388;

    // 0x1420d0153: sub rax, rcx
    rax = t5;

    // 0x1420d0160: add rsi, rax
    rsi = t6;

    // 0x1420d0169: add rdx, rcx
    rdx = t7;

    // 0x1420d0170: add rdx, rsi
    rdx = v3467;

    // 0x1420d01c1: add rcx, r9
    rcx = t8;

    // 0x1420d01c4: sub rdx, rcx
    rdx = t9;

    // 0x1420d01c7: add rax, rdx
    rax = t10;

    // 0x1420d01d1: mov rdx, rdi
    rdx = v3489;

    // 0x1420d0201: add r9, rsi
    r9 = v3593;

    // 0x1420d0215: mov rsi, r9
    rsi = v3612;

    // 0x1420d0225: add r8, r9
    r8 = v3642;

    // 0x1420d022f: imul rax, r15
    rax = v3563;

    // 0x1420d0241: lea rdx, [rcx + rax]
    rdx = t11;

    // 0x1420d0245: sub r8, rdx
    r8 = t12;

    // 0x1420d0252: add rdi, r8
    rdi = t13;

    // 0x1420d0259: add rdi, r9
    rdi = t14;

    // 0x1420d025c: mov rsi, r11
    rsi = v2792;

    // 0x1420d025f: sub rsi, rcx
    rsi = t15;

    // 0x1420d026f: add rsi, rcx
    rsi = t16;

    // 0x1420d0272: sub rsi, rax
    rsi = t17;

    // 0x1420d0279: imul rdi, r10
    rdi = v3724;

    // 0x1420d027d: sub rsi, rdi
    rsi = t18;

    // 0x1420d028a: add rax, rsi
    rax = t19;

    // 0x1420d028d: add rdi, rdx
    rdi = t20;

    // 0x1420d0298: add rdi, rax
    rdi = v3800;

    // 0x1420d029f: mov rax, qword ptr [rbp - 0x120]
    rax = v2838;

    // 0x1420d02a6: sub rax, r13
    rax = v3842;

    // 0x1420d02c6: imul rdx, r15
    rdx = v3871;

    // 0x1420d02fd: lea rax, [rdx + r13]
    rax = v3879;

    // 0x1420d0301: imul rsi, r10
    rsi = v3910;

    // 0x1420d031c: add rdx, rax
    rdx = v3949;

    // 0x1420d0330: mov rdx, r13
    rdx = v3198;

    // 0x1420d0333: xor rdx, rax
    rdx = v3998;

    // 0x1420d033a: mov rcx, rdx
    rcx = v4009;

    // 0x1420d0341: mov rsi, rdx
    rsi = v4009;

    // 0x1420d034e: mov rdi, rsi
    rdi = v4038;

    // 0x1420d035b: mov r8, r13
    r8 = v3198;

    // 0x1420d035e: xor r8, rsi
    r8 = v4047;

    // 0x1420d0365: mov rcx, r8
    rcx = v4058;

    // 0x1420d036c: mov rdx, r8
    rdx = v4058;

    // 0x1420d038b: mov rsi, r13
    rsi = v3198;

    // 0x1420d038e: xor rsi, rax
    rsi = v4102;

    // 0x1420d0395: mov rcx, rsi
    rcx = v4113;

    // 0x1420d039c: mov r8, rsi
    r8 = v4113;

    // 0x1420d03e6: mov r8, r13
    r8 = v3198;

    // 0x1420d03e9: xor r8, rsi
    r8 = v4204;

    // 0x1420d03f0: mov rcx, r8
    rcx = v4215;

    // 0x1420d03f7: mov r9, r8
    r9 = v4215;

    // 0x1420d041e: mov r9, rsi
    r9 = v4279;

    // 0x1420d042f: mov r8, r13
    r8 = v3198;

    // 0x1420d0432: xor r8, rsi
    r8 = v4294;

    // 0x1420d0439: mov rcx, r8
    rcx = v4305;

    // 0x1420d0440: mov r10, r8
    r10 = v4305;

    // 0x1420d047e: mov r15, qword ptr [rbp - 0xc0]
    r15 = v3489;

    // 0x1420d0485: mov r10, r15
    r10 = v4391;

    // 0x1420d0488: xor r10, rdx
    r10 = v4389;

    // 0x1420d048f: mov rcx, r10
    rcx = v4402;

    // 0x1420d0496: mov rsi, r10
    rsi = v4402;

    // 0x1420d04b1: mov r11, r15
    r11 = v4391;

    // 0x1420d04b4: xor r11, r10
    r11 = v4442;

    // 0x1420d04bb: mov rcx, r11
    rcx = v4453;

    // 0x1420d04c2: mov rdx, r11
    rdx = v4453;

    // 0x1420d04e3: mov r9, rcx
    r9 = v4502;

    // 0x1420d04f4: mov r10, r15
    r10 = v4391;

    // 0x1420d04f7: xor r10, rsi
    r10 = v4522;

    // 0x1420d04fe: mov rcx, r10
    rcx = v4533;

    // 0x1420d0505: mov r14, r10
    r14 = v4533;

    // 0x1420d0544: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2836;

    // 0x1420d055b: sub r14, rax
    r14 = v4657;

    // 0x1420d055e: imul r14, rcx
    r14 = v4659;

    // 0x1420d0562: mov rcx, r9
    rcx = v4509;

    // 0x1420d0576: mov r10, r15
    r10 = v4391;

    // 0x1420d0579: mov r9, r15
    r9 = v4391;

    // 0x1420d057c: xor r10, r8
    r10 = v4682;

    // 0x1420d0583: mov rcx, r10
    rcx = v4695;

    // 0x1420d058a: mov r15, r10
    r15 = v4695;

    // 0x1420d05c4: mov r11, rdi
    r11 = v4775;

    // 0x1420d05d8: mov r8, r9
    r8 = v4686;

    // 0x1420d05db: xor r8, rsi
    r8 = v4795;

    // 0x1420d05e2: mov rcx, r8
    rcx = v4806;

    // 0x1420d05e9: mov rdi, r8
    rdi = v4806;

    // 0x1420d0604: add r14, rax
    r14 = v4667;

    // 0x1420d0607: mov rax, rdi
    rax = v4846;

    // 0x1420d0624: mov rsi, r13
    rsi = v3198;

    // 0x1420d0627: xor rsi, rax
    rsi = v4892;

    // 0x1420d062e: mov rcx, rsi
    rcx = v4903;

    // 0x1420d0635: mov r8, rsi
    r8 = v4903;

    // 0x1420d0643: add r10, r14
    r10 = v4864;

    // 0x1420d0657: mov rsi, r13
    rsi = v3198;

    // 0x1420d065a: xor rsi, rax
    rsi = v4955;

    // 0x1420d0661: mov rcx, rsi
    rcx = v4966;

    // 0x1420d0668: mov r14, rsi
    r14 = v4966;

    // 0x1420d067b: mov r9, qword ptr [rbp - 0x30]
    r9 = v3066;

    // 0x1420d0699: imul r11, rax
    r11 = v5019;

    // 0x1420d06bb: mov r14, r13
    r14 = v3198;

    // 0x1420d06be: xor r14, rax
    r14 = v5065;

    // 0x1420d06c5: mov rcx, r14
    rcx = v5076;

    // 0x1420d06d3: mov r12, r14
    r12 = v5076;

    // 0x1420d0706: mov r14, r13
    r14 = v3198;

    // 0x1420d0710: xor r14, rax
    r14 = v5150;

    // 0x1420d0717: mov rcx, r14
    rcx = v5172;

    // 0x1420d071e: mov r12, r14
    r12 = v5172;

    // 0x1420d074f: mov r14, r13
    r14 = v3198;

    // 0x1420d0752: xor r14, rax
    r14 = v5235;

    // 0x1420d0759: mov rcx, r14
    rcx = v5246;

    // 0x1420d0760: mov rdx, r14
    rdx = v5246;

    // 0x1420d077b: mov rax, rdx
    rax = v5286;

    // 0x1420d0792: imul rsi, qword ptr [rbp - 0x50]
    rsi = t21;

    // 0x1420d07a1: mov r13, rsi
    r13 = v5326;

    // 0x1420d07a4: xor r13, r14
    r13 = t22;

    // 0x1420d07a7: imul r13, r14
    r13 = t23;

    // 0x1420d07ab: mov rcx, r13
    rcx = v5341;

    // 0x1420d07ae: shr rcx, 0x3c
    rcx = t24;

    // 0x1420d07b2: mov rdi, r13
    rdi = v5341;

    // 0x1420d07b5: shr rdi, 0x20
    rdi = t25;

    // 0x1420d07b9: shr rdi, cl
    rdi = t26;

    // 0x1420d07c9: xor rdi, r13
    rdi = t27;

    // 0x1420d07cc: imul rdi, r14
    rdi = t28;

    // 0x1420d07da: mov r13, rsi
    r13 = v5326;

    // 0x1420d07dd: xor r13, r14
    r13 = t29;

    // 0x1420d07e0: imul r13, r14
    r13 = t30;

    // 0x1420d07e4: mov rcx, r13
    rcx = v5402;

    // 0x1420d07e7: shr rcx, 0x3c
    rcx = t31;

    // 0x1420d07eb: mov rax, r13
    rax = v5402;

    // 0x1420d07ee: shr rax, 0x20
    rax = t32;

    // 0x1420d07f2: shr rax, cl
    rax = t33;

    // 0x1420d07f5: xor rax, r13
    rax = t34;

    // 0x1420d07f8: imul rax, r14
    rax = t35;

    // 0x1420d07fc: xor rax, rdi
    rax = t36;

    // 0x1420d0809: mov r8, rsi
    r8 = v5326;

    // 0x1420d080c: xor r8, r14
    r8 = t37;

    // 0x1420d080f: imul r8, r14
    r8 = t38;

    // 0x1420d0813: mov rcx, r8
    rcx = v5460;

    // 0x1420d0816: shr rcx, 0x3c
    rcx = t39;

    // 0x1420d081a: mov r13, r8
    r13 = v5460;

    // 0x1420d081d: shr r13, 0x20
    r13 = t40;

    // 0x1420d0821: shr r13, cl
    r13 = t41;

    // 0x1420d082e: xor rcx, rax
    rcx = t42;

    // 0x1420d0831: xor r13, r8
    r13 = t43;

    // 0x1420d0834: imul r13, r14
    r13 = t44;

    // 0x1420d0838: xor r13, rdi
    r13 = t45;

    // 0x1420d0845: xor rax, r13
    rax = t46;

    // 0x1420d0848: or rax, rcx
    rax = t47;

    // 0x1420d0855: mov r14, rsi
    r14 = v5326;

    // 0x1420d0858: xor r14, r8
    r14 = t48;

    // 0x1420d085b: imul r14, r8
    r14 = t49;

    // 0x1420d085f: mov rcx, r14
    rcx = v5543;

    // 0x1420d0862: shr rcx, 0x3c
    rcx = t50;

    // 0x1420d0866: mov r13, r14
    r13 = v5543;

    // 0x1420d0869: shr r13, 0x20
    r13 = t51;

    // 0x1420d086d: shr r13, cl
    r13 = t52;

    // 0x1420d0870: xor r13, r14
    r13 = t53;

    // 0x1420d0873: imul r13, r8
    r13 = t54;

    // 0x1420d0877: xor r13, rdi
    r13 = t55;

    // 0x1420d0884: xor rcx, r13
    rcx = t56;

    // 0x1420d08a0: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v3017;

    // 0x1420d08aa: mov r9, qword ptr [rbp - 0x10]
    r9 = v2973;

    // 0x1420d08b1: lea r13, [r11 + r12]
    r13 = v5040;

    // 0x1420d08d4: or rcx, rax
    rcx = t57;

    // 0x1420d08d7: sete r8b
    r8 = t58;

    // 0x1420d08e5: xor rsi, rax
    rsi = t59;

    // 0x1420d08e8: imul rsi, rax
    rsi = t60;

    // 0x1420d08ec: mov rcx, rsi
    rcx = v5712;

    // 0x1420d08ef: shr rcx, 0x3c
    rcx = t61;

    // 0x1420d08f3: mov rdx, rsi
    rdx = v5712;

    // 0x1420d08f6: shr rdx, 0x20
    rdx = t62;

    // 0x1420d08fa: shr rdx, cl
    rdx = t63;

    // 0x1420d08fd: xor rdx, rsi
    rdx = t64;

    // 0x1420d0900: imul rdx, rax
    rdx = t65;

    // 0x1420d0904: xor rdx, rdi
    rdx = t66;

    // 0x1420d090e: sub rdx, r10
    rdx = t67;

    // 0x1420d0911: sub rdx, r11
    rdx = t68;

    // 0x1420d0914: sub rdx, r12
    rdx = v5778;

    // 0x1420d0917: sub rdx, r14
    rdx = v5786;

    // 0x1420d0924: add rcx, rdx
    rcx = t69;

    // 0x1420d092e: add r13, r14
    r13 = v5812;

    // 0x1420d0938: mov r9, r8
    r9 = v5828;

    // 0x1420d0948: add r13, rcx
    r13 = v5843;

    // 0x1420d0952: mov r8, qword ptr [rbp - 0x130]
    r8 = v4751;

    // 0x1420d095d: mov r12, rbx
    r12 = v5637;

    // 0x1420d0969: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3081;

    // 0x1420d096d: mov rax, rdx
    rax = v5898;

    // 0x1420d0970: shr rax, cl
    rax = t70;

    // 0x1420d0978: mov rdi, rdx
    rdi = v5898;

    // 0x1420d097b: sub rdi, rax
    rdi = t71;

    // 0x1420d097e: or r15, qword ptr [rbp - 0x100]
    r15 = v5027;

    // 0x1420d0992: setne dl
    rdx = t72;

    // 0x1420d0995: or dl, bl
    rdx = t72;

    // 0x1420d0997: and dl, cl
    rdx = t73;

    // 0x1420d09a0: or rdx, r15
    rdx = v5923;

    // 0x1420d09a3: imul rdx, rdi
    rdx = v5915;

    // 0x1420d09b0: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3321;

    // 0x1420d09ba: sub rsi, rax
    rsi = t74;

    // 0x1420d09bd: add rax, rdx
    rax = t75;

    // 0x1420d09c0: sub rsi, rdx
    rsi = t76;

    // 0x1420d09c3: sub rdi, rdx
    rdi = t77;

    // 0x1420d09cb: add rax, rsi
    rax = v6031;

    // 0x1420d09ce: sub rdi, rsi
    rdi = v6047;

    // 0x1420d09d5: mov r13, r9
    r13 = v5839;

    // 0x1420d09d8: add rdi, rax
    rdi = v6059;

    // 0x1420d09e9: mov r11, qword ptr [rbp - 0x60]
    r11 = v3107;

    // 0x1420d09fb: mov rax, r11
    rax = v6102;

    // 0x1420d0a01: mov r9, rax
    r9 = v6112;

    // 0x1420d0a04: add rdx, rcx
    rdx = v6104;

    // 0x1420d0a07: mov r10, qword ptr [rbp - 0x68]
    r10 = v3094;

    // 0x1420d0a0f: add r14, rdx
    r14 = v6119;

    // 0x1420d0a1e: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4279;

    // 0x1420d0a24: mov rcx, rdx
    rcx = v6154;

    // 0x1420d0a27: mov r8, rdx
    r8 = v6154;

    // 0x1420d0a4a: mov rax, rcx
    rax = v6176;

    // 0x1420d0a50: mov rbx, rax
    rbx = v6190;

    // 0x1420d0a53: add rdx, rdi
    rdx = v6182;

    // 0x1420d0a5e: add rsi, rdx
    rsi = v6197;

    // 0x1420d0a61: add rbx, r9
    rbx = v6117;

    // 0x1420d0a7f: mov rax, r11
    rax = v6102;

    // 0x1420d0a85: mov r11, rax
    r11 = v6247;

    // 0x1420d0a88: add rdx, rdi
    rdx = v6239;

    // 0x1420d0a8f: add r10, rdx
    r10 = v6254;

    // 0x1420d0aaa: mov rax, rcx
    rax = v6176;

    // 0x1420d0ab0: mov r9, rax
    r9 = v6284;

    // 0x1420d0ab3: add rdx, rdi
    rdx = v6276;

    // 0x1420d0aba: add r8, rdx
    r8 = v6291;

    // 0x1420d0abd: add r9, r11
    r9 = v6252;

    // 0x1420d0ac3: mov rax, qword ptr [rbp - 0x40]
    rax = v2836;

    // 0x1420d0ac7: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3066;

    // 0x1420d0aec: mov r10, qword ptr [rbp - 0xe8]
    r10 = v4775;

    // 0x1420d0af6: mov rax, r15
    rax = v6395;

    // 0x1420d0b04: add rdx, r8
    rdx = v6409;

    // 0x1420d0b07: add rax, rbx
    rax = v6221;

    // 0x1420d0b1f: mov r14, qword ptr [rbp - 0xf0]
    r14 = v3241;

    // 0x1420d0b26: and rax, r14
    rax = t78;

    // 0x1420d0b29: add rax, rax
    rax = t79;

    // 0x1420d0b36: lea rcx, [r14 + rsi]
    rcx = t80;

    // 0x1420d0b3a: mov rdi, rcx
    rdi = v6491;

    // 0x1420d0b3d: sub rcx, rax
    rcx = t81;

    // 0x1420d0b40: mov r11, qword ptr [rbp - 0xb8]
    r11 = v4602;

    // 0x1420d0b47: mov rdx, r11
    rdx = v6503;

    // 0x1420d0b4a: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v3489;

    // 0x1420d0b63: add r9, rbx
    r9 = v6507;

    // 0x1420d0b66: or r10, qword ptr [rbp - 0x110]
    r10 = v4639;

    // 0x1420d0b77: and rdi, rax
    rdi = t82;

    // 0x1420d0b7a: mov r8, r14
    r8 = v6472;

    // 0x1420d0b7d: shr r14, 0x24
    r14 = t83;

    // 0x1420d0b81: shr r8, 0x23
    r8 = t84;

    // 0x1420d0b85: and r8d, 0x9bcce8d
    r8 = t85;

    // 0x1420d0b8f: adc r14d, 0
    r14 = t86;

    // 0x1420d0b93: and rcx, rax
    rcx = t87;

    // 0x1420d0b99: sbb r14d, r8d
    r14 = t88;

    // 0x1420d0ba6: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3823;

    // 0x1420d0baa: mov r8, qword ptr [rbp - 0x148]
    r8 = v3979;

    // 0x1420d0bb5: add r14d, 0x4de6746
    r14 = t89;

    // 0x1420d0bbc: shl r14, 0x24
    r14 = t90;

    // 0x1420d0bc0: or r14, rcx
    r14 = t91;

    // 0x1420d0bd5: sub rcx, rbx
    rcx = v6661;

    // 0x1420d0bd8: lea rdx, [rcx + r14]
    rdx = v6641;

    // 0x1420d0be0: imul rdx, r10
    rdx = v6673;

    // 0x1420d0be4: add r9, rdx
    r9 = v6686;

    // 0x1420d0be7: mov rax, qword ptr [rbp - 0xd0]
    rax = v3120;

    // 0x1420d0bee: add rax, rcx
    rax = v6698;

    // 0x1420d0bf1: sub rax, rdx
    rax = t92;

    // 0x1420d0bf4: add rcx, qword ptr [rbp - 0x118]
    rcx = v3228;

    // 0x1420d0bfb: sub rcx, rdx
    rcx = t93;

    // 0x1420d0bfe: mov rdx, rax
    rdx = v6708;

    // 0x1420d0c01: mov r14, qword ptr [rbp - 0x18]
    r14 = v5923;

    // 0x1420d0c05: imul rdx, r14
    rdx = v6732;

    // 0x1420d0c09: add r9, rdx
    r9 = t94;

    // 0x1420d0c0c: sub rcx, rdx
    rcx = t95;

    // 0x1420d0c0f: sub rax, rdx
    rax = t96;

    // 0x1420d0c12: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5670;

    // 0x1420d0c1a: add r9, rcx
    r9 = v6740;

    // 0x1420d0c1d: sub rax, rcx
    rax = v6756;

    // 0x1420d0c2b: add rax, r9
    rax = v6770;

    // 0x1420d0c42: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3133;

    // 0x1420d0c46: sub rax, rsi
    rax = t97;

    // 0x1420d0c53: add rcx, rax
    rcx = t98;

    // 0x1420d0c56: imul rcx, r10
    rcx = v6841;

    // 0x1420d0c64: imul rax, rsi
    rax = t99;

    // 0x1420d0c68: lea rdx, [rcx + rsi]
    rdx = t100;

    // 0x1420d0c76: imul rsi, r9
    rsi = t101;

    // 0x1420d0c7a: sub rax, rcx
    rax = t102;

    // 0x1420d0c7d: sub rsi, rcx
    rsi = t103;

    // 0x1420d0c80: imul rax, r14
    rax = v6867;

    // 0x1420d0c84: add rdx, rax
    rdx = t104;

    // 0x1420d0c87: sub rsi, rax
    rsi = t105;

    // 0x1420d0c8a: mov rax, r13
    rax = v6079;

    // 0x1420d0c8d: or rax, rdi
    rax = v6764;

    // 0x1420d0c98: add rsi, rdx
    rsi = v6887;

    // 0x1420d0c9f: mov rcx, rax
    rcx = v6905;

    // 0x1420d0ca2: or rcx, r14
    rcx = v6734;

    // 0x1420d0ca5: mov r12, r14
    r12 = v6734;

    // 0x1420d0ca8: or rcx, qword ptr [rbp - 0x58]
    rcx = v6948;

    // 0x1420d0cb6: imul rax, rcx
    rax = v6964;

    // 0x1420d0ccb: imul rdx, qword ptr [rbp - 0x90]
    rdx = v3146;

    // 0x1420d0ce9: imul rax, rcx
    rax = v7008;

    // 0x1420d0cfb: or r15, qword ptr [rbp - 0x28]
    r15 = v6395;

    // 0x1420d0d09: imul rcx, r15
    rcx = v7042;

    // 0x1420d0d17: mov rax, r15
    rax = v7035;

    // 0x1420d0d1a: mul rdx
    rax = v7048;

    // 0x1420d0d1d: add rdx, rcx
    rdx = v7044;

    // 0x1420d0d3a: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3172;

    // 0x1420d0d45: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3159;

    // 0x1420d0d5a: add rdx, rsi
    rdx = v7093;

    // 0x1420d0d5d: add rdx, rcx
    rdx = v7087;

    // 0x1420d0d67: mov rax, r11
    rax = v6503;

    // 0x1420d0d6a: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3185;

    // 0x1420d0d83: add rbx, r9
    rbx = v7142;

    // 0x1420d0d86: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3081;

    // 0x1420d0d8a: mov rcx, rsi
    rcx = v7162;

    // 0x1420d0d8d: shr rcx, 0x24
    rcx = t106;

    // 0x1420d0d96: mov edi, ecx
    rdi = t107;

    // 0x1420d0d98: or edi, edx
    rdi = t108;

    // 0x1420d0d9a: lea r8, [rsi - 1]
    r8 = t109;

    // 0x1420d0d9e: mov r10, rsi
    r10 = v7162;

    // 0x1420d0dab: and r8, r11
    r8 = t110;

    // 0x1420d0db3: setne sil
    rsi = t111;

    // 0x1420d0db7: add esi, ecx
    rsi = t112;

    // 0x1420d0db9: mov rcx, r10
    rcx = v7188;

    // 0x1420d0dbc: and rcx, r11
    rcx = t113;

    // 0x1420d0dc2: sbb esi, edi
    rsi = t114;

    // 0x1420d0dc4: add esi, edx
    rsi = t115;

    // 0x1420d0dd4: mov r13, r15
    r13 = v7262;

    // 0x1420d0dd7: sub r13, r9
    r13 = t116;

    // 0x1420d0dda: shl rsi, 0x24
    rsi = t117;

    // 0x1420d0dde: add rsi, rcx
    rsi = t118;

    // 0x1420d0def: imul r11, qword ptr [rbp - 0x108]
    r11 = t119;

    // 0x1420d0df7: mov rax, qword ptr [rbp - 0xc8]
    rax = v3321;

    // 0x1420d0e00: or ecx, r11d
    rcx = t120;

    // 0x1420d0e03: lea r14d, [rax + r11]
    r14 = t121;

    // 0x1420d0e07: mov rdx, rax
    rdx = v7299;

    // 0x1420d0e0a: mov eax, r14d
    rax = t121;

    // 0x1420d0e10: add rsi, r13
    rsi = t122;

    // 0x1420d0e13: imul rsi, qword ptr [rbp - 0x10]
    rsi = v7326;

    // 0x1420d0e18: add rbx, rsi
    rbx = t123;

    // 0x1420d0e1b: sub r15, rsi
    r15 = t124;

    // 0x1420d0e1e: mov rcx, r15
    rcx = v7346;

    // 0x1420d0e21: imul rcx, r12
    rcx = v7354;

    // 0x1420d0e2c: add rbx, rcx
    rbx = t125;

    // 0x1420d0e3e: and eax, edi
    rax = t126;

    // 0x1420d0e43: mov rcx, rdx
    rcx = v7314;

    // 0x1420d0e50: mov rbx, r11
    rbx = v7295;

    // 0x1420d0e53: shr rbx, 0x1b
    rbx = t127;

    // 0x1420d0e57: lea r12d, [rcx + rbx]
    r12 = t128;

    // 0x1420d0e5b: or ecx, ebx
    rcx = t129;

    // 0x1420d0e63: seta r9b
    r9 = t130;

    // 0x1420d0e6d: seta r8b
    r8 = t131;

    // 0x1420d0e71: mov eax, r8d
    rax = t132;

    // 0x1420d0e78: add r12d, r9d
    r12 = t133;

    // 0x1420d0e7b: mov r8d, r12d
    r8 = t133;

    // 0x1420d0e7e: and r8d, edi
    r8 = t134;

    // 0x1420d0e81: sub r12d, ecx
    r12 = t135;

    // 0x1420d0e84: sub r12d, eax
    r12 = t136;

    // 0x1420d0e87: and edi, r12d
    rdi = t137;

    // 0x1420d0e8a: shl r12, 0x1b
    r12 = t138;

    // 0x1420d0e8e: or r14, r12
    r14 = v7543;

    // 0x1420d0e91: mov rax, rdx
    rax = v7314;

    // 0x1420d0e98: shr r11, 0x36
    r11 = t139;

    // 0x1420d0e9f: or r12d, r11d
    r12 = t140;

    // 0x1420d0ea7: seta dl
    rdx = t141;

    // 0x1420d0eaa: add ebx, r9d
    rbx = t142;

    // 0x1420d0eb6: sete r10b
    r10 = t143;

    // 0x1420d0eba: and r10d, r9d
    r10 = t144;

    // 0x1420d0ebd: or r10d, edx
    r10 = t145;

    // 0x1420d0ec5: mov rdi, qword ptr [rbp - 0x138]
    rdi = v2673;

    // 0x1420d0ecc: mov r8, qword ptr [rbp - 0xf8]
    r8 = v5851;

    // 0x1420d0ed6: mov r8, qword ptr [rbp - 0x78]
    r8 = v6081;

    // 0x1420d0ede: mov r8, qword ptr [rbp - 0x68]
    r8 = v6432;

    // 0x1420d0ee6: mov r8, qword ptr [rbp - 0x60]
    r8 = v6451;

    // 0x1420d0eee: mov r8, qword ptr [rbp - 0xd0]
    r8 = v6801;

    // 0x1420d0ef9: mov r8, qword ptr [rbp - 0x50]
    r8 = v6927;

    // 0x1420d0f01: mov r8, qword ptr [rbp - 0x90]
    r8 = v6991;

    // 0x1420d0f0f: mov r8, qword ptr [rbp - 0x88]
    r8 = v7016;

    // 0x1420d0f1d: mov r8, qword ptr [rbp - 0xa0]
    r8 = v7097;

    // 0x1420d0f2b: mov r8, qword ptr [rbp - 0x98]
    r8 = v7121;

    // 0x1420d0f39: mov r8, rdi
    r8 = v7656;

    // 0x1420d0f3c: seta dl
    rdx = t146;

    // 0x1420d0f3f: mov ebx, dword ptr [rbp - 0x80]
    rbx = t147;

    // 0x1420d0f42: add ecx, ebx
    rcx = t148;

    // 0x1420d0f44: neg ecx
    rcx = t149;

    // 0x1420d0f4e: sete dil
    rdi = t150;

    // 0x1420d0f52: and edi, ebx
    rdi = t151;

    // 0x1420d0f54: or edi, edx
    rdi = t152;

    // 0x1420d0f56: add edi, r12d
    rdi = t153;

    // 0x1420d0f59: add eax, r11d
    rax = t154;

    // 0x1420d0f5c: add eax, r10d
    rax = t155;

    // 0x1420d0f5f: sub eax, edi
    rax = t156;

    // 0x1420d0f6b: and rcx, r14
    rcx = t157;

    // 0x1420d0f6e: shl rax, 0x36
    rax = t158;

    // 0x1420d0f72: or rcx, rax
    rcx = t159;

    // 0x1420d0f75: sub r13, rsi
    r13 = t160;

    // 0x1420d0f78: add r13, rcx
    r13 = t161;

    // 0x1420d0f7b: mov rax, qword ptr [rbp - 0xa8]
    rax = v7356;

    // 0x1420d0f82: sub r13, rax
    r13 = t162;

    // 0x1420d0f85: sub r15, rax
    r15 = t163;

    // 0x1420d0f88: mov r10, qword ptr [rbp - 0x20]
    r10 = v5670;

    // 0x1420d0f90: mov rax, qword ptr [rbp - 0x48]
    rax = v7371;

    // 0x1420d0f94: add rax, r13
    rax = v7944;

    // 0x1420d0f97: sub r15, r13
    r15 = v7930;

    // 0x1420d0f9a: mov r11, qword ptr [rbp - 0xb0]
    r11 = v6079;

    // 0x1420d0fa5: add r15, rax
    r15 = v7946;

    // 0x1420d0fa8: mov r12, r8
    r12 = v7788;

    // 0x1420d0fbc: mov r9, qword ptr [rbp - 0x140]
    r9 = v3198;

    // 0x1420d0fc7: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v4602;

    // 0x1420d0fce: mov rsi, rbx
    rsi = v7997;

    // 0x1420d0fe3: add rax, rdx
    rax = v7993;

    // 0x1420d1014: add rsi, rdi
    rsi = v8033;

    // 0x1420d1033: add rdi, rdx
    rdi = v8021;

    // 0x1420d1036: mov r14, qword ptr [rbp - 0x10]
    r14 = v6527;

    // 0x1420d103e: sub rdx, rdi
    rdx = v8021;

    // 0x1420d1041: add rsi, rdx
    rsi = v8071;

    // 0x1420d1044: add r8, rdx
    r8 = v8071;

    // 0x1420d1047: add rdi, rax
    rdi = v8011;

    // 0x1420d104a: mov r13, qword ptr [rbp - 0x18]
    r13 = v5923;

    // 0x1420d1052: sub r8, rsi
    r8 = v8087;

    // 0x1420d1055: add rdi, rsi
    rdi = v8105;

    // 0x1420d1058: mov r15, qword ptr [rbp - 0x70]
    r15 = v6905;

    // 0x1420d1060: add rdi, r8
    rdi = v8127;

    // 0x1420d106b: mov rsi, rbx
    rsi = v7997;

    // 0x1420d106e: mov r9, qword ptr [rbp - 0x108]
    r9 = v3200;

    // 0x1420d109f: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v3017;

    // 0x1420d10c0: imul r8, qword ptr [rbp - 0xf0]
    r8 = t164;

    // 0x1420d10c8: mov rdi, rdx
    rdi = v8166;

    // 0x1420d10cb: sub rdi, r9
    rdi = t165;

    // 0x1420d10ce: add rsi, rdi
    rsi = t166;

    // 0x1420d10d1: imul rsi, r14
    rsi = v8207;

    // 0x1420d10d5: sub rdi, rsi
    rdi = t167;

    // 0x1420d10d8: add r8, rdi
    r8 = t168;

    // 0x1420d10db: add rdi, rcx
    rdi = t169;

    // 0x1420d10de: add rax, r9
    rax = v8152;

    // 0x1420d10eb: imul r9, rcx
    r9 = t170;

    // 0x1420d10ef: add rax, rsi
    rax = t171;

    // 0x1420d10f2: sub rdx, rsi
    rdx = t172;

    // 0x1420d10f5: add rdx, r9
    rdx = t173;

    // 0x1420d10f8: imul r8, r13
    r8 = v8227;

    // 0x1420d10fc: add rax, r8
    rax = t174;

    // 0x1420d10ff: sub rdi, r8
    rdi = t175;

    // 0x1420d1102: sub rdx, r8
    rdx = t176;

    // 0x1420d1109: add rax, rdi
    rax = v8285;

    // 0x1420d110c: sub rdx, rdi
    rdx = v8301;

    // 0x1420d1113: add rdx, rax
    rdx = v8313;

    // 0x1420d111e: mov rax, r13
    rax = v8103;

    // 0x1420d1121: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3202;

    // 0x1420d1128: imul rax, rsi
    rax = v8354;

    // 0x1420d1136: imul rcx, rax
    rcx = t177;

    // 0x1420d113a: add rcx, rsi
    rcx = t178;

    // 0x1420d1147: imul rdx, rsi
    rdx = t179;

    // 0x1420d1155: imul rsi, rax
    rsi = t180;

    // 0x1420d1159: add rsi, rdx
    rsi = t181;

    // 0x1420d1160: add rsi, rcx
    rsi = v8366;

    // 0x1420d1178: mov rdx, qword ptr [rbp - 0x180]
    rdx = v3215;

    // 0x1420d117f: sub rax, rdx
    rax = t182;

    // 0x1420d118c: add rcx, rax
    rcx = t183;

    // 0x1420d118f: imul rcx, r14
    rcx = v8438;

    // 0x1420d119d: imul rax, rdx
    rax = t184;

    // 0x1420d11ab: imul rsi, rdx
    rsi = t185;

    // 0x1420d11af: add rdx, rcx
    rdx = t186;

    // 0x1420d11b2: sub rax, rcx
    rax = t187;

    // 0x1420d11b5: sub rsi, rcx
    rsi = t188;

    // 0x1420d11b8: imul rax, r13
    rax = v8470;

    // 0x1420d11bc: add rdx, rax
    rdx = t189;

    // 0x1420d11bf: sub rsi, rax
    rsi = t190;

    // 0x1420d11c6: add rsi, rdx
    rsi = v8490;

    // 0x1420d11c9: mov rbx, qword ptr [rbp - 0x118]
    rbx = v3228;

    // 0x1420d11d0: mov rax, qword ptr [rbp - 0x40]
    rax = v6641;

    // 0x1420d11d4: sub rbx, rax
    rbx = t191;

    // 0x1420d11d7: imul rbx, qword ptr [rbp - 0x30]
    rbx = v8522;

    // 0x1420d11dc: add rbx, rax
    rbx = t192;

    // 0x1420d11e9: mov r15, qword ptr [rbp - 0x190]
    r15 = v3267;

    // 0x1420d11f0: mov rax, r15
    rax = v8544;

    // 0x1420d11f6: mov r11, rax
    r11 = v8548;

    // 0x1420d1207: add rdx, rax
    rdx = v8557;

    // 0x1420d120a: mov r14, qword ptr [rbp - 0x198]
    r14 = v3254;

    // 0x1420d1215: add rdi, rdx
    rdi = v8561;

    // 0x1420d1218: mov r13, qword ptr [rbp - 0x28]
    r13 = v6154;

    // 0x1420d121c: mov r10, r13
    r10 = v8583;

    // 0x1420d123b: mov rax, r10
    rax = v8587;

    // 0x1420d1241: mov r9, rax
    r9 = v8601;

    // 0x1420d1244: add rdx, r8
    rdx = v8593;

    // 0x1420d1247: mov r8, r13
    r8 = v8583;

    // 0x1420d1252: add rcx, rdx
    rcx = v8608;

    // 0x1420d1255: add r9, r11
    r9 = v8553;

    // 0x1420d127b: mov rax, r15
    rax = v8544;

    // 0x1420d1281: mov rdi, rax
    rdi = v8671;

    // 0x1420d1284: add rdx, rsi
    rdx = v8663;

    // 0x1420d1287: mov rax, r14
    rax = v8569;

    // 0x1420d128e: add rax, rdx
    rax = v8678;

    // 0x1420d1291: mov r14, rax
    r14 = v8692;

    // 0x1420d12ac: mov rax, r10
    rax = v8587;

    // 0x1420d12b2: mov r10, rax
    r10 = v8712;

    // 0x1420d12b5: add rdx, rsi
    rdx = v8704;

    // 0x1420d12bc: add r8, rdx
    r8 = v8719;

    // 0x1420d12bf: add r10, rdi
    r10 = v8676;

    // 0x1420d12c5: mov r13, qword ptr [rbp - 0x38]
    r13 = v6395;

    // 0x1420d12cd: mov rax, r13
    rax = v8755;

    // 0x1420d12d3: add rdx, r8
    rdx = v8757;

    // 0x1420d12d6: add rax, r9
    rax = v8634;

    // 0x1420d12f4: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3489;

    // 0x1420d12fb: mov rax, qword ptr [rbp - 0xc8]
    rax = v3321;

    // 0x1420d1302: sub rsi, rax
    rsi = v8825;

    // 0x1420d1305: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6527;

    // 0x1420d130d: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v3280;

    // 0x1420d1314: sub rdx, rax
    rdx = v8843;

    // 0x1420d1317: add rax, rcx
    rax = v8839;

    // 0x1420d131a: sub rdx, rcx
    rdx = v8845;

    // 0x1420d131d: sub rsi, rcx
    rsi = v8829;

    // 0x1420d1320: mov rcx, rdx
    rcx = v8861;

    // 0x1420d1323: imul rcx, qword ptr [rbp - 0x18]
    rcx = v8877;

    // 0x1420d1328: add rax, rcx
    rax = v8879;

    // 0x1420d132b: sub rsi, rcx
    rsi = t193;

    // 0x1420d132e: sub rdx, rcx
    rdx = t194;

    // 0x1420d1336: add rax, rsi
    rax = v8883;

    // 0x1420d1339: sub rdx, rsi
    rdx = v8899;

    // 0x1420d1344: add rdx, rax
    rdx = v8911;

    // 0x1420d1347: mov rbx, rdx
    rbx = v8931;

    // 0x1420d1354: mov r14, qword ptr [rbp - 0x1a8]
    r14 = v3306;

    // 0x1420d135b: mov rax, r14
    rax = v8943;

    // 0x1420d1361: mov r9, rax
    r9 = v8947;

    // 0x1420d1372: add rdx, rax
    rdx = v8956;

    // 0x1420d1375: mov r11, qword ptr [rbp - 0x1b0]
    r11 = v3293;

    // 0x1420d1380: add rsi, rdx
    rsi = v8960;

    // 0x1420d1383: mov r15, qword ptr [rbp - 0x28]
    r15 = v6154;

    // 0x1420d1387: mov rcx, r15
    rcx = v8982;

    // 0x1420d13a6: mov rax, r15
    rax = v8986;

    // 0x1420d13ac: mov rdi, rax
    rdi = v9000;

    // 0x1420d13af: add rdx, r10
    rdx = v8992;

    // 0x1420d13ba: add r8, rdx
    r8 = v9007;

    // 0x1420d13bd: add rdi, r9
    rdi = v8952;

    // 0x1420d13cd: mov rax, r14
    rax = v8943;

    // 0x1420d13d3: mov r9, rax
    r9 = v9051;

    // 0x1420d13e4: add rdx, rax
    rdx = v9060;

    // 0x1420d13e7: mov rax, r11
    rax = v8968;

    // 0x1420d13ee: add rax, rdx
    rax = v9064;

    // 0x1420d13f1: mov r14, rax
    r14 = v9078;

    // 0x1420d140c: mov rax, r15
    rax = v8986;

    // 0x1420d1412: mov rsi, rax
    rsi = v9098;

    // 0x1420d1415: add rdx, r10
    rdx = v9090;

    // 0x1420d141c: add rcx, rdx
    rcx = v9105;

    // 0x1420d141f: add rsi, r9
    rsi = v9056;

    // 0x1420d142d: mov rax, r13
    rax = v8755;

    // 0x1420d1437: add rdx, rcx
    rdx = v9159;

    // 0x1420d143a: add rax, rdi
    rax = v9031;

    // 0x1420d1461: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4602;

    // 0x1420d146c: mov rdx, qword ptr [rbp - 0x170]
    rdx = v4846;

    // 0x1420d1473: sub rdx, rcx
    rdx = v9225;

    // 0x1420d1483: mov r8, qword ptr [rbp - 0xe8]
    r8 = v4775;

    // 0x1420d148e: add rax, rcx
    rax = v9221;

    // 0x1420d149b: sub rcx, rax
    rcx = v9259;

    // 0x1420d149e: imul rcx, qword ptr [rbp - 0x100]
    rcx = v9261;

    // 0x1420d14a6: mov rdx, qword ptr [rbp - 0x160]
    rdx = v5286;

    // 0x1420d14ad: sub rdx, rax
    rdx = v9273;

    // 0x1420d14b3: mov rsi, rdx
    rsi = v9283;

    // 0x1420d14cb: mov rsi, qword ptr [rbp - 0x158]
    rsi = v5752;

    // 0x1420d14d2: sub rsi, rax
    rsi = v9307;

    // 0x1420d14d5: sub rsi, rcx
    rsi = t195;

    // 0x1420d14d8: sub rsi, rdx
    rsi = v9317;

    // 0x1420d14db: mov rdi, rsi
    rdi = v9325;

    // 0x1420d14e8: add rsi, rdi
    rsi = t196;

    // 0x1420d14eb: add rax, qword ptr [rbp - 0x128]
    rax = v3068;

    // 0x1420d14f5: add rax, rdx
    rax = v9353;

    // 0x1420d1505: mov r10, qword ptr [rbp - 0xb0]
    r10 = v6079;

    // 0x1420d1510: add rcx, rsi
    rcx = v9371;

    // 0x1420d1541: add rcx, rdx
    rcx = v9416;

    // 0x1420d1544: imul rcx, qword ptr [rbp - 0x110]
    rcx = v9418;

    // 0x1420d154f: mov rsi, r8
    rsi = v9245;

    // 0x1420d1556: sub rdx, rsi
    rdx = v9430;

    // 0x1420d1559: mov r9, rsi
    r9 = v9440;

    // 0x1420d1570: imul rsi, qword ptr [rbp - 0x18]
    rsi = v9464;

    // 0x1420d158a: sub rdx, rdi
    rdx = v9476;

    // 0x1420d159e: add rax, qword ptr [rbp - 0x120]
    rax = v2838;

    // 0x1420d15a8: add rax, r9
    rax = v9528;

    // 0x1420d15ae: add rax, rdi
    rax = v9544;

    // 0x1420d15b1: add rax, r8
    rax = v9552;

    // 0x1420d15cf: pop rbp
    rbp = v2057;

    // 0x1420cfed0: mov rbp, rsp
    rbp = v9599;

    // 0x1420cfeda: mov r11, qword ptr [r12 + 0xa8]
    r11 = v7749;

    // 0x1420cfee2: mov r9, qword ptr [r12 + 0x198]
    r9 = v9385;

    // 0x1420cff1c: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1420cff2b: mov rcx, r11
    rcx = v9621;

    // 0x1420cff31: mov rsi, rcx
    rsi = v9682;

    // 0x1420cff4e: imul rdx, r15
    rdx = v9712;

    // 0x1420cff65: mov rbx, rdi
    rbx = v9741;

    // 0x1420cff75: mov rsi, r8
    rsi = v9667;

    // 0x1420cff91: imul r8, rbx
    r8 = v9790;

    // 0x1420cff95: mov r14, rbx
    r14 = v9743;

    // 0x1420cffbb: mov rbx, r9
    rbx = v9623;

    // 0x1420cffd1: imul rdi, r15
    rdi = v9866;

    // 0x1420cffe9: mov r8, qword ptr [r12]
    r8 = v7658;

    // 0x1420cfff4: mov r8, qword ptr [r12 + 8]
    r8 = v7671;

    // 0x1420cfffd: mov r8, qword ptr [r12 + 0x18]
    r8 = v7697;

    // 0x1420d0006: mov r8, qword ptr [r12 + 0x10]
    r8 = v7684;

    // 0x1420d000f: mov r8, qword ptr [r12 + 0x30]
    r8 = v7710;

    // 0x1420d001b: mov r8, qword ptr [r12 + 0x50]
    r8 = v7723;

    // 0x1420d0024: mov r8, qword ptr [r12 + 0x88]
    r8 = v7736;

    // 0x1420d0033: mov r8, qword ptr [r12 + 0xe0]
    r8 = v7775;

    // 0x1420d0042: mov r8, qword ptr [r12 + 0xd8]
    r8 = v7762;

    // 0x1420d0051: mov r8, qword ptr [r12 + 0xe8]
    r8 = v7968;

    // 0x1420d0060: mov r13, qword ptr [r12 + 0xf0]
    r13 = v8131;

    // 0x1420d0068: mov r9, qword ptr [r12 + 0xf8]
    r9 = v8333;

    // 0x1420d0070: mov r8, qword ptr [r12 + 0x100]
    r8 = v8398;

    // 0x1420d007f: mov r8, qword ptr [r12 + 0x120]
    r8 = v8510;

    // 0x1420d008e: mov r8, qword ptr [r12 + 0x150]
    r8 = v8534;

    // 0x1420d009d: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x1420d00ac: mov r8, qword ptr [r12 + 0x168]
    r8 = v8784;

    // 0x1420d00bb: mov r8, qword ptr [r12 + 0x160]
    r8 = v8776;

    // 0x1420d00ca: mov r8, qword ptr [r12 + 0x170]
    r8 = v8939;

    // 0x1420d00d9: mov r8, qword ptr [r12 + 0x180]
    r8 = v9179;

    // 0x1420d00e8: mov r8, qword ptr [r12 + 0x178]
    r8 = v9171;

    // 0x1420d011c: add rax, r9
    rax = t197;

    // 0x1420d0126: add rax, rcx
    rax = t198;

    // 0x1420d0129: sub rax, rdi
    rax = t199;

    // 0x1420d0136: add rcx, rax
    rcx = t200;

    // 0x1420d0149: imul rcx, r10
    rcx = v10217;

    // 0x1420d0153: sub rax, rcx
    rax = t201;

    // 0x1420d0160: add rsi, rax
    rsi = t202;

    // 0x1420d0169: add rdx, rcx
    rdx = t203;

    // 0x1420d016c: imul rsi, r14
    rsi = v10272;

    // 0x1420d0170: add rdx, rsi
    rdx = t204;

    // 0x1420d01c1: add rcx, r9
    rcx = t205;

    // 0x1420d01c4: sub rdx, rcx
    rdx = t206;

    // 0x1420d01c7: add rax, rdx
    rax = t207;

    // 0x1420d01d1: mov rdx, rdi
    rdx = v10318;

    // 0x1420d0201: add r9, rsi
    r9 = v10422;

    // 0x1420d0215: mov rsi, r9
    rsi = v10441;

    // 0x1420d0225: add r8, r9
    r8 = v10471;

    // 0x1420d022f: imul rax, r15
    rax = v10392;

    // 0x1420d0241: lea rdx, [rcx + rax]
    rdx = t208;

    // 0x1420d0245: sub r8, rdx
    r8 = t209;

    // 0x1420d0252: add rdi, r8
    rdi = t210;

    // 0x1420d0259: add rdi, r9
    rdi = t211;

    // 0x1420d025c: mov rsi, r11
    rsi = v9621;

    // 0x1420d025f: sub rsi, rcx
    rsi = t212;

    // 0x1420d026f: add rsi, rcx
    rsi = t213;

    // 0x1420d0272: sub rsi, rax
    rsi = t214;

    // 0x1420d0279: imul rdi, r10
    rdi = v10553;

    // 0x1420d027d: sub rsi, rdi
    rsi = t215;

    // 0x1420d028a: add rax, rsi
    rax = t216;

    // 0x1420d028d: add rdi, rdx
    rdi = t217;

    // 0x1420d0294: imul rax, r14
    rax = v10621;

    // 0x1420d0298: add rdi, rax
    rdi = t218;

    // 0x1420d029f: mov rax, qword ptr [rbp - 0x120]
    rax = v9667;

    // 0x1420d02a6: sub rax, r13
    rax = v10671;

    // 0x1420d02c6: imul rdx, r15
    rdx = v10700;

    // 0x1420d02fd: lea rax, [rdx + r13]
    rax = v10708;

    // 0x1420d0301: imul rsi, r10
    rsi = v10739;

    // 0x1420d0318: imul rdx, r14
    rdx = v10796;

    // 0x1420d0330: mov rdx, r13
    rdx = v10027;

    // 0x1420d0333: xor rdx, rax
    rdx = v10827;

    // 0x1420d033a: mov rcx, rdx
    rcx = v10838;

    // 0x1420d0341: mov rsi, rdx
    rsi = v10838;

    // 0x1420d034e: mov rdi, rsi
    rdi = v10867;

    // 0x1420d035b: mov r8, r13
    r8 = v10027;

    // 0x1420d035e: xor r8, rsi
    r8 = v10876;

    // 0x1420d0365: mov rcx, r8
    rcx = v10887;

    // 0x1420d036c: mov rdx, r8
    rdx = v10887;

    // 0x1420d038b: mov rsi, r13
    rsi = v10027;

    // 0x1420d038e: xor rsi, rax
    rsi = v10931;

    // 0x1420d0395: mov rcx, rsi
    rcx = v10942;

    // 0x1420d039c: mov r8, rsi
    r8 = v10942;

    // 0x1420d03e6: mov r8, r13
    r8 = v10027;

    // 0x1420d03e9: xor r8, rsi
    r8 = v11033;

    // 0x1420d03f0: mov rcx, r8
    rcx = v11044;

    // 0x1420d03f7: mov r9, r8
    r9 = v11044;

    // 0x1420d041e: mov r9, rsi
    r9 = v11108;

    // 0x1420d042f: mov r8, r13
    r8 = v10027;

    // 0x1420d0432: xor r8, rsi
    r8 = v11123;

    // 0x1420d0439: mov rcx, r8
    rcx = v11134;

    // 0x1420d0440: mov r10, r8
    r10 = v11134;

    // 0x1420d047e: mov r15, qword ptr [rbp - 0xc0]
    r15 = v10318;

    // 0x1420d0485: mov r10, r15
    r10 = v11220;

    // 0x1420d0488: xor r10, rdx
    r10 = v11218;

    // 0x1420d048f: mov rcx, r10
    rcx = v11231;

    // 0x1420d0496: mov rsi, r10
    rsi = v11231;

    // 0x1420d04b1: mov r11, r15
    r11 = v11220;

    // 0x1420d04b4: xor r11, r10
    r11 = v11271;

    // 0x1420d04bb: mov rcx, r11
    rcx = v11282;

    // 0x1420d04c2: mov rdx, r11
    rdx = v11282;

    // 0x1420d04e3: mov r9, rcx
    r9 = v11331;

    // 0x1420d04f4: mov r10, r15
    r10 = v11220;

    // 0x1420d04f7: xor r10, rsi
    r10 = v11351;

    // 0x1420d04fe: mov rcx, r10
    rcx = v11362;

    // 0x1420d0505: mov r14, r10
    r14 = v11362;

    // 0x1420d0544: mov rdi, qword ptr [rbp - 0x40]
    rdi = v9665;

    // 0x1420d055b: sub r14, rax
    r14 = v11486;

    // 0x1420d055e: imul r14, rcx
    r14 = v11488;

    // 0x1420d0562: mov rcx, r9
    rcx = v11338;

    // 0x1420d0576: mov r10, r15
    r10 = v11220;

    // 0x1420d0579: mov r9, r15
    r9 = v11220;

    // 0x1420d057c: xor r10, r8
    r10 = v11511;

    // 0x1420d0583: mov rcx, r10
    rcx = v11524;

    // 0x1420d058a: mov r15, r10
    r15 = v11524;

    // 0x1420d05c4: mov r11, rdi
    r11 = v11604;

    // 0x1420d05d8: mov r8, r9
    r8 = v11515;

    // 0x1420d05db: xor r8, rsi
    r8 = v11624;

    // 0x1420d05e2: mov rcx, r8
    rcx = v11635;

    // 0x1420d05e9: mov rdi, r8
    rdi = v11635;

    // 0x1420d0604: add r14, rax
    r14 = v11496;

    // 0x1420d0607: mov rax, rdi
    rax = v11675;

    // 0x1420d0624: mov rsi, r13
    rsi = v10027;

    // 0x1420d0627: xor rsi, rax
    rsi = v11721;

    // 0x1420d062e: mov rcx, rsi
    rcx = v11732;

    // 0x1420d0635: mov r8, rsi
    r8 = v11732;

    // 0x1420d0643: add r10, r14
    r10 = v11693;

    // 0x1420d0657: mov rsi, r13
    rsi = v10027;

    // 0x1420d065a: xor rsi, rax
    rsi = v11784;

    // 0x1420d0661: mov rcx, rsi
    rcx = v11795;

    // 0x1420d0668: mov r14, rsi
    r14 = v11795;

    // 0x1420d067b: mov r9, qword ptr [rbp - 0x30]
    r9 = v9895;

    // 0x1420d0699: imul r11, rax
    r11 = v11848;

    // 0x1420d06bb: mov r14, r13
    r14 = v10027;

    // 0x1420d06be: xor r14, rax
    r14 = v11894;

    // 0x1420d06c5: mov rcx, r14
    rcx = v11905;

    // 0x1420d06d3: mov r12, r14
    r12 = v11905;

    // 0x1420d0706: mov r14, r13
    r14 = v10027;

    // 0x1420d0710: xor r14, rax
    r14 = v11979;

    // 0x1420d0717: mov rcx, r14
    rcx = v12001;

    // 0x1420d071e: mov r12, r14
    r12 = v12001;

    // 0x1420d074f: mov r14, r13
    r14 = v10027;

    // 0x1420d0752: xor r14, rax
    r14 = v12064;

    // 0x1420d0759: mov rcx, r14
    rcx = v12075;

    // 0x1420d0760: mov rdx, r14
    rdx = v12075;

    // 0x1420d077b: mov rax, rdx
    rax = v12115;

    // 0x1420d0792: imul rsi, qword ptr [rbp - 0x50]
    rsi = t219;

    // 0x1420d07a1: mov r13, rsi
    r13 = v12155;

    // 0x1420d07a4: xor r13, r14
    r13 = t220;

    // 0x1420d07a7: imul r13, r14
    r13 = t221;

    // 0x1420d07ab: mov rcx, r13
    rcx = v12170;

    // 0x1420d07ae: shr rcx, 0x3c
    rcx = t222;

    // 0x1420d07b2: mov rdi, r13
    rdi = v12170;

    // 0x1420d07b5: shr rdi, 0x20
    rdi = t223;

    // 0x1420d07b9: shr rdi, cl
    rdi = t224;

    // 0x1420d07c9: xor rdi, r13
    rdi = t225;

    // 0x1420d07cc: imul rdi, r14
    rdi = t226;

    // 0x1420d07da: mov r13, rsi
    r13 = v12155;

    // 0x1420d07dd: xor r13, r14
    r13 = t227;

    // 0x1420d07e0: imul r13, r14
    r13 = t228;

    // 0x1420d07e4: mov rcx, r13
    rcx = v12231;

    // 0x1420d07e7: shr rcx, 0x3c
    rcx = t229;

    // 0x1420d07eb: mov rax, r13
    rax = v12231;

    // 0x1420d07ee: shr rax, 0x20
    rax = t230;

    // 0x1420d07f2: shr rax, cl
    rax = t231;

    // 0x1420d07f5: xor rax, r13
    rax = t232;

    // 0x1420d07f8: imul rax, r14
    rax = t233;

    // 0x1420d07fc: xor rax, rdi
    rax = t234;

    // 0x1420d0809: mov r8, rsi
    r8 = v12155;

    // 0x1420d080c: xor r8, r14
    r8 = t235;

    // 0x1420d080f: imul r8, r14
    r8 = t236;

    // 0x1420d0813: mov rcx, r8
    rcx = v12289;

    // 0x1420d0816: shr rcx, 0x3c
    rcx = t237;

    // 0x1420d081a: mov r13, r8
    r13 = v12289;

    // 0x1420d081d: shr r13, 0x20
    r13 = t238;

    // 0x1420d0821: shr r13, cl
    r13 = t239;

    // 0x1420d082e: xor rcx, rax
    rcx = t240;

    // 0x1420d0831: xor r13, r8
    r13 = t241;

    // 0x1420d0834: imul r13, r14
    r13 = t242;

    // 0x1420d0838: xor r13, rdi
    r13 = t243;

    // 0x1420d0845: xor rax, r13
    rax = t244;

    // 0x1420d0848: or rax, rcx
    rax = t245;

    // 0x1420d0855: mov r14, rsi
    r14 = v12155;

    // 0x1420d0858: xor r14, r8
    r14 = t246;

    // 0x1420d085b: imul r14, r8
    r14 = t247;

    // 0x1420d085f: mov rcx, r14
    rcx = v12372;

    // 0x1420d0862: shr rcx, 0x3c
    rcx = t248;

    // 0x1420d0866: mov r13, r14
    r13 = v12372;

    // 0x1420d0869: shr r13, 0x20
    r13 = t249;

    // 0x1420d086d: shr r13, cl
    r13 = t250;

    // 0x1420d0870: xor r13, r14
    r13 = t251;

    // 0x1420d0873: imul r13, r8
    r13 = t252;

    // 0x1420d0877: xor r13, rdi
    r13 = t253;

    // 0x1420d0884: xor rcx, r13
    rcx = t254;

    // 0x1420d08a0: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v9846;

    // 0x1420d08aa: mov r9, qword ptr [rbp - 0x10]
    r9 = v9802;

    // 0x1420d08b1: lea r13, [r11 + r12]
    r13 = v11869;

    // 0x1420d08cd: imul r14, rdx
    r14 = v12491;

    // 0x1420d08d4: or rcx, rax
    rcx = t255;

    // 0x1420d08d7: sete r8b
    r8 = t256;

    // 0x1420d08e5: xor rsi, rax
    rsi = t257;

    // 0x1420d08e8: imul rsi, rax
    rsi = t258;

    // 0x1420d08ec: mov rcx, rsi
    rcx = v12541;

    // 0x1420d08ef: shr rcx, 0x3c
    rcx = t259;

    // 0x1420d08f3: mov rdx, rsi
    rdx = v12541;

    // 0x1420d08f6: shr rdx, 0x20
    rdx = t260;

    // 0x1420d08fa: shr rdx, cl
    rdx = t261;

    // 0x1420d08fd: xor rdx, rsi
    rdx = t262;

    // 0x1420d0900: imul rdx, rax
    rdx = t263;

    // 0x1420d0904: xor rdx, rdi
    rdx = t264;

    // 0x1420d090e: sub rdx, r10
    rdx = t265;

    // 0x1420d0911: sub rdx, r11
    rdx = t266;

    // 0x1420d0914: sub rdx, r12
    rdx = v12607;

    // 0x1420d0917: sub rdx, r14
    rdx = t267;

    // 0x1420d0924: add rcx, rdx
    rcx = t268;

    // 0x1420d0931: and r8d, r9d
    r8 = t269;

    // 0x1420d0934: imul rcx, r8
    rcx = t270;

    // 0x1420d0938: mov r9, r8
    r9 = v12658;

    // 0x1420d0948: add r13, rcx
    r13 = t271;

    // 0x1420d0952: mov r8, qword ptr [rbp - 0x130]
    r8 = v11580;

    // 0x1420d095d: mov r12, rbx
    r12 = v12466;

    // 0x1420d0969: mov rdx, qword ptr [rbp - 0x48]
    rdx = v9910;

    // 0x1420d096d: mov rax, rdx
    rax = v12728;

    // 0x1420d0970: shr rax, cl
    rax = t272;

    // 0x1420d0978: mov rdi, rdx
    rdi = v12728;

    // 0x1420d097b: sub rdi, rax
    rdi = t273;

    // 0x1420d097e: or r15, qword ptr [rbp - 0x100]
    r15 = v11856;

    // 0x1420d0992: setne dl
    rdx = t274;

    // 0x1420d0995: or dl, bl
    rdx = t274;

    // 0x1420d0997: and dl, cl
    rdx = t275;

    // 0x1420d09a0: or rdx, r15
    rdx = v12753;

    // 0x1420d09a3: imul rdx, rdi
    rdx = v12745;

    // 0x1420d09b0: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v10150;

    // 0x1420d09ba: sub rsi, rax
    rsi = t276;

    // 0x1420d09bd: add rax, rdx
    rax = t277;

    // 0x1420d09c0: sub rsi, rdx
    rsi = t278;

    // 0x1420d09c3: sub rdi, rdx
    rdi = t279;

    // 0x1420d09c6: imul rsi, qword ptr [rbp - 0x20]
    rsi = v12869;

    // 0x1420d09cb: add rax, rsi
    rax = t280;

    // 0x1420d09ce: sub rdi, rsi
    rdi = t281;

    // 0x1420d09d1: imul rdi, r9
    rdi = t282;

    // 0x1420d09d5: mov r13, r9
    r13 = v12669;

    // 0x1420d09d8: add rdi, rax
    rdi = t283;

    // 0x1420d09e9: mov r11, qword ptr [rbp - 0x60]
    r11 = v9936;

    // 0x1420d09fb: mov rax, r11
    rax = v12932;

    // 0x1420d0a01: mov r9, rax
    r9 = v12942;

    // 0x1420d0a04: add rdx, rcx
    rdx = v12934;

    // 0x1420d0a07: mov r10, qword ptr [rbp - 0x68]
    r10 = v9923;

    // 0x1420d0a0f: add r14, rdx
    r14 = v12949;

    // 0x1420d0a1e: mov rdx, qword ptr [rbp - 0x28]
    rdx = v11108;

    // 0x1420d0a24: mov rcx, rdx
    rcx = v12984;

    // 0x1420d0a27: mov r8, rdx
    r8 = v12984;

    // 0x1420d0a4a: mov rax, rcx
    rax = v13006;

    // 0x1420d0a50: mov rbx, rax
    rbx = v13020;

    // 0x1420d0a53: add rdx, rdi
    rdx = v13012;

    // 0x1420d0a5e: add rsi, rdx
    rsi = v13027;

    // 0x1420d0a61: add rbx, r9
    rbx = v12947;

    // 0x1420d0a7f: mov rax, r11
    rax = v12932;

    // 0x1420d0a85: mov r11, rax
    r11 = v13077;

    // 0x1420d0a88: add rdx, rdi
    rdx = v13069;

    // 0x1420d0a8f: add r10, rdx
    r10 = v13084;

    // 0x1420d0aaa: mov rax, rcx
    rax = v13006;

    // 0x1420d0ab0: mov r9, rax
    r9 = v13114;

    // 0x1420d0ab3: add rdx, rdi
    rdx = v13106;

    // 0x1420d0aba: add r8, rdx
    r8 = v13121;

    // 0x1420d0abd: add r9, r11
    r9 = v13082;

    // 0x1420d0ac3: mov rax, qword ptr [rbp - 0x40]
    rax = v9665;

    // 0x1420d0ac7: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9895;

    // 0x1420d0ae9: or r15d, r13d
    r15 = t284;

    // 0x1420d0aec: mov r10, qword ptr [rbp - 0xe8]
    r10 = v11604;

    // 0x1420d0af3: or r15d, r10d
    r15 = t284;

    // 0x1420d0af6: mov rax, r15
    rax = v13226;

    // 0x1420d0b04: add rdx, r8
    rdx = v13240;

    // 0x1420d0b07: add rax, rbx
    rax = v13051;

    // 0x1420d0b1f: mov r14, qword ptr [rbp - 0xf0]
    r14 = v10070;

    // 0x1420d0b26: and rax, r14
    rax = t285;

    // 0x1420d0b29: add rax, rax
    rax = t286;

    // 0x1420d0b36: lea rcx, [r14 + rsi]
    rcx = t287;

    // 0x1420d0b3a: mov rdi, rcx
    rdi = v13322;

    // 0x1420d0b3d: sub rcx, rax
    rcx = t288;

    // 0x1420d0b40: mov r11, qword ptr [rbp - 0xb8]
    r11 = v11431;

    // 0x1420d0b47: mov rdx, r11
    rdx = v13334;

    // 0x1420d0b4a: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v10318;

    // 0x1420d0b63: add r9, rbx
    r9 = v13338;

    // 0x1420d0b66: or r10, qword ptr [rbp - 0x110]
    r10 = v11468;

    // 0x1420d0b77: and rdi, rax
    rdi = t289;

    // 0x1420d0b7a: mov r8, r14
    r8 = v13303;

    // 0x1420d0b7d: shr r14, 0x24
    r14 = t290;

    // 0x1420d0b81: shr r8, 0x23
    r8 = t291;

    // 0x1420d0b85: and r8d, 0x9bcce8d
    r8 = t292;

    // 0x1420d0b8f: adc r14d, 0
    r14 = t293;

    // 0x1420d0b93: and rcx, rax
    rcx = t294;

    // 0x1420d0b99: sbb r14d, r8d
    r14 = t295;

    // 0x1420d0ba6: mov rdi, qword ptr [rbp - 0x70]
    rdi = v10652;

    // 0x1420d0baa: mov r8, qword ptr [rbp - 0x148]
    r8 = v10808;

    // 0x1420d0bb5: add r14d, 0x4de6746
    r14 = t296;

    // 0x1420d0bbc: shl r14, 0x24
    r14 = t297;

    // 0x1420d0bc0: or r14, rcx
    r14 = t298;

    // 0x1420d0bd5: sub rcx, rbx
    rcx = v13492;

    // 0x1420d0bd8: lea rdx, [rcx + r14]
    rdx = v13472;

    // 0x1420d0be0: imul rdx, r10
    rdx = v13504;

    // 0x1420d0be4: add r9, rdx
    r9 = v13517;

    // 0x1420d0be7: mov rax, qword ptr [rbp - 0xd0]
    rax = v9949;

    // 0x1420d0bee: add rax, rcx
    rax = v13529;

    // 0x1420d0bf1: sub rax, rdx
    rax = t299;

    // 0x1420d0bf4: add rcx, qword ptr [rbp - 0x118]
    rcx = v10057;

    // 0x1420d0bfb: sub rcx, rdx
    rcx = t300;

    // 0x1420d0bfe: mov rdx, rax
    rdx = v13539;

    // 0x1420d0c01: mov r14, qword ptr [rbp - 0x18]
    r14 = v12753;

    // 0x1420d0c05: imul rdx, r14
    rdx = v13563;

    // 0x1420d0c09: add r9, rdx
    r9 = t301;

    // 0x1420d0c0c: sub rcx, rdx
    rcx = t302;

    // 0x1420d0c0f: sub rax, rdx
    rax = t303;

    // 0x1420d0c12: mov rdi, qword ptr [rbp - 0x20]
    rdi = v12499;

    // 0x1420d0c16: imul rcx, rdi
    rcx = v13579;

    // 0x1420d0c1a: add r9, rcx
    r9 = t304;

    // 0x1420d0c1d: sub rax, rcx
    rax = t305;

    // 0x1420d0c27: imul rax, r13
    rax = t306;

    // 0x1420d0c2b: add rax, r9
    rax = t307;

    // 0x1420d0c42: mov rsi, qword ptr [rbp - 0x50]
    rsi = v9962;

    // 0x1420d0c46: sub rax, rsi
    rax = t308;

    // 0x1420d0c53: add rcx, rax
    rcx = t309;

    // 0x1420d0c56: imul rcx, r10
    rcx = v13672;

    // 0x1420d0c64: imul rax, rsi
    rax = t310;

    // 0x1420d0c68: lea rdx, [rcx + rsi]
    rdx = t311;

    // 0x1420d0c76: imul rsi, r9
    rsi = t312;

    // 0x1420d0c7a: sub rax, rcx
    rax = t313;

    // 0x1420d0c7d: sub rsi, rcx
    rsi = t314;

    // 0x1420d0c80: imul rax, r14
    rax = v13698;

    // 0x1420d0c84: add rdx, rax
    rdx = t315;

    // 0x1420d0c87: sub rsi, rax
    rsi = t316;

    // 0x1420d0c8a: mov rax, r13
    rax = v12909;

    // 0x1420d0c8d: or rax, rdi
    rax = t317;

    // 0x1420d0c94: imul rsi, rax
    rsi = t318;

    // 0x1420d0c98: add rsi, rdx
    rsi = t319;

    // 0x1420d0c9f: mov rcx, rax
    rcx = v13736;

    // 0x1420d0ca2: or rcx, r14
    rcx = t320;

    // 0x1420d0ca5: mov r12, r14
    r12 = v13565;

    // 0x1420d0ca8: or rcx, qword ptr [rbp - 0x58]
    rcx = v13779;

    // 0x1420d0cb6: imul rax, rcx
    rax = t321;

    // 0x1420d0cc8: add rdx, rax
    rdx = t322;

    // 0x1420d0ccb: imul rdx, qword ptr [rbp - 0x90]
    rdx = t323;

    // 0x1420d0ce9: imul rax, rcx
    rax = t324;

    // 0x1420d0ced: add rax, qword ptr [rbp - 0x88]
    rax = t325;

    // 0x1420d0cfb: or r15, qword ptr [rbp - 0x28]
    r15 = v13226;

    // 0x1420d0d09: imul rcx, r15
    rcx = t326;

    // 0x1420d0d17: mov rax, r15
    rax = v13866;

    // 0x1420d0d1a: mul rdx
    rax = t327;
    rdx = t328;

    // 0x1420d0d1d: add rdx, rcx
    rdx = t329;

    // 0x1420d0d2a: add rax, rcx
    rax = t330;

    // 0x1420d0d37: adc rcx, rdx
    rcx = t331;

    // 0x1420d0d3a: mov rdx, qword ptr [rbp - 0x98]
    rdx = v10001;

    // 0x1420d0d45: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v9988;

    // 0x1420d0d5a: add rdx, rsi
    rdx = v13924;

    // 0x1420d0d5d: add rdx, rcx
    rdx = v13918;

    // 0x1420d0d67: mov rax, r11
    rax = v13334;

    // 0x1420d0d6a: mov r9, qword ptr [rbp - 0xa8]
    r9 = v10014;

    // 0x1420d0d83: add rbx, r9
    rbx = v13973;

    // 0x1420d0d86: mov rsi, qword ptr [rbp - 0x48]
    rsi = v9910;

    // 0x1420d0d8a: mov rcx, rsi
    rcx = v13993;

    // 0x1420d0d8d: shr rcx, 0x24
    rcx = t332;

    // 0x1420d0d96: mov edi, ecx
    rdi = t333;

    // 0x1420d0d98: or edi, edx
    rdi = t334;

    // 0x1420d0d9a: lea r8, [rsi - 1]
    r8 = t335;

    // 0x1420d0d9e: mov r10, rsi
    r10 = v13993;

    // 0x1420d0dab: and r8, r11
    r8 = t336;

    // 0x1420d0db3: setne sil
    rsi = t337;

    // 0x1420d0db7: add esi, ecx
    rsi = t338;

    // 0x1420d0db9: mov rcx, r10
    rcx = v14019;

    // 0x1420d0dbc: and rcx, r11
    rcx = t339;

    // 0x1420d0dc2: sbb esi, edi
    rsi = t340;

    // 0x1420d0dc4: add esi, edx
    rsi = t341;

    // 0x1420d0dd4: mov r13, r15
    r13 = v14093;

    // 0x1420d0dd7: sub r13, r9
    r13 = t342;

    // 0x1420d0dda: shl rsi, 0x24
    rsi = t343;

    // 0x1420d0dde: add rsi, rcx
    rsi = t344;

    // 0x1420d0def: imul r11, qword ptr [rbp - 0x108]
    r11 = t345;

    // 0x1420d0df7: mov rax, qword ptr [rbp - 0xc8]
    rax = v10150;

    // 0x1420d0e00: or ecx, r11d
    rcx = t346;

    // 0x1420d0e03: lea r14d, [rax + r11]
    r14 = t347;

    // 0x1420d0e07: mov rdx, rax
    rdx = v14130;

    // 0x1420d0e0a: mov eax, r14d
    rax = t347;

    // 0x1420d0e10: add rsi, r13
    rsi = t348;

    // 0x1420d0e13: imul rsi, qword ptr [rbp - 0x10]
    rsi = v14157;

    // 0x1420d0e18: add rbx, rsi
    rbx = t349;

    // 0x1420d0e1b: sub r15, rsi
    r15 = t350;

    // 0x1420d0e1e: mov rcx, r15
    rcx = v14177;

    // 0x1420d0e21: imul rcx, r12
    rcx = v14185;

    // 0x1420d0e2c: add rbx, rcx
    rbx = t351;

    // 0x1420d0e3e: and eax, edi
    rax = t352;

    // 0x1420d0e43: mov rcx, rdx
    rcx = v14145;

    // 0x1420d0e50: mov rbx, r11
    rbx = v14126;

    // 0x1420d0e53: shr rbx, 0x1b
    rbx = t353;

    // 0x1420d0e57: lea r12d, [rcx + rbx]
    r12 = t354;

    // 0x1420d0e5b: or ecx, ebx
    rcx = t355;

    // 0x1420d0e63: seta r9b
    r9 = t356;

    // 0x1420d0e6d: seta r8b
    r8 = t357;

    // 0x1420d0e71: mov eax, r8d
    rax = t358;

    // 0x1420d0e78: add r12d, r9d
    r12 = t359;

    // 0x1420d0e7b: mov r8d, r12d
    r8 = t359;

    // 0x1420d0e7e: and r8d, edi
    r8 = t360;

    // 0x1420d0e81: sub r12d, ecx
    r12 = t361;

    // 0x1420d0e84: sub r12d, eax
    r12 = t362;

    // 0x1420d0e87: and edi, r12d
    rdi = t363;

    // 0x1420d0e8a: shl r12, 0x1b
    r12 = t364;

    // 0x1420d0e8e: or r14, r12
    r14 = v14374;

    // 0x1420d0e91: mov rax, rdx
    rax = v14145;

    // 0x1420d0e98: shr r11, 0x36
    r11 = t365;

    // 0x1420d0e9f: or r12d, r11d
    r12 = t366;

    // 0x1420d0ea7: seta dl
    rdx = t367;

    // 0x1420d0eaa: add ebx, r9d
    rbx = t368;

    // 0x1420d0eb6: sete r10b
    r10 = t369;

    // 0x1420d0eba: and r10d, r9d
    r10 = t370;

    // 0x1420d0ebd: or r10d, edx
    r10 = t371;

    // 0x1420d0ec5: mov rdi, qword ptr [rbp - 0x138]
    rdi = v7976;

    // 0x1420d0ecc: mov r8, qword ptr [rbp - 0xf8]
    r8 = v12681;

    // 0x1420d0ed6: mov r8, qword ptr [rbp - 0x78]
    r8 = v12911;

    // 0x1420d0ede: mov r8, qword ptr [rbp - 0x68]
    r8 = v13263;

    // 0x1420d0ee6: mov r8, qword ptr [rbp - 0x60]
    r8 = v13282;

    // 0x1420d0eee: mov r8, qword ptr [rbp - 0xd0]
    r8 = v13632;

    // 0x1420d0ef9: mov r8, qword ptr [rbp - 0x50]
    r8 = v13758;

    // 0x1420d0f01: mov r8, qword ptr [rbp - 0x90]
    r8 = v13822;

    // 0x1420d0f0f: mov r8, qword ptr [rbp - 0x88]
    r8 = v13847;

    // 0x1420d0f1d: mov r8, qword ptr [rbp - 0xa0]
    r8 = v13928;

    // 0x1420d0f2b: mov r8, qword ptr [rbp - 0x98]
    r8 = v13952;

    // 0x1420d0f39: mov r8, rdi
    r8 = v14487;

    // 0x1420d0f3c: seta dl
    rdx = t372;

    // 0x1420d0f3f: mov ebx, dword ptr [rbp - 0x80]
    rbx = t373;

    // 0x1420d0f42: add ecx, ebx
    rcx = t374;

    // 0x1420d0f44: neg ecx
    rcx = t375;

    // 0x1420d0f4e: sete dil
    rdi = t376;

    // 0x1420d0f52: and edi, ebx
    rdi = t377;

    // 0x1420d0f54: or edi, edx
    rdi = t378;

    // 0x1420d0f56: add edi, r12d
    rdi = t379;

    // 0x1420d0f59: add eax, r11d
    rax = t380;

    // 0x1420d0f5c: add eax, r10d
    rax = t381;

    // 0x1420d0f5f: sub eax, edi
    rax = t382;

    // 0x1420d0f6b: and rcx, r14
    rcx = t383;

    // 0x1420d0f6e: shl rax, 0x36
    rax = t384;

    // 0x1420d0f72: or rcx, rax
    rcx = t385;

    // 0x1420d0f75: sub r13, rsi
    r13 = t386;

    // 0x1420d0f78: add r13, rcx
    r13 = t387;

    // 0x1420d0f7b: mov rax, qword ptr [rbp - 0xa8]
    rax = v14187;

    // 0x1420d0f82: sub r13, rax
    r13 = t388;

    // 0x1420d0f85: sub r15, rax
    r15 = t389;

    // 0x1420d0f88: mov r10, qword ptr [rbp - 0x20]
    r10 = v12499;

    // 0x1420d0f8c: imul r13, r10
    r13 = v14753;

    // 0x1420d0f90: mov rax, qword ptr [rbp - 0x48]
    rax = v14202;

    // 0x1420d0f94: add rax, r13
    rax = t390;

    // 0x1420d0f97: sub r15, r13
    r15 = t391;

    // 0x1420d0f9a: mov r11, qword ptr [rbp - 0xb0]
    r11 = v12909;

    // 0x1420d0fa1: imul r15, r11
    r15 = t392;

    // 0x1420d0fa5: add r15, rax
    r15 = t393;

    // 0x1420d0fa8: mov r12, r8
    r12 = v14619;

    // 0x1420d0fbc: mov r9, qword ptr [rbp - 0x140]
    r9 = v10027;

    // 0x1420d0fc7: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v11431;

    // 0x1420d0fce: mov rsi, rbx
    rsi = v14828;

    // 0x1420d0fe3: add rax, rdx
    rax = v14824;

    // 0x1420d1014: add rsi, rdi
    rsi = v14864;

    // 0x1420d1033: add rdi, rdx
    rdi = v14852;

    // 0x1420d1036: mov r14, qword ptr [rbp - 0x10]
    r14 = v13358;

    // 0x1420d103e: sub rdx, rdi
    rdx = v14852;

    // 0x1420d1041: add rsi, rdx
    rsi = v14902;

    // 0x1420d1044: add r8, rdx
    r8 = v14902;

    // 0x1420d1047: add rdi, rax
    rdi = v14842;

    // 0x1420d104a: mov r13, qword ptr [rbp - 0x18]
    r13 = v12753;

    // 0x1420d1052: sub r8, rsi
    r8 = v14918;

    // 0x1420d1055: add rdi, rsi
    rdi = v14936;

    // 0x1420d1058: mov r15, qword ptr [rbp - 0x70]
    r15 = v13736;

    // 0x1420d1060: add rdi, r8
    rdi = v14958;

    // 0x1420d106b: mov rsi, rbx
    rsi = v14828;

    // 0x1420d106e: mov r9, qword ptr [rbp - 0x108]
    r9 = v10029;

    // 0x1420d109f: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v9846;

    // 0x1420d10c0: imul r8, qword ptr [rbp - 0xf0]
    r8 = t394;

    // 0x1420d10c8: mov rdi, rdx
    rdi = v14997;

    // 0x1420d10cb: sub rdi, r9
    rdi = t395;

    // 0x1420d10ce: add rsi, rdi
    rsi = t396;

    // 0x1420d10d1: imul rsi, r14
    rsi = v15038;

    // 0x1420d10d5: sub rdi, rsi
    rdi = t397;

    // 0x1420d10d8: add r8, rdi
    r8 = t398;

    // 0x1420d10db: add rdi, rcx
    rdi = t399;

    // 0x1420d10de: add rax, r9
    rax = v14983;

    // 0x1420d10eb: imul r9, rcx
    r9 = t400;

    // 0x1420d10ef: add rax, rsi
    rax = t401;

    // 0x1420d10f2: sub rdx, rsi
    rdx = t402;

    // 0x1420d10f5: add rdx, r9
    rdx = t403;

    // 0x1420d10f8: imul r8, r13
    r8 = v15058;

    // 0x1420d10fc: add rax, r8
    rax = t404;

    // 0x1420d10ff: sub rdi, r8
    rdi = t405;

    // 0x1420d1102: sub rdx, r8
    rdx = t406;

    // 0x1420d1105: imul rdi, r10
    rdi = v15124;

    // 0x1420d1109: add rax, rdi
    rax = t407;

    // 0x1420d110c: sub rdx, rdi
    rdx = t408;

    // 0x1420d110f: imul rdx, r11
    rdx = t409;

    // 0x1420d1113: add rdx, rax
    rdx = t410;

    // 0x1420d111e: mov rax, r13
    rax = v14934;

    // 0x1420d1121: mov rsi, qword ptr [rbp - 0x178]
    rsi = v10031;

    // 0x1420d1128: imul rax, rsi
    rax = v15185;

    // 0x1420d1136: imul rcx, rax
    rcx = t411;

    // 0x1420d113a: add rcx, rsi
    rcx = t412;

    // 0x1420d1147: imul rdx, rsi
    rdx = t413;

    // 0x1420d1155: imul rsi, rax
    rsi = t414;

    // 0x1420d1159: add rsi, rdx
    rsi = t415;

    // 0x1420d115c: imul rsi, r15
    rsi = t416;

    // 0x1420d1160: add rsi, rcx
    rsi = t417;

    // 0x1420d1178: mov rdx, qword ptr [rbp - 0x180]
    rdx = v10044;

    // 0x1420d117f: sub rax, rdx
    rax = t418;

    // 0x1420d118c: add rcx, rax
    rcx = t419;

    // 0x1420d118f: imul rcx, r14
    rcx = v15269;

    // 0x1420d119d: imul rax, rdx
    rax = t420;

    // 0x1420d11ab: imul rsi, rdx
    rsi = t421;

    // 0x1420d11af: add rdx, rcx
    rdx = t422;

    // 0x1420d11b2: sub rax, rcx
    rax = t423;

    // 0x1420d11b5: sub rsi, rcx
    rsi = t424;

    // 0x1420d11b8: imul rax, r13
    rax = v15301;

    // 0x1420d11bc: add rdx, rax
    rdx = t425;

    // 0x1420d11bf: sub rsi, rax
    rsi = t426;

    // 0x1420d11c2: imul rsi, r15
    rsi = t427;

    // 0x1420d11c6: add rsi, rdx
    rsi = t428;

    // 0x1420d11c9: mov rbx, qword ptr [rbp - 0x118]
    rbx = v10057;

    // 0x1420d11d0: mov rax, qword ptr [rbp - 0x40]
    rax = v13472;

    // 0x1420d11d4: sub rbx, rax
    rbx = t429;

    // 0x1420d11d7: imul rbx, qword ptr [rbp - 0x30]
    rbx = t430;

    // 0x1420d11dc: add rbx, rax
    rbx = t431;

    // 0x1420d11e9: mov r15, qword ptr [rbp - 0x190]
    r15 = v10096;

    // 0x1420d11f0: mov rax, r15
    rax = v15375;

    // 0x1420d11f6: mov r11, rax
    r11 = v15379;

    // 0x1420d1207: add rdx, rax
    rdx = v15388;

    // 0x1420d120a: mov r14, qword ptr [rbp - 0x198]
    r14 = v10083;

    // 0x1420d1215: add rdi, rdx
    rdi = v15392;

    // 0x1420d1218: mov r13, qword ptr [rbp - 0x28]
    r13 = v12984;

    // 0x1420d121c: mov r10, r13
    r10 = v15414;

    // 0x1420d123b: mov rax, r10
    rax = v15418;

    // 0x1420d1241: mov r9, rax
    r9 = v15432;

    // 0x1420d1244: add rdx, r8
    rdx = v15424;

    // 0x1420d1247: mov r8, r13
    r8 = v15414;

    // 0x1420d1252: add rcx, rdx
    rcx = v15439;

    // 0x1420d1255: add r9, r11
    r9 = v15384;

    // 0x1420d127b: mov rax, r15
    rax = v15375;

    // 0x1420d1281: mov rdi, rax
    rdi = v15502;

    // 0x1420d1284: add rdx, rsi
    rdx = v15494;

    // 0x1420d1287: mov rax, r14
    rax = v15400;

    // 0x1420d128e: add rax, rdx
    rax = v15509;

    // 0x1420d1291: mov r14, rax
    r14 = v15523;

    // 0x1420d12ac: mov rax, r10
    rax = v15418;

    // 0x1420d12b2: mov r10, rax
    r10 = v15543;

    // 0x1420d12b5: add rdx, rsi
    rdx = v15535;

    // 0x1420d12bc: add r8, rdx
    r8 = v15550;

    // 0x1420d12bf: add r10, rdi
    r10 = v15507;

    // 0x1420d12c5: mov r13, qword ptr [rbp - 0x38]
    r13 = v13226;

    // 0x1420d12cd: mov rax, r13
    rax = v15586;

    // 0x1420d12d3: add rdx, r8
    rdx = v15588;

    // 0x1420d12d6: add rax, r9
    rax = v15465;

    // 0x1420d12f4: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v10318;

    // 0x1420d12fb: mov rax, qword ptr [rbp - 0xc8]
    rax = v10150;

    // 0x1420d1302: sub rsi, rax
    rsi = v15656;

    // 0x1420d1305: mov rcx, qword ptr [rbp - 0x10]
    rcx = v13358;

    // 0x1420d130d: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v10109;

    // 0x1420d1314: sub rdx, rax
    rdx = v15674;

    // 0x1420d1317: add rax, rcx
    rax = v15670;

    // 0x1420d131a: sub rdx, rcx
    rdx = v15676;

    // 0x1420d131d: sub rsi, rcx
    rsi = v15660;

    // 0x1420d1320: mov rcx, rdx
    rcx = v15692;

    // 0x1420d1323: imul rcx, qword ptr [rbp - 0x18]
    rcx = v15708;

    // 0x1420d1328: add rax, rcx
    rax = v15710;

    // 0x1420d132b: sub rsi, rcx
    rsi = t432;

    // 0x1420d132e: sub rdx, rcx
    rdx = t433;

    // 0x1420d1331: imul rsi, qword ptr [rbp - 0x20]
    rsi = v15722;

    // 0x1420d1336: add rax, rsi
    rax = t434;

    // 0x1420d1339: sub rdx, rsi
    rdx = t435;

    // 0x1420d133c: imul rdx, qword ptr [rbp - 0xb0]
    rdx = t436;

    // 0x1420d1344: add rdx, rax
    rdx = t437;

    // 0x1420d1347: mov rbx, rdx
    rbx = v15762;

    // 0x1420d1354: mov r14, qword ptr [rbp - 0x1a8]
    r14 = v10135;

    // 0x1420d135b: mov rax, r14
    rax = v15774;

    // 0x1420d1361: mov r9, rax
    r9 = v15778;

    // 0x1420d1372: add rdx, rax
    rdx = v15787;

    // 0x1420d1375: mov r11, qword ptr [rbp - 0x1b0]
    r11 = v10122;

    // 0x1420d1380: add rsi, rdx
    rsi = v15791;

    // 0x1420d1383: mov r15, qword ptr [rbp - 0x28]
    r15 = v12984;

    // 0x1420d1387: mov rcx, r15
    rcx = v15813;

    // 0x1420d13a6: mov rax, r15
    rax = v15817;

    // 0x1420d13ac: mov rdi, rax
    rdi = v15831;

    // 0x1420d13af: add rdx, r10
    rdx = v15823;

    // 0x1420d13ba: add r8, rdx
    r8 = v15838;

    // 0x1420d13bd: add rdi, r9
    rdi = v15783;

    // 0x1420d13cd: mov rax, r14
    rax = v15774;

    // 0x1420d13d3: mov r9, rax
    r9 = v15882;

    // 0x1420d13e4: add rdx, rax
    rdx = v15891;

    // 0x1420d13e7: mov rax, r11
    rax = v15799;

    // 0x1420d13ee: add rax, rdx
    rax = v15895;

    // 0x1420d13f1: mov r14, rax
    r14 = v15909;

    // 0x1420d140c: mov rax, r15
    rax = v15817;

    // 0x1420d1412: mov rsi, rax
    rsi = v15929;

    // 0x1420d1415: add rdx, r10
    rdx = v15921;

    // 0x1420d141c: add rcx, rdx
    rcx = v15936;

    // 0x1420d141f: add rsi, r9
    rsi = v15887;

    // 0x1420d142d: mov rax, r13
    rax = v15586;

    // 0x1420d1437: add rdx, rcx
    rdx = v15990;

    // 0x1420d143a: add rax, rdi
    rax = v15862;

    // 0x1420d1461: mov r9, qword ptr [rbp - 0xb8]
    r9 = v11431;

    // 0x1420d146c: mov rdx, qword ptr [rbp - 0x170]
    rdx = v11675;

    // 0x1420d1473: sub rdx, rcx
    rdx = v16056;

    // 0x1420d1483: mov r8, qword ptr [rbp - 0xe8]
    r8 = v11604;

    // 0x1420d148e: add rax, rcx
    rax = v16052;

    // 0x1420d149b: sub rcx, rax
    rcx = v16090;

    // 0x1420d149e: imul rcx, qword ptr [rbp - 0x100]
    rcx = v16092;

    // 0x1420d14a6: mov rdx, qword ptr [rbp - 0x160]
    rdx = v12115;

    // 0x1420d14ad: sub rdx, rax
    rdx = v16104;

    // 0x1420d14b3: mov rsi, rdx
    rsi = v16114;

    // 0x1420d14cb: mov rsi, qword ptr [rbp - 0x158]
    rsi = v12581;

    // 0x1420d14d2: sub rsi, rax
    rsi = v16138;

    // 0x1420d14d5: sub rsi, rcx
    rsi = t438;

    // 0x1420d14d8: sub rsi, rdx
    rsi = v16148;

    // 0x1420d14db: mov rdi, rsi
    rdi = v16156;

    // 0x1420d14e8: add rsi, rdi
    rsi = t439;

    // 0x1420d14eb: add rax, qword ptr [rbp - 0x128]
    rax = v9897;

    // 0x1420d14f5: add rax, rdx
    rax = v16184;

    // 0x1420d1505: mov r10, qword ptr [rbp - 0xb0]
    r10 = v12909;

    // 0x1420d150c: imul rsi, r10
    rsi = t440;

    // 0x1420d1510: add rcx, rsi
    rcx = t441;

    // 0x1420d1541: add rcx, rdx
    rcx = v16247;

    // 0x1420d1544: imul rcx, qword ptr [rbp - 0x110]
    rcx = v16249;

    // 0x1420d154f: mov rsi, r8
    rsi = v16076;

    // 0x1420d1556: sub rdx, rsi
    rdx = v16261;

    // 0x1420d1559: mov r9, rsi
    r9 = v16271;

    // 0x1420d1570: imul rsi, qword ptr [rbp - 0x18]
    rsi = v16295;

    // 0x1420d1585: imul rdi, qword ptr [rbp - 0x20]
    rdi = v16317;

    // 0x1420d159a: imul r8, r10
    r8 = t442;

    // 0x1420d159e: add rax, qword ptr [rbp - 0x120]
    rax = v9667;

    // 0x1420d15a8: add rax, r9
    rax = v16359;

    // 0x1420d15b1: add rax, r8
    rax = t443;

    // 0x1420d15be: add rcx, rax
    rcx = t444;

    // 0x1420d15c1: add rcx, qword ptr [rbp - 0xf8]
    rcx = t445;

    // 0x1420d15cf: pop rbp
    rbp = v9594;

    // 0x1403e81dd: mov rsp, r12
    rsp = v14807;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v14502;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v14541;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v14554;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v14567;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v14799;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v14962;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v15164;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v15229;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v15341;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v15365;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v15770;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v16449;

    // 0x14014ff7b: mov rax, rcx
    rax = v16443;

    // 0x14014ff88: mov r10, rsi
    r10 = v16577;

    // 0x14014ff8b: imul r10, r8
    r10 = t446;

    // 0x14014ff8f: mov rbx, r10
    rbx = v16585;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t447;

    // 0x14014ff96: mov rcx, r10
    rcx = v16585;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t448;

    // 0x14014ff9d: shr rbx, cl
    rbx = t449;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v16499;

    // 0x14014ffa3: xor rbx, r10
    rbx = t450;

    // 0x14014ffa6: imul rbx, r8
    rbx = t451;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t452;

    // 0x14014ffad: shl rax, 0x30
    rax = t453;

    // 0x14014ffb1: or rax, r9
    rax = t454;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t455;

    // 0x14014ffc9: neg rcx
    rcx = t456;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t457;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t458;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t459;

    // 0x14014fff8: imul rdx, rbx
    rdx = t460;

    // 0x140150003: sub r9, rdx
    r9 = t461;

    // 0x140150006: mov rdx, rax
    rdx = v16641;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t462;
    *(uint8_t*)0x7fff001fee4e = t463;
    *(uint8_t*)0x7fff001fee4d = t464;
    *(uint8_t*)0x7fff001fee4c = t465;
    *(uint8_t*)0x7fff001fee4b = t466;
    *(uint8_t*)0x7fff001fee4a = t467;
    *(uint8_t*)0x7fff001fee49 = t468;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t469;
    *(uint8_t*)0x7fff001fee76 = t470;
    *(uint8_t*)0x7fff001fee75 = t471;
    *(uint8_t*)0x7fff001fee74 = t472;
    *(uint8_t*)0x7fff001fee73 = t473;
    *(uint8_t*)0x7fff001fee72 = t474;
    *(uint8_t*)0x7fff001fee71 = t475;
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
    *(uint8_t*)0x7fff001fee97 = t476;
    *(uint8_t*)0x7fff001fee96 = t477;
    *(uint8_t*)0x7fff001fee95 = t478;
    *(uint8_t*)0x7fff001fee94 = t479;
    *(uint8_t*)0x7fff001fee93 = t480;
    *(uint8_t*)0x7fff001fee92 = t481;
    *(uint8_t*)0x7fff001fee91 = t482;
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
    *(uint8_t*)0x7fff001feecf = t483;
    *(uint8_t*)0x7fff001feece = t484;
    *(uint8_t*)0x7fff001feecd = t485;
    *(uint8_t*)0x7fff001feecc = t486;
    *(uint8_t*)0x7fff001feecb = t487;
    *(uint8_t*)0x7fff001feeca = t488;
    *(uint8_t*)0x7fff001feec9 = t489;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t490;
    *(uint8_t*)0x7fff001fee26 = t491;
    *(uint8_t*)0x7fff001fee25 = t492;
    *(uint8_t*)0x7fff001fee24 = t493;
    *(uint8_t*)0x7fff001fee23 = t494;
    *(uint8_t*)0x7fff001fee22 = t495;
    *(uint8_t*)0x7fff001fee21 = t496;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t497;
    *(uint8_t*)0x7fff001fef2e = t498;
    *(uint8_t*)0x7fff001fef2d = t499;
    *(uint8_t*)0x7fff001fef2c = t500;
    *(uint8_t*)0x7fff001fef2b = t501;
    *(uint8_t*)0x7fff001fef2a = t502;
    *(uint8_t*)0x7fff001fef29 = t503;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t504;
    *(uint8_t*)0x7fff001fef3e = t505;
    *(uint8_t*)0x7fff001fef3d = t506;
    *(uint8_t*)0x7fff001fef3c = t507;
    *(uint8_t*)0x7fff001fef3b = t508;
    *(uint8_t*)0x7fff001fef3a = t509;
    *(uint8_t*)0x7fff001fef39 = t510;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t511;
    *(uint8_t*)0x7fff001fef46 = t512;
    *(uint8_t*)0x7fff001fef45 = t513;
    *(uint8_t*)0x7fff001fef44 = t514;
    *(uint8_t*)0x7fff001fef43 = t515;
    *(uint8_t*)0x7fff001fef42 = t516;
    *(uint8_t*)0x7fff001fef41 = t517;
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
    *(uint8_t*)0x7fff001fef67 = t518;
    *(uint8_t*)0x7fff001fef66 = t519;
    *(uint8_t*)0x7fff001fef65 = t520;
    *(uint8_t*)0x7fff001fef64 = t521;
    *(uint8_t*)0x7fff001fef63 = t522;
    *(uint8_t*)0x7fff001fef62 = t523;
    *(uint8_t*)0x7fff001fef61 = t524;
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
    *(uint8_t*)0x7fff001fef97 = t525;
    *(uint8_t*)0x7fff001fef96 = t526;
    *(uint8_t*)0x7fff001fef95 = t527;
    *(uint8_t*)0x7fff001fef94 = t528;
    *(uint8_t*)0x7fff001fef93 = t529;
    *(uint8_t*)0x7fff001fef92 = t530;
    *(uint8_t*)0x7fff001fef91 = t531;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t532;
    *(uint8_t*)0x7fff001fef9e = t533;
    *(uint8_t*)0x7fff001fef9d = t534;
    *(uint8_t*)0x7fff001fef9c = t535;
    *(uint8_t*)0x7fff001fef9b = t536;
    *(uint8_t*)0x7fff001fef9a = t537;
    *(uint8_t*)0x7fff001fef99 = t538;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t539;
    *(uint8_t*)0x7fff001fefb6 = t540;
    *(uint8_t*)0x7fff001fefb5 = t541;
    *(uint8_t*)0x7fff001fefb4 = t542;
    *(uint8_t*)0x7fff001fefb3 = t543;
    *(uint8_t*)0x7fff001fefb2 = t544;
    *(uint8_t*)0x7fff001fefb1 = t545;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x1403eb35d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142419721: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142419732: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1420cfecf: push rbp
    *(uint8_t*)0x7fff001fee37 = t518;
    *(uint8_t*)0x7fff001fee36 = t519;
    *(uint8_t*)0x7fff001fee35 = t520;
    *(uint8_t*)0x7fff001fee34 = t521;
    *(uint8_t*)0x7fff001fee33 = t522;
    *(uint8_t*)0x7fff001fee32 = t523;
    *(uint8_t*)0x7fff001fee31 = t524;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1420cff01: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3a6eb6517df890e9;

    // 0x1420cff15: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3a6eb6517df890ea;

    // 0x1420cff24: mov qword ptr [rbp - 0x120], r8
    *(uint64_t*)0x7fff001fed10 = v2838;

    // 0x1420cff5e: cmp r9, rsi
    *(bytes<0>*)<sym> = 0xf6b4a5dbb32e3652;

    // 0x1420cffe2: cmp r9, r8
    *(bytes<0>*)<sym> = 0x2ac6b7e208773c4;

    // 0x1420cffed: mov qword ptr [rbp - 0x128], r8
    *(uint64_t*)0x7fff001fed08 = v3068;

    // 0x1420cfff9: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t546;
    *(uint8_t*)0x7fff001fedee = t547;
    *(uint8_t*)0x7fff001feded = t548;
    *(uint8_t*)0x7fff001fedec = t549;
    *(uint8_t*)0x7fff001fedeb = t550;
    *(uint8_t*)0x7fff001fedea = t551;
    *(uint8_t*)0x7fff001fede9 = t552;
    *(uint64_t*)0x7fff001fede8 = v3081;

    // 0x1420d0002: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3094;

    // 0x1420d000b: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3107;

    // 0x1420d0014: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t553;
    *(uint8_t*)0x7fff001fed66 = t554;
    *(uint8_t*)0x7fff001fed65 = t555;
    *(uint8_t*)0x7fff001fed64 = t556;
    *(uint8_t*)0x7fff001fed63 = t557;
    *(uint8_t*)0x7fff001fed62 = t558;
    *(uint8_t*)0x7fff001fed61 = t559;
    *(uint64_t*)0x7fff001fed60 = v3120;

    // 0x1420d0020: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t560;
    *(uint8_t*)0x7fff001fede6 = t561;
    *(uint8_t*)0x7fff001fede5 = t562;
    *(uint8_t*)0x7fff001fede4 = t563;
    *(uint8_t*)0x7fff001fede3 = t564;
    *(uint8_t*)0x7fff001fede2 = t565;
    *(uint8_t*)0x7fff001fede1 = t566;
    *(uint64_t*)0x7fff001fede0 = v3133;

    // 0x1420d002c: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t567;
    *(uint8_t*)0x7fff001feda6 = t568;
    *(uint8_t*)0x7fff001feda5 = t569;
    *(uint8_t*)0x7fff001feda4 = t570;
    *(uint8_t*)0x7fff001feda3 = t571;
    *(uint8_t*)0x7fff001feda2 = t572;
    *(uint8_t*)0x7fff001feda1 = t573;
    *(uint64_t*)0x7fff001feda0 = v3146;

    // 0x1420d003b: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v3159;

    // 0x1420d004a: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v3172;

    // 0x1420d0059: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t574;
    *(uint8_t*)0x7fff001fed8e = t575;
    *(uint8_t*)0x7fff001fed8d = t576;
    *(uint8_t*)0x7fff001fed8c = t577;
    *(uint8_t*)0x7fff001fed8b = t578;
    *(uint8_t*)0x7fff001fed8a = t579;
    *(uint8_t*)0x7fff001fed89 = t580;
    *(uint64_t*)0x7fff001fed88 = v3185;

    // 0x1420d0078: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = t581;
    *(uint8_t*)0x7fff001fecbe = t582;
    *(uint8_t*)0x7fff001fecbd = t583;
    *(uint8_t*)0x7fff001fecbc = t584;
    *(uint8_t*)0x7fff001fecbb = t585;
    *(uint8_t*)0x7fff001fecba = t586;
    *(uint8_t*)0x7fff001fecb9 = t587;
    *(uint64_t*)0x7fff001fecb8 = v3202;

    // 0x1420d0087: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = t588;
    *(uint8_t*)0x7fff001fecb6 = t589;
    *(uint8_t*)0x7fff001fecb5 = t590;
    *(uint8_t*)0x7fff001fecb4 = t591;
    *(uint8_t*)0x7fff001fecb3 = t592;
    *(uint8_t*)0x7fff001fecb2 = t593;
    *(uint8_t*)0x7fff001fecb1 = t594;
    *(uint64_t*)0x7fff001fecb0 = v3215;

    // 0x1420d0096: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t595;
    *(uint8_t*)0x7fff001fed1e = t596;
    *(uint8_t*)0x7fff001fed1d = t597;
    *(uint8_t*)0x7fff001fed1c = t598;
    *(uint8_t*)0x7fff001fed1b = t599;
    *(uint8_t*)0x7fff001fed1a = t600;
    *(uint8_t*)0x7fff001fed19 = t601;
    *(uint64_t*)0x7fff001fed18 = v3228;

    // 0x1420d00a5: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t602;
    *(uint8_t*)0x7fff001fed46 = t603;
    *(uint8_t*)0x7fff001fed45 = t604;
    *(uint8_t*)0x7fff001fed44 = t605;
    *(uint8_t*)0x7fff001fed43 = t606;
    *(uint8_t*)0x7fff001fed42 = t607;
    *(uint8_t*)0x7fff001fed41 = t608;
    *(uint64_t*)0x7fff001fed40 = v3241;

    // 0x1420d00b4: mov qword ptr [rbp - 0x198], r8
    *(uint64_t*)0x7fff001fec98 = v3254;

    // 0x1420d00c3: mov qword ptr [rbp - 0x190], r8
    *(uint64_t*)0x7fff001feca0 = v3267;

    // 0x1420d00d2: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = t609;
    *(uint8_t*)0x7fff001fec96 = t610;
    *(uint8_t*)0x7fff001fec95 = t611;
    *(uint8_t*)0x7fff001fec94 = t612;
    *(uint8_t*)0x7fff001fec93 = t613;
    *(uint8_t*)0x7fff001fec92 = t614;
    *(uint8_t*)0x7fff001fec91 = t615;
    *(uint64_t*)0x7fff001fec90 = v3280;

    // 0x1420d00e1: mov qword ptr [rbp - 0x1b0], r8
    *(uint64_t*)0x7fff001fec80 = v3293;

    // 0x1420d00f0: mov qword ptr [rbp - 0x1a8], r8
    *(uint64_t*)0x7fff001fec88 = v3306;

    // 0x1420d0105: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v3321;

    // 0x1420d011f: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t616;
    *(uint8_t*)0x7fff001fed2e = t617;
    *(uint8_t*)0x7fff001fed2d = t618;
    *(uint8_t*)0x7fff001fed2c = t619;
    *(uint8_t*)0x7fff001fed2b = t620;
    *(uint8_t*)0x7fff001fed2a = t621;
    *(uint8_t*)0x7fff001fed29 = t622;
    *(uint64_t*)0x7fff001fed28 = v3200;

    // 0x1420d01b6: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3521;

    // 0x1420d01bd: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x1420d01ca: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v3489;

    // 0x1420d0204: mov qword ptr [rbp - 0x168], r9
    *(uint64_t*)0x7fff001fecc8 = v3612;

    // 0x1420d022b: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v2836;

    // 0x1420d0237: cmp r8, rsi
    *(bytes<0>*)<sym> = v3652;

    // 0x1420d0275: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3066;

    // 0x1420d0290: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2973;

    // 0x1420d029b: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t623;
    *(uint8_t*)0x7fff001fedc6 = t624;
    *(uint8_t*)0x7fff001fedc5 = t625;
    *(uint8_t*)0x7fff001fedc4 = t626;
    *(uint8_t*)0x7fff001fedc3 = t627;
    *(uint8_t*)0x7fff001fedc2 = t628;
    *(uint8_t*)0x7fff001fedc1 = t629;
    *(uint64_t*)0x7fff001fedc0 = v3823;

    // 0x1420d031f: mov qword ptr [rbp - 0x148], rdx
    *(uint64_t*)0x7fff001fece8 = v3979;

    // 0x1420d03b0: mov qword ptr [rbp - 0x188], rdi
    *(uint64_t*)0x7fff001feca8 = v4153;

    // 0x1420d03d1: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7054af99ca17ddbd;

    // 0x1420d0417: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x496209965c47844c;

    // 0x1420d0421: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4279;

    // 0x1420d0466: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfbf25984661c9f17;

    // 0x1420d04e6: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4502;

    // 0x1420d0526: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v4582;

    // 0x1420d0530: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4602;

    // 0x1420d053d: mov qword ptr [rbp - 0xe0], rbx
    *(uint64_t*)0x7fff001fed50 = v3017;

    // 0x1420d054a: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v4639;

    // 0x1420d05ae: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v4751;

    // 0x1420d05c7: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v4775;

    // 0x1420d05fd: mov qword ptr [rbp - 0x170], rdi
    *(uint64_t*)0x7fff001fecc0 = v4846;

    // 0x1420d0692: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v5027;

    // 0x1420d06aa: cmp r14, rax
    *(bytes<0>*)<sym> = 0xeefde93fdb4883c0;

    // 0x1420d06cc: mov qword ptr [rbp - 0x138], r12
    *(uint64_t*)0x7fff001fecf8 = v2673;

    // 0x1420d06f1: cmp r12, rax
    *(bytes<0>*)<sym> = 0x3b6df0fd507bf7d9;

    // 0x1420d0709: mov qword ptr [rbp - 0x140], r13
    *(uint64_t*)0x7fff001fecf0 = v3198;

    // 0x1420d073c: cmp r12, rax
    *(bytes<0>*)<sym> = 0xeb6b13321e9628b5;

    // 0x1420d0774: mov qword ptr [rbp - 0x160], rdx
    *(uint64_t*)0x7fff001fecd0 = v5286;

    // 0x1420d0899: mov qword ptr [rbp - 0x150], r15
    *(uint64_t*)0x7fff001fece0 = v5615;

    // 0x1420d08c9: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5670;

    // 0x1420d0907: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t630;
    *(uint8_t*)0x7fff001fecde = t631;
    *(uint8_t*)0x7fff001fecdd = t632;
    *(uint8_t*)0x7fff001fecdc = t633;
    *(uint8_t*)0x7fff001fecdb = t634;
    *(uint8_t*)0x7fff001fecda = t635;
    *(uint8_t*)0x7fff001fecd9 = t636;
    *(uint64_t*)0x7fff001fecd8 = v5752;

    // 0x1420d094b: mov qword ptr [rbp - 0xf8], r13
    *(uint64_t*)0x7fff001fed38 = v5851;

    // 0x1420d0985: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v5923;

    // 0x1420d099c: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v5973;

    // 0x1420d09db: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t637;
    *(uint8_t*)0x7fff001fedbe = t638;
    *(uint8_t*)0x7fff001fedbd = t639;
    *(uint8_t*)0x7fff001fedbc = t640;
    *(uint8_t*)0x7fff001fedbb = t641;
    *(uint8_t*)0x7fff001fedba = t642;
    *(uint8_t*)0x7fff001fedb9 = t643;
    *(uint64_t*)0x7fff001fedb8 = v6081;

    // 0x1420d0a2a: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v6154;

    // 0x1420d0b00: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v6395;

    // 0x1420d0b0a: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v6432;

    // 0x1420d0b11: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v6451;

    // 0x1420d0b85: and r8d, 0x9bcce8d
    *(bytes<0>*)<sym> = t644;

    // 0x1420d0b8c: cmp rdi, rsi
    *(bytes<0>*)<sym> = t645;

    // 0x1420d0b8f: adc r14d, 0
    *(bytes<0>*)<sym> = t646;

    // 0x1420d0b96: cmp rdi, rcx
    *(bytes<0>*)<sym> = t647;

    // 0x1420d0b99: sbb r14d, r8d
    *(bytes<0>*)<sym> = t648;

    // 0x1420d0bb1: mov qword ptr [rsi + rdi], r8
    *(uint8_t*)0xd97c55159f3ecf1d = 0x0;
    *(uint8_t*)0xd97c55159f3ecf1c = 0x0;
    *(uint8_t*)0xd97c55159f3ecf1b = 0x0;
    *(uint8_t*)0xd97c55159f3ecf1a = 0x1;
    *(uint8_t*)0xd97c55159f3ecf19 = 0x40;
    *(uint8_t*)0xd97c55159f3ecf18 = 0xb;
    *(uint8_t*)0xd97c55159f3ecf17 = 0x29;
    *(uint64_t*)0xd97c55159f3ecf16 = v6612;

    // 0x1420d0bb5: add r14d, 0x4de6746
    *(bytes<0>*)<sym> = t649;

    // 0x1420d0bc3: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t650;
    *(uint8_t*)0x7fff001fedf6 = t651;
    *(uint8_t*)0x7fff001fedf5 = t652;
    *(uint8_t*)0x7fff001fedf4 = t653;
    *(uint8_t*)0x7fff001fedf3 = t654;
    *(uint8_t*)0x7fff001fedf2 = t655;
    *(uint8_t*)0x7fff001fedf1 = t656;
    *(uint64_t*)0x7fff001fedf0 = v6641;

    // 0x1420d0bdc: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v6527;

    // 0x1420d0c20: mov qword ptr [rbp - 0xb0], r13
    *(uint64_t*)0x7fff001fed80 = v6079;

    // 0x1420d0c2e: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t657;
    *(uint8_t*)0x7fff001fed66 = t658;
    *(uint8_t*)0x7fff001fed65 = t659;
    *(uint8_t*)0x7fff001fed64 = t660;
    *(uint8_t*)0x7fff001fed63 = t661;
    *(uint8_t*)0x7fff001fed62 = t662;
    *(uint8_t*)0x7fff001fed61 = t663;
    *(uint64_t*)0x7fff001fed60 = v6801;

    // 0x1420d0c90: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v6905;

    // 0x1420d0c9b: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t664;
    *(uint8_t*)0x7fff001fede6 = t665;
    *(uint8_t*)0x7fff001fede5 = t666;
    *(uint8_t*)0x7fff001fede4 = t667;
    *(uint8_t*)0x7fff001fede3 = t668;
    *(uint8_t*)0x7fff001fede2 = t669;
    *(uint8_t*)0x7fff001fede1 = t670;
    *(uint64_t*)0x7fff001fede0 = v6927;

    // 0x1420d0cba: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v6957;

    // 0x1420d0cd3: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t671;
    *(uint8_t*)0x7fff001feda6 = t672;
    *(uint8_t*)0x7fff001feda5 = t673;
    *(uint8_t*)0x7fff001feda4 = t674;
    *(uint8_t*)0x7fff001feda3 = t675;
    *(uint8_t*)0x7fff001feda2 = t676;
    *(uint8_t*)0x7fff001feda1 = t677;
    *(uint64_t*)0x7fff001feda0 = v6991;

    // 0x1420d0cf4: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v7016;

    // 0x1420d0d53: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v7097;

    // 0x1420d0d60: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v7121;

    // 0x1420d0d96: mov edi, ecx
    *(bytes<0>*)<sym> = t678;

    // 0x1420d0d98: or edi, edx
    *(bytes<0>*)<sym> = t679;

    // 0x1420d0db0: cmp r8, r11
    *(bytes<0>*)<sym> = t680;

    // 0x1420d0db7: add esi, ecx
    *(bytes<0>*)<sym> = t681;

    // 0x1420d0dbf: cmp r8, rcx
    *(bytes<0>*)<sym> = t682;

    // 0x1420d0dc2: sbb esi, edi
    *(bytes<0>*)<sym> = t683;

    // 0x1420d0dc4: add esi, edx
    *(bytes<0>*)<sym> = t684;

    // 0x1420d0e00: or ecx, r11d
    *(bytes<0>*)<sym> = t685;

    // 0x1420d0e03: lea r14d, [rax + r11]
    *(bytes<0>*)<sym> = t685;

    // 0x1420d0e25: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t686;
    *(uint8_t*)0x7fff001fed8e = t687;
    *(uint8_t*)0x7fff001fed8d = t688;
    *(uint8_t*)0x7fff001fed8c = t689;
    *(uint8_t*)0x7fff001fed8b = t690;
    *(uint8_t*)0x7fff001fed8a = t691;
    *(uint8_t*)0x7fff001fed89 = t692;
    *(uint64_t*)0x7fff001fed88 = v7356;

    // 0x1420d0e2f: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t693;
    *(uint8_t*)0x7fff001fedee = t694;
    *(uint8_t*)0x7fff001feded = t695;
    *(uint8_t*)0x7fff001fedec = t696;
    *(uint8_t*)0x7fff001fedeb = t697;
    *(uint8_t*)0x7fff001fedea = t698;
    *(uint8_t*)0x7fff001fede9 = t699;
    *(uint64_t*)0x7fff001fede8 = v7371;

    // 0x1420d0e3e: and eax, edi
    *(bytes<0>*)<sym> = t700;

    // 0x1420d0e57: lea r12d, [rcx + rbx]
    *(bytes<0>*)<sym> = t701;

    // 0x1420d0e5b: or ecx, ebx
    *(bytes<0>*)<sym> = t701;

    // 0x1420d0e60: cmp r8d, eax
    *(bytes<0>*)<sym> = t702;

    // 0x1420d0e6a: cmp r14d, eax
    *(bytes<0>*)<sym> = t702;

    // 0x1420d0e71: mov eax, r8d
    *(bytes<0>*)<sym> = t703;

    // 0x1420d0e74: mov dword ptr [rbp - 0x80], r8d
    *(uint32_t*)0x7fff001fedb0 = t703;

    // 0x1420d0e78: add r12d, r9d
    *(bytes<0>*)<sym> = t704;

    // 0x1420d0e7e: and r8d, edi
    *(bytes<0>*)<sym> = t705;

    // 0x1420d0e81: sub r12d, ecx
    *(bytes<0>*)<sym> = t706;

    // 0x1420d0e84: sub r12d, eax
    *(bytes<0>*)<sym> = t707;

    // 0x1420d0e87: and edi, r12d
    *(bytes<0>*)<sym> = t708;

    // 0x1420d0e9f: or r12d, r11d
    *(bytes<0>*)<sym> = t709;

    // 0x1420d0ea4: cmp r10d, r8d
    *(bytes<0>*)<sym> = t710;

    // 0x1420d0eaa: add ebx, r9d
    *(bytes<0>*)<sym> = t711;

    // 0x1420d0eb0: test ebx, 0x7ffffff
    *(bytes<0>*)<sym> = t712;

    // 0x1420d0eba: and r10d, r9d
    *(bytes<0>*)<sym> = t713;

    // 0x1420d0ebd: or r10d, edx
    *(bytes<0>*)<sym> = t714;

    // 0x1420d0ec2: cmp edi, r8d
    *(bytes<0>*)<sym> = t715;

    // 0x1420d0ed3: mov qword ptr [rdi], r8
    *(uint64_t*)0x7fff001fee40 = v7658;

    // 0x1420d0eda: mov qword ptr [rdi + 8], r8
    *(uint8_t*)0x7fff001fee4f = t716;
    *(uint8_t*)0x7fff001fee4e = t717;
    *(uint8_t*)0x7fff001fee4d = t718;
    *(uint8_t*)0x7fff001fee4c = t719;
    *(uint8_t*)0x7fff001fee4b = t720;
    *(uint8_t*)0x7fff001fee4a = t721;
    *(uint8_t*)0x7fff001fee49 = t722;
    *(uint64_t*)0x7fff001fee48 = v7671;

    // 0x1420d0ee2: mov qword ptr [rdi + 0x10], r8
    *(uint64_t*)0x7fff001fee50 = v7684;

    // 0x1420d0eea: mov qword ptr [rdi + 0x18], r8
    *(uint64_t*)0x7fff001fee58 = v7697;

    // 0x1420d0ef5: mov qword ptr [rdi + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t723;
    *(uint8_t*)0x7fff001fee76 = t724;
    *(uint8_t*)0x7fff001fee75 = t725;
    *(uint8_t*)0x7fff001fee74 = t726;
    *(uint8_t*)0x7fff001fee73 = t727;
    *(uint8_t*)0x7fff001fee72 = t728;
    *(uint8_t*)0x7fff001fee71 = t729;
    *(uint64_t*)0x7fff001fee70 = v7710;

    // 0x1420d0efd: mov qword ptr [rdi + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t730;
    *(uint8_t*)0x7fff001fee96 = t731;
    *(uint8_t*)0x7fff001fee95 = t732;
    *(uint8_t*)0x7fff001fee94 = t733;
    *(uint8_t*)0x7fff001fee93 = t734;
    *(uint8_t*)0x7fff001fee92 = t735;
    *(uint8_t*)0x7fff001fee91 = t736;
    *(uint64_t*)0x7fff001fee90 = v7723;

    // 0x1420d0f08: mov qword ptr [rdi + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t737;
    *(uint8_t*)0x7fff001feece = t738;
    *(uint8_t*)0x7fff001feecd = t739;
    *(uint8_t*)0x7fff001feecc = t740;
    *(uint8_t*)0x7fff001feecb = t741;
    *(uint8_t*)0x7fff001feeca = t742;
    *(uint8_t*)0x7fff001feec9 = t743;
    *(uint64_t*)0x7fff001feec8 = v7736;

    // 0x1420d0f16: mov qword ptr [rdi + 0xa8], r8
    *(uint64_t*)0x7fff001feee8 = v7749;

    // 0x1420d0f24: mov qword ptr [rdi + 0xd8], r8
    *(uint64_t*)0x7fff001fef18 = v7762;

    // 0x1420d0f32: mov qword ptr [rdi + 0xe0], r8
    *(uint64_t*)0x7fff001fef20 = v7775;

    // 0x1420d0f3f: mov ebx, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t703;

    // 0x1420d0f42: add ecx, ebx
    *(bytes<0>*)<sym> = t744;

    // 0x1420d0f44: neg ecx
    *(bytes<0>*)<sym> = t745;

    // 0x1420d0f48: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = t746;

    // 0x1420d0f52: and edi, ebx
    *(bytes<0>*)<sym> = t747;

    // 0x1420d0f54: or edi, edx
    *(bytes<0>*)<sym> = t748;

    // 0x1420d0f56: add edi, r12d
    *(bytes<0>*)<sym> = t749;

    // 0x1420d0f59: add eax, r11d
    *(bytes<0>*)<sym> = t709;

    // 0x1420d0f5c: add eax, r10d
    *(bytes<0>*)<sym> = t750;

    // 0x1420d0f5f: sub eax, edi
    *(bytes<0>*)<sym> = t751;

    // 0x1420d0fab: mov qword ptr [r8 + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t752;
    *(uint8_t*)0x7fff001fef2e = t753;
    *(uint8_t*)0x7fff001fef2d = t754;
    *(uint8_t*)0x7fff001fef2c = t755;
    *(uint8_t*)0x7fff001fef2b = t756;
    *(uint8_t*)0x7fff001fef2a = t757;
    *(uint8_t*)0x7fff001fef29 = t758;
    *(uint64_t*)0x7fff001fef28 = v7968;

    // 0x1420d1063: mov qword ptr [r12 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v8131;

    // 0x1420d1116: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t759;
    *(uint8_t*)0x7fff001fef3e = t760;
    *(uint8_t*)0x7fff001fef3d = t761;
    *(uint8_t*)0x7fff001fef3c = t762;
    *(uint8_t*)0x7fff001fef3b = t763;
    *(uint8_t*)0x7fff001fef3a = t764;
    *(uint8_t*)0x7fff001fef39 = t765;
    *(uint64_t*)0x7fff001fef38 = v8333;

    // 0x1420d1163: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t766;
    *(uint8_t*)0x7fff001fef46 = t767;
    *(uint8_t*)0x7fff001fef45 = t768;
    *(uint8_t*)0x7fff001fef44 = t769;
    *(uint8_t*)0x7fff001fef43 = t770;
    *(uint8_t*)0x7fff001fef42 = t771;
    *(uint8_t*)0x7fff001fef41 = t772;
    *(uint64_t*)0x7fff001fef40 = v8398;

    // 0x1420d125b: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t773;
    *(uint8_t*)0x7fff001fef66 = t774;
    *(uint8_t*)0x7fff001fef65 = t775;
    *(uint8_t*)0x7fff001fef64 = t776;
    *(uint8_t*)0x7fff001fef63 = t777;
    *(uint8_t*)0x7fff001fef62 = t778;
    *(uint8_t*)0x7fff001fef61 = t779;
    *(uint64_t*)0x7fff001fef60 = v8510;

    // 0x1420d12dc: mov qword ptr [r12 + 0x150], rbx
    *(uint8_t*)0x7fff001fef97 = t780;
    *(uint8_t*)0x7fff001fef96 = t781;
    *(uint8_t*)0x7fff001fef95 = t782;
    *(uint8_t*)0x7fff001fef94 = t783;
    *(uint8_t*)0x7fff001fef93 = t784;
    *(uint8_t*)0x7fff001fef92 = t785;
    *(uint8_t*)0x7fff001fef91 = t786;
    *(uint64_t*)0x7fff001fef90 = v8534;

    // 0x1420d12e4: mov qword ptr [r12 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v8776;

    // 0x1420d12ec: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v8784;

    // 0x1420d1425: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t787;
    *(uint8_t*)0x7fff001fefb6 = t788;
    *(uint8_t*)0x7fff001fefb5 = t789;
    *(uint8_t*)0x7fff001fefb4 = t790;
    *(uint8_t*)0x7fff001fefb3 = t791;
    *(uint8_t*)0x7fff001fefb2 = t792;
    *(uint8_t*)0x7fff001fefb1 = t793;
    *(uint64_t*)0x7fff001fefb0 = v8939;

    // 0x1420d1440: mov qword ptr [r12 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v9171;

    // 0x1420d1448: mov qword ptr [r12 + 0x180], rdx
    *(uint64_t*)0x7fff001fefc0 = v9179;

    // 0x1420d1513: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v9385;

    // 0x1420cfecf: push rbp
    *(uint8_t*)0x7fff001fee37 = t794;
    *(uint8_t*)0x7fff001fee36 = t795;
    *(uint8_t*)0x7fff001fee35 = t796;
    *(uint8_t*)0x7fff001fee34 = t797;
    *(uint8_t*)0x7fff001fee33 = t798;
    *(uint8_t*)0x7fff001fee32 = t799;
    *(uint8_t*)0x7fff001fee31 = t800;
    *(uint64_t*)0x7fff001fee30 = v9594;

    // 0x1420cff01: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5099f18b87fc80eb;

    // 0x1420cff15: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5099f18b87fc80ec;

    // 0x1420cff24: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v9667;

    // 0x1420cff5e: cmp r9, rsi
    *(bytes<0>*)<sym> = 0xcdfe115bd322654;

    // 0x1420cffe2: cmp r9, r8
    *(bytes<0>*)<sym> = 0x18d7a6b82a8b63c6;

    // 0x1420cffed: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0xd3;
    *(uint8_t*)0x7fff001fed0e = 0x87;
    *(uint8_t*)0x7fff001fed0d = 0x68;
    *(uint8_t*)0x7fff001fed0c = 0xc3;
    *(uint8_t*)0x7fff001fed0b = 0x39;
    *(uint8_t*)0x7fff001fed0a = 0x60;
    *(uint8_t*)0x7fff001fed09 = 0x78;
    *(uint64_t*)0x7fff001fed08 = v9897;

    // 0x1420cfff9: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t801;
    *(uint8_t*)0x7fff001fedee = t802;
    *(uint8_t*)0x7fff001feded = t803;
    *(uint8_t*)0x7fff001fedec = t804;
    *(uint8_t*)0x7fff001fedeb = t805;
    *(uint8_t*)0x7fff001fedea = t806;
    *(uint8_t*)0x7fff001fede9 = t807;
    *(uint64_t*)0x7fff001fede8 = v9910;

    // 0x1420d0002: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v9923;

    // 0x1420d000b: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v9936;

    // 0x1420d0014: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t808;
    *(uint8_t*)0x7fff001fed66 = t809;
    *(uint8_t*)0x7fff001fed65 = t810;
    *(uint8_t*)0x7fff001fed64 = t811;
    *(uint8_t*)0x7fff001fed63 = t812;
    *(uint8_t*)0x7fff001fed62 = t813;
    *(uint8_t*)0x7fff001fed61 = t814;
    *(uint64_t*)0x7fff001fed60 = v9949;

    // 0x1420d0020: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t815;
    *(uint8_t*)0x7fff001fede6 = t816;
    *(uint8_t*)0x7fff001fede5 = t817;
    *(uint8_t*)0x7fff001fede4 = t818;
    *(uint8_t*)0x7fff001fede3 = t819;
    *(uint8_t*)0x7fff001fede2 = t820;
    *(uint8_t*)0x7fff001fede1 = t821;
    *(uint64_t*)0x7fff001fede0 = v9962;

    // 0x1420d002c: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t822;
    *(uint8_t*)0x7fff001feda6 = t823;
    *(uint8_t*)0x7fff001feda5 = t824;
    *(uint8_t*)0x7fff001feda4 = t825;
    *(uint8_t*)0x7fff001feda3 = t826;
    *(uint8_t*)0x7fff001feda2 = t827;
    *(uint8_t*)0x7fff001feda1 = t828;
    *(uint64_t*)0x7fff001feda0 = v9975;

    // 0x1420d003b: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v9988;

    // 0x1420d004a: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v10001;

    // 0x1420d0059: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t829;
    *(uint8_t*)0x7fff001fed8e = t830;
    *(uint8_t*)0x7fff001fed8d = t831;
    *(uint8_t*)0x7fff001fed8c = t832;
    *(uint8_t*)0x7fff001fed8b = t833;
    *(uint8_t*)0x7fff001fed8a = t834;
    *(uint8_t*)0x7fff001fed89 = t835;
    *(uint64_t*)0x7fff001fed88 = v10014;

    // 0x1420d0078: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = t836;
    *(uint8_t*)0x7fff001fecbe = t837;
    *(uint8_t*)0x7fff001fecbd = t838;
    *(uint8_t*)0x7fff001fecbc = t839;
    *(uint8_t*)0x7fff001fecbb = t840;
    *(uint8_t*)0x7fff001fecba = t841;
    *(uint8_t*)0x7fff001fecb9 = t842;
    *(uint64_t*)0x7fff001fecb8 = v10031;

    // 0x1420d0087: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = t843;
    *(uint8_t*)0x7fff001fecb6 = t844;
    *(uint8_t*)0x7fff001fecb5 = t845;
    *(uint8_t*)0x7fff001fecb4 = t846;
    *(uint8_t*)0x7fff001fecb3 = t847;
    *(uint8_t*)0x7fff001fecb2 = t848;
    *(uint8_t*)0x7fff001fecb1 = t849;
    *(uint64_t*)0x7fff001fecb0 = v10044;

    // 0x1420d0096: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t850;
    *(uint8_t*)0x7fff001fed1e = t851;
    *(uint8_t*)0x7fff001fed1d = t852;
    *(uint8_t*)0x7fff001fed1c = t853;
    *(uint8_t*)0x7fff001fed1b = t854;
    *(uint8_t*)0x7fff001fed1a = t855;
    *(uint8_t*)0x7fff001fed19 = t856;
    *(uint64_t*)0x7fff001fed18 = v10057;

    // 0x1420d00a5: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t857;
    *(uint8_t*)0x7fff001fed46 = t858;
    *(uint8_t*)0x7fff001fed45 = t859;
    *(uint8_t*)0x7fff001fed44 = t860;
    *(uint8_t*)0x7fff001fed43 = t861;
    *(uint8_t*)0x7fff001fed42 = t862;
    *(uint8_t*)0x7fff001fed41 = t863;
    *(uint64_t*)0x7fff001fed40 = v10070;

    // 0x1420d00b4: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v10083;

    // 0x1420d00c3: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v10096;

    // 0x1420d00d2: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = t864;
    *(uint8_t*)0x7fff001fec96 = t865;
    *(uint8_t*)0x7fff001fec95 = t866;
    *(uint8_t*)0x7fff001fec94 = t867;
    *(uint8_t*)0x7fff001fec93 = t868;
    *(uint8_t*)0x7fff001fec92 = t869;
    *(uint8_t*)0x7fff001fec91 = t870;
    *(uint64_t*)0x7fff001fec90 = v10109;

    // 0x1420d00e1: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v10122;

    // 0x1420d00f0: mov qword ptr [rbp - 0x1a8], r8
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v10135;

    // 0x1420d0105: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10150;

    // 0x1420d011f: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t871;
    *(uint8_t*)0x7fff001fed2e = t872;
    *(uint8_t*)0x7fff001fed2d = t873;
    *(uint8_t*)0x7fff001fed2c = t874;
    *(uint8_t*)0x7fff001fed2b = t875;
    *(uint8_t*)0x7fff001fed2a = t876;
    *(uint8_t*)0x7fff001fed29 = t877;
    *(uint64_t*)0x7fff001fed28 = v10029;

    // 0x1420d01b6: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v10350;

    // 0x1420d01bd: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint64_t*)0x7fff001fedb0 = v9621;

    // 0x1420d01ca: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10318;

    // 0x1420d0204: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v10441;

    // 0x1420d022b: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v9665;

    // 0x1420d0237: cmp r8, rsi
    *(bytes<0>*)<sym> = v10481;

    // 0x1420d0275: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v9895;

    // 0x1420d0290: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v9802;

    // 0x1420d029b: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t878;
    *(uint8_t*)0x7fff001fedc6 = t879;
    *(uint8_t*)0x7fff001fedc5 = t880;
    *(uint8_t*)0x7fff001fedc4 = t881;
    *(uint8_t*)0x7fff001fedc3 = t882;
    *(uint8_t*)0x7fff001fedc2 = t883;
    *(uint8_t*)0x7fff001fedc1 = t884;
    *(uint64_t*)0x7fff001fedc0 = v10652;

    // 0x1420d031f: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x40;
    *(uint8_t*)0x7fff001fecea = 0x14;
    *(uint8_t*)0x7fff001fece9 = 0xff;
    *(uint64_t*)0x7fff001fece8 = v10808;

    // 0x1420d03b0: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x1b;
    *(uint8_t*)0x7fff001fecae = 0xad;
    *(uint8_t*)0x7fff001fecad = 0x77;
    *(uint8_t*)0x7fff001fecac = 0xc3;
    *(uint8_t*)0x7fff001fecab = 0x57;
    *(uint8_t*)0x7fff001fecaa = 0xd7;
    *(uint8_t*)0x7fff001feca9 = 0x7f;
    *(uint64_t*)0x7fff001feca8 = v10982;

    // 0x1420d03d1: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7054af99ca17ddbd;

    // 0x1420d03d8: mov byte ptr [rbp - 3], dil
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1420d0417: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x496209965c47844c;

    // 0x1420d0421: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v11108;

    // 0x1420d0466: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfbf25984661c9f17;

    // 0x1420d046e: mov dword ptr [rbp - 0xd4], edx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x1420d04e6: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v11331;

    // 0x1420d0526: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v11411;

    // 0x1420d0530: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v11431;

    // 0x1420d053d: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0xae;
    *(uint8_t*)0x7fff001fed56 = 0x6b;
    *(uint8_t*)0x7fff001fed55 = 0x26;
    *(uint8_t*)0x7fff001fed54 = 0xcb;
    *(uint8_t*)0x7fff001fed53 = 0x8c;
    *(uint8_t*)0x7fff001fed52 = 0xbd;
    *(uint8_t*)0x7fff001fed51 = 0x8c;
    *(uint64_t*)0x7fff001fed50 = v9846;

    // 0x1420d054a: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v11468;

    // 0x1420d05ae: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0xa3;
    *(uint8_t*)0x7fff001fed06 = 0xc9;
    *(uint8_t*)0x7fff001fed05 = 0x9f;
    *(uint8_t*)0x7fff001fed04 = 0xd4;
    *(uint8_t*)0x7fff001fed03 = 0x96;
    *(uint8_t*)0x7fff001fed02 = 0xd5;
    *(uint8_t*)0x7fff001fed01 = 0x6;
    *(uint64_t*)0x7fff001fed00 = v11580;

    // 0x1420d05c7: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v11604;

    // 0x1420d05fd: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0xab;
    *(uint8_t*)0x7fff001fecc6 = 0xa1;
    *(uint8_t*)0x7fff001fecc5 = 0xe2;
    *(uint8_t*)0x7fff001fecc4 = 0xb1;
    *(uint8_t*)0x7fff001fecc3 = 0x5e;
    *(uint8_t*)0x7fff001fecc2 = 0xe4;
    *(uint8_t*)0x7fff001fecc1 = 0xd5;
    *(uint64_t*)0x7fff001fecc0 = v11675;

    // 0x1420d0692: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v11856;

    // 0x1420d06aa: cmp r14, rax
    *(bytes<0>*)<sym> = 0xeefde93fdb4883c0;

    // 0x1420d06cc: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v7976;

    // 0x1420d06f1: cmp r12, rax
    *(bytes<0>*)<sym> = 0x3b6df0fd507bf7d9;

    // 0x1420d06f8: mov byte ptr [rbp - 2], r15b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1420d0709: mov qword ptr [rbp - 0x140], r13
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v10027;

    // 0x1420d073c: cmp r12, rax
    *(bytes<0>*)<sym> = 0xeb6b13321e9628b5;

    // 0x1420d0742: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1420d0774: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0xcb;
    *(uint8_t*)0x7fff001fecd6 = 0xf0;
    *(uint8_t*)0x7fff001fecd5 = 0x4c;
    *(uint8_t*)0x7fff001fecd4 = 0x60;
    *(uint8_t*)0x7fff001fecd3 = 0x14;
    *(uint8_t*)0x7fff001fecd2 = 0x84;
    *(uint8_t*)0x7fff001fecd1 = 0xd8;
    *(uint64_t*)0x7fff001fecd0 = v12115;

    // 0x1420d0899: mov qword ptr [rbp - 0x150], r15
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v12444;

    // 0x1420d08c9: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12499;

    // 0x1420d0907: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t885;
    *(uint8_t*)0x7fff001fecde = t886;
    *(uint8_t*)0x7fff001fecdd = t887;
    *(uint8_t*)0x7fff001fecdc = t888;
    *(uint8_t*)0x7fff001fecdb = t889;
    *(uint8_t*)0x7fff001fecda = t890;
    *(uint8_t*)0x7fff001fecd9 = t891;
    *(uint64_t*)0x7fff001fecd8 = v12581;

    // 0x1420d0931: and r8d, r9d
    *(bytes<0>*)<sym> = t892;

    // 0x1420d094b: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = t893;
    *(uint8_t*)0x7fff001fed3e = t894;
    *(uint8_t*)0x7fff001fed3d = t895;
    *(uint8_t*)0x7fff001fed3c = t896;
    *(uint8_t*)0x7fff001fed3b = t897;
    *(uint8_t*)0x7fff001fed3a = t898;
    *(uint8_t*)0x7fff001fed39 = t899;
    *(uint64_t*)0x7fff001fed38 = v12681;

    // 0x1420d0985: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12753;

    // 0x1420d099c: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12803;

    // 0x1420d09db: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t900;
    *(uint8_t*)0x7fff001fedbe = t901;
    *(uint8_t*)0x7fff001fedbd = t902;
    *(uint8_t*)0x7fff001fedbc = t903;
    *(uint8_t*)0x7fff001fedbb = t904;
    *(uint8_t*)0x7fff001fedba = t905;
    *(uint8_t*)0x7fff001fedb9 = t906;
    *(uint64_t*)0x7fff001fedb8 = v12911;

    // 0x1420d0a2a: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12984;

    // 0x1420d0ae9: or r15d, r13d
    *(bytes<0>*)<sym> = t907;

    // 0x1420d0b00: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t908;
    *(uint8_t*)0x7fff001fedfe = t909;
    *(uint8_t*)0x7fff001fedfd = t910;
    *(uint8_t*)0x7fff001fedfc = t911;
    *(uint8_t*)0x7fff001fedfb = t912;
    *(uint8_t*)0x7fff001fedfa = t913;
    *(uint8_t*)0x7fff001fedf9 = t914;
    *(uint64_t*)0x7fff001fedf8 = v13226;

    // 0x1420d0b0a: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v13263;

    // 0x1420d0b11: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v13282;

    // 0x1420d0b85: and r8d, 0x9bcce8d
    *(bytes<0>*)<sym> = t915;

    // 0x1420d0b8c: cmp rdi, rsi
    *(bytes<0>*)<sym> = t916;

    // 0x1420d0b8f: adc r14d, 0
    *(bytes<0>*)<sym> = t917;

    // 0x1420d0b96: cmp rdi, rcx
    *(bytes<0>*)<sym> = t918;

    // 0x1420d0b99: sbb r14d, r8d
    *(bytes<0>*)<sym> = t919;

    // 0x1420d0bb1: mov qword ptr [rsi + rdi], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v13443;

    // 0x1420d0bb5: add r14d, 0x4de6746
    *(bytes<0>*)<sym> = t920;

    // 0x1420d0bc3: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t921;
    *(uint8_t*)0x7fff001fedf6 = t922;
    *(uint8_t*)0x7fff001fedf5 = t923;
    *(uint8_t*)0x7fff001fedf4 = t924;
    *(uint8_t*)0x7fff001fedf3 = t925;
    *(uint8_t*)0x7fff001fedf2 = t926;
    *(uint8_t*)0x7fff001fedf1 = t927;
    *(uint64_t*)0x7fff001fedf0 = v13472;

    // 0x1420d0bdc: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v13358;

    // 0x1420d0c20: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = t928;
    *(uint8_t*)0x7fff001fed86 = t929;
    *(uint8_t*)0x7fff001fed85 = t930;
    *(uint8_t*)0x7fff001fed84 = t931;
    *(uint8_t*)0x7fff001fed83 = t932;
    *(uint8_t*)0x7fff001fed82 = t933;
    *(uint8_t*)0x7fff001fed81 = t934;
    *(uint64_t*)0x7fff001fed80 = v12909;

    // 0x1420d0c2e: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t935;
    *(uint8_t*)0x7fff001fed66 = t936;
    *(uint8_t*)0x7fff001fed65 = t937;
    *(uint8_t*)0x7fff001fed64 = t938;
    *(uint8_t*)0x7fff001fed63 = t939;
    *(uint8_t*)0x7fff001fed62 = t940;
    *(uint8_t*)0x7fff001fed61 = t941;
    *(uint64_t*)0x7fff001fed60 = v13632;

    // 0x1420d0c90: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t942;
    *(uint8_t*)0x7fff001fedc6 = t943;
    *(uint8_t*)0x7fff001fedc5 = t944;
    *(uint8_t*)0x7fff001fedc4 = t945;
    *(uint8_t*)0x7fff001fedc3 = t946;
    *(uint8_t*)0x7fff001fedc2 = t947;
    *(uint8_t*)0x7fff001fedc1 = t948;
    *(uint64_t*)0x7fff001fedc0 = v13736;

    // 0x1420d0c9b: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t949;
    *(uint8_t*)0x7fff001fede6 = t950;
    *(uint8_t*)0x7fff001fede5 = t951;
    *(uint8_t*)0x7fff001fede4 = t952;
    *(uint8_t*)0x7fff001fede3 = t953;
    *(uint8_t*)0x7fff001fede2 = t954;
    *(uint8_t*)0x7fff001fede1 = t955;
    *(uint64_t*)0x7fff001fede0 = v13758;

    // 0x1420d0cba: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t956;
    *(uint8_t*)0x7fff001fee06 = t957;
    *(uint8_t*)0x7fff001fee05 = t958;
    *(uint8_t*)0x7fff001fee04 = t959;
    *(uint8_t*)0x7fff001fee03 = t960;
    *(uint8_t*)0x7fff001fee02 = t961;
    *(uint8_t*)0x7fff001fee01 = t962;
    *(uint64_t*)0x7fff001fee00 = v13788;

    // 0x1420d0cd3: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t963;
    *(uint8_t*)0x7fff001feda6 = t964;
    *(uint8_t*)0x7fff001feda5 = t965;
    *(uint8_t*)0x7fff001feda4 = t966;
    *(uint8_t*)0x7fff001feda3 = t967;
    *(uint8_t*)0x7fff001feda2 = t968;
    *(uint8_t*)0x7fff001feda1 = t969;
    *(uint64_t*)0x7fff001feda0 = v13822;

    // 0x1420d0cf4: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t970;
    *(uint8_t*)0x7fff001fedae = t971;
    *(uint8_t*)0x7fff001fedad = t972;
    *(uint8_t*)0x7fff001fedac = t973;
    *(uint8_t*)0x7fff001fedab = t974;
    *(uint8_t*)0x7fff001fedaa = t975;
    *(uint8_t*)0x7fff001feda9 = t976;
    *(uint64_t*)0x7fff001feda8 = v13847;

    // 0x1420d0d53: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v13928;

    // 0x1420d0d60: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v13952;

    // 0x1420d0d96: mov edi, ecx
    *(bytes<0>*)<sym> = t977;

    // 0x1420d0d98: or edi, edx
    *(bytes<0>*)<sym> = t978;

    // 0x1420d0db0: cmp r8, r11
    *(bytes<0>*)<sym> = t979;

    // 0x1420d0db7: add esi, ecx
    *(bytes<0>*)<sym> = t980;

    // 0x1420d0dbf: cmp r8, rcx
    *(bytes<0>*)<sym> = t981;

    // 0x1420d0dc2: sbb esi, edi
    *(bytes<0>*)<sym> = t982;

    // 0x1420d0dc4: add esi, edx
    *(bytes<0>*)<sym> = t983;

    // 0x1420d0e00: or ecx, r11d
    *(bytes<0>*)<sym> = t984;

    // 0x1420d0e03: lea r14d, [rax + r11]
    *(bytes<0>*)<sym> = t984;

    // 0x1420d0e25: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t985;
    *(uint8_t*)0x7fff001fed8e = t986;
    *(uint8_t*)0x7fff001fed8d = t987;
    *(uint8_t*)0x7fff001fed8c = t988;
    *(uint8_t*)0x7fff001fed8b = t989;
    *(uint8_t*)0x7fff001fed8a = t990;
    *(uint8_t*)0x7fff001fed89 = t991;
    *(uint64_t*)0x7fff001fed88 = v14187;

    // 0x1420d0e2f: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t992;
    *(uint8_t*)0x7fff001fedee = t993;
    *(uint8_t*)0x7fff001feded = t994;
    *(uint8_t*)0x7fff001fedec = t995;
    *(uint8_t*)0x7fff001fedeb = t996;
    *(uint8_t*)0x7fff001fedea = t997;
    *(uint8_t*)0x7fff001fede9 = t998;
    *(uint64_t*)0x7fff001fede8 = v14202;

    // 0x1420d0e3e: and eax, edi
    *(bytes<0>*)<sym> = t999;

    // 0x1420d0e57: lea r12d, [rcx + rbx]
    *(bytes<0>*)<sym> = t1000;

    // 0x1420d0e5b: or ecx, ebx
    *(bytes<0>*)<sym> = t1000;

    // 0x1420d0e60: cmp r8d, eax
    *(bytes<0>*)<sym> = t1001;

    // 0x1420d0e6a: cmp r14d, eax
    *(bytes<0>*)<sym> = t1001;

    // 0x1420d0e71: mov eax, r8d
    *(bytes<0>*)<sym> = t1002;

    // 0x1420d0e74: mov dword ptr [rbp - 0x80], r8d
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = t1002;

    // 0x1420d0e78: add r12d, r9d
    *(bytes<0>*)<sym> = t1003;

    // 0x1420d0e7e: and r8d, edi
    *(bytes<0>*)<sym> = t1004;

    // 0x1420d0e81: sub r12d, ecx
    *(bytes<0>*)<sym> = t1005;

    // 0x1420d0e84: sub r12d, eax
    *(bytes<0>*)<sym> = t1006;

    // 0x1420d0e87: and edi, r12d
    *(bytes<0>*)<sym> = t1007;

    // 0x1420d0e9f: or r12d, r11d
    *(bytes<0>*)<sym> = t1008;

    // 0x1420d0ea4: cmp r10d, r8d
    *(bytes<0>*)<sym> = t1009;

    // 0x1420d0eaa: add ebx, r9d
    *(bytes<0>*)<sym> = t1010;

    // 0x1420d0eb0: test ebx, 0x7ffffff
    *(bytes<0>*)<sym> = t1011;

    // 0x1420d0eba: and r10d, r9d
    *(bytes<0>*)<sym> = t1012;

    // 0x1420d0ebd: or r10d, edx
    *(bytes<0>*)<sym> = t1013;

    // 0x1420d0ec2: cmp edi, r8d
    *(bytes<0>*)<sym> = t1014;

    // 0x1420d0ed3: mov qword ptr [rdi], r8
    *(uint8_t*)0x7fff001fee47 = t1015;
    *(uint8_t*)0x7fff001fee46 = t1016;
    *(uint8_t*)0x7fff001fee45 = t1017;
    *(uint8_t*)0x7fff001fee44 = t1018;
    *(uint8_t*)0x7fff001fee43 = t1019;
    *(uint8_t*)0x7fff001fee42 = t1020;
    *(uint8_t*)0x7fff001fee41 = t1021;
    *(uint64_t*)0x7fff001fee40 = v14489;

    // 0x1420d0eda: mov qword ptr [rdi + 8], r8
    *(uint8_t*)0x7fff001fee4f = t1022;
    *(uint8_t*)0x7fff001fee4e = t1023;
    *(uint8_t*)0x7fff001fee4d = t1024;
    *(uint8_t*)0x7fff001fee4c = t1025;
    *(uint8_t*)0x7fff001fee4b = t1026;
    *(uint8_t*)0x7fff001fee4a = t1027;
    *(uint8_t*)0x7fff001fee49 = t1028;
    *(uint64_t*)0x7fff001fee48 = v14502;

    // 0x1420d0ee2: mov qword ptr [rdi + 0x10], r8
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v14515;

    // 0x1420d0eea: mov qword ptr [rdi + 0x18], r8
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v14528;

    // 0x1420d0ef5: mov qword ptr [rdi + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t1029;
    *(uint8_t*)0x7fff001fee76 = t1030;
    *(uint8_t*)0x7fff001fee75 = t1031;
    *(uint8_t*)0x7fff001fee74 = t1032;
    *(uint8_t*)0x7fff001fee73 = t1033;
    *(uint8_t*)0x7fff001fee72 = t1034;
    *(uint8_t*)0x7fff001fee71 = t1035;
    *(uint64_t*)0x7fff001fee70 = v14541;

    // 0x1420d0efd: mov qword ptr [rdi + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t1036;
    *(uint8_t*)0x7fff001fee96 = t1037;
    *(uint8_t*)0x7fff001fee95 = t1038;
    *(uint8_t*)0x7fff001fee94 = t1039;
    *(uint8_t*)0x7fff001fee93 = t1040;
    *(uint8_t*)0x7fff001fee92 = t1041;
    *(uint8_t*)0x7fff001fee91 = t1042;
    *(uint64_t*)0x7fff001fee90 = v14554;

    // 0x1420d0f08: mov qword ptr [rdi + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t1043;
    *(uint8_t*)0x7fff001feece = t1044;
    *(uint8_t*)0x7fff001feecd = t1045;
    *(uint8_t*)0x7fff001feecc = t1046;
    *(uint8_t*)0x7fff001feecb = t1047;
    *(uint8_t*)0x7fff001feeca = t1048;
    *(uint8_t*)0x7fff001feec9 = t1049;
    *(uint64_t*)0x7fff001feec8 = v14567;

    // 0x1420d0f16: mov qword ptr [rdi + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = t1050;
    *(uint8_t*)0x7fff001feeee = t1051;
    *(uint8_t*)0x7fff001feeed = t1052;
    *(uint8_t*)0x7fff001feeec = t1053;
    *(uint8_t*)0x7fff001feeeb = t1054;
    *(uint8_t*)0x7fff001feeea = t1055;
    *(uint8_t*)0x7fff001feee9 = t1056;
    *(uint64_t*)0x7fff001feee8 = v14580;

    // 0x1420d0f24: mov qword ptr [rdi + 0xd8], r8
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v14593;

    // 0x1420d0f32: mov qword ptr [rdi + 0xe0], r8
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v14606;

    // 0x1420d0f3f: mov ebx, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t1002;

    // 0x1420d0f42: add ecx, ebx
    *(bytes<0>*)<sym> = t1057;

    // 0x1420d0f44: neg ecx
    *(bytes<0>*)<sym> = t1058;

    // 0x1420d0f48: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = t1059;

    // 0x1420d0f52: and edi, ebx
    *(bytes<0>*)<sym> = t1060;

    // 0x1420d0f54: or edi, edx
    *(bytes<0>*)<sym> = t1061;

    // 0x1420d0f56: add edi, r12d
    *(bytes<0>*)<sym> = t1062;

    // 0x1420d0f59: add eax, r11d
    *(bytes<0>*)<sym> = t1008;

    // 0x1420d0f5c: add eax, r10d
    *(bytes<0>*)<sym> = t1063;

    // 0x1420d0f5f: sub eax, edi
    *(bytes<0>*)<sym> = t1064;

    // 0x1420d0fab: mov qword ptr [r8 + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t1065;
    *(uint8_t*)0x7fff001fef2e = t1066;
    *(uint8_t*)0x7fff001fef2d = t1067;
    *(uint8_t*)0x7fff001fef2c = t1068;
    *(uint8_t*)0x7fff001fef2b = t1069;
    *(uint8_t*)0x7fff001fef2a = t1070;
    *(uint8_t*)0x7fff001fef29 = t1071;
    *(uint64_t*)0x7fff001fef28 = v14799;

    // 0x1420d1063: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v14962;

    // 0x1420d1116: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t1072;
    *(uint8_t*)0x7fff001fef3e = t1073;
    *(uint8_t*)0x7fff001fef3d = t1074;
    *(uint8_t*)0x7fff001fef3c = t1075;
    *(uint8_t*)0x7fff001fef3b = t1076;
    *(uint8_t*)0x7fff001fef3a = t1077;
    *(uint8_t*)0x7fff001fef39 = t1078;
    *(uint64_t*)0x7fff001fef38 = v15164;

    // 0x1420d1163: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t1079;
    *(uint8_t*)0x7fff001fef46 = t1080;
    *(uint8_t*)0x7fff001fef45 = t1081;
    *(uint8_t*)0x7fff001fef44 = t1082;
    *(uint8_t*)0x7fff001fef43 = t1083;
    *(uint8_t*)0x7fff001fef42 = t1084;
    *(uint8_t*)0x7fff001fef41 = t1085;
    *(uint64_t*)0x7fff001fef40 = v15229;

    // 0x1420d125b: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t1086;
    *(uint8_t*)0x7fff001fef66 = t1087;
    *(uint8_t*)0x7fff001fef65 = t1088;
    *(uint8_t*)0x7fff001fef64 = t1089;
    *(uint8_t*)0x7fff001fef63 = t1090;
    *(uint8_t*)0x7fff001fef62 = t1091;
    *(uint8_t*)0x7fff001fef61 = t1092;
    *(uint64_t*)0x7fff001fef60 = v15341;

    // 0x1420d12dc: mov qword ptr [r12 + 0x150], rbx
    *(uint8_t*)0x7fff001fef97 = t1093;
    *(uint8_t*)0x7fff001fef96 = t1094;
    *(uint8_t*)0x7fff001fef95 = t1095;
    *(uint8_t*)0x7fff001fef94 = t1096;
    *(uint8_t*)0x7fff001fef93 = t1097;
    *(uint8_t*)0x7fff001fef92 = t1098;
    *(uint8_t*)0x7fff001fef91 = t1099;
    *(uint64_t*)0x7fff001fef90 = v15365;

    // 0x1420d12e4: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v15607;

    // 0x1420d12ec: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v15615;

    // 0x1420d1425: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t1100;
    *(uint8_t*)0x7fff001fefb6 = t1101;
    *(uint8_t*)0x7fff001fefb5 = t1102;
    *(uint8_t*)0x7fff001fefb4 = t1103;
    *(uint8_t*)0x7fff001fefb3 = t1104;
    *(uint8_t*)0x7fff001fefb2 = t1105;
    *(uint8_t*)0x7fff001fefb1 = t1106;
    *(uint64_t*)0x7fff001fefb0 = v15770;

    // 0x1420d1440: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v16002;

    // 0x1420d1448: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v16010;

    // 0x1420d1513: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1107;
    *(uint8_t*)0x7fff001fefde = t1108;
    *(uint8_t*)0x7fff001fefdd = t1109;
    *(uint8_t*)0x7fff001fefdc = t1110;
    *(uint8_t*)0x7fff001fefdb = t1111;
    *(uint8_t*)0x7fff001fefda = t1112;
    *(uint8_t*)0x7fff001fefd9 = t1113;
    *(uint64_t*)0x7fff001fefd8 = v16216;

    // 0x1403e81e0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x81;
    *(uint64_t*)0x7fff001fee38 = 0x1403e81e5;

    // 0x1403e81ed: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x81;
    *(uint64_t*)0x7fff001feff8 = 0x1403e81f1;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1114;
    *(uint8_t*)0x7fff001feff6 = t1115;
    *(uint8_t*)0x7fff001feff5 = t1116;
    *(uint8_t*)0x7fff001feff4 = t1117;
    *(uint8_t*)0x7fff001feff3 = t1118;
    *(uint8_t*)0x7fff001feff2 = t1119;
    *(uint8_t*)0x7fff001feff1 = t1120;
    *(uint64_t*)0x7fff001feff0 = v16455;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1121;
    *(uint8_t*)0x7fff001fefee = t1122;
    *(uint8_t*)0x7fff001fefed = t1123;
    *(uint8_t*)0x7fff001fefec = t1124;
    *(uint8_t*)0x7fff001fefeb = t1125;
    *(uint8_t*)0x7fff001fefea = t1126;
    *(uint8_t*)0x7fff001fefe9 = t1127;
    *(uint64_t*)0x7fff001fefe8 = v16463;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1128;
    *(uint8_t*)0x7fff001fefe6 = t1129;
    *(uint8_t*)0x7fff001fefe5 = t1130;
    *(uint8_t*)0x7fff001fefe4 = t1131;
    *(uint8_t*)0x7fff001fefe3 = t1132;
    *(uint8_t*)0x7fff001fefe2 = t1133;
    *(uint8_t*)0x7fff001fefe1 = t1134;
    *(uint64_t*)0x7fff001fefe0 = v16495;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1135;
    *(uint8_t*)0x7fff001fefde = t1136;
    *(uint8_t*)0x7fff001fefdd = t1137;
    *(uint8_t*)0x7fff001fefdc = t1138;
    *(uint8_t*)0x7fff001fefdb = t1139;
    *(uint8_t*)0x7fff001fefda = t1140;
    *(uint8_t*)0x7fff001fefd9 = t1141;
    *(uint64_t*)0x7fff001fefd8 = v16493;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1142;
    *(uint8_t*)0x0 = t1142;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1143;
    *(uint8_t*)0x0 = t1143;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1144;
    *(uint8_t*)0x0 = t1144;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1145;
    *(uint8_t*)0x0 = t1145;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1146;
    *(uint8_t*)0x0 = t1146;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1147;
    *(uint8_t*)0x0 = t1147;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1148;
    *(uint8_t*)0x0 = t1148;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1149;
    *(uint8_t*)0x0 = t1149;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1150;
    *(uint8_t*)0x0 = t1150;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1151;
    *(uint8_t*)0x0 = t1151;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1152;
    *(uint8_t*)0x0 = t1152;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1153;
    *(uint8_t*)0x0 = t1153;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1154;
    *(uint8_t*)0x0 = t1154;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1155;
    *(uint8_t*)0x0 = t1155;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1156;
    *(uint8_t*)0x0 = t1156;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1157;
    *(uint8_t*)0x0 = t1157;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1158;
    *(uint8_t*)0x0 = t1158;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1159;
    *(uint8_t*)0x0 = t1159;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1160;
    *(uint8_t*)0x0 = t1160;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1161;
    *(uint8_t*)0x0 = t1161;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1162;
    *(uint8_t*)0x0 = t1162;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1163;
    *(uint8_t*)0x0 = t1163;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1164;
    *(uint8_t*)0x0 = t1164;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1165;
    *(uint8_t*)0x0 = t1165;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1166;
    *(uint8_t*)0x0 = t1166;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1167;
    *(uint8_t*)0x0 = t1167;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1168;
    *(uint8_t*)0x0 = t1168;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1169;
    *(uint8_t*)0x0 = t1169;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1170;
    *(uint8_t*)0x0 = t1170;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1171;
    *(uint8_t*)0x0 = t1171;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1172;
    *(uint8_t*)0x0 = t1172;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1173;
    *(uint8_t*)0x0 = t1173;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1174;
    *(uint8_t*)0x0 = t1174;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1175;
    *(uint8_t*)0x0 = t1175;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1176;
    *(uint8_t*)0x0 = t1176;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1177;
    *(uint8_t*)0x0 = t1177;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1178;
    *(uint8_t*)0x0 = t1178;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1179;
    *(uint8_t*)0x0 = t1179;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1180;
    *(uint8_t*)0x0 = t1180;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1181;
    *(uint8_t*)0x0 = t1181;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1182;
    *(uint8_t*)0x0 = t1182;
```
