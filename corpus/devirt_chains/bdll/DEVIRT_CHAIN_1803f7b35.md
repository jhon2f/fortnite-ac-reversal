# Devirtualized pseudocode — chain bdll_1803f7b35

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f7b35` |
| seed | `0xc07481b4b4da8bb3` |
| insns_emulated | `4000` |
| expected_insns | `3196` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180ce8930` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3542 |
| raw mem_writes | 3555 |
| stmts after lifting | 7096 |
| constant-only writes before fold | 4976 |
| constant-only writes after fold  | 4976 |
| byte-stores coalesced | 354 |
| stmts killed by DCE | 3936 |
| CSE duplicate RHS avoided | 25 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xd27fcf9430c9d356
   rdx = 0x3631b852602b82ce
   r12 = 0x7e22735b043d8538
   r13 = 0x1
   rsp = 0x7fff001fec88
   rip = 0x180ce893a
```

## CSE common sub-expressions

```
    t1 = (v3309 + v2059)
    t2 = zext<?>(v4871)
    t3 = zext<?>(v4936)
    t4 = zext<?>(v4944)
    t5 = zext<?>(v4973)
    t6 = concat(extract<63:16>(v4974), (extract<15:0>(v4973) + zext<?>(v5006)))
    t7 = zext<?>(v5020)
    t8 = zext<?>(v5029)
    t9 = zext<?>(v5037)
   t10 = (v7511 - v7518)
   t11 = (v7520 + v7502)
   t12 = (v7668 + v7518)
   t13 = (v7990 - v7680)
   t14 = (v7997 + v7981)
   t15 = (v8275 + v8005)
   t16 = (v9274 + v3313)
   t17 = (v9302 + v9442)
   t18 = (v9581 - v9574)
   t19 = (v9591 + v9583)
   t20 = zext<?>(v9695)
   t21 = zext<?>(v9726)
   t22 = zext<?>(v9753)
   t23 = zext<?>(v9761)
   t24 = zext<?>(v9788)
   t25 = zext<?>(v9796)
   t26 = zext<?>(v9804)
   t27 = (v9809 * v9805)
   t28 = (v9815 * v9805)
   t29 = (v9832 + v9817)
   t30 = (v9896 + v9869)
   t31 = (v9861 + v9908)
   t32 = (v9869 - v9908)
   t33 = (v9898 - v9908)
   t34 = (v10113 + v10106)
   t35 = (v9912 + v10141)
   t36 = (v10121 - v10141)
   t37 = (v10129 - v10141)
   t38 = (v10145 + v10173)
   t39 = (v10161 - v10173)
   t40 = (v10153 - v10173)
   t41 = (v10177 + v10203)
   t42 = (v10193 - v10203)
   t43 = (v10257 - v10250)
   t44 = (v10267 + v10259)
   t45 = (v10319 - v10312)
   t46 = (v10329 + v10321)
   t47 = -(v10382)
   t48 = (v10392 + v10382)
   t49 = (v10106 - v10396)
   t50 = (v10372 * v10382)
   t51 = (v10392 + v10408)
   t52 = (v10412 - v10416)
   t53 = (v10408 + v10432)
   t54 = (v10396 + v10436)
   t55 = (v10398 - v10436)
   t56 = (v10432 + v10416)
   t57 = (v10444 + v10468)
   t58 = (v10460 + v10468)
   t59 = -(v10480)
   t60 = zext<?>(v10988)
   t61 = zext<?>(v10997)
   t62 = zext<?>(v11000)
   t63 = zext<?>(v11008)
   t64 = (v11016 >> 0x1c)
   t65 = zext<?>(v11027)
   t66 = zext<?>(v11036)
   t67 = zext<?>(v11077)
   t68 = (v11069 << 0x1c)
   t69 = (v11009 | v11085)
   t70 = (v11018 >> 0x38)
   t71 = concat(extract<63:8>(v11001), (((~(v11108) & ~(v11112)) == 1) ? 0x1 : 0x0))
   t72 = concat(0x0, (((~(v11108) & ~(v11112)) == 1) ? 0x1 : 0x0))
   t73 = concat(extract<63:8>(v11226), (extract<7:0>(v11226) + (((~(v11108) & ~(v11112)) == 1) ? 0x1 : 0x0)))
   t74 = (v11092 & v11256)
   t75 = zext<?>(v11266)
   t76 = (v11267 << 0x38)
   t77 = (v11258 | v11269)
   t78 = (v11276 * v11283)
   t79 = (v11289 - v10984)
   t80 = (v10962 - v10984)
   t81 = (v10976 + v11315)
   t82 = (v11305 - v11315)
   t83 = (v11335 + v11319)
   t84 = (v11604 - v11597)
   t85 = (v11614 + v11606)
   t86 = (v11955 + v3525)
   t87 = (v11957 + v11951)
   t88 = (v11979 + v11973)
   t89 = (v12498 & 0xf)
   t90 = (v12500 - 0x10)
   t91 = (v12380 - v12507)
   t92 = -(v12507)
   t93 = (v12372 + v12507)
   t94 = (0xf + v12531)
   t95 = (v12548 & 0xfffffffffffffff0)
   t96 = (v12557 >> 0x4)
   t97 = -(v17555)
   t98 = (v17645 + v17555)
   t99 = (v17749 - v17756)
  t100 = (v17857 - v17756)
  t101 = (v17874 - v17774)
  t102 = (v17890 + v17774)
  t103 = (v17864 + v17894)
  t104 = -(v17894)
  t105 = (v17973 + v17910)
  t106 = (v18091 + v18083)
  t107 = (v18286 - v18194)
  t108 = -(v18302)
  t109 = (v18194 + v18308)
  t110 = (v18345 + v18302)
  t111 = (v18353 + v18363)
  t112 = (v18405 - v18398)
  t113 = (v18407 + v18415)
  t114 = (v18415 - v18419)
  t115 = (v18475 + v18483)
  t116 = (v18483 + v18407)
  t117 = (v18501 - v18398)
  t118 = (v18499 - v18398)
  t119 = (v18419 + v18398)
  t120 = (v18511 + v18448)
  t121 = (v18519 - v18545)
  t122 = (v18503 - v18545)
  t123 = (v18527 + v18545)
  t124 = (v18557 - v18575)
  t125 = (v18565 + v18575)
  t126 = (v18595 + v18587)
  t127 = (v18597 + v18605)
  t128 = -(v18658)
  t129 = (v18668 - v18670)
  t130 = (v18682 + v18670)
  t131 = (v18718 - v18712)
  t132 = (v18734 + v18712)
  t133 = (v18716 + v18738)
  t134 = -(v18738)
  t135 = (v18762 + v18746)
  t136 = (v18774 + v18083)
  t137 = (v18790 - v18784)
  t138 = (v18810 - v18784)
  t139 = (v18776 - v18784)
  t140 = (v18784 + v18308)
  t141 = (v18818 - v18806)
  t142 = (v18826 - v18806)
  t143 = (v18834 + v18806)
  t144 = (v18850 - v18866)
  t145 = (v18858 + v18866)
  t146 = (v18880 + v18888)
  t147 = -(v18900)
  t148 = (v18912 + v18900)
  t149 = (v23433 ^ v23429)
  t150 = (v23435 * v23429)
  t151 = (v23446 >> 0x3c)
  t152 = (v23455 >> 0x20)
  t153 = (v23457 >> (zext<64>(extract<7:0>(v23448)) & 0x3f))
  t154 = (v23464 ^ v23442)
  t155 = (v23485 * v23429)
  t156 = (v23498 ^ v23496)
  t157 = (v23500 * v23496)
  t158 = (v23511 >> 0x3c)
  t159 = (v23520 >> 0x20)
  t160 = (v23522 >> (zext<64>(extract<7:0>(v23513)) & 0x3f))
  t161 = (v23538 ^ v23536)
  t162 = (v23540 * v23536)
  t163 = (v23551 >> 0x3c)
  t164 = (v23560 >> 0x20)
  t165 = (v23562 >> (zext<64>(extract<7:0>(v23553)) & 0x3f))
  t166 = (v23529 ^ v23507)
  t167 = (v23576 * v23496)
  t168 = (v23569 ^ v23547)
  t169 = (v23589 * v23536)
  t170 = (v23596 ^ v23492)
  t171 = (v23607 ^ v23600)
  t172 = (v23618 ^ v23616)
  t173 = (v23620 * v23616)
  t174 = (v23631 >> 0x3c)
  t175 = (v23640 >> 0x20)
  t176 = (v23642 >> (zext<64>(extract<7:0>(v23633)) & 0x3f))
  t177 = (v23649 ^ v23627)
  t178 = (v23656 * v23616)
  t179 = (v23663 ^ v23492)
  t180 = (v23674 ^ v23667)
  t181 = (v23587 ^ v23492)
  t182 = (v23696 + v23689)
  t183 = (v23676 | v23609)
  t184 = concat(0x0, ((v23731 == 1) ? 0x1 : 0x0))
  t185 = (v23737 ^ v23735)
  t186 = (v23739 * v23735)
  t187 = (v23750 >> 0x3c)
  t188 = (v23759 >> 0x20)
  t189 = (v23761 >> (zext<64>(extract<7:0>(v23752)) & 0x3f))
  t190 = (v23768 ^ v23746)
  t191 = (v23775 * v23735)
  t192 = (v23782 ^ v23492)
  t193 = concat(0x0, ((v23801 == 1) ? 0x1 : 0x0))
  t194 = zext<?>(v23807)
  t195 = (v23864 ^ v23862)
  t196 = (v23866 * v23862)
  t197 = (v23877 >> 0x3c)
  t198 = (v23886 >> 0x20)
  t199 = (v23888 >> (zext<64>(extract<7:0>(v23879)) & 0x3f))
  t200 = (v23895 ^ v23873)
  t201 = (v23913 * v23862)
  t202 = (v23926 ^ v23924)
  t203 = (v23928 * v23924)
  t204 = (v23939 >> 0x3c)
  t205 = (v23948 >> 0x20)
  t206 = (v23950 >> (zext<64>(extract<7:0>(v23941)) & 0x3f))
  t207 = (v23957 ^ v23935)
  t208 = (v23964 * v23924)
  t209 = (v23920 ^ v23971)
  t210 = (v23984 ^ v23982)
  t211 = (v23986 * v23982)
  t212 = (v23997 >> 0x3c)
  t213 = (v24006 >> 0x20)
  t214 = (v24008 >> (zext<64>(extract<7:0>(v23999)) & 0x3f))
  t215 = (v24022 ^ v23975)
  t216 = (v24015 ^ v23993)
  t217 = (v24031 * v23982)
  t218 = (v24038 ^ v23971)
  t219 = (v24049 ^ v24042)
  t220 = (v23698 * v23808)
  t221 = (v24075 - v24058)
  t222 = (v24051 | v24024)
  t223 = concat(0x0, ((v24118 == 1) ? 0x1 : 0x0))
  t224 = extract<63:56>(v2059)
  t225 = extract<55:48>(v2059)
  t226 = extract<47:40>(v2059)
  t227 = extract<39:32>(v2059)
  t228 = extract<31:24>(v2059)
  t229 = extract<23:16>(v2059)
  t230 = extract<15:8>(v2059)
  t231 = extract<63:56>(v2050)
  t232 = extract<55:48>(v2050)
  t233 = extract<47:40>(v2050)
  t234 = extract<39:32>(v2050)
  t235 = extract<31:24>(v2050)
  t236 = extract<23:16>(v2050)
  t237 = extract<15:8>(v2050)
  t238 = extract<63:56>(v2056)
  t239 = extract<55:48>(v2056)
  t240 = extract<47:40>(v2056)
  t241 = extract<39:32>(v2056)
  t242 = extract<31:24>(v2056)
  t243 = extract<23:16>(v2056)
  t244 = extract<15:8>(v2056)
  t245 = extract<63:56>(v2048)
  t246 = extract<55:48>(v2048)
  t247 = extract<47:40>(v2048)
  t248 = extract<39:32>(v2048)
  t249 = extract<31:24>(v2048)
  t250 = extract<23:16>(v2048)
  t251 = extract<15:8>(v2048)
  t252 = extract<63:56>(v2049)
  t253 = extract<55:48>(v2049)
  t254 = extract<47:40>(v2049)
  t255 = extract<39:32>(v2049)
  t256 = extract<31:24>(v2049)
  t257 = extract<23:16>(v2049)
  t258 = extract<15:8>(v2049)
  t259 = extract<63:56>(v2055)
  t260 = extract<55:48>(v2055)
  t261 = extract<47:40>(v2055)
  t262 = extract<39:32>(v2055)
  t263 = extract<31:24>(v2055)
  t264 = extract<23:16>(v2055)
  t265 = extract<15:8>(v2055)
  t266 = extract<63:56>(v2054)
  t267 = extract<55:48>(v2054)
  t268 = extract<47:40>(v2054)
  t269 = extract<39:32>(v2054)
  t270 = extract<31:24>(v2054)
  t271 = extract<23:16>(v2054)
  t272 = extract<15:8>(v2054)
  t273 = extract<63:56>(v2051)
  t274 = extract<55:48>(v2051)
  t275 = extract<47:40>(v2051)
  t276 = extract<39:32>(v2051)
  t277 = extract<31:24>(v2051)
  t278 = extract<23:16>(v2051)
  t279 = extract<15:8>(v2051)
  t280 = extract<63:56>(v2247)
  t281 = extract<55:48>(v2247)
  t282 = extract<47:40>(v2247)
  t283 = extract<39:32>(v2247)
  t284 = extract<31:24>(v2247)
  t285 = extract<23:16>(v2247)
  t286 = extract<15:8>(v2247)
  t287 = extract<63:56>(v2058)
  t288 = extract<55:48>(v2058)
  t289 = extract<47:40>(v2058)
  t290 = extract<39:32>(v2058)
  t291 = extract<31:24>(v2058)
  t292 = extract<23:16>(v2058)
  t293 = extract<15:8>(v2058)
  t294 = extract<63:56>(v2053)
  t295 = extract<55:48>(v2053)
  t296 = extract<47:40>(v2053)
  t297 = extract<39:32>(v2053)
  t298 = extract<31:24>(v2053)
  t299 = extract<23:16>(v2053)
  t300 = extract<15:8>(v2053)
  t301 = extract<63:56>(v2057)
  t302 = extract<55:48>(v2057)
  t303 = extract<47:40>(v2057)
  t304 = extract<39:32>(v2057)
  t305 = extract<31:24>(v2057)
  t306 = extract<23:16>(v2057)
  t307 = extract<15:8>(v2057)
  t308 = extract<63:56>(v3313)
  t309 = extract<55:48>(v3313)
  t310 = extract<47:40>(v3313)
  t311 = extract<39:32>(v3313)
  t312 = extract<31:24>(v3313)
  t313 = extract<23:16>(v3313)
  t314 = extract<15:8>(v3313)
  t315 = extract<63:56>(v3408)
  t316 = extract<55:48>(v3408)
  t317 = extract<47:40>(v3408)
  t318 = extract<39:32>(v3408)
  t319 = extract<31:24>(v3408)
  t320 = extract<23:16>(v3408)
  t321 = extract<15:8>(v3408)
  t322 = extract<63:56>(v3421)
  t323 = extract<55:48>(v3421)
  t324 = extract<47:40>(v3421)
  t325 = extract<39:32>(v3421)
  t326 = extract<31:24>(v3421)
  t327 = extract<23:16>(v3421)
  t328 = extract<15:8>(v3421)
  t329 = extract<63:56>(v3434)
  t330 = extract<55:48>(v3434)
  t331 = extract<47:40>(v3434)
  t332 = extract<39:32>(v3434)
  t333 = extract<31:24>(v3434)
  t334 = extract<23:16>(v3434)
  t335 = extract<15:8>(v3434)
  t336 = extract<63:56>(v3447)
  t337 = extract<55:48>(v3447)
  t338 = extract<47:40>(v3447)
  t339 = extract<39:32>(v3447)
  t340 = extract<31:24>(v3447)
  t341 = extract<23:16>(v3447)
  t342 = extract<15:8>(v3447)
  t343 = extract<63:56>(v3460)
  t344 = extract<55:48>(v3460)
  t345 = extract<47:40>(v3460)
  t346 = extract<39:32>(v3460)
  t347 = extract<31:24>(v3460)
  t348 = extract<23:16>(v3460)
  t349 = extract<15:8>(v3460)
  t350 = extract<63:56>(v3473)
  t351 = extract<55:48>(v3473)
  t352 = extract<47:40>(v3473)
  t353 = extract<39:32>(v3473)
  t354 = extract<31:24>(v3473)
  t355 = extract<23:16>(v3473)
  t356 = extract<15:8>(v3473)
  t357 = extract<63:56>(v3512)
  t358 = extract<55:48>(v3512)
  t359 = extract<47:40>(v3512)
  t360 = extract<39:32>(v3512)
  t361 = extract<31:24>(v3512)
  t362 = extract<23:16>(v3512)
  t363 = extract<15:8>(v3512)
  t364 = extract<63:56>(v3525)
  t365 = extract<55:48>(v3525)
  t366 = extract<47:40>(v3525)
  t367 = extract<39:32>(v3525)
  t368 = extract<31:24>(v3525)
  t369 = extract<23:16>(v3525)
  t370 = extract<15:8>(v3525)
  t371 = (extract<31:0>(v3421) * 0x44d24581)
  t372 = extract<63:56>(v4872)
  t373 = extract<55:48>(v4872)
  t374 = extract<47:40>(v4872)
  t375 = extract<39:32>(v4872)
  t376 = extract<31:24>(v4871)
  t377 = extract<23:16>(v4871)
  t378 = extract<15:8>(v4871)
  t379 = (v4871 & 0x3ffff)
  t380 = (v4871 >> 0x12)
  t381 = extract<31:0>(v5012)
  t382 = (v5020 << 0x12)
  t383 = (v5029 | v4944)
  t384 = extract<31:24>(v5037)
  t385 = extract<23:16>(v5037)
  t386 = extract<15:8>(v5037)
  t387 = extract<63:56>(v8279)
  t388 = extract<55:48>(v8279)
  t389 = extract<47:40>(v8279)
  t390 = extract<39:32>(v8279)
  t391 = extract<31:24>(v8279)
  t392 = extract<23:16>(v8279)
  t393 = extract<15:8>(v8279)
  t394 = extract<63:56>(v7672)
  t395 = extract<55:48>(v7672)
  t396 = extract<47:40>(v7672)
  t397 = extract<39:32>(v7672)
  t398 = extract<31:24>(v7672)
  t399 = extract<23:16>(v7672)
  t400 = extract<15:8>(v7672)
  t401 = extract<63:56>(v9486)
  t402 = extract<55:48>(v9486)
  t403 = extract<47:40>(v9486)
  t404 = extract<39:32>(v9486)
  t405 = extract<31:24>(v9486)
  t406 = extract<23:16>(v9486)
  t407 = extract<15:8>(v9486)
  t408 = (v4871 >> 0x13)
  t409 = (v9695 ^ v4871)
  t410 = (v9726 << 0x5)
  t411 = (v9753 ^ v9726)
  t412 = (v9761 >> 0x1)
  t413 = (v9788 ^ v9761)
  t414 = extract<63:56>(v10229)
  t415 = extract<55:48>(v10229)
  t416 = extract<47:40>(v10229)
  t417 = extract<39:32>(v10229)
  t418 = extract<31:24>(v10229)
  t419 = extract<23:16>(v10229)
  t420 = extract<15:8>(v10229)
  t421 = extract<63:56>(v10765)
  t422 = extract<55:48>(v10765)
  t423 = extract<47:40>(v10765)
  t424 = extract<39:32>(v10765)
  t425 = extract<31:24>(v10765)
  t426 = extract<23:16>(v10765)
  t427 = extract<15:8>(v10765)
  t428 = extract<31:0>(v10986)
  t429 = (v10997 & 0xfffffff)
  t430 = (v10988 & 0xfffffff)
  t431 = extract<31:0>(v11020)
  t432 = (extract<31:0>(v11020) & 0xfffffff)
  t433 = (0xfffffff & v11027)
  t434 = (v11036 - v11077)
  t435 = extract<63:56>(v11129)
  t436 = extract<55:48>(v11129)
  t437 = extract<47:40>(v11129)
  t438 = extract<39:32>(v11129)
  t439 = extract<31:24>(v11129)
  t440 = extract<23:16>(v11129)
  t441 = extract<15:8>(v11129)
  t442 = extract<63:56>(v11155)
  t443 = extract<55:48>(v11155)
  t444 = extract<47:40>(v11155)
  t445 = extract<39:32>(v11155)
  t446 = extract<31:24>(v11155)
  t447 = extract<23:16>(v11155)
  t448 = extract<15:8>(v11155)
  t449 = extract<63:56>(v10500)
  t450 = extract<55:48>(v10500)
  t451 = extract<47:40>(v10500)
  t452 = extract<39:32>(v10500)
  t453 = extract<31:24>(v10500)
  t454 = extract<23:16>(v10500)
  t455 = extract<15:8>(v10500)
  t456 = (extract<7:0>(v11226) + (((~(v11108) & ~(v11112)) == 1) ? 0x1 : 0x0))
  t457 = zext<?>(v11265)
  t458 = extract<63:56>(v11339)
  t459 = extract<55:48>(v11339)
  t460 = extract<47:40>(v11339)
  t461 = extract<39:32>(v11339)
  t462 = extract<31:24>(v11339)
  t463 = extract<23:16>(v11339)
  t464 = extract<15:8>(v11339)
  t465 = extract<63:56>(v11638)
  t466 = extract<55:48>(v11638)
  t467 = extract<47:40>(v11638)
  t468 = extract<39:32>(v11638)
  t469 = extract<31:24>(v11638)
  t470 = extract<23:16>(v11638)
  t471 = extract<15:8>(v11638)
  t472 = extract<63:56>(v11987)
  t473 = extract<55:48>(v11987)
  t474 = extract<47:40>(v11987)
  t475 = extract<39:32>(v11987)
  t476 = extract<31:24>(v11987)
  t477 = extract<23:16>(v11987)
  t478 = extract<15:8>(v11987)
  t479 = (v12531 - 0x80)
  t480 = extract<63:56>(v12366)
  t481 = extract<55:48>(v12366)
  t482 = extract<47:40>(v12366)
  t483 = extract<39:32>(v12366)
  t484 = extract<31:24>(v12366)
  t485 = extract<23:16>(v12366)
  t486 = extract<15:8>(v12366)
  t487 = extract<63:56>(v12444)
  t488 = extract<55:48>(v12444)
  t489 = extract<47:40>(v12444)
  t490 = extract<39:32>(v12444)
  t491 = extract<31:24>(v12444)
  t492 = extract<23:16>(v12444)
  t493 = extract<15:8>(v12444)
  t494 = extract<63:56>(v12531)
  t495 = extract<55:48>(v12531)
  t496 = extract<47:40>(v12531)
  t497 = extract<39:32>(v12531)
  t498 = extract<31:24>(v12531)
  t499 = extract<23:16>(v12531)
  t500 = extract<15:8>(v12531)
  t501 = extract<63:56>(v12813)
  t502 = extract<55:48>(v12813)
  t503 = extract<47:40>(v12813)
  t504 = extract<39:32>(v12813)
  t505 = extract<31:24>(v12813)
  t506 = extract<23:16>(v12813)
  t507 = extract<15:8>(v12813)
  t508 = extract<63:56>(v12400)
  t509 = extract<55:48>(v12400)
  t510 = extract<47:40>(v12400)
  t511 = extract<39:32>(v12400)
  t512 = extract<31:24>(v12400)
  t513 = extract<23:16>(v12400)
  t514 = extract<15:8>(v12400)
  t515 = extract<63:56>(v12515)
  t516 = extract<55:48>(v12515)
  t517 = extract<47:40>(v12515)
  t518 = extract<39:32>(v12515)
  t519 = extract<31:24>(v12515)
  t520 = extract<23:16>(v12515)
  t521 = extract<15:8>(v12515)
  t522 = extract<63:56>(v12523)
  t523 = extract<55:48>(v12523)
  t524 = extract<47:40>(v12523)
  t525 = extract<39:32>(v12523)
  t526 = extract<31:24>(v12523)
  t527 = extract<23:16>(v12523)
  t528 = extract<15:8>(v12523)
  t529 = extract<63:56>(v12392)
  t530 = extract<55:48>(v12392)
  t531 = extract<47:40>(v12392)
  t532 = extract<39:32>(v12392)
  t533 = extract<31:24>(v12392)
  t534 = extract<23:16>(v12392)
  t535 = extract<15:8>(v12392)
  t536 = extract<63:56>(v12940)
  t537 = extract<55:48>(v12940)
  t538 = extract<47:40>(v12940)
  t539 = extract<39:32>(v12940)
  t540 = extract<31:24>(v12940)
  t541 = extract<23:16>(v12940)
  t542 = extract<15:8>(v12940)
  t543 = extract<63:56>(v12550)
  t544 = extract<55:48>(v12550)
  t545 = extract<47:40>(v12550)
  t546 = extract<39:32>(v12550)
  t547 = extract<31:24>(v12550)
  t548 = extract<23:16>(v12550)
  t549 = extract<15:8>(v12550)
  t550 = extract<63:56>(v12937)
  t551 = extract<55:48>(v12937)
  t552 = extract<47:40>(v12937)
  t553 = extract<39:32>(v12937)
  t554 = extract<31:24>(v12937)
  t555 = extract<23:16>(v12937)
  t556 = extract<15:8>(v12937)
  t557 = extract<63:56>(v12408)
  t558 = extract<55:48>(v12408)
  t559 = extract<47:40>(v12408)
  t560 = extract<39:32>(v12408)
  t561 = extract<31:24>(v12408)
  t562 = extract<23:16>(v12408)
  t563 = extract<15:8>(v12408)
  t564 = extract<63:56>(v12412)
  t565 = extract<55:48>(v12412)
  t566 = extract<47:40>(v12412)
  t567 = extract<39:32>(v12412)
  t568 = extract<31:24>(v12412)
  t569 = extract<23:16>(v12412)
  t570 = extract<15:8>(v12412)
  t571 = extract<63:56>(v13101)
  t572 = extract<55:48>(v13101)
  t573 = extract<47:40>(v13101)
  t574 = extract<39:32>(v13101)
  t575 = extract<31:24>(v13101)
  t576 = extract<23:16>(v13101)
  t577 = extract<15:8>(v13101)
  t578 = extract<63:56>(v12422)
  t579 = extract<55:48>(v12422)
  t580 = extract<47:40>(v12422)
  t581 = extract<39:32>(v12422)
  t582 = extract<31:24>(v12422)
  t583 = extract<23:16>(v12422)
  t584 = extract<15:8>(v12422)
  t585 = extract<63:56>(v13495)
  t586 = extract<55:48>(v13495)
  t587 = extract<47:40>(v13495)
  t588 = extract<39:32>(v13495)
  t589 = extract<31:24>(v13495)
  t590 = extract<23:16>(v13495)
  t591 = extract<15:8>(v13495)
  t592 = extract<63:56>(v13508)
  t593 = extract<55:48>(v13508)
  t594 = extract<47:40>(v13508)
  t595 = extract<39:32>(v13508)
  t596 = extract<31:24>(v13508)
  t597 = extract<23:16>(v13508)
  t598 = extract<15:8>(v13508)
  t599 = extract<63:56>(v13525)
  t600 = extract<55:48>(v13525)
  t601 = extract<47:40>(v13525)
  t602 = extract<39:32>(v13525)
  t603 = extract<31:24>(v13525)
  t604 = extract<23:16>(v13525)
  t605 = extract<15:8>(v13525)
  t606 = extract<63:56>(v13600)
  t607 = extract<55:48>(v13600)
  t608 = extract<47:40>(v13600)
  t609 = extract<39:32>(v13600)
  t610 = extract<31:24>(v13600)
  t611 = extract<23:16>(v13600)
  t612 = extract<15:8>(v13600)
  t613 = extract<63:56>(v13630)
  t614 = extract<55:48>(v13630)
  t615 = extract<47:40>(v13630)
  t616 = extract<39:32>(v13630)
  t617 = extract<31:24>(v13630)
  t618 = extract<23:16>(v13630)
  t619 = extract<15:8>(v13630)
  t620 = extract<63:56>(v13643)
  t621 = extract<55:48>(v13643)
  t622 = extract<47:40>(v13643)
  t623 = extract<39:32>(v13643)
  t624 = extract<31:24>(v13643)
  t625 = extract<23:16>(v13643)
  t626 = extract<15:8>(v13643)
  t627 = extract<63:56>(v13656)
  t628 = extract<55:48>(v13656)
  t629 = extract<47:40>(v13656)
  t630 = extract<39:32>(v13656)
  t631 = extract<31:24>(v13656)
  t632 = extract<23:16>(v13656)
  t633 = extract<15:8>(v13656)
  t634 = extract<63:56>(v13669)
  t635 = extract<55:48>(v13669)
  t636 = extract<47:40>(v13669)
  t637 = extract<39:32>(v13669)
  t638 = extract<31:24>(v13669)
  t639 = extract<23:16>(v13669)
  t640 = extract<15:8>(v13669)
  t641 = extract<63:56>(v17649)
  t642 = extract<55:48>(v17649)
  t643 = extract<47:40>(v17649)
  t644 = extract<39:32>(v17649)
  t645 = extract<31:24>(v17649)
  t646 = extract<23:16>(v17649)
  t647 = extract<15:8>(v17649)
  t648 = extract<63:56>(v17977)
  t649 = extract<55:48>(v17977)
  t650 = extract<47:40>(v17977)
  t651 = extract<39:32>(v17977)
  t652 = extract<31:24>(v17977)
  t653 = extract<23:16>(v17977)
  t654 = extract<15:8>(v17977)
  t655 = extract<63:56>(v18611)
  t656 = extract<55:48>(v18611)
  t657 = extract<47:40>(v18611)
  t658 = extract<39:32>(v18611)
  t659 = extract<31:24>(v18611)
  t660 = extract<23:16>(v18611)
  t661 = extract<15:8>(v18611)
  t662 = extract<63:56>(v18686)
  t663 = extract<55:48>(v18686)
  t664 = extract<47:40>(v18686)
  t665 = extract<39:32>(v18686)
  t666 = extract<31:24>(v18686)
  t667 = extract<23:16>(v18686)
  t668 = extract<15:8>(v18686)
  t669 = extract<63:56>(v18916)
  t670 = extract<55:48>(v18916)
  t671 = extract<47:40>(v18916)
  t672 = extract<39:32>(v18916)
  t673 = extract<31:24>(v18916)
  t674 = extract<23:16>(v18916)
  t675 = extract<15:8>(v18916)
  t676 = extract<63:56>(v19115)
  t677 = extract<55:48>(v19115)
  t678 = extract<47:40>(v19115)
  t679 = extract<39:32>(v19115)
  t680 = extract<31:24>(v19115)
  t681 = extract<23:16>(v19115)
  t682 = extract<15:8>(v19115)
  t683 = extract<63:56>(v19128)
  t684 = extract<55:48>(v19128)
  t685 = extract<47:40>(v19128)
  t686 = extract<39:32>(v19128)
  t687 = extract<31:24>(v19128)
  t688 = extract<23:16>(v19128)
  t689 = extract<15:8>(v19128)
  t690 = extract<63:56>(v18367)
  t691 = extract<55:48>(v18367)
  t692 = extract<47:40>(v18367)
  t693 = extract<39:32>(v18367)
  t694 = extract<31:24>(v18367)
  t695 = extract<23:16>(v18367)
  t696 = extract<15:8>(v18367)
  t697 = extract<63:56>(v19152)
  t698 = extract<55:48>(v19152)
  t699 = extract<47:40>(v19152)
  t700 = extract<39:32>(v19152)
  t701 = extract<31:24>(v19152)
  t702 = extract<23:16>(v19152)
  t703 = extract<15:8>(v19152)
  t704 = extract<63:56>(v18766)
  t705 = extract<55:48>(v18766)
  t706 = extract<47:40>(v18766)
  t707 = extract<39:32>(v18766)
  t708 = extract<31:24>(v18766)
  t709 = extract<23:16>(v18766)
  t710 = extract<15:8>(v18766)
  t711 = extract<63:56>(v19176)
  t712 = extract<55:48>(v19176)
  t713 = extract<47:40>(v19176)
  t714 = extract<39:32>(v19176)
  t715 = extract<31:24>(v19176)
  t716 = extract<23:16>(v19176)
  t717 = extract<15:8>(v19176)
  t718 = extract<63:56>(v18892)
  t719 = extract<55:48>(v18892)
  t720 = extract<47:40>(v18892)
  t721 = extract<39:32>(v18892)
  t722 = extract<31:24>(v18892)
  t723 = extract<23:16>(v18892)
  t724 = extract<15:8>(v18892)
  t725 = extract<63:56>(v19200)
  t726 = extract<55:48>(v19200)
  t727 = extract<47:40>(v19200)
  t728 = extract<39:32>(v19200)
  t729 = extract<31:24>(v19200)
  t730 = extract<23:16>(v19200)
  t731 = extract<15:8>(v19200)
  t732 = extract<63:56>(v19757)
  t733 = extract<55:48>(v19757)
  t734 = extract<47:40>(v19757)
  t735 = extract<39:32>(v19757)
  t736 = extract<31:24>(v19757)
  t737 = extract<23:16>(v19757)
  t738 = extract<15:8>(v19757)
  t739 = extract<63:56>(v20433)
  t740 = extract<55:48>(v20433)
  t741 = extract<47:40>(v20433)
  t742 = extract<39:32>(v20433)
  t743 = extract<31:24>(v20433)
  t744 = extract<23:16>(v20433)
  t745 = extract<15:8>(v20433)
  t746 = extract<63:56>(v20459)
  t747 = extract<55:48>(v20459)
  t748 = extract<47:40>(v20459)
  t749 = extract<39:32>(v20459)
  t750 = extract<31:24>(v20459)
  t751 = extract<23:16>(v20459)
  t752 = extract<15:8>(v20459)
  t753 = extract<63:56>(v20472)
  t754 = extract<55:48>(v20472)
  t755 = extract<47:40>(v20472)
  t756 = extract<39:32>(v20472)
  t757 = extract<31:24>(v20472)
  t758 = extract<23:16>(v20472)
  t759 = extract<15:8>(v20472)
  t760 = extract<63:56>(v20500)
  t761 = extract<55:48>(v20500)
  t762 = extract<47:40>(v20500)
  t763 = extract<39:32>(v20500)
  t764 = extract<31:24>(v20500)
  t765 = extract<23:16>(v20500)
  t766 = extract<15:8>(v20500)
  t767 = extract<63:56>(v20513)
  t768 = extract<55:48>(v20513)
  t769 = extract<47:40>(v20513)
  t770 = extract<39:32>(v20513)
  t771 = extract<31:24>(v20513)
  t772 = extract<23:16>(v20513)
  t773 = extract<15:8>(v20513)
  t774 = extract<63:56>(v20526)
  t775 = extract<55:48>(v20526)
  t776 = extract<47:40>(v20526)
  t777 = extract<39:32>(v20526)
  t778 = extract<31:24>(v20526)
  t779 = extract<23:16>(v20526)
  t780 = extract<15:8>(v20526)
  t781 = extract<63:56>(v23689)
  t782 = extract<55:48>(v23689)
  t783 = extract<47:40>(v23689)
  t784 = extract<39:32>(v23689)
  t785 = extract<31:24>(v23689)
  t786 = extract<23:16>(v23689)
  t787 = extract<15:8>(v23689)
  t788 = (v23786 - v23793)
  t789 = (extract<31:0>(v23805) & extract<31:0>(v23733))
  t790 = extract<63:56>(v23808)
  t791 = extract<55:48>(v23808)
  t792 = extract<47:40>(v23808)
  t793 = extract<39:32>(v23808)
  t794 = extract<31:24>(v23807)
  t795 = extract<23:16>(v23807)
  t796 = extract<15:8>(v23807)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180d819c6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180e339d7: mov rbp, rsp
    rbp = v2770;

    // 0x180e339e1: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x180e339e9: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x180e339f8: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x180e33a26: mov r15, rcx
    r15 = v2840;

    // 0x180e33a3a: mov r10, r11
    r10 = v2792;

    // 0x180e33a6c: mov rdi, rcx
    rdi = v2896;

    // 0x180e33a6f: mov rbx, rcx
    rbx = v2896;

    // 0x180e33a72: xor rdi, rsi
    rdi = v2900;

    // 0x180e33a79: mov rcx, rdi
    rcx = v2913;

    // 0x180e33a80: mov rdx, rdi
    rdx = v2913;

    // 0x180e33a94: mov r9, rbx
    r9 = v2904;

    // 0x180e33a97: xor r9, r8
    r9 = v2942;

    // 0x180e33a9e: mov rcx, r9
    rcx = v2953;

    // 0x180e33aa5: mov r13, r9
    r13 = v2953;

    // 0x180e33ade: mov rdi, rbx
    rdi = v2904;

    // 0x180e33ae1: xor rdi, rdx
    rdi = v3020;

    // 0x180e33ae8: mov rcx, rdi
    rcx = v3042;

    // 0x180e33aef: mov r8, rdi
    r8 = v3042;

    // 0x180e33b17: imul rax, r15
    rax = v2886;

    // 0x180e33b31: mov rdi, rbx
    rdi = v2904;

    // 0x180e33b34: xor rdi, rsi
    rdi = v3140;

    // 0x180e33b3b: mov rcx, rdi
    rcx = v3151;

    // 0x180e33b42: mov r8, rdi
    r8 = v3151;

    // 0x180e33b6d: mov r8, rcx
    r8 = v3212;

    // 0x180e33bca: add rdi, qword ptr [r12 + 8]
    rdi = t1;

    // 0x180e33be4: mov r13, r11
    r13 = v2792;

    // 0x180e33c0b: add rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x180e33c17: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x180e33c22: mov rdi, qword ptr [r12 + 0x38]
    rdi = v2050;

    // 0x180e33c2e: mov rdi, qword ptr [r12 + 0x78]
    rdi = v2048;

    // 0x180e33c3a: mov rdi, qword ptr [r12 + 0x80]
    rdi = v2049;

    // 0x180e33c49: mov rdi, qword ptr [r12 + 0xa0]
    rdi = v2055;

    // 0x180e33c58: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x180e33c67: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2247;

    // 0x180e33c94: mov rdi, qword ptr [r12 + 0x138]
    rdi = v2053;

    // 0x180e33ca3: mov rdi, qword ptr [r12 + 0x178]
    rdi = v2057;

    // 0x180e33cbe: imul rcx, r15
    rcx = v3251;

    // 0x180e33cd0: mov r10, rdi
    r10 = v3557;

    // 0x180e33cd3: xor r10, r8
    r10 = v3559;

    // 0x180e33cda: mov rcx, r10
    rcx = v3570;

    // 0x180e33ce1: mov r9, r10
    r9 = v3570;

    // 0x180e33cf5: mov rbx, rdi
    rbx = v3557;

    // 0x180e33cf8: xor rbx, r11
    rbx = v3599;

    // 0x180e33cff: mov rcx, rbx
    rcx = v3610;

    // 0x180e33d06: mov rax, rbx
    rax = v3610;

    // 0x180e33d0d: shr rax, cl
    rax = v3625;

    // 0x180e33d38: mov r10, rdi
    r10 = v3557;

    // 0x180e33d3b: xor r10, r9
    r10 = v3677;

    // 0x180e33d42: mov rcx, r10
    rcx = v3688;

    // 0x180e33d49: mov r11, r10
    r11 = v3688;

    // 0x180e33d74: mov r11, rdi
    r11 = v3557;

    // 0x180e33d77: xor r11, r10
    r11 = v3744;

    // 0x180e33d7e: mov rcx, r11
    rcx = v3755;

    // 0x180e33d85: mov rbx, r11
    rbx = v3755;

    // 0x180e33db3: mov r15, r14
    r15 = v2807;

    // 0x180e33dbf: mov r8, rdi
    r8 = v3557;

    // 0x180e33dd3: mov r10, rdi
    r10 = v3557;

    // 0x180e33e81: imul rsi, rax
    rsi = v3299;

    // 0x180e33e88: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2842;

    // 0x180e33e8c: imul rdi, rsi
    rdi = v4141;

    // 0x180e33eb5: mov rcx, r10
    rcx = v4173;

    // 0x180e33ee9: mov rax, rdx
    rax = v4199;

    // 0x180e33efe: or r10, r9
    r10 = v4225;

    // 0x180e33f0b: mov rdi, r15
    rdi = v3820;

    // 0x180e33f15: mov r11, qword ptr [rbp - 8]
    r11 = v3270;

    // 0x180e33f26: mov rax, qword ptr [rbp - 0x70]
    rax = v3540;

    // 0x180e33f2a: mov r15, rax
    r15 = v4323;

    // 0x180e33f2d: xor r15, r14
    r15 = v4321;

    // 0x180e33f34: mov rcx, r15
    rcx = v4334;

    // 0x180e33f42: mov r12, r15
    r12 = v4334;

    // 0x180e33f6a: mov r14, rax
    r14 = v4323;

    // 0x180e33f6d: mov r13, rax
    r13 = v4323;

    // 0x180e33f70: xor r14, r11
    r14 = v4395;

    // 0x180e33f77: mov rcx, r14
    rcx = v4408;

    // 0x180e33f7e: mov r15, r14
    r15 = v4408;

    // 0x180e33f93: sub r11, r10
    r11 = v4448;

    // 0x180e33f96: imul r11, rsi
    r11 = v4450;

    // 0x180e33faa: mov rdi, r15
    rdi = v4444;

    // 0x180e33fd2: mov r12, r13
    r12 = v4399;

    // 0x180e33fd5: mov rsi, r13
    rsi = v4399;

    // 0x180e33fd8: xor r12, rax
    r12 = v4509;

    // 0x180e33fdf: mov rcx, r12
    rcx = v4522;

    // 0x180e33fe6: mov r13, r12
    r13 = v4522;

    // 0x180e34026: xor rsi, r12
    rsi = v4609;

    // 0x180e3402d: mov rcx, rsi
    rcx = v4618;

    // 0x180e34034: mov r13, rsi
    r13 = v4618;

    // 0x180e3408e: imul rbx, rcx
    rbx = v4376;

    // 0x180e34092: mov r15, rcx
    r15 = v4739;

    // 0x180e3409c: mov r11, qword ptr [rbp - 0x30]
    r11 = v2842;

    // 0x180e340a0: imul rax, r11
    rax = v4763;

    // 0x180e340bc: add rdx, r9
    rdx = v4795;

    // 0x180e340cc: mov rcx, r9
    rcx = v4795;

    // 0x180e340de: or rcx, rdx
    rcx = v4807;

    // 0x180e340ef: imul eax, dword ptr [rbp - 0xa8], 0x44d24581
    rax = t2;

    // 0x180e340fe: lea esi, [r10 + rax]
    rsi = t2;

    // 0x180e34102: mov rdx, rax
    rdx = v4872;

    // 0x180e3410c: mov ebx, esi
    rbx = t2;

    // 0x180e34112: mov r14, r8
    r14 = v4864;

    // 0x180e3411c: sub esi, eax
    rsi = t2;

    // 0x180e34129: and ebx, eax
    rbx = t3;

    // 0x180e3412b: and esi, eax
    rsi = t4;

    // 0x180e34131: sub rax, rcx
    rax = v4952;

    // 0x180e34134: imul rax, r11
    rax = v4954;

    // 0x180e3413c: shr edx, 0x12
    rdx = t5;

    // 0x180e3414b: adc dx, r10w
    rdx = t6;

    // 0x180e3414f: sub edx, edi
    rdx = t7;

    // 0x180e34151: shl edx, 0x12
    rdx = t8;

    // 0x180e34154: or edx, esi
    rdx = t9;

    // 0x180e34164: mov rdi, qword ptr [rbp - 8]
    rdi = v3270;

    // 0x180e34189: imul r8, r15
    r8 = v5066;

    // 0x180e34190: imul r10, r11
    r10 = v5096;

    // 0x180e34194: mov r11, r9
    r11 = v4795;

    // 0x180e341c0: mov rdi, r11
    rdi = v5108;

    // 0x180e341ca: mov r14, rdi
    r14 = v5161;

    // 0x180e341d8: mov rdi, r11
    rdi = v5108;

    // 0x180e341ef: mov r15, r11
    r15 = v5108;

    // 0x180e342a4: or rcx, rax
    rcx = v5531;

    // 0x180e342b9: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3820;

    // 0x180e342c0: mov r14, qword ptr [rbp - 8]
    r14 = v3270;

    // 0x180e342c4: mov rcx, r14
    rcx = v5569;

    // 0x180e342d7: mov r15, qword ptr [rbp - 0x18]
    r15 = v2857;

    // 0x180e342eb: mov r10, qword ptr [rbp - 0x28]
    r10 = v4739;

    // 0x180e342ef: imul rdx, r10
    rdx = v5583;

    // 0x180e34304: imul r9, qword ptr [rbp - 0x30]
    r9 = v5617;

    // 0x180e34309: mov r13, rsi
    r13 = v5560;

    // 0x180e34315: mov rax, qword ptr [rbp - 0x80]
    rax = v5108;

    // 0x180e34319: mov rsi, rax
    rsi = v5672;

    // 0x180e34327: mov rdx, rax
    rdx = v5672;

    // 0x180e343a0: imul rsi, r10
    rsi = v5848;

    // 0x180e343a7: mov rdi, rdx
    rdi = v5878;

    // 0x180e343b2: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5108;

    // 0x180e343ba: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4864;

    // 0x180e343dd: mov rbx, rsi
    rbx = v5897;

    // 0x180e343e6: imul rdi, qword ptr [rbp - 0x30]
    rdi = v5886;

    // 0x180e343f7: mov rdi, r11
    rdi = v5986;

    // 0x180e3441d: mov r11, rsi
    r11 = v6058;

    // 0x180e34424: or r10, r11
    r10 = v6013;

    // 0x180e34427: mov r11, qword ptr [rbp - 0x10]
    r11 = v5161;

    // 0x180e34440: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5199;

    // 0x180e344bd: or r10, rax
    r10 = v6295;

    // 0x180e344ca: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3820;

    // 0x180e344d1: mov rcx, qword ptr [rbp - 8]
    rcx = v3270;

    // 0x180e344f6: imul rsi, qword ptr [rbp - 0x28]
    rsi = v6332;

    // 0x180e344fe: mov r15, rcx
    r15 = v6362;

    // 0x180e34508: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5161;

    // 0x180e34527: mov r9, qword ptr [rbp - 0x48]
    r9 = v5986;

    // 0x180e3452e: mov r12, qword ptr [rbp - 0x30]
    r12 = v2842;

    // 0x180e34532: imul r15, r12
    r15 = v6370;

    // 0x180e3454f: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5696;

    // 0x180e34592: mov rbx, qword ptr [rbp - 0x90]
    rbx = v5676;

    // 0x180e345c9: mov rdx, qword ptr [rbp - 8]
    rdx = v3270;

    // 0x180e345ee: imul rsi, qword ptr [rbp - 0x28]
    rsi = v6653;

    // 0x180e345fd: imul rdx, r12
    rdx = v6683;

    // 0x180e3460a: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5108;

    // 0x180e34612: mov r9, qword ptr [rbp - 0x98]
    r9 = v4864;

    // 0x180e34639: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5199;

    // 0x180e34653: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5161;

    // 0x180e34682: mov r13, qword ptr [rbp - 0x50]
    r13 = v5696;

    // 0x180e346af: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5969;

    // 0x180e346f7: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2792;

    // 0x180e34719: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3820;

    // 0x180e3473d: mov rdx, qword ptr [rbp - 8]
    rdx = v3270;

    // 0x180e34759: sub rax, r8
    rax = v7141;

    // 0x180e34769: imul r11, qword ptr [rbp - 0x28]
    r11 = v7129;

    // 0x180e34771: add r8, rsi
    r8 = v7058;

    // 0x180e34787: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5108;

    // 0x180e34796: mov r10, r9
    r10 = v6737;

    // 0x180e347bb: mov rax, qword ptr [rbp - 0x38]
    rax = v5199;

    // 0x180e347d9: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5161;

    // 0x180e34849: mov r12, qword ptr [rbp - 0x90]
    r12 = v5676;

    // 0x180e3486f: mov r11, qword ptr [rbp - 0x120]
    r11 = v3525;

    // 0x180e34876: sub r9, r11
    r9 = t10;

    // 0x180e34879: add r9, rax
    r9 = t11;

    // 0x180e34886: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3820;

    // 0x180e348aa: mov r8, qword ptr [rbp - 8]
    r8 = v3270;

    // 0x180e348cd: sub rax, rcx
    rax = v7594;

    // 0x180e348dd: imul rdx, qword ptr [rbp - 0x28]
    rdx = v7586;

    // 0x180e348e5: mov rdx, rcx
    rdx = v7645;

    // 0x180e348f3: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2842;

    // 0x180e348f7: imul r9, rcx
    r9 = v7528;

    // 0x180e348fb: add r9, r11
    r9 = t12;

    // 0x180e348fe: mov r8, r11
    r8 = v7518;

    // 0x180e3492a: mov r10, qword ptr [rbp - 0x38]
    r10 = v5199;

    // 0x180e34943: mov rax, qword ptr [rbp - 0x10]
    rax = v5161;

    // 0x180e34951: mov r15, rax
    r15 = v7788;

    // 0x180e3496b: mov r14, qword ptr [rbp - 0x50]
    r14 = v5696;

    // 0x180e3499a: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v6427;

    // 0x180e349a1: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6691;

    // 0x180e349cd: sub rsi, r8
    rsi = t13;

    // 0x180e349d0: mov r14, r8
    r14 = v7680;

    // 0x180e349dd: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2904;

    // 0x180e349e4: xor rdi, rdx
    rdi = v8007;

    // 0x180e349eb: mov rcx, rdi
    rcx = v8018;

    // 0x180e349f2: mov r10, rdi
    r10 = v8018;

    // 0x180e349fc: add rsi, rax
    rsi = t14;

    // 0x180e34a0d: mov r12, r10
    r12 = v8066;

    // 0x180e34a21: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4173;

    // 0x180e34a28: mov r10, r8
    r10 = v8088;

    // 0x180e34a2b: xor r10, rdi
    r10 = v8086;

    // 0x180e34a32: mov rcx, r10
    rcx = v8099;

    // 0x180e34a39: mov rax, r10
    rax = v8099;

    // 0x180e34a4d: mov r11, r8
    r11 = v8088;

    // 0x180e34a50: xor r11, rdx
    r11 = v8128;

    // 0x180e34a57: mov rcx, r11
    rcx = v8139;

    // 0x180e34a5e: mov rbx, r11
    rbx = v8139;

    // 0x180e34a90: mov rdi, r8
    rdi = v8088;

    // 0x180e34a93: xor rdi, rdx
    rdi = v8206;

    // 0x180e34a9a: mov rcx, rdi
    rcx = v8217;

    // 0x180e34aa1: mov r11, rdi
    r11 = v8217;

    // 0x180e34ac2: mov r13, qword ptr [rbp - 0x30]
    r13 = v2842;

    // 0x180e34ac6: imul rsi, r13
    rsi = v8047;

    // 0x180e34aca: add rsi, r14
    rsi = t15;

    // 0x180e34af8: mov rsi, r8
    rsi = v8088;

    // 0x180e34afb: mov r10, r8
    r10 = v8088;

    // 0x180e34afe: xor r10, rdx
    r10 = v8328;

    // 0x180e34b05: mov rcx, r10
    rcx = v8341;

    // 0x180e34b0c: mov r11, r10
    r11 = v8341;

    // 0x180e34b16: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6709;

    // 0x180e34b1a: mov r8, qword ptr [rbp - 0xb0]
    r8 = v7038;

    // 0x180e34b41: mov r8, rdx
    r8 = v8420;

    // 0x180e34b4e: mov r10, rsi
    r10 = v8330;

    // 0x180e34b51: xor r10, rdx
    r10 = v8424;

    // 0x180e34b58: mov rcx, r10
    rcx = v8435;

    // 0x180e34b5f: mov r11, r10
    r11 = v8435;

    // 0x180e34b69: mov rcx, qword ptr [rbp - 0x148]
    rcx = v7179;

    // 0x180e34b70: mov rsi, qword ptr [rbp - 0x140]
    rsi = v7198;

    // 0x180e34b93: mov rcx, r11
    rcx = v8508;

    // 0x180e34b96: sub rcx, rdi
    rcx = v8526;

    // 0x180e34baa: add rax, rdi
    rax = v8308;

    // 0x180e34bb7: mov r15, qword ptr [rbp - 0x70]
    r15 = v3540;

    // 0x180e34bbb: mov rsi, r15
    rsi = v8560;

    // 0x180e34bbe: xor rsi, rdx
    rsi = v8558;

    // 0x180e34bc5: mov rcx, rsi
    rcx = v8571;

    // 0x180e34bcc: mov r9, rsi
    r9 = v8571;

    // 0x180e34be4: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3820;

    // 0x180e34bf9: sub rdx, rax
    rdx = v8638;

    // 0x180e34bfc: mov rdi, rdx
    rdi = v8640;

    // 0x180e34bff: imul rdi, rcx
    rdi = v8648;

    // 0x180e34c03: sub r9, rax
    r9 = v8611;

    // 0x180e34c20: mov r10, r15
    r10 = v8560;

    // 0x180e34c23: xor r10, rsi
    r10 = v8680;

    // 0x180e34c2a: mov rcx, r10
    rcx = v8691;

    // 0x180e34c31: mov r9, r10
    r9 = v8691;

    // 0x180e34c45: mov r14, r15
    r14 = v8560;

    // 0x180e34c48: xor r14, rbx
    r14 = v8720;

    // 0x180e34c4f: mov rcx, r14
    rcx = v8731;

    // 0x180e34c56: mov r11, r14
    r11 = v8731;

    // 0x180e34c6e: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3395;

    // 0x180e34c75: lea rsi, [rax + rcx]
    rsi = v8782;

    // 0x180e34c7c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4739;

    // 0x180e34c80: mov rbx, r13
    rbx = v8273;

    // 0x180e34c85: mov r12, r8
    r12 = v8672;

    // 0x180e34c88: imul r12, rcx
    r12 = v8805;

    // 0x180e34c8c: mov r14, rcx
    r14 = v8798;

    // 0x180e34c96: mov r10, qword ptr [rbp - 0x108]
    r10 = v4124;

    // 0x180e34caf: imul rdx, rcx
    rdx = v8851;

    // 0x180e34cc6: imul r8, rcx
    r8 = v8912;

    // 0x180e34cee: mov rbx, r15
    rbx = v8560;

    // 0x180e34cf1: xor rbx, r11
    rbx = v8958;

    // 0x180e34cf8: mov rcx, rbx
    rcx = v8969;

    // 0x180e34cff: mov r14, rbx
    r14 = v8969;

    // 0x180e34d2f: mov r14, r15
    r14 = v8560;

    // 0x180e34d32: xor r14, r11
    r14 = v9035;

    // 0x180e34d39: mov rcx, r14
    rcx = v9046;

    // 0x180e34d40: mov r13, r14
    r13 = v9046;

    // 0x180e34d6f: mov r14, rcx
    r14 = v9114;

    // 0x180e34d7c: mov rbx, r15
    rbx = v8560;

    // 0x180e34d7f: xor rbx, r11
    rbx = v9123;

    // 0x180e34d86: mov rcx, rbx
    rcx = v9134;

    // 0x180e34d8d: mov r13, rbx
    r13 = v9134;

    // 0x180e34d94: shr r13, cl
    r13 = v9149;

    // 0x180e34dab: mov rcx, r13
    rcx = v9181;

    // 0x180e34dae: sub rcx, rax
    rcx = v9199;

    // 0x180e34dce: add rax, rsi
    rax = v8924;

    // 0x180e34ddf: add rdx, qword ptr [rbp - 0xe0]
    rdx = t16;

    // 0x180e34df0: mov r10, qword ptr [rbp - 0x88]
    r10 = v2792;

    // 0x180e34e08: mov r11, rcx
    r11 = v9294;

    // 0x180e34e0b: mov rax, qword ptr [rbp - 0x10]
    rax = v8886;

    // 0x180e34e0f: or rax, r14
    rax = v9304;

    // 0x180e34e12: mov rdi, rax
    rdi = v9306;

    // 0x180e34e3a: mov r8, rax
    r8 = v9350;

    // 0x180e34e3d: or r8, qword ptr [rbp - 0x28]
    r8 = v8798;

    // 0x180e34e48: mov rax, qword ptr [rbp - 0x108]
    rax = v4124;

    // 0x180e34e61: or rcx, rdi
    rcx = v9313;

    // 0x180e34e68: imul rdx, rcx
    rdx = v9276;

    // 0x180e34e76: mov r8, r15
    r8 = v8560;

    // 0x180e34e79: xor r8, rdi
    r8 = v9446;

    // 0x180e34e80: mov rcx, r8
    rcx = v9457;

    // 0x180e34e87: mov rsi, r8
    rsi = v9457;

    // 0x180e34e91: add r11, rdx
    r11 = t17;

    // 0x180e34eac: xor r15, rdx
    r15 = v9516;

    // 0x180e34eb3: mov rcx, r15
    rcx = v9525;

    // 0x180e34eba: mov r12, r15
    r12 = v9525;

    // 0x180e34edb: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3408;

    // 0x180e34ee2: sub rsi, rcx
    rsi = t18;

    // 0x180e34eef: add rdx, rsi
    rdx = t19;

    // 0x180e34ef2: mov rsi, qword ptr [rbp - 0x158]
    rsi = v4690;

    // 0x180e34ef9: or rsi, qword ptr [rbp - 0x160]
    rsi = v4589;

    // 0x180e34f00: or rsi, qword ptr [rbp - 0xd8]
    rsi = v4489;

    // 0x180e34f0f: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8859;

    // 0x180e34f2e: mov r8, rax
    r8 = v9655;

    // 0x180e34f34: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3820;

    // 0x180e34f40: mov rsi, qword ptr [rbp - 0x150]
    rsi = v4872;

    // 0x180e34f47: mov eax, esi
    rax = t2;

    // 0x180e34f49: shr eax, cl
    rax = t20;

    // 0x180e34f4f: add r8, rdx
    r8 = v9663;

    // 0x180e34f59: xor eax, esi
    rax = t21;

    // 0x180e34f63: mov edx, eax
    rdx = t21;

    // 0x180e34f65: shl edx, cl
    rdx = t22;

    // 0x180e34f67: xor edx, eax
    rdx = t23;

    // 0x180e34f71: mov eax, edx
    rax = t23;

    // 0x180e34f73: shr eax, cl
    rax = t24;

    // 0x180e34f75: xor eax, edx
    rax = t25;

    // 0x180e34f77: rol eax, 2
    rax = t26;

    // 0x180e34f84: imul rcx, rax
    rcx = t27;

    // 0x180e34f92: imul rdx, rax
    rdx = t28;

    // 0x180e34fb0: mov rax, qword ptr [rbp - 0x38]
    rax = v8479;

    // 0x180e34fb4: or rax, qword ptr [rbp - 0x78]
    rax = v3212;

    // 0x180e34fb8: add rsi, rdx
    rsi = t29;

    // 0x180e34fbf: add rcx, rsi
    rcx = v9811;

    // 0x180e34fc2: sub rdx, rsi
    rdx = v9817;

    // 0x180e34fdf: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3421;

    // 0x180e34fe6: add rbx, rdx
    rbx = t30;

    // 0x180e34fe9: mov r14, rbx
    r14 = v9898;

    // 0x180e34fec: imul r14, qword ptr [rbp - 8]
    r14 = v9906;

    // 0x180e34ff1: add rcx, r14
    rcx = t31;

    // 0x180e34ff4: mov r15, r10
    r15 = v9286;

    // 0x180e35007: mov r11, r15
    r11 = v9920;

    // 0x180e35014: mov r9, rdi
    r9 = v9888;

    // 0x180e35079: or rax, rdi
    rax = v10099;

    // 0x180e3507c: sub rdx, r14
    rdx = t32;

    // 0x180e3507f: sub rbx, r14
    rbx = t33;

    // 0x180e35082: add rdx, rax
    rdx = t34;

    // 0x180e35085: mov rsi, rdx
    rsi = v10129;

    // 0x180e35088: mov r10, qword ptr [rbp - 0x28]
    r10 = v8798;

    // 0x180e3508c: imul rsi, r10
    rsi = v10137;

    // 0x180e35090: add rcx, rsi
    rcx = t35;

    // 0x180e35093: sub rbx, rsi
    rbx = t36;

    // 0x180e35096: sub rdx, rsi
    rdx = t37;

    // 0x180e35099: mov rsi, rbx
    rsi = v10153;

    // 0x180e3509c: mov r9, qword ptr [rbp - 0x20]
    r9 = v8859;

    // 0x180e350a0: imul rsi, r9
    rsi = v10169;

    // 0x180e350a4: add rcx, rsi
    rcx = t38;

    // 0x180e350a7: sub rdx, rsi
    rdx = t39;

    // 0x180e350aa: sub rbx, rsi
    rbx = t40;

    // 0x180e350ad: mov r8, qword ptr [rbp - 0x10]
    r8 = v8886;

    // 0x180e350b1: imul rdx, r8
    rdx = v10185;

    // 0x180e350b5: add rcx, rdx
    rcx = t41;

    // 0x180e350b8: sub rbx, rdx
    rbx = t42;

    // 0x180e350bb: mov r11, qword ptr [rbp - 0x18]
    r11 = v9163;

    // 0x180e350c3: add rbx, rcx
    rbx = v10207;

    // 0x180e350da: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3434;

    // 0x180e350e1: sub rsi, rcx
    rsi = t43;

    // 0x180e350ee: add rdx, rsi
    rdx = t44;

    // 0x180e35102: add rsi, rdx
    rsi = v10287;

    // 0x180e35119: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3447;

    // 0x180e35120: sub rsi, rcx
    rsi = t45;

    // 0x180e3512d: add rdx, rsi
    rdx = t46;

    // 0x180e35141: add rsi, rdx
    rsi = v10345;

    // 0x180e35159: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4173;

    // 0x180e35164: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3460;

    // 0x180e3516b: sub rdx, rdi
    rdx = t47;

    // 0x180e3516e: imul rdx, qword ptr [rbp - 8]
    rdx = v10384;

    // 0x180e35173: lea rcx, [rdx + rdi]
    rcx = t48;

    // 0x180e35177: sub rax, rcx
    rax = t49;

    // 0x180e3517a: mov rsi, rax
    rsi = v10398;

    // 0x180e3517d: imul rsi, r10
    rsi = v10406;

    // 0x180e35181: imul r13, rdi
    r13 = t50;

    // 0x180e35185: add rdx, rsi
    rdx = t51;

    // 0x180e35188: sub r13, rdx
    r13 = t52;

    // 0x180e3518b: imul r13, r9
    r13 = v10424;

    // 0x180e3518f: add rsi, r13
    rsi = t53;

    // 0x180e35192: add rcx, rsi
    rcx = t54;

    // 0x180e35195: sub rax, rsi
    rax = t55;

    // 0x180e35198: add r13, rdx
    r13 = t56;

    // 0x180e3519b: imul rax, r8
    rax = v10452;

    // 0x180e3519f: add rcx, rax
    rcx = t57;

    // 0x180e351a2: add r13, rax
    r13 = t58;

    // 0x180e351a5: neg r13
    r13 = t59;

    // 0x180e351ac: add r13, rcx
    r13 = v10472;

    // 0x180e351af: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3540;

    // 0x180e351c9: mov rdi, rcx
    rdi = v10508;

    // 0x180e351e4: mov r8, r15
    r8 = v10376;

    // 0x180e351f7: mov rsi, rcx
    rsi = v10508;

    // 0x180e35207: mov rbx, rcx
    rbx = v10602;

    // 0x180e3523b: mov rbx, rax
    rbx = v10678;

    // 0x180e3524f: or r10, r9
    r10 = v10723;

    // 0x180e35260: mov rax, qword ptr [rbp - 0x118]
    rax = v7058;

    // 0x180e35267: mov r8, qword ptr [rbp - 0x68]
    r8 = v7682;

    // 0x180e3526b: mov r11, qword ptr [rbp - 0xc8]
    r11 = v8279;

    // 0x180e35298: mov rax, qword ptr [rbp - 0x70]
    rax = v3540;

    // 0x180e352e7: or r10, rax
    r10 = v10925;

    // 0x180e35306: mov rbx, qword ptr [rbp - 0x170]
    rbx = v3473;

    // 0x180e3530d: add rbx, rdi
    rbx = v10960;

    // 0x180e35310: mov rax, qword ptr [rbp - 0xb0]
    rax = v9370;

    // 0x180e35317: imul rax, rbx
    rax = v10962;

    // 0x180e3531b: add r10, rax
    r10 = v10972;

    // 0x180e3531e: mov r11, rax
    r11 = v10972;

    // 0x180e35321: mov r8, qword ptr [rbp - 0x128]
    r8 = v3460;

    // 0x180e35328: add edx, r8d
    rdx = t60;

    // 0x180e3532b: mov eax, r8d
    rax = t61;

    // 0x180e3532e: and eax, r12d
    rax = t62;

    // 0x180e35331: and edx, r12d
    rdx = t63;

    // 0x180e35334: mov r9, r8
    r9 = v10986;

    // 0x180e35337: mov r14, r8
    r14 = v10986;

    // 0x180e3533a: shr r9, 0x1c
    r9 = t64;

    // 0x180e3533e: add ecx, r9d
    rcx = t65;

    // 0x180e35341: and r9d, r12d
    r9 = t66;

    // 0x180e3534d: add ecx, dword ptr [rbp - 0xe8]
    rcx = t65;

    // 0x180e35353: add ecx, r8d
    rcx = t65;

    // 0x180e35356: and r12d, ecx
    r12 = t67;

    // 0x180e35359: shl rcx, 0x1c
    rcx = t68;

    // 0x180e3535d: or rdx, rcx
    rdx = t69;

    // 0x180e35360: shr r14, 0x38
    r14 = t70;

    // 0x180e35367: mov r15, qword ptr [rbp - 0x168]
    r15 = v2673;

    // 0x180e3536e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9255;

    // 0x180e35375: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v9486;

    // 0x180e35380: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v9707;

    // 0x180e3538b: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v10229;

    // 0x180e35396: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v10291;

    // 0x180e353a4: mov rcx, qword ptr [rbp - 0x100]
    rcx = v10353;

    // 0x180e353b9: seta al
    rax = t71;

    // 0x180e353bc: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v10785;

    // 0x180e353cf: add r14b, sil
    r14 = v11099;

    // 0x180e353d5: or r8b, al
    r8 = t72;

    // 0x180e353d8: add r14b, r8b
    r14 = t73;

    // 0x180e353e5: and rdx, rax
    rdx = t74;

    // 0x180e353e8: movzx eax, r14b
    rax = t75;

    // 0x180e353ec: shl rax, 0x38
    rax = t76;

    // 0x180e353f0: or rdx, rax
    rdx = t77;

    // 0x180e353fd: imul rdx, rax
    rdx = t78;

    // 0x180e35401: add rdx, rdi
    rdx = v11285;

    // 0x180e35404: sub rdx, r11
    rdx = t79;

    // 0x180e35407: sub rbx, r11
    rbx = t80;

    // 0x180e3540a: mov r13, qword ptr [rbp - 0x20]
    r13 = v8859;

    // 0x180e3540e: imul rdx, r13
    rdx = v11297;

    // 0x180e35412: add r10, rdx
    r10 = t81;

    // 0x180e35415: sub rbx, rdx
    rbx = t82;

    // 0x180e35418: imul rbx, qword ptr [rbp - 0xc0]
    rbx = v11327;

    // 0x180e35420: add rbx, r10
    rbx = t83;

    // 0x180e3545a: mov r11, qword ptr [rbp - 0x48]
    r11 = v9424;

    // 0x180e3545e: imul rax, r11
    rax = v11360;

    // 0x180e3546f: mov r10, qword ptr [rbp - 0x40]
    r10 = v3820;

    // 0x180e35476: mov r8, qword ptr [rbp - 0x180]
    r8 = v3499;

    // 0x180e3548a: mov rax, qword ptr [rbp - 0x188]
    rax = v3486;

    // 0x180e354a4: mov r8, rax
    r8 = v11441;

    // 0x180e354b6: mov rax, qword ptr [rbp - 0x108]
    rax = v4124;

    // 0x180e354bf: mov r9, qword ptr [rbp - 0xe0]
    r9 = v9350;

    // 0x180e354cd: mov rbx, qword ptr [rbp - 0x18]
    rbx = v9163;

    // 0x180e354d6: mov rax, r9
    rax = v11501;

    // 0x180e354e0: or rdx, r8
    rdx = v11515;

    // 0x180e354e3: add rax, rsi
    rax = v11402;

    // 0x180e354e6: adc rdx, rdi
    rdx = v11419;

    // 0x180e35525: mov rdx, qword ptr [rbp - 0x190]
    rdx = v3512;

    // 0x180e3552c: sub rdx, rax
    rdx = t84;

    // 0x180e35539: add rcx, rdx
    rcx = t85;

    // 0x180e35549: imul rcx, r11
    rcx = v11616;

    // 0x180e3554d: add rdx, rcx
    rdx = v11634;

    // 0x180e3556e: mov r8, qword ptr [rbp - 0x130]
    r8 = v2794;

    // 0x180e35575: sub rdx, r8
    rdx = v11666;

    // 0x180e35578: mov r14, qword ptr [rbp - 0x78]
    r14 = v3212;

    // 0x180e35580: add r8, rdx
    r8 = v11680;

    // 0x180e35583: sub rcx, r8
    rcx = v11659;

    // 0x180e35593: mov r9, qword ptr [rbp - 0x38]
    r9 = v8479;

    // 0x180e3559b: mov r11, qword ptr [rbp - 0x80]
    r11 = v5108;

    // 0x180e3559f: sub r11, r8
    r11 = v11716;

    // 0x180e355a2: sub r11, rax
    r11 = v11718;

    // 0x180e355af: lea rsi, [r11 + rcx]
    rsi = v11734;

    // 0x180e355b3: imul rsi, qword ptr [rbp - 8]
    rsi = v11736;

    // 0x180e355b8: mov r10, qword ptr [rbp - 0x70]
    r10 = v3540;

    // 0x180e355bc: sub r10, r8
    r10 = v11742;

    // 0x180e355bf: sub r10, rax
    r10 = v11744;

    // 0x180e355c9: mov r12, qword ptr [rbp - 0x28]
    r12 = v8798;

    // 0x180e355d1: sub rcx, rdi
    rcx = v11734;

    // 0x180e355d4: add r11, rcx
    r11 = v11776;

    // 0x180e355da: add rdx, rax
    rdx = v11712;

    // 0x180e355dd: add rdx, rsi
    rdx = v11738;

    // 0x180e355e3: add rax, r8
    rax = v11684;

    // 0x180e355e6: mov rdx, r11
    rdx = v11784;

    // 0x180e355ec: add rax, rsi
    rax = v11738;

    // 0x180e355ef: add rax, rdi
    rax = v11842;

    // 0x180e355f6: sub r10, rdx
    r10 = v11792;

    // 0x180e355f9: sub rcx, rdx
    rcx = v11816;

    // 0x180e355fc: add rax, rdx
    rax = v11850;

    // 0x180e355ff: mov r13, qword ptr [rbp - 0x10]
    r13 = v8886;

    // 0x180e35607: sub rcx, r10
    rcx = v11870;

    // 0x180e3560a: add rax, r10
    rax = v11878;

    // 0x180e3561e: add rdx, rcx
    rdx = v11918;

    // 0x180e35632: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2792;

    // 0x180e35655: add rdx, qword ptr [rbp - 0x120]
    rdx = t86;

    // 0x180e3565c: add rdx, rcx
    rdx = t87;

    // 0x180e3565f: imul rdx, qword ptr [rbp - 0x48]
    rdx = v11965;

    // 0x180e35671: add rcx, rdx
    rcx = t88;

    // 0x180e35690: mov rdx, qword ptr [rbp - 0x90]
    rdx = v8508;

    // 0x180e35697: sub rdx, rcx
    rdx = v12020;

    // 0x180e356ab: add rax, rcx
    rax = v12016;

    // 0x180e356c6: add rcx, rdx
    rcx = v12058;

    // 0x180e356cd: sub rdx, rcx
    rdx = v12054;

    // 0x180e356da: lea r8, [rdx + rsi]
    r8 = v12080;

    // 0x180e356de: mov r11, qword ptr [rbp - 8]
    r11 = v8620;

    // 0x180e356e2: imul r8, r11
    r8 = v12082;

    // 0x180e356f7: imul r9, r12
    r9 = v12100;

    // 0x180e35701: mov r10, qword ptr [rbp - 0x20]
    r10 = v8859;

    // 0x180e35705: imul rsi, r10
    rsi = v12114;

    // 0x180e35709: or r10, r11
    r10 = v12122;

    // 0x180e35716: sub r11, rax
    r11 = v12135;

    // 0x180e35719: imul r10, r11
    r10 = v12137;

    // 0x180e3571d: mov r11, qword ptr [rbp - 0xd0]
    r11 = v9181;

    // 0x180e35724: sub r11, rax
    r11 = v12149;

    // 0x180e3572a: mov rbx, r11
    rbx = v12159;

    // 0x180e3573a: add rax, qword ptr [rbp - 0x138]
    rax = v3395;

    // 0x180e35751: mov rbx, qword ptr [rbp - 0x18]
    rbx = v9163;

    // 0x180e35759: add r10, r11
    r10 = v12197;

    // 0x180e35769: imul rdi, r13
    rdi = v12238;

    // 0x180e35781: add rcx, qword ptr [rbp - 0x198]
    rcx = v3376;

    // 0x180e35798: add rcx, rax
    rcx = v12312;

    // 0x180e357a8: mov r12, r15
    r12 = v11114;

    // 0x180e357b2: pop rbp
    rbp = v2057;

    // 0x1803caf11: mov rsp, r12
    rsp = v12338;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v11129;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11142;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11155;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11168;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v11181;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v10500;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v11339;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v11390;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v11638;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v11922;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v11987;

    // 0x1802925d0: mov rax, rcx
    rax = v12380;

    // 0x1802925d3: mov r9, rcx
    r9 = v12380;

    // 0x180292896: mov r9, rcx
    r9 = v12380;

    // 0x180292899: and r9, 0xf
    r9 = t89;

    // 0x18029289d: sub r9, 0x10
    r9 = t90;

    // 0x1802928a1: sub rcx, r9
    rcx = t91;

    // 0x1802928a4: sub rdx, r9
    rdx = t92;

    // 0x1802928a7: add r8, r9
    r8 = t93;

    // 0x1802928fe: lea r9, [r8 + 0xf]
    r9 = t94;

    // 0x180292902: and r9, 0xfffffffffffffff0
    r9 = t95;

    // 0x180292906: mov r11, r9
    r11 = v12550;

    // 0x180292909: shr r11, 4
    r11 = t96;

    // 0x180390143: pop rax
    rax = v12444;

    // 0x18039025e: pop rbx
    rbx = v12400;

    // 0x18039025f: pop rax
    rax = v12813;

    // 0x1803901b4: pop rax
    rax = v12940;

    // 0x18127f396: mov rax, qword ptr [r12]
    rax = v13367;

    // 0x181650430: mov rbp, rsp
    rbp = v13460;

    // 0x18165043a: mov rax, qword ptr [r12]
    rax = v13400;

    // 0x181650445: mov rax, qword ptr [r12 + 8]
    rax = v12366;

    // 0x181650451: mov rax, qword ptr [r12 + 0x38]
    rax = v12531;

    // 0x18165045a: mov rdi, qword ptr [r12 + 0x50]
    rdi = v12924;

    // 0x18165045f: movups xmm0, xmmword ptr [r12 + 0x58]
    zmm0 = 0x0;

    // 0x181650465: mov rax, qword ptr [r12 + 0x78]
    rax = v12515;

    // 0x181650471: mov r10, qword ptr [r12 + 0xc0]
    r10 = v13088;

    // 0x181650479: mov r8, qword ptr [r12 + 0x198]
    r8 = v13421;

    // 0x18165049c: mov rax, r10
    rax = v13538;

    // 0x1816504bf: mov rcx, qword ptr [r12 + 0x80]
    rcx = v12523;

    // 0x1816504ce: imul rdx, r9
    rdx = v13592;

    // 0x1816504d2: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v12388;

    // 0x1816504e1: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v12550;

    // 0x1816504f0: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v12937;

    // 0x1816504ff: mov rcx, qword ptr [r12 + 0x170]
    rcx = v13101;

    // 0x18165050e: mov rcx, qword ptr [r12 + 0x178]
    rcx = v12422;

    // 0x181650559: imul rdx, r9
    rdx = v13720;

    // 0x18165057e: imul rdx, r9
    rdx = v13781;

    // 0x1816505f1: mov rsi, rdi
    rsi = v13521;

    // 0x18165066c: imul rcx, r9
    rcx = v13834;

    // 0x181650674: imul r14, r9
    r14 = v13861;

    // 0x181650678: imul rsi, r9
    rsi = v13967;

    // 0x18165068d: mov rax, rdx
    rax = v14086;

    // 0x181650694: mov rdi, rax
    rdi = v14118;

    // 0x1816506a5: mov rax, rdx
    rax = v14086;

    // 0x1816506af: mov rax, rdx
    rax = v14086;

    // 0x1816506bd: sub rcx, rdx
    rcx = v14177;

    // 0x1816506c0: mov r8, rdx
    r8 = v14086;

    // 0x1816506de: mov r13, rdx
    r13 = v14086;

    // 0x1816506f6: mov rsi, rdx
    rsi = v14086;

    // 0x1816506f9: xor rsi, r10
    rsi = v14277;

    // 0x181650700: mov rcx, rsi
    rcx = v14288;

    // 0x181650707: mov rdi, rsi
    rdi = v14288;

    // 0x18165071b: xor rdx, r9
    rdx = v14317;

    // 0x181650722: mov rcx, rdx
    rcx = v14326;

    // 0x181650729: mov rax, rdx
    rax = v14326;

    // 0x18165075b: mov rdx, r8
    rdx = v14187;

    // 0x18165075e: mov r9, r8
    r9 = v14187;

    // 0x181650765: xor rdx, rax
    rdx = v14393;

    // 0x18165076c: mov rcx, rdx
    rcx = v14417;

    // 0x181650773: mov r8, rdx
    r8 = v14417;

    // 0x18165079e: mov r8, r9
    r8 = v14397;

    // 0x1816507a1: xor r8, rax
    r8 = v14473;

    // 0x1816507a8: mov rcx, r8
    rcx = v14484;

    // 0x1816507af: mov r9, r8
    r9 = v14484;

    // 0x1816507ed: mov rcx, qword ptr [rbp - 0x88]
    rcx = v13540;

    // 0x181650818: imul r12, rax
    r12 = v14063;

    // 0x181650823: imul rdx, qword ptr [rbp - 0x38]
    rdx = v14654;

    // 0x18165082b: mov rax, qword ptr [rbp - 0x20]
    rax = v13985;

    // 0x18165082f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v14092;

    // 0x181650841: mov rdx, rcx
    rdx = v14686;

    // 0x181650844: mov rsi, rcx
    rsi = v14686;

    // 0x181650847: xor rdx, rax
    rdx = v14688;

    // 0x18165084e: mov rcx, rdx
    rcx = v14701;

    // 0x181650855: mov rdi, rdx
    rdi = v14701;

    // 0x18165086d: mov rbx, rcx
    rbx = v14732;

    // 0x18165087b: mov r8, rdi
    r8 = v14760;

    // 0x181650888: mov rdx, rsi
    rdx = v14692;

    // 0x18165088b: mov rdi, rsi
    rdi = v14692;

    // 0x18165088e: xor rdx, rax
    rdx = v14766;

    // 0x181650895: mov rcx, rdx
    rcx = v14779;

    // 0x18165089c: mov rsi, rdx
    rsi = v14779;

    // 0x1816508b0: mov r9, r8
    r9 = v14764;

    // 0x1816508ca: mov rsi, rdi
    rsi = v14770;

    // 0x1816508cd: mov r8, rdi
    r8 = v14770;

    // 0x1816508d4: xor rsi, rax
    rsi = v14837;

    // 0x1816508db: mov rcx, rsi
    rcx = v14861;

    // 0x1816508e2: mov rdi, rsi
    rdi = v14861;

    // 0x181650919: mov rsi, r8
    rsi = v14841;

    // 0x18165091c: xor rsi, rdx
    rsi = v14944;

    // 0x181650923: mov rcx, rsi
    rcx = v14955;

    // 0x18165092a: mov rdi, rsi
    rdi = v14955;

    // 0x181650955: mov r10, qword ptr [rcx + r11]
    r10 = v9370;

    // 0x181650980: mov rax, r10
    rax = v15014;

    // 0x1816509b2: mov rcx, qword ptr [rbp - 0x80]
    rcx = v14187;

    // 0x1816509be: mov rdx, rsi
    rdx = v15143;

    // 0x1816509c5: mov r12, rdx
    r12 = v15152;

    // 0x1816509c8: sub r12, rsi
    r12 = v15159;

    // 0x1816509cb: sub r12, rsi
    r12 = v15161;

    // 0x1816509ce: mov r9, qword ptr [rbp - 0x10]
    r9 = v14142;

    // 0x1816509e3: mov rax, r14
    rax = v15188;

    // 0x1816509e6: sub rax, r9
    rax = v15195;

    // 0x1816509e9: sub rax, r9
    rax = v15197;

    // 0x1816509fa: sub rdx, rsi
    rdx = v15152;

    // 0x1816509fd: mov r13, rsi
    r13 = v15143;

    // 0x181650a04: mov rcx, rdx
    rcx = v15234;

    // 0x181650a0b: mov rdi, rax
    rdi = v15205;

    // 0x181650a12: add rdi, r12
    rdi = v15169;

    // 0x181650a24: mov rcx, rdi
    rcx = v15273;

    // 0x181650a3a: sub r14, r9
    r14 = v15188;

    // 0x181650a3d: mov rsi, qword ptr [rbp - 0x70]
    rsi = v14118;

    // 0x181650a4b: mov r8, r14
    r8 = v15318;

    // 0x181650a52: mov rbx, rdx
    rbx = v15234;

    // 0x181650a6a: add r14, rdx
    r14 = v15234;

    // 0x181650a6d: add r14, rdi
    r14 = v15360;

    // 0x181650a70: add r14, rax
    r14 = v15335;

    // 0x181650a73: add rbx, r8
    rbx = v15344;

    // 0x181650a76: add rbx, r14
    rbx = v15397;

    // 0x181650a79: mov rax, qword ptr [rbp - 0x80]
    rax = v14187;

    // 0x181650a86: sub rbx, rax
    rbx = v15413;

    // 0x181650a89: mov r12, rax
    r12 = v15430;

    // 0x181650a8c: mov r14, rsi
    r14 = v15328;

    // 0x181650a92: sub rbx, rax
    rbx = v15437;

    // 0x181650aa3: mov rdx, qword ptr [rbp - 8]
    rdx = v15143;

    // 0x181650acd: mov r9, rdx
    r9 = v15495;

    // 0x181650ade: mov rdx, qword ptr [rbp - 0x10]
    rdx = v14142;

    // 0x181650aea: mov rsi, r12
    rsi = v15445;

    // 0x181650b29: or rbx, r11
    rbx = v15304;

    // 0x181650b36: mov r14, rbx
    r14 = v15710;

    // 0x181650b39: xor r14, r8
    r14 = v15717;

    // 0x181650b40: mov rcx, r14
    rcx = v15728;

    // 0x181650b47: mov rsi, r14
    rsi = v15728;

    // 0x181650b5b: mov r13, rbx
    r13 = v15710;

    // 0x181650b5e: xor r13, r9
    r13 = v15757;

    // 0x181650b65: mov rcx, r13
    rcx = v15768;

    // 0x181650b6c: mov rax, r13
    rax = v15768;

    // 0x181650b9e: mov r9, rbx
    r9 = v15710;

    // 0x181650ba1: xor r9, rsi
    r9 = v15835;

    // 0x181650ba8: mov rcx, r9
    rcx = v15846;

    // 0x181650baf: mov r14, r9
    r14 = v15846;

    // 0x181650bdd: xor rbx, r8
    rbx = v15909;

    // 0x181650be4: mov rcx, rbx
    rcx = v15918;

    // 0x181650beb: mov r9, rbx
    r9 = v15918;

    // 0x181650c29: imul rax, qword ptr [rbp - 0x50]
    rax = v15215;

    // 0x181650c32: mov rcx, qword ptr [rbp - 0x58]
    rcx = v15059;

    // 0x181650c36: sub r10, rcx
    r10 = v16030;

    // 0x181650c3c: add rcx, qword ptr [rbp - 0x20]
    rcx = v13985;

    // 0x181650c40: mov r15, qword ptr [rbp - 0x38]
    r15 = v13559;

    // 0x181650c44: imul r10, r15
    r10 = v16048;

    // 0x181650c48: mov r13, qword ptr [r10 + rcx]
    r13 = v9370;

    // 0x181650c56: mov rdx, r13
    rdx = v16070;

    // 0x181650c60: mov rcx, rdx
    rcx = v16083;

    // 0x181650c67: mov rsi, rdx
    rsi = v16083;

    // 0x181650c7e: mov rdi, r13
    rdi = v16070;

    // 0x181650c88: mov rcx, rdi
    rcx = v16130;

    // 0x181650c8f: mov r8, rdi
    r8 = v16130;

    // 0x181650cae: mov rdx, r13
    rdx = v16070;

    // 0x181650cb8: mov rcx, rdx
    rcx = v16185;

    // 0x181650cbf: mov rdi, rdx
    rdi = v16185;

    // 0x181650ce0: mov r9, rax
    r9 = v16234;

    // 0x181650cf4: mov rdx, r13
    rdx = v16070;

    // 0x181650cfe: mov rcx, rdx
    rcx = v16265;

    // 0x181650d05: mov rdi, rdx
    rdi = v16265;

    // 0x181650d53: mov r8, r13
    r8 = v16070;

    // 0x181650d5d: mov rcx, r8
    rcx = v16387;

    // 0x181650d64: mov r9, r8
    r9 = v16387;

    // 0x181650d96: mov rdi, rcx
    rdi = v16458;

    // 0x181650da7: mov r12, qword ptr [rbp - 0x28]
    r12 = v14770;

    // 0x181650dab: mov rsi, r12
    rsi = v16480;

    // 0x181650dae: xor rsi, rax
    rsi = v16478;

    // 0x181650db5: mov rcx, rsi
    rcx = v16491;

    // 0x181650dbc: mov r8, rsi
    r8 = v16491;

    // 0x181650dd9: mov rax, r8
    rax = v16531;

    // 0x181650ddc: sub rax, rdx
    rax = v16553;

    // 0x181650df6: mov r9, r13
    r9 = v16070;

    // 0x181650e00: mov rcx, r9
    rcx = v16584;

    // 0x181650e07: mov rdi, r9
    rdi = v16584;

    // 0x181650e1b: mov r14, r13
    r14 = v16070;

    // 0x181650e25: mov rcx, r14
    rcx = v16624;

    // 0x181650e2c: mov rax, r14
    rax = v16624;

    // 0x181650e5e: mov r9, r13
    r9 = v16070;

    // 0x181650e68: mov rcx, r9
    rcx = v16702;

    // 0x181650e6f: mov r11, r9
    r11 = v16702;

    // 0x181650ea8: mov r9, r13
    r9 = v16070;

    // 0x181650eb2: mov rcx, r9
    rcx = v16789;

    // 0x181650eb9: mov r11, r9
    r11 = v16789;

    // 0x181650ee1: mov r10, r8
    r10 = v16853;

    // 0x181650eee: mov r9, r13
    r9 = v16070;

    // 0x181650ef8: mov rcx, r9
    rcx = v16868;

    // 0x181650eff: mov r11, r9
    r11 = v16868;

    // 0x181650f1e: add rsi, rdx
    rsi = v16549;

    // 0x181650f21: mov rax, r11
    rax = v16926;

    // 0x181650f24: sub rax, rsi
    rax = v16952;

    // 0x181650f38: add rdx, rsi
    rdx = v16944;

    // 0x181650f45: mov rdi, r12
    rdi = v16480;

    // 0x181650f48: xor rdi, rax
    rdi = v16984;

    // 0x181650f4f: mov rcx, rdi
    rcx = v16995;

    // 0x181650f56: mov rsi, rdi
    rsi = v16995;

    // 0x181650f6a: mov r9, r12
    r9 = v16480;

    // 0x181650f6d: xor r9, r8
    r9 = v17024;

    // 0x181650f74: mov rcx, r9
    rcx = v17035;

    // 0x181650f7b: mov r11, r9
    r11 = v17035;

    // 0x181650fad: mov r8, r12
    r8 = v16480;

    // 0x181650fb0: xor r8, rax
    r8 = v17102;

    // 0x181650fb7: mov rcx, r8
    rcx = v17113;

    // 0x181650fbe: mov r9, r8
    r9 = v17113;

    // 0x181650fdf: mov rax, qword ptr [rbp - 0x88]
    rax = v13540;

    // 0x181650fe9: mov r10, r15
    r10 = v16064;

    // 0x181650ff9: mov rax, r9
    rax = v17182;

    // 0x181650ffc: sub rax, rdx
    rax = v17184;

    // 0x181650fff: imul rax, r8
    rax = v17186;

    // 0x181651003: mov r15, r8
    r15 = v17175;

    // 0x18165101b: mov r11, r12
    r11 = v16480;

    // 0x18165101e: xor r11, r8
    r11 = v17220;

    // 0x181651025: mov rcx, r11
    rcx = v17231;

    // 0x18165102c: mov r14, r11
    r14 = v17231;

    // 0x181651061: mov r11, r8
    r11 = v17301;

    // 0x18165106e: mov r8, r12
    r8 = v16480;

    // 0x181651071: xor r8, rdi
    r8 = v17310;

    // 0x181651078: mov rcx, r8
    rcx = v17321;

    // 0x18165107f: mov r14, r8
    r14 = v17321;

    // 0x18165109a: mov rsi, r14
    rsi = v17361;

    // 0x18165109d: sub rsi, rdx
    rsi = v17379;

    // 0x1816510b0: mov rsi, r10
    rsi = v17173;

    // 0x1816510b6: mov r8, qword ptr [rbp - 0x18]
    r8 = v14637;

    // 0x1816510c8: lea rsi, [rdx + rax]
    rsi = v17194;

    // 0x1816510cc: add rsi, rcx
    rsi = v17440;

    // 0x1816510d9: mov r10, rdi
    r10 = v17458;

    // 0x1816510dc: add rsi, r9
    rsi = v17442;

    // 0x1816510ec: add rdx, qword ptr [rbp - 0xa8]
    rdx = v13482;

    // 0x1816510f6: add rdx, rcx
    rdx = v17492;

    // 0x1816510f9: add rdx, r9
    rdx = v17500;

    // 0x18165110d: imul rdi, rcx
    rdi = v17476;

    // 0x181651111: mov rdx, rcx
    rdx = v17526;

    // 0x18165111b: mov rax, r12
    rax = v16480;

    // 0x18165111e: mov rcx, qword ptr [rbp - 0x120]
    rcx = v13495;

    // 0x181651125: sub rax, rcx
    rax = t97;

    // 0x181651128: or r11, r15
    r11 = v17198;

    // 0x18165112b: mov rsi, r10
    rsi = v17464;

    // 0x181651135: or rsi, r11
    rsi = v17572;

    // 0x181651150: mov rbx, rdx
    rbx = v17532;

    // 0x181651157: imul rax, rsi
    rax = v17557;

    // 0x18165115b: add rax, rcx
    rax = t98;

    // 0x18165116a: mov rax, rdx
    rax = v17668;

    // 0x1816511a0: mov r8, qword ptr [rbp - 0x78]
    r8 = v13508;

    // 0x1816511a4: sub rax, r8
    rax = t99;

    // 0x1816511a7: add rax, rdi
    rax = v17758;

    // 0x1816511aa: imul rax, r11
    rax = v17766;

    // 0x1816511b4: mov rsi, rdx
    rsi = v17778;

    // 0x1816511de: mov rdx, rdi
    rdx = v17799;

    // 0x1816511e4: mov rcx, r8
    rcx = v17756;

    // 0x1816511e7: sub rdx, r8
    rdx = t100;

    // 0x1816511ea: add rdx, rsi
    rdx = v17866;

    // 0x1816511ed: sub rdx, rax
    rdx = t101;

    // 0x1816511f0: imul rdx, r10
    rdx = v17882;

    // 0x1816511f4: add rdx, rax
    rdx = t102;

    // 0x1816511f7: add rcx, rdx
    rcx = t103;

    // 0x1816511fa: mov rdi, rcx
    rdi = v17902;

    // 0x1816511fd: neg rdx
    rdx = t104;

    // 0x181651200: mov r8, rdx
    r8 = v17912;

    // 0x181651214: mov rsi, r13
    rsi = v16070;

    // 0x18165121e: mov rcx, rsi
    rcx = v17944;

    // 0x181651225: mov rax, rsi
    rax = v17944;

    // 0x18165122f: imul r8, rbx
    r8 = v17920;

    // 0x181651233: add r8, rdi
    r8 = t105;

    // 0x181651252: mov rcx, r13
    rcx = v18016;

    // 0x181651259: mov r15, r13
    r15 = v18016;

    // 0x18165126d: mov rax, qword ptr [rbp - 0xe0]
    rax = v16436;

    // 0x181651295: mov r11, qword ptr [rbp - 0x130]
    r11 = v13525;

    // 0x18165129c: add r11, r13
    r11 = t106;

    // 0x1816512ad: mov r12, qword ptr [rbp - 0x48]
    r12 = v14563;

    // 0x1816512b1: mov rax, r12
    rax = v18117;

    // 0x1816512b4: mov rdi, qword ptr [rbp - 0x128]
    rdi = v13617;

    // 0x1816512c9: lea rdx, [r12 + rdi]
    rdx = v18121;

    // 0x1816512cd: mov rsi, rdx
    rsi = v18141;

    // 0x1816512d0: sub rdx, r8
    rdx = v18141;

    // 0x1816512d3: mov r8, r12
    r8 = v18117;

    // 0x1816512da: mov rcx, rdi
    rcx = v18121;

    // 0x1816512e4: or r14, qword ptr [rbp - 0x30]
    r14 = v18115;

    // 0x1816512e8: or r14, qword ptr [rbp - 0x20]
    r14 = v18178;

    // 0x1816512ec: mov rbx, r14
    rbx = v18185;

    // 0x1816512ef: imul rbx, r11
    rbx = v18093;

    // 0x1816512f3: mov rax, r12
    rax = v18117;

    // 0x18165130a: mov r9, r12
    r9 = v18117;

    // 0x18165132a: sub r9, rbx
    r9 = t107;

    // 0x18165132d: imul r9, qword ptr [rbp - 0xb8]
    r9 = v18294;

    // 0x181651346: mov rax, r11
    rax = v18093;

    // 0x18165134c: sub rax, r9
    rax = t108;

    // 0x18165134f: add rbx, rcx
    rbx = t109;

    // 0x181651352: add rbx, r9
    rbx = t110;

    // 0x181651355: mov r11, qword ptr [rbp - 0x18]
    r11 = v17532;

    // 0x181651359: imul rax, r11
    rax = v18337;

    // 0x18165135d: add rbx, rax
    rbx = t111;

    // 0x181651360: mov rax, qword ptr [rbp - 0x108]
    rax = v15503;

    // 0x181651367: mov rcx, qword ptr [rbp - 8]
    rcx = v15495;

    // 0x181651383: mov rsi, qword ptr [rbp - 0x138]
    rsi = v13600;

    // 0x18165138a: sub rsi, rax
    rsi = t112;

    // 0x181651397: lea r9, [rsi + rcx]
    r9 = t113;

    // 0x18165139b: imul r9, r14
    r9 = v18417;

    // 0x1816513a3: mov rdi, qword ptr [rbp - 0x10]
    rdi = v15586;

    // 0x1816513b1: or rdi, rdx
    rdi = v18389;

    // 0x1816513b8: mov rdx, qword ptr [rbp - 0x110]
    rdx = v15652;

    // 0x1816513c3: add rdx, qword ptr [rbp - 0x118]
    rdx = v15555;

    // 0x1816513ca: sub rcx, r9
    rcx = t114;

    // 0x1816513cd: add rdx, rcx
    rdx = t115;

    // 0x1816513d0: mov r10, rdx
    r10 = v18491;

    // 0x1816513d3: mov rdx, rcx
    rdx = v18483;

    // 0x1816513d6: add rcx, rsi
    rcx = t116;

    // 0x1816513d9: sub rdx, rax
    rdx = t117;

    // 0x1816513dc: sub r10, rax
    r10 = t118;

    // 0x1816513df: add r9, rax
    r9 = t119;

    // 0x1816513e2: add rdx, rdi
    rdx = t120;

    // 0x1816513e5: mov r12, qword ptr [rbp - 0xd0]
    r12 = v17565;

    // 0x1816513ec: imul rdx, r12
    rdx = v18535;

    // 0x1816513f0: sub r10, rdx
    r10 = t121;

    // 0x1816513f3: sub rcx, rdx
    rcx = t122;

    // 0x1816513f6: add r9, rdx
    r9 = t123;

    // 0x1816513f9: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v17464;

    // 0x181651400: imul r10, rdi
    r10 = v18549;

    // 0x181651404: sub rcx, r10
    rcx = t124;

    // 0x181651407: add r9, r10
    r9 = t125;

    // 0x181651414: add rax, r9
    rax = t126;

    // 0x181651417: imul rcx, r11
    rcx = v18579;

    // 0x18165141b: mov r8, r11
    r8 = v18361;

    // 0x18165141e: add rax, rcx
    rax = t127;

    // 0x181651425: mov rdx, qword ptr [rbp - 0x88]
    rdx = v13540;

    // 0x181651434: mov r10, qword ptr [rbp - 0xc0]
    r10 = v16070;

    // 0x18165143e: mov rsi, qword ptr [rbp - 0x140]
    rsi = v13630;

    // 0x181651445: sub r10, rsi
    r10 = t128;

    // 0x181651448: mov rax, qword ptr [rbp - 0x90]
    rax = v13643;

    // 0x18165144f: mov r9, qword ptr [rbp - 0xa0]
    r9 = v15014;

    // 0x181651456: sub rax, r9
    rax = t129;

    // 0x181651459: mov r11, qword ptr [rbp - 0xd8]
    r11 = v17614;

    // 0x181651460: imul rax, r11
    rax = v18672;

    // 0x181651464: add rax, r9
    rax = t130;

    // 0x181651471: imul r10, r12
    r10 = v18660;

    // 0x181651475: mov rax, rsi
    rax = v18658;

    // 0x181651478: sub r9, rsi
    r9 = t128;

    // 0x18165147b: sub r9, r10
    r9 = t131;

    // 0x18165147e: imul r9, rdi
    r9 = v18726;

    // 0x181651482: add r9, r10
    r9 = t132;

    // 0x181651485: add rax, r9
    rax = t133;

    // 0x181651488: neg r9
    r9 = t134;

    // 0x18165148b: imul r9, r8
    r9 = v18754;

    // 0x18165148f: add r9, rax
    r9 = t135;

    // 0x181651492: mov rax, qword ptr [rbp - 0x150]
    rax = v13656;

    // 0x181651499: add rax, r13
    rax = t136;

    // 0x18165149c: imul r14, rax
    r14 = v18776;

    // 0x1816514a0: mov rcx, qword ptr [rbp - 0x10]
    rcx = v18448;

    // 0x1816514a7: sub rcx, r14
    rcx = t137;

    // 0x1816514aa: imul rcx, r12
    rcx = v18798;

    // 0x1816514ae: add r13, qword ptr [rbp - 0x80]
    r13 = v18083;

    // 0x1816514b2: sub r13, r14
    r13 = t138;

    // 0x1816514b5: sub rax, r14
    rax = t139;

    // 0x1816514b8: add r14, qword ptr [rbp - 0x40]
    r14 = t140;

    // 0x1816514bc: sub r13, rcx
    r13 = t141;

    // 0x1816514bf: sub rax, rcx
    rax = t142;

    // 0x1816514c2: add r14, rcx
    r14 = t143;

    // 0x1816514c5: imul r13, rdi
    r13 = v18842;

    // 0x1816514c9: mov r12, rdi
    r12 = v18573;

    // 0x1816514cc: sub rax, r13
    rax = t144;

    // 0x1816514cf: add r14, r13
    r14 = t145;

    // 0x1816514d2: imul rax, r8
    rax = v18872;

    // 0x1816514d6: add r14, rax
    r14 = t146;

    // 0x1816514d9: mov rax, qword ptr [rbp - 0x160]
    rax = v13669;

    // 0x1816514e0: mov rcx, qword ptr [rbp - 0x48]
    rcx = v14563;

    // 0x1816514e4: sub rcx, rax
    rcx = t147;

    // 0x1816514e7: imul rcx, r11
    rcx = v18904;

    // 0x1816514eb: add rcx, rax
    rcx = t148;

    // 0x181651512: mov rax, qword ptr [rbp - 0x148]
    rax = v13521;

    // 0x181651524: mov r13, rax
    r13 = v18956;

    // 0x181651527: mov r15, rax
    r15 = v18956;

    // 0x181651534: mov r11, rcx
    r11 = v18946;

    // 0x181651552: mov rsi, r15
    rsi = v18978;

    // 0x181651555: mov r13, r15
    r13 = v18978;

    // 0x181651567: mov rdi, qword ptr [rbp - 0x158]
    rdi = v13363;

    // 0x18165156e: mov r15, qword ptr [rbp - 0x38]
    r15 = v17534;

    // 0x181651575: mov r10, qword ptr [rbp - 0x28]
    r10 = v17649;

    // 0x18165157d: mov r8, qword ptr [rbp - 0x78]
    r8 = v17977;

    // 0x181651589: mov r8, qword ptr [rbp - 8]
    r8 = v18611;

    // 0x18165159b: mov r8, qword ptr [rbp - 0x90]
    r8 = v18686;

    // 0x1816515b0: mov r8, qword ptr [rbp - 0x48]
    r8 = v18916;

    // 0x1816515bb: mov rbx, rdi
    rbx = v19100;

    // 0x1816515e2: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v13482;

    // 0x181651600: mov r8, qword ptr [rbp - 0x60]
    r8 = v16458;

    // 0x181651608: mov rdx, qword ptr [rbp - 0x68]
    rdx = v16531;

    // 0x18165160c: sub rdx, rcx
    rdx = v19305;

    // 0x18165161c: mov rdi, qword ptr [rbp - 0x30]
    rdi = v15031;

    // 0x181651624: add rax, rcx
    rax = v19301;

    // 0x181651627: mov rdx, qword ptr [rbp - 0x58]
    rdx = v16926;

    // 0x18165162b: sub rdx, rax
    rdx = v19339;

    // 0x18165163b: mov r9, qword ptr [rbp - 0x20]
    r9 = v16897;

    // 0x181651643: mov rdx, qword ptr [rbp - 0x100]
    rdx = v17361;

    // 0x18165164a: sub rdx, rax
    rdx = v19365;

    // 0x18165164d: sub rdx, rcx
    rdx = v19367;

    // 0x181651650: mov r10, rdx
    r10 = v19375;

    // 0x181651660: add rax, rsi
    rax = v19264;

    // 0x181651663: add rax, rcx
    rax = v19395;

    // 0x181651666: mov r10, qword ptr [rbp - 0xf8]
    r10 = v17308;

    // 0x181651671: add rax, rdx
    rax = v19403;

    // 0x18165168e: mov r11, qword ptr [rbp - 0x18]
    r11 = v17532;

    // 0x181651692: imul rcx, r11
    rcx = v19427;

    // 0x1816516a0: mov rcx, qword ptr [rbp - 0x168]
    rcx = v13900;

    // 0x1816516a7: mov rdx, qword ptr [rbp - 0x70]
    rdx = v16332;

    // 0x1816516bb: imul rax, r11
    rax = v19484;

    // 0x1816516bf: mov rcx, rsi
    rcx = v19264;

    // 0x1816516c8: mov rdx, rcx
    rdx = v19506;

    // 0x181651708: add rcx, rdx
    rcx = v19557;

    // 0x18165170f: sub rdx, rcx
    rdx = v19553;

    // 0x18165171c: add rsi, rdx
    rsi = v19579;

    // 0x181651723: sub rdx, rsi
    rdx = v19571;

    // 0x181651730: lea r8, [rdx + rdi]
    r8 = v19601;

    // 0x181651734: imul r8, qword ptr [rbp - 0x50]
    r8 = v19603;

    // 0x18165174d: sub rdx, r9
    rdx = v19609;

    // 0x181651757: sub rdx, rdi
    rdx = v19631;

    // 0x181651767: imul r10, r11
    r10 = v19661;

    // 0x18165176b: add rax, r13
    rax = v19061;

    // 0x18165176e: add rax, rcx
    rax = v19673;

    // 0x181651771: add rax, rsi
    rax = v19681;

    // 0x181651777: add rax, r9
    rax = v19697;

    // 0x18165177a: add rax, rdi
    rax = v19705;

    // 0x181651790: mov r12, rbx
    r12 = v19213;

    // 0x18165179a: pop rbp
    rbp = v12422;

    // 0x180ce7ca4: mov rbp, rsp
    rbp = v19762;

    // 0x180ce7ca7: sub rsp, 0x1a8
    rsp = 0x7fff001fec88;

    // 0x180ce7cae: mov rcx, qword ptr [r12 + 0x198]
    rcx = v19451;

    // 0x180ce7cbf: mov rax, rcx
    rax = v19784;

    // 0x180ce7cc2: mov r10, rcx
    r10 = v19784;

    // 0x180ce7cd3: mov rsi, rax
    rsi = v19823;

    // 0x180ce7cdd: mov rsi, r10
    rsi = v19797;

    // 0x180ce7d0c: mov r9, r10
    r9 = v19797;

    // 0x180ce7d16: mov rcx, r9
    rcx = v19902;

    // 0x180ce7d1d: mov rsi, r9
    rsi = v19902;

    // 0x180ce7d3e: mov rdi, r10
    rdi = v19797;

    // 0x180ce7d48: mov rcx, rdi
    rcx = v19967;

    // 0x180ce7d4f: mov r8, rdi
    r8 = v19967;

    // 0x180ce7d8e: mov rsi, r10
    rsi = v19797;

    // 0x180ce7d9f: mov rcx, rsi
    rcx = v20074;

    // 0x180ce7da6: mov rdi, rsi
    rdi = v20074;

    // 0x180ce7dba: mov r9, r8
    r9 = v20003;

    // 0x180ce7def: mov rdi, r10
    rdi = v19797;

    // 0x180ce7df9: mov rcx, rdi
    rcx = v20189;

    // 0x180ce7e00: mov r8, rdi
    r8 = v20189;

    // 0x180ce7e54: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v19526;

    // 0x180ce7e8a: mov rdx, r8
    rdx = v20347;

    // 0x180ce7e8d: mov r9, r8
    r9 = v20347;

    // 0x180ce7e93: add rax, rcx
    rax = v19938;

    // 0x180ce7e96: sub rdx, rcx
    rdx = v20353;

    // 0x180ce7e99: imul rdx, rdi
    rdx = v20369;

    // 0x180ce7eb7: mov rsi, qword ptr [r12]
    rsi = v19102;

    // 0x180ce7ec2: mov rsi, qword ptr [r12 + 0x38]
    rsi = v19128;

    // 0x180ce7ece: mov rsi, qword ptr [r12 + 0x50]
    rsi = v12924;

    // 0x180ce7eda: mov rsi, qword ptr [r12 + 0x78]
    rsi = v18367;

    // 0x180ce7ee6: mov rsi, qword ptr [r12 + 0x80]
    rsi = v19152;

    // 0x180ce7ef5: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v12388;

    // 0x180ce7f04: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v13088;

    // 0x180ce7f0c: mov r8, qword ptr [r12 + 0xc8]
    r8 = v18766;

    // 0x180ce7f1b: mov r8, qword ptr [r12 + 0x170]
    r8 = v18892;

    // 0x180ce7f2a: mov r8, qword ptr [r12 + 0x178]
    r8 = v19200;

    // 0x180ce7f3c: mov rax, rsi
    rax = v20498;

    // 0x180ce7f5f: imul rdx, rdi
    rdx = v20575;

    // 0x180ce7f96: mov r10, rbx
    r10 = v20587;

    // 0x180ce7f99: xor r10, r9
    r10 = v20635;

    // 0x180ce7fa0: mov rcx, r10
    rcx = v20646;

    // 0x180ce7fa7: mov rdi, r10
    rdi = v20646;

    // 0x180ce7fcf: mov r10, rbx
    r10 = v20587;

    // 0x180ce7fd2: xor r10, r9
    r10 = v20696;

    // 0x180ce7fd9: mov rcx, r10
    rcx = v20707;

    // 0x180ce7fe0: mov r8, r10
    r8 = v20707;

    // 0x180ce7ffe: mov r10, rbx
    r10 = v20587;

    // 0x180ce8001: xor r10, r9
    r10 = v20754;

    // 0x180ce8008: mov rcx, r10
    rcx = v20765;

    // 0x180ce800f: mov r11, r10
    r11 = v20765;

    // 0x180ce804a: mov r10, rbx
    r10 = v20587;

    // 0x180ce804d: xor r10, r9
    r10 = v20837;

    // 0x180ce8054: mov rcx, r10
    rcx = v20848;

    // 0x180ce805b: mov r11, r10
    r11 = v20848;

    // 0x180ce8082: mov r10, rbx
    r10 = v20587;

    // 0x180ce8085: mov rdi, rbx
    rdi = v20587;

    // 0x180ce808c: mov r8, rbx
    r8 = v20587;

    // 0x180ce80a7: mov r14, r10
    r14 = v20913;

    // 0x180ce80f4: mov rdi, r14
    rdi = v20960;

    // 0x180ce8134: imul rsi, rcx
    rsi = v20677;

    // 0x180ce813b: imul rax, qword ptr [rbp - 0x50]
    rax = v21234;

    // 0x180ce815e: mov rdx, rcx
    rdx = v21248;

    // 0x180ce8161: mov r8, rcx
    r8 = v21248;

    // 0x180ce8171: mov rdi, rdx
    rdi = v21285;

    // 0x180ce819a: mov rax, r8
    rax = v21272;

    // 0x180ce81cf: mov r11, rax
    r11 = v21436;

    // 0x180ce81d6: mov rcx, r14
    rcx = v20960;

    // 0x180ce81f0: mov r8, rax
    r8 = v21487;

    // 0x180ce8225: mov rdx, r14
    rdx = v20960;

    // 0x180ce824a: mov r15, rbx
    r15 = v21644;

    // 0x180ce825b: mov r10, rcx
    r10 = v21458;

    // 0x180ce82ed: mov r9, qword ptr [rbp - 0x40]
    r9 = v21605;

    // 0x180ce8312: mov rax, qword ptr [rbp - 0x20]
    rax = v21700;

    // 0x180ce8354: mov r10, qword ptr [rbp - 0x10]
    r10 = v21436;

    // 0x180ce83b0: mov rdi, qword ptr [rbp - 0x130]
    rdi = v21987;

    // 0x180ce83ba: mov rax, qword ptr [rbp - 0x138]
    rax = v21874;

    // 0x180ce83de: mov r9, qword ptr [rbp - 0x38]
    r9 = v21741;

    // 0x180ce83eb: mov rsi, rax
    rsi = v22239;

    // 0x180ce8433: mov r9, qword ptr [rbp - 0x148]
    r9 = v21800;

    // 0x180ce8447: mov r11, qword ptr [rbp - 0x60]
    r11 = v21818;

    // 0x180ce84be: mov rcx, qword ptr [rbp - 0x98]
    rcx = v21469;

    // 0x180ce84cf: mov rdx, qword ptr [rbp - 0x90]
    rdx = v21487;

    // 0x180ce84d9: mov rdi, qword ptr [rbp - 0x88]
    rdi = v21689;

    // 0x180ce84fc: mov r9, qword ptr [rbp - 0x80]
    r9 = v21644;

    // 0x180ce8504: mov r11, qword ptr [rbp - 0x40]
    r11 = v21605;

    // 0x180ce850c: mov r9, qword ptr [rbp - 0xb8]
    r9 = v21570;

    // 0x180ce855a: mov rax, rcx
    rax = v22889;

    // 0x180ce857d: mov rdi, rcx
    rdi = v22950;

    // 0x180ce85bf: mov rcx, qword ptr [rbp - 0x10]
    rcx = v22184;

    // 0x180ce85c3: or rcx, r15
    rcx = v23083;

    // 0x180ce85d7: or rsi, r8
    rsi = v23108;

    // 0x180ce85e4: mov r10, rsi
    r10 = v23115;

    // 0x180ce85e7: xor r10, r9
    r10 = v23122;

    // 0x180ce85ee: mov rcx, r10
    rcx = v23133;

    // 0x180ce85f5: mov r8, r10
    r8 = v23133;

    // 0x180ce8609: mov r14, rsi
    r14 = v23115;

    // 0x180ce860c: xor r14, rbx
    r14 = v23162;

    // 0x180ce8613: mov rcx, r14
    rcx = v23173;

    // 0x180ce861a: mov rdi, r14
    rdi = v23173;

    // 0x180ce864c: mov r10, rsi
    r10 = v23115;

    // 0x180ce864f: xor r10, r8
    r10 = v23240;

    // 0x180ce8656: mov rcx, r10
    rcx = v23251;

    // 0x180ce865d: mov rbx, r10
    rbx = v23251;

    // 0x180ce868b: xor rsi, r9
    rsi = v23314;

    // 0x180ce8692: mov rcx, rsi
    rcx = v23323;

    // 0x180ce8699: mov r10, rsi
    r10 = v23323;

    // 0x180ce86ce: xor r8b, cl
    r8 = 0xf7f9efedf3edeb01;

    // 0x180ce86e1: mov r15, qword ptr [rbp - 0x100]
    r15 = v20513;

    // 0x180ce86e8: mov r9, r15
    r9 = v23431;

    // 0x180ce86eb: xor r9, rdi
    r9 = t149;

    // 0x180ce86ee: imul r9, rdi
    r9 = t150;

    // 0x180ce86f2: mov rcx, r9
    rcx = v23442;

    // 0x180ce86f5: shr rcx, 0x3c
    rcx = t151;

    // 0x180ce86f9: mov rdx, r9
    rdx = v23442;

    // 0x180ce86fc: shr rdx, 0x20
    rdx = t152;

    // 0x180ce8700: shr rdx, cl
    rdx = t153;

    // 0x180ce8710: xor rdx, r9
    rdx = t154;

    // 0x180ce8713: imul rdx, rdi
    rdx = t155;

    // 0x180ce8721: mov rdi, r15
    rdi = v23431;

    // 0x180ce8724: xor rdi, rax
    rdi = t156;

    // 0x180ce8727: imul rdi, rax
    rdi = t157;

    // 0x180ce872b: mov rcx, rdi
    rcx = v23507;

    // 0x180ce872e: shr rcx, 0x3c
    rcx = t158;

    // 0x180ce8732: mov rsi, rdi
    rsi = v23507;

    // 0x180ce8735: shr rsi, 0x20
    rsi = t159;

    // 0x180ce8739: shr rsi, cl
    rsi = t160;

    // 0x180ce8746: mov r10, r15
    r10 = v23431;

    // 0x180ce8749: xor r10, r9
    r10 = t161;

    // 0x180ce874c: imul r10, r9
    r10 = t162;

    // 0x180ce8750: mov rcx, r10
    rcx = v23547;

    // 0x180ce8753: shr rcx, 0x3c
    rcx = t163;

    // 0x180ce8757: mov rbx, r10
    rbx = v23547;

    // 0x180ce875a: shr rbx, 0x20
    rbx = t164;

    // 0x180ce875e: shr rbx, cl
    rbx = t165;

    // 0x180ce8761: xor rsi, rdi
    rsi = t166;

    // 0x180ce8764: imul rsi, rax
    rsi = t167;

    // 0x180ce8768: mov r14, rsi
    r14 = v23583;

    // 0x180ce876b: xor rbx, r10
    rbx = t168;

    // 0x180ce876e: imul rbx, r9
    rbx = t169;

    // 0x180ce8772: xor rbx, rdx
    rbx = t170;

    // 0x180ce877f: xor r9, rbx
    r9 = t171;

    // 0x180ce878c: mov rdi, r15
    rdi = v23431;

    // 0x180ce878f: xor rdi, rax
    rdi = t172;

    // 0x180ce8792: imul rdi, rax
    rdi = t173;

    // 0x180ce8796: mov rcx, rdi
    rcx = v23627;

    // 0x180ce8799: shr rcx, 0x3c
    rcx = t174;

    // 0x180ce879d: mov r10, rdi
    r10 = v23627;

    // 0x180ce87a0: shr r10, 0x20
    r10 = t175;

    // 0x180ce87a4: shr r10, cl
    r10 = t176;

    // 0x180ce87a7: xor r10, rdi
    r10 = t177;

    // 0x180ce87aa: imul r10, rax
    r10 = t178;

    // 0x180ce87ae: xor r10, rdx
    r10 = t179;

    // 0x180ce87bb: xor rcx, r10
    rcx = t180;

    // 0x180ce87be: mov r13, qword ptr [rbp - 0x50]
    r13 = v20345;

    // 0x180ce87c2: imul r11, r13
    r11 = v23477;

    // 0x180ce87c6: xor r14, rdx
    r14 = t181;

    // 0x180ce87d3: add rsi, r14
    rsi = t182;

    // 0x180ce87d6: mov r12, r14
    r12 = v23689;

    // 0x180ce87df: or rcx, r9
    rcx = t183;

    // 0x180ce87e2: sete dil
    rdi = t184;

    // 0x180ce87f0: mov r10, r15
    r10 = v23431;

    // 0x180ce87f3: xor r10, r9
    r10 = t185;

    // 0x180ce87f6: imul r10, r9
    r10 = t186;

    // 0x180ce87fa: mov rcx, r10
    rcx = v23746;

    // 0x180ce87fd: shr rcx, 0x3c
    rcx = t187;

    // 0x180ce8801: mov rbx, r10
    rbx = v23746;

    // 0x180ce8804: shr rbx, 0x20
    rbx = t188;

    // 0x180ce8808: shr rbx, cl
    rbx = t189;

    // 0x180ce880b: xor rbx, r10
    rbx = t190;

    // 0x180ce880e: imul rbx, r9
    rbx = t191;

    // 0x180ce8812: xor rbx, rdx
    rbx = t192;

    // 0x180ce8827: sete al
    rax = t193;

    // 0x180ce882a: and eax, edi
    rax = t194;

    // 0x180ce8836: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v19797;

    // 0x180ce8844: mov rcx, rdi
    rcx = v23826;

    // 0x180ce884b: mov rdx, rdi
    rdx = v23826;

    // 0x180ce8862: mov rbx, r15
    rbx = v23431;

    // 0x180ce8865: xor rbx, r10
    rbx = t195;

    // 0x180ce8868: imul rbx, r10
    rbx = t196;

    // 0x180ce886c: mov rcx, rbx
    rcx = v23873;

    // 0x180ce886f: shr rcx, 0x3c
    rcx = t197;

    // 0x180ce8873: mov rdi, rbx
    rdi = v23873;

    // 0x180ce8876: shr rdi, 0x20
    rdi = t198;

    // 0x180ce887a: shr rdi, cl
    rdi = t199;

    // 0x180ce8881: xor rdx, qword ptr [rbp - 0x78]
    rdx = 0x3631b852602b82ce;

    // 0x180ce8885: xor rdi, rbx
    rdi = t200;

    // 0x180ce8888: imul rdi, r10
    rdi = t201;

    // 0x180ce8896: mov rbx, r15
    rbx = v23431;

    // 0x180ce8899: xor rbx, r10
    rbx = t202;

    // 0x180ce889c: imul rbx, r10
    rbx = t203;

    // 0x180ce88a0: mov rcx, rbx
    rcx = v23935;

    // 0x180ce88a3: shr rcx, 0x3c
    rcx = t204;

    // 0x180ce88a7: mov r9, rbx
    r9 = v23935;

    // 0x180ce88aa: shr r9, 0x20
    r9 = t205;

    // 0x180ce88ae: shr r9, cl
    r9 = t206;

    // 0x180ce88b1: xor r9, rbx
    r9 = t207;

    // 0x180ce88b4: imul r9, r10
    r9 = t208;

    // 0x180ce88b8: xor rdi, r9
    rdi = t209;

    // 0x180ce88c5: mov rbx, r15
    rbx = v23431;

    // 0x180ce88c8: xor rbx, r10
    rbx = t210;

    // 0x180ce88cb: imul rbx, r10
    rbx = t211;

    // 0x180ce88cf: mov rcx, rbx
    rcx = v23993;

    // 0x180ce88d2: shr rcx, 0x3c
    rcx = t212;

    // 0x180ce88d6: mov r14, rbx
    r14 = v23993;

    // 0x180ce88d9: shr r14, 0x20
    r14 = t213;

    // 0x180ce88dd: shr r14, cl
    r14 = t214;

    // 0x180ce88ea: xor rcx, rdi
    rcx = t215;

    // 0x180ce88ed: xor r14, rbx
    r14 = t216;

    // 0x180ce88f0: imul r14, r10
    r14 = t217;

    // 0x180ce88f4: xor r14, r9
    r14 = t218;

    // 0x180ce8901: xor r10, r14
    r10 = t219;

    // 0x180ce8904: imul rsi, rax
    rsi = t220;

    // 0x180ce891d: sub rdi, rsi
    rdi = t221;

    // 0x180ce8920: imul rdi, qword ptr [rbp - 0xc0]
    rdi = 0x0;

    // 0x180ce892a: or r10, rcx
    r10 = t222;

    // 0x180ce892d: sete bl
    rbx = t223;

    // 0x180ce8930: movabs r10, 0xc4cc91a8eb598d9d
    r10 = 0xc4cc91a8eb598d9d;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t224;
    *(uint8_t*)0x7fff001fee4e = t225;
    *(uint8_t*)0x7fff001fee4d = t226;
    *(uint8_t*)0x7fff001fee4c = t227;
    *(uint8_t*)0x7fff001fee4b = t228;
    *(uint8_t*)0x7fff001fee4a = t229;
    *(uint8_t*)0x7fff001fee49 = t230;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t231;
    *(uint8_t*)0x7fff001fee7e = t232;
    *(uint8_t*)0x7fff001fee7d = t233;
    *(uint8_t*)0x7fff001fee7c = t234;
    *(uint8_t*)0x7fff001fee7b = t235;
    *(uint8_t*)0x7fff001fee7a = t236;
    *(uint8_t*)0x7fff001fee79 = t237;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t238;
    *(uint8_t*)0x7fff001fee26 = t239;
    *(uint8_t*)0x7fff001fee25 = t240;
    *(uint8_t*)0x7fff001fee24 = t241;
    *(uint8_t*)0x7fff001fee23 = t242;
    *(uint8_t*)0x7fff001fee22 = t243;
    *(uint8_t*)0x7fff001fee21 = t244;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t245;
    *(uint8_t*)0x7fff001feebe = t246;
    *(uint8_t*)0x7fff001feebd = t247;
    *(uint8_t*)0x7fff001feebc = t248;
    *(uint8_t*)0x7fff001feebb = t249;
    *(uint8_t*)0x7fff001feeba = t250;
    *(uint8_t*)0x7fff001feeb9 = t251;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t252;
    *(uint8_t*)0x7fff001feec6 = t253;
    *(uint8_t*)0x7fff001feec5 = t254;
    *(uint8_t*)0x7fff001feec4 = t255;
    *(uint8_t*)0x7fff001feec3 = t256;
    *(uint8_t*)0x7fff001feec2 = t257;
    *(uint8_t*)0x7fff001feec1 = t258;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t259;
    *(uint8_t*)0x7fff001feee6 = t260;
    *(uint8_t*)0x7fff001feee5 = t261;
    *(uint8_t*)0x7fff001feee4 = t262;
    *(uint8_t*)0x7fff001feee3 = t263;
    *(uint8_t*)0x7fff001feee2 = t264;
    *(uint8_t*)0x7fff001feee1 = t265;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t266;
    *(uint8_t*)0x7fff001feefe = t267;
    *(uint8_t*)0x7fff001feefd = t268;
    *(uint8_t*)0x7fff001feefc = t269;
    *(uint8_t*)0x7fff001feefb = t270;
    *(uint8_t*)0x7fff001feefa = t271;
    *(uint8_t*)0x7fff001feef9 = t272;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t273;
    *(uint8_t*)0x7fff001fef0e = t274;
    *(uint8_t*)0x7fff001fef0d = t275;
    *(uint8_t*)0x7fff001fef0c = t276;
    *(uint8_t*)0x7fff001fef0b = t277;
    *(uint8_t*)0x7fff001fef0a = t278;
    *(uint8_t*)0x7fff001fef09 = t279;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t280;
    *(uint8_t*)0x7fff001fef36 = t281;
    *(uint8_t*)0x7fff001fef35 = t282;
    *(uint8_t*)0x7fff001fef34 = t283;
    *(uint8_t*)0x7fff001fef33 = t284;
    *(uint8_t*)0x7fff001fef32 = t285;
    *(uint8_t*)0x7fff001fef31 = t286;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t287;
    *(uint8_t*)0x7fff001fef66 = t288;
    *(uint8_t*)0x7fff001fef65 = t289;
    *(uint8_t*)0x7fff001fef64 = t290;
    *(uint8_t*)0x7fff001fef63 = t291;
    *(uint8_t*)0x7fff001fef62 = t292;
    *(uint8_t*)0x7fff001fef61 = t293;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t294;
    *(uint8_t*)0x7fff001fef7e = t295;
    *(uint8_t*)0x7fff001fef7d = t296;
    *(uint8_t*)0x7fff001fef7c = t297;
    *(uint8_t*)0x7fff001fef7b = t298;
    *(uint8_t*)0x7fff001fef7a = t299;
    *(uint8_t*)0x7fff001fef79 = t300;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t301;
    *(uint8_t*)0x7fff001fefbe = t302;
    *(uint8_t*)0x7fff001fefbd = t303;
    *(uint8_t*)0x7fff001fefbc = t304;
    *(uint8_t*)0x7fff001fefbb = t305;
    *(uint8_t*)0x7fff001fefba = t306;
    *(uint8_t*)0x7fff001fefb9 = t307;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803f7b4c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180d819d7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180d819e8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180e339d6: push rbp
    *(uint8_t*)0x7fff001fee37 = t301;
    *(uint8_t*)0x7fff001fee36 = t302;
    *(uint8_t*)0x7fff001fee35 = t303;
    *(uint8_t*)0x7fff001fee34 = t304;
    *(uint8_t*)0x7fff001fee33 = t305;
    *(uint8_t*)0x7fff001fee32 = t306;
    *(uint8_t*)0x7fff001fee31 = t307;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180e339f1: mov qword ptr [rbp - 0x130], rdx
    *(uint64_t*)0x7fff001fed00 = v2794;

    // 0x180e33a0a: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2dae49b3f69a1189;

    // 0x180e33a20: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2dae49b3f69a118a;

    // 0x180e33a43: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2857;

    // 0x180e33ad7: mov qword ptr [rbp - 0xc8], rbx
    *(uint64_t*)0x7fff001fed68 = v2904;

    // 0x180e33b03: mov qword ptr [rbp - 0xd0], r13
    *(uint64_t*)0x7fff001fed60 = v3000;

    // 0x180e33b1b: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v2842;

    // 0x180e33b60: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x28689371781669b9;

    // 0x180e33b70: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3212;

    // 0x180e33ba8: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v3270;

    // 0x180e33bcf: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t308;
    *(uint8_t*)0x7fff001fed56 = t309;
    *(uint8_t*)0x7fff001fed55 = t310;
    *(uint8_t*)0x7fff001fed54 = t311;
    *(uint8_t*)0x7fff001fed53 = t312;
    *(uint8_t*)0x7fff001fed52 = t313;
    *(uint8_t*)0x7fff001fed51 = t314;
    *(uint64_t*)0x7fff001fed50 = v3313;

    // 0x180e33be7: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x180e33bf6: mov qword ptr [rbp - 0x178], rdi
    *(uint64_t*)0x7fff001fecb8 = v3351;

    // 0x180e33c10: mov qword ptr [rbp - 0x198], rdi
    *(uint64_t*)0x7fff001fec98 = v3376;

    // 0x180e33c1b: mov qword ptr [rbp - 0x138], rdi
    *(uint64_t*)0x7fff001fecf8 = v3395;

    // 0x180e33c27: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t315;
    *(uint8_t*)0x7fff001fed4e = t316;
    *(uint8_t*)0x7fff001fed4d = t317;
    *(uint8_t*)0x7fff001fed4c = t318;
    *(uint8_t*)0x7fff001fed4b = t319;
    *(uint8_t*)0x7fff001fed4a = t320;
    *(uint8_t*)0x7fff001fed49 = t321;
    *(uint64_t*)0x7fff001fed48 = v3408;

    // 0x180e33c33: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t322;
    *(uint8_t*)0x7fff001fed8e = t323;
    *(uint8_t*)0x7fff001fed8d = t324;
    *(uint8_t*)0x7fff001fed8c = t325;
    *(uint8_t*)0x7fff001fed8b = t326;
    *(uint8_t*)0x7fff001fed8a = t327;
    *(uint8_t*)0x7fff001fed89 = t328;
    *(uint64_t*)0x7fff001fed88 = v3421;

    // 0x180e33c42: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t329;
    *(uint8_t*)0x7fff001fed3e = t330;
    *(uint8_t*)0x7fff001fed3d = t331;
    *(uint8_t*)0x7fff001fed3c = t332;
    *(uint8_t*)0x7fff001fed3b = t333;
    *(uint8_t*)0x7fff001fed3a = t334;
    *(uint8_t*)0x7fff001fed39 = t335;
    *(uint64_t*)0x7fff001fed38 = v3434;

    // 0x180e33c51: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t336;
    *(uint8_t*)0x7fff001fed36 = t337;
    *(uint8_t*)0x7fff001fed35 = t338;
    *(uint8_t*)0x7fff001fed34 = t339;
    *(uint8_t*)0x7fff001fed33 = t340;
    *(uint8_t*)0x7fff001fed32 = t341;
    *(uint8_t*)0x7fff001fed31 = t342;
    *(uint64_t*)0x7fff001fed30 = v3447;

    // 0x180e33c60: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t343;
    *(uint8_t*)0x7fff001fed0e = t344;
    *(uint8_t*)0x7fff001fed0d = t345;
    *(uint8_t*)0x7fff001fed0c = t346;
    *(uint8_t*)0x7fff001fed0b = t347;
    *(uint8_t*)0x7fff001fed0a = t348;
    *(uint8_t*)0x7fff001fed09 = t349;
    *(uint64_t*)0x7fff001fed08 = v3460;

    // 0x180e33c6f: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = t350;
    *(uint8_t*)0x7fff001fecc6 = t351;
    *(uint8_t*)0x7fff001fecc5 = t352;
    *(uint8_t*)0x7fff001fecc4 = t353;
    *(uint8_t*)0x7fff001fecc3 = t354;
    *(uint8_t*)0x7fff001fecc2 = t355;
    *(uint8_t*)0x7fff001fecc1 = t356;
    *(uint64_t*)0x7fff001fecc0 = v3473;

    // 0x180e33c7e: mov qword ptr [rbp - 0x188], rdi
    *(uint64_t*)0x7fff001feca8 = v3486;

    // 0x180e33c8d: mov qword ptr [rbp - 0x180], rdi
    *(uint64_t*)0x7fff001fecb0 = v3499;

    // 0x180e33c9c: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = t357;
    *(uint8_t*)0x7fff001feca6 = t358;
    *(uint8_t*)0x7fff001feca5 = t359;
    *(uint8_t*)0x7fff001feca4 = t360;
    *(uint8_t*)0x7fff001feca3 = t361;
    *(uint8_t*)0x7fff001feca2 = t362;
    *(uint8_t*)0x7fff001feca1 = t363;
    *(uint64_t*)0x7fff001feca0 = v3512;

    // 0x180e33cab: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t364;
    *(uint8_t*)0x7fff001fed16 = t365;
    *(uint8_t*)0x7fff001fed15 = t366;
    *(uint8_t*)0x7fff001fed14 = t367;
    *(uint8_t*)0x7fff001fed13 = t368;
    *(uint8_t*)0x7fff001fed12 = t369;
    *(uint8_t*)0x7fff001fed11 = t370;
    *(uint64_t*)0x7fff001fed10 = v3525;

    // 0x180e33cba: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3540;

    // 0x180e33df3: cmp eax, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e33dfc: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e33e12: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e33e20: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e33e7a: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v4124;

    // 0x180e33ea4: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v4173;

    // 0x180e33eda: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4205;

    // 0x180e33ef0: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4241;

    // 0x180e33ef4: cmp r9, rcx
    *(bytes<0>*)<sym> = v4225;

    // 0x180e33f0e: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v3820;

    // 0x180e33f3b: mov qword ptr [rbp - 0x168], r12
    *(uint64_t*)0x7fff001fecc8 = v2673;

    // 0x180e33fbd: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v4489;

    // 0x180e33ffa: mov qword ptr [rbp - 0xc0], r15
    *(uint64_t*)0x7fff001fed70 = v4444;

    // 0x180e34011: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v4589;

    // 0x180e34045: mov dword ptr [rbp - 0x110], r8d
    *(uint32_t*)0x7fff001fed20 = 0x1;

    // 0x180e34065: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v4690;

    // 0x180e34072: mov dword ptr [rbp - 0x10c], eax
    *(uint32_t*)0x7fff001fed24 = 0x1;

    // 0x180e34095: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4739;

    // 0x180e340d3: cmp rdx, qword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = v4807;

    // 0x180e340ef: imul eax, dword ptr [rbp - 0xa8], 0x44d24581
    *(bytes<0>*)<sym> = t371;

    // 0x180e34105: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t372;
    *(uint8_t*)0x7fff001fece6 = t373;
    *(uint8_t*)0x7fff001fece5 = t374;
    *(uint8_t*)0x7fff001fece4 = t375;
    *(uint8_t*)0x7fff001fece3 = t376;
    *(uint8_t*)0x7fff001fece2 = t377;
    *(uint8_t*)0x7fff001fece1 = t378;
    *(uint64_t*)0x7fff001fece0 = v4872;

    // 0x180e34115: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v4864;

    // 0x180e34129: and ebx, eax
    *(bytes<0>*)<sym> = t379;

    // 0x180e3412b: and esi, eax
    *(bytes<0>*)<sym> = t379;

    // 0x180e3413c: shr edx, 0x12
    *(bytes<0>*)<sym> = t380;

    // 0x180e34142: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e34148: cmp ebx, r8d
    *(bytes<0>*)<sym> = v4936;

    // 0x180e3414f: sub edx, edi
    *(bytes<0>*)<sym> = t381;

    // 0x180e34151: shl edx, 0x12
    *(bytes<0>*)<sym> = t382;

    // 0x180e34154: or edx, esi
    *(bytes<0>*)<sym> = t383;

    // 0x180e341cd: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5161;

    // 0x180e341d4: mov dword ptr [rbp - 0x48], r15d
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x180e341df: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v5199;

    // 0x180e341f2: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v5108;

    // 0x180e341f9: cmp r8d, esi
    *(bytes<0>*)<sym> = 0xdf02f06;

    // 0x180e34209: cmp r13d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e34210: mov dword ptr [rax + rcx], edx
    *(uint8_t*)0x7fff001feddb = t384;
    *(uint8_t*)0x7fff001fedda = t385;
    *(uint8_t*)0x7fff001fedd9 = t386;
    *(uint32_t*)0x7fff001fedd8 = v5037;

    // 0x180e3425b: cmp r13d, r9d
    *(bytes<0>*)<sym> = 0x1;

    // 0x180e3426c: cmp edi, esi
    *(bytes<0>*)<sym> = 0xfe580000;

    // 0x180e34276: test edx, 0xfffc001
    *(bytes<0>*)<sym> = 0xe580000;

    // 0x180e3428b: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x4000;

    // 0x180e342ab: mov qword ptr [r10 + rax], rcx
    *(uint64_t*)0x7fff001fec90 = v5538;

    // 0x180e34320: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v5676;

    // 0x180e3432e: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v5696;

    // 0x180e34346: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e34354: cmp ebx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0x1a7e24f;

    // 0x180e343eb: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v5969;

    // 0x180e343fa: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v5986;

    // 0x180e3440b: cmp esi, 3
    *(bytes<0>*)<sym> = 0x5cef579;

    // 0x180e34413: cmp r10d, esi
    *(bytes<0>*)<sym> = 0xfa310a85;

    // 0x180e34439: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e3444d: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e3446b: cmp r12d, 0xffffff5
    *(bytes<0>*)<sym> = 0xf000000b;

    // 0x180e3447e: cmp esi, r15d
    *(bytes<0>*)<sym> = 0xfffffff5;

    // 0x180e34489: mov qword ptr [r9 + r15], r8
    *(uint64_t*)0x7fff001fec90 = v5888;

    // 0x180e34496: cmp r14d, 0xb
    *(bytes<0>*)<sym> = 0xfffffff5;

    // 0x180e34536: mov qword ptr [rbp - 0xb8], r15
    *(uint64_t*)0x7fff001fed78 = v6427;

    // 0x180e3455a: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e34561: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e34572: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e3457d: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e345f9: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v6691;

    // 0x180e34601: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v6709;

    // 0x180e34645: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e3464d: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e3468d: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e3469b: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e346a5: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e346b3: mov qword ptr [rdi + rsi], r10
    *(uint64_t*)0x7fff001fec90 = v6302;

    // 0x180e346bb: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e346f0: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v7038;

    // 0x180e34705: mov qword ptr [rbp - 0x118], rsi
    *(uint64_t*)0x7fff001fed18 = v7058;

    // 0x180e34774: mov qword ptr [rbp - 0x148], r8
    *(uint64_t*)0x7fff001fece8 = v7179;

    // 0x180e34780: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v7198;

    // 0x180e347ca: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e347d3: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e34811: test r14d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e3481f: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e34829: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e34832: test ebx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e348c6: add qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v7058;

    // 0x180e34905: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v7682;

    // 0x180e34937: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e3493e: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e34973: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e34978: test r15d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e34990: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e349a5: mov qword ptr [rdx + r15], rdi
    *(uint64_t*)0x7fff001fec90 = v7923;

    // 0x180e34a10: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v8066;

    // 0x180e34acd: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t387;
    *(uint8_t*)0x7fff001fed6e = t388;
    *(uint8_t*)0x7fff001fed6d = t389;
    *(uint8_t*)0x7fff001fed6c = t390;
    *(uint8_t*)0x7fff001fed6b = t391;
    *(uint8_t*)0x7fff001fed6a = t392;
    *(uint8_t*)0x7fff001fed69 = t393;
    *(uint64_t*)0x7fff001fed68 = v8279;

    // 0x180e34b21: mov qword ptr [rcx + r15], r8
    *(uint64_t*)0x7fff001fec90 = v8372;

    // 0x180e34b3b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x703ddfde58f862f9;

    // 0x180e34b77: mov qword ptr [rsi + rcx], r9
    *(uint8_t*)0x7fff001fec97 = t394;
    *(uint8_t*)0x7fff001fec96 = t395;
    *(uint8_t*)0x7fff001fec95 = t396;
    *(uint8_t*)0x7fff001fec94 = t397;
    *(uint8_t*)0x7fff001fec93 = t398;
    *(uint8_t*)0x7fff001fec92 = t399;
    *(uint8_t*)0x7fff001fec91 = t400;
    *(uint64_t*)0x7fff001fec90 = v7672;

    // 0x180e34b7e: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v8479;

    // 0x180e34b8c: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v8508;

    // 0x180e34beb: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v8620;

    // 0x180e34c8f: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v8798;

    // 0x180e34cab: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v8859;

    // 0x180e34cbc: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8886;

    // 0x180e34cdd: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa0abc2fb0351b471;

    // 0x180e34d1f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x415d1db80566aeb3;

    // 0x180e34d62: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x386fd4588922ba6;

    // 0x180e34da4: mov qword ptr [rbp - 0xd0], r13
    *(uint64_t*)0x7fff001fed60 = v9181;

    // 0x180e34dd1: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v9255;

    // 0x180e34e15: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v9306;

    // 0x180e34e1c: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v9163;

    // 0x180e34e33: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v9350;

    // 0x180e34e41: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9370;

    // 0x180e34e59: mov dword ptr [rbp - 0x5c], esi
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x180e34e64: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v9424;

    // 0x180e34e94: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t401;
    *(uint8_t*)0x7fff001fed7e = t402;
    *(uint8_t*)0x7fff001fed7d = t403;
    *(uint8_t*)0x7fff001fed7c = t404;
    *(uint8_t*)0x7fff001fed7b = t405;
    *(uint8_t*)0x7fff001fed7a = t406;
    *(uint8_t*)0x7fff001fed79 = t407;
    *(uint64_t*)0x7fff001fed78 = v9486;

    // 0x180e34f49: shr eax, cl
    *(bytes<0>*)<sym> = t408;

    // 0x180e34f52: mov qword ptr [rbp - 0xf0], r8
    *(uint64_t*)0x7fff001fed40 = v9707;

    // 0x180e34f59: xor eax, esi
    *(bytes<0>*)<sym> = t409;

    // 0x180e34f65: shl edx, cl
    *(bytes<0>*)<sym> = t410;

    // 0x180e34f67: xor edx, eax
    *(bytes<0>*)<sym> = t411;

    // 0x180e34f73: shr eax, cl
    *(bytes<0>*)<sym> = t412;

    // 0x180e34f75: xor eax, edx
    *(bytes<0>*)<sym> = t413;

    // 0x180e3501e: cmp r10d, eax
    *(bytes<0>*)<sym> = 0xfffffe30;

    // 0x180e35049: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e35050: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e350c6: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = t414;
    *(uint8_t*)0x7fff001fed8e = t415;
    *(uint8_t*)0x7fff001fed8d = t416;
    *(uint8_t*)0x7fff001fed8c = t417;
    *(uint8_t*)0x7fff001fed8b = t418;
    *(uint8_t*)0x7fff001fed8a = t419;
    *(uint8_t*)0x7fff001fed89 = t420;
    *(uint64_t*)0x7fff001fed88 = v10229;

    // 0x180e35105: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v10291;

    // 0x180e35144: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v10353;

    // 0x180e3520a: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v10602;

    // 0x180e3521e: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e35227: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e3523e: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v10678;

    // 0x180e35259: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e35272: mov qword ptr [r8 + rax], r11
    *(uint8_t*)0x7fff001fec97 = t421;
    *(uint8_t*)0x7fff001fec96 = t422;
    *(uint8_t*)0x7fff001fec95 = t423;
    *(uint8_t*)0x7fff001fec94 = t424;
    *(uint8_t*)0x7fff001fec93 = t425;
    *(uint8_t*)0x7fff001fec92 = t426;
    *(uint8_t*)0x7fff001fec91 = t427;
    *(uint64_t*)0x7fff001fec90 = v10765;

    // 0x180e3527c: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v10785;

    // 0x180e3528d: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e352b2: cmp dword ptr [rbp - 0xd8], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e352c2: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e35328: add edx, r8d
    *(bytes<0>*)<sym> = t428;

    // 0x180e3532b: mov eax, r8d
    *(bytes<0>*)<sym> = t428;

    // 0x180e3532e: and eax, r12d
    *(bytes<0>*)<sym> = t429;

    // 0x180e35331: and edx, r12d
    *(bytes<0>*)<sym> = t430;

    // 0x180e3533e: add ecx, r9d
    *(bytes<0>*)<sym> = t431;

    // 0x180e35341: and r9d, r12d
    *(bytes<0>*)<sym> = t432;

    // 0x180e35347: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e35356: and r12d, ecx
    *(bytes<0>*)<sym> = t433;

    // 0x180e35364: cmp r9d, r12d
    *(bytes<0>*)<sym> = t434;

    // 0x180e35372: mov qword ptr [r15], rcx
    *(uint64_t*)0x7fff001fee40 = v11116;

    // 0x180e3537c: mov qword ptr [r15 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t435;
    *(uint8_t*)0x7fff001fee4e = t436;
    *(uint8_t*)0x7fff001fee4d = t437;
    *(uint8_t*)0x7fff001fee4c = t438;
    *(uint8_t*)0x7fff001fee4b = t439;
    *(uint8_t*)0x7fff001fee4a = t440;
    *(uint8_t*)0x7fff001fee49 = t441;
    *(uint64_t*)0x7fff001fee48 = v11129;

    // 0x180e35387: mov qword ptr [r15 + 0x38], rcx
    *(uint64_t*)0x7fff001fee78 = v11142;

    // 0x180e35392: mov qword ptr [r15 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t442;
    *(uint8_t*)0x7fff001feebe = t443;
    *(uint8_t*)0x7fff001feebd = t444;
    *(uint8_t*)0x7fff001feebc = t445;
    *(uint8_t*)0x7fff001feebb = t446;
    *(uint8_t*)0x7fff001feeba = t447;
    *(uint8_t*)0x7fff001feeb9 = t448;
    *(uint64_t*)0x7fff001feeb8 = v11155;

    // 0x180e3539d: mov qword ptr [r15 + 0x80], rcx
    *(uint64_t*)0x7fff001feec0 = v11168;

    // 0x180e353ab: mov qword ptr [r15 + 0xa0], rcx
    *(uint64_t*)0x7fff001feee0 = v11181;

    // 0x180e353b2: mov qword ptr [r15 + 0xb8], r13
    *(uint8_t*)0x7fff001feeff = t449;
    *(uint8_t*)0x7fff001feefe = t450;
    *(uint8_t*)0x7fff001feefd = t451;
    *(uint8_t*)0x7fff001feefc = t452;
    *(uint8_t*)0x7fff001feefb = t453;
    *(uint8_t*)0x7fff001feefa = t454;
    *(uint8_t*)0x7fff001feef9 = t455;
    *(uint64_t*)0x7fff001feef8 = v10500;

    // 0x180e353c6: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e353e8: movzx eax, r14b
    *(bytes<0>*)<sym> = t456;
    *(bytes<0>*)<sym> = t457;

    // 0x180e35423: mov qword ptr [r15 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t458;
    *(uint8_t*)0x7fff001fef36 = t459;
    *(uint8_t*)0x7fff001fef35 = t460;
    *(uint8_t*)0x7fff001fef34 = t461;
    *(uint8_t*)0x7fff001fef33 = t462;
    *(uint8_t*)0x7fff001fef32 = t463;
    *(uint8_t*)0x7fff001fef31 = t464;
    *(uint64_t*)0x7fff001fef30 = v11339;

    // 0x180e35503: mov qword ptr [r15 + 0xf8], rcx
    *(uint64_t*)0x7fff001fef38 = v11390;

    // 0x180e3550a: mov qword ptr [r15 + 0x130], rax
    *(uint64_t*)0x7fff001fef70 = v11554;

    // 0x180e35511: mov qword ptr [r15 + 0x128], rsi
    *(uint64_t*)0x7fff001fef68 = v11544;

    // 0x180e35550: mov qword ptr [r15 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t465;
    *(uint8_t*)0x7fff001fef7e = t466;
    *(uint8_t*)0x7fff001fef7d = t467;
    *(uint8_t*)0x7fff001fef7c = t468;
    *(uint8_t*)0x7fff001fef7b = t469;
    *(uint8_t*)0x7fff001fef7a = t470;
    *(uint8_t*)0x7fff001fef79 = t471;
    *(uint64_t*)0x7fff001fef78 = v11638;

    // 0x180e35621: mov qword ptr [r15 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v11922;

    // 0x180e35674: mov qword ptr [r15 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t472;
    *(uint8_t*)0x7fff001fefbe = t473;
    *(uint8_t*)0x7fff001fefbd = t474;
    *(uint8_t*)0x7fff001fefbc = t475;
    *(uint8_t*)0x7fff001fefbb = t476;
    *(uint8_t*)0x7fff001fefba = t477;
    *(uint8_t*)0x7fff001fefb9 = t478;
    *(uint64_t*)0x7fff001fefb8 = v11987;

    // 0x180e3575c: mov qword ptr [r15 + 0x198], r10
    *(uint64_t*)0x7fff001fefd8 = v12211;

    // 0x1803caf21: call 0x1802925d0
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xaf;
    *(uint64_t*)0x7fff001feff8 = 0x1803caf26;

    // 0x1802925f3: cmp r8, 0xf
    *(bytes<0>*)<sym> = 0x7f;

    // 0x180292684: cmp r8, 0x20
    *(bytes<0>*)<sym> = 0x6e;

    // 0x180292696: cmp dword ptr [rip + 0x7797b], 3
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x180292880: cmp r8, qword ptr [rip + 0x77799]
    *(bytes<0>*)<sym> = 0xfffffffffff8008e;

    // 0x1802928aa: cmp r8, 0x80
    *(bytes<0>*)<sym> = t479;

    // 0x18029291b: movdqu xmmword ptr [rcx + r9 - 0x80], xmm0
    *(uint8_t*)0x7fff001ff1ef = 0x0;
    *(uint8_t*)0x7fff001ff1ee = 0x0;
    *(uint8_t*)0x7fff001ff1ed = 0x0;
    *(uint8_t*)0x7fff001ff1ec = 0x0;
    *(uint8_t*)0x7fff001ff1eb = 0x0;
    *(uint8_t*)0x7fff001ff1ea = 0x0;
    *(uint8_t*)0x7fff001ff1e9 = 0x0;
    *(uint8_t*)0x7fff001ff1e8 = 0x0;
    *(uint8_t*)0x7fff001ff1e7 = 0x0;
    *(uint8_t*)0x7fff001ff1e6 = 0x0;
    *(uint8_t*)0x7fff001ff1e5 = 0x0;
    *(uint8_t*)0x7fff001ff1e4 = 0x0;
    *(uint8_t*)0x7fff001ff1e3 = 0x0;
    *(uint8_t*)0x7fff001ff1e2 = 0x0;
    *(uint8_t*)0x7fff001ff1e1 = 0x0;
    *(uint128_t*)0x7fff001ff1e0 = 0x0;

    // 0x180292922: movdqu xmmword ptr [rcx + r9 - 0x70], xmm0
    *(uint8_t*)0x7fff001ff1ff = 0x0;
    *(uint8_t*)0x7fff001ff1fe = 0x0;
    *(uint8_t*)0x7fff001ff1fd = 0x0;
    *(uint8_t*)0x7fff001ff1fc = 0x0;
    *(uint8_t*)0x7fff001ff1fb = 0x0;
    *(uint8_t*)0x7fff001ff1fa = 0x0;
    *(uint8_t*)0x7fff001ff1f9 = 0x0;
    *(uint8_t*)0x7fff001ff1f8 = 0x0;
    *(uint8_t*)0x7fff001ff1f7 = 0x0;
    *(uint8_t*)0x7fff001ff1f6 = 0x0;
    *(uint8_t*)0x7fff001ff1f5 = 0x0;
    *(uint8_t*)0x7fff001ff1f4 = 0x0;
    *(uint8_t*)0x7fff001ff1f3 = 0x0;
    *(uint8_t*)0x7fff001ff1f2 = 0x0;
    *(uint8_t*)0x7fff001ff1f1 = 0x0;
    *(uint128_t*)0x7fff001ff1f0 = 0x0;

    // 0x180292929: movdqu xmmword ptr [rcx + r9 - 0x60], xmm0
    *(uint8_t*)0x7fff001ff20f = 0x0;
    *(uint8_t*)0x7fff001ff20e = 0x0;
    *(uint8_t*)0x7fff001ff20d = 0x0;
    *(uint8_t*)0x7fff001ff20c = 0x0;
    *(uint8_t*)0x7fff001ff20b = 0x0;
    *(uint8_t*)0x7fff001ff20a = 0x0;
    *(uint8_t*)0x7fff001ff209 = 0x0;
    *(uint8_t*)0x7fff001ff208 = 0x0;
    *(uint8_t*)0x7fff001ff207 = 0x0;
    *(uint8_t*)0x7fff001ff206 = 0x0;
    *(uint8_t*)0x7fff001ff205 = 0x0;
    *(uint8_t*)0x7fff001ff204 = 0x0;
    *(uint8_t*)0x7fff001ff203 = 0x0;
    *(uint8_t*)0x7fff001ff202 = 0x0;
    *(uint8_t*)0x7fff001ff201 = 0x0;
    *(uint128_t*)0x7fff001ff200 = 0x0;

    // 0x180292930: movdqu xmmword ptr [rcx + r9 - 0x50], xmm0
    *(uint8_t*)0x7fff001ff21f = 0x0;
    *(uint8_t*)0x7fff001ff21e = 0x0;
    *(uint8_t*)0x7fff001ff21d = 0x0;
    *(uint8_t*)0x7fff001ff21c = 0x0;
    *(uint8_t*)0x7fff001ff21b = 0x0;
    *(uint8_t*)0x7fff001ff21a = 0x0;
    *(uint8_t*)0x7fff001ff219 = 0x0;
    *(uint8_t*)0x7fff001ff218 = 0x0;
    *(uint8_t*)0x7fff001ff217 = 0x0;
    *(uint8_t*)0x7fff001ff216 = 0x0;
    *(uint8_t*)0x7fff001ff215 = 0x0;
    *(uint8_t*)0x7fff001ff214 = 0x0;
    *(uint8_t*)0x7fff001ff213 = 0x0;
    *(uint8_t*)0x7fff001ff212 = 0x0;
    *(uint8_t*)0x7fff001ff211 = 0x0;
    *(uint128_t*)0x7fff001ff210 = 0x0;

    // 0x180292937: movdqu xmmword ptr [rcx + r9 - 0x40], xmm0
    *(uint8_t*)0x7fff001ff22f = 0x0;
    *(uint8_t*)0x7fff001ff22e = 0x0;
    *(uint8_t*)0x7fff001ff22d = 0x0;
    *(uint8_t*)0x7fff001ff22c = 0x0;
    *(uint8_t*)0x7fff001ff22b = 0x0;
    *(uint8_t*)0x7fff001ff22a = 0x0;
    *(uint8_t*)0x7fff001ff229 = 0x0;
    *(uint8_t*)0x7fff001ff228 = 0x0;
    *(uint8_t*)0x7fff001ff227 = 0x0;
    *(uint8_t*)0x7fff001ff226 = 0x0;
    *(uint8_t*)0x7fff001ff225 = 0x0;
    *(uint8_t*)0x7fff001ff224 = 0x0;
    *(uint8_t*)0x7fff001ff223 = 0x0;
    *(uint8_t*)0x7fff001ff222 = 0x0;
    *(uint8_t*)0x7fff001ff221 = 0x0;
    *(uint128_t*)0x7fff001ff220 = 0x0;

    // 0x18029293e: movdqu xmmword ptr [rcx + r9 - 0x30], xmm0
    *(uint8_t*)0x7fff001ff23f = 0x0;
    *(uint8_t*)0x7fff001ff23e = 0x0;
    *(uint8_t*)0x7fff001ff23d = 0x0;
    *(uint8_t*)0x7fff001ff23c = 0x0;
    *(uint8_t*)0x7fff001ff23b = 0x0;
    *(uint8_t*)0x7fff001ff23a = 0x0;
    *(uint8_t*)0x7fff001ff239 = 0x0;
    *(uint8_t*)0x7fff001ff238 = 0x0;
    *(uint8_t*)0x7fff001ff237 = 0x0;
    *(uint8_t*)0x7fff001ff236 = 0x0;
    *(uint8_t*)0x7fff001ff235 = 0x0;
    *(uint8_t*)0x7fff001ff234 = 0x0;
    *(uint8_t*)0x7fff001ff233 = 0x0;
    *(uint8_t*)0x7fff001ff232 = 0x0;
    *(uint8_t*)0x7fff001ff231 = 0x0;
    *(uint128_t*)0x7fff001ff230 = 0x0;

    // 0x180292945: movdqu xmmword ptr [rcx + r9 - 0x20], xmm0
    *(uint8_t*)0x7fff001ff24d = 0x0;
    *(uint8_t*)0x7fff001ff24c = 0x0;
    *(uint8_t*)0x7fff001ff24b = 0x0;
    *(uint8_t*)0x7fff001ff24a = 0x0;
    *(uint8_t*)0x7fff001ff249 = 0x0;
    *(uint8_t*)0x7fff001ff248 = 0x0;
    *(uint8_t*)0x7fff001ff247 = 0x0;
    *(uint8_t*)0x7fff001ff246 = 0x0;
    *(uint8_t*)0x7fff001ff245 = 0x0;
    *(uint8_t*)0x7fff001ff244 = 0x0;
    *(uint8_t*)0x7fff001ff243 = 0x0;
    *(uint8_t*)0x7fff001ff242 = 0x0;
    *(uint8_t*)0x7fff001ff241 = 0x0;
    *(uint128_t*)0x7fff001ff240 = 0x0;

    // 0x18029294c: movdqu xmmword ptr [rcx + r8 - 0x10], xmm0
    *(uint8_t*)0x7fff001ff25d = 0x0;
    *(uint8_t*)0x7fff001ff25c = 0x0;
    *(uint8_t*)0x7fff001ff25b = 0x0;
    *(uint8_t*)0x7fff001ff25a = 0x0;
    *(uint8_t*)0x7fff001ff259 = 0x0;
    *(uint8_t*)0x7fff001ff258 = 0x0;
    *(uint8_t*)0x7fff001ff257 = 0x0;
    *(uint8_t*)0x7fff001ff256 = 0x0;
    *(uint8_t*)0x7fff001ff255 = 0x0;
    *(uint8_t*)0x7fff001ff254 = 0x0;
    *(uint8_t*)0x7fff001ff253 = 0x0;
    *(uint8_t*)0x7fff001ff252 = 0x0;
    *(uint8_t*)0x7fff001ff251 = 0x0;
    *(uint8_t*)0x7fff001ff250 = 0x0;
    *(uint8_t*)0x7fff001ff24f = 0x0;
    *(uint128_t*)0x7fff001ff24e = 0x0;

    // 0x180292953: movdqu xmmword ptr [rax], xmm0
    *(uint8_t*)0x7fff001ff1df = 0x0;
    *(uint8_t*)0x7fff001ff1de = 0x0;
    *(uint8_t*)0x7fff001ff1dd = 0x0;
    *(uint8_t*)0x7fff001ff1dc = 0x0;
    *(uint8_t*)0x7fff001ff1db = 0x0;
    *(uint8_t*)0x7fff001ff1da = 0x0;
    *(uint8_t*)0x7fff001ff1d9 = 0x0;
    *(uint8_t*)0x7fff001ff1d8 = 0x0;
    *(uint8_t*)0x7fff001ff1d7 = 0x0;
    *(uint8_t*)0x7fff001ff1d6 = 0x0;
    *(uint8_t*)0x7fff001ff1d5 = 0x0;
    *(uint8_t*)0x7fff001ff1d4 = 0x0;
    *(uint8_t*)0x7fff001ff1d3 = 0x0;
    *(uint8_t*)0x7fff001ff1d2 = 0x0;
    *(uint8_t*)0x7fff001ff1d1 = 0x0;
    *(uint128_t*)0x7fff001ff1d0 = 0x0;

    // 0x1803caf2e: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xaf;
    *(uint64_t*)0x7fff001fee38 = 0x1803caf33;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t480;
    *(uint8_t*)0x7fff001fee4e = t481;
    *(uint8_t*)0x7fff001fee4d = t482;
    *(uint8_t*)0x7fff001fee4c = t483;
    *(uint8_t*)0x7fff001fee4b = t484;
    *(uint8_t*)0x7fff001fee4a = t485;
    *(uint8_t*)0x7fff001fee49 = t486;
    *(uint64_t*)0x7fff001fee48 = v12366;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t487;
    *(uint8_t*)0x7fff001fee36 = t488;
    *(uint8_t*)0x7fff001fee35 = t489;
    *(uint8_t*)0x7fff001fee34 = t490;
    *(uint8_t*)0x7fff001fee33 = t491;
    *(uint8_t*)0x7fff001fee32 = t492;
    *(uint8_t*)0x7fff001fee31 = t493;
    *(uint64_t*)0x7fff001fee30 = v12444;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v12799;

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
    *(uint8_t*)0x7fff001fee7f = t494;
    *(uint8_t*)0x7fff001fee7e = t495;
    *(uint8_t*)0x7fff001fee7d = t496;
    *(uint8_t*)0x7fff001fee7c = t497;
    *(uint8_t*)0x7fff001fee7b = t498;
    *(uint8_t*)0x7fff001fee7a = t499;
    *(uint8_t*)0x7fff001fee79 = t500;
    *(uint64_t*)0x7fff001fee78 = v12531;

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
    *(uint8_t*)0x7fff001fee2f = t501;
    *(uint8_t*)0x7fff001fee2e = t502;
    *(uint8_t*)0x7fff001fee2d = t503;
    *(uint8_t*)0x7fff001fee2c = t504;
    *(uint8_t*)0x7fff001fee2b = t505;
    *(uint8_t*)0x7fff001fee2a = t506;
    *(uint8_t*)0x7fff001fee29 = t507;
    *(uint64_t*)0x7fff001fee28 = v12813;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t508;
    *(uint8_t*)0x7fff001fee26 = t509;
    *(uint8_t*)0x7fff001fee25 = t510;
    *(uint8_t*)0x7fff001fee24 = t511;
    *(uint8_t*)0x7fff001fee23 = t512;
    *(uint8_t*)0x7fff001fee22 = t513;
    *(uint8_t*)0x7fff001fee21 = t514;
    *(uint64_t*)0x7fff001fee20 = v12400;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v12924;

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
    *(uint8_t*)0x7fff001feebf = t515;
    *(uint8_t*)0x7fff001feebe = t516;
    *(uint8_t*)0x7fff001feebd = t517;
    *(uint8_t*)0x7fff001feebc = t518;
    *(uint8_t*)0x7fff001feebb = t519;
    *(uint8_t*)0x7fff001feeba = t520;
    *(uint8_t*)0x7fff001feeb9 = t521;
    *(uint64_t*)0x7fff001feeb8 = v12515;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t522;
    *(uint8_t*)0x7fff001feec6 = t523;
    *(uint8_t*)0x7fff001feec5 = t524;
    *(uint8_t*)0x7fff001feec4 = t525;
    *(uint8_t*)0x7fff001feec3 = t526;
    *(uint8_t*)0x7fff001feec2 = t527;
    *(uint8_t*)0x7fff001feec1 = t528;
    *(uint64_t*)0x7fff001feec0 = v12523;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x80;
    *(uint8_t*)0x7fff001feeca = 0x29;
    *(uint8_t*)0x7fff001feec9 = 0x29;
    *(uint64_t*)0x7fff001feec8 = v12568;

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
    *(uint8_t*)0x7fff001feee7 = 0xe2;
    *(uint8_t*)0x7fff001feee6 = 0x2;
    *(uint8_t*)0x7fff001feee5 = 0xce;
    *(uint8_t*)0x7fff001feee4 = 0x5;
    *(uint8_t*)0x7fff001feee3 = 0x91;
    *(uint8_t*)0x7fff001feee2 = 0x41;
    *(uint8_t*)0x7fff001feee1 = 0x9d;
    *(uint64_t*)0x7fff001feee0 = v12388;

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
    *(uint8_t*)0x7fff001feeff = t529;
    *(uint8_t*)0x7fff001feefe = t530;
    *(uint8_t*)0x7fff001feefd = t531;
    *(uint8_t*)0x7fff001feefc = t532;
    *(uint8_t*)0x7fff001feefb = t533;
    *(uint8_t*)0x7fff001feefa = t534;
    *(uint8_t*)0x7fff001feef9 = t535;
    *(uint64_t*)0x7fff001feef8 = v12392;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t536;
    *(uint8_t*)0x7fff001fee36 = t537;
    *(uint8_t*)0x7fff001fee35 = t538;
    *(uint8_t*)0x7fff001fee34 = t539;
    *(uint8_t*)0x7fff001fee33 = t540;
    *(uint8_t*)0x7fff001fee32 = t541;
    *(uint8_t*)0x7fff001fee31 = t542;
    *(uint64_t*)0x7fff001fee30 = v12940;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v13088;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t543;
    *(uint8_t*)0x7fff001fef0e = t544;
    *(uint8_t*)0x7fff001fef0d = t545;
    *(uint8_t*)0x7fff001fef0c = t546;
    *(uint8_t*)0x7fff001fef0b = t547;
    *(uint8_t*)0x7fff001fef0a = t548;
    *(uint8_t*)0x7fff001fef09 = t549;
    *(uint64_t*)0x7fff001fef08 = v12550;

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
    *(uint8_t*)0x7fff001fef37 = t550;
    *(uint8_t*)0x7fff001fef36 = t551;
    *(uint8_t*)0x7fff001fef35 = t552;
    *(uint8_t*)0x7fff001fef34 = t553;
    *(uint8_t*)0x7fff001fef33 = t554;
    *(uint8_t*)0x7fff001fef32 = t555;
    *(uint8_t*)0x7fff001fef31 = t556;
    *(uint64_t*)0x7fff001fef30 = v12937;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v12402;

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
    *(uint8_t*)0x7fff001fef67 = t557;
    *(uint8_t*)0x7fff001fef66 = t558;
    *(uint8_t*)0x7fff001fef65 = t559;
    *(uint8_t*)0x7fff001fef64 = t560;
    *(uint8_t*)0x7fff001fef63 = t561;
    *(uint8_t*)0x7fff001fef62 = t562;
    *(uint8_t*)0x7fff001fef61 = t563;
    *(uint64_t*)0x7fff001fef60 = v12408;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t564;
    *(uint8_t*)0x7fff001fef7e = t565;
    *(uint8_t*)0x7fff001fef7d = t566;
    *(uint8_t*)0x7fff001fef7c = t567;
    *(uint8_t*)0x7fff001fef7b = t568;
    *(uint8_t*)0x7fff001fef7a = t569;
    *(uint8_t*)0x7fff001fef79 = t570;
    *(uint64_t*)0x7fff001fef78 = v12412;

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
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint8_t*)0x7fff001fefb7 = t571;
    *(uint8_t*)0x7fff001fefb6 = t572;
    *(uint8_t*)0x7fff001fefb5 = t573;
    *(uint8_t*)0x7fff001fefb4 = t574;
    *(uint8_t*)0x7fff001fefb3 = t575;
    *(uint8_t*)0x7fff001fefb2 = t576;
    *(uint8_t*)0x7fff001fefb1 = t577;
    *(uint64_t*)0x7fff001fefb0 = v13101;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t578;
    *(uint8_t*)0x7fff001fefbe = t579;
    *(uint8_t*)0x7fff001fefbd = t580;
    *(uint8_t*)0x7fff001fefbc = t581;
    *(uint8_t*)0x7fff001fefbb = t582;
    *(uint8_t*)0x7fff001fefba = t583;
    *(uint8_t*)0x7fff001fefb9 = t584;
    *(uint64_t*)0x7fff001fefb8 = v12422;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x80;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v12448;

    // 0x1803caf3d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v13367;

    // 0x18127f3a7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v13400;

    // 0x18127f3b8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v13421;

    // 0x18165042f: push rbp
    *(uint8_t*)0x7fff001fee37 = t578;
    *(uint8_t*)0x7fff001fee36 = t579;
    *(uint8_t*)0x7fff001fee35 = t580;
    *(uint8_t*)0x7fff001fee34 = t581;
    *(uint8_t*)0x7fff001fee33 = t582;
    *(uint8_t*)0x7fff001fee32 = t583;
    *(uint8_t*)0x7fff001fee31 = t584;
    *(uint64_t*)0x7fff001fee30 = v12422;

    // 0x18165043e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x75;
    *(uint8_t*)0x7fff001fed8e = 0x8e;
    *(uint8_t*)0x7fff001fed8d = 0xbd;
    *(uint8_t*)0x7fff001fed8c = 0x2;
    *(uint64_t*)0x7fff001fed88 = v13482;

    // 0x18165044a: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t585;
    *(uint8_t*)0x7fff001fed16 = t586;
    *(uint8_t*)0x7fff001fed15 = t587;
    *(uint8_t*)0x7fff001fed14 = t588;
    *(uint8_t*)0x7fff001fed13 = t589;
    *(uint8_t*)0x7fff001fed12 = t590;
    *(uint8_t*)0x7fff001fed11 = t591;
    *(uint64_t*)0x7fff001fed10 = v13495;

    // 0x181650456: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t592;
    *(uint8_t*)0x7fff001fedbe = t593;
    *(uint8_t*)0x7fff001fedbd = t594;
    *(uint8_t*)0x7fff001fedbc = t595;
    *(uint8_t*)0x7fff001fedbb = t596;
    *(uint8_t*)0x7fff001fedba = t597;
    *(uint8_t*)0x7fff001fedb9 = t598;
    *(uint64_t*)0x7fff001fedb8 = v13508;

    // 0x18165046a: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t599;
    *(uint8_t*)0x7fff001fed06 = t600;
    *(uint8_t*)0x7fff001fed05 = t601;
    *(uint8_t*)0x7fff001fed04 = t602;
    *(uint8_t*)0x7fff001fed03 = t603;
    *(uint8_t*)0x7fff001fed02 = t604;
    *(uint8_t*)0x7fff001fed01 = t605;
    *(uint64_t*)0x7fff001fed00 = v13525;

    // 0x18165048e: cmp r8, rax
    *(bytes<0>*)<sym> = 0x76d50cbe440722c0;

    // 0x1816504c7: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t606;
    *(uint8_t*)0x7fff001fecfe = t607;
    *(uint8_t*)0x7fff001fecfd = t608;
    *(uint8_t*)0x7fff001fecfc = t609;
    *(uint8_t*)0x7fff001fecfb = t610;
    *(uint8_t*)0x7fff001fecfa = t611;
    *(uint8_t*)0x7fff001fecf9 = t612;
    *(uint64_t*)0x7fff001fecf8 = v13600;

    // 0x1816504da: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0xe2;
    *(uint8_t*)0x7fff001fed0e = 0x2;
    *(uint8_t*)0x7fff001fed0d = 0xce;
    *(uint8_t*)0x7fff001fed0c = 0x5;
    *(uint64_t*)0x7fff001fed08 = v13617;

    // 0x1816504e9: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t613;
    *(uint8_t*)0x7fff001fecf6 = t614;
    *(uint8_t*)0x7fff001fecf5 = t615;
    *(uint8_t*)0x7fff001fecf4 = t616;
    *(uint8_t*)0x7fff001fecf3 = t617;
    *(uint8_t*)0x7fff001fecf2 = t618;
    *(uint8_t*)0x7fff001fecf1 = t619;
    *(uint64_t*)0x7fff001fecf0 = v13630;

    // 0x1816504f8: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t620;
    *(uint8_t*)0x7fff001feda6 = t621;
    *(uint8_t*)0x7fff001feda5 = t622;
    *(uint8_t*)0x7fff001feda4 = t623;
    *(uint8_t*)0x7fff001feda3 = t624;
    *(uint8_t*)0x7fff001feda2 = t625;
    *(uint8_t*)0x7fff001feda1 = t626;
    *(uint64_t*)0x7fff001feda0 = v13643;

    // 0x181650507: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t627;
    *(uint8_t*)0x7fff001fece6 = t628;
    *(uint8_t*)0x7fff001fece5 = t629;
    *(uint8_t*)0x7fff001fece4 = t630;
    *(uint8_t*)0x7fff001fece3 = t631;
    *(uint8_t*)0x7fff001fece2 = t632;
    *(uint8_t*)0x7fff001fece1 = t633;
    *(uint64_t*)0x7fff001fece0 = v13656;

    // 0x181650516: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t634;
    *(uint8_t*)0x7fff001fecd6 = t635;
    *(uint8_t*)0x7fff001fecd5 = t636;
    *(uint8_t*)0x7fff001fecd4 = t637;
    *(uint8_t*)0x7fff001fecd3 = t638;
    *(uint8_t*)0x7fff001fecd2 = t639;
    *(uint8_t*)0x7fff001fecd1 = t640;
    *(uint64_t*)0x7fff001fecd0 = v13669;

    // 0x18165051d: movups xmmword ptr [rdx + r11], xmm0
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint8_t*)0x7fff001ff058 = 0x0;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint128_t*)0x7fff001ff050 = 0x0;

    // 0x18165055d: mov qword ptr [rdx + r11], rsi
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint64_t*)0x7fff001ff060 = v13739;

    // 0x181650591: mov word ptr [rdx + r11], cx
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint8_t*)0x7fff001ff068 = 0x0;
    *(uint16_t*)0x7fff001ff068 = 0x0;

    // 0x1816505ea: mov qword ptr [rbp - 0x148], rdi
    *(uint64_t*)0x7fff001fece8 = v13521;

    // 0x1816505f7: mov qword ptr [rbp - 0x168], rsi
    *(uint64_t*)0x7fff001fecc8 = v13900;

    // 0x181650601: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v13919;

    // 0x181650605: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v13538;

    // 0x18165062c: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v13985;

    // 0x18165063a: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v13540;

    // 0x181650654: mov qword ptr [rbp - 0x158], r12
    *(uint64_t*)0x7fff001fecd8 = v13363;

    // 0x181650668: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v13559;

    // 0x18165067c: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v14092;

    // 0x181650697: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v14118;

    // 0x1816506ab: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v14142;

    // 0x1816506c6: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1816506cf: cmp rcx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x181650761: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v14187;

    // 0x1816507e4: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v14563;

    // 0x181650814: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v14637;

    // 0x181650870: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v14732;

    // 0x1816508d0: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v14770;

    // 0x1816508f6: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v14826;

    // 0x181650948: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x249e0040295e05cd;

    // 0x181650959: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v15014;

    // 0x18165096a: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v15031;

    // 0x18165097c: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v15059;

    // 0x1816509a4: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xffffffff8;

    // 0x1816509f6: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v15215;

    // 0x181650a00: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v15143;

    // 0x181650a63: cmp r12, rcx
    *(bytes<0>*)<sym> = v15169;

    // 0x181650a95: cmp r11, rcx
    *(bytes<0>*)<sym> = v15304;

    // 0x181650a9b: cmp r15, r11
    *(bytes<0>*)<sym> = v15311;

    // 0x181650aad: mov qword ptr [rbp - 0x108], r9
    *(uint64_t*)0x7fff001fed28 = v15503;

    // 0x181650ad0: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v15495;

    // 0x181650ad7: mov qword ptr [rbp - 0x118], r8
    *(uint64_t*)0x7fff001fed18 = v15555;

    // 0x181650aef: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v15586;

    // 0x181650afb: cmp r9, rcx
    *(bytes<0>*)<sym> = v15542;

    // 0x181650b01: mov dword ptr [rbp - 0x94], edx
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x181650b07: cmp r8, rcx
    *(bytes<0>*)<sym> = v15555;

    // 0x181650b0e: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v15652;

    // 0x181650ce3: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v16234;

    // 0x181650d26: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v16314;

    // 0x181650d30: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v16332;

    // 0x181650d85: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v16436;

    // 0x181650d99: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v16458;

    // 0x181650dd1: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v16531;

    // 0x181650eda: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x20862853c8d6863a;

    // 0x181650f0c: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v16897;

    // 0x181650f1a: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v16926;

    // 0x181651006: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v17175;

    // 0x18165104d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x548411738bdefe02;

    // 0x181651093: mov qword ptr [rbp - 0x100], r14
    *(uint64_t*)0x7fff001fed30 = v17361;

    // 0x1816510c1: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v17308;

    // 0x181651117: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v17534;

    // 0x18165112e: mov qword ptr [rbp - 0xc8], r10
    *(uint64_t*)0x7fff001fed68 = v17464;

    // 0x181651138: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v17585;

    // 0x18165113f: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v17565;

    // 0x181651149: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v17614;

    // 0x181651153: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v17532;

    // 0x18165115e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t641;
    *(uint8_t*)0x7fff001fee0e = t642;
    *(uint8_t*)0x7fff001fee0d = t643;
    *(uint8_t*)0x7fff001fee0c = t644;
    *(uint8_t*)0x7fff001fee0b = t645;
    *(uint8_t*)0x7fff001fee0a = t646;
    *(uint8_t*)0x7fff001fee09 = t647;
    *(uint64_t*)0x7fff001fee08 = v17649;

    // 0x181651182: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x181651189: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x1ff;

    // 0x1816511cd: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x1;

    // 0x1816511d4: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0x1ff;

    // 0x18165120d: mov qword ptr [rbp - 0xc0], r13
    *(uint64_t*)0x7fff001fed70 = v16070;

    // 0x181651236: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t648;
    *(uint8_t*)0x7fff001fedbe = t649;
    *(uint8_t*)0x7fff001fedbd = t650;
    *(uint8_t*)0x7fff001fedbc = t651;
    *(uint8_t*)0x7fff001fedbb = t652;
    *(uint8_t*)0x7fff001fedba = t653;
    *(uint8_t*)0x7fff001fedb9 = t654;
    *(uint64_t*)0x7fff001fedb8 = v17977;

    // 0x181651311: cmp rsi, rax
    *(bytes<0>*)<sym> = v18209;

    // 0x18165131a: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181651342: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v18308;

    // 0x18165139f: cmp rdx, 0x29
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816513b4: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v18448;

    // 0x181651421: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t655;
    *(uint8_t*)0x7fff001fee2e = t656;
    *(uint8_t*)0x7fff001fee2d = t657;
    *(uint8_t*)0x7fff001fee2c = t658;
    *(uint8_t*)0x7fff001fee2b = t659;
    *(uint8_t*)0x7fff001fee2a = t660;
    *(uint8_t*)0x7fff001fee29 = t661;
    *(uint64_t*)0x7fff001fee28 = v18611;

    // 0x181651467: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t662;
    *(uint8_t*)0x7fff001feda6 = t663;
    *(uint8_t*)0x7fff001feda5 = t664;
    *(uint8_t*)0x7fff001feda4 = t665;
    *(uint8_t*)0x7fff001feda3 = t666;
    *(uint8_t*)0x7fff001feda2 = t667;
    *(uint8_t*)0x7fff001feda1 = t668;
    *(uint64_t*)0x7fff001feda0 = v18686;

    // 0x1816514ee: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t669;
    *(uint8_t*)0x7fff001fedee = t670;
    *(uint8_t*)0x7fff001feded = t671;
    *(uint8_t*)0x7fff001fedec = t672;
    *(uint8_t*)0x7fff001fedeb = t673;
    *(uint8_t*)0x7fff001fedea = t674;
    *(uint8_t*)0x7fff001fede9 = t675;
    *(uint64_t*)0x7fff001fede8 = v18916;

    // 0x18165153d: cmp esi, edx
    *(bytes<0>*)<sym> = 0x363df91;

    // 0x181651564: cmp edi, r10d
    *(bytes<0>*)<sym> = 0xfe167fb2;

    // 0x181651572: mov qword ptr [rdi], r15
    *(uint8_t*)0x7fff001fee47 = 0xf7;
    *(uint8_t*)0x7fff001fee46 = 0xca;
    *(uint8_t*)0x7fff001fee45 = 0xab;
    *(uint8_t*)0x7fff001fee44 = 0x26;
    *(uint8_t*)0x7fff001fee43 = 0xc0;
    *(uint8_t*)0x7fff001fee42 = 0x26;
    *(uint8_t*)0x7fff001fee41 = 0xd2;
    *(uint64_t*)0x7fff001fee40 = v19102;

    // 0x181651579: mov qword ptr [rdi + 8], r10
    *(uint8_t*)0x7fff001fee4f = t676;
    *(uint8_t*)0x7fff001fee4e = t677;
    *(uint8_t*)0x7fff001fee4d = t678;
    *(uint8_t*)0x7fff001fee4c = t679;
    *(uint8_t*)0x7fff001fee4b = t680;
    *(uint8_t*)0x7fff001fee4a = t681;
    *(uint8_t*)0x7fff001fee49 = t682;
    *(uint64_t*)0x7fff001fee48 = v19115;

    // 0x181651581: mov qword ptr [rdi + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t683;
    *(uint8_t*)0x7fff001fee7e = t684;
    *(uint8_t*)0x7fff001fee7d = t685;
    *(uint8_t*)0x7fff001fee7c = t686;
    *(uint8_t*)0x7fff001fee7b = t687;
    *(uint8_t*)0x7fff001fee7a = t688;
    *(uint8_t*)0x7fff001fee79 = t689;
    *(uint64_t*)0x7fff001fee78 = v19128;

    // 0x181651585: mov qword ptr [rdi + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = t690;
    *(uint8_t*)0x7fff001feebe = t691;
    *(uint8_t*)0x7fff001feebd = t692;
    *(uint8_t*)0x7fff001feebc = t693;
    *(uint8_t*)0x7fff001feebb = t694;
    *(uint8_t*)0x7fff001feeba = t695;
    *(uint8_t*)0x7fff001feeb9 = t696;
    *(uint64_t*)0x7fff001feeb8 = v18367;

    // 0x18165158d: mov qword ptr [rdi + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t697;
    *(uint8_t*)0x7fff001feec6 = t698;
    *(uint8_t*)0x7fff001feec5 = t699;
    *(uint8_t*)0x7fff001feec4 = t700;
    *(uint8_t*)0x7fff001feec3 = t701;
    *(uint8_t*)0x7fff001feec2 = t702;
    *(uint8_t*)0x7fff001feec1 = t703;
    *(uint64_t*)0x7fff001feec0 = v19152;

    // 0x181651594: mov qword ptr [rdi + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t704;
    *(uint8_t*)0x7fff001fef0e = t705;
    *(uint8_t*)0x7fff001fef0d = t706;
    *(uint8_t*)0x7fff001fef0c = t707;
    *(uint8_t*)0x7fff001fef0b = t708;
    *(uint8_t*)0x7fff001fef0a = t709;
    *(uint8_t*)0x7fff001fef09 = t710;
    *(uint64_t*)0x7fff001fef08 = v18766;

    // 0x1816515a2: mov qword ptr [rdi + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t711;
    *(uint8_t*)0x7fff001fef36 = t712;
    *(uint8_t*)0x7fff001fef35 = t713;
    *(uint8_t*)0x7fff001fef34 = t714;
    *(uint8_t*)0x7fff001fef33 = t715;
    *(uint8_t*)0x7fff001fef32 = t716;
    *(uint8_t*)0x7fff001fef31 = t717;
    *(uint64_t*)0x7fff001fef30 = v19176;

    // 0x1816515a9: mov qword ptr [rdi + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t718;
    *(uint8_t*)0x7fff001fefb6 = t719;
    *(uint8_t*)0x7fff001fefb5 = t720;
    *(uint8_t*)0x7fff001fefb4 = t721;
    *(uint8_t*)0x7fff001fefb3 = t722;
    *(uint8_t*)0x7fff001fefb2 = t723;
    *(uint8_t*)0x7fff001fefb1 = t724;
    *(uint64_t*)0x7fff001fefb0 = v18892;

    // 0x1816515b4: mov qword ptr [rdi + 0x178], r8
    *(uint8_t*)0x7fff001fefbf = t725;
    *(uint8_t*)0x7fff001fefbe = t726;
    *(uint8_t*)0x7fff001fefbd = t727;
    *(uint8_t*)0x7fff001fefbc = t728;
    *(uint8_t*)0x7fff001fefbb = t729;
    *(uint8_t*)0x7fff001fefba = t730;
    *(uint8_t*)0x7fff001fefb9 = t731;
    *(uint64_t*)0x7fff001fefb8 = v19200;

    // 0x1816515c4: test r11d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x1e9804e;

    // 0x181651699: mov qword ptr [rbx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xc1;
    *(uint8_t*)0x7fff001fefde = 0x71;
    *(uint8_t*)0x7fff001fefdd = 0xad;
    *(uint8_t*)0x7fff001fefdc = 0x45;
    *(uint8_t*)0x7fff001fefdb = 0x39;
    *(uint8_t*)0x7fff001fefda = 0x44;
    *(uint8_t*)0x7fff001fefd9 = 0xbb;
    *(uint64_t*)0x7fff001fefd8 = v19451;

    // 0x1816516db: mov qword ptr [rbx + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xa5;
    *(uint8_t*)0x7fff001fefe6 = 0x8b;
    *(uint8_t*)0x7fff001fefe5 = 0xdc;
    *(uint8_t*)0x7fff001fefe4 = 0x7;
    *(uint8_t*)0x7fff001fefe3 = 0x82;
    *(uint8_t*)0x7fff001fefe2 = 0xc0;
    *(uint8_t*)0x7fff001fefe1 = 0xa2;
    *(uint64_t*)0x7fff001fefe0 = v19526;

    // 0x180ce7ca3: push rbp
    *(uint8_t*)0x7fff001fee37 = t732;
    *(uint8_t*)0x7fff001fee36 = t733;
    *(uint8_t*)0x7fff001fee35 = t734;
    *(uint8_t*)0x7fff001fee34 = t735;
    *(uint8_t*)0x7fff001fee33 = t736;
    *(uint8_t*)0x7fff001fee32 = t737;
    *(uint8_t*)0x7fff001fee31 = t738;
    *(uint64_t*)0x7fff001fee30 = v19757;

    // 0x180ce7ccb: cmp edx, 0x68
    *(bytes<0>*)<sym> = 0x3944bbbf;

    // 0x180ce7ce4: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x2e35a8a;

    // 0x180ce7d72: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0xf7;
    *(uint8_t*)0x7fff001fec96 = 0xa9;
    *(uint8_t*)0x7fff001fec95 = 0xd;
    *(uint8_t*)0x7fff001fec94 = 0xad;
    *(uint8_t*)0x7fff001fec93 = 0x4f;
    *(uint8_t*)0x7fff001fec92 = 0xb9;
    *(uint8_t*)0x7fff001fec91 = 0xdb;
    *(uint64_t*)0x7fff001fec90 = v20023;

    // 0x180ce7d7e: mov dword ptr [rbp - 0xa8], edx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x180ce7d91: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0xc1;
    *(uint8_t*)0x7fff001fed6e = 0x71;
    *(uint8_t*)0x7fff001fed6d = 0xad;
    *(uint8_t*)0x7fff001fed6c = 0x45;
    *(uint8_t*)0x7fff001fed6b = 0x39;
    *(uint8_t*)0x7fff001fed6a = 0x44;
    *(uint8_t*)0x7fff001fed69 = 0xbb;
    *(uint64_t*)0x7fff001fed68 = v19797;

    // 0x180ce7dbd: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0xfd;
    *(uint8_t*)0x7fff001fedbe = 0xc4;
    *(uint8_t*)0x7fff001fedbd = 0x2e;
    *(uint8_t*)0x7fff001fedbc = 0xf5;
    *(uint8_t*)0x7fff001fedbb = 0xeb;
    *(uint8_t*)0x7fff001fedba = 0x98;
    *(uint8_t*)0x7fff001fedb9 = 0x7c;
    *(uint64_t*)0x7fff001fedb8 = v20003;

    // 0x180ce7dce: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0xc;
    *(uint8_t*)0x7fff001fec9e = 0xf6;
    *(uint8_t*)0x7fff001fec9d = 0xcc;
    *(uint8_t*)0x7fff001fec9c = 0xfb;
    *(uint8_t*)0x7fff001fec9b = 0xaf;
    *(uint8_t*)0x7fff001fec9a = 0xb7;
    *(uint8_t*)0x7fff001fec99 = 0xda;
    *(uint64_t*)0x7fff001fec98 = v20136;

    // 0x180ce7ddd: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v20156;

    // 0x180ce7e21: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0xd3;
    *(uint8_t*)0x7fff001fecae = 0x7a;
    *(uint8_t*)0x7fff001fecad = 0x53;
    *(uint8_t*)0x7fff001fecac = 0x5;
    *(uint8_t*)0x7fff001fecab = 0x8d;
    *(uint8_t*)0x7fff001fecaa = 0x59;
    *(uint8_t*)0x7fff001feca9 = 0xbc;
    *(uint64_t*)0x7fff001feca8 = v20238;

    // 0x180ce7e30: mov dword ptr [rbp - 0xa0], ecx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x180ce7e3b: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v20269;

    // 0x180ce7e49: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v20287;

    // 0x180ce7e66: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x2e03c0aeaeb9ff21;

    // 0x180ce7e7c: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x2e03c0aeaeb9ff22;

    // 0x180ce7e9d: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v20345;

    // 0x180ce7eb0: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xee;
    *(uint64_t*)0x7fff001fecc8 = v19747;

    // 0x180ce7ebb: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0xf7;
    *(uint8_t*)0x7fff001fed16 = 0xca;
    *(uint8_t*)0x7fff001fed15 = 0xab;
    *(uint8_t*)0x7fff001fed14 = 0x26;
    *(uint8_t*)0x7fff001fed13 = 0xc0;
    *(uint8_t*)0x7fff001fed12 = 0x26;
    *(uint8_t*)0x7fff001fed11 = 0xd2;
    *(uint64_t*)0x7fff001fed10 = v20420;

    // 0x180ce7ec7: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t739;
    *(uint8_t*)0x7fff001fed66 = t740;
    *(uint8_t*)0x7fff001fed65 = t741;
    *(uint8_t*)0x7fff001fed64 = t742;
    *(uint8_t*)0x7fff001fed63 = t743;
    *(uint8_t*)0x7fff001fed62 = t744;
    *(uint8_t*)0x7fff001fed61 = t745;
    *(uint64_t*)0x7fff001fed60 = v20433;

    // 0x180ce7ed3: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint8_t*)0x7fff001feca3 = 0x7f;
    *(uint8_t*)0x7fff001feca2 = 0xff;
    *(uint8_t*)0x7fff001feca1 = 0xb6;
    *(uint64_t*)0x7fff001feca0 = v20446;

    // 0x180ce7edf: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t746;
    *(uint8_t*)0x7fff001fecc6 = t747;
    *(uint8_t*)0x7fff001fecc5 = t748;
    *(uint8_t*)0x7fff001fecc4 = t749;
    *(uint8_t*)0x7fff001fecc3 = t750;
    *(uint8_t*)0x7fff001fecc2 = t751;
    *(uint8_t*)0x7fff001fecc1 = t752;
    *(uint64_t*)0x7fff001fecc0 = v20459;

    // 0x180ce7eee: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t753;
    *(uint8_t*)0x7fff001fecbe = t754;
    *(uint8_t*)0x7fff001fecbd = t755;
    *(uint8_t*)0x7fff001fecbc = t756;
    *(uint8_t*)0x7fff001fecbb = t757;
    *(uint8_t*)0x7fff001fecba = t758;
    *(uint8_t*)0x7fff001fecb9 = t759;
    *(uint64_t*)0x7fff001fecb8 = v20472;

    // 0x180ce7efd: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0xe2;
    *(uint8_t*)0x7fff001fecd6 = 0x2;
    *(uint8_t*)0x7fff001fecd5 = 0xce;
    *(uint8_t*)0x7fff001fecd4 = 0x5;
    *(uint8_t*)0x7fff001fecd3 = 0x91;
    *(uint8_t*)0x7fff001fecd2 = 0x41;
    *(uint8_t*)0x7fff001fecd1 = 0x9d;
    *(uint64_t*)0x7fff001fecd0 = v20485;

    // 0x180ce7f14: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = t760;
    *(uint8_t*)0x7fff001fecb6 = t761;
    *(uint8_t*)0x7fff001fecb5 = t762;
    *(uint8_t*)0x7fff001fecb4 = t763;
    *(uint8_t*)0x7fff001fecb3 = t764;
    *(uint8_t*)0x7fff001fecb2 = t765;
    *(uint8_t*)0x7fff001fecb1 = t766;
    *(uint64_t*)0x7fff001fecb0 = v20500;

    // 0x180ce7f23: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t767;
    *(uint8_t*)0x7fff001fed36 = t768;
    *(uint8_t*)0x7fff001fed35 = t769;
    *(uint8_t*)0x7fff001fed34 = t770;
    *(uint8_t*)0x7fff001fed33 = t771;
    *(uint8_t*)0x7fff001fed32 = t772;
    *(uint8_t*)0x7fff001fed31 = t773;
    *(uint64_t*)0x7fff001fed30 = v20513;

    // 0x180ce7f32: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t774;
    *(uint8_t*)0x7fff001fed26 = t775;
    *(uint8_t*)0x7fff001fed25 = t776;
    *(uint8_t*)0x7fff001fed24 = t777;
    *(uint8_t*)0x7fff001fed23 = t778;
    *(uint8_t*)0x7fff001fed22 = t779;
    *(uint8_t*)0x7fff001fed21 = t780;
    *(uint64_t*)0x7fff001fed20 = v20526;

    // 0x180ce7f39: mov dword ptr [rdx + rax], ecx
    *(uint8_t*)0x7fff001fed0b = 0x80;
    *(uint8_t*)0x7fff001fed0a = 0x95;
    *(uint8_t*)0x7fff001fed09 = 0x66;
    *(uint32_t*)0x7fff001fed08 = 0x80956618;

    // 0x180ce7f74: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = 0xa5;
    *(uint8_t*)0x7fff001fed2e = 0x8b;
    *(uint8_t*)0x7fff001fed2d = 0xdc;
    *(uint8_t*)0x7fff001fed2c = 0x7;
    *(uint8_t*)0x7fff001fed2b = 0x82;
    *(uint8_t*)0x7fff001fed2a = 0xc0;
    *(uint8_t*)0x7fff001fed29 = 0xa2;
    *(uint64_t*)0x7fff001fed28 = v20312;

    // 0x180ce80b0: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce80c2: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x8;

    // 0x180ce80d4: test r11d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce80e6: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce8111: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xfe;

    // 0x180ce8130: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v21217;

    // 0x180ce8164: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v21248;

    // 0x180ce8174: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v21285;

    // 0x180ce817f: cmp eax, r10d
    *(bytes<0>*)<sym> = 0xff800008;

    // 0x180ce81a1: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x180ce81d2: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v21436;

    // 0x180ce81e6: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v21469;

    // 0x180ce81f3: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v21487;

    // 0x180ce820c: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v21549;

    // 0x180ce8216: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v21570;

    // 0x180ce8228: mov qword ptr [rbp - 0x158], r14
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v20960;

    // 0x180ce8231: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v21605;

    // 0x180ce824d: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v21644;

    // 0x180ce8254: mov dword ptr [rbp - 0xe4], r12d
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x180ce826c: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v21700;

    // 0x180ce8275: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v21689;

    // 0x180ce8282: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v21741;

    // 0x180ce828c: mov dword ptr [rbp - 0xec], ecx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x180ce8297: mov dword ptr [rbp - 0xf0], ecx
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x180ce82a8: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v21800;

    // 0x180ce82b1: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v21818;

    // 0x180ce82bb: mov dword ptr [rbp - 0xe8], eax
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x180ce82c6: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v21854;

    // 0x180ce82d2: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v21874;

    // 0x180ce82f8: mov dword ptr [rbp - 0xd4], eax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x180ce8300: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce8305: mov dword ptr [rbp - 0xf4], eax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint32_t*)0x7fff001fed3c = 0x0;

    // 0x180ce8319: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v21968;

    // 0x180ce8327: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v21987;

    // 0x180ce8331: mov dword ptr [rbp - 0xd8], eax
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x180ce8341: mov dword ptr [rbp - 0xe0], edx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x180ce8349: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce834e: mov dword ptr [rbp - 0xdc], eax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x180ce836d: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x180ce837b: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x180ce838b: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce839b: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v22184;

    // 0x180ce83a2: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce83d7: cmp dword ptr [rbp - 0x30], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce8461: cmp eax, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce846b: cmp dword ptr [rbp - 0x30], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce8475: cmp edx, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce849d: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce84b0: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce84f5: cmp dword ptr [rbp - 0x14], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce851d: cmp r11d, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce852d: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce8538: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v22832;

    // 0x180ce853f: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v22782;

    // 0x180ce854e: mov dword ptr [rbp - 0x80], ecx
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x180ce855d: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v22889;

    // 0x180ce856d: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v22925;

    // 0x180ce8580: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v22950;

    // 0x180ce8591: mov dword ptr [rbp - 0x14], ebx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x180ce8594: cmp eax, edx
    *(bytes<0>*)<sym> = 0x2;

    // 0x180ce859c: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v22998;

    // 0x180ce85a2: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ce85a9: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v23034;

    // 0x180ce87d9: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = t781;
    *(uint8_t*)0x7fff001fedc6 = t782;
    *(uint8_t*)0x7fff001fedc5 = t783;
    *(uint8_t*)0x7fff001fedc4 = t784;
    *(uint8_t*)0x7fff001fedc3 = t785;
    *(uint8_t*)0x7fff001fedc2 = t786;
    *(uint8_t*)0x7fff001fedc1 = t787;
    *(uint64_t*)0x7fff001fedc0 = v23689;

    // 0x180ce881f: cmp rbx, rcx
    *(bytes<0>*)<sym> = t788;

    // 0x180ce882a: and eax, edi
    *(bytes<0>*)<sym> = t789;

    // 0x180ce8908: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t790;
    *(uint8_t*)0x7fff001fedce = t791;
    *(uint8_t*)0x7fff001fedcd = t792;
    *(uint8_t*)0x7fff001fedcc = t793;
    *(uint8_t*)0x7fff001fedcb = t794;
    *(uint8_t*)0x7fff001fedca = t795;
    *(uint8_t*)0x7fff001fedc9 = t796;
    *(uint64_t*)0x7fff001fedc8 = v23808;

    // 0x180ce8919: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x2d;
    *(uint8_t*)0x7fff001fedee = 0xde;
    *(uint8_t*)0x7fff001feded = 0x29;
    *(uint8_t*)0x7fff001fedec = 0x2d;
    *(uint8_t*)0x7fff001fedeb = 0xa5;
    *(uint8_t*)0x7fff001fedea = 0x74;
    *(uint8_t*)0x7fff001fede9 = 0xda;
    *(uint64_t*)0x7fff001fede8 = v24075;
```
