# Devirtualized pseudocode — chain driver_14047e8a0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047e8a0` |
| seed | `0x2fd69f281eda7289` |
| insns_emulated | `4000` |
| expected_insns | `1507` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd258c6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1446 |
| raw mem_writes | 6368 |
| stmts after lifting | 3106 |
| constant-only writes before fold | 1521 |
| constant-only writes after fold  | 1521 |
| byte-stores coalesced | 156 |
| stmts killed by DCE | 872 |
| CSE duplicate RHS avoided | 77 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd258c8
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3394)
    t2 = zext<?>(v3724)
    t3 = zext<?>(v3918)
    t4 = (v3902 * v3919)
    t5 = (v3910 + v3937)
    t6 = (v3941 - v3647)
    t7 = (v3957 + v3949)
    t8 = (v3985 + v4006)
    t9 = (v4201 * v3919)
   t10 = (v4209 + v4217)
   t11 = (v4221 - v4229)
   t12 = (v4233 - v4146)
   t13 = (v4249 + v4241)
   t14 = (v4275 + v4283)
   t15 = (v4504 * v3794)
   t16 = (v4668 * v4684)
   t17 = (v4676 + v4686)
   t18 = (v4690 - v4700)
   t19 = (v4704 - v4617)
   t20 = (v4720 + v4712)
   t21 = (v4746 + v4756)
   t22 = (v4902 * v4684)
   t23 = (v4910 + v4918)
   t24 = (v4922 - v4930)
   t25 = (v4942 + v4934)
   t26 = (v4970 + v4980)
   t27 = zext<?>(v5156)
   t28 = zext<?>(v5210)
   t29 = (v5404 * v3755)
   t30 = zext<?>(v5485)
   t31 = (v5521 ^ v5519)
   t32 = (v5523 * v5519)
   t33 = (v5534 >> 0x3c)
   t34 = (v5543 >> 0x20)
   t35 = (v5545 >> (zext<64>(extract<7:0>(v5536)) & 0x3f))
   t36 = (v5552 ^ v5530)
   t37 = (v5586 * v5519)
   t38 = (v5599 ^ v5597)
   t39 = (v5601 * v5597)
   t40 = (v5612 >> 0x3c)
   t41 = (v5621 >> 0x20)
   t42 = (v5623 >> (zext<64>(extract<7:0>(v5614)) & 0x3f))
   t43 = (v5641 ^ v5637)
   t44 = (v5643 * v5637)
   t45 = (v5654 >> 0x3c)
   t46 = (v5663 >> 0x20)
   t47 = (v5665 >> (zext<64>(extract<7:0>(v5656)) & 0x3f))
   t48 = (v5630 ^ v5608)
   t49 = (v5679 * v5597)
   t50 = (v5672 ^ v5650)
   t51 = (v5690 * v5637)
   t52 = (v5703 ^ v5701)
   t53 = (v5705 * v5701)
   t54 = (v5716 >> 0x3c)
   t55 = (v5725 >> 0x20)
   t56 = (v5727 >> (zext<64>(extract<7:0>(v5718)) & 0x3f))
   t57 = (v5734 ^ v5712)
   t58 = (v5741 * v5701)
   t59 = (v5697 ^ v5748)
   t60 = (v5761 ^ v5759)
   t61 = (v5763 * v5759)
   t62 = (v5774 >> 0x3c)
   t63 = (v5783 >> 0x20)
   t64 = (v5785 >> (zext<64>(extract<7:0>(v5776)) & 0x3f))
   t65 = (v5799 ^ v5752)
   t66 = (v5792 ^ v5770)
   t67 = (v5808 * v5759)
   t68 = (v5815 ^ v5748)
   t69 = (v5826 ^ v5819)
   t70 = (v5593 ^ v5686)
   t71 = (v5853 + v5835)
   t72 = (v5828 | v5801)
   t73 = concat(0x0, ((v5875 == 1) ? 0x1 : 0x0))
   t74 = (v5892 ^ v5890)
   t75 = (v5894 * v5890)
   t76 = (v5905 >> 0x3c)
   t77 = (v5914 >> 0x20)
   t78 = (v5916 >> (zext<64>(extract<7:0>(v5907)) & 0x3f))
   t79 = (v5923 ^ v5901)
   t80 = (v5930 * v5890)
   t81 = (v5937 ^ v5748)
   t82 = (v5948 ^ v5941)
   t83 = concat(0x0, ((v5962 == 1) ? 0x1 : 0x0))
   t84 = zext<?>(v5977)
   t85 = (v5987 ^ v5985)
   t86 = (v5989 * v5985)
   t87 = (v6000 >> 0x3c)
   t88 = (v6009 >> 0x20)
   t89 = (v6011 >> (zext<64>(extract<7:0>(v6002)) & 0x3f))
   t90 = (v6018 ^ v5996)
   t91 = (v6025 * v5985)
   t92 = (v6032 ^ v5686)
   t93 = (v6045 ^ v6043)
   t94 = (v6047 * v6043)
   t95 = (v6058 >> 0x3c)
   t96 = (v6067 >> 0x20)
   t97 = (v6069 >> (zext<64>(extract<7:0>(v6060)) & 0x3f))
   t98 = (v6083 ^ v6036)
   t99 = (v6076 ^ v6054)
  t100 = (v6092 * v6043)
  t101 = (v6099 ^ v5686)
  t102 = (v6110 ^ v6103)
  t103 = (v6112 | v6085)
  t104 = concat(0x0, ((v6131 == 1) ? 0x1 : 0x0))
  t105 = (v5486 ^ v6146)
  t106 = (v6148 * v6146)
  t107 = (v6159 >> 0x3c)
  t108 = (v6168 >> 0x20)
  t109 = (v6170 >> (zext<64>(extract<7:0>(v6161)) & 0x3f))
  t110 = (v6177 ^ v6155)
  t111 = (v6184 * v6146)
  t112 = (v6191 ^ v5686)
  t113 = (v6202 ^ v6195)
  t114 = concat(0x0, ((v6209 == 1) ? 0x1 : 0x0))
  t115 = zext<?>(v6226)
  t116 = zext<?>(v6234)
  t117 = (v5855 * v6242)
  t118 = (v6598 - v6548)
  t119 = (v6608 + v6548)
  t120 = (v6723 - v6715)
  t121 = (v6733 + v6725)
  t122 = (v6812 + v6715)
  t123 = (v6897 - v6816)
  t124 = concat(extract<63:8>(v5639), 0x0)
  t125 = (v7196 - v6816)
  t126 = (v7198 - v6920)
  t127 = (v7218 ^ v7214)
  t128 = (v7220 * v7214)
  t129 = (v7231 >> 0x3c)
  t130 = (v7240 >> 0x20)
  t131 = (v7242 >> (zext<64>(extract<7:0>(v7233)) & 0x3f))
  t132 = (v7256 + v7206)
  t133 = (v7249 ^ v7227)
  t134 = (v7266 * v7214)
  t135 = (v7279 ^ v7277)
  t136 = (v7283 * v7277)
  t137 = (v7294 >> 0x3c)
  t138 = (v7303 >> 0x20)
  t139 = (v7305 >> (zext<64>(extract<7:0>(v7296)) & 0x3f))
  t140 = (v7312 ^ v7290)
  t141 = (v7319 * v7277)
  t142 = zext<?>(v7330)
  t143 = concat(extract<63:8>(v7331), 0x0)
  t144 = (v6816 + v6920)
  t145 = (v7392 - v7384)
  t146 = (v7326 ^ v7273)
  t147 = concat(0xcf441ebe485009, ((v7434 == 1) ? 0x1 : 0x0))
  t148 = (v7444 ^ v7442)
  t149 = (v7446 * v7442)
  t150 = (v7457 >> 0x3c)
  t151 = (v7466 >> 0x20)
  t152 = (v7468 >> (zext<64>(extract<7:0>(v7459)) & 0x3f))
  t153 = (v7475 ^ v7453)
  t154 = (v7482 * v7442)
  t155 = (v7489 ^ v7273)
  t156 = concat(0x185ccbe8a08856, ((v7508 == 1) ? 0x1 : 0x0))
  t157 = (v7281 ^ v7516)
  t158 = (v7518 * v7516)
  t159 = (v7529 >> 0x3c)
  t160 = (v7538 >> 0x20)
  t161 = (v7540 >> (zext<64>(extract<7:0>(v7531)) & 0x3f))
  t162 = (v7547 ^ v7525)
  t163 = (v7554 * v7516)
  t164 = (v7561 ^ v7273)
  t165 = zext<?>(v7572)
  t166 = concat(extract<63:8>(v7573), (((v7508 == 1) ? 0x1 : 0x0) & ((v7434 == 1) ? 0x1 : 0x0)))
  t167 = concat(0xcf441ebe485009, ((v7590 == 1) ? 0x1 : 0x0))
  t168 = (v7384 + v7415)
  t169 = (v7606 - v7598)
  t170 = (v6816 + v3685)
  t171 = (v7616 + v6920)
  t172 = (v7632 + v7415)
  t173 = (v7648 + v7640)
  t174 = concat(extract<63:8>(v7573), ((((v7508 == 1) ? 0x1 : 0x0) & ((v7434 == 1) ? 0x1 : 0x0)) & ((v7590 == 1) ? 0x1 : 0x0)))
  t175 = zext<?>(v7666)
  t176 = zext<?>(v7669)
  t177 = zext<?>(v7677)
  t178 = (v7608 * v7678)
  t179 = (v7650 + v7685)
  t180 = (v7708 * v7710)
  t181 = (v7718 * v7716)
  t182 = (v7724 * v7710)
  t183 = (v7712 + v7809)
  t184 = (v7731 - v7809)
  t185 = (v7799 - v7809)
  t186 = (v7813 + v7921)
  t187 = (v7829 - v7921)
  t188 = (v7917 - v7921)
  t189 = (v7925 + v7951)
  t190 = (v7941 - v7951)
  t191 = (v7963 * v7678)
  t192 = (v7971 + v7955)
  t193 = (v7994 - v7996)
  t194 = (v8012 - v7996)
  t195 = (v8014 - v8008)
  t196 = (v7998 - v8008)
  t197 = (v8008 + v7996)
  t198 = (v8038 + v8046)
  t199 = (v8030 - v8046)
  t200 = (v8058 * v7678)
  t201 = (v8066 + v8050)
  t202 = concat(v5343, v5344, v5345, v5346, v5347, v5348, v5429, v5430)
  t203 = (v8223 * v7678)
  t204 = (v8291 - v8159)
  t205 = (v8301 | v8308)
  t206 = (v8344 | v6580)
  t207 = (v8346 | v7848)
  t208 = (v8293 * v8353)
  t209 = (v8360 + v8159)
  t210 = zext<?>(v8389)
  t211 = zext<?>(v8397)
  t212 = zext<?>(v8412)
  t213 = zext<?>(v8415)
  t214 = zext<?>(v8423)
  t215 = (v8447 >> 0x1c)
  t216 = zext<?>(v8456)
  t217 = zext<?>(v8459)
  t218 = zext<?>(v8467)
  t219 = zext<?>(v8470)
  t220 = concat(0x0, (((~(v8504) & ~(v8508)) == 1) ? 0x1 : 0x0))
  t221 = zext<?>(v8522)
  t222 = zext<?>(v8538)
  t223 = zext<?>(v8547)
  t224 = (v8539 << 0x1c)
  t225 = (v8387 >> 0x38)
  t226 = concat(0x0, extract<7:0>(v8578))
  t227 = concat(extract<63:8>(v8460), 0x0)
  t228 = concat(extract<63:8>(v8523), (((~(v8637) & ~(v8641)) == 1) ? 0x1 : 0x0))
  t229 = zext<?>(v8645)
  t230 = zext<?>(v8654)
  t231 = concat(extract<63:8>(v8655), ((v8668 == 1) ? 0x1 : 0x0))
  t232 = concat(0x0, ((((~(v8504) & ~(v8508)) == 1) ? 0x1 : 0x0) & ((v8668 == 1) ? 0x1 : 0x0)))
  t233 = concat(0x0, (((((~(v8504) & ~(v8508)) == 1) ? 0x1 : 0x0) & ((v8668 == 1) ? 0x1 : 0x0)) | (((~(v8637) & ~(v8641)) == 1) ? 0x1 : 0x0)))
  t234 = concat(0x0, ((((((~(v8504) & ~(v8508)) == 1) ? 0x1 : 0x0) & ((v8668 == 1) ? 0x1 : 0x0)) | (((~(v8637) & ~(v8641)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8578)))
  t235 = concat(0x0, (extract<7:0>(v8578) - ((((((~(v8504) & ~(v8508)) == 1) ? 0x1 : 0x0) & ((v8668 == 1) ? 0x1 : 0x0)) | (((~(v8637) & ~(v8641)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8578))))
  t236 = (v8718 & v8562)
  t237 = zext<?>(v8728)
  t238 = (v8729 << 0x38)
  t239 = (v8720 | v8731)
  t240 = (v8768 - v8738)
  t241 = (v8784 & v8782)
  t242 = (v8758 & v8782)
  t243 = (v8807 >> 0x29)
  t244 = zext<?>(v8818)
  t245 = zext<?>(v8834)
  t246 = zext<?>(v8858)
  t247 = (v8859 << 0x29)
  t248 = (v8874 - v8738)
  t249 = (v8738 + v8778)
  t250 = (v8881 - v8778)
  t251 = (v8889 + v8917)
  t252 = -(v8917)
  t253 = (v8929 * v8937)
  t254 = (v8939 + v8921)
  t255 = (v9001 * v8999)
  t256 = (v9003 + v5411)
  t257 = (v8995 * v9015)
  t258 = (v9021 * v8747)
  t259 = (v8747 * v8999)
  t260 = (v9023 + v9017)
  t261 = (v9027 + v9017)
  t262 = (v9007 + v9049)
  t263 = (v9061 - v9049)
  t264 = (v9071 | v8915)
  t265 = (v9063 * v9073)
  t266 = (v9080 + v9053)
  t267 = (v8937 | v8915)
  t268 = concat(extract<63:8>(v9049), 0x0)
  t269 = (v9205 * v9126)
  t270 = (v9218 + v9212)
  t271 = -(v9240)
  t272 = (v9236 - v9240)
  t273 = (v9256 - v9252)
  t274 = (v9272 + v9264)
  t275 = (v9282 + v9252)
  t276 = (v9240 + v9286)
  t277 = -(v9286)
  t278 = (v9302 * v8326)
  t279 = (v9310 + v9294)
  t280 = (v9324 * v9330)
  t281 = (v9375 * v9322)
  t282 = (v9377 + v9332)
  t283 = (v9346 + v9381)
  t284 = (v9365 + v9381)
  t285 = (v9397 - v9405)
  t286 = (v9417 + v9409)
  t287 = (v9328 * v9373)
  t288 = (v9431 * v9373)
  t289 = (v9332 - v9405)
  t290 = (v9437 + v9433)
  t291 = (v9459 * v9162)
  t292 = (v9427 + v4511)
  t293 = (v9471 + v9405)
  t294 = (v9487 + v9467)
  t295 = zext<?>(v9503)
  t296 = extract<63:0>(v5156)
  t297 = -(v9506)
  t298 = extract<63:0>(v9503)
  t299 = -((v9518 + zext<?>(v9512)))
  t300 = concat(extract<63:8>(v9467), 0x0)
  t301 = concat(0x0, ((v7590 == 1) ? 0x1 : 0x0))
  t302 = concat(0x0, (((v7590 == 1) ? 0x1 : 0x0) & ((v7508 == 1) ? 0x1 : 0x0)))
  t303 = concat(0x0, ((((v7590 == 1) ? 0x1 : 0x0) & ((v7508 == 1) ? 0x1 : 0x0)) & ((v7434 == 1) ? 0x1 : 0x0)))
  t304 = zext<?>(v9610)
  t305 = zext<?>(v9613)
  t306 = zext<?>(v9621)
  t307 = zext<?>(v9629)
  t308 = (v9644 | v5870)
  t309 = concat(0x0, ((v9651 == 0) ? 0x1 : 0x0))
  t310 = (v9662 | v6126)
  t311 = concat(0x0, ((v9669 == 0) ? 0x1 : 0x0))
  t312 = zext<?>(v9812)
  t313 = zext<?>(v9847)
  t314 = zext<?>(v9857)
  t315 = (v9865 * v9858)
  t316 = (v9858 * v9510)
  t317 = extract<127:64>((zext<?>(v9858) * zext<?>(v9510)))
  t318 = (v9872 + v9867)
  t319 = (v9871 + v9506)
  t320 = ((v9876 + v9518) + zext<?>(v9886))
  t321 = (v9926 * v9922)
  t322 = (v9940 * v9924)
  t323 = (v9946 * v9924)
  t324 = (v9942 + v9961)
  t325 = (v9953 - v9961)
  t326 = (v9932 - v9961)
  t327 = (v9965 + v9991)
  t328 = (v9981 - v9991)
  t329 = (v9973 - v9991)
  t330 = (v9995 + v10021)
  t331 = (v10011 - v10021)
  t332 = (v10033 * v10041)
  t333 = (v10043 + v10025)
  t334 = zext<?>(v10055)
  t335 = extract<63:0>(v5210)
  t336 = -(v10058)
  t337 = extract<63:0>(v10055)
  t338 = -((v10070 + zext<?>(v10064)))
  t339 = (v10093 * v10062)
  t340 = extract<127:64>((zext<?>(v10093) * zext<?>(v10062)))
  t341 = (v10074 * v9848)
  t342 = (v10100 + v10096)
  t343 = (v10095 + v10058)
  t344 = ((v10104 + v10070) + zext<?>(v10114))
  t345 = (v10150 + v5835)
  t346 = (v10152 * v10160)
  t347 = (v10166 - v10162)
  t348 = (v10176 + v10168)
  t349 = (v10188 + v10162)
  t350 = (v10200 - v10192)
  t351 = (v10212 + v10192)
  t352 = (v10224 - v10216)
  t353 = (v10234 + v10226)
  t354 = (v10256 - v10248)
  t355 = (v10248 + v3685)
  t356 = (v10274 + v10266)
  t357 = (v10258 * v10041)
  t358 = (v10276 + v10284)
  t359 = (v10307 * v10160)
  t360 = (v10313 * v10160)
  t361 = (v10319 + v10315)
  t362 = (v10315 - v10329)
  t363 = (v10341 + v10333)
  t364 = (v10333 - v10351)
  t365 = (v10363 + v10355)
  t366 = (v10355 - v10373)
  t367 = (v10385 + v10377)
  t368 = (v10407 + v10399)
  t369 = (v10399 - v10417)
  t370 = (v10429 + v10421)
  t371 = (v10431 * v10041)
  t372 = (v10309 + v3727)
  t373 = (v10443 + v10329)
  t374 = (v10451 + v10351)
  t375 = (v10459 + v10373)
  t376 = (v10475 + v10417)
  t377 = (v10483 + v10439)
  t378 = (v10491 + v7689)
  t379 = (v10507 + v10499)
  t380 = zext<?>(v10597)
  t381 = zext<?>(v10602)
  t382 = (v10685 * v10683)
  t383 = (v10691 >> 0x20)
  t384 = (v10700 >> 0x3c)
  t385 = (v10693 >> (zext<64>(extract<7:0>(v10702)) & 0x3f))
  t386 = (v10709 ^ v10687)
  t387 = (v10718 * v10683)
  t388 = (v10725 ^ v10679)
  t389 = (v10681 << 0x30)
  t390 = (v10736 | v10573)
  t391 = (v10750 * v10729)
  t392 = -(v10752)
  t393 = (v10768 * v10729)
  t394 = (v10774 ^ v10679)
  t395 = (v10776 ^ v10770)
  t396 = (v10790 * v10729)
  t397 = (v10796 - v10792)
  t398 = extract<63:56>(v2048)
  t399 = extract<55:48>(v2048)
  t400 = extract<47:40>(v2048)
  t401 = extract<39:32>(v2048)
  t402 = extract<31:24>(v2048)
  t403 = extract<23:16>(v2048)
  t404 = extract<15:8>(v2048)
  t405 = extract<63:56>(v2050)
  t406 = extract<55:48>(v2050)
  t407 = extract<47:40>(v2050)
  t408 = extract<39:32>(v2050)
  t409 = extract<31:24>(v2050)
  t410 = extract<23:16>(v2050)
  t411 = extract<15:8>(v2050)
  t412 = extract<63:56>(v2054)
  t413 = extract<55:48>(v2054)
  t414 = extract<47:40>(v2054)
  t415 = extract<39:32>(v2054)
  t416 = extract<31:24>(v2054)
  t417 = extract<23:16>(v2054)
  t418 = extract<15:8>(v2054)
  t419 = extract<63:56>(v2058)
  t420 = extract<55:48>(v2058)
  t421 = extract<47:40>(v2058)
  t422 = extract<39:32>(v2058)
  t423 = extract<31:24>(v2058)
  t424 = extract<23:16>(v2058)
  t425 = extract<15:8>(v2058)
  t426 = extract<63:56>(v2056)
  t427 = extract<55:48>(v2056)
  t428 = extract<47:40>(v2056)
  t429 = extract<39:32>(v2056)
  t430 = extract<31:24>(v2056)
  t431 = extract<23:16>(v2056)
  t432 = extract<15:8>(v2056)
  t433 = extract<63:56>(v2051)
  t434 = extract<55:48>(v2051)
  t435 = extract<47:40>(v2051)
  t436 = extract<39:32>(v2051)
  t437 = extract<31:24>(v2051)
  t438 = extract<23:16>(v2051)
  t439 = extract<15:8>(v2051)
  t440 = extract<63:56>(v2053)
  t441 = extract<55:48>(v2053)
  t442 = extract<47:40>(v2053)
  t443 = extract<39:32>(v2053)
  t444 = extract<31:24>(v2053)
  t445 = extract<23:16>(v2053)
  t446 = extract<15:8>(v2053)
  t447 = extract<63:56>(v2055)
  t448 = extract<55:48>(v2055)
  t449 = extract<47:40>(v2055)
  t450 = extract<39:32>(v2055)
  t451 = extract<31:24>(v2055)
  t452 = extract<23:16>(v2055)
  t453 = extract<15:8>(v2055)
  t454 = extract<63:56>(v2057)
  t455 = extract<55:48>(v2057)
  t456 = extract<47:40>(v2057)
  t457 = extract<39:32>(v2057)
  t458 = extract<31:24>(v2057)
  t459 = extract<23:16>(v2057)
  t460 = extract<15:8>(v2057)
  t461 = extract<63:56>(v2403)
  t462 = extract<55:48>(v2403)
  t463 = extract<47:40>(v2403)
  t464 = extract<39:32>(v2403)
  t465 = extract<31:24>(v2403)
  t466 = extract<23:16>(v2403)
  t467 = extract<15:8>(v2403)
  t468 = extract<63:56>(v2059)
  t469 = extract<55:48>(v2059)
  t470 = extract<47:40>(v2059)
  t471 = extract<39:32>(v2059)
  t472 = extract<31:24>(v2059)
  t473 = extract<23:16>(v2059)
  t474 = extract<15:8>(v2059)
  t475 = extract<63:56>(v2049)
  t476 = extract<55:48>(v2049)
  t477 = extract<47:40>(v2049)
  t478 = extract<39:32>(v2049)
  t479 = extract<31:24>(v2049)
  t480 = extract<23:16>(v2049)
  t481 = extract<15:8>(v2049)
  t482 = extract<63:56>(v3381)
  t483 = extract<55:48>(v3381)
  t484 = extract<47:40>(v3381)
  t485 = extract<39:32>(v3381)
  t486 = extract<31:24>(v3381)
  t487 = extract<23:16>(v3381)
  t488 = extract<15:8>(v3381)
  t489 = (extract<31:0>(v3381) * 0xffffc013)
  t490 = extract<63:56>(v3698)
  t491 = extract<55:48>(v3698)
  t492 = extract<47:40>(v3698)
  t493 = extract<39:32>(v3698)
  t494 = extract<31:24>(v3698)
  t495 = extract<23:16>(v3698)
  t496 = extract<15:8>(v3698)
  t497 = extract<63:56>(v3711)
  t498 = extract<55:48>(v3711)
  t499 = extract<47:40>(v3711)
  t500 = extract<39:32>(v3711)
  t501 = extract<31:24>(v3711)
  t502 = extract<23:16>(v3711)
  t503 = extract<15:8>(v3711)
  t504 = extract<31:0>(v2054)
  t505 = extract<63:56>(v3729)
  t506 = extract<55:48>(v3729)
  t507 = extract<47:40>(v3729)
  t508 = extract<39:32>(v3729)
  t509 = extract<31:24>(v3729)
  t510 = extract<23:16>(v3729)
  t511 = extract<15:8>(v3729)
  t512 = extract<63:56>(v3742)
  t513 = extract<55:48>(v3742)
  t514 = extract<47:40>(v3742)
  t515 = extract<39:32>(v3742)
  t516 = extract<31:24>(v3742)
  t517 = extract<23:16>(v3742)
  t518 = extract<15:8>(v3742)
  t519 = extract<63:56>(v3755)
  t520 = extract<55:48>(v3755)
  t521 = extract<47:40>(v3755)
  t522 = extract<39:32>(v3755)
  t523 = extract<31:24>(v3755)
  t524 = extract<23:16>(v3755)
  t525 = extract<15:8>(v3755)
  t526 = extract<63:56>(v3781)
  t527 = extract<55:48>(v3781)
  t528 = extract<47:40>(v3781)
  t529 = extract<39:32>(v3781)
  t530 = extract<31:24>(v3781)
  t531 = extract<23:16>(v3781)
  t532 = extract<15:8>(v3781)
  t533 = extract<63:56>(v3794)
  t534 = extract<55:48>(v3794)
  t535 = extract<47:40>(v3794)
  t536 = extract<39:32>(v3794)
  t537 = extract<31:24>(v3794)
  t538 = extract<23:16>(v3794)
  t539 = extract<15:8>(v3794)
  t540 = extract<63:56>(v3833)
  t541 = extract<55:48>(v3833)
  t542 = extract<47:40>(v3833)
  t543 = extract<39:32>(v3833)
  t544 = extract<31:24>(v3833)
  t545 = extract<23:16>(v3833)
  t546 = extract<15:8>(v3833)
  t547 = extract<15:8>(v3394)
  t548 = extract<15:0>(v3394)
  t549 = (v3724 >> 0x1f)
  t550 = extract<63:56>(v3919)
  t551 = extract<55:48>(v3919)
  t552 = extract<47:40>(v3919)
  t553 = extract<39:32>(v3919)
  t554 = extract<31:24>(v3918)
  t555 = extract<23:16>(v3918)
  t556 = extract<15:8>(v3918)
  t557 = extract<63:56>(v4511)
  t558 = extract<55:48>(v4511)
  t559 = extract<47:40>(v4511)
  t560 = extract<39:32>(v4511)
  t561 = extract<31:24>(v4511)
  t562 = extract<23:16>(v4511)
  t563 = extract<15:8>(v4511)
  t564 = concat(0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, v4529, v4530, v4531, v4532, v4533, v4534, v4535, v4536)
  t565 = extract<63:56>(v5411)
  t566 = extract<55:48>(v5411)
  t567 = extract<47:40>(v5411)
  t568 = extract<39:32>(v5411)
  t569 = extract<31:24>(v5411)
  t570 = extract<23:16>(v5411)
  t571 = extract<15:8>(v5411)
  t572 = extract<15:0>(v5411)
  t573 = zext<?>(v5484)
  t574 = extract<63:56>(v5835)
  t575 = extract<55:48>(v5835)
  t576 = extract<47:40>(v5835)
  t577 = extract<39:32>(v5835)
  t578 = extract<31:24>(v5835)
  t579 = extract<23:16>(v5835)
  t580 = extract<15:8>(v5835)
  t581 = extract<63:56>(v5870)
  t582 = extract<55:48>(v5870)
  t583 = extract<47:40>(v5870)
  t584 = extract<39:32>(v5870)
  t585 = extract<31:24>(v5870)
  t586 = extract<23:16>(v5870)
  t587 = extract<15:8>(v5870)
  t588 = extract<63:56>(v5957)
  t589 = extract<55:48>(v5957)
  t590 = extract<47:40>(v5957)
  t591 = extract<39:32>(v5957)
  t592 = extract<31:24>(v5957)
  t593 = extract<23:16>(v5957)
  t594 = extract<15:8>(v5957)
  t595 = (extract<31:0>(v5975) & extract<31:0>(v5888))
  t596 = extract<63:56>(v6126)
  t597 = extract<55:48>(v6126)
  t598 = extract<47:40>(v6126)
  t599 = extract<39:32>(v6126)
  t600 = extract<31:24>(v6126)
  t601 = extract<23:16>(v6126)
  t602 = extract<15:8>(v6126)
  t603 = extract<63:56>(v6204)
  t604 = extract<55:48>(v6204)
  t605 = extract<47:40>(v6204)
  t606 = extract<39:32>(v6204)
  t607 = extract<31:24>(v6204)
  t608 = extract<23:16>(v6204)
  t609 = extract<15:8>(v6204)
  t610 = (extract<31:0>(v6224) & extract<31:0>(v6144))
  t611 = (v6226 | v5977)
  t612 = extract<63:56>(v6235)
  t613 = extract<55:48>(v6235)
  t614 = extract<47:40>(v6235)
  t615 = extract<39:32>(v6235)
  t616 = extract<31:24>(v6234)
  t617 = extract<23:16>(v6234)
  t618 = extract<15:8>(v6234)
  t619 = extract<31:0>(v7037)
  t620 = (v7419 - v7426)
  t621 = ((v7434 == 1) ? 0x1 : 0x0)
  t622 = (v7493 - v7500)
  t623 = ((v7508 == 1) ? 0x1 : 0x0)
  t624 = extract<31:0>(v7510)
  t625 = (v7565 - v7582)
  t626 = ((v7590 == 1) ? 0x1 : 0x0)
  t627 = ((((v7508 == 1) ? 0x1 : 0x0) & ((v7434 == 1) ? 0x1 : 0x0)) & ((v7590 == 1) ? 0x1 : 0x0))
  t628 = zext<?>(v7665)
  t629 = (v7666 | v3918)
  t630 = (v7669 & 0x1)
  t631 = extract<63:56>(v7689)
  t632 = extract<55:48>(v7689)
  t633 = extract<47:40>(v7689)
  t634 = extract<39:32>(v7689)
  t635 = extract<31:24>(v7689)
  t636 = extract<23:16>(v7689)
  t637 = extract<15:8>(v7689)
  t638 = extract<63:56>(v7975)
  t639 = extract<55:48>(v7975)
  t640 = extract<47:40>(v7975)
  t641 = extract<39:32>(v7975)
  t642 = extract<31:24>(v7975)
  t643 = extract<23:16>(v7975)
  t644 = extract<15:8>(v7975)
  t645 = extract<63:56>(v8070)
  t646 = extract<55:48>(v8070)
  t647 = extract<47:40>(v8070)
  t648 = extract<39:32>(v8070)
  t649 = extract<31:24>(v8070)
  t650 = extract<23:16>(v8070)
  t651 = extract<15:8>(v8070)
  t652 = extract<63:56>(v7678)
  t653 = extract<55:48>(v7678)
  t654 = extract<47:40>(v7678)
  t655 = extract<39:32>(v7678)
  t656 = extract<31:24>(v7677)
  t657 = extract<23:16>(v7677)
  t658 = extract<15:8>(v7677)
  t659 = extract<63:56>(v8272)
  t660 = extract<55:48>(v8272)
  t661 = extract<47:40>(v8272)
  t662 = extract<39:32>(v8272)
  t663 = extract<31:24>(v8272)
  t664 = extract<23:16>(v8272)
  t665 = extract<15:8>(v8272)
  t666 = extract<63:56>(v8308)
  t667 = extract<55:48>(v8308)
  t668 = extract<47:40>(v8308)
  t669 = extract<39:32>(v8308)
  t670 = extract<63:56>(v8326)
  t671 = extract<55:48>(v8326)
  t672 = extract<47:40>(v8326)
  t673 = extract<39:32>(v8326)
  t674 = extract<31:24>(v8326)
  t675 = extract<23:16>(v8326)
  t676 = extract<15:8>(v8326)
  t677 = extract<63:56>(v8364)
  t678 = extract<55:48>(v8364)
  t679 = extract<47:40>(v8364)
  t680 = extract<39:32>(v8364)
  t681 = extract<31:24>(v8364)
  t682 = extract<23:16>(v8364)
  t683 = extract<15:8>(v8364)
  t684 = extract<31:0>(v8387)
  t685 = (v8412 & 0xfffffff)
  t686 = (v8397 & 0xfffffff)
  t687 = extract<31:0>(v8449)
  t688 = (v8456 & 0xfffffff)
  t689 = -(v8423)
  t690 = (v8467 & 0xfffffff)
  t691 = -(extract<31:0>(v8510))
  t692 = (0xfffffff & v8538)
  t693 = (v8547 - v8522)
  t694 = (v8470 + extract<31:0>(v8510))
  t695 = -(v8645)
  t696 = (v8654 & 0xfffffff)
  t697 = (extract<7:0>(v8578) - ((((((~(v8504) & ~(v8508)) == 1) ? 0x1 : 0x0) & ((v8668 == 1) ? 0x1 : 0x0)) | (((~(v8637) & ~(v8641)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8578)))
  t698 = zext<?>(v8727)
  t699 = extract<31:0>(v8809)
  t700 = (v8793 - v8786)
  t701 = (extract<31:0>(v8809) + zext<?>(v8828))
  t702 = (v8834 - (v8818 + zext<?>(v8852)))
  t703 = extract<63:56>(v8943)
  t704 = extract<55:48>(v8943)
  t705 = extract<47:40>(v8943)
  t706 = extract<39:32>(v8943)
  t707 = extract<31:24>(v8943)
  t708 = extract<23:16>(v8943)
  t709 = extract<15:8>(v8943)
  t710 = extract<63:56>(v9084)
  t711 = extract<55:48>(v9084)
  t712 = extract<47:40>(v9084)
  t713 = extract<39:32>(v9084)
  t714 = extract<31:24>(v9084)
  t715 = extract<23:16>(v9084)
  t716 = extract<15:8>(v9084)
  t717 = concat(extract<31:0>((v5156 >> 0x60)), extract<31:0>((v5156 >> 0x40)), extract<31:0>((v5156 >> 0x60)), extract<31:0>((v5156 >> 0x40)))
  t718 = ((((v7590 == 1) ? 0x1 : 0x0) & ((v7508 == 1) ? 0x1 : 0x0)) & ((v7434 == 1) ? 0x1 : 0x0))
  t719 = zext<?>(v9609)
  t720 = (v9610 | v3918)
  t721 = (v9613 & 0x1)
  t722 = (v9621 | 0x1)
  t723 = extract<63:56>(v9673)
  t724 = extract<55:48>(v9673)
  t725 = extract<47:40>(v9673)
  t726 = extract<39:32>(v9673)
  t727 = extract<31:24>(v9673)
  t728 = extract<23:16>(v9673)
  t729 = extract<15:8>(v9673)
  t730 = extract<63:56>(v9686)
  t731 = extract<55:48>(v9686)
  t732 = extract<47:40>(v9686)
  t733 = extract<39:32>(v9686)
  t734 = extract<31:24>(v9686)
  t735 = extract<23:16>(v9686)
  t736 = extract<15:8>(v9686)
  t737 = extract<63:56>(v9699)
  t738 = extract<55:48>(v9699)
  t739 = extract<47:40>(v9699)
  t740 = extract<39:32>(v9699)
  t741 = extract<31:24>(v9699)
  t742 = extract<23:16>(v9699)
  t743 = extract<15:8>(v9699)
  t744 = extract<63:56>(v9712)
  t745 = extract<55:48>(v9712)
  t746 = extract<47:40>(v9712)
  t747 = extract<39:32>(v9712)
  t748 = extract<31:24>(v9712)
  t749 = extract<23:16>(v9712)
  t750 = extract<15:8>(v9712)
  t751 = extract<63:56>(v9725)
  t752 = extract<55:48>(v9725)
  t753 = extract<47:40>(v9725)
  t754 = extract<39:32>(v9725)
  t755 = extract<31:24>(v9725)
  t756 = extract<23:16>(v9725)
  t757 = extract<15:8>(v9725)
  t758 = extract<63:56>(v9738)
  t759 = extract<55:48>(v9738)
  t760 = extract<47:40>(v9738)
  t761 = extract<39:32>(v9738)
  t762 = extract<31:24>(v9738)
  t763 = extract<23:16>(v9738)
  t764 = extract<15:8>(v9738)
  t765 = extract<63:56>(v9764)
  t766 = extract<55:48>(v9764)
  t767 = extract<47:40>(v9764)
  t768 = extract<39:32>(v9764)
  t769 = extract<31:24>(v9764)
  t770 = extract<23:16>(v9764)
  t771 = extract<15:8>(v9764)
  t772 = extract<63:56>(v9226)
  t773 = extract<55:48>(v9226)
  t774 = extract<47:40>(v9226)
  t775 = extract<39:32>(v9226)
  t776 = extract<31:24>(v9226)
  t777 = extract<23:16>(v9226)
  t778 = extract<15:8>(v9226)
  t779 = extract<63:56>(v9314)
  t780 = extract<55:48>(v9314)
  t781 = extract<47:40>(v9314)
  t782 = extract<39:32>(v9314)
  t783 = extract<31:24>(v9314)
  t784 = extract<23:16>(v9314)
  t785 = extract<15:8>(v9314)
  t786 = extract<63:56>(v9495)
  t787 = extract<55:48>(v9495)
  t788 = extract<47:40>(v9495)
  t789 = extract<39:32>(v9495)
  t790 = extract<31:24>(v9495)
  t791 = extract<23:16>(v9495)
  t792 = extract<15:8>(v9495)
  t793 = (extract<31:0>(v9653) & extract<31:0>(v9810))
  t794 = (0x1 | v9629)
  t795 = (v9847 | v9812)
  t796 = extract<63:56>(v9884)
  t797 = extract<55:48>(v9884)
  t798 = extract<47:40>(v9884)
  t799 = extract<39:32>(v9884)
  t800 = extract<31:24>(v9884)
  t801 = extract<23:16>(v9884)
  t802 = extract<15:8>(v9884)
  t803 = extract<63:56>(v9892)
  t804 = extract<55:48>(v9892)
  t805 = extract<47:40>(v9892)
  t806 = extract<39:32>(v9892)
  t807 = extract<31:24>(v9892)
  t808 = extract<23:16>(v9892)
  t809 = extract<15:8>(v9892)
  t810 = concat(extract<31:0>((v5210 >> 0x60)), extract<31:0>((v5210 >> 0x40)), extract<31:0>((v5210 >> 0x60)), extract<31:0>((v5210 >> 0x40)))
  t811 = extract<63:56>(v10047)
  t812 = extract<55:48>(v10047)
  t813 = extract<47:40>(v10047)
  t814 = extract<39:32>(v10047)
  t815 = extract<31:24>(v10047)
  t816 = extract<23:16>(v10047)
  t817 = extract<15:8>(v10047)
  t818 = extract<63:56>(v10120)
  t819 = extract<55:48>(v10120)
  t820 = extract<47:40>(v10120)
  t821 = extract<39:32>(v10120)
  t822 = extract<31:24>(v10120)
  t823 = extract<23:16>(v10120)
  t824 = extract<15:8>(v10120)
  t825 = extract<63:56>(v10112)
  t826 = extract<55:48>(v10112)
  t827 = extract<47:40>(v10112)
  t828 = extract<39:32>(v10112)
  t829 = extract<31:24>(v10112)
  t830 = extract<23:16>(v10112)
  t831 = extract<15:8>(v10112)
  t832 = extract<63:56>(v10288)
  t833 = extract<55:48>(v10288)
  t834 = extract<47:40>(v10288)
  t835 = extract<39:32>(v10288)
  t836 = extract<31:24>(v10288)
  t837 = extract<23:16>(v10288)
  t838 = extract<15:8>(v10288)
  t839 = concat(v9912, v9913, v9914, v9915, v9916, v9917, v9918, v9919, v9901, v9902, v9903, v9904, v9905, v9906, v9907, v9908)
  t840 = concat(v10129, v10130, v10131, v10132, v10133, v10134, v10135, v10136, v10140, v10141, v10142, v10143, v10144, v10145, v10146, v10147)
  t841 = extract<63:56>(v10555)
  t842 = extract<55:48>(v10555)
  t843 = extract<47:40>(v10555)
  t844 = extract<39:32>(v10555)
  t845 = extract<31:24>(v10555)
  t846 = extract<23:16>(v10555)
  t847 = extract<15:8>(v10555)
  t848 = extract<63:56>(v10563)
  t849 = extract<55:48>(v10563)
  t850 = extract<47:40>(v10563)
  t851 = extract<39:32>(v10563)
  t852 = extract<31:24>(v10563)
  t853 = extract<23:16>(v10563)
  t854 = extract<15:8>(v10563)
  t855 = extract<63:56>(v10595)
  t856 = extract<55:48>(v10595)
  t857 = extract<47:40>(v10595)
  t858 = extract<39:32>(v10595)
  t859 = extract<31:24>(v10595)
  t860 = extract<23:16>(v10595)
  t861 = extract<15:8>(v10595)
  t862 = extract<63:56>(v10593)
  t863 = extract<55:48>(v10593)
  t864 = extract<47:40>(v10593)
  t865 = extract<39:32>(v10593)
  t866 = extract<31:24>(v10593)
  t867 = extract<23:16>(v10593)
  t868 = extract<15:8>(v10593)
  t869 = extract<7:0>(v10743)
  t870 = (0x2 * extract<7:0>(v10743))
  t871 = (0x3 * extract<7:0>(v10743))
  t872 = (0x4 * extract<7:0>(v10743))
  t873 = (0x5 * extract<7:0>(v10743))
  t874 = (0x6 * extract<7:0>(v10743))
  t875 = (0x7 * extract<7:0>(v10743))
  t876 = (0x8 * extract<7:0>(v10743))
  t877 = (0x9 * extract<7:0>(v10743))
  t878 = (0xa * extract<7:0>(v10743))
  t879 = (0xb * extract<7:0>(v10743))
  t880 = (0xc * extract<7:0>(v10743))
  t881 = (0xd * extract<7:0>(v10743))
  t882 = (0xe * extract<7:0>(v10743))
  t883 = (0xf * extract<7:0>(v10743))
  t884 = (0x10 * extract<7:0>(v10743))
  t885 = (0x11 * extract<7:0>(v10743))
  t886 = (0x12 * extract<7:0>(v10743))
  t887 = (0x13 * extract<7:0>(v10743))
  t888 = (0x14 * extract<7:0>(v10743))
  t889 = (0x15 * extract<7:0>(v10743))
  t890 = (0x16 * extract<7:0>(v10743))
  t891 = (0x17 * extract<7:0>(v10743))
  t892 = (0x18 * extract<7:0>(v10743))
  t893 = (0x19 * extract<7:0>(v10743))
  t894 = (0x1a * extract<7:0>(v10743))
  t895 = (0x1b * extract<7:0>(v10743))
  t896 = (0x1c * extract<7:0>(v10743))
  t897 = (0x1d * extract<7:0>(v10743))
  t898 = (0x1e * extract<7:0>(v10743))
  t899 = (0x1f * extract<7:0>(v10743))
  t900 = (0x20 * extract<7:0>(v10743))
  t901 = (0x21 * extract<7:0>(v10743))
  t902 = (0x22 * extract<7:0>(v10743))
  t903 = (0x23 * extract<7:0>(v10743))
  t904 = (0x24 * extract<7:0>(v10743))
  t905 = (0x25 * extract<7:0>(v10743))
  t906 = (0x26 * extract<7:0>(v10743))
  t907 = (0x27 * extract<7:0>(v10743))
  t908 = (0x28 * extract<7:0>(v10743))
  t909 = (0x29 * extract<7:0>(v10743))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401cdd4e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140ec449a: mov rbp, rsp
    rbp = v2770;

    // 0x140ec44a4: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x140ec44ac: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x140ec44b8: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x140ec4518: imul r8, rcx
    r8 = v2893;

    // 0x140ec451f: mov r11, rdx
    r11 = v2905;

    // 0x140ec4522: mov rdx, rdi
    rdx = v2792;

    // 0x140ec4533: mov r10, rax
    r10 = v2917;

    // 0x140ec4536: mov rsi, rax
    rsi = v2917;

    // 0x140ec4539: xor r10, r9
    r10 = v2919;

    // 0x140ec4540: mov rcx, r10
    rcx = v2932;

    // 0x140ec4547: mov rdi, r10
    rdi = v2932;

    // 0x140ec4569: mov r9, rax
    r9 = v2917;

    // 0x140ec456c: xor r9, r8
    r9 = v2991;

    // 0x140ec4573: mov rcx, r9
    rcx = v3002;

    // 0x140ec457a: mov r10, r9
    r10 = v3002;

    // 0x140ec45ac: mov r9, r14
    r9 = v2807;

    // 0x140ec45bc: mov r10, rdx
    r10 = v2915;

    // 0x140ec45d0: mov r15, rsi
    r15 = v2923;

    // 0x140ec45d3: xor r15, r11
    r15 = v3111;

    // 0x140ec45da: mov rcx, r15
    rcx = v3122;

    // 0x140ec45e1: mov rdx, r15
    rdx = v3122;

    // 0x140ec4609: mov r11, rsi
    r11 = v2923;

    // 0x140ec460c: mov r13, rsi
    r13 = v2923;

    // 0x140ec460f: xor r11, r8
    r11 = v3172;

    // 0x140ec4616: mov rcx, r11
    rcx = v3185;

    // 0x140ec461d: mov rsi, r12
    rsi = v2673;

    // 0x140ec4620: mov r12, r11
    r12 = v3185;

    // 0x140ec464b: mov r11, r13
    r11 = v3176;

    // 0x140ec4652: xor r11, r8
    r11 = v3243;

    // 0x140ec4659: mov rcx, r11
    rcx = v3265;

    // 0x140ec4660: mov r12, r11
    r12 = v3265;

    // 0x140ec4685: mov rdi, rcx
    rdi = v3325;

    // 0x140ec46b2: mov rax, qword ptr [rsi + 0x88]
    rax = v2058;

    // 0x140ec46c0: imul r8d, eax, 0xffffc013
    r8 = t1;

    // 0x140ec46c9: or rdi, r15
    rdi = v3236;

    // 0x140ec46e3: mov r12, r13
    r12 = v3176;

    // 0x140ec46e6: xor r12, r15
    r12 = v3433;

    // 0x140ec46ed: mov rcx, r12
    rcx = v3444;

    // 0x140ec46f4: mov r13, r12
    r13 = v3444;

    // 0x140ec4741: imul r14, rax
    r14 = v3153;

    // 0x140ec4748: imul rcx, qword ptr [rbp - 0xa8]
    rcx = v3569;

    // 0x140ec477b: mov r15, qword ptr [rbp - 0x20]
    r15 = v2864;

    // 0x140ec478f: imul rbx, rax
    rbx = v3639;

    // 0x140ec47a5: mov r13, rax
    r13 = v3668;

    // 0x140ec47a8: mov rax, rsi
    rax = v3198;

    // 0x140ec47b2: mov r15, qword ptr [rsi]
    r15 = v2710;

    // 0x140ec47bc: mov rsi, qword ptr [rsi + 8]
    rsi = v2048;

    // 0x140ec47c4: mov rsi, qword ptr [rax + 0x30]
    rsi = v2050;

    // 0x140ec47cf: mov edi, dword ptr [rax + 0x50]
    rdi = t2;

    // 0x140ec47d2: mov r12, qword ptr [rax + 0xc0]
    r12 = v2390;

    // 0x140ec47d9: mov rsi, qword ptr [rax + 0xe8]
    rsi = v2051;

    // 0x140ec47e7: mov rsi, qword ptr [rax + 0xf8]
    rsi = v2053;

    // 0x140ec47f5: mov rsi, qword ptr [rax + 0x120]
    rsi = v2057;

    // 0x140ec480e: mov rsi, qword ptr [rax + 0x150]
    rsi = v2403;

    // 0x140ec481c: mov rdx, qword ptr [rax + 0x158]
    rdx = v2059;

    // 0x140ec4846: mov rsi, qword ptr [rax + 0x170]
    rsi = v2049;

    // 0x140ec487a: mov rax, qword ptr [rbp - 0x28]
    rax = v2961;

    // 0x140ec4890: mov r8, qword ptr [rbp - 0x10]
    r8 = v3082;

    // 0x140ec48a7: shr edi, 0x1f
    rdi = t3;

    // 0x140ec48ae: imul r15, rdi
    r15 = t4;

    // 0x140ec48b2: add rdx, r15
    rdx = t5;

    // 0x140ec48b5: sub rdx, rbx
    rdx = t6;

    // 0x140ec48c2: add r8, rdx
    r8 = t7;

    // 0x140ec48c5: mov rdi, r10
    rdi = v3090;

    // 0x140ec48d1: mov rsi, r13
    rsi = v3670;

    // 0x140ec48db: imul r8, r13
    r8 = v3959;

    // 0x140ec48df: add r11, r8
    r11 = t8;

    // 0x140ec4912: mov rcx, r10
    rcx = v4055;

    // 0x140ec4932: mov rcx, r12
    rcx = v3727;

    // 0x140ec4938: mov r13, rdi
    r13 = v3967;

    // 0x140ec493b: mov rbx, rcx
    rbx = v4094;

    // 0x140ec4951: imul r14, qword ptr [rbp - 0x18]
    r14 = v4075;

    // 0x140ec4959: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2849;

    // 0x140ec4960: imul r8, rdi
    r8 = v4136;

    // 0x140ec4964: mov rax, qword ptr [rbp - 0x20]
    rax = v2864;

    // 0x140ec4968: mov r14, rax
    r14 = v4150;

    // 0x140ec498b: mov r15, r10
    r15 = v4055;

    // 0x140ec49a1: imul r12, qword ptr [rbp - 0x28]
    r12 = t9;

    // 0x140ec49a6: add r14, r12
    r14 = t10;

    // 0x140ec49a9: imul r11, qword ptr [rbp - 0x48]
    r11 = v4172;

    // 0x140ec49ae: sub r14, r11
    r14 = t11;

    // 0x140ec49b1: sub r14, r8
    r14 = t12;

    // 0x140ec49be: add rbx, r14
    rbx = t13;

    // 0x140ec49ca: imul rbx, rsi
    rbx = v4251;

    // 0x140ec49ce: add rdx, rbx
    rdx = t14;

    // 0x140ec49f3: mov r12, rax
    r12 = v4150;

    // 0x140ec49f6: mov r8, rax
    r8 = v4150;

    // 0x140ec4a09: imul r11, rdi
    r11 = v4333;

    // 0x140ec4a2e: mov r8, rax
    r8 = v4150;

    // 0x140ec4a41: imul r11, rdi
    r11 = v4395;

    // 0x140ec4a45: mov r15, rdi
    r15 = v4144;

    // 0x140ec4a58: mov rax, qword ptr [rbp - 0x50]
    rax = v4020;

    // 0x140ec4a6d: mov r8, r12
    r8 = v4319;

    // 0x140ec4a80: imul r11, rdi
    r11 = v4461;

    // 0x140ec4a87: mov rsi, r13
    rsi = v4102;

    // 0x140ec4aa1: imul rax, qword ptr [rbp - 0xa0]
    rax = t15;

    // 0x140ec4acb: mov rdx, r10
    rdx = v4055;

    // 0x140ec4afe: mov r13, qword ptr [rbp - 0x18]
    r13 = v3547;

    // 0x140ec4b02: imul rbx, r13
    rbx = v4560;

    // 0x140ec4b09: imul r8, rdi
    r8 = v4609;

    // 0x140ec4b0d: mov rbx, r12
    rbx = v4319;

    // 0x140ec4b43: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3919;

    // 0x140ec4b47: imul r14, rdi
    r14 = t16;

    // 0x140ec4b4b: add rbx, r14
    rbx = t17;

    // 0x140ec4b4e: mov rax, qword ptr [rbp - 0x48]
    rax = v3612;

    // 0x140ec4b52: imul r11, rax
    r11 = v4641;

    // 0x140ec4b56: sub rbx, r11
    rbx = t18;

    // 0x140ec4b59: sub rbx, r8
    rbx = t19;

    // 0x140ec4b66: add rcx, rbx
    rcx = t20;

    // 0x140ec4b72: mov r14, qword ptr [rbp - 0x98]
    r14 = v3670;

    // 0x140ec4b79: imul rcx, r14
    rcx = v4722;

    // 0x140ec4b7d: add rdx, rcx
    rdx = t21;

    // 0x140ec4b9f: mov rsi, r9
    rsi = v3071;

    // 0x140ec4ba5: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3082;

    // 0x140ec4ba9: mov rcx, rbx
    rcx = v4794;

    // 0x140ec4bd9: imul r10, r13
    r10 = v4808;

    // 0x140ec4be0: imul rdx, r15
    rdx = v4847;

    // 0x140ec4be8: mov r11, r12
    r11 = v4319;

    // 0x140ec4c08: mov r9, rbx
    r9 = v4794;

    // 0x140ec4c1e: imul rbx, rdi
    rbx = t22;

    // 0x140ec4c22: add r11, rbx
    r11 = t23;

    // 0x140ec4c25: imul r8, rax
    r8 = v4873;

    // 0x140ec4c29: sub r11, r8
    r11 = t24;

    // 0x140ec4c36: add r9, r11
    r9 = t25;

    // 0x140ec4c39: mov rdi, qword ptr [rbp - 0x100]
    rdi = v4102;

    // 0x140ec4c49: mov rax, r14
    rax = v4754;

    // 0x140ec4c4c: imul r9, r14
    r9 = v4944;

    // 0x140ec4c50: add rcx, r9
    rcx = t26;

    // 0x140ec4c6d: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3727;

    // 0x140ec4c74: mov r14, qword ptr [rbp - 0xb0]
    r14 = v4770;

    // 0x140ec4c7b: sub rdx, r14
    rdx = v5011;

    // 0x140ec4c8e: mov r13, rsi
    r13 = v4785;

    // 0x140ec4c94: imul r8, r15
    r8 = v5023;

    // 0x140ec4ca8: add r8, r14
    r8 = v5050;

    // 0x140ec4cab: imul rdx, rax
    rdx = v5064;

    // 0x140ec4ccd: mov rdx, r12
    rdx = v4319;

    // 0x140ec4ce0: imul r8, r15
    r8 = v5126;

    // 0x140ec4cf4: movdqu xmm1, xmmword ptr [rdx + rcx]
    zmm1 = t27;

    // 0x140ec4d06: mov rdx, r12
    rdx = v4319;

    // 0x140ec4d19: imul r8, r15
    r8 = v5180;

    // 0x140ec4d2d: movdqu xmm0, xmmword ptr [rdx + rcx]
    zmm0 = t28;

    // 0x140ec4d3f: mov rdx, r12
    rdx = v4319;

    // 0x140ec4d52: imul r8, r15
    r8 = v5234;

    // 0x140ec4d78: mov rdx, r12
    rdx = v4319;

    // 0x140ec4d8b: imul r8, r15
    r8 = v5304;

    // 0x140ec4db1: mov rdx, r12
    rdx = v4319;

    // 0x140ec4dc4: imul r8, r15
    r8 = v5374;

    // 0x140ec4ddb: imul rax, qword ptr [rbp - 0x38]
    rax = t29;

    // 0x140ec4e02: mov rdx, r12
    rdx = v4319;

    // 0x140ec4e15: imul r8, r15
    r8 = v5454;

    // 0x140ec4e29: movzx r9d, word ptr [rdx + rcx]
    r9 = t30;

    // 0x140ec4e4b: imul rdx, r15
    rdx = v5507;

    // 0x140ec4e59: mov r8, r9
    r8 = v5486;

    // 0x140ec4e5c: xor r8, rsi
    r8 = t31;

    // 0x140ec4e5f: imul r8, rsi
    r8 = t32;

    // 0x140ec4e63: mov rcx, r8
    rcx = v5530;

    // 0x140ec4e66: shr rcx, 0x3c
    rcx = t33;

    // 0x140ec4e6a: mov rax, r8
    rax = v5530;

    // 0x140ec4e6d: shr rax, 0x20
    rax = t34;

    // 0x140ec4e71: shr rax, cl
    rax = t35;

    // 0x140ec4e81: xor rax, r8
    rax = t36;

    // 0x140ec4e84: imul rax, rsi
    rax = t37;

    // 0x140ec4e92: mov r8, r9
    r8 = v5486;

    // 0x140ec4e95: xor r8, rsi
    r8 = t38;

    // 0x140ec4e98: imul r8, rsi
    r8 = t39;

    // 0x140ec4e9c: mov rcx, r8
    rcx = v5608;

    // 0x140ec4e9f: shr rcx, 0x3c
    rcx = t40;

    // 0x140ec4ea3: mov r10, r8
    r10 = v5608;

    // 0x140ec4ea6: shr r10, 0x20
    r10 = t41;

    // 0x140ec4eaa: shr r10, cl
    r10 = t42;

    // 0x140ec4eb7: mov r12, qword ptr [rbp - 0xf8]
    r12 = v4511;

    // 0x140ec4ebe: mov rbx, r12
    rbx = v5639;

    // 0x140ec4ec1: xor rbx, r11
    rbx = t43;

    // 0x140ec4ec4: imul rbx, r11
    rbx = t44;

    // 0x140ec4ec8: mov rcx, rbx
    rcx = v5650;

    // 0x140ec4ecb: shr rcx, 0x3c
    rcx = t45;

    // 0x140ec4ecf: mov rdx, rbx
    rdx = v5650;

    // 0x140ec4ed2: shr rdx, 0x20
    rdx = t46;

    // 0x140ec4ed6: shr rdx, cl
    rdx = t47;

    // 0x140ec4ed9: xor r10, r8
    r10 = t48;

    // 0x140ec4edc: imul r10, rsi
    r10 = t49;

    // 0x140ec4ee0: xor rdx, rbx
    rdx = t50;

    // 0x140ec4ee3: imul rdx, r11
    rdx = t51;

    // 0x140ec4ef1: mov r11, r12
    r11 = v5639;

    // 0x140ec4ef4: xor r11, rsi
    r11 = t52;

    // 0x140ec4ef7: imul r11, rsi
    r11 = t53;

    // 0x140ec4efb: mov rcx, r11
    rcx = v5712;

    // 0x140ec4efe: shr rcx, 0x3c
    rcx = t54;

    // 0x140ec4f02: mov r8, r11
    r8 = v5712;

    // 0x140ec4f05: shr r8, 0x20
    r8 = t55;

    // 0x140ec4f09: shr r8, cl
    r8 = t56;

    // 0x140ec4f0c: xor r8, r11
    r8 = t57;

    // 0x140ec4f0f: imul r8, rsi
    r8 = t58;

    // 0x140ec4f13: xor rdx, r8
    rdx = t59;

    // 0x140ec4f20: mov r11, r12
    r11 = v5639;

    // 0x140ec4f23: xor r11, rsi
    r11 = t60;

    // 0x140ec4f26: imul r11, rsi
    r11 = t61;

    // 0x140ec4f2a: mov rcx, r11
    rcx = v5770;

    // 0x140ec4f2d: shr rcx, 0x3c
    rcx = t62;

    // 0x140ec4f31: mov rbx, r11
    rbx = v5770;

    // 0x140ec4f34: shr rbx, 0x20
    rbx = t63;

    // 0x140ec4f38: shr rbx, cl
    rbx = t64;

    // 0x140ec4f45: xor rcx, rdx
    rcx = t65;

    // 0x140ec4f48: xor rbx, r11
    rbx = t66;

    // 0x140ec4f4b: imul rbx, rsi
    rbx = t67;

    // 0x140ec4f4f: xor rbx, r8
    rbx = t68;

    // 0x140ec4f5c: xor rdi, rbx
    rdi = t69;

    // 0x140ec4f5f: xor rax, r10
    rax = t70;

    // 0x140ec4f73: add rsi, rax
    rsi = t71;

    // 0x140ec4f78: or rdi, rcx
    rdi = t72;

    // 0x140ec4f82: sete dl
    rdx = t73;

    // 0x140ec4f8f: mov rbx, r12
    rbx = v5639;

    // 0x140ec4f92: xor rbx, r11
    rbx = t74;

    // 0x140ec4f95: imul rbx, r11
    rbx = t75;

    // 0x140ec4f99: mov rcx, rbx
    rcx = v5901;

    // 0x140ec4f9c: shr rcx, 0x3c
    rcx = t76;

    // 0x140ec4fa0: mov r14, rbx
    r14 = v5901;

    // 0x140ec4fa3: shr r14, 0x20
    r14 = t77;

    // 0x140ec4fa7: shr r14, cl
    r14 = t78;

    // 0x140ec4faa: xor r14, rbx
    r14 = t79;

    // 0x140ec4fad: imul r14, r11
    r14 = t80;

    // 0x140ec4fb1: xor r14, r8
    r14 = t81;

    // 0x140ec4fc0: xor rax, r14
    rax = t82;

    // 0x140ec4fca: sete bl
    rbx = t83;

    // 0x140ec4fcd: and ebx, edx
    rbx = t84;

    // 0x140ec4fd9: mov r11, r9
    r11 = v5486;

    // 0x140ec4fdc: xor r11, r8
    r11 = t85;

    // 0x140ec4fdf: imul r11, r8
    r11 = t86;

    // 0x140ec4fe3: mov rcx, r11
    rcx = v5996;

    // 0x140ec4fe6: shr rcx, 0x3c
    rcx = t87;

    // 0x140ec4fea: mov rdx, r11
    rdx = v5996;

    // 0x140ec4fed: shr rdx, 0x20
    rdx = t88;

    // 0x140ec4ff1: shr rdx, cl
    rdx = t89;

    // 0x140ec4ff4: xor rdx, r11
    rdx = t90;

    // 0x140ec4ff7: imul rdx, r8
    rdx = t91;

    // 0x140ec4ffb: xor rdx, r10
    rdx = t92;

    // 0x140ec5008: mov r11, r9
    r11 = v5486;

    // 0x140ec500b: xor r11, r8
    r11 = t93;

    // 0x140ec500e: imul r11, r8
    r11 = t94;

    // 0x140ec5012: mov rcx, r11
    rcx = v6054;

    // 0x140ec5015: shr rcx, 0x3c
    rcx = t95;

    // 0x140ec5019: mov r14, r11
    r14 = v6054;

    // 0x140ec501c: shr r14, 0x20
    r14 = t96;

    // 0x140ec5020: shr r14, cl
    r14 = t97;

    // 0x140ec502d: xor rcx, rdx
    rcx = t98;

    // 0x140ec5030: xor r14, r11
    r14 = t99;

    // 0x140ec5033: imul r14, r8
    r14 = t100;

    // 0x140ec5037: xor r14, r10
    r14 = t101;

    // 0x140ec5044: xor rax, r14
    rax = t102;

    // 0x140ec5049: or rax, rcx
    rax = t103;

    // 0x140ec5053: sete dl
    rdx = t104;

    // 0x140ec5060: xor r9, r8
    r9 = t105;

    // 0x140ec5063: imul r9, r8
    r9 = t106;

    // 0x140ec5067: mov rcx, r9
    rcx = v6155;

    // 0x140ec506a: shr rcx, 0x3c
    rcx = t107;

    // 0x140ec506e: mov r11, r9
    r11 = v6155;

    // 0x140ec5071: shr r11, 0x20
    r11 = t108;

    // 0x140ec5075: shr r11, cl
    r11 = t109;

    // 0x140ec5078: xor r11, r9
    r11 = t110;

    // 0x140ec507b: imul r11, r8
    r11 = t111;

    // 0x140ec507f: xor r11, r10
    r11 = t112;

    // 0x140ec508c: xor rax, r11
    rax = t113;

    // 0x140ec509b: sete al
    rax = t114;

    // 0x140ec509e: and eax, edx
    rax = t115;

    // 0x140ec50a0: or eax, ebx
    rax = t116;

    // 0x140ec50a2: mov rdi, rax
    rdi = v6235;

    // 0x140ec50b6: mov rax, qword ptr [rbp - 0x50]
    rax = v4020;

    // 0x140ec50ba: mov r9, rax
    r9 = v6257;

    // 0x140ec50bd: xor r9, rdx
    r9 = v6255;

    // 0x140ec50c4: mov rcx, r9
    rcx = v6268;

    // 0x140ec50cb: mov r8, r9
    r8 = v6268;

    // 0x140ec50e2: mov r11, rax
    r11 = v6257;

    // 0x140ec50e5: xor r11, r10
    r11 = v6304;

    // 0x140ec50ec: mov rcx, r11
    rcx = v6315;

    // 0x140ec50f3: mov r9, r11
    r9 = v6315;

    // 0x140ec5115: mov r10, rax
    r10 = v6257;

    // 0x140ec5118: xor r10, rdx
    r10 = v6366;

    // 0x140ec511f: mov rcx, r10
    rcx = v6377;

    // 0x140ec5126: mov r11, r10
    r11 = v6377;

    // 0x140ec513d: mov rbx, rcx
    rbx = v6408;

    // 0x140ec515e: mov r11, rcx
    r11 = v6448;

    // 0x140ec5172: mov r9, rax
    r9 = v6257;

    // 0x140ec5175: xor r9, rdx
    r9 = v6468;

    // 0x140ec517c: mov rcx, r9
    rcx = v6479;

    // 0x140ec5183: mov r10, r9
    r10 = v6479;

    // 0x140ec51a4: mov rdx, rax
    rdx = v6528;

    // 0x140ec51ae: imul rsi, rdi
    rsi = t117;

    // 0x140ec51be: mov r10, r13
    r10 = v5040;

    // 0x140ec51d9: sub r8, rsi
    r8 = t118;

    // 0x140ec51dc: imul r8, rcx
    r8 = v6600;

    // 0x140ec51e0: mov rcx, r11
    rcx = v6455;

    // 0x140ec5201: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3176;

    // 0x140ec5205: xor rdi, rdx
    rdi = v6646;

    // 0x140ec520c: mov rcx, rdi
    rcx = v6657;

    // 0x140ec5213: mov rax, rdi
    rax = v6657;

    // 0x140ec522f: add r8, rsi
    r8 = t119;

    // 0x140ec5232: mov rcx, rax
    rcx = v6697;

    // 0x140ec5235: sub rcx, r8
    rcx = t120;

    // 0x140ec5242: add rax, rcx
    rax = t121;

    // 0x140ec5245: mov r13, qword ptr [rbp - 0x18]
    r13 = v3547;

    // 0x140ec525d: mov r9, qword ptr [rbp - 0x58]
    r9 = v2794;

    // 0x140ec5261: mov rsi, r9
    rsi = v6772;

    // 0x140ec5264: xor rsi, rdx
    rsi = v6770;

    // 0x140ec526b: mov rcx, rsi
    rcx = v6783;

    // 0x140ec5272: mov rdi, rsi
    rdi = v6783;

    // 0x140ec527c: imul rax, r13
    rax = v6735;

    // 0x140ec5280: add rax, r8
    rax = t122;

    // 0x140ec5294: mov rsi, r9
    rsi = v6772;

    // 0x140ec5297: xor rsi, rdx
    rsi = v6835;

    // 0x140ec529e: mov rcx, rsi
    rcx = v6846;

    // 0x140ec52a5: mov r8, rsi
    r8 = v6846;

    // 0x140ec52b9: mov r15, qword ptr [rbp - 0x48]
    r15 = v3612;

    // 0x140ec52ca: sub r13, rax
    r13 = t123;

    // 0x140ec52d4: imul r13, rcx
    r13 = v6899;

    // 0x140ec5301: mov r8, r9
    r8 = v6772;

    // 0x140ec5304: mov r10, r9
    r10 = v6772;

    // 0x140ec5307: xor r8, rdx
    r8 = v6957;

    // 0x140ec530e: mov rcx, r8
    rcx = v6970;

    // 0x140ec5315: mov r9, r8
    r9 = v6970;

    // 0x140ec533d: sete r12b
    r12 = t124;

    // 0x140ec534f: mov r8, r10
    r8 = v6961;

    // 0x140ec5352: xor r8, rdx
    r8 = v7043;

    // 0x140ec5359: mov rcx, r8
    rcx = v7054;

    // 0x140ec5360: mov r9, r8
    r9 = v7054;

    // 0x140ec5398: mov r8, r10
    r8 = v6961;

    // 0x140ec539b: xor r8, rdx
    r8 = v7127;

    // 0x140ec53a2: mov rcx, r8
    rcx = v7138;

    // 0x140ec53a9: mov r9, r8
    r9 = v7138;

    // 0x140ec53c4: mov rdx, r9
    rdx = v7178;

    // 0x140ec53c7: sub rdx, rax
    rdx = t125;

    // 0x140ec53ca: sub rdx, r13
    rdx = t126;

    // 0x140ec53d7: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3794;

    // 0x140ec53de: mov r9, r14
    r9 = v7216;

    // 0x140ec53e1: xor r9, r8
    r9 = t127;

    // 0x140ec53e4: imul r9, r8
    r9 = t128;

    // 0x140ec53e8: mov rcx, r9
    rcx = v7227;

    // 0x140ec53eb: shr rcx, 0x3c
    rcx = t129;

    // 0x140ec53ef: mov r10, r9
    r10 = v7227;

    // 0x140ec53f2: shr r10, 0x20
    r10 = t130;

    // 0x140ec53f6: shr r10, cl
    r10 = t131;

    // 0x140ec5403: add rdi, rdx
    rdi = t132;

    // 0x140ec5406: xor r10, r9
    r10 = t133;

    // 0x140ec5409: imul r10, r8
    r10 = t134;

    // 0x140ec5417: mov r8, r14
    r8 = v7216;

    // 0x140ec541a: mov rdx, r14
    rdx = v7216;

    // 0x140ec541d: xor r8, rsi
    r8 = t135;

    // 0x140ec5420: imul r8, rsi
    r8 = t136;

    // 0x140ec5424: mov rcx, r8
    rcx = v7290;

    // 0x140ec5427: shr rcx, 0x3c
    rcx = t137;

    // 0x140ec542b: mov r9, r8
    r9 = v7290;

    // 0x140ec542e: shr r9, 0x20
    r9 = t138;

    // 0x140ec5432: shr r9, cl
    r9 = t139;

    // 0x140ec5435: xor r9, r8
    r9 = t140;

    // 0x140ec5438: imul r9, rsi
    r9 = t141;

    // 0x140ec543c: mov ecx, r12d
    rcx = t142;

    // 0x140ec543f: and cl, r11b
    rcx = t143;

    // 0x140ec5442: and cl, bl
    rcx = t143;

    // 0x140ec5455: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5040;

    // 0x140ec545c: mov r12, qword ptr [rbp - 0x98]
    r12 = v3670;

    // 0x140ec5466: lea r14, [rax + r13]
    r14 = t144;

    // 0x140ec546a: add r14, rdi
    r14 = v7382;

    // 0x140ec5477: sub r8, r14
    r8 = t145;

    // 0x140ec5481: imul r8, rcx
    r8 = v7394;

    // 0x140ec5485: xor r9, r10
    r9 = t146;

    // 0x140ec5495: sete bl
    rbx = t147;

    // 0x140ec54a5: mov r9, rdx
    r9 = v7281;

    // 0x140ec54a8: xor r9, rsi
    r9 = t148;

    // 0x140ec54ab: imul r9, rsi
    r9 = t149;

    // 0x140ec54af: mov rcx, r9
    rcx = v7453;

    // 0x140ec54b2: shr rcx, 0x3c
    rcx = t150;

    // 0x140ec54b6: mov r15, r9
    r15 = v7453;

    // 0x140ec54b9: shr r15, 0x20
    r15 = t151;

    // 0x140ec54bd: shr r15, cl
    r15 = t152;

    // 0x140ec54c0: xor r15, r9
    r15 = t153;

    // 0x140ec54c3: imul r15, rsi
    r15 = t154;

    // 0x140ec54c7: xor r15, r10
    r15 = t155;

    // 0x140ec54d7: sete r11b
    r11 = t156;

    // 0x140ec54e9: xor rdx, rsi
    rdx = t157;

    // 0x140ec54ec: imul rdx, rsi
    rdx = t158;

    // 0x140ec54f0: mov rcx, rdx
    rcx = v7525;

    // 0x140ec54f3: shr rcx, 0x3c
    rcx = t159;

    // 0x140ec54f7: mov r15, rdx
    r15 = v7525;

    // 0x140ec54fa: shr r15, 0x20
    r15 = t160;

    // 0x140ec54fe: shr r15, cl
    r15 = t161;

    // 0x140ec5501: xor r15, rdx
    r15 = t162;

    // 0x140ec5504: imul r15, rsi
    r15 = t163;

    // 0x140ec5508: xor r15, r10
    r15 = t164;

    // 0x140ec550b: mov ecx, r11d
    rcx = t165;

    // 0x140ec550e: and cl, bl
    rcx = t166;

    // 0x140ec551d: sete bl
    rbx = t167;

    // 0x140ec5523: add r14, r8
    r14 = t168;

    // 0x140ec5530: sub rdx, r14
    rdx = t169;

    // 0x140ec5533: add rax, qword ptr [rbp - 0x120]
    rax = t170;

    // 0x140ec553a: add rax, r13
    rax = t171;

    // 0x140ec553d: add rax, rdi
    rax = v7624;

    // 0x140ec5540: add rax, r8
    rax = t172;

    // 0x140ec554d: add rsi, rax
    rsi = t173;

    // 0x140ec5550: and cl, bl
    rcx = t174;

    // 0x140ec5552: movzx r11d, cl
    r11 = t175;

    // 0x140ec5556: or r11d, dword ptr [rbp - 0x28]
    r11 = t176;

    // 0x140ec555a: and r11d, r12d
    r11 = t177;

    // 0x140ec555d: imul rdx, r11
    rdx = t178;

    // 0x140ec5561: add rsi, rdx
    rsi = t179;

    // 0x140ec5572: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3698;

    // 0x140ec5576: imul rsi, rcx
    rsi = t180;

    // 0x140ec5584: mov rax, rcx
    rax = v7710;

    // 0x140ec5587: imul rax, r8
    rax = t181;

    // 0x140ec558e: imul r8, rcx
    r8 = t182;

    // 0x140ec5592: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5040;

    // 0x140ec55a1: mov r9, qword ptr [rbp - 0xf0]
    r9 = v4297;

    // 0x140ec55a8: mov rdi, r9
    rdi = v7754;

    // 0x140ec55b6: mov rdx, r9
    rdx = v7754;

    // 0x140ec55bc: add rdi, rax
    rdi = v7720;

    // 0x140ec55bf: add rdx, rax
    rdx = v7720;

    // 0x140ec55c2: mov rax, qword ptr [rbp - 0x10]
    rax = v6580;

    // 0x140ec55c6: imul rdi, rax
    rdi = v7791;

    // 0x140ec55ca: add rsi, rdi
    rsi = t183;

    // 0x140ec55cd: sub r8, rdi
    r8 = t184;

    // 0x140ec55d0: sub rdx, rdi
    rdx = t185;

    // 0x140ec55d3: mov r13, qword ptr [rbp - 0x20]
    r13 = v6907;

    // 0x140ec55e0: mov r12, qword ptr [rbp - 0x18]
    r12 = v6752;

    // 0x140ec55e4: mov rcx, r12
    rcx = v7848;

    // 0x140ec55e7: mov r15, qword ptr [rbp - 0xe8]
    r15 = v7349;

    // 0x140ec55ee: or rcx, r15
    rcx = v7850;

    // 0x140ec5601: or r14, rax
    r14 = v7881;

    // 0x140ec5607: mov r9, rcx
    r9 = v7854;

    // 0x140ec5614: mov rdi, r8
    rdi = v7821;

    // 0x140ec5617: mov rcx, r8
    rcx = v7821;

    // 0x140ec561a: imul rcx, r9
    rcx = v7919;

    // 0x140ec561e: add rsi, rcx
    rsi = t186;

    // 0x140ec5621: sub rdx, rcx
    rdx = t187;

    // 0x140ec5624: sub rdi, rcx
    rdi = t188;

    // 0x140ec5627: mov r10, qword ptr [rbp - 0x30]
    r10 = v7402;

    // 0x140ec562b: imul rdx, r10
    rdx = v7933;

    // 0x140ec562f: add rsi, rdx
    rsi = t189;

    // 0x140ec5632: sub rdi, rdx
    rdi = t190;

    // 0x140ec5635: imul rdi, r11
    rdi = t191;

    // 0x140ec5639: add rdi, rsi
    rdi = t192;

    // 0x140ec5640: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3711;

    // 0x140ec5647: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3755;

    // 0x140ec564b: sub rsi, rdi
    rsi = t193;

    // 0x140ec564e: mov rcx, r14
    rcx = v7890;

    // 0x140ec5651: imul rcx, rsi
    rcx = v7998;

    // 0x140ec5655: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3742;

    // 0x140ec565c: sub rdx, rdi
    rdx = t194;

    // 0x140ec565f: sub rdx, rcx
    rdx = t195;

    // 0x140ec5662: sub rsi, rcx
    rsi = t196;

    // 0x140ec5665: add rcx, rdi
    rcx = t197;

    // 0x140ec5668: imul rdx, r10
    rdx = v8022;

    // 0x140ec566c: add rcx, rdx
    rcx = t198;

    // 0x140ec566f: sub rsi, rdx
    rsi = t199;

    // 0x140ec5672: imul rsi, r11
    rsi = t200;

    // 0x140ec5676: add rsi, rcx
    rsi = t201;

    // 0x140ec5680: mov rcx, qword ptr [rbp - 0x128]
    rcx = v6528;

    // 0x140ec56aa: mov r9, qword ptr [rbp - 0x70]
    r9 = v3353;

    // 0x140ec56b1: or rax, r15
    rax = v7881;

    // 0x140ec56c2: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v3500;

    // 0x140ec56c9: or rcx, qword ptr [rbp - 0x78]
    rcx = v3406;

    // 0x140ec56d7: mov r8, qword ptr [rbp - 0x158]
    r8 = v5567;

    // 0x140ec56de: mov rcx, qword ptr [rcx + r8]
    rcx = t202;

    // 0x140ec56e8: or rsi, rax
    rsi = v8116;

    // 0x140ec56eb: mov r8, qword ptr [rbp - 0x80]
    r8 = v3336;

    // 0x140ec56f2: imul rsi, r9
    rsi = v8108;

    // 0x140ec56f6: mov rax, qword ptr [rbp - 0x50]
    rax = v4020;

    // 0x140ec56fd: add r8, rax
    r8 = v8193;

    // 0x140ec5700: imul r8, r10
    r8 = v8201;

    // 0x140ec5704: mov rax, r9
    rax = v8108;

    // 0x140ec5727: imul rax, r11
    rax = t203;

    // 0x140ec572b: add rdx, rax
    rdx = v8268;

    // 0x140ec5732: mov rax, qword ptr [rbp - 0xc0]
    rax = v3381;

    // 0x140ec5739: sub rax, rcx
    rax = t204;

    // 0x140ec573c: or r10, r13
    r10 = v7949;

    // 0x140ec573f: or r11, r15
    r11 = v7678;

    // 0x140ec5746: or r10, r11
    r10 = t205;

    // 0x140ec574d: mov r15, r10
    r15 = v8326;

    // 0x140ec5750: or r15, qword ptr [rbp - 0x10]
    r15 = t206;

    // 0x140ec5754: or r15, r12
    r15 = t207;

    // 0x140ec5757: imul rax, r15
    rax = t208;

    // 0x140ec575b: add rax, rcx
    rax = t209;

    // 0x140ec5765: mov r12, qword ptr [rbp - 0xf0]
    r12 = v4297;

    // 0x140ec576f: mov r10, qword ptr [rbp - 0x108]
    r10 = v3742;

    // 0x140ec5776: or eax, r10d
    rax = t210;

    // 0x140ec5779: lea edi, [r12 + r10]
    rdi = t211;

    // 0x140ec577d: mov esi, edi
    rsi = t211;

    // 0x140ec5787: mov ecx, r10d
    rcx = t212;

    // 0x140ec578a: and ecx, r8d
    rcx = t213;

    // 0x140ec578d: and esi, r8d
    rsi = t214;

    // 0x140ec5793: mov r11, r12
    r11 = v8383;

    // 0x140ec579a: mov rax, r10
    rax = v8387;

    // 0x140ec579d: shr rax, 0x1c
    rax = t215;

    // 0x140ec57a1: mov r9d, eax
    r9 = t216;

    // 0x140ec57a4: and r9d, r8d
    r9 = t217;

    // 0x140ec57a7: lea ebx, [r11 + rax]
    rbx = t218;

    // 0x140ec57ab: or eax, r11d
    rax = t219;

    // 0x140ec57b9: seta cl
    rcx = t220;

    // 0x140ec57bc: add ebx, edx
    rbx = t218;

    // 0x140ec57be: mov esi, ebx
    rsi = t218;

    // 0x140ec57c0: and esi, r8d
    rsi = t221;

    // 0x140ec57c5: sub ebx, ecx
    rbx = t222;

    // 0x140ec57c7: and r8d, ebx
    r8 = t223;

    // 0x140ec57ca: shl rbx, 0x1c
    rbx = t224;

    // 0x140ec57ce: or rdi, rbx
    rdi = v8555;

    // 0x140ec57d1: mov r13, r12
    r13 = v8383;

    // 0x140ec57d8: shr r10, 0x38
    r10 = t225;

    // 0x140ec57df: or bl, r10b
    rbx = t226;

    // 0x140ec57e5: seta r9b
    r9 = t227;

    // 0x140ec5800: seta sil
    rsi = t228;

    // 0x140ec5804: add eax, ecx
    rax = t229;

    // 0x140ec5806: neg eax
    rax = t230;

    // 0x140ec580d: sete al
    rax = t231;

    // 0x140ec5810: add r13b, r10b
    r13 = t226;

    // 0x140ec5813: add r13b, dl
    r13 = t226;

    // 0x140ec5816: and cl, al
    rcx = t232;

    // 0x140ec5818: or cl, sil
    rcx = t233;

    // 0x140ec581b: add cl, bl
    rcx = t234;

    // 0x140ec581d: sub r13b, cl
    r13 = t235;

    // 0x140ec582a: and rax, rdi
    rax = t236;

    // 0x140ec582d: movzx ecx, r13b
    rcx = t237;

    // 0x140ec5831: shl rcx, 0x38
    rcx = t238;

    // 0x140ec5835: or rax, rcx
    rax = t239;

    // 0x140ec5838: mov rdx, r12
    rdx = v8383;

    // 0x140ec583b: mov r9, qword ptr [rbp - 0x38]
    r9 = v3755;

    // 0x140ec583f: or rdx, r9
    rdx = v8747;

    // 0x140ec5842: lea rcx, [r12 + r9]
    rcx = v8747;

    // 0x140ec5846: mov rsi, rcx
    rsi = v8756;

    // 0x140ec584c: mov r13, qword ptr [rbp - 0xc8]
    r13 = v3729;

    // 0x140ec5853: sub r13, rax
    r13 = t240;

    // 0x140ec5856: imul r14, r13
    r14 = v8770;

    // 0x140ec5864: mov rdi, r9
    rdi = v8747;

    // 0x140ec5867: and rdi, rdx
    rdi = t241;

    // 0x140ec586a: and rsi, rdx
    rsi = t242;

    // 0x140ec5871: mov r8, r9
    r8 = v8747;

    // 0x140ec5874: shr r8, 0x29
    r8 = t243;

    // 0x140ec587b: or ebx, r8d
    rbx = t244;

    // 0x140ec5881: adc r12d, r8d
    r12 = t245;

    // 0x140ec588a: sbb r12d, ebx
    r12 = t246;

    // 0x140ec588d: shl r12, 0x29
    r12 = t247;

    // 0x140ec5891: or r12, rcx
    r12 = v8867;

    // 0x140ec5894: sub r12, rax
    r12 = t248;

    // 0x140ec5897: add rax, r14
    rax = t249;

    // 0x140ec589a: sub r12, r14
    r12 = t250;

    // 0x140ec589d: mov rcx, r13
    rcx = v8770;

    // 0x140ec58a3: mov r14, qword ptr [rbp - 0x30]
    r14 = v7402;

    // 0x140ec58a7: imul r12, r14
    r12 = v8897;

    // 0x140ec58ab: add rax, r12
    rax = t251;

    // 0x140ec58ae: sub rcx, r12
    rcx = t252;

    // 0x140ec58b1: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v7678;

    // 0x140ec58b8: imul rcx, rbx
    rcx = t253;

    // 0x140ec58bc: add rcx, rax
    rcx = t254;

    // 0x140ec58c6: mov r11, qword ptr [rbp - 0x58]
    r11 = v2794;

    // 0x140ec58ca: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4770;

    // 0x140ec58d1: sub r11, r8
    r11 = v8962;

    // 0x140ec58d8: mov r12, r11
    r12 = v8974;

    // 0x140ec58db: mov r11, qword ptr [rbp - 0x18]
    r11 = v6752;

    // 0x140ec58df: mov rdx, r11
    rdx = v8980;

    // 0x140ec58e2: mov r10, qword ptr [rbp - 0x10]
    r10 = v6580;

    // 0x140ec58e9: mov rcx, rdx
    rcx = v8986;

    // 0x140ec58ec: imul rcx, r9
    rcx = v8747;

    // 0x140ec58fa: mov rax, rcx
    rax = v8995;

    // 0x140ec58fd: imul rax, rsi
    rax = t255;

    // 0x140ec5901: add rax, qword ptr [rbp - 0x188]
    rax = t256;

    // 0x140ec5912: imul rcx, rdi
    rcx = t257;

    // 0x140ec5920: imul rdi, r9
    rdi = t258;

    // 0x140ec5924: imul r9, rsi
    r9 = t259;

    // 0x140ec5928: add rdi, rcx
    rdi = t260;

    // 0x140ec592b: add r9, rcx
    r9 = t261;

    // 0x140ec592e: mov r15, qword ptr [rbp - 0x20]
    r15 = v6907;

    // 0x140ec5932: imul rdi, r15
    rdi = v9031;

    // 0x140ec5936: add rax, rdi
    rax = t262;

    // 0x140ec5939: mov rsi, r9
    rsi = v9039;

    // 0x140ec593c: sub rsi, rdi
    rsi = t263;

    // 0x140ec593f: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8308;

    // 0x140ec5943: or rcx, r14
    rcx = t264;

    // 0x140ec5946: imul rsi, rcx
    rsi = t265;

    // 0x140ec594a: add rsi, rax
    rsi = t266;

    // 0x140ec595b: mov r13, qword ptr [rbp - 0x90]
    r13 = v5040;

    // 0x140ec5965: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v3768;

    // 0x140ec597c: mov rsi, qword ptr [rbp - 0x148]
    rsi = v7019;

    // 0x140ec598a: add r12, r8
    r12 = v8964;

    // 0x140ec5991: or rbx, r14
    rbx = t267;

    // 0x140ec5994: mov dil, byte ptr [rbp - 7]
    rdi = t268;

    // 0x140ec5998: mov r8, qword ptr [rbp - 0x60]
    r8 = v7861;

    // 0x140ec59b4: or rdi, rbx
    rdi = v9162;

    // 0x140ec59b7: imul rdi, rcx
    rdi = t269;

    // 0x140ec59c8: add rsi, rdi
    rsi = t270;

    // 0x140ec59dd: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v3781;

    // 0x140ec59e4: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4020;

    // 0x140ec59e8: sub rdi, rcx
    rdi = t271;

    // 0x140ec59eb: imul rdi, r10
    rdi = v9244;

    // 0x140ec59ef: sub rax, rcx
    rax = t272;

    // 0x140ec59f2: sub rax, rdi
    rax = t273;

    // 0x140ec59ff: add r9, rax
    r9 = t274;

    // 0x140ec5a02: imul r9, r11
    r9 = v9274;

    // 0x140ec5a06: add r9, rdi
    r9 = t275;

    // 0x140ec5a09: add rcx, r9
    rcx = t276;

    // 0x140ec5a0c: neg r9
    r9 = t277;

    // 0x140ec5a0f: imul r9, qword ptr [rbp - 0x78]
    r9 = t278;

    // 0x140ec5a14: add r9, rcx
    r9 = t279;

    // 0x140ec5a17: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3794;

    // 0x140ec5a1e: imul rdx, r11
    rdx = v9322;

    // 0x140ec5a22: mov rcx, rdx
    rcx = v9324;

    // 0x140ec5a2f: imul rdx, rax
    rdx = t280;

    // 0x140ec5a3d: mov r8, qword ptr [rbp - 0x100]
    r8 = v4102;

    // 0x140ec5a5f: mov r12, r13
    r12 = v9105;

    // 0x140ec5a76: imul r10, r11
    r10 = t281;

    // 0x140ec5a7a: add r10, rdx
    r10 = t282;

    // 0x140ec5a7d: add rax, r10
    rax = t283;

    // 0x140ec5a80: add rdi, r10
    rdi = t284;

    // 0x140ec5a83: imul rax, r15
    rax = v9389;

    // 0x140ec5a87: sub rdi, rax
    rdi = t285;

    // 0x140ec5a94: add r10, rdi
    r10 = t286;

    // 0x140ec5a97: imul rcx, r8
    rcx = t287;

    // 0x140ec5a9b: mov rdi, r11
    rdi = v9322;

    // 0x140ec5a9e: imul rdi, r8
    rdi = t288;

    // 0x140ec5aa2: sub rdx, rax
    rdx = t289;

    // 0x140ec5aa5: add rdx, rdi
    rdx = t290;

    // 0x140ec5aa8: mov r13, qword ptr [rbp - 0xe8]
    r13 = v7349;

    // 0x140ec5ab3: sub rdx, r10
    rdx = v9445;

    // 0x140ec5ab6: imul rdx, rbx
    rdx = t291;

    // 0x140ec5aba: add rcx, qword ptr [rbp - 0xf8]
    rcx = t292;

    // 0x140ec5ac1: add rcx, rax
    rcx = t293;

    // 0x140ec5ac4: add rcx, r10
    rcx = v9479;

    // 0x140ec5ac7: add rcx, rdx
    rcx = t294;

    // 0x140ec5aca: pshufd xmm2, xmm1, 0xee
    zmm2 = t295;

    // 0x140ec5acf: movq rbx, xmm1
    rbx = t296;

    // 0x140ec5ad4: mov r10, qword ptr [rbp - 0x1c0]
    r10 = v3820;

    // 0x140ec5adb: sub r10, rbx
    r10 = t297;

    // 0x140ec5ade: movq r11, xmm2
    r11 = t298;

    // 0x140ec5ae3: mov r15, qword ptr [rbp - 0x1c8]
    r15 = v3807;

    // 0x140ec5aea: sbb r15, r11
    r15 = t299;

    // 0x140ec5aed: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2849;

    // 0x140ec5af7: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3612;

    // 0x140ec5afe: mov r14, qword ptr [rbp - 0x98]
    r14 = v3670;

    // 0x140ec5b0e: mov dl, byte ptr [rbp - 4]
    rdx = t300;

    // 0x140ec5b11: and dl, byte ptr [rbp - 5]
    rdx = t300;

    // 0x140ec5b14: and dl, byte ptr [rbp - 6]
    rdx = t300;

    // 0x140ec5b1e: mov al, byte ptr [rbp - 1]
    rax = t301;

    // 0x140ec5b21: and al, byte ptr [rbp - 2]
    rax = t302;

    // 0x140ec5b24: and al, byte ptr [rbp - 3]
    rax = t303;

    // 0x140ec5b27: movzx eax, al
    rax = t304;

    // 0x140ec5b2a: or eax, dword ptr [rbp - 0x28]
    rax = t305;

    // 0x140ec5b2d: and eax, r14d
    rax = t306;

    // 0x140ec5b30: or eax, edx
    rax = t307;

    // 0x140ec5b34: mov rdi, qword ptr [rbp - 0x190]
    rdi = v5957;

    // 0x140ec5b3b: or rdi, qword ptr [rbp - 0x198]
    rdi = t308;

    // 0x140ec5b42: setne dl
    rdx = t309;

    // 0x140ec5b47: mov r14, qword ptr [rbp - 0x170]
    r14 = v6204;

    // 0x140ec5b4e: or r14, qword ptr [rbp - 0x180]
    r14 = t310;

    // 0x140ec5b55: mov r12, qword ptr [rbp - 0x1d0]
    r12 = v3198;

    // 0x140ec5b5c: mov r14, qword ptr [rbp - 0x40]
    r14 = v7689;

    // 0x140ec5b64: mov r14, qword ptr [rbp - 0x68]
    r14 = v7975;

    // 0x140ec5b6d: mov r14, qword ptr [rbp - 0xb8]
    r14 = v8070;

    // 0x140ec5b79: mov r14, qword ptr [rbp - 0x80]
    r14 = v8272;

    // 0x140ec5b82: mov r14, qword ptr [rbp - 0xc0]
    r14 = v8364;

    // 0x140ec5b91: mov r14, qword ptr [rbp - 0xc8]
    r14 = v8943;

    // 0x140ec5ba0: mov r14, qword ptr [rbp - 0x58]
    r14 = v9143;

    // 0x140ec5bac: mov r14, qword ptr [rbp - 0x38]
    r14 = v9084;

    // 0x140ec5bd0: setne dil
    rdi = t311;

    // 0x140ec5bd4: and edx, edi
    rdx = t312;

    // 0x140ec5bf2: or ecx, eax
    rcx = t313;

    // 0x140ec5bf4: mov eax, ecx
    rax = t313;

    // 0x140ec5bf6: or eax, edx
    rax = t314;

    // 0x140ec5bf8: mov rsi, r15
    rsi = v9522;

    // 0x140ec5bfb: imul rsi, rax
    rsi = t315;

    // 0x140ec5bff: mul r10
    rax = t316;
    rdx = t317;

    // 0x140ec5c02: add rdx, rsi
    rdx = t318;

    // 0x140ec5c05: add rax, rbx
    rax = t319;

    // 0x140ec5c08: adc rdx, r11
    rdx = t320;

    // 0x140ec5c25: mov rdi, qword ptr [rbp - 0x1d8]
    rdi = v3833;

    // 0x140ec5c2c: mov rdx, rdi
    rdx = v9924;

    // 0x140ec5c2f: imul rdx, rax
    rdx = t321;

    // 0x140ec5c33: add rdx, qword ptr [rbp - 0xb0]
    rdx = v9928;

    // 0x140ec5c44: imul rsi, rdi
    rsi = t322;

    // 0x140ec5c4b: imul rax, rdi
    rax = t323;

    // 0x140ec5c4f: mov rdi, rdx
    rdi = v9932;

    // 0x140ec5c52: mov r14, qword ptr [rbp - 0x10]
    r14 = v6580;

    // 0x140ec5c56: imul rdi, r14
    rdi = v9957;

    // 0x140ec5c5a: add rsi, rdi
    rsi = t324;

    // 0x140ec5c5d: sub rax, rdi
    rax = t325;

    // 0x140ec5c60: sub rdx, rdi
    rdx = t326;

    // 0x140ec5c63: mov rdi, qword ptr [rbp - 0x88]
    rdi = v7899;

    // 0x140ec5c6a: imul rdi, rax
    rdi = v9973;

    // 0x140ec5c6e: add rsi, rdi
    rsi = t327;

    // 0x140ec5c71: sub rdx, rdi
    rdx = t328;

    // 0x140ec5c74: sub rax, rdi
    rax = t329;

    // 0x140ec5c77: mov rbx, qword ptr [rbp - 0x30]
    rbx = v7402;

    // 0x140ec5c7b: imul rdx, rbx
    rdx = v10003;

    // 0x140ec5c7f: add rsi, rdx
    rsi = t330;

    // 0x140ec5c82: sub rax, rdx
    rax = t331;

    // 0x140ec5c85: mov r11, qword ptr [rbp - 0xe0]
    r11 = v7678;

    // 0x140ec5c8c: imul rax, r11
    rax = t332;

    // 0x140ec5c90: add rax, rsi
    rax = t333;

    // 0x140ec5c93: pshufd xmm1, xmm0, 0xee
    zmm1 = t334;

    // 0x140ec5c98: movq rsi, xmm0
    rsi = t335;

    // 0x140ec5c9d: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v3859;

    // 0x140ec5ca4: sub rdx, rsi
    rdx = t336;

    // 0x140ec5ca7: movq rdi, xmm1
    rdi = t337;

    // 0x140ec5cac: mov r8, qword ptr [rbp - 0x1e8]
    r8 = v3846;

    // 0x140ec5cb3: sbb r8, rdi
    r8 = t338;

    // 0x140ec5cbe: mov rax, rcx
    rax = v9848;

    // 0x140ec5cc1: mul rdx
    rax = t339;
    rdx = t340;

    // 0x140ec5cc4: imul r8, rcx
    r8 = t341;

    // 0x140ec5cc8: add r8, rdx
    r8 = t342;

    // 0x140ec5ccb: add rax, rsi
    rax = t343;

    // 0x140ec5cce: adc r8, rdi
    r8 = t344;

    // 0x140ec5ceb: add rax, qword ptr [rbp - 0x1a0]
    rax = t345;

    // 0x140ec5cf2: mov rsi, qword ptr [rbp - 0x178]
    rsi = v6235;

    // 0x140ec5cf9: imul rax, rsi
    rax = t346;

    // 0x140ec5cfd: mov rdx, qword ptr [rbp - 0x168]
    rdx = v6697;

    // 0x140ec5d04: sub rdx, rax
    rdx = t347;

    // 0x140ec5d11: add rcx, rdx
    rcx = t348;

    // 0x140ec5d14: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6752;

    // 0x140ec5d18: imul rcx, rdi
    rcx = v10178;

    // 0x140ec5d1c: add rcx, rax
    rcx = t349;

    // 0x140ec5d29: sub rax, rcx
    rax = t350;

    // 0x140ec5d2c: mov r8, qword ptr [rbp - 0x20]
    r8 = v6907;

    // 0x140ec5d30: imul rax, r8
    rax = v10202;

    // 0x140ec5d34: add rax, rcx
    rax = t351;

    // 0x140ec5d37: mov rdx, qword ptr [rbp - 0x160]
    rdx = v7178;

    // 0x140ec5d3e: sub rdx, rax
    rdx = t352;

    // 0x140ec5d4b: add rcx, rdx
    rcx = t353;

    // 0x140ec5d52: add rcx, rax
    rcx = v10216;

    // 0x140ec5d5f: sub rax, rcx
    rax = t354;

    // 0x140ec5d62: add rcx, qword ptr [rbp - 0x120]
    rcx = t355;

    // 0x140ec5d73: add rdx, rcx
    rdx = t356;

    // 0x140ec5d76: imul rax, r11
    rax = t357;

    // 0x140ec5d7a: add rdx, rax
    rdx = t358;

    // 0x140ec5d8f: imul rax, rsi
    rax = t359;

    // 0x140ec5d9d: imul rdx, rsi
    rdx = t360;

    // 0x140ec5dab: add rcx, rdx
    rcx = t361;

    // 0x140ec5dae: imul rcx, r14
    rcx = v10321;

    // 0x140ec5db2: sub rdx, rcx
    rdx = t362;

    // 0x140ec5dbf: add rsi, rdx
    rsi = t363;

    // 0x140ec5dc2: imul rsi, rdi
    rsi = v10343;

    // 0x140ec5dc6: sub rdx, rsi
    rdx = t364;

    // 0x140ec5dd3: add rdi, rdx
    rdi = t365;

    // 0x140ec5dd6: imul rdi, r8
    rdi = v10365;

    // 0x140ec5dda: sub rdx, rdi
    rdx = t366;

    // 0x140ec5de7: add r8, rdx
    r8 = t367;

    // 0x140ec5dee: sub rdx, r8
    rdx = v10377;

    // 0x140ec5dfb: add r9, rdx
    r9 = t368;

    // 0x140ec5dfe: imul r9, rbx
    r9 = v10409;

    // 0x140ec5e02: sub rdx, r9
    rdx = t369;

    // 0x140ec5e0f: add r10, rdx
    r10 = t370;

    // 0x140ec5e12: imul r10, r11
    r10 = t371;

    // 0x140ec5e16: add rax, qword ptr [rbp - 0x110]
    rax = t372;

    // 0x140ec5e1d: add rax, rcx
    rax = t373;

    // 0x140ec5e20: add rax, rsi
    rax = t374;

    // 0x140ec5e23: add rax, rdi
    rax = t375;

    // 0x140ec5e26: add rax, r8
    rax = v10467;

    // 0x140ec5e29: add rax, r9
    rax = t376;

    // 0x140ec5e2c: add rax, r10
    rax = t377;

    // 0x140ec5e2f: add rax, qword ptr [rbp - 0x40]
    rax = t378;

    // 0x140ec5e3d: add rcx, rax
    rcx = t379;

    // 0x140ec5e47: pop rbp
    rbp = v2057;

    // 0x140395b04: mov rsp, r12
    rsp = v9671;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9686;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9699;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9712;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9725;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9738;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9751;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9764;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9226;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9314;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9495;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t380;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10047;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = t381;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10549;

    // 0x14014ff7b: mov rax, rcx
    rax = v10543;

    // 0x14014ff88: mov r10, rsi
    r10 = v10679;

    // 0x14014ff8b: imul r10, r8
    r10 = t382;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10687;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t383;

    // 0x14014ff96: mov rcx, r10
    rcx = v10687;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t384;

    // 0x14014ff9d: shr rbx, cl
    rbx = t385;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10600;

    // 0x14014ffa3: xor rbx, r10
    rbx = t386;

    // 0x14014ffa6: imul rbx, r8
    rbx = t387;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t388;

    // 0x14014ffad: shl rax, 0x30
    rax = t389;

    // 0x14014ffb1: or rax, r9
    rax = t390;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t391;

    // 0x14014ffc9: neg rcx
    rcx = t392;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t393;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t394;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t395;

    // 0x14014fff8: imul rdx, rbx
    rdx = t396;

    // 0x140150003: sub r9, rdx
    r9 = t397;

    // 0x140150006: mov rdx, rax
    rdx = v10743;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t398;
    *(uint8_t*)0x7fff001fee4e = t399;
    *(uint8_t*)0x7fff001fee4d = t400;
    *(uint8_t*)0x7fff001fee4c = t401;
    *(uint8_t*)0x7fff001fee4b = t402;
    *(uint8_t*)0x7fff001fee4a = t403;
    *(uint8_t*)0x7fff001fee49 = t404;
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
    *(uint8_t*)0x7fff001fee77 = t405;
    *(uint8_t*)0x7fff001fee76 = t406;
    *(uint8_t*)0x7fff001fee75 = t407;
    *(uint8_t*)0x7fff001fee74 = t408;
    *(uint8_t*)0x7fff001fee73 = t409;
    *(uint8_t*)0x7fff001fee72 = t410;
    *(uint8_t*)0x7fff001fee71 = t411;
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
    *(uint8_t*)0x7fff001fee97 = t412;
    *(uint8_t*)0x7fff001fee96 = t413;
    *(uint8_t*)0x7fff001fee95 = t414;
    *(uint8_t*)0x7fff001fee94 = t415;
    *(uint8_t*)0x7fff001fee93 = t416;
    *(uint8_t*)0x7fff001fee92 = t417;
    *(uint8_t*)0x7fff001fee91 = t418;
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
    *(uint8_t*)0x7fff001feecf = t419;
    *(uint8_t*)0x7fff001feece = t420;
    *(uint8_t*)0x7fff001feecd = t421;
    *(uint8_t*)0x7fff001feecc = t422;
    *(uint8_t*)0x7fff001feecb = t423;
    *(uint8_t*)0x7fff001feeca = t424;
    *(uint8_t*)0x7fff001feec9 = t425;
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
    *(uint8_t*)0x7fff001fee27 = t426;
    *(uint8_t*)0x7fff001fee26 = t427;
    *(uint8_t*)0x7fff001fee25 = t428;
    *(uint8_t*)0x7fff001fee24 = t429;
    *(uint8_t*)0x7fff001fee23 = t430;
    *(uint8_t*)0x7fff001fee22 = t431;
    *(uint8_t*)0x7fff001fee21 = t432;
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
    *(uint8_t*)0x7fff001fef2f = t433;
    *(uint8_t*)0x7fff001fef2e = t434;
    *(uint8_t*)0x7fff001fef2d = t435;
    *(uint8_t*)0x7fff001fef2c = t436;
    *(uint8_t*)0x7fff001fef2b = t437;
    *(uint8_t*)0x7fff001fef2a = t438;
    *(uint8_t*)0x7fff001fef29 = t439;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t440;
    *(uint8_t*)0x7fff001fef3e = t441;
    *(uint8_t*)0x7fff001fef3d = t442;
    *(uint8_t*)0x7fff001fef3c = t443;
    *(uint8_t*)0x7fff001fef3b = t444;
    *(uint8_t*)0x7fff001fef3a = t445;
    *(uint8_t*)0x7fff001fef39 = t446;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t447;
    *(uint8_t*)0x7fff001fef46 = t448;
    *(uint8_t*)0x7fff001fef45 = t449;
    *(uint8_t*)0x7fff001fef44 = t450;
    *(uint8_t*)0x7fff001fef43 = t451;
    *(uint8_t*)0x7fff001fef42 = t452;
    *(uint8_t*)0x7fff001fef41 = t453;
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
    *(uint8_t*)0x7fff001fef67 = t454;
    *(uint8_t*)0x7fff001fef66 = t455;
    *(uint8_t*)0x7fff001fef65 = t456;
    *(uint8_t*)0x7fff001fef64 = t457;
    *(uint8_t*)0x7fff001fef63 = t458;
    *(uint8_t*)0x7fff001fef62 = t459;
    *(uint8_t*)0x7fff001fef61 = t460;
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
    *(uint8_t*)0x7fff001fef97 = t461;
    *(uint8_t*)0x7fff001fef96 = t462;
    *(uint8_t*)0x7fff001fef95 = t463;
    *(uint8_t*)0x7fff001fef94 = t464;
    *(uint8_t*)0x7fff001fef93 = t465;
    *(uint8_t*)0x7fff001fef92 = t466;
    *(uint8_t*)0x7fff001fef91 = t467;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t468;
    *(uint8_t*)0x7fff001fef9e = t469;
    *(uint8_t*)0x7fff001fef9d = t470;
    *(uint8_t*)0x7fff001fef9c = t471;
    *(uint8_t*)0x7fff001fef9b = t472;
    *(uint8_t*)0x7fff001fef9a = t473;
    *(uint8_t*)0x7fff001fef99 = t474;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t475;
    *(uint8_t*)0x7fff001fefb6 = t476;
    *(uint8_t*)0x7fff001fefb5 = t477;
    *(uint8_t*)0x7fff001fefb4 = t478;
    *(uint8_t*)0x7fff001fefb3 = t479;
    *(uint8_t*)0x7fff001fefb2 = t480;
    *(uint8_t*)0x7fff001fefb1 = t481;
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

    // 0x14047e8b7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401cdd5f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401cdd70: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140ec4499: push rbp
    *(uint8_t*)0x7fff001fee37 = t454;
    *(uint8_t*)0x7fff001fee36 = t455;
    *(uint8_t*)0x7fff001fee35 = t456;
    *(uint8_t*)0x7fff001fee34 = t457;
    *(uint8_t*)0x7fff001fee33 = t458;
    *(uint8_t*)0x7fff001fee32 = t459;
    *(uint8_t*)0x7fff001fee31 = t460;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140ec44b4: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v2794;

    // 0x140ec44d7: cmp r14, rax
    *(bytes<0>*)<sym> = 0xc7166cb64b921e97;

    // 0x140ec44ed: cmp r14, rax
    *(bytes<0>*)<sym> = 0xc7166cb64b921e98;

    // 0x140ec44f3: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2849;

    // 0x140ec4504: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2864;

    // 0x140ec4554: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v2961;

    // 0x140ec459b: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xb;
    *(uint8_t*)0x7fff001fed1e = 0xeb;
    *(uint8_t*)0x7fff001fed1d = 0x9c;
    *(uint8_t*)0x7fff001fed1c = 0x31;
    *(uint8_t*)0x7fff001fed1b = 0xba;
    *(uint8_t*)0x7fff001fed1a = 0x61;
    *(uint8_t*)0x7fff001fed19 = 0x96;
    *(uint64_t*)0x7fff001fed18 = v3051;

    // 0x140ec45bf: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3082;

    // 0x140ec464e: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v3176;

    // 0x140ec4674: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3168;

    // 0x140ec4696: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3336;

    // 0x140ec46a1: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3353;

    // 0x140ec46b9: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t482;
    *(uint8_t*)0x7fff001fed76 = t483;
    *(uint8_t*)0x7fff001fed75 = t484;
    *(uint8_t*)0x7fff001fed74 = t485;
    *(uint8_t*)0x7fff001fed73 = t486;
    *(uint8_t*)0x7fff001fed72 = t487;
    *(uint8_t*)0x7fff001fed71 = t488;
    *(uint64_t*)0x7fff001fed70 = v3381;

    // 0x140ec46c0: imul r8d, eax, 0xffffc013
    *(bytes<0>*)<sym> = t489;

    // 0x140ec46cc: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v3406;

    // 0x140ec46d3: mov dword ptr [rbp - 0xd4], eax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint32_t*)0x7fff001fed5c = 0x1;

    // 0x140ec4717: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3500;

    // 0x140ec4724: mov dword ptr [rbp - 0xd0], ecx
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint8_t*)0x7fff001fed60 = 0x1;
    *(uint32_t*)0x7fff001fed60 = 0x1;

    // 0x140ec473d: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3547;

    // 0x140ec475a: cmp r9, rbx
    *(bytes<0>*)<sym> = 0x4311f06df1585ebb;

    // 0x140ec475d: setb byte ptr [rbp - 7]
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x140ec476d: cmp r9, rbx
    *(bytes<0>*)<sym> = 0x4311f06df1585ebc;

    // 0x140ec4773: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3612;

    // 0x140ec479f: cmp r9, r15
    *(bytes<0>*)<sym> = 0x179a29a1c34297a6;

    // 0x140ec47ab: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x7f;
    *(uint8_t*)0x7fff001fec64 = 0xff;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x1f;
    *(uint8_t*)0x7fff001fec61 = 0xee;
    *(uint64_t*)0x7fff001fec60 = v3198;

    // 0x140ec47b5: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x4f;
    *(uint8_t*)0x7fff001fed16 = 0x8c;
    *(uint8_t*)0x7fff001fed15 = 0x3c;
    *(uint8_t*)0x7fff001fed14 = 0x1e;
    *(uint8_t*)0x7fff001fed13 = 0xc3;
    *(uint8_t*)0x7fff001fed12 = 0xb6;
    *(uint8_t*)0x7fff001fed11 = 0xa6;
    *(uint64_t*)0x7fff001fed10 = v3685;

    // 0x140ec47c0: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t490;
    *(uint8_t*)0x7fff001fedce = t491;
    *(uint8_t*)0x7fff001fedcd = t492;
    *(uint8_t*)0x7fff001fedcc = t493;
    *(uint8_t*)0x7fff001fedcb = t494;
    *(uint8_t*)0x7fff001fedca = t495;
    *(uint8_t*)0x7fff001fedc9 = t496;
    *(uint64_t*)0x7fff001fedc8 = v3698;

    // 0x140ec47c8: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t497;
    *(uint8_t*)0x7fff001fed7e = t498;
    *(uint8_t*)0x7fff001fed7d = t499;
    *(uint8_t*)0x7fff001fed7c = t500;
    *(uint8_t*)0x7fff001fed7b = t501;
    *(uint8_t*)0x7fff001fed7a = t502;
    *(uint8_t*)0x7fff001fed79 = t503;
    *(uint64_t*)0x7fff001fed78 = v3711;

    // 0x140ec47cf: mov edi, dword ptr [rax + 0x50]
    *(bytes<0>*)<sym> = t504;

    // 0x140ec47e0: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t505;
    *(uint8_t*)0x7fff001fed6e = t506;
    *(uint8_t*)0x7fff001fed6d = t507;
    *(uint8_t*)0x7fff001fed6c = t508;
    *(uint8_t*)0x7fff001fed6b = t509;
    *(uint8_t*)0x7fff001fed6a = t510;
    *(uint8_t*)0x7fff001fed69 = t511;
    *(uint64_t*)0x7fff001fed68 = v3729;

    // 0x140ec47ee: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t512;
    *(uint8_t*)0x7fff001fed2e = t513;
    *(uint8_t*)0x7fff001fed2d = t514;
    *(uint8_t*)0x7fff001fed2c = t515;
    *(uint8_t*)0x7fff001fed2b = t516;
    *(uint8_t*)0x7fff001fed2a = t517;
    *(uint8_t*)0x7fff001fed29 = t518;
    *(uint64_t*)0x7fff001fed28 = v3742;

    // 0x140ec47fc: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t519;
    *(uint8_t*)0x7fff001fedfe = t520;
    *(uint8_t*)0x7fff001fedfd = t521;
    *(uint8_t*)0x7fff001fedfc = t522;
    *(uint8_t*)0x7fff001fedfb = t523;
    *(uint8_t*)0x7fff001fedfa = t524;
    *(uint8_t*)0x7fff001fedf9 = t525;
    *(uint64_t*)0x7fff001fedf8 = v3755;

    // 0x140ec4807: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3768;

    // 0x140ec4815: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = t526;
    *(uint8_t*)0x7fff001fec7e = t527;
    *(uint8_t*)0x7fff001fec7d = t528;
    *(uint8_t*)0x7fff001fec7c = t529;
    *(uint8_t*)0x7fff001fec7b = t530;
    *(uint8_t*)0x7fff001fec7a = t531;
    *(uint8_t*)0x7fff001fec79 = t532;
    *(uint64_t*)0x7fff001fec78 = v3781;

    // 0x140ec4823: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t533;
    *(uint8_t*)0x7fff001fed96 = t534;
    *(uint8_t*)0x7fff001fed95 = t535;
    *(uint8_t*)0x7fff001fed94 = t536;
    *(uint8_t*)0x7fff001fed93 = t537;
    *(uint8_t*)0x7fff001fed92 = t538;
    *(uint8_t*)0x7fff001fed91 = t539;
    *(uint64_t*)0x7fff001fed90 = v3794;

    // 0x140ec4831: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3807;

    // 0x140ec483f: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3820;

    // 0x140ec484d: mov qword ptr [rbp - 0x1d8], rsi
    *(uint8_t*)0x7fff001fec5f = t540;
    *(uint8_t*)0x7fff001fec5e = t541;
    *(uint8_t*)0x7fff001fec5d = t542;
    *(uint8_t*)0x7fff001fec5c = t543;
    *(uint8_t*)0x7fff001fec5b = t544;
    *(uint8_t*)0x7fff001fec5a = t545;
    *(uint8_t*)0x7fff001fec59 = t546;
    *(uint64_t*)0x7fff001fec58 = v3833;

    // 0x140ec485b: mov qword ptr [rbp - 0x1e8], r15
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v3846;

    // 0x140ec4869: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3859;

    // 0x140ec487e: mov word ptr [r15 + rax], r8w
    *(uint8_t*)0x7fff001fec31 = t547;
    *(uint16_t*)0x7fff001fec30 = t548;

    // 0x140ec48a7: shr edi, 0x1f
    *(bytes<0>*)<sym> = t549;

    // 0x140ec48aa: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t550;
    *(uint8_t*)0x7fff001fee0e = t551;
    *(uint8_t*)0x7fff001fee0d = t552;
    *(uint8_t*)0x7fff001fee0c = t553;
    *(uint8_t*)0x7fff001fee0b = t554;
    *(uint8_t*)0x7fff001fee0a = t555;
    *(uint8_t*)0x7fff001fee09 = t556;
    *(uint64_t*)0x7fff001fee08 = v3919;

    // 0x140ec48d4: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3670;

    // 0x140ec48f0: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4020;

    // 0x140ec4901: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3d;
    *(uint64_t*)0x7fff001fed20 = v3727;

    // 0x140ec49df: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4297;

    // 0x140ec4a1d: mov qword ptr [r8 + rdx], rsi
    *(uint64_t*)0x7fff001fec30 = v4297;

    // 0x140ec4a5c: mov qword ptr [r8 + rdx], rax
    *(uint64_t*)0x7fff001fec30 = v4427;

    // 0x140ec4a8a: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v4102;

    // 0x140ec4aa9: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t557;
    *(uint8_t*)0x7fff001fed3e = t558;
    *(uint8_t*)0x7fff001fed3d = t559;
    *(uint8_t*)0x7fff001fed3c = t560;
    *(uint8_t*)0x7fff001fed3b = t561;
    *(uint8_t*)0x7fff001fed3a = t562;
    *(uint8_t*)0x7fff001fed39 = t563;
    *(uint64_t*)0x7fff001fed38 = v4511;

    // 0x140ec4aba: mov qword ptr [r8 + rdx], rax
    *(uint8_t*)0x7fff001fec37 = t557;
    *(uint8_t*)0x7fff001fec36 = t558;
    *(uint8_t*)0x7fff001fec35 = t559;
    *(uint8_t*)0x7fff001fec34 = t560;
    *(uint8_t*)0x7fff001fec33 = t561;
    *(uint8_t*)0x7fff001fec32 = t562;
    *(uint8_t*)0x7fff001fec31 = t563;
    *(uint64_t*)0x7fff001fec30 = v4511;

    // 0x140ec4b8e: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4770;

    // 0x140ec4cbc: mov qword ptr [r8 + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5084;

    // 0x140ec4cf4: movdqu xmm1, xmmword ptr [rdx + rcx]
    *(bytes<0>*)<sym> = t564;

    // 0x140ec4d2d: movdqu xmm0, xmmword ptr [rdx + rcx]
    *(bytes<0>*)<sym> = t564;

    // 0x140ec4d66: movdqu xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fec37 = v4529;
    *(uint8_t*)0x7fff001fec36 = v4530;
    *(uint8_t*)0x7fff001fec35 = v4531;
    *(uint8_t*)0x7fff001fec34 = v4532;
    *(uint8_t*)0x7fff001fec33 = v4533;
    *(uint8_t*)0x7fff001fec32 = v4534;
    *(uint8_t*)0x7fff001fec31 = v4535;
    *(uint128_t*)0x7fff001fec30 = v5210;

    // 0x140ec4d9f: movdqu xmmword ptr [rdx + rcx], xmm1
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint8_t*)0x7fff001fec38 = 0x0;
    *(uint8_t*)0x7fff001fec37 = v4529;
    *(uint8_t*)0x7fff001fec36 = v4530;
    *(uint8_t*)0x7fff001fec35 = v4531;
    *(uint8_t*)0x7fff001fec34 = v4532;
    *(uint8_t*)0x7fff001fec33 = v4533;
    *(uint8_t*)0x7fff001fec32 = v4534;
    *(uint8_t*)0x7fff001fec31 = v4535;
    *(uint128_t*)0x7fff001fec30 = v5156;

    // 0x140ec4de0: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t565;
    *(uint8_t*)0x7fff001fecae = t566;
    *(uint8_t*)0x7fff001fecad = t567;
    *(uint8_t*)0x7fff001fecac = t568;
    *(uint8_t*)0x7fff001fecab = t569;
    *(uint8_t*)0x7fff001fecaa = t570;
    *(uint8_t*)0x7fff001feca9 = t571;
    *(uint64_t*)0x7fff001feca8 = v5411;

    // 0x140ec4df1: mov word ptr [rdx + rcx], ax
    *(uint8_t*)0x7fff001fec31 = t571;
    *(uint16_t*)0x7fff001fec30 = t572;

    // 0x140ec4e29: movzx r9d, word ptr [rdx + rcx]
    *(bytes<0>*)<sym> = t572;
    *(bytes<0>*)<sym> = t573;

    // 0x140ec4e7a: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = 0x80;
    *(uint8_t*)0x7fff001fecde = 0x64;
    *(uint8_t*)0x7fff001fecdd = 0x3a;
    *(uint8_t*)0x7fff001fecdc = 0xde;
    *(uint8_t*)0x7fff001fecdb = 0xa7;
    *(uint8_t*)0x7fff001fecda = 0xef;
    *(uint8_t*)0x7fff001fecd9 = 0x97;
    *(uint64_t*)0x7fff001fecd8 = v5567;

    // 0x140ec4f62: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t574;
    *(uint8_t*)0x7fff001fec96 = t575;
    *(uint8_t*)0x7fff001fec95 = t576;
    *(uint8_t*)0x7fff001fec94 = t577;
    *(uint8_t*)0x7fff001fec93 = t578;
    *(uint8_t*)0x7fff001fec92 = t579;
    *(uint8_t*)0x7fff001fec91 = t580;
    *(uint64_t*)0x7fff001fec90 = v5835;

    // 0x140ec4f7b: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = t581;
    *(uint8_t*)0x7fff001fec9e = t582;
    *(uint8_t*)0x7fff001fec9d = t583;
    *(uint8_t*)0x7fff001fec9c = t584;
    *(uint8_t*)0x7fff001fec9b = t585;
    *(uint8_t*)0x7fff001fec9a = t586;
    *(uint8_t*)0x7fff001fec99 = t587;
    *(uint64_t*)0x7fff001fec98 = v5870;

    // 0x140ec4fc3: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t588;
    *(uint8_t*)0x7fff001feca6 = t589;
    *(uint8_t*)0x7fff001feca5 = t590;
    *(uint8_t*)0x7fff001feca4 = t591;
    *(uint8_t*)0x7fff001feca3 = t592;
    *(uint8_t*)0x7fff001feca2 = t593;
    *(uint8_t*)0x7fff001feca1 = t594;
    *(uint64_t*)0x7fff001feca0 = v5957;

    // 0x140ec4fcd: and ebx, edx
    *(bytes<0>*)<sym> = t595;

    // 0x140ec504c: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t596;
    *(uint8_t*)0x7fff001fecb6 = t597;
    *(uint8_t*)0x7fff001fecb5 = t598;
    *(uint8_t*)0x7fff001fecb4 = t599;
    *(uint8_t*)0x7fff001fecb3 = t600;
    *(uint8_t*)0x7fff001fecb2 = t601;
    *(uint8_t*)0x7fff001fecb1 = t602;
    *(uint64_t*)0x7fff001fecb0 = v6126;

    // 0x140ec508f: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t603;
    *(uint8_t*)0x7fff001fecc6 = t604;
    *(uint8_t*)0x7fff001fecc5 = t605;
    *(uint8_t*)0x7fff001fecc4 = t606;
    *(uint8_t*)0x7fff001fecc3 = t607;
    *(uint8_t*)0x7fff001fecc2 = t608;
    *(uint8_t*)0x7fff001fecc1 = t609;
    *(uint64_t*)0x7fff001fecc0 = v6204;

    // 0x140ec509e: and eax, edx
    *(bytes<0>*)<sym> = t610;

    // 0x140ec50a0: or eax, ebx
    *(bytes<0>*)<sym> = t611;

    // 0x140ec50a5: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t612;
    *(uint8_t*)0x7fff001fecbe = t613;
    *(uint8_t*)0x7fff001fecbd = t614;
    *(uint8_t*)0x7fff001fecbc = t615;
    *(uint8_t*)0x7fff001fecbb = t616;
    *(uint8_t*)0x7fff001fecba = t617;
    *(uint8_t*)0x7fff001fecb9 = t618;
    *(uint64_t*)0x7fff001fecb8 = v6235;

    // 0x140ec5140: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0xcf;
    *(uint8_t*)0x7fff001fecfe = 0x44;
    *(uint8_t*)0x7fff001fecfd = 0x1e;
    *(uint8_t*)0x7fff001fecfc = 0xbe;
    *(uint8_t*)0x7fff001fecfb = 0x48;
    *(uint8_t*)0x7fff001fecfa = 0x50;
    *(uint8_t*)0x7fff001fecf9 = 0x9;
    *(uint64_t*)0x7fff001fecf8 = v6408;

    // 0x140ec5161: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x18;
    *(uint8_t*)0x7fff001fed06 = 0x5c;
    *(uint8_t*)0x7fff001fed05 = 0xcb;
    *(uint8_t*)0x7fff001fed04 = 0xe8;
    *(uint8_t*)0x7fff001fed03 = 0xa0;
    *(uint8_t*)0x7fff001fed02 = 0x88;
    *(uint8_t*)0x7fff001fed01 = 0x56;
    *(uint64_t*)0x7fff001fed00 = v6448;

    // 0x140ec51a7: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0xdc;
    *(uint8_t*)0x7fff001fed0e = 0x6b;
    *(uint8_t*)0x7fff001fed0d = 0x1b;
    *(uint8_t*)0x7fff001fed0c = 0xab;
    *(uint8_t*)0x7fff001fed0b = 0xb2;
    *(uint8_t*)0x7fff001fed0a = 0x81;
    *(uint8_t*)0x7fff001fed09 = 0x96;
    *(uint64_t*)0x7fff001fed08 = v6528;

    // 0x140ec51c1: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0xe7;
    *(uint8_t*)0x7fff001feda6 = 0x36;
    *(uint8_t*)0x7fff001feda5 = 0xf2;
    *(uint8_t*)0x7fff001feda4 = 0xbd;
    *(uint8_t*)0x7fff001feda3 = 0xb7;
    *(uint8_t*)0x7fff001feda2 = 0x5;
    *(uint8_t*)0x7fff001feda1 = 0xdc;
    *(uint64_t*)0x7fff001feda0 = v5040;

    // 0x140ec51cb: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6580;

    // 0x140ec51f1: mov dword ptr [rbp - 0xcc], eax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x140ec5228: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x1e;
    *(uint8_t*)0x7fff001fecce = 0xbe;
    *(uint8_t*)0x7fff001feccd = 0x61;
    *(uint8_t*)0x7fff001feccc = 0x47;
    *(uint8_t*)0x7fff001feccb = 0x4;
    *(uint8_t*)0x7fff001fecca = 0xb3;
    *(uint8_t*)0x7fff001fecc9 = 0x19;
    *(uint64_t*)0x7fff001fecc8 = v6697;

    // 0x140ec524f: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6752;

    // 0x140ec52d0: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6907;

    // 0x140ec52e8: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x3d;
    *(uint8_t*)0x7fff001fece6 = 0x8f;
    *(uint8_t*)0x7fff001fece5 = 0xd;
    *(uint8_t*)0x7fff001fece4 = 0xb;
    *(uint8_t*)0x7fff001fece3 = 0x7b;
    *(uint8_t*)0x7fff001fece2 = 0x72;
    *(uint8_t*)0x7fff001fece1 = 0xc7;
    *(uint64_t*)0x7fff001fece0 = v6933;

    // 0x140ec52f3: mov byte ptr [rbp - 5], r11b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x140ec5336: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x88;
    *(uint8_t*)0x7fff001fecee = 0x47;
    *(uint8_t*)0x7fff001feced = 0x85;
    *(uint8_t*)0x7fff001fecec = 0x34;
    *(uint8_t*)0x7fff001feceb = 0xdc;
    *(uint8_t*)0x7fff001fecea = 0x1a;
    *(uint8_t*)0x7fff001fece9 = 0x9b;
    *(uint64_t*)0x7fff001fece8 = v7019;

    // 0x140ec5341: mov byte ptr [rbp - 6], r12b
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x140ec5381: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0xe7;
    *(uint8_t*)0x7fff001fecf6 = 0x84;
    *(uint8_t*)0x7fff001fecf5 = 0xf8;
    *(uint8_t*)0x7fff001fecf4 = 0xca;
    *(uint8_t*)0x7fff001fecf3 = 0x98;
    *(uint8_t*)0x7fff001fecf2 = 0x20;
    *(uint8_t*)0x7fff001fecf1 = 0x54;
    *(uint64_t*)0x7fff001fecf0 = v7103;

    // 0x140ec538b: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x140ec53bd: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = 0xc8;
    *(uint8_t*)0x7fff001fecd6 = 0x49;
    *(uint8_t*)0x7fff001fecd5 = 0xa7;
    *(uint8_t*)0x7fff001fecd4 = 0x66;
    *(uint8_t*)0x7fff001fecd3 = 0x35;
    *(uint8_t*)0x7fff001fecd2 = 0xd0;
    *(uint8_t*)0x7fff001fecd1 = 0xa4;
    *(uint64_t*)0x7fff001fecd0 = v7178;

    // 0x140ec543c: mov ecx, r12d
    *(bytes<0>*)<sym> = t619;

    // 0x140ec544a: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7349;

    // 0x140ec547d: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7402;

    // 0x140ec5492: cmp r9, rcx
    *(bytes<0>*)<sym> = t620;

    // 0x140ec5498: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = t621;
    *(uint8_t*)0x7fff001fee2d = t621;

    // 0x140ec54d4: cmp r15, rcx
    *(bytes<0>*)<sym> = t622;

    // 0x140ec54db: mov byte ptr [rbp - 2], r11b
    *(uint8_t*)0x7fff001fee2e = t623;
    *(uint8_t*)0x7fff001fee2e = t623;

    // 0x140ec550b: mov ecx, r11d
    *(bytes<0>*)<sym> = t624;

    // 0x140ec551a: cmp r15, rdx
    *(bytes<0>*)<sym> = t625;

    // 0x140ec5520: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t626;
    *(uint8_t*)0x7fff001fee2f = t626;

    // 0x140ec5552: movzx r11d, cl
    *(bytes<0>*)<sym> = t627;
    *(bytes<0>*)<sym> = t628;

    // 0x140ec5556: or r11d, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t629;

    // 0x140ec555a: and r11d, r12d
    *(bytes<0>*)<sym> = t630;

    // 0x140ec5564: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t631;
    *(uint8_t*)0x7fff001fedf6 = t632;
    *(uint8_t*)0x7fff001fedf5 = t633;
    *(uint8_t*)0x7fff001fedf4 = t634;
    *(uint8_t*)0x7fff001fedf3 = t635;
    *(uint8_t*)0x7fff001fedf2 = t636;
    *(uint8_t*)0x7fff001fedf1 = t637;
    *(uint64_t*)0x7fff001fedf0 = v7689;

    // 0x140ec55f6: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7861;

    // 0x140ec560d: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7899;

    // 0x140ec563c: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t638;
    *(uint8_t*)0x7fff001fedce = t639;
    *(uint8_t*)0x7fff001fedcd = t640;
    *(uint8_t*)0x7fff001fedcc = t641;
    *(uint8_t*)0x7fff001fedcb = t642;
    *(uint8_t*)0x7fff001fedca = t643;
    *(uint8_t*)0x7fff001fedc9 = t644;
    *(uint64_t*)0x7fff001fedc8 = v7975;

    // 0x140ec5679: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t645;
    *(uint8_t*)0x7fff001fed7e = t646;
    *(uint8_t*)0x7fff001fed7d = t647;
    *(uint8_t*)0x7fff001fed7c = t648;
    *(uint8_t*)0x7fff001fed7b = t649;
    *(uint8_t*)0x7fff001fed7a = t650;
    *(uint8_t*)0x7fff001fed79 = t651;
    *(uint64_t*)0x7fff001fed78 = v8070;

    // 0x140ec5720: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t652;
    *(uint8_t*)0x7fff001fed56 = t653;
    *(uint8_t*)0x7fff001fed55 = t654;
    *(uint8_t*)0x7fff001fed54 = t655;
    *(uint8_t*)0x7fff001fed53 = t656;
    *(uint8_t*)0x7fff001fed52 = t657;
    *(uint8_t*)0x7fff001fed51 = t658;
    *(uint64_t*)0x7fff001fed50 = v7678;

    // 0x140ec572e: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t659;
    *(uint8_t*)0x7fff001fedb6 = t660;
    *(uint8_t*)0x7fff001fedb5 = t661;
    *(uint8_t*)0x7fff001fedb4 = t662;
    *(uint8_t*)0x7fff001fedb3 = t663;
    *(uint8_t*)0x7fff001fedb2 = t664;
    *(uint8_t*)0x7fff001fedb1 = t665;
    *(uint64_t*)0x7fff001fedb0 = v8272;

    // 0x140ec5742: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t666;
    *(uint8_t*)0x7fff001fedc6 = t667;
    *(uint8_t*)0x7fff001fedc5 = t668;
    *(uint8_t*)0x7fff001fedc4 = t669;
    *(uint8_t*)0x7fff001fedc3 = t656;
    *(uint8_t*)0x7fff001fedc2 = t657;
    *(uint8_t*)0x7fff001fedc1 = t658;
    *(uint64_t*)0x7fff001fedc0 = v8308;

    // 0x140ec5749: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t670;
    *(uint8_t*)0x7fff001fedbe = t671;
    *(uint8_t*)0x7fff001fedbd = t672;
    *(uint8_t*)0x7fff001fedbc = t673;
    *(uint8_t*)0x7fff001fedbb = t674;
    *(uint8_t*)0x7fff001fedba = t675;
    *(uint8_t*)0x7fff001fedb9 = t676;
    *(uint64_t*)0x7fff001fedb8 = v8326;

    // 0x140ec575e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t677;
    *(uint8_t*)0x7fff001fed76 = t678;
    *(uint8_t*)0x7fff001fed75 = t679;
    *(uint8_t*)0x7fff001fed74 = t680;
    *(uint8_t*)0x7fff001fed73 = t681;
    *(uint8_t*)0x7fff001fed72 = t682;
    *(uint8_t*)0x7fff001fed71 = t683;
    *(uint64_t*)0x7fff001fed70 = v8364;

    // 0x140ec5776: or eax, r10d
    *(bytes<0>*)<sym> = t684;

    // 0x140ec5779: lea edi, [r12 + r10]
    *(bytes<0>*)<sym> = t684;

    // 0x140ec5787: mov ecx, r10d
    *(bytes<0>*)<sym> = t684;

    // 0x140ec578a: and ecx, r8d
    *(bytes<0>*)<sym> = t685;

    // 0x140ec578d: and esi, r8d
    *(bytes<0>*)<sym> = t686;

    // 0x140ec57a1: mov r9d, eax
    *(bytes<0>*)<sym> = t687;

    // 0x140ec57a4: and r9d, r8d
    *(bytes<0>*)<sym> = t688;

    // 0x140ec57a7: lea ebx, [r11 + rax]
    *(bytes<0>*)<sym> = t687;

    // 0x140ec57ab: or eax, r11d
    *(bytes<0>*)<sym> = t687;

    // 0x140ec57b0: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ec57b7: cmp edi, esi
    *(bytes<0>*)<sym> = t689;

    // 0x140ec57c0: and esi, r8d
    *(bytes<0>*)<sym> = t690;

    // 0x140ec57c5: sub ebx, ecx
    *(bytes<0>*)<sym> = t691;

    // 0x140ec57c7: and r8d, ebx
    *(bytes<0>*)<sym> = t692;

    // 0x140ec57e2: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ec57ec: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ec57fd: cmp r8d, esi
    *(bytes<0>*)<sym> = t693;

    // 0x140ec5804: add eax, ecx
    *(bytes<0>*)<sym> = t694;

    // 0x140ec5806: neg eax
    *(bytes<0>*)<sym> = t695;

    // 0x140ec5808: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t696;

    // 0x140ec582d: movzx ecx, r13b
    *(bytes<0>*)<sym> = t697;
    *(bytes<0>*)<sym> = t698;

    // 0x140ec587b: or ebx, r8d
    *(bytes<0>*)<sym> = t699;

    // 0x140ec587e: cmp rsi, rdi
    *(bytes<0>*)<sym> = t700;

    // 0x140ec5881: adc r12d, r8d
    *(bytes<0>*)<sym> = t701;

    // 0x140ec5887: cmp rsi, rcx
    *(bytes<0>*)<sym> = v8793;

    // 0x140ec588a: sbb r12d, ebx
    *(bytes<0>*)<sym> = t702;

    // 0x140ec58bf: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t703;
    *(uint8_t*)0x7fff001fed6e = t704;
    *(uint8_t*)0x7fff001fed6d = t705;
    *(uint8_t*)0x7fff001fed6c = t706;
    *(uint8_t*)0x7fff001fed6b = t707;
    *(uint8_t*)0x7fff001fed6a = t708;
    *(uint8_t*)0x7fff001fed69 = t709;
    *(uint64_t*)0x7fff001fed68 = v8943;

    // 0x140ec594d: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t710;
    *(uint8_t*)0x7fff001fedfe = t711;
    *(uint8_t*)0x7fff001fedfd = t712;
    *(uint8_t*)0x7fff001fedfc = t713;
    *(uint8_t*)0x7fff001fedfb = t714;
    *(uint8_t*)0x7fff001fedfa = t715;
    *(uint8_t*)0x7fff001fedf9 = t716;
    *(uint64_t*)0x7fff001fedf8 = v9084;

    // 0x140ec598d: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9143;

    // 0x140ec5aca: pshufd xmm2, xmm1, 0xee
    *(bytes<0>*)<sym> = t717;

    // 0x140ec5b27: movzx eax, al
    *(bytes<0>*)<sym> = t718;
    *(bytes<0>*)<sym> = t719;

    // 0x140ec5b2a: or eax, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t720;

    // 0x140ec5b2d: and eax, r14d
    *(bytes<0>*)<sym> = t721;

    // 0x140ec5b30: or eax, edx
    *(bytes<0>*)<sym> = t722;

    // 0x140ec5b60: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t723;
    *(uint8_t*)0x7fff001fee46 = t724;
    *(uint8_t*)0x7fff001fee45 = t725;
    *(uint8_t*)0x7fff001fee44 = t726;
    *(uint8_t*)0x7fff001fee43 = t727;
    *(uint8_t*)0x7fff001fee42 = t728;
    *(uint8_t*)0x7fff001fee41 = t729;
    *(uint64_t*)0x7fff001fee40 = v9673;

    // 0x140ec5b68: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t730;
    *(uint8_t*)0x7fff001fee4e = t731;
    *(uint8_t*)0x7fff001fee4d = t732;
    *(uint8_t*)0x7fff001fee4c = t733;
    *(uint8_t*)0x7fff001fee4b = t734;
    *(uint8_t*)0x7fff001fee4a = t735;
    *(uint8_t*)0x7fff001fee49 = t736;
    *(uint64_t*)0x7fff001fee48 = v9686;

    // 0x140ec5b74: mov qword ptr [r12 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t737;
    *(uint8_t*)0x7fff001fee76 = t738;
    *(uint8_t*)0x7fff001fee75 = t739;
    *(uint8_t*)0x7fff001fee74 = t740;
    *(uint8_t*)0x7fff001fee73 = t741;
    *(uint8_t*)0x7fff001fee72 = t742;
    *(uint8_t*)0x7fff001fee71 = t743;
    *(uint64_t*)0x7fff001fee70 = v9699;

    // 0x140ec5b7d: mov qword ptr [r12 + 0x48], r14
    *(uint8_t*)0x7fff001fee8f = t744;
    *(uint8_t*)0x7fff001fee8e = t745;
    *(uint8_t*)0x7fff001fee8d = t746;
    *(uint8_t*)0x7fff001fee8c = t747;
    *(uint8_t*)0x7fff001fee8b = t748;
    *(uint8_t*)0x7fff001fee8a = t749;
    *(uint8_t*)0x7fff001fee89 = t750;
    *(uint64_t*)0x7fff001fee88 = v9712;

    // 0x140ec5b89: mov qword ptr [r12 + 0x88], r14
    *(uint8_t*)0x7fff001feecf = t751;
    *(uint8_t*)0x7fff001feece = t752;
    *(uint8_t*)0x7fff001feecd = t753;
    *(uint8_t*)0x7fff001feecc = t754;
    *(uint8_t*)0x7fff001feecb = t755;
    *(uint8_t*)0x7fff001feeca = t756;
    *(uint8_t*)0x7fff001feec9 = t757;
    *(uint64_t*)0x7fff001feec8 = v9725;

    // 0x140ec5b98: mov qword ptr [r12 + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = t758;
    *(uint8_t*)0x7fff001fef2e = t759;
    *(uint8_t*)0x7fff001fef2d = t760;
    *(uint8_t*)0x7fff001fef2c = t761;
    *(uint8_t*)0x7fff001fef2b = t762;
    *(uint8_t*)0x7fff001fef2a = t763;
    *(uint8_t*)0x7fff001fef29 = t764;
    *(uint64_t*)0x7fff001fef28 = v9738;

    // 0x140ec5ba4: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9751;

    // 0x140ec5bb0: mov qword ptr [r12 + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t765;
    *(uint8_t*)0x7fff001fef66 = t766;
    *(uint8_t*)0x7fff001fef65 = t767;
    *(uint8_t*)0x7fff001fef64 = t768;
    *(uint8_t*)0x7fff001fef63 = t769;
    *(uint8_t*)0x7fff001fef62 = t770;
    *(uint8_t*)0x7fff001fef61 = t771;
    *(uint64_t*)0x7fff001fef60 = v9764;

    // 0x140ec5bb8: mov qword ptr [r12 + 0x128], rsi
    *(uint8_t*)0x7fff001fef6f = t772;
    *(uint8_t*)0x7fff001fef6e = t773;
    *(uint8_t*)0x7fff001fef6d = t774;
    *(uint8_t*)0x7fff001fef6c = t775;
    *(uint8_t*)0x7fff001fef6b = t776;
    *(uint8_t*)0x7fff001fef6a = t777;
    *(uint8_t*)0x7fff001fef69 = t778;
    *(uint64_t*)0x7fff001fef68 = v9226;

    // 0x140ec5bc0: mov qword ptr [r12 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t779;
    *(uint8_t*)0x7fff001fef96 = t780;
    *(uint8_t*)0x7fff001fef95 = t781;
    *(uint8_t*)0x7fff001fef94 = t782;
    *(uint8_t*)0x7fff001fef93 = t783;
    *(uint8_t*)0x7fff001fef92 = t784;
    *(uint8_t*)0x7fff001fef91 = t785;
    *(uint64_t*)0x7fff001fef90 = v9314;

    // 0x140ec5bc8: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t786;
    *(uint8_t*)0x7fff001fef9e = t787;
    *(uint8_t*)0x7fff001fef9d = t788;
    *(uint8_t*)0x7fff001fef9c = t789;
    *(uint8_t*)0x7fff001fef9b = t790;
    *(uint8_t*)0x7fff001fef9a = t791;
    *(uint8_t*)0x7fff001fef99 = t792;
    *(uint64_t*)0x7fff001fef98 = v9495;

    // 0x140ec5bd4: and edx, edi
    *(bytes<0>*)<sym> = t793;

    // 0x140ec5bf2: or ecx, eax
    *(bytes<0>*)<sym> = t794;

    // 0x140ec5bf6: or eax, edx
    *(bytes<0>*)<sym> = t795;

    // 0x140ec5c0b: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t796;
    *(uint8_t*)0x7fff001fefa6 = t797;
    *(uint8_t*)0x7fff001fefa5 = t798;
    *(uint8_t*)0x7fff001fefa4 = t799;
    *(uint8_t*)0x7fff001fefa3 = t800;
    *(uint8_t*)0x7fff001fefa2 = t801;
    *(uint8_t*)0x7fff001fefa1 = t802;
    *(uint64_t*)0x7fff001fefa0 = v9884;

    // 0x140ec5c13: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t803;
    *(uint8_t*)0x7fff001fefae = t804;
    *(uint8_t*)0x7fff001fefad = t805;
    *(uint8_t*)0x7fff001fefac = t806;
    *(uint8_t*)0x7fff001fefab = t807;
    *(uint8_t*)0x7fff001fefaa = t808;
    *(uint8_t*)0x7fff001fefa9 = t809;
    *(uint64_t*)0x7fff001fefa8 = v9892;

    // 0x140ec5c93: pshufd xmm1, xmm0, 0xee
    *(bytes<0>*)<sym> = t810;

    // 0x140ec5cb6: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t811;
    *(uint8_t*)0x7fff001fefb6 = t812;
    *(uint8_t*)0x7fff001fefb5 = t813;
    *(uint8_t*)0x7fff001fefb4 = t814;
    *(uint8_t*)0x7fff001fefb3 = t815;
    *(uint8_t*)0x7fff001fefb2 = t816;
    *(uint8_t*)0x7fff001fefb1 = t817;
    *(uint64_t*)0x7fff001fefb0 = v10047;

    // 0x140ec5cd1: mov qword ptr [r12 + 0x180], r8
    *(uint8_t*)0x7fff001fefc7 = t818;
    *(uint8_t*)0x7fff001fefc6 = t819;
    *(uint8_t*)0x7fff001fefc5 = t820;
    *(uint8_t*)0x7fff001fefc4 = t821;
    *(uint8_t*)0x7fff001fefc3 = t822;
    *(uint8_t*)0x7fff001fefc2 = t823;
    *(uint8_t*)0x7fff001fefc1 = t824;
    *(uint64_t*)0x7fff001fefc0 = v10120;

    // 0x140ec5cd9: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t825;
    *(uint8_t*)0x7fff001fefbe = t826;
    *(uint8_t*)0x7fff001fefbd = t827;
    *(uint8_t*)0x7fff001fefbc = t828;
    *(uint8_t*)0x7fff001fefbb = t829;
    *(uint8_t*)0x7fff001fefba = t830;
    *(uint8_t*)0x7fff001fefb9 = t831;
    *(uint64_t*)0x7fff001fefb8 = v10112;

    // 0x140ec5d7d: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t832;
    *(uint8_t*)0x7fff001fefde = t833;
    *(uint8_t*)0x7fff001fefdd = t834;
    *(uint8_t*)0x7fff001fefdc = t835;
    *(uint8_t*)0x7fff001fefdb = t836;
    *(uint8_t*)0x7fff001fefda = t837;
    *(uint8_t*)0x7fff001fefd9 = t838;
    *(uint64_t*)0x7fff001fefd8 = v10288;

    // 0x140395b07: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x5b;
    *(uint64_t*)0x7fff001fee38 = 0x140395b0c;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t839;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    *(bytes<0>*)<sym> = t840;

    // 0x140395b14: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x5b;
    *(uint64_t*)0x7fff001feff8 = 0x140395b18;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t841;
    *(uint8_t*)0x7fff001feff6 = t842;
    *(uint8_t*)0x7fff001feff5 = t843;
    *(uint8_t*)0x7fff001feff4 = t844;
    *(uint8_t*)0x7fff001feff3 = t845;
    *(uint8_t*)0x7fff001feff2 = t846;
    *(uint8_t*)0x7fff001feff1 = t847;
    *(uint64_t*)0x7fff001feff0 = v10555;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t848;
    *(uint8_t*)0x7fff001fefee = t849;
    *(uint8_t*)0x7fff001fefed = t850;
    *(uint8_t*)0x7fff001fefec = t851;
    *(uint8_t*)0x7fff001fefeb = t852;
    *(uint8_t*)0x7fff001fefea = t853;
    *(uint8_t*)0x7fff001fefe9 = t854;
    *(uint64_t*)0x7fff001fefe8 = v10563;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t855;
    *(uint8_t*)0x7fff001fefe6 = t856;
    *(uint8_t*)0x7fff001fefe5 = t857;
    *(uint8_t*)0x7fff001fefe4 = t858;
    *(uint8_t*)0x7fff001fefe3 = t859;
    *(uint8_t*)0x7fff001fefe2 = t860;
    *(uint8_t*)0x7fff001fefe1 = t861;
    *(uint64_t*)0x7fff001fefe0 = v10595;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t862;
    *(uint8_t*)0x7fff001fefde = t863;
    *(uint8_t*)0x7fff001fefdd = t864;
    *(uint8_t*)0x7fff001fefdc = t865;
    *(uint8_t*)0x7fff001fefdb = t866;
    *(uint8_t*)0x7fff001fefda = t867;
    *(uint8_t*)0x7fff001fefd9 = t868;
    *(uint64_t*)0x7fff001fefd8 = v10593;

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
    *(uint8_t*)0x0 = t869;
    *(uint8_t*)0x0 = t869;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t870;
    *(uint8_t*)0x0 = t870;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t872;
    *(uint8_t*)0x0 = t872;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t873;
    *(uint8_t*)0x0 = t873;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t874;
    *(uint8_t*)0x0 = t874;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t875;
    *(uint8_t*)0x0 = t875;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t876;
    *(uint8_t*)0x0 = t876;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t877;
    *(uint8_t*)0x0 = t877;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t878;
    *(uint8_t*)0x0 = t878;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t879;
    *(uint8_t*)0x0 = t879;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t880;
    *(uint8_t*)0x0 = t880;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t881;
    *(uint8_t*)0x0 = t881;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t882;
    *(uint8_t*)0x0 = t882;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t883;
    *(uint8_t*)0x0 = t883;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t884;
    *(uint8_t*)0x0 = t884;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t885;
    *(uint8_t*)0x0 = t885;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t886;
    *(uint8_t*)0x0 = t886;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t887;
    *(uint8_t*)0x0 = t887;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t888;
    *(uint8_t*)0x0 = t888;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t889;
    *(uint8_t*)0x0 = t889;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t890;
    *(uint8_t*)0x0 = t890;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t891;
    *(uint8_t*)0x0 = t891;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t892;
    *(uint8_t*)0x0 = t892;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t893;
    *(uint8_t*)0x0 = t893;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t894;
    *(uint8_t*)0x0 = t894;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t895;
    *(uint8_t*)0x0 = t895;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t896;
    *(uint8_t*)0x0 = t896;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t897;
    *(uint8_t*)0x0 = t897;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t898;
    *(uint8_t*)0x0 = t898;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t899;
    *(uint8_t*)0x0 = t899;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t900;
    *(uint8_t*)0x0 = t900;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t901;
    *(uint8_t*)0x0 = t901;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t902;
    *(uint8_t*)0x0 = t902;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t903;
    *(uint8_t*)0x0 = t903;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t904;
    *(uint8_t*)0x0 = t904;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t905;
    *(uint8_t*)0x0 = t905;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t906;
    *(uint8_t*)0x0 = t906;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t907;
    *(uint8_t*)0x0 = t907;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t908;
    *(uint8_t*)0x0 = t908;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t909;
    *(uint8_t*)0x0 = t909;
```
