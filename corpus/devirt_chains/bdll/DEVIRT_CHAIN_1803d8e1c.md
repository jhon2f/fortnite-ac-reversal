# Devirtualized pseudocode — chain bdll_1803d8e1c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d8e1c` |
| seed | `0x359c6184f21f2756` |
| insns_emulated | `4000` |
| expected_insns | `4731` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x181280d12` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3370 |
| raw mem_writes | 3883 |
| stmts after lifting | 7253 |
| constant-only writes before fold | 5224 |
| constant-only writes after fold  | 5224 |
| byte-stores coalesced | 399 |
| stmts killed by DCE | 3748 |
| CSE duplicate RHS avoided | 18 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x8eaa319a95a52b59
   rcx = 0xccb5f893d003ae9d
   rdx = 0x0
   r12 = 0x7fff001ff0d8
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0x181280d15
```

## CSE common sub-expressions

```
    t1 = (v3727 - v3627)
    t2 = (v3761 + v3627)
    t3 = (v3773 * v3765)
    t4 = (v3775 + v3611)
    t5 = (v3787 * v3765)
    t6 = (v3789 + v3827)
    t7 = (v4035 * v2058)
    t8 = (v4428 * v4409)
    t9 = zext<?>(v4434)
   t10 = zext<?>(v4437)
   t11 = zext<?>(v4447)
   t12 = zext<?>(v4456)
   t13 = zext<?>(v4459)
   t14 = zext<?>(v4467)
   t15 = zext<?>(v4475)
   t16 = zext<?>(v4478)
   t17 = zext<?>(v4491)
   t18 = (v4499 >> 0x18)
   t19 = zext<?>(v4521)
   t20 = zext<?>(v4524)
   t21 = (v4532 >> 0x18)
   t22 = zext<?>(v4543)
   t23 = zext<?>(v4557)
   t24 = concat(0x0, (((~(v4583) & ~(v4587)) == 1) ? 0x1 : 0x0))
   t25 = zext<?>(v4591)
   t26 = zext<?>(v4600)
   t27 = zext<?>(v4611)
   t28 = concat(0x0, ((v4628 == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v4636)
   t30 = zext<?>(v4639)
   t31 = (v4647 << 0x18)
   t32 = (v4492 | v4649)
   t33 = (v4663 >> 0x30)
   t34 = (v4672 >> 0x30)
   t35 = concat(0x0, (((~(v4703) & ~(v4707)) == 1) ? 0x1 : 0x0))
   t36 = concat(0x0, ((v4723 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v4727)
   t38 = zext<?>(v4735)
   t39 = zext<?>(v4743)
   t40 = zext<?>(v4760)
   t41 = concat(0x0, ((v4758 == 0) ? 0x1 : 0x0))
   t42 = concat(0x0, ((v4777 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v4781)
   t44 = zext<?>(v4789)
   t45 = zext<?>(v4797)
   t46 = zext<?>(v4817)
   t47 = zext<?>(v4826)
   t48 = zext<?>(v4829)
   t49 = (v4830 << 0x30)
   t50 = (v4656 & v4844)
   t51 = (v4846 | v4837)
   t52 = (v4932 - v4853)
   t53 = zext<?>(v4974)
   t54 = zext<?>(v4979)
   t55 = (v4987 >> 0x18)
   t56 = concat(0x0, (((~(v5018) & ~(v5022)) == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v5026)
   t58 = zext<?>(v5037)
   t59 = (v5038 << 0x18)
   t60 = (v4980 | v5042)
   t61 = zext<?>(v5056)
   t62 = (v5064 >> 0x30)
   t63 = zext<?>(v5073)
   t64 = concat(0x0, (((~(v5091) & ~(v5095)) == 1) ? 0x1 : 0x0))
   t65 = concat(0x0, ((v5111 == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v5115)
   t67 = zext<?>(v5123)
   t68 = zext<?>(v5131)
   t69 = (v5132 << 0x30)
   t70 = (v5049 & v5147)
   t71 = (v5149 | v5140)
   t72 = (v4934 - v5156)
   t73 = (v9208 ^ v9204)
   t74 = (v9210 * v9204)
   t75 = (v9221 >> 0x3c)
   t76 = (v9230 >> 0x20)
   t77 = (v9232 >> (zext<64>(extract<7:0>(v9223)) & 0x3f))
   t78 = (v9239 ^ v9217)
   t79 = (v9255 ^ v9253)
   t80 = (v9257 * v9253)
   t81 = (v9268 >> 0x3c)
   t82 = (v9277 >> 0x20)
   t83 = (v9279 >> (zext<64>(extract<7:0>(v9270)) & 0x3f))
   t84 = (v9246 * v9204)
   t85 = (v9286 ^ v9264)
   t86 = (v9297 * v9253)
   t87 = (v9321 ^ v9319)
   t88 = (v9325 * v9319)
   t89 = (v9336 >> 0x3c)
   t90 = (v9345 >> 0x20)
   t91 = (v9347 >> (zext<64>(extract<7:0>(v9338)) & 0x3f))
   t92 = (v9354 ^ v9332)
   t93 = (v9361 * v9319)
   t94 = (v9368 ^ v9293)
   t95 = (v9379 ^ v9372)
   t96 = (v9390 ^ v9388)
   t97 = (v9392 * v9388)
   t98 = (v9403 >> 0x3c)
   t99 = (v9412 >> 0x20)
  t100 = (v9414 >> (zext<64>(extract<7:0>(v9405)) & 0x3f))
  t101 = (v9421 ^ v9399)
  t102 = (v9428 * v9388)
  t103 = (v9435 ^ v9293)
  t104 = (v9446 ^ v9439)
  t105 = (v9596 ^ v9293)
  t106 = (v9616 + v9598)
  t107 = (v9448 | v9381)
  t108 = concat(0x0, ((v9638 == 1) ? 0x1 : 0x0))
  t109 = (v9655 ^ v9653)
  t110 = (v9657 * v9653)
  t111 = (v9668 >> 0x3c)
  t112 = (v9677 >> 0x20)
  t113 = (v9679 >> (zext<64>(extract<7:0>(v9670)) & 0x3f))
  t114 = (v9686 ^ v9664)
  t115 = (v9708 * v9653)
  t116 = (v9715 ^ v9293)
  t117 = (v9726 ^ v9719)
  t118 = concat(0x0, ((v9733 == 1) ? 0x1 : 0x0))
  t119 = zext<?>(v9750)
  t120 = (v9618 * v9751)
  t121 = (v10112 - v9769)
  t122 = (v10122 + v10114)
  t123 = (v10448 + v4972)
  t124 = (v10462 ^ v10460)
  t125 = (v10464 * v10460)
  t126 = (v10475 >> 0x3c)
  t127 = (v10484 >> 0x20)
  t128 = (v10486 >> (zext<64>(extract<7:0>(v10477)) & 0x3f))
  t129 = (v10493 ^ v10471)
  t130 = (v10509 ^ v10507)
  t131 = (v10511 * v10507)
  t132 = (v10522 >> 0x3c)
  t133 = (v10531 >> 0x20)
  t134 = (v10533 >> (zext<64>(extract<7:0>(v10524)) & 0x3f))
  t135 = (v10500 * v10460)
  t136 = (v10540 ^ v10518)
  t137 = (v10551 * v10507)
  t138 = (v10558 ^ v10547)
  t139 = (v10571 ^ v10569)
  t140 = (v10573 * v10569)
  t141 = (v10584 >> 0x3c)
  t142 = (v10593 >> 0x20)
  t143 = (v10595 >> (zext<64>(extract<7:0>(v10586)) & 0x3f))
  t144 = (v10609 ^ v10562)
  t145 = (v10602 ^ v10580)
  t146 = (v10618 * v10569)
  t147 = (v10625 ^ v10547)
  t148 = (v10636 ^ v10629)
  t149 = (v10656 - v10419)
  t150 = (v10638 | v10611)
  t151 = concat(extract<63:8>(v10685), ((v10690 == 1) ? 0x1 : 0x0))
  t152 = (v10696 ^ v10694)
  t153 = (v10698 * v10694)
  t154 = (v10709 >> 0x3c)
  t155 = (v10718 >> 0x20)
  t156 = (v10720 >> (zext<64>(extract<7:0>(v10711)) & 0x3f))
  t157 = (v10727 ^ v10705)
  t158 = (v10734 * v10694)
  t159 = concat(extract<63:8>(v10685), (((v10690 == 1) ? 0x1 : 0x0) & 0x1))
  t160 = (v10741 ^ v10547)
  t161 = concat(0x0, ((v10767 == 1) ? 0x1 : 0x0))
  t162 = zext<?>(v10774)
  t163 = zext<?>(v10777)
  t164 = (v10452 ^ v10796)
  t165 = (v10798 * v10796)
  t166 = (v10809 >> 0x3c)
  t167 = (v10818 >> 0x20)
  t168 = (v10820 >> (zext<64>(extract<7:0>(v10811)) & 0x3f))
  t169 = (v10827 ^ v10805)
  t170 = (v10834 * v10796)
  t171 = (v10841 ^ v10547)
  t172 = (v10863 - v10419)
  t173 = (v10865 - v10683)
  t174 = (v10883 + v10875)
  t175 = (v11082 * v10778)
  t176 = (v10419 + v11088)
  t177 = (v10873 + v11084)
  t178 = (v11090 + v11092)
  t179 = concat(extract<63:8>(v11084), 0x0)
  t180 = (v11301 - v10419)
  t181 = (v11314 - v10873)
  t182 = (v11322 - v11094)
  t183 = (v11338 + v11330)
  t184 = (v11092 + v10419)
  t185 = (v11368 - v11360)
  t186 = (v11582 + v11616)
  t187 = concat(extract<63:8>(v10873), 0x0)
  t188 = (v11721 + v9598)
  t189 = (v11723 * v9751)
  t190 = (v10105 - v11731)
  t191 = (v11756 + v11735)
  t192 = -(v11889)
  t193 = (v11902 - v8336)
  t194 = (v11785 + v11921)
  t195 = (v11921 - v11937)
  t196 = (v12059 - v10419)
  t197 = (v12061 - v10873)
  t198 = (v12069 - v11084)
  t199 = (v12085 - v11616)
  t200 = (v12101 + v12093)
  t201 = -(v12145)
  t202 = (v12164 + v12145)
  t203 = (v12209 - v12202)
  t204 = (v12219 + v12211)
  t205 = (v12254 | v12157)
  t206 = (v12261 * v12221)
  t207 = (v12272 + v12426)
  t208 = (v12464 * v12466)
  t209 = (v12468 + v12472)
  t210 = (v12474 * v12482)
  t211 = zext<?>(v12501)
  t212 = zext<?>(v12504)
  t213 = concat(0x0, (((~(v12541) & ~(v12545)) == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v12551)
  t215 = zext<?>(v12560)
  t216 = (v12561 << 0x18)
  t217 = (v12505 | v12573)
  t218 = zext<?>(v12594)
  t219 = zext<?>(v12603)
  t220 = concat(0x0, (((~(v12620) & ~(v12624)) == 1) ? 0x1 : 0x0))
  t221 = concat(0x0, ((v12640 == 1) ? 0x1 : 0x0))
  t222 = zext<?>(v12644)
  t223 = zext<?>(v12652)
  t224 = zext<?>(v12660)
  t225 = (v12661 << 0x30)
  t226 = (v12580 & v12676)
  t227 = (v12678 | v12669)
  t228 = (v12692 * v12685)
  t229 = (v12472 - v12484)
  t230 = (v12706 - v12466)
  t231 = (v12708 + v12694)
  t232 = (v12484 + v12466)
  t233 = (v12202 - v12736)
  t234 = (v12752 + v12744)
  t235 = (v12762 * v12466)
  t236 = (v12698 - v12768)
  t237 = (v12768 + v12736)
  t238 = (v12764 + v12780)
  t239 = (v12796 * v10778)
  t240 = (v12780 - v12804)
  t241 = (v12788 + v12804)
  t242 = (v12824 + v12816)
  t243 = (v12826 + v12843)
  t244 = (v12895 * v12482)
  t245 = (v12893 - v12903)
  t246 = (v13132 + v13118)
  t247 = (v13188 | v10666)
  t248 = (v13172 * v13190)
  t249 = (v13197 - v13213)
  t250 = (v13205 - v13213)
  t251 = (v13180 + v13213)
  t252 = (v13261 + v13253)
  t253 = (v13263 + v13273)
  t254 = -(v13298)
  t255 = (v13308 + v13298)
  t256 = (v13190 | v12836)
  t257 = (v13378 | v13331)
  t258 = (v13380 | v13365)
  t259 = (v13394 * v13387)
  t260 = (v13400 + v13396)
  t261 = (v13402 * v8401)
  t262 = (v21644 - v21648)
  t263 = (v21670 - v21662)
  t264 = -(v21662)
  t265 = (v21694 - v21680)
  t266 = (v21680 + v21662)
  t267 = -(v21684)
  t268 = (v21740 * v21722)
  t269 = (v21702 - v21748)
  t270 = (v21710 + v21748)
  t271 = (v21760 + v21770)
  t272 = -(v21830)
  t273 = (v21874 + v21866)
  t274 = -(v21886)
  t275 = (v21898 + v21886)
  t276 = (v22124 * v9751)
  t277 = (v22112 + v22126)
  t278 = (v22118 - v22126)
  t279 = (v22282 + v22138)
  t280 = (v22300 + v22138)
  t281 = (v22336 - v22324)
  t282 = (v22344 * v21722)
  t283 = zext<?>(v22358)
  t284 = (v22359 + v22138)
  t285 = (v22371 + v22324)
  t286 = (v22379 - v22324)
  t287 = (v22387 + v22356)
  t288 = (v22395 - v22356)
  t289 = (v22419 + v22403)
  t290 = -(v22431)
  t291 = (v22443 + v22431)
  t292 = (v22464 | v9633)
  t293 = concat(0x0, ((v22471 == 0) ? 0x1 : 0x0))
  t294 = zext<?>(v22651)
  t295 = (v22652 | v13331)
  t296 = (v22695 + v10845)
  t297 = (v22707 - v22705)
  t298 = (v22697 + v22709)
  t299 = (v22725 - v11889)
  t300 = (v22717 * v22735)
  t301 = (v22727 - v22705)
  t302 = (v22741 - v22737)
  t303 = (v22759 + v22757)
  t304 = (v22775 - v22737)
  t305 = (v22795 + v22793)
  t306 = (v22807 + v22805)
  t307 = (v22817 + v22705)
  t308 = (v22825 + v22737)
  t309 = (v22849 + v22841)
  t310 = (v22851 + v22859)
  t311 = (v23047 * v22735)
  t312 = (v23037 - v23055)
  t313 = (v23083 + v23073)
  t314 = (v23105 + v23055)
  t315 = (v23121 + v23093)
  t316 = (v23129 + v22933)
  t317 = (v23137 + v22475)
  t318 = zext<?>(v23191)
  t319 = zext<?>(v23252)
  t320 = zext<?>(v23373)
  t321 = zext<?>(v23404)
  t322 = zext<?>(v23495)
  t323 = zext<?>(v23586)
  t324 = zext<?>(v23617)
  t325 = zext<?>(v23648)
  t326 = zext<?>(v23709)
  t327 = zext<?>(v23740)
  t328 = zext<?>(v23861)
  t329 = zext<?>(v23952)
  t330 = (v24005 + v24003)
  t331 = (v24026 + v24003)
  t332 = (v24007 + 0x17fffb669)
  t333 = (v24055 + v24047)
  t334 = (v24091 ^ v24089)
  t335 = concat(0x0, (((~(v24125) & ~(v24129)) == 1) ? 0x1 : 0x0))
  t336 = (v24093 + v22566)
  t337 = (v24154 - v24144)
  t338 = (v24164 + v24156)
  t339 = (v24166 * v24131)
  t340 = (v24174 + v24144)
  t341 = zext<?>(v24186)
  t342 = concat(extract<63:8>(v24187), (extract<7:0>(v24089) ^ 0x13))
  t343 = concat(extract<63:8>(v24187), ((extract<7:0>(v24089) ^ 0x13) + 0x67))
  t344 = concat(0x0, (((~(v24219) & ~(v24223)) == 1) ? 0x1 : 0x0))
  t345 = (v24229 ^ v24227)
  t346 = (v24231 * v24227)
  t347 = (v24242 >> 0x3c)
  t348 = (v24251 >> 0x20)
  t349 = (v24253 >> (zext<64>(extract<7:0>(v24244)) & 0x3f))
  t350 = (v24269 ^ v24267)
  t351 = (v24271 * v24267)
  t352 = (v24282 >> 0x3c)
  t353 = (v24291 >> 0x20)
  t354 = (v24293 >> (zext<64>(extract<7:0>(v24284)) & 0x3f))
  t355 = (v24260 ^ v24238)
  t356 = (v24307 * v24227)
  t357 = (v24300 ^ v24278)
  t358 = (v24318 * v24267)
  t359 = (v24314 ^ v24325)
  t360 = (v24336 ^ v24329)
  t361 = extract<63:56>(v2059)
  t362 = extract<55:48>(v2059)
  t363 = extract<47:40>(v2059)
  t364 = extract<39:32>(v2059)
  t365 = extract<31:24>(v2059)
  t366 = extract<23:16>(v2059)
  t367 = extract<15:8>(v2059)
  t368 = extract<63:56>(v2050)
  t369 = extract<55:48>(v2050)
  t370 = extract<47:40>(v2050)
  t371 = extract<39:32>(v2050)
  t372 = extract<31:24>(v2050)
  t373 = extract<23:16>(v2050)
  t374 = extract<15:8>(v2050)
  t375 = extract<63:56>(v2056)
  t376 = extract<55:48>(v2056)
  t377 = extract<47:40>(v2056)
  t378 = extract<39:32>(v2056)
  t379 = extract<31:24>(v2056)
  t380 = extract<23:16>(v2056)
  t381 = extract<15:8>(v2056)
  t382 = extract<63:56>(v2048)
  t383 = extract<55:48>(v2048)
  t384 = extract<47:40>(v2048)
  t385 = extract<39:32>(v2048)
  t386 = extract<31:24>(v2048)
  t387 = extract<23:16>(v2048)
  t388 = extract<15:8>(v2048)
  t389 = extract<63:56>(v2049)
  t390 = extract<55:48>(v2049)
  t391 = extract<47:40>(v2049)
  t392 = extract<39:32>(v2049)
  t393 = extract<31:24>(v2049)
  t394 = extract<23:16>(v2049)
  t395 = extract<15:8>(v2049)
  t396 = extract<63:56>(v2055)
  t397 = extract<55:48>(v2055)
  t398 = extract<47:40>(v2055)
  t399 = extract<39:32>(v2055)
  t400 = extract<31:24>(v2055)
  t401 = extract<23:16>(v2055)
  t402 = extract<15:8>(v2055)
  t403 = extract<63:56>(v2054)
  t404 = extract<55:48>(v2054)
  t405 = extract<47:40>(v2054)
  t406 = extract<39:32>(v2054)
  t407 = extract<31:24>(v2054)
  t408 = extract<23:16>(v2054)
  t409 = extract<15:8>(v2054)
  t410 = extract<63:56>(v2051)
  t411 = extract<55:48>(v2051)
  t412 = extract<47:40>(v2051)
  t413 = extract<39:32>(v2051)
  t414 = extract<31:24>(v2051)
  t415 = extract<23:16>(v2051)
  t416 = extract<15:8>(v2051)
  t417 = extract<63:56>(v2247)
  t418 = extract<55:48>(v2247)
  t419 = extract<47:40>(v2247)
  t420 = extract<39:32>(v2247)
  t421 = extract<31:24>(v2247)
  t422 = extract<23:16>(v2247)
  t423 = extract<15:8>(v2247)
  t424 = extract<63:56>(v2058)
  t425 = extract<55:48>(v2058)
  t426 = extract<47:40>(v2058)
  t427 = extract<39:32>(v2058)
  t428 = extract<31:24>(v2058)
  t429 = extract<23:16>(v2058)
  t430 = extract<15:8>(v2058)
  t431 = extract<63:56>(v2053)
  t432 = extract<55:48>(v2053)
  t433 = extract<47:40>(v2053)
  t434 = extract<39:32>(v2053)
  t435 = extract<31:24>(v2053)
  t436 = extract<23:16>(v2053)
  t437 = extract<15:8>(v2053)
  t438 = extract<63:56>(v2057)
  t439 = extract<55:48>(v2057)
  t440 = extract<47:40>(v2057)
  t441 = extract<39:32>(v2057)
  t442 = extract<31:24>(v2057)
  t443 = extract<23:16>(v2057)
  t444 = extract<15:8>(v2057)
  t445 = extract<63:56>(v3831)
  t446 = extract<55:48>(v3831)
  t447 = extract<47:40>(v3831)
  t448 = extract<39:32>(v3831)
  t449 = extract<31:24>(v3831)
  t450 = extract<23:16>(v3831)
  t451 = extract<15:8>(v3831)
  t452 = extract<63:56>(v4043)
  t453 = extract<55:48>(v4043)
  t454 = extract<47:40>(v4043)
  t455 = extract<39:32>(v4043)
  t456 = extract<31:24>(v4043)
  t457 = extract<23:16>(v4043)
  t458 = extract<15:8>(v4043)
  t459 = extract<63:56>(v4369)
  t460 = extract<55:48>(v4369)
  t461 = extract<47:40>(v4369)
  t462 = extract<39:32>(v4369)
  t463 = extract<31:24>(v4369)
  t464 = extract<23:16>(v4369)
  t465 = extract<15:8>(v4369)
  t466 = extract<63:56>(v4409)
  t467 = extract<55:48>(v4409)
  t468 = extract<47:40>(v4409)
  t469 = extract<39:32>(v4409)
  t470 = extract<31:24>(v4409)
  t471 = extract<23:16>(v4409)
  t472 = extract<15:8>(v4409)
  t473 = extract<31:0>(v4430)
  t474 = (v4434 & 0xffffff)
  t475 = (extract<31:0>(v4407) + extract<31:0>(v4430))
  t476 = extract<31:0>(v4445)
  t477 = (v4456 & 0xffffff)
  t478 = (v4447 & 0xffffff)
  t479 = extract<31:0>((v4430 + v4445))
  t480 = (v4475 + 0xffffffdc)
  t481 = (v4478 & 0xffffff)
  t482 = extract<63:56>(v4487)
  t483 = extract<55:48>(v4487)
  t484 = extract<47:40>(v4487)
  t485 = extract<39:32>(v4487)
  t486 = extract<31:24>(v4487)
  t487 = extract<23:16>(v4487)
  t488 = extract<15:8>(v4487)
  t489 = extract<31:0>(v4514)
  t490 = (v4521 & 0xffffff)
  t491 = extract<31:0>(v4536)
  t492 = extract<63:56>(v4536)
  t493 = extract<55:48>(v4536)
  t494 = extract<47:40>(v4536)
  t495 = extract<39:32>(v4536)
  t496 = extract<31:24>(v4536)
  t497 = extract<23:16>(v4536)
  t498 = extract<15:8>(v4536)
  t499 = (v4543 & 0xffffff)
  t500 = extract<31:24>(v4557)
  t501 = extract<23:16>(v4557)
  t502 = extract<15:8>(v4557)
  t503 = (v4459 - v4467)
  t504 = (extract<31:0>(v4536) + extract<31:0>(v4589))
  t505 = (extract<31:0>(v4514) + v4591)
  t506 = (v4600 & 0xffffff)
  t507 = (v4491 - 0xffffdc)
  t508 = extract<31:0>((v4634 + v4601))
  t509 = (v4636 - 0x1)
  t510 = extract<63:56>(v4534)
  t511 = extract<55:48>(v4534)
  t512 = extract<47:40>(v4534)
  t513 = extract<39:32>(v4534)
  t514 = extract<31:24>(v4534)
  t515 = extract<23:16>(v4534)
  t516 = extract<15:8>(v4534)
  t517 = (v4524 - v4611)
  t518 = (v4591 & 0xffffff)
  t519 = (extract<31:0>(v4725) & extract<31:0>(v4589))
  t520 = (v4727 | extract<31:0>(v4709))
  t521 = ~(v4639)
  t522 = (v4743 & 0xffffff)
  t523 = (v4760 & 0xffffff)
  t524 = (extract<31:0>(v4779) & extract<31:0>(v4634))
  t525 = (v4781 | extract<31:0>(v4763))
  t526 = (extract<31:0>(v4665) + extract<31:0>(v4687))
  t527 = extract<63:56>(v4687)
  t528 = extract<55:48>(v4687)
  t529 = extract<47:40>(v4687)
  t530 = extract<39:32>(v4687)
  t531 = extract<31:24>(v4687)
  t532 = extract<23:16>(v4687)
  t533 = extract<15:8>(v4687)
  t534 = (v4797 + v4735)
  t535 = extract<31:0>((v4790 + v4818))
  t536 = (v4826 - 0x1)
  t537 = extract<63:56>(v4853)
  t538 = extract<55:48>(v4853)
  t539 = extract<47:40>(v4853)
  t540 = extract<39:32>(v4853)
  t541 = extract<31:24>(v4853)
  t542 = extract<23:16>(v4853)
  t543 = extract<15:8>(v4853)
  t544 = extract<63:56>(v4944)
  t545 = extract<55:48>(v4944)
  t546 = extract<47:40>(v4944)
  t547 = extract<39:32>(v4944)
  t548 = extract<31:24>(v4944)
  t549 = extract<23:16>(v4944)
  t550 = extract<15:8>(v4944)
  t551 = extract<31:0>((v4972 + v4674))
  t552 = (v4974 & 0xffffff)
  t553 = extract<63:56>(v4972)
  t554 = extract<55:48>(v4972)
  t555 = extract<47:40>(v4972)
  t556 = extract<39:32>(v4972)
  t557 = extract<31:24>(v4972)
  t558 = extract<23:16>(v4972)
  t559 = extract<15:8>(v4972)
  t560 = (v4437 - v4979)
  t561 = (extract<31:0>(v5002) + extract<31:0>(v5024))
  t562 = extract<31:0>((v5027 + v5035))
  t563 = (v5037 & 0xffffff)
  t564 = (extract<31:0>(v5066) + extract<31:0>(v4687))
  t565 = (v4557 - v5056)
  t566 = (v5026 & 0xffffff)
  t567 = (extract<31:0>(v5113) & extract<31:0>(v5024))
  t568 = (v5115 | extract<31:0>(v5097))
  t569 = (v5123 + v5073)
  t570 = extract<63:56>(v5156)
  t571 = extract<55:48>(v5156)
  t572 = extract<47:40>(v5156)
  t573 = extract<39:32>(v5156)
  t574 = extract<31:24>(v5156)
  t575 = extract<23:16>(v5156)
  t576 = extract<15:8>(v5156)
  t577 = extract<63:56>(v5182)
  t578 = extract<55:48>(v5182)
  t579 = extract<47:40>(v5182)
  t580 = extract<39:32>(v5182)
  t581 = extract<31:24>(v5182)
  t582 = extract<23:16>(v5182)
  t583 = extract<15:8>(v5182)
  t584 = extract<63:56>(v8362)
  t585 = extract<55:48>(v8362)
  t586 = extract<47:40>(v8362)
  t587 = extract<39:32>(v8362)
  t588 = extract<31:24>(v8362)
  t589 = extract<23:16>(v8362)
  t590 = extract<15:8>(v8362)
  t591 = extract<63:56>(v8375)
  t592 = extract<55:48>(v8375)
  t593 = extract<47:40>(v8375)
  t594 = extract<39:32>(v8375)
  t595 = extract<31:24>(v8375)
  t596 = extract<23:16>(v8375)
  t597 = extract<15:8>(v8375)
  t598 = extract<63:56>(v8401)
  t599 = extract<55:48>(v8401)
  t600 = extract<47:40>(v8401)
  t601 = extract<39:32>(v8401)
  t602 = extract<31:24>(v8401)
  t603 = extract<23:16>(v8401)
  t604 = extract<15:8>(v8401)
  t605 = extract<63:56>(v8414)
  t606 = extract<55:48>(v8414)
  t607 = extract<47:40>(v8414)
  t608 = extract<39:32>(v8414)
  t609 = extract<31:24>(v8414)
  t610 = extract<23:16>(v8414)
  t611 = extract<15:8>(v8414)
  t612 = extract<63:56>(v8440)
  t613 = extract<55:48>(v8440)
  t614 = extract<47:40>(v8440)
  t615 = extract<39:32>(v8440)
  t616 = extract<31:24>(v8440)
  t617 = extract<23:16>(v8440)
  t618 = extract<15:8>(v8440)
  t619 = extract<63:56>(v8453)
  t620 = extract<55:48>(v8453)
  t621 = extract<47:40>(v8453)
  t622 = extract<39:32>(v8453)
  t623 = extract<31:24>(v8453)
  t624 = extract<23:16>(v8453)
  t625 = extract<15:8>(v8453)
  t626 = extract<63:56>(v8466)
  t627 = extract<55:48>(v8466)
  t628 = extract<47:40>(v8466)
  t629 = extract<39:32>(v8466)
  t630 = extract<31:24>(v8466)
  t631 = extract<23:16>(v8466)
  t632 = extract<15:8>(v8466)
  t633 = extract<63:56>(v9304)
  t634 = extract<55:48>(v9304)
  t635 = extract<47:40>(v9304)
  t636 = extract<39:32>(v9304)
  t637 = extract<31:24>(v9304)
  t638 = extract<23:16>(v9304)
  t639 = extract<15:8>(v9304)
  t640 = extract<63:56>(v9598)
  t641 = extract<55:48>(v9598)
  t642 = extract<47:40>(v9598)
  t643 = extract<39:32>(v9598)
  t644 = extract<31:24>(v9598)
  t645 = extract<23:16>(v9598)
  t646 = extract<15:8>(v9598)
  t647 = extract<63:56>(v9633)
  t648 = extract<55:48>(v9633)
  t649 = extract<47:40>(v9633)
  t650 = extract<39:32>(v9633)
  t651 = extract<31:24>(v9633)
  t652 = extract<23:16>(v9633)
  t653 = extract<15:8>(v9633)
  t654 = extract<63:56>(v9728)
  t655 = extract<55:48>(v9728)
  t656 = extract<47:40>(v9728)
  t657 = extract<39:32>(v9728)
  t658 = extract<31:24>(v9728)
  t659 = extract<23:16>(v9728)
  t660 = extract<15:8>(v9728)
  t661 = (extract<31:0>(v9748) & extract<31:0>(v9651))
  t662 = extract<63:56>(v9751)
  t663 = extract<55:48>(v9751)
  t664 = extract<47:40>(v9751)
  t665 = extract<39:32>(v9751)
  t666 = extract<31:24>(v9750)
  t667 = extract<23:16>(v9750)
  t668 = extract<15:8>(v9750)
  t669 = (v10752 - v10759)
  t670 = (((v10690 == 1) ? 0x1 : 0x0) & 0x1)
  t671 = zext<?>(v10773)
  t672 = (extract<31:0>(v10771) & v10774)
  t673 = extract<63:56>(v10778)
  t674 = extract<55:48>(v10778)
  t675 = extract<47:40>(v10778)
  t676 = extract<39:32>(v10778)
  t677 = extract<31:24>(v10777)
  t678 = extract<23:16>(v10777)
  t679 = extract<15:8>(v10777)
  t680 = extract<63:56>(v10845)
  t681 = extract<55:48>(v10845)
  t682 = extract<47:40>(v10845)
  t683 = extract<39:32>(v10845)
  t684 = extract<31:24>(v10845)
  t685 = extract<23:16>(v10845)
  t686 = extract<15:8>(v10845)
  t687 = extract<63:56>(v11084)
  t688 = extract<55:48>(v11084)
  t689 = extract<47:40>(v11084)
  t690 = extract<39:32>(v11084)
  t691 = extract<31:24>(v11084)
  t692 = extract<23:16>(v11084)
  t693 = extract<15:8>(v11084)
  t694 = extract<63:56>(v10873)
  t695 = extract<55:48>(v10873)
  t696 = extract<47:40>(v10873)
  t697 = extract<39:32>(v10873)
  t698 = extract<31:24>(v10873)
  t699 = extract<23:16>(v10873)
  t700 = extract<15:8>(v10873)
  t701 = extract<63:56>(v10419)
  t702 = extract<55:48>(v10419)
  t703 = extract<47:40>(v10419)
  t704 = extract<39:32>(v10419)
  t705 = extract<31:24>(v10419)
  t706 = extract<23:16>(v10419)
  t707 = extract<15:8>(v10419)
  t708 = extract<63:56>(v11731)
  t709 = extract<55:48>(v11731)
  t710 = extract<47:40>(v11731)
  t711 = extract<39:32>(v11731)
  t712 = extract<31:24>(v11731)
  t713 = extract<23:16>(v11731)
  t714 = extract<15:8>(v11731)
  t715 = extract<63:56>(v11889)
  t716 = extract<55:48>(v11889)
  t717 = extract<47:40>(v11889)
  t718 = extract<39:32>(v11889)
  t719 = extract<31:24>(v11889)
  t720 = extract<23:16>(v11889)
  t721 = extract<15:8>(v11889)
  t722 = extract<63:56>(v11902)
  t723 = extract<55:48>(v11902)
  t724 = extract<47:40>(v11902)
  t725 = extract<39:32>(v11902)
  t726 = extract<31:24>(v11902)
  t727 = extract<23:16>(v11902)
  t728 = extract<15:8>(v11902)
  t729 = extract<63:56>(v11937)
  t730 = extract<55:48>(v11937)
  t731 = extract<47:40>(v11937)
  t732 = extract<39:32>(v11937)
  t733 = extract<31:24>(v11937)
  t734 = extract<23:16>(v11937)
  t735 = extract<15:8>(v11937)
  t736 = extract<63:56>(v11962)
  t737 = extract<55:48>(v11962)
  t738 = extract<47:40>(v11962)
  t739 = extract<39:32>(v11962)
  t740 = extract<31:24>(v11962)
  t741 = extract<23:16>(v11962)
  t742 = extract<15:8>(v11962)
  t743 = extract<63:56>(v12126)
  t744 = extract<55:48>(v12126)
  t745 = extract<47:40>(v12126)
  t746 = extract<39:32>(v12126)
  t747 = extract<31:24>(v12126)
  t748 = extract<23:16>(v12126)
  t749 = extract<15:8>(v12126)
  t750 = extract<63:56>(v12179)
  t751 = extract<55:48>(v12179)
  t752 = extract<47:40>(v12179)
  t753 = extract<39:32>(v12179)
  t754 = extract<31:24>(v12179)
  t755 = extract<23:16>(v12179)
  t756 = extract<15:8>(v12179)
  t757 = extract<63:56>(v12445)
  t758 = extract<55:48>(v12445)
  t759 = extract<47:40>(v12445)
  t760 = extract<39:32>(v12445)
  t761 = extract<31:24>(v12445)
  t762 = extract<23:16>(v12445)
  t763 = extract<15:8>(v12445)
  t764 = extract<31:0>((v12416 + v12499))
  t765 = (v12501 & 0xffffff)
  t766 = (0xdfd1a4 - v12504)
  t767 = (extract<31:0>(v12549) + extract<31:0>(v12547))
  t768 = (0xf303fb49 + v12551)
  t769 = (0xc6f3 + extract<31:0>(v4687))
  t770 = (v12560 & 0xffffff)
  t771 = (0x3fb49 - v12603)
  t772 = (v12551 & 0xffffff)
  t773 = (extract<31:0>(v12642) & extract<31:0>(v12547))
  t774 = (v12644 | extract<31:0>(v12626))
  t775 = (v12652 + v12594)
  t776 = extract<63:56>(v12847)
  t777 = extract<55:48>(v12847)
  t778 = extract<47:40>(v12847)
  t779 = extract<39:32>(v12847)
  t780 = extract<31:24>(v12847)
  t781 = extract<23:16>(v12847)
  t782 = extract<15:8>(v12847)
  t783 = extract<63:56>(v13277)
  t784 = extract<55:48>(v13277)
  t785 = extract<47:40>(v13277)
  t786 = extract<39:32>(v13277)
  t787 = extract<31:24>(v13277)
  t788 = extract<23:16>(v13277)
  t789 = extract<15:8>(v13277)
  t790 = extract<63:56>(v13312)
  t791 = extract<55:48>(v13312)
  t792 = extract<47:40>(v13312)
  t793 = extract<39:32>(v13312)
  t794 = extract<31:24>(v13312)
  t795 = extract<23:16>(v13312)
  t796 = extract<15:8>(v13312)
  t797 = extract<63:56>(v13331)
  t798 = extract<55:48>(v13331)
  t799 = extract<47:40>(v13331)
  t800 = extract<39:32>(v13331)
  t801 = extract<31:24>(v13331)
  t802 = extract<23:16>(v13331)
  t803 = extract<15:8>(v13331)
  t804 = extract<63:56>(v13410)
  t805 = extract<55:48>(v13410)
  t806 = extract<47:40>(v13410)
  t807 = extract<39:32>(v13410)
  t808 = extract<31:24>(v13410)
  t809 = extract<23:16>(v13410)
  t810 = extract<15:8>(v13410)
  t811 = extract<63:56>(v21722)
  t812 = extract<55:48>(v21722)
  t813 = extract<47:40>(v21722)
  t814 = extract<39:32>(v21722)
  t815 = extract<63:56>(v21774)
  t816 = extract<55:48>(v21774)
  t817 = extract<47:40>(v21774)
  t818 = extract<39:32>(v21774)
  t819 = extract<31:24>(v21774)
  t820 = extract<23:16>(v21774)
  t821 = extract<15:8>(v21774)
  t822 = extract<63:56>(v21902)
  t823 = extract<55:48>(v21902)
  t824 = extract<47:40>(v21902)
  t825 = extract<39:32>(v21902)
  t826 = extract<31:24>(v21902)
  t827 = extract<23:16>(v21902)
  t828 = extract<15:8>(v21902)
  t829 = (extract<31:0>(v21830) * 0x7660db6b)
  t830 = extract<63:56>(v22475)
  t831 = extract<55:48>(v22475)
  t832 = extract<47:40>(v22475)
  t833 = extract<39:32>(v22475)
  t834 = extract<31:24>(v22475)
  t835 = extract<23:16>(v22475)
  t836 = extract<15:8>(v22475)
  t837 = extract<63:56>(v22488)
  t838 = extract<55:48>(v22488)
  t839 = extract<47:40>(v22488)
  t840 = extract<39:32>(v22488)
  t841 = extract<31:24>(v22488)
  t842 = extract<23:16>(v22488)
  t843 = extract<15:8>(v22488)
  t844 = extract<63:56>(v22501)
  t845 = extract<55:48>(v22501)
  t846 = extract<47:40>(v22501)
  t847 = extract<39:32>(v22501)
  t848 = extract<31:24>(v22501)
  t849 = extract<23:16>(v22501)
  t850 = extract<15:8>(v22501)
  t851 = extract<63:56>(v22514)
  t852 = extract<55:48>(v22514)
  t853 = extract<47:40>(v22514)
  t854 = extract<39:32>(v22514)
  t855 = extract<31:24>(v22514)
  t856 = extract<23:16>(v22514)
  t857 = extract<15:8>(v22514)
  t858 = extract<63:56>(v22527)
  t859 = extract<55:48>(v22527)
  t860 = extract<47:40>(v22527)
  t861 = extract<39:32>(v22527)
  t862 = extract<31:24>(v22527)
  t863 = extract<23:16>(v22527)
  t864 = extract<15:8>(v22527)
  t865 = extract<63:56>(v22540)
  t866 = extract<55:48>(v22540)
  t867 = extract<47:40>(v22540)
  t868 = extract<39:32>(v22540)
  t869 = extract<31:24>(v22540)
  t870 = extract<23:16>(v22540)
  t871 = extract<15:8>(v22540)
  t872 = extract<63:56>(v22553)
  t873 = extract<55:48>(v22553)
  t874 = extract<47:40>(v22553)
  t875 = extract<39:32>(v22553)
  t876 = extract<31:24>(v22553)
  t877 = extract<23:16>(v22553)
  t878 = extract<15:8>(v22553)
  t879 = extract<63:56>(v22566)
  t880 = extract<55:48>(v22566)
  t881 = extract<47:40>(v22566)
  t882 = extract<39:32>(v22566)
  t883 = extract<31:24>(v22566)
  t884 = extract<23:16>(v22566)
  t885 = extract<15:8>(v22566)
  t886 = extract<63:56>(v21878)
  t887 = extract<55:48>(v21878)
  t888 = extract<47:40>(v21878)
  t889 = extract<39:32>(v21878)
  t890 = extract<31:24>(v21878)
  t891 = extract<23:16>(v21878)
  t892 = extract<15:8>(v21878)
  t893 = extract<63:56>(v22603)
  t894 = extract<55:48>(v22603)
  t895 = extract<47:40>(v22603)
  t896 = extract<39:32>(v22603)
  t897 = extract<31:24>(v22603)
  t898 = extract<23:16>(v22603)
  t899 = extract<15:8>(v22603)
  t900 = extract<63:56>(v22423)
  t901 = extract<55:48>(v22423)
  t902 = extract<47:40>(v22423)
  t903 = extract<39:32>(v22423)
  t904 = extract<31:24>(v22423)
  t905 = extract<23:16>(v22423)
  t906 = extract<15:8>(v22423)
  t907 = extract<63:56>(v22455)
  t908 = extract<55:48>(v22455)
  t909 = extract<47:40>(v22455)
  t910 = extract<39:32>(v22455)
  t911 = extract<31:24>(v22455)
  t912 = extract<23:16>(v22455)
  t913 = extract<15:8>(v22455)
  t914 = (extract<31:0>(v22638) & 0x1)
  t915 = extract<63:56>(v22863)
  t916 = extract<55:48>(v22863)
  t917 = extract<47:40>(v22863)
  t918 = extract<39:32>(v22863)
  t919 = extract<31:24>(v22863)
  t920 = extract<23:16>(v22863)
  t921 = extract<15:8>(v22863)
  t922 = concat(v22872, v22873, v22874, v22875, v22876, v22877, v22878, v22879, v22685, v22686, v22687, v22688, v22689, v22690, v22691, v22692)
  t923 = concat(v22628, v22629, v22630, v22631, v22632, v22633, v22634, v22635, v22617, v22618, v22619, v22620, v22621, v22622, v22623, v22624)
  t924 = concat(v22606, v22607, v22608, v22609, v22610, v22611, v22612, v22613, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t925 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v22593, v22594, v22595, v22596, v22597, v22598, v22599, v22600)
  t926 = concat(v22582, v22583, v22584, v22585, v22586, v22587, v22588, v22589, v22569, v22570, v22571, v22572, v22573, v22574, v22575, v22576)
  t927 = concat(v22556, v22557, v22558, v22559, v22560, v22561, v22562, v22563, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t928 = concat(v22543, v22544, v22545, v22546, v22547, v22548, v22549, v22550, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t929 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t930 = concat(v22530, v22531, v22532, v22533, v22534, v22535, v22536, v22537, v22517, v22518, v22519, v22520, v22521, v22522, v22523, v22524)
  t931 = concat(v22504, v22505, v22506, v22507, v22508, v22509, v22510, v22511, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t932 = concat(v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t933 = concat(v22491, v22492, v22493, v22494, v22495, v22496, v22497, v22498, v22478, v22479, v22480, v22481, v22482, v22483, v22484, v22485)
  t934 = extract<63:56>(v24007)
  t935 = extract<55:48>(v24007)
  t936 = extract<47:40>(v24007)
  t937 = extract<39:32>(v24007)
  t938 = extract<31:24>(v24007)
  t939 = extract<23:16>(v24007)
  t940 = extract<15:8>(v24007)
  t941 = extract<63:56>(v24028)
  t942 = extract<55:48>(v24028)
  t943 = extract<47:40>(v24028)
  t944 = extract<39:32>(v24028)
  t945 = extract<31:24>(v24028)
  t946 = extract<23:16>(v24028)
  t947 = extract<15:8>(v24028)
  t948 = extract<63:56>(v23161)
  t949 = extract<55:48>(v23161)
  t950 = extract<47:40>(v23161)
  t951 = extract<39:32>(v23161)
  t952 = extract<31:24>(v23161)
  t953 = extract<23:16>(v23161)
  t954 = extract<15:8>(v23161)
  t955 = (v24089 - v24100)
  t956 = ((v24104 == 1) ? 0x1 : 0x0)
  t957 = (v24089 - v24114)
  t958 = extract<31:0>(v24089)
  t959 = ((extract<7:0>(v24089) ^ 0x13) + 0x67)
  t960 = (v24089 - v24208)
  t961 = extract<63:56>(v24338)
  t962 = extract<55:48>(v24338)
  t963 = extract<47:40>(v24338)
  t964 = extract<39:32>(v24338)
  t965 = extract<31:24>(v24338)
  t966 = extract<23:16>(v24338)
  t967 = extract<15:8>(v24338)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181376d55: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ac97b2: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180ac97cc: mov r8, rcx
    r8 = v2829;

    // 0x180ac97cf: mov r11, rcx
    r11 = v2829;

    // 0x180ac97d2: xor r8, rax
    r8 = v2833;

    // 0x180ac97d9: mov rcx, r8
    rcx = v2846;

    // 0x180ac97e0: mov rdi, r8
    rdi = v2846;

    // 0x180ac97f4: mov r10, r11
    r10 = v2837;

    // 0x180ac97f7: xor r10, r9
    r10 = v2875;

    // 0x180ac97fe: mov rcx, r10
    rcx = v2886;

    // 0x180ac9805: mov rdx, r10
    rdx = v2886;

    // 0x180ac9837: mov r8, r11
    r8 = v2837;

    // 0x180ac983a: xor r8, rdi
    r8 = v2954;

    // 0x180ac9841: mov rcx, r8
    rcx = v2965;

    // 0x180ac9848: mov r9, r8
    r9 = v2965;

    // 0x180ac9873: mov r9, r11
    r9 = v2837;

    // 0x180ac987b: xor r9, r8
    r9 = v3021;

    // 0x180ac9882: mov rcx, r9
    rcx = v3043;

    // 0x180ac9889: mov r10, r9
    r10 = v3043;

    // 0x180ac98bc: mov r9, r11
    r9 = v2837;

    // 0x180ac98bf: xor r9, r8
    r9 = v3115;

    // 0x180ac98c6: mov rcx, r9
    rcx = v3126;

    // 0x180ac98cd: mov r10, r9
    r10 = v3126;

    // 0x180ac98d7: mov rdi, qword ptr [r12 + 0x1b0]
    rdi = v2770;

    // 0x180ac993f: sub r11, r9
    r11 = v3258;

    // 0x180ac994c: mov r10, rsi
    r10 = v2831;

    // 0x180ac994f: xor r10, r8
    r10 = v3268;

    // 0x180ac9956: mov rcx, r10
    rcx = v3279;

    // 0x180ac995d: mov rbp, r10
    rbp = v3279;

    // 0x180ac9964: shr rbp, cl
    rbp = v3294;

    // 0x180ac997f: mov r10, rsi
    r10 = v2831;

    // 0x180ac9982: xor r10, r8
    r10 = v3327;

    // 0x180ac9989: mov rcx, r10
    rcx = v3338;

    // 0x180ac9990: mov r13, r10
    r13 = v3338;

    // 0x180ac99bb: mov r14, rsi
    r14 = v2831;

    // 0x180ac99be: xor r14, r10
    r14 = v3394;

    // 0x180ac99c5: mov rcx, r14
    rcx = v3405;

    // 0x180ac99cc: mov r13, r14
    r13 = v3405;

    // 0x180ac9a02: mov rax, rsi
    rax = v2831;

    // 0x180ac9a05: xor rax, r14
    rax = v3474;

    // 0x180ac9a0c: mov rcx, rax
    rcx = v3485;

    // 0x180ac9a13: mov r13, rax
    r13 = v3485;

    // 0x180ac9a1d: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x180ac9a58: xor rsi, rax
    rsi = v3580;

    // 0x180ac9a5f: mov rcx, rsi
    rcx = v3589;

    // 0x180ac9a66: mov r13, rsi
    r13 = v3589;

    // 0x180ac9a6d: mov r15, qword ptr [r12 + 0x80]
    r15 = v2049;

    // 0x180ac9a7b: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2742;

    // 0x180ac9a87: add rdx, r9
    rdx = v3514;

    // 0x180ac9a9e: sub r13, r9
    r13 = v3652;

    // 0x180ac9aa1: sub r13, r11
    r13 = v3669;

    // 0x180ac9ab1: add r11, rdx
    r11 = v3633;

    // 0x180ac9ac1: mov r13, qword ptr [r12 + 0x1a8]
    r13 = v2755;

    // 0x180ac9acd: add r9, rax
    r9 = v3705;

    // 0x180ac9ad0: mov rax, r15
    rax = v3611;

    // 0x180ac9ad3: sub rax, r14
    rax = t1;

    // 0x180ac9aeb: imul rax, r13
    rax = v3729;

    // 0x180ac9aef: add rax, r14
    rax = t2;

    // 0x180ac9afc: imul rsi, rax
    rsi = t3;

    // 0x180ac9b00: add rsi, r15
    rsi = t4;

    // 0x180ac9b0d: imul rcx, rax
    rcx = t5;

    // 0x180ac9b2c: or r15, r8
    r15 = v3813;

    // 0x180ac9b2f: imul rsi, r15
    rsi = v3779;

    // 0x180ac9b33: add rcx, rsi
    rcx = t6;

    // 0x180ac9b36: mov r10, qword ptr [r12 + 0x50]
    r10 = v2234;

    // 0x180ac9b43: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2729;

    // 0x180ac9b6e: mov rsi, rdx
    rsi = v3841;

    // 0x180ac9b75: add rcx, rsi
    rcx = v3869;

    // 0x180ac9b8d: mov rdi, qword ptr [rsp + 0x10]
    rdi = v3245;

    // 0x180ac9b96: add rsi, rcx
    rsi = v3912;

    // 0x180ac9b99: sub rax, rcx
    rax = v3906;

    // 0x180ac9ba0: add rax, rsi
    rax = v3916;

    // 0x180ac9be9: imul rcx, r15
    rcx = v3971;

    // 0x180ac9bf8: mov rax, r8
    rax = v3573;

    // 0x180ac9bfb: or rax, rdi
    rax = v3910;

    // 0x180ac9c16: add rax, rcx
    rax = v4033;

    // 0x180ac9c19: imul rax, qword ptr [r12 + 0x120]
    rax = t7;

    // 0x180ac9c2a: mov rdx, qword ptr [rsp + 0x18]
    rdx = v2837;

    // 0x180ac9c2f: mov rax, rdx
    rax = v4058;

    // 0x180ac9c35: imul rax, r13
    rax = v4062;

    // 0x180ac9c4a: add rcx, rdx
    rcx = v4058;

    // 0x180ac9c5f: add rdx, rcx
    rdx = v4096;

    // 0x180ac9c74: mov rdx, qword ptr [rsp]
    rdx = v3633;

    // 0x180ac9c82: sub rbx, rax
    rbx = v4141;

    // 0x180ac9c92: add rax, rdx
    rax = v4127;

    // 0x180ac9ca6: add rdx, rcx
    rdx = v4177;

    // 0x180ac9ccc: add rcx, rax
    rcx = v4222;

    // 0x180ac9ce5: add rax, r11
    rax = v4247;

    // 0x180ac9d03: add rax, rbp
    rax = v4270;

    // 0x180ac9d34: add rcx, rdi
    rcx = v4313;

    // 0x180ac9d3b: add rax, r10
    rax = v3839;

    // 0x180ac9d3e: add rax, rcx
    rax = v4327;

    // 0x180ac9d55: pop rbp
    rbp = v2057;

    // 0x18042c34b: mov rbp, rsp
    rbp = v4374;

    // 0x18042c35c: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x18042c361: mov rax, qword ptr [r12 + 0x80]
    rax = v3831;

    // 0x18042c369: mov r15, r12
    r15 = v2673;

    // 0x18042c386: imul rdx, rax
    rdx = t8;

    // 0x18042c38a: mov r12d, edx
    r12 = t9;

    // 0x18042c38d: and r12d, edi
    r12 = t10;

    // 0x18042c390: mov rax, rsi
    rax = v4407;

    // 0x18042c393: add esi, edx
    rsi = t11;

    // 0x18042c395: mov r8d, eax
    r8 = t12;

    // 0x18042c398: and r8d, edi
    r8 = t13;

    // 0x18042c39b: and esi, edi
    rsi = t14;

    // 0x18042c39d: lea ecx, [rdx + rax]
    rcx = t15;

    // 0x18042c3a0: add ecx, -0x24
    rcx = t16;

    // 0x18042c3a3: mov r9, rax
    r9 = v4445;

    // 0x18042c3a6: mov rax, rdx
    rax = v4430;

    // 0x18042c3a9: and ecx, edi
    rcx = t17;

    // 0x18042c3ab: mov rdx, r9
    rdx = v4487;

    // 0x18042c3ae: mov r13, r9
    r13 = v4487;

    // 0x18042c3b8: shr rdx, 0x18
    rdx = t18;

    // 0x18042c3bc: mov ebx, edx
    rbx = t19;

    // 0x18042c3be: and ebx, edi
    rbx = t20;

    // 0x18042c3c0: mov r9, rax
    r9 = v4489;

    // 0x18042c3c3: mov r14, rax
    r14 = v4489;

    // 0x18042c3c6: shr r9, 0x18
    r9 = t21;

    // 0x18042c3ca: mov eax, r9d
    rax = t22;

    // 0x18042c3d4: and eax, edi
    rax = t23;

    // 0x18042c3e3: seta dil
    rdi = t24;

    // 0x18042c3e7: add r9d, edi
    r9 = t25;

    // 0x18042c3ea: add edx, r9d
    rdx = t26;

    // 0x18042c3ed: mov r11d, edx
    r11 = t26;

    // 0x18042c3f0: and r11d, eax
    r11 = t27;

    // 0x18042c3fb: setb sil
    rsi = t28;

    // 0x18042c3ff: lea r10d, [rsi + rdx]
    r10 = t29;

    // 0x18042c403: dec r10d
    r10 = t30;

    // 0x18042c406: mov r8, r10
    r8 = v4640;

    // 0x18042c409: shl r8, 0x18
    r8 = t31;

    // 0x18042c40d: or rcx, r8
    rcx = t32;

    // 0x18042c410: mov r8, r13
    r8 = v4501;

    // 0x18042c413: shr r8, 0x30
    r8 = t33;

    // 0x18042c417: mov r13, r14
    r13 = v4534;

    // 0x18042c41a: mov rax, r14
    rax = v4534;

    // 0x18042c424: shr r13, 0x30
    r13 = t34;

    // 0x18042c42e: seta r14b
    r14 = t35;

    // 0x18042c43b: sete bl
    rbx = t36;

    // 0x18042c43e: and ebx, edi
    rbx = t37;

    // 0x18042c440: or ebx, r14d
    rbx = t38;

    // 0x18042c443: not r10d
    r10 = t39;

    // 0x18042c44f: lea edx, [rsi + rdx]
    rdx = t40;

    // 0x18042c452: setne dil
    rdi = t41;

    // 0x18042c45f: sete r9b
    r9 = t42;

    // 0x18042c463: and r9d, esi
    r9 = t43;

    // 0x18042c466: or r9d, edi
    r9 = t44;

    // 0x18042c469: add r8d, r13d
    r8 = t45;

    // 0x18042c470: add r8d, ebx
    r8 = t46;

    // 0x18042c473: lea edx, [r9 + r8]
    rdx = t47;

    // 0x18042c477: dec edx
    rdx = t48;

    // 0x18042c479: shl rdx, 0x30
    rdx = t49;

    // 0x18042c487: and rcx, rsi
    rcx = t50;

    // 0x18042c48a: or rcx, rdx
    rcx = t51;

    // 0x18042c494: mov r14, r15
    r14 = v4411;

    // 0x18042c497: mov r15, qword ptr [r15 + 0x198]
    r15 = v4189;

    // 0x18042c4d9: mov rdi, rdx
    rdi = v4930;

    // 0x18042c4dc: mov r10, rdx
    r10 = v4930;

    // 0x18042c4df: sub rdi, rcx
    rdi = t52;

    // 0x18042c4e2: imul rdi, rsi
    rdi = v4936;

    // 0x18042c4ea: mov r11, rsi
    r11 = v4928;

    // 0x18042c4f4: mov rdx, qword ptr [r14 + 0xa0]
    rdx = v2055;

    // 0x18042c4fb: lea r8d, [rdx + rax]
    r8 = t53;

    // 0x18042c504: and r8d, ebx
    r8 = t54;

    // 0x18042c507: mov rsi, rdx
    rsi = v4972;

    // 0x18042c50a: mov r9, rdx
    r9 = v4972;

    // 0x18042c514: shr rsi, 0x18
    rsi = t55;

    // 0x18042c51d: seta dl
    rdx = t56;

    // 0x18042c520: add esi, edx
    rsi = t57;

    // 0x18042c522: mov rax, qword ptr [rbp - 0x198]
    rax = v4536;

    // 0x18042c529: lea ecx, [rsi + rax]
    rcx = t58;

    // 0x18042c52c: mov edi, ecx
    rdi = t58;

    // 0x18042c52e: shl rcx, 0x18
    rcx = t59;

    // 0x18042c532: or r8, rcx
    r8 = t60;

    // 0x18042c535: and edi, ebx
    rdi = t61;

    // 0x18042c537: mov rcx, r9
    rcx = v4989;

    // 0x18042c53a: shr rcx, 0x30
    rcx = t62;

    // 0x18042c53e: add ecx, r13d
    rcx = t63;

    // 0x18042c546: seta bl
    rbx = t64;

    // 0x18042c551: sete al
    rax = t65;

    // 0x18042c554: and eax, edx
    rax = t66;

    // 0x18042c556: or eax, ebx
    rax = t67;

    // 0x18042c558: add eax, ecx
    rax = t68;

    // 0x18042c55a: shl rax, 0x30
    rax = t69;

    // 0x18042c568: and r8, rcx
    r8 = t70;

    // 0x18042c56b: or r8, rax
    r8 = t71;

    // 0x18042c575: sub r10, r8
    r10 = t72;

    // 0x18042c578: imul r10, r11
    r10 = v5174;

    // 0x18042c583: mov rax, qword ptr [r14 + 0x88]
    rax = v3936;

    // 0x18042c5af: mov rax, qword ptr [r14 + 0x170]
    rax = v4106;

    // 0x18042c5dc: mov r9, rcx
    r9 = v5277;

    // 0x18042c658: mov rsi, r9
    rsi = v5301;

    // 0x18042c671: mov r10, rsi
    r10 = v5537;

    // 0x18042c68c: mov r13, r8
    r13 = v5578;

    // 0x18042c696: mov r11, r10
    r11 = v5576;

    // 0x18042c9d6: mov rdi, qword ptr [rbp - 0x200]
    rdi = v6101;

    // 0x18042ca11: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v6437;

    // 0x18042ca1b: mov rax, qword ptr [rbp - 0x178]
    rax = v6269;

    // 0x18042cb83: mov r12, r10
    r12 = v7202;

    // 0x18042cc52: mov rdx, r12
    rdx = v7459;

    // 0x18042cdaa: mov rcx, qword ptr [rbp - 0x280]
    rcx = v2673;

    // 0x18042cdb1: mov rdx, qword ptr [rcx]
    rdx = v3719;

    // 0x18042cdbb: mov rdx, qword ptr [rcx + 0x50]
    rdx = v2234;

    // 0x18042cdc6: mov rdx, qword ptr [rcx + 0x78]
    rdx = v2048;

    // 0x18042cdd1: mov rdx, qword ptr [rcx + 0xb8]
    rdx = v2054;

    // 0x18042cddc: mov rdx, qword ptr [rcx + 0xc0]
    rdx = v2398;

    // 0x18042cdea: mov rdx, qword ptr [rcx + 0xc8]
    rdx = v2051;

    // 0x18042cdf5: mov rdx, qword ptr [rcx + 0xf0]
    rdx = v2247;

    // 0x18042ce03: mov rdx, qword ptr [rcx + 0xf8]
    rdx = v3999;

    // 0x18042ce11: mov rdx, qword ptr [rcx + 0x120]
    rdx = v4043;

    // 0x18042ce1f: mov rdx, qword ptr [rcx + 0x138]
    rdx = v2053;

    // 0x18042ce2d: mov rdx, qword ptr [rcx + 0x178]
    rdx = v2057;

    // 0x18042ce49: mov r13, qword ptr [rbp - 0xa0]
    r13 = v4853;

    // 0x18042ce50: mov r12, qword ptr [rbp - 0x18]
    r12 = v4944;

    // 0x18042cf17: mov rax, qword ptr [rbp - 0x108]
    rax = v5156;

    // 0x18042cf1e: mov rcx, qword ptr [rbp - 0x180]
    rcx = v5182;

    // 0x18042cf41: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v4873;

    // 0x18042cf5c: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v8388;

    // 0x18042d021: mov r15, r8
    r15 = v9084;

    // 0x18042d041: mov r12, r8
    r12 = v9113;

    // 0x18042d0a5: mov r10, qword ptr [rbp - 0xd8]
    r10 = v8362;

    // 0x18042d0ac: mov r8, r10
    r8 = v9206;

    // 0x18042d0af: xor r8, rdx
    r8 = t73;

    // 0x18042d0b2: imul r8, rdx
    r8 = t74;

    // 0x18042d0b6: mov rcx, r8
    rcx = v9217;

    // 0x18042d0b9: shr rcx, 0x3c
    rcx = t75;

    // 0x18042d0bd: mov rdi, r8
    rdi = v9217;

    // 0x18042d0c0: shr rdi, 0x20
    rdi = t76;

    // 0x18042d0c4: shr rdi, cl
    rdi = t77;

    // 0x18042d0c7: xor rdi, r8
    rdi = t78;

    // 0x18042d0d4: mov r9, r10
    r9 = v9206;

    // 0x18042d0d7: xor r9, r8
    r9 = t79;

    // 0x18042d0da: imul r9, r8
    r9 = t80;

    // 0x18042d0de: mov rcx, r9
    rcx = v9264;

    // 0x18042d0e1: shr rcx, 0x3c
    rcx = t81;

    // 0x18042d0e5: mov rax, r9
    rax = v9264;

    // 0x18042d0e8: shr rax, 0x20
    rax = t82;

    // 0x18042d0ec: shr rax, cl
    rax = t83;

    // 0x18042d0ef: imul rdi, rdx
    rdi = t84;

    // 0x18042d0f3: xor rax, r9
    rax = t85;

    // 0x18042d0f6: imul rax, r8
    rax = t86;

    // 0x18042d108: mov r8, r10
    r8 = v9206;

    // 0x18042d10b: mov rax, r10
    rax = v9206;

    // 0x18042d10e: xor r8, rdx
    r8 = t87;

    // 0x18042d111: imul r8, rdx
    r8 = t88;

    // 0x18042d115: mov rcx, r8
    rcx = v9332;

    // 0x18042d118: shr rcx, 0x3c
    rcx = t89;

    // 0x18042d11c: mov r9, r8
    r9 = v9332;

    // 0x18042d11f: shr r9, 0x20
    r9 = t90;

    // 0x18042d123: shr r9, cl
    r9 = t91;

    // 0x18042d126: xor r9, r8
    r9 = t92;

    // 0x18042d129: imul r9, rdx
    r9 = t93;

    // 0x18042d12d: xor r9, rdi
    r9 = t94;

    // 0x18042d13a: xor r8, r9
    r8 = t95;

    // 0x18042d147: mov r9, r10
    r9 = v9206;

    // 0x18042d14a: xor r9, rdx
    r9 = t96;

    // 0x18042d14d: imul r9, rdx
    r9 = t97;

    // 0x18042d151: mov rcx, r9
    rcx = v9399;

    // 0x18042d154: shr rcx, 0x3c
    rcx = t98;

    // 0x18042d158: mov r10, r9
    r10 = v9399;

    // 0x18042d15b: shr r10, 0x20
    r10 = t99;

    // 0x18042d15f: shr r10, cl
    r10 = t100;

    // 0x18042d162: xor r10, r9
    r10 = t101;

    // 0x18042d165: imul r10, rdx
    r10 = t102;

    // 0x18042d169: xor r10, rdi
    r10 = t103;

    // 0x18042d176: xor rcx, r10
    rcx = t104;

    // 0x18042d180: imul r14, r13
    r14 = v8913;

    // 0x18042d184: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v8970;

    // 0x18042d18b: imul rdx, r13
    rdx = v9470;

    // 0x18042d196: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9008;

    // 0x18042d19a: imul rdx, r13
    rdx = v9487;

    // 0x18042d1a2: mov rdx, qword ptr [rbp - 8]
    rdx = v9046;

    // 0x18042d1a6: imul rdx, r13
    rdx = v9504;

    // 0x18042d1ae: imul r15, r13
    r15 = v9092;

    // 0x18042d1b9: imul r12, r13
    r12 = v9121;

    // 0x18042d1c4: imul rbx, r13
    rbx = v9142;

    // 0x18042d1cf: imul r11, r13
    r11 = v9169;

    // 0x18042d1da: imul rsi, r13
    rsi = v9196;

    // 0x18042d1e5: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9304;

    // 0x18042d1e9: xor rsi, rdi
    rsi = t105;

    // 0x18042d1fa: add rdx, rsi
    rdx = t106;

    // 0x18042d200: or rcx, r8
    rcx = t107;

    // 0x18042d20a: sete r9b
    r9 = t108;

    // 0x18042d218: mov r10, rax
    r10 = v9323;

    // 0x18042d21b: xor r10, r8
    r10 = t109;

    // 0x18042d21e: imul r10, r8
    r10 = t110;

    // 0x18042d222: mov rcx, r10
    rcx = v9664;

    // 0x18042d225: shr rcx, 0x3c
    rcx = t111;

    // 0x18042d229: mov r11, r10
    r11 = v9664;

    // 0x18042d22c: shr r11, 0x20
    r11 = t112;

    // 0x18042d230: shr r11, cl
    r11 = t113;

    // 0x18042d23a: mov rcx, qword ptr [rbp - 0x108]
    rcx = v8932;

    // 0x18042d245: xor r11, r10
    r11 = t114;

    // 0x18042d248: imul r11, r8
    r11 = t115;

    // 0x18042d24c: xor r11, rdi
    r11 = t116;

    // 0x18042d259: xor rax, r11
    rax = t117;

    // 0x18042d268: sete al
    rax = t118;

    // 0x18042d26b: and eax, r9d
    rax = t119;

    // 0x18042d275: imul rdx, rax
    rdx = t120;

    // 0x18042d2aa: mov r10, rax
    r10 = v9775;

    // 0x18042d2bc: mov rdi, r9
    rdi = v9781;

    // 0x18042d2de: or r15, r10
    r15 = v9880;

    // 0x18042d2e1: mov r10, r9
    r10 = v9781;

    // 0x18042d31f: or r15, rsi
    r15 = v9980;

    // 0x18042d32c: mov rsi, r15
    rsi = v9996;

    // 0x18042d32f: xor rsi, rdi
    rsi = v10003;

    // 0x18042d336: mov rcx, rsi
    rcx = v10014;

    // 0x18042d33d: mov rax, rsi
    rax = v10014;

    // 0x18042d354: mov r8, r15
    r8 = v9996;

    // 0x18042d357: xor r8, rsi
    r8 = v10050;

    // 0x18042d35e: mov rcx, r8
    rcx = v10061;

    // 0x18042d365: mov r12, r8
    r12 = v10061;

    // 0x18042d36c: shr r12, cl
    r12 = v10076;

    // 0x18042d37d: mov rcx, r12
    rcx = v10105;

    // 0x18042d380: sub rcx, rdx
    rcx = t121;

    // 0x18042d38d: add rbx, rcx
    rbx = t122;

    // 0x18042d39a: mov r8, r15
    r8 = v9996;

    // 0x18042d39d: xor r8, rdi
    r8 = v10132;

    // 0x18042d3a4: mov rcx, r8
    rcx = v10143;

    // 0x18042d3ab: mov rsi, r8
    rsi = v10143;

    // 0x18042d3c9: mov r8, r15
    r8 = v9996;

    // 0x18042d3cc: xor r8, rdi
    r8 = v10190;

    // 0x18042d3d3: mov rcx, r8
    rcx = v10201;

    // 0x18042d3da: mov r11, r8
    r11 = v10201;

    // 0x18042d3f1: mov r9, rcx
    r9 = v10232;

    // 0x18042d42f: mov r8, r15
    r8 = v9996;

    // 0x18042d432: xor r8, rsi
    r8 = v10315;

    // 0x18042d439: mov rcx, r8
    rcx = v10326;

    // 0x18042d440: mov r11, r8
    r11 = v10326;

    // 0x18042d447: shr r11, cl
    r11 = v10341;

    // 0x18042d47d: add rbx, rdx
    rbx = v9769;

    // 0x18042d48a: mov r9, qword ptr [rbp - 0x1b8]
    r9 = v4873;

    // 0x18042d4a9: add rax, qword ptr [rbp - 0x208]
    rax = t123;

    // 0x18042d4ba: mov rsi, rax
    rsi = v10452;

    // 0x18042d4bd: xor rsi, rdi
    rsi = t124;

    // 0x18042d4c0: imul rsi, rdi
    rsi = t125;

    // 0x18042d4c4: mov rcx, rsi
    rcx = v10471;

    // 0x18042d4c7: shr rcx, 0x3c
    rcx = t126;

    // 0x18042d4cb: mov rdx, rsi
    rdx = v10471;

    // 0x18042d4ce: shr rdx, 0x20
    rdx = t127;

    // 0x18042d4d2: shr rdx, cl
    rdx = t128;

    // 0x18042d4d5: xor rdx, rsi
    rdx = t129;

    // 0x18042d4e2: mov r11, rax
    r11 = v10452;

    // 0x18042d4e5: xor r11, rsi
    r11 = t130;

    // 0x18042d4e8: imul r11, rsi
    r11 = t131;

    // 0x18042d4ec: mov rcx, r11
    rcx = v10518;

    // 0x18042d4ef: shr rcx, 0x3c
    rcx = t132;

    // 0x18042d4f3: mov r8, r11
    r8 = v10518;

    // 0x18042d4f6: shr r8, 0x20
    r8 = t133;

    // 0x18042d4fa: shr r8, cl
    r8 = t134;

    // 0x18042d4fd: imul rdx, rdi
    rdx = t135;

    // 0x18042d501: xor r8, r11
    r8 = t136;

    // 0x18042d504: imul r8, rsi
    r8 = t137;

    // 0x18042d508: xor r8, rdx
    r8 = t138;

    // 0x18042d515: mov rdi, rax
    rdi = v10452;

    // 0x18042d518: xor rdi, rsi
    rdi = t139;

    // 0x18042d51b: imul rdi, rsi
    rdi = t140;

    // 0x18042d51f: mov rcx, rdi
    rcx = v10580;

    // 0x18042d522: shr rcx, 0x3c
    rcx = t141;

    // 0x18042d526: mov r11, rdi
    r11 = v10580;

    // 0x18042d529: shr r11, 0x20
    r11 = t142;

    // 0x18042d52d: shr r11, cl
    r11 = t143;

    // 0x18042d53a: xor rcx, r8
    rcx = t144;

    // 0x18042d53d: xor r11, rdi
    r11 = t145;

    // 0x18042d540: imul r11, rsi
    r11 = t146;

    // 0x18042d544: xor r11, rdx
    r11 = t147;

    // 0x18042d551: xor rsi, r11
    rsi = t148;

    // 0x18042d554: mov r11, qword ptr [rbp - 0x138]
    r11 = v4928;

    // 0x18042d56b: sub r8, rbx
    r8 = t149;

    // 0x18042d579: imul r8, rdi
    r8 = v10658;

    // 0x18042d57d: mov r9, r8
    r9 = v10679;

    // 0x18042d580: or rsi, rcx
    rsi = t150;

    // 0x18042d583: sete sil
    rsi = t151;

    // 0x18042d591: mov r8, rax
    r8 = v10452;

    // 0x18042d594: xor r8, rdi
    r8 = t152;

    // 0x18042d597: imul r8, rdi
    r8 = t153;

    // 0x18042d59b: mov rcx, r8
    rcx = v10705;

    // 0x18042d59e: shr rcx, 0x3c
    rcx = t154;

    // 0x18042d5a2: mov r14, r8
    r14 = v10705;

    // 0x18042d5a5: shr r14, 0x20
    r14 = t155;

    // 0x18042d5a9: shr r14, cl
    r14 = t156;

    // 0x18042d5ac: xor r14, r8
    r14 = t157;

    // 0x18042d5af: imul r14, rdi
    r14 = t158;

    // 0x18042d5b3: and sil, r11b
    rsi = t159;

    // 0x18042d5b6: xor r14, rdx
    r14 = t160;

    // 0x18042d5cc: sete r11b
    r11 = t161;

    // 0x18042d5d0: movzx ecx, sil
    rcx = t162;

    // 0x18042d5d4: and r11d, ecx
    r11 = t163;

    // 0x18042d5e8: xor rax, rsi
    rax = t164;

    // 0x18042d5eb: imul rax, rsi
    rax = t165;

    // 0x18042d5ef: mov rcx, rax
    rcx = v10805;

    // 0x18042d5f2: shr rcx, 0x3c
    rcx = t166;

    // 0x18042d5f6: mov rdi, rax
    rdi = v10805;

    // 0x18042d5f9: shr rdi, 0x20
    rdi = t167;

    // 0x18042d5fd: shr rdi, cl
    rdi = t168;

    // 0x18042d600: xor rdi, rax
    rdi = t169;

    // 0x18042d603: imul rdi, rsi
    rdi = t170;

    // 0x18042d607: xor rdi, rdx
    rdi = t171;

    // 0x18042d611: mov rax, rdi
    rax = v10845;

    // 0x18042d614: sub rax, rbx
    rax = t172;

    // 0x18042d617: mov r14, r9
    r14 = v10683;

    // 0x18042d61a: sub rax, r9
    rax = t173;

    // 0x18042d627: add r13, rax
    r13 = t174;

    // 0x18042d634: mov r8, qword ptr [rbp - 0x278]
    r8 = v5262;

    // 0x18042d63b: mov rsi, r8
    rsi = v10895;

    // 0x18042d63e: xor rsi, r10
    rsi = v10893;

    // 0x18042d645: mov rcx, rsi
    rcx = v10906;

    // 0x18042d64c: mov rdx, rsi
    rdx = v10906;

    // 0x18042d660: mov rax, r8
    rax = v10895;

    // 0x18042d663: xor rax, r9
    rax = v10935;

    // 0x18042d66a: mov rcx, rax
    rcx = v10946;

    // 0x18042d671: mov rdi, rax
    rdi = v10946;

    // 0x18042d6a3: mov rdx, r8
    rdx = v10895;

    // 0x18042d6a6: mov r10, r8
    r10 = v10895;

    // 0x18042d6a9: xor rdx, rax
    rdx = v11013;

    // 0x18042d6b0: mov rcx, rdx
    rcx = v11026;

    // 0x18042d6b7: mov r8, rdx
    r8 = v11026;

    // 0x18042d6be: shr r8, cl
    r8 = v11041;

    // 0x18042d6d8: mov rdx, r13
    rdx = v10885;

    // 0x18042d6db: imul rdx, r11
    rdx = t175;

    // 0x18042d6df: mov rax, qword ptr [rbp - 0x178]
    rax = v8336;

    // 0x18042d6e6: lea r13, [rbx + rax]
    r13 = t176;

    // 0x18042d6ea: lea r9, [r14 + rdx]
    r9 = t177;

    // 0x18042d6ee: mov r11, rdx
    r11 = v11084;

    // 0x18042d6ff: add r13, r9
    r13 = t178;

    // 0x18042d705: sete dl
    rdx = t179;

    // 0x18042d708: and dl, byte ptr [rbp - 0x138]
    rdx = t179;

    // 0x18042d718: mov rax, r10
    rax = v11017;

    // 0x18042d71b: xor rax, rsi
    rax = v11142;

    // 0x18042d722: mov rcx, rax
    rcx = v11153;

    // 0x18042d729: mov r8, rax
    r8 = v11153;

    // 0x18042d76b: xor r10, rax
    r10 = v11234;

    // 0x18042d772: mov rcx, r10
    rcx = v11243;

    // 0x18042d779: mov rsi, r10
    rsi = v11243;

    // 0x18042d794: mov rax, rsi
    rax = v11283;

    // 0x18042d79e: sub rax, rbx
    rax = t180;

    // 0x18042d7a1: sub rax, r14
    rax = t181;

    // 0x18042d7a4: sub rax, r11
    rax = t182;

    // 0x18042d7b1: add r10, rax
    r10 = t183;

    // 0x18042d7b8: add r9, rbx
    r9 = t184;

    // 0x18042d7bb: add r9, r10
    r9 = v11352;

    // 0x18042d7c8: sub r11, r9
    r11 = t185;

    // 0x18042d7cb: mov rax, qword ptr [rbp - 0xa0]
    rax = v9472;

    // 0x18042d7e7: mov rax, rcx
    rax = v11382;

    // 0x18042d7ea: mov rdx, rcx
    rdx = v11382;

    // 0x18042d7ed: xor rax, rsi
    rax = v11384;

    // 0x18042d7f4: mov rcx, rax
    rcx = v11397;

    // 0x18042d7fb: mov rbx, rax
    rbx = v11397;

    // 0x18042d812: mov r9, rdx
    r9 = v11388;

    // 0x18042d815: xor r9, rax
    r9 = v11433;

    // 0x18042d81c: mov rcx, r9
    rcx = v11444;

    // 0x18042d823: mov rdi, r9
    rdi = v11444;

    // 0x18042d845: mov rsi, rdx
    rsi = v11388;

    // 0x18042d84f: xor rsi, rax
    rsi = v11495;

    // 0x18042d856: mov rcx, rsi
    rcx = v11517;

    // 0x18042d85d: mov r9, rsi
    r9 = v11517;

    // 0x18042d88b: add r13, r10
    r13 = v11118;

    // 0x18042d88e: mov r8, qword ptr [rbp - 0x1b8]
    r8 = v4873;

    // 0x18042d898: mov rdi, qword ptr [rbp - 0x160]
    rdi = v8880;

    // 0x18042d8ad: imul r11, rsi
    r11 = v11370;

    // 0x18042d8b1: add r13, r11
    r13 = t186;

    // 0x18042d8b7: sete r14b
    r14 = t187;

    // 0x18042d8bb: and r14b, dil
    r14 = t187;

    // 0x18042d8c8: mov rsi, rdx
    rsi = v11388;

    // 0x18042d8cb: xor rsi, rax
    rsi = v11644;

    // 0x18042d8d2: mov rcx, rsi
    rcx = v11655;

    // 0x18042d8d9: mov r9, rsi
    r9 = v11655;

    // 0x18042d90a: add rax, qword ptr [rbp - 0x10]
    rax = t188;

    // 0x18042d90e: imul rax, qword ptr [rbp - 0x170]
    rax = t189;

    // 0x18042d916: sub r12, rax
    r12 = t190;

    // 0x18042d919: mov rsi, rax
    rsi = v11731;

    // 0x18042d92d: add rdx, r12
    rdx = t191;

    // 0x18042d958: mov rax, qword ptr [rbp - 0x18]
    rax = v9489;

    // 0x18042d967: mov rax, qword ptr [rbp - 8]
    rax = v9506;

    // 0x18042d96f: mov rax, qword ptr [rbp - 0x100]
    rax = v9521;

    // 0x18042d981: mov rax, qword ptr [rbp - 0xf8]
    rax = v9536;

    // 0x18042d993: mov rax, qword ptr [rbp - 0xf0]
    rax = v9551;

    // 0x18042d9a5: mov rax, qword ptr [rbp - 0xb8]
    rax = v9566;

    // 0x18042d9c6: lea rax, [rsi + rdx]
    rax = v11743;

    // 0x18042d9d1: neg rax
    rax = t192;

    // 0x18042d9db: sub rax, qword ptr [rbp - 0x178]
    rax = t193;

    // 0x18042d9e2: add r9, rax
    r9 = t194;

    // 0x18042d9e5: imul r9, qword ptr [rbp - 0x108]
    r9 = v11929;

    // 0x18042d9f4: sub rax, r9
    rax = t195;

    // 0x18042d9f7: mov rcx, qword ptr [rbp - 0x168]
    rcx = v9581;

    // 0x18042d9fe: add rax, qword ptr [rcx + r8]
    rax = v11952;

    // 0x18042da13: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v11388;

    // 0x18042da1a: xor rsi, rax
    rsi = v11981;

    // 0x18042da21: mov rcx, rsi
    rcx = v11992;

    // 0x18042da28: mov r9, rsi
    r9 = v11992;

    // 0x18042da49: mov rax, r9
    rax = v12041;

    // 0x18042da4c: sub rax, qword ptr [rbp - 0x158]
    rax = t196;

    // 0x18042da53: sub rax, qword ptr [rbp - 0xe8]
    rax = t197;

    // 0x18042da5a: sub rax, qword ptr [rbp - 0xe0]
    rax = t198;

    // 0x18042da61: sub rax, r10
    rax = v12077;

    // 0x18042da64: sub rax, r11
    rax = t199;

    // 0x18042da71: add rcx, rax
    rcx = t200;

    // 0x18042da7f: add rcx, r13
    rcx = v11620;

    // 0x18042da89: mov rax, qword ptr [rbp - 0xc0]
    rax = v4487;

    // 0x18042da90: sub r12, rax
    r12 = t201;

    // 0x18042da93: mov r10, qword ptr [rbp - 0xa0]
    r10 = v11603;

    // 0x18042da9a: or r10, rdi
    r10 = v12155;

    // 0x18042da9d: imul r12, r10
    r12 = v12147;

    // 0x18042daa8: add r12, rax
    r12 = t202;

    // 0x18042dabc: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v4873;

    // 0x18042dac6: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v8362;

    // 0x18042dacd: sub rsi, rax
    rsi = t203;

    // 0x18042dada: add rcx, rsi
    rcx = t204;

    // 0x18042dae5: or rdx, qword ptr [rbp - 0x48]
    rdx = v4892;

    // 0x18042dae9: or rdx, qword ptr [rbp - 0x138]
    rdx = v11216;

    // 0x18042daf0: or rdx, qword ptr [rbp - 0xa8]
    rdx = v10778;

    // 0x18042daf7: or rdx, r10
    rdx = t205;

    // 0x18042dafa: imul rdx, rcx
    rdx = t206;

    // 0x18042dafe: mov r9, rdx
    r9 = v12268;

    // 0x18042db0b: mov rdx, r15
    rdx = v9996;

    // 0x18042db0e: xor rdx, rsi
    rdx = v12274;

    // 0x18042db15: mov rcx, rdx
    rcx = v12285;

    // 0x18042db1c: mov rdi, rdx
    rdi = v12285;

    // 0x18042db33: xor r15, r8
    r15 = v12321;

    // 0x18042db3a: mov rcx, r15
    rcx = v12330;

    // 0x18042db41: mov r13, r15
    r13 = v12330;

    // 0x18042db5a: mov rdx, r13
    rdx = v12381;

    // 0x18042db92: add r9, rcx
    r9 = t207;

    // 0x18042dba6: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4409;

    // 0x18042dbad: imul r15, rdi
    r15 = t208;

    // 0x18042dbbb: add r15, rcx
    r15 = t209;

    // 0x18042dbbe: mov r14, qword ptr [rbp - 0x170]
    r14 = v9751;

    // 0x18042dbc5: imul r15, r14
    r15 = t210;

    // 0x18042dbd4: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4534;

    // 0x18042dbdb: lea r8d, [rsi + rdx]
    r8 = t211;

    // 0x18042dbdf: and r8d, ebx
    r8 = t212;

    // 0x18042dbe2: mov r10, rsi
    r10 = v12416;

    // 0x18042dbf9: seta bl
    rbx = t213;

    // 0x18042dbfc: mov r9, qword ptr [rbp - 0x198]
    r9 = v4536;

    // 0x18042dc03: add r9d, ebx
    r9 = t214;

    // 0x18042dc06: add r10d, r9d
    r10 = t215;

    // 0x18042dc09: mov r12, r9
    r12 = v12552;

    // 0x18042dc0c: mov r9d, r10d
    r9 = t215;

    // 0x18042dc0f: shl r10, 0x18
    r10 = t216;

    // 0x18042dc13: or r8, r10
    r8 = t217;

    // 0x18042dc1a: add esi, dword ptr [rbp - 0x70]
    rsi = t218;

    // 0x18042dc1d: and r9d, edx
    r9 = t219;

    // 0x18042dc26: seta r10b
    r10 = t220;

    // 0x18042dc34: sete r9b
    r9 = t221;

    // 0x18042dc38: and r9d, ebx
    r9 = t222;

    // 0x18042dc3b: or r9d, r10d
    r9 = t223;

    // 0x18042dc3e: add r9d, esi
    r9 = t224;

    // 0x18042dc41: shl r9, 0x30
    r9 = t225;

    // 0x18042dc4f: and r8, rdx
    r8 = t226;

    // 0x18042dc52: or r8, r9
    r8 = t227;

    // 0x18042dc5f: imul rsi, r8
    rsi = t228;

    // 0x18042dc63: sub rcx, r15
    rcx = t229;

    // 0x18042dc66: mov r8, rcx
    r8 = v12698;

    // 0x18042dc69: sub r8, rdi
    r8 = t230;

    // 0x18042dc6c: add r8, rsi
    r8 = t231;

    // 0x18042dc77: add r15, rdi
    r15 = t232;

    // 0x18042dc7a: add r15, r8
    r15 = v12728;

    // 0x18042dc7d: sub rax, r15
    rax = t233;

    // 0x18042dc8a: add rsi, rax
    rsi = t234;

    // 0x18042dc97: imul rax, rdi
    rax = t235;

    // 0x18042dc9b: imul rsi, qword ptr [rbp - 0x108]
    rsi = v12754;

    // 0x18042dca3: sub rcx, rsi
    rcx = t236;

    // 0x18042dca6: sub rcx, r8
    rcx = v12772;

    // 0x18042dca9: add rsi, r15
    rsi = t237;

    // 0x18042dcac: add rax, rcx
    rax = t238;

    // 0x18042dcaf: imul rax, qword ptr [rbp - 0xa8]
    rax = t239;

    // 0x18042dcb7: sub rcx, rax
    rcx = t240;

    // 0x18042dcba: add rsi, rax
    rsi = t241;

    // 0x18042dcc7: add r8, rsi
    r8 = t242;

    // 0x18042dcca: mov r12, qword ptr [rbp - 0xa0]
    r12 = v12157;

    // 0x18042dcd1: or r12, qword ptr [rbp - 0x138]
    r12 = v12834;

    // 0x18042dcd8: imul rcx, r12
    rcx = v12808;

    // 0x18042dcdc: add r8, rcx
    r8 = t243;

    // 0x18042dd0b: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5197;

    // 0x18042dd1d: add rax, rcx
    rax = v12893;

    // 0x18042dd20: imul rax, r14
    rax = t244;

    // 0x18042dd2f: mov r10, qword ptr [rbp - 0x78]
    r10 = v5219;

    // 0x18042dd40: mov r9, r10
    r9 = v12918;

    // 0x18042dd43: mov rdx, r10
    rdx = v12918;

    // 0x18042dd4a: mov r14, rsi
    r14 = v12877;

    // 0x18042ddbf: sub rcx, rax
    rcx = t245;

    // 0x18042ddc2: mov r8, rcx
    r8 = v13122;

    // 0x18042ddc5: sub r8, rdi
    r8 = v13130;

    // 0x18042ddc8: add r8, rsi
    r8 = t246;

    // 0x18042dde7: add rax, rdi
    rax = v12903;

    // 0x18042ddf2: sub rcx, r8
    rcx = v13122;

    // 0x18042ddf5: add rax, r8
    rax = v13160;

    // 0x18042ddf8: mov r15, qword ptr [rbp - 0xa8]
    r15 = v10778;

    // 0x18042ddff: or r15, qword ptr [rbp - 0x108]
    r15 = t247;

    // 0x18042de06: add rsi, rcx
    rsi = v13172;

    // 0x18042de09: add r9, rcx
    r9 = v13172;

    // 0x18042de0c: imul rcx, r15
    rcx = t248;

    // 0x18042de10: sub rsi, rcx
    rsi = t249;

    // 0x18042de13: sub r9, rcx
    r9 = t250;

    // 0x18042de16: add rax, rcx
    rax = t251;

    // 0x18042de21: sub r9, rsi
    r9 = v13225;

    // 0x18042de24: add rax, rsi
    rax = v13233;

    // 0x18042de31: add rcx, rax
    rcx = t252;

    // 0x18042de34: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v12157;

    // 0x18042de3b: imul r9, rdx
    r9 = v13245;

    // 0x18042de3f: add rcx, r9
    rcx = t253;

    // 0x18042de49: mov rax, qword ptr [rbp - 0xf0]
    rax = v11861;

    // 0x18042de50: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8375;

    // 0x18042de54: sub rax, rcx
    rax = t254;

    // 0x18042de57: imul rax, rdx
    rax = v13300;

    // 0x18042de5b: add rax, rcx
    rax = t255;

    // 0x18042de65: or r15, r12
    r15 = t256;

    // 0x18042de71: mov rax, qword ptr [rbp - 0x1e0]
    rax = v10375;

    // 0x18042de86: mov rax, qword ptr [rbp - 0x1f0]
    rax = v10286;

    // 0x18042de8d: or rax, r15
    rax = t257;

    // 0x18042de90: or rax, rcx
    rax = t258;

    // 0x18042de9d: imul rcx, rax
    rcx = t259;

    // 0x18042deab: add rax, rcx
    rax = t260;

    // 0x18042deae: imul rax, qword ptr [rbp - 0x38]
    rax = t261;

    // 0x18042deba: mov r8, qword ptr [rbp - 8]
    r8 = v12359;

    // 0x18042decb: mov rcx, qword ptr [rbp - 0x18]
    rcx = v12387;

    // 0x18042df07: mov r14, qword ptr [rbp - 0x80]
    r14 = v5303;

    // 0x18042df20: mov r12, r8
    r12 = v13427;

    // 0x18042df77: mov rsi, r12
    rsi = v13535;

    // 0x18042e05b: mov rdx, qword ptr [rbp - 0x270]
    rdx = v5642;

    // 0x18042e090: mov r12, qword ptr [rbp - 0x20]
    r12 = v5578;

    // 0x18042e140: mov rcx, r12
    rcx = v14197;

    // 0x18042e1a5: mov rax, qword ptr [rbp - 8]
    rax = v13629;

    // 0x18042e1b3: mov rax, qword ptr [rbp - 0x18]
    rax = v12387;

    // 0x18042e243: mov rdi, rax
    rdi = v14814;

    // 0x18042e26a: mov rsi, rdx
    rsi = v14863;

    // 0x18042e2c4: mov rdx, qword ptr [rbp - 0x48]
    rdx = v14393;

    // 0x18042e362: mov r11, rbx
    r11 = v15195;

    // 0x18042e3e1: mov rcx, qword ptr [rbp - 0x98]
    rcx = v14784;

    // 0x18042e411: mov rsi, qword ptr [rbp - 0x18]
    rsi = v12387;

    // 0x18042e4b2: mov rcx, qword ptr [rbp - 0x80]
    rcx = v14953;

    // 0x18042e500: mov rax, qword ptr [rbp - 0xe0]
    rax = v14863;

    // 0x18042e558: mov rax, qword ptr [rbp - 0x58]
    rax = v15359;

    // 0x18042e57b: mov rdx, qword ptr [rbp - 8]
    rdx = v15324;

    // 0x18042e59e: mov rax, qword ptr [rbp - 0x40]
    rax = v15374;

    // 0x18042e5ab: mov rsi, rax
    rsi = v16075;

    // 0x18042e5c9: mov rax, qword ptr [rbp - 0x190]
    rax = v15339;

    // 0x18042e5e7: mov rdx, qword ptr [rbp - 0x90]
    rdx = v15205;

    // 0x18042e638: mov r12, qword ptr [rbp - 0x1b0]
    r12 = v13466;

    // 0x18042e648: mov rax, qword ptr [rbp - 0x48]
    rax = v15008;

    // 0x18042e6be: mov rax, rcx
    rax = v16389;

    // 0x18042e6c5: mov rcx, qword ptr [rbp - 0x288]
    rcx = v16177;

    // 0x18042e6dd: mov r10, rdx
    r10 = v16473;

    // 0x18042e727: mov rdx, rax
    rdx = v16577;

    // 0x18042e754: mov rcx, qword ptr [rbp - 0x88]
    rcx = v15908;

    // 0x18042e75b: mov rax, qword ptr [rbp - 0x1c8]
    rax = v15952;

    // 0x18042e769: mov rax, qword ptr [rbp - 0x1c0]
    rax = v16000;

    // 0x18042e770: mov rcx, qword ptr [rbp - 0x58]
    rcx = v15967;

    // 0x18042e77b: mov rcx, qword ptr [rbp - 8]
    rcx = v16020;

    // 0x18042e77f: mov r13, qword ptr [rbp - 0x290]
    r13 = v16053;

    // 0x18042e7d8: mov rcx, qword ptr [rbp - 0x130]
    rcx = v15565;

    // 0x18042e8d1: mov rax, qword ptr [rbp - 0x48]
    rax = v16389;

    // 0x18042e917: mov rax, qword ptr [rbp - 0x1c0]
    rax = v16000;

    // 0x18042e928: mov rdx, r13
    rdx = v16692;

    // 0x18042e942: mov rsi, qword ptr [rbp - 0x218]
    rsi = v16473;

    // 0x18042e985: mov r13, qword ptr [rbp - 0x1c8]
    r13 = v15952;

    // 0x18042e9a2: mov r11, qword ptr [rbp - 0x58]
    r11 = v15967;

    // 0x18042ea88: mov rcx, qword ptr [rbp - 0x90]
    rcx = v15205;

    // 0x18042ea92: mov rdx, qword ptr [rbp - 0x48]
    rdx = v16389;

    // 0x18042eaa3: mov rcx, qword ptr [rbp - 0x78]
    rcx = v17165;

    // 0x18042eac2: mov rdx, qword ptr [rbp - 0x20]
    rdx = v16891;

    // 0x18042ead6: mov rax, qword ptr [rbp - 0x98]
    rax = v15452;

    // 0x18042eae4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v12387;

    // 0x18042eb74: mov rcx, rax
    rcx = v18151;

    // 0x18042eb90: mov rsi, rdx
    rsi = v18200;

    // 0x18042ec20: mov r15, qword ptr [rbp - 0x130]
    r15 = v16845;

    // 0x18042ec2b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v17900;

    // 0x18042ec9c: mov rcx, rdi
    rcx = v18581;

    // 0x18042ece3: mov r8, rcx
    r8 = v18618;

    // 0x18042ed07: mov r10, rcx
    r10 = v18741;

    // 0x18042ee0c: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v18200;

    // 0x18042ee9c: mov rax, qword ptr [rbp - 8]
    rax = v18681;

    // 0x18042eee8: mov r15, qword ptr [rbp - 0x78]
    r15 = v17852;

    // 0x18042eef0: mov rdx, qword ptr [rbp - 0x20]
    rdx = v17900;

    // 0x18042ef00: mov r9, qword ptr [rbp - 0x130]
    r9 = v18591;

    // 0x18042ef20: mov rdi, qword ptr [rbp - 0x148]
    rdi = v18479;

    // 0x18042efbc: mov r9, rax
    r9 = v19790;

    // 0x18042efdf: mov r8, rax
    r8 = v19839;

    // 0x18042f006: mov rbx, rax
    rbx = v19902;

    // 0x18042f016: mov rax, qword ptr [rbp - 0xd0]
    rax = v19225;

    // 0x18042f01d: mov r12, qword ptr [rbp - 0x228]
    r12 = v19284;

    // 0x18042f032: mov rax, qword ptr [rbp - 0xe0]
    rax = v19345;

    // 0x18042f039: mov r11, qword ptr [rbp - 8]
    r11 = v19365;

    // 0x18042f08f: mov r9, qword ptr [rbp - 0x1b0]
    r9 = v18896;

    // 0x18042f148: mov rdi, qword ptr [rbp - 0x98]
    rdi = v19095;

    // 0x18042f14f: mov rax, qword ptr [rbp - 0x1d0]
    rax = v18961;

    // 0x18042f1b8: mov r15, qword ptr [rbp - 0xe0]
    r15 = v19345;

    // 0x18042f1d2: mov rax, qword ptr [rbp - 0x158]
    rax = v19314;

    // 0x18042f1fd: mov rcx, qword ptr [rbp - 0x78]
    rcx = v19677;

    // 0x18042f242: mov rsi, qword ptr [rbp - 0x140]
    rsi = v19790;

    // 0x18042f26b: mov rdx, qword ptr [rbp - 0x150]
    rdx = v19839;

    // 0x18042f283: mov r8, qword ptr [rbp - 8]
    r8 = v19365;

    // 0x18042f329: mov rdx, qword ptr [rbp - 0x130]
    rdx = v18591;

    // 0x18042f333: mov rsi, qword ptr [rbp - 0x78]
    rsi = v19677;

    // 0x18042f3c2: mov rcx, qword ptr [rbp - 0x298]
    rcx = v13537;

    // 0x18042f45a: mov rcx, qword ptr [rbp - 0x2a0]
    rcx = v13447;

    // 0x18042f4c0: mov rdx, qword ptr [rbp - 0x368]
    rdx = v8414;

    // 0x18042f4c7: sub rcx, rdx
    rcx = t262;

    // 0x18042f4d2: add rdx, rcx
    rdx = v21648;

    // 0x18042f4d5: mov rdi, qword ptr [rbp - 0x208]
    rdi = v4972;

    // 0x18042f4dc: sub rdi, rdx
    rdi = t263;

    // 0x18042f4df: imul rdi, qword ptr [rbp - 0x108]
    rdi = v21672;

    // 0x18042f4e7: add rcx, rdi
    rcx = v21680;

    // 0x18042f4ea: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v11388;

    // 0x18042f4f1: sub rsi, rdx
    rsi = t264;

    // 0x18042f4f4: sub rsi, rdi
    rsi = t265;

    // 0x18042f4f7: add rdi, rdx
    rdi = t266;

    // 0x18042f4fa: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v10778;

    // 0x18042f501: mov rax, qword ptr [rbp - 0x138]
    rax = v11216;

    // 0x18042f508: or rdx, rax
    rdx = v21718;

    // 0x18042f50f: neg rcx
    rcx = t267;

    // 0x18042f512: imul rcx, rdx
    rcx = t268;

    // 0x18042f516: sub rsi, rcx
    rsi = t269;

    // 0x18042f519: add rdi, rcx
    rdi = t270;

    // 0x18042f51c: mov r15, qword ptr [rbp - 0xa0]
    r15 = v12157;

    // 0x18042f523: imul rsi, r15
    rsi = v21752;

    // 0x18042f527: add rdi, rsi
    rdi = t271;

    // 0x18042f531: mov rcx, qword ptr [rbp - 0x370]
    rcx = v8427;

    // 0x18042f538: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v11831;

    // 0x18042f542: imul rdx, r15
    rdx = v21797;

    // 0x18042f550: mov rsi, rax
    rsi = v21720;

    // 0x18042f553: mov r12, qword ptr [rbp - 0x378]
    r12 = v8440;

    // 0x18042f57a: mov rdx, qword ptr [rbp - 0x2d8]
    rdx = v11816;

    // 0x18042f581: sub rdx, r12
    rdx = t272;

    // 0x18042f584: add rcx, rdx
    rcx = v21850;

    // 0x18042f587: add rdi, r12
    rdi = v21830;

    // 0x18042f58a: imul rcx, r15
    rcx = v21858;

    // 0x18042f58e: add rcx, rdi
    rcx = t273;

    // 0x18042f591: mov rsi, qword ptr [rbp - 0x380]
    rsi = v8453;

    // 0x18042f598: mov rax, qword ptr [rbp - 0x100]
    rax = v11846;

    // 0x18042f59f: sub rax, rsi
    rax = t274;

    // 0x18042f5a2: imul rax, r15
    rax = v21890;

    // 0x18042f5a6: add rax, rsi
    rax = t275;

    // 0x18042f5b0: mov r13, qword ptr [rbp - 0x388]
    r13 = v8305;

    // 0x18042f602: mov r8, rdi
    r8 = v22028;

    // 0x18042f62e: or r13, rsi
    r13 = v22096;

    // 0x18042f64d: mov r13, qword ptr [rbp - 0x270]
    r13 = v5642;

    // 0x18042f654: lea r8, [rdi + r13]
    r8 = v22118;

    // 0x18042f658: imul r8, qword ptr [rbp - 0x170]
    r8 = t276;

    // 0x18042f660: add rsi, r8
    rsi = t277;

    // 0x18042f663: sub rdi, r8
    rdi = t278;

    // 0x18042f681: mov rax, qword ptr [rbp - 0x18]
    rax = v21601;

    // 0x18042f6ab: or r14, rax
    r14 = v22266;

    // 0x18042f6bc: add r8, rdi
    r8 = t279;

    // 0x18042f6bf: mov r13, qword ptr [rbp - 0x180]
    r13 = v10397;

    // 0x18042f6ca: mov rax, qword ptr [rbp - 0x2d0]
    rax = v12426;

    // 0x18042f6d1: add rax, rdi
    rax = t280;

    // 0x18042f6d4: sub rax, r8
    rax = v22302;

    // 0x18042f6d7: mov r14, qword ptr [rbp - 0x108]
    r14 = v10666;

    // 0x18042f6de: imul rax, r14
    rax = v22310;

    // 0x18042f6e2: mov r10, rax
    r10 = v22320;

    // 0x18042f6e5: mov rax, qword ptr [rbp - 0x278]
    rax = v5262;

    // 0x18042f6ec: add rax, rdi
    rax = v22138;

    // 0x18042f6ef: sub rax, r8
    rax = v22328;

    // 0x18042f6f2: sub rax, r10
    rax = t281;

    // 0x18042f6f5: imul rax, qword ptr [rbp - 0x20]
    rax = t282;

    // 0x18042f6fa: mov rdx, rax
    rdx = v22352;

    // 0x18042f6fd: imul eax, r12d, 0x7660db6b
    rax = t283;

    // 0x18042f704: add rax, rdi
    rax = t284;

    // 0x18042f707: add rsi, r8
    rsi = v22130;

    // 0x18042f70a: sub rax, r8
    rax = v22363;

    // 0x18042f70d: add rsi, r10
    rsi = t285;

    // 0x18042f710: sub rax, r10
    rax = t286;

    // 0x18042f713: add rsi, rdx
    rsi = t287;

    // 0x18042f716: sub rax, rdx
    rax = t288;

    // 0x18042f719: imul rax, r15
    rax = v22411;

    // 0x18042f71d: add rax, rsi
    rax = t289;

    // 0x18042f720: mov rdx, qword ptr [rbp - 0x390]
    rdx = v8466;

    // 0x18042f727: mov rsi, qword ptr [rbp - 0x2f8]
    rsi = v11797;

    // 0x18042f72e: sub rsi, rdx
    rsi = t290;

    // 0x18042f731: imul rsi, r15
    rsi = v22435;

    // 0x18042f735: add rsi, rdx
    rsi = t291;

    // 0x18042f738: mov rdi, rsi
    rdi = v22447;

    // 0x18042f73d: mov rsi, qword ptr [rbp - 0x358]
    rsi = v9728;

    // 0x18042f744: or rsi, qword ptr [rbp - 0x360]
    rsi = t292;

    // 0x18042f74b: mov r12, qword ptr [rbp - 0x280]
    r12 = v2673;

    // 0x18042f752: mov r11, qword ptr [rbp - 0x2f0]
    r11 = v12126;

    // 0x18042f75d: mov rsi, qword ptr [rbp - 0x2e8]
    rsi = v12179;

    // 0x18042f769: mov rsi, qword ptr [rbp - 0x2e0]
    rsi = v12445;

    // 0x18042f775: mov rsi, qword ptr [rbp - 0x2c8]
    rsi = v12847;

    // 0x18042f784: mov rsi, qword ptr [rbp - 0x2c0]
    rsi = v13277;

    // 0x18042f793: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v13312;

    // 0x18042f7a2: mov rsi, qword ptr [rbp - 0x2a8]
    rsi = v13410;

    // 0x18042f7b1: mov rsi, qword ptr [rbp - 0x208]
    rsi = v21774;

    // 0x18042f7c0: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v21809;

    // 0x18042f7d7: mov rcx, qword ptr [rbp - 0x100]
    rcx = v21902;

    // 0x18042f7f6: setne dl
    rdx = t293;

    // 0x18042f7f9: mov rax, qword ptr [rbp - 0x2b0]
    rax = v13365;

    // 0x18042f809: and edx, eax
    rdx = t294;

    // 0x18042f80b: or rdx, qword ptr [rbp - 0x2b8]
    rdx = t295;

    // 0x18042f828: add rax, qword ptr [rbp - 0x350]
    rax = v9781;

    // 0x18042f841: add rax, qword ptr [rbp - 0x348]
    rax = t296;

    // 0x18042f848: mov r9, qword ptr [rbp - 0x300]
    r9 = v11937;

    // 0x18042f84f: mov rcx, qword ptr [rbp - 0x308]
    rcx = v11902;

    // 0x18042f856: sub rcx, r9
    rcx = t297;

    // 0x18042f859: add rax, rcx
    rax = t298;

    // 0x18042f85c: mov rcx, qword ptr [rbp - 0x340]
    rcx = v11283;

    // 0x18042f863: sub rcx, qword ptr [rbp - 0x310]
    rcx = t299;

    // 0x18042f86a: mov r8, qword ptr [rbp - 0xa8]
    r8 = v10778;

    // 0x18042f871: imul rax, r8
    rax = t300;

    // 0x18042f875: sub rcx, r9
    rcx = t301;

    // 0x18042f878: sub rcx, rax
    rcx = t302;

    // 0x18042f87b: mov rdx, rcx
    rdx = v22749;

    // 0x18042f888: add rcx, rdx
    rcx = t303;

    // 0x18042f88b: mov r10, qword ptr [rbp - 0x138]
    r10 = v11216;

    // 0x18042f896: mov rdx, qword ptr [rbp - 0x318]
    rdx = v11962;

    // 0x18042f89d: sub rdx, rax
    rdx = t304;

    // 0x18042f8a0: sub rdx, rcx
    rdx = v22777;

    // 0x18042f8a3: mov rsi, rdx
    rsi = v22785;

    // 0x18042f8b0: add rdx, rsi
    rdx = t305;

    // 0x18042f8b3: mov rsi, qword ptr [rbp - 0x178]
    rsi = v8336;

    // 0x18042f8ba: mov rdi, qword ptr [rbp - 0x328]
    rdi = v11731;

    // 0x18042f8c1: add rdi, rsi
    rdi = t306;

    // 0x18042f8c4: add rdi, qword ptr [rbp - 0x330]
    rdi = v22809;

    // 0x18042f8cb: add rdi, r9
    rdi = t307;

    // 0x18042f8ce: add rdi, rax
    rdi = t308;

    // 0x18042f8d1: add rdi, rcx
    rdi = v22833;

    // 0x18042f8de: add rax, rdi
    rax = t309;

    // 0x18042f8e1: imul rdx, r15
    rdx = v22797;

    // 0x18042f8e5: add rax, rdx
    rax = t310;

    // 0x18042f8f0: mov r9, qword ptr [rbp - 0x200]
    r9 = v8349;

    // 0x18042f8f7: mov rdx, rsi
    rdx = v22805;

    // 0x18042f91e: imul rcx, r15
    rcx = v22913;

    // 0x18042f95a: add rcx, rdx
    rcx = v22886;

    // 0x18042f995: add rsi, rdx
    rsi = v23023;

    // 0x18042f998: imul rsi, r14
    rsi = v23025;

    // 0x18042f9ac: imul rdi, r8
    rdi = t311;

    // 0x18042f9b0: sub rdx, rdi
    rdx = t312;

    // 0x18042f9b3: mov r8, r10
    r8 = v22769;

    // 0x18042f9ba: sub rdx, r8
    rdx = v23059;

    // 0x18042f9bd: mov r10, r8
    r10 = v23069;

    // 0x18042f9ca: add r8, rdx
    r8 = t313;

    // 0x18042f9cd: imul r8, r15
    r8 = v23085;

    // 0x18042f9d1: add rcx, r9
    rcx = v22882;

    // 0x18042f9d7: add rcx, rdi
    rcx = t314;

    // 0x18042f9da: add rcx, r10
    rcx = v23113;

    // 0x18042f9dd: add rcx, r8
    rcx = t315;

    // 0x18042f9e0: add rcx, rax
    rcx = t316;

    // 0x18042f9e3: add rcx, r11
    rcx = t317;

    // 0x18042f9ed: pop rbp
    rbp = v4369;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v22943;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v22992;

    // 0x180390c4e: mov rsp, r12
    rsp = v22473;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t318;
    zmm0 = t319;
    zmm0 = t320;
    zmm0 = t321;
    zmm0 = t322;
    zmm0 = t323;
    zmm0 = t324;
    zmm0 = t325;
    zmm0 = t326;
    zmm0 = t327;
    zmm0 = t328;
    zmm0 = t329;

    // 0x180390c85: mov r12, rsp
    r12 = v23975;

    // 0x180aadfb7: mov rax, qword ptr [r12]
    rax = v22475;

    // 0x180aadfc5: add rcx, rax
    rcx = t330;

    // 0x180aadfd6: add rdx, rax
    rdx = t331;

    // 0x180aadfe1: add rcx, qword ptr [r12 + 0x50]
    rcx = t332;

    // 0x180aadff0: add rax, rcx
    rax = t333;

    // 0x181280c10: mov rbp, rsp
    rbp = v24067;

    // 0x181280c13: sub rsp, 0x128
    rsp = 0x7fff001fef98;

    // 0x181280c1a: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v24028;

    // 0x181280c2c: xor rax, rdi
    rax = t334;

    // 0x181280c4f: seta sil
    rsi = t335;

    // 0x181280c57: add rax, qword ptr [r12 + 0xf0]
    rax = t336;

    // 0x181280c5f: mov r10, qword ptr [r12 + 8]
    r10 = v22488;

    // 0x181280c68: sub rcx, rax
    rcx = t337;

    // 0x181280c75: add r15, rcx
    r15 = t338;

    // 0x181280c78: imul r15, rsi
    r15 = t339;

    // 0x181280c7c: add r15, rax
    r15 = t340;

    // 0x181280c7f: mov eax, edi
    rax = t341;

    // 0x181280c81: xor al, 0x13
    rax = t342;

    // 0x181280c83: add al, 0x67
    rax = t343;

    // 0x181280c98: seta r14b
    r14 = t344;

    // 0x181280ca6: mov rsi, r10
    rsi = v24152;

    // 0x181280ca9: xor rsi, rdx
    rsi = t345;

    // 0x181280cac: imul rsi, rdx
    rsi = t346;

    // 0x181280cb0: mov rcx, rsi
    rcx = v24238;

    // 0x181280cb3: shr rcx, 0x3c
    rcx = t347;

    // 0x181280cb7: mov rax, rsi
    rax = v24238;

    // 0x181280cba: shr rax, 0x20
    rax = t348;

    // 0x181280cbe: shr rax, cl
    rax = t349;

    // 0x181280cc1: movabs r8, 0x538dd98ba4a2ae23
    r8 = 0x538dd98ba4a2ae23;

    // 0x181280ccb: mov r9, r10
    r9 = v24152;

    // 0x181280cce: xor r9, r8
    r9 = t350;

    // 0x181280cd1: imul r9, r8
    r9 = t351;

    // 0x181280cd5: mov rcx, r9
    rcx = v24278;

    // 0x181280cd8: shr rcx, 0x3c
    rcx = t352;

    // 0x181280cdc: mov r11, r9
    r11 = v24278;

    // 0x181280cdf: shr r11, 0x20
    r11 = t353;

    // 0x181280ce3: shr r11, cl
    r11 = t354;

    // 0x181280ce6: xor rax, rsi
    rax = t355;

    // 0x181280ce9: imul rax, rdx
    rax = t356;

    // 0x181280ced: xor r11, r9
    r11 = t357;

    // 0x181280cf0: imul r11, r8
    r11 = t358;

    // 0x181280cf4: xor rax, r11
    rax = t359;

    // 0x181280d01: xor rcx, rax
    rcx = t360;

    // 0x181280d08: movabs rax, 0x8eaa319a95a52b59
    rax = 0x8eaa319a95a52b59;

    // 0x181280d12: mov rdx, r10
    rdx = v24152;

    // 0x1803d8e24: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x8e;
    *(uint64_t*)0x7fff001fee38 = 0x1803d8e29;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t361;
    *(uint8_t*)0x7fff001fee4e = t362;
    *(uint8_t*)0x7fff001fee4d = t363;
    *(uint8_t*)0x7fff001fee4c = t364;
    *(uint8_t*)0x7fff001fee4b = t365;
    *(uint8_t*)0x7fff001fee4a = t366;
    *(uint8_t*)0x7fff001fee49 = t367;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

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
    *(uint8_t*)0x7fff001fee7f = t368;
    *(uint8_t*)0x7fff001fee7e = t369;
    *(uint8_t*)0x7fff001fee7d = t370;
    *(uint8_t*)0x7fff001fee7c = t371;
    *(uint8_t*)0x7fff001fee7b = t372;
    *(uint8_t*)0x7fff001fee7a = t373;
    *(uint8_t*)0x7fff001fee79 = t374;
    *(uint64_t*)0x7fff001fee78 = v2050;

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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t375;
    *(uint8_t*)0x7fff001fee26 = t376;
    *(uint8_t*)0x7fff001fee25 = t377;
    *(uint8_t*)0x7fff001fee24 = t378;
    *(uint8_t*)0x7fff001fee23 = t379;
    *(uint8_t*)0x7fff001fee22 = t380;
    *(uint8_t*)0x7fff001fee21 = t381;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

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
    *(uint8_t*)0x7fff001feebf = t382;
    *(uint8_t*)0x7fff001feebe = t383;
    *(uint8_t*)0x7fff001feebd = t384;
    *(uint8_t*)0x7fff001feebc = t385;
    *(uint8_t*)0x7fff001feebb = t386;
    *(uint8_t*)0x7fff001feeba = t387;
    *(uint8_t*)0x7fff001feeb9 = t388;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t389;
    *(uint8_t*)0x7fff001feec6 = t390;
    *(uint8_t*)0x7fff001feec5 = t391;
    *(uint8_t*)0x7fff001feec4 = t392;
    *(uint8_t*)0x7fff001feec3 = t393;
    *(uint8_t*)0x7fff001feec2 = t394;
    *(uint8_t*)0x7fff001feec1 = t395;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t396;
    *(uint8_t*)0x7fff001feee6 = t397;
    *(uint8_t*)0x7fff001feee5 = t398;
    *(uint8_t*)0x7fff001feee4 = t399;
    *(uint8_t*)0x7fff001feee3 = t400;
    *(uint8_t*)0x7fff001feee2 = t401;
    *(uint8_t*)0x7fff001feee1 = t402;
    *(uint64_t*)0x7fff001feee0 = v2055;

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
    *(uint8_t*)0x7fff001feeff = t403;
    *(uint8_t*)0x7fff001feefe = t404;
    *(uint8_t*)0x7fff001feefd = t405;
    *(uint8_t*)0x7fff001feefc = t406;
    *(uint8_t*)0x7fff001feefb = t407;
    *(uint8_t*)0x7fff001feefa = t408;
    *(uint8_t*)0x7fff001feef9 = t409;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t410;
    *(uint8_t*)0x7fff001fef0e = t411;
    *(uint8_t*)0x7fff001fef0d = t412;
    *(uint8_t*)0x7fff001fef0c = t413;
    *(uint8_t*)0x7fff001fef0b = t414;
    *(uint8_t*)0x7fff001fef0a = t415;
    *(uint8_t*)0x7fff001fef09 = t416;
    *(uint64_t*)0x7fff001fef08 = v2051;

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
    *(uint8_t*)0x7fff001fef37 = t417;
    *(uint8_t*)0x7fff001fef36 = t418;
    *(uint8_t*)0x7fff001fef35 = t419;
    *(uint8_t*)0x7fff001fef34 = t420;
    *(uint8_t*)0x7fff001fef33 = t421;
    *(uint8_t*)0x7fff001fef32 = t422;
    *(uint8_t*)0x7fff001fef31 = t423;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t424;
    *(uint8_t*)0x7fff001fef66 = t425;
    *(uint8_t*)0x7fff001fef65 = t426;
    *(uint8_t*)0x7fff001fef64 = t427;
    *(uint8_t*)0x7fff001fef63 = t428;
    *(uint8_t*)0x7fff001fef62 = t429;
    *(uint8_t*)0x7fff001fef61 = t430;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t431;
    *(uint8_t*)0x7fff001fef7e = t432;
    *(uint8_t*)0x7fff001fef7d = t433;
    *(uint8_t*)0x7fff001fef7c = t434;
    *(uint8_t*)0x7fff001fef7b = t435;
    *(uint8_t*)0x7fff001fef7a = t436;
    *(uint8_t*)0x7fff001fef79 = t437;
    *(uint64_t*)0x7fff001fef78 = v2053;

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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t438;
    *(uint8_t*)0x7fff001fefbe = t439;
    *(uint8_t*)0x7fff001fefbd = t440;
    *(uint8_t*)0x7fff001fefbc = t441;
    *(uint8_t*)0x7fff001fefbb = t442;
    *(uint8_t*)0x7fff001fefba = t443;
    *(uint8_t*)0x7fff001fefb9 = t444;
    *(uint64_t*)0x7fff001fefb8 = v2057;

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

    // 0x1803d8e33: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181376d66: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181376d74: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x181376d86: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x181376d98: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x181376dad: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x180ac97ad: push rbp
    *(uint8_t*)0x7fff001fee37 = t438;
    *(uint8_t*)0x7fff001fee36 = t439;
    *(uint8_t*)0x7fff001fee35 = t440;
    *(uint8_t*)0x7fff001fee34 = t441;
    *(uint8_t*)0x7fff001fee33 = t442;
    *(uint8_t*)0x7fff001fee32 = t443;
    *(uint8_t*)0x7fff001fee31 = t444;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ac9876: mov qword ptr [rsp + 0x18], r11
    *(uint64_t*)0x7fff001fee28 = v2837;

    // 0x180ac98f6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x604b2ca0e01abd4e;

    // 0x180ac990e: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x89de7c0b9b9066bb;

    // 0x180ac9921: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x89de7c0b9b9066bc;

    // 0x180ac9930: mov qword ptr [rsp + 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3245;

    // 0x180ac9a21: mov qword ptr [rsp + 8], rdx
    *(uint64_t*)0x7fff001fee18 = v3514;

    // 0x180ac9a40: cmp r13, rax
    *(bytes<0>*)<sym> = 0x3a493473108eb2a9;

    // 0x180ac9a8a: mov qword ptr [rsp], rdx
    *(uint64_t*)0x7fff001fee10 = v3633;

    // 0x180ac9b4b: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fee40 = v3719;

    // 0x180ac9b4f: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t445;
    *(uint8_t*)0x7fff001feec6 = t446;
    *(uint8_t*)0x7fff001feec5 = t447;
    *(uint8_t*)0x7fff001feec4 = t448;
    *(uint8_t*)0x7fff001feec3 = t449;
    *(uint8_t*)0x7fff001feec2 = t450;
    *(uint8_t*)0x7fff001feec1 = t451;
    *(uint64_t*)0x7fff001feec0 = v3831;

    // 0x180ac9ba3: mov qword ptr [r12 + 0x88], rax
    *(uint64_t*)0x7fff001feec8 = v3936;

    // 0x180ac9bf0: mov qword ptr [r12 + 0xf8], rdx
    *(uint64_t*)0x7fff001fef38 = v3999;

    // 0x180ac9c22: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t452;
    *(uint8_t*)0x7fff001fef66 = t453;
    *(uint8_t*)0x7fff001fef65 = t454;
    *(uint8_t*)0x7fff001fef64 = t455;
    *(uint8_t*)0x7fff001fef63 = t456;
    *(uint8_t*)0x7fff001fef62 = t457;
    *(uint8_t*)0x7fff001fef61 = t458;
    *(uint64_t*)0x7fff001fef60 = v4043;

    // 0x180ac9c62: mov qword ptr [r12 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v4106;

    // 0x180ac9ca9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v4189;

    // 0x180ac9ccf: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v4224;

    // 0x180ac9ce8: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v4249;

    // 0x180ac9d06: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0xa2;
    *(uint8_t*)0x7fff001feff6 = 0x8e;
    *(uint8_t*)0x7fff001feff5 = 0x56;
    *(uint8_t*)0x7fff001feff4 = 0xee;
    *(uint8_t*)0x7fff001feff3 = 0x95;
    *(uint8_t*)0x7fff001feff2 = 0x67;
    *(uint8_t*)0x7fff001feff1 = 0xc3;
    *(uint64_t*)0x7fff001feff0 = v4282;

    // 0x18042c34a: push rbp
    *(uint8_t*)0x7fff001fee37 = t459;
    *(uint8_t*)0x7fff001fee36 = t460;
    *(uint8_t*)0x7fff001fee35 = t461;
    *(uint8_t*)0x7fff001fee34 = t462;
    *(uint8_t*)0x7fff001fee33 = t463;
    *(uint8_t*)0x7fff001fee32 = t464;
    *(uint8_t*)0x7fff001fee31 = t465;
    *(uint64_t*)0x7fff001fee30 = v4369;

    // 0x18042c355: mov qword ptr [rbp - 0x280], r12
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x7f;
    *(uint8_t*)0x7fff001febb4 = 0xff;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x1f;
    *(uint8_t*)0x7fff001febb1 = 0xee;
    *(uint64_t*)0x7fff001febb0 = v2673;

    // 0x18042c36c: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t466;
    *(uint8_t*)0x7fff001fed66 = t467;
    *(uint8_t*)0x7fff001fed65 = t468;
    *(uint8_t*)0x7fff001fed64 = t469;
    *(uint8_t*)0x7fff001fed63 = t470;
    *(uint8_t*)0x7fff001fed62 = t471;
    *(uint8_t*)0x7fff001fed61 = t472;
    *(uint64_t*)0x7fff001fed60 = v4409;

    // 0x18042c38a: mov r12d, edx
    *(bytes<0>*)<sym> = t473;

    // 0x18042c38d: and r12d, edi
    *(bytes<0>*)<sym> = t474;

    // 0x18042c393: add esi, edx
    *(bytes<0>*)<sym> = t475;

    // 0x18042c395: mov r8d, eax
    *(bytes<0>*)<sym> = t476;

    // 0x18042c398: and r8d, edi
    *(bytes<0>*)<sym> = t477;

    // 0x18042c39b: and esi, edi
    *(bytes<0>*)<sym> = t478;

    // 0x18042c39d: lea ecx, [rdx + rax]
    *(bytes<0>*)<sym> = t479;

    // 0x18042c3a0: add ecx, -0x24
    *(bytes<0>*)<sym> = t480;

    // 0x18042c3a9: and ecx, edi
    *(bytes<0>*)<sym> = t481;

    // 0x18042c3b1: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t482;
    *(uint8_t*)0x7fff001fed76 = t483;
    *(uint8_t*)0x7fff001fed75 = t484;
    *(uint8_t*)0x7fff001fed74 = t485;
    *(uint8_t*)0x7fff001fed73 = t486;
    *(uint8_t*)0x7fff001fed72 = t487;
    *(uint8_t*)0x7fff001fed71 = t488;
    *(uint64_t*)0x7fff001fed70 = v4487;

    // 0x18042c3bc: mov ebx, edx
    *(bytes<0>*)<sym> = t489;

    // 0x18042c3be: and ebx, edi
    *(bytes<0>*)<sym> = t490;

    // 0x18042c3ca: mov eax, r9d
    *(bytes<0>*)<sym> = t491;

    // 0x18042c3cd: mov qword ptr [rbp - 0x198], r9
    *(uint8_t*)0x7fff001fec9f = t492;
    *(uint8_t*)0x7fff001fec9e = t493;
    *(uint8_t*)0x7fff001fec9d = t494;
    *(uint8_t*)0x7fff001fec9c = t495;
    *(uint8_t*)0x7fff001fec9b = t496;
    *(uint8_t*)0x7fff001fec9a = t497;
    *(uint8_t*)0x7fff001fec99 = t498;
    *(uint64_t*)0x7fff001fec98 = v4536;

    // 0x18042c3d4: and eax, edi
    *(bytes<0>*)<sym> = t499;

    // 0x18042c3d6: mov dword ptr [rbp - 0x20], eax
    *(uint8_t*)0x7fff001fee13 = t500;
    *(uint8_t*)0x7fff001fee12 = t501;
    *(uint8_t*)0x7fff001fee11 = t502;
    *(uint32_t*)0x7fff001fee10 = v4557;

    // 0x18042c3e0: cmp r8d, esi
    *(bytes<0>*)<sym> = t503;

    // 0x18042c3e7: add r9d, edi
    *(bytes<0>*)<sym> = t504;

    // 0x18042c3ea: add edx, r9d
    *(bytes<0>*)<sym> = t505;

    // 0x18042c3f0: and r11d, eax
    *(bytes<0>*)<sym> = t506;

    // 0x18042c3f5: cmp ecx, 0xffffdc
    *(bytes<0>*)<sym> = t507;

    // 0x18042c3ff: lea r10d, [rsi + rdx]
    *(bytes<0>*)<sym> = t508;

    // 0x18042c403: dec r10d
    *(bytes<0>*)<sym> = t509;

    // 0x18042c41d: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t510;
    *(uint8_t*)0x7fff001fed6e = t511;
    *(uint8_t*)0x7fff001fed6d = t512;
    *(uint8_t*)0x7fff001fed6c = t513;
    *(uint8_t*)0x7fff001fed6b = t514;
    *(uint8_t*)0x7fff001fed6a = t515;
    *(uint8_t*)0x7fff001fed69 = t516;
    *(uint64_t*)0x7fff001fed68 = v4534;

    // 0x18042c42b: cmp ebx, r11d
    *(bytes<0>*)<sym> = t517;

    // 0x18042c434: test r9d, 0xffffff
    *(bytes<0>*)<sym> = t518;

    // 0x18042c43e: and ebx, edi
    *(bytes<0>*)<sym> = t519;

    // 0x18042c440: or ebx, r14d
    *(bytes<0>*)<sym> = t520;

    // 0x18042c443: not r10d
    *(bytes<0>*)<sym> = t521;

    // 0x18042c448: test r10d, 0xffffff
    *(bytes<0>*)<sym> = t522;

    // 0x18042c44f: lea edx, [rsi + rdx]
    *(bytes<0>*)<sym> = t508;

    // 0x18042c459: test edx, 0xffffff
    *(bytes<0>*)<sym> = t523;

    // 0x18042c463: and r9d, esi
    *(bytes<0>*)<sym> = t524;

    // 0x18042c466: or r9d, edi
    *(bytes<0>*)<sym> = t525;

    // 0x18042c469: add r8d, r13d
    *(bytes<0>*)<sym> = t526;

    // 0x18042c46c: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = t527;
    *(uint8_t*)0x7fff001fedc6 = t528;
    *(uint8_t*)0x7fff001fedc5 = t529;
    *(uint8_t*)0x7fff001fedc4 = t530;
    *(uint8_t*)0x7fff001fedc3 = t531;
    *(uint8_t*)0x7fff001fedc2 = t532;
    *(uint8_t*)0x7fff001fedc1 = t533;
    *(uint64_t*)0x7fff001fedc0 = v4687;

    // 0x18042c470: add r8d, ebx
    *(bytes<0>*)<sym> = t534;

    // 0x18042c473: lea edx, [r9 + r8]
    *(bytes<0>*)<sym> = t535;

    // 0x18042c477: dec edx
    *(bytes<0>*)<sym> = t536;

    // 0x18042c48d: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t537;
    *(uint8_t*)0x7fff001fed96 = t538;
    *(uint8_t*)0x7fff001fed95 = t539;
    *(uint8_t*)0x7fff001fed94 = t540;
    *(uint8_t*)0x7fff001fed93 = t541;
    *(uint8_t*)0x7fff001fed92 = t542;
    *(uint8_t*)0x7fff001fed91 = t543;
    *(uint64_t*)0x7fff001fed90 = v4853;

    // 0x18042c4aa: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x51a560b0aa1acaf9;

    // 0x18042c4b1: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v4892;

    // 0x18042c4bf: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x51a560b0aa1acafa;

    // 0x18042c4c2: mov qword ptr [rbp - 0x1b8], r15
    *(uint8_t*)0x7fff001fec7f = 0xe3;
    *(uint8_t*)0x7fff001fec7e = 0x59;
    *(uint8_t*)0x7fff001fec7d = 0x70;
    *(uint8_t*)0x7fff001fec7c = 0xfa;
    *(uint8_t*)0x7fff001fec7b = 0x2b;
    *(uint8_t*)0x7fff001fec7a = 0x46;
    *(uint8_t*)0x7fff001fec79 = 0xbe;
    *(uint64_t*)0x7fff001fec78 = v4873;

    // 0x18042c4e6: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t544;
    *(uint8_t*)0x7fff001fee1e = t545;
    *(uint8_t*)0x7fff001fee1d = t546;
    *(uint8_t*)0x7fff001fee1c = t547;
    *(uint8_t*)0x7fff001fee1b = t548;
    *(uint8_t*)0x7fff001fee1a = t549;
    *(uint8_t*)0x7fff001fee19 = t550;
    *(uint64_t*)0x7fff001fee18 = v4944;

    // 0x18042c4ed: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v4928;

    // 0x18042c4fb: lea r8d, [rdx + rax]
    *(bytes<0>*)<sym> = t551;

    // 0x18042c504: and r8d, ebx
    *(bytes<0>*)<sym> = t552;

    // 0x18042c50d: mov qword ptr [rbp - 0x208], rdx
    *(uint8_t*)0x7fff001fec2f = t553;
    *(uint8_t*)0x7fff001fec2e = t554;
    *(uint8_t*)0x7fff001fec2d = t555;
    *(uint8_t*)0x7fff001fec2c = t556;
    *(uint8_t*)0x7fff001fec2b = t557;
    *(uint8_t*)0x7fff001fec2a = t558;
    *(uint8_t*)0x7fff001fec29 = t559;
    *(uint64_t*)0x7fff001fec28 = v4972;

    // 0x18042c51a: cmp r12d, r8d
    *(bytes<0>*)<sym> = t560;

    // 0x18042c520: add esi, edx
    *(bytes<0>*)<sym> = t561;

    // 0x18042c529: lea ecx, [rsi + rax]
    *(bytes<0>*)<sym> = t562;

    // 0x18042c535: and edi, ebx
    *(bytes<0>*)<sym> = t563;

    // 0x18042c53e: add ecx, r13d
    *(bytes<0>*)<sym> = t564;

    // 0x18042c543: cmp dword ptr [rbp - 0x20], edi
    *(bytes<0>*)<sym> = t565;

    // 0x18042c54b: test esi, 0xffffff
    *(bytes<0>*)<sym> = t566;

    // 0x18042c554: and eax, edx
    *(bytes<0>*)<sym> = t567;

    // 0x18042c556: or eax, ebx
    *(bytes<0>*)<sym> = t568;

    // 0x18042c558: add eax, ecx
    *(bytes<0>*)<sym> = t569;

    // 0x18042c56e: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t570;
    *(uint8_t*)0x7fff001fed2e = t571;
    *(uint8_t*)0x7fff001fed2d = t572;
    *(uint8_t*)0x7fff001fed2c = t573;
    *(uint8_t*)0x7fff001fed2b = t574;
    *(uint8_t*)0x7fff001fed2a = t575;
    *(uint8_t*)0x7fff001fed29 = t576;
    *(uint64_t*)0x7fff001fed28 = v5156;

    // 0x18042c57c: mov qword ptr [rbp - 0x180], r10
    *(uint8_t*)0x7fff001fecb7 = t577;
    *(uint8_t*)0x7fff001fecb6 = t578;
    *(uint8_t*)0x7fff001fecb5 = t579;
    *(uint8_t*)0x7fff001fecb4 = t580;
    *(uint8_t*)0x7fff001fecb3 = t581;
    *(uint8_t*)0x7fff001fecb2 = t582;
    *(uint8_t*)0x7fff001fecb1 = t583;
    *(uint64_t*)0x7fff001fecb0 = v5182;

    // 0x18042c58a: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5197;

    // 0x18042c59f: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v5219;

    // 0x18042c5b6: mov qword ptr [rbp - 0x278], rax
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v5262;

    // 0x18042c5e2: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v5303;

    // 0x18042c5ef: cmp al, 7
    *(bytes<0>*)<sym> = 0xff;

    // 0x18042c5f4: cmp dl, sil
    *(bytes<0>*)<sym> = 0x7;

    // 0x18042c5fd: cmp dl, al
    *(bytes<0>*)<sym> = 0x1;

    // 0x18042c618: cmp dil, 3
    *(bytes<0>*)<sym> = 0x1;

    // 0x18042c61f: test sil, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x18042c62c: cmp r8b, dil
    *(bytes<0>*)<sym> = 0xfc;

    // 0x18042c632: cmp al, 0xfd
    *(bytes<0>*)<sym> = 0x4;

    // 0x18042c68f: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v5578;

    // 0x18042c6af: cmp dx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042c6b9: cmp di, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042c6dd: mov qword ptr [rbp - 0x270], r11
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v5642;

    // 0x18042c6fc: mov dword ptr [rbp - 0x130], r11d
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x18042c70c: cmp bx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042c71a: test r14d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042c72d: cmp r10w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042c73c: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042c7bb: mov qword ptr [rbp - 0x200], rdx
    *(uint64_t*)0x7fff001fec30 = v6101;

    // 0x18042c815: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042c834: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v6269;

    // 0x18042c84a: mov dword ptr [rbp - 0x1e8], eax
    *(uint32_t*)0x7fff001fec48 = 0x54a;

    // 0x18042c86b: mov dword ptr [rbp - 0x1f0], ecx
    *(uint32_t*)0x7fff001fec40 = 0xa0;

    // 0x18042c874: mov dword ptr [rbp - 0x1f8], eax
    *(uint32_t*)0x7fff001fec38 = 0xa0;

    // 0x18042c87d: cmp r8w, dx
    *(bytes<0>*)<sym> = 0x300;

    // 0x18042c8ac: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v6437;

    // 0x18042c8cd: mov dword ptr [rbp - 0xa8], r13d
    *(uint32_t*)0x7fff001fed88 = 0x2ee;

    // 0x18042c90e: cmp dword ptr [rbp - 0xf0], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042c924: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042c93d: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042c946: test r9d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042c975: cmp word ptr [rbp - 0x1f8], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042c983: cmp di, ax
    *(bytes<0>*)<sym> = 0x3;

    // 0x18042c9ae: cmp bx, word ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = 0x200;

    // 0x18042c9bd: cmp bx, ax
    *(bytes<0>*)<sym> = 0xffa4;

    // 0x18042ca0a: mov dword ptr [rbp - 0x100], r12d
    *(uint32_t*)0x7fff001fed30 = 0x6;

    // 0x18042ca5f: cmp word ptr [rbp - 0x10], di
    *(bytes<0>*)<sym> = 0xfb15;

    // 0x18042ca66: cmp r15w, di
    *(bytes<0>*)<sym> = 0xfe2e;

    // 0x18042ca74: mov dword ptr [rbp - 0x170], r10d
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x18042cae8: cmp r8w, dx
    *(bytes<0>*)<sym> = 0xfafe;

    // 0x18042caf6: mov dword ptr [rbp - 0x178], r8d
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x18042cb06: mov dword ptr [rbp - 0xf8], r8d
    *(uint32_t*)0x7fff001fed38 = 0x59e;

    // 0x18042cb10: cmp r9w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042cb18: mov dword ptr [rbp - 0xf0], r8d
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x18042cb40: cmp r13w, ax
    *(bytes<0>*)<sym> = 0x8;

    // 0x18042cb6d: cmp word ptr [rbp - 0xa8], r12w
    *(bytes<0>*)<sym> = 0xfffa;

    // 0x18042cb7f: cmp r10w, r12w
    *(bytes<0>*)<sym> = 0xfff4;

    // 0x18042cc0d: cmp dword ptr [rbp - 0xf8], 0x2b6
    *(bytes<0>*)<sym> = 0x2e8;

    // 0x18042cc28: cmp r11w, di
    *(bytes<0>*)<sym> = 0xfd18;

    // 0x18042cc40: cmp dx, r15w
    *(bytes<0>*)<sym> = 0xe;

    // 0x18042cc69: cmp r10w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042cc77: test ebx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042cd25: cmp r14w, r11w
    *(bytes<0>*)<sym> = 0xfce5;

    // 0x18042cd3f: mov dword ptr [rbp - 0x264], r12d
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0xcf;
    *(uint8_t*)0x7fff001febcd = 0xd0;
    *(uint8_t*)0x7fff001febcc = 0x4b;
    *(uint32_t*)0x7fff001febcc = 0xcfd04b;

    // 0x18042cd74: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0x3a6000;

    // 0x18042cd7a: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x9f0000;

    // 0x18042cd7f: cmp r11w, r10w
    *(bytes<0>*)<sym> = 0xfb00;

    // 0x18042cd9c: mov qword ptr [rbp - 0x388], rcx
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0xee;
    *(uint8_t*)0x7fff001feaaa = 0xcf;
    *(uint8_t*)0x7fff001feaa9 = 0xd0;
    *(uint64_t*)0x7fff001feaa8 = v8305;

    // 0x18042cdb4: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x48;
    *(uint8_t*)0x7fff001fecbe = 0x89;
    *(uint8_t*)0x7fff001fecbd = 0xb1;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint8_t*)0x7fff001fecbb = 0x20;
    *(uint8_t*)0x7fff001fecba = 0x6;
    *(uint8_t*)0x7fff001fecb9 = 0x82;
    *(uint64_t*)0x7fff001fecb8 = v8336;

    // 0x18042cdbf: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x1;
    *(uint8_t*)0x7fff001fec33 = 0x7f;
    *(uint8_t*)0x7fff001fec32 = 0xff;
    *(uint8_t*)0x7fff001fec31 = 0xb6;
    *(uint64_t*)0x7fff001fec30 = v8349;

    // 0x18042cdca: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t584;
    *(uint8_t*)0x7fff001fed5e = t585;
    *(uint8_t*)0x7fff001fed5d = t586;
    *(uint8_t*)0x7fff001fed5c = t587;
    *(uint8_t*)0x7fff001fed5b = t588;
    *(uint8_t*)0x7fff001fed5a = t589;
    *(uint8_t*)0x7fff001fed59 = t590;
    *(uint64_t*)0x7fff001fed58 = v8362;

    // 0x18042cdd8: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t591;
    *(uint8_t*)0x7fff001fedce = t592;
    *(uint8_t*)0x7fff001fedcd = t593;
    *(uint8_t*)0x7fff001fedcc = t594;
    *(uint8_t*)0x7fff001fedcb = t595;
    *(uint8_t*)0x7fff001fedca = t596;
    *(uint8_t*)0x7fff001fedc9 = t597;
    *(uint64_t*)0x7fff001fedc8 = v8375;

    // 0x18042cde3: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v8388;

    // 0x18042cdf1: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t598;
    *(uint8_t*)0x7fff001fedfe = t599;
    *(uint8_t*)0x7fff001fedfd = t600;
    *(uint8_t*)0x7fff001fedfc = t601;
    *(uint8_t*)0x7fff001fedfb = t602;
    *(uint8_t*)0x7fff001fedfa = t603;
    *(uint8_t*)0x7fff001fedf9 = t604;
    *(uint64_t*)0x7fff001fedf8 = v8401;

    // 0x18042cdfc: mov qword ptr [rbp - 0x368], rdx
    *(uint8_t*)0x7fff001feacf = t605;
    *(uint8_t*)0x7fff001feace = t606;
    *(uint8_t*)0x7fff001feacd = t607;
    *(uint8_t*)0x7fff001feacc = t608;
    *(uint8_t*)0x7fff001feacb = t609;
    *(uint8_t*)0x7fff001feaca = t610;
    *(uint8_t*)0x7fff001feac9 = t611;
    *(uint64_t*)0x7fff001feac8 = v8414;

    // 0x18042ce0a: mov qword ptr [rbp - 0x370], rdx
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x60;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x4;
    *(uint64_t*)0x7fff001feac0 = v8427;

    // 0x18042ce18: mov qword ptr [rbp - 0x378], rdx
    *(uint8_t*)0x7fff001feabf = t612;
    *(uint8_t*)0x7fff001feabe = t613;
    *(uint8_t*)0x7fff001feabd = t614;
    *(uint8_t*)0x7fff001feabc = t615;
    *(uint8_t*)0x7fff001feabb = t616;
    *(uint8_t*)0x7fff001feaba = t617;
    *(uint8_t*)0x7fff001feab9 = t618;
    *(uint64_t*)0x7fff001feab8 = v8440;

    // 0x18042ce26: mov qword ptr [rbp - 0x380], rdx
    *(uint8_t*)0x7fff001feab7 = t619;
    *(uint8_t*)0x7fff001feab6 = t620;
    *(uint8_t*)0x7fff001feab5 = t621;
    *(uint8_t*)0x7fff001feab4 = t622;
    *(uint8_t*)0x7fff001feab3 = t623;
    *(uint8_t*)0x7fff001feab2 = t624;
    *(uint8_t*)0x7fff001feab1 = t625;
    *(uint64_t*)0x7fff001feab0 = v8453;

    // 0x18042ce34: mov qword ptr [rbp - 0x390], rdx
    *(uint8_t*)0x7fff001feaa7 = t626;
    *(uint8_t*)0x7fff001feaa6 = t627;
    *(uint8_t*)0x7fff001feaa5 = t628;
    *(uint8_t*)0x7fff001feaa4 = t629;
    *(uint8_t*)0x7fff001feaa3 = t630;
    *(uint8_t*)0x7fff001feaa2 = t631;
    *(uint8_t*)0x7fff001feaa1 = t632;
    *(uint64_t*)0x7fff001feaa0 = v8466;

    // 0x18042ce42: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v8479;

    // 0x18042ce70: mov dword ptr [rbp - 0x260], edi
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x3;
    *(uint8_t*)0x7fff001febd0 = 0xb8;
    *(uint32_t*)0x7fff001febd0 = 0x3b8;

    // 0x18042ce9b: cmp r11b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042cea6: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042ced4: cmp r10b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042cede: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042ceec: cmp r15b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042cef8: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042cf25: mov byte ptr [rcx + rax], sil
    *(uint8_t*)0x7fff001fec20 = 0x4b;

    // 0x18042cf2e: mov dword ptr [rbp - 0x25c], eax
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x4b;
    *(uint32_t*)0x7fff001febd4 = 0x4b;

    // 0x18042cf48: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xa02338b8973f964;

    // 0x18042cf97: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v8932;

    // 0x18042cfbb: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v8970;

    // 0x18042cfdf: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v9008;

    // 0x18042d000: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v9046;

    // 0x18042d0fa: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t633;
    *(uint8_t*)0x7fff001fee26 = t634;
    *(uint8_t*)0x7fff001fee25 = t635;
    *(uint8_t*)0x7fff001fee24 = t636;
    *(uint8_t*)0x7fff001fee23 = t637;
    *(uint8_t*)0x7fff001fee22 = t638;
    *(uint8_t*)0x7fff001fee21 = t639;
    *(uint64_t*)0x7fff001fee20 = v9304;

    // 0x18042d179: mov qword ptr [rbp - 0x160], r13
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v8880;

    // 0x18042d18f: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v9472;

    // 0x18042d19e: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v9489;

    // 0x18042d1aa: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v9506;

    // 0x18042d1b2: mov qword ptr [rbp - 0x100], r15
    *(uint64_t*)0x7fff001fed30 = v9521;

    // 0x18042d1bd: mov qword ptr [rbp - 0xf8], r12
    *(uint64_t*)0x7fff001fed38 = v9536;

    // 0x18042d1c8: mov qword ptr [rbp - 0xf0], rbx
    *(uint64_t*)0x7fff001fed40 = v9551;

    // 0x18042d1d3: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9566;

    // 0x18042d1de: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v9581;

    // 0x18042d1ec: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t640;
    *(uint8_t*)0x7fff001fee26 = t641;
    *(uint8_t*)0x7fff001fee25 = t642;
    *(uint8_t*)0x7fff001fee24 = t643;
    *(uint8_t*)0x7fff001fee23 = t644;
    *(uint8_t*)0x7fff001fee22 = t645;
    *(uint8_t*)0x7fff001fee21 = t646;
    *(uint64_t*)0x7fff001fee20 = v9598;

    // 0x18042d203: mov qword ptr [rbp - 0x360], rcx
    *(uint8_t*)0x7fff001fead7 = t647;
    *(uint8_t*)0x7fff001fead6 = t648;
    *(uint8_t*)0x7fff001fead5 = t649;
    *(uint8_t*)0x7fff001fead4 = t650;
    *(uint8_t*)0x7fff001fead3 = t651;
    *(uint8_t*)0x7fff001fead2 = t652;
    *(uint8_t*)0x7fff001fead1 = t653;
    *(uint64_t*)0x7fff001fead0 = v9633;

    // 0x18042d241: mov qword ptr [r14 + rax], rcx
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint64_t*)0x7fff001ff048 = v9695;

    // 0x18042d25c: mov qword ptr [rbp - 0x358], rax
    *(uint8_t*)0x7fff001feadf = t654;
    *(uint8_t*)0x7fff001feade = t655;
    *(uint8_t*)0x7fff001feadd = t656;
    *(uint8_t*)0x7fff001feadc = t657;
    *(uint8_t*)0x7fff001feadb = t658;
    *(uint8_t*)0x7fff001feada = t659;
    *(uint8_t*)0x7fff001fead9 = t660;
    *(uint64_t*)0x7fff001fead8 = v9728;

    // 0x18042d26b: and eax, r9d
    *(bytes<0>*)<sym> = t661;

    // 0x18042d26e: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t662;
    *(uint8_t*)0x7fff001fecc6 = t663;
    *(uint8_t*)0x7fff001fecc5 = t664;
    *(uint8_t*)0x7fff001fecc4 = t665;
    *(uint8_t*)0x7fff001fecc3 = t666;
    *(uint8_t*)0x7fff001fecc2 = t667;
    *(uint8_t*)0x7fff001fecc1 = t668;
    *(uint64_t*)0x7fff001fecc0 = v9751;

    // 0x18042d2bf: mov qword ptr [rbp - 0x350], r9
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v9781;

    // 0x18042d2cc: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042d2f4: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042d2fd: test edi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042d3f4: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v10232;

    // 0x18042d415: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v10286;

    // 0x18042d461: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0xc5;
    *(uint8_t*)0x7fff001fec56 = 0x31;
    *(uint8_t*)0x7fff001fec55 = 0xc6;
    *(uint8_t*)0x7fff001fec54 = 0x56;
    *(uint64_t*)0x7fff001fec50 = v10375;

    // 0x18042d472: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v10397;

    // 0x18042d572: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v10666;

    // 0x18042d5c3: cmp r14, rcx
    *(bytes<0>*)<sym> = t669;

    // 0x18042d5d0: movzx ecx, sil
    *(bytes<0>*)<sym> = t670;
    *(bytes<0>*)<sym> = t671;

    // 0x18042d5d4: and r11d, ecx
    *(bytes<0>*)<sym> = t672;

    // 0x18042d5d7: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t673;
    *(uint8_t*)0x7fff001fed8e = t674;
    *(uint8_t*)0x7fff001fed8d = t675;
    *(uint8_t*)0x7fff001fed8c = t676;
    *(uint8_t*)0x7fff001fed8b = t677;
    *(uint8_t*)0x7fff001fed8a = t678;
    *(uint8_t*)0x7fff001fed89 = t679;
    *(uint64_t*)0x7fff001fed88 = v10778;

    // 0x18042d60a: mov qword ptr [rbp - 0x348], rdi
    *(uint8_t*)0x7fff001feaef = t680;
    *(uint8_t*)0x7fff001feaee = t681;
    *(uint8_t*)0x7fff001feaed = t682;
    *(uint8_t*)0x7fff001feaec = t683;
    *(uint8_t*)0x7fff001feaeb = t684;
    *(uint8_t*)0x7fff001feaea = t685;
    *(uint8_t*)0x7fff001feae9 = t686;
    *(uint64_t*)0x7fff001feae8 = v10845;

    // 0x18042d6f1: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t687;
    *(uint8_t*)0x7fff001fed56 = t688;
    *(uint8_t*)0x7fff001fed55 = t689;
    *(uint8_t*)0x7fff001fed54 = t690;
    *(uint8_t*)0x7fff001fed53 = t691;
    *(uint8_t*)0x7fff001fed52 = t692;
    *(uint8_t*)0x7fff001fed51 = t693;
    *(uint64_t*)0x7fff001fed50 = v11084;

    // 0x18042d6f8: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = t694;
    *(uint8_t*)0x7fff001fed4e = t695;
    *(uint8_t*)0x7fff001fed4d = t696;
    *(uint8_t*)0x7fff001fed4c = t697;
    *(uint8_t*)0x7fff001fed4b = t698;
    *(uint8_t*)0x7fff001fed4a = t699;
    *(uint8_t*)0x7fff001fed49 = t700;
    *(uint64_t*)0x7fff001fed48 = v10873;

    // 0x18042d747: cmp r8, rax
    *(bytes<0>*)<sym> = 0x8bce6816b5932d4d;

    // 0x18042d75a: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v11216;

    // 0x18042d78d: mov qword ptr [rbp - 0x340], rsi
    *(uint8_t*)0x7fff001feaf7 = 0x48;
    *(uint8_t*)0x7fff001feaf6 = 0x7b;
    *(uint8_t*)0x7fff001feaf5 = 0x29;
    *(uint8_t*)0x7fff001feaf4 = 0x59;
    *(uint8_t*)0x7fff001feaf3 = 0x32;
    *(uint8_t*)0x7fff001feaf2 = 0xd;
    *(uint8_t*)0x7fff001feaf1 = 0xb5;
    *(uint64_t*)0x7fff001feaf0 = v11283;

    // 0x18042d797: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = t701;
    *(uint8_t*)0x7fff001fecde = t702;
    *(uint8_t*)0x7fff001fecdd = t703;
    *(uint8_t*)0x7fff001fecdc = t704;
    *(uint8_t*)0x7fff001fecdb = t705;
    *(uint8_t*)0x7fff001fecda = t706;
    *(uint8_t*)0x7fff001fecd9 = t707;
    *(uint64_t*)0x7fff001fecd8 = v10419;

    // 0x18042d848: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v11388;

    // 0x18042d8a6: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v11603;

    // 0x18042d8f9: cmp r9, rax
    *(bytes<0>*)<sym> = 0x1bf2d87c8a898388;

    // 0x18042d91c: mov qword ptr [rbp - 0x328], rax
    *(uint8_t*)0x7fff001feb0f = t708;
    *(uint8_t*)0x7fff001feb0e = t709;
    *(uint8_t*)0x7fff001feb0d = t710;
    *(uint8_t*)0x7fff001feb0c = t711;
    *(uint8_t*)0x7fff001feb0b = t712;
    *(uint8_t*)0x7fff001feb0a = t713;
    *(uint8_t*)0x7fff001feb09 = t714;
    *(uint64_t*)0x7fff001feb08 = v11731;

    // 0x18042d960: mov qword ptr [rbp - 0x2f8], rax
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v11797;

    // 0x18042d97a: mov qword ptr [rbp - 0x2d8], rax
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v11816;

    // 0x18042d98c: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v11831;

    // 0x18042d99e: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v11846;

    // 0x18042d9b0: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v11861;

    // 0x18042d9bf: mov qword ptr [rbp - 0x330], rdx
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v11874;

    // 0x18042d9ca: mov qword ptr [rbp - 0x310], rax
    *(uint8_t*)0x7fff001feb27 = t715;
    *(uint8_t*)0x7fff001feb26 = t716;
    *(uint8_t*)0x7fff001feb25 = t717;
    *(uint8_t*)0x7fff001feb24 = t718;
    *(uint8_t*)0x7fff001feb23 = t719;
    *(uint8_t*)0x7fff001feb22 = t720;
    *(uint8_t*)0x7fff001feb21 = t721;
    *(uint64_t*)0x7fff001feb20 = v11889;

    // 0x18042d9d4: mov qword ptr [rbp - 0x308], rax
    *(uint8_t*)0x7fff001feb2f = t722;
    *(uint8_t*)0x7fff001feb2e = t723;
    *(uint8_t*)0x7fff001feb2d = t724;
    *(uint8_t*)0x7fff001feb2c = t725;
    *(uint8_t*)0x7fff001feb2b = t726;
    *(uint8_t*)0x7fff001feb2a = t727;
    *(uint8_t*)0x7fff001feb29 = t728;
    *(uint64_t*)0x7fff001feb28 = v11902;

    // 0x18042d9ed: mov qword ptr [rbp - 0x300], r9
    *(uint8_t*)0x7fff001feb37 = t729;
    *(uint8_t*)0x7fff001feb36 = t730;
    *(uint8_t*)0x7fff001feb35 = t731;
    *(uint8_t*)0x7fff001feb34 = t732;
    *(uint8_t*)0x7fff001feb33 = t733;
    *(uint8_t*)0x7fff001feb32 = t734;
    *(uint8_t*)0x7fff001feb31 = t735;
    *(uint64_t*)0x7fff001feb30 = v11937;

    // 0x18042da02: mov qword ptr [rbp - 0x318], rax
    *(uint8_t*)0x7fff001feb1f = t736;
    *(uint8_t*)0x7fff001feb1e = t737;
    *(uint8_t*)0x7fff001feb1d = t738;
    *(uint8_t*)0x7fff001feb1c = t739;
    *(uint8_t*)0x7fff001feb1b = t740;
    *(uint8_t*)0x7fff001feb1a = t741;
    *(uint8_t*)0x7fff001feb19 = t742;
    *(uint64_t*)0x7fff001feb18 = v11962;

    // 0x18042da42: mov qword ptr [rbp - 0x338], r9
    *(uint8_t*)0x7fff001feaff = 0x21;
    *(uint8_t*)0x7fff001feafe = 0xd5;
    *(uint8_t*)0x7fff001feafd = 0x45;
    *(uint8_t*)0x7fff001feafc = 0x3a;
    *(uint8_t*)0x7fff001feafb = 0x9c;
    *(uint8_t*)0x7fff001feafa = 0x46;
    *(uint8_t*)0x7fff001feaf9 = 0x42;
    *(uint64_t*)0x7fff001feaf8 = v12041;

    // 0x18042da74: mov qword ptr [rbp - 0x320], rdi
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v12023;

    // 0x18042da82: mov qword ptr [rbp - 0x2f0], rcx
    *(uint8_t*)0x7fff001feb47 = t743;
    *(uint8_t*)0x7fff001feb46 = t744;
    *(uint8_t*)0x7fff001feb45 = t745;
    *(uint8_t*)0x7fff001feb44 = t746;
    *(uint8_t*)0x7fff001feb43 = t747;
    *(uint8_t*)0x7fff001feb42 = t748;
    *(uint8_t*)0x7fff001feb41 = t749;
    *(uint64_t*)0x7fff001feb40 = v12126;

    // 0x18042daa1: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v12157;

    // 0x18042daab: mov qword ptr [rbp - 0x2e8], r12
    *(uint8_t*)0x7fff001feb4f = t750;
    *(uint8_t*)0x7fff001feb4e = t751;
    *(uint8_t*)0x7fff001feb4d = t752;
    *(uint8_t*)0x7fff001feb4c = t753;
    *(uint8_t*)0x7fff001feb4b = t754;
    *(uint8_t*)0x7fff001feb4a = t755;
    *(uint8_t*)0x7fff001feb49 = t756;
    *(uint64_t*)0x7fff001feb48 = v12179;

    // 0x18042db4f: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v12359;

    // 0x18042db60: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v12387;

    // 0x18042db8b: mov qword ptr [rbp - 0x2d0], rcx
    *(uint8_t*)0x7fff001feb67 = 0xa1;
    *(uint8_t*)0x7fff001feb66 = 0x16;
    *(uint8_t*)0x7fff001feb65 = 0x6d;
    *(uint8_t*)0x7fff001feb64 = 0x45;
    *(uint8_t*)0x7fff001feb63 = 0xe5;
    *(uint8_t*)0x7fff001feb62 = 0x30;
    *(uint8_t*)0x7fff001feb61 = 0xc3;
    *(uint64_t*)0x7fff001feb60 = v12426;

    // 0x18042db95: mov qword ptr [rbp - 0x2e0], r9
    *(uint8_t*)0x7fff001feb57 = t757;
    *(uint8_t*)0x7fff001feb56 = t758;
    *(uint8_t*)0x7fff001feb55 = t759;
    *(uint8_t*)0x7fff001feb54 = t760;
    *(uint8_t*)0x7fff001feb53 = t761;
    *(uint8_t*)0x7fff001feb52 = t762;
    *(uint8_t*)0x7fff001feb51 = t763;
    *(uint64_t*)0x7fff001feb50 = v12445;

    // 0x18042dbdb: lea r8d, [rsi + rdx]
    *(bytes<0>*)<sym> = t764;

    // 0x18042dbdf: and r8d, ebx
    *(bytes<0>*)<sym> = t765;

    // 0x18042dbf6: cmp r9d, r8d
    *(bytes<0>*)<sym> = t766;

    // 0x18042dc03: add r9d, ebx
    *(bytes<0>*)<sym> = t767;

    // 0x18042dc06: add r10d, r9d
    *(bytes<0>*)<sym> = t768;

    // 0x18042dc1a: add esi, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t769;

    // 0x18042dc1d: and r9d, edx
    *(bytes<0>*)<sym> = t770;

    // 0x18042dc23: cmp r11d, r9d
    *(bytes<0>*)<sym> = t771;

    // 0x18042dc2d: test r12d, 0xffffff
    *(bytes<0>*)<sym> = t772;

    // 0x18042dc38: and r9d, ebx
    *(bytes<0>*)<sym> = t773;

    // 0x18042dc3b: or r9d, r10d
    *(bytes<0>*)<sym> = t774;

    // 0x18042dc3e: add r9d, esi
    *(bytes<0>*)<sym> = t775;

    // 0x18042dcdf: mov qword ptr [rbp - 0x2c8], r8
    *(uint8_t*)0x7fff001feb6f = t776;
    *(uint8_t*)0x7fff001feb6e = t777;
    *(uint8_t*)0x7fff001feb6d = t778;
    *(uint8_t*)0x7fff001feb6c = t779;
    *(uint8_t*)0x7fff001feb6b = t780;
    *(uint8_t*)0x7fff001feb6a = t781;
    *(uint8_t*)0x7fff001feb69 = t782;
    *(uint64_t*)0x7fff001feb68 = v12847;

    // 0x18042dd59: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042dd7f: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042dd89: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042de42: mov qword ptr [rbp - 0x2c0], rcx
    *(uint8_t*)0x7fff001feb77 = t783;
    *(uint8_t*)0x7fff001feb76 = t784;
    *(uint8_t*)0x7fff001feb75 = t785;
    *(uint8_t*)0x7fff001feb74 = t786;
    *(uint8_t*)0x7fff001feb73 = t787;
    *(uint8_t*)0x7fff001feb72 = t788;
    *(uint8_t*)0x7fff001feb71 = t789;
    *(uint64_t*)0x7fff001feb70 = v13277;

    // 0x18042de5e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t790;
    *(uint8_t*)0x7fff001fed46 = t791;
    *(uint8_t*)0x7fff001fed45 = t792;
    *(uint8_t*)0x7fff001fed44 = t793;
    *(uint8_t*)0x7fff001fed43 = t794;
    *(uint8_t*)0x7fff001fed42 = t795;
    *(uint8_t*)0x7fff001fed41 = t796;
    *(uint64_t*)0x7fff001fed40 = v13312;

    // 0x18042de68: mov qword ptr [rbp - 0x2b8], r15
    *(uint8_t*)0x7fff001feb7f = t797;
    *(uint8_t*)0x7fff001feb7e = t798;
    *(uint8_t*)0x7fff001feb7d = t799;
    *(uint8_t*)0x7fff001feb7c = t800;
    *(uint8_t*)0x7fff001feb7b = t801;
    *(uint8_t*)0x7fff001feb7a = t802;
    *(uint8_t*)0x7fff001feb79 = t803;
    *(uint64_t*)0x7fff001feb78 = v13331;

    // 0x18042de7f: mov qword ptr [rbp - 0x2b0], rcx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v13365;

    // 0x18042deb3: mov qword ptr [rbp - 0x2a8], rax
    *(uint8_t*)0x7fff001feb8f = t804;
    *(uint8_t*)0x7fff001feb8e = t805;
    *(uint8_t*)0x7fff001feb8d = t806;
    *(uint8_t*)0x7fff001feb8c = t807;
    *(uint8_t*)0x7fff001feb8b = t808;
    *(uint8_t*)0x7fff001feb8a = t809;
    *(uint8_t*)0x7fff001feb89 = t810;
    *(uint64_t*)0x7fff001feb88 = v13410;

    // 0x18042df29: mov qword ptr [rbp - 0x298], rsi
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0xed;
    *(uint8_t*)0x7fff001feb9a = 0x35;
    *(uint8_t*)0x7fff001feb99 = 0x70;
    *(uint64_t*)0x7fff001feb98 = v13537;

    // 0x18042df47: mov dword ptr [rbp - 0x258], r8d
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x3;
    *(uint8_t*)0x7fff001febd8 = 0x42;
    *(uint32_t*)0x7fff001febd8 = 0x342;

    // 0x18042df4e: mov qword ptr [rbp - 0x2a0], rdi
    *(uint8_t*)0x7fff001feb97 = 0x4a;
    *(uint8_t*)0x7fff001feb96 = 0xe7;
    *(uint8_t*)0x7fff001feb95 = 0x4;
    *(uint8_t*)0x7fff001feb94 = 0x7;
    *(uint8_t*)0x7fff001feb93 = 0xdc;
    *(uint8_t*)0x7fff001feb92 = 0xbf;
    *(uint8_t*)0x7fff001feb91 = 0x81;
    *(uint64_t*)0x7fff001feb90 = v13447;

    // 0x18042df71: mov dword ptr [rbp - 0x1e0], esi
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x1;
    *(uint32_t*)0x7fff001fec50 = 0x178;

    // 0x18042df80: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v13629;

    // 0x18042df96: mov qword ptr [rbp - 0x1b0], r15
    *(uint64_t*)0x7fff001fec80 = v13466;

    // 0x18042dfc1: cmp r14b, cl
    *(bytes<0>*)<sym> = 0xfc;

    // 0x18042dfc8: cmp cl, r11b
    *(bytes<0>*)<sym> = 0x4;

    // 0x18042dfed: cmp bl, r11b
    *(bytes<0>*)<sym> = 0x4;

    // 0x18042e00c: test r12b, r12b
    *(bytes<0>*)<sym> = 0x5;

    // 0x18042e015: cmp r12b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e01f: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e033: cmp r13b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e03a: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e09a: cmp word ptr [rbp - 0x98], r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e0a8: cmp bx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e0e1: cmp word ptr [rbp - 0x50], r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e0f0: test r9d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e104: cmp r11w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e113: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e134: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v14393;

    // 0x18042e157: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v14444;

    // 0x18042e171: mov dword ptr [rbp - 0x78], eax
    *(uint32_t*)0x7fff001fedb8 = 0x8a7;

    // 0x18042e1d5: mov dword ptr [rbp - 8], ecx
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x18042e22f: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v14784;

    // 0x18042e246: mov qword ptr [rbp - 0x1a0], rax
    *(uint64_t*)0x7fff001fec90 = v14814;

    // 0x18042e24d: mov dword ptr [rbp - 0x1d0], r15d
    *(uint32_t*)0x7fff001fec60 = 0x40000;

    // 0x18042e26d: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v14863;

    // 0x18042e2a9: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v14953;

    // 0x18042e2b2: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v14970;

    // 0x18042e2cb: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v15008;

    // 0x18042e2e7: mov dword ptr [rbp - 0x248], edi
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint8_t*)0x7fff001febe8 = 0x0;
    *(uint32_t*)0x7fff001febe8 = 0x0;

    // 0x18042e32a: mov dword ptr [rbp - 0x240], esi
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x1;
    *(uint8_t*)0x7fff001febf0 = 0x48;
    *(uint32_t*)0x7fff001febf0 = 0x148;

    // 0x18042e337: cmp word ptr [rbp - 0x58], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e33f: mov dword ptr [rbp - 0x244], edx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint32_t*)0x7fff001febec = 0x0;

    // 0x18042e347: mov dword ptr [rbp - 0x23c], esi
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint32_t*)0x7fff001febf4 = 0x0;

    // 0x18042e353: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v15205;

    // 0x18042e37c: cmp word ptr [rbp - 8], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e385: mov dword ptr [rbp - 0x218], esi
    *(uint32_t*)0x7fff001fec18 = 0x0;

    // 0x18042e38d: cmp r9w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e394: mov dword ptr [rbp - 0x250], edx
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint8_t*)0x7fff001febe0 = 0x0;
    *(uint32_t*)0x7fff001febe0 = 0x0;

    // 0x18042e3ab: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v15324;

    // 0x18042e3b2: mov qword ptr [rbp - 0x190], rbx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v15339;

    // 0x18042e3c0: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v15359;

    // 0x18042e3c7: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v15374;

    // 0x18042e3ea: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v15452;

    // 0x18042e3fe: mov dword ptr [rbp - 0x238], esi
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint8_t*)0x7fff001febf8 = 0x0;
    *(uint32_t*)0x7fff001febf8 = 0x0;

    // 0x18042e428: cmp r12w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e42f: mov dword ptr [rbp - 0x220], edx
    *(uint32_t*)0x7fff001fec10 = 0x0;

    // 0x18042e438: mov qword ptr [rbp - 0x130], r11
    *(uint64_t*)0x7fff001fed00 = v15565;

    // 0x18042e441: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e447: mov dword ptr [rbp - 0x254], edx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint32_t*)0x7fff001febdc = 0x0;

    // 0x18042e466: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint64_t*)0x7fff001fed48 = v15630;

    // 0x18042e486: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v15660;

    // 0x18042e493: mov dword ptr [rbp - 0x228], esi
    *(uint32_t*)0x7fff001fec08 = 0x0;

    // 0x18042e4b9: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v15735;

    // 0x18042e4cb: mov dword ptr [rbp - 0x24c], eax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint32_t*)0x7fff001febe4 = 0x0;

    // 0x18042e4f7: mov dword ptr [rbp - 0x1d8], ecx
    *(uint32_t*)0x7fff001fec58 = 0x0;

    // 0x18042e516: cmp ax, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e53c: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint64_t*)0x7fff001feda8 = v15908;

    // 0x18042e54b: cmp si, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e551: mov qword ptr [rbp - 0x1c8], rax
    *(uint64_t*)0x7fff001fec68 = v15952;

    // 0x18042e55f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v15967;

    // 0x18042e574: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v16000;

    // 0x18042e582: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v16020;

    // 0x18042e597: mov qword ptr [rbp - 0x290], rax
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v16053;

    // 0x18042e5ae: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v16075;

    // 0x18042e5bc: cmp dx, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e5d5: mov dword ptr [rbp - 0x234], edx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint32_t*)0x7fff001febfc = 0x0;

    // 0x18042e5dd: cmp r14w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e5f3: mov qword ptr [rbp - 0x288], rax
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v16177;

    // 0x18042e607: cmp word ptr [rbp - 0x240], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e614: test dword ptr [rbp - 0x23c], 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e67b: cmp dword ptr [rbp - 0x28], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e68c: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e6c1: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v16389;

    // 0x18042e6e0: mov qword ptr [rbp - 0x218], rdx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v16473;

    // 0x18042e71c: cmp word ptr [rbp - 0x234], r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e72a: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v16577;

    // 0x18042e739: cmp word ptr [rbp - 0x68], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e742: mov dword ptr [rbp - 0x184], eax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint32_t*)0x7fff001fecac = 0x0;

    // 0x18042e79f: mov dword ptr [rbp - 0x148], eax
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x18042e7e6: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v16845;

    // 0x18042e80c: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v16891;

    // 0x18042e816: cmp word ptr [rbp - 0x90], si
    *(bytes<0>*)<sym> = 0xfa00;

    // 0x18042e829: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x600;

    // 0x18042e841: cmp r11w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e848: test edi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e85a: mov dword ptr [rbp - 0x1b0], ecx
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x18042e89d: mov dword ptr [rbp - 0xd0], eax
    *(uint32_t*)0x7fff001fed60 = 0xa0;

    // 0x18042e8ee: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v17165;

    // 0x18042e901: shr dword ptr [rbp - 0xe0], 5
    *(uint32_t*)0x7fff001fed50 = 0x4;

    // 0x18042e910: shr dword ptr [rbp - 0x158], 5
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x18042e955: cmp si, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042e969: cmp r11w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042ea00: cmp r13w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042ea08: cmp r12w, word ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042ea29: cmp dx, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042ea37: cmp bx, word ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042ea45: cmp r10w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042ea5e: cmp r13w, r10w
    *(bytes<0>*)<sym> = 0xa3;

    // 0x18042ea67: cmp r9w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042ea73: cmp ax, dx
    *(bytes<0>*)<sym> = 0xa3;

    // 0x18042eab4: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v17852;

    // 0x18042ead2: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v17900;

    // 0x18042eb0f: mov dword ptr [rbp - 0x88], eax
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x18042eb5b: mov dword ptr [rbp - 0x98], ebx
    *(uint32_t*)0x7fff001fed98 = 0xd9fa4fb3;

    // 0x18042eb77: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v18151;

    // 0x18042eb7b: mov dword ptr [rbp - 0x68], edi
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x1;
    *(uint32_t*)0x7fff001fedc8 = 0x100;

    // 0x18042eb86: mov dword ptr [rbp - 0x40], r14d
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x13;

    // 0x18042eb93: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint64_t*)0x7fff001fed68 = v18200;

    // 0x18042eb9c: mov dword ptr [rbp - 0x70], eax
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x18042eba7: mov dword ptr [rbp - 0xb8], eax
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x18042ebcf: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v18299;

    // 0x18042ec06: cmp r12w, r9w
    *(bytes<0>*)<sym> = 0xfd00;

    // 0x18042ec4b: mov qword ptr [rbp - 0x148], rsi
    *(uint64_t*)0x7fff001fece8 = v18479;

    // 0x18042ec54: cmp bx, r13w
    *(bytes<0>*)<sym> = 0xfac1;

    // 0x18042ec5b: mov dword ptr [rbp - 0x140], edx
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x18042ec63: cmp di, r13w
    *(bytes<0>*)<sym> = 0xffe8;

    // 0x18042ec6e: mov dword ptr [rbp - 0x150], ecx
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x18042ec7f: mov dword ptr [rbp - 0x1a8], edx
    *(uint32_t*)0x7fff001fec88 = 0x749;

    // 0x18042ec8e: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x7;
    *(uint64_t*)0x7fff001fed00 = v18591;

    // 0x18042eca7: mov dword ptr [rbp - 0x160], edx
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint32_t*)0x7fff001fecd0 = 0x13;

    // 0x18042ecc5: cmp r9w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042ecd9: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v18681;

    // 0x18042ecec: mov dword ptr [rbp - 0x168], edx
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint32_t*)0x7fff001fecc8 = 0x14;

    // 0x18042ed0a: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v18741;

    // 0x18042ed33: mov dword ptr [rbp - 0x1a0], esi
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x3;
    *(uint32_t*)0x7fff001fec90 = 0x3ec;

    // 0x18042ed4a: cmp cx, ax
    *(bytes<0>*)<sym> = 0x4d;

    // 0x18042ed55: mov dword ptr [rbp - 0x110], ecx
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint8_t*)0x7fff001fed20 = 0x1;
    *(uint32_t*)0x7fff001fed20 = 0x1;

    // 0x18042ed5e: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x3a;
    *(uint8_t*)0x7fff001fec81 = 0x7f;
    *(uint64_t*)0x7fff001fec80 = v18896;

    // 0x18042ed67: cmp dx, ax
    *(bytes<0>*)<sym> = 0x200;

    // 0x18042ed6d: mov dword ptr [rbp - 0x230], ecx
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint32_t*)0x7fff001fec00 = 0x1;

    // 0x18042ed88: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v18961;

    // 0x18042ed8f: mov dword ptr [rbp - 0x120], ebx
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint8_t*)0x7fff001fed10 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x18042eda7: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v18989;

    // 0x18042edc2: mov dword ptr [rbp - 0x11c], eax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint32_t*)0x7fff001fed14 = 0x0;

    // 0x18042edcb: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v19043;

    // 0x18042edda: mov dword ptr [rbp - 0x10c], r12d
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x18042ede5: mov dword ptr [rbp - 0x118], edi
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x18042edf0: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v19095;

    // 0x18042ee20: cmp dx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042ee26: mov dword ptr [rbp - 0x124], ecx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint32_t*)0x7fff001fed0c = 0x0;

    // 0x18042ee40: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v19225;

    // 0x18042ee4e: cmp ax, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042ee54: mov dword ptr [rbp - 0xe8], edx
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x18042ee68: mov qword ptr [rbp - 0x228], rdx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v19284;

    // 0x18042ee74: mov dword ptr [rbp - 0x114], edx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x18042ee7f: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v19314;

    // 0x18042ee8c: mov dword ptr [rbp - 0x1c0], eax
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x18042ee95: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v19345;

    // 0x18042eea3: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v19365;

    // 0x18042eea7: shr dword ptr [rbp - 0x58], 5
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x18042eeb7: cmp word ptr [rbp - 0xc0], ax
    *(bytes<0>*)<sym> = 0xfd00;

    // 0x18042eec1: mov dword ptr [rbp - 0xc0], edx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x18042eed0: cmp ax, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042eed7: mov dword ptr [rbp - 0xc8], ecx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x18042eefc: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v19489;

    // 0x18042ef1a: cmp cx, bx
    *(bytes<0>*)<sym> = 0xffff;

    // 0x18042ef31: test edi, 0x7ff
    *(bytes<0>*)<sym> = 0x1;

    // 0x18042ef40: cmp r9w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042ef56: test ebx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042ef6f: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0xa7;
    *(uint64_t*)0x7fff001fedb8 = v19677;

    // 0x18042efbf: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x1f;
    *(uint64_t*)0x7fff001fecf0 = v19790;

    // 0x18042efe2: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v19839;

    // 0x18042efeb: cmp r12w, r11w
    *(bytes<0>*)<sym> = 0xff14;

    // 0x18042eff4: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee08 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x18042efff: cmp word ptr [rbp - 0x80], di
    *(bytes<0>*)<sym> = 0xfc14;

    // 0x18042f009: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v19902;

    // 0x18042f02d: mov dword ptr [rbp - 0x80], eax
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0xa0;

    // 0x18042f043: mov dword ptr [rbp - 0x190], eax
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x4;

    // 0x18042f05d: mov dword ptr [rbp - 0xac], eax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x18042f063: mov qword ptr [rbp - 0x1a8], r13
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v19764;

    // 0x18042f070: mov dword ptr [rbp - 0x2c], eax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x1f;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x1f00;

    // 0x18042f0b3: mov dword ptr [rbp - 0x24], ecx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x3;
    *(uint8_t*)0x7fff001fee0c = 0xa4;
    *(uint32_t*)0x7fff001fee0c = 0x3a4;

    // 0x18042f0c9: test r9d, 0x7ff
    *(bytes<0>*)<sym> = 0x74a;

    // 0x18042f0e3: cmp cx, dx
    *(bytes<0>*)<sym> = 0xb6;

    // 0x18042f0ed: mov dword ptr [rbp - 0x90], r8d
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x1;

    // 0x18042f0f6: cmp ax, dx
    *(bytes<0>*)<sym> = 0x57f;

    // 0x18042f0fc: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x281;

    // 0x18042f10e: mov dword ptr [rbp - 0x5c], eax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint32_t*)0x7fff001fedd4 = 0x1;

    // 0x18042f163: cmp ax, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042f171: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v20427;

    // 0x18042f178: cmp di, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042f1c9: cmp r12w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042f1df: cmp dx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042f1e6: mov dword ptr [rbp - 0x48], edi
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x18042f1f0: mov dword ptr [rbp - 0x50], ecx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x48;

    // 0x18042f23e: shr dword ptr [rbp - 0x38], 5
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x7;

    // 0x18042f261: cmp dx, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042f268: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x18042f279: cmp r12w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042f280: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x18042f2de: cmp r15w, r14w
    *(bytes<0>*)<sym> = 0xfc5c;

    // 0x18042f2f9: cmp r12w, word ptr [rbp - 0x1a8]
    *(bytes<0>*)<sym> = 0x300;

    // 0x18042f306: cmp r8w, di
    *(bytes<0>*)<sym> = 0xa4;

    // 0x18042f312: cmp ax, word ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = 0x3a4;

    // 0x18042f385: mov dword ptr [rbp - 0x20], ebx
    *(uint32_t*)0x7fff001fee10 = 0x12a6e8;

    // 0x18042f391: mov dword ptr [rbp - 0xd8], edx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0xb;
    *(uint32_t*)0x7fff001fed58 = 0xbf8;

    // 0x18042f403: cmp word ptr [rbp - 0x258], r10w
    *(bytes<0>*)<sym> = 0x118;

    // 0x18042f422: mov dword ptr [rbp - 0x198], r12d
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint32_t*)0x7fff001fec98 = 0x68;

    // 0x18042f42c: cmp r14w, ax
    *(bytes<0>*)<sym> = 0x1cb;

    // 0x18042f437: test r15d, 0x7ff
    *(bytes<0>*)<sym> = 0x635;

    // 0x18042f47f: cmp dword ptr [rbp - 0x20], r8d
    *(bytes<0>*)<sym> = 0xff198000;

    // 0x18042f487: cmp edx, r8d
    *(bytes<0>*)<sym> = 0xff388000;

    // 0x18042f49f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x2;
    *(uint64_t*)0x7fff001fee18 = v21601;

    // 0x18042f50b: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t811;
    *(uint8_t*)0x7fff001fee16 = t812;
    *(uint8_t*)0x7fff001fee15 = t813;
    *(uint8_t*)0x7fff001fee14 = t814;
    *(uint8_t*)0x7fff001fee13 = t677;
    *(uint8_t*)0x7fff001fee12 = t678;
    *(uint8_t*)0x7fff001fee11 = t679;
    *(uint64_t*)0x7fff001fee10 = v21722;

    // 0x18042f52a: mov qword ptr [rbp - 0x208], rdi
    *(uint8_t*)0x7fff001fec2f = t815;
    *(uint8_t*)0x7fff001fec2e = t816;
    *(uint8_t*)0x7fff001fec2d = t817;
    *(uint8_t*)0x7fff001fec2c = t818;
    *(uint8_t*)0x7fff001fec2b = t819;
    *(uint8_t*)0x7fff001fec2a = t820;
    *(uint8_t*)0x7fff001fec29 = t821;
    *(uint64_t*)0x7fff001fec28 = v21774;

    // 0x18042f549: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v21809;

    // 0x18042f5a9: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t822;
    *(uint8_t*)0x7fff001fed36 = t823;
    *(uint8_t*)0x7fff001fed35 = t824;
    *(uint8_t*)0x7fff001fed34 = t825;
    *(uint8_t*)0x7fff001fed33 = t826;
    *(uint8_t*)0x7fff001fed32 = t827;
    *(uint8_t*)0x7fff001fed31 = t828;
    *(uint64_t*)0x7fff001fed30 = v21902;

    // 0x18042f5f0: cmp edi, esi
    *(bytes<0>*)<sym> = 0x4b;

    // 0x18042f5fa: cmp edi, r13d
    *(bytes<0>*)<sym> = 0x96;

    // 0x18042f60e: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042f614: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042f688: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x4b;

    // 0x18042f68e: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x14;

    // 0x18042f6fd: imul eax, r12d, 0x7660db6b
    *(bytes<0>*)<sym> = t829;

    // 0x18042f759: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t830;
    *(uint8_t*)0x7fff001fee46 = t831;
    *(uint8_t*)0x7fff001fee45 = t832;
    *(uint8_t*)0x7fff001fee44 = t833;
    *(uint8_t*)0x7fff001fee43 = t834;
    *(uint8_t*)0x7fff001fee42 = t835;
    *(uint8_t*)0x7fff001fee41 = t836;
    *(uint64_t*)0x7fff001fee40 = v22475;

    // 0x18042f764: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t837;
    *(uint8_t*)0x7fff001fee4e = t838;
    *(uint8_t*)0x7fff001fee4d = t839;
    *(uint8_t*)0x7fff001fee4c = t840;
    *(uint8_t*)0x7fff001fee4b = t841;
    *(uint8_t*)0x7fff001fee4a = t842;
    *(uint8_t*)0x7fff001fee49 = t843;
    *(uint64_t*)0x7fff001fee48 = v22488;

    // 0x18042f770: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t844;
    *(uint8_t*)0x7fff001feebe = t845;
    *(uint8_t*)0x7fff001feebd = t846;
    *(uint8_t*)0x7fff001feebc = t847;
    *(uint8_t*)0x7fff001feebb = t848;
    *(uint8_t*)0x7fff001feeba = t849;
    *(uint8_t*)0x7fff001feeb9 = t850;
    *(uint64_t*)0x7fff001feeb8 = v22501;

    // 0x18042f77c: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t851;
    *(uint8_t*)0x7fff001feec6 = t852;
    *(uint8_t*)0x7fff001feec5 = t853;
    *(uint8_t*)0x7fff001feec4 = t854;
    *(uint8_t*)0x7fff001feec3 = t855;
    *(uint8_t*)0x7fff001feec2 = t856;
    *(uint8_t*)0x7fff001feec1 = t857;
    *(uint64_t*)0x7fff001feec0 = v22514;

    // 0x18042f78b: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t858;
    *(uint8_t*)0x7fff001feece = t859;
    *(uint8_t*)0x7fff001feecd = t860;
    *(uint8_t*)0x7fff001feecc = t861;
    *(uint8_t*)0x7fff001feecb = t862;
    *(uint8_t*)0x7fff001feeca = t863;
    *(uint8_t*)0x7fff001feec9 = t864;
    *(uint64_t*)0x7fff001feec8 = v22527;

    // 0x18042f79a: mov qword ptr [r12 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t865;
    *(uint8_t*)0x7fff001feefe = t866;
    *(uint8_t*)0x7fff001feefd = t867;
    *(uint8_t*)0x7fff001feefc = t868;
    *(uint8_t*)0x7fff001feefb = t869;
    *(uint8_t*)0x7fff001feefa = t870;
    *(uint8_t*)0x7fff001feef9 = t871;
    *(uint64_t*)0x7fff001feef8 = v22540;

    // 0x18042f7a9: mov qword ptr [r12 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t872;
    *(uint8_t*)0x7fff001fef0e = t873;
    *(uint8_t*)0x7fff001fef0d = t874;
    *(uint8_t*)0x7fff001fef0c = t875;
    *(uint8_t*)0x7fff001fef0b = t876;
    *(uint8_t*)0x7fff001fef0a = t877;
    *(uint8_t*)0x7fff001fef09 = t878;
    *(uint64_t*)0x7fff001fef08 = v22553;

    // 0x18042f7b8: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t879;
    *(uint8_t*)0x7fff001fef36 = t880;
    *(uint8_t*)0x7fff001fef35 = t881;
    *(uint8_t*)0x7fff001fef34 = t882;
    *(uint8_t*)0x7fff001fef33 = t883;
    *(uint8_t*)0x7fff001fef32 = t884;
    *(uint8_t*)0x7fff001fef31 = t885;
    *(uint64_t*)0x7fff001fef30 = v22566;

    // 0x18042f7c7: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v22579;

    // 0x18042f7cf: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t886;
    *(uint8_t*)0x7fff001fef66 = t887;
    *(uint8_t*)0x7fff001fef65 = t888;
    *(uint8_t*)0x7fff001fef64 = t889;
    *(uint8_t*)0x7fff001fef63 = t890;
    *(uint8_t*)0x7fff001fef62 = t891;
    *(uint8_t*)0x7fff001fef61 = t892;
    *(uint64_t*)0x7fff001fef60 = v21878;

    // 0x18042f7de: mov qword ptr [r12 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t893;
    *(uint8_t*)0x7fff001fef7e = t894;
    *(uint8_t*)0x7fff001fef7d = t895;
    *(uint8_t*)0x7fff001fef7c = t896;
    *(uint8_t*)0x7fff001fef7b = t897;
    *(uint8_t*)0x7fff001fef7a = t898;
    *(uint8_t*)0x7fff001fef79 = t899;
    *(uint64_t*)0x7fff001fef78 = v22603;

    // 0x18042f7e6: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t900;
    *(uint8_t*)0x7fff001fefb6 = t901;
    *(uint8_t*)0x7fff001fefb5 = t902;
    *(uint8_t*)0x7fff001fefb4 = t903;
    *(uint8_t*)0x7fff001fefb3 = t904;
    *(uint8_t*)0x7fff001fefb2 = t905;
    *(uint8_t*)0x7fff001fefb1 = t906;
    *(uint64_t*)0x7fff001fefb0 = v22423;

    // 0x18042f7ee: mov qword ptr [r12 + 0x178], rdi
    *(uint8_t*)0x7fff001fefbf = t907;
    *(uint8_t*)0x7fff001fefbe = t908;
    *(uint8_t*)0x7fff001fefbd = t909;
    *(uint8_t*)0x7fff001fefbc = t910;
    *(uint8_t*)0x7fff001fefbb = t911;
    *(uint8_t*)0x7fff001fefba = t912;
    *(uint8_t*)0x7fff001fefb9 = t913;
    *(uint64_t*)0x7fff001fefb8 = v22455;

    // 0x18042f809: and edx, eax
    *(bytes<0>*)<sym> = t914;

    // 0x18042f82f: mov qword ptr [r12 + 0x190], rax
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v22676;

    // 0x18042f8e8: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t915;
    *(uint8_t*)0x7fff001fefde = t916;
    *(uint8_t*)0x7fff001fefdd = t917;
    *(uint8_t*)0x7fff001fefdc = t918;
    *(uint8_t*)0x7fff001fefdb = t919;
    *(uint8_t*)0x7fff001fefda = t920;
    *(uint8_t*)0x7fff001fefd9 = t921;
    *(uint64_t*)0x7fff001fefd8 = v22863;

    // 0x18042f939: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x2;
    *(uint64_t*)0x7fff001fefe0 = v22943;

    // 0x18042f967: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x80;
    *(uint8_t*)0x7fff001fefea = 0x3b;
    *(uint8_t*)0x7fff001fefe9 = 0xb8;
    *(uint64_t*)0x7fff001fefe8 = v22992;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v23165;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t922;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff277 = v22872;
    *(uint8_t*)0x7fff001ff276 = v22873;
    *(uint8_t*)0x7fff001ff275 = v22874;
    *(uint8_t*)0x7fff001ff274 = v22875;
    *(uint8_t*)0x7fff001ff273 = v22876;
    *(uint8_t*)0x7fff001ff272 = v22877;
    *(uint8_t*)0x7fff001ff271 = v22878;
    *(uint8_t*)0x7fff001ff270 = v22879;
    *(uint8_t*)0x7fff001ff26f = v22685;
    *(uint8_t*)0x7fff001ff26e = v22686;
    *(uint8_t*)0x7fff001ff26d = v22687;
    *(uint8_t*)0x7fff001ff26c = v22688;
    *(uint8_t*)0x7fff001ff26b = v22689;
    *(uint8_t*)0x7fff001ff26a = v22690;
    *(uint8_t*)0x7fff001ff269 = v22691;
    *(uint128_t*)0x7fff001ff268 = v23191;
    *(uint8_t*)0x7fff001ff267 = 0x0;
    *(uint8_t*)0x7fff001ff266 = 0x0;
    *(uint8_t*)0x7fff001ff265 = 0x0;
    *(uint8_t*)0x7fff001ff264 = 0x0;
    *(uint8_t*)0x7fff001ff263 = 0x0;
    *(uint8_t*)0x7fff001ff262 = 0x0;
    *(uint8_t*)0x7fff001ff261 = 0x0;
    *(uint8_t*)0x7fff001ff260 = 0x0;
    *(uint8_t*)0x7fff001ff25f = 0x0;
    *(uint8_t*)0x7fff001ff25e = 0x0;
    *(uint8_t*)0x7fff001ff25d = 0x0;
    *(uint8_t*)0x7fff001ff25c = 0x0;
    *(uint8_t*)0x7fff001ff25b = 0x0;
    *(uint8_t*)0x7fff001ff25a = 0x0;
    *(uint8_t*)0x7fff001ff259 = 0x0;
    *(uint128_t*)0x7fff001ff258 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t923;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff257 = v22628;
    *(uint8_t*)0x7fff001ff256 = v22629;
    *(uint8_t*)0x7fff001ff255 = v22630;
    *(uint8_t*)0x7fff001ff254 = v22631;
    *(uint8_t*)0x7fff001ff253 = v22632;
    *(uint8_t*)0x7fff001ff252 = v22633;
    *(uint8_t*)0x7fff001ff251 = v22634;
    *(uint8_t*)0x7fff001ff250 = v22635;
    *(uint8_t*)0x7fff001ff24f = v22617;
    *(uint8_t*)0x7fff001ff24e = v22618;
    *(uint8_t*)0x7fff001ff24d = v22619;
    *(uint8_t*)0x7fff001ff24c = v22620;
    *(uint8_t*)0x7fff001ff24b = v22621;
    *(uint8_t*)0x7fff001ff24a = v22622;
    *(uint8_t*)0x7fff001ff249 = v22623;
    *(uint128_t*)0x7fff001ff248 = v23252;
    *(uint8_t*)0x7fff001ff247 = 0x0;
    *(uint8_t*)0x7fff001ff246 = 0x0;
    *(uint8_t*)0x7fff001ff245 = 0x0;
    *(uint8_t*)0x7fff001ff244 = 0x0;
    *(uint8_t*)0x7fff001ff243 = 0x0;
    *(uint8_t*)0x7fff001ff242 = 0x0;
    *(uint8_t*)0x7fff001ff241 = 0x0;
    *(uint8_t*)0x7fff001ff240 = 0x0;
    *(uint8_t*)0x7fff001ff23f = 0x0;
    *(uint8_t*)0x7fff001ff23e = 0x0;
    *(uint8_t*)0x7fff001ff23d = 0x0;
    *(uint8_t*)0x7fff001ff23c = 0x0;
    *(uint8_t*)0x7fff001ff23b = 0x0;
    *(uint8_t*)0x7fff001ff23a = 0x0;
    *(uint8_t*)0x7fff001ff239 = 0x0;
    *(uint128_t*)0x7fff001ff238 = 0x0;
    *(uint8_t*)0x7fff001ff237 = 0x0;
    *(uint8_t*)0x7fff001ff236 = 0x0;
    *(uint8_t*)0x7fff001ff235 = 0x0;
    *(uint8_t*)0x7fff001ff234 = 0x0;
    *(uint8_t*)0x7fff001ff233 = 0x0;
    *(uint8_t*)0x7fff001ff232 = 0x0;
    *(uint8_t*)0x7fff001ff231 = 0x0;
    *(uint8_t*)0x7fff001ff230 = 0x0;
    *(uint8_t*)0x7fff001ff22f = 0x0;
    *(uint8_t*)0x7fff001ff22e = 0x0;
    *(uint8_t*)0x7fff001ff22d = 0x0;
    *(uint8_t*)0x7fff001ff22c = 0x0;
    *(uint8_t*)0x7fff001ff22b = 0x0;
    *(uint8_t*)0x7fff001ff22a = 0x0;
    *(uint8_t*)0x7fff001ff229 = 0x0;
    *(uint128_t*)0x7fff001ff228 = 0x0;
    *(uint8_t*)0x7fff001ff227 = 0x0;
    *(uint8_t*)0x7fff001ff226 = 0x0;
    *(uint8_t*)0x7fff001ff225 = 0x0;
    *(uint8_t*)0x7fff001ff224 = 0x0;
    *(uint8_t*)0x7fff001ff223 = 0x0;
    *(uint8_t*)0x7fff001ff222 = 0x0;
    *(uint8_t*)0x7fff001ff221 = 0x0;
    *(uint8_t*)0x7fff001ff220 = 0x0;
    *(uint8_t*)0x7fff001ff21f = 0x0;
    *(uint8_t*)0x7fff001ff21e = 0x0;
    *(uint8_t*)0x7fff001ff21d = 0x0;
    *(uint8_t*)0x7fff001ff21c = 0x0;
    *(uint8_t*)0x7fff001ff21b = 0x0;
    *(uint8_t*)0x7fff001ff21a = 0x0;
    *(uint8_t*)0x7fff001ff219 = 0x0;
    *(uint128_t*)0x7fff001ff218 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t924;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff217 = v22606;
    *(uint8_t*)0x7fff001ff216 = v22607;
    *(uint8_t*)0x7fff001ff215 = v22608;
    *(uint8_t*)0x7fff001ff214 = v22609;
    *(uint8_t*)0x7fff001ff213 = v22610;
    *(uint8_t*)0x7fff001ff212 = v22611;
    *(uint8_t*)0x7fff001ff211 = v22612;
    *(uint8_t*)0x7fff001ff210 = v22613;
    *(uint8_t*)0x7fff001ff20f = v2535;
    *(uint8_t*)0x7fff001ff20e = v2536;
    *(uint8_t*)0x7fff001ff20d = v2537;
    *(uint8_t*)0x7fff001ff20c = v2538;
    *(uint8_t*)0x7fff001ff20b = v2539;
    *(uint8_t*)0x7fff001ff20a = v2540;
    *(uint8_t*)0x7fff001ff209 = v2541;
    *(uint128_t*)0x7fff001ff208 = v23373;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t925;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff207 = v2543;
    *(uint8_t*)0x7fff001ff206 = v2544;
    *(uint8_t*)0x7fff001ff205 = v2545;
    *(uint8_t*)0x7fff001ff204 = v2546;
    *(uint8_t*)0x7fff001ff203 = v2547;
    *(uint8_t*)0x7fff001ff202 = v2548;
    *(uint8_t*)0x7fff001ff201 = v2549;
    *(uint8_t*)0x7fff001ff200 = v2550;
    *(uint8_t*)0x7fff001ff1ff = v22593;
    *(uint8_t*)0x7fff001ff1fe = v22594;
    *(uint8_t*)0x7fff001ff1fd = v22595;
    *(uint8_t*)0x7fff001ff1fc = v22596;
    *(uint8_t*)0x7fff001ff1fb = v22597;
    *(uint8_t*)0x7fff001ff1fa = v22598;
    *(uint8_t*)0x7fff001ff1f9 = v22599;
    *(uint128_t*)0x7fff001ff1f8 = v23404;
    *(uint8_t*)0x7fff001ff1f7 = 0x0;
    *(uint8_t*)0x7fff001ff1f6 = 0x0;
    *(uint8_t*)0x7fff001ff1f5 = 0x0;
    *(uint8_t*)0x7fff001ff1f4 = 0x0;
    *(uint8_t*)0x7fff001ff1f3 = 0x0;
    *(uint8_t*)0x7fff001ff1f2 = 0x0;
    *(uint8_t*)0x7fff001ff1f1 = 0x0;
    *(uint8_t*)0x7fff001ff1f0 = 0x0;
    *(uint8_t*)0x7fff001ff1ef = 0x0;
    *(uint8_t*)0x7fff001ff1ee = 0x0;
    *(uint8_t*)0x7fff001ff1ed = 0x0;
    *(uint8_t*)0x7fff001ff1ec = 0x0;
    *(uint8_t*)0x7fff001ff1eb = 0x0;
    *(uint8_t*)0x7fff001ff1ea = 0x0;
    *(uint8_t*)0x7fff001ff1e9 = 0x0;
    *(uint128_t*)0x7fff001ff1e8 = 0x0;
    *(uint8_t*)0x7fff001ff1e7 = 0x0;
    *(uint8_t*)0x7fff001ff1e6 = 0x0;
    *(uint8_t*)0x7fff001ff1e5 = 0x0;
    *(uint8_t*)0x7fff001ff1e4 = 0x0;
    *(uint8_t*)0x7fff001ff1e3 = 0x0;
    *(uint8_t*)0x7fff001ff1e2 = 0x0;
    *(uint8_t*)0x7fff001ff1e1 = 0x0;
    *(uint8_t*)0x7fff001ff1e0 = 0x0;
    *(uint8_t*)0x7fff001ff1df = 0x0;
    *(uint8_t*)0x7fff001ff1de = 0x0;
    *(uint8_t*)0x7fff001ff1dd = 0x0;
    *(uint8_t*)0x7fff001ff1dc = 0x0;
    *(uint8_t*)0x7fff001ff1db = 0x0;
    *(uint8_t*)0x7fff001ff1da = 0x0;
    *(uint8_t*)0x7fff001ff1d9 = 0x0;
    *(uint128_t*)0x7fff001ff1d8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t926;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1d7 = v22582;
    *(uint8_t*)0x7fff001ff1d6 = v22583;
    *(uint8_t*)0x7fff001ff1d5 = v22584;
    *(uint8_t*)0x7fff001ff1d4 = v22585;
    *(uint8_t*)0x7fff001ff1d3 = v22586;
    *(uint8_t*)0x7fff001ff1d2 = v22587;
    *(uint8_t*)0x7fff001ff1d1 = v22588;
    *(uint8_t*)0x7fff001ff1d0 = v22589;
    *(uint8_t*)0x7fff001ff1cf = v22569;
    *(uint8_t*)0x7fff001ff1ce = v22570;
    *(uint8_t*)0x7fff001ff1cd = v22571;
    *(uint8_t*)0x7fff001ff1cc = v22572;
    *(uint8_t*)0x7fff001ff1cb = v22573;
    *(uint8_t*)0x7fff001ff1ca = v22574;
    *(uint8_t*)0x7fff001ff1c9 = v22575;
    *(uint128_t*)0x7fff001ff1c8 = v23495;
    *(uint8_t*)0x7fff001ff1c7 = 0x0;
    *(uint8_t*)0x7fff001ff1c6 = 0x0;
    *(uint8_t*)0x7fff001ff1c5 = 0x0;
    *(uint8_t*)0x7fff001ff1c4 = 0x0;
    *(uint8_t*)0x7fff001ff1c3 = 0x0;
    *(uint8_t*)0x7fff001ff1c2 = 0x0;
    *(uint8_t*)0x7fff001ff1c1 = 0x0;
    *(uint8_t*)0x7fff001ff1c0 = 0x0;
    *(uint8_t*)0x7fff001ff1bf = 0x0;
    *(uint8_t*)0x7fff001ff1be = 0x0;
    *(uint8_t*)0x7fff001ff1bd = 0x0;
    *(uint8_t*)0x7fff001ff1bc = 0x0;
    *(uint8_t*)0x7fff001ff1bb = 0x0;
    *(uint8_t*)0x7fff001ff1ba = 0x0;
    *(uint8_t*)0x7fff001ff1b9 = 0x0;
    *(uint128_t*)0x7fff001ff1b8 = 0x0;
    *(uint8_t*)0x7fff001ff1b7 = 0x0;
    *(uint8_t*)0x7fff001ff1b6 = 0x0;
    *(uint8_t*)0x7fff001ff1b5 = 0x0;
    *(uint8_t*)0x7fff001ff1b4 = 0x0;
    *(uint8_t*)0x7fff001ff1b3 = 0x0;
    *(uint8_t*)0x7fff001ff1b2 = 0x0;
    *(uint8_t*)0x7fff001ff1b1 = 0x0;
    *(uint8_t*)0x7fff001ff1b0 = 0x0;
    *(uint8_t*)0x7fff001ff1af = 0x0;
    *(uint8_t*)0x7fff001ff1ae = 0x0;
    *(uint8_t*)0x7fff001ff1ad = 0x0;
    *(uint8_t*)0x7fff001ff1ac = 0x0;
    *(uint8_t*)0x7fff001ff1ab = 0x0;
    *(uint8_t*)0x7fff001ff1aa = 0x0;
    *(uint8_t*)0x7fff001ff1a9 = 0x0;
    *(uint128_t*)0x7fff001ff1a8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t927;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1a7 = v22556;
    *(uint8_t*)0x7fff001ff1a6 = v22557;
    *(uint8_t*)0x7fff001ff1a5 = v22558;
    *(uint8_t*)0x7fff001ff1a4 = v22559;
    *(uint8_t*)0x7fff001ff1a3 = v22560;
    *(uint8_t*)0x7fff001ff1a2 = v22561;
    *(uint8_t*)0x7fff001ff1a1 = v22562;
    *(uint8_t*)0x7fff001ff1a0 = v22563;
    *(uint8_t*)0x7fff001ff19f = v2401;
    *(uint8_t*)0x7fff001ff19e = v2402;
    *(uint8_t*)0x7fff001ff19d = v2403;
    *(uint8_t*)0x7fff001ff19c = v2404;
    *(uint8_t*)0x7fff001ff19b = v2405;
    *(uint8_t*)0x7fff001ff19a = v2406;
    *(uint8_t*)0x7fff001ff199 = v2407;
    *(uint128_t*)0x7fff001ff198 = v23586;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t928;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff197 = v22543;
    *(uint8_t*)0x7fff001ff196 = v22544;
    *(uint8_t*)0x7fff001ff195 = v22545;
    *(uint8_t*)0x7fff001ff194 = v22546;
    *(uint8_t*)0x7fff001ff193 = v22547;
    *(uint8_t*)0x7fff001ff192 = v22548;
    *(uint8_t*)0x7fff001ff191 = v22549;
    *(uint8_t*)0x7fff001ff190 = v22550;
    *(uint8_t*)0x7fff001ff18f = v2357;
    *(uint8_t*)0x7fff001ff18e = v2358;
    *(uint8_t*)0x7fff001ff18d = v2359;
    *(uint8_t*)0x7fff001ff18c = v2360;
    *(uint8_t*)0x7fff001ff18b = v2361;
    *(uint8_t*)0x7fff001ff18a = v2362;
    *(uint8_t*)0x7fff001ff189 = v2363;
    *(uint128_t*)0x7fff001ff188 = v23617;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t929;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff187 = v2365;
    *(uint8_t*)0x7fff001ff186 = v2366;
    *(uint8_t*)0x7fff001ff185 = v2367;
    *(uint8_t*)0x7fff001ff184 = v2368;
    *(uint8_t*)0x7fff001ff183 = v2369;
    *(uint8_t*)0x7fff001ff182 = v2370;
    *(uint8_t*)0x7fff001ff181 = v2371;
    *(uint8_t*)0x7fff001ff180 = v2372;
    *(uint8_t*)0x7fff001ff17f = v2346;
    *(uint8_t*)0x7fff001ff17e = v2347;
    *(uint8_t*)0x7fff001ff17d = v2348;
    *(uint8_t*)0x7fff001ff17c = v2349;
    *(uint8_t*)0x7fff001ff17b = v2350;
    *(uint8_t*)0x7fff001ff17a = v2351;
    *(uint8_t*)0x7fff001ff179 = v2352;
    *(uint128_t*)0x7fff001ff178 = v23648;
    *(uint8_t*)0x7fff001ff177 = 0x0;
    *(uint8_t*)0x7fff001ff176 = 0x0;
    *(uint8_t*)0x7fff001ff175 = 0x0;
    *(uint8_t*)0x7fff001ff174 = 0x0;
    *(uint8_t*)0x7fff001ff173 = 0x0;
    *(uint8_t*)0x7fff001ff172 = 0x0;
    *(uint8_t*)0x7fff001ff171 = 0x0;
    *(uint8_t*)0x7fff001ff170 = 0x0;
    *(uint8_t*)0x7fff001ff16f = 0x0;
    *(uint8_t*)0x7fff001ff16e = 0x0;
    *(uint8_t*)0x7fff001ff16d = 0x0;
    *(uint8_t*)0x7fff001ff16c = 0x0;
    *(uint8_t*)0x7fff001ff16b = 0x0;
    *(uint8_t*)0x7fff001ff16a = 0x0;
    *(uint8_t*)0x7fff001ff169 = 0x0;
    *(uint128_t*)0x7fff001ff168 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t930;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff167 = v22530;
    *(uint8_t*)0x7fff001ff166 = v22531;
    *(uint8_t*)0x7fff001ff165 = v22532;
    *(uint8_t*)0x7fff001ff164 = v22533;
    *(uint8_t*)0x7fff001ff163 = v22534;
    *(uint8_t*)0x7fff001ff162 = v22535;
    *(uint8_t*)0x7fff001ff161 = v22536;
    *(uint8_t*)0x7fff001ff160 = v22537;
    *(uint8_t*)0x7fff001ff15f = v22517;
    *(uint8_t*)0x7fff001ff15e = v22518;
    *(uint8_t*)0x7fff001ff15d = v22519;
    *(uint8_t*)0x7fff001ff15c = v22520;
    *(uint8_t*)0x7fff001ff15b = v22521;
    *(uint8_t*)0x7fff001ff15a = v22522;
    *(uint8_t*)0x7fff001ff159 = v22523;
    *(uint128_t*)0x7fff001ff158 = v23709;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t931;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff157 = v22504;
    *(uint8_t*)0x7fff001ff156 = v22505;
    *(uint8_t*)0x7fff001ff155 = v22506;
    *(uint8_t*)0x7fff001ff154 = v22507;
    *(uint8_t*)0x7fff001ff153 = v22508;
    *(uint8_t*)0x7fff001ff152 = v22509;
    *(uint8_t*)0x7fff001ff151 = v22510;
    *(uint8_t*)0x7fff001ff150 = v22511;
    *(uint8_t*)0x7fff001ff14f = v2275;
    *(uint8_t*)0x7fff001ff14e = v2276;
    *(uint8_t*)0x7fff001ff14d = v2277;
    *(uint8_t*)0x7fff001ff14c = v2278;
    *(uint8_t*)0x7fff001ff14b = v2279;
    *(uint8_t*)0x7fff001ff14a = v2280;
    *(uint8_t*)0x7fff001ff149 = v2281;
    *(uint128_t*)0x7fff001ff148 = v23740;
    *(uint8_t*)0x7fff001ff147 = 0x0;
    *(uint8_t*)0x7fff001ff146 = 0x0;
    *(uint8_t*)0x7fff001ff145 = 0x0;
    *(uint8_t*)0x7fff001ff144 = 0x0;
    *(uint8_t*)0x7fff001ff143 = 0x0;
    *(uint8_t*)0x7fff001ff142 = 0x0;
    *(uint8_t*)0x7fff001ff141 = 0x0;
    *(uint8_t*)0x7fff001ff140 = 0x0;
    *(uint8_t*)0x7fff001ff13f = 0x0;
    *(uint8_t*)0x7fff001ff13e = 0x0;
    *(uint8_t*)0x7fff001ff13d = 0x0;
    *(uint8_t*)0x7fff001ff13c = 0x0;
    *(uint8_t*)0x7fff001ff13b = 0x0;
    *(uint8_t*)0x7fff001ff13a = 0x0;
    *(uint8_t*)0x7fff001ff139 = 0x0;
    *(uint128_t*)0x7fff001ff138 = 0x0;
    *(uint8_t*)0x7fff001ff137 = 0x0;
    *(uint8_t*)0x7fff001ff136 = 0x0;
    *(uint8_t*)0x7fff001ff135 = 0x0;
    *(uint8_t*)0x7fff001ff134 = 0x0;
    *(uint8_t*)0x7fff001ff133 = 0x0;
    *(uint8_t*)0x7fff001ff132 = 0x0;
    *(uint8_t*)0x7fff001ff131 = 0x0;
    *(uint8_t*)0x7fff001ff130 = 0x0;
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x1;
    *(uint8_t*)0x7fff001ff12b = 0x7f;
    *(uint8_t*)0x7fff001ff12a = 0xff;
    *(uint8_t*)0x7fff001ff129 = 0xb6;
    *(uint128_t*)0x7fff001ff128 = 0x17fffb669;
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint8_t*)0x7fff001ff120 = 0x0;
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x0;
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint128_t*)0x7fff001ff118 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t932;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff117 = v2165;
    *(uint8_t*)0x7fff001ff116 = v2166;
    *(uint8_t*)0x7fff001ff115 = v2167;
    *(uint8_t*)0x7fff001ff114 = v2168;
    *(uint8_t*)0x7fff001ff113 = v2169;
    *(uint8_t*)0x7fff001ff112 = v2170;
    *(uint8_t*)0x7fff001ff111 = v2171;
    *(uint8_t*)0x7fff001ff110 = v2172;
    *(uint8_t*)0x7fff001ff10f = v2146;
    *(uint8_t*)0x7fff001ff10e = v2147;
    *(uint8_t*)0x7fff001ff10d = v2148;
    *(uint8_t*)0x7fff001ff10c = v2149;
    *(uint8_t*)0x7fff001ff10b = v2150;
    *(uint8_t*)0x7fff001ff10a = v2151;
    *(uint8_t*)0x7fff001ff109 = v2152;
    *(uint128_t*)0x7fff001ff108 = v23861;
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x0;
    *(uint8_t*)0x7fff001ff104 = 0x0;
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x0;
    *(uint8_t*)0x7fff001ff101 = 0x0;
    *(uint8_t*)0x7fff001ff100 = 0x0;
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint128_t*)0x7fff001ff0f8 = 0x0;
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint8_t*)0x7fff001ff0f0 = 0x0;
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint128_t*)0x7fff001ff0e8 = 0x2;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t933;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0e7 = v22491;
    *(uint8_t*)0x7fff001ff0e6 = v22492;
    *(uint8_t*)0x7fff001ff0e5 = v22493;
    *(uint8_t*)0x7fff001ff0e4 = v22494;
    *(uint8_t*)0x7fff001ff0e3 = v22495;
    *(uint8_t*)0x7fff001ff0e2 = v22496;
    *(uint8_t*)0x7fff001ff0e1 = v22497;
    *(uint8_t*)0x7fff001ff0e0 = v22498;
    *(uint8_t*)0x7fff001ff0df = v22478;
    *(uint8_t*)0x7fff001ff0de = v22479;
    *(uint8_t*)0x7fff001ff0dd = v22480;
    *(uint8_t*)0x7fff001ff0dc = v22481;
    *(uint8_t*)0x7fff001ff0db = v22482;
    *(uint8_t*)0x7fff001ff0da = v22483;
    *(uint8_t*)0x7fff001ff0d9 = v22484;
    *(uint128_t*)0x7fff001ff0d8 = v23952;

    // 0x180aadfc8: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001ff0df = t934;
    *(uint8_t*)0x7fff001ff0de = t935;
    *(uint8_t*)0x7fff001ff0dd = t936;
    *(uint8_t*)0x7fff001ff0dc = t937;
    *(uint8_t*)0x7fff001ff0db = t938;
    *(uint8_t*)0x7fff001ff0da = t939;
    *(uint8_t*)0x7fff001ff0d9 = t940;
    *(uint64_t*)0x7fff001ff0d8 = v24007;

    // 0x180aadfd9: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff27f = t941;
    *(uint8_t*)0x7fff001ff27e = t942;
    *(uint8_t*)0x7fff001ff27d = t943;
    *(uint8_t*)0x7fff001ff27c = t944;
    *(uint8_t*)0x7fff001ff27b = t945;
    *(uint8_t*)0x7fff001ff27a = t946;
    *(uint8_t*)0x7fff001ff279 = t947;
    *(uint64_t*)0x7fff001ff278 = v24028;

    // 0x181280c0f: push rbp
    *(uint8_t*)0x7fff001ff0c7 = t948;
    *(uint8_t*)0x7fff001ff0c6 = t949;
    *(uint8_t*)0x7fff001ff0c5 = t950;
    *(uint8_t*)0x7fff001ff0c4 = t951;
    *(uint8_t*)0x7fff001ff0c3 = t952;
    *(uint8_t*)0x7fff001ff0c2 = t953;
    *(uint8_t*)0x7fff001ff0c1 = t954;
    *(uint64_t*)0x7fff001ff0c0 = v23161;

    // 0x181280c39: cmp rdi, rcx
    *(bytes<0>*)<sym> = t955;

    // 0x181280c3c: setb byte ptr [rbp - 0x18]
    *(uint8_t*)0x7fff001ff0a8 = t956;
    *(uint8_t*)0x7fff001ff0a8 = t956;

    // 0x181280c4c: cmp rdi, rcx
    *(bytes<0>*)<sym> = t957;

    // 0x181280c53: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint64_t*)0x7fff001ff088 = v24131;

    // 0x181280c7f: mov eax, edi
    *(bytes<0>*)<sym> = t958;

    // 0x181280c85: mov byte ptr [rbp - 0x10], al
    *(uint8_t*)0x7fff001ff0b0 = t959;
    *(uint8_t*)0x7fff001ff0b0 = t959;

    // 0x181280c95: cmp rdi, rax
    *(bytes<0>*)<sym> = t960;

    // 0x181280d04: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001ff09f = t961;
    *(uint8_t*)0x7fff001ff09e = t962;
    *(uint8_t*)0x7fff001ff09d = t963;
    *(uint8_t*)0x7fff001ff09c = t964;
    *(uint8_t*)0x7fff001ff09b = t965;
    *(uint8_t*)0x7fff001ff09a = t966;
    *(uint8_t*)0x7fff001ff099 = t967;
    *(uint64_t*)0x7fff001ff098 = v24338;
```
