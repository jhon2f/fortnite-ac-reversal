# Devirtualized pseudocode — chain driver_14042128a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042128a` |
| seed | `0x74088cedf3b0e9bf` |
| insns_emulated | `4000` |
| expected_insns | `1200` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd254ea` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1914 |
| raw mem_writes | 5504 |
| stmts after lifting | 3698 |
| constant-only writes before fold | 1933 |
| constant-only writes after fold  | 1933 |
| byte-stores coalesced | 170 |
| stmts killed by DCE | 1368 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.50 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd254ec
```

## CSE common sub-expressions

```
    t1 = (v3873 & v3869)
    t2 = (v3893 >> 0x22)
    t3 = (0x8 + v3871)
    t4 = (v3913 & v3869)
    t5 = zext<?>(v3930)
    t6 = (v3931 << 0x22)
    t7 = (v3939 | v3915)
    t8 = zext<?>(v3955)
    t9 = (v3963 - v3946)
   t10 = (v3946 - v3770)
   t11 = (v3965 * v3956)
   t12 = (v3981 + v3973)
   t13 = (v4024 * v3956)
   t14 = (v4052 + v4060)
   t15 = (v4141 * v4064)
   t16 = (v4180 + v4122)
   t17 = (v4184 + v4204)
   t18 = (v4234 + v4226)
   t19 = (v4549 & v4551)
   t20 = (v4560 & v4551)
   t21 = (v4547 >> 0x27)
   t22 = zext<?>(v4591)
   t23 = (v4592 << 0x27)
   t24 = (v4600 | v4562)
   t25 = (v5177 - v4614)
   t26 = (v6107 ^ v6103)
   t27 = (v6109 * v6103)
   t28 = (v6120 >> 0x3c)
   t29 = (v6129 >> 0x20)
   t30 = (v6131 >> (zext<64>(extract<7:0>(v6122)) & 0x3f))
   t31 = (v6138 ^ v6116)
   t32 = (v6155 * v6103)
   t33 = (v6168 ^ v6166)
   t34 = (v6170 * v6166)
   t35 = (v6181 >> 0x3c)
   t36 = (v6190 >> 0x20)
   t37 = (v6192 >> (zext<64>(extract<7:0>(v6183)) & 0x3f))
   t38 = (v6199 ^ v6177)
   t39 = (v6206 * v6166)
   t40 = (v6162 ^ v6213)
   t41 = (v6226 ^ v6224)
   t42 = (v6228 * v6224)
   t43 = (v6239 >> 0x3c)
   t44 = (v6248 >> 0x20)
   t45 = (v6250 >> (zext<64>(extract<7:0>(v6241)) & 0x3f))
   t46 = (v6264 ^ v6217)
   t47 = (v6257 ^ v6235)
   t48 = (v6273 * v6224)
   t49 = (v6280 ^ v6213)
   t50 = (v6291 ^ v6284)
   t51 = (v6293 | v6266)
   t52 = (v6309 ^ v6307)
   t53 = (v6311 * v6307)
   t54 = (v6322 >> 0x3c)
   t55 = (v6331 >> 0x20)
   t56 = (v6333 >> (zext<64>(extract<7:0>(v6324)) & 0x3f))
   t57 = (v6340 ^ v6318)
   t58 = (v6347 * v6307)
   t59 = (v6354 ^ v6213)
   t60 = (v6365 ^ v6358)
   t61 = (v6367 | v6300)
   t62 = concat(0x0, ((v6405 == 1) ? 0x1 : 0x0))
   t63 = (v6422 ^ v6420)
   t64 = (v6424 * v6420)
   t65 = (v6435 >> 0x3c)
   t66 = (v6444 >> 0x20)
   t67 = (v6446 >> (zext<64>(extract<7:0>(v6437)) & 0x3f))
   t68 = (v6453 ^ v6431)
   t69 = (v6460 * v6420)
   t70 = (v6467 ^ v6213)
   t71 = (v6489 - v5574)
   t72 = (v6531 + v6523)
   t73 = (v6608 * v6610)
   t74 = (v6616 * v6610)
   t75 = (v6659 - v6649)
   t76 = (v6661 + v6642)
   t77 = (v6612 - v6649)
   t78 = (v6701 + v6693)
   t79 = (v6618 - v6649)
   t80 = (v6624 - v6751)
   t81 = (v6869 - v6871)
   t82 = (v6933 + v6871)
   t83 = (v6947 * v6949)
   t84 = concat(extract<63:8>(v6861), 0x1)
   t85 = (v7059 * v7055)
   t86 = (v7061 + v6951)
   t87 = (v7055 * v6945)
   t88 = (v7077 * v6949)
   t89 = (v7073 + v7079)
   t90 = (v7329 + 0x1000)
   t91 = (v7331 & v7339)
   t92 = zext<?>(v7358)
   t93 = (v7359 << 0x22)
   t94 = (v7367 | v7341)
   t95 = (v7381 * v7374)
   t96 = (v7383 + v3332)
   t97 = (v7428 * v7374)
   t98 = (v7434 * v7374)
   t99 = (v7430 + v7424)
  t100 = (v7436 - v7424)
  t101 = concat(extract<63:8>(v7490), (extract<7:0>(v3955) ^ 0x1))
  t102 = concat(extract<63:8>(v7490), ((extract<7:0>(v3955) ^ 0x1) | 0x1))
  t103 = (v7806 & 0xffffffffffffff00)
  t104 = (v7815 | v7808)
  t105 = (v7824 * v7804)
  t106 = (v7804 - v7817)
  t107 = (v7817 + v7842)
  t108 = (v7826 - v7846)
  t109 = (v7830 - v7881)
  t110 = (v8149 - v8141)
  t111 = (v8151 - v7702)
  t112 = (v8159 + v8127)
  t113 = -(v8411)
  t114 = (v8556 - v8544)
  t115 = (v8590 + v8588)
  t116 = (v9619 ^ v9617)
  t117 = (v9621 * v9617)
  t118 = (v9632 >> 0x3c)
  t119 = (v9641 >> 0x20)
  t120 = (v9643 >> (zext<64>(extract<7:0>(v9634)) & 0x3f))
  t121 = (v9650 ^ v9628)
  t122 = (v9666 ^ v9664)
  t123 = (v9668 * v9664)
  t124 = (v9679 >> 0x3c)
  t125 = (v9688 >> 0x20)
  t126 = (v9690 >> (zext<64>(extract<7:0>(v9681)) & 0x3f))
  t127 = (v9657 * v9617)
  t128 = (v9697 ^ v9675)
  t129 = (v9708 * v9664)
  t130 = (v9704 ^ v9715)
  t131 = (v9728 ^ v9726)
  t132 = (v9730 * v9726)
  t133 = (v9741 >> 0x3c)
  t134 = (v9750 >> 0x20)
  t135 = (v9752 >> (zext<64>(extract<7:0>(v9743)) & 0x3f))
  t136 = (v9766 + v9719)
  t137 = (v9759 ^ v9737)
  t138 = (v9776 * v9726)
  t139 = (v9783 ^ v9715)
  t140 = (v9794 ^ v9787)
  t141 = (v9805 ^ v9803)
  t142 = (v9807 * v9803)
  t143 = (v9818 >> 0x3c)
  t144 = (v9827 >> 0x20)
  t145 = (v9829 >> (zext<64>(extract<7:0>(v9820)) & 0x3f))
  t146 = (v9836 ^ v9814)
  t147 = (v9843 * v9803)
  t148 = (v9850 ^ v9715)
  t149 = (v9861 ^ v9854)
  t150 = (v9863 | v9796)
  t151 = concat(0x0, ((v9882 == 1) ? 0x1 : 0x0))
  t152 = (v9888 ^ v9886)
  t153 = (v9890 * v9886)
  t154 = (v9901 >> 0x3c)
  t155 = (v9910 >> 0x20)
  t156 = (v9912 >> (zext<64>(extract<7:0>(v9903)) & 0x3f))
  t157 = (v9919 ^ v9897)
  t158 = (v9926 * v9886)
  t159 = (v9933 ^ v9715)
  t160 = concat(0x0, ((v9952 == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v9958)
  t162 = (v9981 ^ v9977)
  t163 = (v9983 * v9977)
  t164 = (v9994 >> 0x3c)
  t165 = (v10003 >> 0x20)
  t166 = (v10005 >> (zext<64>(extract<7:0>(v9996)) & 0x3f))
  t167 = (v10012 ^ v9990)
  t168 = (v10028 ^ v10026)
  t169 = (v10030 * v10026)
  t170 = (v10041 >> 0x3c)
  t171 = (v10050 >> 0x20)
  t172 = (v10052 >> (zext<64>(extract<7:0>(v10043)) & 0x3f))
  t173 = (v10019 * v9977)
  t174 = (v10059 ^ v10037)
  t175 = (v10070 * v10026)
  t176 = (v10077 ^ v10066)
  t177 = (v10090 ^ v10088)
  t178 = (v10094 * v10088)
  t179 = (v10105 >> 0x3c)
  t180 = (v10114 >> 0x20)
  t181 = (v10116 >> (zext<64>(extract<7:0>(v10107)) & 0x3f))
  t182 = (v10130 ^ v10081)
  t183 = (v10123 ^ v10101)
  t184 = (v10152 * v10088)
  t185 = (v10159 ^ v10066)
  t186 = (v10170 ^ v10163)
  t187 = (v9768 * v9959)
  t188 = (v10225 - v10190)
  t189 = (v10239 | v10172)
  t190 = concat(extract<63:8>(v9979), ((v10246 == 1) ? 0x1 : 0x0))
  t191 = (v10252 ^ v10250)
  t192 = (v10254 * v10250)
  t193 = (v10265 >> 0x3c)
  t194 = (v10274 >> 0x20)
  t195 = (v10276 >> (zext<64>(extract<7:0>(v10267)) & 0x3f))
  t196 = (v10283 ^ v10261)
  t197 = (v10290 * v10250)
  t198 = (v10297 ^ v10066)
  t199 = (v10315 ^ v10308)
  t200 = concat(0x0, ((v10329 == 1) ? 0x1 : 0x0))
  t201 = (v10348 ^ v10346)
  t202 = (v10350 * v10346)
  t203 = (v10361 >> 0x3c)
  t204 = (v10370 >> 0x20)
  t205 = (v10372 >> (zext<64>(extract<7:0>(v10363)) & 0x3f))
  t206 = (v10379 ^ v10357)
  t207 = (v10406 * v10346)
  t208 = (v10413 ^ v10066)
  t209 = (v10443 - v10435)
  t210 = (v10453 + v10445)
  t211 = (v10675 - v10467)
  t212 = (v10890 - v10467)
  t213 = (v10910 ^ v10908)
  t214 = (v10912 * v10908)
  t215 = (v10923 >> 0x3c)
  t216 = (v10932 >> 0x20)
  t217 = (v10934 >> (zext<64>(extract<7:0>(v10925)) & 0x3f))
  t218 = (v10948 + v10900)
  t219 = (v10941 ^ v10919)
  t220 = (v10958 * v10908)
  t221 = (v10971 ^ v10969)
  t222 = (v10973 * v10969)
  t223 = (v10984 >> 0x3c)
  t224 = (v10993 >> 0x20)
  t225 = (v10995 >> (zext<64>(extract<7:0>(v10986)) & 0x3f))
  t226 = (v11002 ^ v10980)
  t227 = (v11009 * v10969)
  t228 = (v11016 ^ v10965)
  t229 = (v11029 ^ v11027)
  t230 = (v11031 * v11027)
  t231 = (v11042 >> 0x3c)
  t232 = (v11051 >> 0x20)
  t233 = (v11053 >> (zext<64>(extract<7:0>(v11044)) & 0x3f))
  t234 = (v11067 ^ v11020)
  t235 = (v11060 ^ v11038)
  t236 = (v11076 * v11027)
  t237 = (v11083 ^ v10965)
  t238 = (v11094 ^ v11087)
  t239 = (v11096 | v11069)
  t240 = (v11112 ^ v11110)
  t241 = (v11114 * v11110)
  t242 = (v11125 >> 0x3c)
  t243 = (v11134 >> 0x20)
  t244 = (v11136 >> (zext<64>(extract<7:0>(v11127)) & 0x3f))
  t245 = (v11143 ^ v11121)
  t246 = (v11150 * v11110)
  t247 = (v11157 ^ v10965)
  t248 = (v11168 ^ v11161)
  t249 = (v11204 - v11196)
  t250 = (v11170 | v11103)
  t251 = concat(0x0, ((v11243 == 1) ? 0x1 : 0x0))
  t252 = (v11251 ^ v11249)
  t253 = (v11253 * v11249)
  t254 = (v11264 >> 0x3c)
  t255 = (v11273 >> 0x20)
  t256 = (v11275 >> (zext<64>(extract<7:0>(v11266)) & 0x3f))
  t257 = (v11282 ^ v11260)
  t258 = (v11307 * v11249)
  t259 = (v11314 ^ v10965)
  t260 = (v11318 - v10467)
  t261 = (v11368 + v11360)
  t262 = (v11196 + v8860)
  t263 = (v11394 + v11386)
  t264 = (v11427 & v9073)
  t265 = (v11429 + v11429)
  t266 = (v11444 + v9073)
  t267 = (v11446 - v11436)
  t268 = (v11500 * v11502)
  t269 = (v11544 & v11542)
  t270 = (v11454 & v11542)
  t271 = (v11560 >> 0x26)
  t272 = (v11569 >> 0x25)
  t273 = zext<?>(v11578)
  t274 = zext<?>(v11594)
  t275 = (v11456 & v11542)
  t276 = zext<?>(v11618)
  t277 = zext<?>(v11627)
  t278 = (v11628 << 0x26)
  t279 = (v11636 | v11603)
  t280 = (v11650 - v11508)
  t281 = (v11664 - v11508)
  t282 = (v11492 - v11690)
  t283 = (v11825 - v11827)
  t284 = (v11829 * v11818)
  t285 = (v11837 + v11827)
  t286 = (v11860 | v10172)
  t287 = (v9073 - v11643)
  t288 = (v11862 | v10132)
  t289 = concat(extract<63:8>(v11890), ((v11895 == 0) ? 0x1 : 0x0))
  t290 = concat(extract<63:8>(v11890), (((v11895 == 0) ? 0x1 : 0x0) | 0x1))
  t291 = concat(extract<63:8>(v11890), ((((v11895 == 0) ? 0x1 : 0x0) | 0x1) & 0xb))
  t292 = zext<?>(v11914)
  t293 = (v11873 * v11924)
  t294 = (v11931 + v11643)
  t295 = zext<?>(v11960)
  t296 = zext<?>(v11968)
  t297 = zext<?>(v11983)
  t298 = zext<?>(v11986)
  t299 = zext<?>(v11994)
  t300 = (v12009 >> 0x18)
  t301 = zext<?>(v12018)
  t302 = zext<?>(v12021)
  t303 = zext<?>(v12038)
  t304 = zext<?>(v12041)
  t305 = concat(0x0, (((~(v12075) & ~(v12079)) == 1) ? 0x1 : 0x0))
  t306 = zext<?>(v12093)
  t307 = zext<?>(v12109)
  t308 = zext<?>(v12118)
  t309 = (v12110 << 0x18)
  t310 = (v11958 >> 0x30)
  t311 = zext<?>(v12156)
  t312 = concat(0x0, (((~(v12228) & ~(v12232)) == 1) ? 0x1 : 0x0))
  t313 = zext<?>(v12290)
  t314 = zext<?>(v12299)
  t315 = concat(0x0, ((v12320 == 1) ? 0x1 : 0x0))
  t316 = zext<?>(v12324)
  t317 = zext<?>(v12332)
  t318 = zext<?>(v12340)
  t319 = zext<?>(v12349)
  t320 = zext<?>(v12366)
  t321 = (v12375 & v12133)
  t322 = (v12367 << 0x30)
  t323 = (v12377 | v12384)
  t324 = (v12398 - v12391)
  t325 = (v12400 * v11818)
  t326 = (v12408 + v12391)
  t327 = (v12454 * v11924)
  t328 = (v12468 + v12462)
  t329 = (v12519 * v12521)
  t330 = (v12529 - v12523)
  t331 = (v12678 - v12662)
  t332 = -(v12662)
  t333 = (v12743 - v12741)
  t334 = (v12753 + v12745)
  t335 = (v12777 - v12769)
  t336 = (v12793 - v12769)
  t337 = (v12813 + v12811)
  t338 = (v12769 + v8860)
  t339 = (v12839 + v12831)
  t340 = (v12874 * v12521)
  t341 = (v12880 * v12521)
  t342 = (v12886 + v12882)
  t343 = (v12908 + v12900)
  t344 = (v12930 + v12922)
  t345 = (v12952 + v12944)
  t346 = (v12974 + v12966)
  t347 = (v12996 + v12988)
  t348 = (v12876 + v8917)
  t349 = (v13066 + v13058)
  t350 = (v13068 + v11408)
  t351 = (v13250 * v13248)
  t352 = (v13256 >> 0x20)
  t353 = (v13265 >> 0x3c)
  t354 = (v13258 >> (zext<64>(extract<7:0>(v13267)) & 0x3f))
  t355 = (v13274 ^ v13252)
  t356 = (v13283 * v13248)
  t357 = (v13290 ^ v13244)
  t358 = (v13246 << 0x30)
  t359 = (v13301 | v13140)
  t360 = (v13315 * v13294)
  t361 = -(v13317)
  t362 = (v13333 * v13294)
  t363 = (v13339 ^ v13244)
  t364 = (v13341 ^ v13335)
  t365 = (v13355 * v13294)
  t366 = (v13361 - v13357)
  t367 = extract<63:56>(v2048)
  t368 = extract<55:48>(v2048)
  t369 = extract<47:40>(v2048)
  t370 = extract<39:32>(v2048)
  t371 = extract<31:24>(v2048)
  t372 = extract<23:16>(v2048)
  t373 = extract<15:8>(v2048)
  t374 = extract<63:56>(v2050)
  t375 = extract<55:48>(v2050)
  t376 = extract<47:40>(v2050)
  t377 = extract<39:32>(v2050)
  t378 = extract<31:24>(v2050)
  t379 = extract<23:16>(v2050)
  t380 = extract<15:8>(v2050)
  t381 = extract<63:56>(v2054)
  t382 = extract<55:48>(v2054)
  t383 = extract<47:40>(v2054)
  t384 = extract<39:32>(v2054)
  t385 = extract<31:24>(v2054)
  t386 = extract<23:16>(v2054)
  t387 = extract<15:8>(v2054)
  t388 = extract<63:56>(v2058)
  t389 = extract<55:48>(v2058)
  t390 = extract<47:40>(v2058)
  t391 = extract<39:32>(v2058)
  t392 = extract<31:24>(v2058)
  t393 = extract<23:16>(v2058)
  t394 = extract<15:8>(v2058)
  t395 = extract<63:56>(v2056)
  t396 = extract<55:48>(v2056)
  t397 = extract<47:40>(v2056)
  t398 = extract<39:32>(v2056)
  t399 = extract<31:24>(v2056)
  t400 = extract<23:16>(v2056)
  t401 = extract<15:8>(v2056)
  t402 = extract<63:56>(v2051)
  t403 = extract<55:48>(v2051)
  t404 = extract<47:40>(v2051)
  t405 = extract<39:32>(v2051)
  t406 = extract<31:24>(v2051)
  t407 = extract<23:16>(v2051)
  t408 = extract<15:8>(v2051)
  t409 = extract<63:56>(v2053)
  t410 = extract<55:48>(v2053)
  t411 = extract<47:40>(v2053)
  t412 = extract<39:32>(v2053)
  t413 = extract<31:24>(v2053)
  t414 = extract<23:16>(v2053)
  t415 = extract<15:8>(v2053)
  t416 = extract<63:56>(v2055)
  t417 = extract<55:48>(v2055)
  t418 = extract<47:40>(v2055)
  t419 = extract<39:32>(v2055)
  t420 = extract<31:24>(v2055)
  t421 = extract<23:16>(v2055)
  t422 = extract<15:8>(v2055)
  t423 = extract<63:56>(v2057)
  t424 = extract<55:48>(v2057)
  t425 = extract<47:40>(v2057)
  t426 = extract<39:32>(v2057)
  t427 = extract<31:24>(v2057)
  t428 = extract<23:16>(v2057)
  t429 = extract<15:8>(v2057)
  t430 = extract<63:56>(v2403)
  t431 = extract<55:48>(v2403)
  t432 = extract<47:40>(v2403)
  t433 = extract<39:32>(v2403)
  t434 = extract<31:24>(v2403)
  t435 = extract<23:16>(v2403)
  t436 = extract<15:8>(v2403)
  t437 = extract<63:56>(v2059)
  t438 = extract<55:48>(v2059)
  t439 = extract<47:40>(v2059)
  t440 = extract<39:32>(v2059)
  t441 = extract<31:24>(v2059)
  t442 = extract<23:16>(v2059)
  t443 = extract<15:8>(v2059)
  t444 = extract<63:56>(v2049)
  t445 = extract<55:48>(v2049)
  t446 = extract<47:40>(v2049)
  t447 = extract<39:32>(v2049)
  t448 = extract<31:24>(v2049)
  t449 = extract<23:16>(v2049)
  t450 = extract<15:8>(v2049)
  t451 = extract<63:56>(v3280)
  t452 = extract<55:48>(v3280)
  t453 = extract<47:40>(v3280)
  t454 = extract<39:32>(v3280)
  t455 = extract<31:24>(v3280)
  t456 = extract<23:16>(v3280)
  t457 = extract<15:8>(v3280)
  t458 = extract<63:56>(v3306)
  t459 = extract<55:48>(v3306)
  t460 = extract<47:40>(v3306)
  t461 = extract<39:32>(v3306)
  t462 = extract<31:24>(v3306)
  t463 = extract<23:16>(v3306)
  t464 = extract<15:8>(v3306)
  t465 = extract<63:56>(v3332)
  t466 = extract<55:48>(v3332)
  t467 = extract<47:40>(v3332)
  t468 = extract<39:32>(v3332)
  t469 = extract<31:24>(v3332)
  t470 = extract<23:16>(v3332)
  t471 = extract<15:8>(v3332)
  t472 = extract<63:56>(v3358)
  t473 = extract<55:48>(v3358)
  t474 = extract<47:40>(v3358)
  t475 = extract<39:32>(v3358)
  t476 = extract<31:24>(v3358)
  t477 = extract<23:16>(v3358)
  t478 = extract<15:8>(v3358)
  t479 = extract<63:56>(v3384)
  t480 = extract<55:48>(v3384)
  t481 = extract<47:40>(v3384)
  t482 = extract<39:32>(v3384)
  t483 = extract<31:24>(v3384)
  t484 = extract<23:16>(v3384)
  t485 = extract<15:8>(v3384)
  t486 = extract<63:56>(v3875)
  t487 = extract<55:48>(v3875)
  t488 = extract<47:40>(v3875)
  t489 = extract<39:32>(v3875)
  t490 = extract<31:24>(v3875)
  t491 = extract<23:16>(v3875)
  t492 = extract<15:8>(v3875)
  t493 = extract<63:56>(v3895)
  t494 = extract<55:48>(v3895)
  t495 = extract<47:40>(v3895)
  t496 = extract<39:32>(v3895)
  t497 = extract<31:24>(v3895)
  t498 = extract<23:16>(v3895)
  t499 = extract<15:8>(v3895)
  t500 = (v3915 - 0x8)
  t501 = (extract<31:0>(v3895) + zext<?>(v3924))
  t502 = (extract<31:0>(v3953) >> 0x1f)
  t503 = extract<63:56>(v3956)
  t504 = extract<55:48>(v3956)
  t505 = extract<47:40>(v3956)
  t506 = extract<39:32>(v3956)
  t507 = extract<31:24>(v3955)
  t508 = extract<23:16>(v3955)
  t509 = extract<15:8>(v3955)
  t510 = extract<31:0>(v4569)
  t511 = extract<63:56>(v4614)
  t512 = extract<55:48>(v4614)
  t513 = extract<47:40>(v4614)
  t514 = extract<39:32>(v4614)
  t515 = extract<31:24>(v4614)
  t516 = extract<23:16>(v4614)
  t517 = extract<15:8>(v4614)
  t518 = extract<63:56>(v5202)
  t519 = extract<55:48>(v5202)
  t520 = extract<47:40>(v5202)
  t521 = extract<39:32>(v5202)
  t522 = extract<31:24>(v5202)
  t523 = extract<23:16>(v5202)
  t524 = extract<15:8>(v5202)
  t525 = extract<63:56>(v6471)
  t526 = extract<55:48>(v6471)
  t527 = extract<47:40>(v6471)
  t528 = extract<39:32>(v6471)
  t529 = extract<31:24>(v6471)
  t530 = extract<23:16>(v6471)
  t531 = extract<15:8>(v6471)
  t532 = extract<63:56>(v6861)
  t533 = extract<55:48>(v6861)
  t534 = extract<47:40>(v6861)
  t535 = extract<39:32>(v6861)
  t536 = extract<31:24>(v6861)
  t537 = extract<23:16>(v6861)
  t538 = extract<15:8>(v6861)
  t539 = extract<63:56>(v6937)
  t540 = extract<55:48>(v6937)
  t541 = extract<47:40>(v6937)
  t542 = extract<39:32>(v6937)
  t543 = extract<31:24>(v6937)
  t544 = extract<23:16>(v6937)
  t545 = extract<15:8>(v6937)
  t546 = extract<63:56>(v7099)
  t547 = extract<55:48>(v7099)
  t548 = extract<47:40>(v7099)
  t549 = extract<39:32>(v7099)
  t550 = extract<31:24>(v7099)
  t551 = extract<23:16>(v7099)
  t552 = extract<15:8>(v7099)
  t553 = (v7341 - v3875)
  t554 = (extract<31:0>(v7356) + zext<?>(v7350))
  t555 = extract<63:56>(v7471)
  t556 = extract<55:48>(v7471)
  t557 = extract<47:40>(v7471)
  t558 = extract<39:32>(v7471)
  t559 = extract<31:24>(v7471)
  t560 = extract<23:16>(v7471)
  t561 = extract<15:8>(v7471)
  t562 = extract<63:56>(v7846)
  t563 = extract<55:48>(v7846)
  t564 = extract<47:40>(v7846)
  t565 = extract<39:32>(v7846)
  t566 = extract<31:24>(v7846)
  t567 = extract<23:16>(v7846)
  t568 = extract<15:8>(v7846)
  t569 = extract<63:56>(v8495)
  t570 = extract<55:48>(v8495)
  t571 = extract<47:40>(v8495)
  t572 = extract<39:32>(v8495)
  t573 = extract<31:24>(v8495)
  t574 = extract<23:16>(v8495)
  t575 = extract<15:8>(v8495)
  t576 = extract<63:56>(v8833)
  t577 = extract<55:48>(v8833)
  t578 = extract<47:40>(v8833)
  t579 = extract<39:32>(v8833)
  t580 = extract<31:24>(v8833)
  t581 = extract<23:16>(v8833)
  t582 = extract<15:8>(v8833)
  t583 = extract<63:56>(v9021)
  t584 = extract<55:48>(v9021)
  t585 = extract<47:40>(v9021)
  t586 = extract<39:32>(v9021)
  t587 = extract<31:24>(v9021)
  t588 = extract<23:16>(v9021)
  t589 = extract<15:8>(v9021)
  t590 = extract<63:56>(v9047)
  t591 = extract<55:48>(v9047)
  t592 = extract<47:40>(v9047)
  t593 = extract<39:32>(v9047)
  t594 = extract<31:24>(v9047)
  t595 = extract<23:16>(v9047)
  t596 = extract<15:8>(v9047)
  t597 = extract<63:56>(v9060)
  t598 = extract<55:48>(v9060)
  t599 = extract<47:40>(v9060)
  t600 = extract<39:32>(v9060)
  t601 = extract<31:24>(v9060)
  t602 = extract<23:16>(v9060)
  t603 = extract<15:8>(v9060)
  t604 = extract<63:56>(v9077)
  t605 = extract<55:48>(v9077)
  t606 = extract<47:40>(v9077)
  t607 = extract<39:32>(v9077)
  t608 = extract<31:24>(v9077)
  t609 = extract<23:16>(v9077)
  t610 = extract<15:8>(v9077)
  t611 = extract<63:56>(v9103)
  t612 = extract<55:48>(v9103)
  t613 = extract<47:40>(v9103)
  t614 = extract<39:32>(v9103)
  t615 = extract<31:24>(v9103)
  t616 = extract<23:16>(v9103)
  t617 = extract<15:8>(v9103)
  t618 = extract<63:56>(v9129)
  t619 = extract<55:48>(v9129)
  t620 = extract<47:40>(v9129)
  t621 = extract<39:32>(v9129)
  t622 = extract<31:24>(v9129)
  t623 = extract<23:16>(v9129)
  t624 = extract<15:8>(v9129)
  t625 = extract<63:56>(v9142)
  t626 = extract<55:48>(v9142)
  t627 = extract<47:40>(v9142)
  t628 = extract<39:32>(v9142)
  t629 = extract<31:24>(v9142)
  t630 = extract<23:16>(v9142)
  t631 = extract<15:8>(v9142)
  t632 = extract<63:56>(v9155)
  t633 = extract<55:48>(v9155)
  t634 = extract<47:40>(v9155)
  t635 = extract<39:32>(v9155)
  t636 = extract<31:24>(v9155)
  t637 = extract<23:16>(v9155)
  t638 = extract<15:8>(v9155)
  t639 = (v9937 - v9944)
  t640 = (extract<31:0>(v9956) & extract<31:0>(v9884))
  t641 = extract<63:56>(v9959)
  t642 = extract<55:48>(v9959)
  t643 = extract<47:40>(v9959)
  t644 = extract<39:32>(v9959)
  t645 = extract<31:24>(v9958)
  t646 = extract<23:16>(v9958)
  t647 = extract<15:8>(v9958)
  t648 = extract<63:56>(v10132)
  t649 = extract<55:48>(v10132)
  t650 = extract<47:40>(v10132)
  t651 = extract<39:32>(v10132)
  t652 = extract<31:24>(v10132)
  t653 = extract<23:16>(v10132)
  t654 = extract<15:8>(v10132)
  t655 = extract<63:56>(v10172)
  t656 = extract<55:48>(v10172)
  t657 = extract<47:40>(v10172)
  t658 = extract<39:32>(v10172)
  t659 = extract<31:24>(v10172)
  t660 = extract<23:16>(v10172)
  t661 = extract<15:8>(v10172)
  t662 = extract<63:56>(v10324)
  t663 = extract<55:48>(v10324)
  t664 = extract<47:40>(v10324)
  t665 = extract<39:32>(v10324)
  t666 = extract<31:24>(v10324)
  t667 = extract<23:16>(v10324)
  t668 = extract<15:8>(v10324)
  t669 = extract<63:56>(v10417)
  t670 = extract<55:48>(v10417)
  t671 = extract<47:40>(v10417)
  t672 = extract<39:32>(v10417)
  t673 = extract<31:24>(v10417)
  t674 = extract<23:16>(v10417)
  t675 = extract<15:8>(v10417)
  t676 = extract<63:56>(v11318)
  t677 = extract<55:48>(v11318)
  t678 = extract<47:40>(v11318)
  t679 = extract<39:32>(v11318)
  t680 = extract<31:24>(v11318)
  t681 = extract<23:16>(v11318)
  t682 = extract<15:8>(v11318)
  t683 = extract<63:56>(v11408)
  t684 = extract<55:48>(v11408)
  t685 = extract<47:40>(v11408)
  t686 = extract<39:32>(v11408)
  t687 = extract<31:24>(v11408)
  t688 = extract<23:16>(v11408)
  t689 = extract<15:8>(v11408)
  t690 = (extract<31:0>(v11571) & 0xf5d8f7)
  t691 = (v11553 - v11546)
  t692 = (extract<31:0>(v11562) + zext<?>(v11588))
  t693 = (v11553 - v11603)
  t694 = (v11594 - (v11578 + zext<?>(v11612)))
  t695 = (v11618 + 0x27aec7b)
  t696 = extract<63:56>(v11792)
  t697 = extract<55:48>(v11792)
  t698 = extract<47:40>(v11792)
  t699 = extract<39:32>(v11792)
  t700 = extract<31:24>(v11792)
  t701 = extract<23:16>(v11792)
  t702 = extract<15:8>(v11792)
  t703 = extract<63:56>(v11841)
  t704 = extract<55:48>(v11841)
  t705 = extract<47:40>(v11841)
  t706 = extract<39:32>(v11841)
  t707 = extract<31:24>(v11841)
  t708 = extract<23:16>(v11841)
  t709 = extract<15:8>(v11841)
  t710 = ((((v11895 == 0) ? 0x1 : 0x0) | 0x1) & 0xb)
  t711 = zext<?>(v11913)
  t712 = extract<63:56>(v11935)
  t713 = extract<55:48>(v11935)
  t714 = extract<47:40>(v11935)
  t715 = extract<39:32>(v11935)
  t716 = extract<31:24>(v11935)
  t717 = extract<23:16>(v11935)
  t718 = extract<15:8>(v11935)
  t719 = extract<31:0>(v11958)
  t720 = (v11983 & 0xffffff)
  t721 = (v11968 & 0xffffff)
  t722 = extract<31:0>(v12011)
  t723 = (v12018 & 0xffffff)
  t724 = -(v11994)
  t725 = (v12038 & 0xffffff)
  t726 = -(extract<31:0>(v12081))
  t727 = (0xffffff & v12109)
  t728 = extract<31:0>(v12140)
  t729 = (v12118 - v12093)
  t730 = extract<63:56>(v12234)
  t731 = extract<55:48>(v12234)
  t732 = extract<47:40>(v12234)
  t733 = extract<39:32>(v12234)
  t734 = extract<31:24>(v12234)
  t735 = extract<23:16>(v12234)
  t736 = extract<15:8>(v12234)
  t737 = extract<63:56>(v12249)
  t738 = extract<55:48>(v12249)
  t739 = extract<47:40>(v12249)
  t740 = extract<39:32>(v12249)
  t741 = extract<31:24>(v12249)
  t742 = extract<23:16>(v12249)
  t743 = extract<15:8>(v12249)
  t744 = extract<63:56>(v12262)
  t745 = extract<55:48>(v12262)
  t746 = extract<47:40>(v12262)
  t747 = extract<39:32>(v12262)
  t748 = extract<31:24>(v12262)
  t749 = extract<23:16>(v12262)
  t750 = extract<15:8>(v12262)
  t751 = extract<63:56>(v12275)
  t752 = extract<55:48>(v12275)
  t753 = extract<47:40>(v12275)
  t754 = extract<39:32>(v12275)
  t755 = extract<31:24>(v12275)
  t756 = extract<23:16>(v12275)
  t757 = extract<15:8>(v12275)
  t758 = (v12041 + extract<31:0>(v12081))
  t759 = -(v12290)
  t760 = (v12299 & 0xffffff)
  t761 = (extract<31:0>(v12322) & extract<31:0>(v12081))
  t762 = (v12324 | extract<31:0>(v12288))
  t763 = (v12332 + v12156)
  t764 = (v12349 - v12340)
  t765 = extract<63:56>(v12412)
  t766 = extract<55:48>(v12412)
  t767 = extract<47:40>(v12412)
  t768 = extract<39:32>(v12412)
  t769 = extract<31:24>(v12412)
  t770 = extract<23:16>(v12412)
  t771 = extract<15:8>(v12412)
  t772 = extract<63:56>(v12476)
  t773 = extract<55:48>(v12476)
  t774 = extract<47:40>(v12476)
  t775 = extract<39:32>(v12476)
  t776 = extract<31:24>(v12476)
  t777 = extract<23:16>(v12476)
  t778 = extract<15:8>(v12476)
  t779 = extract<63:56>(v12722)
  t780 = extract<55:48>(v12722)
  t781 = extract<47:40>(v12722)
  t782 = extract<39:32>(v12722)
  t783 = extract<31:24>(v12722)
  t784 = extract<23:16>(v12722)
  t785 = extract<15:8>(v12722)
  t786 = extract<63:56>(v12855)
  t787 = extract<55:48>(v12855)
  t788 = extract<47:40>(v12855)
  t789 = extract<39:32>(v12855)
  t790 = extract<31:24>(v12855)
  t791 = extract<23:16>(v12855)
  t792 = extract<15:8>(v12855)
  t793 = extract<63:56>(v13122)
  t794 = extract<55:48>(v13122)
  t795 = extract<47:40>(v13122)
  t796 = extract<39:32>(v13122)
  t797 = extract<31:24>(v13122)
  t798 = extract<23:16>(v13122)
  t799 = extract<15:8>(v13122)
  t800 = extract<63:56>(v13130)
  t801 = extract<55:48>(v13130)
  t802 = extract<47:40>(v13130)
  t803 = extract<39:32>(v13130)
  t804 = extract<31:24>(v13130)
  t805 = extract<23:16>(v13130)
  t806 = extract<15:8>(v13130)
  t807 = extract<63:56>(v13162)
  t808 = extract<55:48>(v13162)
  t809 = extract<47:40>(v13162)
  t810 = extract<39:32>(v13162)
  t811 = extract<31:24>(v13162)
  t812 = extract<23:16>(v13162)
  t813 = extract<15:8>(v13162)
  t814 = extract<63:56>(v13160)
  t815 = extract<55:48>(v13160)
  t816 = extract<47:40>(v13160)
  t817 = extract<39:32>(v13160)
  t818 = extract<31:24>(v13160)
  t819 = extract<23:16>(v13160)
  t820 = extract<15:8>(v13160)
  t821 = extract<7:0>(v13308)
  t822 = (0x2 * extract<7:0>(v13308))
  t823 = (0x3 * extract<7:0>(v13308))
  t824 = (0x4 * extract<7:0>(v13308))
  t825 = (0x5 * extract<7:0>(v13308))
  t826 = (0x6 * extract<7:0>(v13308))
  t827 = (0x7 * extract<7:0>(v13308))
  t828 = (0x8 * extract<7:0>(v13308))
  t829 = (0x9 * extract<7:0>(v13308))
  t830 = (0xa * extract<7:0>(v13308))
  t831 = (0xb * extract<7:0>(v13308))
  t832 = (0xc * extract<7:0>(v13308))
  t833 = (0xd * extract<7:0>(v13308))
  t834 = (0xe * extract<7:0>(v13308))
  t835 = (0xf * extract<7:0>(v13308))
  t836 = (0x10 * extract<7:0>(v13308))
  t837 = (0x11 * extract<7:0>(v13308))
  t838 = (0x12 * extract<7:0>(v13308))
  t839 = (0x13 * extract<7:0>(v13308))
  t840 = (0x14 * extract<7:0>(v13308))
  t841 = (0x15 * extract<7:0>(v13308))
  t842 = (0x16 * extract<7:0>(v13308))
  t843 = (0x17 * extract<7:0>(v13308))
  t844 = (0x18 * extract<7:0>(v13308))
  t845 = (0x19 * extract<7:0>(v13308))
  t846 = (0x1a * extract<7:0>(v13308))
  t847 = (0x1b * extract<7:0>(v13308))
  t848 = (0x1c * extract<7:0>(v13308))
  t849 = (0x1d * extract<7:0>(v13308))
  t850 = (0x1e * extract<7:0>(v13308))
  t851 = (0x1f * extract<7:0>(v13308))
  t852 = (0x20 * extract<7:0>(v13308))
  t853 = (0x21 * extract<7:0>(v13308))
  t854 = (0x22 * extract<7:0>(v13308))
  t855 = (0x23 * extract<7:0>(v13308))
  t856 = (0x24 * extract<7:0>(v13308))
  t857 = (0x25 * extract<7:0>(v13308))
  t858 = (0x26 * extract<7:0>(v13308))
  t859 = (0x27 * extract<7:0>(v13308))
  t860 = (0x28 * extract<7:0>(v13308))
  t861 = (0x29 * extract<7:0>(v13308))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400ae5e2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1413f1f97: mov rbp, rsp
    rbp = v2770;

    // 0x1413f1fa1: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1413f1fa9: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x1413f1fb1: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1413f1fcd: mov rdx, r15
    rdx = v2807;

    // 0x1413f1fe7: mov r9, r14
    r9 = v2794;

    // 0x1413f1fea: xor r9, rdi
    r9 = v2821;

    // 0x1413f1ff1: mov rcx, r9
    rcx = v2832;

    // 0x1413f1ff8: mov rsi, r9
    rsi = v2832;

    // 0x1413f2016: mov r9, r14
    r9 = v2794;

    // 0x1413f2019: xor r9, rdi
    r9 = v2880;

    // 0x1413f2020: mov rcx, r9
    rcx = v2891;

    // 0x1413f2027: mov rbx, r12
    rbx = v2673;

    // 0x1413f202a: mov r11, r9
    r11 = v2891;

    // 0x1413f203e: mov r12, r11
    r12 = v2929;

    // 0x1413f2058: mov r9, r14
    r9 = v2794;

    // 0x1413f205b: xor r9, rsi
    r9 = v2951;

    // 0x1413f2062: mov rcx, r9
    rcx = v2962;

    // 0x1413f2069: mov r11, r9
    r11 = v2962;

    // 0x1413f2090: or rcx, rdi
    rcx = v2944;

    // 0x1413f20a1: mov r9, r14
    r9 = v2794;

    // 0x1413f20a4: xor r9, rdi
    r9 = v3045;

    // 0x1413f20ab: mov rcx, r9
    rcx = v3056;

    // 0x1413f20b2: mov r11, r9
    r11 = v3056;

    // 0x1413f20e2: imul rcx, rdi
    rcx = v3113;

    // 0x1413f210f: mov rsi, r9
    rsi = v3172;

    // 0x1413f2129: mov r9, rax
    r9 = v2792;

    // 0x1413f213a: mov r12, rsi
    r12 = v3174;

    // 0x1413f213d: add r8, r10
    r8 = v3234;

    // 0x1413f2147: mov rax, qword ptr [rbx]
    rax = v2710;

    // 0x1413f2151: mov rax, qword ptr [rbx + 8]
    rax = v2048;

    // 0x1413f2161: mov rax, qword ptr [rbx + 0x50]
    rax = v2054;

    // 0x1413f2169: mov rax, qword ptr [rbx + 0xa8]
    rax = v2315;

    // 0x1413f2177: mov rax, qword ptr [rbx + 0x100]
    rax = v2055;

    // 0x1413f2190: mov rax, qword ptr [rbx + 0x120]
    rax = v2057;

    // 0x1413f21ac: mov rax, qword ptr [rbx + 0x170]
    rax = v2049;

    // 0x1413f21dd: mov r10, r14
    r10 = v2794;

    // 0x1413f21e4: mov rax, r14
    rax = v2794;

    // 0x1413f21e7: mov rcx, r14
    rcx = v2794;

    // 0x1413f21fb: mov r13, r10
    r13 = v3425;

    // 0x1413f220a: or r8, rsi
    r8 = v3416;

    // 0x1413f220d: mov rsi, r15
    rsi = v2807;

    // 0x1413f2210: sub rsi, r8
    rsi = v3510;

    // 0x1413f2213: imul rsi, rdi
    rsi = v3512;

    // 0x1413f221e: sub r10, r8
    r10 = v3524;

    // 0x1413f2221: add r8, rsi
    r8 = v3520;

    // 0x1413f2260: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2796;

    // 0x1413f2278: imul r10, rdi
    r10 = v3640;

    // 0x1413f2290: add rsi, r8
    rsi = v3670;

    // 0x1413f22a1: add rsi, rcx
    rsi = v3434;

    // 0x1413f22bf: or r8, rsi
    r8 = v3715;

    // 0x1413f22c2: mov rsi, r15
    rsi = v2807;

    // 0x1413f22c5: sub rsi, r8
    rsi = v3754;

    // 0x1413f22c8: imul rsi, rdi
    rsi = v3756;

    // 0x1413f22cc: mov r9, rdi
    r9 = v3119;

    // 0x1413f22d6: mov r10, rdi
    r10 = v3770;

    // 0x1413f22d9: sub r10, r8
    r10 = v3772;

    // 0x1413f22dc: add r8, rsi
    r8 = v3764;

    // 0x1413f22ec: mov rax, rbx
    rax = v3621;

    // 0x1413f2324: mov r12, rax
    r12 = v3800;

    // 0x1413f2339: mov rax, qword ptr [rbp - 0x30]
    rax = v3306;

    // 0x1413f233d: mov rcx, rax
    rcx = v3871;

    // 0x1413f2340: and rcx, r8
    rcx = t1;

    // 0x1413f234a: mov r10, rax
    r10 = v3871;

    // 0x1413f234d: shr r10, 0x22
    r10 = t2;

    // 0x1413f2358: lea rsi, [rax + 8]
    rsi = t3;

    // 0x1413f235c: and rsi, r8
    rsi = t4;

    // 0x1413f2363: adc r10d, 0
    r10 = t5;

    // 0x1413f2367: shl r10, 0x22
    r10 = t6;

    // 0x1413f236b: or r10, rsi
    r10 = t7;

    // 0x1413f236e: mov rax, qword ptr [rbp - 0x38]
    rax = v3332;

    // 0x1413f2372: shr eax, 0x1f
    rax = t8;

    // 0x1413f2375: mov r8, r15
    r8 = v2807;

    // 0x1413f2378: sub r8, r10
    r8 = t9;

    // 0x1413f237b: sub r10, rdi
    r10 = t10;

    // 0x1413f237e: imul r8, rax
    r8 = t11;

    // 0x1413f2382: add r8, r10
    r8 = t12;

    // 0x1413f2392: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3319;

    // 0x1413f239c: mov r10, r15
    r10 = v4004;

    // 0x1413f23af: mov r14, r13
    r14 = v4002;

    // 0x1413f23c5: imul rbx, rax
    rbx = t13;

    // 0x1413f23c9: mov rcx, rax
    rcx = v3956;

    // 0x1413f23d0: add r10, rbx
    r10 = t14;

    // 0x1413f2401: mov r14, r15
    r14 = v4004;

    // 0x1413f2418: imul rdx, r9
    rdx = v4104;

    // 0x1413f2422: imul rax, rcx
    rax = t15;

    // 0x1413f2426: add rax, rdi
    rax = t16;

    // 0x1413f2429: mov rsi, r13
    rsi = v4002;

    // 0x1413f242f: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2792;

    // 0x1413f2439: add rax, rsi
    rax = t17;

    // 0x1413f243c: mov r14, qword ptr [rbp - 0x40]
    r14 = v3246;

    // 0x1413f2444: sub rax, rbx
    rax = v4212;

    // 0x1413f2451: add rsi, rax
    rsi = t18;

    // 0x1413f2457: add rdx, rbx
    rdx = v4244;

    // 0x1413f245e: add rdx, rsi
    rdx = v4252;

    // 0x1413f2483: mov r8, rsi
    r8 = v4276;

    // 0x1413f2497: mov rdi, qword ptr [rax + rdx]
    rdi = v3811;

    // 0x1413f24b8: imul r15, r9
    r15 = v4344;

    // 0x1413f24e9: sub rdx, rsi
    rdx = v4407;

    // 0x1413f24ef: add r10, rsi
    r10 = v4427;

    // 0x1413f24f6: add r10, rdx
    r10 = v4435;

    // 0x1413f24f9: mov rsi, rdi
    rsi = v4323;

    // 0x1413f24fc: mov rax, rdi
    rax = v4323;

    // 0x1413f250c: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3293;

    // 0x1413f2510: mov rdx, rdi
    rdx = v4468;

    // 0x1413f251a: mov rax, rsi
    rax = v4455;

    // 0x1413f251d: mov rcx, rsi
    rcx = v4455;

    // 0x1413f2530: mov r8, rdi
    r8 = v4468;

    // 0x1413f2542: add r8, rdx
    r8 = v4479;

    // 0x1413f2545: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3332;

    // 0x1413f2549: mov rax, rsi
    rax = v4547;

    // 0x1413f2556: and rax, rcx
    rax = t19;

    // 0x1413f2559: lea rdx, [r8 + rsi]
    rdx = v4547;

    // 0x1413f255d: and rdx, rcx
    rdx = t20;

    // 0x1413f2560: shr rsi, 0x27
    rsi = t21;

    // 0x1413f256b: adc r8d, esi
    r8 = t22;

    // 0x1413f256e: shl r8, 0x27
    r8 = t23;

    // 0x1413f2572: or r8, rdx
    r8 = t24;

    // 0x1413f2575: mov r12, r8
    r12 = v4607;

    // 0x1413f2582: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3425;

    // 0x1413f2586: mov rax, rcx
    rax = v4618;

    // 0x1413f258c: mov rdi, rax
    rdi = v4622;

    // 0x1413f2597: mov r13, qword ptr [rbp - 0x28]
    r13 = v2794;

    // 0x1413f25ae: mov rax, qword ptr [rbp - 0x70]
    rax = v3447;

    // 0x1413f25b5: mov rcx, rax
    rcx = v4664;

    // 0x1413f25ba: add rcx, rdi
    rcx = v4627;

    // 0x1413f25ec: mov rdi, rcx
    rdi = v4679;

    // 0x1413f25f8: mov rax, rcx
    rax = v4679;

    // 0x1413f262d: mov rsi, rcx
    rsi = v4679;

    // 0x1413f2669: mov r8, rax
    r8 = v4964;

    // 0x1413f267e: mov rsi, r13
    rsi = v4641;

    // 0x1413f2681: xor rsi, rdx
    rsi = v4982;

    // 0x1413f2688: mov rcx, rsi
    rcx = v4993;

    // 0x1413f268f: mov rdi, rsi
    rdi = v4993;

    // 0x1413f2699: or r8, rax
    r8 = v4971;

    // 0x1413f269c: mov rbx, r8
    rbx = v5022;

    // 0x1413f26b1: mov r11, rdi
    r11 = v5053;

    // 0x1413f26c2: mov r15, qword ptr [rbp - 0x20]
    r15 = v3399;

    // 0x1413f26c6: mov rsi, r15
    rsi = v5075;

    // 0x1413f26c9: xor rsi, rdx
    rsi = v5073;

    // 0x1413f26d0: mov rcx, rsi
    rcx = v5086;

    // 0x1413f26d7: mov r8, rsi
    r8 = v5086;

    // 0x1413f26eb: mov r9, r15
    r9 = v5075;

    // 0x1413f26ee: xor r9, rdi
    r9 = v5115;

    // 0x1413f26f5: mov rcx, r9
    rcx = v5126;

    // 0x1413f26fc: mov rax, r9
    rax = v5126;

    // 0x1413f2714: mov rdi, rbx
    rdi = v5029;

    // 0x1413f271e: sub rdi, r12
    rdi = t25;

    // 0x1413f2725: add rdi, r12
    rdi = v4614;

    // 0x1413f2735: imul rdx, qword ptr [rbp - 0x78]
    rdx = v5212;

    // 0x1413f275f: mov r9, r15
    r9 = v5075;

    // 0x1413f2762: xor r9, r8
    r9 = v5256;

    // 0x1413f2769: mov rcx, r9
    rcx = v5267;

    // 0x1413f2770: mov r11, r9
    r11 = v5267;

    // 0x1413f27ae: mov r8, r15
    r8 = v5075;

    // 0x1413f27b1: xor r8, rsi
    r8 = v5355;

    // 0x1413f27b8: mov rcx, r8
    rcx = v5366;

    // 0x1413f27bf: mov r9, r8
    r9 = v5366;

    // 0x1413f27f4: mov r8, rsi
    r8 = v5446;

    // 0x1413f2801: mov r9, r15
    r9 = v5075;

    // 0x1413f2804: xor r9, rsi
    r9 = v5450;

    // 0x1413f280b: mov rcx, r9
    rcx = v5461;

    // 0x1413f280e: mov r11, r9
    r11 = v5461;

    // 0x1413f2842: mov rcx, r9
    rcx = v5532;

    // 0x1413f2859: add rsi, rdx
    rsi = v5220;

    // 0x1413f2866: mov rdx, r13
    rdx = v4641;

    // 0x1413f2869: xor rdx, rax
    rdx = v5582;

    // 0x1413f2870: mov rcx, rdx
    rcx = v5593;

    // 0x1413f2877: mov rdi, rdx
    rdi = v5593;

    // 0x1413f288e: mov r9, r13
    r9 = v4641;

    // 0x1413f2891: xor r9, r8
    r9 = v5629;

    // 0x1413f2898: mov rcx, r9
    rcx = v5640;

    // 0x1413f289f: mov rdx, r9
    rdx = v5640;

    // 0x1413f28a6: shr rdx, cl
    rdx = v5655;

    // 0x1413f28c1: mov r8, r13
    r8 = v4641;

    // 0x1413f28c4: xor r8, rax
    r8 = v5691;

    // 0x1413f28cb: mov rcx, r8
    rcx = v5702;

    // 0x1413f28d2: mov r9, r8
    r9 = v5702;

    // 0x1413f2900: mov rax, qword ptr [rbp - 0x18]
    rax = v2796;

    // 0x1413f290e: mov r11, rax
    r11 = v5767;

    // 0x1413f2940: mov rdi, r13
    rdi = v4641;

    // 0x1413f2943: xor rdi, rax
    rdi = v5838;

    // 0x1413f294a: mov rcx, rdi
    rcx = v5849;

    // 0x1413f2951: mov r9, rdi
    r9 = v5849;

    // 0x1413f2981: mov rbx, rax
    rbx = v5930;

    // 0x1413f298e: xor r13, rax
    r13 = v5934;

    // 0x1413f2995: mov rcx, r13
    rcx = v5943;

    // 0x1413f299c: mov r9, r13
    r9 = v5943;

    // 0x1413f29a3: shr r9, cl
    r9 = v5958;

    // 0x1413f29c1: mov rcx, r9
    rcx = v6003;

    // 0x1413f29c7: sub rcx, r10
    rcx = v6023;

    // 0x1413f29de: mov r14, qword ptr [rbp - 0x58]
    r14 = v3856;

    // 0x1413f29e9: lea r11, [r9 + rsi]
    r11 = v5574;

    // 0x1413f2a05: add r11, rdi
    r11 = v6066;

    // 0x1413f2a12: mov r12, qword ptr [rbp - 0x30]
    r12 = v3306;

    // 0x1413f2a16: mov r13, r12
    r13 = v6105;

    // 0x1413f2a19: xor r13, r15
    r13 = t26;

    // 0x1413f2a1c: imul r13, r15
    r13 = t27;

    // 0x1413f2a20: mov rcx, r13
    rcx = v6116;

    // 0x1413f2a23: shr rcx, 0x3c
    rcx = t28;

    // 0x1413f2a27: mov rbx, r13
    rbx = v6116;

    // 0x1413f2a2a: shr rbx, 0x20
    rbx = t29;

    // 0x1413f2a2e: shr rbx, cl
    rbx = t30;

    // 0x1413f2a3e: xor rbx, r13
    rbx = t31;

    // 0x1413f2a41: imul rbx, r15
    rbx = t32;

    // 0x1413f2a4f: mov r13, r12
    r13 = v6105;

    // 0x1413f2a52: xor r13, r15
    r13 = t33;

    // 0x1413f2a55: imul r13, r15
    r13 = t34;

    // 0x1413f2a59: mov rcx, r13
    rcx = v6177;

    // 0x1413f2a5c: shr rcx, 0x3c
    rcx = t35;

    // 0x1413f2a60: mov r11, r13
    r11 = v6177;

    // 0x1413f2a63: shr r11, 0x20
    r11 = t36;

    // 0x1413f2a67: shr r11, cl
    r11 = t37;

    // 0x1413f2a6a: xor r11, r13
    r11 = t38;

    // 0x1413f2a6d: imul r11, r15
    r11 = t39;

    // 0x1413f2a71: xor rbx, r11
    rbx = t40;

    // 0x1413f2a7e: mov rax, r12
    rax = v6105;

    // 0x1413f2a81: xor rax, r15
    rax = t41;

    // 0x1413f2a84: imul rax, r15
    rax = t42;

    // 0x1413f2a88: mov rcx, rax
    rcx = v6235;

    // 0x1413f2a8b: shr rcx, 0x3c
    rcx = t43;

    // 0x1413f2a8f: mov r13, rax
    r13 = v6235;

    // 0x1413f2a92: shr r13, 0x20
    r13 = t44;

    // 0x1413f2a96: shr r13, cl
    r13 = t45;

    // 0x1413f2aa3: xor rcx, rbx
    rcx = t46;

    // 0x1413f2aa6: xor r13, rax
    r13 = t47;

    // 0x1413f2aa9: imul r13, r15
    r13 = t48;

    // 0x1413f2aad: xor r13, r11
    r13 = t49;

    // 0x1413f2aba: xor rbx, r13
    rbx = t50;

    // 0x1413f2abd: or rbx, rcx
    rbx = t51;

    // 0x1413f2aca: mov r15, r12
    r15 = v6105;

    // 0x1413f2acd: xor r15, rax
    r15 = t52;

    // 0x1413f2ad0: imul r15, rax
    r15 = t53;

    // 0x1413f2ad4: mov rcx, r15
    rcx = v6318;

    // 0x1413f2ad7: shr rcx, 0x3c
    rcx = t54;

    // 0x1413f2adb: mov r13, r15
    r13 = v6318;

    // 0x1413f2ade: shr r13, 0x20
    r13 = t55;

    // 0x1413f2ae2: shr r13, cl
    r13 = t56;

    // 0x1413f2ae5: xor r13, r15
    r13 = t57;

    // 0x1413f2ae8: imul r13, rax
    r13 = t58;

    // 0x1413f2aec: xor r13, r11
    r13 = t59;

    // 0x1413f2af9: xor rax, r13
    rax = t60;

    // 0x1413f2b0d: or rax, rbx
    rax = t61;

    // 0x1413f2b15: sete al
    rax = t62;

    // 0x1413f2b1b: mov r15, rax
    r15 = v6411;

    // 0x1413f2b28: mov rbx, r12
    rbx = v6105;

    // 0x1413f2b2b: xor rbx, rax
    rbx = t63;

    // 0x1413f2b2e: imul rbx, rax
    rbx = t64;

    // 0x1413f2b32: mov rcx, rbx
    rcx = v6431;

    // 0x1413f2b35: shr rcx, 0x3c
    rcx = t65;

    // 0x1413f2b39: mov r14, rbx
    r14 = v6431;

    // 0x1413f2b3c: shr r14, 0x20
    r14 = t66;

    // 0x1413f2b40: shr r14, cl
    r14 = t67;

    // 0x1413f2b43: xor r14, rbx
    r14 = t68;

    // 0x1413f2b46: imul r14, rax
    r14 = t69;

    // 0x1413f2b4a: xor r14, r11
    r14 = t70;

    // 0x1413f2b54: mov rax, r14
    rax = v6471;

    // 0x1413f2b57: sub rax, rsi
    rax = t71;

    // 0x1413f2b5a: sub rax, r10
    rax = v6491;

    // 0x1413f2b5d: sub rax, r8
    rax = v6499;

    // 0x1413f2b60: sub rax, rdi
    rax = v6507;

    // 0x1413f2b63: sub rax, rdx
    rax = v6515;

    // 0x1413f2b70: add rcx, rax
    rcx = t72;

    // 0x1413f2b7a: add rsi, r9
    rsi = v6541;

    // 0x1413f2b7d: add rsi, rdi
    rsi = v6549;

    // 0x1413f2b80: add rsi, rdx
    rsi = v6557;

    // 0x1413f2b94: mov r12, r15
    r12 = v6418;

    // 0x1413f2b97: add rax, rcx
    rax = v6575;

    // 0x1413f2ba8: mov rax, qword ptr [rbp - 0x80]
    rax = v3280;

    // 0x1413f2bac: imul rcx, rax
    rcx = t73;

    // 0x1413f2bba: imul rdx, rax
    rdx = t74;

    // 0x1413f2bbe: mov r8, qword ptr [rbp - 0x28]
    r8 = v2794;

    // 0x1413f2bc2: sub rax, r8
    rax = v6610;

    // 0x1413f2bc5: mov r14, qword ptr [rbp - 0x78]
    r14 = v3768;

    // 0x1413f2bc9: mov rdi, r14
    rdi = v6632;

    // 0x1413f2bcc: imul rdi, rax
    rdi = v6624;

    // 0x1413f2bde: add r8, rdi
    r8 = v6636;

    // 0x1413f2be1: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3319;

    // 0x1413f2be8: mov r9, r13
    r9 = v6657;

    // 0x1413f2beb: sub r9, r8
    r9 = t75;

    // 0x1413f2bee: add r9, rsi
    r9 = t76;

    // 0x1413f2bf1: sub rcx, r8
    rcx = t77;

    // 0x1413f2bf4: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5503;

    // 0x1413f2bf8: mov r10, rbx
    r10 = v6685;

    // 0x1413f2bff: sub r9, r10
    r9 = v6669;

    // 0x1413f2c0c: add r11, r9
    r11 = t78;

    // 0x1413f2c0f: mov r15, qword ptr [rbp - 0x48]
    r15 = v5786;

    // 0x1413f2c1b: sub rcx, rsi
    rcx = v6677;

    // 0x1413f2c1e: add rsi, r8
    rsi = v6649;

    // 0x1413f2c21: sub rdx, r8
    rdx = t79;

    // 0x1413f2c24: sub rdx, r10
    rdx = v6735;

    // 0x1413f2c27: add r10, rdi
    r10 = v6636;

    // 0x1413f2c2a: sub rax, r10
    rax = t80;

    // 0x1413f2c2d: sub rdx, r11
    rdx = v6743;

    // 0x1413f2c30: sub rax, r11
    rax = v6759;

    // 0x1413f2c33: mov r11, qword ptr [rbp - 0x40]
    r11 = v5974;

    // 0x1413f2c3b: add rsi, rcx
    rsi = v6727;

    // 0x1413f2c3e: sub rdx, rcx
    rdx = v6767;

    // 0x1413f2c41: sub rax, rcx
    rax = v6775;

    // 0x1413f2c44: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6078;

    // 0x1413f2c4c: add rsi, rdx
    rsi = v6789;

    // 0x1413f2c4f: sub rax, rdx
    rax = v6805;

    // 0x1413f2c52: mov rdx, r12
    rdx = v6587;

    // 0x1413f2c55: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6383;

    // 0x1413f2c59: or rdx, rdi
    rdx = v6837;

    // 0x1413f2c64: add rax, rsi
    rax = v6819;

    // 0x1413f2c67: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3293;

    // 0x1413f2c6b: mov r9, qword ptr [rbp - 0xe8]
    r9 = v4614;

    // 0x1413f2c72: sub rsi, r9
    rsi = t81;

    // 0x1413f2c75: mov rdx, rcx
    rdx = v6813;

    // 0x1413f2c78: or rdx, rdi
    rdx = v6837;

    // 0x1413f2c7b: mov rcx, r12
    rcx = v6587;

    // 0x1413f2c7e: or rcx, rdx
    rcx = v6883;

    // 0x1413f2c81: mov r10, r15
    r10 = v6711;

    // 0x1413f2c84: mov r8, r15
    r8 = v6711;

    // 0x1413f2c87: or r8, r14
    r8 = v6632;

    // 0x1413f2c8a: or r8, rcx
    r8 = v6903;

    // 0x1413f2c8d: or r8, r11
    r8 = v6910;

    // 0x1413f2c90: mov r15, r11
    r15 = v6783;

    // 0x1413f2c93: or r8, rbx
    r8 = v6917;

    // 0x1413f2c96: imul r8, rsi
    r8 = v6873;

    // 0x1413f2c9a: add r8, r9
    r8 = t82;

    // 0x1413f2cab: mov r14, qword ptr [rbp - 0x30]
    r14 = v3306;

    // 0x1413f2caf: imul rdi, r14
    rdi = t83;

    // 0x1413f2cb3: mov r9, qword ptr [rbp - 0xd0]
    r9 = v5912;

    // 0x1413f2cc1: mov r11, qword ptr [rbp - 0xb8]
    r11 = v2904;

    // 0x1413f2cc8: mov rbx, qword ptr [rbp - 0x58]
    rbx = v6589;

    // 0x1413f2cd7: setne al
    rax = t84;

    // 0x1413f2cf9: or al, bl
    rax = t84;

    // 0x1413f2d01: or rdx, rax
    rdx = v7041;

    // 0x1413f2d04: imul rdx, r14
    rdx = v6949;

    // 0x1413f2d12: imul r8, rdx
    r8 = t85;

    // 0x1413f2d16: add r8, rdi
    r8 = t86;

    // 0x1413f2d19: imul rdx, rsi
    rdx = t87;

    // 0x1413f2d27: imul rsi, r14
    rsi = t88;

    // 0x1413f2d2b: mov rdi, r14
    rdi = v6949;

    // 0x1413f2d2e: add rdx, rsi
    rdx = t89;

    // 0x1413f2d31: mov r14, r12
    r14 = v6587;

    // 0x1413f2d38: add rdx, r8
    rdx = v7065;

    // 0x1413f2d3f: or rcx, rax
    rcx = v7041;

    // 0x1413f2d4c: imul rax, rcx
    rax = v7125;

    // 0x1413f2d5d: imul rcx, r13
    rcx = v6657;

    // 0x1413f2d61: mov r9, r13
    r9 = v6657;

    // 0x1413f2d6b: mov r13, r11
    r13 = v6964;

    // 0x1413f2d7d: or rcx, r15
    rcx = v7173;

    // 0x1413f2d80: mov r15, qword ptr [rbp - 0x28]
    r15 = v2794;

    // 0x1413f2d84: mov rax, r15
    rax = v7187;

    // 0x1413f2d87: mov r8, qword ptr [rbp - 0xf0]
    r8 = v5022;

    // 0x1413f2d91: imul rcx, rax
    rcx = v7193;

    // 0x1413f2d9f: mov r12, qword ptr [rbp - 0x18]
    r12 = v2796;

    // 0x1413f2dc0: mov rcx, rdx
    rcx = v7234;

    // 0x1413f2dc3: mov r10, qword ptr [rbp - 0x20]
    r10 = v6078;

    // 0x1413f2dcb: add rsi, rcx
    rsi = v7256;

    // 0x1413f2dce: sub rax, rcx
    rax = v7244;

    // 0x1413f2dd1: sub rdx, rcx
    rdx = v7234;

    // 0x1413f2dd4: mov r8, qword ptr [rbp - 0x10]
    r8 = v6383;

    // 0x1413f2ddc: add rsi, rax
    rsi = v7286;

    // 0x1413f2ddf: sub rdx, rax
    rdx = v7276;

    // 0x1413f2de6: add rdx, rsi
    rdx = v7290;

    // 0x1413f2df0: mov rax, rdi
    rax = v7083;

    // 0x1413f2df3: add rax, 0x1000
    rax = t90;

    // 0x1413f2e03: and rax, rcx
    rax = t91;

    // 0x1413f2e0d: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3895;

    // 0x1413f2e14: adc esi, 0
    rsi = t92;

    // 0x1413f2e17: shl rsi, 0x22
    rsi = t93;

    // 0x1413f2e1b: or rsi, rax
    rsi = t94;

    // 0x1413f2e28: imul rax, rsi
    rax = t95;

    // 0x1413f2e2c: add rax, qword ptr [rbp - 0x38]
    rax = t96;

    // 0x1413f2e43: imul rax, rcx
    rax = v7387;

    // 0x1413f2e51: imul rcx, rsi
    rcx = t97;

    // 0x1413f2e5f: imul rdx, rsi
    rdx = t98;

    // 0x1413f2e63: add rcx, rax
    rcx = t99;

    // 0x1413f2e66: sub rdx, rax
    rdx = t100;

    // 0x1413f2e74: add rdx, rcx
    rdx = v7440;

    // 0x1413f2e7e: mov rax, qword ptr [rbp - 0x68]
    rax = v3956;

    // 0x1413f2e82: xor al, 1
    rax = t101;

    // 0x1413f2e84: or al, bl
    rax = t102;

    // 0x1413f2e86: mov rcx, rax
    rcx = v7499;

    // 0x1413f2e8e: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3345;

    // 0x1413f2e95: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4455;

    // 0x1413f2e9c: sub rcx, rdi
    rcx = v7519;

    // 0x1413f2ead: mov r8, rcx
    r8 = v7549;

    // 0x1413f2eba: mov rsi, r15
    rsi = v7187;

    // 0x1413f2ebd: xor rsi, rdx
    rsi = v7555;

    // 0x1413f2ec4: mov rcx, rsi
    rcx = v7566;

    // 0x1413f2ecb: mov rax, rsi
    rax = v7566;

    // 0x1413f2ed5: add r8, rdi
    r8 = v7517;

    // 0x1413f2ef0: mov rsi, r15
    rsi = v7187;

    // 0x1413f2ef3: xor rsi, rdx
    rsi = v7625;

    // 0x1413f2efa: mov rcx, rsi
    rcx = v7636;

    // 0x1413f2efd: mov rdi, rsi
    rdi = v7636;

    // 0x1413f2f2f: mov r14, r9
    r14 = v7145;

    // 0x1413f2f32: mov rax, r9
    rax = v7145;

    // 0x1413f2f56: mov rsi, r14
    rsi = v7702;

    // 0x1413f2f7b: mov rax, r12
    rax = v7207;

    // 0x1413f2f82: mov rcx, rax
    rcx = v7794;

    // 0x1413f2f85: mov r12, qword ptr [rbp - 0x90]
    r12 = v3384;

    // 0x1413f2f8c: mov rax, r12
    rax = v7804;

    // 0x1413f2f8f: and rax, 0xffffffffffffff00
    rax = t103;

    // 0x1413f2f98: or rcx, rax
    rcx = t104;

    // 0x1413f2fa5: imul r15, r12
    r15 = t105;

    // 0x1413f2fa9: sub r12, rcx
    r12 = t106;

    // 0x1413f2fac: mov rax, r12
    rax = v7830;

    // 0x1413f2faf: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3768;

    // 0x1413f2fb3: imul rax, rbx
    rax = v7838;

    // 0x1413f2fb7: add rcx, rax
    rcx = t107;

    // 0x1413f2fbe: sub r15, rcx
    r15 = t108;

    // 0x1413f2fc1: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5503;

    // 0x1413f2fc5: mov r13, rcx
    r13 = v7873;

    // 0x1413f2fcc: add rax, r13
    rax = v7842;

    // 0x1413f2fcf: sub r12, rax
    r12 = t109;

    // 0x1413f2fd2: mov rax, r12
    rax = v7889;

    // 0x1413f2fd5: mov r8, qword ptr [rbp - 0x48]
    r8 = v5786;

    // 0x1413f2fe1: add rax, r13
    rax = v7877;

    // 0x1413f2fe4: sub r15, rax
    r15 = v7865;

    // 0x1413f2fe7: mov rax, qword ptr [rbp - 0x70]
    rax = v5053;

    // 0x1413f2feb: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5532;

    // 0x1413f300a: lea rdx, [rax + rsi]
    rdx = v7932;

    // 0x1413f3012: mov rax, qword ptr [rbp - 0x100]
    rax = v6003;

    // 0x1413f3029: mov rax, qword ptr [rbp - 0x40]
    rax = v5974;

    // 0x1413f3043: imul rdx, rbx
    rdx = v8023;

    // 0x1413f3060: sub rdx, rsi
    rdx = v8025;

    // 0x1413f3074: sub rdx, r11
    rdx = v8048;

    // 0x1413f3086: or rax, r8
    rax = v7899;

    // 0x1413f3089: or rax, rcx
    rax = v7873;

    // 0x1413f308c: mov rsi, r9
    rsi = v7726;

    // 0x1413f30a2: imul rdi, rbx
    rdi = v8129;

    // 0x1413f30a9: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3358;

    // 0x1413f30b0: sub rcx, rsi
    rcx = t110;

    // 0x1413f30b3: sub rcx, r14
    rcx = t111;

    // 0x1413f30b6: add rcx, r8
    rcx = t112;

    // 0x1413f30ce: sub r8, rax
    r8 = v8185;

    // 0x1413f30ef: mov r14, qword ptr [rbp - 0x20]
    r14 = v6078;

    // 0x1413f30f7: sub rcx, rax
    rcx = v8167;

    // 0x1413f30fa: sub rcx, rbx
    rcx = v8231;

    // 0x1413f3102: sub r8, rax
    r8 = v8217;

    // 0x1413f3105: sub r8, rbx
    r8 = v8251;

    // 0x1413f3108: sub r8, rcx
    r8 = v8259;

    // 0x1413f310b: mov rsi, rcx
    rsi = v8247;

    // 0x1413f311e: add rdi, rax
    rdi = v8287;

    // 0x1413f3121: add rdi, rbx
    rdi = v8295;

    // 0x1413f3124: add rdi, rsi
    rdi = v8303;

    // 0x1413f3134: mov r8, qword ptr [rbp - 0xd8]
    r8 = v7093;

    // 0x1413f313f: add rax, rcx
    rax = v8321;

    // 0x1413f3142: mov r9, qword ptr [rbp - 0xb8]
    r9 = v2904;

    // 0x1413f3150: mov rax, qword ptr [rbp - 0x140]
    rax = v3371;

    // 0x1413f3157: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4306;

    // 0x1413f315e: sub rcx, rax
    rcx = v8358;

    // 0x1413f3166: add rcx, rax
    rcx = v8356;

    // 0x1413f3170: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7901;

    // 0x1413f3174: sub r12, rdi
    r12 = v7889;

    // 0x1413f3177: sub r12, r15
    r12 = v8393;

    // 0x1413f317a: mov rax, qword ptr [rbp - 0x130]
    rax = v4278;

    // 0x1413f3181: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7846;

    // 0x1413f3185: sub rax, rsi
    rax = t113;

    // 0x1413f3188: sub rax, rdi
    rax = v8413;

    // 0x1413f318b: sub rax, r13
    rax = v8421;

    // 0x1413f318e: sub rax, r15
    rax = v8429;

    // 0x1413f3191: mov rcx, r14
    rcx = v8225;

    // 0x1413f3198: sub r12, rax
    r12 = v8401;

    // 0x1413f31a0: add r13, rsi
    r13 = v8411;

    // 0x1413f31a3: add r13, rdi
    r13 = v8463;

    // 0x1413f31a6: add r13, r15
    r13 = v8471;

    // 0x1413f31a9: add r13, rax
    r13 = v8479;

    // 0x1413f31ac: add r13, r12
    r13 = v8487;

    // 0x1413f31b6: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7969;

    // 0x1413f31ba: mov r14, qword ptr [rbp - 0x60]
    r14 = v8008;

    // 0x1413f31be: add rsi, r14
    rsi = v8514;

    // 0x1413f31d2: mov r15, rcx
    r15 = v8445;

    // 0x1413f31d5: lea rcx, [rsi + rax]
    rcx = v8518;

    // 0x1413f31d9: mov rdi, rsi
    rdi = v8518;

    // 0x1413f31e9: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v6471;

    // 0x1413f31f0: sub rcx, rdi
    rcx = t114;

    // 0x1413f31f3: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6383;

    // 0x1413f31fb: sub rcx, rax
    rcx = v8558;

    // 0x1413f31fe: sub rcx, rsi
    rcx = v8572;

    // 0x1413f3201: mov rdi, rcx
    rdi = v8580;

    // 0x1413f320e: add rcx, rdi
    rcx = t115;

    // 0x1413f3211: mov rdi, qword ptr [rbp - 0x70]
    rdi = v5053;

    // 0x1413f321c: add rdi, qword ptr [rbp - 0x28]
    rdi = v8602;

    // 0x1413f3220: add rdi, r14
    rdi = v8610;

    // 0x1413f3223: add rdi, rax
    rdi = v8618;

    // 0x1413f3226: add rdi, rsi
    rdi = v8626;

    // 0x1413f3236: mov rdi, r8
    rdi = v8329;

    // 0x1413f323d: add rax, rcx
    rax = v8644;

    // 0x1413f3251: imul rcx, qword ptr [rbp - 0x78]
    rcx = v8677;

    // 0x1413f3256: mov r8, qword ptr [rbp - 0x88]
    r8 = v8080;

    // 0x1413f325d: sub rdx, r8
    rdx = v8070;

    // 0x1413f3271: sub rdx, rax
    rdx = v8685;

    // 0x1413f327b: sub rdx, r10
    rdx = v8707;

    // 0x1413f3296: add rcx, qword ptr [rbp - 0x90]
    rcx = v8749;

    // 0x1413f329d: add rcx, r11
    rcx = v8757;

    // 0x1413f32a0: add rcx, r8
    rcx = v8765;

    // 0x1413f32a3: add rcx, rax
    rcx = v8773;

    // 0x1413f32a6: add rcx, r10
    rcx = v8781;

    // 0x1413f32a9: add rcx, rsi
    rcx = v8789;

    // 0x1413f32bd: mov r12, r9
    r12 = v8343;

    // 0x1413f32c7: pop rbp
    rbp = v2057;

    // 0x142315df1: mov rbp, rsp
    rbp = v8838;

    // 0x142315dfb: mov rax, qword ptr [r12]
    rax = v6966;

    // 0x142315e06: mov r15, qword ptr [r12 + 0x198]
    r15 = v8658;

    // 0x142315e40: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x142315e4f: mov rax, rcx
    rax = v8919;

    // 0x142315e55: mov rsi, rax
    rsi = v8923;

    // 0x142315e6f: add r9, rdi
    r9 = v8955;

    // 0x142315e8f: mov r10, r8
    r10 = v8990;

    // 0x142315ea5: mov rax, qword ptr [r12 + 8]
    rax = v6861;

    // 0x142315eb8: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x142315ec1: mov rsi, qword ptr [r12 + 0x50]
    rsi = v7099;

    // 0x142315ecd: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x142315ed5: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v7141;

    // 0x142315edd: mov r11, qword ptr [r12 + 0xe8]
    r11 = v2051;

    // 0x142315eec: mov rax, qword ptr [r12 + 0xf0]
    rax = v7310;

    // 0x142315ef8: mov r11, qword ptr [r12 + 0x100]
    r11 = v7471;

    // 0x142315f04: mov r11, qword ptr [r12 + 0x120]
    r11 = v8335;

    // 0x142315f13: mov r11, qword ptr [r12 + 0x150]
    r11 = v2403;

    // 0x142315f22: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x142315f2e: mov r11, qword ptr [r12 + 0x170]
    r11 = v8495;

    // 0x142315f5c: mov r11, rsi
    r11 = v9075;

    // 0x142315f68: sub r11, r10
    r11 = v9210;

    // 0x142315f8e: sub r8, r10
    r8 = v8990;

    // 0x142315f9b: add rdi, r10
    rdi = v9267;

    // 0x142315f9e: sub r8, r9
    r8 = v9259;

    // 0x142315fa1: add rdi, r9
    rdi = v9286;

    // 0x142315fac: add rdi, r8
    rdi = v9302;

    // 0x142315ff2: add rdi, r8
    rdi = v9350;

    // 0x142316019: sub rcx, r9
    rcx = v9427;

    // 0x14231602f: add rdi, r9
    rdi = v9461;

    // 0x142316036: add rdi, r8
    rdi = v9469;

    // 0x142316077: sub rsi, r8
    rsi = v9538;

    // 0x14231608a: add rcx, r8
    rcx = v9564;

    // 0x14231609e: mov r12, rdx
    r12 = v9034;

    // 0x1423160a1: add rsi, r9
    rsi = v9582;

    // 0x1423160bc: mov rsi, r13
    rsi = v9073;

    // 0x1423160bf: xor rsi, r8
    rsi = t116;

    // 0x1423160c2: imul rsi, r8
    rsi = t117;

    // 0x1423160c6: mov rcx, rsi
    rcx = v9628;

    // 0x1423160c9: shr rcx, 0x3c
    rcx = t118;

    // 0x1423160cd: mov rdi, rsi
    rdi = v9628;

    // 0x1423160d0: shr rdi, 0x20
    rdi = t119;

    // 0x1423160d4: shr rdi, cl
    rdi = t120;

    // 0x1423160d7: xor rdi, rsi
    rdi = t121;

    // 0x1423160e4: mov r10, r13
    r10 = v9073;

    // 0x1423160e7: xor r10, r9
    r10 = t122;

    // 0x1423160ea: imul r10, r9
    r10 = t123;

    // 0x1423160ee: mov rcx, r10
    rcx = v9675;

    // 0x1423160f1: shr rcx, 0x3c
    rcx = t124;

    // 0x1423160f5: mov rsi, r10
    rsi = v9675;

    // 0x1423160f8: shr rsi, 0x20
    rsi = t125;

    // 0x1423160fc: shr rsi, cl
    rsi = t126;

    // 0x1423160ff: imul rdi, r8
    rdi = t127;

    // 0x142316103: xor rsi, r10
    rsi = t128;

    // 0x142316106: imul rsi, r9
    rsi = t129;

    // 0x14231610a: xor rdi, rsi
    rdi = t130;

    // 0x142316117: mov r10, r13
    r10 = v9073;

    // 0x14231611a: xor r10, r9
    r10 = t131;

    // 0x14231611d: imul r10, r9
    r10 = t132;

    // 0x142316121: mov rcx, r10
    rcx = v9737;

    // 0x142316124: shr rcx, 0x3c
    rcx = t133;

    // 0x142316128: mov r11, r10
    r11 = v9737;

    // 0x14231612b: shr r11, 0x20
    r11 = t134;

    // 0x14231612f: shr r11, cl
    r11 = t135;

    // 0x14231613c: add r8, rdi
    r8 = t136;

    // 0x14231613f: xor r11, r10
    r11 = t137;

    // 0x142316142: imul r11, r9
    r11 = t138;

    // 0x142316146: xor r11, rsi
    r11 = t139;

    // 0x142316153: xor r9, r11
    r9 = t140;

    // 0x142316160: mov r10, r13
    r10 = v9073;

    // 0x142316163: xor r10, rdi
    r10 = t141;

    // 0x142316166: imul r10, rdi
    r10 = t142;

    // 0x14231616a: mov rcx, r10
    rcx = v9814;

    // 0x14231616d: shr rcx, 0x3c
    rcx = t143;

    // 0x142316171: mov r11, r10
    r11 = v9814;

    // 0x142316174: shr r11, 0x20
    r11 = t144;

    // 0x142316178: shr r11, cl
    r11 = t145;

    // 0x14231617b: xor r11, r10
    r11 = t146;

    // 0x14231617e: imul r11, rdi
    r11 = t147;

    // 0x142316182: xor r11, rsi
    r11 = t148;

    // 0x14231618f: xor rcx, r11
    rcx = t149;

    // 0x142316194: or rcx, r9
    rcx = t150;

    // 0x142316197: sete dil
    rdi = t151;

    // 0x1423161a5: mov r10, r13
    r10 = v9073;

    // 0x1423161a8: xor r10, r9
    r10 = t152;

    // 0x1423161ab: imul r10, r9
    r10 = t153;

    // 0x1423161af: mov rcx, r10
    rcx = v9897;

    // 0x1423161b2: shr rcx, 0x3c
    rcx = t154;

    // 0x1423161b6: mov r11, r10
    r11 = v9897;

    // 0x1423161b9: shr r11, 0x20
    r11 = t155;

    // 0x1423161bd: shr r11, cl
    r11 = t156;

    // 0x1423161c0: xor r11, r10
    r11 = t157;

    // 0x1423161c3: imul r11, r9
    r11 = t158;

    // 0x1423161c7: xor r11, rsi
    r11 = t159;

    // 0x1423161dc: sete dl
    rdx = t160;

    // 0x1423161df: and edx, edi
    rdx = t161;

    // 0x1423161ef: mov rbx, qword ptr [rbp - 0x78]
    rbx = v9142;

    // 0x1423161f3: mov r9, rbx
    r9 = v9979;

    // 0x1423161f6: xor r9, rdi
    r9 = t162;

    // 0x1423161f9: imul r9, rdi
    r9 = t163;

    // 0x1423161fd: mov rcx, r9
    rcx = v9990;

    // 0x142316200: shr rcx, 0x3c
    rcx = t164;

    // 0x142316204: mov rsi, r9
    rsi = v9990;

    // 0x142316207: shr rsi, 0x20
    rsi = t165;

    // 0x14231620b: shr rsi, cl
    rsi = t166;

    // 0x14231620e: xor rsi, r9
    rsi = t167;

    // 0x14231621b: mov r11, rbx
    r11 = v9979;

    // 0x14231621e: xor r11, r10
    r11 = t168;

    // 0x142316221: imul r11, r10
    r11 = t169;

    // 0x142316225: mov rcx, r11
    rcx = v10037;

    // 0x142316228: shr rcx, 0x3c
    rcx = t170;

    // 0x14231622c: mov r9, r11
    r9 = v10037;

    // 0x14231622f: shr r9, 0x20
    r9 = t171;

    // 0x142316233: shr r9, cl
    r9 = t172;

    // 0x142316236: imul rsi, rdi
    rsi = t173;

    // 0x14231623a: xor r9, r11
    r9 = t174;

    // 0x14231623d: imul r9, r10
    r9 = t175;

    // 0x142316241: xor r9, rsi
    r9 = t176;

    // 0x14231624e: mov r10, rbx
    r10 = v9979;

    // 0x142316251: mov rax, rbx
    rax = v9979;

    // 0x142316254: xor r10, rdi
    r10 = t177;

    // 0x142316257: imul r10, rdi
    r10 = t178;

    // 0x14231625b: mov rcx, r10
    rcx = v10101;

    // 0x14231625e: shr rcx, 0x3c
    rcx = t179;

    // 0x142316262: mov r11, r10
    r11 = v10101;

    // 0x142316265: shr r11, 0x20
    r11 = t180;

    // 0x142316269: shr r11, cl
    r11 = t181;

    // 0x142316276: xor rcx, r9
    rcx = t182;

    // 0x142316279: mov r9, rcx
    r9 = v10132;

    // 0x142316283: xor r11, r10
    r11 = t183;

    // 0x142316286: imul r11, rdi
    r11 = t184;

    // 0x14231628a: xor r11, rsi
    r11 = t185;

    // 0x142316297: xor r10, r11
    r10 = t186;

    // 0x1423162a1: imul r8, rdx
    r8 = t187;

    // 0x1423162bd: sub rdi, r8
    rdi = t188;

    // 0x1423162c4: mov rcx, r9
    rcx = v10139;

    // 0x1423162c7: or rcx, r10
    rcx = t189;

    // 0x1423162ca: sete bl
    rbx = t190;

    // 0x1423162d7: mov r10, rax
    r10 = v10092;

    // 0x1423162da: xor r10, r9
    r10 = t191;

    // 0x1423162dd: imul r10, r9
    r10 = t192;

    // 0x1423162e1: mov rcx, r10
    rcx = v10261;

    // 0x1423162e4: shr rcx, 0x3c
    rcx = t193;

    // 0x1423162e8: mov r11, r10
    r11 = v10261;

    // 0x1423162eb: shr r11, 0x20
    r11 = t194;

    // 0x1423162ef: shr r11, cl
    r11 = t195;

    // 0x1423162f2: xor r11, r10
    r11 = t196;

    // 0x1423162f5: imul r11, r9
    r11 = t197;

    // 0x1423162fc: xor r11, rsi
    r11 = t198;

    // 0x14231630b: xor rdx, r11
    rdx = t199;

    // 0x142316315: sete cl
    rcx = t200;

    // 0x142316318: mov rdx, rcx
    rdx = v10342;

    // 0x142316325: mov r10, rax
    r10 = v10092;

    // 0x142316328: xor r10, r9
    r10 = t201;

    // 0x14231632b: imul r10, r9
    r10 = t202;

    // 0x14231632f: mov rcx, r10
    rcx = v10357;

    // 0x142316332: shr rcx, 0x3c
    rcx = t203;

    // 0x142316336: mov rbx, r10
    rbx = v10357;

    // 0x142316339: shr rbx, 0x20
    rbx = t204;

    // 0x14231633d: shr rbx, cl
    rbx = t205;

    // 0x14231634a: xor rbx, r10
    rbx = t206;

    // 0x14231634d: imul rbx, r9
    rbx = t207;

    // 0x142316351: xor rbx, rsi
    rbx = t208;

    // 0x14231635b: add rdi, r8
    rdi = v10190;

    // 0x14231635e: mov rcx, rbx
    rcx = v10417;

    // 0x142316361: sub rcx, rdi
    rcx = t209;

    // 0x14231636e: add rbx, rcx
    rbx = t210;

    // 0x142316375: add rbx, rdi
    rbx = v10435;

    // 0x142316382: mov rdx, qword ptr [rbp - 0x70]
    rdx = v9090;

    // 0x142316386: mov r8, rdx
    r8 = v10477;

    // 0x142316389: xor r8, rdi
    r8 = v10475;

    // 0x142316390: mov rcx, r8
    rcx = v10488;

    // 0x142316397: mov rsi, r8
    rsi = v10488;

    // 0x1423163a1: mov r9, rdx
    r9 = v10477;

    // 0x1423163a4: mov rax, rdx
    rax = v10477;

    // 0x1423163b1: xor r9, r10
    r9 = v10521;

    // 0x1423163b8: mov rcx, r9
    rcx = v10530;

    // 0x1423163bf: mov rdx, r9
    rdx = v10530;

    // 0x1423163e7: mov rsi, rax
    rsi = v10519;

    // 0x1423163f4: xor rsi, r8
    rsi = v10599;

    // 0x1423163fb: mov rcx, rsi
    rcx = v10608;

    // 0x142316402: mov r9, rsi
    r9 = v10608;

    // 0x142316409: shr r9, cl
    r9 = v10623;

    // 0x142316426: mov r14, r12
    r14 = v9594;

    // 0x142316436: sub r12, rbx
    r12 = t211;

    // 0x14231644c: mov r8, rax
    r8 = v10519;

    // 0x14231644f: mov r11, rax
    r11 = v10519;

    // 0x14231645c: xor r8, r9
    r8 = v10715;

    // 0x142316463: mov rcx, r8
    rcx = v10724;

    // 0x14231646a: mov r10, r8
    r10 = v10724;

    // 0x142316493: mov rsi, rcx
    rsi = v10795;

    // 0x142316496: mov rax, r11
    rax = v10713;

    // 0x1423164a3: xor rax, r8
    rax = v10801;

    // 0x1423164aa: mov rcx, rax
    rcx = v10810;

    // 0x1423164b1: mov r9, rax
    r9 = v10810;

    // 0x1423164c1: mov r10, rsi
    r10 = v10841;

    // 0x1423164d9: mov rdx, r9
    rdx = v10872;

    // 0x1423164dc: sub rdx, rbx
    rdx = t212;

    // 0x1423164df: sub rdx, r12
    rdx = v10892;

    // 0x1423164ec: mov r8, r13
    r8 = v9073;

    // 0x1423164ef: xor r8, rdi
    r8 = t213;

    // 0x1423164f2: imul r8, rdi
    r8 = t214;

    // 0x1423164f6: mov rcx, r8
    rcx = v10919;

    // 0x1423164f9: shr rcx, 0x3c
    rcx = t215;

    // 0x1423164fd: mov r15, r8
    r15 = v10919;

    // 0x142316500: shr r15, 0x20
    r15 = t216;

    // 0x142316504: shr r15, cl
    r15 = t217;

    // 0x142316511: add rsi, rdx
    rsi = t218;

    // 0x142316514: xor r15, r8
    r15 = t219;

    // 0x142316517: imul r15, rdi
    r15 = t220;

    // 0x142316525: mov r8, r13
    r8 = v9073;

    // 0x142316528: xor r8, rdi
    r8 = t221;

    // 0x14231652b: imul r8, rdi
    r8 = t222;

    // 0x14231652f: mov rcx, r8
    rcx = v10980;

    // 0x142316532: shr rcx, 0x3c
    rcx = t223;

    // 0x142316536: mov rdx, r8
    rdx = v10980;

    // 0x142316539: shr rdx, 0x20
    rdx = t224;

    // 0x14231653d: shr rdx, cl
    rdx = t225;

    // 0x142316540: xor rdx, r8
    rdx = t226;

    // 0x142316543: imul rdx, rdi
    rdx = t227;

    // 0x142316547: xor rdx, r15
    rdx = t228;

    // 0x142316554: mov r8, r13
    r8 = v9073;

    // 0x142316557: xor r8, rdi
    r8 = t229;

    // 0x14231655a: imul r8, rdi
    r8 = t230;

    // 0x14231655e: mov rcx, r8
    rcx = v11038;

    // 0x142316561: shr rcx, 0x3c
    rcx = t231;

    // 0x142316565: mov r9, r8
    r9 = v11038;

    // 0x142316568: shr r9, 0x20
    r9 = t232;

    // 0x14231656c: shr r9, cl
    r9 = t233;

    // 0x142316579: xor rcx, rdx
    rcx = t234;

    // 0x14231657c: xor r9, r8
    r9 = t235;

    // 0x14231657f: imul r9, rdi
    r9 = t236;

    // 0x142316583: xor r9, r15
    r9 = t237;

    // 0x142316590: xor r8, r9
    r8 = t238;

    // 0x142316593: or r8, rcx
    r8 = t239;

    // 0x1423165a0: mov rdi, r13
    rdi = v9073;

    // 0x1423165a3: xor rdi, rdx
    rdi = t240;

    // 0x1423165a6: imul rdi, rdx
    rdi = t241;

    // 0x1423165aa: mov rcx, rdi
    rcx = v11121;

    // 0x1423165ad: shr rcx, 0x3c
    rcx = t242;

    // 0x1423165b1: mov r9, rdi
    r9 = v11121;

    // 0x1423165b4: shr r9, 0x20
    r9 = t243;

    // 0x1423165b8: shr r9, cl
    r9 = t244;

    // 0x1423165bb: xor r9, rdi
    r9 = t245;

    // 0x1423165be: imul r9, rdx
    r9 = t246;

    // 0x1423165c2: xor r9, r15
    r9 = t247;

    // 0x1423165cf: xor rcx, r9
    rcx = t248;

    // 0x1423165d6: mov r11, qword ptr [rbp - 8]
    r11 = v9257;

    // 0x1423165dd: mov r10, qword ptr [rbp - 0x20]
    r10 = v8873;

    // 0x1423165e8: add rdx, rbx
    rdx = v10467;

    // 0x1423165f5: sub rdi, rdx
    rdi = t249;

    // 0x142316607: or rcx, r8
    rcx = t250;

    // 0x14231660a: sete r9b
    r9 = t251;

    // 0x14231660e: mov r14, r9
    r14 = v11245;

    // 0x14231661b: mov rax, r13
    rax = v9073;

    // 0x14231661e: xor rax, r8
    rax = t252;

    // 0x142316621: imul rax, r8
    rax = t253;

    // 0x142316625: mov rcx, rax
    rcx = v11260;

    // 0x142316628: shr rcx, 0x3c
    rcx = t254;

    // 0x14231662c: mov r9, rax
    r9 = v11260;

    // 0x14231662f: shr r9, 0x20
    r9 = t255;

    // 0x142316633: shr r9, cl
    r9 = t256;

    // 0x14231663d: xor r9, rax
    r9 = t257;

    // 0x142316640: imul r9, r8
    r9 = t258;

    // 0x142316644: xor r9, r15
    r9 = t259;

    // 0x14231664e: sub r9, rbx
    r9 = t260;

    // 0x142316651: sub r9, r12
    r9 = v11336;

    // 0x142316654: sub r9, rsi
    r9 = v11344;

    // 0x142316657: sub r9, rdi
    r9 = v11352;

    // 0x142316664: add rax, r9
    rax = t261;

    // 0x142316667: add rdx, qword ptr [rbp - 0x88]
    rdx = t262;

    // 0x14231666e: add rdx, rdi
    rdx = v11378;

    // 0x14231667b: add rcx, rdx
    rcx = t263;

    // 0x142316682: add rcx, rax
    rcx = v11396;

    // 0x142316693: and rax, r13
    rax = t264;

    // 0x142316696: add rax, rax
    rax = t265;

    // 0x1423166a3: add rdx, r13
    rdx = t266;

    // 0x1423166a6: mov rsi, rdx
    rsi = v11446;

    // 0x1423166a9: sub rdx, rax
    rdx = t267;

    // 0x1423166b5: mov r15, qword ptr [rbp - 0x80]
    r15 = v9170;

    // 0x1423166bc: mov r14, qword ptr [rbp - 0x28]
    r14 = v9021;

    // 0x1423166c0: sub r14, r15
    r14 = v11490;

    // 0x1423166c3: mov rcx, r14
    rcx = v11492;

    // 0x1423166c6: mov r10, qword ptr [rbp - 0x60]
    r10 = v9959;

    // 0x1423166ca: imul rcx, r10
    rcx = t268;

    // 0x1423166ce: add r15, rcx
    r15 = v11504;

    // 0x1423166d1: mov r11, qword ptr [rbp - 0x48]
    r11 = v10388;

    // 0x1423166d5: mov rax, r11
    rax = v11516;

    // 0x1423166d8: mov rbx, qword ptr [rbp - 0x58]
    rbx = v10207;

    // 0x1423166dc: or rax, rbx
    rax = v11520;

    // 0x1423166df: mov r12, rax
    r12 = v11522;

    // 0x1423166f3: mov r8, r13
    r8 = v9073;

    // 0x1423166f6: and r8, rdi
    r8 = t269;

    // 0x1423166f9: and rsi, rdi
    rsi = t270;

    // 0x1423166fc: mov rax, r13
    rax = v9073;

    // 0x1423166ff: shr rax, 0x26
    rax = t271;

    // 0x142316703: mov r9, r13
    r9 = v9073;

    // 0x142316706: shr r9, 0x25
    r9 = t272;

    // 0x14231670a: and r9d, 0xf5d8f7
    r9 = t273;

    // 0x142316714: adc eax, 0
    rax = t274;

    // 0x142316717: and rdx, rdi
    rdx = t275;

    // 0x14231671d: sbb eax, r9d
    rax = t276;

    // 0x142316720: add eax, 0x27aec7b
    rax = t277;

    // 0x142316725: shl rax, 0x26
    rax = t278;

    // 0x142316729: or rax, rdx
    rax = t279;

    // 0x14231672c: mov rdx, rax
    rdx = v11643;

    // 0x14231672f: sub rdx, r15
    rdx = t280;

    // 0x142316736: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9103;

    // 0x14231673a: sub rsi, r15
    rsi = t281;

    // 0x14231673d: add r15, rdx
    r15 = v11508;

    // 0x142316740: sub rsi, rdx
    rsi = v11666;

    // 0x142316743: add rdx, rcx
    rdx = v11504;

    // 0x142316746: sub r14, rdx
    r14 = t282;

    // 0x142316749: mov rcx, rsi
    rcx = v11682;

    // 0x14231674c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v10685;

    // 0x142316754: add r15, rcx
    r15 = v11674;

    // 0x142316757: sub r14, rcx
    r14 = v11698;

    // 0x14231675a: mov r12, qword ptr [rbp - 0x50]
    r12 = v11289;

    // 0x14231675e: or r12, qword ptr [rbp - 0x68]
    r12 = v11214;

    // 0x142316762: mov rcx, r10
    rcx = v11502;

    // 0x142316765: or rcx, rbx
    rcx = v11739;

    // 0x142316768: or rcx, rsi
    rcx = v11741;

    // 0x14231676b: or rcx, r12
    rcx = v11748;

    // 0x14231676e: mov rdx, r12
    rdx = v11732;

    // 0x142316771: mov r12, qword ptr [rbp - 0x38]
    r12 = v10841;

    // 0x142316775: or rdx, r12
    rdx = v11764;

    // 0x142316778: mov r8, r14
    r8 = v11722;

    // 0x14231677f: mov rdi, rdx
    rdi = v11766;

    // 0x142316786: add r8, r15
    r8 = v11714;

    // 0x14231678d: or r12, r11
    r12 = v11516;

    // 0x142316790: or r12, rcx
    r12 = v11755;

    // 0x142316793: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9047;

    // 0x142316797: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v9129;

    // 0x14231679e: sub rcx, rdx
    rcx = t283;

    // 0x1423167a1: imul rcx, r12
    rcx = t284;

    // 0x1423167a5: add rcx, rdx
    rcx = t285;

    // 0x1423167ac: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v10324;

    // 0x1423167b3: or rdx, qword ptr [rbp - 0xb0]
    rdx = t286;

    // 0x1423167ba: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8873;

    // 0x1423167c0: sub r13, rax
    r13 = t287;

    // 0x1423167c8: or rdx, qword ptr [rbp - 0xb8]
    rdx = t288;

    // 0x1423167cf: setne dl
    rdx = t289;

    // 0x1423167d2: or dl, bl
    rdx = t290;

    // 0x1423167d4: and dl, cl
    rdx = t291;

    // 0x1423167d6: movzx r15d, dl
    r15 = t292;

    // 0x1423167da: or r15, rsi
    r15 = v11915;

    // 0x1423167dd: or r15, rdi
    r15 = v11917;

    // 0x1423167e0: imul r13, r15
    r13 = t293;

    // 0x1423167e4: add r13, rax
    r13 = t294;

    // 0x1423167eb: mov r11, qword ptr [rbp - 0x80]
    r11 = v9170;

    // 0x1423167f2: mov r14, qword ptr [rbp - 0x78]
    r14 = v9142;

    // 0x1423167f6: or eax, r14d
    rax = t295;

    // 0x1423167f9: lea r10d, [r11 + r14]
    r10 = t296;

    // 0x1423167fd: mov edi, r10d
    rdi = t296;

    // 0x142316808: mov ebx, r14d
    rbx = t297;

    // 0x14231680b: and ebx, esi
    rbx = t298;

    // 0x14231680d: and edi, esi
    rdi = t299;

    // 0x142316812: mov rax, r14
    rax = v11958;

    // 0x142316815: shr rax, 0x18
    rax = t300;

    // 0x142316819: mov r9d, eax
    r9 = t301;

    // 0x14231681c: and r9d, esi
    r9 = t302;

    // 0x14231681f: mov rcx, r11
    rcx = v11954;

    // 0x142316826: lea r13d, [rcx + rax]
    r13 = t303;

    // 0x14231682a: or eax, ecx
    rax = t304;

    // 0x14231683a: seta bl
    rbx = t305;

    // 0x14231683d: add r13d, r8d
    r13 = t303;

    // 0x142316840: mov edi, r13d
    rdi = t303;

    // 0x142316843: and edi, esi
    rdi = t306;

    // 0x142316848: sub r13d, ebx
    r13 = t307;

    // 0x14231684b: and esi, r13d
    rsi = t308;

    // 0x14231684e: shl r13, 0x18
    r13 = t309;

    // 0x142316852: or r10, r13
    r10 = v12126;

    // 0x142316855: shr r14, 0x30
    r14 = t310;

    // 0x142316860: or r13d, r14d
    r13 = t311;

    // 0x142316885: mov rdx, qword ptr [rbp - 8]
    rdx = v11408;

    // 0x142316889: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v8823;

    // 0x142316893: mov rdx, qword ptr [rbp - 0x28]
    rdx = v11792;

    // 0x14231689b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v11841;

    // 0x1423168a3: mov rdx, qword ptr [rbp - 0x18]
    rdx = v11935;

    // 0x1423168ae: seta cl
    rcx = t312;

    // 0x1423168b1: add eax, ebx
    rax = t313;

    // 0x1423168b3: neg eax
    rax = t314;

    // 0x1423168bc: sete dl
    rdx = t315;

    // 0x1423168bf: and edx, ebx
    rdx = t316;

    // 0x1423168c1: or edx, ecx
    rdx = t317;

    // 0x1423168c3: add edx, r13d
    rdx = t318;

    // 0x1423168c6: add r11d, r14d
    r11 = t319;

    // 0x1423168c9: add r11d, r9d
    r11 = t319;

    // 0x1423168cc: sub r11d, edx
    r11 = t320;

    // 0x1423168d9: and rax, r10
    rax = t321;

    // 0x1423168dc: shl r11, 0x30
    r11 = t322;

    // 0x1423168e0: or rax, r11
    rax = t323;

    // 0x1423168e3: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v9077;

    // 0x1423168ea: sub rcx, rax
    rcx = t324;

    // 0x1423168ed: imul rcx, r12
    rcx = t325;

    // 0x1423168f1: add rcx, rax
    rcx = t326;

    // 0x142316909: mov r9, qword ptr [rbp - 0x70]
    r9 = v9090;

    // 0x14231690d: mov rcx, r9
    rcx = v12440;

    // 0x142316920: imul rdx, r15
    rdx = t327;

    // 0x142316931: add rcx, rdx
    rcx = t328;

    // 0x14231693b: mov r12, rsi
    r12 = v12236;

    // 0x14231694c: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v9116;

    // 0x142316957: mov r11, qword ptr [rbp - 0xf0]
    r11 = v9155;

    // 0x14231695e: mov r15, qword ptr [rbp - 0xe0]
    r15 = v9335;

    // 0x142316965: sub r11, r15
    r11 = v12507;

    // 0x142316968: mov rdx, r11
    rdx = v12511;

    // 0x14231696b: mov r14, qword ptr [rbp - 0x60]
    r14 = v9959;

    // 0x14231696f: imul rdx, r14
    rdx = t329;

    // 0x142316973: mov r10, qword ptr [rbp - 0x100]
    r10 = v9060;

    // 0x14231697a: sub r10, r15
    r10 = v12527;

    // 0x14231697d: sub r10, rdx
    r10 = t330;

    // 0x142316980: mov rsi, qword ptr [rbp - 0x90]
    rsi = v11522;

    // 0x142316999: mov r8, rsi
    r8 = v12551;

    // 0x1423169a0: add r8, rcx
    r8 = v12503;

    // 0x1423169ae: add rcx, r9
    rcx = v12575;

    // 0x1423169b5: mov rax, rbx
    rax = v12501;

    // 0x1423169bc: add rcx, rsi
    rcx = v12579;

    // 0x1423169bf: add rax, rsi
    rax = v12593;

    // 0x1423169c2: mov rsi, qword ptr [rbp - 0x40]
    rsi = v10685;

    // 0x1423169ca: add r8, rcx
    r8 = v12563;

    // 0x1423169cd: sub rax, rcx
    rax = v12605;

    // 0x1423169d0: mov rdi, qword ptr [rbp - 0x10]
    rdi = v11766;

    // 0x1423169d8: add rax, r8
    rax = v12619;

    // 0x1423169e3: mov rax, r10
    rax = v12547;

    // 0x1423169e6: add rax, rdx
    rax = v12523;

    // 0x1423169e9: add r15, rax
    r15 = v12662;

    // 0x1423169ec: mov rcx, r11
    rcx = v12511;

    // 0x1423169ef: sub rcx, rax
    rcx = t331;

    // 0x1423169f2: neg rax
    rax = t332;

    // 0x1423169f9: mov r8, rsi
    r8 = v12613;

    // 0x1423169fc: add r15, rax
    r15 = v12670;

    // 0x1423169ff: sub rcx, rax
    rcx = v12680;

    // 0x142316a06: add rcx, r15
    rcx = v12702;

    // 0x142316a11: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v10417;

    // 0x142316a18: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v10872;

    // 0x142316a1f: sub rdx, rcx
    rdx = t333;

    // 0x142316a2c: add rax, rdx
    rax = t334;

    // 0x142316a2f: mov r9, qword ptr [rbp - 0x38]
    r9 = v10841;

    // 0x142316a37: add rax, rcx
    rax = v12741;

    // 0x142316a44: sub rcx, rax
    rcx = t335;

    // 0x142316a47: mov r10, qword ptr [rbp - 0x68]
    r10 = v11214;

    // 0x142316a4f: mov rdx, qword ptr [rbp - 0x98]
    rdx = v11318;

    // 0x142316a56: sub rdx, rax
    rdx = t336;

    // 0x142316a59: sub rdx, rcx
    rdx = v12795;

    // 0x142316a5c: mov rsi, rdx
    rsi = v12803;

    // 0x142316a69: add rdx, rsi
    rdx = t337;

    // 0x142316a6c: add rax, qword ptr [rbp - 0x88]
    rax = t338;

    // 0x142316a73: add rax, rcx
    rax = v12823;

    // 0x142316a80: add rcx, rax
    rcx = t339;

    // 0x142316a83: mov r11, qword ptr [rbp - 0x50]
    r11 = v11289;

    // 0x142316a8b: add rcx, rdx
    rcx = v12841;

    // 0x142316aa0: imul rax, r14
    rax = t340;

    // 0x142316aae: imul rdx, r14
    rdx = t341;

    // 0x142316abc: add rcx, rdx
    rcx = t342;

    // 0x142316ac4: sub rdx, rcx
    rdx = v12882;

    // 0x142316ad1: add rsi, rdx
    rsi = t343;

    // 0x142316ad9: sub rdx, rsi
    rdx = v12900;

    // 0x142316ae6: add rdi, rdx
    rdi = t344;

    // 0x142316aed: sub rdx, rdi
    rdx = v12922;

    // 0x142316afa: add r8, rdx
    r8 = t345;

    // 0x142316b01: sub rdx, r8
    rdx = v12944;

    // 0x142316b0e: add r9, rdx
    r9 = t346;

    // 0x142316b15: sub rdx, r9
    rdx = v12966;

    // 0x142316b22: add r10, rdx
    r10 = t347;

    // 0x142316b29: add rax, qword ptr [rbp - 0xf8]
    rax = t348;

    // 0x142316b30: add rax, rcx
    rax = v13010;

    // 0x142316b33: add rax, rsi
    rax = v13018;

    // 0x142316b36: add rax, rdi
    rax = v13026;

    // 0x142316b39: add rax, r8
    rax = v13034;

    // 0x142316b3c: add rax, r9
    rax = v13042;

    // 0x142316b3f: add rax, r10
    rax = v13050;

    // 0x142316b4c: add rcx, rax
    rcx = t349;

    // 0x142316b4f: add rcx, qword ptr [rbp - 8]
    rcx = t350;

    // 0x142316b5a: pop rbp
    rbp = v8833;

    // 0x14045c8c6: mov rsp, r12
    rsp = v12495;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12249;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12262;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6937;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7099;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12275;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12412;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12476;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7471;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7595;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v12641;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8372;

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
    rdx = v12722;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13116;

    // 0x14014ff7b: mov rax, rcx
    rax = v13110;

    // 0x14014ff88: mov r10, rsi
    r10 = v13244;

    // 0x14014ff8b: imul r10, r8
    r10 = t351;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13252;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t352;

    // 0x14014ff96: mov rcx, r10
    rcx = v13252;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t353;

    // 0x14014ff9d: shr rbx, cl
    rbx = t354;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13166;

    // 0x14014ffa3: xor rbx, r10
    rbx = t355;

    // 0x14014ffa6: imul rbx, r8
    rbx = t356;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t357;

    // 0x14014ffad: shl rax, 0x30
    rax = t358;

    // 0x14014ffb1: or rax, r9
    rax = t359;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t360;

    // 0x14014ffc9: neg rcx
    rcx = t361;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t362;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t363;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t364;

    // 0x14014fff8: imul rdx, rbx
    rdx = t365;

    // 0x140150003: sub r9, rdx
    r9 = t366;

    // 0x140150006: mov rdx, rax
    rdx = v13308;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t367;
    *(uint8_t*)0x7fff001fee4e = t368;
    *(uint8_t*)0x7fff001fee4d = t369;
    *(uint8_t*)0x7fff001fee4c = t370;
    *(uint8_t*)0x7fff001fee4b = t371;
    *(uint8_t*)0x7fff001fee4a = t372;
    *(uint8_t*)0x7fff001fee49 = t373;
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
    *(uint8_t*)0x7fff001fee77 = t374;
    *(uint8_t*)0x7fff001fee76 = t375;
    *(uint8_t*)0x7fff001fee75 = t376;
    *(uint8_t*)0x7fff001fee74 = t377;
    *(uint8_t*)0x7fff001fee73 = t378;
    *(uint8_t*)0x7fff001fee72 = t379;
    *(uint8_t*)0x7fff001fee71 = t380;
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
    *(uint8_t*)0x7fff001fee97 = t381;
    *(uint8_t*)0x7fff001fee96 = t382;
    *(uint8_t*)0x7fff001fee95 = t383;
    *(uint8_t*)0x7fff001fee94 = t384;
    *(uint8_t*)0x7fff001fee93 = t385;
    *(uint8_t*)0x7fff001fee92 = t386;
    *(uint8_t*)0x7fff001fee91 = t387;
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
    *(uint8_t*)0x7fff001feecf = t388;
    *(uint8_t*)0x7fff001feece = t389;
    *(uint8_t*)0x7fff001feecd = t390;
    *(uint8_t*)0x7fff001feecc = t391;
    *(uint8_t*)0x7fff001feecb = t392;
    *(uint8_t*)0x7fff001feeca = t393;
    *(uint8_t*)0x7fff001feec9 = t394;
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
    *(uint8_t*)0x7fff001fee27 = t395;
    *(uint8_t*)0x7fff001fee26 = t396;
    *(uint8_t*)0x7fff001fee25 = t397;
    *(uint8_t*)0x7fff001fee24 = t398;
    *(uint8_t*)0x7fff001fee23 = t399;
    *(uint8_t*)0x7fff001fee22 = t400;
    *(uint8_t*)0x7fff001fee21 = t401;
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
    *(uint8_t*)0x7fff001fef2f = t402;
    *(uint8_t*)0x7fff001fef2e = t403;
    *(uint8_t*)0x7fff001fef2d = t404;
    *(uint8_t*)0x7fff001fef2c = t405;
    *(uint8_t*)0x7fff001fef2b = t406;
    *(uint8_t*)0x7fff001fef2a = t407;
    *(uint8_t*)0x7fff001fef29 = t408;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t409;
    *(uint8_t*)0x7fff001fef3e = t410;
    *(uint8_t*)0x7fff001fef3d = t411;
    *(uint8_t*)0x7fff001fef3c = t412;
    *(uint8_t*)0x7fff001fef3b = t413;
    *(uint8_t*)0x7fff001fef3a = t414;
    *(uint8_t*)0x7fff001fef39 = t415;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t416;
    *(uint8_t*)0x7fff001fef46 = t417;
    *(uint8_t*)0x7fff001fef45 = t418;
    *(uint8_t*)0x7fff001fef44 = t419;
    *(uint8_t*)0x7fff001fef43 = t420;
    *(uint8_t*)0x7fff001fef42 = t421;
    *(uint8_t*)0x7fff001fef41 = t422;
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
    *(uint8_t*)0x7fff001fef67 = t423;
    *(uint8_t*)0x7fff001fef66 = t424;
    *(uint8_t*)0x7fff001fef65 = t425;
    *(uint8_t*)0x7fff001fef64 = t426;
    *(uint8_t*)0x7fff001fef63 = t427;
    *(uint8_t*)0x7fff001fef62 = t428;
    *(uint8_t*)0x7fff001fef61 = t429;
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
    *(uint8_t*)0x7fff001fef97 = t430;
    *(uint8_t*)0x7fff001fef96 = t431;
    *(uint8_t*)0x7fff001fef95 = t432;
    *(uint8_t*)0x7fff001fef94 = t433;
    *(uint8_t*)0x7fff001fef93 = t434;
    *(uint8_t*)0x7fff001fef92 = t435;
    *(uint8_t*)0x7fff001fef91 = t436;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t437;
    *(uint8_t*)0x7fff001fef9e = t438;
    *(uint8_t*)0x7fff001fef9d = t439;
    *(uint8_t*)0x7fff001fef9c = t440;
    *(uint8_t*)0x7fff001fef9b = t441;
    *(uint8_t*)0x7fff001fef9a = t442;
    *(uint8_t*)0x7fff001fef99 = t443;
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
    *(uint8_t*)0x7fff001fefb7 = t444;
    *(uint8_t*)0x7fff001fefb6 = t445;
    *(uint8_t*)0x7fff001fefb5 = t446;
    *(uint8_t*)0x7fff001fefb4 = t447;
    *(uint8_t*)0x7fff001fefb3 = t448;
    *(uint8_t*)0x7fff001fefb2 = t449;
    *(uint8_t*)0x7fff001fefb1 = t450;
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

    // 0x1404212a1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400ae5f3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400ae604: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1413f1f96: push rbp
    *(uint8_t*)0x7fff001fee37 = t423;
    *(uint8_t*)0x7fff001fee36 = t424;
    *(uint8_t*)0x7fff001fee35 = t425;
    *(uint8_t*)0x7fff001fee34 = t426;
    *(uint8_t*)0x7fff001fee33 = t427;
    *(uint8_t*)0x7fff001fee32 = t428;
    *(uint8_t*)0x7fff001fee31 = t429;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1413f207d: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v2940;

    // 0x1413f20d0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413f20f0: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2796;

    // 0x1413f20f4: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xf7082ccd2ba2ca3b;

    // 0x1413f2108: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xf7082ccd2ba2ca3c;

    // 0x1413f211f: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3178;

    // 0x1413f212c: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x1413f2140: mov qword ptr [rbp - 0xb8], rbx
    *(uint64_t*)0x7fff001fed78 = v2904;

    // 0x1413f214a: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v3267;

    // 0x1413f2155: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t451;
    *(uint8_t*)0x7fff001fedb6 = t452;
    *(uint8_t*)0x7fff001fedb5 = t453;
    *(uint8_t*)0x7fff001fedb4 = t454;
    *(uint8_t*)0x7fff001fedb3 = t455;
    *(uint8_t*)0x7fff001fedb2 = t456;
    *(uint8_t*)0x7fff001fedb1 = t457;
    *(uint64_t*)0x7fff001fedb0 = v3280;

    // 0x1413f215d: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3293;

    // 0x1413f2165: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t458;
    *(uint8_t*)0x7fff001fee06 = t459;
    *(uint8_t*)0x7fff001fee05 = t460;
    *(uint8_t*)0x7fff001fee04 = t461;
    *(uint8_t*)0x7fff001fee03 = t462;
    *(uint8_t*)0x7fff001fee02 = t463;
    *(uint8_t*)0x7fff001fee01 = t464;
    *(uint64_t*)0x7fff001fee00 = v3306;

    // 0x1413f2170: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3319;

    // 0x1413f217e: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t465;
    *(uint8_t*)0x7fff001fedfe = t466;
    *(uint8_t*)0x7fff001fedfd = t467;
    *(uint8_t*)0x7fff001fedfc = t468;
    *(uint8_t*)0x7fff001fedfb = t469;
    *(uint8_t*)0x7fff001fedfa = t470;
    *(uint8_t*)0x7fff001fedf9 = t471;
    *(uint64_t*)0x7fff001fedf8 = v3332;

    // 0x1413f2189: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3345;

    // 0x1413f2197: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t472;
    *(uint8_t*)0x7fff001fecfe = t473;
    *(uint8_t*)0x7fff001fecfd = t474;
    *(uint8_t*)0x7fff001fecfc = t475;
    *(uint8_t*)0x7fff001fecfb = t476;
    *(uint8_t*)0x7fff001fecfa = t477;
    *(uint8_t*)0x7fff001fecf9 = t478;
    *(uint64_t*)0x7fff001fecf8 = v3358;

    // 0x1413f21a5: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3371;

    // 0x1413f21b3: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t479;
    *(uint8_t*)0x7fff001feda6 = t480;
    *(uint8_t*)0x7fff001feda5 = t481;
    *(uint8_t*)0x7fff001feda4 = t482;
    *(uint8_t*)0x7fff001feda3 = t483;
    *(uint8_t*)0x7fff001feda2 = t484;
    *(uint8_t*)0x7fff001feda1 = t485;
    *(uint64_t*)0x7fff001feda0 = v3384;

    // 0x1413f21c8: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3399;

    // 0x1413f21ea: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v2794;

    // 0x1413f21f1: cmp rsi, rax
    *(bytes<0>*)<sym> = v3416;

    // 0x1413f21f4: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3447;

    // 0x1413f21fe: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v3425;

    // 0x1413f2252: mov dword ptr [r10 + r8], esi
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x1413f2288: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v3246;

    // 0x1413f22b1: cmp rsi, rax
    *(bytes<0>*)<sym> = v3715;

    // 0x1413f230d: cmp rax, rsi
    *(bytes<0>*)<sym> = 0xd5d9d931bab20b7b;

    // 0x1413f2321: cmp rax, rsi
    *(bytes<0>*)<sym> = 0xd5d9d931bab20b7c;

    // 0x1413f232b: mov qword ptr [r10 + r8], rbx
    *(uint64_t*)0x7fff001fece8 = v3811;

    // 0x1413f2343: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t486;
    *(uint8_t*)0x7fff001fed16 = t487;
    *(uint8_t*)0x7fff001fed15 = t488;
    *(uint8_t*)0x7fff001fed14 = t489;
    *(uint8_t*)0x7fff001fed13 = t490;
    *(uint8_t*)0x7fff001fed12 = t491;
    *(uint8_t*)0x7fff001fed11 = t492;
    *(uint64_t*)0x7fff001fed10 = v3875;

    // 0x1413f2351: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t493;
    *(uint8_t*)0x7fff001fed1e = t494;
    *(uint8_t*)0x7fff001fed1d = t495;
    *(uint8_t*)0x7fff001fed1c = t496;
    *(uint8_t*)0x7fff001fed1b = t497;
    *(uint8_t*)0x7fff001fed1a = t498;
    *(uint8_t*)0x7fff001fed19 = t499;
    *(uint64_t*)0x7fff001fed18 = v3895;

    // 0x1413f235f: cmp rsi, 8
    *(bytes<0>*)<sym> = t500;

    // 0x1413f2363: adc r10d, 0
    *(bytes<0>*)<sym> = t501;

    // 0x1413f2372: shr eax, 0x1f
    *(bytes<0>*)<sym> = t502;

    // 0x1413f23cc: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t503;
    *(uint8_t*)0x7fff001fedce = t504;
    *(uint8_t*)0x7fff001fedcd = t505;
    *(uint8_t*)0x7fff001fedcc = t506;
    *(uint8_t*)0x7fff001fedcb = t507;
    *(uint8_t*)0x7fff001fedca = t508;
    *(uint8_t*)0x7fff001fedc9 = t509;
    *(uint64_t*)0x7fff001fedc8 = v3956;

    // 0x1413f2414: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v3768;

    // 0x1413f2470: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4278;

    // 0x1413f247b: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v3856;

    // 0x1413f2486: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4306;

    // 0x1413f2520: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4455;

    // 0x1413f2568: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413f256b: adc r8d, esi
    *(bytes<0>*)<sym> = t510;

    // 0x1413f2607: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413f260e: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0x49d537c;

    // 0x1413f2645: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413f264e: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x1080db9e;

    // 0x1413f269f: mov qword ptr [rbp - 0xf0], r8
    *(uint64_t*)0x7fff001fed40 = v5022;

    // 0x1413f26b4: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v5053;

    // 0x1413f2717: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = t511;
    *(uint8_t*)0x7fff001fed4e = t512;
    *(uint8_t*)0x7fff001fed4d = t513;
    *(uint8_t*)0x7fff001fed4c = t514;
    *(uint8_t*)0x7fff001fed4b = t515;
    *(uint8_t*)0x7fff001fed4a = t516;
    *(uint8_t*)0x7fff001fed49 = t517;
    *(uint64_t*)0x7fff001fed48 = v4614;

    // 0x1413f274f: mov dword ptr [rbp - 0xa4], ecx
    *(uint32_t*)0x7fff001fed8c = 0x1;

    // 0x1413f2796: mov dword ptr [rbp - 0xa0], ebx
    *(uint32_t*)0x7fff001fed90 = 0x1;

    // 0x1413f27e2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x21278d85f176f42f;

    // 0x1413f27e9: mov dword ptr [rbp - 0x9c], r8d
    *(uint32_t*)0x7fff001fed94 = 0x1;

    // 0x1413f2826: mov qword ptr [rcx + r10], rdi
    *(uint8_t*)0x7fff001fecef = t518;
    *(uint8_t*)0x7fff001fecee = t519;
    *(uint8_t*)0x7fff001feced = t520;
    *(uint8_t*)0x7fff001fecec = t521;
    *(uint8_t*)0x7fff001feceb = t522;
    *(uint8_t*)0x7fff001fecea = t523;
    *(uint8_t*)0x7fff001fece9 = t524;
    *(uint64_t*)0x7fff001fece8 = v5202;

    // 0x1413f282d: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v5503;

    // 0x1413f283b: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x87;
    *(uint8_t*)0x7fff001fed2e = 0x45;
    *(uint8_t*)0x7fff001fed2d = 0x23;
    *(uint8_t*)0x7fff001fed2c = 0x61;
    *(uint8_t*)0x7fff001fed2b = 0x42;
    *(uint8_t*)0x7fff001fed2a = 0x88;
    *(uint8_t*)0x7fff001fed29 = 0xb7;
    *(uint64_t*)0x7fff001fed28 = v5532;

    // 0x1413f2914: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v5786;

    // 0x1413f292c: mov qword ptr [rbp - 0xe0], r15
    *(uint64_t*)0x7fff001fed50 = v5818;

    // 0x1413f2977: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v5912;

    // 0x1413f29ac: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v5974;

    // 0x1413f29ba: mov qword ptr [rbp - 0x100], r9
    *(uint64_t*)0x7fff001fed30 = v6003;

    // 0x1413f29fd: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6078;

    // 0x1413f2b05: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6383;

    // 0x1413f2b4d: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t525;
    *(uint8_t*)0x7fff001fed3e = t526;
    *(uint8_t*)0x7fff001fed3d = t527;
    *(uint8_t*)0x7fff001fed3c = t528;
    *(uint8_t*)0x7fff001fed3b = t529;
    *(uint8_t*)0x7fff001fed3a = t530;
    *(uint8_t*)0x7fff001fed39 = t531;
    *(uint64_t*)0x7fff001fed38 = v6471;

    // 0x1413f2b9a: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v6589;

    // 0x1413f2c5c: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v6839;

    // 0x1413f2ccc: mov qword ptr [r11], rbx
    *(uint64_t*)0x7fff001fee40 = v6966;

    // 0x1413f2ccf: mov qword ptr [r11 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t532;
    *(uint8_t*)0x7fff001fee4e = t533;
    *(uint8_t*)0x7fff001fee4d = t534;
    *(uint8_t*)0x7fff001fee4c = t535;
    *(uint8_t*)0x7fff001fee4b = t536;
    *(uint8_t*)0x7fff001fee4a = t537;
    *(uint8_t*)0x7fff001fee49 = t538;
    *(uint64_t*)0x7fff001fee48 = v6861;

    // 0x1413f2cd3: mov qword ptr [r11 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = t539;
    *(uint8_t*)0x7fff001fee8e = t540;
    *(uint8_t*)0x7fff001fee8d = t541;
    *(uint8_t*)0x7fff001fee8c = t542;
    *(uint8_t*)0x7fff001fee8b = t543;
    *(uint8_t*)0x7fff001fee8a = t544;
    *(uint8_t*)0x7fff001fee89 = t545;
    *(uint64_t*)0x7fff001fee88 = v6937;

    // 0x1413f2d3b: mov qword ptr [r11 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t546;
    *(uint8_t*)0x7fff001fee96 = t547;
    *(uint8_t*)0x7fff001fee95 = t548;
    *(uint8_t*)0x7fff001fee94 = t549;
    *(uint8_t*)0x7fff001fee93 = t550;
    *(uint8_t*)0x7fff001fee92 = t551;
    *(uint8_t*)0x7fff001fee91 = t552;
    *(uint64_t*)0x7fff001fee90 = v7099;

    // 0x1413f2d64: mov qword ptr [r11 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7141;

    // 0x1413f2de9: mov qword ptr [r13 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v7310;

    // 0x1413f2e06: cmp rax, qword ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = t553;

    // 0x1413f2e14: adc esi, 0
    *(bytes<0>*)<sym> = t554;

    // 0x1413f2e69: mov qword ptr [rbp - 0xd8], r14
    *(uint64_t*)0x7fff001fed58 = v7093;

    // 0x1413f2e77: mov qword ptr [r13 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t555;
    *(uint8_t*)0x7fff001fef46 = t556;
    *(uint8_t*)0x7fff001fef45 = t557;
    *(uint8_t*)0x7fff001fef44 = t558;
    *(uint8_t*)0x7fff001fef43 = t559;
    *(uint8_t*)0x7fff001fef42 = t560;
    *(uint8_t*)0x7fff001fef41 = t561;
    *(uint64_t*)0x7fff001fef40 = v7471;

    // 0x1413f2ea5: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v7531;

    // 0x1413f2ed8: mov qword ptr [r13 + 0x108], r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7595;

    // 0x1413f2f61: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x60;

    // 0x1413f2fba: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t562;
    *(uint8_t*)0x7fff001fee1e = t563;
    *(uint8_t*)0x7fff001fee1d = t564;
    *(uint8_t*)0x7fff001fee1c = t565;
    *(uint8_t*)0x7fff001fee1b = t566;
    *(uint8_t*)0x7fff001fee1a = t567;
    *(uint8_t*)0x7fff001fee19 = t568;
    *(uint64_t*)0x7fff001fee18 = v7846;

    // 0x1413f2fdd: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7901;

    // 0x1413f3006: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v7954;

    // 0x1413f300e: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v7969;

    // 0x1413f3035: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v8008;

    // 0x1413f3059: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v8033;

    // 0x1413f307f: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v8080;

    // 0x1413f3149: mov qword ptr [r9 + 0x120], rax
    *(uint64_t*)0x7fff001fef60 = v8335;

    // 0x1413f3169: mov qword ptr [r9 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8372;

    // 0x1413f31af: mov qword ptr [r9 + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = t569;
    *(uint8_t*)0x7fff001fefb6 = t570;
    *(uint8_t*)0x7fff001fefb5 = t571;
    *(uint8_t*)0x7fff001fefb4 = t572;
    *(uint8_t*)0x7fff001fefb3 = t573;
    *(uint8_t*)0x7fff001fefb2 = t574;
    *(uint8_t*)0x7fff001fefb1 = t575;
    *(uint64_t*)0x7fff001fefb0 = v8495;

    // 0x1413f3240: mov qword ptr [r9 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8658;

    // 0x142315df0: push rbp
    *(uint8_t*)0x7fff001fee37 = t576;
    *(uint8_t*)0x7fff001fee36 = t577;
    *(uint8_t*)0x7fff001fee35 = t578;
    *(uint8_t*)0x7fff001fee34 = t579;
    *(uint8_t*)0x7fff001fee33 = t580;
    *(uint8_t*)0x7fff001fee32 = t581;
    *(uint8_t*)0x7fff001fee31 = t582;
    *(uint64_t*)0x7fff001fee30 = v8833;

    // 0x142315dff: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x38;
    *(uint8_t*)0x7fff001fedae = 0x3a;
    *(uint8_t*)0x7fff001fedad = 0x48;
    *(uint8_t*)0x7fff001fedac = 0x82;
    *(uint8_t*)0x7fff001fedab = 0x1f;
    *(uint8_t*)0x7fff001fedaa = 0x89;
    *(uint8_t*)0x7fff001feda9 = 0x2;
    *(uint64_t*)0x7fff001feda8 = v8860;

    // 0x142315e25: cmp r15, rax
    *(bytes<0>*)<sym> = 0xdcc137095707704b;

    // 0x142315e39: cmp r15, rax
    *(bytes<0>*)<sym> = 0xdcc137095707704c;

    // 0x142315ea2: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xbe61f36bbef4f07e;

    // 0x142315eaa: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t583;
    *(uint8_t*)0x7fff001fee0e = t584;
    *(uint8_t*)0x7fff001fee0d = t585;
    *(uint8_t*)0x7fff001fee0c = t586;
    *(uint8_t*)0x7fff001fee0b = t587;
    *(uint8_t*)0x7fff001fee0a = t588;
    *(uint8_t*)0x7fff001fee09 = t589;
    *(uint64_t*)0x7fff001fee08 = v9021;

    // 0x142315eb1: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v8823;

    // 0x142315ebd: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t590;
    *(uint8_t*)0x7fff001fee06 = t591;
    *(uint8_t*)0x7fff001fee05 = t592;
    *(uint8_t*)0x7fff001fee04 = t593;
    *(uint8_t*)0x7fff001fee03 = t594;
    *(uint8_t*)0x7fff001fee02 = t595;
    *(uint8_t*)0x7fff001fee01 = t596;
    *(uint64_t*)0x7fff001fee00 = v9047;

    // 0x142315ec6: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t597;
    *(uint8_t*)0x7fff001fed36 = t598;
    *(uint8_t*)0x7fff001fed35 = t599;
    *(uint8_t*)0x7fff001fed34 = t600;
    *(uint8_t*)0x7fff001fed33 = t601;
    *(uint8_t*)0x7fff001fed32 = t602;
    *(uint8_t*)0x7fff001fed31 = t603;
    *(uint64_t*)0x7fff001fed30 = v9060;

    // 0x142315ee5: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t604;
    *(uint8_t*)0x7fff001fed5e = t605;
    *(uint8_t*)0x7fff001fed5d = t606;
    *(uint8_t*)0x7fff001fed5c = t607;
    *(uint8_t*)0x7fff001fed5b = t608;
    *(uint8_t*)0x7fff001fed5a = t609;
    *(uint8_t*)0x7fff001fed59 = t610;
    *(uint64_t*)0x7fff001fed58 = v9077;

    // 0x142315ef4: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9090;

    // 0x142315f00: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t611;
    *(uint8_t*)0x7fff001fee26 = t612;
    *(uint8_t*)0x7fff001fee25 = t613;
    *(uint8_t*)0x7fff001fee24 = t614;
    *(uint8_t*)0x7fff001fee23 = t615;
    *(uint8_t*)0x7fff001fee22 = t616;
    *(uint8_t*)0x7fff001fee21 = t617;
    *(uint64_t*)0x7fff001fee20 = v9103;

    // 0x142315f0c: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x96;
    *(uint8_t*)0x7fff001fed4e = 0x14;
    *(uint8_t*)0x7fff001fed4d = 0x76;
    *(uint8_t*)0x7fff001fed4c = 0xa;
    *(uint8_t*)0x7fff001fed4b = 0x6;
    *(uint8_t*)0x7fff001fed4a = 0xd;
    *(uint8_t*)0x7fff001fed49 = 0x57;
    *(uint64_t*)0x7fff001fed48 = v9116;

    // 0x142315f1b: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t618;
    *(uint8_t*)0x7fff001fed66 = t619;
    *(uint8_t*)0x7fff001fed65 = t620;
    *(uint8_t*)0x7fff001fed64 = t621;
    *(uint8_t*)0x7fff001fed63 = t622;
    *(uint8_t*)0x7fff001fed62 = t623;
    *(uint8_t*)0x7fff001fed61 = t624;
    *(uint64_t*)0x7fff001fed60 = v9129;

    // 0x142315f2a: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t625;
    *(uint8_t*)0x7fff001fedbe = t626;
    *(uint8_t*)0x7fff001fedbd = t627;
    *(uint8_t*)0x7fff001fedbc = t628;
    *(uint8_t*)0x7fff001fedbb = t629;
    *(uint8_t*)0x7fff001fedba = t630;
    *(uint8_t*)0x7fff001fedb9 = t631;
    *(uint64_t*)0x7fff001fedb8 = v9142;

    // 0x142315f36: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t632;
    *(uint8_t*)0x7fff001fed46 = t633;
    *(uint8_t*)0x7fff001fed45 = t634;
    *(uint8_t*)0x7fff001fed44 = t635;
    *(uint8_t*)0x7fff001fed43 = t636;
    *(uint8_t*)0x7fff001fed42 = t637;
    *(uint8_t*)0x7fff001fed41 = t638;
    *(uint64_t*)0x7fff001fed40 = v9155;

    // 0x142315f4b: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9170;

    // 0x142315f88: cmp r15, r11
    *(bytes<0>*)<sym> = 0x6f2ba955a9f4884a;

    // 0x142315f94: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v8917;

    // 0x142315fa8: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v9257;

    // 0x142315fbd: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v9335;

    // 0x1423160ae: mov qword ptr [rcx + rdi], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9596;

    // 0x1423161d4: cmp r11, rcx
    *(bytes<0>*)<sym> = t639;

    // 0x1423161df: and edx, edi
    *(bytes<0>*)<sym> = t640;

    // 0x1423161e1: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t641;
    *(uint8_t*)0x7fff001fedd6 = t642;
    *(uint8_t*)0x7fff001fedd5 = t643;
    *(uint8_t*)0x7fff001fedd4 = t644;
    *(uint8_t*)0x7fff001fedd3 = t645;
    *(uint8_t*)0x7fff001fedd2 = t646;
    *(uint8_t*)0x7fff001fedd1 = t647;
    *(uint64_t*)0x7fff001fedd0 = v9959;

    // 0x14231627c: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t648;
    *(uint8_t*)0x7fff001fed7e = t649;
    *(uint8_t*)0x7fff001fed7d = t650;
    *(uint8_t*)0x7fff001fed7c = t651;
    *(uint8_t*)0x7fff001fed7b = t652;
    *(uint8_t*)0x7fff001fed7a = t653;
    *(uint8_t*)0x7fff001fed79 = t654;
    *(uint64_t*)0x7fff001fed78 = v10132;

    // 0x14231629a: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t655;
    *(uint8_t*)0x7fff001fed86 = t656;
    *(uint8_t*)0x7fff001fed85 = t657;
    *(uint8_t*)0x7fff001fed84 = t658;
    *(uint8_t*)0x7fff001fed83 = t659;
    *(uint8_t*)0x7fff001fed82 = t660;
    *(uint8_t*)0x7fff001fed81 = t661;
    *(uint64_t*)0x7fff001fed80 = v10172;

    // 0x1423162a8: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x4a;
    *(uint8_t*)0x7fff001fee16 = 0xf7;
    *(uint8_t*)0x7fff001fee15 = 0x12;
    *(uint8_t*)0x7fff001fee14 = 0xaa;
    *(uint8_t*)0x7fff001fee13 = 0x2d;
    *(uint8_t*)0x7fff001fee12 = 0x7b;
    *(uint8_t*)0x7fff001fee11 = 0x4d;
    *(uint64_t*)0x7fff001fee10 = v8873;

    // 0x1423162af: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10207;

    // 0x14231630e: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t662;
    *(uint8_t*)0x7fff001fed8e = t663;
    *(uint8_t*)0x7fff001fed8d = t664;
    *(uint8_t*)0x7fff001fed8c = t665;
    *(uint8_t*)0x7fff001fed8b = t666;
    *(uint8_t*)0x7fff001fed8a = t667;
    *(uint8_t*)0x7fff001fed89 = t668;
    *(uint64_t*)0x7fff001fed88 = v10324;

    // 0x142316346: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10388;

    // 0x142316354: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t669;
    *(uint8_t*)0x7fff001fed6e = t670;
    *(uint8_t*)0x7fff001fed6d = t671;
    *(uint8_t*)0x7fff001fed6c = t672;
    *(uint8_t*)0x7fff001fed6b = t673;
    *(uint8_t*)0x7fff001fed6a = t674;
    *(uint8_t*)0x7fff001fed69 = t675;
    *(uint64_t*)0x7fff001fed68 = v10417;

    // 0x14231643d: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10685;

    // 0x14231648d: cmp r10, rax
    *(bytes<0>*)<sym> = 0x6e398b89ab1d3b77;

    // 0x1423164c4: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10841;

    // 0x1423164d2: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0xaf;
    *(uint8_t*)0x7fff001fed76 = 0x8f;
    *(uint8_t*)0x7fff001fed75 = 0x4d;
    *(uint8_t*)0x7fff001fed74 = 0xd2;
    *(uint8_t*)0x7fff001fed73 = 0x6d;
    *(uint8_t*)0x7fff001fed72 = 0xe4;
    *(uint8_t*)0x7fff001fed71 = 0xcd;
    *(uint64_t*)0x7fff001fed70 = v10872;

    // 0x1423165fc: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11214;

    // 0x142316639: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v11289;

    // 0x142316647: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t676;
    *(uint8_t*)0x7fff001fed9e = t677;
    *(uint8_t*)0x7fff001fed9d = t678;
    *(uint8_t*)0x7fff001fed9c = t679;
    *(uint8_t*)0x7fff001fed9b = t680;
    *(uint8_t*)0x7fff001fed9a = t681;
    *(uint8_t*)0x7fff001fed99 = t682;
    *(uint64_t*)0x7fff001fed98 = v11318;

    // 0x142316685: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t683;
    *(uint8_t*)0x7fff001fee2e = t684;
    *(uint8_t*)0x7fff001fee2d = t685;
    *(uint8_t*)0x7fff001fee2c = t686;
    *(uint8_t*)0x7fff001fee2b = t687;
    *(uint8_t*)0x7fff001fee2a = t688;
    *(uint8_t*)0x7fff001fee29 = t689;
    *(uint64_t*)0x7fff001fee28 = v11408;

    // 0x1423166e2: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v11522;

    // 0x14231670a: and r9d, 0xf5d8f7
    *(bytes<0>*)<sym> = t690;

    // 0x142316711: cmp rsi, r8
    *(bytes<0>*)<sym> = t691;

    // 0x142316714: adc eax, 0
    *(bytes<0>*)<sym> = t692;

    // 0x14231671a: cmp rsi, rdx
    *(bytes<0>*)<sym> = t693;

    // 0x14231671d: sbb eax, r9d
    *(bytes<0>*)<sym> = t694;

    // 0x142316720: add eax, 0x27aec7b
    *(bytes<0>*)<sym> = t695;

    // 0x142316782: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11766;

    // 0x142316789: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t696;
    *(uint8_t*)0x7fff001fee0e = t697;
    *(uint8_t*)0x7fff001fee0d = t698;
    *(uint8_t*)0x7fff001fee0c = t699;
    *(uint8_t*)0x7fff001fee0b = t700;
    *(uint8_t*)0x7fff001fee0a = t701;
    *(uint8_t*)0x7fff001fee09 = t702;
    *(uint64_t*)0x7fff001fee08 = v11792;

    // 0x1423167a8: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t703;
    *(uint8_t*)0x7fff001fee06 = t704;
    *(uint8_t*)0x7fff001fee05 = t705;
    *(uint8_t*)0x7fff001fee04 = t706;
    *(uint8_t*)0x7fff001fee03 = t707;
    *(uint8_t*)0x7fff001fee02 = t708;
    *(uint8_t*)0x7fff001fee01 = t709;
    *(uint64_t*)0x7fff001fee00 = v11841;

    // 0x1423167d6: movzx r15d, dl
    *(bytes<0>*)<sym> = t710;
    *(bytes<0>*)<sym> = t711;

    // 0x1423167e7: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t712;
    *(uint8_t*)0x7fff001fee1e = t713;
    *(uint8_t*)0x7fff001fee1d = t714;
    *(uint8_t*)0x7fff001fee1c = t715;
    *(uint8_t*)0x7fff001fee1b = t716;
    *(uint8_t*)0x7fff001fee1a = t717;
    *(uint8_t*)0x7fff001fee19 = t718;
    *(uint64_t*)0x7fff001fee18 = v11935;

    // 0x1423167f6: or eax, r14d
    *(bytes<0>*)<sym> = t719;

    // 0x1423167f9: lea r10d, [r11 + r14]
    *(bytes<0>*)<sym> = t719;

    // 0x142316808: mov ebx, r14d
    *(bytes<0>*)<sym> = t719;

    // 0x14231680b: and ebx, esi
    *(bytes<0>*)<sym> = t720;

    // 0x14231680d: and edi, esi
    *(bytes<0>*)<sym> = t721;

    // 0x142316819: mov r9d, eax
    *(bytes<0>*)<sym> = t722;

    // 0x14231681c: and r9d, esi
    *(bytes<0>*)<sym> = t723;

    // 0x142316826: lea r13d, [rcx + rax]
    *(bytes<0>*)<sym> = t722;

    // 0x14231682a: or eax, ecx
    *(bytes<0>*)<sym> = t722;

    // 0x14231682f: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142316837: cmp r10d, edi
    *(bytes<0>*)<sym> = t724;

    // 0x142316843: and edi, esi
    *(bytes<0>*)<sym> = t725;

    // 0x142316848: sub r13d, ebx
    *(bytes<0>*)<sym> = t726;

    // 0x14231684b: and esi, r13d
    *(bytes<0>*)<sym> = t727;

    // 0x142316860: or r13d, r14d
    *(bytes<0>*)<sym> = t728;

    // 0x142316865: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142316871: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142316883: cmp esi, edi
    *(bytes<0>*)<sym> = t729;

    // 0x142316890: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001fee47 = t730;
    *(uint8_t*)0x7fff001fee46 = t731;
    *(uint8_t*)0x7fff001fee45 = t732;
    *(uint8_t*)0x7fff001fee44 = t733;
    *(uint8_t*)0x7fff001fee43 = t734;
    *(uint8_t*)0x7fff001fee42 = t735;
    *(uint8_t*)0x7fff001fee41 = t736;
    *(uint64_t*)0x7fff001fee40 = v12234;

    // 0x142316897: mov qword ptr [rsi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t737;
    *(uint8_t*)0x7fff001fee4e = t738;
    *(uint8_t*)0x7fff001fee4d = t739;
    *(uint8_t*)0x7fff001fee4c = t740;
    *(uint8_t*)0x7fff001fee4b = t741;
    *(uint8_t*)0x7fff001fee4a = t742;
    *(uint8_t*)0x7fff001fee49 = t743;
    *(uint64_t*)0x7fff001fee48 = v12249;

    // 0x14231689f: mov qword ptr [rsi + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t744;
    *(uint8_t*)0x7fff001fee76 = t745;
    *(uint8_t*)0x7fff001fee75 = t746;
    *(uint8_t*)0x7fff001fee74 = t747;
    *(uint8_t*)0x7fff001fee73 = t748;
    *(uint8_t*)0x7fff001fee72 = t749;
    *(uint8_t*)0x7fff001fee71 = t750;
    *(uint64_t*)0x7fff001fee70 = v12262;

    // 0x1423168a7: mov qword ptr [rsi + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t751;
    *(uint8_t*)0x7fff001feece = t752;
    *(uint8_t*)0x7fff001feecd = t753;
    *(uint8_t*)0x7fff001feecc = t754;
    *(uint8_t*)0x7fff001feecb = t755;
    *(uint8_t*)0x7fff001feeca = t756;
    *(uint8_t*)0x7fff001feec9 = t757;
    *(uint64_t*)0x7fff001feec8 = v12275;

    // 0x1423168b1: add eax, ebx
    *(bytes<0>*)<sym> = t758;

    // 0x1423168b3: neg eax
    *(bytes<0>*)<sym> = t759;

    // 0x1423168b7: test eax, 0xffffff
    *(bytes<0>*)<sym> = t760;

    // 0x1423168bf: and edx, ebx
    *(bytes<0>*)<sym> = t761;

    // 0x1423168c1: or edx, ecx
    *(bytes<0>*)<sym> = t762;

    // 0x1423168c3: add edx, r13d
    *(bytes<0>*)<sym> = t763;

    // 0x1423168c6: add r11d, r14d
    *(bytes<0>*)<sym> = t728;

    // 0x1423168cc: sub r11d, edx
    *(bytes<0>*)<sym> = t764;

    // 0x1423168f4: mov qword ptr [rsi + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t765;
    *(uint8_t*)0x7fff001fef2e = t766;
    *(uint8_t*)0x7fff001fef2d = t767;
    *(uint8_t*)0x7fff001fef2c = t768;
    *(uint8_t*)0x7fff001fef2b = t769;
    *(uint8_t*)0x7fff001fef2a = t770;
    *(uint8_t*)0x7fff001fef29 = t771;
    *(uint64_t*)0x7fff001fef28 = v12412;

    // 0x142316934: mov qword ptr [rsi + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t772;
    *(uint8_t*)0x7fff001fef36 = t773;
    *(uint8_t*)0x7fff001fef35 = t774;
    *(uint8_t*)0x7fff001fef34 = t775;
    *(uint8_t*)0x7fff001fef33 = t776;
    *(uint8_t*)0x7fff001fef32 = t777;
    *(uint8_t*)0x7fff001fef31 = t778;
    *(uint64_t*)0x7fff001fef30 = v12476;

    // 0x1423169db: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x7f;
    *(uint8_t*)0x7fff001fef64 = 0xff;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x1f;
    *(uint8_t*)0x7fff001fef61 = 0xf0;
    *(uint64_t*)0x7fff001fef60 = v12641;

    // 0x142316a09: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t779;
    *(uint8_t*)0x7fff001fefb6 = t780;
    *(uint8_t*)0x7fff001fefb5 = t781;
    *(uint8_t*)0x7fff001fefb4 = t782;
    *(uint8_t*)0x7fff001fefb3 = t783;
    *(uint8_t*)0x7fff001fefb2 = t784;
    *(uint8_t*)0x7fff001fefb1 = t785;
    *(uint64_t*)0x7fff001fefb0 = v12722;

    // 0x142316a8e: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t786;
    *(uint8_t*)0x7fff001fefde = t787;
    *(uint8_t*)0x7fff001fefdd = t788;
    *(uint8_t*)0x7fff001fefdc = t789;
    *(uint8_t*)0x7fff001fefdb = t790;
    *(uint8_t*)0x7fff001fefda = t791;
    *(uint8_t*)0x7fff001fefd9 = t792;
    *(uint64_t*)0x7fff001fefd8 = v12855;

    // 0x14045c8c9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xc8;
    *(uint64_t*)0x7fff001fee38 = 0x14045c8ce;

    // 0x14045c8d6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xc8;
    *(uint64_t*)0x7fff001feff8 = 0x14045c8da;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t793;
    *(uint8_t*)0x7fff001feff6 = t794;
    *(uint8_t*)0x7fff001feff5 = t795;
    *(uint8_t*)0x7fff001feff4 = t796;
    *(uint8_t*)0x7fff001feff3 = t797;
    *(uint8_t*)0x7fff001feff2 = t798;
    *(uint8_t*)0x7fff001feff1 = t799;
    *(uint64_t*)0x7fff001feff0 = v13122;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t800;
    *(uint8_t*)0x7fff001fefee = t801;
    *(uint8_t*)0x7fff001fefed = t802;
    *(uint8_t*)0x7fff001fefec = t803;
    *(uint8_t*)0x7fff001fefeb = t804;
    *(uint8_t*)0x7fff001fefea = t805;
    *(uint8_t*)0x7fff001fefe9 = t806;
    *(uint64_t*)0x7fff001fefe8 = v13130;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t807;
    *(uint8_t*)0x7fff001fefe6 = t808;
    *(uint8_t*)0x7fff001fefe5 = t809;
    *(uint8_t*)0x7fff001fefe4 = t810;
    *(uint8_t*)0x7fff001fefe3 = t811;
    *(uint8_t*)0x7fff001fefe2 = t812;
    *(uint8_t*)0x7fff001fefe1 = t813;
    *(uint64_t*)0x7fff001fefe0 = v13162;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t814;
    *(uint8_t*)0x7fff001fefde = t815;
    *(uint8_t*)0x7fff001fefdd = t816;
    *(uint8_t*)0x7fff001fefdc = t817;
    *(uint8_t*)0x7fff001fefdb = t818;
    *(uint8_t*)0x7fff001fefda = t819;
    *(uint8_t*)0x7fff001fefd9 = t820;
    *(uint64_t*)0x7fff001fefd8 = v13160;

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
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t844;
    *(uint8_t*)0x0 = t844;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t845;
    *(uint8_t*)0x0 = t845;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t846;
    *(uint8_t*)0x0 = t846;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t847;
    *(uint8_t*)0x0 = t847;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t848;
    *(uint8_t*)0x0 = t848;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t849;
    *(uint8_t*)0x0 = t849;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t850;
    *(uint8_t*)0x0 = t850;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t851;
    *(uint8_t*)0x0 = t851;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t856;
    *(uint8_t*)0x0 = t856;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t857;
    *(uint8_t*)0x0 = t857;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t860;
    *(uint8_t*)0x0 = t860;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t861;
    *(uint8_t*)0x0 = t861;
```
