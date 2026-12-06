# Devirtualized pseudocode — chain driver_14049f206

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049f206` |
| seed | `0x9432031d74de53c5` |
| insns_emulated | `4000` |
| expected_insns | `6042` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1410a75b4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3460 |
| raw mem_writes | 4203 |
| stmts after lifting | 7663 |
| constant-only writes before fold | 4973 |
| constant-only writes after fold  | 4973 |
| byte-stores coalesced | 467 |
| stmts killed by DCE | 3956 |
| CSE duplicate RHS avoided | 37 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x34528c0000000000
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001febd0
   rip = 0x1410a75b7
```

## CSE common sub-expressions

```
    t1 = (v2844 * v2794)
    t2 = (v2846 - v2870)
    t3 = (v2882 + v2872)
    t4 = (v2898 + v2870)
    t5 = (v3067 - v2794)
    t6 = concat(extract<63:8>(v2403), 0x1)
    t7 = concat(extract<63:8>(v2054), 0x1)
    t8 = zext<?>(v3267)
    t9 = concat(extract<63:8>(v3268), 0x1)
   t10 = (v2794 - v2902)
   t11 = (v3339 + v3335)
   t12 = (v3402 - v2902)
   t13 = (v3415 + v3395)
   t14 = (v3423 - v3368)
   t15 = (v3439 + v3431)
   t16 = (v4264 + v4245)
   t17 = (v2902 + v3368)
   t18 = (v4390 * v2050)
   t19 = (v6454 ^ v4491)
   t20 = (v6462 + v4245)
   t21 = (v6469 - v6437)
   t22 = (v6437 + v4225)
   t23 = (v6493 + v6485)
   t24 = concat(extract<63:8>(v6717), 0x1)
   t25 = concat(extract<63:8>(v6717), 0x0)
   t26 = -(v6868)
   t27 = (v6898 - v6894)
   t28 = (v6894 + v6868)
   t29 = (v6924 + v6932)
   t30 = -(v6932)
   t31 = (v6870 - v7022)
   t32 = (v7034 + v7022)
   t33 = (v6868 + v7038)
   t34 = -(v7038)
   t35 = (v7172 + v7112)
   t36 = (v7197 * v2794)
   t37 = (v7203 + v2846)
   t38 = (v7298 * v7300)
   t39 = (v7312 * v7306)
   t40 = (v7314 + v7302)
   t41 = (v7300 * v7310)
   t42 = (v7336 + v7330)
   t43 = (v7306 * v7296)
   t44 = (v7355 + v7343)
   t45 = (v7357 + v7351)
   t46 = (v8723 ^ v8721)
   t47 = (v8725 * v8721)
   t48 = (v8736 >> 0x3c)
   t49 = (v8745 >> 0x20)
   t50 = (v8747 >> (zext<64>(extract<7:0>(v8738)) & 0x3f))
   t51 = (v8754 ^ v8732)
   t52 = (v8761 * v8721)
   t53 = (v8774 ^ v8772)
   t54 = (v8776 * v8772)
   t55 = (v8787 >> 0x3c)
   t56 = (v8796 >> 0x20)
   t57 = (v8798 >> (zext<64>(extract<7:0>(v8789)) & 0x3f))
   t58 = (v8805 ^ v8783)
   t59 = (v8812 * v8772)
   t60 = (v8768 ^ v8819)
   t61 = (v8861 ^ v8854)
   t62 = concat(0x0, ((v8875 == 1) ? 0x1 : 0x0))
   t63 = (v8892 ^ v8890)
   t64 = (v8894 * v8890)
   t65 = (v8905 >> 0x3c)
   t66 = (v8914 >> 0x20)
   t67 = (v8916 >> (zext<64>(extract<7:0>(v8907)) & 0x3f))
   t68 = (v8923 ^ v8901)
   t69 = (v8930 * v8890)
   t70 = (v8937 ^ v8819)
   t71 = (v8955 ^ v8948)
   t72 = concat(0x0, ((v8969 == 1) ? 0x1 : 0x0))
   t73 = (v8986 ^ v8984)
   t74 = (v8988 * v8984)
   t75 = (v8999 >> 0x3c)
   t76 = (v9008 >> 0x20)
   t77 = (v9010 >> (zext<64>(extract<7:0>(v9001)) & 0x3f))
   t78 = (v9017 ^ v8995)
   t79 = (v9024 * v8984)
   t80 = (v9031 ^ v8819)
   t81 = (v9042 ^ v9035)
   t82 = concat(0x0, ((v9049 == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v9055)
   t84 = (v9117 ^ v9115)
   t85 = (v9121 * v9115)
   t86 = (v9132 >> 0x3c)
   t87 = (v9141 >> 0x20)
   t88 = (v9143 >> (zext<64>(extract<7:0>(v9134)) & 0x3f))
   t89 = (v9150 ^ v9128)
   t90 = (v9168 ^ v9166)
   t91 = (v9170 * v9166)
   t92 = (v9181 >> 0x3c)
   t93 = (v9190 >> 0x20)
   t94 = (v9192 >> (zext<64>(extract<7:0>(v9183)) & 0x3f))
   t95 = (v9164 * v9115)
   t96 = (v9199 ^ v9177)
   t97 = (v9210 * v9166)
   t98 = (v9217 ^ v9206)
   t99 = concat(0x0, ((v9286 == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v9290)
  t101 = (v9313 ^ v9300)
  t102 = (v9315 * v9300)
  t103 = (v9326 >> 0x3c)
  t104 = (v9335 >> 0x20)
  t105 = (v9337 >> (zext<64>(extract<7:0>(v9328)) & 0x3f))
  t106 = (v9344 ^ v9322)
  t107 = (v9351 * v9300)
  t108 = (v9358 ^ v9206)
  t109 = concat(0x0, ((v9404 == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v9408)
  t111 = (v9420 ^ v9418)
  t112 = (v9422 * v9418)
  t113 = (v9433 >> 0x3c)
  t114 = (v9442 >> 0x20)
  t115 = (v9444 >> (zext<64>(extract<7:0>(v9435)) & 0x3f))
  t116 = (v9451 ^ v9429)
  t117 = (v9458 * v9418)
  t118 = (v9465 ^ v9206)
  t119 = concat(0x0, ((v9484 == 1) ? 0x1 : 0x0))
  t120 = zext<?>(v9499)
  t121 = (v9550 ^ v9548)
  t122 = (v9554 * v9548)
  t123 = (v9565 >> 0x3c)
  t124 = (v9574 >> 0x20)
  t125 = (v9576 >> (zext<64>(extract<7:0>(v9567)) & 0x3f))
  t126 = (v9583 ^ v9561)
  t127 = (v9599 ^ v9597)
  t128 = (v9601 * v9597)
  t129 = (v9612 >> 0x3c)
  t130 = (v9621 >> 0x20)
  t131 = (v9623 >> (zext<64>(extract<7:0>(v9614)) & 0x3f))
  t132 = (v9590 * v9548)
  t133 = (v9630 ^ v9608)
  t134 = (v9641 * v9597)
  t135 = (v9648 ^ v9637)
  t136 = (v9661 ^ v9659)
  t137 = (v9674 * v9659)
  t138 = (v9685 >> 0x3c)
  t139 = (v9694 >> 0x20)
  t140 = (v9696 >> (zext<64>(extract<7:0>(v9687)) & 0x3f))
  t141 = (v9710 ^ v9652)
  t142 = (v9703 ^ v9681)
  t143 = (v9719 * v9659)
  t144 = (v9726 ^ v9637)
  t145 = (v9737 ^ v9730)
  t146 = (v9739 | v9712)
  t147 = (v9755 ^ v9753)
  t148 = (v9757 * v9753)
  t149 = (v9768 >> 0x3c)
  t150 = (v9777 >> 0x20)
  t151 = (v9779 >> (zext<64>(extract<7:0>(v9770)) & 0x3f))
  t152 = (v9786 ^ v9764)
  t153 = (v9793 * v9753)
  t154 = (v9800 ^ v9637)
  t155 = (v9811 ^ v9804)
  t156 = (v9813 | v9746)
  t157 = concat(0x0, ((v9843 == 1) ? 0x1 : 0x0))
  t158 = (v9044 | v8870)
  t159 = (v9883 | v8964)
  t160 = concat(0x0, ((v10046 == 0) ? 0x1 : 0x0))
  t161 = concat(0x0, (((v10046 == 0) ? 0x1 : 0x0) | 0x1))
  t162 = concat(0x0, ((((v10046 == 0) ? 0x1 : 0x0) | 0x1) & 0xe9))
  t163 = zext<?>(v10065)
  t164 = (v10075 * v10068)
  t165 = (v10081 + v10077)
  t166 = (v10091 * v2051)
  t167 = (v8719 ^ v10384)
  t168 = (v10386 * v10384)
  t169 = (v10397 >> 0x3c)
  t170 = (v10406 >> 0x20)
  t171 = (v10408 >> (zext<64>(extract<7:0>(v10399)) & 0x3f))
  t172 = (v10415 ^ v10393)
  t173 = (v10442 * v10384)
  t174 = (v10449 ^ v8819)
  t175 = (v10496 + v10488)
  t176 = (v10518 ^ v10539)
  t177 = (v10541 * v10539)
  t178 = (v10552 >> 0x3c)
  t179 = (v10561 >> 0x20)
  t180 = (v10563 >> (zext<64>(extract<7:0>(v10554)) & 0x3f))
  t181 = (v10570 ^ v10548)
  t182 = (v10577 * v10539)
  t183 = (v10584 ^ v9206)
  t184 = (v10629 ^ v10627)
  t185 = (v10631 * v10627)
  t186 = (v10642 >> 0x3c)
  t187 = (v10651 >> 0x20)
  t188 = (v10653 >> (zext<64>(extract<7:0>(v10644)) & 0x3f))
  t189 = (v10667 + v10619)
  t190 = (v10660 ^ v10638)
  t191 = (v10677 * v10627)
  t192 = (v10684 ^ v9637)
  t193 = (v10757 + v10749)
  t194 = (v10818 * v10814)
  t195 = (v10806 + v10820)
  t196 = (v10847 * v10816)
  t197 = (v10945 * v10947)
  t198 = (v10949 - v10953)
  t199 = (v10947 - v10953)
  t200 = (v11065 * v11067)
  t201 = (v11097 * v11067)
  t202 = (v11067 * v11077)
  t203 = (v11222 * v11224)
  t204 = (v11230 * v11224)
  t205 = (v11241 * v11224)
  t206 = zext<?>(v11500)
  t207 = zext<?>(v11510)
  t208 = zext<?>(v11513)
  t209 = (v11548 + v10588)
  t210 = zext<?>(v11621)
  t211 = (v11556 >> 0x20)
  t212 = zext<?>(v11668)
  t213 = (v13247 ^ v13243)
  t214 = (v13249 * v13243)
  t215 = (v13260 >> 0x3c)
  t216 = (v13269 >> 0x20)
  t217 = (v13271 >> (zext<64>(extract<7:0>(v13262)) & 0x3f))
  t218 = (v13287 ^ v13285)
  t219 = (v13289 * v13285)
  t220 = (v13300 >> 0x3c)
  t221 = (v13309 >> 0x20)
  t222 = (v13311 >> (zext<64>(extract<7:0>(v13302)) & 0x3f))
  t223 = (v13278 ^ v13256)
  t224 = (v13325 * v13243)
  t225 = (v13318 ^ v13296)
  t226 = (v13336 * v13285)
  t227 = (v13332 ^ v13343)
  t228 = concat(0x268c4dd91c992e, ((v13362 == 1) ? 0x1 : 0x0))
  t229 = (v13383 ^ v13370)
  t230 = (v13385 * v13370)
  t231 = (v13396 >> 0x3c)
  t232 = (v13405 >> 0x20)
  t233 = (v13407 >> (zext<64>(extract<7:0>(v13398)) & 0x3f))
  t234 = (v13414 ^ v13392)
  t235 = (v13421 * v13370)
  t236 = (v13428 ^ v13343)
  t237 = concat(0x0, ((v13465 == 1) ? 0x1 : 0x0))
  t238 = (v13484 ^ v13482)
  t239 = (v13486 * v13482)
  t240 = (v13497 >> 0x3c)
  t241 = (v13506 >> 0x20)
  t242 = (v13508 >> (zext<64>(extract<7:0>(v13499)) & 0x3f))
  t243 = (v13515 ^ v13493)
  t244 = (v13522 * v13482)
  t245 = zext<?>(v13533)
  t246 = concat(extract<63:8>(v13534), (((v13362 == 1) ? 0x1 : 0x0) & ((v13465 == 1) ? 0x1 : 0x0)))
  t247 = concat(extract<63:8>(v13534), 0x0)
  t248 = (v13529 ^ v13343)
  t249 = concat(0x0, ((v13569 == 1) ? 0x1 : 0x0))
  t250 = (v14068 ^ v14066)
  t251 = (v14070 * v14066)
  t252 = (v14081 >> 0x3c)
  t253 = (v14090 >> 0x20)
  t254 = (v14092 >> (zext<64>(extract<7:0>(v14083)) & 0x3f))
  t255 = (v14099 ^ v14077)
  t256 = (v14119 * v14066)
  t257 = (v14132 ^ v14130)
  t258 = (v14134 * v14130)
  t259 = (v14145 >> 0x3c)
  t260 = (v14154 >> 0x20)
  t261 = (v14156 >> (zext<64>(extract<7:0>(v14147)) & 0x3f))
  t262 = (v14163 ^ v14141)
  t263 = (v14170 * v14130)
  t264 = (v14177 ^ v14126)
  t265 = concat(extract<63:8>(v13806), ((v14248 == 1) ? 0x1 : 0x0))
  t266 = (v14258 ^ v14256)
  t267 = (v14260 * v14256)
  t268 = (v14271 >> 0x3c)
  t269 = (v14280 >> 0x20)
  t270 = (v14282 >> (zext<64>(extract<7:0>(v14273)) & 0x3f))
  t271 = (v14289 ^ v14267)
  t272 = (v14296 * v14256)
  t273 = (v14303 ^ v14126)
  t274 = concat(0x7fff001fee, ((v14322 == 1) ? 0x1 : 0x0))
  t275 = (v14332 ^ v14330)
  t276 = (v14334 * v14330)
  t277 = (v14345 >> 0x3c)
  t278 = (v14354 >> 0x20)
  t279 = (v14356 >> (zext<64>(extract<7:0>(v14347)) & 0x3f))
  t280 = (v14363 ^ v14341)
  t281 = (v14370 * v14330)
  t282 = (v14377 ^ v14126)
  t283 = concat(extract<63:8>(v14341), ((v14396 == 1) ? 0x1 : 0x0))
  t284 = (v14064 ^ v14404)
  t285 = (v14406 * v14404)
  t286 = (v14417 >> 0x3c)
  t287 = (v14426 >> 0x20)
  t288 = (v14428 >> (zext<64>(extract<7:0>(v14419)) & 0x3f))
  t289 = (v14435 ^ v14413)
  t290 = (v14442 * v14404)
  t291 = (v14449 ^ v14126)
  t292 = (v14489 + v14481)
  t293 = concat(0x7fff001fee, (((v14322 == 1) ? 0x1 : 0x0) & ((v14248 == 1) ? 0x1 : 0x0)))
  t294 = concat(0x7fff001fee, ((((v14322 == 1) ? 0x1 : 0x0) & ((v14248 == 1) ? 0x1 : 0x0)) & ((v14396 == 1) ? 0x1 : 0x0)))
  t295 = zext<?>(v14514)
  t296 = (v15064 ^ v15062)
  t297 = (v15066 * v15062)
  t298 = (v15077 >> 0x3c)
  t299 = (v15086 >> 0x20)
  t300 = (v15090 >> (zext<64>(extract<7:0>(v15079)) & 0x3f))
  t301 = (v15097 ^ v15088)
  t302 = (v15114 * v15062)
  t303 = (v15121 ^ v13343)
  t304 = (v15168 + v15125)
  t305 = (v15269 + v15261)
  t306 = concat(0x541859fe05c590, ((v14248 == 1) ? 0x1 : 0x0))
  t307 = concat(0x0, ((v14396 == 1) ? 0x1 : 0x0))
  t308 = concat(0x0, (((v14396 == 1) ? 0x1 : 0x0) & ((v14322 == 1) ? 0x1 : 0x0)))
  t309 = zext<?>(v15669)
  t310 = concat(extract<63:8>(v15670), 0x0)
  t311 = concat(0xab68c941b71dd5, (((v13362 == 1) ? 0x1 : 0x0) & ((v13465 == 1) ? 0x1 : 0x0)))
  t312 = (v15781 + v14453)
  t313 = (v15789 >> 0x8)
  t314 = (v15905 - v15846)
  t315 = (v16122 * v16096)
  t316 = (v16128 * v16096)
  t317 = zext<?>(v16776)
  t318 = concat(extract<63:8>(v16777), 0x0)
  t319 = (v16799 - v16752)
  t320 = concat(0x0, extract<7:0>(v15789))
  t321 = concat(0x0, (extract<7:0>(v15789) - 0x36))
  t322 = (v17041 >> 0x38)
  t323 = concat(extract<63:8>(v17043), (extract<7:0>(v17043) - 0x36))
  t324 = concat(extract<63:16>(v17043), 0x0)
  t325 = zext<?>(v17317)
  t326 = zext<?>(v17432)
  t327 = zext<?>(v17509)
  t328 = zext<?>(v17624)
  t329 = zext<?>(v17853)
  t330 = zext<?>(v17892)
  t331 = zext<?>(v18007)
  t332 = zext<?>(v18122)
  t333 = (v20332 ^ v20328)
  t334 = (v20334 * v20328)
  t335 = (v20345 >> 0x3c)
  t336 = (v20354 >> 0x20)
  t337 = (v20356 >> (zext<64>(extract<7:0>(v20347)) & 0x3f))
  t338 = (v20363 ^ v20341)
  t339 = (v20390 * v20328)
  t340 = (v20403 ^ v20401)
  t341 = (v20405 * v20401)
  t342 = (v20416 >> 0x3c)
  t343 = (v20425 >> 0x20)
  t344 = (v20427 >> (zext<64>(extract<7:0>(v20418)) & 0x3f))
  t345 = (v20434 ^ v20412)
  t346 = (v20441 * v20401)
  t347 = (v20448 ^ v20397)
  t348 = (v20473 ^ v20466)
  t349 = concat(0xa9255e3e034eca, ((v20480 == 1) ? 0x1 : 0x0))
  t350 = (v20501 ^ v20499)
  t351 = (v20505 * v20499)
  t352 = (v20516 >> 0x3c)
  t353 = (v20525 >> 0x20)
  t354 = (v20527 >> (zext<64>(extract<7:0>(v20518)) & 0x3f))
  t355 = (v20534 ^ v20512)
  t356 = (v20541 * v20499)
  t357 = (v20548 ^ v20397)
  t358 = (v20559 ^ v20552)
  t359 = concat(0x0, ((v20573 == 1) ? 0x1 : 0x0))
  t360 = zext<?>(v20588)
  t361 = (v20600 ^ v20598)
  t362 = (v20602 * v20598)
  t363 = (v20613 >> 0x3c)
  t364 = (v20622 >> 0x20)
  t365 = (v20624 >> (zext<64>(extract<7:0>(v20615)) & 0x3f))
  t366 = (v20631 ^ v20609)
  t367 = (v20638 * v20598)
  t368 = (v20645 ^ v20397)
  t369 = concat(extract<63:8>(v20656), (((v20573 == 1) ? 0x1 : 0x0) & ((v20480 == 1) ? 0x1 : 0x0)))
  t370 = (v20665 ^ v20649)
  t371 = concat(0x0, ((v20672 == 1) ? 0x1 : 0x0))
  t372 = zext<?>(v20697)
  t373 = zext<?>(v20707)
  t374 = zext<?>(v20715)
  t375 = (v20817 * v20723)
  t376 = (v20954 - v20871)
  t377 = (v21311 - v20871)
  t378 = (v21329 + v21321)
  t379 = (v21439 - v20871)
  t380 = (v21465 + v21457)
  t381 = (v21509 - v21501)
  t382 = (v21523 ^ v21519)
  t383 = (v21525 * v21519)
  t384 = (v21536 >> 0x3c)
  t385 = (v21545 >> 0x20)
  t386 = (v21547 >> (zext<64>(extract<7:0>(v21538)) & 0x3f))
  t387 = (v21563 ^ v21561)
  t388 = (v21565 * v21561)
  t389 = (v21576 >> 0x3c)
  t390 = (v21585 >> 0x20)
  t391 = (v21587 >> (zext<64>(extract<7:0>(v21578)) & 0x3f))
  t392 = (v21554 ^ v21532)
  t393 = (v21601 * v21519)
  t394 = (v21594 ^ v21572)
  t395 = (v21612 * v21561)
  t396 = (v21608 ^ v21619)
  t397 = (v21630 ^ v21623)
  t398 = (v21641 ^ v21639)
  t399 = (v21643 * v21639)
  t400 = (v21654 >> 0x3c)
  t401 = (v21663 >> 0x20)
  t402 = (v21665 >> (zext<64>(extract<7:0>(v21656)) & 0x3f))
  t403 = (v21672 ^ v21650)
  t404 = (v21679 * v21639)
  t405 = (v21686 ^ v21619)
  t406 = (v21697 ^ v21690)
  t407 = (v21699 | v21632)
  t408 = concat(0x1b563b, ((v21741 == 1) ? 0x1 : 0x0))
  t409 = (v21754 ^ v21752)
  t410 = (v21756 * v21752)
  t411 = (v21767 >> 0x3c)
  t412 = (v21776 >> 0x20)
  t413 = (v21778 >> (zext<64>(extract<7:0>(v21769)) & 0x3f))
  t414 = (v21785 ^ v21763)
  t415 = (v21792 * v21752)
  t416 = (v21799 ^ v21619)
  t417 = concat(0x0, ((v21818 == 1) ? 0x1 : 0x0))
  t418 = (v21521 ^ v21835)
  t419 = (v21837 * v21835)
  t420 = (v21848 >> 0x3c)
  t421 = (v21857 >> 0x20)
  t422 = (v21859 >> (zext<64>(extract<7:0>(v21850)) & 0x3f))
  t423 = (v21866 ^ v21844)
  t424 = (v21873 * v21835)
  t425 = (v21880 ^ v21619)
  t426 = (v21884 - v20871)
  t427 = (v21931 + v21923)
  t428 = (v20871 + v18418)
  t429 = (v21965 + v22032)
  t430 = (v22197 * v22199)
  t431 = (v22199 - v22189)
  t432 = (v22216 + v22224)
  t433 = (v22236 * v22226)
  t434 = (v22201 - v22189)
  t435 = (v22242 - v22238)
  t436 = (v22250 + v22224)
  t437 = (v22226 - v22238)
  t438 = (v22238 + v22189)
  t439 = (v22335 + v22327)
  t440 = (v22458 * v22448)
  t441 = -(v22465)
  t442 = (v22735 - v22727)
  t443 = -(v22727)
  t444 = (v23393 * v20716)
  t445 = (v23375 - v23401)
  t446 = (v23413 + v23401)
  t447 = (v23431 + v23405)
  t448 = (v23465 + v23447)
  t449 = (v23497 + v23489)
  t450 = extract<63:56>(v2048)
  t451 = extract<55:48>(v2048)
  t452 = extract<47:40>(v2048)
  t453 = extract<39:32>(v2048)
  t454 = extract<31:24>(v2048)
  t455 = extract<23:16>(v2048)
  t456 = extract<15:8>(v2048)
  t457 = extract<63:56>(v2050)
  t458 = extract<55:48>(v2050)
  t459 = extract<47:40>(v2050)
  t460 = extract<39:32>(v2050)
  t461 = extract<31:24>(v2050)
  t462 = extract<23:16>(v2050)
  t463 = extract<15:8>(v2050)
  t464 = extract<63:56>(v2054)
  t465 = extract<55:48>(v2054)
  t466 = extract<47:40>(v2054)
  t467 = extract<39:32>(v2054)
  t468 = extract<31:24>(v2054)
  t469 = extract<23:16>(v2054)
  t470 = extract<15:8>(v2054)
  t471 = extract<63:56>(v2058)
  t472 = extract<55:48>(v2058)
  t473 = extract<47:40>(v2058)
  t474 = extract<39:32>(v2058)
  t475 = extract<31:24>(v2058)
  t476 = extract<23:16>(v2058)
  t477 = extract<15:8>(v2058)
  t478 = extract<63:56>(v2056)
  t479 = extract<55:48>(v2056)
  t480 = extract<47:40>(v2056)
  t481 = extract<39:32>(v2056)
  t482 = extract<31:24>(v2056)
  t483 = extract<23:16>(v2056)
  t484 = extract<15:8>(v2056)
  t485 = extract<63:56>(v2051)
  t486 = extract<55:48>(v2051)
  t487 = extract<47:40>(v2051)
  t488 = extract<39:32>(v2051)
  t489 = extract<31:24>(v2051)
  t490 = extract<23:16>(v2051)
  t491 = extract<15:8>(v2051)
  t492 = extract<63:56>(v2053)
  t493 = extract<55:48>(v2053)
  t494 = extract<47:40>(v2053)
  t495 = extract<39:32>(v2053)
  t496 = extract<31:24>(v2053)
  t497 = extract<23:16>(v2053)
  t498 = extract<15:8>(v2053)
  t499 = extract<63:56>(v2055)
  t500 = extract<55:48>(v2055)
  t501 = extract<47:40>(v2055)
  t502 = extract<39:32>(v2055)
  t503 = extract<31:24>(v2055)
  t504 = extract<23:16>(v2055)
  t505 = extract<15:8>(v2055)
  t506 = extract<63:56>(v2057)
  t507 = extract<55:48>(v2057)
  t508 = extract<47:40>(v2057)
  t509 = extract<39:32>(v2057)
  t510 = extract<31:24>(v2057)
  t511 = extract<23:16>(v2057)
  t512 = extract<15:8>(v2057)
  t513 = extract<63:56>(v2403)
  t514 = extract<55:48>(v2403)
  t515 = extract<47:40>(v2403)
  t516 = extract<39:32>(v2403)
  t517 = extract<31:24>(v2403)
  t518 = extract<23:16>(v2403)
  t519 = extract<15:8>(v2403)
  t520 = extract<63:56>(v2059)
  t521 = extract<55:48>(v2059)
  t522 = extract<47:40>(v2059)
  t523 = extract<39:32>(v2059)
  t524 = extract<31:24>(v2059)
  t525 = extract<23:16>(v2059)
  t526 = extract<15:8>(v2059)
  t527 = extract<63:56>(v2049)
  t528 = extract<55:48>(v2049)
  t529 = extract<47:40>(v2049)
  t530 = extract<39:32>(v2049)
  t531 = extract<31:24>(v2049)
  t532 = extract<23:16>(v2049)
  t533 = extract<15:8>(v2049)
  t534 = extract<63:56>(v2846)
  t535 = extract<55:48>(v2846)
  t536 = extract<47:40>(v2846)
  t537 = extract<39:32>(v2846)
  t538 = extract<31:24>(v2846)
  t539 = extract<23:16>(v2846)
  t540 = extract<15:8>(v2846)
  t541 = extract<63:56>(v2794)
  t542 = extract<55:48>(v2794)
  t543 = extract<47:40>(v2794)
  t544 = extract<39:32>(v2794)
  t545 = extract<31:24>(v2794)
  t546 = extract<23:16>(v2794)
  t547 = extract<15:8>(v2794)
  t548 = extract<31:0>(v3210)
  t549 = extract<63:56>(v4266)
  t550 = extract<55:48>(v4266)
  t551 = extract<47:40>(v4266)
  t552 = extract<39:32>(v4266)
  t553 = extract<31:24>(v4266)
  t554 = extract<23:16>(v4266)
  t555 = extract<15:8>(v4266)
  t556 = extract<63:56>(v4398)
  t557 = extract<55:48>(v4398)
  t558 = extract<47:40>(v4398)
  t559 = extract<39:32>(v4398)
  t560 = extract<31:24>(v4398)
  t561 = extract<23:16>(v4398)
  t562 = extract<15:8>(v4398)
  t563 = extract<63:56>(v4426)
  t564 = extract<55:48>(v4426)
  t565 = extract<47:40>(v4426)
  t566 = extract<39:32>(v4426)
  t567 = extract<31:24>(v4426)
  t568 = extract<23:16>(v4426)
  t569 = extract<15:8>(v4426)
  t570 = extract<63:56>(v4439)
  t571 = extract<55:48>(v4439)
  t572 = extract<47:40>(v4439)
  t573 = extract<39:32>(v4439)
  t574 = extract<31:24>(v4439)
  t575 = extract<23:16>(v4439)
  t576 = extract<15:8>(v4439)
  t577 = extract<63:56>(v4452)
  t578 = extract<55:48>(v4452)
  t579 = extract<47:40>(v4452)
  t580 = extract<39:32>(v4452)
  t581 = extract<31:24>(v4452)
  t582 = extract<23:16>(v4452)
  t583 = extract<15:8>(v4452)
  t584 = extract<63:56>(v4465)
  t585 = extract<55:48>(v4465)
  t586 = extract<47:40>(v4465)
  t587 = extract<39:32>(v4465)
  t588 = extract<31:24>(v4465)
  t589 = extract<23:16>(v4465)
  t590 = extract<15:8>(v4465)
  t591 = extract<63:56>(v4478)
  t592 = extract<55:48>(v4478)
  t593 = extract<47:40>(v4478)
  t594 = extract<39:32>(v4478)
  t595 = extract<31:24>(v4478)
  t596 = extract<23:16>(v4478)
  t597 = extract<15:8>(v4478)
  t598 = extract<63:56>(v4491)
  t599 = extract<55:48>(v4491)
  t600 = extract<47:40>(v4491)
  t601 = extract<39:32>(v4491)
  t602 = extract<31:24>(v4491)
  t603 = extract<23:16>(v4491)
  t604 = extract<15:8>(v4491)
  t605 = extract<63:56>(v4504)
  t606 = extract<55:48>(v4504)
  t607 = extract<47:40>(v4504)
  t608 = extract<39:32>(v4504)
  t609 = extract<31:24>(v4504)
  t610 = extract<23:16>(v4504)
  t611 = extract<15:8>(v4504)
  t612 = extract<63:56>(v6509)
  t613 = extract<55:48>(v6509)
  t614 = extract<47:40>(v6509)
  t615 = extract<39:32>(v6509)
  t616 = extract<31:24>(v6509)
  t617 = extract<23:16>(v6509)
  t618 = extract<15:8>(v6509)
  t619 = extract<63:56>(v6717)
  t620 = extract<55:48>(v6717)
  t621 = extract<47:40>(v6717)
  t622 = extract<39:32>(v6717)
  t623 = extract<31:24>(v6717)
  t624 = extract<23:16>(v6717)
  t625 = extract<15:8>(v6717)
  t626 = extract<63:56>(v6770)
  t627 = extract<55:48>(v6770)
  t628 = extract<47:40>(v6770)
  t629 = extract<39:32>(v6770)
  t630 = extract<31:24>(v6770)
  t631 = extract<23:16>(v6770)
  t632 = extract<15:8>(v6770)
  t633 = extract<63:56>(v6805)
  t634 = extract<55:48>(v6805)
  t635 = extract<47:40>(v6805)
  t636 = extract<39:32>(v6805)
  t637 = extract<31:24>(v6805)
  t638 = extract<23:16>(v6805)
  t639 = extract<15:8>(v6805)
  t640 = extract<63:56>(v6958)
  t641 = extract<55:48>(v6958)
  t642 = extract<47:40>(v6958)
  t643 = extract<39:32>(v6958)
  t644 = extract<31:24>(v6958)
  t645 = extract<23:16>(v6958)
  t646 = extract<15:8>(v6958)
  t647 = extract<63:56>(v6993)
  t648 = extract<55:48>(v6993)
  t649 = extract<47:40>(v6993)
  t650 = extract<39:32>(v6993)
  t651 = extract<31:24>(v6993)
  t652 = extract<23:16>(v6993)
  t653 = extract<15:8>(v6993)
  t654 = extract<63:56>(v7176)
  t655 = extract<55:48>(v7176)
  t656 = extract<47:40>(v7176)
  t657 = extract<39:32>(v7176)
  t658 = extract<31:24>(v7176)
  t659 = extract<23:16>(v7176)
  t660 = extract<15:8>(v7176)
  t661 = extract<63:56>(v7207)
  t662 = extract<55:48>(v7207)
  t663 = extract<47:40>(v7207)
  t664 = extract<39:32>(v7207)
  t665 = extract<31:24>(v7207)
  t666 = extract<23:16>(v7207)
  t667 = extract<15:8>(v7207)
  t668 = extract<63:56>(v7242)
  t669 = extract<55:48>(v7242)
  t670 = extract<47:40>(v7242)
  t671 = extract<39:32>(v7242)
  t672 = extract<31:24>(v7242)
  t673 = extract<23:16>(v7242)
  t674 = extract<15:8>(v7242)
  t675 = extract<63:56>(v7277)
  t676 = extract<55:48>(v7277)
  t677 = extract<47:40>(v7277)
  t678 = extract<39:32>(v7277)
  t679 = extract<31:24>(v7277)
  t680 = extract<23:16>(v7277)
  t681 = extract<15:8>(v7277)
  t682 = extract<63:56>(v7377)
  t683 = extract<55:48>(v7377)
  t684 = extract<47:40>(v7377)
  t685 = extract<39:32>(v7377)
  t686 = extract<31:24>(v7377)
  t687 = extract<23:16>(v7377)
  t688 = extract<15:8>(v7377)
  t689 = extract<63:56>(v8159)
  t690 = extract<55:48>(v8159)
  t691 = extract<47:40>(v8159)
  t692 = extract<39:32>(v8159)
  t693 = extract<31:24>(v8159)
  t694 = extract<23:16>(v8159)
  t695 = extract<15:8>(v8159)
  t696 = extract<63:56>(v8870)
  t697 = extract<55:48>(v8870)
  t698 = extract<47:40>(v8870)
  t699 = extract<39:32>(v8870)
  t700 = extract<31:24>(v8870)
  t701 = extract<23:16>(v8870)
  t702 = extract<15:8>(v8870)
  t703 = extract<63:56>(v8964)
  t704 = extract<55:48>(v8964)
  t705 = extract<47:40>(v8964)
  t706 = extract<39:32>(v8964)
  t707 = extract<31:24>(v8964)
  t708 = extract<23:16>(v8964)
  t709 = extract<15:8>(v8964)
  t710 = (extract<31:0>(v9053) & extract<31:0>(v8982))
  t711 = (v9264 - v9271)
  t712 = extract<31:0>(v9288)
  t713 = extract<63:56>(v9119)
  t714 = extract<55:48>(v9119)
  t715 = extract<47:40>(v9119)
  t716 = extract<39:32>(v9119)
  t717 = extract<31:24>(v9119)
  t718 = extract<23:16>(v9119)
  t719 = extract<15:8>(v9119)
  t720 = extract<63:56>(v9206)
  t721 = extract<55:48>(v9206)
  t722 = extract<47:40>(v9206)
  t723 = extract<39:32>(v9206)
  t724 = extract<31:24>(v9206)
  t725 = extract<23:16>(v9206)
  t726 = extract<15:8>(v9206)
  t727 = (v9371 - v9389)
  t728 = extract<31:0>(v9406)
  t729 = (v9469 - v9476)
  t730 = ((v9484 == 1) ? 0x1 : 0x0)
  t731 = extract<31:0>(v9488)
  t732 = (v9408 & extract<31:0>(v9488))
  t733 = extract<63:56>(v9552)
  t734 = extract<55:48>(v9552)
  t735 = extract<47:40>(v9552)
  t736 = extract<39:32>(v9552)
  t737 = extract<31:24>(v9552)
  t738 = extract<23:16>(v9552)
  t739 = extract<15:8>(v9552)
  t740 = ((((v10046 == 0) ? 0x1 : 0x0) | 0x1) & 0xe9)
  t741 = zext<?>(v10064)
  t742 = extract<63:56>(v10111)
  t743 = extract<55:48>(v10111)
  t744 = extract<47:40>(v10111)
  t745 = extract<39:32>(v10111)
  t746 = extract<31:24>(v10111)
  t747 = extract<23:16>(v10111)
  t748 = extract<15:8>(v10111)
  t749 = extract<63:56>(v10126)
  t750 = extract<55:48>(v10126)
  t751 = extract<47:40>(v10126)
  t752 = extract<39:32>(v10126)
  t753 = extract<31:24>(v10126)
  t754 = extract<23:16>(v10126)
  t755 = extract<15:8>(v10126)
  t756 = extract<63:56>(v10154)
  t757 = extract<55:48>(v10154)
  t758 = extract<47:40>(v10154)
  t759 = extract<39:32>(v10154)
  t760 = extract<31:24>(v10154)
  t761 = extract<23:16>(v10154)
  t762 = extract<15:8>(v10154)
  t763 = extract<63:56>(v10167)
  t764 = extract<55:48>(v10167)
  t765 = extract<47:40>(v10167)
  t766 = extract<39:32>(v10167)
  t767 = extract<31:24>(v10167)
  t768 = extract<23:16>(v10167)
  t769 = extract<15:8>(v10167)
  t770 = extract<63:56>(v10180)
  t771 = extract<55:48>(v10180)
  t772 = extract<47:40>(v10180)
  t773 = extract<39:32>(v10180)
  t774 = extract<31:24>(v10180)
  t775 = extract<23:16>(v10180)
  t776 = extract<15:8>(v10180)
  t777 = extract<63:56>(v10193)
  t778 = extract<55:48>(v10193)
  t779 = extract<47:40>(v10193)
  t780 = extract<39:32>(v10193)
  t781 = extract<31:24>(v10193)
  t782 = extract<23:16>(v10193)
  t783 = extract<15:8>(v10193)
  t784 = extract<63:56>(v10335)
  t785 = extract<55:48>(v10335)
  t786 = extract<47:40>(v10335)
  t787 = extract<39:32>(v10335)
  t788 = extract<31:24>(v10335)
  t789 = extract<23:16>(v10335)
  t790 = extract<15:8>(v10335)
  t791 = extract<63:56>(v10520)
  t792 = extract<55:48>(v10520)
  t793 = extract<47:40>(v10520)
  t794 = extract<39:32>(v10520)
  t795 = extract<31:24>(v10520)
  t796 = extract<23:16>(v10520)
  t797 = extract<15:8>(v10520)
  t798 = extract<63:56>(v10995)
  t799 = extract<55:48>(v10995)
  t800 = extract<47:40>(v10995)
  t801 = extract<39:32>(v10995)
  t802 = extract<31:24>(v10995)
  t803 = extract<23:16>(v10995)
  t804 = extract<15:8>(v10995)
  t805 = extract<63:56>(v11151)
  t806 = extract<55:48>(v11151)
  t807 = extract<47:40>(v11151)
  t808 = extract<39:32>(v11151)
  t809 = extract<31:24>(v11151)
  t810 = extract<23:16>(v11151)
  t811 = extract<15:8>(v11151)
  t812 = extract<63:56>(v11201)
  t813 = extract<55:48>(v11201)
  t814 = extract<47:40>(v11201)
  t815 = extract<39:32>(v11201)
  t816 = extract<31:24>(v11201)
  t817 = extract<23:16>(v11201)
  t818 = extract<15:8>(v11201)
  t819 = extract<63:56>(v11365)
  t820 = extract<55:48>(v11365)
  t821 = extract<47:40>(v11365)
  t822 = extract<39:32>(v11365)
  t823 = extract<31:24>(v11365)
  t824 = extract<23:16>(v11365)
  t825 = extract<15:8>(v11365)
  t826 = extract<63:56>(v11426)
  t827 = extract<55:48>(v11426)
  t828 = extract<47:40>(v11426)
  t829 = extract<39:32>(v11426)
  t830 = extract<31:24>(v11426)
  t831 = extract<23:16>(v11426)
  t832 = extract<15:8>(v11426)
  t833 = (v11510 & extract<31:0>(v9288))
  t834 = (0xeaba4312 + extract<31:0>(v11556))
  t835 = (extract<31:0>(v11661) - 0x403b8838)
  t836 = extract<63:56>(v12095)
  t837 = extract<55:48>(v12095)
  t838 = extract<47:40>(v12095)
  t839 = extract<39:32>(v12095)
  t840 = extract<31:24>(v12095)
  t841 = extract<23:16>(v12095)
  t842 = extract<15:8>(v12095)
  t843 = extract<63:56>(v12101)
  t844 = extract<55:48>(v12101)
  t845 = extract<47:40>(v12101)
  t846 = extract<39:32>(v12101)
  t847 = extract<31:24>(v12101)
  t848 = extract<23:16>(v12101)
  t849 = extract<15:8>(v12101)
  t850 = extract<63:56>(v12107)
  t851 = extract<55:48>(v12107)
  t852 = extract<47:40>(v12107)
  t853 = extract<39:32>(v12107)
  t854 = extract<31:24>(v12107)
  t855 = extract<23:16>(v12107)
  t856 = extract<15:8>(v12107)
  t857 = extract<63:56>(v12115)
  t858 = extract<55:48>(v12115)
  t859 = extract<47:40>(v12115)
  t860 = extract<39:32>(v12115)
  t861 = extract<31:24>(v12115)
  t862 = extract<23:16>(v12115)
  t863 = extract<15:8>(v12115)
  t864 = extract<63:56>(v12127)
  t865 = extract<55:48>(v12127)
  t866 = extract<47:40>(v12127)
  t867 = extract<39:32>(v12127)
  t868 = extract<31:24>(v12127)
  t869 = extract<23:16>(v12127)
  t870 = extract<15:8>(v12127)
  t871 = extract<63:56>(v12395)
  t872 = extract<55:48>(v12395)
  t873 = extract<47:40>(v12395)
  t874 = extract<39:32>(v12395)
  t875 = extract<31:24>(v12395)
  t876 = extract<23:16>(v12395)
  t877 = extract<15:8>(v12395)
  t878 = extract<63:56>(v12442)
  t879 = extract<55:48>(v12442)
  t880 = extract<47:40>(v12442)
  t881 = extract<39:32>(v12442)
  t882 = extract<31:24>(v12442)
  t883 = extract<23:16>(v12442)
  t884 = extract<15:8>(v12442)
  t885 = extract<63:56>(v12145)
  t886 = extract<55:48>(v12145)
  t887 = extract<47:40>(v12145)
  t888 = extract<39:32>(v12145)
  t889 = extract<31:24>(v12145)
  t890 = extract<23:16>(v12145)
  t891 = extract<15:8>(v12145)
  t892 = extract<63:56>(v12125)
  t893 = extract<55:48>(v12125)
  t894 = extract<47:40>(v12125)
  t895 = extract<39:32>(v12125)
  t896 = extract<31:24>(v12125)
  t897 = extract<23:16>(v12125)
  t898 = extract<15:8>(v12125)
  t899 = extract<63:56>(v12520)
  t900 = extract<55:48>(v12520)
  t901 = extract<47:40>(v12520)
  t902 = extract<39:32>(v12520)
  t903 = extract<31:24>(v12520)
  t904 = extract<23:16>(v12520)
  t905 = extract<15:8>(v12520)
  t906 = extract<63:56>(v12129)
  t907 = extract<55:48>(v12129)
  t908 = extract<47:40>(v12129)
  t909 = extract<39:32>(v12129)
  t910 = extract<31:24>(v12129)
  t911 = extract<23:16>(v12129)
  t912 = extract<15:8>(v12129)
  t913 = extract<63:56>(v12137)
  t914 = extract<55:48>(v12137)
  t915 = extract<47:40>(v12137)
  t916 = extract<39:32>(v12137)
  t917 = extract<31:24>(v12137)
  t918 = extract<23:16>(v12137)
  t919 = extract<15:8>(v12137)
  t920 = extract<63:56>(v12517)
  t921 = extract<55:48>(v12517)
  t922 = extract<47:40>(v12517)
  t923 = extract<39:32>(v12517)
  t924 = extract<31:24>(v12517)
  t925 = extract<23:16>(v12517)
  t926 = extract<15:8>(v12517)
  t927 = extract<63:56>(v12147)
  t928 = extract<55:48>(v12147)
  t929 = extract<47:40>(v12147)
  t930 = extract<39:32>(v12147)
  t931 = extract<31:24>(v12147)
  t932 = extract<23:16>(v12147)
  t933 = extract<15:8>(v12147)
  t934 = (v13347 - v13354)
  t935 = ((v13362 == 1) ? 0x1 : 0x0)
  t936 = extract<63:56>(v13245)
  t937 = extract<55:48>(v13245)
  t938 = extract<47:40>(v13245)
  t939 = extract<39:32>(v13245)
  t940 = extract<31:24>(v13245)
  t941 = extract<23:16>(v13245)
  t942 = extract<15:8>(v13245)
  t943 = extract<63:56>(v13343)
  t944 = extract<55:48>(v13343)
  t945 = extract<47:40>(v13343)
  t946 = extract<39:32>(v13343)
  t947 = extract<31:24>(v13343)
  t948 = extract<23:16>(v13343)
  t949 = extract<15:8>(v13343)
  t950 = (v13432 - v13450)
  t951 = extract<31:0>(v13364)
  t952 = (((v13362 == 1) ? 0x1 : 0x0) & ((v13465 == 1) ? 0x1 : 0x0))
  t953 = (v13554 - v13561)
  t954 = extract<31:0>(v13579)
  t955 = extract<63:56>(v13806)
  t956 = extract<55:48>(v13806)
  t957 = extract<47:40>(v13806)
  t958 = extract<39:32>(v13806)
  t959 = extract<31:24>(v13806)
  t960 = extract<23:16>(v13806)
  t961 = extract<15:8>(v13806)
  t962 = (v14233 - v14240)
  t963 = ((v14248 == 1) ? 0x1 : 0x0)
  t964 = (v14307 - v14314)
  t965 = ((v14322 == 1) ? 0x1 : 0x0)
  t966 = (v14381 - v14388)
  t967 = ((v14396 == 1) ? 0x1 : 0x0)
  t968 = extract<63:56>(v14453)
  t969 = extract<55:48>(v14453)
  t970 = extract<47:40>(v14453)
  t971 = extract<39:32>(v14453)
  t972 = extract<31:24>(v14453)
  t973 = extract<23:16>(v14453)
  t974 = extract<15:8>(v14453)
  t975 = ((((v14322 == 1) ? 0x1 : 0x0) & ((v14248 == 1) ? 0x1 : 0x0)) & ((v14396 == 1) ? 0x1 : 0x0))
  t976 = zext<?>(v14513)
  t977 = extract<63:56>(v14848)
  t978 = extract<55:48>(v14848)
  t979 = extract<47:40>(v14848)
  t980 = extract<39:32>(v14848)
  t981 = extract<31:24>(v14848)
  t982 = extract<23:16>(v14848)
  t983 = extract<15:8>(v14848)
  t984 = extract<63:56>(v15176)
  t985 = extract<55:48>(v15176)
  t986 = extract<47:40>(v15176)
  t987 = extract<39:32>(v15176)
  t988 = extract<31:24>(v15176)
  t989 = extract<23:16>(v15176)
  t990 = extract<15:8>(v15176)
  t991 = extract<63:56>(v15351)
  t992 = extract<55:48>(v15351)
  t993 = extract<47:40>(v15351)
  t994 = extract<39:32>(v15351)
  t995 = extract<31:24>(v15351)
  t996 = extract<23:16>(v15351)
  t997 = extract<15:8>(v15351)
  t998 = extract<31:0>(v15672)
  t999 = extract<7:0>(v15789)
  t1000 = extract<63:56>(v16439)
  t1001 = extract<55:48>(v16439)
  t1002 = extract<47:40>(v16439)
  t1003 = extract<39:32>(v16439)
  t1004 = extract<31:24>(v16439)
  t1005 = extract<23:16>(v16439)
  t1006 = extract<15:8>(v16439)
  t1007 = concat(v15354, v15355, v15356, v15357, v15358, v15359, v15360, v15361, v15341, v15342, v15343, v15344, v15345, v15346, v15347, v15348)
  t1008 = concat(v12257, v12258, v12259, v12260, v12261, v12262, v12263, v12264, v12238, v12239, v12240, v12241, v12242, v12243, v12244, v12245)
  t1009 = concat(v12298, v12299, v12300, v12301, v12302, v12303, v12304, v12305, v12279, v12280, v12281, v12282, v12283, v12284, v12285, v12286)
  t1010 = concat(v12347, v12348, v12349, v12350, v12351, v12352, v12353, v12354, v12328, v12329, v12330, v12331, v12332, v12333, v12334, v12335)
  t1011 = concat(v12564, v12565, v12566, v12567, v12568, v12569, v12570, v12571, v12545, v12546, v12547, v12548, v12549, v12550, v12551, v12552)
  t1012 = concat(v12586, v12587, v12588, v12589, v12590, v12591, v12592, v12593, v16450, v16451, v16452, v16453, v16454, v16455, v16456, v16457)
  t1013 = concat(v16562, v16563, v16564, v16565, v16566, v16567, v16568, v16569, v12638, v12639, v12640, v12641, v12642, v12643, v12644, v12645)
  t1014 = concat(v12709, v12710, v12711, v12712, v12713, v12714, v12715, v12716, v12698, v12699, v12700, v12701, v12702, v12703, v12704, v12705)
  t1015 = extract<63:56>(v17280)
  t1016 = extract<55:48>(v17280)
  t1017 = extract<47:40>(v17280)
  t1018 = extract<39:32>(v17280)
  t1019 = extract<31:24>(v17280)
  t1020 = extract<23:16>(v17280)
  t1021 = extract<15:8>(v17280)
  t1022 = extract<63:56>(v18431)
  t1023 = extract<55:48>(v18431)
  t1024 = extract<47:40>(v18431)
  t1025 = extract<39:32>(v18431)
  t1026 = extract<31:24>(v18431)
  t1027 = extract<23:16>(v18431)
  t1028 = extract<15:8>(v18431)
  t1029 = extract<63:56>(v18444)
  t1030 = extract<55:48>(v18444)
  t1031 = extract<47:40>(v18444)
  t1032 = extract<39:32>(v18444)
  t1033 = extract<31:24>(v18444)
  t1034 = extract<23:16>(v18444)
  t1035 = extract<15:8>(v18444)
  t1036 = extract<63:56>(v18600)
  t1037 = extract<55:48>(v18600)
  t1038 = extract<47:40>(v18600)
  t1039 = extract<39:32>(v18600)
  t1040 = extract<31:24>(v18600)
  t1041 = extract<23:16>(v18600)
  t1042 = extract<15:8>(v18600)
  t1043 = extract<63:56>(v18613)
  t1044 = extract<55:48>(v18613)
  t1045 = extract<47:40>(v18613)
  t1046 = extract<39:32>(v18613)
  t1047 = extract<31:24>(v18613)
  t1048 = extract<23:16>(v18613)
  t1049 = extract<15:8>(v18613)
  t1050 = extract<63:56>(v20475)
  t1051 = extract<55:48>(v20475)
  t1052 = extract<47:40>(v20475)
  t1053 = extract<39:32>(v20475)
  t1054 = extract<31:24>(v20475)
  t1055 = extract<23:16>(v20475)
  t1056 = extract<15:8>(v20475)
  t1057 = ((v20480 == 1) ? 0x1 : 0x0)
  t1058 = extract<63:56>(v20568)
  t1059 = extract<55:48>(v20568)
  t1060 = extract<47:40>(v20568)
  t1061 = extract<39:32>(v20568)
  t1062 = extract<31:24>(v20568)
  t1063 = extract<23:16>(v20568)
  t1064 = extract<15:8>(v20568)
  t1065 = extract<31:0>(v20586)
  t1066 = ((v20573 == 1) ? 0x1 : 0x0)
  t1067 = extract<63:56>(v20667)
  t1068 = extract<55:48>(v20667)
  t1069 = extract<47:40>(v20667)
  t1070 = extract<39:32>(v20667)
  t1071 = extract<31:24>(v20667)
  t1072 = extract<23:16>(v20667)
  t1073 = extract<15:8>(v20667)
  t1074 = extract<31:0>(v20687)
  t1075 = (((v20573 == 1) ? 0x1 : 0x0) & ((v20480 == 1) ? 0x1 : 0x0))
  t1076 = zext<?>(v20696)
  t1077 = extract<31:24>(v20697)
  t1078 = extract<23:16>(v20697)
  t1079 = extract<15:8>(v20697)
  t1080 = (v20697 & extract<31:0>(v20687))
  t1081 = (v20707 | 0x1)
  t1082 = extract<63:56>(v20716)
  t1083 = extract<55:48>(v20716)
  t1084 = extract<47:40>(v20716)
  t1085 = extract<39:32>(v20716)
  t1086 = extract<31:24>(v20715)
  t1087 = extract<23:16>(v20715)
  t1088 = extract<15:8>(v20715)
  t1089 = (v21803 - v21810)
  t1090 = extract<63:56>(v22042)
  t1091 = extract<55:48>(v22042)
  t1092 = extract<47:40>(v22042)
  t1093 = extract<39:32>(v22042)
  t1094 = extract<31:24>(v22042)
  t1095 = extract<23:16>(v22042)
  t1096 = extract<15:8>(v22042)
  t1097 = extract<63:56>(v22201)
  t1098 = extract<55:48>(v22201)
  t1099 = extract<47:40>(v22201)
  t1100 = extract<39:32>(v22201)
  t1101 = extract<31:24>(v22201)
  t1102 = extract<23:16>(v22201)
  t1103 = extract<15:8>(v22201)
  t1104 = extract<63:56>(v22371)
  t1105 = extract<55:48>(v22371)
  t1106 = extract<47:40>(v22371)
  t1107 = extract<39:32>(v22371)
  t1108 = extract<31:24>(v22371)
  t1109 = extract<23:16>(v22371)
  t1110 = extract<15:8>(v22371)
  t1111 = extract<63:56>(v22779)
  t1112 = extract<55:48>(v22779)
  t1113 = extract<47:40>(v22779)
  t1114 = extract<39:32>(v22779)
  t1115 = extract<31:24>(v22779)
  t1116 = extract<23:16>(v22779)
  t1117 = extract<15:8>(v22779)
  t1118 = extract<63:56>(v23511)
  t1119 = extract<55:48>(v23511)
  t1120 = extract<47:40>(v23511)
  t1121 = extract<39:32>(v23511)
  t1122 = extract<31:24>(v23511)
  t1123 = extract<23:16>(v23511)
  t1124 = extract<15:8>(v23511)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425eb717: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a89106: mov rbp, rsp
    rbp = v2770;

    // 0x140a89110: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x140a89118: mov r13, qword ptr [r12 + 0x120]
    r13 = v2057;

    // 0x140a89120: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x140a8914b: mov rsi, rcx
    rsi = v2829;

    // 0x140a8915f: imul rcx, r13
    rcx = t1;

    // 0x140a8917e: sub rcx, r9
    rcx = t2;

    // 0x140a8918e: add r8, rcx
    r8 = t3;

    // 0x140a89191: imul r8, rsi
    r8 = v2890;

    // 0x140a89195: add r8, r9
    r8 = t4;

    // 0x140a891c0: mov r9, rcx
    r9 = v2957;

    // 0x140a891cd: mov rsi, r11
    rsi = v2792;

    // 0x140a891d0: mov rdx, r11
    rdx = v2792;

    // 0x140a891d3: xor rdx, rax
    rdx = v2961;

    // 0x140a891da: mov rcx, rdx
    rcx = v2974;

    // 0x140a891e1: mov r11, rdx
    r11 = v2974;

    // 0x140a891fc: mov rdx, rsi
    rdx = v2963;

    // 0x140a891ff: mov r15, rsi
    r15 = v2963;

    // 0x140a89202: xor rdx, rax
    rdx = v3014;

    // 0x140a89209: mov rcx, rdx
    rcx = v3027;

    // 0x140a89210: mov rsi, rdx
    rsi = v3027;

    // 0x140a89228: sub rax, r13
    rax = t5;

    // 0x140a89246: sete bl
    rbx = t6;

    // 0x140a89256: mov rsi, r15
    rsi = v3018;

    // 0x140a89259: xor rsi, rdx
    rsi = v3121;

    // 0x140a89260: mov rcx, rsi
    rcx = v3132;

    // 0x140a89267: mov rdi, rsi
    rdi = v3132;

    // 0x140a89290: sete r14b
    r14 = t7;

    // 0x140a892a2: mov rsi, r15
    rsi = v3018;

    // 0x140a892a5: xor rsi, rdx
    rsi = v3216;

    // 0x140a892ac: mov rcx, rsi
    rcx = v3227;

    // 0x140a892b3: mov rdi, rsi
    rdi = v3227;

    // 0x140a892ba: shr rdi, cl
    rdi = v3242;

    // 0x140a892c4: mov ecx, r14d
    rcx = t8;

    // 0x140a892c7: and cl, bl
    rcx = t9;

    // 0x140a892f4: imul rax, rcx
    rax = v3069;

    // 0x140a892f8: sub r13, r8
    r13 = t10;

    // 0x140a892fb: add r13, rax
    r13 = t11;

    // 0x140a892fe: mov rdx, r9
    rdx = v2959;

    // 0x140a89308: imul r13, r9
    r13 = v3347;

    // 0x140a89319: mov r14, r10
    r14 = v2796;

    // 0x140a89330: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140a8933f: sub rcx, r8
    rcx = t12;

    // 0x140a89342: add rcx, rax
    rcx = t13;

    // 0x140a89345: sub rcx, r13
    rcx = t14;

    // 0x140a89352: add rdi, rcx
    rdi = t15;

    // 0x140a8937f: imul r9, rdx
    r9 = v3477;

    // 0x140a89390: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140a893c5: mov rdx, rax
    rdx = v3555;

    // 0x140a893d2: mov rbx, r15
    rbx = v3018;

    // 0x140a893d5: xor rbx, rax
    rbx = v3565;

    // 0x140a893dc: mov rcx, rbx
    rcx = v3576;

    // 0x140a893e3: mov r9, rbx
    r9 = v3576;

    // 0x140a893f1: add rdx, r10
    rdx = v3605;

    // 0x140a89409: mov rbx, r15
    rbx = v3018;

    // 0x140a8940c: xor rbx, r10
    rbx = v3639;

    // 0x140a89413: mov rcx, rbx
    rcx = v3650;

    // 0x140a8941a: mov rax, rbx
    rax = v3650;

    // 0x140a89438: mov rbx, r15
    rbx = v3018;

    // 0x140a8943b: mov rdx, r15
    rdx = v3018;

    // 0x140a89442: xor rbx, r10
    rbx = v3697;

    // 0x140a89449: mov rcx, rbx
    rcx = v3721;

    // 0x140a89450: mov r15, rbx
    r15 = v3721;

    // 0x140a8948f: mov r10, rdx
    r10 = v3701;

    // 0x140a89492: xor r10, r9
    r10 = v3804;

    // 0x140a89499: mov rcx, r10
    rcx = v3815;

    // 0x140a894a0: mov rbx, r10
    rbx = v3815;

    // 0x140a894e0: mov r9, rsi
    r9 = v3902;

    // 0x140a894ea: mov rcx, r9
    rcx = v3915;

    // 0x140a894f1: mov rbx, r9
    rbx = v3915;

    // 0x140a89505: mov rax, rsi
    rax = v3902;

    // 0x140a8950f: mov rcx, rax
    rcx = v3955;

    // 0x140a89516: mov r15, rax
    r15 = v3955;

    // 0x140a89531: mov rdx, r15
    rdx = v4002;

    // 0x140a8954b: mov r9, rsi
    r9 = v3902;

    // 0x140a89559: mov rcx, r9
    rcx = v4046;

    // 0x140a89560: mov r15, r9
    r15 = v4046;

    // 0x140a89599: mov rcx, rsi
    rcx = v4122;

    // 0x140a895a0: mov r15, rsi
    r15 = v4122;

    // 0x140a89607: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x140a8960c: add rdx, r9
    rdx = t16;

    // 0x140a89620: or rax, rcx
    rax = v4285;

    // 0x140a89623: mov r9, rax
    r9 = v4298;

    // 0x140a89636: mov rax, qword ptr [rbp - 0x50]
    rax = v3192;

    // 0x140a8963a: or rax, qword ptr [rbp - 0x10]
    rax = v3097;

    // 0x140a89640: or rax, qword ptr [rbp - 0x48]
    rax = v3286;

    // 0x140a89644: lea rax, [r8 + r13]
    rax = t17;

    // 0x140a8964d: or rdx, qword ptr [rbp - 0x20]
    rdx = v2927;

    // 0x140a89651: or rdx, r9
    rdx = v4305;

    // 0x140a8966c: add rdx, rcx
    rdx = v4388;

    // 0x140a8966f: imul rdx, qword ptr [r12 + 0x30]
    rdx = t18;

    // 0x140a8967c: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140a89684: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140a89690: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140a8969f: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x140a896ae: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140a896bd: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140a896cc: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140a896d8: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140a896e7: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3609;

    // 0x140a896eb: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3862;

    // 0x140a896fd: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3402;

    // 0x140a89704: mov rax, rdi
    rax = v4534;

    // 0x140a89722: mov rcx, rax
    rcx = v4544;

    // 0x140a8974f: imul rdx, rcx
    rdx = v4573;

    // 0x140a89766: mov rdx, rax
    rdx = v4544;

    // 0x140a89779: imul rdi, rcx
    rdi = v4639;

    // 0x140a89790: mov r9, r14
    r9 = v3381;

    // 0x140a89793: mov rdx, rax
    rdx = v4544;

    // 0x140a897a6: imul rdi, rcx
    rdi = v4690;

    // 0x140a897bd: mov rdx, rax
    rdx = v4544;

    // 0x140a897d0: imul rdi, rcx
    rdi = v4739;

    // 0x140a897e7: mov rdx, rax
    rdx = v4544;

    // 0x140a897fa: imul rdi, rcx
    rdi = v4788;

    // 0x140a89811: mov rdx, rax
    rdx = v4544;

    // 0x140a89824: imul rdi, rcx
    rdi = v4837;

    // 0x140a89843: mov rdx, rax
    rdx = v4544;

    // 0x140a89856: imul rdi, rcx
    rdi = v4908;

    // 0x140a8988b: imul rdx, rcx
    rdx = v4977;

    // 0x140a898a6: mov r15, qword ptr [rbp - 0x28]
    r15 = v3902;

    // 0x140a898aa: mov rax, r15
    rax = v5018;

    // 0x140a898b4: mov rcx, rax
    rcx = v5029;

    // 0x140a898bb: mov r8, rax
    r8 = v5029;

    // 0x140a898d2: mov r9, r15
    r9 = v5018;

    // 0x140a898dc: mov rcx, r9
    rcx = v5076;

    // 0x140a898e3: mov rax, r9
    rax = v5076;

    // 0x140a89902: mov rdi, r15
    rdi = v5018;

    // 0x140a8990c: mov rcx, rdi
    rcx = v5131;

    // 0x140a89913: mov r9, rdi
    r9 = v5131;

    // 0x140a8993e: mov r9, r15
    r9 = v5018;

    // 0x140a89941: mov rdx, r15
    rdx = v5018;

    // 0x140a8994b: mov rcx, r9
    rcx = v5200;

    // 0x140a89952: mov r15, r9
    r15 = v5200;

    // 0x140a89959: shr r15, cl
    r15 = v5215;

    // 0x140a8997e: mov rcx, rdx
    rcx = v5267;

    // 0x140a89985: mov r9, rdx
    r9 = v5267;

    // 0x140a89a24: mov rdi, rsi
    rdi = v5435;

    // 0x140a89a35: mov rsi, r10
    rsi = v5401;

    // 0x140a89a38: xor rsi, rax
    rsi = v5455;

    // 0x140a89a3f: mov rcx, rsi
    rcx = v5466;

    // 0x140a89a46: mov rdx, rsi
    rdx = v5466;

    // 0x140a89a5d: mov r9, r10
    r9 = v5401;

    // 0x140a89a60: xor r9, r8
    r9 = v5502;

    // 0x140a89a67: mov rcx, r9
    rcx = v5513;

    // 0x140a89a6e: mov rsi, r9
    rsi = v5513;

    // 0x140a89a87: mov r14, qword ptr [rbp - 0xb0]
    r14 = v2829;

    // 0x140a89a91: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4676;

    // 0x140a89aa2: sub rax, r12
    rax = v5574;

    // 0x140a89aac: imul rax, rcx
    rax = v5576;

    // 0x140a89adf: mov r8, r10
    r8 = v5401;

    // 0x140a89ae2: xor r8, rdx
    r8 = v5646;

    // 0x140a89ae9: mov rcx, r8
    rcx = v5657;

    // 0x140a89af0: mov r9, r8
    r9 = v5657;

    // 0x140a89b3d: mov r14, r10
    r14 = v5401;

    // 0x140a89b40: xor r14, r9
    r14 = v5751;

    // 0x140a89b47: mov rcx, r14
    rcx = v5773;

    // 0x140a89b4e: mov r15, r14
    r15 = v5773;

    // 0x140a89b55: shr r15, cl
    r15 = v5788;

    // 0x140a89ba0: mov r8, rcx
    r8 = v5875;

    // 0x140a89bb1: mov r9, r10
    r9 = v5401;

    // 0x140a89bb4: xor r9, rdx
    r9 = v5895;

    // 0x140a89bbb: mov rcx, r9
    rcx = v5906;

    // 0x140a89bc2: mov r10, r9
    r10 = v5906;

    // 0x140a89bdd: add rax, r12
    rax = v5597;

    // 0x140a89be0: mov rcx, r10
    rcx = v5946;

    // 0x140a89bf7: add rdx, rax
    rdx = v5964;

    // 0x140a89bfa: mov r14, qword ptr [rbp - 0x88]
    r14 = v2959;

    // 0x140a89c17: imul rax, rcx
    rax = v6017;

    // 0x140a89c1b: mov r15, rcx
    r15 = v6025;

    // 0x140a89c33: mov r9, qword ptr [rbp - 0x40]
    r9 = v3018;

    // 0x140a89c37: xor r9, rdi
    r9 = v6050;

    // 0x140a89c3e: mov rcx, r9
    rcx = v6061;

    // 0x140a89c45: mov r8, r9
    r8 = v6061;

    // 0x140a89c59: mov r10, qword ptr [rbp - 0x68]
    r10 = v4857;

    // 0x140a89c7c: mov rdi, r8
    rdi = v6134;

    // 0x140a89c8f: mov r13, qword ptr [rbp - 0x28]
    r13 = v3902;

    // 0x140a89c93: mov r10, r13
    r10 = v6172;

    // 0x140a89c9d: mov rcx, r10
    rcx = v6183;

    // 0x140a89ca4: mov rsi, r10
    rsi = v6183;

    // 0x140a89cc9: mov r9, qword ptr [rbp - 0x60]
    r9 = v3317;

    // 0x140a89cd3: imul rcx, r9
    rcx = v6214;

    // 0x140a89cfc: sub rsi, rax
    rsi = v6286;

    // 0x140a89d10: add rdi, rax
    rdi = v6326;

    // 0x140a89d28: add rbx, rcx
    rbx = v6344;

    // 0x140a89d2f: mov r12, r9
    r12 = v6249;

    // 0x140a89d36: or r12, r15
    r12 = v6375;

    // 0x140a89d39: mov r8, r15
    r8 = v6031;

    // 0x140a89d43: mov r15, qword ptr [rbp - 0x20]
    r15 = v5435;

    // 0x140a89d47: mov rdx, r15
    rdx = v6408;

    // 0x140a89d4a: mov r11, qword ptr [rbp - 0x10]
    r11 = v5584;

    // 0x140a89d4e: or rdx, r11
    rdx = v6412;

    // 0x140a89d51: or rdx, r12
    rdx = v6414;

    // 0x140a89d54: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5875;

    // 0x140a89d58: or rdx, rcx
    rdx = v6421;

    // 0x140a89d5b: imul rdx, qword ptr [rbp - 0x130]
    rdx = v4266;

    // 0x140a89d6d: mov r10, qword ptr [rbp - 0x80]
    r10 = v4676;

    // 0x140a89d81: xor rsi, qword ptr [rbp - 0x48]
    rsi = t19;

    // 0x140a89d85: add rsi, qword ptr [rbp - 0x138]
    rsi = t20;

    // 0x140a89d8c: sub rsi, rdx
    rsi = t21;

    // 0x140a89d8f: add rdx, qword ptr [rbp - 0x148]
    rdx = t22;

    // 0x140a89da0: add rax, rdx
    rax = t23;

    // 0x140a89da3: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4298;

    // 0x140a89dae: add rax, rsi
    rax = v6495;

    // 0x140a89db1: mov r14, qword ptr [rbp - 0x40]
    r14 = v3018;

    // 0x140a89db5: mov rsi, r13
    rsi = v6172;

    // 0x140a89db8: sub rsi, r14
    rsi = v6519;

    // 0x140a89dbb: mov rdx, r15
    rdx = v6408;

    // 0x140a89dc2: sub rsi, rdx
    rsi = v6521;

    // 0x140a89dc5: add rdx, r14
    rdx = v6517;

    // 0x140a89dc8: or r11, rcx
    r11 = v6412;

    // 0x140a89dcf: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5420;

    // 0x140a89dd6: sub rcx, rdx
    rcx = v6569;

    // 0x140a89ddd: add rdx, rcx
    rdx = v6579;

    // 0x140a89de0: sub rsi, rcx
    rsi = v6535;

    // 0x140a89de3: mov r15, rdi
    r15 = v6503;

    // 0x140a89de6: or r15, r8
    r15 = v6395;

    // 0x140a89dec: imul rsi, r15
    rsi = v6591;

    // 0x140a89df0: add rsi, rdx
    rsi = v6615;

    // 0x140a89df3: mov r13, rsi
    r13 = v6619;

    // 0x140a89df6: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5722;

    // 0x140a89e04: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4426;

    // 0x140a89e0b: mov r8, qword ptr [rbp - 0x68]
    r8 = v6094;

    // 0x140a89e0f: sub rcx, r8
    rcx = v6638;

    // 0x140a89e30: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4939;

    // 0x140a89e45: mov r9, qword ptr [rbp - 0x110]
    r9 = v4997;

    // 0x140a89e54: mov r9, qword ptr [rbp - 0x108]
    r9 = v2673;

    // 0x140a89e62: mov rax, qword ptr [rbp - 0x158]
    rax = v4398;

    // 0x140a89e71: setne al
    rax = t24;

    // 0x140a89e74: or al, r11b
    rax = t24;

    // 0x140a89e77: and al, sil
    rax = t25;

    // 0x140a89e7d: or r15, rsi
    r15 = v6608;

    // 0x140a89e80: imul rcx, r15
    rcx = v6642;

    // 0x140a89e84: add rcx, r8
    rcx = v6766;

    // 0x140a89e8b: mov rax, qword ptr [rbp - 0x160]
    rax = v4439;

    // 0x140a89e92: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5405;

    // 0x140a89e99: sub rax, rcx
    rax = v6789;

    // 0x140a89e9c: imul rax, r15
    rax = v6793;

    // 0x140a89ea0: add rax, rcx
    rax = v6801;

    // 0x140a89ebf: imul rax, r15
    rax = v6833;

    // 0x140a89edb: mov rax, r14
    rax = v6517;

    // 0x140a89ee2: mov r11, qword ptr [rbp - 0x168]
    r11 = v4465;

    // 0x140a89ee9: sub rax, r11
    rax = t26;

    // 0x140a89eec: or r12, rsi
    r12 = v6388;

    // 0x140a89eef: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v6031;

    // 0x140a89ef6: or rsi, rcx
    rsi = v6885;

    // 0x140a89ef9: imul rsi, rax
    rsi = v6870;

    // 0x140a89efd: sub rdi, r11
    rdi = t26;

    // 0x140a89f00: sub rdi, rsi
    rdi = t27;

    // 0x140a89f03: mov r8, rax
    r8 = v6870;

    // 0x140a89f09: add rsi, r11
    rsi = t28;

    // 0x140a89f0c: imul rdi, qword ptr [rbp - 0x60]
    rdi = v6906;

    // 0x140a89f11: add rsi, rdi
    rsi = t29;

    // 0x140a89f14: sub r8, rdi
    r8 = t30;

    // 0x140a89f17: mov r14, qword ptr [rbp - 0xa0]
    r14 = v4298;

    // 0x140a89f22: add r8, rsi
    r8 = v6936;

    // 0x140a89f2c: mov rsi, qword ptr [rbp - 0x180]
    rsi = v4452;

    // 0x140a89f33: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v5804;

    // 0x140a89f3a: sub rsi, rdi
    rsi = v6977;

    // 0x140a89f3d: imul rsi, r15
    rsi = v6981;

    // 0x140a89f41: add rsi, rdi
    rsi = v6989;

    // 0x140a89f4b: sub rdx, r11
    rdx = t26;

    // 0x140a89f4e: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6551;

    // 0x140a89f52: imul rdx, rsi
    rdx = v7012;

    // 0x140a89f56: sub rax, rdx
    rax = t31;

    // 0x140a89f59: imul rax, rcx
    rax = v7026;

    // 0x140a89f5d: add rax, rdx
    rax = t32;

    // 0x140a89f6a: mov r10, qword ptr [rbp - 0x20]
    r10 = v5435;

    // 0x140a89f7c: add rdx, r8
    rdx = v7054;

    // 0x140a89f7f: imul rdx, rsi
    rdx = v7056;

    // 0x140a89f97: imul rdx, rcx
    rdx = v7089;

    // 0x140a89f9f: add r11, rax
    r11 = t33;

    // 0x140a89fb2: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6249;

    // 0x140a89fb6: imul rcx, rdi
    rcx = v7130;

    // 0x140a89fbe: mov rcx, r14
    rcx = v6952;

    // 0x140a89fc1: or rdi, r14
    rdi = v7138;

    // 0x140a89fc4: neg rax
    rax = t34;

    // 0x140a89fc7: imul rax, rdi
    rax = v7164;

    // 0x140a89fcb: add rax, r11
    rax = t35;

    // 0x140a89fce: mov r14, r9
    r14 = v6693;

    // 0x140a89fe2: imul rax, qword ptr [rbp - 0x198]
    rax = t36;

    // 0x140a89fea: imul rax, r15
    rax = v7199;

    // 0x140a89fee: add rax, qword ptr [rbp - 0x1a0]
    rax = t37;

    // 0x140a89ffc: mov rax, qword ptr [rbp - 0x188]
    rax = v4478;

    // 0x140a8a003: mov rdx, qword ptr [rbp - 0x178]
    rdx = v5386;

    // 0x140a8a00a: sub rax, rdx
    rax = v7226;

    // 0x140a8a00d: imul rax, r15
    rax = v7230;

    // 0x140a8a011: add rax, rdx
    rax = v7238;

    // 0x140a8a01b: mov rax, qword ptr [rbp - 0x48]
    rax = v4491;

    // 0x140a8a01f: mov rdx, qword ptr [rbp - 0x140]
    rdx = v5401;

    // 0x140a8a026: sub rax, rdx
    rax = v7261;

    // 0x140a8a029: imul rax, r15
    rax = v7265;

    // 0x140a8a02d: add rax, rdx
    rax = v7273;

    // 0x140a8a045: mov rdx, qword ptr [rbp - 0x190]
    rdx = v4504;

    // 0x140a8a04c: imul rdi, rdx
    rdi = t38;

    // 0x140a8a050: imul r12, rdx
    r12 = v7300;

    // 0x140a8a062: imul r11, r12
    r11 = t39;

    // 0x140a8a066: add r11, rdi
    r11 = t40;

    // 0x140a8a069: imul rdx, r9
    rdx = t41;

    // 0x140a8a06d: mov r9, rdx
    r9 = v7326;

    // 0x140a8a07a: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4676;

    // 0x140a8a081: add rdi, r9
    rdi = t42;

    // 0x140a8a084: imul r12, rax
    r12 = t43;

    // 0x140a8a092: add rax, rdi
    rax = t44;

    // 0x140a8a095: add rax, r12
    rax = t45;

    // 0x140a8a09c: add rax, r11
    rax = v7318;

    // 0x140a8a0b2: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2829;

    // 0x140a8a0c3: mov rdi, rdx
    rdi = v7334;

    // 0x140a8a0cf: mov r15, rdi
    r15 = v7423;

    // 0x140a8a0fa: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2959;

    // 0x140a8a10f: mov r13, qword ptr [rbp - 0x50]
    r13 = v4413;

    // 0x140a8a133: mov r10, qword ptr [rbp - 0x28]
    r10 = v6680;

    // 0x140a8a178: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3498;

    // 0x140a8a1a3: mov rax, qword ptr [rbp - 0x20]
    rax = v5435;

    // 0x140a8a20e: add r9, rbx
    r9 = v7677;

    // 0x140a8a222: mov r15, rax
    r15 = v7705;

    // 0x140a8a287: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7140;

    // 0x140a8a2a3: sub r8, rcx
    r8 = v8039;

    // 0x140a8a2bb: add rax, qword ptr [rbp - 0xc8]
    rax = v3498;

    // 0x140a8a2cd: add rax, rcx
    rax = v8107;

    // 0x140a8a2d0: add rax, rdi
    rax = v8115;

    // 0x140a8a2e4: mov r12, r14
    r12 = v7184;

    // 0x140a8a2ee: pop rbp
    rbp = v2057;

    // 0x1407b7d3a: mov rbp, rsp
    rbp = v8164;

    // 0x1407b7d44: mov r9, qword ptr [r12 + 0x48]
    r9 = v6627;

    // 0x1407b7d49: mov r8, qword ptr [r12 + 0xa8]
    r8 = v6841;

    // 0x1407b7d58: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1407b7dbe: mov r10, rdi
    r10 = v8256;

    // 0x1407b7dc1: add r8, rax
    r8 = v8258;

    // 0x1407b7df3: mov rdi, r9
    rdi = v8186;

    // 0x1407b7df6: mov rdx, r9
    rdx = v8186;

    // 0x1407b7e00: mov rcx, rdx
    rcx = v8362;

    // 0x1407b7e07: mov r9, rdx
    r9 = v8362;

    // 0x1407b7e1e: mov rsi, rdi
    rsi = v8351;

    // 0x1407b7e28: mov rcx, rsi
    rcx = v8409;

    // 0x1407b7e2f: mov r8, rsi
    r8 = v8409;

    // 0x1407b7e6f: mov rdx, rdi
    rdx = v8351;

    // 0x1407b7e79: mov rcx, rdx
    rcx = v8522;

    // 0x1407b7e80: mov rsi, rdx
    rsi = v8522;

    // 0x1407b7ebb: mov rdx, rdi
    rdx = v8351;

    // 0x1407b7ec5: mov rcx, rdx
    rcx = v8620;

    // 0x1407b7ecc: mov rsi, rdx
    rsi = v8620;

    // 0x1407b7eff: mov rdi, r12
    rdi = v8149;

    // 0x1407b7f02: mov r13, qword ptr [r12 + 0x158]
    r13 = v7277;

    // 0x1407b7f14: mov rsi, r13
    rsi = v8719;

    // 0x1407b7f17: xor rsi, rax
    rsi = t46;

    // 0x1407b7f1a: imul rsi, rax
    rsi = t47;

    // 0x1407b7f1e: mov rcx, rsi
    rcx = v8732;

    // 0x1407b7f21: shr rcx, 0x3c
    rcx = t48;

    // 0x1407b7f25: mov rdx, rsi
    rdx = v8732;

    // 0x1407b7f28: shr rdx, 0x20
    rdx = t49;

    // 0x1407b7f2c: shr rdx, cl
    rdx = t50;

    // 0x1407b7f2f: xor rdx, rsi
    rdx = t51;

    // 0x1407b7f32: imul rdx, rax
    rdx = t52;

    // 0x1407b7f40: mov rsi, r13
    rsi = v8719;

    // 0x1407b7f43: xor rsi, rax
    rsi = t53;

    // 0x1407b7f46: imul rsi, rax
    rsi = t54;

    // 0x1407b7f4a: mov rcx, rsi
    rcx = v8783;

    // 0x1407b7f4d: shr rcx, 0x3c
    rcx = t55;

    // 0x1407b7f51: mov r8, rsi
    r8 = v8783;

    // 0x1407b7f54: shr r8, 0x20
    r8 = t56;

    // 0x1407b7f58: shr r8, cl
    r8 = t57;

    // 0x1407b7f5b: xor r8, rsi
    r8 = t58;

    // 0x1407b7f5e: imul r8, rax
    r8 = t59;

    // 0x1407b7f75: xor rdx, r8
    rdx = t60;

    // 0x1407b7f84: xor rax, rdx
    rax = t61;

    // 0x1407b7f8b: sete sil
    rsi = t62;

    // 0x1407b7f99: mov rdx, r13
    rdx = v8719;

    // 0x1407b7f9c: xor rdx, rax
    rdx = t63;

    // 0x1407b7f9f: imul rdx, rax
    rdx = t64;

    // 0x1407b7fa3: mov rcx, rdx
    rcx = v8901;

    // 0x1407b7fa6: shr rcx, 0x3c
    rcx = t65;

    // 0x1407b7faa: mov r14, rdx
    r14 = v8901;

    // 0x1407b7fad: shr r14, 0x20
    r14 = t66;

    // 0x1407b7fb1: shr r14, cl
    r14 = t67;

    // 0x1407b7fb4: xor r14, rdx
    r14 = t68;

    // 0x1407b7fb7: imul r14, rax
    r14 = t69;

    // 0x1407b7fbe: xor r14, r8
    r14 = t70;

    // 0x1407b7fce: xor rax, r14
    rax = t71;

    // 0x1407b7fd5: sete r10b
    r10 = t72;

    // 0x1407b7fe3: mov rdx, r13
    rdx = v8719;

    // 0x1407b7fe6: xor rdx, rax
    rdx = t73;

    // 0x1407b7fe9: imul rdx, rax
    rdx = t74;

    // 0x1407b7fed: mov rcx, rdx
    rcx = v8995;

    // 0x1407b7ff0: shr rcx, 0x3c
    rcx = t75;

    // 0x1407b7ff4: mov r14, rdx
    r14 = v8995;

    // 0x1407b7ff7: shr r14, 0x20
    r14 = t76;

    // 0x1407b7ffb: shr r14, cl
    r14 = t77;

    // 0x1407b7ffe: xor r14, rdx
    r14 = t78;

    // 0x1407b8001: imul r14, rax
    r14 = t79;

    // 0x1407b8005: xor r14, r8
    r14 = t80;

    // 0x1407b8012: xor r12, r14
    r12 = t81;

    // 0x1407b801a: sete al
    rax = t82;

    // 0x1407b801d: and eax, r10d
    rax = t83;

    // 0x1407b803d: mov rcx, qword ptr [rdi + 0x170]
    rcx = v7377;

    // 0x1407b8055: mov rax, rcx
    rax = v9102;

    // 0x1407b8058: mov r15, rcx
    r15 = v9102;

    // 0x1407b805b: xor rax, rsi
    rax = t84;

    // 0x1407b805e: imul rax, rsi
    rax = t85;

    // 0x1407b8062: mov rcx, rax
    rcx = v9128;

    // 0x1407b8065: shr rcx, 0x3c
    rcx = t86;

    // 0x1407b8069: mov r10, rax
    r10 = v9128;

    // 0x1407b806c: shr r10, 0x20
    r10 = t87;

    // 0x1407b8070: shr r10, cl
    r10 = t88;

    // 0x1407b8073: xor r10, rax
    r10 = t89;

    // 0x1407b8076: mov r11, r10
    r11 = v9157;

    // 0x1407b8083: mov r10, r15
    r10 = v9119;

    // 0x1407b8086: xor r10, rax
    r10 = t90;

    // 0x1407b8089: imul r10, rax
    r10 = t91;

    // 0x1407b808d: mov rcx, r10
    rcx = v9177;

    // 0x1407b8090: shr rcx, 0x3c
    rcx = t92;

    // 0x1407b8094: mov r14, r10
    r14 = v9177;

    // 0x1407b8097: shr r14, 0x20
    r14 = t93;

    // 0x1407b809b: shr r14, cl
    r14 = t94;

    // 0x1407b809e: imul r11, rsi
    r11 = t95;

    // 0x1407b80a2: xor r14, r10
    r14 = t96;

    // 0x1407b80a5: imul r14, rax
    r14 = t97;

    // 0x1407b80bf: xor r14, r11
    r14 = t98;

    // 0x1407b80d1: sete cl
    rcx = t99;

    // 0x1407b80d4: mov r14d, ecx
    r14 = t100;

    // 0x1407b80eb: mov rsi, r15
    rsi = v9119;

    // 0x1407b80ee: xor rsi, rax
    rsi = t101;

    // 0x1407b80f1: imul rsi, rax
    rsi = t102;

    // 0x1407b80f5: mov rcx, rsi
    rcx = v9322;

    // 0x1407b80f8: shr rcx, 0x3c
    rcx = t103;

    // 0x1407b80fc: mov r10, rsi
    r10 = v9322;

    // 0x1407b80ff: shr r10, 0x20
    r10 = t104;

    // 0x1407b8103: shr r10, cl
    r10 = t105;

    // 0x1407b8106: xor r10, rsi
    r10 = t106;

    // 0x1407b8109: imul r10, rax
    r10 = t107;

    // 0x1407b810d: mov esi, r14d
    rsi = t100;

    // 0x1407b8112: xor r10, r11
    r10 = t108;

    // 0x1407b8128: sete cl
    rcx = t109;

    // 0x1407b812b: mov edx, ecx
    rdx = t110;

    // 0x1407b813d: mov r10, r15
    r10 = v9119;

    // 0x1407b8140: xor r10, rax
    r10 = t111;

    // 0x1407b8143: imul r10, rax
    r10 = t112;

    // 0x1407b8147: mov rcx, r10
    rcx = v9429;

    // 0x1407b814a: shr rcx, 0x3c
    rcx = t113;

    // 0x1407b814e: mov r14, r10
    r14 = v9429;

    // 0x1407b8151: shr r14, 0x20
    r14 = t114;

    // 0x1407b8155: shr r14, cl
    r14 = t115;

    // 0x1407b8158: xor r14, r10
    r14 = t116;

    // 0x1407b815b: imul r14, rax
    r14 = t117;

    // 0x1407b815f: xor r14, r11
    r14 = t118;

    // 0x1407b8174: sete al
    rax = t119;

    // 0x1407b817d: mov r11d, edx
    r11 = t110;

    // 0x1407b8180: and r11d, eax
    r11 = t120;

    // 0x1407b819f: mov rsi, rcx
    rsi = v9542;

    // 0x1407b81a2: mov rcx, qword ptr [rdi + 0x50]
    rcx = v6770;

    // 0x1407b81b0: mov rax, rcx
    rax = v9546;

    // 0x1407b81b3: mov rdi, rcx
    rdi = v9546;

    // 0x1407b81b6: xor rax, r14
    rax = t121;

    // 0x1407b81b9: imul rax, r14
    rax = t122;

    // 0x1407b81bd: mov rcx, rax
    rcx = v9561;

    // 0x1407b81c0: shr rcx, 0x3c
    rcx = t123;

    // 0x1407b81c4: mov r15, rax
    r15 = v9561;

    // 0x1407b81c7: shr r15, 0x20
    r15 = t124;

    // 0x1407b81cb: shr r15, cl
    r15 = t125;

    // 0x1407b81ce: xor r15, rax
    r15 = t126;

    // 0x1407b81db: mov r10, rdi
    r10 = v9552;

    // 0x1407b81de: xor r10, rdx
    r10 = t127;

    // 0x1407b81e1: imul r10, rdx
    r10 = t128;

    // 0x1407b81e5: mov rcx, r10
    rcx = v9608;

    // 0x1407b81e8: shr rcx, 0x3c
    rcx = t129;

    // 0x1407b81ec: mov rax, r10
    rax = v9608;

    // 0x1407b81ef: shr rax, 0x20
    rax = t130;

    // 0x1407b81f3: shr rax, cl
    rax = t131;

    // 0x1407b81f6: imul r15, r14
    r15 = t132;

    // 0x1407b81fa: xor rax, r10
    rax = t133;

    // 0x1407b81fd: imul rax, rdx
    rax = t134;

    // 0x1407b8201: xor rax, r15
    rax = t135;

    // 0x1407b820e: mov r14, rdi
    r14 = v9552;

    // 0x1407b8218: xor r14, rdx
    r14 = t136;

    // 0x1407b821b: imul r14, rdx
    r14 = t137;

    // 0x1407b821f: mov rcx, r14
    rcx = v9681;

    // 0x1407b8222: shr rcx, 0x3c
    rcx = t138;

    // 0x1407b8226: mov r10, r14
    r10 = v9681;

    // 0x1407b8229: shr r10, 0x20
    r10 = t139;

    // 0x1407b822d: shr r10, cl
    r10 = t140;

    // 0x1407b823a: xor rcx, rax
    rcx = t141;

    // 0x1407b823d: xor r10, r14
    r10 = t142;

    // 0x1407b8240: imul r10, rdx
    r10 = t143;

    // 0x1407b8244: xor r10, r15
    r10 = t144;

    // 0x1407b8251: xor r14, r10
    r14 = t145;

    // 0x1407b8254: or r14, rcx
    r14 = t146;

    // 0x1407b8261: mov rdx, rdi
    rdx = v9552;

    // 0x1407b8264: xor rdx, rax
    rdx = t147;

    // 0x1407b8267: imul rdx, rax
    rdx = t148;

    // 0x1407b826b: mov rcx, rdx
    rcx = v9764;

    // 0x1407b826e: shr rcx, 0x3c
    rcx = t149;

    // 0x1407b8272: mov r10, rdx
    r10 = v9764;

    // 0x1407b8275: shr r10, 0x20
    r10 = t150;

    // 0x1407b8279: shr r10, cl
    r10 = t151;

    // 0x1407b827c: xor r10, rdx
    r10 = t152;

    // 0x1407b827f: imul r10, rax
    r10 = t153;

    // 0x1407b8283: xor r10, r15
    r10 = t154;

    // 0x1407b8290: xor rax, r10
    rax = t155;

    // 0x1407b8295: mov r10, rsi
    r10 = v9544;

    // 0x1407b829d: or rax, r14
    rax = t156;

    // 0x1407b82a0: sete dl
    rdx = t157;

    // 0x1407b82ad: mov rax, qword ptr [rbp - 0x18]
    rax = v8487;

    // 0x1407b82b5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8704;

    // 0x1407b82bc: or r12, qword ptr [rbp - 0x78]
    r12 = t158;

    // 0x1407b82c2: mov r14, rbx
    r14 = v8214;

    // 0x1407b82c7: or r11, r10
    r11 = v9847;

    // 0x1407b82d1: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9246;

    // 0x1407b82d5: mov rdi, rcx
    rdi = v9916;

    // 0x1407b82d8: or rdi, rsi
    rdi = v9903;

    // 0x1407b82db: or rdi, r11
    rdi = v9896;

    // 0x1407b82e6: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v8836;

    // 0x1407b82ed: mov r10, rbx
    r10 = v9956;

    // 0x1407b82f0: or r10, rcx
    r10 = v9916;

    // 0x1407b82fa: mov rcx, r10
    rcx = v9960;

    // 0x1407b82fd: or rcx, rsi
    rcx = v9903;

    // 0x1407b8307: or rdx, rcx
    rdx = v9876;

    // 0x1407b830a: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v9063;

    // 0x1407b8311: or rdx, rsi
    rdx = v9998;

    // 0x1407b8314: or rdx, r11
    rdx = v10007;

    // 0x1407b8322: or r12, qword ptr [rbp - 0x68]
    r12 = t159;

    // 0x1407b8326: setne cl
    rcx = t160;

    // 0x1407b8329: or cl, r10b
    rcx = t161;

    // 0x1407b832c: and cl, al
    rcx = t162;

    // 0x1407b832e: movzx eax, cl
    rax = t163;

    // 0x1407b8331: or rax, rdi
    rax = v10066;

    // 0x1407b833e: imul rcx, rax
    rcx = t164;

    // 0x1407b834c: add rax, rcx
    rax = t165;

    // 0x1407b834f: mov rdi, rax
    rdi = v10083;

    // 0x1407b835c: imul rax, rdx
    rax = v10093;

    // 0x1407b836d: mov rdx, qword ptr [rbp - 0x88]
    rdx = v8717;

    // 0x1407b8374: imul rdi, qword ptr [rdx + 0xe8]
    rdi = t166;

    // 0x1407b8380: imul rcx, qword ptr [rdx + 0x120]
    rcx = v7207;

    // 0x1407b838c: mov r11, qword ptr [rdx]
    r11 = v6356;

    // 0x1407b8396: mov rax, qword ptr [rdx + 8]
    rax = v6509;

    // 0x1407b83a1: mov rax, qword ptr [rdx + 0x30]
    rax = v6717;

    // 0x1407b83ac: mov rax, qword ptr [rdx + 0x88]
    rax = v6805;

    // 0x1407b83ba: mov rax, qword ptr [rdx + 0xf0]
    rax = v6958;

    // 0x1407b83c5: mov rdx, qword ptr [rdx + 0x100]
    rdx = v7176;

    // 0x1407b83d6: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8292;

    // 0x1407b83da: mov rdi, qword ptr [rbp - 0x60]
    rdi = v8330;

    // 0x1407b83ec: mov rdi, qword ptr [rbp - 0x58]
    rdi = v8351;

    // 0x1407b83f7: mov rcx, rdi
    rcx = v10236;

    // 0x1407b83fe: mov r10, rdi
    r10 = v10236;

    // 0x1407b843b: add rdx, rax
    rdx = v10206;

    // 0x1407b8442: mov r9, rax
    r9 = v10327;

    // 0x1407b8454: mov rax, qword ptr [rbp - 0xe8]
    rax = v8578;

    // 0x1407b846d: xor r13, rax
    r13 = t167;

    // 0x1407b8470: imul r13, rax
    r13 = t168;

    // 0x1407b8474: mov rcx, r13
    rcx = v10393;

    // 0x1407b8477: shr rcx, 0x3c
    rcx = t169;

    // 0x1407b847b: mov r10, r13
    r10 = v10393;

    // 0x1407b847e: shr r10, 0x20
    r10 = t170;

    // 0x1407b8482: shr r10, cl
    r10 = t171;

    // 0x1407b8485: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8691;

    // 0x1407b848f: xor r10, r13
    r10 = t172;

    // 0x1407b8492: imul r10, rax
    r10 = t173;

    // 0x1407b8496: xor r10, r8
    r10 = t174;

    // 0x1407b84a7: sub rax, rdx
    rax = v10464;

    // 0x1407b84ae: mov r13, rbx
    r13 = v9956;

    // 0x1407b84b1: add rax, rdx
    rax = v10460;

    // 0x1407b84b4: sub r10, rax
    r10 = v10453;

    // 0x1407b84c1: add r8, r10
    r8 = t175;

    // 0x1407b84c8: add r8, rax
    r8 = v10480;

    // 0x1407b84cb: mov rax, qword ptr [rbp - 0x48]
    rax = v9119;

    // 0x1407b84cf: add r9, rax
    r9 = v10518;

    // 0x1407b84e0: xor rax, rdi
    rax = t176;

    // 0x1407b84e3: imul rax, rdi
    rax = t177;

    // 0x1407b84e7: mov rcx, rax
    rcx = v10548;

    // 0x1407b84ea: shr rcx, 0x3c
    rcx = t178;

    // 0x1407b84ee: mov rbx, rax
    rbx = v10548;

    // 0x1407b84f1: shr rbx, 0x20
    rbx = t179;

    // 0x1407b84f5: shr rbx, cl
    rbx = t180;

    // 0x1407b84f8: xor rbx, rax
    rbx = t181;

    // 0x1407b84fb: imul rbx, rdi
    rbx = t182;

    // 0x1407b84ff: xor rbx, qword ptr [rbp - 0x40]
    rbx = t183;

    // 0x1407b850d: sub rax, r8
    rax = v10595;

    // 0x1407b8515: mov rdi, rbx
    rdi = v10588;

    // 0x1407b8518: sub rdi, r8
    rdi = v10609;

    // 0x1407b851b: sub rdi, rax
    rdi = v10611;

    // 0x1407b8528: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v9552;

    // 0x1407b852f: xor rdx, r9
    rdx = t184;

    // 0x1407b8532: imul rdx, r9
    rdx = t185;

    // 0x1407b8536: mov rcx, rdx
    rcx = v10638;

    // 0x1407b8539: shr rcx, 0x3c
    rcx = t186;

    // 0x1407b853d: mov r10, rdx
    r10 = v10638;

    // 0x1407b8540: shr r10, 0x20
    r10 = t187;

    // 0x1407b8544: shr r10, cl
    r10 = t188;

    // 0x1407b8551: add rcx, rdi
    rcx = t189;

    // 0x1407b8554: xor r10, rdx
    r10 = t190;

    // 0x1407b8557: imul r10, r9
    r10 = t191;

    // 0x1407b855b: xor r10, r15
    r10 = t192;

    // 0x1407b855e: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v9507;

    // 0x1407b856d: add r9, r8
    r9 = v10510;

    // 0x1407b8570: sub r10, r8
    r10 = v10688;

    // 0x1407b8573: sub r10, rax
    r10 = v10711;

    // 0x1407b8576: sub r10, rcx
    r10 = v10719;

    // 0x1407b8583: sub rax, r9
    rax = v10735;

    // 0x1407b858b: sub r10, rax
    r10 = v10727;

    // 0x1407b8598: add rcx, r10
    rcx = t193;

    // 0x1407b859b: add r9, r11
    r9 = v10141;

    // 0x1407b859e: add r9, rax
    r9 = v10767;

    // 0x1407b85a9: add r9, rcx
    r9 = v10775;

    // 0x1407b85d0: mov rdi, qword ptr [rbp - 0x20]
    rdi = v10193;

    // 0x1407b85d4: mov rax, rdi
    rax = v10816;

    // 0x1407b85d7: imul rax, rcx
    rax = t194;

    // 0x1407b85db: add r12, rax
    r12 = t195;

    // 0x1407b85de: mov rax, rsi
    rax = v10005;

    // 0x1407b85e1: or rdx, rsi
    rdx = v10005;

    // 0x1407b85e4: mov rsi, r13
    rsi = v10478;

    // 0x1407b85f5: imul r8, rdi
    r8 = t196;

    // 0x1407b85f9: sub r8, r12
    r8 = v10849;

    // 0x1407b8600: mov r13, qword ptr [rbp - 0xd8]
    r13 = v9980;

    // 0x1407b8607: or r13, rax
    r13 = v10832;

    // 0x1407b8623: add rdi, r15
    rdi = v10880;

    // 0x1407b862e: sub r15, rdi
    r15 = v10876;

    // 0x1407b863b: add r14, r15
    r14 = v10913;

    // 0x1407b8646: or rax, rsi
    rax = v10841;

    // 0x1407b8653: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v10154;

    // 0x1407b865a: imul rdi, rsi
    rdi = t197;

    // 0x1407b865e: mov r10, qword ptr [rbp - 0xf0]
    r10 = v10180;

    // 0x1407b8665: sub rdi, r10
    rdi = t198;

    // 0x1407b866c: sub rsi, r10
    rsi = t199;

    // 0x1407b866f: sub rsi, rax
    rsi = v10967;

    // 0x1407b8677: add rsi, rax
    rsi = v10963;

    // 0x1407b867a: add rsi, r10
    rsi = v10953;

    // 0x1407b8694: mov r11, qword ptr [rbp - 0x88]
    r11 = v8717;

    // 0x1407b86a2: or rdx, qword ptr [rbp - 0x108]
    rdx = v9960;

    // 0x1407b86b7: mov rax, qword ptr [rbp - 0x100]
    rax = v10167;

    // 0x1407b86be: imul rdi, rax
    rdi = t200;

    // 0x1407b86d0: mov r10, rdx
    r10 = v11073;

    // 0x1407b86d7: add r10, rdi
    r10 = v11069;

    // 0x1407b86e8: imul rsi, rax
    rsi = t201;

    // 0x1407b86ec: imul rax, r9
    rax = t202;

    // 0x1407b86f0: add rsi, rdx
    rsi = v11099;

    // 0x1407b86f3: add rax, rdx
    rax = v11103;

    // 0x1407b86f6: mov r9, qword ptr [rbp - 0x18]
    r9 = v9903;

    // 0x1407b86fe: add r10, rsi
    r10 = v11085;

    // 0x1407b8701: sub rax, rsi
    rax = v11115;

    // 0x1407b8704: mov rdi, qword ptr [rbp - 0x90]
    rdi = v9847;

    // 0x1407b870f: add rax, r10
    rax = v11129;

    // 0x1407b8720: imul rax, qword ptr [rbp - 0x10]
    rax = v11170;

    // 0x1407b8732: imul rdx, qword ptr [rbp - 0x118]
    rdx = v8188;

    // 0x1407b8741: mov rax, qword ptr [rbp - 0x68]
    rax = v10111;

    // 0x1407b874c: add r8, r12
    r8 = v10843;

    // 0x1407b8759: mov rsi, qword ptr [rbp - 0x20]
    rsi = v10193;

    // 0x1407b875d: imul rax, rsi
    rax = t203;

    // 0x1407b8764: imul rcx, rsi
    rcx = t204;

    // 0x1407b8772: imul rdx, rsi
    rdx = t205;

    // 0x1407b8776: add rax, r8
    rax = v11226;

    // 0x1407b8779: sub rcx, r8
    rcx = v11237;

    // 0x1407b877c: sub rdx, r8
    rdx = v11243;

    // 0x1407b877f: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v9507;

    // 0x1407b8786: or rsi, qword ptr [rbp - 0x28]
    rsi = v9246;

    // 0x1407b878a: sub r15, r14
    r15 = v10905;

    // 0x1407b8797: add r8, r15
    r8 = v11288;

    // 0x1407b87a6: add rax, rsi
    rax = v11247;

    // 0x1407b87a9: sub rdx, rsi
    rdx = v11263;

    // 0x1407b87ac: sub rcx, rsi
    rcx = v11255;

    // 0x1407b87b3: add rax, rdx
    rax = v11317;

    // 0x1407b87b6: sub rcx, rdx
    rcx = v11333;

    // 0x1407b87bd: add rcx, rax
    rcx = v11345;

    // 0x1407b87c7: or r13, qword ptr [rbp - 0x80]
    r13 = v9896;

    // 0x1407b87d9: mov rsi, qword ptr [rbp - 0x58]
    rsi = v10335;

    // 0x1407b87e1: add rsi, rax
    rsi = v11393;

    // 0x1407b87eb: mov rsi, qword ptr [rbp - 0x78]
    rsi = v10126;

    // 0x1407b87f6: mov rsi, qword ptr [rbp - 0x38]
    rsi = v10520;

    // 0x1407b87fe: add rsi, rax
    rsi = v11393;

    // 0x1407b8812: mov r12, qword ptr [rbp - 0xc0]
    r12 = v10141;

    // 0x1407b882c: mov eax, dword ptr [rbp - 0x94]
    rax = t206;

    // 0x1407b8838: mov r14d, dword ptr [rbp - 0x98]
    r14 = t207;

    // 0x1407b883f: and r14d, dword ptr [rbp - 0xa0]
    r14 = t208;

    // 0x1407b886a: add rsi, rbx
    rsi = t209;

    // 0x1407b8885: mov rax, qword ptr [rbp - 0xa8]
    rax = v9892;

    // 0x1407b88a1: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9246;

    // 0x1407b88ac: add r10d, esi
    r10 = t210;

    // 0x1407b88c1: shr rsi, 0x20
    rsi = t211;

    // 0x1407b88c5: sub esi, r9d
    rsi = t212;

    // 0x1407b8909: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9903;

    // 0x1407b8912: mov rdi, qword ptr [rbp - 0x88]
    rdi = v8717;

    // 0x1407b8923: mov rax, qword ptr [rbp - 0xa8]
    rax = v9892;

    // 0x1407b8988: mov r12, rdi
    r12 = v11783;

    // 0x1407b899a: mov rsi, qword ptr [rbp - 0x10]
    rsi = v11298;

    // 0x1407b899e: sub r15, rsi
    r15 = v11280;

    // 0x1407b89ab: add rcx, r15
    rcx = v11977;

    // 0x1407b89b2: sub r15, rcx
    r15 = v11969;

    // 0x1407b89bd: add rax, qword ptr [rbp - 0xb8]
    rax = v8201;

    // 0x1407b89c4: add rax, qword ptr [rbp - 0x48]
    rax = v12003;

    // 0x1407b89c8: add rax, qword ptr [rbp - 0x40]
    rax = v12011;

    // 0x1407b89cc: add rax, rsi
    rax = v12019;

    // 0x1407b89cf: add rax, rcx
    rax = v12027;

    // 0x1407b89d2: add rax, r15
    rax = v12035;

    // 0x1407b89ed: pop rbp
    rbp = v8159;

    // 0x1403d40d2: mov rsp, r12
    rsp = v11959;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10995;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11151;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6627;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6770;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6805;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11201;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11365;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6993;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11407;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v11426;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7242;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7277;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11445;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d0ae: pop rax
    rax = v12127;

    // 0x14038d0c9: pop rax
    rax = v12395;

    // 0x14038d18b: pop rbx
    rbx = v12145;

    // 0x14038d18c: pop rax
    rax = v12442;

    // 0x1401b7eb4: mov rax, qword ptr [r12]
    rax = v12791;

    // 0x142296360: mov rbp, rsp
    rbp = v12888;

    // 0x14229636a: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v12429;

    // 0x142296395: mov rdi, rax
    rdi = v12932;

    // 0x1422963a5: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v12125;

    // 0x1422963c0: mov rdx, qword ptr [r12 + 0x199]
    rdx = v12849;

    // 0x14229642f: imul rcx, rax
    rcx = v13146;

    // 0x142296462: mov rax, rdx
    rax = v13036;

    // 0x14229648d: mov rdx, rsi
    rdx = v12990;

    // 0x142296490: mov r11, rsi
    r11 = v12990;

    // 0x142296493: xor r11, r9
    r11 = t213;

    // 0x142296496: imul r11, r9
    r11 = t214;

    // 0x14229649a: mov rcx, r11
    rcx = v13256;

    // 0x14229649d: shr rcx, 0x3c
    rcx = t215;

    // 0x1422964a1: mov r8, r11
    r8 = v13256;

    // 0x1422964a4: shr r8, 0x20
    r8 = t216;

    // 0x1422964a8: shr r8, cl
    r8 = t217;

    // 0x1422964b5: mov r14, rsi
    r14 = v12990;

    // 0x1422964b8: xor r14, rbx
    r14 = t218;

    // 0x1422964bb: imul r14, rbx
    r14 = t219;

    // 0x1422964bf: mov rcx, r14
    rcx = v13296;

    // 0x1422964c2: shr rcx, 0x3c
    rcx = t220;

    // 0x1422964c6: mov rsi, r14
    rsi = v13296;

    // 0x1422964c9: shr rsi, 0x20
    rsi = t221;

    // 0x1422964cd: shr rsi, cl
    rsi = t222;

    // 0x1422964d0: xor r8, r11
    r8 = t223;

    // 0x1422964d3: imul r8, r9
    r8 = t224;

    // 0x1422964d7: xor rsi, r14
    rsi = t225;

    // 0x1422964da: imul rsi, rbx
    rsi = t226;

    // 0x1422964de: xor r8, rsi
    r8 = t227;

    // 0x1422964ee: sete bl
    rbx = t228;

    // 0x142296502: mov r9, rdx
    r9 = v13245;

    // 0x142296505: xor r9, r8
    r9 = t229;

    // 0x142296508: imul r9, r8
    r9 = t230;

    // 0x14229650c: mov rcx, r9
    rcx = v13392;

    // 0x14229650f: shr rcx, 0x3c
    rcx = t231;

    // 0x142296513: mov r11, r9
    r11 = v13392;

    // 0x142296516: shr r11, 0x20
    r11 = t232;

    // 0x14229651a: shr r11, cl
    r11 = t233;

    // 0x14229651d: xor r11, r9
    r11 = t234;

    // 0x142296520: imul r11, r8
    r11 = t235;

    // 0x142296524: xor r11, rsi
    r11 = t236;

    // 0x14229653b: sete r8b
    r8 = t237;

    // 0x14229653f: mov r15, r8
    r15 = v13467;

    // 0x142296553: mov r9, rdx
    r9 = v13245;

    // 0x142296556: xor r9, r8
    r9 = t238;

    // 0x142296559: imul r9, r8
    r9 = t239;

    // 0x14229655d: mov rcx, r9
    rcx = v13493;

    // 0x142296560: shr rcx, 0x3c
    rcx = t240;

    // 0x142296564: mov r11, r9
    r11 = v13493;

    // 0x142296567: shr r11, 0x20
    r11 = t241;

    // 0x14229656b: shr r11, cl
    r11 = t242;

    // 0x14229656e: xor r11, r9
    r11 = t243;

    // 0x142296571: imul r11, r8
    r11 = t244;

    // 0x142296575: mov ecx, ebx
    rcx = t245;

    // 0x142296577: and cl, r15b
    rcx = t246;

    // 0x14229657d: and cl, dil
    rcx = t247;

    // 0x142296580: xor r11, rsi
    r11 = t248;

    // 0x142296592: mov rdi, rax
    rdi = v13209;

    // 0x14229659c: sete al
    rax = t249;

    // 0x1422965b7: or rax, rcx
    rax = v13617;

    // 0x1422965c4: imul rcx, rax
    rcx = v13631;

    // 0x1422965d5: mov r10, rax
    r10 = v13639;

    // 0x1422965d8: mov rdx, r12
    rdx = v12787;

    // 0x1422965db: mov r12, qword ptr [r12 + 0x170]
    r12 = v12151;

    // 0x1422965ed: mov r9, r12
    r9 = v13651;

    // 0x1422965f0: xor r9, r8
    r9 = v13653;

    // 0x1422965f7: mov rcx, r9
    rcx = v13664;

    // 0x1422965fe: mov rsi, r9
    rsi = v13664;

    // 0x142296612: mov rbx, r12
    rbx = v13651;

    // 0x142296615: xor rbx, r11
    rbx = v13693;

    // 0x14229661c: mov rcx, rbx
    rcx = v13704;

    // 0x142296623: mov rax, rbx
    rax = v13704;

    // 0x142296645: mov r9, r12
    r9 = v13651;

    // 0x142296648: xor r9, r8
    r9 = v13755;

    // 0x14229664f: mov rcx, r9
    rcx = v13766;

    // 0x142296656: mov r11, r9
    r11 = v13766;

    // 0x142296667: imul r10, qword ptr [rdx + 8]
    r10 = v12095;

    // 0x1422966b2: mov r11, r12
    r11 = v13651;

    // 0x1422966b5: xor r11, r9
    r11 = v13897;

    // 0x1422966bc: mov rcx, r11
    rcx = v13908;

    // 0x1422966c3: mov rbx, r11
    rbx = v13908;

    // 0x1422966f4: mov r11, r12
    r11 = v13651;

    // 0x1422966f7: xor r11, r9
    r11 = v13971;

    // 0x1422966fe: mov rcx, r11
    rcx = v13982;

    // 0x142296705: mov r14, r11
    r14 = v13982;

    // 0x142296733: mov rax, qword ptr [rdx + 0x30]
    rax = v12101;

    // 0x142296741: mov r14, rax
    r14 = v14064;

    // 0x142296744: xor r14, r11
    r14 = t250;

    // 0x142296747: imul r14, r11
    r14 = t251;

    // 0x14229674b: mov rcx, r14
    rcx = v14077;

    // 0x14229674e: shr rcx, 0x3c
    rcx = t252;

    // 0x142296752: mov r9, r14
    r9 = v14077;

    // 0x142296755: shr r9, 0x20
    r9 = t253;

    // 0x142296759: shr r9, cl
    r9 = t254;

    // 0x142296765: xor r9, r14
    r9 = t255;

    // 0x142296768: imul r9, r11
    r9 = t256;

    // 0x142296776: mov r11, rax
    r11 = v14064;

    // 0x142296779: xor r11, r8
    r11 = t257;

    // 0x14229677c: imul r11, r8
    r11 = t258;

    // 0x142296780: mov rcx, r11
    rcx = v14141;

    // 0x142296783: shr rcx, 0x3c
    rcx = t259;

    // 0x142296787: mov r14, r11
    r14 = v14141;

    // 0x14229678a: shr r14, 0x20
    r14 = t260;

    // 0x14229678e: shr r14, cl
    r14 = t261;

    // 0x142296791: xor r14, r11
    r14 = t262;

    // 0x142296794: imul r14, r8
    r14 = t263;

    // 0x1422967a2: sub r8, rbx
    r8 = v14181;

    // 0x1422967bd: xor r14, r9
    r14 = t264;

    // 0x1422967cd: sete r10b
    r10 = t265;

    // 0x1422967df: mov r14, rax
    r14 = v14064;

    // 0x1422967e2: xor r14, r11
    r14 = t266;

    // 0x1422967e5: imul r14, r11
    r14 = t267;

    // 0x1422967e9: mov rcx, r14
    rcx = v14267;

    // 0x1422967ec: shr rcx, 0x3c
    rcx = t268;

    // 0x1422967f0: mov r15, r14
    r15 = v14267;

    // 0x1422967f3: shr r15, 0x20
    r15 = t269;

    // 0x1422967f7: shr r15, cl
    r15 = t270;

    // 0x1422967fa: xor r15, r14
    r15 = t271;

    // 0x1422967fd: imul r15, r11
    r15 = t272;

    // 0x142296801: xor r15, r9
    r15 = t273;

    // 0x142296811: sete dl
    rdx = t274;

    // 0x142296821: mov r14, rax
    r14 = v14064;

    // 0x142296824: xor r14, r11
    r14 = t275;

    // 0x142296827: imul r14, r11
    r14 = t276;

    // 0x14229682b: mov rcx, r14
    rcx = v14341;

    // 0x14229682e: shr rcx, 0x3c
    rcx = t277;

    // 0x142296832: mov r15, r14
    r15 = v14341;

    // 0x142296835: shr r15, 0x20
    r15 = t278;

    // 0x142296839: shr r15, cl
    r15 = t279;

    // 0x14229683c: xor r15, r14
    r15 = t280;

    // 0x14229683f: imul r15, r11
    r15 = t281;

    // 0x142296843: xor r15, r9
    r15 = t282;

    // 0x142296853: sete r14b
    r14 = t283;

    // 0x142296865: xor rax, r11
    rax = t284;

    // 0x142296868: imul rax, r11
    rax = t285;

    // 0x14229686c: mov rcx, rax
    rcx = v14413;

    // 0x14229686f: shr rcx, 0x3c
    rcx = t286;

    // 0x142296873: mov rsi, rax
    rsi = v14413;

    // 0x142296876: shr rsi, 0x20
    rsi = t287;

    // 0x14229687a: shr rsi, cl
    rsi = t288;

    // 0x14229687d: xor rsi, rax
    rsi = t289;

    // 0x142296880: imul rsi, r11
    rsi = t290;

    // 0x142296884: xor rsi, r9
    rsi = t291;

    // 0x14229688b: add r8, rbx
    r8 = v14115;

    // 0x14229688e: mov rax, rsi
    rax = v14453;

    // 0x142296891: sub rax, r8
    rax = v14479;

    // 0x14229689e: add rsi, rax
    rsi = t292;

    // 0x1422968a1: and dl, r10b
    rdx = t293;

    // 0x1422968a4: and dl, r14b
    rdx = t294;

    // 0x1422968a7: movzx eax, dl
    rax = t295;

    // 0x1422968ad: mov r10, rax
    r10 = v14517;

    // 0x1422968be: mov r9, r12
    r9 = v13651;

    // 0x1422968c1: xor r9, rax
    r9 = v14537;

    // 0x1422968c8: mov rcx, r9
    rcx = v14548;

    // 0x1422968cf: mov rbx, r9
    rbx = v14548;

    // 0x1422968dd: add rsi, r8
    rsi = v14471;

    // 0x1422968f1: mov r8, r12
    r8 = v13651;

    // 0x1422968f4: xor r8, rax
    r8 = v14600;

    // 0x1422968fb: mov rcx, r8
    rcx = v14611;

    // 0x142296902: mov r9, r8
    r9 = v14611;

    // 0x142296915: mov rdx, qword ptr [rbp - 0x90]
    rdx = v13091;

    // 0x142296928: sub rdi, rsi
    rdi = v14662;

    // 0x142296957: mov r11, r12
    r11 = v13651;

    // 0x14229695a: mov rax, r12
    rax = v13651;

    // 0x14229695d: xor r11, r9
    r11 = v14708;

    // 0x142296964: mov rcx, r11
    rcx = v14721;

    // 0x14229696b: mov r14, r11
    r14 = v14721;

    // 0x14229699a: mov r11, r12
    r11 = v13651;

    // 0x1422969a4: xor r11, r9
    r11 = v14780;

    // 0x1422969ab: mov rcx, r11
    rcx = v14802;

    // 0x1422969b2: mov r15, r11
    r15 = v14802;

    // 0x1422969bc: mov r10, qword ptr [rbp - 0x88]
    r10 = v13649;

    // 0x1422969c3: mov r14, qword ptr [r10]
    r14 = v12824;

    // 0x1422969c6: mov rcx, qword ptr [r10 + 0xc0]
    rcx = v12504;

    // 0x1422969d4: mov rcx, qword ptr [r10 + 0xf0]
    rcx = v12520;

    // 0x1422969e2: mov rcx, qword ptr [r10 + 0x128]
    rcx = v12139;

    // 0x1422969ff: mov rcx, qword ptr [rbp - 0x38]
    rcx = v13056;

    // 0x142296a03: mov r10, qword ptr [rbp - 0x30]
    r10 = v13154;

    // 0x142296a07: mov r12, qword ptr [rbp - 0x28]
    r12 = v13180;

    // 0x142296a46: xor rax, rdx
    rax = v14961;

    // 0x142296a4d: mov rcx, rax
    rcx = v14970;

    // 0x142296a54: mov r15, rax
    r15 = v14970;

    // 0x142296a7c: sub r15, rsi
    r15 = v15010;

    // 0x142296a7f: sub r15, rdi
    r15 = v15046;

    // 0x142296a8c: mov r8, qword ptr [rbp - 0x18]
    r8 = v13245;

    // 0x142296a90: xor r8, r9
    r8 = t296;

    // 0x142296a93: imul r8, r9
    r8 = t297;

    // 0x142296a97: mov rcx, r8
    rcx = v15073;

    // 0x142296a9a: shr rcx, 0x3c
    rcx = t298;

    // 0x142296a9e: mov rdx, r8
    rdx = v15073;

    // 0x142296aa1: mov r10, r8
    r10 = v15073;

    // 0x142296aa4: shr rdx, 0x20
    rdx = t299;

    // 0x142296aa8: shr rdx, cl
    rdx = t300;

    // 0x142296ab8: xor rdx, r10
    rdx = t301;

    // 0x142296abb: imul rdx, r9
    rdx = t302;

    // 0x142296abf: xor rdx, qword ptr [rbp - 0x20]
    rdx = t303;

    // 0x142296ad6: add rcx, rsi
    rcx = v14581;

    // 0x142296ae6: add rax, rdx
    rax = t304;

    // 0x142296aed: sub rdx, rsi
    rdx = v15125;

    // 0x142296af0: sub rdx, rdi
    rdx = v15195;

    // 0x142296af3: sub rdx, r8
    rdx = v15203;

    // 0x142296af6: mov r10, qword ptr [rbp - 0xb0]
    r10 = v13573;

    // 0x142296b00: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v13230;

    // 0x142296b14: sub rsi, rcx
    rsi = v15232;

    // 0x142296b1e: mov r13, rax
    r13 = v15242;

    // 0x142296b28: sub rdx, rsi
    rdx = v15211;

    // 0x142296b35: add rax, rdx
    rax = t305;

    // 0x142296b38: add rcx, r14
    rcx = v14833;

    // 0x142296b3b: add rcx, rsi
    rcx = v15279;

    // 0x142296b3e: mov r9, qword ptr [rbp - 0xf0]
    r9 = v13597;

    // 0x142296b49: add rcx, rax
    rcx = v15287;

    // 0x142296b63: mov r8, qword ptr [rbp - 0x88]
    r8 = v13649;

    // 0x142296b6d: mov rax, qword ptr [rbp - 0x60]
    rax = v13806;

    // 0x142296b7f: mov rcx, r10
    rcx = v15219;

    // 0x142296bc0: mov bl, byte ptr [rbp - 3]
    rbx = t306;

    // 0x142296bc5: mov al, byte ptr [rbp - 1]
    rax = t307;

    // 0x142296bc8: and al, byte ptr [rbp - 2]
    rax = t308;

    // 0x142296bdf: mov rax, qword ptr [rbp - 0x90]
    rax = v13091;

    // 0x142296c0e: mov rdx, rdi
    rdx = v15223;

    // 0x142296c5e: mov esi, dword ptr [rbp - 0x10]
    rsi = t309;

    // 0x142296c61: and sil, dl
    rsi = t310;

    // 0x142296c67: mov cl, byte ptr [rbp - 4]
    rcx = t311;

    // 0x142296c99: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v13884;

    // 0x142296cbc: add r10, qword ptr [rbp - 0x48]
    r10 = t312;

    // 0x142296cc3: mov rdx, rdi
    rdx = v15750;

    // 0x142296cdc: add rdx, rcx
    rdx = v15820;

    // 0x142296cf1: mov rax, qword ptr [rbp - 0x78]
    rax = v14211;

    // 0x142296d01: shr r10, 8
    r10 = t313;

    // 0x142296d05: sub r10, rdx
    r10 = t314;

    // 0x142296d08: sub r10, rsi
    r10 = v15912;

    // 0x142296d0b: mov r14, qword ptr [rbp - 0x50]
    r14 = v14517;

    // 0x142296d17: or r14, rax
    r14 = v15884;

    // 0x142296d1a: mov rax, r14
    rax = v15945;

    // 0x142296d1d: mov rdi, qword ptr [rbp - 0x80]
    rdi = v12910;

    // 0x142296d41: add rsi, rdi
    rsi = v15954;

    // 0x142296d60: add rax, rcx
    rax = v15982;

    // 0x142296d63: add rdx, rcx
    rdx = v15988;

    // 0x142296d66: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v14672;

    // 0x142296d6d: or rdi, qword ptr [rbp - 0x20]
    rdi = v15134;

    // 0x142296d71: mov rcx, rdi
    rcx = v16010;

    // 0x142296d74: mov r12, rdi
    r12 = v16010;

    // 0x142296d7b: add rsi, rcx
    rsi = v15972;

    // 0x142296d7e: sub rdx, rcx
    rdx = v16000;

    // 0x142296d81: sub rax, rcx
    rax = v15992;

    // 0x142296d88: add rsi, rdx
    rsi = v16025;

    // 0x142296d8b: sub rax, rdx
    rax = v16041;

    // 0x142296d92: mov r13, r9
    r13 = v15295;

    // 0x142296d95: add rax, rsi
    rax = v16053;

    // 0x142296d9f: mov rax, r14
    rax = v15945;

    // 0x142296da2: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v14848;

    // 0x142296dc9: add r10, rcx
    r10 = v16096;

    // 0x142296dd6: imul rdx, rcx
    rdx = t315;

    // 0x142296de4: imul rdi, rcx
    rdi = t316;

    // 0x142296de8: add rdx, rsi
    rdx = v16124;

    // 0x142296deb: add rdi, rsi
    rdi = v16130;

    // 0x142296dee: mov rax, r14
    rax = v15945;

    // 0x142296df1: mov r8, qword ptr [rbp - 0x98]
    r8 = v14861;

    // 0x142296e18: add r11, r8
    r11 = v16152;

    // 0x142296e25: mov r9, r8
    r9 = v16152;

    // 0x142296e2c: add r9, rbx
    r9 = v16166;

    // 0x142296e2f: sub rbx, r8
    rbx = v16166;

    // 0x142296e4a: add rsi, qword ptr [rbp - 0xb8]
    rsi = v14874;

    // 0x142296e6b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v15396;

    // 0x142296e90: mov r15, r14
    r15 = v15945;

    // 0x142296ea5: mov rax, qword ptr [rbp - 0xa0]
    rax = v13651;

    // 0x142296eb0: sub r8, rax
    r8 = v16241;

    // 0x142296ec1: add r8, rsi
    r8 = v16340;

    // 0x142296ed2: add rax, r14
    rax = v16356;

    // 0x142296edd: mov rax, r12
    rax = v16019;

    // 0x142296ee4: add r10, rax
    r10 = v16114;

    // 0x142296ee7: sub rdi, rax
    rdi = v16142;

    // 0x142296eea: sub rdx, rax
    rdx = v16134;

    // 0x142296eed: mov r12, qword ptr [rbp - 0xd0]
    r12 = v15242;

    // 0x142296ef8: add r10, rdi
    r10 = v16387;

    // 0x142296efb: sub rdx, rdi
    rdx = v16403;

    // 0x142296efe: mov rdi, r13
    rdi = v16073;

    // 0x142296f05: add rdx, r10
    rdx = v16417;

    // 0x142296f08: mov r13, qword ptr [rbp - 0x88]
    r13 = v13649;

    // 0x142296f16: mov rdx, qword ptr [rbp - 0x98]
    rdx = v16204;

    // 0x142296f1d: add rdx, qword ptr [rbp - 0xb8]
    rdx = v14874;

    // 0x142296f39: add rax, rbx
    rax = v16194;

    // 0x142296f3c: add rcx, rbx
    rcx = v16194;

    // 0x142296f3f: add r11, r9
    r11 = v16320;

    // 0x142296f42: sub rax, r9
    rax = v16487;

    // 0x142296f45: sub rcx, r9
    rcx = v16495;

    // 0x142296f4c: add r11, rax
    r11 = v16527;

    // 0x142296f4f: sub rcx, rax
    rcx = v16519;

    // 0x142296f52: mov rdx, rdi
    rdx = v16433;

    // 0x142296f59: add rcx, r11
    rcx = v16531;

    // 0x142296f71: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v13651;

    // 0x142296f78: add rax, rcx
    rax = v16578;

    // 0x142296f7b: add rax, r8
    rax = v16352;

    // 0x142296f7e: sub rsi, r8
    rsi = v16340;

    // 0x142296f8f: add rcx, rsi
    rcx = v16596;

    // 0x142296f96: mov r10, r12
    r10 = v16411;

    // 0x142296f99: add rax, rsi
    rax = v16618;

    // 0x142296f9c: sub rcx, rsi
    rcx = v16610;

    // 0x142296fa3: mov r8, rdx
    r8 = v16547;

    // 0x142296fa6: add rcx, rax
    rcx = v16624;

    // 0x142296fb0: mov rdi, qword ptr [rbp - 0x18]
    rdi = v16280;

    // 0x142296fb4: add rdi, qword ptr [rbp - 0x50]
    rdi = v16245;

    // 0x142296fb8: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v13230;

    // 0x142296fbf: mov rax, qword ptr [rbp - 0xb0]
    rax = v13573;

    // 0x142296fc8: mov rcx, qword ptr [rbp - 0x90]
    rcx = v13091;

    // 0x142296fd1: mov r15, qword ptr [rbp - 0xd8]
    r15 = v15624;

    // 0x142296fd8: mov rax, r15
    rax = v16695;

    // 0x142296fe2: mov r9, qword ptr [rbp - 0x30]
    r9 = v15027;

    // 0x142296fe6: mov rcx, r9
    rcx = v16711;

    // 0x142296fec: sub rcx, rax
    rcx = v16715;

    // 0x142296ff4: mov rsi, qword ptr [rbp - 0x40]
    rsi = v15575;

    // 0x142296fff: mov r12, rdi
    r12 = v16667;

    // 0x142297002: sub rsi, rax
    rsi = v16744;

    // 0x142297005: sub rsi, rcx
    rsi = v16754;

    // 0x14229700c: mov rbx, rsi
    rbx = v16770;

    // 0x14229700f: mov edx, dword ptr [rbp - 0x10]
    rdx = t317;

    // 0x142297012: and dl, byte ptr [rbp - 0xa]
    rdx = t318;

    // 0x142297018: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v13467;

    // 0x142297021: mov r11, qword ptr [rbp - 0x28]
    r11 = v15176;

    // 0x142297025: mov rdx, r11
    rdx = v16797;

    // 0x142297028: sub rdx, r12
    rdx = t319;

    // 0x14229702b: lea rsi, [r12 + rax]
    rsi = v16752;

    // 0x14229702f: sub rdx, rax
    rdx = v16801;

    // 0x142297032: add rsi, rcx
    rsi = v16809;

    // 0x142297035: sub rdx, rcx
    rdx = v16811;

    // 0x142297038: add rsi, rbx
    rsi = v16819;

    // 0x14229703b: sub rdx, rbx
    rdx = v16827;

    // 0x142297042: add rdx, rsi
    rdx = v16835;

    // 0x14229705a: mov rax, rdx
    rax = v16855;

    // 0x14229708c: mov al, byte ptr [rbp - 5]
    rax = t320;

    // 0x14229708f: sub al, bl
    rax = t321;

    // 0x142297096: mov rax, r15
    rax = v16695;

    // 0x1422970a7: mov rax, r9
    rax = v16711;

    // 0x1422970bb: mov rax, r11
    rax = v16797;

    // 0x1422970be: shr rax, 0x38
    rax = t322;

    // 0x1422970c2: sub al, bl
    rax = t323;

    // 0x1422970c4: sub al, sil
    rax = t323;

    // 0x1422970c7: sub al, dil
    rax = t323;

    // 0x1422970ca: sub al, dl
    rax = t323;

    // 0x1422970cc: mul byte ptr [rbp - 4]
    rax = t324;

    // 0x1422970cf: mov rcx, qword ptr [rbp - 0x58]
    rcx = v15886;

    // 0x1422970d3: add rcx, qword ptr [rbp - 0xa8]
    rcx = v15846;

    // 0x1422970eb: add rcx, qword ptr [rbp - 0x68]
    rcx = v17088;

    // 0x1422970ef: mov rax, rcx
    rax = v17132;

    // 0x142297110: mov rdx, qword ptr [rbp - 0x78]
    rdx = v16366;

    // 0x142297114: sub r14, rdx
    r14 = v16316;

    // 0x142297121: add rax, r14
    rax = v17182;

    // 0x142297128: sub r14, rax
    r14 = v17174;

    // 0x142297135: add r14, rcx
    r14 = v17204;

    // 0x14229713c: mov rcx, qword ptr [rbp - 0x80]
    rcx = v16297;

    // 0x142297140: add rcx, qword ptr [rbp - 0xc8]
    rcx = v14835;

    // 0x142297147: add rcx, rdx
    rcx = v17220;

    // 0x14229714a: add rcx, rax
    rcx = v17228;

    // 0x14229714d: add rcx, r14
    rcx = v17236;

    // 0x142297161: mov r12, r13
    r12 = v16447;

    // 0x14229716b: pop rbp
    rbp = v12137;

    // 0x14038d534: mov rsp, r12
    rsp = v17270;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t325;
    zmm0 = t326;
    zmm0 = t327;
    zmm0 = t328;
    zmm0 = t329;
    zmm0 = t330;
    zmm0 = t331;
    zmm0 = t332;
    zmm0 = 0xffffffffffffffd80000000000000000;

    // 0x14038d56b: mov r12, rsp
    r12 = v17302;

    // 0x1410a6415: mov rbp, rsp
    rbp = v18396;

    // 0x1410a6418: sub rsp, 0x230
    rsp = 0x7fff001febd0;

    // 0x1410a641f: mov rax, qword ptr [r12]
    rax = v18336;

    // 0x1410a642a: mov rax, qword ptr [r12 + 8]
    rax = v15351;

    // 0x1410a6433: mov rax, qword ptr [r12 + 0x30]
    rax = v12101;

    // 0x1410a643f: mov r14, qword ptr [r12 + 0x198]
    r14 = v18357;

    // 0x1410a6477: mov r8, rdx
    r8 = v18499;

    // 0x1410a6494: mov rax, r9
    rax = v18527;

    // 0x1410a64e0: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v12125;

    // 0x1410a64ef: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v16439;

    // 0x1410a6530: mov rdx, r9
    rdx = v18672;

    // 0x1410a654e: add rcx, rsi
    rcx = v18715;

    // 0x1410a656c: mov rcx, r9
    rcx = v18672;

    // 0x1410a6586: add rax, rdx
    rax = v18777;

    // 0x1410a65a1: mov rsi, rcx
    rsi = v18795;

    // 0x1410a65a4: mov rdx, rcx
    rdx = v18795;

    // 0x1410a65a7: xor rsi, rax
    rsi = v18797;

    // 0x1410a65ae: mov rcx, rsi
    rcx = v18810;

    // 0x1410a65b5: mov r8, rsi
    r8 = v18810;

    // 0x1410a65c6: mov r9, r8
    r9 = v18846;

    // 0x1410a65d3: mov rsi, rdx
    rsi = v18801;

    // 0x1410a65d6: mov rbx, rdx
    rbx = v18801;

    // 0x1410a65d9: xor rsi, rax
    rsi = v18852;

    // 0x1410a65e0: mov rcx, rsi
    rcx = v18865;

    // 0x1410a65e7: mov r8, rsi
    r8 = v18865;

    // 0x1410a6626: mov rdx, r9
    rdx = v18850;

    // 0x1410a664f: mov r11, rbx
    r11 = v18856;

    // 0x1410a6652: mov r9, rbx
    r9 = v18856;

    // 0x1410a6659: xor r11, r8
    r11 = v18980;

    // 0x1410a6660: mov rcx, r11
    rcx = v19004;

    // 0x1410a6667: mov rbx, r11
    rbx = v19004;

    // 0x1410a6698: mov r15, rcx
    r15 = v19089;

    // 0x1410a66ac: mov r11, r9
    r11 = v18984;

    // 0x1410a66af: xor r11, r8
    r11 = v19104;

    // 0x1410a66b6: mov rcx, r11
    rcx = v19115;

    // 0x1410a66bd: mov rbx, r11
    rbx = v19115;

    // 0x1410a66c4: shr rbx, cl
    rbx = v19130;

    // 0x1410a6704: imul rcx, rdi
    rcx = v19225;

    // 0x1410a6708: mov r9, rdi
    r9 = v19218;

    // 0x1410a6719: mov rdx, r14
    rdx = v18457;

    // 0x1410a6753: sub rsi, r11
    rsi = v19315;

    // 0x1410a675f: add rax, r11
    rax = v19347;

    // 0x1410a6766: add rax, rsi
    rax = v19355;

    // 0x1410a6781: mov r14, r11
    r14 = v19377;

    // 0x1410a6784: xor r14, rsi
    r14 = v19379;

    // 0x1410a678b: mov rcx, r14
    rcx = v19390;

    // 0x1410a6792: mov rax, r14
    rax = v19390;

    // 0x1410a67ad: mov r12, r11
    r12 = v19377;

    // 0x1410a67b0: xor r12, r15
    r12 = v19419;

    // 0x1410a67b7: mov rcx, r12
    rcx = v19441;

    // 0x1410a67be: mov r8, r12
    r8 = v19441;

    // 0x1410a6816: mov r15, r11
    r15 = v19377;

    // 0x1410a6819: xor r15, rax
    r15 = v19545;

    // 0x1410a6820: mov rcx, r15
    rcx = v19556;

    // 0x1410a6827: mov r12, r15
    r12 = v19556;

    // 0x1410a684d: mov rdi, rcx
    rdi = v19620;

    // 0x1410a6861: mov r15, r11
    r15 = v19377;

    // 0x1410a6864: xor r15, rax
    r15 = v19635;

    // 0x1410a686b: mov rcx, r15
    rcx = v19646;

    // 0x1410a6872: mov r12, r15
    r12 = v19646;

    // 0x1410a68b2: mov r12, r9
    r12 = v19231;

    // 0x1410a68b5: or r12, rax
    r12 = v19750;

    // 0x1410a68bc: imul r12, rax
    r12 = v19759;

    // 0x1410a68e7: mov rdi, r11
    rdi = v19377;

    // 0x1410a68ea: mov r10, r11
    r10 = v19377;

    // 0x1410a68ed: xor r10, r15
    r10 = v19792;

    // 0x1410a68f4: mov rcx, r10
    rcx = v19805;

    // 0x1410a68fb: mov r11, r10
    r11 = v19805;

    // 0x1410a6912: mov rdx, rdi
    rdx = v19794;

    // 0x1410a6915: xor rdx, r10
    rdx = v19841;

    // 0x1410a691c: mov rcx, rdx
    rcx = v19852;

    // 0x1410a6923: mov rax, rdx
    rax = v19852;

    // 0x1410a6967: mov rdx, rdi
    rdx = v19794;

    // 0x1410a696a: xor rdx, rax
    rdx = v19941;

    // 0x1410a6971: mov rcx, rdx
    rcx = v19952;

    // 0x1410a6978: mov r10, rdx
    r10 = v19952;

    // 0x1410a69b7: mov rdx, rdi
    rdx = v19794;

    // 0x1410a69ba: xor rdx, rax
    rdx = v20039;

    // 0x1410a69c1: mov rcx, rdx
    rcx = v20050;

    // 0x1410a69c8: mov r10, rdx
    r10 = v20050;

    // 0x1410a6a1d: add rax, r9
    rax = v20159;

    // 0x1410a6a26: mov r9, rbx
    r9 = v20169;

    // 0x1410a6a33: mov rbx, qword ptr [rbp - 0x80]
    rbx = v18499;

    // 0x1410a6a3b: sub r14, rax
    r14 = v20203;

    // 0x1410a6a45: add r9, rax
    r9 = v20225;

    // 0x1410a6a52: mov rdx, rdi
    rdx = v19794;

    // 0x1410a6a55: mov r12, rdi
    r12 = v19794;

    // 0x1410a6a5c: xor rdx, rax
    rdx = v20241;

    // 0x1410a6a63: mov rcx, rdx
    rcx = v20265;

    // 0x1410a6a6a: mov rsi, rdx
    rsi = v20265;

    // 0x1410a6a79: add r9, r14
    r9 = v20233;

    // 0x1410a6a91: mov r10, qword ptr [rbp - 0xc8]
    r10 = v18600;

    // 0x1410a6a98: mov rdi, r10
    rdi = v20330;

    // 0x1410a6a9b: xor rdi, rdx
    rdi = t333;

    // 0x1410a6a9e: imul rdi, rdx
    rdi = t334;

    // 0x1410a6aa2: mov rcx, rdi
    rcx = v20341;

    // 0x1410a6aa5: shr rcx, 0x3c
    rcx = t335;

    // 0x1410a6aa9: mov rax, rdi
    rax = v20341;

    // 0x1410a6aac: shr rax, 0x20
    rax = t336;

    // 0x1410a6ab0: shr rax, cl
    rax = t337;

    // 0x1410a6ab6: mov r8, rsi
    r8 = v20370;

    // 0x1410a6ac0: xor rax, rdi
    rax = t338;

    // 0x1410a6ac3: imul rax, rdx
    rax = t339;

    // 0x1410a6ad1: mov rsi, r10
    rsi = v20330;

    // 0x1410a6ad4: xor rsi, rdx
    rsi = t340;

    // 0x1410a6ad7: imul rsi, rdx
    rsi = t341;

    // 0x1410a6adb: mov rcx, rsi
    rcx = v20412;

    // 0x1410a6ade: shr rcx, 0x3c
    rcx = t342;

    // 0x1410a6ae2: mov rdi, rsi
    rdi = v20412;

    // 0x1410a6ae5: shr rdi, 0x20
    rdi = t343;

    // 0x1410a6ae9: shr rdi, cl
    rdi = t344;

    // 0x1410a6aec: xor rdi, rsi
    rdi = t345;

    // 0x1410a6aef: imul rdi, rdx
    rdi = t346;

    // 0x1410a6b05: xor rdi, rax
    rdi = t347;

    // 0x1410a6b12: xor rcx, rdi
    rcx = t348;

    // 0x1410a6b1c: sete r8b
    r8 = t349;

    // 0x1410a6b2e: mov rdi, r10
    rdi = v20330;

    // 0x1410a6b31: mov r9, r10
    r9 = v20330;

    // 0x1410a6b34: xor rdi, rdx
    rdi = t350;

    // 0x1410a6b37: imul rdi, rdx
    rdi = t351;

    // 0x1410a6b3b: mov rcx, rdi
    rcx = v20512;

    // 0x1410a6b3e: shr rcx, 0x3c
    rcx = t352;

    // 0x1410a6b42: mov r10, rdi
    r10 = v20512;

    // 0x1410a6b45: shr r10, 0x20
    r10 = t353;

    // 0x1410a6b49: shr r10, cl
    r10 = t354;

    // 0x1410a6b4c: xor r10, rdi
    r10 = t355;

    // 0x1410a6b4f: imul r10, rdx
    r10 = t356;

    // 0x1410a6b53: xor r10, rax
    r10 = t357;

    // 0x1410a6b62: xor rdx, r10
    rdx = t358;

    // 0x1410a6b6c: sete cl
    rcx = t359;

    // 0x1410a6b6f: mov r14d, ecx
    r14 = t360;

    // 0x1410a6b82: mov rdi, r9
    rdi = v20503;

    // 0x1410a6b85: xor rdi, rdx
    rdi = t361;

    // 0x1410a6b88: imul rdi, rdx
    rdi = t362;

    // 0x1410a6b8c: mov rcx, rdi
    rcx = v20609;

    // 0x1410a6b8f: shr rcx, 0x3c
    rcx = t363;

    // 0x1410a6b93: mov r10, rdi
    r10 = v20609;

    // 0x1410a6b96: shr r10, 0x20
    r10 = t364;

    // 0x1410a6b9a: shr r10, cl
    r10 = t365;

    // 0x1410a6b9d: xor r10, rdi
    r10 = t366;

    // 0x1410a6ba0: imul r10, rdx
    r10 = t367;

    // 0x1410a6ba4: xor r10, rax
    r10 = t368;

    // 0x1410a6ba7: mov eax, r14d
    rax = t360;

    // 0x1410a6baa: and al, r8b
    rax = t369;

    // 0x1410a6bb7: xor rcx, r10
    rcx = t370;

    // 0x1410a6bc6: sete cl
    rcx = t371;

    // 0x1410a6bcf: movzx eax, al
    rax = t372;

    // 0x1410a6bd8: and eax, ecx
    rax = t373;

    // 0x1410a6bda: or eax, dword ptr [rbp - 0x60]
    rax = t374;

    // 0x1410a6bdd: mov rdi, rax
    rdi = v20716;

    // 0x1410a6bee: mov rdx, qword ptr [rbp - 0x10]
    rdx = v18856;

    // 0x1410a6bf2: xor rdx, rax
    rdx = v20736;

    // 0x1410a6bf9: mov rcx, rdx
    rcx = v20747;

    // 0x1410a6c00: mov r8, rdx
    r8 = v20747;

    // 0x1410a6c1c: mov rax, r8
    rax = v20787;

    // 0x1410a6c1f: sub rax, rsi
    rax = v20805;

    // 0x1410a6c2f: imul r13, rdi
    r13 = t375;

    // 0x1410a6c3d: mov r8, qword ptr [rbp - 0xb0]
    r8 = v18639;

    // 0x1410a6c44: mov rdi, r8
    rdi = v20831;

    // 0x1410a6c47: xor rdi, rdx
    rdi = v20829;

    // 0x1410a6c4e: mov rcx, rdi
    rcx = v20842;

    // 0x1410a6c55: mov rax, rdi
    rax = v20842;

    // 0x1410a6c5f: add r13, rsi
    r13 = v20825;

    // 0x1410a6c73: mov rsi, r8
    rsi = v20831;

    // 0x1410a6c76: mov r9, r8
    r9 = v20831;

    // 0x1410a6c79: xor rsi, rdx
    rsi = v20890;

    // 0x1410a6c80: mov rcx, rsi
    rcx = v20903;

    // 0x1410a6c87: mov rdi, rsi
    rdi = v20903;

    // 0x1410a6c98: mov r10, rbx
    r10 = v20211;

    // 0x1410a6cab: sub rsi, r13
    rsi = t376;

    // 0x1410a6cd5: mov r8, rcx
    r8 = v21015;

    // 0x1410a6ce9: mov rdi, r9
    rdi = v20894;

    // 0x1410a6cec: mov r14, r9
    r14 = v20894;

    // 0x1410a6cef: xor rdi, rdx
    rdi = v21030;

    // 0x1410a6cf6: mov rcx, rdi
    rcx = v21043;

    // 0x1410a6cfd: mov r9, rdi
    r9 = v21043;

    // 0x1410a6d3c: mov rdi, r14
    rdi = v21034;

    // 0x1410a6d3f: xor rdi, rdx
    rdi = v21128;

    // 0x1410a6d46: mov rcx, rdi
    rcx = v21139;

    // 0x1410a6d4d: mov r9, rdi
    r9 = v21139;

    // 0x1410a6d66: mov r8, r10
    r8 = v20943;

    // 0x1410a6d97: mov r9, r14
    r9 = v21034;

    // 0x1410a6d9a: xor r9, rdi
    r9 = v21242;

    // 0x1410a6da1: mov rcx, r9
    rcx = v21253;

    // 0x1410a6da8: mov r10, r9
    r10 = v21253;

    // 0x1410a6dc3: mov rax, r10
    rax = v21293;

    // 0x1410a6dc6: sub rax, r13
    rax = t377;

    // 0x1410a6dc9: sub rax, rsi
    rax = v21313;

    // 0x1410a6dd6: add rdi, rax
    rdi = t378;

    // 0x1410a6de3: mov r9, r12
    r9 = v20245;

    // 0x1410a6de6: xor r9, rax
    r9 = v21339;

    // 0x1410a6ded: mov rcx, r9
    rcx = v21350;

    // 0x1410a6df4: mov r10, r9
    r10 = v21350;

    // 0x1410a6e25: mov rax, r10
    rax = v21390;

    // 0x1410a6e28: sub rax, r13
    rax = t379;

    // 0x1410a6e2b: sub rax, rsi
    rax = v21441;

    // 0x1410a6e2e: sub rax, rdi
    rax = v21449;

    // 0x1410a6e3b: add r10, rax
    r10 = t380;

    // 0x1410a6e4d: lea rax, [rdx + r13]
    rax = v20871;

    // 0x1410a6e51: add rax, r10
    rax = v21499;

    // 0x1410a6e5e: sub r14, rax
    r14 = t381;

    // 0x1410a6e6b: mov r11, qword ptr [rbp - 0xd0]
    r11 = v18444;

    // 0x1410a6e72: mov r12, r11
    r12 = v21521;

    // 0x1410a6e75: xor r12, r15
    r12 = t382;

    // 0x1410a6e78: imul r12, r15
    r12 = t383;

    // 0x1410a6e7c: mov rcx, r12
    rcx = v21532;

    // 0x1410a6e7f: shr rcx, 0x3c
    rcx = t384;

    // 0x1410a6e83: mov rbx, r12
    rbx = v21532;

    // 0x1410a6e86: shr rbx, 0x20
    rbx = t385;

    // 0x1410a6e8a: shr rbx, cl
    rbx = t386;

    // 0x1410a6e97: mov r9, r11
    r9 = v21521;

    // 0x1410a6e9a: xor r9, r8
    r9 = t387;

    // 0x1410a6e9d: imul r9, r8
    r9 = t388;

    // 0x1410a6ea1: mov rcx, r9
    rcx = v21572;

    // 0x1410a6ea4: shr rcx, 0x3c
    rcx = t389;

    // 0x1410a6ea8: mov rax, r9
    rax = v21572;

    // 0x1410a6eab: shr rax, 0x20
    rax = t390;

    // 0x1410a6eaf: shr rax, cl
    rax = t391;

    // 0x1410a6eb2: xor rbx, r12
    rbx = t392;

    // 0x1410a6eb5: imul rbx, r15
    rbx = t393;

    // 0x1410a6eb9: xor rax, r9
    rax = t394;

    // 0x1410a6ebc: imul rax, r8
    rax = t395;

    // 0x1410a6ec0: xor rbx, rax
    rbx = t396;

    // 0x1410a6ecd: xor r15, rbx
    r15 = t397;

    // 0x1410a6eda: mov r9, r11
    r9 = v21521;

    // 0x1410a6edd: xor r9, r8
    r9 = t398;

    // 0x1410a6ee0: imul r9, r8
    r9 = t399;

    // 0x1410a6ee4: mov rcx, r9
    rcx = v21650;

    // 0x1410a6ee7: shr rcx, 0x3c
    rcx = t400;

    // 0x1410a6eeb: mov rbx, r9
    rbx = v21650;

    // 0x1410a6eee: shr rbx, 0x20
    rbx = t401;

    // 0x1410a6ef2: shr rbx, cl
    rbx = t402;

    // 0x1410a6ef5: xor rbx, r9
    rbx = t403;

    // 0x1410a6ef8: imul rbx, r8
    rbx = t404;

    // 0x1410a6efc: xor rbx, rax
    rbx = t405;

    // 0x1410a6f09: xor rcx, rbx
    rcx = t406;

    // 0x1410a6f0c: mov r12, qword ptr [rbp - 0x58]
    r12 = v19246;

    // 0x1410a6f13: mov r9, qword ptr [rbp - 0x20]
    r9 = v19302;

    // 0x1410a6f26: or rcx, r15
    rcx = t407;

    // 0x1410a6f29: sete bl
    rbx = t408;

    // 0x1410a6f39: mov r9, r11
    r9 = v21521;

    // 0x1410a6f3c: xor r9, r8
    r9 = t409;

    // 0x1410a6f3f: imul r9, r8
    r9 = t410;

    // 0x1410a6f43: mov rcx, r9
    rcx = v21763;

    // 0x1410a6f46: shr rcx, 0x3c
    rcx = t411;

    // 0x1410a6f4a: mov r15, r9
    r15 = v21763;

    // 0x1410a6f4d: shr r15, 0x20
    r15 = t412;

    // 0x1410a6f51: shr r15, cl
    r15 = t413;

    // 0x1410a6f54: xor r15, r9
    r15 = t414;

    // 0x1410a6f57: imul r15, r8
    r15 = t415;

    // 0x1410a6f5b: xor r15, rax
    r15 = t416;

    // 0x1410a6f71: sete r8b
    r8 = t417;

    // 0x1410a6f7b: mov r15, r8
    r15 = v21826;

    // 0x1410a6f88: xor r11, r8
    r11 = t418;

    // 0x1410a6f8b: imul r11, r8
    r11 = t419;

    // 0x1410a6f8f: mov rcx, r11
    rcx = v21844;

    // 0x1410a6f92: shr rcx, 0x3c
    rcx = t420;

    // 0x1410a6f96: mov rbx, r11
    rbx = v21844;

    // 0x1410a6f99: shr rbx, 0x20
    rbx = t421;

    // 0x1410a6f9d: shr rbx, cl
    rbx = t422;

    // 0x1410a6fa0: xor rbx, r11
    rbx = t423;

    // 0x1410a6fa3: imul rbx, r8
    rbx = t424;

    // 0x1410a6fa7: xor rbx, rax
    rbx = t425;

    // 0x1410a6faa: sub rbx, r13
    rbx = t426;

    // 0x1410a6fad: sub rbx, rsi
    rbx = v21891;

    // 0x1410a6fb0: sub rbx, rdi
    rbx = v21899;

    // 0x1410a6fb3: sub rbx, r10
    rbx = v21907;

    // 0x1410a6fb6: sub rbx, r14
    rbx = v21915;

    // 0x1410a6fc3: add rax, rbx
    rax = t427;

    // 0x1410a6fc6: add r13, qword ptr [rbp - 0x88]
    r13 = t428;

    // 0x1410a6fcd: add r13, rdx
    r13 = v21941;

    // 0x1410a6fd0: add r13, r10
    r13 = v21949;

    // 0x1410a6fd3: add r13, r14
    r13 = v21957;

    // 0x1410a6fda: mov r14, r15
    r14 = v21833;

    // 0x1410a6fee: mov rbx, qword ptr [rbp - 0x70]
    rbx = v19794;

    // 0x1410a6ff2: mov rdi, rbx
    rdi = v21992;

    // 0x1410a6ff5: xor rdi, rsi
    rdi = v21990;

    // 0x1410a6ffc: mov rcx, rdi
    rcx = v22003;

    // 0x1410a7003: mov rdx, rdi
    rdx = v22003;

    // 0x1410a7017: add r13, rcx
    r13 = t429;

    // 0x1410a701a: add r13, rax
    r13 = v22034;

    // 0x1410a7035: mov rsi, rbx
    rsi = v21992;

    // 0x1410a7038: xor rsi, rax
    rsi = v22072;

    // 0x1410a703f: mov rcx, rsi
    rcx = v22083;

    // 0x1410a7046: mov rdi, rsi
    rdi = v22083;

    // 0x1410a7099: mov r12, qword ptr [rbp - 0x78]
    r12 = v19732;

    // 0x1410a70a1: add rax, rdx
    rax = v22158;

    // 0x1410a70ae: mov rcx, qword ptr [rbp - 0x68]
    rcx = v18431;

    // 0x1410a70b2: imul rdi, rcx
    rdi = t430;

    // 0x1410a70ba: sub rcx, rax
    rcx = t431;

    // 0x1410a70c7: add rcx, rsi
    rcx = t432;

    // 0x1410a70ca: mov r8, qword ptr [rbp - 0x18]
    r8 = v20716;

    // 0x1410a70ce: mov rdx, r8
    rdx = v22234;

    // 0x1410a70d1: imul rdx, rcx
    rdx = t433;

    // 0x1410a70d5: sub rdi, rax
    rdi = t434;

    // 0x1410a70d8: sub rdi, rdx
    rdi = t435;

    // 0x1410a70db: add rdi, rsi
    rdi = t436;

    // 0x1410a70de: mov r9, qword ptr [rbp - 0x50]
    r9 = v21475;

    // 0x1410a70e2: or r9, qword ptr [rbp - 0xa0]
    r9 = v21417;

    // 0x1410a70e9: mov rsi, r9
    rsi = v22268;

    // 0x1410a70ec: mov r15, r9
    r15 = v22268;

    // 0x1410a70f3: mov r10, qword ptr [rbp - 0x28]
    r10 = v20964;

    // 0x1410a70f7: or rsi, r10
    rsi = v22290;

    // 0x1410a70fe: sub rcx, rdx
    rcx = t437;

    // 0x1410a7101: add rdx, rax
    rdx = t438;

    // 0x1410a7104: sub rcx, rdi
    rcx = v22303;

    // 0x1410a7107: add rdx, rdi
    rdx = v22311;

    // 0x1410a7114: add rsi, rdx
    rsi = t439;

    // 0x1410a7117: mov rax, r14
    rax = v21977;

    // 0x1410a711a: or rax, qword ptr [rbp - 0x48]
    rax = v21719;

    // 0x1410a7122: mov r13, rax
    r13 = v22347;

    // 0x1410a7129: add rsi, rcx
    rsi = v22337;

    // 0x1410a7133: mov rdx, rbx
    rdx = v21992;

    // 0x1410a7148: mov r9, rcx
    r9 = v22410;

    // 0x1410a714b: mov rcx, rbx
    rcx = v21992;

    // 0x1410a714e: mov r14, rbx
    r14 = v21992;

    // 0x1410a715c: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v18444;

    // 0x1410a7163: sub rsi, rbx
    rsi = v22446;

    // 0x1410a7166: mov rax, r8
    rax = v22234;

    // 0x1410a7169: or rax, r12
    rax = v22456;

    // 0x1410a716c: imul rax, rsi
    rax = t440;

    // 0x1410a7170: mov r11, rsi
    r11 = v22448;

    // 0x1410a71ad: mov rdi, rbx
    rdi = v21992;

    // 0x1410a71ce: mov rdi, r8
    rdi = v22559;

    // 0x1410a71fc: mov rcx, rsi
    rcx = v22660;

    // 0x1410a7203: sub rdx, r14
    rdx = v22683;

    // 0x1410a7206: add rdx, rcx
    rdx = v22692;

    // 0x1410a7209: sub rdx, rax
    rdx = t441;

    // 0x1410a7210: add rdx, rax
    rdx = v22465;

    // 0x1410a7213: mov rcx, r11
    rcx = v22469;

    // 0x1410a7216: sub rcx, rdx
    rcx = t442;

    // 0x1410a7219: lea rax, [rdx + r14]
    rax = v22727;

    // 0x1410a721d: neg rdx
    rdx = t443;

    // 0x1410a7224: add rax, rdx
    rax = v22745;

    // 0x1410a7227: sub rcx, rdx
    rcx = v22737;

    // 0x1410a722e: add rcx, rax
    rcx = v22759;

    // 0x1410a7250: mov r14, qword ptr [rbp - 0xa8]
    r14 = v18514;

    // 0x1410a7268: mov r9, qword ptr [rbp - 0x10]
    r9 = v18856;

    // 0x1410a726c: mov rdi, r9
    rdi = v22825;

    // 0x1410a726f: xor rdi, rsi
    rdi = v22823;

    // 0x1410a7276: mov rcx, rdi
    rcx = v22836;

    // 0x1410a727d: mov rax, rdi
    rax = v22836;

    // 0x1410a72a5: mov rsi, r9
    rsi = v22825;

    // 0x1410a72a8: xor rsi, rdx
    rsi = v22886;

    // 0x1410a72af: mov rcx, rsi
    rcx = v22897;

    // 0x1410a72b6: mov rdi, rsi
    rdi = v22897;

    // 0x1410a7304: mov rsi, r14
    rsi = v22809;

    // 0x1410a731f: mov rdi, r13
    rdi = v22966;

    // 0x1410a7345: mov rcx, r14
    rcx = v22809;

    // 0x1410a7360: mov r9, r13
    r9 = v22966;

    // 0x1410a73a7: mov rcx, r14
    rcx = v22809;

    // 0x1410a73cc: mov r8, qword ptr [rbp - 0x40]
    r8 = v20298;

    // 0x1410a73f1: btr rax, 0x3f
    rax = v23230;

    // 0x1410a73f6: or rax, rcx
    rax = v23350;

    // 0x1410a7407: add r10, r15
    r10 = v22800;

    // 0x1410a7417: mov rcx, rax
    rcx = v23375;

    // 0x1410a7420: imul rcx, qword ptr [rbp - 0x18]
    rcx = t444;

    // 0x1410a7425: sub rax, rcx
    rax = t445;

    // 0x1410a742b: add r10, rcx
    r10 = t446;

    // 0x1410a743c: add rcx, rax
    rcx = t447;

    // 0x1410a7444: sub rax, rcx
    rax = v23405;

    // 0x1410a7447: add r10, rcx
    r10 = v23421;

    // 0x1410a7458: add rcx, rax
    rcx = t448;

    // 0x1410a7460: sub rax, rcx
    rax = v23447;

    // 0x1410a7463: add r10, rcx
    r10 = v23455;

    // 0x1410a7470: add rcx, r10
    rcx = t449;

    // 0x1410a7478: add rcx, rax
    rcx = v23499;

    // 0x1410a7491: mov rdi, rcx
    rdi = v23549;

    // 0x1410a74b0: mov r9, r12
    r9 = v23294;

    // 0x1410a74b7: mov rdx, r12
    rdx = v23294;

    // 0x1410a74d9: setb r13b
    r13 = 0x0;

    // 0x1410a74f3: seta r15b
    r15 = 0x0;

    // 0x1410a74ff: mov r14, rsi
    r14 = v23704;

    // 0x1410a751c: mov rsi, r12
    rsi = v23294;

    // 0x1410a7527: and r12d, 0x1dcb8a
    r12 = 0x0;

    // 0x1410a7537: sete bl
    rbx = 0x1;

    // 0x1410a7555: setb dil
    rdi = 0x0;

    // 0x1410a755b: add eax, esi
    rax = 0x0;

    // 0x1410a7575: seta r8b
    r8 = 0x0;

    // 0x1410a757f: sete r9b
    r9 = 0x1;

    // 0x1410a7589: or edx, r8d
    rdx = 0x0;

    // 0x1410a7593: mov r11, rsi
    r11 = v23947;

    // 0x1410a75a3: mov r14d, ecx
    r14 = 0xd14a3;

    // 0x1410a75a6: shl rcx, 0x2a
    rcx = 0x34528c0000000000;

    // 0x1410a75aa: movabs rsi, 0x3ffffffffff
    rsi = 0x3ffffffffff;

    // 0x1410a75b4: and r10, rsi
    r10 = 0x322d898d524;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t450;
    *(uint8_t*)0x7fff001fee4e = t451;
    *(uint8_t*)0x7fff001fee4d = t452;
    *(uint8_t*)0x7fff001fee4c = t453;
    *(uint8_t*)0x7fff001fee4b = t454;
    *(uint8_t*)0x7fff001fee4a = t455;
    *(uint8_t*)0x7fff001fee49 = t456;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t457;
    *(uint8_t*)0x7fff001fee76 = t458;
    *(uint8_t*)0x7fff001fee75 = t459;
    *(uint8_t*)0x7fff001fee74 = t460;
    *(uint8_t*)0x7fff001fee73 = t461;
    *(uint8_t*)0x7fff001fee72 = t462;
    *(uint8_t*)0x7fff001fee71 = t463;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t464;
    *(uint8_t*)0x7fff001fee96 = t465;
    *(uint8_t*)0x7fff001fee95 = t466;
    *(uint8_t*)0x7fff001fee94 = t467;
    *(uint8_t*)0x7fff001fee93 = t468;
    *(uint8_t*)0x7fff001fee92 = t469;
    *(uint8_t*)0x7fff001fee91 = t470;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t471;
    *(uint8_t*)0x7fff001feece = t472;
    *(uint8_t*)0x7fff001feecd = t473;
    *(uint8_t*)0x7fff001feecc = t474;
    *(uint8_t*)0x7fff001feecb = t475;
    *(uint8_t*)0x7fff001feeca = t476;
    *(uint8_t*)0x7fff001feec9 = t477;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t478;
    *(uint8_t*)0x7fff001fee26 = t479;
    *(uint8_t*)0x7fff001fee25 = t480;
    *(uint8_t*)0x7fff001fee24 = t481;
    *(uint8_t*)0x7fff001fee23 = t482;
    *(uint8_t*)0x7fff001fee22 = t483;
    *(uint8_t*)0x7fff001fee21 = t484;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t485;
    *(uint8_t*)0x7fff001fef2e = t486;
    *(uint8_t*)0x7fff001fef2d = t487;
    *(uint8_t*)0x7fff001fef2c = t488;
    *(uint8_t*)0x7fff001fef2b = t489;
    *(uint8_t*)0x7fff001fef2a = t490;
    *(uint8_t*)0x7fff001fef29 = t491;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t492;
    *(uint8_t*)0x7fff001fef3e = t493;
    *(uint8_t*)0x7fff001fef3d = t494;
    *(uint8_t*)0x7fff001fef3c = t495;
    *(uint8_t*)0x7fff001fef3b = t496;
    *(uint8_t*)0x7fff001fef3a = t497;
    *(uint8_t*)0x7fff001fef39 = t498;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t499;
    *(uint8_t*)0x7fff001fef46 = t500;
    *(uint8_t*)0x7fff001fef45 = t501;
    *(uint8_t*)0x7fff001fef44 = t502;
    *(uint8_t*)0x7fff001fef43 = t503;
    *(uint8_t*)0x7fff001fef42 = t504;
    *(uint8_t*)0x7fff001fef41 = t505;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t506;
    *(uint8_t*)0x7fff001fef66 = t507;
    *(uint8_t*)0x7fff001fef65 = t508;
    *(uint8_t*)0x7fff001fef64 = t509;
    *(uint8_t*)0x7fff001fef63 = t510;
    *(uint8_t*)0x7fff001fef62 = t511;
    *(uint8_t*)0x7fff001fef61 = t512;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t513;
    *(uint8_t*)0x7fff001fef96 = t514;
    *(uint8_t*)0x7fff001fef95 = t515;
    *(uint8_t*)0x7fff001fef94 = t516;
    *(uint8_t*)0x7fff001fef93 = t517;
    *(uint8_t*)0x7fff001fef92 = t518;
    *(uint8_t*)0x7fff001fef91 = t519;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t520;
    *(uint8_t*)0x7fff001fef9e = t521;
    *(uint8_t*)0x7fff001fef9d = t522;
    *(uint8_t*)0x7fff001fef9c = t523;
    *(uint8_t*)0x7fff001fef9b = t524;
    *(uint8_t*)0x7fff001fef9a = t525;
    *(uint8_t*)0x7fff001fef99 = t526;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t527;
    *(uint8_t*)0x7fff001fefb6 = t528;
    *(uint8_t*)0x7fff001fefb5 = t529;
    *(uint8_t*)0x7fff001fefb4 = t530;
    *(uint8_t*)0x7fff001fefb3 = t531;
    *(uint8_t*)0x7fff001fefb2 = t532;
    *(uint8_t*)0x7fff001fefb1 = t533;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14049f21d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1425eb728: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425eb739: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140a89105: push rbp
    *(uint8_t*)0x7fff001fee37 = t506;
    *(uint8_t*)0x7fff001fee36 = t507;
    *(uint8_t*)0x7fff001fee35 = t508;
    *(uint8_t*)0x7fff001fee34 = t509;
    *(uint8_t*)0x7fff001fee33 = t510;
    *(uint8_t*)0x7fff001fee32 = t511;
    *(uint8_t*)0x7fff001fee31 = t512;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a89132: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1c3f10d11c1f483d;

    // 0x140a89145: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1c3f10d11c1f483e;

    // 0x140a8914e: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v2829;

    // 0x140a89163: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t534;
    *(uint8_t*)0x7fff001fec96 = t535;
    *(uint8_t*)0x7fff001fec95 = t536;
    *(uint8_t*)0x7fff001fec94 = t537;
    *(uint8_t*)0x7fff001fec93 = t538;
    *(uint8_t*)0x7fff001fec92 = t539;
    *(uint8_t*)0x7fff001fec91 = t540;
    *(uint64_t*)0x7fff001fec90 = v2846;

    // 0x140a891a4: cmp r10, rax
    *(bytes<0>*)<sym> = 0x132df5fb683799f;

    // 0x140a891aa: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2927;

    // 0x140a891ba: cmp r10, rax
    *(bytes<0>*)<sym> = 0x132df5fb68379a0;

    // 0x140a8922b: mov qword ptr [rbp - 0x198], r13
    *(uint8_t*)0x7fff001fec9f = t541;
    *(uint8_t*)0x7fff001fec9e = t542;
    *(uint8_t*)0x7fff001fec9d = t543;
    *(uint8_t*)0x7fff001fec9c = t544;
    *(uint8_t*)0x7fff001fec9b = t545;
    *(uint8_t*)0x7fff001fec9a = t546;
    *(uint8_t*)0x7fff001fec99 = t547;
    *(uint64_t*)0x7fff001fec98 = v2794;

    // 0x140a89242: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3097;

    // 0x140a8927b: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v3010;

    // 0x140a8928c: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3192;

    // 0x140a892c4: mov ecx, r14d
    *(bytes<0>*)<sym> = t548;

    // 0x140a892d9: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3286;

    // 0x140a892f0: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3317;

    // 0x140a89301: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v2959;

    // 0x140a8931c: cmp r10, rax
    *(bytes<0>*)<sym> = 0xfcc78ec52424ab6e;

    // 0x140a89338: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3402;

    // 0x140a89398: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v3498;

    // 0x140a893f4: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3609;

    // 0x140a8943e: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v3018;

    // 0x140a89481: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3786;

    // 0x140a894b8: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v3862;

    // 0x140a8954e: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3902;

    // 0x140a89574: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v4013;

    // 0x140a895d8: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v4205;

    // 0x140a895ec: mov qword ptr [rbp - 0x148], rdx
    *(uint64_t*)0x7fff001fece8 = v4225;

    // 0x140a89600: mov qword ptr [rbp - 0x138], r9
    *(uint64_t*)0x7fff001fecf8 = v4245;

    // 0x140a8960f: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t549;
    *(uint8_t*)0x7fff001fed06 = t550;
    *(uint8_t*)0x7fff001fed05 = t551;
    *(uint8_t*)0x7fff001fed04 = t552;
    *(uint8_t*)0x7fff001fed03 = t553;
    *(uint8_t*)0x7fff001fed02 = t554;
    *(uint8_t*)0x7fff001fed01 = t555;
    *(uint64_t*)0x7fff001fed00 = v4266;

    // 0x140a89619: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4285;

    // 0x140a89626: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4298;

    // 0x140a89675: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t556;
    *(uint8_t*)0x7fff001fecde = t557;
    *(uint8_t*)0x7fff001fecdd = t558;
    *(uint8_t*)0x7fff001fecdc = t559;
    *(uint8_t*)0x7fff001fecdb = t560;
    *(uint8_t*)0x7fff001fecda = t561;
    *(uint8_t*)0x7fff001fecd9 = t562;
    *(uint64_t*)0x7fff001fecd8 = v4398;

    // 0x140a89680: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4413;

    // 0x140a89689: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t563;
    *(uint8_t*)0x7fff001fece6 = t564;
    *(uint8_t*)0x7fff001fece5 = t565;
    *(uint8_t*)0x7fff001fece4 = t566;
    *(uint8_t*)0x7fff001fece3 = t567;
    *(uint8_t*)0x7fff001fece2 = t568;
    *(uint8_t*)0x7fff001fece1 = t569;
    *(uint64_t*)0x7fff001fece0 = v4426;

    // 0x140a89698: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t570;
    *(uint8_t*)0x7fff001fecd6 = t571;
    *(uint8_t*)0x7fff001fecd5 = t572;
    *(uint8_t*)0x7fff001fecd4 = t573;
    *(uint8_t*)0x7fff001fecd3 = t574;
    *(uint8_t*)0x7fff001fecd2 = t575;
    *(uint8_t*)0x7fff001fecd1 = t576;
    *(uint64_t*)0x7fff001fecd0 = v4439;

    // 0x140a896a7: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t577;
    *(uint8_t*)0x7fff001fecb6 = t578;
    *(uint8_t*)0x7fff001fecb5 = t579;
    *(uint8_t*)0x7fff001fecb4 = t580;
    *(uint8_t*)0x7fff001fecb3 = t581;
    *(uint8_t*)0x7fff001fecb2 = t582;
    *(uint8_t*)0x7fff001fecb1 = t583;
    *(uint64_t*)0x7fff001fecb0 = v4452;

    // 0x140a896b6: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t584;
    *(uint8_t*)0x7fff001fecce = t585;
    *(uint8_t*)0x7fff001feccd = t586;
    *(uint8_t*)0x7fff001feccc = t587;
    *(uint8_t*)0x7fff001feccb = t588;
    *(uint8_t*)0x7fff001fecca = t589;
    *(uint8_t*)0x7fff001fecc9 = t590;
    *(uint64_t*)0x7fff001fecc8 = v4465;

    // 0x140a896c5: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t591;
    *(uint8_t*)0x7fff001fecae = t592;
    *(uint8_t*)0x7fff001fecad = t593;
    *(uint8_t*)0x7fff001fecac = t594;
    *(uint8_t*)0x7fff001fecab = t595;
    *(uint8_t*)0x7fff001fecaa = t596;
    *(uint8_t*)0x7fff001feca9 = t597;
    *(uint64_t*)0x7fff001feca8 = v4478;

    // 0x140a896d4: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t598;
    *(uint8_t*)0x7fff001fedee = t599;
    *(uint8_t*)0x7fff001feded = t600;
    *(uint8_t*)0x7fff001fedec = t601;
    *(uint8_t*)0x7fff001fedeb = t602;
    *(uint8_t*)0x7fff001fedea = t603;
    *(uint8_t*)0x7fff001fede9 = t604;
    *(uint64_t*)0x7fff001fede8 = v4491;

    // 0x140a896e0: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t605;
    *(uint8_t*)0x7fff001feca6 = t606;
    *(uint8_t*)0x7fff001feca5 = t607;
    *(uint8_t*)0x7fff001feca4 = t608;
    *(uint8_t*)0x7fff001feca3 = t609;
    *(uint8_t*)0x7fff001feca2 = t610;
    *(uint8_t*)0x7fff001feca1 = t611;
    *(uint64_t*)0x7fff001feca0 = v4504;

    // 0x140a896ef: mov qword ptr [rdx + rax], rcx
    *(uint64_t*)0x7fff001fec80 = v4517;

    // 0x140a8982e: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v4857;

    // 0x140a8983f: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v4676;

    // 0x140a8985d: mov qword ptr [rbp - 0x120], rsi
    *(uint64_t*)0x7fff001fed10 = v4583;

    // 0x140a89867: mov qword ptr [rbp - 0x118], r15
    *(uint64_t*)0x7fff001fed18 = v4939;

    // 0x140a89895: mov qword ptr [rbp - 0x110], rdi
    *(uint64_t*)0x7fff001fed20 = v4997;

    // 0x140a89970: mov qword ptr [rbp - 0x108], r12
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x140a899a6: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v5316;

    // 0x140a899c6: cmp r9, rax
    *(bytes<0>*)<sym> = 0x182f5c0a6566dd21;

    // 0x140a899e0: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v5386;

    // 0x140a89a03: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v5405;

    // 0x140a89a18: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v5420;

    // 0x140a89a27: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v5435;

    // 0x140a89aa8: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5584;

    // 0x140a89ac2: mov qword ptr [rbp - 0xe8], r8
    *(uint64_t*)0x7fff001fed48 = v5617;

    // 0x140a89b19: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v5722;

    // 0x140a89b26: mov dword ptr [rbp - 0x90], ecx
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x140a89b36: mov qword ptr [rbp - 0x140], r10
    *(uint64_t*)0x7fff001fecf0 = v5401;

    // 0x140a89b66: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v5804;

    // 0x140a89b84: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v5837;

    // 0x140a89b93: mov dword ptr [rbp - 0x8c], ebx
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x140a89ba3: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5875;

    // 0x140a89bd6: mov qword ptr [rbp - 0x170], r10
    *(uint64_t*)0x7fff001fecc0 = v5946;

    // 0x140a89c20: cmp qword ptr [rbp - 0x38], 0
    *(bytes<0>*)<sym> = v3786;

    // 0x140a89c61: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v6094;

    // 0x140a89c6a: mov dword ptr [rbp - 0x14], ebx
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x140a89c78: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v6134;

    // 0x140a89d2b: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v6356;

    // 0x140a89d32: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v6249;

    // 0x140a89d3c: mov qword ptr [rbp - 0xd0], r15
    *(uint64_t*)0x7fff001fed60 = v6031;

    // 0x140a89dcb: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v6551;

    // 0x140a89e50: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v6680;

    // 0x140a89e5b: mov qword ptr [r9], rbx
    *(uint64_t*)0x7fff001fee40 = v6356;

    // 0x140a89e5e: mov qword ptr [r9 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t612;
    *(uint8_t*)0x7fff001fee4e = t613;
    *(uint8_t*)0x7fff001fee4d = t614;
    *(uint8_t*)0x7fff001fee4c = t615;
    *(uint8_t*)0x7fff001fee4b = t616;
    *(uint8_t*)0x7fff001fee4a = t617;
    *(uint8_t*)0x7fff001fee49 = t618;
    *(uint64_t*)0x7fff001fee48 = v6509;

    // 0x140a89e69: mov qword ptr [r9 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t619;
    *(uint8_t*)0x7fff001fee76 = t620;
    *(uint8_t*)0x7fff001fee75 = t621;
    *(uint8_t*)0x7fff001fee74 = t622;
    *(uint8_t*)0x7fff001fee73 = t623;
    *(uint8_t*)0x7fff001fee72 = t624;
    *(uint8_t*)0x7fff001fee71 = t625;
    *(uint64_t*)0x7fff001fee70 = v6717;

    // 0x140a89e6d: mov qword ptr [r9 + 0x48], r13
    *(uint64_t*)0x7fff001fee88 = v6627;

    // 0x140a89e87: mov qword ptr [r9 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t626;
    *(uint8_t*)0x7fff001fee96 = t627;
    *(uint8_t*)0x7fff001fee95 = t628;
    *(uint8_t*)0x7fff001fee94 = t629;
    *(uint8_t*)0x7fff001fee93 = t630;
    *(uint8_t*)0x7fff001fee92 = t631;
    *(uint8_t*)0x7fff001fee91 = t632;
    *(uint64_t*)0x7fff001fee90 = v6770;

    // 0x140a89ea3: mov qword ptr [r9 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t633;
    *(uint8_t*)0x7fff001feece = t634;
    *(uint8_t*)0x7fff001feecd = t635;
    *(uint8_t*)0x7fff001feecc = t636;
    *(uint8_t*)0x7fff001feecb = t637;
    *(uint8_t*)0x7fff001feeca = t638;
    *(uint8_t*)0x7fff001feec9 = t639;
    *(uint64_t*)0x7fff001feec8 = v6805;

    // 0x140a89eca: mov qword ptr [r9 + 0xa8], rax
    *(uint64_t*)0x7fff001feee8 = v6841;

    // 0x140a89f25: mov qword ptr [r9 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t640;
    *(uint8_t*)0x7fff001fef36 = t641;
    *(uint8_t*)0x7fff001fef35 = t642;
    *(uint8_t*)0x7fff001fef34 = t643;
    *(uint8_t*)0x7fff001fef33 = t644;
    *(uint8_t*)0x7fff001fef32 = t645;
    *(uint8_t*)0x7fff001fef31 = t646;
    *(uint64_t*)0x7fff001fef30 = v6958;

    // 0x140a89f44: mov qword ptr [r9 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t647;
    *(uint8_t*)0x7fff001fef3e = t648;
    *(uint8_t*)0x7fff001fef3d = t649;
    *(uint8_t*)0x7fff001fef3c = t650;
    *(uint8_t*)0x7fff001fef3b = t651;
    *(uint8_t*)0x7fff001fef3a = t652;
    *(uint8_t*)0x7fff001fef39 = t653;
    *(uint64_t*)0x7fff001fef38 = v6993;

    // 0x140a89f83: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7064;

    // 0x140a89f9b: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v7097;

    // 0x140a89fba: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v7140;

    // 0x140a89fd1: mov qword ptr [r9 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t654;
    *(uint8_t*)0x7fff001fef46 = t655;
    *(uint8_t*)0x7fff001fef45 = t656;
    *(uint8_t*)0x7fff001fef44 = t657;
    *(uint8_t*)0x7fff001fef43 = t658;
    *(uint8_t*)0x7fff001fef42 = t659;
    *(uint8_t*)0x7fff001fef41 = t660;
    *(uint64_t*)0x7fff001fef40 = v7176;

    // 0x140a89ff5: mov qword ptr [r9 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t661;
    *(uint8_t*)0x7fff001fef66 = t662;
    *(uint8_t*)0x7fff001fef65 = t663;
    *(uint8_t*)0x7fff001fef64 = t664;
    *(uint8_t*)0x7fff001fef63 = t665;
    *(uint8_t*)0x7fff001fef62 = t666;
    *(uint8_t*)0x7fff001fef61 = t667;
    *(uint64_t*)0x7fff001fef60 = v7207;

    // 0x140a8a014: mov qword ptr [r9 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t668;
    *(uint8_t*)0x7fff001fef96 = t669;
    *(uint8_t*)0x7fff001fef95 = t670;
    *(uint8_t*)0x7fff001fef94 = t671;
    *(uint8_t*)0x7fff001fef93 = t672;
    *(uint8_t*)0x7fff001fef92 = t673;
    *(uint8_t*)0x7fff001fef91 = t674;
    *(uint64_t*)0x7fff001fef90 = v7242;

    // 0x140a8a030: mov qword ptr [r9 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t675;
    *(uint8_t*)0x7fff001fef9e = t676;
    *(uint8_t*)0x7fff001fef9d = t677;
    *(uint8_t*)0x7fff001fef9c = t678;
    *(uint8_t*)0x7fff001fef9b = t679;
    *(uint8_t*)0x7fff001fef9a = t680;
    *(uint8_t*)0x7fff001fef99 = t681;
    *(uint64_t*)0x7fff001fef98 = v7277;

    // 0x140a8a09f: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t682;
    *(uint8_t*)0x7fff001fefb6 = t683;
    *(uint8_t*)0x7fff001fefb5 = t684;
    *(uint8_t*)0x7fff001fefb4 = t685;
    *(uint8_t*)0x7fff001fefb3 = t686;
    *(uint8_t*)0x7fff001fefb2 = t687;
    *(uint8_t*)0x7fff001fefb1 = t688;
    *(uint64_t*)0x7fff001fefb0 = v7377;

    // 0x140a8a272: mov qword ptr [r14 + 0x1a8], r9
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint64_t*)0x7fff001fefe8 = v7866;

    // 0x1407b7d39: push rbp
    *(uint8_t*)0x7fff001fee37 = t689;
    *(uint8_t*)0x7fff001fee36 = t690;
    *(uint8_t*)0x7fff001fee35 = t691;
    *(uint8_t*)0x7fff001fee34 = t692;
    *(uint8_t*)0x7fff001fee33 = t693;
    *(uint8_t*)0x7fff001fee32 = t694;
    *(uint8_t*)0x7fff001fee31 = t695;
    *(uint64_t*)0x7fff001fee30 = v8159;

    // 0x1407b7d51: mov qword ptr [rbp - 0x118], r8
    *(uint64_t*)0x7fff001fed18 = v8188;

    // 0x1407b7d60: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v8201;

    // 0x1407b7d86: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xdcb92829fdf549fb;

    // 0x1407b7d99: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xdcb92829fdf549fc;

    // 0x1407b7dc4: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v8292;

    // 0x1407b7de5: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v8330;

    // 0x1407b7e56: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v8469;

    // 0x1407b7e5d: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8487;

    // 0x1407b7e6b: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v8351;

    // 0x1407b7ea3: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v8578;

    // 0x1407b7ead: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v8596;

    // 0x1407b7eee: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x5b260a09c7a2a059;

    // 0x1407b7ef4: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v8691;

    // 0x1407b7efb: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v8704;

    // 0x1407b7f64: mov qword ptr [rbp - 0x110], r10
    *(uint64_t*)0x7fff001fed20 = v8290;

    // 0x1407b7f6e: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v8836;

    // 0x1407b7f87: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t696;
    *(uint8_t*)0x7fff001fedbe = t697;
    *(uint8_t*)0x7fff001fedbd = t698;
    *(uint8_t*)0x7fff001fedbc = t699;
    *(uint8_t*)0x7fff001fedbb = t700;
    *(uint8_t*)0x7fff001fedba = t701;
    *(uint8_t*)0x7fff001fedb9 = t702;
    *(uint64_t*)0x7fff001fedb8 = v8870;

    // 0x1407b7fd1: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t703;
    *(uint8_t*)0x7fff001fedce = t704;
    *(uint8_t*)0x7fff001fedcd = t705;
    *(uint8_t*)0x7fff001fedcc = t706;
    *(uint8_t*)0x7fff001fedcb = t707;
    *(uint8_t*)0x7fff001fedca = t708;
    *(uint8_t*)0x7fff001fedc9 = t709;
    *(uint64_t*)0x7fff001fedc8 = v8964;

    // 0x1407b801d: and eax, r10d
    *(bytes<0>*)<sym> = t710;

    // 0x1407b8022: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v9063;

    // 0x1407b8035: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xbcade6892bf01fb8;

    // 0x1407b8044: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v8717;

    // 0x1407b80b3: mov dword ptr [rbp - 0x9c], edx
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x1407b80bb: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v9246;

    // 0x1407b80ce: cmp r14, rax
    *(bytes<0>*)<sym> = t711;

    // 0x1407b80d4: mov r14d, ecx
    *(bytes<0>*)<sym> = t712;

    // 0x1407b80d7: mov dword ptr [rbp - 0xa0], ecx
    *(uint32_t*)0x7fff001fed90 = t712;

    // 0x1407b80e7: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t713;
    *(uint8_t*)0x7fff001fedee = t714;
    *(uint8_t*)0x7fff001feded = t715;
    *(uint8_t*)0x7fff001fedec = t716;
    *(uint8_t*)0x7fff001fedeb = t717;
    *(uint8_t*)0x7fff001fedea = t718;
    *(uint8_t*)0x7fff001fede9 = t719;
    *(uint64_t*)0x7fff001fede8 = v9119;

    // 0x1407b8115: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t720;
    *(uint8_t*)0x7fff001fedf6 = t721;
    *(uint8_t*)0x7fff001fedf5 = t722;
    *(uint8_t*)0x7fff001fedf4 = t723;
    *(uint8_t*)0x7fff001fedf3 = t724;
    *(uint8_t*)0x7fff001fedf2 = t725;
    *(uint8_t*)0x7fff001fedf1 = t726;
    *(uint64_t*)0x7fff001fedf0 = v9206;

    // 0x1407b8125: cmp r10, rax
    *(bytes<0>*)<sym> = t727;

    // 0x1407b812b: mov edx, ecx
    *(bytes<0>*)<sym> = t728;

    // 0x1407b812d: mov dword ptr [rbp - 0x98], ecx
    *(uint32_t*)0x7fff001fed98 = t728;

    // 0x1407b816c: cmp r14, rax
    *(bytes<0>*)<sym> = t729;

    // 0x1407b8177: mov dword ptr [rbp - 0x94], eax
    *(uint8_t*)0x7fff001fed9c = t730;
    *(uint32_t*)0x7fff001fed9c = t731;

    // 0x1407b8180: and r11d, eax
    *(bytes<0>*)<sym> = t732;

    // 0x1407b8186: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v9507;

    // 0x1407b8199: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x881d663d38b9eac0;

    // 0x1407b8211: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t733;
    *(uint8_t*)0x7fff001fed56 = t734;
    *(uint8_t*)0x7fff001fed55 = t735;
    *(uint8_t*)0x7fff001fed54 = t736;
    *(uint8_t*)0x7fff001fed53 = t737;
    *(uint8_t*)0x7fff001fed52 = t738;
    *(uint8_t*)0x7fff001fed51 = t739;
    *(uint64_t*)0x7fff001fed50 = v9552;

    // 0x1407b82a6: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v9847;

    // 0x1407b82cd: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v9903;

    // 0x1407b82de: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v9927;

    // 0x1407b82e2: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v9896;

    // 0x1407b82f3: mov qword ptr [rbp - 0x108], r10
    *(uint64_t*)0x7fff001fed28 = v9960;

    // 0x1407b8300: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v9980;

    // 0x1407b8317: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v10014;

    // 0x1407b832e: movzx eax, cl
    *(bytes<0>*)<sym> = t740;
    *(bytes<0>*)<sym> = t741;

    // 0x1407b837c: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t742;
    *(uint8_t*)0x7fff001fedce = t743;
    *(uint8_t*)0x7fff001fedcd = t744;
    *(uint8_t*)0x7fff001fedcc = t745;
    *(uint8_t*)0x7fff001fedcb = t746;
    *(uint8_t*)0x7fff001fedca = t747;
    *(uint8_t*)0x7fff001fedc9 = t748;
    *(uint64_t*)0x7fff001fedc8 = v10111;

    // 0x1407b8388: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t749;
    *(uint8_t*)0x7fff001fedbe = t750;
    *(uint8_t*)0x7fff001fedbd = t751;
    *(uint8_t*)0x7fff001fedbc = t752;
    *(uint8_t*)0x7fff001fedbb = t753;
    *(uint8_t*)0x7fff001fedba = t754;
    *(uint8_t*)0x7fff001fedb9 = t755;
    *(uint64_t*)0x7fff001fedb8 = v10126;

    // 0x1407b838f: mov qword ptr [rbp - 0xc0], r11
    *(uint64_t*)0x7fff001fed70 = v10141;

    // 0x1407b839a: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t756;
    *(uint8_t*)0x7fff001fed3e = t757;
    *(uint8_t*)0x7fff001fed3d = t758;
    *(uint8_t*)0x7fff001fed3c = t759;
    *(uint8_t*)0x7fff001fed3b = t760;
    *(uint8_t*)0x7fff001fed3a = t761;
    *(uint8_t*)0x7fff001fed39 = t762;
    *(uint64_t*)0x7fff001fed38 = v10154;

    // 0x1407b83a5: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t763;
    *(uint8_t*)0x7fff001fed36 = t764;
    *(uint8_t*)0x7fff001fed35 = t765;
    *(uint8_t*)0x7fff001fed34 = t766;
    *(uint8_t*)0x7fff001fed33 = t767;
    *(uint8_t*)0x7fff001fed32 = t768;
    *(uint8_t*)0x7fff001fed31 = t769;
    *(uint64_t*)0x7fff001fed30 = v10167;

    // 0x1407b83b3: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t770;
    *(uint8_t*)0x7fff001fed46 = t771;
    *(uint8_t*)0x7fff001fed45 = t772;
    *(uint8_t*)0x7fff001fed44 = t773;
    *(uint8_t*)0x7fff001fed43 = t774;
    *(uint8_t*)0x7fff001fed42 = t775;
    *(uint8_t*)0x7fff001fed41 = t776;
    *(uint64_t*)0x7fff001fed40 = v10180;

    // 0x1407b83c1: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t777;
    *(uint8_t*)0x7fff001fee16 = t778;
    *(uint8_t*)0x7fff001fee15 = t779;
    *(uint8_t*)0x7fff001fee14 = t780;
    *(uint8_t*)0x7fff001fee13 = t781;
    *(uint8_t*)0x7fff001fee12 = t782;
    *(uint8_t*)0x7fff001fee11 = t783;
    *(uint64_t*)0x7fff001fee10 = v10193;

    // 0x1407b83de: mov qword ptr [rax + rcx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x21;
    *(uint8_t*)0x7fff001ff009 = 0x6c;
    *(uint64_t*)0x7fff001ff008 = v10212;

    // 0x1407b8412: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v10276;

    // 0x1407b8423: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v10296;

    // 0x1407b8427: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v9892;

    // 0x1407b843e: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t784;
    *(uint8_t*)0x7fff001fedde = t785;
    *(uint8_t*)0x7fff001feddd = t786;
    *(uint8_t*)0x7fff001feddc = t787;
    *(uint8_t*)0x7fff001feddb = t788;
    *(uint8_t*)0x7fff001fedda = t789;
    *(uint8_t*)0x7fff001fedd9 = t790;
    *(uint64_t*)0x7fff001fedd8 = v10335;

    // 0x1407b848b: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v10424;

    // 0x1407b84d2: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t791;
    *(uint8_t*)0x7fff001fedfe = t792;
    *(uint8_t*)0x7fff001fedfd = t793;
    *(uint8_t*)0x7fff001fedfc = t794;
    *(uint8_t*)0x7fff001fedfb = t795;
    *(uint8_t*)0x7fff001fedfa = t796;
    *(uint8_t*)0x7fff001fedf9 = t797;
    *(uint64_t*)0x7fff001fedf8 = v10520;

    // 0x1407b862a: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v10890;

    // 0x1407b8642: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v10923;

    // 0x1407b8690: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v11013;

    // 0x1407b869b: mov qword ptr [r11], rax
    *(uint64_t*)0x7fff001fee40 = v11013;

    // 0x1407b869e: mov qword ptr [r11 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t798;
    *(uint8_t*)0x7fff001fee4e = t799;
    *(uint8_t*)0x7fff001fee4d = t800;
    *(uint8_t*)0x7fff001fee4c = t801;
    *(uint8_t*)0x7fff001fee4b = t802;
    *(uint8_t*)0x7fff001fee4a = t803;
    *(uint8_t*)0x7fff001fee49 = t804;
    *(uint64_t*)0x7fff001fee48 = v10995;

    // 0x1407b8712: mov qword ptr [r11 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t805;
    *(uint8_t*)0x7fff001fee76 = t806;
    *(uint8_t*)0x7fff001fee75 = t807;
    *(uint8_t*)0x7fff001fee74 = t808;
    *(uint8_t*)0x7fff001fee73 = t809;
    *(uint8_t*)0x7fff001fee72 = t810;
    *(uint8_t*)0x7fff001fee71 = t811;
    *(uint64_t*)0x7fff001fee70 = v11151;

    // 0x1407b873a: mov qword ptr [r11 + 0xa8], rdx
    *(uint64_t*)0x7fff001feee8 = v11186;

    // 0x1407b8745: mov qword ptr [r11 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t812;
    *(uint8_t*)0x7fff001fef2e = t813;
    *(uint8_t*)0x7fff001fef2d = t814;
    *(uint8_t*)0x7fff001fef2c = t815;
    *(uint8_t*)0x7fff001fef2b = t816;
    *(uint8_t*)0x7fff001fef2a = t817;
    *(uint8_t*)0x7fff001fef29 = t818;
    *(uint64_t*)0x7fff001fef28 = v11201;

    // 0x1407b879e: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v11298;

    // 0x1407b87c0: mov qword ptr [r11 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t819;
    *(uint8_t*)0x7fff001fef36 = t820;
    *(uint8_t*)0x7fff001fef35 = t821;
    *(uint8_t*)0x7fff001fef34 = t822;
    *(uint8_t*)0x7fff001fef33 = t823;
    *(uint8_t*)0x7fff001fef32 = t824;
    *(uint8_t*)0x7fff001fef31 = t825;
    *(uint64_t*)0x7fff001fef30 = v11365;

    // 0x1407b87e4: mov qword ptr [r11 + 0x100], rsi
    *(uint64_t*)0x7fff001fef40 = v11407;

    // 0x1407b87ef: mov qword ptr [r11 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t826;
    *(uint8_t*)0x7fff001fef66 = t827;
    *(uint8_t*)0x7fff001fef65 = t828;
    *(uint8_t*)0x7fff001fef64 = t829;
    *(uint8_t*)0x7fff001fef63 = t830;
    *(uint8_t*)0x7fff001fef62 = t831;
    *(uint8_t*)0x7fff001fef61 = t832;
    *(uint64_t*)0x7fff001fef60 = v11426;

    // 0x1407b8801: mov qword ptr [r11 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v11445;

    // 0x1407b8829: mov dword ptr [rbp - 4], edx
    *(uint32_t*)0x7fff001fee2c = 0x0;

    // 0x1407b882c: mov eax, dword ptr [rbp - 0x94]
    *(bytes<0>*)<sym> = t731;

    // 0x1407b8838: mov r14d, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t728;

    // 0x1407b883f: and r14d, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t833;

    // 0x1407b88ac: add r10d, esi
    *(bytes<0>*)<sym> = t834;

    // 0x1407b88c5: sub esi, r9d
    *(bytes<0>*)<sym> = t835;

    // 0x1407b8919: mov dword ptr [rdi + 0x198], eax
    *(uint32_t*)0x7fff001fefd8 = 0x4a42a8f3;

    // 0x1407b895b: mov dword ptr [rdi + 0x19c], r8d
    *(uint32_t*)0x7fff001fefdc = 0x9e107a14;

    // 0x1407b896e: mov dword ptr [rdi + 0x1a0], eax
    *(uint8_t*)0x7fff001fefe3 = 0x15;
    *(uint8_t*)0x7fff001fefe2 = 0x45;
    *(uint8_t*)0x7fff001fefe1 = 0xbc;
    *(uint8_t*)0x7fff001fefe0 = 0xee;
    *(uint32_t*)0x7fff001fefe0 = 0x1545bcee;

    // 0x1407b8977: mov dword ptr [rdi + 0x1a4], esi
    *(uint8_t*)0x7fff001fefe7 = 0x40;
    *(uint8_t*)0x7fff001fefe6 = 0x3b;
    *(uint8_t*)0x7fff001fefe5 = 0x88;
    *(uint8_t*)0x7fff001fefe4 = 0x38;
    *(uint32_t*)0x7fff001fefe4 = 0x403b8838;

    // 0x1407b8981: mov dword ptr [rdi + 0x1a8], r12d
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint32_t*)0x7fff001fefe8 = 0x1;

    // 0x1403d40e2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x40;
    *(uint64_t*)0x7fff001feff8 = 0x1403d40e6;

    // 0x1403c73e0: call 0x14038d063
    *(uint64_t*)0x7fff001fee30 = 0x1403c73e5;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee47 = t836;
    *(uint8_t*)0x7fff001fee46 = t837;
    *(uint8_t*)0x7fff001fee45 = t838;
    *(uint8_t*)0x7fff001fee44 = t839;
    *(uint8_t*)0x7fff001fee43 = t840;
    *(uint8_t*)0x7fff001fee42 = t841;
    *(uint8_t*)0x7fff001fee41 = t842;
    *(uint64_t*)0x7fff001fee40 = v12095;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee48 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee6f = t843;
    *(uint8_t*)0x7fff001fee6e = t844;
    *(uint8_t*)0x7fff001fee6d = t845;
    *(uint8_t*)0x7fff001fee6c = t846;
    *(uint8_t*)0x7fff001fee6b = t847;
    *(uint8_t*)0x7fff001fee6a = t848;
    *(uint8_t*)0x7fff001fee69 = t849;
    *(uint64_t*)0x7fff001fee68 = v12101;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee80 = v12105;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee8f = t850;
    *(uint8_t*)0x7fff001fee8e = t851;
    *(uint8_t*)0x7fff001fee8d = t852;
    *(uint8_t*)0x7fff001fee8c = t853;
    *(uint8_t*)0x7fff001fee8b = t854;
    *(uint8_t*)0x7fff001fee8a = t855;
    *(uint8_t*)0x7fff001fee89 = t856;
    *(uint64_t*)0x7fff001fee88 = v12107;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feec7 = t857;
    *(uint8_t*)0x7fff001feec6 = t858;
    *(uint8_t*)0x7fff001feec5 = t859;
    *(uint8_t*)0x7fff001feec4 = t860;
    *(uint8_t*)0x7fff001feec3 = t861;
    *(uint8_t*)0x7fff001feec2 = t862;
    *(uint8_t*)0x7fff001feec1 = t863;
    *(uint64_t*)0x7fff001feec0 = v12115;

    // 0x14038d0a3: push rax
    *(uint8_t*)0x7fff001fee2f = t864;
    *(uint8_t*)0x7fff001fee2e = t865;
    *(uint8_t*)0x7fff001fee2d = t866;
    *(uint8_t*)0x7fff001fee2c = t867;
    *(uint8_t*)0x7fff001fee2b = t868;
    *(uint8_t*)0x7fff001fee2a = t869;
    *(uint8_t*)0x7fff001fee29 = t870;
    *(uint64_t*)0x7fff001fee28 = v12127;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feec8 = v12381;

    // 0x14038d0b8: push rax
    *(uint8_t*)0x7fff001fee2f = t871;
    *(uint8_t*)0x7fff001fee2e = t872;
    *(uint8_t*)0x7fff001fee2d = t873;
    *(uint8_t*)0x7fff001fee2c = t874;
    *(uint8_t*)0x7fff001fee2b = t875;
    *(uint8_t*)0x7fff001fee2a = t876;
    *(uint8_t*)0x7fff001fee29 = t877;
    *(uint64_t*)0x7fff001fee28 = v12395;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee0 = v12429;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x14038d0d2: call 0x14038d171
    *(uint64_t*)0x7fff001fee28 = 0x14038d0d7;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee27 = t878;
    *(uint8_t*)0x7fff001fee26 = t879;
    *(uint8_t*)0x7fff001fee25 = t880;
    *(uint8_t*)0x7fff001fee24 = t881;
    *(uint8_t*)0x7fff001fee23 = t882;
    *(uint8_t*)0x7fff001fee22 = t883;
    *(uint8_t*)0x7fff001fee21 = t884;
    *(uint64_t*)0x7fff001fee20 = v12442;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee1f = t885;
    *(uint8_t*)0x7fff001fee1e = t886;
    *(uint8_t*)0x7fff001fee1d = t887;
    *(uint8_t*)0x7fff001fee1c = t888;
    *(uint8_t*)0x7fff001fee1b = t889;
    *(uint8_t*)0x7fff001fee1a = t890;
    *(uint8_t*)0x7fff001fee19 = t891;
    *(uint64_t*)0x7fff001fee18 = v12145;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001feef8 = v12504;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef27 = t892;
    *(uint8_t*)0x7fff001fef26 = t893;
    *(uint8_t*)0x7fff001fef25 = t894;
    *(uint8_t*)0x7fff001fef24 = t895;
    *(uint8_t*)0x7fff001fef23 = t896;
    *(uint8_t*)0x7fff001fef22 = t897;
    *(uint8_t*)0x7fff001fef21 = t898;
    *(uint64_t*)0x7fff001fef20 = v12125;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef2f = t899;
    *(uint8_t*)0x7fff001fef2e = t900;
    *(uint8_t*)0x7fff001fef2d = t901;
    *(uint8_t*)0x7fff001fef2c = t902;
    *(uint8_t*)0x7fff001fef2b = t903;
    *(uint8_t*)0x7fff001fef2a = t904;
    *(uint8_t*)0x7fff001fef29 = t905;
    *(uint64_t*)0x7fff001fef28 = v12520;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef37 = t906;
    *(uint8_t*)0x7fff001fef36 = t907;
    *(uint8_t*)0x7fff001fef35 = t908;
    *(uint8_t*)0x7fff001fef34 = t909;
    *(uint8_t*)0x7fff001fef33 = t910;
    *(uint8_t*)0x7fff001fef32 = t911;
    *(uint8_t*)0x7fff001fef31 = t912;
    *(uint64_t*)0x7fff001fef30 = v12129;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint64_t*)0x7fff001fef38 = v12131;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef40 = v12133;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef48 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef5f = t913;
    *(uint8_t*)0x7fff001fef5e = t914;
    *(uint8_t*)0x7fff001fef5d = t915;
    *(uint8_t*)0x7fff001fef5c = t916;
    *(uint8_t*)0x7fff001fef5b = t917;
    *(uint8_t*)0x7fff001fef5a = t918;
    *(uint8_t*)0x7fff001fef59 = t919;
    *(uint64_t*)0x7fff001fef58 = v12137;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef60 = v12139;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef8f = t920;
    *(uint8_t*)0x7fff001fef8e = t921;
    *(uint8_t*)0x7fff001fef8d = t922;
    *(uint8_t*)0x7fff001fef8c = t923;
    *(uint8_t*)0x7fff001fef8b = t924;
    *(uint8_t*)0x7fff001fef8a = t925;
    *(uint8_t*)0x7fff001fef89 = t926;
    *(uint64_t*)0x7fff001fef88 = v12517;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef97 = t927;
    *(uint8_t*)0x7fff001fef96 = t928;
    *(uint8_t*)0x7fff001fef95 = t929;
    *(uint8_t*)0x7fff001fef94 = t930;
    *(uint8_t*)0x7fff001fef93 = t931;
    *(uint8_t*)0x7fff001fef92 = t932;
    *(uint8_t*)0x7fff001fef91 = t933;
    *(uint64_t*)0x7fff001fef90 = v12147;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fef98 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint64_t*)0x7fff001fefa8 = v12151;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1403c73ef: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee38 = v12791;

    // 0x1401b7ec5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee38 = v12824;

    // 0x1401b7edf: mov qword ptr [r12 + 0x199], rdx
    *(uint64_t*)0x7fff001fefd1 = v12849;

    // 0x14229635f: push rbp
    *(uint8_t*)0x7fff001fee27 = t913;
    *(uint8_t*)0x7fff001fee26 = t914;
    *(uint8_t*)0x7fff001fee25 = t915;
    *(uint8_t*)0x7fff001fee24 = t916;
    *(uint8_t*)0x7fff001fee23 = t917;
    *(uint8_t*)0x7fff001fee22 = t918;
    *(uint8_t*)0x7fff001fee21 = t919;
    *(uint64_t*)0x7fff001fee20 = v12137;

    // 0x142296372: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001feda0 = v12910;

    // 0x1422963a0: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x20;

    // 0x1422963ba: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422963df: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fede8 = v13056;

    // 0x1422963ef: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xd7c12d621c960eb2;

    // 0x1422963f5: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001fed90 = v13091;

    // 0x142296409: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xdcf4a636b3b7894c;

    // 0x14229641a: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xdcf4a636b3b7894b;

    // 0x142296433: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fedf0 = v13154;

    // 0x142296451: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fedf8 = v13180;

    // 0x14229645f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xa4838c1e2111cf53;

    // 0x142296475: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xa4838c1e2111cf54;

    // 0x14229647c: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed60 = v13230;

    // 0x1422964eb: cmp r8, rcx
    *(bytes<0>*)<sym> = t934;

    // 0x1422964f1: mov byte ptr [rbp - 0xa], bl
    *(uint8_t*)0x7fff001fee16 = t935;
    *(uint8_t*)0x7fff001fee16 = t935;

    // 0x1422964fe: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee0f = t936;
    *(uint8_t*)0x7fff001fee0e = t937;
    *(uint8_t*)0x7fff001fee0d = t938;
    *(uint8_t*)0x7fff001fee0c = t939;
    *(uint8_t*)0x7fff001fee0b = t940;
    *(uint8_t*)0x7fff001fee0a = t941;
    *(uint8_t*)0x7fff001fee09 = t942;
    *(uint64_t*)0x7fff001fee08 = v13245;

    // 0x142296527: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee07 = t943;
    *(uint8_t*)0x7fff001fee06 = t944;
    *(uint8_t*)0x7fff001fee05 = t945;
    *(uint8_t*)0x7fff001fee04 = t946;
    *(uint8_t*)0x7fff001fee03 = t947;
    *(uint8_t*)0x7fff001fee02 = t948;
    *(uint8_t*)0x7fff001fee01 = t949;
    *(uint64_t*)0x7fff001fee00 = v13343;

    // 0x142296538: cmp r11, rcx
    *(bytes<0>*)<sym> = t950;

    // 0x142296542: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed28 = v13467;

    // 0x142296575: mov ecx, ebx
    *(bytes<0>*)<sym> = t951;

    // 0x14229657a: mov byte ptr [rbp - 4], cl
    *(uint8_t*)0x7fff001fee1c = t952;
    *(uint8_t*)0x7fff001fee1c = t952;

    // 0x14229658d: cmp r11, r8
    *(bytes<0>*)<sym> = t953;

    // 0x14229659f: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee10 = t954;

    // 0x1422965aa: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed30 = v13597;

    // 0x14229666c: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001fed98 = v13649;

    // 0x142296673: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedc7 = t955;
    *(uint8_t*)0x7fff001fedc6 = t956;
    *(uint8_t*)0x7fff001fedc5 = t957;
    *(uint8_t*)0x7fff001fedc4 = t958;
    *(uint8_t*)0x7fff001fedc3 = t959;
    *(uint8_t*)0x7fff001fedc2 = t960;
    *(uint8_t*)0x7fff001fedc1 = t961;
    *(uint64_t*)0x7fff001fedc0 = v13806;

    // 0x14229667a: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedb0 = v13832;

    // 0x14229669a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8fd480f7cc8728dc;

    // 0x1422966a1: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed78 = v13884;

    // 0x1422966e1: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xfb1e868e12085064;

    // 0x142296728: cmp r14, rax
    *(bytes<0>*)<sym> = 0xde86a605918826e;

    // 0x1422967a5: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed70 = v13573;

    // 0x1422967ae: mov dword ptr [rbp - 0x40], r13d
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1422967b5: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001feda8 = v14211;

    // 0x1422967ca: cmp r14, rcx
    *(bytes<0>*)<sym> = t962;

    // 0x1422967d1: mov byte ptr [rbp - 3], r10b
    *(uint8_t*)0x7fff001fee1d = t963;
    *(uint8_t*)0x7fff001fee1d = t963;

    // 0x14229680e: cmp r15, rcx
    *(bytes<0>*)<sym> = t964;

    // 0x142296814: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee1e = t965;
    *(uint8_t*)0x7fff001fee1e = t965;

    // 0x142296850: cmp r15, rcx
    *(bytes<0>*)<sym> = t966;

    // 0x142296857: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fee1f = t967;
    *(uint8_t*)0x7fff001fee1f = t967;

    // 0x142296887: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001feddf = t968;
    *(uint8_t*)0x7fff001fedde = t969;
    *(uint8_t*)0x7fff001feddd = t970;
    *(uint8_t*)0x7fff001feddc = t971;
    *(uint8_t*)0x7fff001feddb = t972;
    *(uint8_t*)0x7fff001fedda = t973;
    *(uint8_t*)0x7fff001fedd9 = t974;
    *(uint64_t*)0x7fff001fedd8 = v14453;

    // 0x1422968a7: movzx eax, dl
    *(bytes<0>*)<sym> = t975;
    *(bytes<0>*)<sym> = t976;

    // 0x1422968b0: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fedd0 = v14517;

    // 0x14229692e: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed38 = v14672;

    // 0x142296946: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa8010934a36739d;

    // 0x142296989: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6588fe2a4725e528;

    // 0x14229699d: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed80 = v13651;

    // 0x1422969cd: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed58 = v14835;

    // 0x1422969db: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed47 = t977;
    *(uint8_t*)0x7fff001fed46 = t978;
    *(uint8_t*)0x7fff001fed45 = t979;
    *(uint8_t*)0x7fff001fed44 = t980;
    *(uint8_t*)0x7fff001fed43 = t981;
    *(uint8_t*)0x7fff001fed42 = t982;
    *(uint8_t*)0x7fff001fed41 = t983;
    *(uint64_t*)0x7fff001fed40 = v14848;

    // 0x1422969e9: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed88 = v14861;

    // 0x1422969f8: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v14874;

    // 0x142296a0b: mov qword ptr [r10 + rcx], r12
    *(uint64_t*)0x7fff001fed20 = v14891;

    // 0x142296a35: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7d6b3f18bbdb65ed;

    // 0x142296a78: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fedf0 = v15027;

    // 0x142296aca: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee00 = v15134;

    // 0x142296ae9: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fedff = t984;
    *(uint8_t*)0x7fff001fedfe = t985;
    *(uint8_t*)0x7fff001fedfd = t986;
    *(uint8_t*)0x7fff001fedfc = t987;
    *(uint8_t*)0x7fff001fedfb = t988;
    *(uint8_t*)0x7fff001fedfa = t989;
    *(uint8_t*)0x7fff001fedf9 = t990;
    *(uint64_t*)0x7fff001fedf8 = v15176;

    // 0x142296b21: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed50 = v15242;

    // 0x142296b5f: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fede8 = v15319;

    // 0x142296b6a: mov qword ptr [r8], rax
    *(uint64_t*)0x7fff001fee38 = v15319;

    // 0x142296b71: mov qword ptr [r8 + 8], rax
    *(uint8_t*)0x7fff001fee47 = t991;
    *(uint8_t*)0x7fff001fee46 = t992;
    *(uint8_t*)0x7fff001fee45 = t993;
    *(uint8_t*)0x7fff001fee44 = t994;
    *(uint8_t*)0x7fff001fee43 = t995;
    *(uint8_t*)0x7fff001fee42 = t996;
    *(uint8_t*)0x7fff001fee41 = t997;
    *(uint64_t*)0x7fff001fee40 = v15351;

    // 0x142296bac: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee08 = v15396;

    // 0x142296bec: mov dword ptr [rbp - 0x60], r11d
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x142296c20: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fede0 = v15575;

    // 0x142296c3f: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed48 = v15624;

    // 0x142296c5e: mov esi, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t954;

    // 0x142296c64: mov dword ptr [rbp - 0x10], esi
    *(uint32_t*)0x7fff001fee10 = t998;

    // 0x142296cdf: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed78 = v15846;

    // 0x142296cf9: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedc8 = v15886;

    // 0x142296cfd: mov byte ptr [rbp - 5], r10b
    *(uint8_t*)0x7fff001fee1b = t999;
    *(uint8_t*)0x7fff001fee1b = t999;

    // 0x142296d13: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedb8 = v15930;

    // 0x142296d98: mov qword ptr [r8 + 0xa8], rax
    *(uint64_t*)0x7fff001feee0 = v16075;

    // 0x142296e3c: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed88 = v16204;

    // 0x142296e67: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fedd3 = 0xff;
    *(uint8_t*)0x7fff001fedd2 = 0xff;
    *(uint8_t*)0x7fff001fedd1 = 0xff;
    *(uint64_t*)0x7fff001fedd0 = v16245;

    // 0x142296e7a: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v16280;

    // 0x142296e8c: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001feda0 = v16297;

    // 0x142296ed9: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001feda8 = v16366;

    // 0x142296f0f: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef2f = t1000;
    *(uint8_t*)0x7fff001fef2e = t1001;
    *(uint8_t*)0x7fff001fef2d = t1002;
    *(uint8_t*)0x7fff001fef2c = t1003;
    *(uint8_t*)0x7fff001fef2b = t1004;
    *(uint8_t*)0x7fff001fef2a = t1005;
    *(uint8_t*)0x7fff001fef29 = t1006;
    *(uint64_t*)0x7fff001fef28 = v16439;

    // 0x142296f5c: mov qword ptr [r13 + 0x128], rcx
    *(uint64_t*)0x7fff001fef60 = v16553;

    // 0x142296fa9: mov qword ptr [r13 + 0x170], rcx
    *(uint64_t*)0x7fff001fefa8 = v16646;

    // 0x14229700f: mov edx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t998;

    // 0x142297053: mov byte ptr [r13 + 0x198], cl
    *(uint8_t*)0x7fff001fefd0 = 0xd8;

    // 0x142297061: mov byte ptr [r13 + 0x19f], al
    *(uint8_t*)0x7fff001fefd7 = 0xff;

    // 0x142297068: mov dword ptr [r13 + 0x199], edx
    *(uint8_t*)0x7fff001fefd4 = 0xff;
    *(uint8_t*)0x7fff001fefd3 = 0xff;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint32_t*)0x7fff001fefd1 = 0xffffffff;

    // 0x142297073: mov word ptr [r13 + 0x19d], dx
    *(uint8_t*)0x7fff001fefd6 = 0xff;
    *(uint8_t*)0x7fff001fefd5 = 0xff;
    *(uint16_t*)0x7fff001fefd5 = 0xffff;

    // 0x1422970f6: mov byte ptr [r13 + 0x1a7], al
    *(uint8_t*)0x7fff001fefdf = 0x0;

    // 0x1422970fd: mov dword ptr [r13 + 0x1a1], ecx
    *(uint8_t*)0x7fff001fefdc = 0x1;
    *(uint8_t*)0x7fff001fefdb = 0x40;
    *(uint8_t*)0x7fff001fefda = 0x3d;
    *(uint8_t*)0x7fff001fefd9 = 0xdd;
    *(uint32_t*)0x7fff001fefd9 = 0x1403ddd;

    // 0x142297108: mov word ptr [r13 + 0x1a5], cx
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint16_t*)0x7fff001fefdd = 0x0;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v17284;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1007;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v15354;
    *(uint8_t*)0x7fff001fee1e = v15355;
    *(uint8_t*)0x7fff001fee1d = v15356;
    *(uint8_t*)0x7fff001fee1c = v15357;
    *(uint8_t*)0x7fff001fee1b = v15358;
    *(uint8_t*)0x7fff001fee1a = v15359;
    *(uint8_t*)0x7fff001fee19 = v15360;
    *(uint8_t*)0x7fff001fee17 = v15341;
    *(uint8_t*)0x7fff001fee16 = v15342;
    *(uint8_t*)0x7fff001fee15 = v15343;
    *(uint8_t*)0x7fff001fee14 = v15344;
    *(uint8_t*)0x7fff001fee13 = v15345;
    *(uint8_t*)0x7fff001fee12 = v15346;
    *(uint8_t*)0x7fff001fee11 = v15347;
    *(uint128_t*)0x7fff001fee10 = v17317;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe70;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1008;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = v12257;
    *(uint8_t*)0x7fff001fee4e = v12258;
    *(uint8_t*)0x7fff001fee4d = v12259;
    *(uint8_t*)0x7fff001fee4c = v12260;
    *(uint8_t*)0x7fff001fee4b = v12261;
    *(uint8_t*)0x7fff001fee4a = v12262;
    *(uint8_t*)0x7fff001fee49 = v12263;
    *(uint8_t*)0x7fff001fee47 = v12238;
    *(uint8_t*)0x7fff001fee46 = v12239;
    *(uint8_t*)0x7fff001fee45 = v12240;
    *(uint8_t*)0x7fff001fee44 = v12241;
    *(uint8_t*)0x7fff001fee43 = v12242;
    *(uint8_t*)0x7fff001fee42 = v12243;
    *(uint8_t*)0x7fff001fee41 = v12244;
    *(uint128_t*)0x7fff001fee40 = v17432;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x60;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x4;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x6000000004000000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1009;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = v12298;
    *(uint8_t*)0x7fff001fee6e = v12299;
    *(uint8_t*)0x7fff001fee6d = v12300;
    *(uint8_t*)0x7fff001fee6c = v12301;
    *(uint8_t*)0x7fff001fee6b = v12302;
    *(uint8_t*)0x7fff001fee6a = v12303;
    *(uint8_t*)0x7fff001fee69 = v12304;
    *(uint8_t*)0x7fff001fee67 = v12279;
    *(uint8_t*)0x7fff001fee66 = v12280;
    *(uint8_t*)0x7fff001fee65 = v12281;
    *(uint8_t*)0x7fff001fee64 = v12282;
    *(uint8_t*)0x7fff001fee63 = v12283;
    *(uint8_t*)0x7fff001fee62 = v12284;
    *(uint8_t*)0x7fff001fee61 = v12285;
    *(uint128_t*)0x7fff001fee60 = v17509;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1010;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = v12347;
    *(uint8_t*)0x7fff001fee9e = v12348;
    *(uint8_t*)0x7fff001fee9d = v12349;
    *(uint8_t*)0x7fff001fee9c = v12350;
    *(uint8_t*)0x7fff001fee9b = v12351;
    *(uint8_t*)0x7fff001fee9a = v12352;
    *(uint8_t*)0x7fff001fee99 = v12353;
    *(uint8_t*)0x7fff001fee97 = v12328;
    *(uint8_t*)0x7fff001fee96 = v12329;
    *(uint8_t*)0x7fff001fee95 = v12330;
    *(uint8_t*)0x7fff001fee94 = v12331;
    *(uint8_t*)0x7fff001fee93 = v12332;
    *(uint8_t*)0x7fff001fee92 = v12333;
    *(uint8_t*)0x7fff001fee91 = v12334;
    *(uint128_t*)0x7fff001fee90 = v17624;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x6;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x7f;
    *(uint8_t*)0x7fff001feebc = 0xff;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x1f;
    *(uint8_t*)0x7fff001feeb9 = 0xef;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x7fff001feff80000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x1;
    *(uint8_t*)0x7fff001feed3 = 0x40;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x3d;
    *(uint128_t*)0x7fff001feed0 = 0x140003dc3;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1011;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeff = v12564;
    *(uint8_t*)0x7fff001feefe = v12565;
    *(uint8_t*)0x7fff001feefd = v12566;
    *(uint8_t*)0x7fff001feefc = v12567;
    *(uint8_t*)0x7fff001feefb = v12568;
    *(uint8_t*)0x7fff001feefa = v12569;
    *(uint8_t*)0x7fff001feef9 = v12570;
    *(uint8_t*)0x7fff001feef7 = v12545;
    *(uint8_t*)0x7fff001feef6 = v12546;
    *(uint8_t*)0x7fff001feef5 = v12547;
    *(uint8_t*)0x7fff001feef4 = v12548;
    *(uint8_t*)0x7fff001feef3 = v12549;
    *(uint8_t*)0x7fff001feef2 = v12550;
    *(uint8_t*)0x7fff001feef1 = v12551;
    *(uint128_t*)0x7fff001feef0 = v17853;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1012;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef0f = v12586;
    *(uint8_t*)0x7fff001fef0e = v12587;
    *(uint8_t*)0x7fff001fef0d = v12588;
    *(uint8_t*)0x7fff001fef0c = v12589;
    *(uint8_t*)0x7fff001fef0b = v12590;
    *(uint8_t*)0x7fff001fef0a = v12591;
    *(uint8_t*)0x7fff001fef09 = v12592;
    *(uint8_t*)0x7fff001fef07 = v16450;
    *(uint8_t*)0x7fff001fef06 = v16451;
    *(uint8_t*)0x7fff001fef05 = v16452;
    *(uint8_t*)0x7fff001fef04 = v16453;
    *(uint8_t*)0x7fff001fef03 = v16454;
    *(uint8_t*)0x7fff001fef02 = v16455;
    *(uint8_t*)0x7fff001fef01 = v16456;
    *(uint128_t*)0x7fff001fef00 = v17892;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1013;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef3f = v16562;
    *(uint8_t*)0x7fff001fef3e = v16563;
    *(uint8_t*)0x7fff001fef3d = v16564;
    *(uint8_t*)0x7fff001fef3c = v16565;
    *(uint8_t*)0x7fff001fef3b = v16566;
    *(uint8_t*)0x7fff001fef3a = v16567;
    *(uint8_t*)0x7fff001fef39 = v16568;
    *(uint8_t*)0x7fff001fef37 = v12638;
    *(uint8_t*)0x7fff001fef36 = v12639;
    *(uint8_t*)0x7fff001fef35 = v12640;
    *(uint8_t*)0x7fff001fef34 = v12641;
    *(uint8_t*)0x7fff001fef33 = v12642;
    *(uint8_t*)0x7fff001fef32 = v12643;
    *(uint8_t*)0x7fff001fef31 = v12644;
    *(uint128_t*)0x7fff001fef30 = v18007;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1014;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef6f = v12709;
    *(uint8_t*)0x7fff001fef6e = v12710;
    *(uint8_t*)0x7fff001fef6d = v12711;
    *(uint8_t*)0x7fff001fef6c = v12712;
    *(uint8_t*)0x7fff001fef6b = v12713;
    *(uint8_t*)0x7fff001fef6a = v12714;
    *(uint8_t*)0x7fff001fef69 = v12715;
    *(uint8_t*)0x7fff001fef67 = v12698;
    *(uint8_t*)0x7fff001fef66 = v12699;
    *(uint8_t*)0x7fff001fef65 = v12700;
    *(uint8_t*)0x7fff001fef64 = v12701;
    *(uint8_t*)0x7fff001fef63 = v12702;
    *(uint8_t*)0x7fff001fef62 = v12703;
    *(uint8_t*)0x7fff001fef61 = v12704;
    *(uint128_t*)0x7fff001fef60 = v18122;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0xffffffffffffffd80000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f48d3d: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee17 = 0xbf;
    *(uint8_t*)0x7fff001fee16 = 0xa0;
    *(uint8_t*)0x7fff001fee15 = 0xdc;
    *(uint8_t*)0x7fff001fee14 = 0x80;
    *(uint8_t*)0x7fff001fee13 = 0xa;
    *(uint8_t*)0x7fff001fee12 = 0xf3;
    *(uint8_t*)0x7fff001fee11 = 0xe6;
    *(uint64_t*)0x7fff001fee10 = v18336;

    // 0x140f48d4e: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefaf = 0x19;
    *(uint8_t*)0x7fff001fefae = 0x6c;
    *(uint8_t*)0x7fff001fefad = 0xeb;
    *(uint8_t*)0x7fff001fefac = 0x57;
    *(uint8_t*)0x7fff001fefab = 0x1b;
    *(uint8_t*)0x7fff001fefaa = 0x56;
    *(uint8_t*)0x7fff001fefa9 = 0x3b;
    *(uint64_t*)0x7fff001fefa8 = v18357;

    // 0x1410a6414: push rbp
    *(uint8_t*)0x7fff001fee07 = t1015;
    *(uint8_t*)0x7fff001fee06 = t1016;
    *(uint8_t*)0x7fff001fee05 = t1017;
    *(uint8_t*)0x7fff001fee04 = t1018;
    *(uint8_t*)0x7fff001fee03 = t1019;
    *(uint8_t*)0x7fff001fee02 = t1020;
    *(uint8_t*)0x7fff001fee01 = t1021;
    *(uint64_t*)0x7fff001fee00 = v17280;

    // 0x1410a6423: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fed7f = 0xbf;
    *(uint8_t*)0x7fff001fed7e = 0xa0;
    *(uint8_t*)0x7fff001fed7d = 0xdc;
    *(uint8_t*)0x7fff001fed7c = 0x80;
    *(uint8_t*)0x7fff001fed7b = 0xa;
    *(uint8_t*)0x7fff001fed7a = 0xf3;
    *(uint8_t*)0x7fff001fed79 = 0xe6;
    *(uint64_t*)0x7fff001fed78 = v18418;

    // 0x1410a642f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fed9f = t1022;
    *(uint8_t*)0x7fff001fed9e = t1023;
    *(uint8_t*)0x7fff001fed9d = t1024;
    *(uint8_t*)0x7fff001fed9c = t1025;
    *(uint8_t*)0x7fff001fed9b = t1026;
    *(uint8_t*)0x7fff001fed9a = t1027;
    *(uint8_t*)0x7fff001fed99 = t1028;
    *(uint64_t*)0x7fff001fed98 = v18431;

    // 0x1410a6438: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed37 = t1029;
    *(uint8_t*)0x7fff001fed36 = t1030;
    *(uint8_t*)0x7fff001fed35 = t1031;
    *(uint8_t*)0x7fff001fed34 = t1032;
    *(uint8_t*)0x7fff001fed33 = t1033;
    *(uint8_t*)0x7fff001fed32 = t1034;
    *(uint8_t*)0x7fff001fed31 = t1035;
    *(uint64_t*)0x7fff001fed30 = v18444;

    // 0x1410a645e: cmp r14, rax
    *(bytes<0>*)<sym> = 0xeca984eaab808c39;

    // 0x1410a6471: cmp r14, rax
    *(bytes<0>*)<sym> = 0xeca984eaab808c3a;

    // 0x1410a647a: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v18499;

    // 0x1410a6486: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xef;
    *(uint64_t*)0x7fff001fed58 = v18514;

    // 0x1410a64e8: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed3f = t1036;
    *(uint8_t*)0x7fff001fed3e = t1037;
    *(uint8_t*)0x7fff001fed3d = t1038;
    *(uint8_t*)0x7fff001fed3c = t1039;
    *(uint8_t*)0x7fff001fed3b = t1040;
    *(uint8_t*)0x7fff001fed3a = t1041;
    *(uint8_t*)0x7fff001fed39 = t1042;
    *(uint64_t*)0x7fff001fed38 = v18600;

    // 0x1410a64f7: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed4f = t1043;
    *(uint8_t*)0x7fff001fed4e = t1044;
    *(uint8_t*)0x7fff001fed4d = t1045;
    *(uint8_t*)0x7fff001fed4c = t1046;
    *(uint8_t*)0x7fff001fed4b = t1047;
    *(uint8_t*)0x7fff001fed4a = t1048;
    *(uint8_t*)0x7fff001fed49 = t1049;
    *(uint64_t*)0x7fff001fed48 = v18613;

    // 0x1410a6506: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v18626;

    // 0x1410a6515: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v18639;

    // 0x1410a651c: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0xe;
    *(uint8_t*)0x7fff001feff2 = 0xac;
    *(uint8_t*)0x7fff001feff1 = 0x4a;
    *(uint64_t*)0x7fff001feff0 = v18586;

    // 0x1410a6533: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fede8 = v18672;

    // 0x1410a655b: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v18567;

    // 0x1410a660f: mov qword ptr [rbp - 0x138], r13
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x40;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x3d;
    *(uint64_t*)0x7fff001fecc8 = v18594;

    // 0x1410a6636: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v18956;

    // 0x1410a6641: mov byte ptr [rbp - 4], dil
    *(uint8_t*)0x7fff001fedfc = 0x1;

    // 0x1410a6655: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fedf0 = v18856;

    // 0x1410a667b: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fedd8 = v18952;

    // 0x1410a668e: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v19071;

    // 0x1410a669b: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v19089;

    // 0x1410a66e6: mov qword ptr [rbp - 0x200], r8
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v19180;

    // 0x1410a66f0: mov dword ptr [rbp - 0xc0], edx
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x1;

    // 0x1410a66f9: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x1;

    // 0x1410a670b: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001feda0 = v19218;

    // 0x1410a6744: cmp rdx, r14
    *(bytes<0>*)<sym> = 0xbc54db94a9a9dd08;

    // 0x1410a674b: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fede0 = v19302;

    // 0x1410a67a6: mov qword ptr [rbp - 0x220], r12
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x7f;
    *(uint8_t*)0x7fff001febe4 = 0xff;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x1f;
    *(uint8_t*)0x7fff001febe1 = 0xee;
    *(uint64_t*)0x7fff001febe0 = v18313;

    // 0x1410a67e0: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001fedaf = 0x19;
    *(uint8_t*)0x7fff001fedae = 0x6c;
    *(uint8_t*)0x7fff001fedad = 0xeb;
    *(uint8_t*)0x7fff001fedac = 0x57;
    *(uint8_t*)0x7fff001fedab = 0x1b;
    *(uint8_t*)0x7fff001fedaa = 0x56;
    *(uint8_t*)0x7fff001feda9 = 0x3b;
    *(uint64_t*)0x7fff001feda8 = v19246;

    // 0x1410a6801: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x956ea8b439a5a8d1;

    // 0x1410a6808: mov byte ptr [rbp - 3], sil
    *(uint8_t*)0x7fff001fedfd = 0x0;

    // 0x1410a6847: cmp r12, rax
    *(bytes<0>*)<sym> = 0x75a04ac4fd9680e1;

    // 0x1410a6850: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v19620;

    // 0x1410a6895: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xeef77b7c189c39d8;

    // 0x1410a68a0: mov dword ptr [rbp - 8], ecx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1410a68a6: mov dword ptr [rbp - 0x11c], eax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint32_t*)0x7fff001fece4 = 0x0;

    // 0x1410a68ae: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v19732;

    // 0x1410a694a: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec2f = 0x50;
    *(uint8_t*)0x7fff001fec2e = 0x78;
    *(uint8_t*)0x7fff001fec2d = 0x1c;
    *(uint8_t*)0x7fff001fec2c = 0x95;
    *(uint8_t*)0x7fff001fec2b = 0xdd;
    *(uint8_t*)0x7fff001fec2a = 0x4e;
    *(uint8_t*)0x7fff001fec29 = 0xe5;
    *(uint64_t*)0x7fff001fec28 = v19912;

    // 0x1410a6957: mov dword ptr [rbp - 0x128], ecx
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x1410a699b: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec37 = 0xfb;
    *(uint8_t*)0x7fff001fec36 = 0xe6;
    *(uint8_t*)0x7fff001fec35 = 0xc5;
    *(uint8_t*)0x7fff001fec34 = 0x2e;
    *(uint8_t*)0x7fff001fec33 = 0xa4;
    *(uint8_t*)0x7fff001fec32 = 0xc;
    *(uint8_t*)0x7fff001fec31 = 0xa6;
    *(uint64_t*)0x7fff001fec30 = v20008;

    // 0x1410a69a6: mov qword ptr [rbp - 0x210], rsi
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v20026;

    // 0x1410a69ee: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec3f = 0xb2;
    *(uint8_t*)0x7fff001fec3e = 0x4f;
    *(uint8_t*)0x7fff001fec3d = 0x6e;
    *(uint8_t*)0x7fff001fec3c = 0xf8;
    *(uint8_t*)0x7fff001fec3b = 0x92;
    *(uint8_t*)0x7fff001fec3a = 0x6a;
    *(uint8_t*)0x7fff001fec39 = 0x2b;
    *(uint64_t*)0x7fff001fec38 = v20108;

    // 0x1410a69fd: mov dword ptr [rbp - 0x94], ecx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x1410a6a06: mov dword ptr [rbp - 0x34], eax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x1410a6a58: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v19794;

    // 0x1410a6a7c: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedc0 = v20298;

    // 0x1410a6ab9: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec47 = 0xa9;
    *(uint8_t*)0x7fff001fec46 = 0x25;
    *(uint8_t*)0x7fff001fec45 = 0x5e;
    *(uint8_t*)0x7fff001fec44 = 0x3e;
    *(uint8_t*)0x7fff001fec43 = 0x3;
    *(uint8_t*)0x7fff001fec42 = 0x4e;
    *(uint8_t*)0x7fff001fec41 = 0xca;
    *(uint64_t*)0x7fff001fec40 = v20370;

    // 0x1410a6b15: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec4f = t1050;
    *(uint8_t*)0x7fff001fec4e = t1051;
    *(uint8_t*)0x7fff001fec4d = t1052;
    *(uint8_t*)0x7fff001fec4c = t1053;
    *(uint8_t*)0x7fff001fec4b = t1054;
    *(uint8_t*)0x7fff001fec4a = t1055;
    *(uint8_t*)0x7fff001fec49 = t1056;
    *(uint64_t*)0x7fff001fec48 = v20475;

    // 0x1410a6b20: mov byte ptr [rbp - 2], r8b
    *(uint8_t*)0x7fff001fedfe = t1057;
    *(uint8_t*)0x7fff001fedfe = t1057;

    // 0x1410a6b65: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec57 = t1058;
    *(uint8_t*)0x7fff001fec56 = t1059;
    *(uint8_t*)0x7fff001fec55 = t1060;
    *(uint8_t*)0x7fff001fec54 = t1061;
    *(uint8_t*)0x7fff001fec53 = t1062;
    *(uint8_t*)0x7fff001fec52 = t1063;
    *(uint8_t*)0x7fff001fec51 = t1064;
    *(uint64_t*)0x7fff001fec50 = v20568;

    // 0x1410a6b6f: mov r14d, ecx
    *(bytes<0>*)<sym> = t1065;

    // 0x1410a6b72: mov dword ptr [rbp - 0x124], ecx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = t1066;
    *(uint32_t*)0x7fff001fecdc = t1065;

    // 0x1410a6bba: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec5f = t1067;
    *(uint8_t*)0x7fff001fec5e = t1068;
    *(uint8_t*)0x7fff001fec5d = t1069;
    *(uint8_t*)0x7fff001fec5c = t1070;
    *(uint8_t*)0x7fff001fec5b = t1071;
    *(uint8_t*)0x7fff001fec5a = t1072;
    *(uint8_t*)0x7fff001fec59 = t1073;
    *(uint64_t*)0x7fff001fec58 = v20667;

    // 0x1410a6bc9: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = t1074;

    // 0x1410a6bcf: movzx eax, al
    *(bytes<0>*)<sym> = t1075;
    *(bytes<0>*)<sym> = t1076;

    // 0x1410a6bd2: mov dword ptr [rbp - 0x118], eax
    *(uint8_t*)0x7fff001feceb = t1077;
    *(uint8_t*)0x7fff001fecea = t1078;
    *(uint8_t*)0x7fff001fece9 = t1079;
    *(uint32_t*)0x7fff001fece8 = v20697;

    // 0x1410a6bd8: and eax, ecx
    *(bytes<0>*)<sym> = t1080;

    // 0x1410a6bda: or eax, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t1081;

    // 0x1410a6be0: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fedef = t1082;
    *(uint8_t*)0x7fff001fedee = t1083;
    *(uint8_t*)0x7fff001feded = t1084;
    *(uint8_t*)0x7fff001fedec = t1085;
    *(uint8_t*)0x7fff001fedeb = t1086;
    *(uint8_t*)0x7fff001fedea = t1087;
    *(uint8_t*)0x7fff001fede9 = t1088;
    *(uint64_t*)0x7fff001fede8 = v20716;

    // 0x1410a6c15: mov qword ptr [rbp - 0x1f0], r8
    *(uint8_t*)0x7fff001fec17 = 0x1a;
    *(uint8_t*)0x7fff001fec16 = 0x13;
    *(uint8_t*)0x7fff001fec15 = 0xaf;
    *(uint8_t*)0x7fff001fec14 = 0x1a;
    *(uint8_t*)0x7fff001fec13 = 0xaf;
    *(uint8_t*)0x7fff001fec12 = 0x74;
    *(uint8_t*)0x7fff001fec11 = 0xe0;
    *(uint64_t*)0x7fff001fec10 = v20787;

    // 0x1410a6cb1: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v20964;

    // 0x1410a6ccb: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec6f = 0x27;
    *(uint8_t*)0x7fff001fec6e = 0x89;
    *(uint8_t*)0x7fff001fec6d = 0xd3;
    *(uint8_t*)0x7fff001fec6c = 0x1f;
    *(uint8_t*)0x7fff001fec6b = 0x37;
    *(uint8_t*)0x7fff001fec6a = 0x4e;
    *(uint8_t*)0x7fff001fec69 = 0xc2;
    *(uint64_t*)0x7fff001fec68 = v20997;

    // 0x1410a6cd8: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v21015;

    // 0x1410a6d20: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001fec77 = 0x28;
    *(uint8_t*)0x7fff001fec76 = 0x9d;
    *(uint8_t*)0x7fff001fec75 = 0x2b;
    *(uint8_t*)0x7fff001fec74 = 0x20;
    *(uint8_t*)0x7fff001fec73 = 0x7;
    *(uint8_t*)0x7fff001fec72 = 0xbd;
    *(uint8_t*)0x7fff001fec71 = 0x2e;
    *(uint64_t*)0x7fff001fec70 = v21099;

    // 0x1410a6d2c: mov dword ptr [rbp - 0x120], ecx
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x1410a6d7b: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fec7f = 0x47;
    *(uint8_t*)0x7fff001fec7e = 0xba;
    *(uint8_t*)0x7fff001fec7d = 0xdd;
    *(uint8_t*)0x7fff001fec7c = 0x71;
    *(uint8_t*)0x7fff001fec7b = 0xbf;
    *(uint8_t*)0x7fff001fec7a = 0x24;
    *(uint8_t*)0x7fff001fec79 = 0xe6;
    *(uint64_t*)0x7fff001fec78 = v21213;

    // 0x1410a6d87: mov dword ptr [rbp - 0x8c], ecx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x1410a6dbc: mov qword ptr [rbp - 0x1e8], r10
    *(uint8_t*)0x7fff001fec1f = 0x29;
    *(uint8_t*)0x7fff001fec1e = 0x36;
    *(uint8_t*)0x7fff001fec1d = 0xca;
    *(uint8_t*)0x7fff001fec1c = 0xe0;
    *(uint8_t*)0x7fff001fec1b = 0x73;
    *(uint8_t*)0x7fff001fec1a = 0xc6;
    *(uint8_t*)0x7fff001fec19 = 0xe8;
    *(uint64_t*)0x7fff001fec18 = v21293;

    // 0x1410a6e08: mov qword ptr [rbp - 0x1e0], r10
    *(uint8_t*)0x7fff001fec27 = 0xe6;
    *(uint8_t*)0x7fff001fec26 = 0x1c;
    *(uint8_t*)0x7fff001fec25 = 0xbe;
    *(uint8_t*)0x7fff001fec24 = 0x26;
    *(uint8_t*)0x7fff001fec23 = 0xf1;
    *(uint8_t*)0x7fff001fec22 = 0x4;
    *(uint8_t*)0x7fff001fec21 = 0xf2;
    *(uint64_t*)0x7fff001fec20 = v21390;

    // 0x1410a6e12: mov dword ptr [rbp - 0x114], eax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint32_t*)0x7fff001fecec = 0x0;

    // 0x1410a6e1a: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v21417;

    // 0x1410a6e41: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v21475;

    // 0x1410a6f1e: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v21719;

    // 0x1410a6f68: cmp r15, rcx
    *(bytes<0>*)<sym> = t1089;

    // 0x1410a6fdd: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v21833;

    // 0x1410a701d: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fecd7 = t1090;
    *(uint8_t*)0x7fff001fecd6 = t1091;
    *(uint8_t*)0x7fff001fecd5 = t1092;
    *(uint8_t*)0x7fff001fecd4 = t1093;
    *(uint8_t*)0x7fff001fecd3 = t1094;
    *(uint8_t*)0x7fff001fecd2 = t1095;
    *(uint8_t*)0x7fff001fecd1 = t1096;
    *(uint64_t*)0x7fff001fecd0 = v22042;

    // 0x1410a705a: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed1f = 0x56;
    *(uint8_t*)0x7fff001fed1e = 0xc1;
    *(uint8_t*)0x7fff001fed1d = 0xc9;
    *(uint8_t*)0x7fff001fed1c = 0xa3;
    *(uint8_t*)0x7fff001fed1b = 0x6b;
    *(uint8_t*)0x7fff001fed1a = 0x56;
    *(uint8_t*)0x7fff001fed19 = 0x93;
    *(uint64_t*)0x7fff001fed18 = v22123;

    // 0x1410a70b6: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fede7 = t1097;
    *(uint8_t*)0x7fff001fede6 = t1098;
    *(uint8_t*)0x7fff001fede5 = t1099;
    *(uint8_t*)0x7fff001fede4 = t1100;
    *(uint8_t*)0x7fff001fede3 = t1101;
    *(uint8_t*)0x7fff001fede2 = t1102;
    *(uint8_t*)0x7fff001fede1 = t1103;
    *(uint64_t*)0x7fff001fede0 = v22201;

    // 0x1410a70ef: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v22268;

    // 0x1410a7125: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v22347;

    // 0x1410a712c: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec67 = t1104;
    *(uint8_t*)0x7fff001fec66 = t1105;
    *(uint8_t*)0x7fff001fec65 = t1106;
    *(uint8_t*)0x7fff001fec64 = t1107;
    *(uint8_t*)0x7fff001fec63 = t1108;
    *(uint8_t*)0x7fff001fec62 = t1109;
    *(uint8_t*)0x7fff001fec61 = t1110;
    *(uint64_t*)0x7fff001fec60 = v22371;

    // 0x1410a713b: mov dword ptr [rbp - 0x10c], ecx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint32_t*)0x7fff001fecf4 = 0x0;

    // 0x1410a7198: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410a719b: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v22489;

    // 0x1410a71a6: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v22559;

    // 0x1410a71c8: mov dword ptr [rbp - 0x110], ebx
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x1410a71d5: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410a71e0: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410a71e4: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v22660;

    // 0x1410a7231: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed37 = t1111;
    *(uint8_t*)0x7fff001fed36 = t1112;
    *(uint8_t*)0x7fff001fed35 = t1113;
    *(uint8_t*)0x7fff001fed34 = t1114;
    *(uint8_t*)0x7fff001fed33 = t1115;
    *(uint8_t*)0x7fff001fed32 = t1116;
    *(uint8_t*)0x7fff001fed31 = t1117;
    *(uint64_t*)0x7fff001fed30 = v22779;

    // 0x1410a72ca: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed2f = 0x6d;
    *(uint8_t*)0x7fff001fed2e = 0xe;
    *(uint8_t*)0x7fff001fed2d = 0x89;
    *(uint8_t*)0x7fff001fed2c = 0xaa;
    *(uint8_t*)0x7fff001fed2b = 0x79;
    *(uint8_t*)0x7fff001fed2a = 0x14;
    *(uint8_t*)0x7fff001fed29 = 0x59;
    *(uint64_t*)0x7fff001fed28 = v22937;

    // 0x1410a72fb: mov dword ptr [rbp - 0x2c], eax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x1f;
    *(uint8_t*)0x7fff001fedd5 = 0xef;
    *(uint8_t*)0x7fff001fedd4 = 0xf8;
    *(uint32_t*)0x7fff001fedd4 = 0x1feff8;

    // 0x1410a730d: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x3;
    *(uint8_t*)0x7fff001fecb2 = 0xff;
    *(uint8_t*)0x7fff001fecb1 = 0xf8;
    *(uint64_t*)0x7fff001fecb0 = v23009;

    // 0x1410a7319: mov dword ptr [rbp - 0x108], ecx
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xf8;
    *(uint32_t*)0x7fff001fecf8 = 0x1ff800;

    // 0x1410a7329: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x28;

    // 0x1410a734e: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v23108;

    // 0x1410a735a: mov dword ptr [rbp - 0x104], ebx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1f;
    *(uint32_t*)0x7fff001fecfc = 0x1f;

    // 0x1410a7369: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410a7371: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410a73ae: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v23248;

    // 0x1410a73bc: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410a73da: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410a747b: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001fec9f = t1118;
    *(uint8_t*)0x7fff001fec9e = t1119;
    *(uint8_t*)0x7fff001fec9d = t1120;
    *(uint8_t*)0x7fff001fec9c = t1121;
    *(uint8_t*)0x7fff001fec9b = t1122;
    *(uint8_t*)0x7fff001fec9a = t1123;
    *(uint8_t*)0x7fff001fec99 = t1124;
    *(uint64_t*)0x7fff001fec98 = v23511;

    // 0x1410a7494: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v23549;

    // 0x1410a74d2: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410a74f1: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410a74fa: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x68be2;

    // 0x1410a7502: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v23704;

    // 0x1410a7518: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v23294;

    // 0x1410a7530: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410a754c: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410a7572: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410a758e: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x1755dd;

    // 0x1410a7596: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v23947;
```
